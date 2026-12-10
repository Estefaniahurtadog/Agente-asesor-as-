> Convertido manualmente desde el Excel "info ia servicios (1).xlsx" (hojas: "Documentos",
> "Servicios"). Primera versión (v1): es un **índice de dónde vive la documentación/código
> fuente** de cada aplicación, no el contenido en sí. Varios enlaces son de SharePoint interno
> y requieren acceso de red corporativa; los enlaces largos con parámetros de tracking se
> simplificaron para legibilidad.
>
> Fuente: `originales/Diseño de Solución/Diseño de Solución/info ia servicios (1).xlsx`

# Catálogo de Documentos y Repositorios Fuente por Aplicación

Este catálogo es el punto de partida para ir trayendo documentación real de cada aplicación
hacia `conocimiento/<aplicacion>/`, siguiendo el mismo patrón ya usado con BankTrade (ver
`MANUAL_DE_USO.md`, sección 6 "Cómo agregar una aplicación nueva").

| Aplicación | Documento / artefacto | Tipo | Repositorio / ubicación | Estado |
| --- | --- | --- | --- | --- |
| FISA (Seriva) | TI-Seriva-Arquitectura e Infraestructura de aplicaciones | Arquitectura e infraestructura | SharePoint (por confirmar) | Identificado |
| FISA (Seriva) | Repositorio git (Renta Fija DDL) | Repo | https://github.com/bocc-principal/FISA_Database_SERIVANETBO_TV | — |
| FISA (Seriva) | Repositorio git (Divisas DDL) | Repo | https://github.com/bocc-principal/FISA_Database_13 | — |
| FISA (Seriva) | TI-098-FISA | Info general | SharePoint (Tecnología - Desarrollo UN Tesorería y Crédito) | — |
| Extracto | Extracto Único | Documentación técnica | SharePoint (dvte-geati / TICHA 1) | Identificado |
| Extracto | Extracto Único (IaC) | Repo | https://github.com/bocc-principal/Infra_ExtractoUnico_IaC | Identificado |
| CRM (Occicliente) | Diseños y desarrollos | Diseños detallados y artefactos de desarrollo | SharePoint (Biblioteca de Aplicaciones / 085-Occicliente / 2. DyD); copia local en `originales/crm/085-Occicliente/` | 17 diseños DOCX convertidos a Markdown en `conocimiento/crm/docs/disenos/`; diseño legado de migración WS-CRM también convertido |
| CRM (Occicliente) | Servicios expuestos y consumidos | Servicios Web, WSDL, XSD y documentos relacionados | SharePoint (Biblioteca de Aplicaciones / 085-Occicliente / 2. DyD / Servicios Web); copia local en `originales/crm/085-Occicliente/2. DyD/SW/` | WSDL/XSD de texto indexables; 20 `WSDL.docx` contienen objetos/imágenes sin texto extraíble |
| CRM (Occicliente) | Inventario de infraestructura y respaldos | Servidores por ambiente, bases de datos y políticas de backup | `originales/crm/bitacoras/1.InfoAplicacionesSoporteCBS.xlsx` | Convertido selectivamente a `conocimiento/crm/docs/bitacoras/Infraestructura_Servidores_BD_Backups_CRM.md`; Producción documentada, QA/DEV agrupados y BD QA no identificada |
| CRM (Occicliente) | Bitácora de procesos 2021 | Procesos programados e integraciones | `originales/crm/bitacoras/Bitacora - Occicliente 2021 5.xlsx` | Convertida a `conocimiento/crm/docs/bitacoras/Bitacora_CRM_2021.md`; validar vigencia |
| CRM (Occicliente) | Bitácora de procesos 2018 | Procesos e integraciones batch | `originales/crm/bitacoras/Bitacora-Occicliente_V2018 1 4 4.xls` | Convertida a `conocimiento/crm/docs/bitacoras/Bitacora_CRM_2018.md`; histórica, última modificación 2022 |
| Cartera y Sobregiro (SSPF) | Documentación técnica | Documentación técnica | SharePoint (personal) | Por completar |
| Cartera y Sobregiro (SSPF) | Repositorio backend | Repo | https://github.com/bocc-principal/SSPF_Lambda_Backend (rama develop) | Por completar |
| OnBase | Documentación técnica de OnBase | Documentación técnica | SharePoint (Tecnología - Desarrollo UN Tesorería y Crédito / TI-088-ONBASE) | Por completar |
| Portafolio Aliado | APIs / documentación | APIs y documentación | Atlassian (pendiente compartir, todo está en ADL) | Identificado |
| CRCC | Documentación técnica de CRCC | Documentación técnica | Pendiente | Por completar |
| CRCC | Listado de reportes (usados/no usados) | Reportes | Listado de reportes.docx | Por completar |
| CRCC | Integración con CDATOS | Integración | asesoria CDATOS y CRCC.docx | Por completar |
| TEYCO | Documentos de diseño funcional | Diseño funcional | SharePoint (TICHA 186) | Identificado |
| TEYCO | Documentos de diseño detallado | Diseño detallado | SharePoint (TICHA 186) | Identificado |
| AGE (Grandes Exposiciones) | Repositorios frontend y backend | Código fuente | GitHub (pendiente lista exacta de repos) | Identificado |
| AGE (Grandes Exposiciones) | Artefactos técnicos: Glue, Step Functions, Lambda, API Gateway, Cognito, PostgreSQL | Artefactos técnicos | SharePoint (personal) | Identificado |
| Banktrade | Banktrade Database 3.doc | Documento de proveedor | Ya incorporado en `conocimiento/banktrade/` | Convertido |
| Banktrade | CONSULTAS BD 5.xlsx | Info usada por el banco | Pendiente de incorporar | Pendiente |
| Banktrade | Diccionario campos OCCID.xlsx | Info usada por el banco | Pendiente de incorporar | Pendiente |
| Banktrade | DataModel_v12_Banktrade (1).xlsx | Info usada por el banco | Pendiente de incorporar | Pendiente |

## Servicios expuestos (hoja "Servicios")

Para Banktrade, esta hoja solo replica los mismos WSDL/XSD que ya están documentados en
`conocimiento/banktrade/Banktrade Servicios/Catalogo_Servicios_Banktrade.md`, por lo que no se
duplica aquí. Para el resto de aplicaciones (CRM, Extracto, TEYCO, AGE, Portafolio Aliado) la
hoja "Integración" del [Mapa_Aplicaciones_Tecnologias.md](./Mapa_Aplicaciones_Tecnologias.md)
indica que exponen/consumen "Servicios web (WS, APIs)", pero aún no hay WSDL/Swagger
incorporados a este repositorio. Para CRM, los WSDL/XSD y documentos de servicios descargados se
encuentran en `originales/crm/085-Occicliente/2. DyD/SW/` y se
indexan desde la copia local. Para las demás aplicaciones, queda pendiente solicitar los
artefactos al analista/desarrollador responsable.

## Siguiente paso recomendado

Para cada fila con Estado "Por completar" o "Pendiente": solicitar el documento al
analista/desarrollador responsable, colocarlo en `originales/<aplicacion>/`, convertirlo a
Markdown/CSV en `conocimiento/<aplicacion>/docs/` y actualizar el Estado en esta tabla.
