> **Estado: v1 (borrador inicial)**. Primera versión del conocimiento técnico de Azure Functions
> en Banco de Occidente. Sujeto a ampliación con información del analista/desarrollador de ITF.

# Conocimiento Técnico: Azure Functions

## 1. Qué es

Azure Functions es el servicio de cómputo *serverless* de Microsoft Azure: permite ejecutar
código (en este caso, **TypeScript**) en respuesta a eventos (ej. llegada de un archivo a un
contenedor Blob, una petición HTTP, un temporizador), sin administrar servidores.

## 2. Dónde se usa en Banco de Occidente

| Aplicación | Prioridad IA | Detalle |
| --- | --- | --- |
| **ITF** | Crítico | Única aplicación identificada hoy que usa Azure Functions. Infraestructura descrita como código (IaC) en JSON, funciones en TypeScript, con base de datos/catálogo propio |

## 3. Dominios funcionales y entidades conocidas

| Dominio | Entidad | Capacidad |
| --- | --- | --- |
| Procesamiento de Archivos | PROCESS | Registrar, consultar y limpiar procesos |
| Procesamiento de Archivos | FLOW | Parametrización de flujos de procesamiento |
| Procesamiento de Archivos | BATCH | Procesamiento batch |
| Seguridad de Archivos | FILE | Cifrado y descifrado PGP (incluye archivos de proveedores externos) |
| Integración Azure | BLOB | Gestión de almacenamiento Blob Storage |
| Integración Azure | KEYVault | Gestión de secretos y llaves criptográficas |

## 4. Ejemplos reales de funciones (repositorios de ITF)

Tomado de `conocimiento/mapa_tecnologico/docs/Inventario_Repositorios_Artefactos_Codigo.csv`:

- `function-decrypted-blob` / `function-decrypted-provider-blob`: reciben archivos cifrados
  PGP (propios o de proveedores), obtienen las llaves desde **Key Vault**, descifran el
  archivo, mueven el resultado a otro contenedor y registran errores en una tabla de logs.
- `function-encrypted-blob`: flujo inverso — recibe un archivo `.csv.pgp`, lo valida, lo
  descifra a `.csv` legible para los procesos de conciliación, y elimina el original cifrado
  para evitar duplicados.
- `function-process-get` / `function-process-post` / `function-processing-clean-post`:
  determinan cómo debe procesarse un archivo recibido (consultando **Azure Table Storage**),
  registran el seguimiento del proceso (con fecha de vencimiento) y limpian procesos
  finalizados.
- `function-flow-get`: consulta la configuración de un flujo en la tabla `Flows` a partir de
  un identificador/sufijo de archivo.
- `function-batch-get`: envía un archivo recibido a un servicio Batch externo y registra el
  resultado del envío.

> Nota: los nombres de repositorio siguen el patrón `IFT_<PROVEEDOR_O_PROCESO>_<Encrypting|Processing>_Back`
> (ej. `IFT_APORTES_Encrypting_Back`, `IFT_EXPERIAN_Encrypting_Back`, `IFT_MAREIGUA_Processing_Back`),
> lo que sugiere que ITF maneja integraciones de archivos **por proveedor/fuente de datos**.

## 5. Artefactos técnicos estándar

- **Azure Function** (unidad de cómputo, trigger HTTP/Timer/Blob)
- **Blob Trigger** (disparador por evento de almacenamiento)
- **Servicio de Infraestructura** (IaC en JSON)
- **Configuración** (variables de entorno / `environment.ts` para endpoints y conexiones Azure)

## 6. Buenas prácticas y consideraciones clave

- El patrón de seguridad dominante es **cifrado/descifrado PGP con llaves en Key Vault**: toda
  pregunta sobre "cómo se protege un archivo en ITF" debe referenciar este patrón.
- Las funciones están débilmente acopladas por **Blob Storage** como buzón intermedio entre
  etapas (cifrado → descifrado → procesamiento → limpieza).

## 7. Estado y pendientes

- Falta documentación formal de arquitectura de ITF (hoy solo inferida de los repositorios).
- Falta confirmar el modelo de datos completo detrás de `Flows`/`Process`/`Batch`.
