> Transcripción del diagrama de infraestructura **"Infraestructura Banktrade V17.pdf"**
> (`originales/banktrade/Infraestructura Banktrade V17.pdf`).
> Proyecto: CQ209750 — Upgrade BankTrade V17. División de Tecnología — Subgerencia de
> Infraestructura. Elaboró/Diagramó: David Cañón.
> El PDF contiene 3 esquemas (uno por ambiente): Desarrollo (Esquema N°1, v1,
> 05/noviembre/2021), Pruebas (Esquema N°2, v1.2, 21/noviembre/2022) y Producción
> (Esquema N°3, v1.1, 21/noviembre/2022).
> Las IPs y nombres de servidor de Desarrollo y Producción fueron leídos con zoom alto sobre
> el diagrama y tienen **alta confianza**. Los de Pruebas se leyeron a menor zoom y algunos
> dígitos pueden tener error de transcripción (marcados igualmente, pero conviene confirmar
> contra el PDF si se requiere precisión exacta, p. ej. para firewall/redes).

# Infraestructura de BankTrade v17 (Desarrollo / Pruebas / Producción)

## 0. Patrón general (los 3 ambientes comparten esta forma)

```
Usuarios Banktrade/Clientrade → https → Firewall interno → Red LAN – CPD Bogotá
        → (Pruebas y Producción: Balanceador de carga) →
   VLAN "app" (servidores Windows + servidor(es) AIX "core")
        → VLAN "bd" (servidor(es) de base de datos)
        → SAN
```

Cada ambiente tiene **3 roles de servidor de aplicaciones** que se repiten:

1. **Webprinting / AlertU / BT Imaging / UC HTML** → Windows Server + **Oracle WebLogic 14 +
   IIS 10 + Java 11** (este es el front Java/WebLogic mencionado en `Perfil_Aplicacion_BankTrade.md`).
2. **"CT Absorber/Collector" / TS Online /BIP .NET / Central Collector / RECON / BTS.W/S /
   IPSATP** → Windows Server + **IIS 10 + .NET 4.8** (este es el servicio "collector" en IIS;
   la etiqueta literal del diagrama es **"CT Absorber/Collector"** — "CT" no se define en el
   PDF, pero queda documentado tal como aparece; es un servicio .NET independiente del front
   Java, corre en **otro** servidor Windows).
3. **Banktrade v17 / BIS ClientTrade / BIS OPAS / BIS RECON / BIS Ventanilla** → servidor
   **AIX 7.2 (PowerVM)** con **MQ Client 9.1 + Oracle Client 19 + Java 11** — este es el
   **núcleo** (core) de BankTrade.

Y **2 roles de base de datos**:

- **SQL Server** (Windows) — instancia para *Tradestats Management / AlertU / Imaging / RECON*.
- **Oracle Database** (AIX) — instancia para el **core Banktrade** (tablas `L*` documentadas en
  `Banktrade_Database_Diccionario_Tablas.md` / `Banktrade_DataDictionary.csv`).

---

## 1. Ambiente de Desarrollo (Esquema N°1, v1 — 05/nov/2021)

Red LAN – CPD Bogotá → Firewall interno → https → Usuarios Banktrade/Clientrade.
**Sin balanceador de carga** (acceso directo). VLAN 1127 (app) → VLAN 68 (BD) → SAN.

### Servidores de aplicaciones (VLAN 1127)

| Servidor | IP | SO / Plataforma | Rol funcional | Stack técnico |
|---|---|---|---|---|
| VWDSTABOG15-09 | 10.121.117.70 | Windows Server 2019 (VMware) | Webprinting, AlertU, BT Imaging, UC HTML | Oracle WebLogic 14, IIS 10, Java 11 |
| VWDSTABOG15-10 | 10.121.117.69 | Windows Server 2019 (VMware) | CT Absorber/Collector, TS Online/BIP .NET, Central Collector, RECON, BTS.W/S, IPSATP | IIS 10, .NET 4.8 |
| ADBOG03E | 10.121.117.75 | AIX 7.2 (PowerVM) | **Banktrade v17 (core)**, BIS ClientTrade, BIS OPAS, BIS RECON, BIS Ventanilla | MQ Client 9.1, Oracle Client 19, Java 11 |

### Servidores de base de datos (VLAN 68)

| Servidor | IP | SO / Plataforma | Motor / Instancia | Soporta |
|---|---|---|---|---|
| VWDSTABOG15-11 | 10.120.31.44 | Windows Server 2019 (VMware) | SQL Server, collation `Latin1_General_CP1_CI_AS`, instancia **SDCOMEX** | Tradestats Management, AlertU, Imaging, RECON |
| ADBOG06D | 10.120.31.45 | AIX 7.2 (PowerVM) | Oracle Database, encoding `AL32UTF8`, instancia **QDCOMEX** | Banktrade (core) |

