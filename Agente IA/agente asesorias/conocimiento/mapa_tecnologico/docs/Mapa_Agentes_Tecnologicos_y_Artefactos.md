> Convertido manualmente desde el Excel "info ia servicios (1).xlsx" (hojas: "mapa de agentes",
> "Artefacto Tecnicos doc"). Primera versión (v1), sujeta a ajuste.
>
> Fuente: `originales/Diseño de Solución/Diseño de Solución/info ia servicios (1).xlsx`

# Mapa de Agentes Tecnológicos y Artefactos Estándar

## 1. Agentes tecnológicos propuestos

El diseño original de la solución contempla, como visión a futuro, agentes especializados
por tecnología (en lugar de un único agente genérico). Hoy el agente de este repositorio
(`app_local/` + consulta vía Copilot) funciona como **un solo agente con conocimiento
segmentado por carpetas** (`conocimiento/<aplicacion>/` y `conocimiento/tecnologias/<tecnologia>/`),
que cumple el mismo propósito de forma más simple. Los agentes especializados originalmente
planteados eran:

- Agente AWS Lambda
- Agente Azure Functions
- Agente SOAP
- Agente Oracle
- Agente .NET
- Agente PeopleSoft

> Nota: si en el futuro se decide separar en agentes/índices independientes por tecnología
> (en vez de un único índice vectorial compartido), esta lista es el punto de partida.

## 2. Artefactos técnicos estándar por tecnología

Esta tabla define qué tipo de artefactos técnicos se esperan documentar/inventariar para cada
tecnología (código fuente, configuración, contratos de servicio, etc.). Sirve como checklist al
construir el conocimiento técnico de cada una.

| Tecnología | Artefactos técnicos estándar |
| --- | --- |
| AWS Lambda | Servicio de Negocio, Servicio de Integración, Servicio IAM, Componente de Seguridad, Regla de Negocio |
| Azure Functions | Azure Function, Blob Trigger, Servicio de Infraestructura, Configuración |
| SOAP | Contrato SOAP (WSDL), XSD, Adaptador SOAP |
| Oracle | Modelo de Datos, Diccionario de Datos, Consultas SQL |
| PeopleSoft | PeopleCode, Component Interface, Application Engine |
| .NET | Servicio de Negocio, API, Batch |
| Angular | Componentes, Servicios, Guards |
| React | Componentes, Hooks, Servicios |

## 3. Relación con la estructura de conocimiento

Cada tecnología de la tabla anterior tiene (o debería tener) una carpeta propia bajo
`conocimiento/tecnologias/<tecnologia>/docs/` con:

1. Qué es la tecnología y para qué se usa en el banco (resumen).
2. Qué aplicaciones la usan hoy (cruce con [Mapa_Aplicaciones_Tecnologias.md](./Mapa_Aplicaciones_Tecnologias.md)).
3. Artefactos técnicos estándar esperados (esta tabla).
4. Buenas prácticas / convenciones relevantes.
5. Estado de la documentación (v1, pendiente validar con analista o desarrollador dueño de la aplicación).
