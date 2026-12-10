> Convertido automaticamente. Revisar tablas y diagramas antes de usar.
> Origen: SAT-LIN032-Lineamientos OnBase-5-32.pdf
> Fecha del original: 2026-12-01
> Fecha de conversion: 2026-12-10

2

INTRODUCCIÓN

2.1  Objetivo

Es  claro  que  la  eficiencia  y  productividad  de  las  organizaciones  depende  en  gran  parte  de  la  gestión
documental,  de  la  manera  como  se  encuentra  organizada  la  información  de  los  procesos  críticos  del
negocio  y  de  la  búsqueda  de  oportunidades  para  mejorar  continuamente  el  desempeño,  ese  es  el  reto
permanente. La tecnología juega un papel muy importante en el momento de cristalizar las mejoras pero
indiscutiblemente es una herramienta, no el camino. Pero cuando las organizaciones se embarcan en la
vía de la gestión documental, es muy importante contar con los instrumentos que van a afianzar las buenas
prácticas de los procesos, acelerar los resultados y mantener la integridad de la información.

Como  parte  de  la  política  del  buen  uso  y  la  estandarización  de  la  gestión  documental,  este  documento
brinda las bases y lineamientos que se deben seguir para la utilización de la solución Onbase como gestor
documental del banco de occidente.

Este  documento  está  basado  en  la  experiencia  y  buenas  prácticas  definidas  por  una  investigación
minuciosa  (estado  del  arte)  realizada  para  conocer  a  detalle  cuales  han  sido  las  experiencias  a  nivel
mundial  con  los  temas  de  gestión  documental  y  recomendaciones  realizadas  por  el  fabricante  Hyland
(SONDA empresa partner en Colombia).

2.2  Alcance

Definir las políticas de uso y mejores prácticas para la utilización de Onbase como Gestor Documental de
los procesos de negocio del banco.

2.3  Público Objetivo

Este documento está orientado a los siguientes roles del Banco de Occidente:

•  Líderes técnicos y líderes funcionales de los requerimientos.
•  Líderes de las unidades de desarrollo involucradas en los requerimientos.
•  Arquitectos relacionados con la implementación de soluciones que requieran de OnBase.
•  Todos aquellos que puedan participar en proyectos y/o requerimientos que incluyen OnBase.

Lineamientos para OnBase

5 de 36

3  CONCEPTOS BÁSICOS

3.1  Glosario

ECM (Enterprise Content Manager)
La  gestión  de  contenido  empresarial  es  una  tecnología  que  le  permite  tomar  control  de  la  información
importante de su organización, como documentos, correos electrónicos, facturas, contratos y mucho más.
Al tomar control de dicha información, usted  puede: reducir  los costos operativos, mejorar  el servicio al
cliente y minimizar el riesgo.

OnBase
OnBase es la aplicación encargada de la gestión documental para Grupo Aval, diseñado para
tener  control  de  diferentes  tipos  de  archivos  que  soportan  los  procesos  críticos  del  negocio.
Permite  la captura  y  almacenamiento  de  documentos,  así  como  su  recuperación,  revisión  y  la
realización  de  anotaciones.  También  permite ser  integrado con  otras  aplicaciones  como  ERP,
CRM, entre otras. Para tener un único punto de acceso en línea a toda la información importante
de la compañía.

Grupo de Usuarios
Asocia usuarios que tienen los mismos privilegios dentro del aplicativo.

Tipo documental
Artefacto utilizado para agrupar documentos con características similares.
Ejemplo: Estados Financieros, Estados Bancarios, Declaración de Renta, Composición Accionaria.

Grupos de tipos documentales
Son  utilizados  para  agrupar  tipos  documentales,  esta  funcionalidad  va  enfocada  en  los  procesos  de
negocio. Ejemplo: Información Financiera

Keywords (Palabras Claves)
Llaves que son utilizadas para definir características en un documento. Permiten realizar búsquedas de
información de manera eficiente.

Autoname
Es la forma en que se visualizan los datos principales de un documento sin ingresar a él, es una cadena
de  caracteres  que  puede  ser  parametriza  por  cada  tipo  documental,  aplica  para  recuperación  de
documentos, no para consultas personalizadas.

Workflow
Es un módulo que maneja un sofisticado conjunto de reglas configurables que permiten la automatización
de procesos empresariales sin necesidad de programación personalizada.
Ejemplo: El ciclo de vida de un documento. (Incluye niveles de autorizaciones, notificaciones entre otros.)

VB Scripts
Son  archivos  con  código  fuente  en  lenguaje  Visual  Basic,  utilizados  en  OnBase  para  proporcionar
funcionalidad adicional a las funcionalidades pre establecidas en los componentes de la aplicación.

Cliente Web

Lineamientos para OnBase

6 de 36

Permite acceder a OnBase desde prácticamente cualquier lugar, a través del Cliente Web con
capacidad de personalización y baja conglomeración de recursos. Se utiliza generalmente para
realizar las consultas de los documentos en la solución banco.

Cliente Unity (AppEnabler)
Es la aplicación de escritorio de OnBase de nueva generación que combina el poder del Cliente
OnBase con la accesibilidad del Cliente Web en una interfaz moderna y fácil de usar. Se utiliza
generalmente para crear los registros de crédito de las solicitudes crediticias de los clientes en la
solución banco.

Cliente Grueso
Es un cliente completo que ofrece un procesamiento rápido y efectivo y la capacidad de recuperación de
documentos para usuarios con acceso directo a las bases de datos de OnBase. Se utiliza generalmente
para  realizar  todos  los  temas  de  configuración,  creación  de  tipos  documentales,  grupos  documentales,
creación de grupos de usuario, entre otros. Es el cliente más completo y con mayores privilegios que solo
es usado por los usuarios administradores en la solución banco.

FOS (Front Office Scanning)
Es una solución de escaneo basada en la web, permite escanear documentos y cargarlos a los diferentes
tipos documentales de OnBase. Se utiliza generalmente para digitalizar documentos y cargarlos a OnBase
como tipo documentales en la solución banco.

Servidor Web
Un  servidor  web  o  servidor  HTTP  es  un  programa  informático  que  procesa  una  aplicación  del  lado  del
servidor, realizando conexiones bidireccionales y/o unidireccionales y síncronas o asíncronas con el cliente
y generando o cediendo una respuesta en cualquier lenguaje o aplicación del lado del cliente. El código
recibido por el cliente suele ser compilado y ejecutado por un navegador web.

Servidor de Aplicaciones
Un  servidor  en  una  red  de  computadores  que  ejecuta  ciertas  aplicaciones.  Usualmente  se  trata  de  un
dispositivo de software que proporciona servicios de aplicación a las computadoras cliente. Un servidor de
aplicaciones generalmente gestiona la mayor parte (o la totalidad) de las funciones de lógica de negocio y
de  acceso  a  los  datos  de  la  aplicación.  Los  principales  beneficios  de  la  aplicación  de  la  tecnología  de
servidores  de  aplicación  son  la  centralización  y  la  disminución  de  la  complejidad  en  el  desarrollo  de
aplicaciones.

