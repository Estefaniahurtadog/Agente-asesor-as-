> Convertido automaticamente. Revisar tablas y diagramas antes de usar.
> Origen: TI - Plantilla de Interfaces - WebServiceEform.pdf
> Fecha del original: 2026-11-30
> Fecha de conversion: 2026-12-10

TI - Plantilla de Interfaces /
WebService
1. Nomenclatura 1000
2. Nombre de Consulta Matriz Documental
Interfaz
3. Descripción de la Interfaz
Realiza una consulta en la Base de datos de OnBase obteniendo la información documental
correspondiente para un Cliente, asociado a una Banca y para un tipo de Producto
específico.
Retorna una lista de documentos encontrados en la tabla de autollenado Matriz Documental,
con toda la información documental correspondiente
4. Análisis Funcional
4.1. Requerimientos Funcionales
Nomenclatura Detalle del Requerimiento
RF01 Se requiere poder realizar la consulta en la Base de Datos de OnBase, desde cualquier
aplicación que consuma el servicio
5. Diagramas de Secuencia
6. Descripción de la Forma de Integración
Desde la aplicación que consumirá el Servicio Web expuesto tendrá como objetivo obtener la lista con
la información Documental encontrada en la Base de Datos de OnBase
7. Personas Contacto (Solo Proveedor)
Nombre Contacto Teléfono Correo Electrónico
8. Características Técnicas de la Interfaz
8.1. Contrato WSDL
WebServiceEforms.wsdl
8.2. Esquema XSD
DetalleMetodos.xsd
8.3. Descripción de los Campos
Nombre campo Tipo Dato Entidad Descripción

TI - Plantilla de Interfaces /
WebService

idPeticion  String  SolicitarDocum Identificador único de la petición.
entoIdEntrada
–
PeticionEncabe
zado
codAplicacion  Numeric  SolicitarDocum Representa  un  valor  único  que
| entoIdEntrada  | identifica al canal o sistema.  |     |     |
| -------------- | ------------------------------- | --- | --- |
–
PeticionEncabe
zado
idTerminal  String  SolicitarDocum Información que representa el origen
| entoIdEntrada  | de  la  transacción                 | y  sistema  | del  |
| -------------- | ----------------------------------- | ----------- | ---- |
| –              | usuario que hace uso del servicio.  |             |      |
PeticionEncabe
zado
idSesion  String  SolicitarDocum Valor  que  representa  la  sesión  del
| entoIdEntrada  | usuario en el sistema cliente y que  |     |     |
| -------------- | ------------------------------------ | --- | --- |
| –              | hace uso del servicio                |     |     |
PeticionEncabe
zado
usuario  String  SolicitarDocum Código del funcionario del banco que
| entoIdEntrada  | está  ejecutando  | la  operación  | o   |
| -------------- | ----------------- | -------------- | --- |
| –              | transacción       |                |     |
PeticionEncabe
zado
fechaPeticion  DateTime  SolicitarDocum Fecha calendario  y hora en la que
| entoIdEntrada  | realiza la transacción.  |     |     |
| -------------- | ------------------------ | --- | --- |
–
|     | Formato:  | AAAA-MM-DD  |     |
| --- | --------- | ----------- | --- |
PeticionEncabe
24HH:mm:ss.
zado
idDocumento  String  SolicitarDocum Identificador  del  documento  que  se
| entoIdEntrada - | desea consultar en OnBase  |     |     |
| --------------- | -------------------------- | --- | --- |
ParametrosSoli
citudIdEntrada
– Documento

TI - Plantilla de Interfaces /
WebService

usuarioDB  String  SolicitarDocum Usuario requerido para la conexión a
| entoIdEntrada - | la base de datos OnBase.  |     |     |     |
| --------------- | ------------------------- | --- | --- | --- |
ParametrosSoli
citudIdEntrada -
Credenciales
passwordDB  String  SolicitarDocum Contraseña  requerida  para  la
| entoIdEntrada - | conexión a la base de datos OnBase.  |     |     |     |
| --------------- | ------------------------------------ | --- | --- | --- |
ParametrosSoli
citudIdEntrada -
Credenciales
usuarioAPP  String  SolicitarDocum Usuario requerido para la conexión al
| entoIdEntrada - | application server de OnBase.  |     |     |     |
| --------------- | ------------------------------ | --- | --- | --- |
ParametrosSoli
citudIdEntrada -
Credenciales
passwordAPP  String  SolicitarDocum Contraseña  requerida  para  la
| entoIdEntrada - | conexión                       | para  la  | conexión  | al  |
| --------------- | ------------------------------ | --------- | --------- | --- |
| ParametrosSoli  | application server de OnBase.  |           |           |     |
citudIdEntrada -
Credenciales
idPeticion  String  SolicitarDocum Identificador único de la petición.
| entoIdSalida  | -   |     |     |     |
| ------------- | --- | --- | --- | --- |
RespuestaEnca
bezado
codRespuesta  String  SolicitarDocum Código de respuesta de la aplicación.
| entoIdSalida  | -   |     |     |     |
| ------------- | --- | --- | --- | --- |
0: Exitoso
RespuestaEnca
bezado
1: Error de procesamiento
2: Credenciales invalidas (cuando el
|     | usuario  | y  password  | no  permiten  |     |
| --- | -------- | ------------ | ------------- | --- |
conexión a la BD)
68: Timeout de Respuesta
|     | 999:  Error  | de  infraestructura  |     | de  |
| --- | ------------ | -------------------- | --- | --- |
negocio (cuando no se envía bien la
estructura de la trama)

TI - Plantilla de Interfaces /
WebService
msjRespuesta String SolicitarDocum Descripción del código de respuesta.
entoIdSalida -
0: Exitoso
RespuestaEnca
bezado
1: Error de procesamiento
2: Credenciales invalidas (cuando el
usuario y password no permiten
conexión a la BD)
68: Timeout de Respuesta
999: Error de infraestructura de
negocio (cuando no se envía bien la
estructura de la trama)
msjSistema String SolicitarDocum Texto original del mensaje
entoIdSalida - generado por la aplicación que
RespuestaEnca proceso la petición. Ejemplo:
bezado java.net.SocketException:
Connection reset.
masMensajes Boolean SolicitarDocum Indicador que permite informar al
entoIdSalida - sistema que consume el servicio,
RespuestaEnca si el resultado de la operación
bezado contiene más datos de los
recibidos.
9. Características de Seguridad de la Interfaz
9.1. Certificado Digital
Tipo de Certificado
Ruta Almacenamiento
9.2. WS – Security
Campos Detalle del Campo
9.3. Modos de Comunicación
HTTP
10. Anexos
10.1. Ubicación en el Inventario de Interfaces
Nomenclatura Nombre de la Interfaz
1000 Consulta Matriz Documental
10.2. Documentación de Referencia
11. Información del Documento
Versión 2.0
Autor Jeison Olaya

