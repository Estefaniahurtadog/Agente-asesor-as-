"""
Construye el índice vectorial del conocimiento y los repositorios locales de IFT.
También indexa los documentos locales descargados para CRM.
Se puede volver a ejecutar cada vez que se agreguen o actualicen archivos
(reconstruye el índice desde cero).
"""
import os
import re
import glob
import csv as csv_module

import pandas as pd
import chromadb
import ollama

from config import (
    CONOCIMIENTO_DIR,
    ORIGINALES_IFT_DIR,
    ORIGINALES_CRM_DIR,
    CHROMA_DIR,
    EMBED_MODEL,
    COLLECTION_NAME,
    MAX_CHARS_MD,
    MAX_CHARS_SOURCE,
    ROWS_PER_CHUNK_CSV,
)

SOURCE_EXTENSIONS = {
    ".bat", ".bicep", ".c", ".cbl", ".cfg", ".cjs", ".cmd", ".cob", ".config",
    ".cpp", ".cpy", ".cs", ".csproj", ".css", ".cts", ".dart", ".ex", ".exs",
    ".go", ".gradle", ".groovy", ".h", ".hpp", ".htm", ".html", ".ini", ".java",
    ".js", ".json", ".jsx", ".kt", ".kts", ".mjs", ".mod", ".mts", ".php",
    ".properties", ".props", ".ps1", ".py", ".r", ".rb", ".rs", ".scala", ".scss",
    ".sh", ".sln", ".sql", ".swift", ".targets", ".tf", ".tfvars", ".toml", ".ts",
    ".tsx", ".txt", ".vue", ".wsdl", ".xml", ".xsd", ".yaml", ".yml",
}
SOURCE_FILENAMES = {"dockerfile", "jenkinsfile", "makefile", "procfile"}
EXCLUDED_SOURCE_DIRS = {
    ".git", ".hg", ".idea", ".next", ".svn", ".vscode", "__pycache__", "bin",
    "build", "certificates", "certs", "coverage", "credentials", "dist",
    "node_modules", "obj", "out", "packages", "secrets", "target", "test-results",
    "venv", ".venv",
}
EXCLUDED_SOURCE_FILES = {
    "credentials.json", "id_ed25519", "id_rsa", "secrets.json", "secrets.yaml",
    "secrets.yml",
}
EXCLUDED_SOURCE_EXTENSIONS = {
    ".cer", ".crt", ".jks", ".key", ".keystore", ".p12", ".pem", ".pfx",
    ".tfstate", ".tfvars",
}
MAX_SOURCE_FILE_BYTES = 512_000
MAX_CRM_FILE_BYTES = 20 * 1024 * 1024
SOURCE_OVERLAP_LINES = 5
CRM_DOCUMENT_EXTENSIONS = {".doc", ".docx", ".pdf", ".xlsx"}
CRM_TEXT_EXTENSIONS = {
    ".csv", ".htm", ".html", ".json", ".md", ".txt", ".wsdl", ".xml",
    ".xsd", ".yaml", ".yml",
}


def extract_crm_document(path: str, extension: str) -> str:
    """Extrae texto de formatos de oficina sin modificar el archivo de origen."""
    path = _windows_long_path(path)

    if extension == ".docx":
        from docx import Document

        document = Document(path)
        parts = [paragraph.text for paragraph in document.paragraphs if paragraph.text.strip()]
        for table in document.tables:
            for row in table.rows:
                values = [cell.text.replace("\n", " ").strip() for cell in row.cells]
                if any(values):
                    parts.append(" | ".join(values))
        return "\n".join(parts)

    if extension == ".xlsx":
        from openpyxl import load_workbook

        workbook = load_workbook(path, read_only=True, data_only=False)
        try:
            parts = []
            for sheet in workbook.worksheets:
                parts.append(f"Hoja: {sheet.title}")
                for row in sheet.iter_rows(values_only=True):
                    values = [str(value).strip() if value is not None else "" for value in row]
                    if any(values):
                        parts.append(" | ".join(values))
            return "\n".join(parts)
        finally:
            workbook.close()

    if extension == ".pdf":
        from pypdf import PdfReader

        reader = PdfReader(path)
        return "\n".join(page.extract_text() or "" for page in reader.pages).strip()

    raise ValueError(f"formato de documento no compatible: {extension}")


