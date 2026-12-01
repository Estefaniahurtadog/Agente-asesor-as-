-- Validación en BD (Oracle) de los atributos de transacciones de BankTrade.
-- Solo lectura (SELECT). Objetivo: PRODUCCIÓN.
--
-- Conexión (confirmada, 26/nov/2026):
--   SCAN:     OPCOMEXSCAN23 (10.121.107.134), puerto 1621 según diagrama (el estándar Oracle es 1521)
--   Servicio: OPCOMEX
--   Nodos:    APBOG143A (10.121.107.134) y APBOG144B (10.121.107.137), Oracle 19c RAC
--   Schema:   ADMTRADE
--
-- Ejemplo SQL*Plus / SQLcl (el usuario y la clave los entrega el DBA; no guardarlos en este archivo):
--   sql USUARIO_CONSULTA@//OPCOMEXSCAN23:1621/OPCOMEX
-- Ejemplo SQL Developer: Host=OPCOMEXSCAN23, Port=1621, Service name=OPCOMEX.
-- Si el servicio no resuelve, probar con SID/instancia OPCOMEX o pedir el nombre del servicio al DBA.
--
-- Usar un usuario de SOLO LECTURA. Todas las consultas son SELECT, sin cambios en datos.
-- Si el usuario no es dueño de ADMTRADE, necesita SELECT sobre las tablas; si no, la consulta 3 mostrará NO EXISTE
-- aunque el campo exista (all_tab_columns solo lista lo que el usuario puede ver).
DEFINE SCHEMA = ADMTRADE
SET DEFINE ON
SET LINESIZE 250
SET PAGESIZE 200

-- 0. Confirmar que se está en Producción y en la instancia correcta (debe decir OPCOMEX)
SELECT SYS_CONTEXT('USERENV','INSTANCE_NAME') AS instancia,
       SYS_CONTEXT('USERENV','SERVICE_NAME')  AS servicio,
       SYS_CONTEXT('USERENV','SESSION_USER')  AS usuario
FROM dual;

-- 1. Servidor, base y schema reales de la conexión (guardar este resultado para la solicitud)
SELECT SYS_CONTEXT('USERENV','SERVER_HOST')   AS servidor,
       SYS_CONTEXT('USERENV','DB_NAME')       AS base_de_datos,
       SYS_CONTEXT('USERENV','INSTANCE_NAME') AS instancia,
       SYS_CONTEXT('USERENV','CURRENT_SCHEMA') AS schema_actual
FROM dual;

-- 2. Confirmar que las tablas del core están en ADMTRADE (deben salir 5 tablas)
SELECT owner, COUNT(*) AS tablas_l
FROM all_tables
WHERE table_name IN ('LOLOC00','LOLOC30','LOLOC32','LFX00','LACTM00')
GROUP BY owner;

-- 2b. Tablas de ADMTRADE visibles para este usuario, para contrastar con el diccionario (~300 esperadas)
SELECT COUNT(*) AS tablas_visibles
FROM all_tables
WHERE owner = UPPER('&SCHEMA');

