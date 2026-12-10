# TI-TICHA141 -Diseño detallado y desarrollo - AjustePaginasInformaciónFinanciera

> Automatic conversion from DOCX; check diagrams and images in the original.
> El archivo original contiene 4 imagen(es); su contenido visual no se convierte a texto.
> Fuente: `originales/crm/085-Occicliente/2. DyD/TI-TICHA141 -DDD - AjustePaginasInformaciónFinanciera.docx`

## CONTROL DE VERSIONES

| VERSION | FECHA | MODIFICACIÓN | RESPONSABLE | DIVULGACIÓN/ REGLAMENTACIÓN |
| --- | --- | --- | --- | --- |
| 1.0 | 12/08/2024 | Creación documento | Carlos Fabián Ulloa |  |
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
| Diseño detallado | Alfredo Cabal | Líder Desarrollo Backend |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

## TABLA DE CONTENIDO

## INTRODUCCIÓN

Este documento tiene como objetivo representar la solución al requerimiento de manera detallada en una aplicación específica con sus dependencias, entradas y salidas. Así como los casos de pruebas unitarias realizadas en la solución.

Objetivo

Modificar la página de información financiera de los clientes persona natural y jurídica despolegando los campos de auditoria Ultimo mantenimiento por y Ultima Modificación.

## DESCRIPCIÓN

Descripción del requerimiento:

El usuario solicita modificar la página información financiera de los clientes persona natural y jurídica desplegando los campos de auditoria (Ultimo mantenimiento por y Ultima Modificación) de las tablas PS_AA_PN_INF_FINAN y PS_AA_PJ_INF_FINAN respectivamente.

Persona natural:

Persona Jurídica:

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 1: | AA_TICHA141_AJT_PAG_INFIN_CFUG |
| Tipo: | Proyect |
| Tipo de Cambio: | Creación |
| Descripción: | Proyecto de Application Designer que contiene las modificaciones realizadas en la aplicación. |
| Modificación a Realizar: No Aplica | Modificación a Realizar: No Aplica |
| Parámetros de Entrada: No Aplica | Parámetros de Entrada: No Aplica |
| Parámetros de Salida: No Aplica | Parámetros de Salida: No Aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 2: | AA_DATOS_FNCIEROS |
| Tipo: | Page |
| Tipo de Cambio: | Modificación |
| Descripción: | Página del componente persona jurídica con la información financiera de la empresa. |
| Modificación a Realizar: Mostrar los campos de auditoria Ultimo mantenimiento por y Ultima Modificación de la tabla PS_AA_PJ_INF_FINAN | Modificación a Realizar: Mostrar los campos de auditoria Ultimo mantenimiento por y Ultima Modificación de la tabla PS_AA_PJ_INF_FINAN |
| Parámetros de Entrada: No Aplica | Parámetros de Entrada: No Aplica |
| Parámetros de Salida: No Aplica | Parámetros de Salida: No Aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 3: | AA_PN_INF_FINAN |
| Tipo: | Page |
| Tipo de Cambio: | Modificación |
| Descripción: | Página del componente persona natural con la información financiera de la persona. |
| Modificación a Realizar: Mostrar los campos de auditoria Ultimo mantenimiento por y Ultima Modificación de la tabla PS_AA_PN_INF_FINAN | Modificación a Realizar: Mostrar los campos de auditoria Ultimo mantenimiento por y Ultima Modificación de la tabla PS_AA_PN_INF_FINAN |
| Parámetros de Entrada: No Aplica | Parámetros de Entrada: No Aplica |
| Parámetros de Salida: No Aplica | Parámetros de Salida: No Aplica |
| Anexos: | Anexos: |

### PROCESOS DE DEPURACIÓN

No Aplica.

### COPIAS DE SEGURIDAD O BACKUP

No Aplica.

## DESARROLLO DEL REQUERIMIENTO

Aplica la solución planteada en la sección de diseño.

### DETALLAR COMPONENTES ADICIONALES

| Nombre del componente | Tipo |
| --- | --- |
|  |  |
|  |  |
|  |  |

### DETALLAR FUNCIONALIDADES

Lista de Programas, archivos, paquetes

N.A.

Lista de Script´s y la descripción de lo que contiene cada uno.

N.A.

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

## CASOS DE PRUEBAS UNITARIAS

| ID | CASO DE PRUEBA | RESULTADO ESPERADO | APROBADO |
| --- | --- | --- | --- |
| 1 | Consultar y actualizar datos financieros de persona natural | Se realiza la consulta y actualización de forma correcta, se visualizan los campos de auditoria solicitados. | SI |
| 2 | Consultar y actualizar datos financieros de persona jurídica | Se realiza la consulta y actualización de forma correcta, se visualizan los campos de auditoria solicitados. | SI x |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
