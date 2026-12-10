# Migracion de WS-CRM - Servidor XSTABOG15-142

> Conversion desde el documento legado `.doc` de SharePoint. El original permanece sin cambios.
> Fuente: archivo TI-CRM-CQ240719 de Migracion de WS-CRM en `originales/crm/085-Occicliente/2. DyD/`.

## CONTROL DE VERSIONES

| / VERSION | / FECHA | / MODIFICACIÓN | / RESPONSABLE | / DIVULGACIÓN/ REGLAMENTACIÓN |
| --- | --- | --- | --- | --- |
| 1.0 | Nov/24/2022 | Creación documento | Luis Fernando Larrahondo |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |

## APROBACIONES DEL COMITÉ DE DISEÑO DETALLADO

A continuación, se deben listar las personas que aprueban el diseño detallado del requerimiento para poder dar paso al desarrollo del mismo.

Comités de diseño:

Diseño detallado: Aprobaciones por COE (para el caso de servicios), director o coordinador, Infraestructura, Arquitectura, Seguridad de la Información en caso de que hayan participado en el requerimiento

| SECCIÓN | NOMBRE Y APELLIDO | CARGO Y ÁREA | FECHA DE APROBACIÓN |
| --- | --- | --- | --- |
| Diseño detallado | Edwin Blandon | Coordinador SAM |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

## TABLA DE CONTENIDO

Tabla de contenido

CONTROL DE VERSIONES	1

APROBACIONES DEL COMITÉ DE DISEÑO DETALLADO	1

TABLA DE CONTENIDO	2

INTRODUCCIÓN	4

1.	DESCRIPCIÓN	5

Servicio Consultar Detalle Crédito Personal.	5

Servicio Consultar Producto de Libranza y Vehículos	5

2.	DISEÑO DETALLADO	6

Proceso Consultar Detalle Crédito Personal.	6

2.1.	PROCESOS DE DEPURACIÓN	11

2.2.	COPIAS DE SEGURIDAD O BACKUP	12

3.	DESARROLLO DEL REQUERIMIENTO (Si aplica)	13

Proceso Consultar Detalle Crédito Personal.	13

3.1.	DETALLAR COMPONENTES ADICIONALES	14

3.2.	DETALLAR FUNCIONALIDADES	14

4.	ANEXOS	20

5.	VERIFICACIONES ADICIONALES	21

6.	CASOS DE PRUEBAS UNITARIAS	21

## INTRODUCCIÓN

Este documento tiene como objetivo representar la solución al requerimiento de manera detallada en una aplicación específica con sus dependencias, entradas y salidas. Así como los casos de pruebas unitarias realizadas en la solución.

NOTA: El desarrollo de cualquier solución de requerimiento debe seguir los estándares de desarrollo que define Arquitectura.

Link:http://wiki/svn/TI-%20Procesos%20y%20Metodologia/Manual%20Procesos%20de%20TI/Documentos/DS%20-%20Desarrollar%20e%20Implementar%20Productos/Plantillas/DS02%20-%20Dise%c3%b1ar%20requerimiento/TI%20-%20Plantilla%20Arquitectura%20e%20Infraestructura.dot

Objetivo

Actualmente se realiza la consulta desde Occicliente mediante el servidor de Integra, y ejecutando consulta a la base de datos de AC.   Esto porque se genera desde SISCAR un archivo que contiene la información necesaria desde una tabla.   En este mismo archivo de AC llega información de SIIF.  Para ello se debe realizar:

Se propone generar un servicio que se ejecute directamente en la base de datos de SISCAR, sin perder las características que tiene el servicio actual instalado en el servidor de integra.  Es decir que los valores de captura y de retorno sean idénticos a los generados en la actualidad.

Incluir:

Creación de procedimientos almacenados para ser ejecutados con los parámetros relacionados definidos.

## DESCRIPCIÓN

Descripción del requerimiento:

Descripción del incidente (IM) y/o problema (PM): (aplica sección 3 Desarrollo del requerimiento)

Descripción del problema:

El consumo de los servicios web (consulta de obtener información de Créditos desde SISCAR) se efectúa por medio del servidor de Integra, ya que es el que expone los servicios según la operación requerida y direcciona a los legados (AC).

