# TI - TCDP13 - Diseño detallado y desarrollo -  Modificación y Creación de segmentos en CRM

> Automatic conversion from DOCX; check diagrams and images in the original.
> El archivo original contiene 9 imagen(es); su contenido visual no se convierte a texto.
> Fuente: `originales/crm/085-Occicliente/2. DyD/TI - TCDP13 - DDD -  Modificación y Creación de segmentos en CRM.docx`

## CONTROL DE VERSIONES

| VERSION | FECHA | MODIFICACIÓN | RESPONSABLE | DIVULGACIÓN/ REGLAMENTACIÓN |
| --- | --- | --- | --- | --- |
| 1.0 | 11/03/2024 | Creación documento | Carlos Fabián Ulloa |  |

## APROBACIONES DEL COMITÉ DE DISEÑO DETALLADO

A continuación, se deben listar las personas que aprueban el diseño detallado del requerimiento para poder dar paso al desarrollo del mismo.

Comités de diseño:

Diseño detallado: Aprobaciones por COE (para el caso de servicios), director o coordinador, Infraestructura, Arquitectura, Seguridad de la Información en caso de que hayan participado en el requerimiento

| SECCIÓN | NOMBRE Y APELLIDO | CARGO Y ÁREA | FECHA DE APROBACIÓN |
| --- | --- | --- | --- |
| Diseño detallado | Alfredo Cabal |  | 12/03/2024 |
|  |  |  |  |

## TABLA DE CONTENIDO

## INTRODUCCIÓN

Este documento tiene como objetivo representar la solución al requerimiento de manera detallada en una aplicación específica con sus dependencias, entradas y salidas. Así como los casos de pruebas unitarias realizadas en la solución.

Objetivo

Crear un nuevo segmento de Banca Personal CB – Selecto y renombrar los segmentos PR - Preferente y BP - Advance como PR - Preferente Plus y BP - Preferente respectivamente.

## DESCRIPCIÓN

Descripción del requerimiento:

Se requiere la modificación de la aplicación Occicliente creando un nuevo segmento de Banca Personal CB – Selecto el cual va a servir para segmentar colaboradores del banco de occidente, filiales y familiares de los colaboradores.

También se requiere la modificación de la aplicación Occicliente actualizando la descripción de los segmentos PR - Preferente y BP - Advance como PR - Preferente Plus y BP - Preferente respectivamente, para tener una segmentación de clientes.

Las Historias de Usuario que se busca resolver son las contenidas en el Documento de especificación TI - TCDP-13 - Modificación y Creación de segmentos en CRM - Documento FUR.docx, así:

| ID_HU | Historia de Usuario | Historia de Usuario |
| --- | --- | --- |
| TCDP-14 | Modificación nombres de segmentos en CRM | Modificación nombres de segmentos en CRM |
| Rol | Característica / Funcionalidad | Resultado |
| Yo como directora de segmento | Requiero modificar el nombre de los siguientes segmentos en CRM (Occicliente). | Para tener una segmentación de clientes |
| Criterios de aceptación | Criterios de aceptación | Criterios de aceptación |
| 1 | El segmento que existe hoy en día que está nombrado como “Preferente” cambiaría el nombre a “Preferente Plus”. | El segmento que existe hoy en día que está nombrado como “Preferente” cambiaría el nombre a “Preferente Plus”. |
| 2 | El segmento que existe hoy en día que está nombrado como “Advance” cambiaría el nombre a “Preferente”. | El segmento que existe hoy en día que está nombrado como “Advance” cambiaría el nombre a “Preferente”. |
| Observaciones | Observaciones | Observaciones |
| 1 | Identificar los diferentes aplicativos banco, canales y/o productos que se impactan al realizar el cambio en CRM, para poder garantizar que la información viaje correctamente en todo el flujo de aplicativos. | Identificar los diferentes aplicativos banco, canales y/o productos que se impactan al realizar el cambio en CRM, para poder garantizar que la información viaje correctamente en todo el flujo de aplicativos. |