Servidor de Archivos
Un servidor de archivos es un tipo de servidor que almacena y distribuye diferentes tipos de archivos entre
los clientes de una red de ordenadores. Su función es permitir a otros nodos el acceso remoto a los archivos
que almacena o sobre los que tiene acceso. En principio, cualquier ordenador conectado a una red, dotado
del software apropiado, puede funcionar como servidor de archivos. Desde el punto de vista del cliente de
un servidor de archivos, la localización de los archivos compartidos es transparente, es decir, en la práctica
no hay diferencias perceptibles si un archivo está almacenado en un servidor de archivos remoto o en el
disco de la propia máquina.

Directorio Activo (Active Directory - AD)
Es  el  servicio de  directorio  de  Microsoft  y  el  utilizado por  el  banco  en  el  que se administran  y
almacenan los usuarios de red, los recursos de red y el acceso de los usuarios a dichos recursos.

Lineamientos para OnBase

7 de 36

Además este componente es el encargado de autenticar el acceso de los usuarios a los recursos
de la red y la administración de las políticas de acceso.

Balanceador de Carga (Load Balancers)
Sobre la base de las recomendaciones de muchos de los componentes de la capa de control "N + 1", es
aconsejable disponer de una solución de equilibrio de carga inteligente en su lugar, que sea capaz de no
sólo identificar si el servidor está disponible, si no también que los respectivos servicios y funcionalidades
respondan correctamente.

LZW  (Lempel-Ziv-Welch)
Es un algoritmo de compresión sin pérdida desarrollado por Terry Welch en 1984.

Autoname
Es la forma en que se visualizan los datos principales de un documento sin ingresar a él, es una cadena
de  caracteres  que  puede  ser  parametriza  por  cada  tipo  documental,  aplica  para  recuperación  de
documentos, no para consultas personalizadas.

Licencia Nombrada
Permiten que una persona específica acceda a la funcionalidad del software. Estas licencias generalmente
no son transferibles de un usuario a otro, excepto en forma permanente.

Licencia Concurrente
Permiten a cualquier persona autorizada acceder a la funcionalidad del software, siempre que la cantidad
máxima de usuarios simultáneos no exceda la cantidad total de licencias adquiridas.

3.2  OnBase Gestor de Contenido Empresarial

3.2.1  ¿Qué es Gestión de Contenidos Empresariales (ECM por sus siglas en inglés)?

Es un término general que utiliza estrategias, métodos y herramientas para capturar, gestionar, almacenar,
preservar y entregar contenido y documentos relacionados con los procesos organizativos en todo el ámbito
de  la  empresa.  Permiten  la  gestión  de  la  información  no  estructurada  de  la  organización,  que  puede
presentarse en forma de un documento en papel, un archivo electrónico, un flujo de impresión de base de
datos  o  incluso  un  correo  electrónico.  Su  objetivo  principal  es  hacer  que  la  gestión  de  la  información
corporativa sea más fácil a través de la simplificación del almacenamiento, seguridad, control de versiones,
el encaminamiento de procesos, y la retención. Los beneficios para la organización incluyen la mejora de
la eficiencia, un mejor control y reducción de costos.

3.2.2

 ¿Qué es OnBase Gestor de Contenido Empresarial?

OnBase  es  un  producto  de  gestión  de  contenidos  empresariales  diseñado  para  impulsar  procesos  de
transacción  de  gran  volumen  y  valor.  Coloca  el  contenido  esencial  para  su  empresa  en  una  ubicación
central  y  segura,  procesa  este  contenido  con  gran  rapidez,  trabajando  en  conjunto  con  sus  otras
aplicaciones para luego entregarle la información relevante en el momento indicado, donde se encuentre.
Una  vez  su  información  está  bajo  control,  los  requisitos  legales  de  retención  son  implementados
automáticamente, brindándole una visibilidad total del estado de sus procesos, documentos e información.
Con  OnBase,  las  organizaciones  cumplen  sus  objetivos  corporativos,  imponen  controles  sistémicos
empresariales e implementan la recuperación de datos en casos catastróficos.

Lineamientos para OnBase

8 de 36

3.2.3

 ¿Qué se puede hacer con Onbase?

Onbase  como  gestor  de  contenido  empresarial  es  una  tecnología  que  le  permite  tomar  control  de  la
información importante de su organización, como documentos, correos electrónicos, facturas, contratos y
mucho más. Está diseñado para tener control de diferentes tipos de archivos que soportan los procesos
críticos del negocio, combina el gerenciamiento integrado de documentos, la automatización de procesos
empresariales  y  el  registro  de  acciones  en  una  sola  aplicación.  El  sistema  permite  cargar  y  consultar
información (colaborativa, transaccional y web) en diferentes formatos (pdf, xls, msg, doc, ppt, tiff, entre
otros) y de las siguientes maneras:

•  OnBase Web: Consulta e importar documentos a través del sitio web.

•  Front Office Scanning: Cargue de documentos multi-paginas para realizar procesos de cargue

de documentos a tipos documental que soportan los negocios crediticios de un cliente.

•  DIP  (Document  Import  Process):  Permite  una  carga  masiva  de  documentos  en  formatos

principalmente .tiff

El valor de una solución modular (200 componentes o módulos aproximadamente en total) como OnBase
va más allá de simplemente escanear, almacenar y recuperar documentos. De hecho, si la solución incluye
elementos de cada una de las siguientes seis categorías, usted obtendrá el máximo valor posible:

Captura:  Captura  cualquier  tipo  de  documento  (papel,  electrónico  y  datos)  desde  cualquier  lugar  y  los
clasifica, independientemente del lugar donde se encuentren sus documentos o el formato de los mismos,
OnBase los captura en la ubicación original y los organiza en un solo sistema con una interacción humana
mínima.

Proceso: Revoluciona los procesos, optimizándolos y logrando la eficacia al eliminar la pérdida de tiempo.
Automatiza  las  partes  predecibles  y  repetibles  y  cubre  las  necesidades  de  manejo  de  casos.  Accede  a
documentos de forma instantánea desde cualquier lugar, encuentra los datos o documentos que faltan en
el proceso inmediatamente.

Acceso: Accede a los contenidos fácilmente desde cualquier lugar, de manera  rápida y sencilla. Utilice
software intuitivo o dispositivo móvil para el acceso.

Integración: Permite la integración con otras aplicaciones críticas (ejemplo: SAP, BPM, entre otras), se
pueden realizar vínculos de los documentos y datos dentro de Onbase con las operaciones y actividades
de las otras aplicaciones.

Análisis:  Genera  fácilmente  reportes  para  analizar  el  estado  de  los  procesos  y  la  toma  de  mejores
decisiones. Permite monitorear y reportar la información y actividad dentro de la solución.

Almacenamiento:  Almacena de forma segura y centralizada  el contenido, controla el acceso y permite
beneficiarse  de  la  redundancia  en  línea  (proporciona  una  redundancia  asequible).  Se  debe  realizar  la
automatización de las políticas de gestión de registros.

3.2.4

 ¿Porque se debe usar Onbase como gestor documental?

La mayoría de las compañías determinan que necesitan una solución de gestión de contenido empresarial
después  de  haber  identificado  un  desafío  empresarial  dominante,  que  por  lo  general  incluye  la

Lineamientos para OnBase

9 de 36

administración de mucho papel o información sin estructurar, lo cual causa cuellos de botella a la hora de
tratar  de  procesar,  accesar  o  almacenar  la  información.  Un  simple  ejemplo  podría  ser  el  expediente  de
apertura  de  la  viabilidad  de  un  préstamo  de  vehículo.  Hay  mucho  a  qué  darle  seguimiento  en  ese
expediente. Y si falta un formato, tomará otro montón de tiempo hasta que se pueda dar una respuesta
acertada y oportuna. Este proceso es mucho más fácil con una solución Onbase (ECM).

