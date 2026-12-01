# IFT: contraste de fuentes

## Conclusión provisional

IFT parece ser una solución de integración para consultar información de seguridad social y
aportes, e intercambiar archivos con proveedores. El Excel aporta el mapa funcional y el
inventario esperado; los repositorios muestran parte de su implementación. Esta descripción
es provisional hasta confirmar el alcance con el equipo dueño.

## Qué aporta cada fuente

| Fuente | Aporte para entender IFT |
|---|---|
| `info ia servicios (1).xlsx` | Mapa de tecnologías, capacidades y artefactos esperados; pestañas `Mapa tecnologias`, `artefactos tecnicos` y `Mapa de artefactos`. |
| `IFT info IA.zip` | Código y configuración de algunos servicios, notebooks y recursos de infraestructura. Contiene 23 repositorios únicos; uno de los 24 ZIP internos estaba duplicado. |

El inventario del Excel está en `originales/Diseño de Solución/Diseño de Solución/`.
Los repositorios extraídos están en `originales/IFT/repositorios/`.

## Contraste

| Tema | Excel | Repositorios | Estado |
|---|---|---|---|
| Nombre | En el mapa de tecnologías aparece `ITF` por error humano; debe decir `IFT`. | Los repositorios usan `IFT`. | Confirmado por el usuario: `ITF` e `IFT` se refieren a la misma aplicación. |
| Azure Functions y TypeScript | Asigna Azure Functions a IFT y TypeScript a IFT/AGE (normalizando la errata). | Hay Azure Functions escritas en TypeScript para cifrado, descifrado y procesamiento. | Coincide. |
| Protección de archivos | Describe funciones PGP, llaves en Key Vault y manejo de archivos. | El código consultado implementa cifrado/descifrado OpenPGP, Blob Storage y Key Vault. | Coincide en los componentes revisados. |
| Procesamiento e integración | Documenta consulta/registro/limpieza de procesos, Data Factory, Databricks y SFTP. | Hay Functions HTTP/blob, notebooks Python y recursos Terraform asociados a estos servicios. | Coincide parcialmente; falta seguir los flujos completos. |
| APIs | El Excel registra Swagger/OpenAPI y políticas de API Management. | Se ven recursos/políticas de APIM en algunos repositorios; confirmar que estén todos los contratos descritos. | Parcial. |
| Tecnología .NET | Una fila de `Clasificación` asocia IFT con `.NET`, pero la fila parece desalineada. | Los repositorios revisados muestran TypeScript, Python y Terraform; no se confirmó .NET. | No confirmado; no atribuirlo todavía. |
| Cobertura de proveedores | El Excel menciona Aportes, Experian, Mareigua, SOI y TransUnion. | El ZIP contiene repositorios de varios flujos, pero no todos los servicios/repositorios listados en el Excel. | Comparar repositorio por repositorio y validar vigencia. |

## Artefactos identificados

- **Aplicación:** Azure Functions TypeScript para cifrar/descifrar archivos PGP y registrar,
  consultar o limpiar estados de procesamiento.
- **Procesamiento de datos:** notebooks Python/Databricks y definiciones/plantillas JSON de
  Azure Data Factory; el notebook de Aportes muestra operaciones SFTP y Blob Storage.
- **Integración/API:** Logic Apps, API Management, políticas XML y contratos Swagger/OpenAPI
  descritos en el Excel. Verificar presencia y versión de cada contrato en los repositorios.
- **Datos y configuración:** Azure Blob/Table/Queue Storage, Cosmos DB, Key Vault y
  parametrización de flujos descritos por el código, Terraform o el Excel.
- **Infraestructura y operación:** Terraform, asignaciones RBAC/Managed Identity,
  Application Insights y Jenkinsfiles.

## Pendiente antes de describir toda la aplicación

1. Confirmar con el equipo si `.NET` aplica a IFT; el código local revisado no lo confirma.
2. Cruzar el inventario del Excel con los 23 repositorios para identificar faltantes y versiones.
3. Seguir un flujo de punta a punta (por ejemplo Aportes): entrada → cifrado/descifrado →
   procesamiento/orquestación → API o proveedor → registro/salida.
4. Después documentar por proveedor las funciones, contratos, datos y dependencias que se
   confirmen en las fuentes.

No usar `terraform.tfvars` como fuente de consulta: puede contener parámetros sensibles.

> Nota de normalización: el Excel fuente conserva la errata `ITF`; para este documento y las
> consultas de conocimiento, se interpreta como `IFT` según confirmación del usuario. El
> archivo fuente original se mantiene sin modificar.
