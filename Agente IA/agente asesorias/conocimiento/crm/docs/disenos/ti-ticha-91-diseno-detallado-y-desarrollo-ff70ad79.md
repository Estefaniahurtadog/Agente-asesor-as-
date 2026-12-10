# TI - TICHA-91 - Diseño detallado y desarrollo

> Automatic conversion from DOCX; check diagrams and images in the original.
> El archivo original contiene 15 imagen(es); su contenido visual no se convierte a texto.
> Fuente: `originales/crm/085-Occicliente/2. DyD/TI - TICHA-91 - DDD.docx`

## CONTROL DE VERSIONES

| VERSION | FECHA | MODIFICACIÓN | RESPONSABLE | DIVULGACIÓN/ REGLAMENTACIÓN |
| --- | --- | --- | --- | --- |
| 1.0 | 20/02/2024 | Creación documento | Carlos Fabián Ulloa |  |
|  |  |  |  |  |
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
| Diseño detallado | Alfredo Cabal | Chapter Lead Backend | 2024/02/21 |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

## TABLA DE CONTENIDO

## INTRODUCCIÓN

Este documento tiene como objetivo representar la solución al requerimiento de manera detallada en  una aplicación específica.

Objetivo

Modificar el Application Engine AA_CUCRCU_AE, para permitir realizar el poblamiento de forma masiva para el campo Tipo de Persona para personas naturales registradas en la aplicación CRM Occicliente.

## DESCRIPCIÓN

Descripción del requerimiento:

El proceso de carga masiva de información para Cliente Único, permite el complemento y actualización de los datos habilitados, mediante el uso de plantillas, que permiten al usuario final configurar el diseño del archivo con la información que será actualizada masivamente.  El proceso se ejecuta mediante la opción > Menú Principal > Occicliente > Cargue > Ejecución Cargue CU, mediante la adición de un control de ejecución, la selección de una plantilla de ejecución y la selección de un archivo a procesar:

Las plantillas de carga son diseñadas por el usuario final mediante la opción > Menú Principal > Occicliente > Cargue > Plantilla Cargue CU, donde el usuario puede elegir los campos que contendrá el archivo de carga, el objeto de gestión a actualizar, tipo de archivo etc. de acuerdo con sus posibilidades y necesidades.

Se requiere habilitar en la página Plantilla cargue CU el campo Tipo de Persona y modificar el Application Engine AA_CUCRCU_AE, de tal manera que sea posible realizar el poblamiento de forma masiva estos campos de persona natural en Occicliente.

## DISEÑO DETALLADO

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 1: | AA_CU_TICHA91_MODCRGMSV_CFUG |
| Tipo: | Project |
| Tipo de Cambio: | Creación |
| Descripción: | Contiene los objetos y el software creado y modificado con el fin de implementar el requerimiento. |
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
| Modificación a Realizar: Permitir el procesamiento adecuado para el campo Tipo de Persona. | Modificación a Realizar: Permitir el procesamiento adecuado para el campo Tipo de Persona. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 3: | AA_CUCRPNPRN_WK |
| Tipo: | Record |
| Tipo de Cambio: | Modificación |
| Descripción: | Registro de trabajo con los campos habilitados para actualizar a persona natural |
| Modificación a Realizar: Agregar el campo Tipo de Persona. | Modificación a Realizar: Agregar el campo Tipo de Persona. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |

### PROCESOS DE DEPURACIÓN

No Aplica

### COPIAS DE SEGURIDAD O BACKUP

No Aplica

## DESARROLLO DEL REQUERIMIENTO

### DETALLAR COMPONENTES ADICIONALES

No Aplica.

### DETALLAR FUNCIONALIDADES

Lista de Programas, archivos, paquetes

AA_CUCRPNPRN_WK Record

Registro de trabajo con los campos habilitados para actualizar persona natural. Modificado agregando el campo AA_TIPO_PERS_SIPLA.

AA_CUCRCU_AE Application Engine

Proceso que permite la actualización masiva de algunos campos de personas naturales y jurídicas registradas en Occicliente.  Modificado para permitir el procesamiento adecuado para el campo Tipo de Persona.

Lista de modificaciones hacia la bases de datos.

No Aplica

Lista de script´s y la descripción de lo que contiene cada uno.

No Aplica

Parametrizaciones de la aplicación.

Las plantillas de carga son diseñadas por el usuario final mediante la opción > Menú Principal > Occicliente > Cargue > Plantilla Cargue CU, donde el usuario puede elegir los campos que contendrá el archivo de carga, el objeto de gestión a actualizar, tipo de archivo etc. de acuerdo con sus posibilidades y necesidades.

Para la carga del campo Tipo de Persona, el usuario debe crear o modificar una plantilla existente, adicionando los campos requeridos en actualización, que ahora se encuentran disponibles para su elección en la página Plantilla cargue CU.

Documentación de Arquitectura.

No aplica

## ANEXOS

| ANEXOS Y REFERENCIAS | ANEXOS Y REFERENCIAS |
| --- | --- |
| CÓDIGO | DESCRIPCION |
|  |  |
|  |  |
|  |  |
|  |  |

## VERIFICACIONES ADICIONALES

No aplica

## CASOS DE PRUEBAS UNITARIAS

| ID | CASO DE PRUEBA | RESULTADO ESPERADO | APROBADO |
| --- | --- | --- | --- |
| 1 | Crear plantilla incluyendo el campo nuevo Tipo de Persona | El campo Tipo de Persona se encuentran en la lista de selección para el registro AA_CUCRPNPRN_WK – Información Básica PN | SI |

| ID | CASO DE PRUEBA | RESULTADO ESPERADO | APROBADO |
| --- | --- | --- | --- |
| 2 | Crear archivo de carga y ejecutar proceso de carga para el campo Tipo de Persona con base en la plantilla creada en el caso de prueba inicial. | Los campos incluidos en la plantilla y el archivo, son actualizados correctamente en la base de datos para los clientes del archivo. | SI |

Datos iniciales

CC;1112770674;

CC;1112621962;

CC;9099900;

Archivo para la carga

Ejecución del proceso

Datos Actualizados

CC;1112770674;NP

CC;1112621962;NP

CC;9099900;PE
