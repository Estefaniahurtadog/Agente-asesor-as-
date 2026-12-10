# TI - CQ225754  - Diseño detallado y desarrollo - Smartsupervision SFC integración Occicliente

> Automatic conversion from DOCX; check diagrams and images in the original.
> El archivo original contiene 14 imagen(es); su contenido visual no se convierte a texto.
> Fuente: `originales/crm/085-Occicliente/2. DyD/TI - CQ225754  - DDD - Smartsupervision SFC integración Occicliente.docx`

## CONTROL DE VERSIONES

| VERSION | FECHA | MODIFICACIÓN | RESPONSABLE | DIVULGACIÓN/ REGLAMENTACIÓN |
| --- | --- | --- | --- | --- |
| 1.0 | 01/03/2022 | Creación documento | Carlos Fabián Ulloa |  |
| 2.0 | 15/03/2022 | Alcance especificación 2.0 | Carlos Fabián Ulloa |  |
| 2.1 | 24/03/2022 | Alcance especificación 2.0 Aclaración 16 de Marzo 2022 | Carlos Fabián Ulloa |  |
| 3.0 | 22/04/2022 | Actualización sección Desarrollo del Requerimiento | Carlos Fabián Ulloa |  |
| 3.1 | 27/04/2022 | Actualización sección Desarrollo del Requerimiento para Momento 3 |  |  |
|  |  |  |  |  |

## APROBACIONES DEL COMITÉ DE DISEÑO DETALLADO

A continuación, se deben listar las personas que aprueban el diseño detallado del requerimiento para poder dar paso al desarrollo del mismo.

Comités de diseño:

Diseño detallado: Aprobaciones por COE (para el caso de servicios), director o coordinador, Infraestructura, Arquitectura, Seguridad de la Información en caso de que hayan participado en el requerimiento

| SECCIÓN | NOMBRE Y APELLIDO | CARGO Y ÁREA | FECHA DE APROBACIÓN |
| --- | --- | --- | --- |
| Diseño detallado | Diana Maria Ramirez | Líder Unidad de Desarrollo SOFIA / Occicliente | 22/03/2022 |
|  |  |  |  |

## TABLA DE CONTENIDO

## INTRODUCCIÓN

Este documento tiene como objetivo representar la solución al requerimiento de manera detallada en una aplicación específica con sus dependencias, entradas y salidas. Así como los casos de pruebas unitarias realizadas en la solución.

Objetivo

Modificar la aplicación Occicliente con el fin de permitir almacenar y gestionar la información adicional requerida para el correcto funcionamiento de la nueva interfaz SMARTSUPERVISION (sistema SSS).

## DESCRIPCIÓN

Descripción del requerimiento:

Se requiere la modificación de la aplicación Occicliente en su módulo Servicliente para agregar a la captura de expedientes los valores país, departamento y municipio donde se presentó el inconveniente, y el código Motivo de la Queja o Reclamo (según nueva tabla de referencia), adicionalmente permitir capturar los valores: Código de Queja SFC, Queja Exprés, Prorrogas y Tipo de Identificación del Consumidor Financiero; exclusivamente para expedientes que se abran con el código N39.  También se requiere permitir la captura de un campo nuevo Marcación, en la página “Solución” para los expedientes código N39.

Se Requiere agregar un valor válido al campo Resolución Expediente (Desistimiento).

Se requiere que el sistema permita el registro y administración de los códigos válidos para los campos Motivo de la Queja o Reclamo y Marcación.

Adicionalmente se requiere crear una funcionalidad en el módulo Servicliente que permita registrar y mantener una lista con los Códigos Rápidos de expedientes que serán transmitidos mediante proceso Batch en una nueva interfaz para SMARTSUPERVISION.

Las Historias de Usuario que se busca resolver son las contenidas en el Documento de especificación TI - ESCQ - Documento Especificaciones V2.0 20220316. docx así:

| ID HU | Historia de Usuario | Criterios de aceptación |
| --- | --- | --- |
| HU001 - CQ | El Analista del Área de Jurídico necesita que se cree una ruta (GoAnyWhere) donde se almacenen los casos enviados por parte de la SFC en el momento 1 y sus correspondientes anexos para consultarlos y radicarlos posteriormente en el Banco. | Por definir con triple s.// Momento 2 y momento 3 |
| HU002 - CQ | Las areas radicadoras necesitan que se cree una ruta (GoAnyWhere) donde se almacenen los casos enviados hacia la SFC en el momento 2 y 3, y sus correspondientes anexos.. |  |
| HU003 - CQ | El Analista del Área de Jurídico requiere que se cree un campo donde se pueda almacenar el código de la queja SFC que quedará asociado a el código rápido N39 en la interfaz de radicación de CRM Servicliente para capturar la identificación enviada por la SFC en momento 1 la cual debe ser reportada en momento 3. | Cuando ingrese el código de la queja de la SFC y quiera radicar el caso, si este código ya existe en la base de datos no debe permitirme realizar la radicación y mostrar un pop-up. |
| HU004 - CQ | Las Áreas Radicadoras necesitan una forma de identificar los casos radicados que sean una réplica y usar esta funcionalidad para reportarlos en momento 3. Nota: La replica corresponde a quejas que habian sido radicadas que son retomadas por falta de informacion en la respuesta. | Se entiende por replica cuando CF genera una PQR nueva cuando la anterior ya esta activa, para esto el derivado de la queja deber ser diferente a 0 o 1, en este caso, la queja es una replica. |
| HU005 - CQ | Las Áreas Solucionadoras necesitan que se cree una interfaz (página nueva para el administrador) donde se pueda administrar los códigos rápidos que se reportaran a triple s con la intención de filtrar solo los códigos que puedan convertirse a queja y reclamo. | La funcionalidad debe permitir agregar o quitar códigos rápidos que se reporten a triple s, y la actualización no debe tardar más de x tiempo. |
| HU006 - CQ | Las Áreas Radicadoras necesitan que se cree un campo con una lista desplegable que permita elegir el código de país donde el inconveniente se presentó para reportar esta información en momento 2. | La lista de valores debe incluir los códigos numéricos de los países o territorios de acuerdo con la norma ISO 3166-1 numérico. |
| HU007 - CQ | Las Áreas Radicadoras necesitan que se cree un campo con una lista desplegable que permita elegir el código de departamento donde se presentó el inconveniente, adicionalmente únicamente debe habilitarse este campo cuando el campo código de país sea Colombia con el fin de esta información en momento 2. | La lista de valores debe incluir los códigos numéricos de los departamentos de acuerdo con la codificación DIVIPOLA del Departamento Administrativo Nacional de Estadística (DANE). Solo se debe activar la selección cuando el código de país sea equivalente a Colombia. |
| HU008 - CQ | Las Áreas Radicadoras necesitan que se cree un campo con una lista desplegable que permita elegir el código de municipio donde el inconveniente, adicionalmente únicamente debe habilitarse este campo cuando el campo código de país sea Colombia con el fin de esta información en momento 2. | La lista de valores debe incluir los códigos numéricos de los municipios de acuerdo con la codificación DIVIPOLA del Departamento Administrativo Nacional de Estadística (DANE). Solo se debe activar la selección cuando el código de país sea equivalente a Colombia. |
| HU009 - CQ | Las Áreas Radicadoras necesitan que se cree un campo que muestre una lista desplegable para elegir el motivo de la queja o reclamo relacionada al caso para reportar esta información en momento 3. | La lista de valores debe incluir codificación de los “Motivos generales de quejas” y/o “Motivos de quejas” publicada en la sección Industrias Supervisadas / Interés del Vigilado / Reportes / Índice de reportes de información a la Superintendencia Financiera / Tablas anexas para el reporte de información / Tabla Anexo quejas, hoja Motivo de la queja, de la página web de esta Superintendencia. |
| HU010 - CQ | Las Áreas Solucionadoras necesitan una forma de identificar los casos cerrados por causal desistimiento (código=1) (el cliente no quiere seguir con la atención del caso) y usar esta funcionalidad para reportar en momento 3 los casos desistidos. | Si el estado de caso es desistimiento se debe considerar como cerrado el caso. |
| HU011 - CQ | El Área de Jurídico necesita una forma de identificar los casos que ingresen en momento 1 como Queja Exprés y usar esta funcionalidad para reportar en momento 3 estos expedientes. | El valor Queja Exprés únicamente debe desplegarse cuando el código rápido para radicación sea N39 |
| HU012 - CQ | Las Áreas Solucionadoras necesitan una forma de identificar los casos que se haya solicitado y aprobado una o más prorrogas. | Solo aplica para los casos que entran por momento 1. |
| HU013 - CQ | Las Áreas Radicadoras necesitan que se añada o se cree una lista desplegable de valores del campo Marcacion(xxxx) los valores para todas las quejas que con el código rápido N39, esta debe desplegar en la interfaz de cierre de la queja en occicliente ya que esta se ira en momento 3: En el caso que no se selecciones ninguna de estas opciones se debe enviar el campo vacio. | Visualizar en la lista desplegable los valores del campo nuevos. Detalles de códigos y descripción en el archivo de Excel Campos de Gestión. |
| HU014 - CQ | Las Áreas Radicadoras necesitan que se añada o se cree una lista desplegable de valores del campo Tipo de identificación del consumidor financiero (xxxx) los valores para todas las quejas que vengan con el código rápido N39: para que cuando un caso llegue con este tipo de identificación se use este valor para reportar en momento 3. | Visualizar en la lista desplegable los valores del campo nuevos. |
| HU016 -CQ | Las áreas radicadoras necesitan que se añada a la lista de canal de transacción los siguientes valores: para que cuando un caso sea radicado con este tipo de canal de transacción se use este valor para reportar en momento 3. | Visualizar en la lista desplegable los valores del campo nuevos. |
| HU017 - CQ | El sistema triple s necesita que se genere los 2 archivos que corresponde a los momentos 2 y 3, ambos con formato de nombre YYYYMMDD'T'HHmmss.csv ubicados en diferentes carpetas como lo indica el documento “xxxxx” y los archivos adjuntos a los PQR reportados renombrados con el siguiente estándar de nombramiento PQR_N.xxxx donde “PQR” corresponde al codigo de la queja, “N” a la cantidad de adjuntos que tiene la queja (PQR_1,PQR_2,PQR_N.....) y “xxxx” corresponde a la extensión del archivo. Diariamente a las xx:xx:xx horas para procesar todas las quejas y reclamos que se creen y se actualicen hasta su cierre para reportarlas a la SFC en momento 2 y 3. internamente en Banco en Servicliente. A su vez se requiere que este archivo se genere desde occcicliente con el detalle de las quejas que se van a transmitir a la SFC (los codigos rapidos que deben incluirse son aquellos que estan la HU-005 mas el codigo rapido usado por juridico N39). | Se debe generar un archivo desde occicliente con la estructura CSV UTF-8 Delimitado por “\|&” (*.csv) para los momentos 2 y 3. |
| HU018 - CQ | El sistema triple s necesita que el archivo que se genera en la HU017 tenga las homologaciones mostradas en el archivo Excel de los criterios de aceptación de esta HU respecto a lo requerido por la SFC para que la comunicación sea correcta. Se requiere crear una opción que permita su parametrización. |  |
| HU019 - CQ | Las Áreas Solucionadoras requieren que los expedientes que se radican en Jurídico (momento 1) y los que se radican en momento 2 queden marcados para luego identificarlos y enviarlos en momento 3 si llegan a actualizarse. El campo fecha de actualización debe ser actualizado junto a cualquiera de estos eventos para brindar información actualizada según lo demanda la SFC. |  |