| TI - Plantilla de Interfaces /   |     |     |     |     |     |     |     |
| -------------------------------- | --- | --- | --- | --- | --- | --- | --- |
WebService

| Ubicación del Autor  |     | Bogotá DC  |     |     |     |     |     |
| -------------------- | --- | ---------- | --- | --- | --- | --- | --- |
| Fecha de Envío       |     |            |     |     |     |     |     |
12. Control de Versiones
| Versión  |     | Fecha  | Adiciones / Modificaciones  |     |     |     | Preparado por  |
| -------- | --- | ------ | --------------------------- | --- | --- | --- | -------------- |
|          |     |        |                             |     |     |     |                |
|          |     |        |                             |     |     |     |                |
|          |     |        |                             |     |     |     |                |
|          |     |        |                             |     |     |     |                |
|          |     |        |                             |     |     |     |                |

| 1. Nomenclatura  |     | 1001                |     |     |     |     |     |
| ---------------- | --- | ------------------- | --- | --- | --- | --- | --- |
| 2. Nombre de     |     | Conversión Valores  |     |     |     |     |     |
Interfaz
3. Descripción de la Interfaz

Retorna una lista con los valores convertidos en este caso serán tipo de identificación y tipo
banca a los cuales se le realizara este proceso en el cual retorna estos dos datos con una
cantidad de espacios adicionales a la derecha

4. Análisis Funcional
4.1. Requerimientos Funcionales
| Nomenclatura  |     |     |     | Detalle del Requerimiento  |     |     |     |
| ------------- | --- | --- | --- | -------------------------- | --- | --- | --- |
RF02  Se requiere convertir los valores de Tipo Identificación y Tipo Banca de tal manera que el
resultado contenga más espacios blancos a la derecha
5. Diagramas de Secuencia

6. Descripción de la Forma de Integración

Desde la aplicación que consumirá el Servicio Web expuesto tendrá como objetivo convertir los
valores enviados de Tipo identificación y Tipo Banca

7. Personas Contacto (Solo Proveedor)
|     | Nombre Contacto  |     |     | Teléfono  |     | Correo Electrónico  |     |
| --- | ---------------- | --- | --- | --------- | --- | ------------------- | --- |
|     |                  |     |     |           |     |                     |     |
|     |                  |     |     |           |     |                     |     |
8. Características Técnicas de la Interfaz
8.1. Contrato WSDL
WebServiceEforms.wsdl

8.2. Esquema XSD

| TI - Plantilla de Interfaces /   |     |     |     |     |     |
| -------------------------------- | --- | --- | --- | --- | --- |
WebService

DetalleMetodos1.1.xsd

8.3. Descripción de los Campos
| Nombre campo  | Tipo Dato  | Entidad  |     | Descripción  |     |
| ------------- | ---------- | -------- | --- | ------------ | --- |
idPeticion  String  SolicitarDocum Identificador único de la petición.
entoIdEntrada -
PeticionEncabe
zado
codAplicacion  Numeric  SolicitarDocum Representa  un  valor  único  que
|     |     | entoIdEntrada -  | identifica al canal o sistema.  |     |     |
| --- | --- | ---------------- | ------------------------------- | --- | --- |
PeticionEncabe
zado
idTerminal  String  SolicitarDocum Información que representa el origen
|     |     | entoIdEntrada -  | de  la  transacción                 | y  sistema  | del  |
| --- | --- | ---------------- | ----------------------------------- | ----------- | ---- |
|     |     | PeticionEncabe   | usuario que hace uso del servicio.  |             |      |
zado
idSesion  String  SolicitarDocum Valor  que  representa  la  sesión  del
|     |     | entoIdEntrada -  | usuario en el sistema cliente y que  |     |     |
| --- | --- | ---------------- | ------------------------------------ | --- | --- |
|     |     | PeticionEncabe   | hace uso del servicio                |     |     |
zado
usuario  String  SolicitarDocum Código del funcionario del banco que
|     |     | entoIdEntrada -  | está  ejecutando  | la  operación  | o   |
| --- | --- | ---------------- | ----------------- | -------------- | --- |
|     |     | PeticionEncabe   | transacción       |                |     |
zado
fechaPeticion  DateTime  SolicitarDocum Fecha calendario  y hora en la que
|     |     | entoIdEntrada -  | realiza la transacción.  |     |     |
| --- | --- | ---------------- | ------------------------ | --- | --- |
PeticionEncabe
Formato:  AAAA-MM-DD
zado
24HH:mm:ss.
idDocumento  String  SolicitarDocum Identificador  del  documento  que  se
|     |     | entoIdEntrada - | desea consultar en OnBase  |     |     |
| --- | --- | --------------- | -------------------------- | --- | --- |
ParametrosSoli
citudIdEntrada -
Documento

TI - Plantilla de Interfaces /
WebService