#### Servicio Consultar Detalle Crédito.

Para la consulta del crédito personal, primero CRM envía el tipo de identificación, número de identificación, numero de crédito y línea crédito (resaltado en amarillo el dato obligatorio, los demás son opcionales) al servicio web y utiliza la operación que están expuesto en el servidor integra, el cual lo direcciona al AC, donde se carga las interfases de las carteras vigentes. Esta consulta devuelve la información requerida por CRM.

Causa del problema:

Estos servicios se migran con los lineamientos de arquitectura que se tiene definido para los servicios web. La propuesta de solución consiste en crear los servicios web en el Datapower y el Bus (ESB), que esta direccionado a la aplicación IBD – SAM, cuya utilidad es ejecutar procedimientos almacenados de base de datos por medio de un DataSource y va al legado SISCAR.

## DISEÑO DETALLADO

A continuación, se muestra la propuesta de solución para cada servicio web.

#### Proceso Consultar Detalle Crédito.

Para la consulta del crédito personal, primero CRM envía el tipo de identificación, número de identificación, numero de crédito y línea crédito (en formato XML) al servicio web (SISCAR_DETALLE_PRESTAMO) expuesto en el DataPower, el cual lo direcciona al ESB (bus) al servicio web (SISCAR_DETALLE_PRESTAMO) e invoca la Operación consultarPrestamo, que se encarga de realizar la transformación de los datos (XML a CDATA) y enviarlos hacia IBD/SAM (por medio del servicio web expuesto “/IntegracionBD/EjecucionProcedimientoBaseDatosService”) que realiza la consulta en SISCAR por medio de una conexión (DataSource) que requiere un usuario con su respectiva contraseña y un identificador de consulta (con sus respectivos parámetros), el cual esta direccionado a un proceso almacenado en la base de datos de SISCAR y este devuelve la información requerida por CRM para el crédito, la cual nuevamente viaja a través de IBD hacia el ESB que realiza la transformación de los datos CDATA a XML y finalmente se los entrega a CRM por medio del DataPower (Interno), a continuación se presenta el grafico del proceso