Nota: Tener en cuenta que para momento 3, estos campos deben estar en la interfaz de cierre de la PQR y para el momento 1 y 2 sería la interfaz de radicación de PQR.

Las historias HU001 y HU002 se encuentra a la fecha pendientes de definir y su solución no hace parte del alcance de este documento.

DISEÑO DETALLADO

Los valores válidos para el campo Motivo de la Queja o Reclamo quedarán registrados en la tabla de la base de Occicliente C90OC.PS_ AA_MTV_SFC_TBL que será definida así:

| CAMPO | DESCRIPCIÓN | DESCRIPCIÓN_1 | TIPO | LONGITUD | LLAVE |
| --- | --- | --- | --- | --- | --- |
| SETID | ID Set | ID Set | CHAR | 5 | KEY |
| AA_MOTIVO_SFC | Motivo de queja o reclamo SFC | Motivo SFC | CHAR | 5 | KEY |
| DESCR | Descripción | Descr | CHAR | 30 |  |
| DESCR254 | Descripción Larga | Descr Larga | CHAR | 254 |  |

Los valores válidos para el campo Marcación quedarán registrados en la tabla de la base de Occicliente C90OC.PS_ AA_MRK_SFC_TBL que será definida así:

| CAMPO | DESCRIPCIÓN | DESCRIPCIÓN_1 | TIPO | LONGITUD | LLAVE |
| --- | --- | --- | --- | --- | --- |
| SETID | ID Set | ID Set | CHAR | 5 | KEY |
| AA_MARCA_SFC | Marcación | Marcación | CHAR | 5 | KEY |
| DESCR | Descripción | Descr | CHAR | 30 |  |
| DESCR254 | Descripción Larga | Descr Larga | CHAR | 254 |  |

La lista de códigos rápidos a transmitir a SMARTSUPERVISION quedará registrada en la tabla de la base de Occicliente C90OC.PS_AA_RC_QCDSF_TBL que será definida así:

| CAMPO | DESCRIPCIÓN | DESCRIPCIÓN_1 | TIPO | LONGITUD | LLAVE |
| --- | --- | --- | --- | --- | --- |
| SETID | ID Set | ID Set | CHAR | 5 | KEY |
| BUSINESS_UNIT | Unidad Negocio | UN | CHAR | 5 | KEY |
| QUICK_CD | Código Rápido | Código | CHAR | 3 | KEY |

Los campos que se solicita adicionar serán incluidos en una tabla nueva de la base de Occicliente C90OC.PS_AA_RC_CASE_SS que será definida así:

| CAMPO | DESCRIPCIÓN | DESCRIPCIÓN_1 | TIPO | LONGITUD | LLAVE |
| --- | --- | --- | --- | --- | --- |
| CASE_ID | ID Expediente | Expediente | NUMBER | 15 | KEY |
| BUSINESS_UNIT | Unidad Negocio | UN | CHAR | 5 | KEY |
| AA_CASO_SFC | Código de Queja SFC | Caso SFC | CHAR | 20 |  |
| COUNTRY | País | País | CHAR | 3 |  |
| STATE | Departamento | Departamento | CHAR | 6 |  |
| AA_CIUDAD | Código Ciudad | Código Ciudad | CHAR | 5 |  |
| AA_PRORROGAS | Prorrogas | Prorrogas | NUMBER | 2 |  |
| AA_MOTIVO_SFC | Motivo de queja o reclamo SFC | Motivo SFC | CHAR | 5 |  |
| AA_TIPO_DOC_CF | Tipo ID consumidor Financiero | Tipo ID cons fi | CHAR | 4 |  |
| SETID | ID Set | ID Set | CHAR | 5 |  |
| AA_EXPRESS_SFC | Queja Express SFC | Queja Express | CHAR | 1 |  |
| AA_MARCA_SFC | Marcación | Marcación | CHAR | 5 |  |