usuarioDB  String  SolicitarDocum Usuario requerido para la conexión a
| entoIdEntrada - | la base de datos OnBase.  |     |     |     |
| --------------- | ------------------------- | --- | --- | --- |
ParametrosSoli
citudIdEntrada -
Credenciales
passwordDB  String  SolicitarDocum Contraseña  requerida  para  la
| entoIdEntrada - | conexión a la base de datos OnBase.  |     |     |     |
| --------------- | ------------------------------------ | --- | --- | --- |
ParametrosSoli
citudIdEntrada -
Credenciales
usuarioAPP  String  SolicitarDocum Usuario requerido para la conexión al
| entoIdEntrada - | application server de OnBase.  |     |     |     |
| --------------- | ------------------------------ | --- | --- | --- |
ParametrosSoli
citudIdEntrada -
Credenciales
passwordAPP  String  SolicitarDocum Contraseña  requerida  para  la
| entoIdEntrada - | conexión                       | para  la  | conexión  | al  |
| --------------- | ------------------------------ | --------- | --------- | --- |
| ParametrosSoli  | application server de OnBase.  |           |           |     |
citudIdEntrada -
Credenciales
idPeticion  String  SolicitarDocum Identificador único de la petición.
| entoIdSalida  | -   |     |     |     |
| ------------- | --- | --- | --- | --- |
RespuestaEnca
bezado
codRespuesta  String  SolicitarDocum Código de respuesta de la aplicación.
| entoIdSalida  | -   |     |     |     |
| ------------- | --- | --- | --- | --- |
0: Exitoso
RespuestaEnca
bezado
1: Error de procesamiento
2: Credenciales invalidas (cuando el
|     | usuario  | y  password  | no  permiten  |     |
| --- | -------- | ------------ | ------------- | --- |
conexión a la BD)
68: Timeout de Respuesta
|     | 999:  Error  | de  infraestructura  |     | de  |
| --- | ------------ | -------------------- | --- | --- |
negocio (cuando no se envía bien la
estructura de la trama)

TI - Plantilla de Interfaces /
WebService
msjRespuesta String SolicitarDocum Descripción del código de respuesta.
entoIdSalida -
0: Exitoso
RespuestaEnca
bezado
1: Error de procesamiento
2: Credenciales invalidas (cuando el
usuario y password no permiten
conexión a la BD)
68: Timeout de Respuesta
999: Error de infraestructura de
negocio (cuando no se envía bien la
estructura de la trama)
msjSistema String SolicitarDocum Texto original del mensaje
entoIdSalida - generado por la aplicación que
RespuestaEnca proceso la petición. Ejemplo:
bezado java.net.SocketException:
Connection reset.
masMensajes Boolean SolicitarDocum Indicador que permite informar al
entoIdSalida - sistema que consume el servicio,
RespuestaEnca si el resultado de la operación
bezado contiene más datos de los
recibidos.
9. Características de Seguridad de la Interfaz
9.1. Certificado Digital
Tipo de Certificado
Ruta Almacenamiento
9.2. WS – Security
Campos Detalle del Campo
9.3. Modos de Comunicación
HTTP
10. Anexos
10.1. Ubicación en el Inventario de Interfaces
Nomenclatura Nombre de la Interfaz
1001 Conversión Valores
10.2. Documentación de Referencia
11. Información del Documento
Versión 1.0
Autor Jeison Olaya

| TI - Plantilla de Interfaces /   |     |     |     |     |     |     |     |
| -------------------------------- | --- | --- | --- | --- | --- | --- | --- |
WebService

| Ubicación del Autor  |     | Bogotá DC  |     |     |     |     |     |
| -------------------- | --- | ---------- | --- | --- | --- | --- | --- |
| Fecha de Envío       |     |            |     |     |     |     |     |
12. Control de Versiones
| Versión  |     | Fecha  | Adiciones / Modificaciones  |     |     |     | Preparado por  |
| -------- | --- | ------ | --------------------------- | --- | --- | --- | -------------- |
|          |     |        |                             |     |     |     |                |

| 1. Nomenclatura  |     | 1002                |     |     |     |     |     |
| ---------------- | --- | ------------------- | --- | --- | --- | --- | --- |
| 2. Nombre de     |     | Obtener Session ID  |     |     |     |     |     |
Interfaz
3. Descripción de la Interfaz

Realiza la consulta en la Base de Datos de OnBase, para Retorna el valor correspondiente al
ID de sesión que en ese momento se encuentra conectado a OnBase y si corresponde para
el usuario enviado
4. Análisis Funcional
4.1. Requerimientos Funcionales
| Nomenclatura  |     |                                                                 |     | Detalle del Requerimiento  |     |     |     |
| ------------- | --- | --------------------------------------------------------------- | --- | -------------------------- | --- | --- | --- |
| RF03          |     | Se requiere obtener el Id de la sesión para el usuario enviado  |     |                            |     |     |     |
5. Diagramas de Secuencia

6. Descripción de la Forma de Integración

Desde la aplicación que consumirá el Servicio Web expuesto tendrá como objetivo recuperar el id de
Sesión para el usuario enviado que a su vez deberá estar conectado

7. Personas Contacto (Solo Proveedor)
|     | Nombre Contacto  |     |     | Teléfono  |     | Correo Electrónico  |     |
| --- | ---------------- | --- | --- | --------- | --- | ------------------- | --- |
|     |                  |     |     |           |     |                     |     |
|     |                  |     |     |           |     |                     |     |
8. Características Técnicas de la Interfaz
8.1. Contrato WSDL
WebServiceEforms.wsdl

8.2. Esquema XSD
DetalleMetodos1,2.xsd

| TI - Plantilla de Interfaces /   |     |     |     |     |     |
| -------------------------------- | --- | --- | --- | --- | --- |
WebService

8.3. Descripción de los Campos
| Nombre campo  | Tipo Dato  | Entidad  |     | Descripción  |     |
| ------------- | ---------- | -------- | --- | ------------ | --- |
idPeticion  String  SolicitarDocum Identificador único de la petición.
entoIdEntrada -
PeticionEncabe
zado
codAplicacion  Numeric  SolicitarDocum Representa  un  valor  único  que
|     |     | entoIdEntrada -  | identifica al canal o sistema.  |     |     |
| --- | --- | ---------------- | ------------------------------- | --- | --- |
PeticionEncabe
zado
idTerminal  String  SolicitarDocum Información que representa el origen
|     |     | entoIdEntrada -  | de  la  transacción                 | y  sistema  | del  |
| --- | --- | ---------------- | ----------------------------------- | ----------- | ---- |
|     |     | PeticionEncabe   | usuario que hace uso del servicio.  |             |      |
zado
idSesion  String  SolicitarDocum Valor  que  representa  la  sesión  del
|     |     | entoIdEntrada -  | usuario en el sistema cliente y que  |     |     |
| --- | --- | ---------------- | ------------------------------------ | --- | --- |
|     |     | PeticionEncabe   | hace uso del servicio                |     |     |
zado
Usuario  String  SolicitarDocum Código del funcionario del banco que
|     |     | entoIdEntrada -  | está  ejecutando  | la  operación  | o   |
| --- | --- | ---------------- | ----------------- | -------------- | --- |
|     |     | PeticionEncabe   | transacción       |                |     |
zado
fechaPeticion  DateTime  SolicitarDocum Fecha calendario  y hora en la  que
|     |     | entoIdEntrada -  | realiza la transacción.  |     |     |
| --- | --- | ---------------- | ------------------------ | --- | --- |
PeticionEncabe
Formato:  AAAA-MM-DD
zado
24HH:mm:ss.
idDocumento  String  SolicitarDocum Identificador  del  documento  que  se
|     |     | entoIdEntrada - | desea consultar en OnBase  |     |     |
| --- | --- | --------------- | -------------------------- | --- | --- |
ParametrosSoli
citudIdEntrada -
Documento
usuarioDB  String  SolicitarDocum Usuario requerido para la conexión a
|     |     | entoIdEntrada - | la base de datos OnBase.  |     |     |
| --- | --- | --------------- | ------------------------- | --- | --- |
ParametrosSoli
citudIdEntrada -
Credenciales

