# TI - Diseño detallado y desarrollo - TICHA - 181 - AumentoEnvioExtractosFísicosvsDigitales

> Automatic conversion from DOCX; check diagrams and images in the original.
> El archivo original contiene 2 imagen(es); su contenido visual no se convierte a texto.
> Fuente: `originales/crm/085-Occicliente/2. DyD/TI - DDD - TICHA - 181 - AumentoEnvioExtractosFísicosvsDigitales.docx`

## CONTROL DE VERSIONES

| VERSION | FECHA | MODIFICACIÓN | RESPONSABLE | DIVULGACIÓN/ REGLAMENTACIÓN |
| --- | --- | --- | --- | --- |
| 1.0 | 20/02/2025 | Creación documento | Carlos Fabián Ulloa |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |

## APROBACIONES DEL COMITÉ DE DISEÑO DETALLADO

A continuación se deben listar las personas que aprueban el diseño detallado del requerimiento para poder dar paso al desarrollo del mismo.

Comités de diseño:

Diseño detallado: Aprobaciones por COE (para el caso de servicios), director o coordinador, Infraestructura, Arquitectura, Seguridad de la Información en caso que hayan participado en el requerimiento

| SECCIÓN | NOMBRE Y APELLIDO | CARGO Y ÁREA | FECHA DE APROBACIÓN |
| --- | --- | --- | --- |
| Diseño detallado | Alfredo Cabal Aguirre | Chapter lead desarrollo Backend | 2025/02/20 |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

## TABLA DE CONTENIDO

## INTRODUCCIÓN

Este documento tiene como objetivo representar la solución al requerimiento de manera detallada en una aplicación específica.

Objetivo

Poblar tabla con el resumen de los expedientes en los estados solicitados creados en el rango indicado.

## DESCRIPCIÓN

Descripción del requerimiento:

Se requiere inscribir masivamente a extracto digital productos registrados en Occiccliente en el último mes, que no hayan quedado inscritos, utilizando para ello, cuando exista, el correo electrónico principal del titular del producto.

## DISEÑO DETALLADO

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 1: | AA_INSC_EXTDIG_CFUG |
| Tipo: | Project |
| Tipo de Cambio: | Creación |
| Descripción: | Proyecto de Application Designer que contiene las modificaciones realizadas en la aplicación. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 2: | AA_INSEX2_AE |
| Tipo: | Application Engine |
| Tipo de Cambio: | Creación |
| Descripción: | Procesos para inscribir a extracto digital productos creados en la base de CRM . Peoplesoft que aún no han sido inscritos, utilizando, cuando exista, el correo electrónico principal del titular. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 3: | AA_INSCEX_FL |
| Tipo: | FileLayout |
| Tipo de Cambio: | Creación |
| Descripción: | Definición de archivo para registro de log de inscripciones. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 4: | AA_INSCEX_TMP |
| Tipo: | Record |
| Tipo de Cambio: | Creación |
| Descripción: | Registro SQL Temporary Table para almacenar las posibles inscripciones consultadas en la base de datos |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 5: | AA_INSCEX_WRK |
| Tipo: | Record |
| Tipo de Cambio: | Creación |
| Descripción: | Registro de trabajo para manejar la información de inscripciones. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 6: | AA_INSCEX_SQL |
| Tipo: | Peoplesoft SQL |
| Tipo de Cambio: | Creación |
| Descripción: | Sentencia para extraer los registros a procesar desde la tabla temporal. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 7: | INSTALAR_CREATE_TABLE_PS_AA_INSCEX_TMP.SQL |
| Tipo: | Script SQL |
| Tipo de Cambio: | Creación |
| Descripción: | Definición de la tabla temporal C90OC.PS_AA_INSCEX_TMP, C90OC.PS_AA_INSCEX_TMP1, C90OC.PS_AA_INSCEX_TMP2, C90OC.PS_AA_INSCEX_TMP3 |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

### PROCESOS DE DEPURACIÓN

Durante la etapa de diseño del requerimiento se debe contemplar aquellas tablas, archivos, objetos o cualquier otro componente que debiera ser depurado periódicamente con el fin de evitar complicaciones afectando la disponibilidad del aplicativo involucrado.

| Tabla / Objeto / Archivo: | N.A. |
| --- | --- |
| Descripción: | N.A. |
| Tipo de Depuración: | N.A. |
| Periodicidad: | N.A. |
| Descripción breve del proceso de depuración: | N.A. |

### COPIAS DE SEGURIDAD O BACKUP

N.A.

## DESARROLLO DEL REQUERIMIENTO

Aplica la solución planteada en la sección de diseño.

### DETALLAR COMPONENTES ADICIONALES

N.A.

### DETALLAR FUNCIONALIDADES

N.A.

Lista de Programas, archivos, paquetes

N.A.

Lista de modificaciones hacia las bases de datos (Si incluyen script´s dilgenciar)

INSTALAR_CREATE_TABLE_PS_AA_INSCEX_TMP.SQL: Definición de las tablas C90OC.PS_AA_RC_INF_HST, C90OC.PS_AA_RC_INF_HST1, C90OC.PS_AA_RC_INF_HST2, C90OC.PS_AA_RC_INF_HST3.

Parametrizaciones de la aplicación

Definición Aplicativos

Definir la carpeta donde se escribirá el archivo log del proceso mediante la opción: Menú Principal > Integración > Parametrización Batch > Procesos > Definición Aplicativos.

Documentación de Arquitectura

N.A.

## ANEXOS

| ANEXOS Y REFERENCIAS | ANEXOS Y REFERENCIAS |
| --- | --- |
| CÓDIGO | DESCRIPCION |
|  |  |
|  |  |
|  |  |
|  |  |

## VERIFICACIONES ADICIONALES

N.A.

## CASOS DE PRUEBAS UNITARIAS

| ID | CASO DE PRUEBA | RESULTADO ESPERADO | APROBADO |
| --- | --- | --- | --- |
| 1 | Ejecutar el proceso AA_INSEX2_AE de CRM - Peoplesoft | El proceso termina correctamente, los productos registrados en la base de datos de CRM – Peoplesoft en el último mes, que no se encontraban inscritos a extracto digital, quedan inscritos con el correo electrónico principal del titular cuando existe. El log del proceso contiene los productos procesados y el resultado de la operación. | SI |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
