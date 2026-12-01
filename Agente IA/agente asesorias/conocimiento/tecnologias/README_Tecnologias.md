# Conocimiento Técnico Transversal por Tecnología

Esta carpeta contiene conocimiento **independiente de una aplicación específica**: qué es cada
tecnología, cómo se usa típicamente, qué aplicaciones del banco la usan hoy, y qué artefactos
técnicos estándar se esperan al documentarla. Es el complemento del conocimiento "por
aplicación" que vive en `conocimiento/<aplicacion>/` (ej. `conocimiento/banktrade/`).

Ver también `conocimiento/mapa_tecnologico/docs/Mapa_Aplicaciones_Tecnologias.md` para el
cruce completo aplicación ↔ tecnología.

> **Estado general: v1 (primera versión)**. La información fue redactada combinando
> conocimiento técnico general con el inventario real extraído del Excel "info ia servicios"
> y la documentación existente de BankTrade. Todas las tecnologías y su alcance pueden
> aumentar o corregirse según lo confirme el analista o desarrollador dueño de cada aplicación.

## Tecnologías documentadas

| Carpeta | Tecnología |
| --- | --- |
| [dotnet/](./dotnet/docs/Conocimiento_Tecnico_DotNet.md) | .NET (Framework, 1.1, moderno) |
| [java/](./java/docs/Conocimiento_Tecnico_Java.md) | Java (hoy, principalmente como runtime de middleware) |
| [webservices-soa/](./webservices-soa/docs/Conocimiento_Tecnico_SOAP_Webservices.md) | Webservices SOAP / WSDL / SOA |
| [nodejs-typescript/](./nodejs-typescript/docs/Conocimiento_Tecnico_NodeJS_TypeScript.md) | Node.js y TypeScript |
| [azure-functions/](./azure-functions/docs/Conocimiento_Tecnico_Azure_Functions.md) | Azure Functions |
| [aws/](./aws/docs/Conocimiento_Tecnico_AWS.md) | AWS (Lambda, Step Functions, Glue, S3, Cognito, SNS, CloudFront) |
| [websphere-message-broker/](./websphere-message-broker/docs/Conocimiento_Tecnico_WebSphere_Message_Broker.md) | IBM WebSphere Message Broker (ESB) |
| [ibm-mq/](./ibm-mq/docs/Conocimiento_Tecnico_IBM_MQ.md) | IBM MQ |

## Cómo agregar una tecnología nueva

1. Crea `tecnologias/<tecnologia>/docs/`.
2. Redacta un documento con esta estructura: Qué es → Dónde se usa en el banco (aplicaciones
   reales) → Dominios/entidades conocidas → Artefactos técnicos estándar → Buenas prácticas →
   Estado y pendientes.
3. Actualiza esta tabla y, si aplica, `Mapa_Aplicaciones_Tecnologias.md`.
