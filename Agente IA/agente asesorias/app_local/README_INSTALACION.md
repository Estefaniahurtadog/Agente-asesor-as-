# Agente IA Asesorías — versión local (sin licencia de Copilot)

Esta carpeta contiene una aplicación web **100% local**: corre en tu propio equipo, usa un
modelo de IA que se ejecuta localmente (no envía nada a internet) y responde preguntas
basándose en todo el contenido de la carpeta [`conocimiento/`](../conocimiento/) (hoy
BankTrade y CRM; cualquier otra aplicación que agregues ahí después también quedará disponible
automáticamente, sin importar su tecnología).

> ⚠️ **Antes de instalar nada**: confirma con el área de TI/Seguridad de tu organización que
> está permitido instalar Python y Ollama en este equipo. Ambas son herramientas de código
> abierto ampliamente usadas, y Ollama en particular corre modelos **100% locales** (no
> requiere conexión a internet para funcionar ni envía datos a servidores externos), lo cual
> suele facilitar la aprobación frente a herramientas de IA en la nube.

## ¿Qué es cada cosa?

| Herramienta | Para qué sirve |
|---|---|
| **Python** | Lenguaje en el que está escrita la aplicación |
| **Ollama** | Motor que ejecuta modelos de IA localmente en tu PC (como un "mini servidor de IA" sin internet) |
| **Streamlit** | Librería que genera la interfaz web (el "front") donde escribes tus preguntas |
| **ChromaDB** | Base de datos vectorial local donde se guarda el índice de tus documentos para poder buscarlos rápido |

## Instalación (una sola vez)

### 1. Instalar Python
Descarga e instala Python 3.11 o superior desde https://www.python.org/downloads/
(marca la casilla "Add python.exe to PATH" durante la instalación), o si tienes `winget`
disponible:

```powershell
winget install -e --id Python.Python.3.12
```

### 2. Instalar Ollama
Descarga el instalador desde https://ollama.com/download (Windows), o con `winget`:

```powershell
winget install -e --id Ollama.Ollama
```

Después de instalarlo, Ollama queda corriendo en segundo plano automáticamente
(`http://localhost:11434`).

### 3. Instalar las dependencias de la app y descargar los modelos

Dentro de esta carpeta (`app_local/`), haz doble clic en **`instalar_dependencias.bat`**
(o ejecútalo desde PowerShell). Esto instala las librerías de Python necesarias y descarga
dos modelos de IA:

- `nomic-embed-text` (~274 MB) — para "entender" e indexar tus documentos.
- `llama3.1` (~4.7 GB) — para generar las respuestas de chat.

> Tu equipo tiene suficiente RAM (15.5 GB) para correr estos modelos sin problema. La
> descarga puede tardar varios minutos según tu conexión.

## Uso diario

1. Doble clic en **`iniciar.bat`**. Se abrirá tu navegador en `http://localhost:8501`.
2. La **primera vez** (o cada vez que agregues/actualices documentos o repositorios), haz
   clic en **"🔄 Reconstruir índice"** en la barra lateral. Esto indexa los `.md` y `.csv`
   de `conocimiento/` y la documentación/código fuente compatible de `originales/IFT/`.
   Puede tardar varios minutos según la cantidad de archivos.
3. Escribe tu pregunta en el cuadro de chat, igual que lo haces en esta conversación. La
   respuesta aparecerá con un listado de **"📎 Fuentes consultadas"** debajo, indicando de
   qué archivo(s) salió la información.

## Conexión opcional a una vista de SQL Server en QA

La app puede combinar sus documentos con datos actuales de una única vista aprobada. La
conexión viene **deshabilitada por defecto**. Antes de habilitarla, TI/Seguridad y el DBA
deben aprobar el acceso y crear la vista con solo las columnas y filas necesarias.

La cuenta usada por la app debe tener permiso `SELECT` sobre esa vista y ningún permiso de
lectura sobre las tablas base. La validación de la aplicación también rechaza consultas que
intenten usar otro objeto, joins, subconsultas o sentencias distintas de `SELECT`; limita los
resultados a 100 filas. Estas validaciones complementan, pero no sustituyen, los permisos de
la base de datos.

SSMS (SQL Server Management Studio) es el cliente de administración; para conectarse se
requieren el motor SQL Server de QA, la vista aprobada y el **ODBC Driver 18 for SQL Server**
instalado en el equipo. Solicita a TI/DBA:

- Servidor/instancia, base de datos, esquema y nombre de la vista.
- Confirmación de que la vista no expone datos que el agente no deba consultar.
- Autenticación autorizada: preferiblemente Windows integrada; si es autenticación SQL, una
  cuenta de solo lectura.
- Instalación/autorización del ODBC Driver 18, certificado TLS confiable y acceso de red
  desde el equipo.

Configura los siguientes valores en el entorno de Windows del usuario que ejecutará la app.
No agregues contraseñas a archivos del repositorio:

```powershell
$env:BANKTRADE_DB_ENABLED = "true"
$env:BANKTRADE_DB_SERVER = "servidor\instancia"
$env:BANKTRADE_DB_DATABASE = "base_qa"
$env:BANKTRADE_DB_SCHEMA = "esquema"
$env:BANKTRADE_DB_VIEW = "vista_aprobada"
$env:BANKTRADE_DB_AUTH_MODE = "windows"
```

