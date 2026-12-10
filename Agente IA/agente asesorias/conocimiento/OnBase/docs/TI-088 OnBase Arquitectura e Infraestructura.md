> Convertido automaticamente. Revisar tablas y diagramas antes de usar.
> Origen: TI-088 OnBase Arquitectura e Infraestructura.pdf
> Fecha del original: 2026-12-01
> Fecha de conversion: 2026-12-10

ARQUITECTURA E INFRAESTRUCTURA DE LA APLICACION
TI-088-ONBASE
BANCO DE OCCIDENTE
VICEPRESIDENCIA DE OPERACIONES E INFORMATICA
DIVISIÓN DE TECNOLOGÍA
Cali, Septiembre 2013

USO INTERNO
| TI-088 OnBase Arquitectura e Infraestructura  |     | Página Nro. 2  |
| --------------------------------------------- | --- | -------------- |
  Fecha Actualización

TABLA DE CONTENIDO

| INTRODUCCION  |     | 3   |
| ------------- | --- | --- |
1.  OBJETIVOS, RESTRICCIONES  DE LA ARQUITECTURA DE LA APLICACION
  4
1.1  Objetivos ............................................................................................................ 4
1.2  Restricciones ...................................................................................................... 5
| 2.  PARAMETROS DE CONFIGURACION  |     | 6   |
| -------------------------------- | --- | --- |
| 3.  CONFIGURACION DE AMBIENTES   |     | 15  |
3.1  Cliente: ............................................................................................................. 15
3.2  Desarrollo ......................................................................................................... 15
3.3  Pruebas ............................................................................................................ 17
3.4  Producción ....................................................................................................... 19
3.5  Contingencia ........................................................¡Error! Marcador no definido.
| 4.  DIAGRAMA CONFIGURACION DE AMBIENTE  |     | 22         |
| --------------------------------------- | --- | ---------- |
| Ambiente                                | de  | producción |
  ¡Error! Marcador no definido.
| 5.  DIAGRAMA DE COMPONENTES DE APLICACIÓN   |     | 22  |
| ------------------------------------------- | --- | --- |
| 6.  DIAGRAMA DE COMPONENTES DE INTEGRACION  |     | 23  |
| 7.  DIAGRAMA DE DESPLIEGUE                  |     | 24  |
| 8.  INFORMACION GENERAL                     |     | 25  |
8.1  Acceso al sistema ............................................................................................ 25
8.2  Roles y permisos del sistema ........................................................................... 25
8.3  Dimensionamiento de Base de Datos relacionales ........................................... 25
8.4  Principales Procesos ........................................................................................ 26
8.5  Instalación del sistema ..................................................................................... 26
8.6  Políticas de backup, recuperación y depuración ............................................... 26
8.7  Nivel de disponibilidad de la aplicación ............................................................ 26
| 9.  PRUEBAS NO FUNCIONALES  |     | 28  |
| --------------------------- | --- | --- |
9.1  Usuarios Activos ............................................................................................... 28
9.2  Registros procesados ...........................................¡Error! Marcador no definido.
9.3  Solicitudes ............................................................¡Error! Marcador no definido.
9.4  Escalabilidad ........................................................¡Error! Marcador no definido.
9.5  Tiempos de respuesta ..........................................¡Error! Marcador no definido.
9.6  Throughput (Transacciones por unidad de tiempo) ............. ¡Error! Marcador no
definido.
9.7  Tiempos de paginación (Aplica solo para protocolo HTML, HTTP) ............ ¡Error!
Marcador no definido.
9.8  Resultados obtenidos en las pruebas no funcionales .......... ¡Error! Marcador no
definido.
|     | Banco de Occidente  |     |
| --- | ------------------- | --- |

USO INTERNO
TI-088 OnBase Arquitectura e Infraestructura Pág. 3
Fecha Actualización
INTRODUCCION
Este documento contiene el Diseño y Arquitectura de la Aplicación descrita en la
siguiente información:
• Objetivo y Restricciones de la Arquitectura de la Aplicación
• Parámetros de Configuración
• Configuración de Ambientes
• Diagrama de la Configuración del Ambiente
• Diagrama de Componentes
• Diagrama de Despliegue
Banco de Occidente

