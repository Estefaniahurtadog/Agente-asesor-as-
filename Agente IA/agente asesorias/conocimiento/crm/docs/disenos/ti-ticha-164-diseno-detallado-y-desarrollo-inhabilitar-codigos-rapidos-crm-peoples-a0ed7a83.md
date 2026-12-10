# TI - TICHA - 164 -Diseño detallado y desarrollo - Inhabilitar Códigos Rápidos CRM Peoplesoft

> Automatic conversion from DOCX; check diagrams and images in the original.
> El archivo original contiene 3 imagen(es); su contenido visual no se convierte a texto.
> Fuente: `originales/crm/085-Occicliente/2. DyD/TI - TICHA - 164 -DDD - Inhabilitar Códigos Rápidos CRM Peoplesoft.docx`

## CONTROL DE VERSIONES

| VERSION | FECHA | MODIFICACIÓN | RESPONSABLE | DIVULGACIÓN/ REGLAMENTACIÓN |
| --- | --- | --- | --- | --- |
| 1.0 | 01/10/2024 | Creación documento | Carlos Fabián Ulloa |  |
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
| Diseño detallado | Alfredo Cabal Aguirre | Chapter lead desarrollo Backend | 2024/10/04 |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

## TABLA DE CONTENIDO

## INTRODUCCIÓN

Este documento tiene como objetivo representar la solución al requerimiento de manera detallada en una aplicación específica.

Objetivo

Modificar la aplicación CRM – Peoplesoft, para que impida la radicación de expedientes para códigos rápidos marcados con estado inactivo, permitiendo el cierre de expedientes de esos códigos rápidos previamente registrados.

## DESCRIPCIÓN

Descripción del requerimiento:

Como una estrategia para la restricción de funcionalidad en la aplicación CRM - PeopleSoft con el ánimo de lograr el apagado paulatino de la aplicación se solicita que se impida la radicación de expedientes para códigos rápidos marcados con estado inactivo, permitiendo el cierre de expedientes de esos códigos rápidos previamente registrados.

## DISEÑO DETALLADO

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 1: | AA_RC_HU_051S_INACT_QCD_CFUG |
| Tipo: | Project |
| Tipo de Cambio: | Creación |
| Descripción: | Proyecto de Application Designer que contiene las modificaciones realizadas en la aplicación. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 2: | AA_RCCASESTY_VW |
| Tipo: | Record |
| Tipo de Cambio: | Modificación |
| Descripción: | Vista con los subtipos de caso disponibles para un expediente. |
| Modificación a Realizar: Permitir seleccionar un subtipo de caso para un expediente a pesar de que el código rápido se encuentre en estado Inactivo. | Modificación a Realizar: Permitir seleccionar un subtipo de caso para un expediente a pesar de que el código rápido se encuentre en estado Inactivo. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 3: | AA_RCCASETYP_VW |
| Tipo: | Record |
| Tipo de Cambio: | Modificación |
| Descripción: | Vista con los tipos de casos disponibles para un expediente. |
| Modificación a Realizar: Permitir seleccionar un tipo de caso para un expediente a pesar de que el código rápido se encuentre en estado Inactivo. | Modificación a Realizar: Permitir seleccionar un tipo de caso para un expediente a pesar de que el código rápido se encuentre en estado Inactivo. |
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

N.A.

Lista de Script´s y la descripción de lo que contiene cada uno.

INSTALAR_CREATE_VIEW_PS_AA_RCCASESTY_VW.sql

Actualización de la definición de la vista C90OC.PS_AA_RCCASESTY_VW.

INSTALAR_CREATE_VIEW_PS_AA_RCCASETYP_VW.sql

Actualización de la definición de la vista C90OC.PS_AA_RCCASETYP_VW.

Parametrizaciones de la aplicación

Actualizar el estado de los Códigos rápidos a Inactivo mediante la opción Menú Principal > Configuración de CRM > Datos de Productos > Centro de Contactos > Códigos Rápidos diligenciar el campo Código rápido y seleccionar el botón Buscar.

Una vez se despliegue la configuración del código rápido presionar el botón +, en la sección Descripción Código Rápido. En el nuevo registro cambiar el campo Estado al valor Inactivo, finalmente presionar el botón Guardar.  Se requiere el descarte del caché de los servidores de aplicación para que el cambio sea efectiva y completamente actualizado.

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
| 1 | Inactivar un Código rápido según lo indicado en la sección Parametrizaciones de la aplicación en este document y reiniciar el cache de los servidores de aplicación. | El Código Rápido ya no se encuentra disponible en la página de radicación de Expedientes lo que impide el registro de nuevos expedients para el Código Rápido actualizado. Los expedientes abiertos con el Código Rápido se pueden cerrar en condiciones normales. | SI |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