OnBase es el gestor de contenido empresarial (ECM) seleccionado por el banco de occidente y definido
por lineamiento para el Grupo Aval. Las aplicaciones del banco que gestionan procesos críticos del negocio
deben utilizarlo para la gestión de información, almacenamiento de documentos, correos, facturas al igual
que los ciclos de vida de dicha información.
Debe  ser  utilizado  en  los  siguientes  casos,  que  involucre  procesos  críticos  de  negocio  del  banco  tales
como:

•  Cuando  se  requiera  tomar  el  control  de  la  información  importante  de  su  área  o  proceso  y
automatizarla  de  forma  electrónica  (documentos,  correos  electrónicos,  facturas,  pagares,
contratos, entre otras) permitiendo una administración eficiente, centralizada y controlando el ciclo
de vida de dicha información.

•  Cuando se requiera un ahorro importante en el consumo de papel.

•  Cuando se desea evitar duplicidad de documentos y el uso de versiones no actualizadas.

•  Cuando se requiere optimizar los tiempos de recuperación de información (la eficacia y eficacia de

las búsquedas).

•  Cuando se desea asegurar la perdurabilidad de determinados documentos.

•  Cuando se requiere asegurar evidencia y trazabilidad de la información, además de su reutilización.

•  Cuando se requiere reducir el tiempo para archivar documentos.

•  Cuando se requiere controlar los derechos de visualización, impresión, corrección y distribución de

los documentos.

3.2.5

 Beneficios de una solución OnBase

La  solución  Onbase  como  gestor  de  contenido  empresarial  ofrece  a  una  organización  los  siguientes
beneficios más significativos:

•  Reducción en costos operativos tales como:

o  Elimina los costos de impresión, envío y almacenamiento de papel ya que su contenido es

capturado digitalmente

o  Mejora  la  productividad  al  brindar  acceso  inmediato  al  contenido  y  los  procesos  desde

cualquier lugar, inclusive un dispositivo móvil.

Lineamientos para OnBase

10 de 36

o  Agiliza los procesos al automatizar las decisiones predecibles y disponer de herramientas
útiles para administrar todas las tareas, actividades y módulos de trabajo relacionados, lo
cual le permite mejorar la productividad sin aumentar el personal

•  Mejora del servicio al cliente en los siguientes aspectos:

o  Recupera el tiempo gastado buscando documentos en múltiples ubicaciones y esperando

que los archivos sean recuperados y entregados

o  Le permite a los clientes, socios y empleados completar formularios y realizar solicitudes

en línea.

o  Proporciona visibilidad en tiempo real del estado de solicitudes, transacciones y órdenes.

•  Minimiza riesgos en la administración documental de la siguiente manera:

o  Permite aplicar fácilmente las políticas de seguridad y darle seguimiento al acceso y las

actividades.

o  Facilita reportar y auditar la información que tiene y la que no tiene.

o  Automatiza los requisitos de gestión de registros y retención.

3.2.6  Procesos Soportados en OnBase Actualmente en el Banco de Occidente

En  OnBase  se  encuentra  el  soporte  documental  de  los  procesos  Comerciales,  de  Crédito,  Garantías  y
Desembolsos para:

•  Créditos de Consumo, Vehículos y Vivienda del segmento Personas.

•  Créditos Empresariales del segmento Empresas.

•  Tarjeta de Crédito y Libranza.

•  Transacciones InterAVAL.

Lineamientos para OnBase

11 de 36

4  LINEAMIENTOS

4.1  Lineamientos Generales

•  OnBase es el gestor de contenido empresarial (ECM) definido por lineamiento para el Banco de

Occidente y para las entidades del Grupo AVAL.

Justificación:  Se  debe  dar  cumplimiento  al  lineamiento  de  aplicaciones  e  integración:  OnBase
Gestor de Contenido Empresarial.

•  La  autenticación  y  autorización  del  aplicativo  siempre  debe  ser  realizada  a  través  del  directorio

activo.

Justificación:  Se  debe  dar  cumplimiento  al  lineamiento  de  aplicaciones  e  integración:  Para
autorizar usuarios se debe utilizar el servicio de directorios corporativo basado en Active Directory
que se encuentra publicado en el siguiente enlace:

o  Lineamientos de Usuarios y Accesos

Todas las aplicaciones que precisen de autenticación de usuarios deben validar el ingreso de ese
usuario en el servicio de directorio corporativo de Banco de Occidente.
Nota: es importante aclarar que este lineamiento se debe cumplir para todos los casos incluyendo
usuarios que se conecten desde una red externa al banco (ejemplo: ventas y servicios). Para estos
casos se utilizará una relación de confianza entre los directorios activos.

•  Todo reporte que sea requerido para obtener información de los documentos digitalizados en OnBase
o  informes,  debe  realizarse  en  SAP  Business  Objects  o  Microsoft  Power  BI  cumpliendo  con  el
lineamiento de arquitectura, en ningún caso debe ser usado un componente propio de la aplicación
con  capacidades  de  generación  de  reportes  incorporada  (por  ejemplo:  el  módulo  SQL  Server
Reporting  Services  (SSRS)  que  viene  integrado  a  la  solución  no  debe  ser  utilizado  para  generar
nuevos reportes en este aplicativo).

Figura 1: Creación de Reportes

Justificación:  Se  debe  dar  cumplimiento  al  lineamiento  de  información:  La  creación  de
reportes  se  debe  realizar  únicamente  con  las  herramientas  SAP  Business  Objects  o
Microsoft Power BI dependiendo del objetivo o la necesidad que se desea suplir por medio
de dichos reportes.

4.2  Lineamientos del Sistema

Lineamientos para OnBase

12 de 36

•  Todo  documento  digitalizado  en  OnBase  que  se  representa  mediante  un  tipo  documental,  debe
quedar asociado al proceso o procesos de negocio que lo requiera (ejemplo: la cedula del cliente
como tipo documental debe quedar asociada al proceso o procesos de registro de crédito que se
crearon  para  dicho  cliente,  eso  no  significa  que  debo  digitalizar  la  cedula  por  cada  proceso,  solo
asociarla).

Figura 2: Asociación Tipo Documental Proceso de Negocio

Justificación:  Cada  documento  digitalizado  deberá  ser  usando  por  algún  proceso  de  negocio
(registro  de  créditos,  pago  de  facturas  a  proveedores,  entre  otros),  si  un  documento  es  subido  a
OnBase pero no soporta un proceso de negocio, el documento será eliminado. Esto se debe hacer
para  evitar  almacenar  información  sin  relevancia  que  solo  ocupará  espacio  innecesario  que  se
requiere  para  los  procesos  críticos  de  negocio  del  banco,  también  la  idea  es  tener  una  llave
compuesta  única  que  permita  recuperar  de  manera  eficiente  los  documentos  y  permitir  seguir  la
trazabilidad de los procesos para temas de retención documental.

•  Solo  los  procesos  de  gestión  documental  podrán  apoyarse  en  el  workflow  de  OnBase,  es  decir,
aquellos  procesos  que  manejen  el  ciclo  de  vida  de  los  documentos;  en  ningún  otro  caso  debe
utilizarse el workflow de este aplicativo. Por ejemplo, no debe usarse para temas BPM o procesos de
negocio diferentes a la gestión documental.