| ID_HU | Historia de Usuario | Historia de Usuario |
| --- | --- | --- |
| TCDP-15 | Creación nuevo segmento "Selecto" en CRM | Creación nuevo segmento "Selecto" en CRM |
| Rol | Característica / Funcionalidad | Resultado |
| Yo como directora de segmento | Requiero la creación de un nuevo segmento de clientes llamado “Selecto” en CRM (Occicliente) | El cual va a servir para segmentar colaboradores del banco de occidente, filiales y familiares de los colaboradores. |
| Criterios de aceptación | Criterios de aceptación | Criterios de aceptación |
| 1 | Para cada grupo: colaboradores, filiales y familiares se requiere una marcación de perfil para poder asignar diferentes beneficios dependiendo a que grupo pertenecen. | Para cada grupo: colaboradores, filiales y familiares se requiere una marcación de perfil para poder asignar diferentes beneficios dependiendo a que grupo pertenecen. |
| Observaciones | Observaciones | Observaciones |
| 1 | Identificar los diferentes aplicativos banco, canales y/o productos que se impactan al realizar el cambio en CRM, para poder garantizar que la información viaje correctamente en todo el flujo de aplicativos. | Identificar los diferentes aplicativos banco, canales y/o productos que se impactan al realizar el cambio en CRM, para poder garantizar que la información viaje correctamente en todo el flujo de aplicativos. |

DISEÑO DETALLADO

Los valores válidos para configuración de los segmentos en Occicliente definida así:

| CODIGO | DESCRIPCION |
| --- | --- |
| BC | Corporativo |
| BE | Empresarial Grande |
| BI | Empresarial Pyme |
| BM | Personal Masiva |
| BO | Gobierno |
| BP | Preferente |
| CB | Selecto |
| IC | Institucional |
| NP | Banca Elite |
| PR | Preferente Plus |

### PROCESOS DE DEPURACIÓN

No Aplica.

### COPIAS DE SEGURIDAD O BACKUP

No Aplica.

## DESARROLLO DEL REQUERIMIENTO

Aplica la solución planteada en la sección de diseño

