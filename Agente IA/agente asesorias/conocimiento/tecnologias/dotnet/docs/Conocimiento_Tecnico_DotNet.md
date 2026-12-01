> **Estado: v1 (borrador inicial)**. Este documento combina conocimiento técnico general sobre
> .NET con el inventario real de uso en Banco de Occidente (extraído del Excel "info ia
> servicios" y de la documentación de infraestructura de BankTrade). Debe revisarse y
> completarse con el analista o desarrollador dueño de cada aplicación; las tecnologías y
> versiones listadas pueden corregirse o ampliarse.

# Conocimiento Técnico: .NET

## 1. Qué es

.NET es la plataforma de desarrollo de Microsoft para construir aplicaciones web, servicios
backend, APIs y aplicaciones de escritorio. En el banco conviven **varias generaciones** de
.NET, lo cual es importante tener en cuenta porque implican distinto nivel de soporte,
riesgo técnico y capacidad de modernización:

- **.NET Framework clásico** (versiones 4.x, ej. 4.8) — ejecuta sobre IIS en Windows Server,
  on-premise. Es la variante más común en las aplicaciones legacy del banco.
- **.NET 1.1** — versión muy antigua (2003), con **alto riesgo técnico** (fin de soporte de
  Microsoft hace mucho tiempo, pocas librerías compatibles, difícil de asegurar).
- **.NET / .NET Core / .NET moderno (5+)** — versión multiplataforma, usada en desarrollos más
  recientes, con mejor rendimiento y soporte de contenedores/cloud.

## 2. Dónde se usa en Banco de Occidente

| Aplicación | Variante de .NET | Rol / infraestructura |
| --- | --- | --- |
| FISA (Seriva) | .NET | Core de tesorería (ver sección 3) |
| Extracto | .NET (junto con Python, React, AWS) | Backend del servicio de extractos |
| OnBase | .NET Framework, ASP.NET | Gestión documental, corre sobre IIS 10 / Windows Server / SQL Server |
| CRCC | .NET 1.1 | Procesamiento de crédito — **tecnología legacy, candidata a modernización** |
| BankTrade | .NET 4.8 (IIS 10) | Servicio "CT Absorber/Collector" / TS Online / BIP .NET / Central Collector / RECON / BTS.W/S / IPSATP — **es un componente .NET independiente del front Java (WebLogic) y del core AIX**, corre en su propio servidor Windows. Ver [Infraestructura_Banktrade.md](../../../banktrade/Infraestructura_Banktrade.md) |

## 3. Dominios funcionales y entidades conocidas

Según el inventario de artefactos (`conocimiento/mapa_tecnologico/docs/Mapa_Conocimiento_Dominios_Entidades.csv`):

| Aplicación | Dominio | Entidad | Capacidad |
| --- | --- | --- | --- |
| FISA | Tesorería | OPERACION_FINANCIERA | Gestión de tesorería |
| OnBase | Gestión Documental | DOCUMENTO | Administración documental |
| OnBase | Gestión Documental | EXPEDIENTE | Administración de expedientes |
| CRCC | Crédito | CREDITO | Procesamiento de crédito |

## 4. Artefactos técnicos estándar

Al documentar o inventariar código/servicios .NET, se espera encontrar:

- **Servicio de Negocio** (clases de dominio / lógica de negocio)
- **API** (controladores REST o servicios SOAP expuestos)
- **Batch** (procesos programados / jobs)

## 5. Buenas prácticas y consideraciones clave

- Diferenciar siempre la **versión de .NET** al documentar un artefacto: no es lo mismo dar
  soporte/evolucionar un servicio en .NET moderno que uno en .NET Framework 4.8 o, peor aún,
  .NET 1.1 (CRCC), que debería priorizarse para modernización por fin de soporte.
- En aplicaciones on-premise (OnBase, BankTrade .NET 4.8), el stack típico es
  **IIS + ASP.NET + SQL Server/Oracle**, sin balanceador de carga confirmado en varios ambientes
  (ver infraestructura de BankTrade).
- Cuando una pregunta mezcle ".NET" con una aplicación concreta (ej. "¿Qué hace el componente
  .NET de BankTrade?"), se debe combinar este documento con el conocimiento de aplicación en
  `conocimiento/banktrade/`.

## 6. Estado y pendientes

- Falta documentación técnica detallada de FISA, Extracto y CRCC (ver
  [Catalogo_Documentos_Fuente_por_Aplicacion.md](../../../mapa_tecnologico/docs/Catalogo_Documentos_Fuente_por_Aplicacion.md)).
- Pendiente confirmar versión exacta de .NET usada en Extracto y FISA.
