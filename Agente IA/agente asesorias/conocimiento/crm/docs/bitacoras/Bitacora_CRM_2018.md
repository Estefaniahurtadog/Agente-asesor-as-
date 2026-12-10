# Bitacora de Occicliente - version 2018

> Conversion de las hojas de procesos CRM. Fuente original: `originales/crm/bitacoras/Bitacora-Occicliente_V2018 1 4 4.xls`.
> Metadatos del archivo: creado 2005-03-23 15:20:37+00:00; ultima modificacion 2022-08-04 13:54:02+00:00.
> Contenido historico: no asumir que tareas, rutas o frecuencias siguen vigentes.

## Procesos CRM en Produccion - hoja `Bitacora CRM- Producción`

| Dias Ejecución | Hora Ejecución | USR | JOB | Nombre Aplication Engine | Aplicación | Carpetas del proceso | Archivos Utilizados | Descripción |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Lunes-Viernes | 00:00 | CGARCIA | AA_JOB40 | AA_OV_ASV_AE | Ventas | ..\Intercambio\IMP\BOCF_PAGOIMP\Entrada\Procesados\ | NVDADES_IMP_CRM_YYYYMMDD_HHMISS.DAT | Proceso de Impuestos |
| Domingo-Lunes | 00:05 | BATCH | AA_JOB08 | BOCF_EXON_AC | Exoneraciones AC | ..\Intercambio\AC\BOCF_EXON_AC\Entrada\Origen | BO_EXONAFILCRG_YYYYMMDD_HHMISS_XXX.DAT | Creación y actualización de exoneraciones del sistema AC |
|  |  |  |  | BOCF_AFPR_AC | Afiliaciones Principales | ..\Intercambio\AC\BOCF_AFPR_AC\Entrada\Origen | BO_DATOSADICCRG_YYYYMMDD_HHMISS_XXX.DAT | Creación y actualización de Afiliaciones Principales |
|  |  |  |  | BOCF_AFAU_AC | Afiliaciones Auxiliares | ..\Intercambio\AC\BOCF_AFAU_AC\Entrada\Origen | BO_AFILIADASCRG_YYYYMMDD_HHMMSS_XXX.DAT | Creación y actualizacioón de afiliación de cuentas auxiliares |
|  |  |  |  | BOCF_TIT_DCV | Titulos DCV | ..\Intercambio\DCV\BOCF_TIT_DCV\Entrada\Origen | BO_CLIEPRODDCVCRG_YYYMMDD.TXT | Creación y actualización de titulos DCV |
| Martes-Sabado | 00:10 | BATCH | AA_JOB43 | BOCF_NOV_LO | Leasing Occidente | ..\Intercambio\LO\BOCF_NOV_LO\Salida | NovClienteLOYYYY-MM-DDHH.MI.SS.000000.csv | Genera novedades para Leasing Occicdente |
| Martes-Sabado | 01:00 | BATCH | AA_JOB44 | BOCF_CARG_LO | Leasing Occidente | ..\Intercambio\LO\BOCF_CARG_LO\Entrada\Origen | lo_carga_YYYYMMDD_HHMISS.DAT | Creación y actualización de productos Leasing Occicdente |
| Lunes-Domingo | 01:00 am 01:00 pm | DATABASE | SYS.AA_PL_RC_CONSULTA_INFO_EXP_JOB Antes: /ocfsreportes/Scripts/servicliente.sh | AA_PL_RC_CONSULTA_INFO_EXP | Support | ..\Intercambio\Archivos | AA_PL_CU_PLANO_RC_EXP.dat AA_PL_CU_PLANO_RC_SUPER.dat | Información support |
| 1° Sabado del Mes | 01:00 | BATCH | AARCARCH | PSARCHIVE | Support | NA | NA | Archivación de Datos Support |
| Lunes-Domingo | 02:00 | BATCH | AA_JOB35 | AA_ETC_PTOS | Ventas | NA | NA | Extraccion de Ptos Gerentes - Actualiza tablas reporte |
| 2° día del mes | 02:00 | DATABASE | sh /Reportes/Scripts/sarlaft.sh | AA_PL_PROD_INFO_SARLAFT | Sarlaft | apbog07a\REPORTES | AA_PL_CU_PLANO_SARLAFT.dat | Información para SARLAFT |
| Lunes-Domingo | 02:00 | BATCH | AA_JOB39 | BOCF_CONV_AE | SIIF | ..\Intercambio\CONV\BOCF_CONV_AE\Entrada\Origen | BO_OCCI13_YYYYMMDD.TXT | Cargue información convenios de libranza |
| Martes-Sabado | 03:00 | BATCH | AA_JOB55 | BOCF_CAFC_AE | AFC | ..\Intercambio\CAFC\BOCF_CAFC_AE\Entrada\Origen |  | Cargue de productos AFC |
| 3° Día del mes | 03:00 | BATCH | AA_JOB04 | AA_CL_SEG_AE | Ventas | ..\Intercambio\SIC\BOCU_GENSIC\SALIDA | BE_Cliente_Segmento_YYYY-MM-DD | Generar archivo cliente segmento |
| Lunes-Viernes | 03:00 | BATCH | AA_JOB47 | AA_CU_ACT_ES | CRM | NA | NA | Actualiza estado de los clientes en CRM |
|  |  |  |  | BOCU_FVNC_AE | CRM | N/A | N/A | Actualiza fecha vinculación de clientes |
| Lunes-Domingo | 03:30 | BATCH | AA_JOB14 | BOCU_GENCLSR | SARC | ..\Intercambio\SARC\BOCU_GENCLSR\Salida\Origen | ARCHIVOCLIENTESSARC_YYYYMMDDHHMISS.TXT | Genera clientes para SARC |
| Martes-Sabado | 03:45 | BATCH | AA_JOB17 | BOCF_CART_AE | SIIF | ..\Intercambio\SIIF\BOCF_CART_AE\Entrada\Origen | SIIF_YYYYMMDD.DAT | Actualiza clientes y productos SIIF |
|  |  |  |  | BOCF_ESIF_AE | SIIF | ..\Intercambio\SIIF\BOCF_ESIIF_AE\Entrada\Origen | CCANCELADOS_YYYYMMDD.DAT | Cancelar productos SIIF |
| Martes-Sabado | 04:30 | BATCH | AA_JOB01 | BOCF_CA_AE | Ahorros | ..\Intercambio\AHO\BOCF_APMO_AP\Entrada\Origen | NOVDADES_AP_CRM_YYYYMMDD_HHMISS.DAT | Carga archivo de ahorros entregado por Host con: Creación de Clientes Modficación de Clientes Creación de Cuentas Modificación de Cuentas |
|  |  |  |  | BOCF_CC_AE | Cuenta Corriente | ..\Intercambio\CTE\BOCF_APMO_CC\Entrada\Origen | NOVDADES_CC_CRM_YYYYMMDD_HHMISS.DAT | Carga archivo de cuentas corrientes entregado por Host con: Creación de Clientes Modficación de Clientes Creación de Cuentas Modificación de Cuentas |
|  |  |  |  | BOCF_TDB_APE | Tarjeta Débito | ..\Intercambio\TDB\BOCF_TDB_APE\Entrada\Origen | NVDADES_TDB_CRM_DDMMYYYY.DAT | Carga archivo de tarjeta débito entregado por Host con: Creación de Clientes Modficación de Clientes Creación de tarjetas Modificación de tarjetas |
|  |  |  |  | BOCF_TDB_EXO | Tarjeta Débito | ..\Intercambio\TDB\BOCF_TDB_EXO\Entrada\Origen | NVD_EXO_TDB_CRM_DDMMYYYY_HHMISS.DAT | Carga archivo de exoneraciones tarjeta débito entregado por Host con: Creación de exoneraciones para tarjetas Modificación de exoneraciones para tarjetas |
| Lunes-Domingo | 05:00 | BATCH | AA_JOB02 | BOCF_BP_CROT | Banca Paquetes | ..\Intercambio\BP\BOCF_APMO_BP\Entrada\Origen | NOVDADES_BP_CRM_YYYYMMDD_HHMISS.DAT NSEMANAL_BP_CRM_YYYYMMDD_HHMISS.DAT | Carga archivo de Banca con las actualizacionmes y creaciones de paquetes y clientes |
| 1er dia Mes | 05:30 | BATCH | AA_JOB70 | BOCU_UNAE_AE | ICS | \Intercambio\ICS\BOCU_UNAE_AE\Entrada | DEMOGRAFICOS_YYYYMMDD.DAT.pgp | Extracción info demográfic UNA |
|  |  |  |  | BOCU_UNAC_AE | ICS | \Intercambio\ICS\BOCU_UNAE_AE\Entrada |  | Cifrado información demogr UNA |
| 1er dia Mes | 05:30 | BATCH | AA_JOB71 | BOCU_UNAG_AE | ICS | \Intercambio\ICS\BOCU_UNAG_AE\Entrada | ASIGNACION_YYYYMMDD.DAT | Extracción info gerentes UNA |
|  |  |  |  | BOCU_UNAI_AE | ICS | \Intercambio\ICS\BOCU_UNAG_AE\Entrada |  | Cifrado información gerent UNA |
| Lunes-Domingo | 06:00 | BATCH | AA_JOB11 | BOCF_CSC_AE | Sistema de Cartera | ..\Intercambio\SISCAR\EI_CRCARCL\Entrada\Origen | CLIENTES_YYYYMMDD.txt | Crea y actualiza clientes de SISCAR |
|  |  |  |  | BOCF_SC_AE |  | ..\Intercambio\SISCAR\EI_CRCARRCP\Entrada\Origen | ACTUALIZAR_PRODUCTOS_DDMMYYYY.txt | Cra productos nuevos de Cartera |
|  |  |  |  | BOCF_SC_AE |  | ..\Intercambio\SISCAR\EI_CRCARRCP\Entrada\Origen | CREAR_PRODUCTOS_DDMMYYYY.txt | Actualiza productos existentes de Cartera |
|  |  |  |  | EI_MDCAREST |  | ..\Intercambio\SISCAR\EI_MDCAREST\Entrada\Origen | SISCAR_ESTADOS_YYYYMMDD_HHMISS.dat | Actualiza estados de Cartera |
| Lunes-Domingo | 07:00 | BATCH | AA_JOB33 | BOCF_APMO_PF | Plazo Fijo | ..\Intercambio\PF\BOCF_APMO_PF\Entrada\Origen | PFIJODAT_YYYYMMDD.DAT | Argue archivo de plazo fijo: Crea y actualiza clientes Crea y actualiza productos plazo fijo |
| Sábado-Domingo | 08:00 | BATCH | AA_JOB10 | AA_CU_ACT_ES | CRM | NA | NA | Actualiza estado de los clientes en CRM |
|  |  |  | Queda en curso y tarda alrededor de 2 horas | BOCU_MSCU_AE | SIPLA | ..\Intercambio\SIPLA\BOCU_MSCU_AE\Salida\Enviados | CLIENTES_YYYYMMDD.TXT | Actualización de clientes |
|  |  |  |  | BOCF_MSCF_AE | SIPLA | ..\Intercambio\SIPLA\BOCF_MSCF_AE\Salida\Enviados | PRODUCTOS_YYYYMMDD.TXT | Actualización Cuentas Financieras |
| Lunes-Sabado | 10:00 | BATCH | AA_JOB56 | BOCF_FDCP_AE | First Data | \Intercambio\TCFD\BOCF_FDCP_AE\Entrada\Origen | TCFDCRMCNI.TXT | Carga Tarjeta Crédito First Data |
| Domingo | 12:02 | BATCH | AA_JOB41 | AABIPN | Bussiness Inteligent | NA | NA | BI Extracción PN |
|  |  |  |  | AABIPJ |  | NA | NA | BI Extracción PJ |
|  |  |  |  | AABIPR |  | NA | NA | BI Extracción Productos |
| Lunes-Domingo | 12:10 | BATCH | AA_JOB45 | BOCF_BONO_LO | Leasing Occidente | ..\Intercambio\LO\BOCF_BONO_LO\Entrada\Origen | cargabono_YYYYMMDD_HHMISS.DAT | Crea y actualiza clientes y bonos de LO |
| Lunes-Sabado | 16:00 | BATCH | AA_JOB56 | BOCF_FDCP_AE | First Data | \Intercambio\TCFD\BOCF_FDCP_AE\Entrada\Origen | TCFDCRMCNI.TXT | Carga Tarjeta Crédito First Data |
| Sabado | 17:00 | SRC30995 | AA_ACTCC | AA_ACTCELCOR | CRM | N.A. | N/A | Actualización celular correo obligatorio |
| Lunes-Domingo | 18:00 | BATCH | AA_JOB21 | AA_OV_FAC_AE AA_OV_NCC_AE AA_OV_CAS_AE | Ventas | ..\Intercambio\BP\AA_OV_AE\Salida | BE_Funcionarios_YYYY-MM-DD BE_Cliente_Funcionario_YYYY-MM-DD BE_Clientes_YYYY-MM-DD | FUNCIONARIOS AREA COMERCIAL Relación NIT - Centro Contable INFORMACIÓN CLIENTES ASIGNADOS |
| Lunes-Viernes | 18:30 | BATCH | AA_JOB29 | BOCF_CARG_BP | Banca Paquetes | ..\Intercambio\BP\BOCF_CARG_BP\Salida | NOVEDADES_BP_YYYYMMDD.TXT | Genera novedades para Banca de Paquetes |
| 2° día del mes | 19:00 | BATCH | AA_JOB16 | BOCU_UNDCMPL | UIAF | ..\Intercambio\UIAF\BOCU_GENUIAF\Entrada\Origen | CLIENTE_UC_YYYYMMDD_HHMISS.DAT PRODUCTO_UC_YYYYMMDD_HHMISS.DAT | Actualiza información para UIAF |
| Lunes-Viernes | 19:00 | SRC30995 | AA_EXODS | AA_CU_ACT_ES | Actualización estados clientes |  |  | N/A |
|  |  |  |  | BOCU_DAT_ODS | Extracción datos ODS | ../Intercambio\ODS\BOCU_DAT_ODS\Salida | ARCHIVO_EXTRACT_CRM_OFICINA ARCHIVO_EXTRACT_CRM_EMPLEADO |  |
|  |  |  |  | AA_EXTCL | Ext Persona Natural y Juridica |  |  |  |
|  |  |  |  | BOCU_FTP_ODS | Transferencia Clientes ODS |  |  | N/A |
|  |  |  |  | AA_EXTCM | Genera archivo extract CM |  |  |  |
|  |  |  |  | BOCF_FTP_ODS | Transferencia CM ODS |  | EXTRACT_CRM_METODO.TXT | Metodo_Contacto |
| Lunes-Domingo | 20:01 | BATCH | AA_JOB03 | AA_OV_UOV_AE | Ventas | NA | NA | Vincula oportunidades a clientes |
|  |  |  |  | AA_RSF_ESTAD | Ventas | NA | NA | Proceso vigencia de asignación |
| 1° sabado del mes | 20:20 | BATCH | AA_JOB34 | BOCU_TENEPRO | Tenencia Productos SIC | ..\Intercambio\Tenencia_Productos\Salida | TENENCIA.YYYY-MM-DD | Procesa archivo de Tenencia Productos para SIC |
| Lunes-Domingo | 21:00 | BATCH | AEMINUTA | AA_MINUTA_OR | Ventas | NA | NA | Generacion de minuta total - Actualiza tablas Reporte |
| 1° Día del mes | 22:00 | BATCH | AA_JOB28 | AA_CL_EXTRJ | Externo | ..\Intercambio\CEX\AA_CL_EXTRJ\Salida\Enviados | CLEXTRJ_YYYYMMDD.TXT | Genera clientes residentes en extranjero |
| Lunes-Domingo | 22:00 | BATCH | AA_JOB05 | BOCF_EST_TCM | Establecimientos | ..\Intercambio\TCM\BOCF_EST_TCM\Entrada\Origen | NVDADES_EST_CRM_YYMMDDHHMISS.DAT | Crea y actualiza establecimientos afiliados a Master Card |
| Lunes-Domingo | 22:00 | BATCH | AA_JOB13 | AA_GENRH_AE | SARC | ..\Intercambio\SARC\AA_GENRH_AE\Salida\Origen | RECLAMOSHD_YYYYMMDD.TXT | Genera archivo con reclamos para SARC |
| Lunes-Viernes | 22:00 | BATCH | AA_JOB37 | NOV_CRM_VISA | Open card | ..\Intercambio\OC\NOV_CRM_VISA\Salida\Enviados | NOV_CRM_VISA_YYYYMMDD.DAT | Genera novedades para Tarjeta Visa |
| Viernes | 22:00 | BATCH | AA_JOB70 | BOCU_UNAE_AE | ICS | \Intercambio\ICS\BOCU_UNAE_AE\Entrada | DEMOGRAFICOS_YYYYMMDD.DAT.pgp | Extracción info demográfic UNA |
|  |  |  |  | BOCU_UNAC_AE | ICS | \Intercambio\ICS\BOCU_UNAE_AE\Entrada |  | Cifrado información demogr UNA |
| Viernes | 22:00 | BATCH | AA_JOB71 | BOCU_UNAG_AE | ICS | \Intercambio\ICS\BOCU_UNAG_AE\Entrada | ASIGNACION_YYYYMMDD.DAT | Extracción info gerentes UNA |
|  |  |  |  | BOCU_UNAI_AE | ICS | \Intercambio\ICS\BOCU_UNAG_AE\Entrada |  | Cifrado información gerent UNA |
| Lunes-Viernes | 22:11 | BATCH | AA_JOB32 | AA_MK_TS_AE | Creacion Campaña | ..\Intercambio\MK\AA_MK_TS_AE\Salida | PRO_CRM_TS_REQ_CMPXXXXXXXXXXXX_ACTXXXXXXXXXXXX_YYYYMMDD.DAT |  |
|  |  |  |  | AA_MK_TS_CUP | Asigancion cupos | ..\Intercambio\MK\AA_MK_TS_CUP\Entrada\Origen | TS_CRM_RES_CMPXXXXXXXXXXX_ACTXXXXXXXXXXXX_YYYYMMDD.DAT |  |
|  |  |  |  | AA_TM_GRB_AE | Telemarketing - Grabacion | ..\Intercambio\MK\AA_TM_GRB_AE\Salida | PRO_CRM_TM_TS_REQ_YYYY-MM-DD.DAT | Envia las tarjetas para que sean grabadas |
|  |  |  |  | AA_TM_RS_GRB | Respuesta Grabacion | ..\Intercambio\MK\AA_TM_RS_GRB\Entrada\Origen | TS_CRM_TM_RES_CMPXXXXXXXXXXXX_ACTXXXXXXXXXXX_YYYYMMDD.DAT | Devuelve los plasticos grabados |
| Lunes-Domingo | 23:00 | BATCH | AA_JOB07 | BOCF_EXON_SA | Sistema de Actas | ..\Intercambio\SA\BOCF_EXON_SA\Entrada\Origen | BO_ACTASCRG_YYYYMMDD_HHMI.DAT | Creación y actualización de exoneraciones. |
|  |  |  |  | BOCF_AFPR_AC | Afiliaciones Principales | ..\Intercambio\AC\BOCF_AFPR_AC\Entrada\Origen | BO_DATOSADICCRG_YYYYMMDD_HHMISS_XXX.DAT | Creación y actualización de Afiliaciones Principales |
|  |  |  |  | BOCF_AFAU_AC | Afiliaciones Auxiliares | ..\Intercambio\AC\BOCF_AFAU_AC\Entrada\Origen | BO_AFILIADASCRG_YYYYMMDD_HHMISS_XXX.DAT | Creación y actualizacioón de afiliación de cuentas auxiliares |
|  |  |  |  | BOCF_EXON_AC | Exoneraciones AC | ..\Intercambio\AC\BOCF_EXON_AC\Entrada\Origen | BO_EXONAFILCRG_YYYYMMDD_HHMISS_XXX.DAT | Creación y actualización de exoneraciones del sistema AC |
|  |  |  |  | BOCF_PAGOIMP | Impuestos | ..\Intercambio\IMP\BOCF_PAGOIMP\Entrada\Origen | NVDADES_IMP_CRM_YYYYMMDD_HHMISS.DAT | Actualización indicador de cuenta corriente y ahorros de pago de impuestos. |
|  |  |  |  | BOCF_TIT_DCV | Titulos DCV | ..\Intercambio\DCV\BOCF_TIT_DCV\Entrada\Origen | BO_CLIEPRODDCVCRG_YYYMMDD.TXT | Creación y actualización de titulos DCV |
| Lunes-Viernes | 23:00 | BATCH | AA_JOB57 | BOCF_FDNV_AE | First Data | \Intercambio\TCFD\BOCF_FDNV_AE\Entrada\Origen | TCFDCRMCNO.TXT | Generación Novedades Client FD |
| Lunes-Domingo | 23:00 | SLEAL |  | AA_RC_PRDBAR | Support | ..\Intercambio\PROD_BARRA\Salida | SIO0085.LST | Productividad en barra |
| Lunes-Viernes | 23:00 | BATCH | AA_JOB46 | AAOV_PTRNLAE | SIC | ..\Intercambio\SIC\AAOV_PTRNLAE\Origen | Productos_SIC_PTOS.DAT | Carga información de productos. |
| Lunes-Domingo | 23:00 |  | AA_JOB52 | AA_GERECLI_M | Monitor | ..\Intercambio\SIPLA\AA_GERECLI_M\Salida | CLIENTESvsGERENTES.TXT.gpg | Genera archivo Gerente/Cliente |
|  |  |  |  | AA_GEROFIC_M |  | ..\Intercambio\SIPLA\AA_GEROFIC_M\Salida | GERENTESvsOFICINAS.TXT.gpg | Genere archivo Gerente/Oficina |
|  |  |  |  | AA_OFI_MONIT |  | ..\Intercambio\SIPLA\AA_OFI_MONIT\Salida | OFICINAS.TXT.gpg | Genera archivo Oficinas |
| Lunes-Viernes | 23:30 | BATCH | AA_JOB06 | BOCF_NOV_TCM | TC Master Card | ..\Intercambio\TCM\BOCF_NOV_TCM\Salida | NOVEDADES_TCM_MMDDYY.DAT | Novedades para Master Card |
|  |  |  |  | BOCF_OPECRG | Opercomext | ..\Intercambio\OPE\BOCF_OPECRG\Entrada\Origen | OPEX001YYYYMMDD.dat | Carga de creación y actualización de productos Opercomext |
|  |  |  |  | BOCU_GENCLOP | Opercomext | ..\Intercambio\OPE\BOCU_GENCLOP\Salida | Opercomextclie_YYYYMMDD.DAT | Genera archivo para actualizar clientes en Opercomext |
|  |  |  |  | BOCU_SICCI | SIC | ..\Intercambio\SIC\BOCU_GENSIC\Salida | BO_CLIENTESSIC_YYYYMMDD | Generar información de clientes para el SIC |
| Lunes-Domingo | 23:30 | BATCH | AA_JOB42 | AA_CTICLS_AE | CTI | NA | NA | Datos clasificación CTI |
| 1er Martes del Mes | 23:45 | BATCH | AA_JOB48 | AA_GENSOW_AE | SIC | ..\Intercambio\SIC\AA_GENSOW_AE\Salida | SOW.TXT | Genera Archivo Base SOW |
| Lunes-Domingo | 23:59 | SRC24069 | AARCDEP | AA_RC_DEPREP | Support | NA | NA | Depuración Tablas Reportes |
| Lunes-Domingo | C/30 minutos | BATCH | AA_JOB18 | BO_MON_ALERT | Monitor | N.A. | NA | Alertas para monitor |
| Quincenalmente |  |  | AAGENEXT | AAGENEXT | Extracto Unificado | ..\Intercambio\EXT | BOCUNOVCRM_YYYYMMDD_HHMISS.TXT | Genera información para extracto unificado |
| Lunes-Viernes | 04:00 | BATCH | AA_JOB58 | BOCU_GENCLME | COMEXT | ..\Intercambio\COMEXT\BOCU_GENCLME\Salida\Cifrado | ClientesComexCRM_YYYYMMDD.txt.pgp | Clientes |
| Quincenalmente |  |  | AAGENEXT |  | Extracto Unificado | ..\Intercambio\EXT | BOCUNOVCRM_YYYYMMDD_HHMISS.TXT | Genera información para extracto unificado |
|  |  |  | AA_CARSOW_AE |  | SIC | ..\Intercambio\SIC\AA_CARSOW_AE\Entrada\Encriptado | INFORSOW.TXT.YYYYMMDD.pgp | Carga archivo Base SOW de SIC en Occicliente |
|  |  |  | BOCU_CIFN_AE |  | CIFIN | ..\Intercambio\CIFIN\BOCF_CIFN_AE\SALIDA | BCFCLIENTE.TXT | Generar Archivo CIFIN |
|  |  | SLEAL | AA_CARGUE_AE |  |  | ..\Intercambio\Clinton\AA_IMP_LIS_CLINTON\Entrada\Origen\ | A099.DAT | Carga lista de Riesgo (Clinton) |
|  |  | SRC71621 | AA_CUCRLS_AE |  |  | * ..\Intercambio\Archivos\AA_CUCRLS_AE | ** .csv | Carga Lista d e Seguridad |
|  |  | SRC70403 | AA_CUCRMC_AE |  |  | * ..\Intercambio\Archivos\AA_CUCRMC_AE | ** .csv | Carga métodos de Contacto |
|  |  | SRC19339 | BOCU_GENFNG |  | FNG | * ..\Intercambio\FNG\BOCU_GENFNG\Entrada\Origen | ** BOGARANTIASFNG_YYYYMMDD_HHMISS.txt | Genera archivo FNG (Garant) |
|  |  |  | AA_CUCRCU_AE |  |  | * ..\Intercambio\Archivos\AA_CUCRCU_AE | ** .csv | Cargue información clientes batch |
| Quincenalmente | 01:00 | SRC44632 | BOCF_PRIO_SF |  |  | E:\Intercambio\CALIDAD\BOCU_EXT_SF\Salida | CLIENTES_PN_AAAAMMDD.CSV CLIENTES_PJ_AAAAMMDD.CSV | Genera archvio con clientes activos PJ y PN para Superintendencia Financiera de Colombia |
| Lunes-Domingo | 01:00 | BATCH | AA_JOB63 | AA_RC_SIOBAR | SIO BARRA | E:\Intercambio\CALIDAD\AA_RC_SIOBAR\Origen | AA_CLI_CRAC_AAAAMMDD.txt | Generar información SIO_BARRA |
|  |  |  |  |  |  |  | AA_RC_SERV_AAAAMMDD.txt |  |