-- 3. Metadatos técnicos de los campos candidatos (existencia, tipo, longitud)
WITH candidatos (tabla, campo, atributo) AS (
  SELECT 'LOLOC00','C00_ADV_BK_COUNTRY','Banco destino (LC, país banco avisador)' FROM dual UNION ALL
  SELECT 'LFX00','XFX_BUY_BANK_ID','Banco destino (FX)' FROM dual UNION ALL
  SELECT 'LACTG01','AG1_TRANS_TYPE_CD','Código de la transacción (LC)' FROM dual UNION ALL
  SELECT 'LOLOC30','C30_TRANS_TYPE','Código de la transacción (Cobranzas)' FROM dual UNION ALL
  SELECT 'LOLOC02','C02_RELEASE_DATE','Fecha de compensación (LC)' FROM dual UNION ALL
  SELECT 'LOLOC32','C32_PY_VALUE_DATE','Fecha de compensación (Cobranzas)' FROM dual UNION ALL
  SELECT 'LOLOC00','C00_ISSUE_DATE','Fecha de la transacción (LC)' FROM dual UNION ALL
  SELECT 'LOLOC30','C30_ISSUE_DATE','Fecha de la transacción (Cobranzas)' FROM dual UNION ALL
  SELECT 'LOLOC00','C00_EXPR_LATE','Fecha final (LC)' FROM dual UNION ALL
  SELECT 'LOLOC30','C30_MATURITY_DATE','Fecha final (Cobranzas)' FROM dual UNION ALL
  SELECT 'LOLOC06','C06_PAYEE_CURR_CD','Moneda destino (LC)' FROM dual UNION ALL
  SELECT 'LOLOC32','C32_SETTLEMENT_CUR','Moneda destino (Cobranzas)' FROM dual UNION ALL
  SELECT 'LOLOC00','C00_ORIG_CURR_CODE','Moneda origen (LC)' FROM dual UNION ALL
  SELECT 'LOLOC30','C30_CURR_CODE','Moneda origen (Cobranzas)' FROM dual UNION ALL
  SELECT 'LFX00','XFX_BASE_CURRENCY','Moneda origen (FX)' FROM dual UNION ALL
  SELECT 'LOLOC00','C00_CONF_OPEN_AMT','Monto total (LC)' FROM dual UNION ALL
  SELECT 'LOLOC32','C32_SETTLEMENT_AMT','Monto total (Cobranzas)' FROM dual UNION ALL
  SELECT 'LFX00','XFX_BUY_AMT_FGN','Monto en moneda extranjera (FX)' FROM dual UNION ALL
  SELECT 'LACTG04','AG4_GL_TYPE_CODE','Naturaleza contable' FROM dual UNION ALL
  SELECT 'LACTM00','AM0_NAME_ADDRESS_1','Nombre / razón social titular' FROM dual UNION ALL
  SELECT 'LACTM00','AM0_TAX_PAYER_ID','Documento de identificación (candidato)' FROM dual UNION ALL
  SELECT 'LOLOC00','C00_CUST_DDA_ACCT','Número de producto del cliente (LC)' FROM dual UNION ALL
  SELECT 'LOLOC06','C06_PAYEE_DISB_DDA','Número de producto destino (LC)' FROM dual UNION ALL
  SELECT 'LOLOC30','C30_DRAWEE_ACCOUNT','Número de producto destino (Cobranzas)' FROM dual UNION ALL
  SELECT 'LFX00','XFX_CREDIT_ACCOUNT','Número de producto destino (FX)' FROM dual UNION ALL
  SELECT 'LOLOC02','C02_INTEREST_RATE','Porcentaje de tasa (LC)' FROM dual UNION ALL
  SELECT 'LOLOC30','C30_COMM_RATE','Porcentaje de tasa (Cobranzas)' FROM dual UNION ALL
  SELECT 'LOLOC00','C00_BOOK_EXCH_RATE','Tasa de cambio (LC)' FROM dual UNION ALL
  SELECT 'LOLOC30','C30_BOOK_EXCH_RATE','Tasa de cambio (Cobranzas)' FROM dual UNION ALL
  SELECT 'LFX00','XFX_CROSS_EX_RATE','Tasa de cambio (FX)' FROM dual UNION ALL
  SELECT 'LOLOC00','C00_ADV_BK_CITY_CD','Banco destino (LC, ciudad banco avisador)' FROM dual UNION ALL
  SELECT 'LFX00','XFX_BUY_BANK_NAME','Banco destino (FX, nombre)' FROM dual UNION ALL
  SELECT 'LOLOC06','C06_PAYEE_EXCH_RT','Tasa de cambio (LC, beneficiario)' FROM dual UNION ALL
  SELECT 'LOLOC32','C32_SETTLEMENT_RT','Tasa de cambio (Cobranzas, liquidación)' FROM dual UNION ALL
  SELECT 'LOLOC06','C06_PAYEE_DISB_AMT','Monto total (LC, desembolso beneficiario)' FROM dual UNION ALL
  SELECT 'LACTG01','AG1_DRAWING_AMOUNT','Monto en moneda extranjera (LC)' FROM dual UNION ALL
  SELECT 'LOLOC30','C30_CURRNT_BAL_FGN','Monto en moneda extranjera (Cobranzas)' FROM dual UNION ALL
  SELECT 'LFX00','XFX_BUY_AMT_BAS_OR','Monto total (FX, base original)' FROM dual UNION ALL
  SELECT 'LFX00','XFX_CUST_ACCT_NO','Número de producto del cliente (FX)' FROM dual UNION ALL
  SELECT 'LOLOC02','C02_DB_LCAMT_DDA','Número de producto origen (LC)' FROM dual UNION ALL
  SELECT 'LOLOC02','C02_PAY_COMM_RATE','Porcentaje de tasa (LC, comisión)' FROM dual UNION ALL
  SELECT 'LOLOC30','C30_DEBIT_AMT_MNEM','Naturaleza contable / producto origen (Cobranzas)' FROM dual UNION ALL
  SELECT 'LOLOC30','C30_CREDIT_AMT_MNM','Naturaleza contable (Cobranzas, crédito)' FROM dual UNION ALL
  SELECT 'LOLOC31','C31_DRWR_NME_ADR_1','Nombre / razón social (Cobranzas, girador)' FROM dual UNION ALL
  SELECT 'LOLOC06','C06_NAME_ADDR_1','Nombre / razón social (LC, beneficiario)' FROM dual UNION ALL
  SELECT 'LACTG02','AG2_DEBIT_CODE','Naturaleza contable (LC, comisión)' FROM dual UNION ALL
  SELECT 'LFX00','XFX_CREDIT_CODE','Naturaleza contable (FX)' FROM dual
)
SELECT SYS_CONTEXT('USERENV','SERVER_HOST') AS servidor,
       SYS_CONTEXT('USERENV','DB_NAME')     AS base_de_datos,
       c.atributo,
       t.owner                              AS schema_bd,
       c.tabla,
       c.campo,
       t.data_type, t.data_length, t.data_precision, t.data_scale,
       CASE WHEN t.column_name IS NULL THEN 'NO EXISTE' ELSE 'OK' END AS estado