Lineamientos para OnBase

13 de 36

Figura 3: Flujo de Trabajo del Ciclo de Vida de los Documentos de Crédito

 Justificación: El módulo workflow de OnBase tiene como objetivo controlar el ciclo de vida de los
documentos digitalizados que son cargados en el aplicativo, por lo tanto debe ser utilizado solo para
cumplir  con  dicho  objetivo  y  no  se  debe  utilizar  para  procesos  distintos  al  ciclo  de  vida  de  una
documento, es decir, que si se requiere controlar el flujo completo de solicitudes de crédito, el proceso
de  quejas  y  reclamos  o  la  gestión  de  contratos  de  proveedores,  se  debe  utilizar  otra  alternativa
(ejemplo: BPM, SAP, etc. Que son herramientas especializadas en el tema de manejo de procesos)
y no el workflow de OnBase. Solo se debe utilizar, por ejemplo, si se requiere controlar el ciclo de
vida del registro de crédito o de los documentos de crédito, entre otros. Adicionalmente debido a los
altos costos en licenciamiento, incluir un proceso de negocio en el workflow de OnBase puede llegar
a ser contraproducente y no tener el mismo rendimiento de hacerlo en una herramienta especializada
para ese fin (manejo de flujos de trabajo para procesos de negocio).

•  Todo tipo documental que requiera fecha de vencimiento, se le debe parametrizar en ONBASE los
días de vigencia. Esta parametrización debe ser realizada por un usuario con perfil administrador.

Figura 4: Fecha Vencimiento Documentos

Justificación: Se pueden presentar problemas cuando el mismo usuario es quien ingresa las fechas
de vencimiento ya que muchas veces se ingresan valores errados o se ingresan fechas que no son
acordes con la fecha de vencimiento del documento, lo cual genera irregularidades. Se requiere tener
un  control  sobre  los  documentos  que  tiene  fecha  de  caducidad  para  su  reutilización  y  uso  en  el
aplicativo, es por eso que se optó por calcular de manera automática la fecha de vencimiento de un
documento  a  partir  de  los  días  de  vigencia  parametrizados  para  el  tipo  documental,  esto  aplica
siempre y cuando se requiera una fecha de vencimiento como es el caso por ejemplo de una carta
laboral.

•  Los  operadores  lógicos  (>,  <,  =,  >=,  <=)  en  las  búsquedas  de  los  documentos  digitalizados  en

OnBase no son permitidos, por tanto, se debe deshabilitar su uso para todas las búsquedas.

Justificación:  Las  búsquedas  deben  ser  realizadas  por  las  palabras  claves,  es  decir,  mediante
valores exactos (ejemplo: la consulta de la solicitud de crédito de un cliente debe ser realizada por el
número de identificación del cliente y por el número de solicitud o radicado). Esto con el fin de evitar
consultas hacia la base de datos ineficientes que puedan afectar el desempeño del sistema en la
recuperación de documentos.

Nota: En el caso de requerirse el uso de algún operador lógico para alguna consulta se debe evaluar
las implicaciones con el grupo experto de OnBase y el grupo de Arquitectura.

•  Las búsquedas en el aplicativo por documento o por consultas personalizadas, deben ser restringidas
(Query Restriction Warnings) de tal manera que se deje como opción para el usuario el ingreso de
alguna de las palabras claves (keywords) o por rango de fecha de creación de los documentos. Si el
usuario no restringe la consulta, esta no se ejecutará. Para ello es necesario configurar en OnBase

Lineamientos para OnBase

14 de 36

consultas con advertencias de cara al usuario que permitan restringir las búsquedas, la restricción
que  se  debe  usar  es  Warm  and  Cancel,  Date  or  Keyword  Required  para  las  consultas  por
documento como se muestra en la siguiente figura.

Figura 5: Advertencias de Restricciones en las Consultas

Justificación: Se deben restringir todas las consultas de tal manera que no se pueda realizar una
consulta total sin sentido de todos los documentos almacenados en el aplicativo. Una consulta sin
ningún filtro podría bloquear el sistema y degradar el rendimiento del aplicativo; por lo tanto, siempre
será necesario realizar algún tipo de filtro para encontrar la información que se requiera, bien sea por
palabras claves (keywords) o por rango de fecha de creación de los documentos (Date).

•  Por cada nuevo negocio (registro de crédito, cuentas por pagar, etc.) que se incluya en el aplicativo,
se  debe  crear  un  grupo  de  disco  diferente  y  se  debe  nombrar  de  acuerdo  con  el  negocio  que
representa  (ejemplo:  el  grupo  de  disco  de  pago  de  facturas  a  proveedores  se  podría  denominar:
Cuentas por Pagar a Proveedores), también es necesario asignarle una volumetría de acuerdo al
dimensionamiento calculado.

Figura 6: Creación de Grupos de Disco

Lineamientos para OnBase

15 de 36

Justificación: Es necesario por cada negocio asignar un grupo de disco distinto para segmentar los
negocios y para que la búsqueda de la información se realice de manera más eficiente y efectiva,
debido a que siempre debe buscar en el mismo grupo de disco.

•  Todo tipo documental deberá ser asociado a un grupo de tipos documentales y a un grupo de disco
que permite el almacenamiento de la información en el servidor de archivos. Adicionalmente cada
tipo documental que se cree en el aplicativo debe ir acompañado de unas palabras claves (keywords)
que permitan su identificación y una recuperación rápida de la información al momento de realizar
consultas, también es importante que las palabras claves queden asociadas a un grupo de palabras
claves (keywordTypeGroup) ya que estos grupos permitirán crear una llave única compuesta para
los registros documentales lo cual facilita las búsquedas.

Figura7: Modelo Documental

Justificación:  El  hecho  de  asociar  un  tipo  documental  a  un  grupo  de  tipo  documental  permite
segmentar la información y darle un orden lógico, de igual manera al ubicarla en un grupo de disco
determinado  permite  conocer  de  antemano  donde  se  encuentra  almacenada  dicha  información
(manejarla en clúster). A través del grupo de palabras claves (llave compuesta) y las palabras claves
se  hace  único  un  registro  documental  y  es  más  simple  para  el  sistema  su  almacenamiento  al
momento  de  la  creación  y  recuperación  de  la  información,  de  esta  manera  se  pueden  realizar
búsquedas más eficientes y efectivas.

•  En el aplicativo OnBase no se deben crear usuarios y no deben ser asociados a grupos de usuarios
directamente. Los usuarios deben ser creados y asociados a grupos de seguridad en el Directorio
Activo, es decir, que el encargado de administrar los usuarios y las asociaciones debe ser únicamente
el Directorio Activo del banco.

Lineamientos para OnBase

16 de 36

Figura 8: Asociar Usuarios a Grupos de Seguridad en el Directorio Activo (DA)

La opción del configurador Active Directory Group Mapping permite realizar las siguientes tareas
en la aplicación para poder soportar este lineamiento.

o  Mapear  los  grupos  de  usuarios  configurados  en  OnBase  vs  los  configurados  en  el
Directorio Activo del banco. Para este caso el mapeo debe realizarse uno a uno, es decir,
que  cada  grupo  de  usuarios  en  el  directorio  activo  debe  tener  su  equivalente  en  la
aplicación de OnBase y es obligatorio que ambos grupos tengan exactamente el mismo
nombre.