| 107-SISCAR | 107-SISCAR |
| --- | --- |
| Componente 1.. 1: | CARTERA.PKG_DETPREST_SISCAR |
| Tipo: | Procedimiento almacenado tipo SQL |
| Tipo de Cambio: | Creación |
| Descripción: | Procedimiento almacenado tipo SQL que retorna a partir del Tipo y número de identificación (Formato XML): / 1-Los créditos existentes en SISCAR en formato XML. / 2-Codigo Id del mensaje / 3-Mensaje de Ejecución |
| Modificación a Realizar: / Creación de procedimiento almacenado | Modificación a Realizar: / Creación de procedimiento almacenado |
| Parámetros de Entrada:  / Información XML entrada con la información necesaria para la ejecución y procesamiento de la información solicitada. / <![CDATA[<bocconsultaobligacionElement> /               <TIPOID></TIPOID>                                               Parámetro Opcional /               <IDCLIENTE></IDCLIENTE>                                   Parámetro Opcional /               <NROCREDITO>10041377</NROCREDITO>      Parámetro Obligatorio /               <LINEACREDITO>1</LINEACREDITO>                 Parámetro Opcional / </bocconsultaobligacionElement>]]> /  / NROCREDITO  Número del crédito u obligación                                        Parámetro Obligatorio / TIPOID  Código del tipo de identificación                                                   Parámetro Opcional /  / RC	Registro Civil / TI	Tarjeta Identidad / CC	Cedula ciudadanía / CE	Cedula Extranjería / NIT	Nit / CD	Carné Diplomático / FD	Fideicomiso / CEG	Tarj Seg Extr / PAS	Pasaporte / NEX	Nit Persona Extranjera / SES	Soc.Ext sin Nit /  / NUM_IDNumero de identificación del cliente a consultar               Parámetro Opcional  / NUM_PONumero de producto o línea de crédito                             Parámetro Opcional  / 1	ORDINARIA CALENDARIO / 2	ORDINARIA COMERCIAL / 3	LEY 617 SANEAMIENTO FISCAL / 4	CARTERA LEY 550 CALENDARIO / 5	CARTERA LEY 550 COMERCIAL / 6	FINAGRO RES.77/90 / 7	MICROCREDITO / 8	LIBRANZA / 9	ORDINARIA ALIANZA PORVENIR / 10	CARTAS DE CREDITO DEL INTERIOR M/L / 11	AVALES M/L / 12	GARANTIAS BANCARIAS CONTINGENTES / 13	ACEPTACIONES BANCARIAS ML. EN PLAZO / ************************************** / ************************************** / 100	ANTERIOR CREDITOS DE TESORERIA / 101	P ORDINARIA CALENDARIO / 103	CARTERA CUOTA FIJA COMERCIAL / 104	COMERCIAL UNIVERSIDAD GARANTIZADA / 109	EMPLEADOS - ORDINARIA ALIANZA PORVENIR / 119	P PYME ORDINARIA / 191	P LIBRE INVERSION TESORERIA | Parámetros de Entrada:  / Información XML entrada con la información necesaria para la ejecución y procesamiento de la información solicitada. / <![CDATA[<bocconsultaobligacionElement> /               <TIPOID></TIPOID>                                               Parámetro Opcional /               <IDCLIENTE></IDCLIENTE>                                   Parámetro Opcional /               <NROCREDITO>10041377</NROCREDITO>      Parámetro Obligatorio /               <LINEACREDITO>1</LINEACREDITO>                 Parámetro Opcional / </bocconsultaobligacionElement>]]> /  / NROCREDITO  Número del crédito u obligación                                        Parámetro Obligatorio / TIPOID  Código del tipo de identificación                                                   Parámetro Opcional /  / RC	Registro Civil / TI	Tarjeta Identidad / CC	Cedula ciudadanía / CE	Cedula Extranjería / NIT	Nit / CD	Carné Diplomático / FD	Fideicomiso / CEG	Tarj Seg Extr / PAS	Pasaporte / NEX	Nit Persona Extranjera / SES	Soc.Ext sin Nit /  / NUM_IDNumero de identificación del cliente a consultar               Parámetro Opcional  / NUM_PONumero de producto o línea de crédito                             Parámetro Opcional  / 1	ORDINARIA CALENDARIO / 2	ORDINARIA COMERCIAL / 3	LEY 617 SANEAMIENTO FISCAL / 4	CARTERA LEY 550 CALENDARIO / 5	CARTERA LEY 550 COMERCIAL / 6	FINAGRO RES.77/90 / 7	MICROCREDITO / 8	LIBRANZA / 9	ORDINARIA ALIANZA PORVENIR / 10	CARTAS DE CREDITO DEL INTERIOR M/L / 11	AVALES M/L / 12	GARANTIAS BANCARIAS CONTINGENTES / 13	ACEPTACIONES BANCARIAS ML. EN PLAZO / ************************************** / ************************************** / 100	ANTERIOR CREDITOS DE TESORERIA / 101	P ORDINARIA CALENDARIO / 103	CARTERA CUOTA FIJA COMERCIAL / 104	COMERCIAL UNIVERSIDAD GARANTIZADA / 109	EMPLEADOS - ORDINARIA ALIANZA PORVENIR / 119	P PYME ORDINARIA / 191	P LIBRE INVERSION TESORERIA |
| Parámetro de salida del Paquete CARTERA.PKG_DETPREST_SISCAR: / OUT OUTXML CLOB / CLOB = Objeto largo de caracteres que será el formato CDATA / Respuesta / <InfoCredito> / 	<tasaPactada>0</tasaPactada> / 	<fechaProximaExigibilidad>2020-11-25</fechaProximaExigibilidad> / 	<creditoRotativo>N</creditoRotativo> / 	<cuotaOtroGasto>0</cuotaOtroGasto> / 	<cupoDisponible>0</cupoDisponible> / 	<OCodigoOficina>1</OCodigoOficina> / 	<valorProxPago>1717801</valorProxPago> / 	<montoAprobado>10000000</montoAprobado> / 	<consecutivo>88849</consecutivo> / 	<ultimoCapital>0</ultimoCapital> / 	<cupo>0</cupo> / 	<titaTipoTasa>D</titaTipoTasa> / 	<fechaUltimoPago>2020-09-23</fechaUltimoPago> / 	<cuotaCapital>833000</cuotaCapital> / 	<diaCorte>0</diaCorte> / 	<tasaDia2Crc>0</tasaDia2Crc> / 	<hora>0</hora> / 	<tasaDia1Crc>0</tasaDia1Crc> / 	<ultimoIntMora>0</ultimoIntMora> / 	<saldoCapitalVigente>10000000</saldoCapitalVigente> / 	<modalidadPagoInteres>V</modalidadPagoInteres> / 	<valorUltimoPago>99200</valorUltimoPago> / 	<ultimoIntCte>0</ultimoIntCte> / 	<cuotaMora>297220</cuotaMora> / 	<creditoAlDia>N</creditoAlDia> / 	<fechaCredito>2020-09-23</fechaCredito> / 	<cuotaInteres>81046</cuotaInteres> / 	<cuotaSancionMora>506535</cuotaSancionMora> / 	<plazo>16</plazo> / 	<identificacion>00000071659526</identificacion> / 	<tasaInteresCorriente>9.72554</tasaInteresCorriente> / 	<fecProxCorte>19800101</fecProxCorte> / 	<ultPagoOtroGastoFng>0</ultPagoOtroGastoFng> / 	<valorPago>1717801</valorPago> / 	<licreCodigoLinea>1</licreCodigoLinea> / 	<ultimoSeguro>99200</ultimoSeguro> / 	<tipo>CC</tipo> / 	<fecha>2020-08-13</fecha> / 	<diasVencimiento>108</diasVencimiento> / 	<cuotaSeguro>0</cuotaSeguro> / 	<numeroCredito>10041377</numeroCredito> / 	<digitoVerificacionCredito>4</digitoVerificacionCredito> / 	<saldoCapitalVencido>833000</saldoCapitalVencido> / 	<diaPago>0</diaPago> / 	<fechaVencimiento>2022-01-19</fechaVencimiento> / 	<descripcion>ORDINARIA CALENDARIO</descripcion> / 	<tasaInteresMora>25.31</tasaInteresMora> / 	<nombre>aaaaaltnywqeaax aaaaaaaamugkaay aaaaaaandxjddhepedeihcocaujays</nombre> / 	<saldoTotal>10000000</saldoTotal> / 	<valorCuota>1717801</valorCuota> / </InfoCredito> /  / OUT OUTESTADOEJECUCION INTEGER   / Numero de código del estado del mensaje. / Respuesta    0 Exitoso / Respuesta > 0 Error de ejecución / OUT OUTMENSAJEEJECUCION CHAR(30) / Mensaje de estado del mensaje de acuerdo con el cogido de estado de mensaje / Respuesta    0 Mensaje “Exitoso” / Respuesta > 0 Mensaje ”Error de ejecución” / | Parámetro de salida del Paquete CARTERA.PKG_DETPREST_SISCAR: / OUT OUTXML CLOB / CLOB = Objeto largo de caracteres que será el formato CDATA / Respuesta / <InfoCredito> / 	<tasaPactada>0</tasaPactada> / 	<fechaProximaExigibilidad>2020-11-25</fechaProximaExigibilidad> / 	<creditoRotativo>N</creditoRotativo> / 	<cuotaOtroGasto>0</cuotaOtroGasto> / 	<cupoDisponible>0</cupoDisponible> / 	<OCodigoOficina>1</OCodigoOficina> / 	<valorProxPago>1717801</valorProxPago> / 	<montoAprobado>10000000</montoAprobado> / 	<consecutivo>88849</consecutivo> / 	<ultimoCapital>0</ultimoCapital> / 	<cupo>0</cupo> / 	<titaTipoTasa>D</titaTipoTasa> / 	<fechaUltimoPago>2020-09-23</fechaUltimoPago> / 	<cuotaCapital>833000</cuotaCapital> / 	<diaCorte>0</diaCorte> / 	<tasaDia2Crc>0</tasaDia2Crc> / 	<hora>0</hora> / 	<tasaDia1Crc>0</tasaDia1Crc> / 	<ultimoIntMora>0</ultimoIntMora> / 	<saldoCapitalVigente>10000000</saldoCapitalVigente> / 	<modalidadPagoInteres>V</modalidadPagoInteres> / 	<valorUltimoPago>99200</valorUltimoPago> / 	<ultimoIntCte>0</ultimoIntCte> / 	<cuotaMora>297220</cuotaMora> / 	<creditoAlDia>N</creditoAlDia> / 	<fechaCredito>2020-09-23</fechaCredito> / 	<cuotaInteres>81046</cuotaInteres> / 	<cuotaSancionMora>506535</cuotaSancionMora> / 	<plazo>16</plazo> / 	<identificacion>00000071659526</identificacion> / 	<tasaInteresCorriente>9.72554</tasaInteresCorriente> / 	<fecProxCorte>19800101</fecProxCorte> / 	<ultPagoOtroGastoFng>0</ultPagoOtroGastoFng> / 	<valorPago>1717801</valorPago> / 	<licreCodigoLinea>1</licreCodigoLinea> / 	<ultimoSeguro>99200</ultimoSeguro> / 	<tipo>CC</tipo> / 	<fecha>2020-08-13</fecha> / 	<diasVencimiento>108</diasVencimiento> / 	<cuotaSeguro>0</cuotaSeguro> / 	<numeroCredito>10041377</numeroCredito> / 	<digitoVerificacionCredito>4</digitoVerificacionCredito> / 	<saldoCapitalVencido>833000</saldoCapitalVencido> / 	<diaPago>0</diaPago> / 	<fechaVencimiento>2022-01-19</fechaVencimiento> / 	<descripcion>ORDINARIA CALENDARIO</descripcion> / 	<tasaInteresMora>25.31</tasaInteresMora> / 	<nombre>aaaaaltnywqeaax aaaaaaaamugkaay aaaaaaandxjddhepedeihcocaujays</nombre> / 	<saldoTotal>10000000</saldoTotal> / 	<valorCuota>1717801</valorCuota> / </InfoCredito> /  / OUT OUTESTADOEJECUCION INTEGER   / Numero de código del estado del mensaje. / Respuesta    0 Exitoso / Respuesta > 0 Error de ejecución / OUT OUTMENSAJEEJECUCION CHAR(30) / Mensaje de estado del mensaje de acuerdo con el cogido de estado de mensaje / Respuesta    0 Mensaje “Exitoso” / Respuesta > 0 Mensaje ”Error de ejecución” / |
| Anexos: N/A | Anexos: N/A |