## Otros procesos e integraciones batch de CRM en Produccion - hoja `Otros procesos CRM- Producción`

| I-O-P | Dias Ejecución | Hora Ejecución | USR | JOB | Nombre Aplication Engine | Iniciales | Aplicación | Descripción | Carpetas del proceso * Carga por página | Archivos Utilizados ** A criterio del usuario | Recurrencia Fin Mes | Observaciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| O | Quincenalmente |  |  | AAGENEXT | AAGENEXT | EXT | Extracto Unificado | Genera información para extracto unificado | ..\Intercambio\EXT | BOCUNOVCRM_YYYYMMDD_HHMISS.TXT |  | SQR, Ejecutado por el usuario |
| I |  |  |  |  | AA_CARSOW_AE | SIC | SIC | Carga archivo Base SOW de SIC en Occicliente | ..\Intercambio\SIC\AA_CARSOW_AE\Entrada\Encriptado | INFORSOW.TXT.YYYYMMDD.pgp |  |  |
| O |  |  |  | AA_JOB38 | BOCU_CIFN_AE | CIFIN2 | CIFIN | Generar Archivo CIFIN | ..\Intercambio\CIFIN\BOCF_CIFN_AE\SALIDA | BCFCLIENTE.TXT |  |  |
| I |  |  | SLEAL |  | AA_CARGUE_AE |  |  | Carga lista de Riesgo (Clinton) | ..\Intercambio\Clinton\AA_IMP_LIS_CLINTON\Entrada\Origen\ | A099.DAT |  |  |
| I |  |  | SRC71621 |  | AA_CUCRLS_AE |  |  | Carga Lista d e Seguridad | * ..\Intercambio\Archivos\AA_CUCRLS_AE | ** .csv |  |  |
| I |  |  | SRC70403 |  | AA_CUCRMC_AE |  |  | Carga métodos de Contacto | * ..\Intercambio\Archivos\AA_CUCRMC_AE | ** .csv |  |  |
| I-O |  |  | SRC19339 |  | BOCU_GENFNG | FNG | FNG | Genera archivo FNG (Garant) | * ..\Intercambio\FNG\BOCU_GENFNG\Entrada\Origen | ** BOGARANTIASFNG_YYYYMMDD_HHMISS.txt |  |  |
| I |  |  |  |  | AA_CUCRCU_AE |  |  | Cargue información clientes batch | * ..\Intercambio\Archivos\AA_CUCRCU_AE | ** .csv |  |  |