Figura 9: Mapeo Grupos de Usuarios de OnBase al Directorio Activo

El  mapeo  debe  ser  realizado  por  medio  de  la  opción  de  auto-configuración  usando  la
relación de nombres de grupos (Auto-Configure Using Matching Group Names).

Figura 10: Relación de Nombres de Grupo entre el Directorio Activo y OnBase

Lineamientos para OnBase

17 de 36

o  Replicar los usuarios creados en el directorio activo de manera automática para que sean
creados en OnBase con el mismo nombre de usuario de red, cuando estos se asocien a
alguno  de  los  grupos  de  seguridad  mapeados  en  el  directorio  activo,  el  atributo  del  DA
usado para crear el nombre de usuario en OnBase se denomina  sAMAccountName, el
cual es el atributo UserID de Windows.  En el sistema OnBase también quedará asociado
al  usuario  el  grupo  de  usuario  que  se  le  asignó  en  el  DA,  de  forma  automática.  Es
importante  dejar  las  opciones  necesarias  seleccionadas  en  la  herramienta  de  mapeo
(validar con el proveedor para versión utilizada) para que el sistema al retirar un usuario
de un grupo de seguridad en el directorio activo también sea retirado en OnBase de dicho
grupo y así permitir una sincronización entre ambos.

 Justificación:  El  Directorio  Activo  debe  ser  el  encargado  de  administrar  los  usuarios,  las
credenciales y el acceso al recurso OnBase, por lo tanto, los usuarios siempre deben crearse a través
de  esta  herramienta  como  usuarios  de  red  y  mapearse  como  usuarios  al  aplicativo  OnBase,  por
lineamiento  este  debe  ser  el  comportamiento;  no  es  válido  crear  usuarios  directamente  en  la
aplicación ya que iría en contra de la regla. Cuando se integre la aplicación con IDM, la creación de
los usuarios en el directorio activo se realizará de manera automática, al igual que la asociación con
los grupos de seguridad, es decir, las tareas manuales que se deben realizar en el directorio activo
pasaran a ser gestionadas por IDM.

•  Los privilegios seguirán siendo administrados por la aplicación a través de los grupos de usuarios,
es decir, que las opciones y funcionalidades a las que se tiene acceso seguirán siendo administradas
en OnBase mediante la relación de grupos de seguridad y opciones ofrecidas por la aplicación.

Figura 11: Privilegios y Grupos de Usuarios (Roles)

Justificación: El encargado de administrar los privilegios de las opciones y funcionalidades debe ser
la misma aplicación que los provee para este caso, por tanto, la única forma de asignar permisos es
a través de grupos de usuarios como se muestra en la gráfica superior, como se puede observar a
un grupo de seguridad se le pueden asociar varias opciones y privilegios, esta asignación debe ser
realizada y administrada en el aplicativo OnBase.

•  Las licencias nombradas para los usuarios solo podrán ser asignadas en OnBase a pesar de que los

usuarios no puedan ser creados directamente en el aplicativo.

Lineamientos para OnBase

18 de 36

Figura 12: Licencias

Justificación: Por restricción de la aplicación las licencias nombradas solo pueden ser asignadas
directamente a través del front del aplicativo, adicionalmente no sería posible asignarlas a través del
directorio activo ya que se debe realizar un análisis para saber si el usuario requiere o no una licencia
nombrada y en caso de no contar con la misma debe ser comprada (esta tarea no es posible realizarla
a través de reglas de manera automática cuando se realice la integración con el proyecto IDM). Por
lo general y de acuerdo con la experiencia, las personas que requieren utilizar OnBase por más de
4 horas y cuyo proceso es crítico como es el caso de los digitalizadores, deben tener una licencia
nombrada y no concurrente, que es la licencia asignada por defecto.

•  No deben existir usuarios genéricos en el aplicativo, es decir, no debe existir un usuario que pueda

ser usado por varias personas para el ingreso a la aplicación, esta práctica está prohibida.

Justificación: Como política de seguridad de la información no deben existir usuarios genéricos en
las aplicaciones, el hecho de que existan usuarios genéricos incrementa las probabilidades de fraude
y genera problemas de seguridad ya que no es posible tener una trazabilidad en los logs y es casi
imposible saber quién fue el responsable.

•  Los  parámetros  técnicos  generales  aplicados  para  la  digitalización  de  documentos  deben  ser  los

siguientes:

o  Resolución: De 200 a 300 dpi (puntos por pulgada).
o  Profundidad de bits: Blanco y negro (bitonal).
o  Formato: TIFF o PDF
o  Peso: Máximo 400kb

Justificación: Los parámetros definidos en la parte superior son fruto de la experiencia por años en
la implementación de OnBase en diversas empresas por parte del fabricante Hyland, el formato tiff
permite  almacenar  documentos  digitales  en  alta  calidad,  debido  a  su  eficacia  con  imágenes  a
grandes  resoluciones;  utiliza  la  compresión  LZW  (Lempel-Ziv-Welch).  El  formato  PDF  también  es
permitido, siempre y cuando se valide el almacenamiento que ocuparán los documentos, para evitar
problemas en este sentido.

Nota:  Los  parámetros  técnicos  para  la  digitalización  de  documentos  con  gráficas  de  alta  calidad,
manuscritos, fotografías, documentos cartográficos u otros fabricados con materiales especiales, se
evalúan por separado con el grupo experto de OnBase y el equipo de Arquitectura teniendo en cuenta
las necesidades propias de consulta y conservación de los mismos en cada caso.

•  Los navegadores soportados por la solución OnBase son los siguientes:

Lineamientos para OnBase

19 de 36

Internet Explorer (IE) 8, 9

o
o  Firefox v 17

Figura 13: Exploradores

Sin  embargo,  se  debe  consultar  en  los  lineamientos  generales  de  arquitectura  cuales  son  los
navegadores  permitidos  en  el  banco  (por  lineamiento  Aval  debe  ser  Chrome  en  sus  últimas
versiones).

5  RECOMENDACIONES

•  No es recomendable crear scripts en los flujos de trabajo (WF), en su lugar se recomienda construir
reglas y acciones propias del WorkFlow de OnBase. Solo se crearán scripts en los casos en los
que la funcionalidad propia del flujo de trabajo de OnBase no pueda realizar las actividades que se
requieren para satisfacer determinada necesidad.

•  No  se  recomienda  usar  WebLogic  embebiendo  un  Servidor  LPAD  para  alta  disponibilidad,  se
recomienda usar un Servidor de Directorio Comercial como por ejemplo Oracle Internet Directory
(OID) o third-part directory server.

•  No existen políticas de retención de documentos actualmente, se deben crear para garantizar la
depuración de documentos (ejemplo: depurar todas las solicitudes que fueron creadas de manera
incorrecta, las que tienen demasiado tiempo en el sistema y ya no son consultadas, las que están
desistidas, etc).

•  Se  recomienda  adicionar  el  campo  estado  como  un  atributo  de  la  creación  de  los  registros  de
crédito para tener una trazabilidad de los procesos y poder depurar la información de las solicitudes
cuando ya no se requiera su almacenamiento en OnBase, para este punto es importante que los
procesos  que  generan  las  solicitudes  le  notifiquen  a  OnBase  si  hay  cambios  que  requieran  no
almacenar  más  la  información,  como  por  ejemplo  una  solicitud  que  se  creó  pero  finalmente  no
prosperó  (se  desistió),  se  creó  con  información  errada  en  el  registro  de  crédito  y  debe  crearse
nuevamente; estos son algunos ejemplos de solicitudes que deberían ser eliminadas de manera
lógica del sistema y posteriormente depuradas.