### DETALLAR COMPONENTES

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 1: | AA_TCDP13_ACT_SEG_BP_CFUG |
| Tipo: | Project |
| Tipo de Cambio: | Creación |
| Descripción: | Proyecto con la lista de los objetos de la aplicación modificados para lograr la implementación del requerimiento |
| Modificación a Realizar: No aplica | Modificación a Realizar: No aplica |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 2: | AA_ETC_PTOS |
| Tipo: | Application Engine |
| Tipo de Cambio: | Modificación |
| Descripción: | Extracción de puntos por gerente - Actualiza tablas reporte |
| Modificación a Realizar: Incluir las metas de los gerentes del segmento CB - Selecto. | Modificación a Realizar: Incluir las metas de los gerentes del segmento CB - Selecto. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 3: | AA_OV_CAS_AE |
| Tipo: | Application Engine |
| Tipo de Cambio: | Modificación |
| Descripción: | INFORMACIÓN CLIENTES ASIGNADOS. |
| Modificación a Realizar: Incluir clientes del segmento CB - Selecto. | Modificación a Realizar: Incluir clientes del segmento CB - Selecto. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 4: | AA_OV_NCC_AE |
| Tipo: | Application Engine |
| Tipo de Cambio: | Modificación |
| Descripción: | Relación NIT - Centro Contable |
| Modificación a Realizar: Incluir clientes y gerentes del segmento CB - Selecto. | Modificación a Realizar: Incluir clientes y gerentes del segmento CB - Selecto. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 5: | AA_SEGMENTO_BANCA |
| Tipo: | Field |
| Tipo de Cambio: | Modificación |
| Descripción: | Segmento de banca |
| Modificación a Realizar: Incluir el segmento CB – Selecto y renombrar los segmentos PR - Preferente Plus y BP – Preferente. | Modificación a Realizar: Incluir el segmento CB – Selecto y renombrar los segmentos PR - Preferente Plus y BP – Preferente. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 6: | AA_SEGMTO_BCA_FUN |
| Tipo: | Field |
| Tipo de Cambio: | Modificación |
| Descripción: | Segmento de banca funcionario |
| Modificación a Realizar: Incluir el segmento CB – Selecto y renombrar los segmentos PR - Preferente Plus y BP – Preferente. | Modificación a Realizar: Incluir el segmento CB – Selecto y renombrar los segmentos PR - Preferente Plus y BP – Preferente. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 7: | AA_SUBSEGMENTO_BCA |
| Tipo: | Field |
| Tipo de Cambio: | Modificación |
| Descripción: | Segmento de banca |
| Modificación a Realizar: Incluir el segmento CB – Selecto y renombrar los segmentos PR - Preferente Plus y BP – Preferente. | Modificación a Realizar: Incluir el segmento CB – Selecto y renombrar los segmentos PR - Preferente Plus y BP – Preferente. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 8: | AA_DETGEROFI_VW, AA_GERCLIENT_VW, AA_GRNTCLIEN_VW, AA_OV_CCB_CLIBP, AA_OV_DAT_ZONAL, AA_OV_FUNAC_VW, AA_OV_NITSEG_VW, AA_OV_PRDBP_VW, AA_OV_PRDPBP_VW, AA_OV_VIBPPT_VW, AA_VINC_BP_VW |
| Tipo: | Record |
| Tipo de Cambio: | Modificación |
| Descripción: | Vistas de base de datos con definiciones de filtro relacionadas con segmento de banca. |
| Modificación a Realizar: Incluir el segmento CB – Selecto. | Modificación a Realizar: Incluir el segmento CB – Selecto. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 9: | AA_OV_WRK_90, AA_SEGMENTO_BCA, AA_OV_SEGSET_VW, RSF_WRK01 |
| Tipo: | Record |
| Tipo de Cambio: | Modificación |
| Descripción: | Librerías de funciones relacionadas con segmento de banca. |
| Modificación a Realizar: Tener en cuenta el segmento CB – Selecto. | Modificación a Realizar: Tener en cuenta el segmento CB – Selecto. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 10: | AA_OV_BILLETERA_SQL, AA_OV_CLIENTES_AUTOMATICO_SQL, AA_OV_FUNCIONARIOS_AUTOM_SQL, AA_OV_FUNCLIENTE_AUTOM_SQL, AA_OV_NITCC_AUTOMATICO_SQL, AA_OV_PRODPTOS_BP_SQL |
| Tipo: | SQL |
| Tipo de Cambio: | Modificación |
| Descripción: | Objetos SQL de peoplesoft con filtros relacionados al segmento de banca. |
| Modificación a Realizar: Tener en cuenta el segmento CB – Selecto. | Modificación a Realizar: Tener en cuenta el segmento CB – Selecto. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 11: | INSTALAR_REPLACE_VIEW_PS_AA_DETGEROFI_VW.sql, INSTALAR_REPLACE_VIEW_PS_AA_GERCLIENT_VW.sql, INSTALAR_REPLACE_VIEW_PS_AA_GRNTCLIEN_VW.sql, INSTALAR_REPLACE_VIEW_PS_AA_OV_CCB_CLIBP.sql, INSTALAR_REPLACE_VIEW_PS_AA_OV_DAT_ZONAL.sql, INSTALAR_REPLACE_VIEW_PS_AA_OV_FUNAC_VW.sql, INSTALAR_REPLACE_VIEW_PS_AA_OV_NITSEG_VW.sql, INSTALAR_REPLACE_VIEW_PS_AA_OV_PRDBP_VW.sql, INSTALAR_REPLACE_VIEW_PS_AA_OV_PRDPBP_VW.sql, INSTALAR_REPLACE_VIEW_PS_AA_OV_VIBPPT_VW.sql, INSTALAR_REPLACE_VIEW_PS_AA_VINC_BP_VW.sql |
| Tipo: | Script SQL |
| Tipo de Cambio: | Modificación |
| Descripción: | Vistas de base de datos con definiciones de filtro relacionadas con segmento de banca. |
| Modificación a Realizar: Incluir el segmento CB – Selecto. | Modificación a Realizar: Incluir el segmento CB – Selecto. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

### DETALLAR FUNCIONALIDADES

Lista de Programas, archivos, paquetes

No Aplica

Lista de modificaciones hacia la base de datos

No Aplica

Lista de Script´s y la descripción de lo que contiene cada uno.

INSTALAR_REPLACE_VIEW_PS_AA_DETGEROFI_VW.sql

Definición de la vista C90OC.PS_AA_DETGEROFI_VW.

INSTALAR_REPLACE_VIEW_PS_AA_GERCLIENT_VW.sql

Definición de la vista C90OC.PS_AA_GERCLIENT_VW.