Creación de expedientes

La página de captura de expedientes será modificada para agregar los nuevos campos solicitados, como se ve en la siguiente imagen donde se marcan en rojo los campos agregados:

Para códigos N39 será modificada así:

Los Códigos de Queja o Reclamo de la Superintendencia Financiera serán configurados y administrados en una nueva página de Servicliente así:

La lista de códigos rápidos a transmitir a SMARTSUPERVISION será configurada y administrada en una nueva página de Servicliente así:

La lista de valores para el campo Marcación será configurada y administrada en una nueva página de Servicliente así:

Al agregar una solución para el expediente se podrá elegir un nuevo valor para el campo Resolución Expediente así:

Al agregar una solución para expedientes N39 se podrá elegir un valor para el nuevo campo Marcación así:

INTERFAZ SSS

Se creará el Application Engine BORC_SSS_AE encargado de crear un archivo .csv separado por |&, con una la lista de expedientes modificados desde la última fecha de ejecución y una copia de los archivos anexos de cada expediente en la lista, renombrados como PQR_N.xxxx (Donde PQR se refiere al número de expediente asignado en servicliente, N un número consecutivo desde 1 hasta el número de anexos del expediente y xxxx la extensión original del archivo).

El diseño del archivo con la lista corresponde al documento “5. Formato momento 2 PQRs.xlsx” cuando se extrae información para momento 2, el diseño del archivo con la lista corresponde al documento “6. Formato momento 3 PQRs.xlsx” cuando se extrae información para momento 3 y los códigos válidos para los campos, los definidos en el archivo “Campos de gestion SFC V1.0.xlsx”.

El Application Engine BORC_SSS_AE se podrá invocar mediante la página en la ruta Menú Principal > Configuración de CRM > Datos de Productos > Centro de Contactos de la aplicación donde se deberán diligenciar los parámetros correspondientes, a saber:

Momento:   El momento para el cuál se ejecutará el proceso. Obligatorio.

Fecha Hora Inicial: Fecha y hora desde la que se extraerá la información.  Opcional.  Por defecto el proceso asignará la fecha y hora final más reciente de entre los procesos ejecutados.

Fecha Hora Final: Fechas y hora hasta la que se extraerá la información. Opcional.  Por defecto el proceso asignará la correspondiente al inicio de la ejecución del proceso.

Los archivos generados quedaran dispuestos en la ruta configurada en la página Definición de Aplicativos para el aplicativo SSS, en subcarpeta según el momento seleccionado (Momento2 o Momento3).  Estas carpetas serán configuradas para acceso mediante la aplicación Goanywhere.

### PROCESOS DE DEPURACIÓN

No Aplica.

### COPIAS DE SEGURIDAD O BACKUP

No Aplica.

## DESARROLLO DEL REQUERIMIENTO

Aplica la solución planteada en la sección de diseño