TI - Plantilla de Interfaces /
WebService

passwordDB  String  SolicitarDocum Contraseña  requerida  para  la
| entoIdEntrada - | conexión a la base de datos OnBase.  |     |     |     |
| --------------- | ------------------------------------ | --- | --- | --- |
ParametrosSoli
citudIdEntrada -
Credenciales
usuarioAPP  String  SolicitarDocum Usuario requerido para la conexión al
| entoIdEntrada - | application server de OnBase.  |     |     |     |
| --------------- | ------------------------------ | --- | --- | --- |
ParametrosSoli
citudIdEntrada -
Credenciales
passwordAPP  String  SolicitarDocum Contraseña  requerida  para  la
| entoIdEntrada - | conexión                       | para  la  | conexión  | al  |
| --------------- | ------------------------------ | --------- | --------- | --- |
| ParametrosSoli  | application server de OnBase.  |           |           |     |
citudIdEntrada -
Credenciales
idPeticion  String  SolicitarDocum Identificador único de la petición.
| entoIdSalida  | -   |     |     |     |
| ------------- | --- | --- | --- | --- |
RespuestaEnca
bezado
codRespuesta  String  SolicitarDocum Código de respuesta de la aplicación.
| entoIdSalida  | -   |     |     |     |
| ------------- | --- | --- | --- | --- |
0: Exitoso
RespuestaEnca
bezado
1: Error de procesamiento
2: Credenciales invalidas (cuando el
|     | usuario  | y  password  | no  permiten  |     |
| --- | -------- | ------------ | ------------- | --- |
conexión a la BD)
68: Timeout de Respuesta
|     | 999:  Error  | de  infraestructura  |     | de  |
| --- | ------------ | -------------------- | --- | --- |
negocio (cuando no se envía bien la
estructura de la trama)

TI - Plantilla de Interfaces /
WebService
msjRespuesta String SolicitarDocum Descripción del código de respuesta.
entoIdSalida -
0: Exitoso
RespuestaEnca
bezado
1: Error de procesamiento
2: Credenciales invalidas (cuando el
usuario y password no permiten
conexión a la BD)
68: Timeout de Respuesta
999: Error de infraestructura de
negocio (cuando no se envía bien la
estructura de la trama)
msjSistema String SolicitarDocum Texto original del mensaje
entoIdSalida - generado por la aplicación que
RespuestaEnca proceso la petición. Ejemplo:
bezado java.net.SocketException:
Connection reset.
masMensajes Boolean SolicitarDocum Indicador que permite informar al
entoIdSalida - sistema que consume el servicio,
RespuestaEnca si el resultado de la operación
bezado contiene más datos de los
recibidos.
9. Características de Seguridad de la Interfaz
9.1. Certificado Digital
Tipo de Certificado
Ruta Almacenamiento
9.2. WS – Security
Campos Detalle del Campo
9.3. Modos de Comunicación
HTTP
10. Anexos
10.1. Ubicación en el Inventario de Interfaces
Nomenclatura Nombre de la Interfaz
1002 Obtener Session ID
10.2. Documentación de Referencia
11. Información del Documento
Versión 1.0
Autor Jeison Olaya

| TI - Plantilla de Interfaces /   |     |     |     |     |     |     |     |
| -------------------------------- | --- | --- | --- | --- | --- | --- | --- |
WebService

| Ubicación del Autor  |     | Bogotá DC  |     |     |     |     |     |
| -------------------- | --- | ---------- | --- | --- | --- | --- | --- |
| Fecha de Envío       |     |            |     |     |     |     |     |
12. Control de Versiones
| Versión  |     | Fecha  | Adiciones / Modificaciones  |     |     |     | Preparado por  |
| -------- | --- | ------ | --------------------------- | --- | --- | --- | -------------- |
|          |     |        |                             |     |     |     |                |

| 1. Nomenclatura  |     | 1003                      |     |     |     |     |     |
| ---------------- | --- | ------------------------- | --- | --- | --- | --- | --- |
| 2. Nombre de     |     | Validar Existencia EForm  |     |     |     |     |     |
Interfaz
3. Descripción de la Interfaz

Se realiza una consulta en la Base de Datos de OnBase, donde se verifica si el registro
documental que se va a crear ya existe, Retornando un valor numérico, siendo 0 el resultado
para el que no existe, de lo contrario significara que ya existe un mismo registro documental
cliente con ese número de solicitud en OnBase

4. Análisis Funcional
4.1. Requerimientos Funcionales
| Nomenclatura  |     |     |     | Detalle del Requerimiento  |     |     |     |
| ------------- | --- | --- | --- | -------------------------- | --- | --- | --- |
RF04  Se requiere validar si el registro documental que se está creando, no exista en OnBase para
su correcta creación
5. Diagramas de Secuencia

6. Descripción de la Forma de Integración

Desde la aplicación que consumirá el Servicio Web expuesto tendrá como objetivo validar la existencia
de un EForm existente en OnBase con los valores enviados
7. Personas Contacto (Solo Proveedor)
|     | Nombre Contacto  |     |     | Teléfono  |     | Correo Electrónico  |     |
| --- | ---------------- | --- | --- | --------- | --- | ------------------- | --- |
|     |                  |     |     |           |     |                     |     |
|     |                  |     |     |           |     |                     |     |
8. Características Técnicas de la Interfaz
8.1. Contrato WSDL
WebServiceEforms.wsdl