USO INTERNO
TI-088 OnBase Arquitectura e Infraestructura Pág. 4
Fecha Actualización
1. OBJETIVOS, RESTRICCIONES DE LA ARQUITECTURA DE
LA APLICACION
La aplicación soporta el ciclo de vida de la documentación de los siguientes procesos
de negocio:
• Crédito banca jurídica.
• Crédito banca personal (Libranza, Préstamo Personal, Tarjeta de crédito).
• Crédito banca vehículos.
• Movimiento Aval.
• Extractos *
1.1 Objetivos
Objetivo 1: Balanceo de carga de las peticiones de los usuarios a nivel
nacional sobre la aplicación.
Objetivo 1.1: Distribuir la carga de las peticiones sobre 4 servidores web
totalmente homogéneos a través de balanceo de hardware en el
esquema del balanceador F5 del banco de Occidente.
Objetivo 2: Integración de la infraestructura de la aplicación al DNS, de
acuerdo al lineamiento de arquitectura.
Objetivo 2.1: Asignar un nombre en el DNS a la dirección IP Virtual del
Balanceador F5 que corresponda al pool de servidores web a ser
balanceados.
Objetivo 2.2: Obligar el paso de todas las peticiones realizadas a la aplicación
por el esquema de balanceo F5.
Objetivo 3: Contar con 4 servidores web totalmente homogéneos.
Objetivo 4: Ubicar el servidor de Base de Datos en la VLAN de servidores de
bases de datos.
Objetivo 5: Ubicar el servidor de Repositorio en la VLAN de servidores de
aplicación.
Objetivo 6: Obligar a todas las peticiones realizadas a la aplicación a pasar
por el firewall.
Objetivo 7: Redefinir esquema de contingencia en producción, replicando el
servidor de Base de Datos, el Repositorio y un servidor web.
Objetivo 8: Definir nueva arquitectura del ambiente de desarrollo de la
aplicación.
Objetivo 9: Definir nueva arquitectura del ambiente de pruebas de la
aplicación.
Banco de Occidente

USO INTERNO
TI-088 OnBase Arquitectura e Infraestructura Pág. 5
Fecha Actualización
1.2 Restricciones
Restricción 1: Bajo el esquema planteado los cuatro servidores web deben ser
exactamente iguales y de esta forma garantizar un servicio
adecuado por medio del balanceador F5.
Restricción 2: Solo se está replicando un servidor web en contingencia.
Banco de Occidente

USO INTERNO
TI-088 OnBase Arquitectura e Infraestructura Pág. 6
Fecha Actualización
2. PARAMETROS DE CONFIGURACION
AMBIENTE PRODUCCIÓN DESCRIPCIÓN
Servidor Base de Datos VWPSTABOG15-94
Dirección IP 10.121.107.54
Gateway 10.121.107.10
Mask 255.255.255.0
VLAN 329
Nombre Base de Datos SPCONS09
Esquema Base de Datos ONBASE
Puerto comunicación Base de
Datos 55510
Servidor de Repositorio I XSTABOG15-173
Dirección IP 10.120.26.190
Gateway 10.120.26.10
Mask 255.255.255.0
VLAN 15
Puerto de comunicación NetBios SSN
Servidor de Repositorio II VWPSTABOG15-75
Dirección IP 10.121.107.57
Gateway 10.121.107.10
Mask 255.255.255.0
VLAN 15
Puerto de comunicación NetBios SSN
Servidor de Repositorio III VWPSTABOG15-231
Dirección IP 10.121.107.167
Gateway 10.121.107.10
Mask 255.255.255.0
VLAN 329 00:50:56ac:3ª:9f
Puerto de comunicación VM de vmware
Servidor de WorkFlow VWPSTABOG15-93
Dirección IP 10.121.107.53
Gateway 10.121.107.10
Mask 255.255.255.0
VLAN 329
80, 137, 138, 443139, 6129, 3389,445, 3372,
Puerto de comunicación
3067,4350, 7800, 7801, 339, 338, 1629
Servidor de Aplicación I VWPSTABOG15-89
Dirección IP 10.120.20.53
Gateway 10.120.20.10
Banco de Occidente