•  Evitar el ingreso de información manual, esa información debe ser suministrada directamente de
las demás aplicaciones que se integren con OnBase. Se deben crear mecanismo que permitan
tener  la  información  completa  que  requiere  OnBase  al  momento  de  digitalizar  e  indexar
documentos.

•  Se deben crear políticas para reutilizar la información que se sube al sistema, es decir, que los
registros deben ser únicos y para poder garantizar esto, es necesarios usar los grupos de tipos de
palabras claves para crear llaves compuestas.

•  Los  desarrollos  personalizados  deben  ser  evitados  en  lo  posible,  solo  cuando  el  sistema  tenga
limitaciones  justificadas  para  no  poder  llevar  a  cabo  el  cumplimiento  de  una  funcionalidad  o
requerimiento  solicitado,  se  tendrá  que  recurrir  a  este  último  recurso.  Los  desarrollos
personalizados deben ser realizado en Visual Basic (VB) por medio del componente de integración
Integration Toolkit.

Lineamientos para OnBase

20 de 36

•  Los usuarios que requieran permanecer en el sistema por un tiempo igual o mayor a 4 horas y que
sus labores incluyan procesos críticos del negocio (ejemplo: los digitalizadores) se recomienda que
tengan una licencia nombrada, para los usuarios que ingresan esporádicamente y solo requieren
permanecer  en  el  sistema  menos  de  cuatro  horas  deberían  tener  licencia  concurrente  (según
estado del arte el reúso de una licencia concurrente debe estar en la relación 3 a 1, es decir, por
cada tres usuarios debería existir una licencia concurrente).

•  Se recomienda que en los proyectos de mejoramiento continuo se hagan los ajustes necesarios
para cumplir con las políticas, estándares y recomendaciones plasmadas en este documento, ya
que el presente documento empieza a regir a partir de su publicación.

•  Es  importante  resolver  con  el  proveedor  los  temas  que  generan  mucha  manualidad  y  que
ocasionan impactos altos, como la creación de archivos xml customizados o personalizados para
el Front Office Scanning que se ha tenido que construir para que los usuarios de una unidad de
negocio o banca solo puedan visualizar los documentos que les compete. Debería existir un solo
xml que le permita filtrar al usuario por la información que requiere y no múltiples archivos xml que
hacen el proceso complejo y difícil de mantener, además de generar inconvenientes cuando un
usuario debe trabajar con más de un perfil, es decir, usuarios que deben trabajar temas de la banca
personal  y  de  vehículos  actualmente  no  pueden  dadas  las  configuraciones  y  es  necesario  el
intercambio de archivos xml para poder hacerlo. Se debe simplificar el uso y administración de los
archivos xml. (Esta opción para FOS ya fue validada con el fabricante de la herramienta y no es
viable. Para el caso de los tipos documentales debe tener un id y un nombre, no es posible solo
manejarlo con id)

6  ESTÁNDARES DE NOMBRAMIENTO DE OBJETOS Y RECURSOS

A continuación, se presenta los estándares de nombramiento de los objetos involucrados en los procesos
implementados en esta herramienta:

6.1  Lineamientos Generales

•  El nombre de los objetos y recursos está limitado técnicamente a 128 caracteres, sin embargo lo

ideal es que los nombres no superen 40 caracteres por temas de visualización.

•  No se deben utilizar tildes o caracteres especiales en el nombramiento de objetos y recursos.

•  Usar nombres cortos pero significativos (40 caracteres máximo).

•  Se permite usar espacios en blanco de acuerdo al estándar definido para cada objeto o recurso.

Lineamientos para OnBase

21 de 36

6.2  Objetos y Recursos

Nombre

Descripción del Estándar de Nombramiento

Identificador  Cuenta
Usuario
(Users Account)

que
Consideramos
esta  parte  sobra  ya
que
la  creación  de
Usuarios  en  OnBase
hace
se
automáticamente  con
una
replicación  de
Directorio  Activo  y  va
con el mismo nombre.
No  se  realiza  creación
manual.

El  estándar  de  nombramiento  de  la  cuenta  de  usuario  debe      ser  igual  al
nombramiento de los usuarios de red en el directorio activo tal como lo define
el Modelo de gobierno de seguridad para la administración de usuarios
y  accesos.  Este  modelo  es  un  documento  que  contiene  las  políticas,
premisas, funciones y procedimientos que rigen la administración del ciclo de
vida de las identidades en el Banco de Occidente.
Creación del identificador de usuario.
Banco  de  Occidente.  (2011).  Modelo  de  gobierno  de  seguridad  para  la
administración  de  usuarios  y  accesos  [en  línea].  [Cali,  Valle  del  Cauca],
Colombia.  “Políticas  de  acceso,  autenticación  y  autorización”,  Capitulo  4,
subcapítulo 4.2, numeral 6. Disponible en la wiki:
Modelo  de  gobierno  de  seguridad  para  la  administración  de  usuarios  y
accesos

El  valor  del  atributo  identificador  de  cuenta  de  usuario  en  el  banco  puede
alcanzar una longitud de hasta 20 caracteres, tamaño que debe ser soportado
por el Directorio Activo y debe estar acorde al lineamiento definido para IDM.

Grupos de Usuarios
(Profiles)

El estándar de nombramiento para los  grupos de usuarios en OnBase debe
ser el siguiente:
BOCC_[Código aplicación]_[Ambiente]_[Nombre o consecutivo]

BOCC: Siglas de Banco de Occidente, manejo y facilidad en la ubicación e
identificación  de  los  grupos  del  Banco  de  Occidente  frente  a  las  demás
entidades de grupo AVAL.

[Código  de  la  aplicación]:  Código  de  la  aplicación  según  el  documento
publicado  por  Arquitectura  en  el  servidor  Wiki,
“TI-Directorio  de
Aplicaciones.xls” lo puede consultar aquí.

[Ambiente]: Hace referencia al tipo de escenario en el cual operará un acceso
a nombrar, los posibles valores son:

P: Acceso relacionado con ambientes de Producción.
T: Acceso relacionado con ambientes de Test o Pruebas.
D: Acceso relacionado con ambientes de Desarrollo.

[Nombre  o  consecutivo]:  esta  parte  del  nombramiento  es  propia  de  la
aplicación  y  debe  ser  realizada  de  la  siguiente  manera  para  los  grupos  de
usuarios:

[Iniciales del nombre de la banca] [Área o proceso]. Si el grupo de usuarios
no es propio para una banca no será necesario colocar las iniciales del nombre
de la banca.

[Iniciales del nombre de  la banca]:  Hace referencia a la banca dueña del
grupo de usuarios en OnBase.

BE: Banca Empresarial.
BP: Banca Personal.

Lineamientos para OnBase

22 de 36

BV: Banca Vehículos.

Por tanto, el estándar de nombramiento debe quedar de la siguiente manera:

BOCC_[Código aplicación]_[Ambiente]_[Iniciales del nombre de la
banca] [área o proceso]