def _windows_long_path(path: str) -> str:
    if os.name != "nt":
        return path
    absolute_path = os.path.abspath(path)
    if absolute_path.startswith("\\\\"):
        return "\\\\?\\UNC\\" + absolute_path[2:]
    return "\\\\?\\" + absolute_path


def _split_oversized_block(block: str, max_chars: int):
    """Último recurso: si un bloque (p. ej. una tabla markdown de una sola 'línea lógica'
    sin saltos dobles) sigue siendo más grande que max_chars, lo parte por líneas,
    acumulando hasta el límite en vez de cortar a la mitad de una palabra/fila.
    Si detecta que es una tabla markdown (encabezado + fila separadora '|---|'),
    repite esas 2 líneas de encabezado en cada sub-fragmento para que no se pierda
    el significado de las columnas."""
    if len(block) <= max_chars:
        return [block]

    lines = block.split("\n")
    header_lines = []
    if len(lines) >= 2 and "|" in lines[0] and re.match(r"^\s*\|?[\s:-]+\|", lines[1]):
        header_lines = lines[:2]
        lines = lines[2:]

    out = []
    header_prefix = ("\n".join(header_lines) + "\n") if header_lines else ""
    current = header_prefix
    base_len = len(header_prefix)
    for line in lines:
        if len(current) > base_len and len(current) + len(line) + 1 > max_chars:
            out.append(current.strip())
            current = header_prefix + line
        else:
            current = f"{current}\n{line}" if current.strip() else header_prefix + line
    if current.strip():
        out.append(current.strip())
    return out


def chunk_markdown(text: str, max_chars: int = MAX_CHARS_MD):
    """Parte un .md por encabezados (#, ##, ###) y luego por tamaño si una sección es muy larga."""
    sections = re.split(r"(?=^#{1,3} )", text, flags=re.MULTILINE)
    chunks = []
    for sec in sections:
        sec = sec.strip()
        if not sec:
            continue
        if len(sec) <= max_chars:
            chunks.append(sec)
            continue
        # Sección larga: partir por párrafos, acumulando hasta el límite
        paras = sec.split("\n\n")
        current = ""
        for p in paras:
            if current and len(current) + len(p) > max_chars:
                chunks.append(current.strip())
                current = p
            else:
                current = f"{current}\n\n{p}" if current else p
        if current.strip():
            chunks.append(current.strip())

    # Último recurso: si tras lo anterior algún fragmento sigue siendo enorme
    # (ej. una tabla markdown sin saltos de párrafo), partirlo por líneas.
    final_chunks = []
    for c in chunks:
        final_chunks.extend(_split_oversized_block(c, max_chars))
    return final_chunks


def chunk_source(text: str, max_chars: int = MAX_CHARS_SOURCE):
    """Divide código por líneas y conserva unas líneas de contexto entre fragmentos."""
    chunks = []
    lines = text.splitlines()
    start = 0
    while start < len(lines):
        if len(lines[start]) > max_chars:
            line = lines[start]
            chunks.extend(
                line[offset : offset + max_chars]
                for offset in range(0, len(line), max_chars)
            )
            start += 1
            continue

        end = start
        current_len = 0
        while end < len(lines) and len(lines[end]) <= max_chars:
            line_len = len(lines[end]) + (1 if end > start else 0)
            if current_len + line_len > max_chars:
                break
            current_len += line_len
            end += 1

        chunks.append("\n".join(lines[start:end]))
        if end == len(lines):
            break
        start = max(start + 1, end - SOURCE_OVERLAP_LINES)
    return chunks


def _detect_separator(path: str) -> str:
    with open(path, encoding="utf-8-sig") as f:
        sample = f.readline()
    # Nuestros diccionarios de datos usan ';' como separador
    return ";" if sample.count(";") >= sample.count(",") else ","


