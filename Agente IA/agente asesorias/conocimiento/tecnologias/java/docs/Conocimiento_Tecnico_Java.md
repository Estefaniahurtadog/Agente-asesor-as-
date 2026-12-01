> **Estado: v1 (borrador inicial)**. En el inventario real revisado (Excel "info ia servicios"),
> **no se identificó ninguna aplicación que use Java como lenguaje de aplicación propio**; el
> único punto confirmado donde aparece Java es como **runtime de middleware** (WebLogic, WMB,
> cliente MQ) en BankTrade. Este documento se incluye porque fue solicitado explícitamente y
> porque sustenta tecnologías de integración ya documentadas. Debe ampliarse apenas se
> identifique una aplicación Java de negocio (microservicios, Spring Boot, etc.).

# Conocimiento Técnico: Java

## 1. Qué es

Java es un lenguaje de programación multiplataforma, ampliamente usado para aplicaciones
empresariales (backends, servicios, middleware). En el ecosistema de Banco de Occidente, hoy
se identifica principalmente como el **runtime que sostiene productos de middleware de
terceros** (Oracle WebLogic, IBM WebSphere Message Broker), no como lenguaje de desarrollo de
aplicaciones de negocio propias.

## 2. Dónde se usa en Banco de Occidente

| Aplicación / componente | Uso de Java | Detalle |
| --- | --- | --- |
| BankTrade — front Webprinting/AlertU/BT Imaging/UC HTML | Java 11 | Corre sobre **Oracle WebLogic 14 + IIS 10** en Windows Server |
| BankTrade — core (AIX) | Java 11 | Parte del stack **MQ Client 9.1 + Oracle Client 19 + Java 11** en AIX 7.2 (PowerVM) |
| CRM (Occicliente) | Java (vía Oracle Middleware) | Oracle **WebLogic** y **Tuxedo** como middleware de PeopleSoft |
| ESB corporativo (ver [websphere-message-broker](../../websphere-message-broker/docs/Conocimiento_Tecnico_WebSphere_Message_Broker.md)) | Java | WMB usa nodos de cómputo que soportan Java/ESQL para transformaciones de mensajes |

## 3. Qué falta validar

- Confirmar si alguna aplicación nueva (AGE, ITF, TEYCO, Extracto, Cartera y Sobregiro) tiene
  componentes backend en Java puro — **en el inventario v1 no aparece ninguna**, los backends
  identificados son Node.js, Python, .NET y Azure Functions (TypeScript).
- Si se identifica una aplicación Java de negocio, documentar aquí: framework (Spring, Java EE),
  versión del JDK, contenedor de despliegue, y actualizar
  [Mapa_Aplicaciones_Tecnologias.md](../../../mapa_tecnologico/docs/Mapa_Aplicaciones_Tecnologias.md).

## 4. Artefactos técnicos estándar (middleware Java)

- Configuración de **WebLogic** (dominios, data sources, deployments)
- Nodos de cómputo **ESQL/Java** en WebSphere Message Broker
- Clientes **MQ** (colas, canales) usados desde procesos Java/AIX

## 5. Estado y pendientes

Documento mínimo (v1). Ampliar en cuanto se reciba información de un desarrollador/analista
sobre aplicaciones Java de negocio, si existen.
