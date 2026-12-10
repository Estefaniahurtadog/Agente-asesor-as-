> Convertido automaticamente. Revisar tablas y diagramas antes de usar.
> Origen: Guía de integración - OnbaseAPI.docx
> Fecha del original: 2026-12-01
> Fecha de conversion: 2026-12-10

**Tabla de contenido**

Guía de integración

Integración con OnBase

Puntos de salida de OnBase

API de OnBase

Tipos de API

API compatibles

Descripción general de la API de Unity

Aprovechando la API de Unity

API de cliente OnBase

API de automatización de cliente OnBase

API de WorkView y composición de documentos

Licencia de las API de OnBase

Descripción general de las licencias API

Tipos de licencia

Licencia del kit de herramientas de integración de Unity

Licencia API de automatización de Unity

Licencia de medidor de consultas

Licencia de cliente de usuario designado

Licencia de cliente simultáneo

Licencia de archivo (extensión)

Elección de un sistema de licencias

Gestión de sesiones

Servicios por Servidor

URL acceso a University y a la comunidad de Hyland

**Guía de integración**

**Integración con OnBase**

Cuando los módulos OnBase listos para usar no pueden proporcionar la funcionalidad necesaria para un problema comercial, puede ser el momento de investigar el uso de las API y los puntos de salida de OnBase. Las API y los puntos de salida proporcionan la base para integrar OnBase con otras aplicaciones. El uso de estas funciones amplía su aplicación empresarial a una amplia gama de posibilidades de integración y personalización. Con una pequeña cantidad de código en el lugar correcto, es posible integrarlo con aplicaciones de terceros o automatizar tareas que de otro modo serían tediosas y consumirían mucho tiempo.

La intención de Hyland es proporcionar las herramientas necesarias para capacitar a un desarrollador para desarrollar una solución API estable y optimizada. Sin embargo, existen algunos requisitos que deben cumplirse para poder utilizar esta funcionalidad adicional. Será responsabilidad del desarrollador mantener un conocimiento práctico de todas las API de OnBase y mantener un estado de certificación para poder recibir documentación y soporte. Hyland ofrece un equipo de soporte dedicado para las API. Hyland se compromete a ayudar a sus socios y a su base de clientes cuando sea necesario desarrollar soluciones API brindándoles soporte técnico para solucionar problemas de defectos de las API de OnBase. Hyland también proporciona servicios contratados para cualquier nivel de asistencia para el desarrollo de proyectos que se desee.

¿Qué es entonces un punto de salida? ¿Qué es una API?

**Puntos de salida de OnBase**

Los puntos de salida de OnBase son lugares distintos dentro de la funcionalidad de un módulo de OnBase que permiten la ejecución de código personalizado. Desde la perspectiva del usuario, el código se ejecuta sin problemas en segundo plano y es posible que el usuario no sea consciente de la existencia del código personalizado. El código personalizado en sí puede ser un script VB, Unity Script o un script SQL, dependiendo de cómo se ejecutará el código personalizado. Por lo tanto, el punto de salida utilizado ayudará a dictar el tipo de código que se puede escribir para su ejecución en ese punto de salida específico.

**Ejemplo:** la empresa ABC tiene una base de datos externa que contiene valores de palabras clave que deben agregarse a un documento. Actualmente, cuando los documentos se ingresan en OnBase, se indexan con la palabra clave principal del número de pedido. Según el número de pedido, a ABC le gustaría consultar la base de datos externa y obtener los valores de la palabra clave secundaria. Usted diseña una solución utilizando el enlace de Autocompletar externo, donde ahora puede decidir escribir la consulta en el otro sistema como un script VB, un script Unity o un script SQL, ya que ambos son aceptados por los conjuntos de autocompletar externos.

**API de OnBase**

OnBase ofrece un conjunto de API o interfaces de programación de aplicaciones para permitir al desarrollador conectarse a la funcionalidad de OnBase desde la comodidad de su propio código personalizado. Este código personalizado puede residir dentro de un script configurado en OnBase o en otra aplicación escrita completamente separada de OnBase. En cualquier caso, es responsabilidad del desarrollador elegir la API correcta para la solución, así como el modelo de licencia correcto para la solución.

