# TI - Diseño detallado y desarrollo - HU_PCC-72 Cargue Recurrente Extractos

> Automatic conversion from DOCX; check diagrams and images in the original.
> El archivo original contiene 1 imagen(es); su contenido visual no se convierte a texto.
> Fuente: `originales/crm/085-Occicliente/2. DyD/TI - DDD - HU_PCC-72 Cargue Recurrente Extractos.docx`

## CONTROL DE VERSIONES

| VERSION | FECHA | MODIFICACIÓN | RESPONSABLE | DIVULGACIÓN/ REGLAMENTACIÓN |
| --- | --- | --- | --- | --- |
| 1.0 | 23/05/2025 | Creación documento | Carlos Fabián Ulloa |  |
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
| Diseño detallado | Alfredo Cabal Aguirre | Chapter lead desarrollo Backend | 2025/05/26 |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

## TABLA DE CONTENIDO

## INTRODUCCIÓN

Este documento tiene como objetivo representar la solución al requerimiento de manera detallada en una aplicación específica.

Objetivo

Registrar en la tabla C90OC.PS_AA_CF_CRGSB_TBL los productos modificados en CRM Peoplesoft, en lo relacionado a métodos de contacto e indicador de envío de correspondencia.

## DESCRIPCIÓN

Descripción del requerimiento:

Se requiere registrar en la tabla de salida los productos contenidos en CRM Peoplesoft correspondientes a la lista de productos que genera extractos, cuyos métodos de contacto o indicador de envío de correspondencia haya sido modificado en el último periodo.

## DISEÑO DETALLADO

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 1: | AA_CF_HU_PCC72_EXT_SIEBEL_CFUG |
| Tipo: | Project |
| Tipo de Cambio: | Creación |
| Descripción: | Proyecto de Application Designer que contiene las modificaciones realizadas en la aplicación. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 2: |  |
| Tipo: | Application Engine |
| Tipo de Cambio: | Creación |
| Descripción: | Procesos para registrar en la tabla de salida C90OC.PS_AA_CF_CRGSB_TBL los productos contenidos en CRM Peoplesoft correspondientes a la lista de productos que genera extractos, cuyos métodos de contacto o indicador de envío de correspondencia haya sido modificado en el último periodo. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 3: | AA_CF_NVE_PROCESS.GBL |
| Tipo: | Component |
| Tipo de Cambio: | Creación |
| Descripción: | Contiene la página de solicitud de ejecución para el Application Engine BOCF_NVE_AE. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 4: | AA_EXT_ELCT_MN |
| Tipo: | Menu |
| Tipo de Cambio: | Modificación |
| Descripción: | Menú Extracto Electrónico, contiene los componentes para el administrador relacionados con esta funcionalidad. |
| Modificación a Realizar: adicionar el componente AA_CF_NVE_PROCESS.GBL | Modificación a Realizar: adicionar el componente AA_CF_NVE_PROCESS.GBL |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 5: | AA_CF_NVE_PROCESS |
| Tipo: | Page |
| Tipo de Cambio: | Creación |
| Descripción: | Menú Extracto Electrónico, contiene los componentes para el administrador relacionados con esta funcionalidad. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 6: |  |
| Tipo: | Record |
| Tipo de Cambio: | Creación |
| Descripción: | Registro SQL Temporary Table para almacenar de información de trabajo en del Application Engine implementado. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 7: |  |
| Tipo: | Record |
| Tipo de Cambio: | Creación |
| Descripción: | Registro de tabla SQL con las novedades identificadas en el último periodo. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 8: |  |
| Tipo: | Record |
| Tipo de Cambio: | Creación |
| Descripción: | Registro de trabajo utilizados como registro de estado en el Application Engine BOCF_NVE_AE. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 9: |  |
| Tipo: | Record |
| Tipo de Cambio: | Creación |
| Descripción: | Registro de tabla SQL utilizada como almacenamiento de los parámetros de ejecución del Application Engine BOCF_NVE_AE. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 10: | AA_PROC_NVE_TBL |
| Tipo: | Record |
| Tipo de Cambio: | Creación |
| Descripción: | Registro de tabla SQL para almacenar las instancias de proceso y parámetros de ejecución de cada petición del Application Engine BOCF_NVE_AE. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 11: | AA_CF_NVE_TBL |
| Tipo: | Record |
| Tipo de Cambio: | Creación |
| Descripción: | Registro de tabla SQL con los productos modificados identificados en cada ejecución del Application Engine BOCF_NVE_AE. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 13: |  |
| Tipo: | Script SQL |
| Tipo de Cambio: | Creación |
| Descripción: |  |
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

| INSTALAR_CREATE_TABLE_PS_ AA_CF_CRGSB_TBL.SQL: Creación de la tabla C90OC.PS_ AA_CF_CRGSB_TBL |
| --- |
| INSTALAR_CREATE TABLE_PS_ AA_CF_NVE_TBL.SQL: Creación de la tabla C90OC.PS_ AA_CF_NVE_TBL |
| INSTALAR_CREATE_TABLE_PS_AA_CF_NVE_TMP.SQL: Creación de la tabla C90OC.PS_ PS_AA_CF_NVE_TMP |
| INSTALAR_CREATE_TABLE_PS_ AA_PROC_NVE_TBL.SQL: Creación de la tabla C90OC.PS_AA_PROC_NVE_TBL |
| INSTALAR_CREATE TABLE_PS_ AA_CTRL_NVE_TBL.SQL: Creación de la tabla C90OC.PS_ AA_CTRL_NVE_TBL |

Parametrizaciones de la aplicación

N.A.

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
| 1 | Ejecutar el proceso reportar novedades de CM de productos implementado BOCF_NVE_AE mediante la opción > Menú Principal > Extractos Digitales > Proceso Novedades CM Productos. | El proceso termina correctamente, las novedades reportadas son registradas en la base de datos de CRM – Peoplesoft en la tabla C90OC.PS_AA_CF_CRGSB_TBL. | SI |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
