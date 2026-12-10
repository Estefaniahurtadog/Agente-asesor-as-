# TI -Ticha 173- Diseño detallado y desarrollo - Página Estado Operaciones de Servicio

> Automatic conversion from DOCX; check diagrams and images in the original.
> El archivo original contiene 2 imagen(es); su contenido visual no se convierte a texto.
> Fuente: `originales/crm/085-Occicliente/2. DyD/TI -Ticha 173- DDD - Página Estado Operaciones de Servicio.docx`

## CONTROL DE VERSIONES

| VERSION | FECHA | MODIFICACIÓN | RESPONSABLE | DIVULGACIÓN/ REGLAMENTACIÓN |
| --- | --- | --- | --- | --- |
| 1.0 | 19/12/2024 | Creación documento | Carlos Fabián Ulloa |  |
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
| Diseño detallado | Alfredo Cabal Aguirre | Chapter lead desarrollo Backend | 2024/12/20 |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

## TABLA DE CONTENIDO

## INTRODUCCIÓN

Este documento tiene como objetivo representar la solución al requerimiento de manera detallada en una aplicación específica.

Objetivo

Crear una Página que permita la modificación rápida del estado de la versión de las operaciones de servicio en la aplicación CRM Peoplesoft (Occicliente).

## DESCRIPCIÓN

Descripción del requerimiento:

En Peoplesoft CRM 9.1 es posible activar o desactivar las versiones de operaciones de servicio disponibles relacionadas con los servicios web expuestos o consumidos en la aplicación. Sin embargo, la página solo permite la actualización del estado una versión a la vez.

El Banco de Occidente requiere implementar una página que permita la actualización simultanea del estado de las versiones de operación de servicio correspondientes a los servicios personalizados para su uso a discreción.

Se implementará la página Administrar Oper. de Servicio disponible para el administrador de la aplicación mediante la opción del menú Menú Principal > Tools Occicliente > Administrar Oper. de Servicio.

Botón Filtrar: Es útil para listar las versiones de operación de servicio cuyo estado se requiere actualizar, valiéndose de la información suministrada en las cajas de texto Servicio, Operación de Servicio, Tipo Ruta y Estado. Se mantienen visibles los registros que tengan modificaciones pendientes de aplicar.

Botón Activar Seleccionados: Cambia a Activo el estado de los registros seleccionados.

Botón Inactivar Seleccionados: Cambia a Inactivo el estado de los registros seleccionados.

Botón Actualizar: Actualiza la grilla con los valores actualmente almacenados en la base de datos.

BotónGuardar: Solicita confirmación para aplicar los cambios realizados en la grilla en la base de datos.

## DISEÑO DETALLADO

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 1: | AA_PS_ADMSRVOPP_CFUG |
| Tipo: | Project |
| Tipo de Cambio: | Creación |
| Descripción: | Proyecto de Application Designer que contiene las modificaciones realizadas en la aplicación. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 2: | AA_PS_OPRSRVP_CMP |
| Tipo: | Component |
| Tipo de Cambio: | Creación |
| Descripción: | Contiene la página AA_PS_OPRSRVP_PG |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 3: | AA_PARAMETRIZACION |
| Tipo: | Menú |
| Tipo de Cambio: | Actualización |
| Descripción: | Componentes de configuración personalizados para la administración. |
| Modificación a Realizar: Adicionar el componente AA_PS_OPRSRVP_CMP. | Modificación a Realizar: Adicionar el componente AA_PS_OPRSRVP_CMP. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 4: | AA_PS_OPRSRVP_PG |
| Tipo: | Página |
| Tipo de Cambio: | Creación |
| Descripción: | Permite la modificación rápida del estado de la versión de las operaciones de servicio personalizadas. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 5: | AA_LB_OPSRV_WRK |
| Tipo: | Record |
| Tipo de Cambio: | Creación |
| Descripción: | Registro de trabajo con los campos habilitados para filtrar las versiones de operación de servicio. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 6: | AA_PS_OPSRVP_VW |
| Tipo: | Record |
| Tipo de Cambio: | Creación |
| Descripción: | Vista de base de datos con información de Operaciones de servicio personalizadas y sus versiones. |
| Modificación a Realizar: No aplica. | Modificación a Realizar: No aplica. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |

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

INSTALAR_CREATE_VIEW_PS_AA_PS_OPSRVP_VW.sql : Creación de la vista de base de datos PS_AA_PS_OPSRVP_VW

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
| 1 | Acceder la página y actualizar el estado de la versión de operaciones de Servicio. | Los estados quedan actualizados acorde con lo esperado. | SI |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