Cierra con **SAN** compartido entre ambos servidores de BD.

---

## 2. Ambiente de Pruebas (Esquema N°2, v1.2 — 21/nov/2022)

Mismo patrón, pero **con balanceador de carga** (VLAN "xx" en el diagrama, nombre de entrada
tipo `boc##.tes.app.bancodeoccidente.net`) y **5 servidores de aplicaciones** en vez de 3
(más redundancia que Desarrollo). ⚠️ *IPs leídas a menor zoom, confirmar contra el PDF si se
requiere exactitud total.*

### Servidores de aplicaciones (VLAN 63)

| Servidor (aprox.) | Rol funcional | Stack técnico |
|---|---|---|
| VWTSTABOG15-443 | Webprinting, AlertU, BT Imaging, UC HTML | Oracle WebLogic 14, IIS 10, Java 11 |
| VWTSTABOG15-444/445 | CT Absorber/Collector, TS Online/BIP .NET, Central Collector, RECON, BTS.W/S, IPSATP | IIS 10, .NET 4.8 |
| ATBOG030D | Banktrade v17 (core), BIS ClientTrade, BIS OPAS, BIS RECON, BIS Ventanilla | MQ Client 9.1, Oracle Client 19, Java 11 (AIX 7.2) |
| ATBOG031E | Banktrade v17 (core) — nodo adicional | MQ Client 9.1, Oracle Client 19, Java 11 (AIX 7.2) |

### Servidores de base de datos (VLAN 66)

| Servidor (aprox.) | Motor / Instancia | Soporta |
|---|---|---|
| VWTSTABOG15-442 | SQL Server 2019, instancia SDCOMEX | Tradestats Management, AlertU, Imaging, RECON |
| ATBOG032D / ATBOG033E | Oracle RAC 19c | Banktrade (core) |
| LTBOG109V (≈10.120.87.154) | Oracle Database 12c (Oracle Linux) | Componente adicional (no identificado con certeza en el diagrama) |
| "SAP BD" (caja aparte, rotulada "CORREO"/integración) | — | Integración con SAP — ⚠️ por confirmar el detalle exacto |

---

## 3. Ambiente de Producción (Esquema N°3, v1.1 — 21/nov/2022)

Mismo patrón que Pruebas, con **balanceador de carga** confirmado con alto zoom:
`bocxx.prd.app.bancodeoccidente.net` → `[10.120.16.xxx]` (el diagrama enmascara el último
octeto/el nombre de VLAN con "xx", es así literalmente en el PDF, no es un error de lectura).

### Servidores de aplicaciones (VLAN 79)

| Servidor | IP | SO / Plataforma | Rol funcional | Stack técnico |
|---|---|---|---|---|
| VWPSTABOG15-187 | 10.121.83.39 | Windows Server 2019 (VMware) | Webprinting, AlertU, BT Imaging, UC HTML | Oracle WebLogic 14 |
| VWPSTABOG15-188 | 10.121.83.44 | Windows Server 2019 (VMware) | Webprinting, AlertU, BT Imaging, UC HTML (par balanceado del anterior) | Oracle WebLogic 14 |
| VWPSTABOG15-189 | 10.121.83.37 | Windows Server 2019 (VMware) | CT Absorber/Collector, TS Online/BIP .NET, Central Collector, RECON, BTS.W/S, IPSATP | IIS 10 |
| VWPSTABOG15-190 | 10.121.83.38 | Windows Server 2019 (VMware) | Mismo rol (par balanceado del anterior) | IIS 10, .NET 4.8 |

### Servidores "core" (VLAN 51) — clúster activo de 2 nodos

| Servidor | IP | SO / Plataforma | Rol funcional | Stack técnico | Filesystem compartido |
|---|---|---|---|---|---|
| APBOG141A | 10.120.21.226 | AIX 7.2 (PowerVM) | Banktrade v17 (core), BIS ClientTrade, BIS OPAS, BIS RECON, BIS Ventanilla | MQ Client 9.1, Oracle Client 19, Java 11 | GPFS 5.5.5.199 (VLAN 13) |
| APBOG142B | 10.120.21.227 | AIX 7.2 (PowerVM) | Mismo rol — nodo par del clúster | MQ Client 9.1, Oracle Client 19, Java 11 | GPFS 5.5.5.200 (VLAN 51) |

Ambos nodos comparten un **FileSystem** vía GPFS — es decir, en Producción el núcleo de
BankTrade corre en un **clúster de 2 nodos AIX con filesystem compartido (GPFS)**, no en un
único servidor como en Desarrollo. También se etiquetan agentes `BK_TSM` (backup, Tivoli
Storage Manager) en cada nodo.