### DETALLAR COMPONENTES

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 1: | AA_RC_CQ225754_SMARTSUPER_CFUG |
| Tipo: | Project |
| Tipo de Cambio: | Creación |
| Descripción: |  |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 2: | BORC_SSS_AE |
| Tipo: | Application Engine |
| Tipo de Cambio: | Creación |
| Descripción: | Genera archivo con la información transformada de los expedientes que aplican para Momento 2 y 3 y copia los anexos de cada expediente renombrando los archivos según la especificación. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 3: | AA_RC_MARCA_SFC |
| Tipo: | Component |
| Tipo de Cambio: | Creación |
| Descripción: | Contiene la página de administración de valores de referencia para el campo Marca. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 4: | AA_RC_MOTIVO_SFC |
| Tipo: | Component |
| Tipo de Cambio: | Creación |
| Descripción: | Contiene la página de administración de valores de referencia para el campo Motivo. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 5: | AA_RC_QCD_SFC |
| Tipo: | Component |
| Tipo de Cambio: | Creación |
| Descripción: | Contiene la página de administración de valores de códigos rápidos a migrar para SmartSupervision. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 6: | AA_RC_SS_PROCESS |
| Tipo: | Component |
| Tipo de Cambio: | Creación |
| Descripción: | Contiene la página de configuración y solicitud de ejecución del proceso BORC_SSS_AE . |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 7: | RC_CASE |
| Tipo: | Component |
| Tipo de Cambio: | Modificación |
| Descripción: | Contiene las páginas de registro y gestión de expedientes. |
| Modificación a Realizar: Manejo de los campos adicionales para expedientes solicitados. | Modificación a Realizar: Manejo de los campos adicionales para expedientes solicitados. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 8: | STRUCTURE_RC |
| Tipo: | Menu |
| Tipo de Cambio: | Modificación |
| Descripción: | Contiene los componentes del módulo Servicliente. |
| Modificación a Realizar: Agregar los Component nuevos desarrollados. | Modificación a Realizar: Agregar los Component nuevos desarrollados. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 9: | AA_RC_CASE_SOL_SBP |
| Tipo: | Page |
| Tipo de Cambio: | Modificación |
| Descripción: | Contiene datos de solución aplicados a los Expedientes. |
| Modificación a Realizar: Agregar los Field nuevos desarrollados. | Modificación a Realizar: Agregar los Field nuevos desarrollados. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 10: | AA_RC_MARCA_SFC |
| Tipo: | Page |
| Tipo de Cambio: | Creación |
| Descripción: | Administración de los valores de referencia para el campo Marca. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 11: | AA_RC_MOTIVO_SFC |
| Tipo: | Page |
| Tipo de Cambio: | Creación |
| Descripción: | Administración de los valores de referencia para el campo Motivo. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 12: | AA_RC_QUICK_CD_SFC |
| Tipo: | Page |
| Tipo de Cambio: | Creación |
| Descripción: | Administración de la lista de códigos rápidos a reportar en la interfaz SSS. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 13: | AA_RC_SSS_PROCESS |
| Tipo: | Page |
| Tipo de Cambio: | Creación |
| Descripción: | Configuración y solicitud de ejecución del proceso de Interfaz SSS. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 14: | RC_CASE_INFO_SBP |
| Tipo: | Page |
| Tipo de Cambio: | Modificación |
| Descripción: | Contiene información básica de los expedientes. |
| Modificación a Realizar: Adicionar los campos nuevos solicitados. | Modificación a Realizar: Adicionar los campos nuevos solicitados. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 15: | AA_CTRL_SSS_AET |
| Tipo: | Record |
| Tipo de Cambio: | Creación |
| Descripción: | Registro de estado para el proceso BORC_SSS_AE. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 16: | AA_CTRL_SSS_TBL |
| Tipo: | Record |
| Tipo de Cambio: | Creación |
| Descripción: | Tabla con los controles de ejecución para el proceso BORC_SSS_AE. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 17: | AA_FUNCLIB_CASE |
| Tipo: | Record |
| Tipo de Cambio: | Modificación |
| Descripción: | Librería de funciones para el módulo Servicliente. |
| Modificación a Realizar: Agregar funciones para el control de los campos nuevos. | Modificación a Realizar: Agregar funciones para el control de los campos nuevos. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 18: | AA_MRK_SFC_TBL |
| Tipo: | Record |
| Tipo de Cambio: | Creación |
| Descripción: | Tabla con los valores válidos para el campo Marca. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 19: | AA_MTV_SFC_TBL |
| Tipo: | Record |
| Tipo de Cambio: | Creación |
| Descripción: | Tabla con los valores válidos para el campo Motivo. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 20: | AA_PROC_SSS_TBL |
| Tipo: | Record |
| Tipo de Cambio: | Creación |
| Descripción: | Tabla con el control de última ejecución del proceso de interfaz SSS. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 21: | AA_RC_CASE_SS |
| Tipo: | Record |
| Tipo de Cambio: | Creación |
| Descripción: | Tabla con los campos nuevos solicitados para los expedientes. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 22: | AA_RC_QCDSF_TBL |
| Tipo: | Record |
| Tipo de Cambio: | Creación |
| Descripción: | Tabla con la lista de códigos rápidos a reportar en la interfaz SSS. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 23: | AA_RC_SSSEN_WRK |
| Tipo: | Record |
| Tipo de Cambio: | Creación |
| Descripción: | Registro de trabajo con la estructura de archivo correspondiente al encabezado de los archivos generados por el proceso de Interfaz. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 24: | AA_RC_SSSM2_WRK |
| Tipo: | Record |
| Tipo de Cambio: | Creación |
| Descripción: | Registro de trabajo con la estructura de archivo correspondiente a los expedientes exportados por el proceso de Interfaz SSS en Momento 2. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 25: | AA_RC_SSS_WRK |
| Tipo: | Record |
| Tipo de Cambio: | Creación |
| Descripción: | Registro de trabajo con los datos a exportar por el proceso de Interfaz SSS. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 26: | DERIVED_RC_CASE |
| Tipo: | Record |
| Tipo de Cambio: | Modificación |
| Descripción: | Registro de trabajo con rutinas para el manejo del componente RC_CASE. |
| Modificación a Realizar: Se ajusta rutina para el manejo de campos nuevos solicitados para los expedientes. | Modificación a Realizar: Se ajusta rutina para el manejo de campos nuevos solicitados para los expedientes. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 27: | AA_RC_ATTACHFL_SSS_SQL |
| Tipo: | SQL |
| Tipo de Cambio: | Creación |
| Descripción: | Extracción de los nombres de los archivos anexos por expediente. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 28: | AA_RC_CMP_HMLG_SSS_SQL |
| Tipo: | SQL |
| Tipo de Cambio: | Creación |
| Descripción: | Extracción de los nombres de los campos Homologados para transformación. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 29: | AA_RC_HOMOLOGACION_SSS |
| Tipo: | SQL |
| Tipo de Cambio: | Creación |
| Descripción: | Extracción de los valores de los campos Homologados para transformación. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 30: | AA_RC_MOMENTO2_SSS_SQL |
| Tipo: | SQL |
| Tipo de Cambio: | Creación |
| Descripción: | Extracción de los campos solicitados para exportar en Momento2. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 31: | AA_RC_VALIDA_CASO_SFC_SQL |
| Tipo: | SQL |
| Tipo de Cambio: | Creación |
| Descripción: | Confirmación de la existencia de otro caso con el mismo número de radicación de Super Financiera. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 32: | AA_ADMISION_SFC, AA_ANEXO_SSS, AA_BATCHWIN_LIB, AA_CANAL_SSS, AA_CASO_SFC, AA_ENTE_SSS, AA_EXPRESS_SFC, AA_EXPRESS_SSS, AA_FINAL, AA_INICIAL, AA_INSTREC_SFC, AA_MARCA_SFC, AA_MOMENTO_SSS, AA_MOTIVO_SFC, AA_PRODUCTOCOD_SSS, AA_PRORROGAS, AA_PTOREC_SSS, AA_QCD_SUPER, AA_QC_SF_CASE, AA_RC_RESOLUC, AA_TIPO_DOC_CF, AA_TIPO_DOC_SFC, AA_TIPO_PER_SSS, AA_ACEPTACION_SSS, AA_CIERRE_SSS, AA_CONESPECIAL_SSS, AA_DESISTMNTO_SSS, AA_DOCUM_SSS, AA_ESTADOQJA_SSS, AA_FAVOR_SSS, AA_LGBTIQ_SSS, AA_RECTIFICA_SSS, AA_SEXO_SSS, AA_TUTELA_SSS |
| Tipo: | Field |
| Tipo de Cambio: | Creación |
| Descripción: | Campos para el manejo de la información nueva solicitada, la estructura de los archivos generados y los parámetros del proceso de Interfaz SSS. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 33: | AA_RC_M3SSS_WRK |
| Tipo: | Record |
| Tipo de Cambio: | Creación |
| Descripción: | Registro de trabajo con los datos a exportar por el proceso de Interfaz SSS momento 3. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 34: | AA_RC_SSSM3_WRK |
| Tipo: | Record |
| Tipo de Cambio: | Creación |
| Descripción: | Registro de trabajo con la estructura de archivo correspondiente a los expedientes exportados por el proceso de Interfaz SSS en Momento 3. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 35: | AA_RC_MOMENTO3_SSS_SQL |
| Tipo: | SQL |
| Tipo de Cambio: | Creación |
| Descripción: | Extracción de los campos solicitados para exportar en Momento3. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

