# Perfil de Aplicación — CRM (Occicliente)

> Perfil inicial elaborado con la información compartida por el usuario el 2026-12-01 y
> complementado con el archivo local `originales/crm/085-Occicliente.zip`. Este perfil no
> sustituye el detalle de los diseños y contratos fuente. La aplicación no se conecta a
> SharePoint en vivo.

## 1. Resumen

| Campo | Información conocida |
|---|---|
| Nombre | CRM (Occicliente) |
| Plataforma principal | Oracle PeopleSoft |
| Lógica de negocio | PeopleCode y PeopleTools |
| Middleware / ejecución | Oracle WebLogic y Oracle Tuxedo |
| Base de datos | Oracle Database |
| Repositorio Git | No identificado |

La versión de PeopleSoft, PeopleTools, WebLogic, Tuxedo y Oracle Database no está especificada.
El detalle funcional del CRM y parte de la infraestructura por ambiente están pendientes de
validación.

## 2. Integraciones conocidas

Se reportan integraciones con los siguientes sistemas:

| Sistema | Información disponible |
|---|---|
| BOCUNOV | Integración reportada; mecanismo y servicios pendientes de documentar |
| FISA | Integración reportada; mecanismo y servicios pendientes de documentar |
| BANKTRADE | Integración reportada; mecanismo y servicios pendientes de documentar |
| ODS | Integración reportada; mecanismo y servicios pendientes de documentar |
| MRA | Integración reportada; mecanismo y servicios pendientes de documentar |
| SIEBEL | La migración continúa y CRM sigue operando en Producción durante la convivencia |

No se han confirmado protocolos, flujos, responsables, frecuencia, contratos de servicio ni
detalles de autenticación. No inferirlos hasta revisar los diseños y contratos técnicos.

## 3. Infraestructura registrada

El inventario local `docs/bitacoras/Infraestructura_Servidores_BD_Backups_CRM.md`, convertido
desde `originales/crm/bitacoras/1.InfoAplicacionesSoporteCBS.xlsx`, registra:

| Ambiente / componente | Información registrada |
|---|---|
| Producción - aplicación | XSTABOG15-151 (`10.120.2.216`), XSTABOG15-145 (`10.120.2.209`), XSTABOG15-146 (`10.120.2.211`) y XSTABOG15-147 (`10.120.2.213`) |
| QA y Desarrollo - aplicación | XSTABOG15-76 (`10.120.25.142`), listado conjuntamente como QA y DEV; no se distingue un servidor por ambiente |
| Producción - base de datos | APBOG07 / OPCRM1 y APBOG08 / OPCRM2, plataforma AIX |
| QA - base de datos | No identificada en el inventario revisado |
| Respaldos | El inventario lista OPCRM / `10.120.2.221`; no establece su correspondencia con APBOG07 o APBOG08 |

El inventario registra marzo de 2026 como fecha tentativa de apagado de los cuatro servidores
de aplicación de Producción. Según la aclaración del usuario del 2026-12-07, dichos servidores
no se han apagado y siguen operando mientras continúa la migración a Siebel. La fecha del
inventario no representa un apagado ejecutado. También requieren aclaración las
columnas/frecuencias de algunas políticas de backup. La hoja de actividad de salud y las
bitácoras de procesos describen operaciones, pero no prueban por sí solas su vigencia.

## 4. Servicios web y documentación fuente

La carpeta de SharePoint identificada para los servicios web está en:

`Biblioteca de Aplicaciones / Documentos compartidos / 085-Occicliente / 2. DyD / Servicios Web`

El ZIP descargado desde esa ubicación está conservado en `originales/crm/085-Occicliente.zip`
y sus archivos están extraídos bajo `originales/crm/085-Occicliente/`. Incluye documentos
DOCX, XLSX y contratos WSDL/XSD. La skill consulta los archivos legibles de la copia local
disponible en el workspace; no consulta SharePoint en vivo ni requiere reconstruir un índice.

La validación del paquete encontró 45 DOCX, 22 XLSX, 4 XSD, 3 WSDL y un Word legado `.doc`.
Veinte archivos llamados `WSDL.docx` contienen objetos o imágenes sin texto extraíble; si son
pertinentes, se deben revisar visualmente. Los contratos WSDL/XSD disponibles como texto sí se
pueden consultar.
El documento legado `.doc` de migración de servicios se convirtió a DOCX y a
[Markdown](./Migracion_WS_CRM_Servidor_XSTABOG15-142.md); el original se conserva intacto en
`originales/crm/`.
Además, los 17 diseños Word ubicados directamente en `2. DyD` están
convertidos a Markdown e indexados en el
[catálogo de diseños CRM](./Catalogo_Disenos_CRM.md). La conversión preserva párrafos y
tablas; las imágenes incrustadas quedan señaladas y deben consultarse en los originales si
aportan información al caso.

Para incorporar futuras actualizaciones al conocimiento de Copilot:

1. Conserva los archivos descargados en `originales/crm/`, manteniendo la estructura de
   carpetas cuando sea posible.
2. Convierte los formatos legados o no legibles a Markdown u otro formato consultable y conserva
   los originales.
3. Actualiza el perfil y el catálogo de fuentes en
   `conocimiento/mapa_tecnologico/docs/Catalogo_Documentos_Fuente_por_Aplicacion.md`.

Los PDF escaneados requieren OCR antes de que su contenido se pueda consultar mediante texto.

## 5. Pendientes de documentación y validación

- Descripción funcional, módulos y procesos cubiertos por CRM.
- Versiones de PeopleSoft, PeopleTools, WebLogic, Tuxedo y Oracle Database.
- Confirmar vigencia de servidores de Producción y obtener el inventario separado de QA,
  Desarrollo y sus bases de datos.
- Confirmar la correspondencia del registro de backup y las frecuencias exactas de cada política.
- Catálogo de servicios web: nombres, propósito, operaciones y contratos WSDL/XSD.
- Detalle de las integraciones con BOCUNOV, FISA, BANKTRADE, ODS y MRA.
- Alcance y estado de la convivencia/migración con SIEBEL.
- Repositorios de código, si existen, y modelo de soporte.

## 6. Bitácoras disponibles

- [Inventario de infraestructura, bases de datos y respaldos](./bitacoras/Infraestructura_Servidores_BD_Backups_CRM.md):
  conversión selectiva del inventario de soporte; validar los datos con sus responsables.
- [Bitácora de procesos CRM 2021](./bitacoras/Bitacora_CRM_2021.md): horarios e integraciones
  registrados; la fecha de modificación del archivo fuente es 2026-09-10.
- [Bitácora de Occicliente 2018](./bitacoras/Bitacora_CRM_2018.md): fuente histórica, modificada
  por última vez en 2022-08-04; no asumir que sus procesos siguen activos.

## 7. Precaución de uso

Este perfil es una línea base, no una especificación de arquitectura. Para decisiones de
implementación, soporte, integración o seguridad, valida los datos con los documentos fuente
y con el equipo responsable de CRM.
