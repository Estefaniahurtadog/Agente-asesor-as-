# TI - Diseño detallado y desarrollo - TICHA - 190 - AJUSTE C90OC.PKG_INTERFAZ_MONITOR

> Automatic conversion from DOCX; check diagrams and images in the original.
> El archivo original contiene 1 imagen(es); su contenido visual no se convierte a texto.
> Fuente: `originales/crm/085-Occicliente/2. DyD/TI - DDD - TICHA - 190 - AJUSTE C90OC.PKG_INTERFAZ_MONITOR.docx`

## CONTROL DE VERSIONES

| VERSION | FECHA | MODIFICACIÓN | RESPONSABLE | DIVULGACIÓN/ REGLAMENTACIÓN |
| --- | --- | --- | --- | --- |
| 1.0 | 6/05/2025 | Creación documento | Carlos Fabián Ulloa |  |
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
| Diseño detallado | Alfredo Cabal Aguirre | Chapter lead desarrollo Backend | 2025/05/06 |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

## TABLA DE CONTENIDO

## INTRODUCCIÓN

Este documento tiene como objetivo representar la solución al requerimiento de manera detallada en una aplicación específica.

Objetivo

Ajustar el paquete de base de datos C90OC.PKG_INTERFAZ_MONITOR de la base de datos de CRM Peoplesoft (Occicliente) para manejar adecuadamente los subsegmentos de banca configurados en el módulo Ventas de CRM Peoplesoft.

## DESCRIPCIÓN

Descripción del requerimiento:

Se requiere que los archivos generados por el paquete para la aplicación Monitor SIPLA contengan la información correspondiente a los nuevos subsegmentos de banca configurados en el módulo Ventas de CRM Peoplesoft.

## DISEÑO DETALLADO

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 1: | C90OC.PKG_INTERFAZ_MONITOR |
| Tipo: | Data Base Package |
| Tipo de Cambio: | Actualización |
| Descripción: | Generación de archivos para la interfaz Monitor SIPLA. |
| Modificación a Realizar: Incluir información del módulo Ventas de CRM Peoplesoft correspondiente a los nuevos subsegmentos de banca. | Modificación a Realizar: Incluir información del módulo Ventas de CRM Peoplesoft correspondiente a los nuevos subsegmentos de banca. |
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

C90OC.PKG_INTERFAZ_MONITOR Package

Paquete de base de datos encargado de generar los archivos diarios de interfaz para MONITOR SIPLA. Modificado para procesar adecuadamente subsegmentos del módulo Ventas de CRM Peoplesoft.

Lista de modificaciones hacia las bases de datos (Si incluyen script´s dilgenciar)

N.A. Se modifica el cuerpo del paquete PKG_INTERFAZ_MONITOR, para procesar adecuadamente subsegmentos del módulo Ventas de CRM Peoplesoft.

Lista de Script´s y la descripción de lo que contiene cada uno.

INSTALAR_PKG_INTERFAZ_MONITOR.V1.3.pkb y INSTALAR_PKG_INTERFAZ_MONITOR.V1.3.pks

Modificación del paquete para procesar adecuadamente subsegmentos del módulo Ventas de CRM Peoplesoft.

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
| 1 | Ejecutar Proceso interfaz monitor AA_INTMONITR, archivo Cliente Gerente | El proceso termina correctamente y los clientes asignados a gerentes configurados en los nuevos subsegmentos de banca son incluidos en el archivo generado. | SI |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
