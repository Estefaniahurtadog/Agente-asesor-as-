> **Estado: v1 (borrador inicial)**. Basado en los diseños de servicio ya documentados de
> BankTrade (`conocimiento/banktrade/docs/Diseno_Servicio_*.md`) y en la infraestructura
> descrita en `conocimiento/banktrade/Infraestructura_Banktrade.md`. Sujeto a ampliación.

# Conocimiento Técnico: IBM WebSphere Message Broker (WMB / ESB)

## 1. Qué es

IBM WebSphere Message Broker (WMB) es la **solución middleware/ESB (Enterprise Service Bus)**
que usa Banco de Occidente para integrar sistemas heterogéneos: recibe peticiones de
consumidores (vía SOAP/HTTP), las transforma a un formato canónico interno, las enruta al
sistema destino (ej. BankTrade vía MQ) y transforma la respuesta de vuelta al formato que
espera el consumidor.

## 2. Dónde se usa en Banco de Occidente

Hoy el único uso documentado en este repositorio es como **ESB corporativo para los servicios
de BankTrade**, implementando operaciones como:

- `notificarNegociacionDivisas` (ver [Diseno_Servicio_NotificarNegociacionDivisas_Parte1.md](../../../banktrade/docs/Diseno_Servicio_NotificarNegociacionDivisas_Parte1.md) y Parte2)
- Flujos equivalentes para los otros 4 servicios SOAP expuestos por BankTrade (ver
  [Catalogo_Servicios_Banktrade.md](../../../banktrade/Banktrade%20Servicios/Catalogo_Servicios_Banktrade.md))

En la infraestructura física, el **front Java/WebLogic** de BankTrade
(Webprinting/AlertU/BT Imaging/UC HTML) corre sobre **Oracle WebLogic 14 + IIS 10 + Java 11**
en Windows Server — ver [Conocimiento_Tecnico_Java.md](../../java/docs/Conocimiento_Tecnico_Java.md).

## 3. Patrón de integración estándar (flujo WMB)

Cada operación de negocio se implementa típicamente con **dos componentes WMB**:

1. **`<Operacion>_TRANS`**: expone el servicio al consumidor externo (dominio SOAP/XML),
   transforma el mensaje de entrada a formato canónico.
2. **`<Operacion>_FMG`** (subflujo): realiza las transformaciones/enriquecimientos de negocio y
   genera el mensaje en el formato que entiende el sistema destino (ej. BankTrade).

Componentes genéricos que participan en **todos** los flujos:

- **ManejoMonitoreo**: registra en BD los mensajes de error que se produzcan en los flujos.
- **Auditoría**: registra en BD los mensajes de auditoría de cada transacción.

## 4. Artefactos técnicos estándar

- Flujo de mensaje (`_TRANS`, componente *Interface* que expone el ESB)
- Subflujo (`_FMG`, componente *Subflujo* con la lógica de transformación)
- Nodos de cómputo ESQL/Java (transformación de mensajes)
- Mapas de transformación (archivos de mapeo XLS, ej. "Mapeo Notificacion Negociacion Divisas.xls")

## 5. Buenas prácticas y consideraciones clave

- Cualquier pregunta sobre "cómo le llega una petición a BankTrade" o "qué pasa si BankTrade no
  responde" debe resolverse con este documento, combinado con
  [Conocimiento_Tecnico_SOAP_Webservices.md](../../webservices-soa/docs/Conocimiento_Tecnico_SOAP_Webservices.md)
  y [Conocimiento_Tecnico_IBM_MQ.md](../../ibm-mq/docs/Conocimiento_Tecnico_IBM_MQ.md).
- El manejo de errores en BankTrade sigue una convención fija: campo `RtaCod` (código) y
  `RtaMnsje` (mensaje), ej. `RtaCod=9999` + "No existe comunicación con BankTrade".

## 6. Estado y pendientes

- Falta confirmar si WMB se usa como ESB de alguna otra aplicación además de BankTrade (CRM,
  Extracto, TEYCO, AGE y Portafolio Aliado también exponen/consumen "Servicios web" según el
  mapa de integración, pero no se ha confirmado si pasan por este mismo ESB).