8.2. Esquema XSD
DetalleMetodos1.3.xsd

8.3. Descripción de los Campos
| Nombre campo  |     | Tipo Dato  |     | Entidad  |     |     | Descripción  |
| ------------- | --- | ---------- | --- | -------- | --- | --- | ------------ |

TI - Plantilla de Interfaces /
WebService

idPeticion  String  SolicitarDocum Identificador único de la petición.
entoIdEntrada -
PeticionEncabe
zado
codAplicacion  Numeric  SolicitarDocum Representa  un  valor  único  que
| entoIdEntrada -  | identifica al canal o sistema.  |     |     |
| ---------------- | ------------------------------- | --- | --- |
PeticionEncabe
zado
idTerminal  String  SolicitarDocum Información que representa el origen
| entoIdEntrada -  | de  la  transacción                 | y  sistema  | del  |
| ---------------- | ----------------------------------- | ----------- | ---- |
| PeticionEncabe   | usuario que hace uso del servicio.  |             |      |
zado
idSesion  String  SolicitarDocum Valor  que  representa  la  sesión  del
| entoIdEntrada -  | usuario en el sistema cliente y que  |     |     |
| ---------------- | ------------------------------------ | --- | --- |
| PeticionEncabe   | hace uso del servicio                |     |     |
zado
Usuario  String  SolicitarDocum Código del funcionario del banco que
| entoIdEntrada -  | está  ejecutando  | la  operación  | o   |
| ---------------- | ----------------- | -------------- | --- |
| PeticionEncabe   | transacción       |                |     |
zado
fechaPeticion  DateTime  SolicitarDocum Fecha calendario  y hora en la que
| entoIdEntrada -  | realiza la transacción.  |     |     |
| ---------------- | ------------------------ | --- | --- |
PeticionEncabe
|     | Formato:  | AAAA-MM-DD  |     |
| --- | --------- | ----------- | --- |
zado
24HH:mm:ss.
idDocumento  String  SolicitarDocum Identificador  del  documento  que  se
| entoIdEntrada - | desea consultar en OnBase  |     |     |
| --------------- | -------------------------- | --- | --- |
ParametrosSoli
citudIdEntrada -
Documento
usuarioDB  String  SolicitarDocum Usuario requerido para la conexión a
| entoIdEntrada - | la base de datos OnBase.  |     |     |
| --------------- | ------------------------- | --- | --- |
ParametrosSoli
citudIdEntrada -
Credenciales

TI - Plantilla de Interfaces /
WebService

passwordDB  String  SolicitarDocum Contraseña  requerida  para  la
| entoIdEntrada - | conexión a la base de datos OnBase.  |     |     |     |
| --------------- | ------------------------------------ | --- | --- | --- |
ParametrosSoli
citudIdEntrada -
Credenciales
usuarioAPP  String  SolicitarDocum Usuario requerido para la conexión al
| entoIdEntrada - | application server de OnBase.  |     |     |     |
| --------------- | ------------------------------ | --- | --- | --- |
ParametrosSoli
citudIdEntrada -
Credenciales
passwordAPP  String  SolicitarDocum Contraseña  requerida  para  la
| entoIdEntrada - | conexión                       | para  la  | conexión  | al  |
| --------------- | ------------------------------ | --------- | --------- | --- |
| ParametrosSoli  | application server de OnBase.  |           |           |     |
citudIdEntrada -
Credenciales
idPeticion  String  SolicitarDocum Identificador único de la petición.
| entoIdSalida  | -   |     |     |     |
| ------------- | --- | --- | --- | --- |
RespuestaEnca
bezado
codRespuesta  String  SolicitarDocum Código de respuesta de la aplicación.
| entoIdSalida  | -   |     |     |     |
| ------------- | --- | --- | --- | --- |
0: Exitoso
RespuestaEnca
bezado
1: Error de procesamiento
2: Credenciales invalidas (cuando el
|     | usuario  | y  password  | no  permiten  |     |
| --- | -------- | ------------ | ------------- | --- |
conexión a la BD)
68: Timeout de Respuesta
|     | 999:  Error  | de  infraestructura  |     | de  |
| --- | ------------ | -------------------- | --- | --- |
negocio (cuando no se envía bien la
estructura de la trama)

TI - Plantilla de Interfaces /
WebService
msjRespuesta String SolicitarDocum Descripción del código de respuesta.
entoIdSalida -
0: Exitoso
RespuestaEnca
bezado
1: Error de procesamiento
2: Credenciales invalidas (cuando el
usuario y password no permiten
conexión a la BD)
68: Timeout de Respuesta
999: Error de infraestructura de
negocio (cuando no se envía bien la
estructura de la trama)
msjSistema String SolicitarDocum Texto original del mensaje
entoIdSalida - generado por la aplicación que
RespuestaEnca proceso la petición. Ejemplo:
bezado java.net.SocketException:
Connection reset.
masMensajes Boolean SolicitarDocum Indicador que permite informar al
entoIdSalida - sistema que consume el servicio,
RespuestaEnca si el resultado de la operación
bezado contiene más datos de los
recibidos.
9. Características de Seguridad de la Interfaz
9.1. Certificado Digital
Tipo de Certificado
Ruta Almacenamiento
9.2. WS – Security
Campos Detalle del Campo
9.3. Modos de Comunicación
HTTP
10. Anexos
10.1. Ubicación en el Inventario de Interfaces
Nomenclatura Nombre de la Interfaz
1003 Validar Existencia EForm
10.2. Documentación de Referencia
11. Información del Documento
Versión 2.0
Autor Jeison Olaya

| TI - Plantilla de Interfaces /   |     |     |     |     |     |     |     |
| -------------------------------- | --- | --- | --- | --- | --- | --- | --- |
WebService

| Ubicación del Autor  |     | Bogotá DC  |     |     |     |     |     |
| -------------------- | --- | ---------- | --- | --- | --- | --- | --- |
| Fecha de Envío       |     |            |     |     |     |     |     |
12. Control de Versiones
| Versión  |     | Fecha  | Adiciones / Modificaciones  |     |     |     | Preparado por  |
| -------- | --- | ------ | --------------------------- | --- | --- | --- | -------------- |
|          |     |        |                             |     |     |     |                |

