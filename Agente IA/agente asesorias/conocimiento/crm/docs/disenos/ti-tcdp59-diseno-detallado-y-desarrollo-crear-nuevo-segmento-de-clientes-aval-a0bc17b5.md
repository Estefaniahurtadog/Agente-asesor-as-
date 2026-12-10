# TI - TCDP59 - Diseño detallado y desarrollo -  Crear nuevo segmento de clientes Aval

> Automatic conversion from DOCX; check diagrams and images in the original.
> El archivo original contiene 1 imagen(es); su contenido visual no se convierte a texto.
> Fuente: `originales/crm/085-Occicliente/2. DyD/TI - TCDP59 - DDD -  Crear nuevo segmento de clientes Aval.docx`

## CONTROL DE VERSIONES

| VERSION | FECHA | MODIFICACIÓN | RESPONSABLE | DIVULGACIÓN/ REGLAMENTACIÓN |
| --- | --- | --- | --- | --- |
| 1.0 | 27/05/2024 | Creación documento | Carlos Fabián Ulloa |  |

## APROBACIONES DEL COMITÉ DE DISEÑO DETALLADO

A continuación, se deben listar las personas que aprueban el diseño detallado del requerimiento para poder dar paso al desarrollo de este.

Comités de diseño:

Diseño detallado: Aprobaciones por COE (para el caso de servicios), director o coordinador, Infraestructura, Arquitectura, Seguridad de la Información en caso de que hayan participado en el requerimiento

| SECCIÓN | NOMBRE Y APELLIDO | CARGO Y ÁREA | FECHA DE APROBACIÓN |
| --- | --- | --- | --- |
| Diseño detallado | Alfredo Cabal |  | 28/05/2024 |
|  |  |  |  |

## TABLA DE CONTENIDO

## INTRODUCCIÓN

Este documento tiene como objetivo representar la solución al requerimiento de manera detallada en una aplicación específica con sus dependencias, entradas y salidas. Así como los casos de pruebas unitarias realizadas en la solución.

Objetivo

Crear un nuevo segmento de Banca Personal AV – MI GRUPO ES AVAL.

## DESCRIPCIÓN

Descripción del requerimiento:

Se requiere la modificación de la aplicación Occicliente creando un nuevo segmento de Banca Personal AV – MI GRUPO ES AVAL el cual va a servir para segmentar colaboradores del Grupo Aval y familiares de los colaboradores y la creación de dos (2) perfiles para Persona natural:

- Segmento AVAL – Colaboradores

- Segmento AVAL – Familiares

Las Historias de Usuario que se busca resolver son las contenidas en el Documento de especificación TI-TCDP-59 -Crear nuevo Segmento de clientes  AVAL -  FUR.docx, así:

| ID_HU | Historia de Usuario | Historia de Usuario |
| --- | --- | --- |
|  | Creación nuevo segmento "MI GRUPO ES AVAL" en CRM | Creación nuevo segmento "MI GRUPO ES AVAL" en CRM |
| Rol | Característica / Funcionalidad | Resultado |
| Yo como directora de segmento | Requiero la creación de un nuevo segmento de clientes llamado “MI GRUPO ES AVAL” en CRM (Occicliente) | El cual va a servir para segmentar colaboradores del Grupo Aval y familiares de los colaboradores. |
| Criterios de aceptación | Criterios de aceptación | Criterios de aceptación |
| 1 | El código del nuevo segmento en occicliente será: AV | El código del nuevo segmento en occicliente será: AV |
| 2 | La descripción del nuevo segmento será: “MI GRUPO ES AVAL” | La descripción del nuevo segmento será: “MI GRUPO ES AVAL” |
| 3 | La descripción corta del nuevo segmento será: PERSONAL | La descripción corta del nuevo segmento será: PERSONAL |
| 4 | No se implementará ninguna regla de negocio nueva para el segmento solicitado. | No se implementará ninguna regla de negocio nueva para el segmento solicitado. |
| Observaciones | Observaciones | Observaciones |
| 1 | Identificar los diferentes aplicativos bancos, canales y/o productos que se impactan al realizar el cambio en CRM, para poder garantizar que la información viaje correctamente en todo el flujo de aplicativos. Este documento se envía a todas las aplicaciones listadas en el glosario para que cada equipo ajuste/desarrolle/parametrice de acuerdo a este documento. | Identificar los diferentes aplicativos bancos, canales y/o productos que se impactan al realizar el cambio en CRM, para poder garantizar que la información viaje correctamente en todo el flujo de aplicativos. Este documento se envía a todas las aplicaciones listadas en el glosario para que cada equipo ajuste/desarrolle/parametrice de acuerdo a este documento. |

