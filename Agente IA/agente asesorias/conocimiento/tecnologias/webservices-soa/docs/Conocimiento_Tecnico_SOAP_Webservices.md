> **Estado: v1 (borrador inicial)**. Primera versión del conocimiento técnico de servicios web
> (SOAP/WSDL) y arquitectura orientada a servicios (SOA) en Banco de Occidente. Sujeto a
> ampliación con información del analista/desarrollador de cada aplicación.

# Conocimiento Técnico: Webservices / SOA (SOAP, WSDL)

## 1. Qué es

SOAP (Simple Object Access Protocol) es un protocolo de mensajería basado en XML para exponer
y consumir servicios web, típicamente descritos mediante un contrato **WSDL** (Web Services
Description Language) y validados con esquemas **XSD**. Es la tecnología de integración más
madura y extendida en el banco para comunicar sistemas legacy (como BankTrade) con el resto de
aplicaciones a través del ESB corporativo.

## 2. Dónde se usa en Banco de Occidente

| Aplicación | Rol | Detalle |
| --- | --- | --- |
| BankTrade | **Expone** 5 webservices SOAP | `ConsultaClienteYContactos`, `ConsultaTitularidad`, `DebitoCreditoCuentaPorComex`, `NotificacionCumpNegocDivisas`, `ReversoTransaccion`. Ver [Catalogo_Servicios_Banktrade.md](../../../banktrade/Banktrade%20Servicios/Catalogo_Servicios_Banktrade.md) |
| Cartera y Sobregiro (SSPF) | **Consume** SOAP | Tiene un adaptador REST→SOAP (`sspf-lambda-adapter`) y un contrato `ConsultaPrestamos.wsdl` para consultar préstamos |
| CRM, Extracto, TEYCO, AGE, Portafolio Aliado | Integración vía "Servicios web (WS, APIs)" | Confirmado en la hoja "Integración" del mapa tecnológico, sin WSDL/Swagger aún incorporados a este repositorio |

## 3. Arquitectura de integración (caso BankTrade)

Los servicios SOAP de BankTrade **no se consumen directamente**: se exponen a través de un
flujo de integración sobre **IBM WebSphere Message Broker (WMB)**, que transforma el mensaje
SOAP/XML de entrada a un formato canónico, lo traduce al formato plano/MQ que entiende el core
de BankTrade, y devuelve la respuesta por el mismo camino. Ver
[Conocimiento_Tecnico_WebSphere_Message_Broker.md](../../websphere-message-broker/docs/Conocimiento_Tecnico_WebSphere_Message_Broker.md)
y los diseños de servicio en `conocimiento/banktrade/docs/Diseno_Servicio_*.md`.

Patrón típico de flujo (ej. `notificarNegociacionDivisas`):

1. Consumidor (ej. SERIVA/FISA) envía la petición SOAP/XML al ESB.
2. Flujo `_TRANS` transforma el mensaje a formato canónico.
3. Subflujo `_FMG` arma la petición en el formato que espera BankTrade.
4. Se envía por MQ al core de BankTrade (AIX).
5. La respuesta regresa por el mismo camino hasta el consumidor.

## 4. Dominios funcionales y entidades conocidas

| Aplicación | Dominio | Entidad | Capacidad |
| --- | --- | --- | --- |
| Banktrade | Clientes | CLIENTE | Consulta de cliente y contactos |
| Banktrade | Titularidad | TITULARIDAD | Consulta de titularidad |
| Banktrade | Cuenta | CUENTA | Débito y crédito de cuentas |
| Banktrade | Divisas | NEGOCIO_DIVISAS | Notificación de cumplimiento |
| Banktrade | Transacciones | TRANSACCION | Reverso de transacciones |
| Cartera y Sobregiro | Productos Financieros | PRESTAMO | Consulta de préstamos |

## 5. Artefactos técnicos estándar

- **Contrato SOAP** (archivo `.wsdl`)
- **XSD** (esquema de validación de los mensajes)
- **Adaptador SOAP** (p. ej. capa REST→SOAP como `sspf-lambda-adapter` en Cartera y Sobregiro)

## 6. Buenas prácticas y consideraciones clave

- Siempre que una pregunta sea sobre "qué servicios expone/consume X aplicación", cruzar este
  documento (conocimiento de tecnología SOAP) con el conocimiento de aplicación específico.
- Los contratos SOAP (WSDL/XSD) ya son texto plano: no requieren conversión, solo catalogación
  (como se hizo con `Catalogo_Servicios_Banktrade.md`).
- Documentar siempre el **mensaje de error/fault** de cada servicio (ej. BankTrade usa
  `RtaCod`/`RtaMnsje` como convención de error).

## 7. Estado y pendientes

- Falta incorporar WSDL/Swagger de CRM, Extracto, TEYCO, AGE y Portafolio Aliado.
- Falta el detalle completo del contrato `ConsultaPrestamos.wsdl` de Cartera y Sobregiro.
