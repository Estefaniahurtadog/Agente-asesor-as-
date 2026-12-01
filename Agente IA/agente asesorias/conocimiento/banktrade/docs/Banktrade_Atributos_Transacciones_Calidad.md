# BankTrade - Atributos de Transacciones (reglas de calidad) - Producción

Fuentes: `Banktrade_DataDictionary.csv`, `Banktrade_Database_Diccionario_Tablas.md`, `Infraestructura_Banktrade.md`.

## 1. Metadatos técnicos comunes (Producción)

| Metadato | Valor | Estado |
|---|---|---|
| Servidor BD (core) | `APBOG143A` (10.121.107.134) y `APBOG144B` (10.121.107.137), AIX 7.2 | Confirmado por el equipo (26/nov/2026) |
| Conexión | `OPCOMEXSCAN23` - 10.121.107.134 | Confirmado por el equipo |
| Motor | Oracle Database 19c, clúster RAC de 2 nodos, AIX 7.2 | Confirmado |
| Base/instancia | `OPCOMEX` (Producción). Desarrollo usa `QDCOMEX` | Confirmado en diagrama |
| Schema | `ADMTRADE` (Producción y Calidad) | Confirmado por el equipo (26/nov/2026) |
| Nombres de tabla | Prefijo `L*` (ej. `LOLOC00`) | Confirmado |

## 2. Matriz por producto

Estado: **C** = confirmado en diccionario; **P** = parcial/candidato (requiere validar regla de negocio); **N** = no encontrado.

| # | Atributo | LC (LOLOC00/02/06/07) | Cobranzas (LOLOC30/31/32/33) | FX (LFX00/01/02) |
|---|---|---|---|---|
| 1 | Banco destino | P: `LOLOC00.C00_ADV_BK_*` (banco avisador: país, ciudad, cuenta) | N | C: `LFX00.XFX_BUY_BANK_ID`, `XFX_BUY_BANK_NAME` |
| 2 | Código de la transacción | C: `LACTG01.AG1_TRANS_TYPE_CD`; `LLOGA.LGA_REC_TYPE` | C: `LOLOC30.C30_TRANS_TYPE` | N |
| 3 | Fecha de compensación | P: `LOLOC02.C02_RELEASE_DATE` | P: `LOLOC32.C32_PY_VALUE_DATE` | N |
| 4 | Fecha de la transacción | C: `LOLOC00.C00_ISSUE_DATE` | C: `LOLOC30.C30_ISSUE_DATE` | N |
| 5 | Fecha final | P: `LOLOC00.C00_EXPR_LATE` (vencimiento) | P: `LOLOC30.C30_MATURITY_DATE` | N |
| 6 | Moneda destino | C: `LOLOC06.C06_PAYEE_CURR_CD` | C: `LOLOC32.C32_SETTLEMENT_CUR` | P: `LFX01/02.XFX_CURRENCY_01/02` |
| 7 | Moneda origen | C: `LOLOC00.C00_ORIG_CURR_CODE`; `LACTG01.AG1_CURRENCY_CODE` | C: `LOLOC30.C30_CURR_CODE` | C: `LFX00.XFX_BASE_CURRENCY` |
| 8 | Monto total | P: `LOLOC00.C00_CONF_OPEN_AMT`; `LOLOC06.C06_PAYEE_DISB_AMT` | C: `LOLOC32.C32_SETTLEMENT_AMT` | P: `LFX00.XFX_BUY_AMT_BAS_OR/LT` |
| 9 | Monto total en moneda extranjera | P: `LACTG01.AG1_DRAWING_AMOUNT` | P: `LOLOC30.C30_CURRNT_BAL_FGN` | C: `LFX00.XFX_BUY_AMT_FGN`; `LFX01/02.XFX_AMT_FGN_01/02` |
| 10 | Naturaleza contable | P: `LACTG04.AG4_GL_TYPE_CODE`; `LACTG02.AG2_DEBIT_CODE` | P: `LOLOC30.C30_DEBIT_AMT_MNEM`, `C30_CREDIT_AMT_MNM` | P: `LFX00.XFX_CREDIT_CODE` |
| 11 | Nombre / razón social titular | C: `LACTM00.AM0_NAME_ADDRESS_1..6`; `LOLOC06.C06_NAME_ADDR_1..6` | C: `LOLOC31.C31_DRWR_NME_ADR_1..6`, `C31_DRWE_NME_ADR_1..6` | P: `LFX00.XFX_CUST_ACRONYM` |
| 12 | Nro. documento consumidor (transacción) | P: `LACTM00.AM0_TAX_PAYER_ID` (CHAR 9, tax ID) | P: ídem vía cuenta | P: ídem vía cuenta |
| 13 | Nro. documento destino | N | N | N |
| 14 | Nro. documento origen | N | N | N |
| 15 | Nro. producto del cliente | C: `LOLOC00.C00_CUST_DDA_ACCT`; `LACTM00.AM0_ACCOUNT_NUM` | P: ídem vía cuenta | C: `LFX00.XFX_CUST_ACCT_NO` |
| 16 | Nro. producto destino | C: `LOLOC06.C06_PAYEE_DISB_DDA` | C: `LOLOC30.C30_DRAWEE_ACCOUNT` | C: `LFX00.XFX_CREDIT_ACCOUNT` |
| 17 | Nro. producto origen | C: `LOLOC02.C02_DB_LCAMT_DDA` | P: `LOLOC30.C30_DEBIT_AMT_MNEM` (mnemónico, no cuenta) | P |
| 18 | Porcentaje de tasa | P: `LOLOC02.C02_INTEREST_RATE`, `C02_PAY_COMM_RATE` | P: `LOLOC30.C30_COMM_RATE` | N |
| 19 | Tasa de cambio | C: `LOLOC00.C00_BOOK_EXCH_RATE`; `LOLOC02.C02_FGN_EX_RT_BOOK`; `LOLOC06.C06_PAYEE_EXCH_RT` | C: `LOLOC30.C30_BOOK_EXCH_RATE`; `LOLOC32.C32_SETTLEMENT_RT` | C: `LFX00.XFX_CROSS_EX_RATE` |
| 20 | Tipo doc. destino | N | N | N |
| 21 | Tipo doc. origen | N | N | N |