El siguiente cuadro muestra la arquitectura y dónde encajan las diferentes API y las licencias que requeriría cada tipo de usuario *(ver diagrama de arquitectura en el documento original)*.

**Tipos de API**

**API compatibles**

Actualmente, las siguientes API son compatibles con OnBase:

API de unidad (Unity API)

API de cliente OnBase

Secuencias de comandos OnBase VB

API de vista de trabajo (WorkView API)

API de composición de documentos

**Descripción general de la API de Unity**

Unity API es un modelo de programación orientado a objetos que se comunica a través de un servicio web .NET que se puede utilizar para integrarse con aplicaciones a través de Internet. Actualmente, se proporcionan bibliotecas .NET Client y Java para las versiones 13 o superiores. La API de Unity está diseñada para consolidar el desarrollo de API en un único modelo unificado. Los desarrolladores pueden utilizar esta API para integrar aplicaciones externas (locales o remotas) con OnBase o para ampliar la funcionalidad de OnBase mediante scripts de automatización.

**Aprovechando la API de Unity**

Unity API admite el desarrollo de scripts y programas de integración en lenguajes de programación administrados. Se admite el desarrollo de Microsoft .NET (C# o VB.NET) y Java a partir de la versión 13 o superior.

El desarrollo de scripts de Unity se puede realizar en el Editor de scripts de OnBase o externamente a OnBase. De cualquier manera, los desarrolladores pueden beneficiarse del autocompletado inteligente y del código fuertemente tipado, que ayudan a reducir los errores en tiempo de ejecución. En el caso de aplicaciones, el desarrollo de dichas aplicaciones será externo al OnBase Script Editor y se realizará en un entorno familiar para el desarrollador.

**Características:**

Muchos elementos del sistema OnBase se pueden obtener a través de Unity, incluidas consultas personalizadas, documentos, tipos de documentos, grupos de tipos de documentos, formularios electrónicos, sobres, archivadores, carpetas, conjuntos de claves, tipos de palabras clave, notas, colas de impresión y elementos de flujo de trabajo, etc.

Unity también proporciona un medio para consultar y archivar documentos en el repositorio de OnBase.

La funcionalidad de flujo de trabajo también se puede utilizar a través de esta API.

Unity API admite la capacidad de trabajar con funciones específicas de muchos módulos con licencia, incluidos Workflow, WorkView, Unity Forms, E-Forms, IDOL Full Text Search, Physical Records Management, Document Composition y más.

Los scripts de automatización de Unity se pueden utilizar para ampliar la funcionalidad de los procesos de aplicaciones de OnBase. Estos scripts siempre se ejecutan en el contexto de una aplicación OnBase actual y se ejecutan en el servidor de aplicaciones OnBase.

El proceso de flujo de trabajo permitirá que se ejecute código personalizado en el flujo de trabajo.

La API de Unity proporciona una API más fácil de usar con excelente compatibilidad con IntelliSense, lo que mejora la productividad de los desarrolladores.

La API de Unity ocupa muy poco espacio en archivos y no instala nada en la estación de trabajo del cliente.

La API de Unity se puede utilizar con determinadas integraciones de SSO, lo que permite a los usuarios autenticarse sin problemas desde aplicaciones de terceros.

**Consideración:**

Para utilizar la API de Unity, se debe hacer referencia a un archivo Microsoft.NET DLL o Java JAR en la aplicación que realiza la llamada.

**API de cliente OnBase**

La API del cliente de OnBase ofrece funcionalidad para consultar documentos, obtener información de documentos, guardar un documento localmente en diferentes formatos y también archivar nuevos documentos en el repositorio de OnBase. Además de la funcionalidad centrada en documentos, la API del cliente OnBase proporciona métodos para integrarse con flujos de trabajo y carpetas, y proporciona algunos métodos a nivel de configuración y aplicación.

**Características:**

A diferencia de la API de automatización, la API de OnBase Client permite la ejecución fuera del contexto de OnBase Client, con más funcionalidad. Sin embargo, el Cliente OnBase es necesario durante la ejecución de esta API, ya que actúa como intermediario y pasa información entre la aplicación API y la base de datos de OnBase.

Esto permite que la API del cliente OnBase se inicie mediante programación, si el usuario aún no la ha abierto. Sin embargo, la API no proporciona un método para cerrar OnBase Client mediante programación.

Al depender del Cliente OnBase, esta API ofrece formas de abrir mediante programación listas de resultados y documentos dentro del Cliente OnBase, para que pueda utilizar los visores y la funcionalidad del Cliente OnBase mientras ejecuta su solución API. Por el contrario, también puede hacer que la API funcione sin el uso del visor del cliente OnBase, manteniendo los resultados de dichas consultas internas en la solución API.

**Consideraciones:**

La API del Cliente OnBase requiere que un Cliente OnBase esté abierto y ejecutándose en modo Broker (modo predeterminado del Cliente OnBase).

**API de automatización del cliente OnBase**

La API de automatización ofrece una forma rápida y sencilla de ampliar la funcionalidad de OnBase Client mediante el uso de VB Scripts. Estos scripts se pueden utilizar para realizar acciones como actualizar los valores de metadatos del documento o simplemente recuperar información del documento.

**Consideraciones:**

Esta API tiene un uso restringido y solo se utiliza dentro del contexto de OnBase Client. No se puede utilizar como API independiente fuera del Cliente OnBase.

**API de WorkView y composición de documentos**

Estas API son una extensión de la API principal de Unity que proporciona una funcionalidad aún mayor. A medida que las soluciones se vuelven más complejas, puede surgir la necesidad de automatizar la creación de objetos específicos de WorkView o generar documentos basados en criterios específicos que solo pueden cumplirse evaluando la información relacionada en el sistema OnBase. Las API WorkView y Document Composition permiten funciones adicionales más allá de simplemente trabajar con documentos o carpetas.

**Consideraciones:**

Estas API dependen de su propia licencia de producto, así como del kit de herramientas de integración de API de Unity y/o la licencia de API de automatización de Unity.

**Licencia de las API de OnBase**

**Descripción general de las licencias API**

| **Licencias de Cliente** | **Licencias Funcionales** |
| --- | --- |
| • Cliente concurrente    • Cliente usuario designado    • API de consulta | • API de automatización    • API de cliente OnBase    • Kit de herramientas de integración de Unity    • Automatización de la unidad |

La licencia de API de OnBase se ha diseñado teniendo en cuenta la versatilidad y escalabilidad. Garantiza que pueda comprar una cantidad y un tipo de licencia que se adapte exactamente a sus necesidades, manteniendo al mismo tiempo la capacidad de aumentar las licencias o cambiar el modelo de licencia por completo con poco o ningún redesarrollo de sus soluciones basadas en API.

Para garantizar que su solución API esté correctamente con licencia, se debe considerar una combinación de los siguientes 2 tipos de licencias:

**Licencias de cliente**

Para cada usuario que accede al sistema, un programador debe crear una conexión API independiente que consuma una licencia de Cliente para esa conexión. Se puede utilizar cualquiera de los siguientes tipos de licencias de Cliente:

**Cliente concurrente:** esta es la misma licencia de Cliente concurrente que se puede usar en el Cliente web o en el Cliente OnBase. Es la licencia predeterminada para todas las API de OnBase. Si una licencia de Cliente Concurrente está disponible en el sistema OnBase existente, se puede usar para una conexión API.

**Cliente de usuario designado:** esta es la misma licencia de Cliente de usuario designado que se puede utilizar en el Cliente OnBase. Otorga acceso a un usuario específico a OnBase. Un administrador designa a una persona por su nombre que siempre debe tener acceso al sistema a través de su licencia de Cliente de Usuario Nombrado. Si una licencia de Cliente de usuario designado está disponible en el sistema OnBase existente, se puede utilizar para una conexión API.

**Query API:** esta licencia es específica de las API y proporciona una cantidad ilimitada de acceso de usuario a través de la API. Esta licencia está destinada a situaciones en las que la información del sistema OnBase estará expuesta a personas ajenas a su organización. Estos usuarios solo están restringidos por la cantidad de consultas que pueden realizar. Las licencias se venden en bloques de 500 consultas por hora. Se puede utilizar cualquiera de los dos tipos de licencias de Query API, dependiendo de la API: Core Query API – Unity API o Client Query API – OnBase Client API.

**Licencias API funcionales**

Dependiendo de los módulos de OnBase utilizados en la solución, se pueden utilizar los siguientes tipos de licencias de API funcional:

**API de automatización:** debido a que la API de automatización es una parte estándar del Cliente OnBase, esta API no requiere licencia. Sin embargo, el uso de otras API en un script de automatización puede requerir licencias adicionales.

**API de cliente de OnBase:** la API de cliente de OnBase, al igual que la API de automatización, se utiliza para conectarse con OnBase. Sin embargo, esta conexión API no permite archivar nuevos documentos en OnBase de forma predeterminada. Para habilitar la funcionalidad de archivo de esta API, se requiere la licencia "Archivo". No es necesaria para actualizar palabras clave en documentos existentes ni para crear revisiones o representaciones.

**Kit de herramientas de integración de Unity:** esta licencia está destinada al uso de la funcionalidad de Unity fuera de los scripts de Unity. Principalmente, se utiliza para crear aplicaciones e integraciones que no se ejecutarán como un script de Unity.

**Tipos de licencia**

**Licencia del kit de herramientas de integración de Unity**

Esta licencia es una licencia funcional. No se relaciona con los usuarios, sino que proporciona acceso a diferentes funciones.

Se necesita la licencia de Unity Integration Toolkit para poder utilizar la API de Unity desde fuera de OnBase. Esta licencia solo debe comprarse una vez para un sistema OnBase determinado, ya que es una licencia de base de datos. Con esta licencia, un programador puede utilizar la funcionalidad completa de la API de Unity.

Esta licencia incluye automáticamente acceso al archivo de nuevos documentos en OnBase. Esto significa que no es necesario comprar la licencia de Archival API por separado para poder archivar a través de Unity API.

**Licencia API de automatización de Unity**

Esta licencia es una licencia funcional. No se relaciona con los usuarios, sino que proporciona acceso a diferentes funciones.

Se necesita la licencia de Unity Automation API para poder utilizar Unity API desde el Cliente OnBase. Esta licencia solo debe comprarse una vez para un sistema OnBase determinado, ya que es una licencia de base de datos. Con esta licencia, un programador puede utilizar la funcionalidad completa de la API de Unity desde los scripts de Unity. Esta licencia incluye automáticamente acceso al archivo de nuevos documentos en OnBase. Esto significa que no es necesario comprar la licencia de Archival API por separado para poder archivar a través de Unity API.

Esta licencia también brinda acceso a la nueva opción de configuración para scripts de Unity. Ahora, en lugar de programar en VB Script y utilizar las API existentes, puede programar en .NET y utilizar esta nueva API. Esta licencia incluye el acceso al entorno de desarrollo de Unity, así como a todas las funcionalidades que ofrece el editor.

Además, se trata de una licencia complementaria que se puede obtener sin coste alguno tras completar con éxito el curso de Certificación API de OnBase de 5 días.

**Licencia de medidor de consultas**

La licencia Consulta por Hora permite al cliente tener un número ilimitado de usuarios conectados al sistema. Los usuarios están restringidos por la cantidad de consultas que pueden ejecutarse en una hora. La cantidad de consultas asignadas en una hora determinada está determinada por la cantidad de bloques de 500 consultas que ha comprado el cliente. Si un cliente compra 2 bloques de 500 para ejecutarlos en una estación de trabajo, tendría un total de 1000 consultas por hora. Las 1000 consultas son compartidas por todos los usuarios.

**Ejemplo:** un cliente compra 1 bloque de 500 para ejecutar en una estación de trabajo, por lo tanto, tiene un total de 500 consultas disponibles en una hora. Diez usuarios se conectan al sistema. El usuario A ejecuta 400 consultas a las 9:00 a. m. y el usuario B ejecuta 100 consultas a las 9:30 a. m. El próximo usuario que intente ejecutar una consulta recibirá un error indicando que se superó el medidor de consultas. A las 10:00 a. m., una hora más tarde, las 400 consultas estarán disponibles para que las utilice cualquier usuario. A las 10:30 a. m., las 100 consultas estarán disponibles para que las utilice cualquier usuario.

Esta opción de licencia se presenta en dos tipos, cada uno de ellos destinado a un escenario empresarial específico:

**Nota:** Se pueden obtener bloques de consultas por hora para más de una estación de trabajo, de modo que los usuarios puedan conectarse a diferentes aplicaciones en diferentes estaciones de trabajo y seguir utilizando la licencia desde ambas estaciones de trabajo.

| **Tipo de licencia de medidor de consultas** | **Descripción** |
| --- | --- |
| **API de consulta principal (recuperaciones por hora)** | Esta opción de licencia es para soluciones API que permiten a usuarios externos acceder a información desde el sistema OnBase interno de una organización. Los usuarios externos se definen como usuarios que no son empleados de la organización. En este escenario, es difícil intentar calcular el número de licencias simultáneas necesarias para dar servicio a los usuarios externos, ya que su uso puede ser desconocido.    Esta licencia es específica de la API basada en Core y se puede utilizar desde la API de Unity. Esta licencia también se otorga como licencia de estación de trabajo. Al comprar licencias, compre siempre licencias para cada servidor de aplicaciones que utilizará la licencia.    El código de conexión API deberá modificarse para utilizar la licencia Core Query API. En la mayoría de los casos, hay un parámetro simple que se pasa al código de conexión con el nombre de usuario y la contraseña. Si por casualidad está usando una API heredada y está intentando utilizar esta licencia, consulte la documentación proporcionada con esa API heredada o comuníquese con el soporte de API. |
| **API de consulta del cliente (recuperaciones por hora)** | Esta opción de licencia es para soluciones API que realizan un procesamiento intensivo de consultas en el lado del servidor. En este escenario, el proceso normalmente no está impulsado por la acción del usuario individual y es un proceso programado que se ejecuta en un intervalo determinado.    Esta licencia es específica de la API del cliente OnBase. Esta licencia es una licencia de estación de trabajo, lo que significa que esta licencia debe registrarse en la estación de trabajo que actúa como intermediario para la aplicación que utiliza consultas por hora.    La aplicación API verificará su cliente para ver si está ejecutando con la licencia Client Query API registrada en esa estación de trabajo. No tienes que modificar tu código de conexión. |

**Licencia de cliente de usuario designado**

Cada licencia de Cliente de usuario designado está designada para un solo usuario. Solo puede ser utilizado por ese usuario y no está disponible para otros usuarios, incluso si ese usuario no está conectado actualmente. En el modelo de licencia de Cliente Concurrente, es posible que a este usuario se le haya negado el acceso si todas las licencias de Cliente Concurrente estaban en uso por otros usuarios cuando intentaron conectarse al sistema.

La licencia de Cliente de Usuario Nombrado se designa a través del módulo de configuración al configurar un usuario. Se consumirá una licencia de Cliente de usuario designado si las credenciales de usuario utilizadas para iniciar sesión coinciden con las de un usuario de OnBase que se ha configurado como usuario designado.

Ese usuario designado puede iniciar sesión y solo consumirá una única licencia de cliente de usuario designado. Esa licencia se liberará inmediatamente al cerrar sesión. Sin embargo, ese usuario sólo puede tener dos conexiones abiertas en un momento dado. Conectarse a más de dos aplicaciones OnBase o conexiones API con el mismo usuario, que está configurado para una licencia de Cliente de usuario designado, provocará que se devuelva un error.

No es necesario pasar ningún parámetro adicional al método API para consumir una licencia de Cliente de Usuario Nombrado; la API respetará automáticamente la configuración de ese usuario.

**Consideraciones Especiales:**

Se aplican las mismas restricciones tanto a la licencia de Cliente de Usuario Nombrado como a la licencia de Cliente Concurrente. Consulte Consideraciones especiales y consumo de consultas en el tema Licencia de cliente concurrente.

**Licencia de cliente simultáneo**

La intención de una licencia de Cliente Concurrente es permitir que un único usuario acceda al sistema mediante el consumo de una única licencia. Las licencias de Cliente Concurrente están disponibles para que las utilice cualquier usuario, pero solo pueden ser utilizadas por un usuario en un momento dado.

**Nota:** No se debe permitir el acceso a varios usuarios a través de una única conexión que consuma una única licencia, ya que esto constituiría una violación del acuerdo de licencia.

El sistema restringirá el número de usuarios conectados al sistema en un momento dado al número de Licencias de Cliente Concurrente que se adquieran. Por ejemplo, si el sistema tiene una licencia para 100 licencias de Cliente Simultáneo, entonces sólo 100 usuarios pueden tener conexiones abiertas al sistema al mismo tiempo. El próximo usuario que intente conectarse al sistema fallará y el sistema mostrará un error indicando que no hay licencias disponibles.

**Ejemplo 1:** en el caso de una conexión API que se conecta y luego se desconecta dentro de 1 minuto, esa licencia no estará disponible para que la consuma otro usuario hasta 4 minutos después de que la conexión se desconecte correctamente, lo que equivale al tiempo total que se consumió la licencia a 5 minutos.

**Ejemplo 2:** en el caso de una conexión API que se conecta y luego se desconecta después de 5 horas de uso, esa licencia se liberará y estará inmediatamente disponible para que la consuma el siguiente usuario después de que la conexión se desconecte correctamente.

En ocasiones, es apropiado utilizar un único conjunto de credenciales de usuario (nombre de usuario/contraseña) para otorgar acceso a varios usuarios. Sin embargo, en este escenario, todavía es necesario crear múltiples conexiones que consumen múltiples licencias para cada usuario físico que accede al sistema, aunque estén usando las mismas credenciales de usuario. El sistema permitirá que existan múltiples conexiones que se autentiquen con las mismas credenciales de usuario.

Cuando se consume, la licencia de Cliente Concurrente se conserva hasta que la conexión se desconecte correctamente y hayan transcurrido un mínimo de 5 minutos desde el momento del inicio de sesión. Esto significa que un usuario puede consumir una licencia durante el tiempo que necesite, ya sea 1 minuto o 5 horas. Tenga en cuenta que, si el tiempo total de la conexión es inferior a 5 minutos, entonces esa licencia no estará disponible para su uso hasta que se haya superado un total de cinco minutos desde el momento de la conexión.

**Consumo de consultas:**

Una única licencia de Cliente Simultáneo solo puede ejecutar una cantidad determinada de consultas por hora. Dado que la licencia concurrente está destinada a ser utilizada por un solo usuario en un momento dado, este límite debe estar dentro del rango de consultas necesarias para que un usuario realice eficazmente sus funciones laborales.

La única excepción a este límite es cuando el contexto en el que se ejecutó la consulta fue en un OnBase VB Script usando la interfaz OnBase Client API (objeto ScriptAPI). En este caso, el límite es por ejecución del script y no por hora. Luego, el número se cambia a aproximadamente 50 consultas por cada ejecución del script. A cualquier ejecución posterior del mismo script en este contexto se le otorgarían 50 consultas nuevas.

**Nota:** Si seleccionó más de un documento de la lista de resultados y seleccionó Ejecutar script en los documentos seleccionados, el script se ejecutará una vez para cada documento de la lista. Entonces, si tiene 10 documentos seleccionados y ejecuta un script, el script se ejecutará 10 veces.

Las consultas intentadas que excedan la cantidad designada darán como resultado que la aplicación/script devuelva un código de error que indica que ha excedido las consultas por hora asignadas. Si ocurre esta situación, se debe examinar el código API para garantizar que se utilizaron las mejores prácticas durante la implementación. Realizar múltiples consultas dentro de un bucle afectará el rendimiento de la aplicación y de la base de datos y debe evitarse. Revise el código para determinar si las consultas podrían combinarse en una única consulta compuesta. Esto también garantizará que una aplicación permanezca dentro del límite de consultas además de mejorar el rendimiento.

Si el código sigue las mejores prácticas, se debe contactar al gerente de cuentas de ventas para asegurarse de que se esté utilizando el modelo de licencia adecuado para la solución.

**Consideraciones Especiales:**

Se debe tener una consideración especial al utilizar la API de Cliente OnBase, ya que esta API permitirá que la primera conexión utilice la conexión existente de OnBase Client Broker que podría estar consumiendo una licencia de Cliente Concurrente o de Estación de Trabajo. Sólo las conexiones posteriores al mismo corredor consumirán licencias de Cliente Concurrente adicionales.

**Licencia de archivo (extensión)**

Esta licencia está diseñada para proporcionar funcionalidad adicional a la API del cliente OnBase. De forma nativa, la API del cliente OnBase no permite el archivo de documentos. Aunque es posible utilizar esta API para archivar documentos, se requiere la licencia "Archivo" para habilitar esta funcionalidad.

**Nota:** Esta licencia solo se requiere para el archivo de documentos nuevos. No es necesario para la funcionalidad de archivo relacionada con documentos existentes en el repositorio de OnBase, como reindexar, agregar revisiones, etc.

**Elegir un esquema de licencia**

La licencia API es lo único que se requiere de cada solución API, pero a menudo es uno de los aspectos más difíciles y confusos de escribir una solución. Siga estas reglas para las licencias de API para guiar el desarrollo de licencias para sus soluciones.

**Regla 1:** Siempre debe utilizar una licencia de Cliente OnBase para cualquier solución API que diseñe. Además de las licencias estándar de Cliente Concurrente y Usuario Nombrado que proporciona OnBase, también está disponible para su uso una licencia de Query API.

**Regla 2:** Debe utilizar una licencia de API funcional para la API específica de su solución. La licencia funcional que elija variará según la API utilizada en su solución, que incluye: Unity Integration Toolkit y Unity Automation.

**Consumo de consultas**

Para mantener el recuento de consultas, una consulta se define por cualquier tarea que devuelva cero o más documentos. Según esta definición, se puede utilizar una única consulta para devolver una lista de documentos sin utilizar consultas adicionales para acceder a esos documentos.

**Seguimiento y recuento de consultas:**

Las consultas se rastrean por hora. La “hora” en consultas por hora es en realidad una hora “continua”. Eso significa que 60 minutos después de la ejecución de esa consulta se resta del número de consultas realizadas.

**Ejemplo:** Esto significa que si hago una consulta en el minuto 0 y luego dos más en los minutos 5 y 10, en el minuto 60 mi primera consulta se restará del número de consultas que he realizado en la última hora quedando dos. En resumen, esto significa que las consultas se liberan o se vuelven a agregar a las consultas disponibles 60 minutos después de su ejecución.

Cuando se trabaja con Query Metering, el recuento de consultas en realidad se almacena en la memoria y no se puede acceder a él a través de ningún método API. La única forma de saber el recuento dentro de su código es contar manualmente las consultas en el código y mantener un recuento interno. Con el fin de intentar determinar si se necesitan más bloques, se pueden activar ciertos registros. Póngase en contacto con su equipo de soporte técnico para obtener ayuda. *(Nota: si utiliza la medición de consultas del cliente, el recuento se muestra en la ventana de estado).*

**Consultas con diferentes esquemas de licencias:**

**Licencia de cliente:** existe una garantía de al menos 200 consultas por hora cuando se utilizan licencias de cliente concurrente o de usuario nominal. Esta limitación no depende de la API que se utilice. Esta limitación puede modificarse en cualquier momento sin previo aviso. Si se requieren más de 200 consultas, comuníquese con su gerente de cuenta de Hyland.

**Licencia de Query Meter:** Query Metering es la licencia específica de API que permite que cualquier número de usuarios se conecten, mientras cuenta o “mide” el número de consultas que ejecutan. La licencia se vende en bloques. Cada bloque permite 500 consultas en una hora. Por ejemplo, si se compran 2 bloques de licencias de Query Metering, habrá un número total de 1000 consultas por hora. Hay dos tipos de licencias disponibles: Client Query API (para usar con OnBase Client API) y Core Query API (para usar con Unity API).

**Nota:** Las licencias de Client Query API se registran en las estaciones de trabajo que utiliza como intermediarios para las consultas de API. Por ejemplo, la compra de 4 bloques se puede utilizar como 2 bloques para 2 estaciones de trabajo.

**Consideraciones Especiales:**

La consulta por ID de documento no consume una consulta en la API de Unity basada en Core. La única vez que se cuenta una consulta por ID de documento es cuando utiliza la API del cliente de OnBase para consultar el documento. Específicamente, cuando se utilizan los métodos mzInitQueryByDocumentID o mzInitQueryByDocumentHandle. No consume ninguna consulta para obtener información sobre el documento una vez que se ejecuta la consulta.

**Gestión de sesiones**

La gestión de sesiones es el aspecto más crucial del diseño de una solución API. Las soluciones escritas sin tener en cuenta la gestión de sesiones tienden a inmovilizar demasiadas licencias, mantener las licencias por más tiempo del requerido y tienden a no liberar una sesión o desconectarse en un punto del código que nunca se llama, manteniendo así la sesión (es decir, la licencia) indefinidamente.

**Servicios por Servidor**

| **Servidor** | **Servicio** | **Descripción Breve** |
| --- | --- | --- |
| **89** | WebServiceEForm | Este servicio es el Web Service expuesto para que las aplicaciones externas se comuniquen con OnBase y realicen los procesos de Creación y Consulta de Registro Documental Cliente |
| **89** | Consulta Cliente | Este servicio es usado netamente por WebServiceEForm para realizar la consulta del cliente desde aplicaciones externas |
| **89** | Consulta Estado | Este servicio es usado por WebServiceEForm para consultar el estado de un cliente en OnBase desde aplicaciones externas |
| **89** | CrearRegistroCredito | Este servicio es usado por WebServiceEForm para crear el Registro Documental Cliente de un cliente en OnBase desde aplicaciones externas, así mismo, es usado por OnBase para realizar la creación del Registro Documental Cliente desde la consulta personalizada Consulta Cliente |
| **89** | IntegracionBPM | Servicio Externo a OnBase, contiene los parámetros para realizar la integración con OnBase y poder usar el WebServiceEForm |
| **90** | WebServiceEForm | Este servicio es el Web Service expuesto para que las aplicaciones externas se comuniquen con OnBase y realicen los procesos de Creación y Consulta de Registro Documental Cliente |
| **90** | Consulta Cliente | Este servicio es usado netamente por WebServiceEForm para realizar la consulta del cliente desde aplicaciones externas |
| **90** | Consulta Estado | Este servicio es usado por WebServiceEForm para consultar el estado de un cliente en OnBase desde aplicaciones externas |
| **90** | CrearRegistroCredito | Este servicio es usado por WebServiceEForm para crear el Registro Documental Cliente de un cliente en OnBase desde aplicaciones externas, así mismo, es usado por OnBase para realizar la creación del Registro Documental Cliente desde la consulta personalizada Consulta Cliente |
| **90** | IntegracionBPM | Servicio Externo a OnBase, contiene los parámetros para realizar la integración con OnBase y poder usar el WebServiceEForm |
| **91** | WebServiceEForm | Este servicio es el Web Service expuesto para que las aplicaciones externas se comuniquen con OnBase y realicen los procesos de Creación y Consulta de Registro Documental Cliente |
| **91** | Consulta Cliente | Este servicio es usado netamente por WebServiceEForm para realizar la consulta del cliente desde aplicaciones externas |
| **91** | Consulta Estado | Este servicio es usado por WebServiceEForm para consultar el estado de un cliente en OnBase desde aplicaciones externas |
| **91** | CrearRegistroCredito | Este servicio es usado por WebServiceEForm para crear el Registro Documental Cliente de un cliente en OnBase desde aplicaciones externas, así mismo, es usado por OnBase para realizar la creación del Registro Documental Cliente desde la consulta personalizada Consulta Cliente |
| **91** | IntegracionBPM | Servicio Externo a OnBase, contiene los parámetros para realizar la integración con OnBase y poder usar el WebServiceEForm |
| **92** | WebServiceEForm | Este servicio es el Web Service expuesto para que las aplicaciones externas se comuniquen con OnBase y realicen los procesos de Creación y Consulta de Registro Documental Cliente |
| **92** | Consulta Cliente | Este servicio es usado netamente por WebServiceEForm para realizar la consulta del cliente desde aplicaciones externas |
| **92** | Consulta Estado | Este servicio es usado por WebServiceEForm para consultar el estado de un cliente en OnBase desde aplicaciones externas |
| **92** | CrearRegistroCredito | Este servicio es usado por WebServiceEForm para crear el Registro Documental Cliente de un cliente en OnBase desde aplicaciones externas, así mismo, es usado por OnBase para realizar la creación del Registro Documental Cliente desde la consulta personalizada Consulta Cliente |
| **92** | IntegracionBPM | Servicio Externo a OnBase, contiene los parámetros para realizar la integración con OnBase y poder usar el WebServiceEForm |