### PROCESOS DE DEPURACIÓN

Durante la etapa de diseño del requerimiento se debe contemplar aquellas tablas, archivos, objetos o cualquier otro componente que debiera ser depurado periódicamente con el fin de evitar complicaciones afectando la disponibilidad del aplicativo involucrado.

| Tabla / Objeto / Archivo: | << Indicar la tabla de base de datos, archivo u objeto sobre el cual se debe realizar el proceso de depuración periódicamente. >> |
| --- | --- |
| Descripción: | << Dar una breve descripción de la funcionalidad de la tabla, archivo, objeto, entre otros. >> |
| Tipo de Depuración: | << Indicar si la depuración se realiza de manera automática o manual. >> |
| Periodicidad: | << indicar el periodo con el que se debe realizar la depuración: cada mes, cada 2 meses, cada año, etc. >> |
| Descripción breve del proceso de depuración: | << Indicar brevemente en que consiste el proceso de depuración. >> |

### COPIAS DE SEGURIDAD O BACKUP

<< Desde el diseño técnico de la aplicación se debe empezar a contemplar las restricciones de negocio para copias de seguridad o backup y periodicidad y tiempo de retención de los mismos. >>

| Objeto de respaldo: | << D:\ carpeta_aplicación >> |
| --- | --- |
| Descripción de la información: | << Archivos fuentes de la aplicación. >> |
| Tipo de backup: | << Incremental >> |
| Frecuencia: | << Diaria, mensual, semanal, etc. >> |
| Días de ejecución: | << Domingo cada semana >> |
| Hora de ejecución: | << 03:00 a.m.>> |
| Retención: | << 3 meses, 1 año, etc. >> |

