# TI- TICHA 79 - Diseño detallado y desarrollo - Ajuste proceso novedades SARC

> Automatic conversion from DOCX; check diagrams and images in the original.
> El archivo original contiene 3 imagen(es); su contenido visual no se convierte a texto.
> Fuente: `originales/crm/085-Occicliente/2. DyD/TI- TICHA 79 - DDD - Ajuste proceso novedades SARC.docx`

## CONTROL DE VERSIONES

| VERSION | FECHA | MODIFICACIÓN | RESPONSABLE | DIVULGACIÓN/ REGLAMENTACIÓN |
| --- | --- | --- | --- | --- |
| 1.0 | 31/10/2023 | Creación documento | Carlos Fabián Ulloa |  |
|  |  |  |  |  |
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
| Diseño detallado | Alfredo Cabal | Chapter LEAD Desarrollo | 01/11/2023 |
|  |  |  |  |

## TABLA DE CONTENIDO

## INTRODUCCIÓN

Este documento tiene como objetivo representar la solución al requerimiento de manera detallada en una aplicación específica con sus dependencias, entradas y salidas. Así como los casos de pruebas unitarias realizadas en la solución.

Objetivo

Crear un proceso (Application Engine) que genere el archivo de novedades de clientes para SARC agregando las personas naturales y jurídicas creadas en Occicliente el día anterior a la fecha de ejecución del proceso.

## DESCRIPCIÓN

Descripción del requerimiento:

Crear un proceso (Application Engine) que genere el archivo de novedades de clientes para SARC agregando, a las novedades remitidas actualmente, las personas naturales y jurídicas creadas en Occicliente el día anterior a la fecha de ejecución del proceso:

El nuevo proceso reemplazará al proceso actual BOCU_GENCLSR en la generación del archivo diario de novedades ARCHIVOCLIENTESSARC_YYYYMMDDHHMISS.TXT.

| ID HU | Historia de Usuario | Criterios de aceptación |
| --- | --- | --- |
|  |  |  |

DISEÑO DETALLADO

Crear el Application Engine BOCU_GNCLSRN que generará el archivo ARCHIVOCLIENTESSARC_YYYYMMDDHHMISS.TXT con las novedades de clientes SARC (remitidas actualmente) más los registros correspondientes a las personas naturales y jurídicas creadas durante el día anterior a la ejecución del proceso.

El proceso permitirá la transferencia del archivo mediante protocolo ftp según la configuración estándar implementada en Occicliente.

### PROCESOS DE DEPURACIÓN

No Aplica.

### COPIAS DE SEGURIDAD O BACKUP

No Aplica.

## DESARROLLO DEL REQUERIMIENTO

Aplica la solución planteada en la sección de diseño

### DETALLAR COMPONENTES

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 1: | AA_CU_SARC_CFUG |
| Tipo: | Project |
| Tipo de Cambio: | Creación |
| Descripción: | Proyecto con los fuentes creados y modificados en atención del requerimiento |
| Modificación a realizar: No aplica | Modificación a realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 2: | BOCU_GNCLSRN |
| Tipo: | Application Engine |
| Tipo de Cambio: | Creación |
| Descripción: | Genera el archivo ARCHIVOCLIENTESSARC_YYYYMMDDHHMISS.TXT con las novedades de clientes SARC (remitidas actualmente) más los registros correspondientes a las personas naturales y jurídicas creadas durante el día anterior a la ejecución del proceso. |
| Modificación a realizar: No aplica | Modificación a realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 3: | AA_CLI_SARC_WRK |
| Tipo: | Record |
| Tipo de Cambio: | Creación |
| Descripción: | Registro de trabajo para procesar las novedades extraídas de la base. |
| Modificación a realizar: No aplica | Modificación a realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 4: | AA_CLI_SARC_SQL |
| Tipo: | SQL |
| Tipo de Cambio: | Creación |
| Descripción: | Extracción de la llave de los objetos a exportar en el archivo de novedades. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

### DETALLAR FUNCIONALIDADES

Lista de Programas, archivos, paquetes

No Aplica

Lista de modificaciones hacia la base de datos

No Aplica

Lista de Script´s y la descripción de lo que contiene cada uno.

No Aplica

Parametrizaciones de la aplicación

Configuración del Application Engine BOCU_GNCLSRN:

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
| 1 | Ejecutar Application Engine | El proceso termina con estado Correcto, genera y transmite el archivo ARCHIVOCLIENTESSARC_YYYYMMDDHHMISS.TXT de acuerdo con la configuración realizada y con la información solicitada. | SI |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
