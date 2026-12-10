# Bitacora de procesos CRM - 2021

> Conversion de la hoja `Bitacora CRM 2021`. Fuente original: `originales/crm/bitacoras/Bitacora - Occicliente 2021 5.xlsx`.
> Metadatos de origen: creado 2015-01-02 13:13:41; modificado 2026-09-10 21:53:42.
> La bitacora documenta procesos programados e integraciones; sus horarios y tareas deben validarse antes de considerarse vigentes.

Registros no vacios: 81.

| I-O-P | Dias Ejecución | Hora Ejecución | USR | JOB | Nombre Aplication Engine | Aplicación | Descripción | Carpetas del proceso | Archivos Utilizados |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| I | Lunes-Viernes | 00:00 | CGARCIA | AA_JOB40 | AA_OV_ASV_AE | Ventas | Proceso de Impuestos | ..\Intercambio\IMP\BOCF_PAGOIMP\Entrada\Procesados\ | NVDADES_IMP_CRM.DAT |
|  |  |  |  |  | BOCF_PAGOIMP | Impuestos | Actualización indicador de cuenta corriente y ahorros de pago de impuestos. | ..\Intercambio\IMP\BOCF_PAGOIMP\Entrada\Origen | NVDADES_IMP_CRM.DAT |
| O | Martes-Sabado | 00:10 | BATCH | AA_JOB43 | BOCF_NOV_LO | Leasing Occidente | Genera novedades para Leasing Occicdente | ..\Intercambio\LO\BOCF_NOV_LO\Salida | NovClienteLOYYYY-MM-DDHH.MI.SS.000000.csv |
| O | Sábado-Domingo | 00:15 | BATCH | AA_JOB19 | CRTINTPR | CRM | Actualiza estado de los clientes en CRM | NA | NA |
| P | Domingo | 00:30 | BATCH |  | PRCSYSPURGE | Peoplesoft | Depuración Process Scheduller | NA | NA |
| I | Martes-Sabado | 01:00 | BATCH | AA_JOB59 | BOCF_CMEX_AE | BankTrade | Carga productos de Comercio Exterior | ..\Intercambio\COMEXT\BOCF_CMEX_AE\Entrada\Origen | ClientesComexBT_YYYYMMDD.txt |
| O | Lunes-Domingo | 01:00 | DATABASE | C90OC.AA_PL_RC_CONSULTA_INFO_EXP_JOB | AA_PL_RC_CONSULTA_INFO_EXP | Support | Información support | ..\Intercambio\Archivos | AA_PL_CU_PLANO_RC_EXP.dat AA_PL_CU_PLANO_RC_SUPER.dat |
| O | Lunes-Domingo | 01:00 | BATCH | AA_JOB63 | AA_RC_SIOBAR | Reporte | Generar información SIO_BARRA | ..\Intercambio\CALIDAD\AA_RC_SIOBAR\Origen | AA_RC_SERV_YYYYMMDD.TXT AA_CLI_CRAC_YYYYMMDD.TXT1 |
| P | Lunes-Domingo | 01:15 | BATCH | AA_JOB53 | CTBNMUP | Ventas | Actualización nombre clientes impuestos | NA | NA |
| O | Martes-Sabado | 01:15 | BATCH | AA_JOB45 | BOCF_NOVC_LO | Leasing Occidente | Genera archivo de novedades de clientes para LO | ..\Intercambio\LO\BOCF_NOVC_LO\Salida\Origen | NOVEDADES_LO_YYYYMMDD.DAT |
| I |  |  |  |  | BOCF_BONO_LO | Leasing Occidente | Crea y actualiza clientes y bonos de LO | ..\Intercambio\LO\BOCF_BONO_LO\Entrada\Origen | cargabono_YYYYMMDD_HHMISS.DAT |
| I |  |  |  |  | BOCF_CARG_LO | Leasing Occidente | Creación y actualización de productos Leasing Occicdente | ..\Intercambio\LO\BOCF_CARG_LO\Entrada\Origen | lo_carga_YYYYMMDD_HHMISS.DAT |
| P | Martes-Sabado | 02:00 | BATCH | AA_JOB12 | CTNVACER | Cuentas | Identificar novedades erroneas | NA | NA |
| P | Lunes-Domingo | 02:00 | BATCH | AA_JOB35 | AA_ETC_PTOS | Ventas | Extraccion de Ptos Gerentes - Actualiza tablas reporte | NA | NA |
| O | 2° día del mes | 02:00 | DATABASE | sh /Reportes/Scripts/sarlaft.sh | AA_PL_PROD_INFO_SARLAFT | Sarlaft | Información para SARLAFT | apbog07a\REPORTES | AA_PL_CU_PLANO_SARLAFT.dat |
| I | Martes-Sabado | 02:30 | BATCH | AA_JOB17 | BOCF_CART_AE | SIIF | Actualiza clientes y productos SIIF | ..\Intercambio\SIIF\BOCF_CART_AE\Entrada\Origen | SIIF_YYYYMMDD.DAT |
|  |  |  |  |  | BOCF_ESIF_AE | SIIF | Cancelar productos SIIF | ..\Intercambio\SIIF\BOCF_ESIIF_AE\Entrada\Origen | CCANCELADOS_YYYYMMDD.DAT |
| P | Lunes-Domingo | 02:30 | BATCH | AA_JOB03 | AA_OV_UOV_AE | Ventas | Vincula oportunidades a clientes | NA | NA |
|  |  |  |  |  | AA_RSF_ESTAD | Ventas | Proceso vigencia de asignación | NA | NA |
| I | 2° y 18° Día del Mes | 02:30 | BATCH | AA_JOB39 | BOCF_CONV_AE | SIIF | Cargue información convenios de libranza | ..\Intercambio\CONV\BOCF_CONV_AE\Entrada\Origen | BO_OCCI13_YYYYMMDD.TXT |
| I | Martes-Sabado | 03:00 | BATCH | AA_JOB55 | BOCF_CAFC_AE | Cuentas AFC | Cargue cuentas AFC | ..\Intercambio\CAFC\BOCF_CAFC_AE\Entrada\Origen | CUENTAS_AFC_CRM_YYYYMMDD.txt |
| O | 3° Día del mes | 03:00 | BATCH | AA_JOB04 | AA_CL_SEG_AE | Ventas | Generar archivo cliente segmento | ..\Intercambio\SIC\BOCU_GENSIC\SALIDA | BE_Cliente_Segmento_YYYY-MM-DD |
| P | Lunes-Viernes | 03:00 | BATCH | AA_JOB47 | AA_ACTESTCLI | CRM | Actualiza estado de los clientes en CRM | NA | NA |
|  |  |  |  |  | BOCU_FVNC_AE | CRM | Actualiza fecha vinculación de clientes | NA | NA |
| O | Lunes-Viernes | 03:45 | BATCH | AA_JOB58 | BOCU_GENCLME | BankTrade | Genera archivo Clientes COMEXT | ..\Intercambio\COMEXT\BOCU_GENCLME\Salida | ClientesComexCRM_YYYYMMDD.csv.pgp |
| I | Martes-Sabado | 04:00 | BATCH | AA_JOB11 | BOCF_CSC_AE | Sistema de Cartera | Crea y actualiza clientes de SISCAR | ..\Intercambio\SISCAR\EI_CRCARCL\Entrada\Origen | CLIENTES_YYYYMMDD.txt |
|  |  |  |  |  | BOCF_SC_AE |  | Cra productos nuevos de Cartera | ..\Intercambio\SISCAR\EI_CRCARRCP\Entrada\Origen | ACTUALIZAR_PRODUCTOS_DDMMYYYY.txt |
|  |  |  |  |  | BOCF_SC_AE |  | Actualiza productos existentes de Cartera | ..\Intercambio\SISCAR\EI_CRCARRCP\Entrada\Origen | CREAR_PRODUCTOS_DDMMYYYY.txt |
|  |  |  |  |  | EI_MDCAREST |  | Actualiza estados de Cartera | ..\Intercambio\SISCAR\EI_MDCAREST\Entrada\Origen | SISCAR_ESTADOS_YYYYMMDD_HHMISS.dat |
| O | Lunes-Domingo | 05:00 | ADMINISTRATOR | Casos Abiertos Por Area | Inicio > Carpetas Compartidas > BO Cliente Unico > 07 Unidad Gestion de Reclamos > Casoso Abiertos Por Area | Publisher | Reporte Casos Abiertos Por Area | \\10.120.2.21/divtecnica/Occicliente/ServiCliente/Archivoultimos90dias/ | Casos_Abiertos_por_Area.txt |
| P | Miercoles y Viernes | 05:00 | BATCH |  | RSF_BO_ATTR | CRM | Actualización de Nombres de Objeto de Gestión | N.A. | NA |
| O | Lunes-Domingo | 05:00 | BATCH | AA_JOB14 | BOCU_GENCLSR | SARC | Genera clientes para SARC | ..\Intercambio\SARC\BOCU_GENCLSR\Salida\Origen | ARCHIVOCLIENTESSARC_YYYYMMDDHHMISS.TXT |
| O | Sábado-Domingo | 05:00 | BATCH | AA_JOB10 | AA_ACTESTCLI | CRM | Actualiza estado de los clientes en CRM | NA | NA |
|  |  |  |  |  | BOCU_MSCU_AE | SIPLA | Actualización de clientes | ..\Intercambio\SIPLA\BOCU_MSCU_AE\Salida\Enviados | CLIENTES.TXT |
|  |  |  |  |  | BOCF_MSCF_AE | SIPLA | Actualización Cuentas Financieras | ..\Intercambio\SIPLA\BOCF_MSCF_AE\Salida\Enviados | PRODUCTOS.TXT |
| O | 1er dia Mes | 05:30 | BATCH | AA_JOB71 | BOCU_UNAG_AE | UNA | Extracción info gerentes UNA | ..\Intercambio\ICS\BOCU_UNAG_AE\Entrada\Origen | ASIGNACION_YYYYMMDD.DAT |
|  |  |  |  |  | BOCU_UNAI_AE | UNA | Cifrado información gerent UNA | ..\Intercambio\ICS\BOCU_UNAG_AE\Entrada | ASIGNACION_YYYYMMDD.DAT.pgp |
| O | 1er dia Mes | 05:30 | BATCH | AA_JOB70 | BOCU_UNAE_AE | UNA | Extracción info demográfic UNA | ..\Intercambio\ICS\BOCU_UNAE_AE\Entrada\Origen | DEMOGRAFICOS_YYYYMMDD.DAT |
|  |  |  |  |  | BOCU_UNAC_AE | UNA | Cifrado información demogr UNA | ..\Intercambio\ICS\BOCU_UNAE_AE\Entrada | DEMOGRAFICOS_YYYYMMDD.DAT.pgp |
| P | Lunes-Domingo | 06:00 | BATCH |  | APPMSGARCHBO | CRM | Depura tablas mensajería | N.A. | NA |
| I | Martes-Sabado | 06:30 | BATCH | AA_JOB02 | BOCF_BP_CRO2 | Banca Paquetes | Carga archivo de Banca con las actualizacionmes y creaciones de paquetes y clientes | ..\Intercambio\BP\BOCF_APMO_BP\Entrada\Origen | NOVDADES_BP_CRM_YYYYMMDD_HHMISS.DAT |
|  |  |  |  |  | BOCF_BP_CRO2 | Banca Paquetes | Carga archivo de Banca con las actualizacionmes y creaciones de paquetes y clientes | ..\Intercambio\BP\BOCF_APMO_BP\Entrada\Origen | NSEMANAL_BP_CRM_YYYYMMDD_HHMISS.DAT |
| O | Lunes-Domingo | 10:00 | ADMINISTRATOR | Casos Abiertos Por Area | Inicio > Carpetas Compartidas > BO Cliente Unico > 07 Unidad Gestion de Reclamos > Casoso Abiertos Por Area | Publisher | Reporte Casos Abiertos Por Area | \\10.120.2.21/divtecnica/Occicliente/ServiCliente/Archivoultimos90dias/ | Casos_Abiertos_por_Area.txt |
| P | Lunes-Domingo | 10:00 | SRC30995 | ACTESTCL | AA_MSVESTCLI | CRM | Act estados clientes Pendietes | N.A. | NA |
| I | Lunes-Sabado | 10:00 | BATCH | AA_JOB56 | BOCF_FDCP_AE | First Data | Carga Tarjeta Crédito First Data | \Intercambio\TCFD\BOCF_FDCP_AE\Entrada\Origen | TCFDCRMCNI.TXT |
| O | Lunes-Domingo | 12:00 | ADMINISTRATOR | Casos Abiertos Por Area | Inicio > Carpetas Compartidas > BO Cliente Unico > 07 Unidad Gestion de Reclamos > Casoso Abiertos Por Area | Publisher | Reporte Casos Abiertos Por Area | \\10.120.2.21/divtecnica/Occicliente/ServiCliente/Archivoultimos90dias/ | Casos_Abiertos_por_Area.txt |
| P | Domingo | 12:02 | BATCH | AA_JOB41 | AABIPN | Bussiness Inteligent | BI Extracción PN | NA | NA |
|  |  |  |  |  | AABIPJ |  | BI Extracción PJ | NA | NA |
|  |  |  |  |  | AABIPR |  | BI Extracción Productos | NA | NA |
| P | Martes-Sabado | 12:30 | BATCH | AA_JOB20 | OPRVRY | CRM | Validación asignación de email |  |  |
| P |  |  |  |  | BOCF_EML_ED | CRM | Generar correo bienvenida a extracto digital |  |  |
| O | Lunes-Domingo | 01:45 | DATABASE | C90OC.AA_PL_RC_CONSULTA_INFO_EXP_JOB Antes: /ocfsreportes/Scripts/servicliente.sh | AA_PL_RC_CONSULTA_INFO_EXP | Support | Información support | ..\Intercambio\Archivos | AA_PL_CU_PLANO_RC_EXP.dat AA_PL_CU_PLANO_RC_SUPER.dat |
| P | Lunes-Domingo | 13:00 | SRC30995 | GEN_BOID | AA_GEN_BOID | CRM | Generar BO_ID almacendos en la tabla PS_AA_GEN_BO_ID | NA | N.A. |
| O | Lunes-Domingo | 15:00 | ADMINISTRATOR | Casos Abiertos Por Area | Inicio > Carpetas Compartidas > BO Cliente Unico > 07 Unidad Gestion de Reclamos > Casoso Abiertos Por Area | Publisher | Reporte Casos Abiertos Por Area | \\10.120.2.21/divtecnica/Occicliente/ServiCliente/Archivoultimos90dias/ | Casos_Abiertos_por_Area.txt |
| P | Lunes-Domingo | 16:00 | SRC30995 | ACTESTCL | AA_MSVESTCLI | CRM | Act estados clientes Pendietes | NA | NA |
| I | Lunes-Sabado | 16:00 | BATCH | AA_JOB56 | BOCF_FDCP_AE | First Data | Carga Tarjeta Crédito First Data | \Intercambio\TCFD\BOCF_FDCP_AE\Entrada\Origen | TCFDCRMCNI.TXT |
| P | Sabado | 17:00 | SRC30995 | AA_ACTCC | AA_ACTCELCOR | Occicliente | Actualización celular correo obligatorio | N.A. | NA |
| P | Lunes-Viernes | 17:30 | SRC30995 | JOBDIREC | AA_ASG_DIREC | CRM | Asigna dirección a lista de tarjetas (No deja registro en BO_SRCH_ADD) | PKG_ASOCIA_DIRECCION_PRODUCTO.CREAR_DIRECCIONES | NA |
| P | Lunes-Domingo | 17:30 | BATCH | AA_JOB53 | CTBNMUP | Ventas | Actualización nombre clientes impuestos | NA | NA |
| O | Lunes-Domingo | 18:00 | BATCH | AA_JOB21 | AA_OV_FAC_AE | Ventas | Archivos del SIC - Genera archivos-FUNCIONARIOS AREA COMERCIAL | ..\Intercambio\BP\AA_OV_AE\Salida | BE_Funcionarios_YYYY-MM-DD |
|  |  |  |  |  | AA_OV_NCC_AE |  | Relación NIT - Centro Contable | ..\Intercambio\BP\AA_OV_AE\Salida | BE_Cliente_Funcionario_YYYY-MM-DD |
|  |  |  |  |  | AA_OV_CAS_AE |  | INFORMACIÓN CLIENTES ASIGNADOS | ..\Intercambio\BP\AA_OV_AE\Salida | BE_Clientes_YYYY-MM-DD |
| O | Lunes-Viernes | 18:30 | BATCH | AA_JOB29 | BOCF_CARG_BP | Banca Paquetes | Genera novedades para Banca de Paquetes | ..\Intercambio\BP\BOCF_CARG_BP\Salida | NOVEDADES_BP_YYYYMMDD.TXT |
| O | Lunes-Domingo | 19:00 | SRC30995 | AA_JOB52 | AA_ACTESTCLI | CRM | Actualización estados clientes | NA | NA |
|  |  |  |  | AA_EXODS | BOCU_DAT_ODS | ODS | Extracción datos ODS | ..\Intercambio\ODS\BOCU_DAT_ODS\Salida | EXTRACT_CRM_OFICINA.TXT.pgp EXTRACT_CRM_EMPLEADO.TXT.pgp |
|  |  |  |  |  | AA_INTMONITR | Monitor | Genera archivos: - Gerente/Cliente - Gerente/Oficina - Oficinas | ..\Intercambio\SIPLA\AA_GERECLI_M\Salida ..\Intercambio\SIPLA\AA_GEROFIC_M\Salida ..\Intercambio\SIPLA\AA_OFI_MONIT\Salida | CLIENTESvsGERENTES.TXT.gpg GERENTESvsOFICINAS.TXT.gpg OFICINAS.TXT.gpg |
| O | 2° día del mes | 19:00 | BATCH | AA_JOB16 | BOCU_UNDCMPL | UIAF | Actualiza información para UIAF | ..\Intercambio\UIAF\BOCU_GENUIAF\Entrada\Origen | CLIENTE_UC_YYYYMMDD_HHMISS.DAT PRODUCTO_UC_YYYYMMDD_HHMISS.DAT |
| O | Martes y Viernes | 20:00 | BATCH | AA_JOB70 | BOCU_UNAE_AE | UNA | Extracción info demográfic UNA | \Intercambio\ICS\BOCU_UNAE_AE\Entrada | DEMOGRAFICOS_YYYYMMDD.DAT |
|  |  |  |  |  | BOCU_UNAC_AE | UNA | Cifrado información demogr UNA | \Intercambio\ICS\BOCU_UNAE_AE\Entrada | DEMOGRAFICOS_YYYYMMDD.DAT.pgp |
| O | Martes y Viernes | 20:00 | BATCH | AA_JOB71 | BOCU_UNAG_AE | UNA | Extracción info gerentes UNA | \Intercambio\ICS\BOCU_UNAG_AE\Entrada | ASIGNACION_YYYYMMDD.DAT |
|  |  |  |  |  | BOCU_UNAI_AE | UNA | Cifrado información gerent UNA | \Intercambio\ICS\BOCU_UNAG_AE\Entrada | ASIGNACION_YYYYMMDD.DAT.pgp |
| I | Martes-Sabado | 22:00 | BATCH | AA_JOB05 | BOCF_EST_TCM | Establecimientos | Crea y actualiza establecimientos afiliados a Master Card | ..\Intercambio\TCM\BOCF_EST_TCM\Entrada\Origen | NVDADES_EST_CRM_YYMMDDHHMISS.DAT |
| O | 1° Día del mes | 22:00 | BATCH | AA_JOB28 | AA_CL_EXTRJ | Externo | Genera clientes residentes en extranjero | ..\Intercambio\CEX\AA_CL_EXTRJ\Salida\Enviados | CLEXTRJ_YYYYMMDD.TXT |
| O | Lunes-Domingo | 22:00 | BATCH | AA_JOB13 | AA_GENRH_AE | SARC | Genera archivo con reclamos para SARC | ..\Intercambio\SARC\AA_GENRH_AE\Salida\Origen | RECLAMOSHD_YYYYMMDD.TXT |
| O | Lunes-Sabado | 23:00 | BATCH | AA_JOB57 | BOCF_FDNV_AE | First Data | Generación Novedades Client FD | ..\Intercambio\TCFD\BOCF_FDNV_AE\Salida\ | TCFDCRMCNO.TXT.pgp |
| I | Lunes-Viernes | 23:00 | BATCH | AA_JOB07 | BOCF_EXON_SA | Sistema de Actas | Creación y actualización de exoneraciones. | ..\Intercambio\SA\BOCF_EXON_SA\Entrada\Origen | BO_ACTASCRG_YYYYMMDD_HHMI.DAT |
| P | Lunes-Domingo | 23:00 | BATCH | FIXSEGB | BOCU_FIXSEG | VENTAS | Corrige segmeno de Banca | N.A. | NA |
| I | Martes y Viernes | 23:05 | BATCH | AA_JOB08 | BOCF_TIT_DCV | DCV | Creación y actualización de titulos DCV | ..\Intercambio\DCV\BOCF_TIT_DCV\Entrada\Origen | BO_CLIEPRODDCVCRG_YYYMMDD.TXT |
| P | Lunes-Domingo | 23:30 | BATCH | AA_JOB42 | AA_CTICLS_AE | CTI | Datos clasificación CTI | NA | NA |
| P | Lunes-Domingo | 23:59 | SRC24069 | AARCDEP | AA_RC_DEPREP | Support | Depuración Tablas Reportes | NA | NA |
| O | Quincenalmente | 19:00 | SRT23793 | AAGENEXT | AAGENEXT | Extracto Unificado | Genera información para extracto unificado | ..\Intercambio\EXT | BOCUNOVCRM_YYYYMMDD_HHMISS.TXT |