FROM candidatos c
LEFT JOIN all_tab_columns t
       ON t.table_name = c.tabla
      AND t.column_name = c.campo
      AND t.owner = UPPER('&SCHEMA')
ORDER BY c.atributo, c.tabla;

-- 4. Búsqueda de campos de identificación y tipo de documento que el diccionario no mostró
SELECT owner, table_name, column_name, data_type, data_length
FROM all_tab_columns
WHERE owner = UPPER('&SCHEMA')
  AND (column_name LIKE '%TAX%ID%' OR column_name LIKE '%DOC%TYPE%' OR column_name LIKE '%ID_TYPE%'
       OR column_name LIKE '%IDENT%' OR column_name LIKE '%DOC%NUM%')
ORDER BY table_name, column_name;

-- 5. Perfilado de ejemplo (LC). Las fechas son NUMBER(9); validar el formato con MIN/MAX.
SELECT COUNT(*)                         AS filas,
       COUNT(DISTINCT C00_ORIG_CURR_CODE) AS monedas,
       SUM(CASE WHEN C00_ISSUE_DATE IS NULL OR C00_ISSUE_DATE = 0 THEN 1 ELSE 0 END) AS fecha_vacia,
       MIN(C00_ISSUE_DATE) AS fecha_min,
       MAX(C00_ISSUE_DATE) AS fecha_max,
       MIN(C00_BOOK_EXCH_RATE) AS tasa_min,
       MAX(C00_BOOK_EXCH_RATE) AS tasa_max
FROM &SCHEMA..LOLOC00;

-- 6. Muestra de contraste (sin datos sensibles de clientes)
SELECT C00_GROUP, C00_NUMBER, C00_ISSUE_DATE, C00_ORIG_CURR_CODE, C00_BOOK_EXCH_RATE, C00_CONF_OPEN_AMT
FROM &SCHEMA..LOLOC00
FETCH FIRST 20 ROWS ONLY;

-- 7. Seguimiento de documentos de origen/destino (resultados de la consulta 4):
--    columnas de las tablas y vistas candidatas, con comentarios si existen.
SELECT c.table_name, c.column_name, c.data_type, c.data_length, m.comments
FROM all_tab_columns c
LEFT JOIN all_col_comments m
       ON m.owner = c.owner AND m.table_name = c.table_name AND m.column_name = c.column_name
WHERE c.owner = UPPER('&SCHEMA')
  AND c.table_name IN ('LFTRS00','LFTAP03','LACTM03','TV_BT_CLIENTES','TV_BT_OPERACIONES_NEGOCIADAS','TV_BT_MOV_CUENTAS')
  AND (c.column_name LIKE '%ID%' OR c.column_name LIKE '%SEND%' OR c.column_name LIKE '%RECV%'
       OR c.column_name LIKE '%TIPO%' OR c.column_name LIKE '%NUMERO%' OR c.column_name LIKE '%CUST%')
ORDER BY c.table_name, c.column_id;

-- 8. Definición de las vistas TV_BT_* que traen identificación (para ver de qué tablas salen)
SELECT view_name, text_length
FROM all_views
WHERE owner = UPPER('&SCHEMA')
  AND view_name IN ('TV_BT_CLIENTES','TV_BT_OPERACIONES_NEGOCIADAS','TV_BT_MOV_CUENTAS');
