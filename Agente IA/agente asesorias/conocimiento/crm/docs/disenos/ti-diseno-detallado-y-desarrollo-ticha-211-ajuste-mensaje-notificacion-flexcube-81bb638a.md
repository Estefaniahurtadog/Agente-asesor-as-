# TI - Diseño detallado y desarrollo - TICHA - 211 - Ajuste mensaje notificación Flexcube

> Automatic conversion from DOCX; check diagrams and images in the original.
> El archivo original contiene 1 imagen(es); su contenido visual no se convierte a texto.
> Fuente: `originales/crm/085-Occicliente/2. DyD/TI - DDD - TICHA - 211 - Ajuste mensaje notificación Flexcube.docx`

## CONTROL DE VERSIONES

| VERSION | FECHA | MODIFICACIÓN | RESPONSABLE | DIVULGACIÓN/ REGLAMENTACIÓN |
| --- | --- | --- | --- | --- |
| 1.0 | 17/09/2025 | Creación documento | Carlos Fabián Ulloa |  |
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
| Diseño detallado | Alfredo Cabal Aguirre | Chapter lead desarrollo backend | 2025/09/17 |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

## TABLA DE CONTENIDO

## INTRODUCCIÓN

Este documento tiene como objetivo representar la solución al requerimiento de manera detallada en una aplicación específica.

Objetivo

Ajustar la generación del mensaje de notificación Flexcube correspondiente al servicio http://10.120.24.143:7805/GestionClienteCBSService/GestionClienteCBSPort, para evitar duplicidad en la información contenida.

## DESCRIPCIÓN

Descripción del requerimiento:

Se requiere ajustar la rutina de generación del mensaje Notificación Flexcube de tal forma que se evite la duplicidad en la información que en algunos casos se presenta.

## DISEÑO DETALLADO

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 1: | AA_CU_PM4817_MEJ_NOTIF_FC_CFUG |
| Tipo: | Project |
| Tipo de Cambio: | Creación |
| Descripción: | Proyecto de Application Designer que contiene las modificaciones realizadas en la aplicación. |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 6: | CNSBASEWSNOTICREAMODICLI_LT |
| Tipo: | Peoplesoft SQL |
| Tipo de Cambio: | Actualización |
| Descripción: | Sentencia para extraer los detalles incluidos en el mensaje de notificación Flexcube. |
| Modificación a Realizar: Ajuste para seleccionar únicamente métodos de contacto vigentes y así evitar que se duplique la información en el mensaje. | Modificación a Realizar: Ajuste para seleccionar únicamente métodos de contacto vigentes y así evitar que se duplique la información en el mensaje. |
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

N.A.

## CASOS DE PRUEBAS UNITARIAS

| ID | CASO DE PRUEBA | RESULTADO ESPERADO | APROBADO |
| --- | --- | --- | --- |
| 1 | Realizar modificaciones sucesivas e independientes de los campos Dirección Principal, Teléfono Principal, Correo Electrónico Principal | El mensaje de notificación es generado correctamente al Guardar los cambios, se muestra el mensaje “Cliente Notificado Flexcube” en cada caso. | SI |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