### DETALLAR FUNCIONALIDADES

Lista de Programas, archivos, paquetes

No Aplica

Lista de modificaciones hacia la base de datos

Creación de la tabla C90OC.PS_AA_CTRL_SSS_TBL

Creación de la tabla C90OC.PS_AA_MRK_SFC_TBL

Creación de la tabla C90OC.PS_AA_MTV_SFC_TBL

Creación de la tabla C90OC.PS_AA_PROC_SSS_TBL

Creación de la tabla C90OC.PS_AA_RC_CASE_SS

Creación de la tabla C90OC.PS_AA_RC_QCDSF_TBL

Lista de Script´s y la descripción de lo que contiene cada uno.

INSTALAR_CREAR_TABLA_PS_AA_CTRL_SSS_TBL.sql

Definición de la tabla C90OC.PS_AA_CTRL_SSS_TBL.

INSTALAR_CREAR_TABLA_PS_AA_MRK_SFC_TBL.sql

Definición de la tabla C90OC.PS_AA_MRK_SFC_TBL.

INSTALAR_CREAR_TABLA_PS_AA_MTV_SFC_TBL.sql

Definición de la tabla C90OC.PS_AA_MTV_SFC_TBL.

INSTALAR_CREAR_TABLA_PS_AA_PROC_SSS_TBL.sql

Definición de la tabla C90OC.PS_AA_PROC_SSS_TBL.

INSTALAR_CREAR_TABLA_PS_AA_RC_CASE_SS.sql

Definición de la tabla C90OC.PS_AA_RC_CASE_SS.

INSTALAR_CREAR_TABLA_PS_AA_RC_QCDSF_TBL.sql

Definición de la tabla C90OC.PS_AA_RC_QCDSF_TBL.

Parametrizaciones de la aplicación

Valores de Referencia

Configuración de las tablas de valores de referencia para los campos nuevos solicitados:

Motivo de la Queja o Reclamo (HU009)

Se configuran en la página Motivos SuperFinanciera  que se accede mediante la ruta Menú Principal > Configuración de CRM > Datos de Productos > Centro de Contactos. Los códigos aquí configurados deben ser los mismos esperados por la interfaz SSS, de acuerdo con la especificación ya que este campo no será homologado.

Marcación (HU013)

Se configuran en la página Marcación SuperFinanciera que se accede mediante la ruta Menú Principal > Configuración de CRM > Datos de Productos > Centro de Contactos. Los códigos aquí configurados deben ser los mismos esperados por la interfaz SSS, de acuerdo con la especificación ya que este campo no será homologado.

