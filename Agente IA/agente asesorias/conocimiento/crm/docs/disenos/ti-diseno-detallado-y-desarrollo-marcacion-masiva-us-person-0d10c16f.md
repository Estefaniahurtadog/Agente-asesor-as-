# TI - Diseño detallado y desarrollo -Marcación Masiva US Person

> Automatic conversion from DOCX; check diagrams and images in the original.
> El archivo original contiene 6 imagen(es); su contenido visual no se convierte a texto.
> Fuente: `originales/crm/085-Occicliente/2. DyD/TI - DDD -Marcación Masiva US Person.docx`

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

A continuación se deben listar las personas que aprueban el diseño detallado del requerimiento para poder dar paso al desarrollo del mismo.

Comités de diseño:

Diseño detallado: Aprobaciones por COE (para el caso de servicios), director o coordinador, Infraestructura, Arquitectura, Seguridad de la Información en caso que hayan participado en el requerimiento

| SECCIÓN | NOMBRE Y APELLIDO | CARGO Y ÁREA | FECHA DE APROBACIÓN |
| --- | --- | --- | --- |
| Diseño detallado | Alfredo Cabal Aguirre | Chapter lead desarrollo Backend | 2024/10/02 |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

## TABLA DE CONTENIDO

## INTRODUCCIÓN

Este documento tiene como objetivo representar la solución al requerimiento de manera detallada en una aplicación específica.

Objetivo

Modificar el Application Engine AA_CUCRCU_AE, para permitir realizar el poblamiento de forma masiva para los campos US PERSON, Residencia Fiscal, TIN y País Emisor del TIN para personas naturales y jurídicas registradas en la aplicación CRM Peoplesoft (Occicliente).

## DESCRIPCIÓN

Descripción del requerimiento:

El proceso de carga masiva de información para Cliente Único, permite el complemento y actualización de los datos habilitados, mediante el uso de plantillas, que, a su vez, permiten al usuario final configurar el diseño del archivo con la información que será actualizada masivamente.  El proceso se ejecuta a través de la opción > Menú Principal > Occicliente > Cargue > Ejecución Cargue CU, mediante la adición de un control de ejecución, la selección de una plantilla de ejecución y de un archivo a procesar:

Las plantillas de carga son diseñadas por el usuario final mediante la opción > Menú Principal > Occicliente > Cargue > Plantilla Cargue CU, donde el usuario puede elegir los campos que contendrá el archivo de carga, el objeto de gestión a actualizar, tipo de archivo etc. de acuerdo con sus posibilidades y necesidades.

Se requiere habilitar en la página Plantilla cargue CU los campos US PERSON, Residencia Fiscal, TIN y País Emisor del TIN y modificar el Application Engine AA_CUCRCU_AE,  de tal manera que sea posible realizar el poblamiento de forma masiva estos campos en CRM - Peoplesoft.

## DISEÑO DETALLADO

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 1: | AA_TUR266_ACT_USPERSON_CFUG |
| Tipo: | Project |
| Tipo de Cambio: | Creación |
| Descripción: | Proyecto de Application Designer que contiene las modificaciones realizadas en la aplicación. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 2: | AA_CUCRCU_AE |
| Tipo: | Application Engine |
| Tipo de Cambio: | Modificación |
| Descripción: | Proceso que permite la actualización masiva de algunos campos de personas naturales y jurídicas registradas en Occicliente. |
| Modificación a Realizar: Permitir el procesamiento adecuado para los campos US PERSON, Residencia Fiscal, TIN y País Emisor del TIN. | Modificación a Realizar: Permitir el procesamiento adecuado para los campos US PERSON, Residencia Fiscal, TIN y País Emisor del TIN. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 3: | AA_CUCRPNPRN_WK |
| Tipo: | Record |
| Tipo de Cambio: | Modificación |
| Descripción: | Registro de trabajo con los campos habilitados para actualizar a persona Natural |
| Modificación a Realizar: Agregar los campos US PERSON, Residencia Fiscal, TIN y País Emisor del TIN. | Modificación a Realizar: Agregar los campos US PERSON, Residencia Fiscal, TIN y País Emisor del TIN. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 4: | AA_CUCRPJPRN_WK |
| Tipo: | Record |
| Tipo de Cambio: | Modificación |
| Descripción: | Registro de trabajo con los campos habilitados para actualizar a persona Jurídica |
| Modificación a Realizar: Agregar los campos US PERSON, Residencia Fiscal, TIN y País Emisor del TIN. | Modificación a Realizar: Agregar los campos US PERSON, Residencia Fiscal, TIN y País Emisor del TIN. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 5: | AA_CUCRCUPNT_CMP |
| Tipo: | Component |
| Tipo de Cambio: | Modificación |
| Descripción: | Componente con la página de diseño de plantillas para cargues masivos de Cliente Único |
| Modificación a Realizar: Validar los campos US PERSON, Residencia Fiscal, TIN y País Emisor del TIN, en el diseño de las plantillas. | Modificación a Realizar: Validar los campos US PERSON, Residencia Fiscal, TIN y País Emisor del TIN, en el diseño de las plantillas. |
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

N.A.

Parametrizaciones de la aplicación

Configurar las plantillas de cargue de información US Peson – Residencia Fiscal para persona Natural y Jurídica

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
| 1 | Crear las plantillas de Persona Natural y Jurídica incluyendo los campos US PERSON, Residencia Fiscal, TIN y País Emisor del TIN. | Las plantillas se pueden crear correctamente. | SI |
| 2 | Ejecutar el proceso utilizando las plantillas creadas y los archivos correspondientes. | El proceso termina correctamente y la información es actualizada conforme al contenido de los archivos de carga y a la configuración de las plantillas correspondientes. | SI |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
