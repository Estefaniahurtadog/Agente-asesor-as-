> **Estado: v1 (borrador inicial)**. Primera versión del conocimiento técnico de AWS en Banco de
> Occidente. Sujeto a ampliación con información del analista/desarrollador de cada aplicación.

# Conocimiento Técnico: AWS

## 1. Qué es

AWS (Amazon Web Services) es la nube pública usada por el banco para varias aplicaciones
modernas, principalmente mediante servicios **serverless** (Lambda, Step Functions, API
Gateway) y de datos (Glue, PostgreSQL/Aurora, S3).

## 2. Dónde se usa en Banco de Occidente

| Servicio AWS | Aplicaciones | Prioridad IA |
| --- | --- | --- |
| AWS Lambda | Cartera y Sobregiro (SSPF), TEYCO, AGE | Crítico |
| API Gateway | TEYCO, AGE | Medio |
| Step Functions | AGE | Medio |
| AWS Glue / PySpark | AGE | Medio |
| PostgreSQL (RDS / Aurora) | AGE | Alto |
| Cognito | AGE | Medio |
| S3 | AGE | Medio |
| CloudFront | AGE | Medio |
| SNS | AGE | Medio |

> Extracto también usa "AWS" de forma general (junto con .NET, Python, React), pero el inventario
> v1 no detalla qué servicios AWS específicos usa — **pendiente de confirmar**.

## 3. AWS Lambda — detalle por aplicación

### Cartera y Sobregiro (SSPF)
Ver el documento [Node.js/TypeScript](../../nodejs-typescript/docs/Conocimiento_Tecnico_NodeJS_TypeScript.md)
para el detalle de dominios/entidades (Seguridad, Proyectos, Notificaciones, Catálogos,
Crédito, Productos Financieros) — todas sus funciones Lambda están escritas en Node.js (`.js`).

### AGE (Grandes Exposiciones)
| Dominio | Entidad | Capacidad |
| --- | --- | --- |
| Grandes Exposiciones | CLIENTE | Consulta de clientes |
| Grandes Exposiciones | EXPOSICION | Seguimiento de exposición, persistencia en PostgreSQL |
| Orquestación (Step Functions) | PROCESO | Orquestación de procesos |
| Datos (Glue/PySpark) | DATASET | Procesamiento ETL y transformación de información |
| Seguridad (Cognito) | USER | Gestión de autenticación |
| Archivos (S3) | FILE | Almacenamiento de documentos |
| Notificaciones (SNS) | EVENTO | Publicación de eventos |
| Distribución (CloudFront) | CONTENIDO | Distribución de contenido web (frontend Angular) |

## 4. Artefactos técnicos estándar (AWS Lambda)

- **Servicio de Negocio** / **Servicio de Consulta** (ej. `createProject`, `getProject`)
- **Servicio de Integración** (ej. `getCustomerObligations`, consumo de servicios SOAP)
- **Servicio IAM** (ej. `createAuth`, `getAuth`, `deleteAuth`)
- **Componente de Seguridad** (ej. `authorizer` para autorización JWT, federación con Azure AD)
- **Regla de Negocio** (ej. reglas de notificación de vencimientos)
- **Servicio de Catálogo** (CRUD de catálogos paramétricos)

## 5. Buenas prácticas y consideraciones clave

- En Cartera y Sobregiro, la seguridad combina **JWT propio + federación con Azure AD**, un
  patrón híbrido AWS/Azure a tener en cuenta al documentar integraciones de identidad.
- AGE es la aplicación con el stack AWS más amplio y moderno (serverless + ETL + frontend en
  CloudFront), por lo que concentra la mayoría de "Prioridad IA: Medio/Alto" en servicios AWS
  secundarios (Glue, Step Functions, Cognito, S3, SNS, CloudFront).
- Cuando una pregunta mencione un servicio AWS específico sin indicar la aplicación, preguntar o
  inferir por contexto si se refiere a SSPF, TEYCO o AGE (son los tres consumidores conocidos).

## 6. Estado y pendientes

- Falta detallar qué servicios AWS usa exactamente Extracto.
- Falta documentación de TEYCO sobre su uso de API Gateway y AWS Lambda en Python.