USO INTERNO
TI-088 OnBase Arquitectura e Infraestructura Pág. 7
Fecha Actualización
Mask 255.255.255.0
VLAN 61
80, 137, 138, 139, 6129, 3389, 445, NetBios SSN,
Puerto de comunicación FTP, SSH, 3372, 3067, 4350, HTTPS, LDAP, 7800,
7801, 339, 338, 1629.
Servidor de Aplicación II VWPSTABOG15-90
Dirección IP 10.120.20.54
Gateway 10.120.20.10
Mask 255.255.255.0
VLAN 61
80, 137, 138, 139, 6129, 3389, 445, NetBios SSN,
Puerto de comunicación FTP, SSH, 3372, 3067, 4350, HTTPS, LDAP, 7800,
7801, 339, 338, 1629.
Servidor de Aplicación III VWPSTABOG15-91
Dirección IP 10.120.20.55
Gateway 10.120.20.10
Mask 255.255.255.0
VLAN 61
80, 137, 138, 139, 6129, 3389, 445, NetBios SSN,
Puerto de comunicación FTP, SSH, 3372, 3067, 4350, HTTPS, LDAP, 7800,
7801, 339, 338, 1629.
Servidor de Aplicación IV VWPSTABOG15-92
Dirección IP 10.120.20.56
Gateway 10.120.20.10
Mask 255.255.255.0
VLAN 61
80, 137, 138, 139, 6129, 3389, 445, NetBios SSN,
Puerto de comunicación FTP, SSH, 3372, 3067, 4350, HTTPS, LDAP, 7800,
7801, 339, 338, 1629.
AMBIENTE DESARROLLO DESCRIPCIÓN
Servidor Base de
Datos/Repositorio/Workflow VWDSTABOG15-04
Dirección IP 10.120.31.37
Gateway
Mask
VLAN
Nombre Base de Datos SDCONS04
Esquema Base de Datos ONBASE
Puerto comunicación Base de
Datos 62580
Servidor de Aplicación I VWDSTABOG15-03
Dirección IP 10.120.19.236
Banco de Occidente

USO INTERNO
TI-088 OnBase Arquitectura e Infraestructura Pág. 8
Fecha Actualización
Gateway
Mask
VLAN
80, 138, 6129, 137, 3389, 445, NetBios SSN, FTP,
Puerto de comunicación SSH, 3372, 3067, 4350, HTTPS, LDAP, 7800, 7801,
339, 338, 1629.
AMBIENTE PRUEBAS DESCRIPCIÓN
Servidor Base de Datos/
Repositorio VWTSTABOG15-426
Dirección IP 10.120.30.223
Gateway
Mask
VLAN
Nombre Base de Datos STCONS05
Esquema Base de Datos ONBASE
Puerto comunicación Base de
Datos 55510
Servidor de Workflow VWTSTABOG15-422
Dirección IP 10.120.30.224
Gateway
Mask
VLAN
80, 137, 138, 139, 6129, 3389, 445, NetBios SSN,
FTP, SSH, 3372, 3067, 4350, HTTPS, LDAP, 7800,
Puerto de comunicación 7801, 339, 338, 1629.
Servidor de Aplicación I VWTSTABOG15-424
Dirección IP 10.120.23.105
Gateway
Mask
VLAN
80, 137, 138, 139, 6129, 3389, 445, NetBios SSN,
Puerto de comunicación FTP, SSH, 3372, 3067, 4350, HTTPS, LDAP, 7800,
7801, 339, 338, 1629.
Servidor de Aplicación II VWTSTABOG15-425
Dirección IP 10.120.23.106
Gateway
Mask
VLAN
80, 137, 138, 139, 6129, 3389, 445, NetBios SSN,
Puerto de comunicación FTP, SSH, 3372, 3067, 4350, HTTPS, LDAP, 7800,
7801, 339, 338, 1629.
AMBIENTE CONTINGENCIA DESCRIPCIÓN
Banco de Occidente