### Servidores de base de datos (VLAN 329 — "BD Banktrade")

| Servidor (VIP) | IP | Filesystem compartido |
|---|---|---|
| APBOG143A_vip | 10.121.107.135 | GPFS 5.5.5.201 (VLAN 53) |
| ATBOG33E_vip | 10.121.107.138 | GPFS 5.5.5.20x (VLAN 53) |

Esto confirma que la base de datos de Producción es un **clúster Oracle RAC de 2 nodos**
(nombres `_vip` = IP virtual típica de Oracle RAC/Grid Infrastructure), consistente con la
instancia `QDCOMEX` usada en los demás ambientes — no se alcanzó a leer el nombre exacto de
instancia en Producción con certeza total.

---

## 3.1 Listado de servidores suministrado por el equipo (V12 y V17)

Fuente: listado entregado por el usuario (texto del equipo, sin fecha). Se contrasta con los diagramas anteriores.

### V12 (ClientTrade, Windows)

| Ambiente | Servidor | IP |
|---|---|---|
| Calidad | XSTABOG15-482 | 10.120.23.31 |
| Calidad | XSTABOG15-483 | 10.120.23.32 |
| Producción | XSTABOG15-267 | 10.121.83.20 |
| Producción | XSTABOG15-268 | 10.121.83.21 |

### V17

| Ambiente | Tipo | Servidor | IP |
|---|---|---|---|
| Calidad | Windows | vwtstabog15-443 | 10.120.23.154 |
| Calidad | Windows | vwtstabog15-444 | 10.120.23.159 |
| Calidad | Windows | vwtstabog15-445 | 10.120.23.152 |
| Calidad | Windows | vwtstabog15-446 | 10.120.23.153 |
| Producción | Windows | vwpstabog15-187 | 10.121.83.39 |
| Producción | Windows | vwpstabog15-188 | 10.121.83.44 |
| Producción | Windows | vwpstabog15-189 | 10.121.83.37 |
| Producción | Windows | vwpstabog15-190 | 10.121.83.38 |
| Calidad | AIX | atbog30d | 10.121.104.72 |
| Calidad | AIX | atbog301e | 10.121.104.73 |
| Producción | AIX | apbog141a | 10.120.21.226 |
| Producción | AIX | apbog142b | 10.120.21.22 (ver nota) |

### Datos confirmados por el equipo para Producción (26/nov/2026)

Prevalecen sobre la lectura del diagrama de más abajo.

| Metadato | Valor |
|---|---|
| Servidores | `APBOG143A` (10.121.107.134) y `APBOG144B` (10.121.107.137), AIX 7.2 |
| Conexión | `OPCOMEXSCAN23` - 10.121.107.134 |
| Motor | Oracle 19c, clúster RAC de 2 nodos |
| Instancia | `OPCOMEX` |
| Schema | `ADMTRADE` |

Nota: el diagrama rotulaba el SCAN como `OTCONSSCAN22` (10.121.107.140 a .142); esa lectura queda reemplazada.

### Bases de datos de Producción (diagrama v1.1.1, 21/nov/2022, leído en imagen nítida)

Esta lectura corrige la de la sección 3 (VLAN 329).

| Servidor | IP | Plataforma | Motor / Instancia | Soporta |
|---|---|---|---|---|
| APBOG143A | 10.121.107.134 (VIP `APBOG143A_vip` 10.121.107.135) | AIX 7.2 | Oracle 19c, RAC, instancia **OPCOMEX** | Core BankTrade |
| APBOG144B | 10.121.107.137 (VIP 10.121.107.138, rotulado `ATBOG33E_vip`) | AIX 7.2 | Oracle 19c, RAC, instancia **OPCOMEX** | Core BankTrade |
| SCAN (lectura del diagrama, reemplazada por `OPCOMEXSCAN23`) | 10.121.107.140, .141, .142 | — | Listener del RAC | Punto de conexión del cliente |
| VWPSTABOG15-191 | 10.121.107.133 | Windows Server 2019 | SQL Server 2019, instancia **SPCOMEX** | Tradestats Management, AlertU, Imaging, RECON |
| LPBOG161V | 10.121.107.60 | Oracle Linux 7.5 | Oracle 12c, RAC, instancia **OPSUPFIN** | Clúster "CDATOS" |
| LPBOG162V | 10.121.107.61 | Oracle Linux 7.5 | Oracle 12c, RAC, instancia **OPSUPFIN** | Clúster "CDATOS" |

- Los puertos rotulados son 1621 (hacia Oracle) y 65106 (hacia SQL Server).
- Al clúster CDATOS se conecta "SAP BO" (BusinessObjects), por lo que parece una base de reportes. No confirmado qué contiene.
- El diagrama rotula el nodo 2 como `ATBOG33E_vip` pero el servidor es APBOG144B. Es probable que sea un rótulo heredado de Calidad.
- La instancia del core en Producción es `OPCOMEX`; `QDCOMEX` era la de Desarrollo.