Códigos rápidos SSS (HU005)

Se configuran en la página Códigos Rápidos Para SuperFinanciera que se accede mediante la ruta Menú Principal > Configuración de CRM > Datos de Productos > Centro de Contactos.

Parámetros de configuración

Estos parámetros marcan el comportamiento de la aplicación y son migrados durante la instalación del software, debe ser confirmada su migración correcta y completa.

Código de la queja Superfinanciera (HU003)

Se configura en la página Valores XLAT, que se puede acceder por la ruta Menú Principal > PeopleTools > Utilidades > Administración campo AA_QC_SF_CASE

Tipo Identificación Consumidor Financiero (HU014)

Se configura en la página Valores XLAT, que se puede acceder por la ruta Menú Principal > PeopleTools > Utilidades > Administración campo AA_TIPO_DOC_CF.  Aquí se registran los códigos de documento exigidos por la Super Financiera para la interfaz SmartSupervision qu no se manejan actualmente en el módulo de Servicliente.

Canal de Transacción (HU016)

Se configura en la página Valores XLAT, que se puede acceder por la ruta Menú Principal > PeopleTools > Utilidades > Administración campo AA_RC_CHANNEL_TRAN.  Aquí se deben agregar los códigos de canal nuevos para el módulo Servicliente y la interfaz SmartSupervision que no se manejan actualmente en el módulo de Servicliente.   Actualmente no se han definido los códigos para los canales solicitados.

Aplicación SSS

El proceso de interfaz SSS quedó implementado para la aplicación SSS SmartSupervision que debe ser configurada según el ambiente así:

Configuración de homologaciones

EL proceso creado utiliza el subsistema nativo de la aplicación Conjunto de Códigos, que se puede acceder mediante la opción Menú Principal > PeopleTools > Integración con Mensajería > Configuración de Integraciones > Conjuntos de Códigos, se debe configurar los Valores de Conjuntos de Códigos correspondientes al grupo destino BO_SSS para los Conjuntos de Códigos:

AA_TIPO_DOC Tipo Documento

AA_TIPO_DOC	CC	AA_TIPO_DOC_SFC	1

AA_TIPO_DOC	CE	AA_TIPO_DOC_SFC	2

AA_TIPO_DOC	NI	AA_TIPO_DOC_SFC	9

AA_TIPO_DOC	NT	AA_TIPO_DOC_SFC	3

AA_TIPO_DOC	PE	AA_TIPO_DOC_SFC	8

AA_TIPO_DOC	PS	AA_TIPO_DOC_SFC	5

AA_TIPO_DOC	PT	AA_TIPO_DOC_SFC	10

AA_TIPO_DOC	SN	AA_TIPO_DOC_SFC	7

AA_TIPO_DOC	TI	AA_TIPO_DOC_SFC	4

AA_BT_TIPO_PERSONA Tipo Persona

AA_TIPO_PERSONA	PJ	AA_TIPO_PER_SSS	2

AA_TIPO_PERSONA	PN	AA_TIPO_PER_SSS	1

RC_SOURCE Punto Recepción

RC_SOURCE	EAVAL	AA_PTOREC_SSS	1

RC_SOURCE	EMAIL	AA_PTOREC_SSS	3

RC_SOURCE	INTER	AA_PTOREC_SSS	1

RC_SOURCE	TELEF	AA_PTOREC_SSS	5

PRODUCT_ID Producto Código/ producto digital

PRODUCT_ID	010101	AA_PRODUCTOCOD_SSS	201

PRODUCT_ID	010201	AA_PRODUCTOCOD_SSS	202

PRODUCT_ID	010202	AA_PRODUCTOCOD_SSS	208

PRODUCT_ID	020101	AA_PRODUCTOCOD_SSS	215

PRODUCT_ID	020102	AA_PRODUCTOCOD_SSS	215

PRODUCT_ID	020103	AA_PRODUCTOCOD_SSS	215

PRODUCT_ID	020104	AA_PRODUCTOCOD_SSS	215

PRODUCT_ID	020105	AA_PRODUCTOCOD_SSS	215

PRODUCT_ID	020106	AA_PRODUCTOCOD_SSS	215

PRODUCT_ID	020107	AA_PRODUCTOCOD_SSS	215

PRODUCT_ID	020108	AA_PRODUCTOCOD_SSS	215

PRODUCT_ID	020109	AA_PRODUCTOCOD_SSS	215

PRODUCT_ID	020201	AA_PRODUCTOCOD_SSS	215

PRODUCT_ID	020202	AA_PRODUCTOCOD_SSS	215

PRODUCT_ID	020203	AA_PRODUCTOCOD_SSS	215

PRODUCT_ID	020204	AA_PRODUCTOCOD_SSS	215

PRODUCT_ID	020205	AA_PRODUCTOCOD_SSS	215

PRODUCT_ID	020206	AA_PRODUCTOCOD_SSS	215

PRODUCT_ID	020207	AA_PRODUCTOCOD_SSS	215

PRODUCT_ID	020208	AA_PRODUCTOCOD_SSS	215

