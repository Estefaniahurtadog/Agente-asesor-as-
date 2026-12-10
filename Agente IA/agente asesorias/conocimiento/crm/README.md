# Conocimiento de CRM (Occicliente)

Esta carpeta reúne el conocimiento específico de CRM (Occicliente) para las consultas de la
skill de Copilot. La información disponible corresponde a copias locales; el agente no consulta
SharePoint en vivo.

## Documentos

- [Perfil de aplicación](./docs/Perfil_Aplicacion_CRM.md): tecnología, integraciones conocidas,
  fuente de documentación y pendientes de validación.
- [Catálogo de diseños y desarrollos](./docs/Catalogo_Disenos_CRM.md): índice de los 17 diseños
  Word convertidos a Markdown desde `2. DyD`.
- [Migración de WS-CRM al servidor XSTABOG15-142](./docs/Migracion_WS_CRM_Servidor_XSTABOG15-142.md):
  diseño convertido desde el documento Word legado.
- [Infraestructura, bases de datos y respaldos](./docs/bitacoras/Infraestructura_Servidores_BD_Backups_CRM.md):
  inventario de ambientes y respaldos convertido desde Excel; QA y DEV aparecen agrupados y la
  BD de QA no está identificada.
- [Bitácora de procesos CRM 2021](./docs/bitacoras/Bitacora_CRM_2021.md): 81 registros de
  procesos e integraciones; validar su vigencia antes de utilizarlos como operación actual.
- [Bitácora de Occicliente 2018](./docs/bitacoras/Bitacora_CRM_2018.md): fuente histórica,
  modificada por última vez en 2022.

La información inicial fue compartida por el usuario. También se incorporó el archivo
`originales/crm/085-Occicliente.zip`, descargado desde SharePoint, con diseños, desarrollos y
artefactos de servicios web. La aplicación lee la copia local en `originales/crm/`; no se
conecta a SharePoint en vivo.

Los documentos Word antiguos en formato `.doc` deben convertirse a `.docx` para su lectura
automatizada. En el paquete hay 20 archivos `WSDL.docx` cuyo contenido está en objetos o
imágenes y no tiene texto extraíble; consulta sus originales visualmente si son pertinentes.
Los WSDL/XSD de texto se pueden consultar directamente.

El inventario de infraestructura registra marzo de 2026 como fecha tentativa de apagado para
servidores de Producción; según aclaración del usuario del 2026-12-07, siguen encendidos y la
migración a Siebel continúa. No identifica una BD de QA. La bitácora 2018 es histórica y la de
2021 requiere validar que los procesos y horarios continúen activos.
