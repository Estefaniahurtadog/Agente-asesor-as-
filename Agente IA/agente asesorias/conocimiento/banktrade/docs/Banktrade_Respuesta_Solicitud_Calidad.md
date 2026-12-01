# Respuesta: Metadatos técnicos del dominio Transacciones Monetarias y no Monetarias (BankTrade)

Ambiente: Producción. Validado contra la base de datos el 1/dic/2026 (existencia, tipo y formato de los campos).

## Metadatos comunes

| Metadato | Valor |
|---|---|
| Nombre del servidor | `apbog143a` (nodo del clúster; el otro nodo es `apbog144b`), AIX 7.2 |
| Conexión | `OPCOMEXSCAN23` |
| Base de datos | `OPCOMEX` (Oracle 19c RAC; instancia física `OPCDB701` en este nodo) |
| Schema | `ADMTRADE` |

BankTrade almacena la información por producto: Cartas de crédito (LC), Cobranzas (COB), Divisas (FX) y Transferencias (TRF). Por eso cada atributo se informa por producto.

## Atributos

| # | Atributo | Producto | Tabla | Campo | Tipo |
|---|---|---|---|---|---|
| 1 | Banco destino | FX | LFX00 | XFX_BUY_BANK_ID / XFX_BUY_BANK_NAME | CHAR |
| 1 | Banco destino | LC | LOLOC00 | C00_ADV_BK_COUNTRY / C00_ADV_BK_CITY_CD (banco avisador) | CHAR |
| 2 | Código de la transacción | LC | LACTG01 | AG1_TRANS_TYPE_CD | CHAR |
| 2 | Código de la transacción | COB | LOLOC30 | C30_TRANS_TYPE | CHAR |
| 3 | Fecha de compensación | LC | LOLOC02 | C02_RELEASE_DATE | NUMBER(9) |
| 3 | Fecha de compensación | COB | LOLOC32 | C32_PY_VALUE_DATE | NUMBER(9) |
| 4 | Fecha de la transacción | LC | LOLOC00 | C00_ISSUE_DATE | NUMBER(9) |
| 4 | Fecha de la transacción | COB | LOLOC30 | C30_ISSUE_DATE | NUMBER(9) |
| 5 | Fecha final | LC | LOLOC00 | C00_EXPR_LATE | NUMBER(9) |
| 5 | Fecha final | COB | LOLOC30 | C30_MATURITY_DATE | NUMBER(9) |
| 6 | Moneda destino | LC | LOLOC06 | C06_PAYEE_CURR_CD | CHAR |
| 6 | Moneda destino | COB | LOLOC32 | C32_SETTLEMENT_CUR | CHAR |
| 7 | Moneda origen | LC | LOLOC00 | C00_ORIG_CURR_CODE | CHAR |
| 7 | Moneda origen | COB | LOLOC30 | C30_CURR_CODE | CHAR |
| 7 | Moneda origen | FX | LFX00 | XFX_BASE_CURRENCY | CHAR |
| 8 | Monto total | LC | LOLOC00 | C00_CONF_OPEN_AMT | NUMBER(18,2) |
| 8 | Monto total | COB | LOLOC32 | C32_SETTLEMENT_AMT | NUMBER(18,2) |
| 8 | Monto total | FX | LFX00 | XFX_BUY_AMT_BAS_OR | NUMBER(18,4) |
| 9 | Monto en moneda extranjera | LC | LACTG01 | AG1_DRAWING_AMOUNT | NUMBER(18,2) |
| 9 | Monto en moneda extranjera | COB | LOLOC30 | C30_CURRNT_BAL_FGN | NUMBER(18,2) |
| 9 | Monto en moneda extranjera | FX | LFX00 | XFX_BUY_AMT_FGN | NUMBER(18,4) |
| 10 | Naturaleza contable | General | LACTG04 | AG4_GL_TYPE_CODE | CHAR |
| 10 | Naturaleza contable | COB | LOLOC30 | C30_DEBIT_AMT_MNEM / C30_CREDIT_AMT_MNM | CHAR |
| 10 | Naturaleza contable | FX | LFX00 | XFX_CREDIT_CODE | CHAR |
| 11 | Nombre o razón social del titular | General | LACTM00 | AM0_NAME_ADDRESS_1 | CHAR |
| 11 | Nombre o razón social del titular | COB | LOLOC31 | C31_DRWR_NME_ADR_1 | CHAR |
| 12 | Documento del consumidor de la transacción | General | LACTM00 | AM0_TAX_PAYER_ID | CHAR |
| 12 | Documento del consumidor de la transacción | Clientes | LACTM03 | XAM_CUST_IDENTIFIR | CHAR |
| 13 | Documento destino | TRF | LFTRS00 / LFTAP03 | Por ubicar (número del receptor) | — |
| 14 | Documento origen | TRF | LFTRS00 / LFTAP03 | Por ubicar (número del emisor) | — |
| 15 | Número de producto del cliente | LC | LOLOC00 | C00_CUST_DDA_ACCT | CHAR |
| 15 | Número de producto del cliente | FX | LFX00 | XFX_CUST_ACCT_NO | CHAR |
| 16 | Producto destino | LC | LOLOC06 | C06_PAYEE_DISB_DDA | CHAR |
| 16 | Producto destino | COB | LOLOC30 | C30_DRAWEE_ACCOUNT | CHAR |
| 16 | Producto destino | FX | LFX00 | XFX_CREDIT_ACCOUNT | CHAR |
| 17 | Producto origen | LC | LOLOC02 | C02_DB_LCAMT_DDA | CHAR |
| 18 | Porcentaje de tasa | LC | LOLOC02 | C02_INTEREST_RATE / C02_PAY_COMM_RATE | NUMBER |
| 18 | Porcentaje de tasa | COB | LOLOC30 | C30_COMM_RATE | NUMBER(17,9) |
| 19 | Tasa de cambio | LC | LOLOC00 | C00_BOOK_EXCH_RATE | NUMBER(17,9) |
| 19 | Tasa de cambio | COB | LOLOC30 | C30_BOOK_EXCH_RATE | NUMBER(17,9) |
| 19 | Tasa de cambio | FX | LFX00 | XFX_CROSS_EX_RATE | NUMBER(17,9) |
| 20 | Tipo de documento destino | TRF | LFTRS00 | XFTS0_RECV_ID_TYPE | CHAR |
| 21 | Tipo de documento origen | TRF | LFTRS00 | XFTS0_SEND_ID_TYPE | CHAR |

## Observaciones

- Las fechas se almacenan como número en formato CYYMMDD (1140131 = 31/01/2014); el valor 0 indica fecha vacía.
- Se identificó que `LOLOC00` tiene fechas vacías (0) y tasas en 0, útiles para las reglas de calidad.
- Los atributos 13 y 14 (número de documento de origen y destino) están en validación; los tipos de documento (20 y 21) existen en el módulo de transferencias.
- Existen vistas de reporte (`TV_BT_CLIENTES`, `TV_BT_OPERACIONES_NEGOCIADAS`, `TV_BT_MOV_CUENTAS`) con identificación y tipo de identificación consolidados; se pueden usar si se prefiere una fuente única.
