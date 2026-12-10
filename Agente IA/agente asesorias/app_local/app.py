"""
Front web local del Agente IA Asesorías.
Ejecutar con: streamlit run app.py  (o doble clic en iniciar.bat)
"""
import os
import streamlit as st

from config import (
    CONOCIMIENTO_DIR,
    ORIGINALES_CRM_DIR,
    CHROMA_DIR,
    CHAT_MODEL,
    EMBED_MODEL,
)
from db_view import (
    DatabaseViewError,
    database_auth_mode,
    database_configured,
    database_enabled,
    test_connection,
)
from indexer import build_index
from rag import ask, ask_with_database

st.set_page_config(page_title="Agente IA Asesorías", page_icon="🤖", layout="wide")
st.title("🤖 Agente IA Asesorías")
st.caption(
    f"Procesamiento local · Modelo de chat: `{CHAT_MODEL}` · "
    f"Embeddings: `{EMBED_MODEL}` · conexión opcional a vista QA autorizada."
)

index_exists = os.path.isdir(CHROMA_DIR) and len(os.listdir(CHROMA_DIR)) > 0

with st.sidebar:
    st.header("⚙️ Administración")
    st.write("Carpeta de conocimiento conectada:")
    st.code(CONOCIMIENTO_DIR, language=None)
    st.write("Documentación de CRM descargada desde SharePoint:")
    if os.path.isdir(ORIGINALES_CRM_DIR):
        st.code(ORIGINALES_CRM_DIR, language=None)
    else:
        st.info("Aún no existe la carpeta originales/crm. Créala y copia allí los documentos autorizados.")

    if st.button("🔄 Reconstruir índice", help="Ejecuta esto después de agregar o actualizar documentos en 'conocimiento/'"):
        progress_bar = st.progress(0)
        status = st.empty()

        def cb(i, total, name):
            progress_bar.progress(i / total if total else 1.0)
            status.write(f"Indexando ({i}/{total}): `{name}`")

        index_warnings = []
        with st.spinner("Construyendo índice... esto puede tardar varios minutos la primera vez."):
            total_chunks = build_index(
                progress_callback=cb,
                warning_callback=index_warnings.append,
            )
        st.session_state["crm_index_warnings"] = index_warnings
        st.success(f"✅ Índice construido: {total_chunks} fragmentos indexados.")
        st.rerun()

    if not index_exists:
        st.warning("⚠️ Aún no hay índice construido. Haz clic en 'Reconstruir índice' antes de preguntar.")
    else:
        st.success("✅ Índice listo.")

    index_warnings = st.session_state.get("crm_index_warnings", [])
    if index_warnings:
        st.warning(
            f"{len(index_warnings)} archivo(s) de CRM requieren revisión y no aportaron "
            "texto al índice."
        )
        with st.expander("Ver archivos de CRM omitidos"):
            st.write("\n".join(f"- {warning}" for warning in index_warnings))

    st.divider()
    st.subheader("🗄️ Vista de QA")
    db_username = ""
    db_password = ""
    db_auth = database_auth_mode()
    if database_enabled():
        if db_auth == "sql":
            with st.expander("Credenciales SQL de QA", expanded=False):
                db_username = st.text_input("Usuario de solo lectura", key="qa_db_username")
                db_password = st.text_input(
                    "Contraseña (solo durante esta sesión)",
                    type="password",
                    key="qa_db_password",
                )
        if database_configured(db_username, db_password):
            st.success("Conexión habilitada para la vista configurada.")
            if st.button("Probar acceso a la vista QA"):
                try:
                    view_name = test_connection(db_username, db_password)
                    st.success(f"Acceso de lectura verificado: `{view_name}`")
                except DatabaseViewError as e:
                    st.error(str(e))
            include_database = st.checkbox(
                "Consultar esta vista automáticamente al responder",
                value=False,
                help="La consulta se limita a la vista configurada y a un máximo de 100 filas.",
            )
        else:
            include_database = False
            st.info(
                "La conexión aún no está configurada. Solicita a TI los parámetros "
                "de QA y que habilite una cuenta con SELECT únicamente sobre la vista."
            )
    else:
        include_database = False
        st.info("Conexión deshabilitada. Se activa solo con autorización y configuración de TI.")

    st.divider()
    if st.button("🧹 Limpiar conversación"):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Pregunta sobre el conocimiento indexado (ej. CRM, BankTrade, servicios, tablas...)")

if prompt:
    if not index_exists:
        st.error("Primero construye el índice desde la barra lateral (⚙️ Administración).")
    else:
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            placeholder = st.empty()
            full_response = ""
            database_result = None
            try:
                if include_database:
                    stream, contexts, database_result = ask_with_database(
                        prompt,
                        username=db_username,
                        password=db_password,
                        k=6,
                    )
                else:
                    stream, contexts = ask(prompt, k=6)
                for part in stream:
                    token = part.get("message", {}).get("content", "")
                    full_response += token
                    placeholder.markdown(full_response + "▌")
                placeholder.markdown(full_response)

                sources = sorted({
                    (m["source"], m.get("categoria", "aplicacion"), m.get("app", ""))
                    for _, m in contexts
                })
                etiquetas = {
                    "aplicacion": "🏢 Aplicación",
                    "tecnologia": "🧩 Tecnología",
                    "transversal": "🗺️ Transversal",
                }
                with st.expander("📎 Fuentes consultadas"):
                    for source, categoria, app in sources:
                        st.write(f"- `{source}` — {etiquetas.get(categoria, categoria)} (`{app}`)")
                if database_result is not None:
                    st.write(f"Fuente de datos: vista QA `{database_result['view']}`.")
                    st.caption(
                        f"Consulta QA ejecutada sobre `{database_result['view']}`; "
                        f"{database_result['row_count']} filas devueltas."
                    )
                    with st.expander("SQL validado y ejecutado"):
                        st.code(database_result["sql"], language="sql")
            except DatabaseViewError as e:
                full_response = f"⚠️ No se pudo consultar la vista QA: {e}"
                placeholder.error(full_response)
            except Exception as e:
                full_response = (
                    f"⚠️ Error al generar la respuesta: {e}\n\n"
                    "Verifica que Ollama esté corriendo (`ollama serve`) y que los modelos "
                    f"estén descargados (`ollama pull {EMBED_MODEL}` y `ollama pull {CHAT_MODEL}`)."
                )
                placeholder.markdown(full_response)

        st.session_state.messages.append({"role": "assistant", "content": full_response})
