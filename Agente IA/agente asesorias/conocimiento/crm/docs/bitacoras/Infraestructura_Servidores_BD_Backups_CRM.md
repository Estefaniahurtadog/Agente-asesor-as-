# Infraestructura, base de datos y respaldos de Occicliente

> Conversion selectiva de filas CRM. Fuente: `originales/crm/bitacoras/1.InfoAplicacionesSoporteCBS.xlsx`.
> Metadatos del libro: creado 2025-05-19 15:50:27; modificado 2026-12-03 20:45:39.
> Inventario de soporte: validar con Infraestructura antes de asumir que refleja el estado actual.

## Resumen de ambientes
- Produccion: la hoja `OnPremise` lista cuatro servidores de aplicacion y dos nodos de base de datos.
- QA/Desarrollo: la hoja `Servidores` lista un unico servidor etiquetado conjuntamente como QA y DEV; no distingue ambos ambientes.
- Base de datos QA: estas hojas no identifican un servidor o instancia de BD de QA.
- La entrada de backup `OPCRM / 10.120.2.221` aparece en la hoja de respaldos; el inventario no la mapea explicitamente a APBOG07 o APBOG08.

## Servidores de aplicacion y QA/DEV - hoja `Servidores`

| Aplicación | Servidor | Ip | Campo adicional sin encabezado |
| --- | --- | --- | --- |
| Occicliente | XSTABOG15-151 | 10.120.2.216 |  |
| Occicliente | XSTABOG15-145 | 10.120.2.209 | 10.121.133.167 |
| Occicliente | XSTABOG15-146 | 10.120.2.211 |  |
| Occicliente | XSTABOG15-147 | 10.120.2.213 |  |
| Occicliente QA Y DEV | XSTABOG15-76 | 10.120.25.142 |  |

La hoja `Servidores` incluye un dato adicional `10.121.133.167` para XSTABOG15-145 en una columna sin encabezado. No se asigna significado a ese valor porque la fuente no etiqueta la columna.

## Acceso de la aplicacion - hoja `Aplicaciones`

| Aplicación | URL | Ingreso | Servidores |
| --- | --- | --- | --- |
| Occicliente | http://boc085.prd.app.bancodeoccidente.net:18100/psp/c90ocpcc/?cmd=login&languageCd=ESP& | IDM Sharepoint | On Premise |

## Inventario OnPremise por ambiente - hoja `OnPremise`

| Aplicación | Servidor | Ip / identificador BD | tipo aplicación | Ambiente | url | balanceador | Habilitadores | Fecha de migración | Fecha de estabilización | Fecha apagado | Repositorios |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Occicliente aplicación | XSTABOG15-151 | 10.120.2.216 | on premise | Producción | Puerto 18600: http://xstabog15-151.bancodeoccidente.net:18600/psp/c90poamcc/EMPLOYEE/CRM/h/?tab=DEFAULT | http://boc085.prd.app.bancodeoccidente.net:18100/psp/c90ocpcc/?cmd=login&languageCd=ESP | SQL DEVELOPER-WIND SERV |  |  | Fecha tentativa MARZO 2026 |  |
| Occicliente aplicación | XSTABOG15-145 | 10.120.2.209 | on premise | Producción | Puerto 18600: http://xstabog15-145.bancodeoccidente.net:18600/psp/c90poamcc/EMPLOYEE/CRM/h/?tab=DEFAULT // puerto 18100: http://xstabog15-145:18100/psc/c90ocpcc/?cmd=login&languageCd=ESP | http://boc085.prd.app.bancodeoccidente.net:18100/psp/c90ocpcc/?cmd=login&languageCd=ESP | SQL DEVELOPER-WIND SERV |  |  | Fecha tentativa MARZO 2026 |  |
| Occicliente aplicación | XSTABOG15-146 | 10.120.2.211 | on premise | Producción | Puerto 18600: http://xstabog15-146.bancodeoccidente.net:18600/psp/c90poamcc/EMPLOYEE/CRM/h/?tab=DEFAULT // puerto 18100: http://xstabog15-146:18100/psc/c90ocpcc/?cmd=login&languageCd=ESP | http://boc085.prd.app.bancodeoccidente.net:18100/psp/c90ocpcc/?cmd=login&languageCd=ESP | SQL DEVELOPER-WIND SERV |  |  | Fecha tentativa MARZO 2026 |  |
| Occicliente aplicación | XSTABOG15-147 | 10.120.2.213 | on premise | Producción | Puerto 18600: http://xstabog15-147.bancodeoccidente.net:18600/psp/c90poamcc/EMPLOYEE/CRM/h/?tab=DEFAULT // puerto 18100: http://xstabog15-147:18100/psc/c90ocpcc/?cmd=login&languageCd=ESP | http://boc085.prd.app.bancodeoccidente.net:18100/psp/c90ocpcc/?cmd=login&languageCd=ESP | SQL DEVELOPER-WIND SERV |  |  | Fecha tentativa MARZO 2026 |  |
| Occicliente BD | APBOG07 | OPCRM1 | AIX | Producción |  |  |  |  |  |  |  |
| Occicliente BD | APBOG08 | OPCRM2 | AIX | Producción |  |  |  |  |  |  |  |

En las filas `Occicliente BD`, la tercera columna contiene los identificadores `OPCRM1` y
`OPCRM2`, no direcciones IP.

La columna `Fecha apagado` registra `Fecha tentativa MARZO 2026` para los servidores de
aplicacion. Segun la aclaracion del usuario del 2026-12-07, los servidores de Produccion no se
han apagado y continuan operando mientras sigue la migracion de CRM a Siebel. Por tanto, la
fecha del inventario era tentativa y no representa un apagado ejecutado.

## Politicas de backup de BD - hoja `BackupsBD`

| Aplicación | Base de datos | Politica | Tipo de Backup | Dias | Hora |
| --- | --- | --- | --- | --- | --- |
| OcciCliente | OPCRM /10.120.2.221 | PB_BD_ONLINE | Online | RMAN |  |
| OcciCliente | OPCRM /10.120.2.221 | PB_BD_ARCHLOG | Archive logs | RMAN |  |
| OcciCliente | OPCRM /10.120.2.221 | Export BD |  | Lunes - Domingo | 23:00 hrs |
| OcciCliente | OPCRM /10.120.2.221 | Mensual 10a BDFiles |  | Lunes - Domingo | 23:00 hrs |

La fuente deja `RMAN` en la columna `Dias` para las politicas `PB_BD_ONLINE` y `PB_BD_ARCHLOG`; se conserva literalmente y debe confirmarse la estructura de columnas. Para `Export BD` y `Mensual 10a BDFiles`, registra lunes-domingo a las 23:00; el nombre mensual y la frecuencia diaria aparente requieren aclaracion.

## Actividad de salud de CRM - hoja `Actividades salud aplicaciones`

| Aplicación | Activdad |
| --- | --- |
| Occicliente - CRM | REINCIO CONTROLADO SERVIDORES APLICACIÓN |

## Sistemas legados relacionados - hoja `Legados`

| Aplicación | Legado |
| --- | --- |
| Occicliente | Fiserv |
| Occicliente | Flexcube |