def chunk_csv(path: str, rows_per_chunk: int = ROWS_PER_CHUNK_CSV):
    """Agrupa filas de CSV por 'Table Name'/'Tabla' si existe esa columna, para mantener
    juntos los campos de una misma tabla; si no, parte en bloques simples de N filas."""
    sep = _detect_separator(path)
    df = pd.read_csv(path, sep=sep, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    df.columns = [c.strip() for c in df.columns]

    group_col = None
    for c in df.columns:
        lc = c.lower()
        if "table" in lc or "tabla" in lc:
            group_col = c
            break

    chunks = []
    if group_col:
        for table_name, group in df.groupby(group_col):
            if not str(table_name).strip():
                continue
            records = group.to_dict(orient="records")
            for i in range(0, len(records), rows_per_chunk):
                sub = records[i : i + rows_per_chunk]
                header = f"Tabla: {table_name} (filas {i+1}-{i+len(sub)} de {len(records)})\n"
                body = "\n".join(
                    "; ".join(f"{k}={v}" for k, v in row.items() if str(v).strip())
                    for row in sub
                )
                chunks.append(header + body)
    else:
        for i in range(0, len(df), rows_per_chunk):
            sub = df.iloc[i : i + rows_per_chunk]
            chunks.append(sub.to_csv(index=False, sep=sep))
    return chunks


def _knowledge_files():
    files = []
    for ext in ("*.md", "*.csv"):
        files.extend(glob.glob(os.path.join(CONOCIMIENTO_DIR, "**", ext), recursive=True))
    return [
        (path, os.path.relpath(path, CONOCIMIENTO_DIR), "conocimiento")
        for path in sorted(files)
    ]


def _ift_repository_files():
    if not os.path.isdir(ORIGINALES_IFT_DIR):
        return []

    files = []
    for root, dirs, names in os.walk(ORIGINALES_IFT_DIR):
        dirs[:] = sorted(
            name for name in dirs if name.lower() not in EXCLUDED_SOURCE_DIRS
        )
        for name in sorted(names):
            path = os.path.join(root, name)
            extension = os.path.splitext(name)[1].lower()
            lowered_name = name.lower()
            if (
                lowered_name in EXCLUDED_SOURCE_FILES
                or lowered_name == ".env"
                or lowered_name.startswith(".env.")
                or ".tfvars" in lowered_name
                or ".tfstate" in lowered_name
                or extension in EXCLUDED_SOURCE_EXTENSIONS
            ):
                continue
            if (
                extension in {".md", ".csv"}
                or extension in SOURCE_EXTENSIONS
                or lowered_name in SOURCE_FILENAMES
            ):
                files.append((
                    path,
                    os.path.relpath(
                        path, os.path.dirname(os.path.dirname(ORIGINALES_IFT_DIR))
                    ),
                    "IFT",
                ))
    return files


def _crm_original_files():
    if not os.path.isdir(ORIGINALES_CRM_DIR):
        return []

    files = []
    for root, dirs, names in os.walk(ORIGINALES_CRM_DIR):
        dirs[:] = sorted(
            name for name in dirs if name.lower() not in EXCLUDED_SOURCE_DIRS
        )
        for name in sorted(names):
            path = os.path.join(root, name)
            extension = os.path.splitext(name)[1].lower()
            lowered_name = name.lower()
            if (
                lowered_name.startswith("~$")
                or lowered_name in EXCLUDED_SOURCE_FILES
                or lowered_name == ".env"
                or lowered_name.startswith(".env.")
                or extension in EXCLUDED_SOURCE_EXTENSIONS
            ):
                continue
            if (
                extension in CRM_DOCUMENT_EXTENSIONS
                or extension in CRM_TEXT_EXTENSIONS
                or extension in SOURCE_EXTENSIONS
                or lowered_name in SOURCE_FILENAMES
            ):
                files.append((
                    path,
                    os.path.relpath(
                        path, os.path.dirname(os.path.dirname(ORIGINALES_CRM_DIR))
                    ),
                    "CRM",
                ))
    return files


def build_index(progress_callback=None, warning_callback=None):
    """Reconstruye el índice completo. Devuelve el número total de fragmentos indexados."""
    client = chromadb.PersistentClient(path=CHROMA_DIR)
    try:
        client.delete_collection(COLLECTION_NAME)
    except Exception:
        pass
    collection = client.create_collection(COLLECTION_NAME)

    files = _knowledge_files() + _ift_repository_files() + _crm_original_files()
    files.sort(key=lambda item: item[1].lower())

    total = len(files)
    doc_id = 0

    def report_warning(message):
        print(f"[WARN] {message}")
        if warning_callback:
            warning_callback(message)

    for i, (path, rel, source_kind) in enumerate(files):
        parts = rel.split(os.sep)
        app_name = parts[0] if source_kind == "conocimiento" else source_kind
        read_path = _windows_long_path(path) if source_kind == "CRM" else path

        if source_kind in {"IFT", "CRM"}:
            categoria = "aplicacion"
            tecnologia = ""
        # Clasifica según la carpeta de primer nivel dentro de conocimiento/:
        # - "tecnologias/<tecnologia>/..." -> conocimiento transversal de tecnología
        # - "mapa_tecnologico/..."         -> conocimiento transversal de aplicaciones
        # - cualquier otra carpeta         -> conocimiento de una aplicación
        elif app_name == "tecnologias" and len(parts) > 1:
            categoria = "tecnologia"
            tecnologia = parts[1]
        elif app_name == "mapa_tecnologico":
            categoria = "transversal"
            tecnologia = ""
        else:
            categoria = "aplicacion"
            tecnologia = ""

        try:
            extension = os.path.splitext(path)[1].lower()
            if source_kind == "IFT" and os.path.getsize(path) > MAX_SOURCE_FILE_BYTES:
                print(f"[WARN] Se omitió {rel}: supera el límite de {MAX_SOURCE_FILE_BYTES} bytes")
                chunks = []
            elif source_kind == "CRM" and os.path.getsize(read_path) > MAX_CRM_FILE_BYTES:
                raise ValueError(
                    f"supera el límite de {MAX_CRM_FILE_BYTES} bytes; "
                    "reduce el tamaño o incorpora una versión optimizada"
                )
            elif extension == ".md":
                with open(read_path, encoding="utf-8-sig") as f:
                    text = f.read()
                chunks = chunk_markdown(text)
            elif extension == ".csv":
                chunks = chunk_csv(read_path)
            elif source_kind == "CRM" and extension == ".doc":
                report_warning(
                    f"{rel}: formato Word antiguo (.doc); conviértelo a .docx para indexar su texto"
                )
                chunks = []
            elif source_kind == "CRM" and extension in CRM_DOCUMENT_EXTENSIONS:
                text = extract_crm_document(path, extension)
                if not text.strip():
                    detail = (
                        "PDF posiblemente escaneado; requiere OCR"
                        if extension == ".pdf"
                        else "puede depender de imágenes u objetos incrustados"
                    )
                    report_warning(
                        f"{rel}: no contiene texto extraíble; {detail}"
                    )
                    chunks = []
                else:
                    chunks = chunk_markdown(f"Archivo fuente: {rel}\n\n{text}")
            else:
                with open(read_path, encoding="utf-8-sig") as f:
                    text = f.read()
                chunks = [
                    f"Archivo fuente: {rel}\n\n{chunk}"
                    for chunk in chunk_source(text)
                ]
        except Exception as e:
            if source_kind == "CRM":
                raise RuntimeError(f"No se pudo indexar el archivo local de CRM {rel}: {e}") from e
            chunks = []
            print(f"[WARN] No se pudo procesar {rel}: {e}")

        for chunk in chunks:
            chunk = chunk.strip()
            if not chunk:
                continue
            emb = ollama.embeddings(model=EMBED_MODEL, prompt=chunk)["embedding"]
            collection.add(
                ids=[f"doc_{doc_id}"],
                embeddings=[emb],
                documents=[chunk],
                metadatas=[{
                    "source": rel,
                    "app": app_name,
                    "categoria": categoria,
                    "tecnologia": tecnologia,
                }],
            )
            doc_id += 1

        if progress_callback:
            progress_callback(i + 1, total, rel)

    return doc_id


if __name__ == "__main__":
    print(f"Indexando documentos desde: {CONOCIMIENTO_DIR}")

    def cb(i, total, name):
        print(f"  [{i}/{total}] {name}")

    n = build_index(progress_callback=cb)
    print(f"Listo. {n} fragmentos indexados en {CHROMA_DIR}")