## DESARROLLO DEL REQUERIMIENTO (Si aplica)

A continuación, se muestra la propuesta de solución para cada servicio web.

#### Proceso Consultar Detalle Crédito

Para la consulta del crédito personal, primero CRM envía el tipo de identificación, número de identificación, numero de crédito y línea crédito (en formato XML) al servicio web (SISCAR_DETALLE_PRESTAMO) expuesto en el DataPower, el cual lo direcciona al ESB (bus) al servicio web (SISCAR_DETALLE_PRESTAMO) e invoca la Operación consultarPrestamo, que se encarga de realizar la transformación de los datos (XML a CDATA) y enviarlos hacia IBD/SAM (por medio del servicio web expuesto “/IntegracionBD/EjecucionProcedimientoBaseDatosService”) que realiza la consulta en SISCAR por medio de una conexión (DataSource) que requiere un usuario con su respectiva contraseña y un identificador de consulta (con sus respectivos parámetros), el cual esta direccionado a un proceso almacenado en la base de datos de SISCAR y este devuelve la información requerida por CRM para el crédito, la cual nuevamente viaja a través de IBD hacia el ESB que realiza la transformación de los datos CDATA a XML y finalmente se los entrega a CRM por medio del DataPower (Interno), a continuación se presenta el grafico del proceso