PRODUCT_ID	020209	AA_PRODUCTOCOD_SSS	215

PRODUCT_ID	020210	AA_PRODUCTOCOD_SSS	215

PRODUCT_ID	020211	AA_PRODUCTOCOD_SSS	215

PRODUCT_ID	020212	AA_PRODUCTOCOD_SSS	215

PRODUCT_ID	020801	AA_PRODUCTOCOD_SSS	211

PRODUCT_ID	020802	AA_PRODUCTOCOD_SSS	212

PRODUCT_ID	020803	AA_PRODUCTOCOD_SSS	214

PRODUCT_ID	040101	AA_PRODUCTOCOD_SSS	203

PRODUCT_ID	040102	AA_PRODUCTOCOD_SSS	203

PRODUCT_ID	040103	AA_PRODUCTOCOD_SSS	203

PRODUCT_ID	040104	AA_PRODUCTOCOD_SSS	203

PRODUCT_ID	040105	AA_PRODUCTOCOD_SSS	203

PRODUCT_ID	010101	AA_PRODUCTODIG_SSS	1

PRODUCT_ID	020101	AA_PRODUCTODIG_SSS	1

PRODUCT_ID	020102	AA_PRODUCTODIG_SSS	1

PRODUCT_ID	020103	AA_PRODUCTODIG_SSS	1

PRODUCT_ID	020104	AA_PRODUCTODIG_SSS	1

PRODUCT_ID	020108	AA_PRODUCTODIG_SSS	1

PRODUCT_ID	020201	AA_PRODUCTODIG_SSS	1

PRODUCT_ID	020202	AA_PRODUCTODIG_SSS	1

PRODUCT_ID	020206	AA_PRODUCTODIG_SSS	1

PRODUCT_ID	020207	AA_PRODUCTODIG_SSS	1

PRODUCT_ID	020211	AA_PRODUCTODIG_SSS	1

QUICK_CD admisión/ instancia recepción /aceptación queja / rectificación queja

QUICK_CD	N12	AA_ADMISION_SFC	2

QUICK_CD	N12	AA_INSTREC_SFC	3

QUICK_CD	N12	AA_ACEPTACION_SSS	1

QUICK_CD	N12	AA_RECTIFICA_SSS	1

AA_TIENE_EMAIL anexo queja

AA_TIENE_EMAIL	0	AA_ANEXO_SSS	false

AA_TIENE_EMAIL	1	AA_ANEXO_SSS	true

AA_RC_CHANNEL_TRAN canal cod

AA_RC_CHANNEL_TRAN	1	AA_CANAL_SSS	14

AA_RC_CHANNEL_TRAN	3	AA_CANAL_SSS	19

AA_RC_CHANNEL_TRAN	4	AA_CANAL_SSS	13

AA_RC_CHANNEL_TRAN	5	AA_CANAL_SSS	2

AA_RC_CHANNEL_TRAN	7	AA_CANAL_SSS	14

AA_RC_CHANNEL_TRAN	8	AA_CANAL_SSS	17

AA_RC_CHANNEL_TRAN	9	AA_CANAL_SSS	1

AA_RC_RESOLUC a favor de/ desistimiento queja

AA_RC_RESOLUC	B	AA_FAVOR_SSS		3

AA_RC_RESOLUC	C	AA_FAVOR_SSS		1

AA_RC_RESOLUC	D	AA_FAVOR_SSS		2

AA_RC_RESOLUC	D	AA_DESISTMNTO_SSS	1

RC_STATUS estado cod

RC_STATUS	TERMI	AA_ESTADOQJA_SSS	4

AA_EXPRESS_SFC queja exprés

AA_EXPRESS_SFC	N	AA_EXPRESS_SSS	0

AA_EXPRESS_SFC	Y	AA_EXPRESS_SSS	1

SEX sexo

SEX	F	AA_SEXO_SSS	1

SEX	M	AA_SEXO_SSS	2

Documentación de Arquitectura

No Aplica

## ANEXOS

| ANEXOS Y REFERENCIAS | ANEXOS Y REFERENCIAS |
| --- | --- |
| CÓDIGO | DESCRIPCION |
|  |  |
|  |  |
|  |  |
|  |  |

## VERIFICACIONES ADICIONALES

## CASOS DE PRUEBAS UNITARIAS

| ID | CASO DE PRUEBA | RESULTADO ESPERADO | APROBADO |
| --- | --- | --- | --- |
| 1 | Crear expedientes diligenciando los nuevos campos. | No se presentan errores | SI |
| 2 | Gestionar expedientes y capturar los nuevos campos en la solución. | Los nuevos campos se visualizan correctamente. Se puede gestionar los Expedientes sin presentar errores. | SI |
| 3 | Generar archivo de interfaz Momento 2 | El proceso termina Correctamente. El archivo de interfaz se genera correctamente, los archivos adjuntos son copiados y renombrados adecuadamente. | SI |
| 4 | Generar archivo de interfaz Momento 3 | El proceso termina Correctamente. El archivo de interfaz se genera correctamente, los archivos adjuntos son copiados y renombrados adecuadamente. | SI |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