USO INTERNO
TI-088 OnBase Arquitectura e Infraestructura Pág. 9
Fecha Actualización
Servidor Base de Datos VWPSTABOG15-94
Dirección IP 10.121.107.54
Gateway 10.121.107.10
Mask 255.255.255.0
VLAN 329
Nombre Base de Datos SPCONS09
Esquema Base de Datos ONBASE
Puerto comunicación Base de
Datos 55510
Servidor de Repositorio XSTABOG15-173
Dirección IP 10.120.26.190
Gateway 10.120.26.10
Mask 255.255.255.0
VLAN 15
Puerto de comunicación NetBios SSN
Servidor de WorkFlow VWPSTABOG15-93
Dirección IP 10.121.107.53
Gateway 10.121.107.10
Mask 255.255.255.0
VLAN 329
80, 137, 138, 443139, 6129, 3389,445, 3372,
Puerto de comunicación 3067,4350, 7800, 7801, 339, 338, 1629
Servidor de Aplicación I VWPSTABOG15-89
Dirección IP 10.120.20.53
Gateway 10.120.20.10
Mask 255.255.255.0
VLAN 61
80, 137, 138, 139, 6129, 3389, 445, NetBios SSN,
FTP, SSH, 3372, 3067, 4350, HTTPS, LDAP, 7800,
Puerto de comunicación 7801, 339, 338, 1629.
Servidor de Aplicación II VWPSTABOG15-90
Dirección IP 10.120.20.54
Gateway 10.120.20.10
Mask 255.255.255.0
VLAN 61
80, 137, 138, 139, 6129, 3389, 445, NetBios SSN,
FTP, SSH, 3372, 3067, 4350, HTTPS, LDAP, 7800,
Puerto de comunicación 7801, 339, 338, 1629.
Servidor de Aplicación III VWPSTABOG15-91
Dirección IP 10.120.20.55
Banco de Occidente

USO INTERNO
TI-088 OnBase Arquitectura e Infraestructura Pág. 10
Fecha Actualización
Gateway 10.120.20.10
Mask 255.255.255.0
VLAN 61
80, 137, 138, 139, 6129, 3389, 445, NetBios SSN,
FTP, SSH, 3372, 3067, 4350, HTTPS, LDAP, 7800,
Puerto de comunicación 7801, 339, 338, 1629.
Servidor de Aplicación IV VWPSTABOG15-92
Dirección IP 10.120.20.56
Gateway 10.120.20.10
Mask 255.255.255.0
VLAN 61
80, 137, 138, 139, 6129, 3389, 445, NetBios SSN,
FTP, SSH, 3372, 3067, 4350, HTTPS, LDAP, 7800,
Puerto de comunicación 7801, 339, 338, 1629.
Las siguientes imágenes muestran el licenciamiento actual: ()
Banco de Occidente

USO INTERNO
TI-088 OnBase Arquitectura e Infraestructura Pág. 11
Fecha Actualización
Banco de Occidente

USO INTERNO
TI-088 OnBase Arquitectura e Infraestructura Pág. 12
Fecha Actualización
Banco de Occidente

USO INTERNO
TI-088 OnBase Arquitectura e Infraestructura Pág. 13
Fecha Actualización
Banco de Occidente

USO INTERNO
TI-088 OnBase Arquitectura e Infraestructura Pág. 14
Fecha Actualización
Banco de Occidente

USO INTERNO
TI-088 OnBase Arquitectura e Infraestructura Pág. 15
Fecha Actualización
3. CONFIGURACION DE AMBIENTES
3.1 Cliente:
Se describe las características del equipo del cliente que debe tener como mínimo
para el funcionamiento de la aplicación.
HARDWARE 1: DESCRIPCIÓN
a) Procesador Pentium 4 - 2.4 GHz (o
PC
superior).
b) Memoria 2GB (o superior recomendado).
c) Espacio libre mínimo requerido en disco
duro 500 MB.
d) Tarjeta de Red, CD ROM, accesorios
normales (Teclado, Ratón, Monitor).
Descripción
SOFTWARE
Windows XP, 2000, 2003, 7
Sistema Operativo
Microsoft Office 2003 o superior.
Office
Microsoft Internet Explorer 6.0, 7.0, y 8.0
Internet Explorer
Visual C++ 2010 Redistributable package (x64)
Componentes
.NET FW 4.0 (Full Profile/xtended)
Hyland ActiveX controls
3.2 Desarrollo
HARDWARE 1: DESCRIPCIÓN
Servidor de aplicación a) 2 cores, Intel(R) Xeon(R) CPU X5650 @
VWDSTABOG15-03 2.67GHz 2.66GHz
b) C: 60 GB
E: 21 GB
c) 4 GB Memoria RAM.
d) Esquema de virtualización Banco de Occidente.
SOFTWARE DESCRIPCIÓN
Banco de Occidente