### DETALLAR COMPONENTES ADICIONALES

| Nombre del componente | Tipo |
| --- | --- |
| N/A | N/A |

### DETALLAR FUNCIONALIDADES

Ajustar la sumatoria de las moras para varias facturas no pagas, y no inicializar la variable en cada factura.

Lista de Programas, archivos, paquetes

| Nombre del componente | Tipo |
| --- | --- |
| CARTERA.PKG_DETPREST_SISCAR | SQL procedure compilado |

Procedimiento PKG_DETPREST_SISCAR

Se creará paquete en la base de datos de SISCAR

Lista de Programas, archivos, paquetes

| Nombre del componente | Tipo | Plataforma |
| --- | --- | --- |
| CARTERA. PKG_DETPREST_SISCAR | SQL Package compilado | Oracle |

Parametrizaciones de la aplicación

N/A

Documentación de Arquitectura

N/A

## ANEXOS

| ANEXOS Y REFERENCIAS | ANEXOS Y REFERENCIAS |
| --- | --- |
| CÓDIGO | DESCRIPCION |
| 1 | Correo, donde se define la separación de los créditos de SIIF y SISCAR almacenados en AC, con este correo se define que la información de la cartera de SIIF debe ser consumido por el servicio creado para SIIF y la información de la cartera de SISCAR deberá ser consumida desde la base desde el servicio creado para SISCAR / |
|  |  |
|  |  |
|  |  |

## VERIFICACIONES ADICIONALES

N/A

## CASOS DE PRUEBAS UNITARIAS

