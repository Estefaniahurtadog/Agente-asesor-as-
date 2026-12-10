# TI - TICHA 85 - Diseño detallado y desarrollo - Mantenimiento Integration Broker

> Automatic conversion from DOCX; check diagrams and images in the original.
> El archivo original contiene 1 imagen(es); su contenido visual no se convierte a texto.
> Fuente: `originales/crm/085-Occicliente/2. DyD/TI - TICHA 85 - DDD - Mantenimiento Integration Broker.docx`

## CONTROL DE VERSIONES

| VERSION | FECHA | MODIFICACIÓN | RESPONSABLE | DIVULGACIÓN/ REGLAMENTACIÓN |
| --- | --- | --- | --- | --- |
| 1.0 | 23/01/2024 | Creación documento | Carlos Fabián Ulloa |  |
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
| Diseño detallado | Alfredo Cabal Aguirre | Chapter Lead Desarrollo Tecnología |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

## TABLA DE CONTENIDO

## INTRODUCCIÓN

Este documento tiene como objetivo representar la solución al requerimiento de manera detallada en una aplicación específica con sus dependencias, entradas y salidas. Así como los casos de pruebas unitarias realizadas en la solución.

Objetivo

Realizar mantenimiento rutinario anual del Integration Broker de la aplicación Occicliente.

## DESCRIPCIÓN

Descripción del requerimiento:

Se requiere realizar mantenimiento rutinario anual del Integration Broker de la aplicación Occicliente.

## DISEÑO DETALLADO

Con el fin de descartar información no utilizada y disminuir el espacio ocupado en la base de datos de Occicliente se realizará la limpieza de las tablas del Monitor de Operaciones de Servicio, posterior a su almacenamiento en backup que permite su recuperación en caso de ser necesario.

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 1: | appmsgpurgeall_BDO.sql |
| Tipo: | Script |
| Tipo de Cambio: | Nuevo |
| Descripción: | Limpia las tablas del Monitor de Operaciones de Servicio |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

### PROCESOS DE DEPURACIÓN

No Aplica.

### COPIAS DE SEGURIDAD O BACKUP

C90OC.PSAPMSGPUBHDR

C90OC.PSAPMSGPUBDATA

C90OC.PSAPMSGPUBCON

C90OC.PSAPMSGSUBCON

C90OC.PSAPMSGPUBERR

C90OC.PSAPMSGPUBERRP

C90OC.PSAPMSGPUBCERR

C90OC.PSAPMSGPUBCERRP

C90OC.PSAPMSGSUBCERR

C90OC.PSAPMSGSUBCERRP

C90OC.PSAPMSGPCONDATA

C90OC.PSAPMSGSCONDATA

C90OC.PSIBERR

C90OC.PSIBERRP

C90OC.PSIBLOGHDR

C90OC.PSIBLOGDATA

C90OC.PSIBLOGERR

C90OC.PSIBLOGERRP

C90OC.PSIBLOGIBINFO

C90OC.PSAPMSGARCHPH

C90OC.PSAPMSGARCHPD

C90OC.PSAPMSGARCHPC

C90OC.PSAPMSGARCHSC

C90OC.PSAPMSGARCHPT

C90OC.PSAPMSGARCHST

C90OC.PSIBLOGHDRARCH

C90OC.PSIBLOGDATAARCH

C90OC.PSIBLOGIBINFOAR

## DESARROLLO DEL REQUERIMIENTO

Aplica la solución planteada en la sección de diseño

### DETALLAR COMPONENTES ADICIONALES

| Nombre del componente | Tipo |
| --- | --- |
|  |  |
|  |  |
|  |  |
|  |  |

### DETALLAR FUNCIONALIDADES

Lista de Programas, archivos, paquetes

No Aplica

Lista de modificaciones hacia la base de datos

No Aplica

Lista de Script´s y la descripción de lo que contiene cada uno.

appmsgpurgeall_BDO.sql: Limpia las tablas del Monitor de Operaciones de Servicio

Parametrizaciones de la aplicación

No Aplica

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
| 1 | Hacer uso de los servicios expuestos y consumidos, en línea y asincrónicos. | Los servicios tienen una respuesta sin error. La información del consumo de los servicios se puede consultar en el Monitor de Operaciones de Servicios para aquellos configurados para ello. | SI |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