USO INTERNO
TI-088 OnBase Arquitectura e Infraestructura Pág. 16
Fecha Actualización
HARDWARE 1: DESCRIPCIÓN
Windows Server 2012 R2 SP1 (x64)
Sistema Operativo
Internet Explorer 8.0
Internet Explorer
MSXML 3 SP7
Componentes
MSXML 4 SP2
.NET FW 2.0 SP2
.NET FW 3.0 SP2
.NET FW 3.5 SP1
.NET FW 4.0 (Full Profile/xtended)
Visual C++ 2008 Redistributable package (x64)
Visual C++ 2008 Redistributable package (x32)
Visual C++ 2010 Redistributable package (x64)
Acceso remoto TS
IIS 7.0
Symantec EndPoint Protection
Antivirus
HARDWARE 2: DESCRIPCIÓN
a) 2 cores, Intel(R) Xeon(R) CPU E5-2697 v2 @
Servidor de Base de Datos y
2.7GHz 2.66GHz.
repositorio:
b) C: 70 GB
VWDSTABOG15-04
E: 80 GB
c) 8 GB Memoria RAM.
SOFTWARE DESCRIPCIÓN
Sistema Operativo Windows Server 2012 R2 SP1 (x64)
Motor Base de Datos Microsoft SQL Server 2012 R2 (RTM, SP1)
Internet Explorer 8.0
Internet Explorer
Symantec EndPoint Protection
Antivirus
.NET FW 4.0 (Full Profile/xtended)
Componentes
Visual C++ 2008 Redistributable package (x64)
Banco de Occidente

USO INTERNO
TI-088 OnBase Arquitectura e Infraestructura Pág. 17
Fecha Actualización
3.3 Pruebas
HARDWARE 1: DESCRIPCIÓN
a) 2 cores, Intel(R) Xeon(R) CPU E5-2697 v2 @
Servidor de aplicación
2.7GHz 2.66GHz.
XSTABOG15-413
b) C: 100 GB
XSTABOG15-481
E: 60 GB
c) 4 GB Memoria RAM.
d) Esquema de virtualización Banco de Occidente.
SOFTWARE DESCRIPCIÓN
Windows Server 2008 R2 SP1 (x64)
Sistema Operativo
Internet Explorer 8.0
Internet Explorer
MSXML 3 SP7
Componentes
MSXML 4 SP2
.NET FW 2.0 SP2
.NET FW 3.0 SP2
.NET FW 3.5 SP1
.NET FW 4.0 (Full Profile/xtended)
Visual C++ 2008 Redistributable package (x64)
Visual C++ 2008 Redistributable package (x32)
Visual C++ 2010 Redistributable package (x64)
Acceso remoto TS
IIS 7.0
Symantec EndPoint Protection
Antivirus
HARDWARE 2: DESCRIPCIÓN
a) 2 cores, Intel(R) Xeon(R) CPU X5650 @
Servidor de Base de Datos y
2.67GHz 2.66GHz.
repositorio:
b) C: 100 GB
XSTABOG15-414
E: 70 GB
c) 4 GB Memoria RAM.
SOFTWARE DESCRIPCIÓN
Banco de Occidente

USO INTERNO
TI-088 OnBase Arquitectura e Infraestructura Pág. 18
Fecha Actualización
HARDWARE 2: DESCRIPCIÓN
Sistema Operativo Windows Server 2008 R2 SP1 (x64)
Motor Base de Datos Microsoft SQL Server 2008 R2 (RTM, SP1)
Internet Explorer 8.0
Internet Explorer
Symantec EndPoint Protection
Antivirus
MSXML 4 SP2
Componentes
.NET FW 4.0 (Full Profile/xtended)
Visual C++ 2008 Redistributable package (x64)
Banco de Occidente

USO INTERNO
TI-088 OnBase Arquitectura e Infraestructura  Pág. 19
  Fecha Actualización

3.4  Producción

Servidor de Base de Datos

| Nombre  | VWPSTABOG15-94  |     |
| ------- | --------------- | --- |

IP: 10.121.107.54

Mask: 255.255.255.0

| Red  | Gateway: 10.121.107.10  |     |
| ---- | ----------------------- | --- |

DNS 1: 10.120.2.12

DNS 2: 10.120.2.11

VMware Virtual Plataform-
| Modelo  | Producción  |     |
| ------- | ----------- | --- |

| Procesador  | Intel Xeon E5- 2698 v3 2.30 GHZ  |     |
| ----------- | -------------------------------- | --- |

| CPU      | 4      |     |
| -------- | ------ | --- |
| Memoria  | 12 GB  |     |

Sistema
| Operativo  | Windows Server 2012 R2  Standard  |     |
| ---------- | --------------------------------- | --- |

