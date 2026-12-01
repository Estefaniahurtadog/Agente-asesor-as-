> **Estado: v1 (borrador inicial)**. Basado en `conocimiento/banktrade/Infraestructura_Banktrade.md`
> y en los diseños de servicio de BankTrade. Sujeto a ampliación.

# Conocimiento Técnico: IBM MQ

## 1. Qué es

IBM MQ es el software de **mensajería asíncrona** (colas de mensajes) que transporta las
peticiones/respuestas entre el ESB (WebSphere Message Broker) y el core de BankTrade. Garantiza
entrega confiable de mensajes entre sistemas que no se comunican de forma síncrona/directa.

## 2. Dónde se usa en Banco de Occidente

| Componente | Detalle |
| --- | --- |
| Core BankTrade (AIX 7.2, servidores `ADBOG03E`, `ATBOG030D`, `ATBOG031E`, `APBOG141A`, `APBOG142B`) | Stack **MQ Client 9.1 + Oracle Client 19 + Java 11** — el MQ Client es la capa que recibe/envía mensajes hacia/desde el ESB |

> Es la **única aplicación con uso de IBM MQ confirmado** en el inventario actual. No se
> identificó MQ en las aplicaciones nuevas (FISA, Extracto, CRM, Cartera y Sobregiro, OnBase,
> Portafolio Aliado, CRCC, TEYCO, AGE, ITF), que usan colas/eventos cloud (SNS, Step Functions)
> en su lugar cuando necesitan mensajería asíncrona.

## 3. Rol en el flujo de integración de BankTrade

MQ es el **transporte** entre el flujo WMB (`_FMG`) y el core de BankTrade:

1. El flujo WMB arma el mensaje de petición para BankTrade en **formato XML**.
2. Se envía al flujo `IntegracionBankTrade`, que transforma el mensaje a **formato MRM** y lo
   publica en la cola MQ correspondiente.
3. El core de BankTrade (AIX, vía MQ Client) consume el mensaje, lo procesa en su lógica interna
   (COBOL/sistema propietario) y publica la respuesta de vuelta por MQ.
4. El flujo WMB recibe la respuesta y la transforma de regreso al formato esperado por el
   consumidor original.

Ver también [Conocimiento_Tecnico_WebSphere_Message_Broker.md](../../websphere-message-broker/docs/Conocimiento_Tecnico_WebSphere_Message_Broker.md).

## 4. Artefactos técnicos estándar

- Definición de **colas** (queues) y **canales** (channels) de MQ
- Formato de mensaje **MRM** (Message Repository Manager, propio de WMB/MQ)
- Configuración de **MQ Client** en los servidores AIX del core

## 5. Buenas prácticas y consideraciones clave

- Si la pregunta es "¿por qué no responde BankTrade?" o "¿qué pasa si se cae la comunicación
  con BankTrade?", la causa raíz suele estar en esta capa MQ (cola llena, canal caído, cliente
  MQ sin conexión) — el mensaje de error estándar generado por el flujo WMB en ese caso es
  `RtaCod=9999` / `RtaMnsje="No existe comunicación con BankTrade"`.
- No confundir el **MQ Client** (en el servidor AIX del core) con el **servidor/gestor de colas
  MQ** en sí — la documentación actual no especifica en qué servidor corre el queue manager
  central, **pendiente de confirmar**.

## 6. Estado y pendientes

- Falta confirmar dónde corre el **queue manager** (gestor de colas) central y su configuración
  de alta disponibilidad.
- Falta confirmar si existe monitoreo/alertamiento específico sobre las colas MQ de BankTrade.