### Schema de base de datos

El schema del core BankTrade es **`ADMTRADE`** en Calidad y en Producción (confirmado por el equipo el 26/nov/2026). Falta confirmar el de Desarrollo.

### Contraste con los diagramas

| Punto | Resultado |
|---|---|
| Windows V17 Producción (187-190) | Coincide en nombres e IPs. |
| AIX V17 Producción (apbog141a) | Coincide, IP 10.120.21.226. |
| AIX V17 Producción (apbog142b) | El diagrama indica 10.120.21.227; el listado dice 10.120.21.22. Parece IP truncada; usar .227 hasta confirmar. |
| Windows V17 Calidad | Coincide con 443 a 445; el listado añade 446, que el diagrama no mostraba. |
| AIX V17 Calidad | El diagrama decía ATBOG030D y ATBOG031E; el listado dice atbog30d y atbog301e. Posible diferencia de lectura del diagrama; confirmar. |
| V12 ClientTrade | Información nueva, no estaba en los diagramas (que describen V17). |
| Servidores de BD | El listado no los incluye; se mantienen los del diagrama (en Producción `APBOG143A_vip` y `ATBOG33E_vip`). |
| Función de cada servidor Windows V17 | El listado no la indica; se mantiene la del diagrama (443 front Java; 444 a 445 collector .NET). Falta saber qué hace el 446. |

---

## 4. Conclusiones para `Perfil_Aplicacion_BankTrade.md`

Esta información permite **resolver** varias de las preguntas abiertas del perfil de
arquitectura:

1. **"CT" en los servicios de IIS**: la etiqueta literal y completa en el diagrama oficial es
   **"CT Absorber/Collector"**, agrupada junto a "TS Online/BIP .NET", "Central Collector",
   "RECON", "BTS.W/S" e "IPSATP", corriendo en IIS 10 + .NET 4.8 en un servidor Windows
   **distinto** del que aloja el front Java/WebLogic. El PDF no define qué significa "CT" como
   sigla — solo confirma el nombre del componente y dónde corre.
2. **Relación Java/WebLogic ↔ núcleo COBOL/AIX**: el diagrama confirma que son capas
   **separadas y paralelas**, no una reemplaza a la otra: (a) Front Java/WebLogic (Webprinting,
   AlertU, BT Imaging, UC HTML), (b) servicio .NET/IIS "collector" (CT Absorber/Collector,
   TS Online/BIP, Central Collector, RECON, BTS.W/S, IPSATP), y (c) el **núcleo real** del
   "Banktrade v17" (BIS ClientTrade/OPAS/RECON/Ventanilla) corre en **AIX** — el diagrama no
   detalla si ese núcleo AIX ejecuta COBOL directamente o es otra capa; solo se confirma que
   es la capa que trae MQ Client + Oracle Client + Java 11. **Sigue sin confirmarse en el PDF**
   si ese AIX es el mismo backend COBOL documentado en `Banktrade_Database_Diccionario_Tablas.md`
   o una capa Java adicional sobre AIX — ambas lecturas son compatibles con el diagrama.
3. **Diagrama oficial**: ya se incorporó (`Infraestructura Banktrade V17.pdf`), por lo que la
   pregunta 4 del perfil queda resuelta — este documento es la transcripción de esa fuente.
4. **Recon**: el diagrama no indica una tecnología distinta para Recon; aparece como parte de
   las funciones del servicio .NET/IIS "collector" (ver rol 2 arriba) en los 3 ambientes, y
   también como una de las funciones del servidor SQL Server (ítem "RECON" en
   Tradestats Management). Es decir, "Recon" **no es un servidor separado**, sino una
   funcionalidad presente en dos de los servidores — esto contradice ligeramente lo que se
   había documentado antes ("Recon corre procesos batch propios"); se recomienda tratar esa
   afirmación anterior como ⚠️ por confirmar/corregir.

## 5. Preguntas que siguen abiertas

- ¿Qué significa la sigla "CT"? (el PDF no lo define)
- ¿El servidor AIX del núcleo ("Banktrade v17 / BIS ClientTrade...") ejecuta directamente los
  programas COBOL documentados en `Banktrade_Database_Diccionario_Tablas.md`, o es una capa
  Java/MQ que a su vez llama al COBOL en otro sistema?
- ¿Qué es exactamente el nodo "LTBOG109V" (Oracle Linux, Oracle DB 12c) visto solo en
  Pruebas? ¿Y la caja "SAP BD"/integración con correo?
- Confirmar nombre exacto de la instancia Oracle RAC de Producción (VLAN 329).