## 3. Resultados de la validación en Producción (ejecutada por el equipo, 1/dic/2026)

| Consulta | Resultado |
|---|---|
| 1. Conexión | Servidor `apbog143a`, base `OPCOMEX`, instancia física `OPCDB701` (nodo del RAC), usuario de conexión `USRTRADE` |
| 2. Tablas del core | Las 5 tablas consultadas existen en `ADMTRADE` |
| 2b. Tablas visibles | 1.066 en `ADMTRADE` (el diccionario hablaba de unas 300; incluye vistas `TV_BT_*`, copias `R/S/T/X/Z*` e históricos) |
| 3. Campos candidatos | Los 46 campos existen (`OK`). Fechas `NUMBER(9)`, montos `NUMBER(18,2)`, tasas `NUMBER(17,9)`, coinciden con el diccionario |
| 5. Perfilado `LOLOC00` | 21.027 filas, 7 monedas, 323 fechas vacías, fecha mínima 0, fecha máxima 1261127, tasa de 0 a 5242,07 |
| 6. Muestra | Fechas como 1140131 y tasa 1,0 para COP |

Hallazgos:
- **Formato de fecha CYYMMDD**: 1140131 es 31/01/2014 y 1261127 es 27/11/2026 (C=1 significa siglo 20xx).
- **Calidad**: hay fechas en 0 o vacías (323 de 21.027) y tasas en 0.
- **Longitudes de CHAR**: `data_length` está en bytes (140 para un campo de 35 caracteres en UTF-8). No usarlo como longitud de negocio.
- **Documentos (consulta 4)**: sí existen campos de documento y tipo de documento, aunque no en las tablas de LC/Cobranzas:
  - Clientes: `LACTM03.XAM_CUST_IDENTIFIR` (número) y `XAM_CUSTMR_ID_TYPE` (tipo).
  - Transferencias (origen y destino): `LFTRS00.XFTS0_SEND_ID_TYPE` y `XFTS0_RECV_ID_TYPE`; `LFTAP03.XFTA3_SEND_ID_TYPE` y `XFTA3_RECV_ID_TYPE`. Falta ubicar los campos del número.
  - Vistas de reporte con `IDENTIFICACION` y `TIPO_IDENTIFICACION`: `TV_BT_CLIENTES`, `TV_BT_OPERACIONES_NEGOCIADAS`, `TV_BT_MOV_CUENTAS`.
  - Reembolsos: `LOLOC20.XR0_DRAWEE_ID_TYPE` y `XR0_ISSUE_ID_TYPE`.

## 4. Pendientes

- Atributos 13, 14, 20 y 21: no hay campo en el diccionario; probablemente viven en el maestro de clientes del banco (fuera de BankTrade). Confirmar con el equipo de la aplicación.
- Préstamos (`LLNIS05`, `LLNPY`) y transferencias/remesas (`LFTRS00`, `LRM00/01`): identificadas como tablas, pero no se mapeó campo por campo.
- Instancia de Calidad: el diagrama de Calidad se leyó con menos nitidez; confirmar con DBA (Producción ya está confirmada: `OPCOMEX`, schema `ADMTRADE`).
- Si algún atributo está en el clúster Oracle 12c `OPSUPFIN` (reportes, SAP BO), habría que mapearlo aparte.
- Los campos de fecha son numéricos (`NUMB 9`, formato por validar).
- Corrección: en la respuesta anterior el campo 1 apuntaba a `C00_ADV_BK_REF_NUM`, que es una referencia y no un banco; se reemplazó por `C00_ADV_BK_*`.