| 1. Nomenclatura  |     | 1004                    |     |     |     |     |     |
| ---------------- | --- | ----------------------- | --- | --- | --- | --- | --- |
| 2. Nombre de     |     | Obtener Url Web Server  |     |     |     |     |     |
Interfaz
3. Descripción de la Interfaz

Retorna la ruta, para armar el link de VER en el registro documental cliente y así poder ver el
documento existente en OnBase
4. Análisis Funcional
4.1. Requerimientos Funcionales
| Nomenclatura  |     |     |     | Detalle del Requerimiento  |     |     |     |
| ------------- | --- | --- | --- | -------------------------- | --- | --- | --- |
RF05  Se requiere obtener la url del Web  Server para poder realizar el armado del link VER en el
registro documental cliente
5. Diagramas de Secuencia

6. Descripción de la Forma de Integración

Desde la aplicación que consumirá el Servicio Web expuesto tendrá como objetivo obtener la url
correspondiente al web server

7. Personas Contacto (Solo Proveedor)
|     | Nombre Contacto  |     |     | Teléfono  |     | Correo Electrónico  |     |
| --- | ---------------- | --- | --- | --------- | --- | ------------------- | --- |
|     |                  |     |     |           |     |                     |     |
|     |                  |     |     |           |     |                     |     |
8. Características Técnicas de la Interfaz
8.1. Contrato WSDL
WebServiceEforms.wsdl

8.2. Esquema XSD
DetalleMetodos1.4.xsd

8.3. Descripción de los Campos
| Nombre campo  |     | Tipo Dato  |     | Entidad  |     |     | Descripción  |
| ------------- | --- | ---------- | --- | -------- | --- | --- | ------------ |

TI - Plantilla de Interfaces /
WebService

idPeticion  String  SolicitarDocum Identificador único de la petición.
entoIdEntrada -
PeticionEncabe
zado
codAplicacion  Numeric  SolicitarDocum Representa  un  valor  único  que
| entoIdEntrada -  | identifica al canal o sistema.  |     |     |
| ---------------- | ------------------------------- | --- | --- |
PeticionEncabe
zado
idTerminal  String  SolicitarDocum Información que representa el origen
| entoIdEntrada -  | de  la  transacción                 | y  sistema  | del  |
| ---------------- | ----------------------------------- | ----------- | ---- |
| PeticionEncabe   | usuario que hace uso del servicio.  |             |      |
zado
idSesion  String  SolicitarDocum Valor  que  representa  la  sesión  del
| entoIdEntrada -  | usuario en el sistema cliente y que  |     |     |
| ---------------- | ------------------------------------ | --- | --- |
| PeticionEncabe   | hace uso del servicio                |     |     |
zado
Usuario  String  SolicitarDocum Código del funcionario del banco que
| entoIdEntrada -  | está  ejecutando  | la  operación  | o   |
| ---------------- | ----------------- | -------------- | --- |
| PeticionEncabe   | transacción       |                |     |
zado
fechaPeticion  DateTime  SolicitarDocum Fecha calendario  y hora en la que
| entoIdEntrada -  | realiza la transacción.  |     |     |
| ---------------- | ------------------------ | --- | --- |
PeticionEncabe
|     | Formato:  | AAAA-MM-DD  |     |
| --- | --------- | ----------- | --- |
zado
24HH:mm:ss.
idDocumento  String  SolicitarDocum Identificador  del  documento  que  se
| entoIdEntrada - | desea consultar en OnBase  |     |     |
| --------------- | -------------------------- | --- | --- |
ParametrosSoli
citudIdEntrada -
Documento
usuarioDB  String  SolicitarDocum Usuario requerido para la conexión a
| entoIdEntrada - | la base de datos OnBase.  |     |     |
| --------------- | ------------------------- | --- | --- |
ParametrosSoli
citudIdEntrada -
Credenciales

TI - Plantilla de Interfaces /
WebService

passwordDB  String  SolicitarDocum Contraseña  requerida  para  la
| entoIdEntrada - | conexión a la base de datos OnBase.  |     |     |     |
| --------------- | ------------------------------------ | --- | --- | --- |
ParametrosSoli
citudIdEntrada -
Credenciales
usuarioAPP  String  SolicitarDocum Usuario requerido para la conexión al
| entoIdEntrada - | application server de OnBase.  |     |     |     |
| --------------- | ------------------------------ | --- | --- | --- |
ParametrosSoli
citudIdEntrada -
Credenciales
passwordAPP  String  SolicitarDocum Contraseña  requerida  para  la
| entoIdEntrada - | conexión                       | para  la  | conexión  | al  |
| --------------- | ------------------------------ | --------- | --------- | --- |
| ParametrosSoli  | application server de OnBase.  |           |           |     |
citudIdEntrada -
Credenciales
idPeticion  String  SolicitarDocum Identificador único de la petición.
| entoIdSalida  | -   |     |     |     |
| ------------- | --- | --- | --- | --- |
RespuestaEnca
bezado
codRespuesta  String  SolicitarDocum Código de respuesta de la aplicación.
| entoIdSalida  | -   |     |     |     |
| ------------- | --- | --- | --- | --- |
0: Exitoso
RespuestaEnca
bezado
1: Error de procesamiento
2: Credenciales invalidas (cuando el
|     | usuario  | y  password  | no  permiten  |     |
| --- | -------- | ------------ | ------------- | --- |
conexión a la BD)
68: Timeout de Respuesta
|     | 999:  Error  | de  infraestructura  |     | de  |
| --- | ------------ | -------------------- | --- | --- |
negocio (cuando no se envía bien la
estructura de la trama)

TI - Plantilla de Interfaces /
WebService
msjRespuesta String SolicitarDocum Descripción del código de respuesta.
entoIdSalida -
0: Exitoso
RespuestaEnca
bezado
1: Error de procesamiento
2: Credenciales invalidas (cuando el
usuario y password no permiten
conexión a la BD)
68: Timeout de Respuesta
999: Error de infraestructura de
negocio (cuando no se envía bien la
estructura de la trama)
msjSistema String SolicitarDocum Texto original del mensaje
entoIdSalida - generado por la aplicación que
RespuestaEnca proceso la petición. Ejemplo:
bezado java.net.SocketException:
Connection reset.
masMensajes Boolean SolicitarDocum Indicador que permite informar al
entoIdSalida - sistema que consume el servicio,
RespuestaEnca si el resultado de la operación
bezado contiene más datos de los
recibidos.
9. Características de Seguridad de la Interfaz
9.1. Certificado Digital
Tipo de Certificado
Ruta Almacenamiento
9.2. WS – Security
Campos Detalle del Campo
9.3. Modos de Comunicación
HTTP
10. Anexos
10.1. Ubicación en el Inventario de Interfaces
Nomenclatura Nombre de la Interfaz
1004 Obtener Url Web Server
10.2. Documentación de Referencia
11. Información del Documento
Versión 1.0
Autor Jeison Olaya