Inicia `iniciar.bat` desde esa misma sesión de PowerShell para que herede la configuración.
Con autenticación Windows, TI debe conceder a la identidad de Windows que ejecuta la app
permiso únicamente sobre la vista. Para autenticación SQL, cambia
`BANKTRADE_DB_AUTH_MODE` a `"sql"`; el usuario y la contraseña se ingresan en la barra lateral
y permanecen solo en la sesión activa de la aplicación. Nunca los compartas por el chat.

En la barra lateral, usa **"Probar acceso a la vista QA"** y habilita **"Consultar esta vista
automáticamente al responder"** cuando TI confirme el acceso. Al activarla, la app genera,
valida y ejecuta una consulta de lectura para cada pregunta; muestra el SQL ejecutado y
combina el resultado con los documentos indexados. Los datos se envían únicamente al modelo
Ollama local configurado. No se debe habilitar en producción sin una evaluación y aprobación
adicional de TI/Seguridad.

## Cómo agregar una nueva aplicación/tecnología al agente

1. Crea una carpeta nueva dentro de `conocimiento/` (ej. `conocimiento/otra_app/`).
2. Coloca ahí sus documentos ya convertidos a `.md`/`.csv` (sigue las mismas convenciones
   descritas en [`MANUAL_DE_USO.md`](../MANUAL_DE_USO.md)).
3. Abre la app y haz clic en **"🔄 Reconstruir índice"**. Ya puedes preguntar sobre esa nueva
   aplicación en el mismo chat — no hace falta crear un agente aparte.

## Cómo incorporar documentos de CRM desde SharePoint

1. Descarga desde SharePoint los diseños, desarrollos y documentos de servicios a los que tengas
   autorización.
2. Copia los archivos dentro de `originales/crm/`, conservando la estructura de subcarpetas.
   No se requiere configurar una conexión a SharePoint ni convertir previamente los formatos
   compatibles.
3. La aplicación indexa DOCX, PDF, XLSX y archivos de texto habituales (MD, CSV, WSDL, XSD,
   XML, JSON, YAML y TXT). PDF escaneados requieren OCR; los Word antiguos `.doc` deben
   convertirse a `.docx`.
4. En la aplicación local, pulsa **"🔄 Reconstruir índice"**. Solo después de este paso la copia
   local descargada estará disponible para responder preguntas. Al cambiar los archivos,
   reconstruye el índice de nuevo.

La aplicación no accede en vivo a SharePoint: responde con la última versión local indexada.
Verifica que los documentos descargados estén autorizados para su uso y no contengan secretos
ni datos sensibles que no deban incorporarse al índice.

## Cómo agregar repositorios de IFT

1. Descarga o sincroniza desde SharePoint los repositorios autorizados a tu equipo y colócalos
   dentro de `originales/IFT/`, preferiblemente en una subcarpeta por repositorio.
2. Reconstruye el índice desde la app. Se incluyen archivos de texto y código comunes
   (por ejemplo `.cs`, `.java`, `.js`, `.ts`, `.py`, `.sql`, `.xml`, `.json`, `.yml` y
   `.md`); no es necesario convertirlos.
3. La app omite carpetas de dependencias/compilación y configuración de editor como `.git`,
   `.vscode`, `node_modules`, `bin`, `obj`, `dist` y `build`, archivos de credenciales
   comunes, variables/estados Terraform (`.tfvars`, `.tfstate`) y archivos mayores de 512 KB.
   No indexa directamente el contenido de SharePoint: debe estar disponible localmente.
4. Antes de indexar, verifica que los repositorios no contengan secretos, credenciales ni
   datos sensibles que no deban formar parte del índice local.

## Solución de problemas

| Problema | Posible causa / solución |
|---|---|
| "Error al generar la respuesta" | Ollama no está corriendo. Abre una terminal y ejecuta `ollama serve`, o reinicia el equipo (Ollama suele iniciar solo). |
| Respuestas muy lentas | Normal en equipos sin tarjeta gráfica dedicada; el modelo corre por CPU. Puedes probar un modelo más liviano cambiando `CHAT_MODEL` en `config.py` (ej. `llama3.2:3b`). |
| "No encontré esta información" en todas las preguntas | El índice no se construyó correctamente. Revisa la consola/terminal por errores y vuelve a hacer clic en "Reconstruir índice". |
| Quiero usar otro modelo | Edita `CHAT_MODEL` o `EMBED_MODEL` en [`config.py`](./config.py), descarga el modelo con `ollama pull <nombre>`, y reconstruye el índice si cambiaste el modelo de embeddings. |

## Nota de confidencialidad

Esta app no envía ningún dato a servicios externos: todo el procesamiento (embeddings +
generación de respuestas) ocurre dentro de tu equipo vía Ollama. Aun así, el contenido de
`conocimiento/` y los repositorios en `originales/IFT/` pueden incluir información
interna/confidencial del banco — ten el mismo cuidado que ya se indica en
`MANUAL_DE_USO.md` respecto a mantener este repositorio privado.