Ejemplos
nombramiento:
BOCC_088_T_BE CREDITO, BOCC_088_D_BE CREDITO.

BOCC_088_P_BE

de

CREDITO,

Para mayor detalle del estándar puede  descargar el archivo aquí.

Nota: La longitud máxima permitida es 128 caracteres, pero en lo posible debe
ser menor o igual a 40 caracteres.

Grupos de Disco

(DiskGroup)

Se  debe  nombrar  el  grupo  de  disco  acorde  con  el  proceso  de  negocio  y  la
información que va a almacenar, la idea es que un grupo de disco almacene
solo la información de un proceso de negocio determinado, por  ejemplo, los
registros de créditos, las cuentas por pagar a proveedores, entre otros.

El estándar de nombramiento para los grupos de disco es el siguiente:

 [Nombre proceso de negocio]

[Nombre proceso de negocio]: Este nombre debe ser acorde con el proceso
de negocio soportado.

Ejemplos: Cuentas por Pagar a Proveedores, Registros de Credito, etc.

Nota: La longitud máxima permitida es 128 caracteres, pero en lo posible debe
ser menor o igual a 40 caracteres.

Se debe definir un nombre acorde a la agrupación de tipos documentales, es
decir, dependiendo de la información a agrupar se debe definir el nombre.

Ejemplo:  Si  los  tipos  documentales  agrupar  son:  Estados  Financieros,
Declaración de Renta, Composición Accionaria.

Lo más seguro es que el grupo se debe llamar Información Financiera.
El  estándar  de  nombramiento  para  los  Grupo  de  Tipos  Documentales  debe
ser el siguiente:

[Nombre de grupo acorde a la información agrupada]

[Nombre de grupo acorde a la información agrupada]: Este nombre debe
estar acorde con la información que agrupa de los tipos documentales.

Ejemplos  de  Nombres:  Información  Financiera,  Documentacion  Juridica,
Garantias, Correspondencia.

Nota: La longitud máxima permitida es 128 caracteres, pero en lo posible debe
ser menor o igual a 40 caracteres.
El estándar de nombramiento para los tipos documentales es el siguiente:

[Nombre tipo documental]

de

Grupos
Documentales
(DocumentTypeGroup)

Tipos

Tipo Documental
(DocumentType)

Lineamientos para OnBase

23 de 36

Grupo  de  Tipos  de
Palabras Claves
(keywordsTypeGroup)

[Nombre tipo documental]: Se debe definir un nombre acorde al documento
que  se  va  a  almacenar  en  OnBase,  por  ejemplo:  Carta  Laboral,  Impuesto
Predial, Documento de Identificación, entre otras.

Ejemplos  de  nombramiento:  Impuesto  Predial,  Certificacion  Garantias,
Poliza del Seguro Colectiva, Correspondencia Gerente de Oficina.

Nota: La longitud máxima permitida es 128 caracteres, pero en lo posible debe
ser menor o igual a 40 caracteres.

El estándar de nombramiento para los grupos de tipos de palabras claves es
el siguiente:
 [Nombre grupo de tipos de palabras claves]
 [Nombre  grupo  de  tipos  de  palabras  claves]:  Este  nombre  debe  estar
acorde con la información que agrupa de las palabras claves y el significado
de agrupar dichas palabras, por ejemplo: para el caso del registro de crédito
se requiere tener una llave compuesta que permite identificar un registro de
manera  única,  el  número  de  solicitud  o  radicado  y  el  tipo  de  banca  son  las
palabras claves para identificar la información de la solicitud, es decir, que
el nombre resaltado en negrita debería ser el nombre como se denomina el
grupo de tipo de palabras claves.
Ejemplos: Informacion Solicitud, Informacion Documental, etc.
Nota: La longitud máxima permitida es 128 caracteres, pero en lo posible debe
ser menor o igual a 40 caracteres.

Palabras
(keywords)

Claves

El estándar de nombramiento para las palabras claves es el siguiente:
[Nombre grupo de tipos de palabras claves]

[Nombre grupo de tipos  de palabras  claves]:  Se  debe definir un nombre
acorde a la palabra clave o atributo del tipo documental que se va almacenar
en OnBase, por ejemplo: No solicitud, Tipo Banca, Tipo Documental, Fecha
Vencimiento, entre otras.

Ejemplos:  No  solicitud,  Tipo  Banca,  Tipo  Documental,  Fecha  Vencimiento,
etc.

Nota: La longitud máxima permitida es 128 caracteres, pero en lo posible debe
ser menor o igual a 40 caracteres.

Autoname

XML

El estándar de nombramiento para Autoname es el siguiente:
%<TipoDocumento>  -  ID:  %<TipoId>  %<NumId>  -  <parámetro>:  %
palabra clave (keywords) - <parámetro>: % palabra clave (keywords) …
Ejemplo: Seguro Desempleo – ID: CC 29876680 – No Solicitud: 626992
El estándar de nombramiento para los XML es el siguiente:
Para el Unity Client (AppEnabler):
[APP][Iniciales
nombre
negocio][Version].xml

unidad

banca

del

de

de

la

o

[APP]: prefijo con las iniciales de AppEnabler.

Lineamientos para OnBase

24 de 36

[Iniciales del nombre de la banca o  unidad de negocio]:  Acrónimo de la
Banca o Iniciales de la unidad de negocio, ejemplo: BE: Banca Empresarial,
BP:  Banca  Personal,  BV:  Banca  Vehículos,  SAC:  Servicio  al  Cliente,  CDC:
Control de Crédito, entre otros.
[Versión]: Versión del archivo xml en OnBase.

Ejemplo: APPBP120.xml, APPSAC12.xml
Para el FOS (Front Office Scanning):
[FOS][Iniciales
negocio][Version].xml

nombre

del

de

la

banca

o

unidad

de

[FOS]: prefijo con las iniciales de Front Office Scanning.
[Iniciales del nombre de la banca o unidad de negocio]:  Acrónimo de la
Banca o Iniciales de la unidad de negocio, ejemplo: BE: Banca Empresarial,
BP:  Banca  Personal,  BV:  Banca  Vehículos,  SAC:  Servicio  al  Cliente,  CDC:
Control de Crédito, entre otros.

[Versión]: Versión del archivo xml en OnBase.

Componente Workflow
(WF)

Ejemplo: FOSBP120.xml, FOSSAC11.xml
El estándar de nombramiento para los componentes workflow es el siguiente:
[Nombre descriptivo del flujo]

[Nombre descriptivo del flujo]: nombre descriptivo del flujo de trabajo.
Ejemplo: Documentos de Crédito, Registro de Crédito, etc.

Componente
Form (UF)

Unity

El estándar de nombramiento para los componentes unity form es el siguiente:
[Nombre descriptivo del formulario]: nombre descriptivo del formulario.

Ejemplo: Documentos de Crédito, Registro de Crédito Único, etc.

7  MEJORES PRÁCTICAS

7.1  Procesos de Tuning (Process Tuning)

Los  procesos  de  tuning  u  optimización  reducen  el  número  de  llamados  a  la  base  de  datos  durante  el
procesamiento - esto es válido para automatización de procesos e imágenes de alta velocidad. Lograr un
mayor  rendimiento  para  los  procesos  de  entrada  de  gran  volumen  se  puede  hacer  siguiendo  estas
configuraciones.