| TI - Plantilla de Interfaces /   |     |     |     |     |     |     |     |
| -------------------------------- | --- | --- | --- | --- | --- | --- | --- |
WebService

| Ubicación del Autor  |     | Bogotá DC  |     |     |     |     |     |
| -------------------- | --- | ---------- | --- | --- | --- | --- | --- |
| Fecha de Envío       |     |            |     |     |     |     |     |
12. Control de Versiones
| Versión  |     | Fecha  | Adiciones / Modificaciones  |     |     |     | Preparado por  |
| -------- | --- | ------ | --------------------------- | --- | --- | --- | -------------- |
|          |     |        |                             |     |     |     |                |

| 1. Nomenclatura  |     | 1005                |     |     |     |     |     |
| ---------------- | --- | ------------------- | --- | --- | --- | --- | --- |
| 2. Nombre de     |     | Consultar Producto  |     |     |     |     |     |
Interfaz
3. Descripción de la Interfaz

Realiza una consulta en la Base de Datos de OnBase, esta consulta se realiza al AUTOFILL
Matriz Documental, donde se encuentra toda la información documental, finalmente Retorna
una lista de los tipos de productos que existen en OnBase para un tipo de Banca especifico
4. Análisis Funcional
4.1. Requerimientos Funcionales
| Nomenclatura  |     |     |     | Detalle del Requerimiento  |     |     |     |
| ------------- | --- | --- | --- | -------------------------- | --- | --- | --- |
RF06  Se requiere obtener la lista de los Tipo de Productos/Clientes existentes en OnBase para un
Tipo de Banca especifico
5. Diagramas de Secuencia

6. Descripción de la Forma de Integración

Desde la aplicación que consumirá el Servicio Web expuesto tendrá como objetivo obtener los tipos
de Productos/Clientes existente en OnBase para el tipo de Banca enviado

7. Personas Contacto (Solo Proveedor)
|     | Nombre Contacto  |     |     | Teléfono  |     | Correo Electrónico  |     |
| --- | ---------------- | --- | --- | --------- | --- | ------------------- | --- |
|     |                  |     |     |           |     |                     |     |
|     |                  |     |     |           |     |                     |     |
8. Características Técnicas de la Interfaz
8.1. Contrato WSDL
WebServiceEforms.wsdl

8.2. Esquema XSD
DetalleMetodos1.5.xsd

8.3. Descripción de los Campos
| Nombre campo  |     | Tipo Dato  |     | Entidad  |     |     | Descripción  |
| ------------- | --- | ---------- | --- | -------- | --- | --- | ------------ |

TI - Plantilla de Interfaces /
WebService

Banca  String  Consulta  Representa el valor del tipo de Banca
con el cual se realizara la búsqueda.
TipoProducto/Cli String  Consulta  Representa  el  valor  del  tipo  de
| ente            |         |           | producto/cliente elegido  |            |           |     |
| --------------- | ------- | --------- | ------------------------- | ---------- | --------- | --- |
| Tipo            | String  | Consulta  | Representa                | el  valor  | de  tipo  | de  |
| Identificacion  |         |           | identificación elegido    |            |           |     |
Numero  String  Consulta  Representa  el  valor  del  número  de
| identifcacion   |     |     | identificación elegido  |     |     |     |
| --------------- | --- | --- | ----------------------- | --- | --- | --- |
9. Características de Seguridad de la Interfaz
9.1. Certificado Digital
| Tipo de Certificado  |     |     |     |     |     |     |
| -------------------- | --- | --- | --- | --- | --- | --- |
| Ruta Almacenamiento  |     |     |     |     |     |     |
9.2. WS – Security
| Campos  |     | Detalle del Campo  |     |     |     |     |
| ------- | --- | ------------------ | --- | --- | --- | --- |
|         |     |                    |     |     |     |     |
|         |     |                    |     |     |     |     |
9.3. Modos de Comunicación
HTTP
10. Anexos
10.1. Ubicación en el Inventario de Interfaces
Nomenclatura  Nombre de la Interfaz
| 1005  | Consultar Productos  |     |     |     |     |     |
| ----- | -------------------- | --- | --- | --- | --- | --- |
10.2. Documentación de Referencia

11. Información del Documento
| Versión  | 1.0           |     |     |     |     |     |
| -------- | ------------- | --- | --- | --- | --- | --- |
| Autor    | Jeison Olaya  |     |     |     |     |     |
Bogotá DC
Ubicación del Autor
| Fecha de Envío  |     |     |     |     |     |     |
| --------------- | --- | --- | --- | --- | --- | --- |
12. Control de Versiones
| Versión  | Fecha  | Adiciones / Modificaciones  |     | Preparado por  |     |     |
| -------- | ------ | --------------------------- | --- | -------------- | --- | --- |
|          |        |                             |     |                |     |     |

| TI - Plantilla de Interfaces /   |     |     |     |     |     |
| -------------------------------- | --- | --- | --- | --- | --- |
WebService

| 1. Nomenclatura  |     | 1006             |     |     |     |
| ---------------- | --- | ---------------- | --- | --- | --- |
| 2. Nombre de     |     | Consultar Banca  |     |     |     |
Interfaz
3. Descripción de la Interfaz

Se  realiza  una  consulta  en  la  Base  de  Datos  de  OnBase  para  obtener  de  la  tabla
correspondiente al AUTOFILL matriz documental, los tipos de bancas existentes en OnBase
4. Análisis Funcional
4.1. Requerimientos Funcionales
| Nomenclatura  |                                                               |     | Detalle del Requerimiento  |     |     |
| ------------- | ------------------------------------------------------------- | --- | -------------------------- | --- | --- |
| RF07          | Se requiere obtener los tipos de bancas existentes en OnBase  |     |                            |     |     |
5. Diagramas de Secuencia