Bogotá D.C.
Carrera 13 # 27 – 43 Centro
| Ubicación  | Internacional  |     |
| ---------- | -------------- | --- |
Centro de Computo Piso 15
|     | Máquina Virtual  |     |
| --- | ---------------- | --- |

Servidor de Workflow

| Nombre  | VWPSTABOG15-93  |     |
| ------- | --------------- | --- |

IP: 10.121.107.53

|      | Mask: 255.255.255.0     |     |
| ---- | ----------------------- | --- |
| Red  | Gateway: 10.121.107.10  |     |
|      | DNS 1: 10.120.2.12      |     |
|      | DNS 2: 10.120.2.11      |     |
VMware Virtual Plataform-
| Modelo      | Producción                       |     |
| ----------- | -------------------------------- | --- |
| Procesador  | Intel Xeon E5- 2698 v3 2.30 GHZ  |     |
| CPU         | 4                                |     |
| Memoria     | 12 GB                            |     |
Sistema
| Operativo  | Windows Server 2012 R2  Standard  |     |
| ---------- | --------------------------------- | --- |

  Banco de Occidente

USO INTERNO
TI-088 OnBase Arquitectura e Infraestructura  Pág. 20
  Fecha Actualización

Bogotá D.C.
Carrera 13 # 27 – 43 Centro
| Ubicación  | Internacional  |     |
| ---------- | -------------- | --- |
Centro de Computo Piso 15
Máquina Virtual

Servidor de Repositorio

| Nombre  | XSTABOG15-173          |     |
| ------- | ---------------------- | --- |
|         | IP: 10.120.26.190      |     |
|         | Mask: 255.255.255.0    |     |
| Red     | Gateway: 10.120.26.10  |     |

DNS 1: 10.120.2.12

DNS 2: 10.120.2.11

VMware Virtual Plataform-
| Modelo      | Producción                       |     |
| ----------- | -------------------------------- | --- |
| Procesador  | Intel Xeon E5- 2698 v3 2.30 GHZ  |     |
| CPU         | 4                                |     |
| Memoria     | 12 GB                            |     |

Sistema
| Operativo  | Windows Server 2012 R2  Standard  |     |
| ---------- | --------------------------------- | --- |
Bogotá D.C.
Carrera 13 # 27 – 43 Centro
| Ubicación  | Internacional  |     |
| ---------- | -------------- | --- |
Centro de Computo Piso 15
|     | Máquina Virtual  |     |
| --- | ---------------- | --- |

Servidor de Repositorio III

| Nombre  | VWPSTABOG15-231  |     |
| ------- | ---------------- | --- |

IP: 10.121.107.167

|      | Mask: 255.255.255.0     |     |
| ---- | ----------------------- | --- |
| Red  | Gateway: 10.121.107.10  |     |
|      | DNS 1: 10.120.2.12      |     |
|      | DNS 2: 10.120.2.11      |     |
VMware Virtual Plataform-
| Modelo  | Producción  |     |
| ------- | ----------- | --- |

| Procesador  | Inter ® Xeon ® Gold 6252 CPU   |     |
| ----------- | ------------------------------ | --- |
| CPU         | 4                              |     |
| Memoria     | 32GB                           |     |
Sistema
| Operativo  | Windows Server 2’19 Standard  |     |
| ---------- | ----------------------------- | --- |

  Banco de Occidente

USO INTERNO
TI-088 OnBase Arquitectura e Infraestructura  Pág. 21
  Fecha Actualización

Bogotá D.C.
Carrera 13 # 27 – 43 Centro
| Ubicación  | Internacional  |     |
| ---------- | -------------- | --- |
Centro de Computo Piso 15
Máquina Virtual

Servidores de Aplicación

|     | VWPSTABOG15-89  |     |
| --- | --------------- | --- |
VWPSTABOG15-90

Nombre
|     | VWPSTABOG15-91  |     |
| --- | --------------- | --- |
|     | VWPSTABOG15-92  |     |
VMware Virtual Plataform-
| Modelo      | Producción                       |     |
| ----------- | -------------------------------- | --- |
| Procesador  | Intel Xeon E5- 2698 v3 2.30 GHZ  |     |
| CPU         | 4                                |     |
| Memoria     | 12 GB                            |     |
Sistema
| Operativo  | Windows Server 2012 R2  Standard  |     |
| ---------- | --------------------------------- | --- |