Chequear  o  seleccionar  la  opción  “Lock  Disk  Group  During  Processing”,  permite  en  los  procesos  batch
acceder solo a la base de datos al inicio y al final del trabajo. Vamos a evaluar esta parte.

Lineamientos para OnBase

25 de 36

Figura 14: Procesos de Optimización

Lo recomendado  es aplicar los siguientes valores  en cada una  de las opciones como se muestra en  la
figura  de la parte  inferior, las primeras tres opciones  que se parametrizaron con el valor 10, eliminan la
necesidad  de  acceder  a  la  base  de  datos  por  cada  documento  para  generar  un  identificador  único  y
permiten  reducir  las  llamadas  a  la  base  de  datos  y  aumentar  la  capacidad  general  del  sistema;  la
parametrización del campo “Status Windows Update Interval” en 100, mejora en gran medida el rendimiento
global de procesamiento.

7.2  Desactivar la lista de renovación programada (Disable Timed Refresh List)

Limitar  la  cantidad  de  veces  que  una  lista  de  resultados  es  actualizada  reducirá  el  número  total  de
peticiones del sistema.

Lineamientos para OnBase

26 de 36

Para desactivar el temporizador de la actualización de la lista de documentos seleccionar la opción “Disable
Document List Refresh” como se muestra a continuación.

Figura 15: Desactivar Listas de Renovación Programada

7.3  Colas de flujo de trabajo para Holding (Workflow Queues for Holding)

Nunca usar colas de flujo de trabajo para holding, el mantenimiento de un gran número de documentos en
una cola no proporciona valor y toma una cantidad excesiva de tiempo para desplegar el flujo que no está
diseñado para ser un repositorio de documentos (flujos de trabajo con documentos colgados de más de 30
días). Los documentos en el flujo de trabajo deben alcanzar idealmente alguna resolución de decisiones y
ser eliminado del ciclo de vida. Estamos de acuerdo con la definición, sin  embargo, para los proceso de
crédito se hace obligatorio usar las colas de trabajo para holding ya que de no tenerlas, la documentación
incompleta  se  borraría  de  inmediato,  quitando  al  usuario  la  oportunidad  de  complementar  documentos
faltantes en un proceso de crédito.

Lineamientos para OnBase

27 de 36

7.4  Configurar Consultas con Alertas (Configure Query Warnings)

Figura 16: Colas de Flujo de Trabajo para Holding

Las advertencias en las consultas aseguran que los usuarios no estén enviando peticiones al sistema y
gastando  tiempo  adicional  ordenando  una  gran  cantidad  de  documentos  para  encontrar  lo  que  no
requieren. Las advertencias de las consultas con restricciones deben ser configuradas generalmente para
la recuperación de tipos de documentos. Por ejemplo, se puede configurar una advertencia en una consulta
que tenga como restricción siempre buscar por palabras claves y por un rango de fechas. El sistema lanza
una advertencia al usuario avisándole que tomará mucho tiempo realizar la consulta si no se adicionan los
filtros correspondientes.

A continuación, se muestra un ejemplo para la consulta del tipo documental orden de compra, a la que se
le configura una alerta a mostrar en el momento de realizar la consulta.

Lineamientos para OnBase

28 de 36

Figura 17: Configurar Consultas con Alertas

7.5  Mantenimiento para depurar documentos (Purging Document Maintenance)

El  mantenimiento  para  depurar  documentos  regularmente  es  útil  para  un  mantenimiento  eficiente  del
sistema Onbase. En el mantenimiento de documentos se desplegarán todos los documentos que han sido
eliminados en el sistema. Los usuarios de manera independiente pueden ver todos los documentos que
han eliminado buscando la papelera de reciclaje en el cliente.

A continuación, se muestra un ejemplo de cómo realizar la depuración de documentos de manera manual.

Lineamientos para OnBase

29 de 36

7.6  En lo posible no utilizar scripts en los flujos de trabajo (WorkFlow)

Figura 18: Depuración de Documentos

Lineamientos para OnBase

30 de 36

Una buena práctica es evitar a toda costa la creación de scripts en los flujos de trabajo de la herramienta.
Estos scripts crean personalizaciones que dificultan poder actualizar la versión de OnBase y adicionalmente
recargan los procesos haciéndolos más complejos y deteriorando el rendimiento en términos generales.

8  MECANISMOS DE INTEGRACIÓN

8.1

Integraciones en Línea

Las integraciones de las diferentes aplicaciones con OnBase se deberán hacer a través de servicios web
y  (AppEnabler).  La  integración  con  el  App  Enabler  permite  la  búsqueda  de  documentos,  su  indexación
(cambio  de  palabras  claves),  imprimir  o  guardar  dependiendo  de  los  privilegios  que  tenga  el  usuario  a
través de una interfaz que se despliega en la aplicación que lo integra.
Todos  los  servicios  web  expuesto  en  OnBase  y  que  sean  requeridos  por  otras  aplicaciones,  como  por
ejemplo  BPM,  WF  jurídico,  entre  otras.  Deben  quedar  expuestos  en  el  bus  de  servicios  (ESB)  usando
protocolo  seguro  https  (certificados  digitales,  TLS)  siempre  y  cuando  se  realicen  procesos  de
transformación  u  homologación,  de  lo  contrario  puede  ser  consumido  directamente  cumpliendo  con  las
políticas de seguridad. Si el servicio lo requiere consumir un proceso desde una red externa debe pasar
por el Datapower Externo, si se requiere consumir desde la red interna debe pasar por el Datapower Interno.
El nombramiento de servicios nuevos propios en OnBase debe ser revisado con el grupo de arquitectura,
si estos pasan por el ESB o Datapower se debe revisar en COE (Comité de Excelencia).

Figura 19: Integrar Aplicaciones con OnBase

Si un servicio expuesto en OnBase se requiere consumir desde una red externa, debe ser expuesto en un
servidor web que esté protegido por un firewall de aplicación (WAF), si por limitaciones de la arquitectura
o costos no es posible tener un servidor web, se debe hacer uso del firewall de aplicación (WAF) que debe
estar alojado en la DMZ externa, si existe una VPN o canal dedicado con la red externa; se puede hacer
uso de  un firewall de  aplicación  o proxy reverso alojado  en la DMZ externa. Esto se debe realizar  para
garantizar el cumplimiento del lineamiento general de Seguridad en Aplicaciones Web con Acceso desde
una Red Externa que se encuentra publicado en el siguiente enlace:

Lineamientos para OnBase

31 de 36

o  Lineamiento de seguridad

Nota: la digitalización de documentos multi-página se debe realizar a través de la integración de OnBase
con Front Office Scanning (FOS).

8.2

Integraciones en Batch

El cargue masivo de documentos de formatos livianos (tiff) en OnBase se debe realizar a través de procesos
DIP (Document Import Process), que es el módulo de Procesos de importación de documentos.

Figura 20: Procesos de Importación de Documentos

8.3

Integraciones por medio de Unity Forms

Unity Forms es una herramienta de diseño y publicación de formularios digitales para OnBase. Unity Forms
permite  crear  formularios  para  capturar,  cargar  imágenes  y  realizar  composición  de  documentos,  entre
otras funcionalidades.
La aplicación Siebel CRM utiliza Unity Forms para realizar registro documental del cliente.

9  COMPONENTES DE SEGURIDAD

9.1  Autenticación y Autorización de Usuarios

Lineamientos para OnBase

32 de 36