| ID_HU | Historia de Usuario | Historia de Usuario |
| --- | --- | --- |
|  | Creación perfiles en CRM | Creación perfiles en CRM |
| Rol | Característica / Funcionalidad | Resultado |
| Yo como directora de segmento | Requiero la creación de nuevos perfiles en Occicliente (CRM) | El cual va a servir para identificar los diferentes grupos del segmento nuevo "AVAL" |
| Criterios de aceptación | Criterios de aceptación | Criterios de aceptación |
| 1 | Los nuevos perfiles serán los siguientes: - Segmento AVAL – Colaboradores - Segmento AVAL - Familiares | Los nuevos perfiles serán los siguientes: - Segmento AVAL – Colaboradores - Segmento AVAL - Familiares |
| 2 | No se implementará ninguna regla de negocio nueva para los perfiles solicitados. | No se implementará ninguna regla de negocio nueva para los perfiles solicitados. |
| Observaciones | Observaciones | Observaciones |
| 1 | Identificar los diferentes aplicativos bancos, canales y/o productos que se impactan al realizar el cambio en CRM, para poder garantizar que la información viaje correctamente en todo el flujo de aplicativos. | Identificar los diferentes aplicativos bancos, canales y/o productos que se impactan al realizar el cambio en CRM, para poder garantizar que la información viaje correctamente en todo el flujo de aplicativos. |

DISEÑO DETALLADO

Los valores válidos para configuración de los segmentos en Occicliente queda definida así:

| CODIGO | CODIGO | DESCRIPCION | DESCRIPCION |
| --- | --- | --- | --- |
| AV | MI GRUPO ES AVAL | MI GRUPO ES AVAL |  |
| BC | BC | Corporativo | Corporativo |
| BE | BE | Empresarial Grande | Empresarial Grande |
| BI | BI | Empresarial Pyme | Empresarial Pyme |
| BM | BM | Personal Masiva | Personal Masiva |
| BO | BO | Gobierno | Gobierno |
| BP | BP | Preferente | Preferente |
| CB | CB | Selecto | Selecto |
| IC | IC | Institucional | Institucional |
| NP | NP | Banca Elite | Banca Elite |
| PR | PR | Preferente Plus | Preferente Plus |

### PROCESOS DE DEPURACIÓN

No Aplica.

### COPIAS DE SEGURIDAD O BACKUP

No Aplica.

## DESARROLLO DEL REQUERIMIENTO

Aplica la solución planteada en la sección de diseño