| ID | CASO DE PRUEBA | RESULTADO ESPERADO | APROBADO |
| --- | --- | --- | --- |
| 1 | Ejecución del procedimiento CLIBVEH. / CALL ALIPROAU.CLIBVEH (“<INFOCREDITO> <TIPO_ID>1</TIPO_ID> <NUM_ID>39751035</NUM_ID> </INFOCREDITO>”, ?, ?, ? ) | Se valida la información con los tags dispuestos y es correcto /  / Salida:<infocreditos><numerocreditos>00000000000000057</numerocreditos></infocreditos> / Codigo:0 / Estado:EXITO | Si |
| 2 | Ejecución del procedimiento DET_PRESTA.  Con todos los datos / CALL  ALIPROAU.DET_PRESTA (‘<DET_PREST> <NUM_CR>00000000000000057</NUM_CR><TIP_ID>1</TIP_ID><NUM_ID>39751035</NUM_ID><NUM_PO>809</NUM_PO></DET_PREST>’, ?, ?, ? ) | Se valida la información con los tags dispuestos y es correcto / Salida:<infocreditos><tasaPactada>20,2764000</tasaPactada><diasVenc>0</diasVenc><cuotaOtroGasto>0,00</cuotaOtroGasto><montoAprobado>18015242,00</montoAprobado><ultimoCapital>0,00</ultimoCapital><Identificacion>39751035</Identificacion><saldoCapVen>0,00</saldoCapVen><codLinea>809</codLinea><tasaIntMor>27,0300000</tasaIntMor><NumeroCredito>00000000000000057</NumeroCredito><cuotaSeguro>0,00</cuotaSeguro><creAlDia>S</creAlDia><cuotaCapital>0,00</cuotaCapital><ultimoIntMor>0,00</ultimoIntMor><ultimoOtroGas>0,00</ultimoOtroGas><tipoTasa>P</tipoTasa><estado>900</estado><fechaProceso>20071030</fechaProceso><saldoCapital>0,00</saldoCapital><valProxPago>0,00</valProxPago><fechaVenc>20080830</fechaVenc><descLinea>MODIFICADO CIAL BAN INTER GTIA</descLinea> <ultimoSeg>0,00</ultimoSeg><Identificaciontipo>CC</Identificaciontipo><cuotaMora>0,00</cuotaMora><tasaIntCor>21,3261300</tasaIntCor><codOficina>722</codOficina><fechaCredito>20040830</fechaCredito><fechaUltPago>20071025</fechaUltPago><nombre>NOMBRES Y APELLIDOS</nombre> <ultimoIntCor>0,00 </ultimoIntCor><cuotaInteres>0,00</cuotaInteres><plazo>48</plazo><modPagoInt>V</modPagoInt><saldoTotal>0,00</saldoTotal><fechaProxExg>20071030</fechaProxExg><valUltPago>4948000,00</valUltPago></infocreditos> / Codigo:0 / Salida:EXITO | SI |
|  | Ejecución del procedimiento DET_PRESTA.  Sin el tipo de identificación: / CALL  ALIPROAU.DET_PRESTA (‘<DET_PREST> <NUM_CR>00000000000000057</NUM_CR><TIP_ID></TIP_ID><NUM_ID>39751035</NUM_ID><NUM_PO>809</NUM_PO></DET_PREST>’, ?, ?, ? ) | Se valida la información con los tags dispuestos y es correcto / Salida:<infocreditos><tasaPactada>20,2764000</tasaPactada><diasVenc>0</diasVenc><cuotaOtroGasto>0,00</cuotaOtroGasto><montoAprobado>18015242,00</montoAprobado><ultimoCapital>0,00</ultimoCapital><Identificacion>39751035</Identificacion><saldoCapVen>0,00</saldoCapVen><codLinea>809</codLinea><tasaIntMor>27,0300000</tasaIntMor><NumeroCredito>00000000000000057</NumeroCredito><cuotaSeguro>0,00</cuotaSeguro><creAlDia>S</creAlDia><cuotaCapital>0,00</cuotaCapital><ultimoIntMor>0,00</ultimoIntMor><ultimoOtroGas>0,00</ultimoOtroGas><tipoTasa>P</tipoTasa><estado>900</estado><fechaProceso>20071030</fechaProceso><saldoCapital>0,00</saldoCapital><valProxPago>0,00</valProxPago><fechaVenc>20080830</fechaVenc><descLinea>MODIFICADO CIAL BAN INTER GTIA</descLinea> <ultimoSeg>0,00</ultimoSeg><Identificaciontipo>CC</Identificaciontipo><cuotaMora>0,00</cuotaMora><tasaIntCor>21,3261300</tasaIntCor><codOficina>722</codOficina><fechaCredito>20040830</fechaCredito><fechaUltPago>20071025</fechaUltPago><nombre>NOMBRES Y APELLIDOS</nombre> <ultimoIntCor>0,00 </ultimoIntCor><cuotaInteres>0,00</cuotaInteres><plazo>48</plazo><modPagoInt>V</modPagoInt><saldoTotal>0,00</saldoTotal><fechaProxExg>20071030</fechaProxExg><valUltPago>4948000,00</valUltPago></infocreditos> / Codigo:0 / Estado:EXITO | SI |
|  | Ejecución del procedimiento DET_PRESTA.  Sin el tipo de identificación y sin el número de identificación / CALL  ALIPROAU.DET_PRESTA (‘<DET_PREST> <NUM_CR>00000000000000057</NUM_CR><TIP_ID></TIP_ID><NUM_ID></NUM_ID><NUM_PO>809</NUM_PO></DET_PREST>’, ?, ?, ? ) | Se valida la información con los tags dispuestos y es correcto / Salida:<infocreditos><tasaPactada>20,2764000</tasaPactada><diasVenc>0</diasVenc><cuotaOtroGasto>0,00</cuotaOtroGasto><montoAprobado>18015242,00</montoAprobado><ultimoCapital>0,00</ultimoCapital><Identificacion>39751035</Identificacion><saldoCapVen>0,00</saldoCapVen><codLinea>809</codLinea><tasaIntMor>27,0300000</tasaIntMor><NumeroCredito>00000000000000057</NumeroCredito><cuotaSeguro>0,00</cuotaSeguro><creAlDia>S</creAlDia><cuotaCapital>0,00</cuotaCapital><ultimoIntMor>0,00</ultimoIntMor><ultimoOtroGas>0,00</ultimoOtroGas><tipoTasa>P</tipoTasa><estado>900</estado><fechaProceso>20071030</fechaProceso><saldoCapital>0,00</saldoCapital><valProxPago>0,00</valProxPago><fechaVenc>20080830</fechaVenc><descLinea>MODIFICADO CIAL BAN INTER GTIA</descLinea> <ultimoSeg>0,00</ultimoSeg><Identificaciontipo>CC</Identificaciontipo><cuotaMora>0,00</cuotaMora><tasaIntCor>21,3261300</tasaIntCor><codOficina>722</codOficina><fechaCredito>20040830</fechaCredito><fechaUltPago>20071025</fechaUltPago><nombre>NOMBRES Y APELLIDOS</nombre> <ultimoIntCor>0,00 </ultimoIntCor><cuotaInteres>0,00</cuotaInteres><plazo>48</plazo><modPagoInt>V</modPagoInt><saldoTotal>0,00</saldoTotal><fechaProxExg>20071030</fechaProxExg><valUltPago>4948000,00</valUltPago></infocreditos> / Codigo:0 / Estado:EXITO | SI |
|  | Ejecución del procedimiento DET_PRESTA.  Sin el tipo de identificación, sin el número de identificación y sin el producto / CALL  ALIPROAU.DET_PRESTA (‘<DET_PREST> <NUM_CR>00000000000000057</NUM_CR><TIP_ID></TIP_ID><NUM_ID></NUM_ID><NUM_PO></NUM_PO></DET_PREST>’, ?, ?, ? ) | Se valida la información con los tags dispuestos y es correcto / Salida:<infocreditos><tasaPactada>20,2764000</tasaPactada><diasVenc>0</diasVenc><cuotaOtroGasto>0,00</cuotaOtroGasto><montoAprobado>18015242,00</montoAprobado><ultimoCapital>0,00</ultimoCapital><Identificacion>39751035</Identificacion><saldoCapVen>0,00</saldoCapVen><codLinea>809</codLinea><tasaIntMor>27,0300000</tasaIntMor><NumeroCredito>00000000000000057</NumeroCredito><cuotaSeguro>0,00</cuotaSeguro><creAlDia>S</creAlDia><cuotaCapital>0,00</cuotaCapital><ultimoIntMor>0,00</ultimoIntMor><ultimoOtroGas>0,00</ultimoOtroGas><tipoTasa>P</tipoTasa><estado>900</estado><fechaProceso>20071030</fechaProceso><saldoCapital>0,00</saldoCapital><valProxPago>0,00</valProxPago><fechaVenc>20080830</fechaVenc><descLinea>MODIFICADO CIAL BAN INTER GTIA</descLinea> <ultimoSeg>0,00</ultimoSeg><Identificaciontipo>CC</Identificaciontipo><cuotaMora>0,00</cuotaMora><tasaIntCor>21,3261300</tasaIntCor><codOficina>722</codOficina><fechaCredito>20040830</fechaCredito><fechaUltPago>20071025</fechaUltPago><nombre>NOMBRES Y APELLIDOS</nombre> <ultimoIntCor>0,00 </ultimoIntCor><cuotaInteres>0,00</cuotaInteres><plazo>48</plazo><modPagoInt>V</modPagoInt><saldoTotal>0,00</saldoTotal><fechaProxExg>20071030</fechaProxExg><valUltPago>4948000,00</valUltPago></infocreditos> / Codigo:0 / Estado:EXITO | SI |
|  |  |  |  |