6. Descripción de la Forma de Integración

Desde la aplicación que consumirá el Servicio Web expuesto tendrá como objetivo obtener los tipos
de bancas existentes en OnBase

7. Personas Contacto (Solo Proveedor)
|     | Nombre Contacto  |     | Teléfono  |     | Correo Electrónico  |
| --- | ---------------- | --- | --------- | --- | ------------------- |
|     |                  |     |           |     |                     |
|     |                  |     |           |     |                     |
8. Características Técnicas de la Interfaz
8.1. Contrato WSDL
WebServiceEforms.wsdl

8.2. Esquema XSD
DetalleMetodos1.6.xsd

8.3. Descripción de los Campos
| Nombre campo  |     | Tipo Dato  | Fin  |     | Descripción  |
| ------------- | --- | ---------- | ---- | --- | ------------ |
|               |     |            |      |     |              |
9. Características de Seguridad de la Interfaz
9.1. Certificado Digital
| Tipo de Certificado  |     |     |     |     |     |
| -------------------- | --- | --- | --- | --- | --- |
| Ruta Almacenamiento  |     |     |     |     |     |
9.2. WS – Security
Campos  Detalle del Campo

| TI - Plantilla de Interfaces /   |     |     |     |     |     |     |     |
| -------------------------------- | --- | --- | --- | --- | --- | --- | --- |
WebService

|     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |     |     |
9.3. Modos de Comunicación
HTTP
10. Anexos
10.1. Ubicación en el Inventario de Interfaces
| Nomenclatura  |     |                  |     | Nombre de la Interfaz  |     |     |     |
| ------------- | --- | ---------------- | --- | ---------------------- | --- | --- | --- |
| 1006          |     | Consultar Banca  |     |                        |     |     |     |
10.2. Documentación de Referencia

11. Información del Documento
| Versión              |     | 1.0           |     |     |     |     |     |
| -------------------- | --- | ------------- | --- | --- | --- | --- | --- |
| Autor                |     | Jeison Olaya  |     |     |     |     |     |
| Ubicación del Autor  |     | Bogotá DC     |     |     |     |     |     |
| Fecha de Envío       |     |               |     |     |     |     |     |
12. Control de Versiones
| Versión  |     | Fecha  | Adiciones / Modificaciones  |     |     |     | Preparado por  |
| -------- | --- | ------ | --------------------------- | --- | --- | --- | -------------- |
|          |     |        |                             |     |     |     |                |

| 1. Nomenclatura  |     | 1007                  |     |     |     |     |     |
| ---------------- | --- | --------------------- | --- | --- | --- | --- | --- |
| 2. Nombre de     |     | Consultar Documentos  |     |     |     |     |     |
Interfaz
3. Descripción de la Interfaz

Realiza una consulta en la Base de Datos de OnBase en la tabla correspondiente al
AUTOFILL Matriz Documental, Retornando una lista de documentos necesarios para realizar
la apertura de un producto, con esta lista se realiza la construcción del Arbol en el formulario
de Catalogo de Apertura
4. Análisis Funcional
4.1. Requerimientos Funcionales
| Nomenclatura  |     |     |     | Detalle del Requerimiento  |     |     |     |
| ------------- | --- | --- | --- | -------------------------- | --- | --- | --- |
RF05  Se requiere obtener los documentos necesarios para realizar la apertura de un nuevo
producto
5. Diagramas de Secuencia

6. Descripción de la Forma de Integración

Desde cualquier aplicación que consuma el Servicio Web expuesto tendrá como objetivo obtener una
lista con los documentos necesarios para realizar una apertura de producto

7. Personas Contacto (Solo Proveedor)
|     | Nombre Contacto  |     |     | Teléfono  |     | Correo Electrónico  |     |
| --- | ---------------- | --- | --- | --------- | --- | ------------------- | --- |
|     |                  |     |     |           |     |                     |     |

| TI - Plantilla de Interfaces /   |     |     |     |     |     |     |
| -------------------------------- | --- | --- | --- | --- | --- | --- |
WebService

|     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |
8. Características Técnicas de la Interfaz
8.1. Contrato WSDL
WebServiceEforms.wsdl

8.2. Esquema XSD
DetalleMetodos1.7.xsd

8.3. Descripción de los Campos
| Nombre campo  | Tipo Dato  | Entidad  |     | Descripción  |     |     |
| ------------- | ---------- | -------- | --- | ------------ | --- | --- |
Banca  String  Consulta  Representa el valor del tipo de Banca
con el cual se realizara la búsqueda.
TipoProducto/Cli String  Consulta  Representa  el  valor  del  tipo  de
| ente            |         |           | producto/cliente elegido  |            |           |     |
| --------------- | ------- | --------- | ------------------------- | ---------- | --------- | --- |
| Tipo            | String  | Consulta  | Representa                | el  valor  | de  tipo  | de  |
| Identificacion  |         |           | identificación elegido    |            |           |     |
Numero  String  Consulta  Representa  el  valor  del  número  de
| identifcacion   |     |     | identificación elegido  |     |     |     |
| --------------- | --- | --- | ----------------------- | --- | --- | --- |
9. Características de Seguridad de la Interfaz
9.1. Certificado Digital

Tipo de Certificado
| Ruta Almacenamiento  |     |     |     |     |     |     |
| -------------------- | --- | --- | --- | --- | --- | --- |
9.2. WS – Security
| Campos  |     | Detalle del Campo  |     |     |     |     |
| ------- | --- | ------------------ | --- | --- | --- | --- |
|         |     |                    |     |     |     |     |
|         |     |                    |     |     |     |     |
9.3. Modos de Comunicación
HTTP
10. Anexos
10.1. Ubicación en el Inventario de Interfaces
Nomenclatura  Nombre de la Interfaz
| 1007  | Consultar Documentos  |     |     |     |     |     |
| ----- | --------------------- | --- | --- | --- | --- | --- |
10.2. Documentación de Referencia

11. Información del Documento
Versión  1.0
Autor  Jeison Olaya
Ubicación del Autor  Bogotá DC
Fecha de Envío

TI - Plantilla de Interfaces /
WebService

12. Control de Versiones
| Versión  | Fecha  | Adiciones / Modificaciones  | Preparado por  |
| -------- | ------ | --------------------------- | -------------- |
|          |        |                             |                |
