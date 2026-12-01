> **Estado: v1 (borrador inicial)**. Primera versión del conocimiento técnico de Node.js y
> TypeScript en Banco de Occidente, con base en el inventario real de aplicaciones y
> repositorios revisados. Sujeto a ampliación.

# Conocimiento Técnico: Node.js y TypeScript

## 1. Qué es

- **Node.js**: entorno de ejecución de JavaScript del lado del servidor, usado para construir
  APIs y funciones backend (incluye funciones AWS Lambda escritas en `.js`).
- **TypeScript**: superset de JavaScript con tipado estático, usado tanto en frontend
  (Angular) como en backend/funciones serverless (Azure Functions).

## 2. Dónde se usa en Banco de Occidente

| Aplicación | Uso | Detalle |
| --- | --- | --- |
| Cartera y Sobregiro (SSPF) | Node.js | Backend de AWS Lambda escrito en `.js` (ver repositorio `SSPF_Lambda_Backend`) |
| Portafolio Aliado | Node.js | Backend (documentación pendiente, todo en Atlassian/ADL) |
| AGE (Grandes Exposiciones) | Node.js + TypeScript | Backend Node.js + frontend Angular/TypeScript |
| ITF | TypeScript | Azure Functions escritas en `.ts` (ej. `function-decrypted-blob/index.ts`) |

## 3. Ejemplos reales de artefactos (repositorios)

Tomado de `conocimiento/mapa_tecnologico/docs/Inventario_Repositorios_Artefactos_Codigo.csv`:

- **Cartera y Sobregiro** (`SSPF_Lambda_Backend`): módulos por dominio como
  `sspf-lambda-adapter` (adaptador REST→SOAP), `sspf-lambda-auth`/`authadmin` (gestión de
  usuarios/roles/permisos sobre DynamoDB), `sspf-lambda-catalogs` (CRUD de catálogos),
  `sspf-lambda-creditproject` (consulta de proyectos de crédito y garantías).
- **ITF** (`IFT_APORTES_Encrypting_Back`, `IFT_APORTES_Processing_Back`, etc.): funciones
  TypeScript para cifrado/descifrado PGP de archivos de proveedores y procesamiento de
  archivos (ver también el documento de Azure Functions).

## 4. Dominios funcionales y entidades conocidas (Cartera y Sobregiro / SSPF en Node.js)

| Dominio | Entidad | Capacidad |
| --- | --- | --- |
| Seguridad e Identidades | USER, ROLE, PERMISSION, TOKEN | Gestión de usuarios, roles, permisos, OAuth/JWT |
| Gestión de Proyectos | PROJECT, MEMBER, CREDIT | Crear/actualizar/consultar/desactivar proyectos, miembros, créditos asociados |
| Notificaciones | NOTIFICATION, NOTIFICATION_COMMENT | Programar, reprogramar, comentar y alertar vencimientos |
| Catálogos | CATALOG | CRUD de catálogos |
| Crédito / Crédito y Garantías | OBLIGATION, CREDIT_PROJECT, GUARANTOR | Consulta de obligaciones, proyectos de crédito y garantías |
| Productos Financieros | LOAN, PRODUCT | Consulta de préstamos y productos |
| Gestión Organizacional | EMPLOYEE, MANAGER | Consulta de funcionario/manager |
| Integraciones | SOAP SERVICE | Consumo de servicios SOAP (adaptador REST→SOAP) |

## 5. Buenas prácticas y consideraciones clave

- En Cartera y Sobregiro, las funciones Lambda en Node.js usan **DynamoDB** como base de datos
  (no relacional) y **JWT/OAuth** para autorización, con federación hacia **Azure AD**.
- En ITF, las funciones TypeScript manejan **cifrado/descifrado PGP** con llaves gestionadas en
  **Azure Key Vault** — ver el documento de Azure Functions para el detalle de esa integración.
- Al documentar un nuevo módulo Node.js/TypeScript, identificar: dominio funcional, entidad de
  negocio principal, capacidad (qué hace) y si integra con otro sistema (SOAP, BD, cola, etc.).

## 6. Estado y pendientes

- Falta documentación técnica formal de Portafolio Aliado (hoy solo en Atlassian/ADL).
- Falta mapear el detalle completo del repositorio de AGE (frontend Angular + backend Node.js).