INSTALAR_REPLACE_VIEW_PS_AA_GRNTCLIEN_VW.sql

Definición de la vista C90OC.PS_AA_GRNTCLIEN_VW.

INSTALAR_REPLACE_VIEW_PS_AA_OV_CCB_CLIBP.sql

Definición de la vista C90OC.PS_AA_OV_CCB_CLIBP.

INSTALAR_REPLACE_VIEW_PS_AA_OV_DAT_ZONAL.sql

Definición de la vista C90OC.PS_AA_OV_DAT_ZONAL.

INSTALAR_REPLACE_VIEW_PS_AA_OV_FUNAC_VW.sql

Definición de la vista C90OC.PS_AA_OV_FUNAC_VW.

INSTALAR_REPLACE_VIEW_PS_AA_OV_NITSEG_VW.sql

Definición de la vista C90OC.PS_AA_OV_NITSEG_VW.

INSTALAR_REPLACE_VIEW_PS_AA_OV_PRDBP_VW.sql

Definición de la vista C90OC.PS_AA_OV_PRDBP_VW.

INSTALAR_REPLACE_VIEW_PS_AA_OV_PRDPBP_VW.sql

Definición de la vista C90OC.PS_AA_OV_PRDPBP_VW.

INSTALAR_REPLACE_VIEW_PS_AA_OV_VIBPPT_VW.sql

Definición de la vista C90OC.PS_AA_OV_VIBPPT_VW.

INSTALAR_REPLACE_VIEW_PS_AA_VINC_BP_VW.sql

Definición de la vista C90OC.PS_AA_VINC_BP_VW.

Parametrizaciones de la aplicación

Parámetros de configuración

Prioridad Segmento Banca

Se configura en la página Prioridad Segmento Banca, que se puede acceder por la ruta Menú Principal > Configuración de CRM > Datos de Productos > Ventas > Venta Potencial y Oportunidad > Parametrizaciones Adicionales > Prioridad Segmento Banca

Días de Captura

Se configura en la página Dias de Captura, que se puede acceder por la ruta Menú Principal > Configuración de CRM > Datos de Productos > Ventas > Venta Potencial y Oportunidad > Parametrizaciones Adicionales > Dias de Captura.

Metas

Se configura en la página Parametrización Metas, que se puede acceder por la ruta Menú Principal > Configuración de CRM > Datos de Productos > Ventas > Venta Potencial y Oportunidad > Parametrizaciones Adicionales > Parametrización Metas.

Vigencia Venta Potencial

Se configura en la página Vigencia Venta Potencial, que se puede acceder por la ruta Menú Principal > Configuración de CRM > Datos de Productos > Ventas > Venta Potencial y Oportunidad > Parametrizaciones Adicionales > Vigencia Venta Potencial.

Segmentos por Producto

Se configura en la página Definición Productos, que se puede acceder por la ruta Menú Principal > Productos de CRM > Definición Productos.

Productos vs Puntos

Se configura en la página Param. Productos vs Puntos, que se puede acceder por la ruta Menú Principal > Configuración de CRM > Datos de Productos > Ventas > Venta Potencial y Oportunidad > Parametrizaciones Adicionales > Param. Productos vs Puntos.

Prioridad Casos por Segmento

Se configura en la página Prioridad de Caso por Segmento, que se puede acceder por la ruta Menú Principal > Configuración de CRM > Datos de Productos > Centro de Contactos > Prioridad de Caso por Segmento.

Clase Entidad

Se configura en la página Clase Entidad, que se puede acceder por la ruta Menú Principal > Configuración de CRM > Definiciones Comunes > Cliente > Clase Entidad.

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
| 1 | Configuración del nuevo segmento en la aplicación | Se realiza la configuración indicada en la sección Parametrización de este documento sin presentar errores. | SI |
| 2 | Crear gerente de ventas para el nuevo segmento | El gerente se puede crear y asignar a un equipo de ventas. | SI |
| 3 | Crear Ventas Potenciales y Oportunidades correspondientes al nuevo segmento. | Se crean las ventas Potenciales y Oportunidades sin error | SI |
| 4 | Asignación de Clientes en el nuevo segmento | Se asignan clientes en el nuevo segmento, la asignación es visible en los reportes correspondientes | SI |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