Bogotá D.C.
Carrera 13 # 27 – 43 Centro
| Ubicación  | Internacional  |     |
| ---------- | -------------- | --- |
Centro de Computo Piso 15
Máquina Virtual

3.5  Contingencia

Replica de producción,  lo único que cambia es el bus , pero lo demás queda con la
misma información que el ambiente de producción.
  Banco de Occidente

USO INTERNO
TI-088 OnBase Arquitectura e Infraestructura Pág. 22
Fecha Actualización
4. DIAGRAMA CONFIGURACION DE AMBIENTE
Se adjunta PDF con la diagramación de los 3 ambientes:
Adobe Acrobat
Document
5. DIAGRAMA DE COMPONENTES DE APLICACIÓN
Banco de Occidente

USO INTERNO
TI-088 OnBase Arquitectura e Infraestructura Pág. 23
Fecha Actualización
6. DIAGRAMA DE COMPONENTES DE INTEGRACION
La aplicación OnBase se integra con la Malla WA con el fin de automatizar la ejecución del proceso DIP. Este
proceso está relacionado con las transacciones inter AVAL que son digitalizadas.
Para mayor información sobre el proceso y detalles técnicos por favor consultar el siguiente enlace:
http://wiki/svn/TI-%20Unidades/2015%20-%20UN%20Servicio%20al%20Cliente/Requerimientos/TI%20-
%20FT%20-%20SCCQ42647%20-%20Comunicaci%c3%b3n%20Banco%20-%20Tecnoimagenes/
A continuación se ilustra esta integración.
:
Banco de Occidente

USO INTERNO
TI-088 OnBase Arquitectura e Infraestructura Pág. 24
Fecha Actualización
7. DIAGRAMA DE DESPLIEGUE
En esta sección se consulta y/o se describe las relaciones físicas entre los componentes hardware
y software en el sistema final, es decir, la configuración de los elementos de procesamiento en
tiempo de ejecución y los componentes software (procesos y objetos que se ejecutan en ellos).
Estarán formados por instancias de los componentes software que representan manifestaciones del
código en tiempo de ejecución (los componentes que sólo sean utilizados en tiempo de compilación
deben mostrarse en el diagrama de componentes).
Banco de Occidente

USO INTERNO
TI-088 OnBase Arquitectura e Infraestructura Pág. 25
Fecha Actualización
8. INFORMACION GENERAL
En esta sección se detalla otros aspectos relevantes de la aplicación.
8.1 Acceso al sistema
Los usuarios principales del sistema son:
• Manager
• Administrador
Actualmente el acceso a la aplicación se administra por un módulo del aplicativo.
8.2 Roles y permisos del sistema
• Actualmente se tiene en la aplicación configurado un usuario para la conexión a la aplicación
en los siguientes servicios web, se detalla los usuarios que utilizan:
Ambiente Servidor Usuario
Producción vwpstabog15-89 webservices
Producción vwpstabog15-90 webservices1
Producción vwpstabog15-91 webservices2
Producción vwpstabog15-92 webservices3
Pruebas Xstabog15-424 webservices
Pruebas Xstabog15-425 webservices6
Desarrollo vwdstabog15-03 webservices
Nota: Tener en cuenta que el archivo de configuración de cada servicio web recibe tanto el
usuario como la contraseña encriptada, los usuarios y las claves en claro y encriptadas son
administradas por el Administrador del ambiente de producción.
• Definición de roles: Los roles que se han generado en el sistema a la fecha son:
• Definición de permisos: Los permisos se definen en la Matriz específica de cada proceso.
Se adjunta la Matriz de roles y permisos de las diferentes Bancas.
http://wiki/svn/TI-%20General/Documentaci%c3%b3n%20Aplicaciones/TI-088-
OnBase/Instructivos/TI-
Manual%20de%20Configuraci%c3%b3n%20de%20Matriz%20de%20Privil%c3%a9gios.doc
8.3 Dimensionamiento de Base de Datos relacionales
N/A.
Banco de Occidente

