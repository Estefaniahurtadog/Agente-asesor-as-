> Convertido manualmente desde el Excel "info ia servicios (1).xlsx" (hojas: Info aplicaciones,
> Clasificación, Mapa tecnologias, Integración). Revisar y validar con el analista/desarrollador
> de cada aplicación: esta es una **primera versión (v1)** del inventario; las tecnologías
> listadas pueden aumentar o corregirse a medida que se confirme información adicional.
>
> Fuente: `originales/Diseño de Solución/Diseño de Solución/info ia servicios (1).xlsx`

# Mapa de Aplicaciones y Tecnologías (Diseño de Solución)

Este documento es el **índice maestro** que relaciona cada aplicación del banco con las
tecnologías que utiliza. Es la base para que el agente identifique si una consulta debe
resolverse con **conocimiento de aplicación** (`conocimiento/<aplicacion>/`) o con
**conocimiento de tecnología** (`conocimiento/tecnologias/<tecnologia>/`), o con una
combinación de ambos.

## 1. Aplicaciones y tecnologías identificadas

| # | Aplicación | Tecnologías identificadas |
| --- | --- | --- |
| 1 | FISA (Seriva) | .NET |
| 2 | Extracto | .NET, Python, React, AWS |
| 3 | CRM (Occicliente) | Oracle PeopleSoft, PeopleCode, PeopleTools, Oracle Database, WebLogic, Tuxedo |
| 4 | Cartera y Sobregiro (SSPF) | Node.js, AWS Lambda |
| 5 | OnBase | .NET Framework, ASP.NET, IIS, Windows Server, SQL Server |
| 6 | Portafolio Aliado | Node.js |
| 7 | CRCC | .NET 1.1 |
| 8 | TEYCO | Python 3.13, AWS Lambda, API Gateway |
| 9 | AGE (Grandes Exposiciones) | Angular, HTML, CSS, TypeScript, AWS Lambda, Node.js, Step Functions, API Gateway, Glue, PySpark, PostgreSQL, RDS/Aurora PostgreSQL, CloudFront, Cognito, S3, SNS |
| 10 | ITF | Azure Functions, TypeScript, Blob Storage, Key Vault |
| 11 | Banktrade | COBOL/sistema propietario COMEX, SOAP/XML (webservices), Oracle, IBM WebSphere Message Broker (WMB/ESB), MQ |

> Nota: Banktrade no aparece en la hoja "Info aplicaciones" del Excel (esa hoja se centra en
> las aplicaciones nuevas mapeadas por el equipo de IA), pero sí tiene documentación propia y
> extensa en `conocimiento/banktrade/`. Se incluye aquí para que el mapa quede completo.

## 2. Familias tecnológicas transversales (hoja "Clasificación")

| Familia | Tecnología / producto | Variante o componente | Aplicaciones que la usan |
| --- | --- | --- | --- |
| Oracle | PeopleSoft | PeopleCode, PeopleTools | CRM |
| Oracle | Oracle Database | Base de datos | CRM, FISA, Banktrade |
| Oracle | Oracle Middleware | WebLogic, Tuxedo | CRM |
| Microsoft | .NET | .NET, .NET Framework, ASP.NET, .NET 1.1 | FISA, OnBase, CRCC |
| AWS | Servicios cloud | Lambda, API Gateway, Glue, Step Functions, S3, CloudFront, Cognito, SNS | Extracto, TEYCO, AGE, Cartera y Sobregiro |
| Python | Python | Python 3.13, PySpark | Extracto, TEYCO, AGE |
| JavaScript | Node.js | Backend | Cartera y Sobregiro, Portafolio Aliado, AGE |
| Frontend | React | React | Extracto |
| Frontend | Angular | Angular, TypeScript, HTML, CSS | AGE |
| Base de datos | PostgreSQL | RDS, Aurora PostgreSQL | AGE |
| Base de datos | SQL Server | SQL Server | OnBase |
| Microsoft Azure | Azure Functions | IaC en JSON, .NET, base de datos/catálogo | ITF |

## 3. Priorización de tecnologías para el agente IA (hoja "Mapa tecnologias")

| Tecnología | Aplicaciones que la usan | Prioridad IA |
| --- | --- | --- |
| AWS Lambda | SSPF (Cartera y Sobregiro), TEYCO, AGE | Crítico |
| Azure Functions | ITF | Crítico |
| Oracle Database | CRM, FISA, Banktrade | Crítico |
| Node.js | SSPF, Portafolio Aliado, AGE | Alto |
| TypeScript | ITF, AGE | Alto |
| Python | Extracto, TEYCO | Alto |
| .NET | FISA, Extracto | Alto |
| .NET Framework | OnBase | Alto |
| .NET 1.1 | CRCC | Alto |
| PostgreSQL | AGE | Alto |
| PeopleSoft | CRM | Alto |
| PeopleCode | CRM | Alto |
| SOAP | SSPF (consumo), Banktrade (expone servicios) | Alto |
| React | Extracto | Medio |
| Angular | AGE | Medio |
| WebLogic | CRM | Medio |
| Tuxedo | CRM | Medio |
| API Gateway | TEYCO, AGE | Medio |
| Step Functions | AGE | Medio |
| PySpark | AGE | Medio |
| Glue | AGE | Medio |
| Cognito | AGE | Medio |
| CloudFront | AGE | Medio |
| S3 | AGE | Medio |
| SNS | AGE | Medio |

> "Prioridad IA" refleja qué tan crítico es tener bien documentada esa tecnología para que el
> agente pueda responder consultas de soporte/ingeniería con precisión (no es una medida de
> criticidad de negocio de la aplicación en sí).

## 4. Componentes e integración transversal (hoja "Integración")

| Familia | Tecnología / producto | Variante o componente | Aplicaciones |
| --- | --- | --- | --- |
| Integración de datos | ETL | ETL, AWS Glue | FISA, AGE |
| Replicación de datos | Oracle GoldenGate | Oracle OGG | FISA |
| Transferencia de archivos | GoAnywhere | Carga segura de planillas y facturas | TEYCO |
| Transferencia de archivos | WS_FTP | Monitor | FISA |
| Integración | Servicios web | WS, APIs | CRM, Extracto, TEYCO, AGE, Portafolio Aliado |
| Integración | Archivos | Archivo plano, CSV | FISA, AGE |
| Integración | XML | DAPI/XML | FISA |

## 5. Cómo usar este mapa

- Si una pregunta menciona una **aplicación concreta** (ej. "¿Qué hace AGE?", "¿Qué base de
  datos usa OnBase?") → buscar primero en `conocimiento/<aplicacion>/`.
- Si una pregunta es sobre una **tecnología en general** (ej. "¿Cómo se maneja la seguridad en
  AWS Lambda?", "¿Qué es Azure Functions?") → buscar en `conocimiento/tecnologias/<tecnologia>/`.
- Si la pregunta cruza ambos (ej. "¿Cómo implementa AGE el procesamiento ETL con Glue?") → se
  debe combinar el conocimiento de aplicación (AGE) con el de tecnología (AWS Glue/PySpark),
  citando ambas fuentes.
- Para detalle de dominios funcionales, entidades de negocio y artefactos técnicos específicos
  por tecnología, ver [Mapa_Conocimiento_Dominios_Entidades.csv](./Mapa_Conocimiento_Dominios_Entidades.csv),
  [Mapa_Artefactos_Tecnicos.csv](./Mapa_Artefactos_Tecnicos.csv) e
  [Inventario_Repositorios_Artefactos_Codigo.csv](./Inventario_Repositorios_Artefactos_Codigo.csv).