### DETALLAR COMPONENTES

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 1: | AA_TCDP59_CREA_SEG_AV_CFUG |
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
| Modificación a Realizar: Incluir las metas de los gerentes del segmento AV -Banca Aval. | Modificación a Realizar: Incluir las metas de los gerentes del segmento AV -Banca Aval. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 3: | AA_OV_CAS_AE |
| Tipo: | Application Engine |
| Tipo de Cambio: | Modificación |
| Descripción: | Información Clientes Asignados. |
| Modificación a Realizar: Incluir clientes del segmento AV – MI GRUPO ES AVAL. | Modificación a Realizar: Incluir clientes del segmento AV – MI GRUPO ES AVAL. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 4: | AA_OV_NCC_AE |
| Tipo: | Application Engine |
| Tipo de Cambio: | Modificación |
| Descripción: | Relación NIT - Centro Contable |
| Modificación a Realizar: Incluir clientes y gerentes del segmento AV - MI GRUPO ES AVAL. | Modificación a Realizar: Incluir clientes y gerentes del segmento AV - MI GRUPO ES AVAL. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 5: | AA_SEGMENTO_BANCA |
| Tipo: | Field |
| Tipo de Cambio: | Modificación |
| Descripción: | Segmento de banca |
| Modificación a Realizar: Incluir el segmento AV - MI GRUPO ES AVAL. | Modificación a Realizar: Incluir el segmento AV - MI GRUPO ES AVAL. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 6: | AA_SEGMTO_BCA_FUN |
| Tipo: | Field |
| Tipo de Cambio: | Modificación |
| Descripción: | Segmento de banca funcionario |
| Modificación a Realizar: Incluir el segmento AV - MI GRUPO ES AVAL. | Modificación a Realizar: Incluir el segmento AV - MI GRUPO ES AVAL. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 7: | AA_SUBSEGMENTO_BCA |
| Tipo: | Field |
| Tipo de Cambio: | Modificación |
| Descripción: | Segmento de banca |
| Modificación a Realizar: Incluir el segmento AV – MI GRUPO ES AVAL. | Modificación a Realizar: Incluir el segmento AV – MI GRUPO ES AVAL. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 8: | AA_DETGEROFI_VW, AA_GERCLIENT_VW, AA_GRNTCLIEN_VW, AA_OV_CCB_CLIBP, AA_OV_DAT_ZONAL, AA_OV_FUNAC_VW, AA_OV_NITSEG_VW, AA_OV_PRDBP_VW, AA_OV_PRDPBP_VW, AA_OV_VIBPPT_VW, AA_VINC_BP_VW |
| Tipo: | Record |
| Tipo de Cambio: | Modificación |
| Descripción: | Vistas de base de datos con definiciones de filtro relacionadas con segmento de banca. |
| Modificación a Realizar: Incluir el segmento AV - MI GRUPO ES AVAL. | Modificación a Realizar: Incluir el segmento AV - MI GRUPO ES AVAL. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 9: | AA_OV_WRK_90, AA_SEGMENTO_BCA, AA_OV_SEGSET_VW, RSF_WRK01 |
| Tipo: | Record |
| Tipo de Cambio: | Modificación |
| Descripción: | Librerías de funciones relacionadas con segmento de banca. |
| Modificación a Realizar: Tener en cuenta el segmento AV - MI GRUPO ES AVAL. | Modificación a Realizar: Tener en cuenta el segmento AV - MI GRUPO ES AVAL. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 10: | AA_OV_BILLETERA_SQL, AA_OV_CLIENTES_AUTOMATICO_SQL, AA_OV_FUNCIONARIOS_AUTOM_SQL, AA_OV_FUNCLIENTE_AUTOM_SQL, AA_OV_NITCC_AUTOMATICO_SQL, AA_OV_PRODPTOS_BP_SQL |
| Tipo: | SQL |
| Tipo de Cambio: | Modificación |
| Descripción: | Objetos SQL de peoplesoft con filtros relacionados al segmento de banca. |
| Modificación a Realizar: Tener en cuenta el segmento AV - MI GRUPO ES AVAL. | Modificación a Realizar: Tener en cuenta el segmento AV - MI GRUPO ES AVAL. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 11: | INSTALAR_REPLACE_VIEW_PS_AA_DETGEROFI_VW.sql, INSTALAR_REPLACE_VIEW_PS_AA_GERCLIENT_VW.sql, INSTALAR_REPLACE_VIEW_PS_AA_GRNTCLIEN_VW.sql, INSTALAR_REPLACE_VIEW_PS_AA_OV_CCB_CLIBP.sql, INSTALAR_REPLACE_VIEW_PS_AA_OV_DAT_ZONAL.sql, INSTALAR_REPLACE_VIEW_PS_AA_OV_FUNAC_VW.sql, INSTALAR_REPLACE_VIEW_PS_AA_OV_NITSEG_VW.sql, INSTALAR_REPLACE_VIEW_PS_AA_OV_PRDBP_VW.sql, INSTALAR_REPLACE_VIEW_PS_AA_OV_PRDPBP_VW.sql, INSTALAR_REPLACE_VIEW_PS_AA_OV_VIBPPT_VW.sql, INSTALAR_REPLACE_VIEW_PS_AA_VINC_BP_VW.sql |
| Tipo: | Script SQL |
| Tipo de Cambio: | Modificación |
| Descripción: | Vistas de base de datos con definiciones de filtro relacionadas con segmento de banca. |
| Modificación a Realizar: Incluir el segmento AV - MI GRUPO ES AVAL. | Modificación a Realizar: Incluir el segmento AV - MI GRUPO ES AVAL. |
| Parámetros de Entrada: No aplica | Parámetros de Entrada: No aplica |
| Parámetros de Salida: No aplica | Parámetros de Salida: No aplica |
| Anexos: | Anexos: |

| TI – 085 - Occicliente | TI – 085 - Occicliente |
| --- | --- |
| Componente 12: | DERIVED_RC_LAST |
| Tipo: | Record |
| Tipo de Cambio: | Modificación |
| Descripción: | Librería de funciones relacionadas con expedientes. |
| Modificación a Realizar: Mejorar log. | Modificación a Realizar: Mejorar log. |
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

Perfiles Persona Natural

Se configura en la página Valores XLAT, que se puede acceder por la ruta Menú Principal > People Tools > Utilidades > Administración > Valores XLAT para el campo AA_PERFIL_PN se deben agregar dos valores válidos uno para cada perfil adicional solicitado:

- Segmento AVAL – Colaboradores

- Segmento AVAL - Familiares.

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