USO INTERNO
TI-088 OnBase Arquitectura e Infraestructura Pág. 26
Fecha Actualización
8.4 Principales Procesos
http://wiki/svn/TI-%20General/Documentaci%c3%b3n%20Aplicaciones/TI-088-
OnBase/Instructivos/TI-BV3211-
%20Manual%20de%20Configuracion%20de%20Procesos%20OnBase%20DIP%20Movimien
to%20Aval.doc
8.5 Instalación del sistema
Se cuenta con un documento con el paso a paso para la instalación del sistema, ubicado en
el repositorio de la aplicación:
http://wiki/svn/TI-%20General/Documentaci%c3%b3n%20Aplicaciones/TI-088-
OnBase/Instructivos/TI-BV3211-SOPORTE ONBASE - Manual Configuracion Servidores
Web.doc
8.6 Políticas de backup, recuperación y depuración
8.6.1 Proceso de Backup y recuperación
AMBIENTE DE PRODUCCION
Para la Base de datos se tiene definido el siguiente esquema:
http://wiki/svn/TI-%20General/Documentaci%C3%B3n%20Aplicaciones/TI-088-
OnBase/Arquitectura%20e%20Infraestructura/TI-BASE%20DE%20DATOS%20-
%20Politicas%20de%20respaldo%20XSTABOG15-264%20ONBASE%2020150304.pdf
La aplicación se replica en el ambiente de Contingencia.
AMBIENTE DE DESARROLLO
Actualmente no se encuentra incluido en las políticas de Backup.
AMBIENTE DE PRUEBAS
Actualmente no se encuentra incluido en las políticas de Backup.
8.6.2 Proceso de depuración
Actualmente no se encuentra definido algún proceso de depuración.
8.7 Nivel de disponibilidad de la aplicación
En esta sección se indica:
o Tipo de disponibilidad esperada para la aplicación:
Banco de Occidente

USO INTERNO
TI-088 OnBase Arquitectura e Infraestructura Pág. 27
Fecha Actualización
o Principalmente la aplicación es utilizada de lunes a domingo (7x24), entre 7 de
la mañana y 10 de la noche.
o Su mayor pico se da a fin de mes debido a los procesos de cierres y los fines
de semana donde se realizan ferias de Crédito.
o Impacto de la caída de servicio de la aplicación.
o Cuando se presentan caídas del servicio los procesos de Crédito ingresan a
Contingencia lo que puede representar atrasos hasta de 5 días para la gestión
de créditos.
o De igual forma se genera sobre carga operativa, porque deben gestionar las
solicitudes de forma manual.
o Para el proceso de Movimiento Aval podría el banco incurrir en multas por la
no disponibilidad de las imágenes
Banco de Occidente

| USO INTERNO                                   |     |     |                      |          |     |
| --------------------------------------------- | --- | --- | -------------------- | -------- | --- |
| TI-088 OnBase Arquitectura e Infraestructura  |     |     |                      | Pág. 28  |     |
|                                               |     |     | Fecha Actualización  |          |     |

9. PRUEBAS NO FUNCIONALES

A continuación se presentan cada una de las métricas existentes de las pruebas no funcionales y sus
respectivas funcionalidades del aplicativo que han sido certificadas bajo dichas métricas

9.1  Usuarios Activos
Número  de  usuarios  que  se  espera  que  la  aplicación  o  funcionalidad  soporte  como mínimo
ingresando al mismo tiempo, y los cuales abren sesiones al realizar cualquier transacción en
horas pico, en ambiente de producción.

Relación con
Valor Actual en
|     | Resultado  |     |     | producción  |     |
| --- | ---------- | --- | --- | ----------- | --- |
producción
|     | esperado de  | Resultado  |           | (A p li c a   s i e l  a m b ie n t e   |                |
| --- | ------------ | ---------- | --------- | --------------------------------------- | -------------- |
|     |              |            | Nivel de  |                                         | (Aplica si el  |
Funcionalidad  acuerdo al  obtenido en  d e  p r u e b a s  e s  ig u a l  a l
|     |              |          | tolerancia  | aplicativo existe en                  |     |
| --- | ------------ | -------- | ----------- | ------------------------------------- | --- |
|     | criterio de  | pruebas  |             | ambiente de                           |     |
|     |              |          |             | producción, de lo  producción, de lo  |     |
contrario se indica
|     | aceptación  |     |     | contrario se indica que  |     |
| --- | ----------- | --- | --- | ------------------------ | --- |
que no aplica).
no aplica)
| Consultas Onbase                | 600  | N/A  | 0%  | N/A  | 1976  |
| ------------------------------- | ---- | ---- | --- | ---- | ----- |
| Transmisión de archivos Onbase  | 320  | N/A  | 0%  | N/A  | 320   |

|     |     |     |     | Banco de Occidente  |     |
| --- | --- | --- | --- | ------------------- | --- |
