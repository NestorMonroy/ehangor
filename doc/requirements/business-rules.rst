.. _requirements-business-rules:

=================
Reglas de negocio
=================

:Fase RUP: Elaboración
:Responsabilidad: autoridad única del texto, el tipo, el estado y la identidad de las reglas de negocio (``BR-NN``) y de sus parámetros.
:Estado: instrucción ehangor 1.4.0 (§99–§103): las 55 reglas se examinan una a una en el :ref:`§6 <requirements-business-rules-6-reconciliacion-analitica-1-4-0>` (significado, autoridad, procedencia, necesidad, alcance, condiciones, relaciones, estado semántico y evidencia). **No cambia el texto, el tipo, la sección, el estado de aprobación ni el identificador de ninguna regla**; los cambios que el examen aconseja son propuestas para el Responsable. La instrucción ehangor 1.4.1 (§12) recupera los grupos ``BRF-01`` a ``BRF-12`` y reconcilia la población con ellos en el :ref:`§7 <requirements-business-rules-7-grupos-de-hallazgos-y-poblacion>`, con el mismo límite.
:Versión: 3.4 (2026-11-28; instrucción ehangor 1.4.0: reconciliación analítica en el §6; segunda asignación: hallazgos BRF-11 y BRF-12 y nombres de conceptos reconciliados con el modelo conceptual y el diccionario del dominio). 3.3 (2026-11-26; instrucción 2.7.0: BR-49 delimitada al modo privado; BR-54 separa preservación y elegibilidad comercial; BR-55 aprobada en su orientación con identidad, ejecución, integridad y reutilización diferenciadas). 3.2 (2026-11-26; instrucción 2.6.0: BR-46 a BR-52 aprobadas con redacción revisada y BR-53, BR-54 nuevas en §2; BR-55 propuesta en §5). 3.1 (2026-11-26; reglas propuestas BR-46 a BR-52, §5, pendientes de aprobación). 3.0 (2026-11-26; alcance aceptado por el Responsable: estado de cada regla según su resolución; BR-29, BR-30 y BR-38 corregidos; BR-40 a BR-45). 2.2 (2026-11-26; resultados de un job, identidad de las variantes, perfiles, credenciales, intercambio, programación, verificación y avisos). 2.1: las condiciones de almacenamiento se separan. 2.0 (2026-11-26). Las reglas vigentes describen el código de ``main``; las propuestas indican la decisión de la que dependen.
:Técnica (BABOK v3): 10.9 Business Rules Analysis
:Origen: :doc:`análisis de requisitos </requirements/requirements-analysis>` y casos de uso vigentes

Una regla es una directiva declarativa, con una sola autoridad: este catálogo. Los casos de uso la enlazan desde el paso que la aplica, y el código la implementa en un solo lugar. Hay dos tipos:

- **Definicional (D):** define cómo se reconoce o se calcula algo.
- **De conducta (C):** obliga a algo o lo prohíbe.

Las reglas no contienen valores numéricos. Los valores son **parámetros** (§3), con su clave de configuración, su evidencia y su estado; un valor sin evidencia figura como pendiente y no se presenta como regla. Las decisiones están en el :ref:`análisis, §9 <requirements-requirements-analysis-9-decisiones>`; las restricciones, en la :doc:`especificación complementaria </requirements/supplementary-specification>`; los criterios de aceptación, en cada caso de uso.

1. Reglas vigentes
------------------

Implementadas y verificadas por las pruebas automáticas de ``main``. BR-13 es el comportamiento vigente, pero diverge de la resolución de D-16.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Tipo
     - Regla
     - Usada en
   * - BR-13
     - C
     - Un job ``DOWNLOAD`` cuya media key ya tiene otro job ``DOWNLOAD`` activo con el mismo tipo de salida (solo audio, o con video; migración 0002) queda ``SKIPPED`` como **duplicado**. Otra calidad, otro contenedor u otra carpeta no cuentan: siguen siendo duplicados **Comportamiento vigente, divergente de la resolución aprobada de D-16**, que admite las variantes; BR-32 lo sustituirá al implementarse. La comparación se hace al conocer la media key (al extraer o al expandir), no al encolar; un job terminado no cuenta como activo
     - UC-03 A1, UC-04 A2; SUP-R05
   * - BR-14
     - D
     - Un job es **reintentable** si está ``FAILED`` o ``CANCELLED``, y **cancelable** si está ``PENDING`` o ``RUNNING`` (:ref:`vocabulario, §1.1 <architecture-00-vocabulary-11-estados-terminados-reintentables-y-cancelables>`)
     - UC-05, UC-07
   * - BR-15
     - C
     - Solo un reintento pedido por el User (UC-07) incrementa ``attempt_count``. No lo incrementan la recuperación de un job interrumpido, los reintentos internos de yt-dlp, un aplazamiento por una condición externa ni una admisión denegada (D-2)
     - UC-06, UC-07, UC-11, UC-17
   * - BR-16
     - C
     - Cancelar una playlist expandida cancela sus entradas no terminadas (T42-D10)
     - UC-05 A4
   * - BR-17
     - C
     - Un job solo escribe un nombre final que haya reclamado con su owner token; nunca sobrescribe, mueve ni borra un archivo que no escribió (:doc:`ADR-0030 </architecture/decisions/adr-0030-final-file-ownership-claims>`)
     - UC-03 A7, UC-06 A7 y A8
   * - BR-18
     - C
     - Purgar borra registros de la cola, nunca archivos descargados
     - UC-10
   * - BR-19
     - C
     - Al arrancar, ``run`` devuelve a la cola los jobs ``RUNNING`` de una ejecución anterior, sin gastar intentos, y continúan desde sus parciales
     - UC-06; SUP-R01
   * - BR-20
     - C
     - Una entrada de playlist que el sitio marca no disponible en la propia lista se crea ``SKIPPED``
     - UC-04 A3
   * - BR-21
     - C
     - Si el formato guardado ya no está disponible al reanudar, el job se reintenta una sola vez con el format selector original
     - UC-06 A1
   * - BR-22
     - C
     - El motivo de un fallo es el que asigna el clasificador a partir de la causa más interna de la excepción (:doc:`catálogo de condiciones de fallo </requirements/failure-conditions>`)
     - UC-03 A2

2. Reglas aprobadas sin implementar
-----------------------------------

Tienen la resolución funcional aprobada por el Responsable (2026-11-26), pero ninguna está implementada. El estado indica la decisión de la que salen y lo que falta cualificar: valores pendientes de medición o comprobaciones pendientes de Windows. Ninguna se presenta como implementada ni como validada.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Tipo
     - Regla
     - Usada en
     - Estado
   * - BR-01
     - D
     - Una **restricción del sitio** es una respuesta que rechaza la sesión o la IP, no el contenido. Con yt-dlp 2026.11.23 son: ``Sign in to confirm you're not a bot``, la petición de un captcha, ``This content isn't available, try again later`` y HTTP 429. Un contenido que pide una cuenta por sí mismo (privado, con restricción de edad, solo para miembros) **no** es una restricción del sitio
     - UC-11 A1, UC-03 A2, UC-15 E3
     - Aprobada (resolución funcional, 2026-11-26)
   * - BR-02
     - C
     - El ritmo de peticiones se regula con las capacidades de yt-dlp dentro de una instancia (``sleep_interval_requests`` en la extracción) y, entre jobs del mismo sitio, en la admisión de ``run``, porque ningún parámetro de yt-dlp es global entre workers. No hay un intervalo universal: los valores son por sitio y configurables (parámetros ``site_request_*``)
     - UC-11 A1, UC-15
     - Aprobada (resolución funcional, 2026-11-26); valores pendientes de medición (D-3)
   * - BR-03
     - C
     - Mientras dura una restricción de un sitio, el sistema no le envía jobs. Si el sitio informa de un plazo (``Retry-After``), se respeta (BR-41); si no, el plazo crece entre comprobaciones hasta un límite configurable, nunca de forma indefinida (parámetros ``site_block_*``)
     - UC-11
     - Aprobada (resolución funcional, 2026-11-26); valores pendientes de medición (D-4)
   * - BR-04
     - C
     - Un job **aplazado** por una condición externa vuelve a ``PENDING`` sin incrementar ``attempt_count`` y conserva sus parciales y su reclamación. Un aplazamiento nunca deja un job ``FAILED``
     - UC-11
     - Aprobada (resolución funcional, 2026-11-26)
   * - BR-05
     - D
     - Hay un **corte de conectividad** cuando un job falla porque no se resuelve el nombre del host, la conexión es rechazada o la red no es alcanzable, en cualquier punto de la cadena de causas
     - UC-11 A2
     - Aprobada (resolución funcional, 2026-11-26)
   * - BR-06
     - D
     - **Hay conexión** cuando el sistema resuelve el nombre del último host que falló y abre una conexión TCP a su puerto. La comprobación nunca hace peticiones HTTP al sitio
     - UC-11 A2
     - Aprobada (resolución funcional, 2026-11-26)
   * - BR-07
     - C
     - Los reintentos ante fallos transitorios de una descarga (HTTP 5xx, timeouts, conexiones cortadas) se delegan en yt-dlp, con los mismos valores que yt-dlp usa por defecto en su línea de comandos (parámetros ``retries`` y ``fragment_retries``). La cola no añade un reintento propio por encima
     - UC-03, UC-11 paso 1
     - Aprobada (resolución funcional, 2026-11-26); técnica cualificada por el experimento ``retries`` (D-3); corrige la divergencia R-24
   * - BR-08
     - D
     - Hay **almacenamiento insuficiente** en una unidad cuando una escritura falla por falta de espacio (``ENOSPC``, ``winerror`` 112 o 39) o por cuota excedida (``EDQUOT``, ``winerror`` 1295), según el código en la cadena de causas (BR-25) o, sin código, el texto equivalente de ffmpeg o de yt-dlp. Es una condición de la unidad, no del job. No incluye el acceso denegado ni el uso compartido (BR-26, BR-27)
     - UC-17 A4, A5
     - Aprobada (resolución funcional, 2026-11-26)
   * - BR-09
     - C
     - Mientras una unidad tiene almacenamiento insuficiente (BR-08) o no está disponible (BR-27), el sistema no envía los jobs que escriben en ella y sigue con los de otras unidades. Nunca borra ni mueve archivos para liberar espacio. Continúa según la política de continuidad (D-2)
     - UC-17 A1, A4, A8
     - Aprobada (resolución funcional, 2026-11-26) (D-12); política cuando nada es elegible, D-2
   * - BR-10
     - C
     - Con la cola **en pausa**, el sistema no envía jobs y deja terminar los que están en curso. Con una pausa inmediata, los detiene como una interrupción: siguen ``RUNNING`` con sus parciales y se reanudan al continuar
     - UC-14
     - Aprobada (resolución funcional, 2026-11-26) (D-6)
   * - BR-11
     - C
     - Toda espera o pausa de ``run`` se anuncia con su motivo, su alcance y, si la hay, la hora local estimada de continuación. El aviso se repite mientras dura
     - UC-11, UC-14
     - Aprobada (resolución funcional, 2026-11-26)
   * - BR-12
     - C
     - El sistema nunca usa PO Tokens ni mecanismos para evadir los controles de un sitio. Las cookies y el proxy solo se aceptan como acceso legítimo configurado por el User
     - UC-11, UC-01 A11
     - PO Tokens: decisión del Responsable (2026-11-26). Cookies y proxy: aprobados como acceso legítimo (D-1, D-7)
   * - BR-25
     - D
     - La condición de un fallo se identifica recorriendo toda la cadena de la excepción: ``DownloadError.exc_info``, ``__cause__`` y ``__context__``, hasta el error más interno. En Windows se lee ``winerror`` antes que ``errno``, porque varios códigos comparten ``errno``. Si ningún eslabón trae un código, se usa el texto del mensaje con las firmas comprobadas por pruebas de contrato
     - UC-17, UC-03 A2, UC-11 paso 1
     - Aprobada (resolución funcional, 2026-11-26) (D-12); técnica recomendada con evidencia (experimento ``cause_chain``); corrige el defecto R-28
   * - BR-26
     - D
     - Hay **conflicto de uso compartido** cuando una operación de archivo falla con ``winerror`` 32 (uso compartido) o 33 (bloqueo). Es una condición del archivo y suele ser transitoria: la reintenta yt-dlp (``file_access_retries``); la cola no añade un aplazamiento
     - UC-17 A6
     - Aprobada (resolución funcional, 2026-11-26)
   * - BR-27
     - D
     - Un destino **no está disponible** cuando su unidad no existe o no responde (``winerror`` 3, 21 o 53, ``ENOENT`` en la raíz de la unidad). Es **inválido** cuando la carpeta configurada no se puede crear en una unidad disponible, o no admite escritura (``EACCES`` sin 32 ni 33, ``EROFS``, ``winerror`` 5, 19 o 448). La falta de disponibilidad es una condición de la unidad (BR-09); la invalidez requiere una acción del User y no se aplaza
     - UC-17 A3, A7, A8
     - Aprobada (resolución funcional, 2026-11-26) (D-12); códigos de Windows pendientes de Windows
   * - BR-28
     - C
     - Antes de enviar un job, el sistema comprueba su destino: las carpetas existen o se pueden crear, admiten escritura, y sus unidades tienen espacio libre por encima del tamaño estimado del job, si se conoce, más un margen (parámetros ``storage_*``). Si la carpeta aún no existe, el espacio se mide en la unidad de su antecesor existente más cercano. Pasar la comprobación no garantiza la descarga: las reglas reactivas (BR-08, BR-26, BR-27) se aplican igual
     - UC-17 pasos 2 y 3, UC-01 A10
     - Aprobada (resolución funcional, 2026-11-26) (D-5); estimación y margen pendientes de medición
   * - BR-29
     - D
     - Un **resultado** de un job es cada archivo o elemento de información que produce por su petición. Tiene un tipo (multimedia principal; multimedia adicional, como un capítulo, una sección o una pista; complementario, como un subtítulo, una miniatura, la descripción, los metadatos o el ``info.json``) y una obligatoriedad. **Todo resultado pedido expresamente es obligatorio**, salvo que el User lo marque como opcional. Lo que no se pidió no es un resultado del job. Cada resultado tiene un estado: en proceso, publicado, fallido, ausente (opcional no disponible), desaparecido después o no verificable
     - UC-03 A16 y A17, UC-24, UC-25, UC-26
     - Aprobada (resolución funcional, 2026-11-26) (D-15)
   * - BR-30
     - C
     - Un job queda ``COMPLETED`` solo cuando **todos** sus resultados obligatorios están publicados en su ruta final, son propios (BR-31), superan la verificación que exige su tipo al publicar (BR-38) y corresponden a la petición, y la base de datos lo registra de forma coherente. Las ausencias o fallos de los opcionales quedan registrados. Si falla un obligatorio, el job queda ``FAILED``, conserva los resultados ya publicados y válidos, identifica los que faltan y los reutiliza al reintentar o recuperar (UC-06 A12, UC-07 A8). Obtener solo una parte de los obligatorios nunca completa el job, y un archivo no vacío nunca basta por sí solo (BR-23)
     - UC-03, UC-05 A9, UC-06 A12, UC-07 A8, UC-24
     - Aprobada (resolución funcional, 2026-11-26) (D-15)
   * - BR-31
     - C
     - Cada resultado publicado tiene su propia reclamación con el owner token del job. Un archivo es propio de un job solo si el job lo registró como resultado, conserva su reclamación y el archivo sigue en su ruta. Un archivo no es del producto por estar en la carpeta de descargas. Generaliza BR-17 a N resultados
     - UC-03 A16 y A17, UC-24, UC-25, UC-26
     - Aprobada (resolución funcional, 2026-11-26) (D-15, D-11)
   * - BR-32
     - D
     - La **identidad de una petición** es la media key más la especificación de su resultado: tipo de salida, selector o preajuste, contenedor y conversión, capítulos, secciones y segmentos de SponsorBlock, complementarios pedidos, la **clase de contexto de acceso** (el id del perfil de acceso, o anónimo; nunca las credenciales ni el proxy) y la carpeta de destino. La carpeta es la parte local: se normaliza con el mecanismo del ambiente y se recalcula al importar o restaurar en otra instalación; el resto es la parte portable (:ref:`diseño, Parte 3, §6.2 <architecture-03-target-architecture-and-evolution-62-identidad-de-la-peticion-y-contexto-de-acceso-d-16>`). Con la misma identidad, la petición es un **duplicado**. Con la misma media key y otra especificación, es una **variante** legítima, salvo que pida el mismo nombre final, en cuyo caso la reclamación decide sin tocar archivos ajenos (BR-17). Pedir solo complementarios nuevos de un contenido ya descargado es una **ampliación** (UC-24 A5)
     - UC-02, UC-03 A1, UC-18, UC-19, UC-22
     - Aprobada (resolución funcional, 2026-11-26) (D-16); técnica revisada en Analysis and Design (clase de contexto de acceso, instrucción 2.3.0); sustituirá a BR-13
   * - BR-33
     - C
     - Las download options de un job se fijan al encolar, incluidas las que vienen de un perfil, que se copia en el job. Cambiar o borrar un perfil, o la configuración, no cambia los jobs ya encolados ni su recuperación. Las referencias de acceso (BR-34) se resuelven al enviar el job
     - UC-02 A13, UC-18, UC-20
     - Aprobada (resolución funcional, 2026-11-26); técnica cualificada (D-19)
   * - BR-34
     - C
     - Las credenciales (cookies, contraseñas de un proxy) nunca se guardan en la base de datos, en ``config.toml``, en un perfil, en una exportación, en un respaldo, en el log ni en un informe. Solo se guarda una referencia (ruta o nombre en el almacén de credenciales de Windows)
     - UC-19, UC-20, UC-22, UC-23
     - Aprobada (resolución funcional, 2026-11-26) (D-1, D-7)
   * - BR-35
     - C
     - Cada job que usa un perfil de acceso recibe una copia temporal de sus credenciales, restringida al usuario y borrada al terminar el job. Las copias que quedan tras un cierre se borran al arrancar ``run``, antes de enviar ningún job. El archivo original del User nunca se escribe
     - UC-19
     - Aprobada (resolución funcional, 2026-11-26) (D-1); ACL de Windows pendiente de Windows
   * - BR-36
     - C
     - Importar (UC-22) o restaurar (UC-23) nunca concede la propiedad de un archivo: un job importado es un job nuevo sin reclamaciones, y uno restaurado solo es dueño de lo que conserva su reclamación con su owner token
     - UC-22, UC-23
     - Aprobada (resolución funcional, 2026-11-26)
   * - BR-37
     - C
     - Fuera de la ventana de ejecución programada, ``run`` no envía jobs. Cerrar la ventana nunca cancela un job ni lo aplaza: deja terminar los que están en curso o los interrumpe (UC-21 A6)
     - UC-21
     - Aprobada (resolución funcional, 2026-11-26) (D-13)
   * - BR-38
     - D
     - Un resultado está **verificado** cuando existe, es propio (BR-31) y supera la comprobación de su tipo al nivel que exige la operación. **Estructural** (al publicar, en la recuperación y por omisión en UC-26): para el multimedia, ffprobe lo abre, tiene los streams pedidos y su duración coincide con la registrada dentro de una tolerancia (``verify_duration_tolerance_seconds``); para los complementarios, su formato es válido. **Completo** (solo si el User lo pide en UC-26): además, ffmpeg decodifica el contenido entero sin errores. Que ffprobe lo abra no prueba que todos los paquetes estén íntegros
     - UC-06 A11 y A12, UC-25 E1, UC-26
     - Aprobada (resolución funcional, 2026-11-26) (D-9); tolerancia pendiente de medición
   * - BR-39
     - C
     - Los avisos se agrupan: un aviso por suceso y alcance (job, sitio, unidad o cola) dentro de un intervalo (``notification_group_seconds``); los sucesos que requieren intervención incluyen la acción
     - UC-28
     - Aprobada (resolución funcional, 2026-11-26) (D-14)
   * - BR-40
     - D
     - El acceso a la red tiene tres modos: **sistema** (la configuración de Windows o las variables de entorno; yt-dlp sin el parámetro ``proxy``), **directo** (``proxy=""``) y **explícito** (``proxy=URL``). Precedencia: opción del job, perfil de acceso, configuración, sistema
     - UC-01 A11, UC-19, UC-20
     - Aprobada (resolución funcional, 2026-11-26); técnica cualificada (D-7)
   * - BR-41
     - C
     - Si una respuesta del sitio informa de un plazo (``Retry-After`` en un 429 o un 503 de la cadena de causas), no se envían jobs de ese sitio antes de que venza. Un 403 o una petición de inicio de sesión no se tratan como restricciones temporales salvo que BR-01 los reconozca; si piden autenticación, se informa sin repetir peticiones
     - UC-03, UC-11 A1, UC-19 A6
     - Aprobada (resolución funcional, 2026-11-26) (D-4)
   * - BR-42
     - C
     - La intención de pausa del User se conserva tras un cierre normal, un reinicio, una interrupción y el apagado. ``run`` nunca la cambia por su cuenta; tras restaurar un respaldo, informa del estado restaurado
     - UC-14, UC-23
     - Aprobada (resolución funcional, 2026-11-26) (D-6)
   * - BR-43
     - C
     - El límite global de ancho de banda se reparte entre los jobs activos al enviar cada uno, y el límite de un job se divide entre sus fragmentos concurrentes. Un cambio del límite se aplica a los jobs que se envíen después
     - UC-03, UC-21
     - Aprobada (resolución funcional, 2026-11-26) (D-20); reparto real pendiente de medición
   * - BR-44
     - C
     - Las dependencias multimedia (yt-dlp, yt-dlp-ejs, deno, ffmpeg) no cambian mientras haya jobs en curso, ni de forma automática. Solo se adopta una versión cualificada, o una candidata marcada como tal (UC-27 A2)
     - UC-27
     - Aprobada (resolución funcional, 2026-11-26) (D-8)
   * - BR-45
     - C
     - Una programación se ejecuta una sola vez por apertura. Si al arrancar hay una ventana abierta, se aprovecha; un inicio único que no pudo producirse (equipo apagado o suspendido) se informa y se aplica ``missed_start_policy``
     - UC-21
     - Aprobada (resolución funcional, 2026-11-26) (D-13); política por defecto pendiente
   * - BR-23
     - C
     - Un job interrumpido solo se completa sin consultar al sitio si hay evidencia local suficiente: su reclamación con su owner token, un archivo final con el nombre reclamado y la confirmación de que ese archivo es legible y completo. Un archivo no vacío no basta
     - UC-06 A11
     - Aprobada (resolución funcional, 2026-11-26) (D-9)
   * - BR-24
     - C
     - Una transmisión programada (``live_status`` «is_upcoming») no ocupa un worker: la cola la aplaza hasta su hora de publicación (``release_timestamp``). Una activa se descarga con yt-dlp con una duración máxima configurable (``live_max_duration``). Una interrumpida continúa desde el momento actual, salvo con ``live_from_start``, y los tramos perdidos se informan
     - UC-03 E (directos)
     - Aprobada (resolución funcional, 2026-11-26) (D-10); duración máxima pendiente de medición
   * - BR-46
     - C
     - El envío de jobs distingue seis conceptos: **procedencia** (quién pidió el job: User, solicitud externa, suscripción), **prioridad** (valor ordenable del job), **orden de la cola** (posición explícita), **elegibilidad** (pendiente, no pausado, dentro de su hora de inicio y de la ventana de la cola, sin una condición que lo aplace), **programación** (cuándo puede empezar) y **disponibilidad de recursos** (workers, espacio, red). Solo se envían jobs elegibles con recursos disponibles; entre ellos decide la prioridad, después el orden de la cola y, por último, un desempate determinista y persistente (el identificador del job). La procedencia asigna una **prioridad predeterminada configurable**, nunca una precedencia absoluta. Un job no elegible nunca impide enviar a los elegibles. El orden y la prioridad sobreviven a un reinicio; cambiar la prioridad o el orden de un job pendiente no cambia su identidad. La política contra el aplazamiento indefinido de los de menor prioridad se cualifica en el diseño (§18.4) con alternativas, sin fijar una aquí. **Por qué:** con orden manual, pausas y procedencias distintas, una regla única evita que un job bloqueado detenga la cola y que una procedencia adelante siempre a otra
     - UC-14 A7, A8; UC-02 A17; UC-21 A10; UC-29; UC-31
     - Aprobada (2.6.0); sin implementar; política anti-inanición pendiente de diseño
   * - BR-47
     - C
     - Modificar la petición de un job **conserva la identidad del job** (identificador, procedencia, historial de sucesos) y **recalcula la identidad de la petición** cuando cambia un atributo que afecta al resultado; entonces se vuelve a comprobar el duplicado (BR-32). Se admite según el estado: nunca empezado y pendiente, sí; aplazado, sí; con parciales o reclamaciones, sí si los parciales y la reclamación son **compatibles** con la nueva petición, y si no, los incompatibles se apartan o se descartan solo con la confirmación del User, nunca en silencio; recuperable, sí, con la misma comprobación de compatibilidad; activo, solo tras detenerlo (UC-14) y con la misma comprobación; terminado, no se modifica: se crea un job nuevo (UC-02 o UC-07). Que existan parciales o reclamaciones no prohíbe por sí solo la modificación. Ningún resultado incompatible se reutiliza ni se borra sin decisión. **Por qué:** cancelar y volver a encolar pierde el orden y el historial, y reutilizar o borrar en silencio rompería las reclamaciones y la evidencia de los outputs (ADR-0033)
     - UC-29
     - Aprobada (2.6.0); sin implementar
   * - BR-48
     - C
     - Una solicitud recibida de otra aplicación es una petición de UC-02 con la procedencia «solicitud externa»: usa los mismos contratos de validación, identidad y duplicados, sin un mecanismo propio. Se extraen sus URLs, se aplica el perfil predeterminado o el elegido, y no se crea ningún job si no hay una URL válida o el User cancela la interacción. El adaptador de cada plataforma solo traduce el mecanismo de la plataforma al comando público. **Por qué:** evita duplicar las reglas de encolado por plataforma (ADR-0032)
     - UC-02 A15, A16, E1
     - Aprobada (2.6.0); sin implementar
   * - BR-49
     - C
     - **Modo privado.** Establece el comportamiento del modo privado respecto de la información que administran las operaciones del producto: un job encolado en modo privado no deja historial terminado ni metadatos de resultado cuando termina, su log no lleva URL, título ni rutas, y se conserva completo mientras no termina para poder recuperarlo. Los datos afectados, su conservación y su eliminación se definen en el contrato del modo privado de :ref:`UC-20 <requirements-use-cases-uc-20-manage-application-configuration-contrato-del-modo-privado-a8>`. Esta regla no determina por sí misma la incorporación o exclusión de diagnóstico, estadísticas, telemetría, publicidad, derechos de uso ni procesamiento local o remoto, que se analizan por separado; tampoco autoriza recoger información nueva. El modo privado no es la modalidad sin publicidad. **Por qué:** la privacidad no puede romper la recuperación basada en evidencia local (D-21) y debe definirse por comportamientos comprobables (SUP-D02)
     - UC-20 A8, A9, A10
     - Aprobada (2.6.0); delimitada en la 2.7.0; sin implementar
   * - BR-50
     - C
     - Una **suscripción de contenido** (seguir una fuente) no descarga por sí sola y no tiene relación con una **suscripción comercial** (pago recurrente de un modo o capacidad): son términos distintos en todos los artefactos. El contenido nuevo es el que no está en el conjunto conocido de la suscripción; lo presentado, encolado o descartado, pasa a ser conocido. Consultar o sincronizar una fuente nunca borra jobs ni resultados, aunque el contenido haya desaparecido de ella. **Por qué:** una referencia borra lo descargado al sincronizar con la fuente; en este producto solo el User decide borrar, y solo lo propio (BR-31)
     - UC-30, UC-31
     - Aprobada (2.6.0); sin implementar
   * - BR-51
     - C
     - No hay instalador universal: cada canal tiene su perfil (SUP-C12). La comprobación de versiones usa solo el canal por el que se instaló e informa; instalar es otro paso, iniciado por el User (UC-32) o gestionado por el canal; actualizar la aplicación (UC-32) es distinto de administrar dependencias (UC-27). Una actualización no se aplica con jobs en curso y conserva jobs, resultados, perfiles, configuración, parciales, historial y la compatibilidad de la persistencia (migraciones hacia delante, ADR-0034). **Por qué:** mezclar canales rompe la firma y la procedencia de la instalación, y las condiciones de cada canal son distintas (R-35)
     - UC-32
     - Aprobada (2.6.0); sin implementar
   * - BR-52
     - C
     - Seis operaciones distintas sobre un resultado: **compartir** (entregarlo a otra aplicación sin copiarlo ni moverlo), **copiar** (duplicado no reclamado), **exportar** (copia verificada a un destino elegido, con o sin metadatos), **mover** (cambia la ubicación y actualiza la reclamación en una sola operación recuperable), **reemplazar** (solo por petición explícita, BR-53) y **eliminar** (UC-25, solo lo propio). Compartir, copiar y exportar no modifican el original ni transfieren su reclamación; una copia exportada se verifica antes de informar del éxito. **Por qué:** la propiedad de los outputs y su evidencia local (ADR-0030, ADR-0033) siguen en el original
     - UC-25 A7, A8, A9, A10
     - Aprobada (2.6.0); sin implementar; mover no tiene flujo todavía
   * - BR-53
     - C
     - **Reemplazo explícito (D-22).** Un archivo existente solo se reemplaza por una petición explícita del User para ese job y ese archivo; nunca por defecto ni por una configuración global silenciosa. En una colisión automática, con un archivo de otro job o con un archivo desconocido, el archivo se conserva y se aplica la política de colisión (UC-03 A7, ADR-0030). Si el resultado existente es **equivalente** al pedido (misma identidad de petición y verificación correcta, UC-26), se ofrece reutilizarlo en lugar de reemplazarlo. El reemplazo se reconcilia con una modificación concurrente (si el archivo cambió desde que se pidió, se vuelve a preguntar) y es atómico frente a fallos: hasta que el nuevo archivo está verificado, el original sigue intacto. **Por qué:** la protección de archivos ajenos es una garantía del producto; Parabolic sobrescribe por defecto y NewPipe pide confirmación (§15.5)
     - UC-02 A18; UC-03 A7
     - Aprobada (2.6.0); sin implementar
   * - BR-54
     - C
     - **Separación comercial.** (1) **Preservación:** el vencimiento del periodo inicial o de una adquisición no borra ni altera jobs, outputs, parciales (según su contrato), perfiles, configuración ni historial, y no cambia la propiedad ni la integridad de ningún archivo. (2) **Elegibilidad:** el acceso comercial puede condicionar qué jobs nuevos o pendientes son elegibles; cómo lo hace, qué ocurre con un job activo al vencer, con la consulta de resultados y con la recuperación está pendiente (D-25, D-27). Alternativa recomendada para estudiar, **no aprobada:** dejar que un job ya iniciado termine normalmente. (3) **Coherencia:** un cambio comercial es una entrada de la elegibilidad, nunca una transición directa de la máquina de estados de los jobs; la recuperación no depende del estado comercial del momento. (4) **Independencia:** ``JobStore``, ``MediaSource``, ``WorkerPool``, la coordinación, la identidad, los outputs, la recuperación y el procesamiento no dependen de proveedores de pago, publicidad ni tiendas; el acceso se evalúa con un contrato compartido por todas las interfaces (ADR-0036). **Por qué:** el motor es reutilizable en todas las plataformas (ADR-0032) y el trabajo del User no debe depender del estado comercial para conservarse
     - UC-41 (candidato); :ref:`modelo de negocio, §3 <business-business-model-and-case-3-modelo-comercial-aprobado>`
     - Aprobada (2.6.0); revisada en la 2.7.0: preservación y separación aprobadas, elegibilidad pendiente; sin implementar
   * - BR-55
     - C
     - **Resultados derivados: identidad, integridad y reutilización.** (1) **Especificación de procesamiento:** una petición de procesamiento se identifica por sus entradas (por su identidad de contenido o de resultado), la operación y los atributos que afectan al resultado pedido (por ejemplo, idioma de destino, modelo y versión cuando cambian el resultado, formato, segmentación pedida). Los atributos que solo afectan a la ejecución (dispositivo, backend, número de hilos, tiempos) no forman parte de ella y se registran en la ejecución. Qué atributos afectan al resultado se fija por operación. (2) **Ejecución:** dos ejecuciones de la misma especificación son ejecuciones distintas y pueden dar resultados distintos (modelos generativos, muestreo, versiones de runtime, backends, precisión); igualdad de petición no implica igualdad binaria. (3) **Integridad:** el resumen del contenido de un resultado comprueba que no cambió desde que se registró; no prueba su equivalencia con otro. (4) **Reutilización:** un resultado existente es candidato a reutilizarse si corresponde a una entrada compatible, representa la operación pedida, cumple las condiciones funcionales de la operación, su integridad se comprueba, su propiedad o su uso está autorizado, su configuración es compatible y ninguna modificación lo invalidó; un nombre de archivo igual o la existencia del archivo no bastan. Cuando cumple, se ofrece en lugar de regenerarlo. **Por qué:** sin estas distinciones no hay reutilización ni recuperación por etapas segura, y se confundiría una solicitud con su ejecución o su resultado (:ref:`diseño, §18.2 <architecture-03-target-architecture-and-evolution-182-identidades-y-resultados-derivados>`)
     - UC-33 a UC-38; UC-29
     - Aprobada en su orientación (2.7.0); las condiciones por tipo de operación están por cualificar; sin implementar

.. _requirements-business-rules-3-parametros:

3. Parámetros
-------------

Valores configurables que usan las reglas. Un valor sin evidencia queda **pendiente**: se fija al implementar la regla, con su evidencia.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clave
     - Regla
     - Valor propuesto
     - Evidencia
     - Estado
   * - ``site_request_interval_seconds``, ``site_request_max_interval_seconds``
     - BR-02
     - Pendiente (sin un valor universal)
     - El preajuste ``-t sleep`` de yt-dlp (10 a 20 s) es una referencia, no un valor aprobado; en la campaña T42 hubo una restricción con 93 extracciones en 73 min
     - **Pendiente de medición** (D-3)
   * - ``site_sleep_requests_seconds``
     - BR-02
     - Pendiente
     - El mismo preajuste (``--sleep-requests 0.75``) como referencia
     - **Pendiente de medición** (D-3)
   * - ``site_block_wait_minutes``, ``site_block_max_wait_minutes``
     - BR-03
     - Pendiente
     - yt-dlp dice que la restricción dura "hasta una hora", sin más precisión. Ninguna referencia espera un plazo largo: Seal y VoiceStudio fallan el job; Kannagi no lo distingue
     - **Pendiente**, sin evidencia
   * - ``retries``, ``fragment_retries``
     - BR-07
     - 10 y 10
     - Valores por defecto de la línea de comandos de yt-dlp (``options.py``); la librería usa 0
     - Propuesta
   * - ``extractor_retries``
     - BR-07
     - 3
     - Valor por defecto de la librería, ya efectivo
     - Vigente (sin cambio)
   * - ``socket_timeout``
     - BR-07
     - 20 s
     - ``DEFAULT_TIMEOUT`` de yt-dlp, ya efectivo
     - Vigente (sin cambio)
   * - ``file_access_retries``
     - —
     - 10
     - Ya lo pasa ``build_yt_dlp_parameters``
     - Vigente
   * - ``storage_margin_mib``
     - BR-28
     - Pendiente
     - Margen además del tamaño estimado. No hay un valor universal: un video largo puede necesitar varios GiB y un audio, pocos MiB. Sin medición (SUP-P07)
     - **Pendiente**, sin evidencia
   * - ``storage_estimate_factor``
     - BR-28
     - Pendiente
     - Cuánto espacio necesita un job respecto de su tamaño estimado: parciales de video y de audio, más el archivo unido mientras ffmpeg escribe (hasta unas 2 veces el contenido durante la unión). Sin medición (SUP-P07)
     - **Pendiente**, sin evidencia
   * - ``storage_check_seconds``, ``network_check_seconds``
     - BR-06, BR-09
     - Pendiente (solo si D-2 elige esperar)
     - Sin evidencia
     - **Pendiente**
   * - ``site_block_notice_minutes``, ``network_notice_minutes``
     - BR-11
     - Pendiente
     - Sin evidencia; el aviso de cola ocupada de T42-D12 se repite cada 30 s
     - **Pendiente**
   * - ``live_max_duration``
     - BR-24
     - Pendiente
     - Sin evidencia
     - **Pendiente de medición** (D-10)
   * - ``when_blocked``, ``blocked_wait_limit``
     - D-2
     - Pendiente
     - Sin evidencia
     - **Pendiente de medición**
   * - ``missed_start_policy``
     - BR-45
     - Pendiente
     - Sin evidencia
     - **Pendiente** (D-13)
   * - ``rate_limit``
     - SUP-P06
     - Sin límite
     - Seal, Kannagi y yt-dlp lo ofrecen sin valor por defecto
     - Propuesta
   * - ``global_rate_limit``
     - SUP-P06
     - Sin límite
     - yt-dlp limita por descarga (``ratelimit``), no entre procesos; un límite global se reparte entre los workers (D-20)
     - **Pendiente**, decisión D-20
   * - ``concurrent_fragments``
     - SUP-P09
     - 1
     - Valor por defecto de yt-dlp (``concurrent_fragment_downloads``); más fragmentos multiplican las peticiones al sitio (BR-02)
     - Propuesta
   * - ``verify_duration_tolerance_seconds``
     - BR-38
     - Pendiente
     - Sin medición: depende del contenedor y de los cortes por fotogramas clave
     - **Pendiente**, sin evidencia
   * - ``notification_group_seconds``
     - BR-39
     - Pendiente
     - Sin evidencia
     - **Pendiente**

.. _requirements-business-rules-4-reglas-retiradas:

4. Reglas retiradas
-------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Motivo
   * - BR-08 y BR-09 (versión 2.0)
     - Agrupaban el disco lleno con un espacio mínimo fijo («1 GiB») antes de enviar. Se separan: BR-08 define el almacenamiento insuficiente; BR-26 y BR-27, las demás condiciones; BR-28, la comprobación previa, que no sustituye a la reacción
   * - BR-07 (versión 1.0)
     - Proponía un reintento propio de la cola (2 intentos, 10 s y el doble). Se sustituye por la delegación en yt-dlp: el reintento propio duplicaba un mecanismo que yt-dlp ya tiene y que hoy está desactivado por omisión (R-24)

5. Reglas propuestas
--------------------

Propuestas pendientes de aprobación del Responsable; no forman parte de las reglas aprobadas. No hay ninguna en la versión 3.3: BR-46 a BR-54 se aprobaron en la 2.6.0 y BR-55 en su orientación en la 2.7.0 (§2).

Reglas de la validación
-----------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Tipo
     - Regla
     - Usada en
   * - VBR-01
     - C
     - Un bloque de la campaña que no prueba el comportamiento de un sitio real usa los medios locales (VUC-05)
     - VUC-04
   * - VBR-02
     - D
     - Un bloque **pasa** cuando todas sus comprobaciones pasan. **Falla** cuando alguna falla por el producto. Queda **bloqueado por el entorno** cuando la comprobación previa del sitio (VUC-06) falla o un suceso externo detectado (BR-01, BR-05) impide completarlo
     - VUC-04, VUC-08
   * - VBR-03
     - C
     - Ningún bloque continúa después de que su comprobación previa del sitio detecte una restricción: no se suman peticiones a un sitio que restringe
     - VUC-06
   * - VBR-04
     - C
     - Quien ejecuta una prueba no decide si pasó: el veredicto lo emite una comprobación automática independiente sobre la evidencia guardada
     - VUC-03, VUC-07

.. _requirements-business-rules-6-reconciliacion-analitica-1-4-0:

6. Reconciliación analítica (instrucción ehangor 1.4.0)
-------------------------------------------------------

Examen de cada regla desde la perspectiva del análisis (1.4.0, §99–§103), contra la :doc:`visión 2.0 </product/vision>`, las :doc:`necesidades y los interesados </business/stakeholders-and-needs>`, el :doc:`modelo conceptual </analysis/domain-model>`, los :doc:`procesos </analysis/processes>` y los :doc:`requisitos de negocio </requirements/business-requirements>`. Esta sección **no aprueba ni modifica** ninguna regla: el texto, el tipo, la sección y el estado de aprobación siguen siendo los del §1 y el §2. La clasificación reconciliada con sus fundamentos está en la :ref:`clasificación, §5 <requirements-requirements-classification-5-reconciliacion-1-4-0>`.

6.1 Población comprobada
~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Medida
     - Valor
     - Cómo se obtuvo
   * - Reglas definidas
     - 55 (``BR-01`` a ``BR-55``, sin huecos ni duplicados)
     - ``uv run python -m tools.requirements.check_requirements_model`` (población «55 BR», código 0)
   * - Por sección
     - §1 vigentes: 10 (BR-13 a BR-22); §2 aprobadas sin implementar: 45; §5 propuestas: 0
     - Recuento de filas por sección
   * - Estado declarado en el §2
     - «Aprobada» con su decisión 43; «Aprobada en su orientación» 1 (BR-55); valor libre 1 (BR-12, «PO Tokens: decisión del Responsable»)
     - Columna «Estado» del §2
   * - Versiones retiradas
     - 2 filas que agrupan 3 versiones anteriores (BR-07 1.0; BR-08 y BR-09 2.0)
     - §4
   * - Fuera de la población
     - 4 reglas de la validación (``VBR-01`` a ``VBR-04``): gobiernan la campaña, no el producto
     - Tabla «Reglas de la validación»

**Estado semántico.** Que una regla exista y esté aprobada no significa que su significado sea coherente con la visión 2.0 ni que esté libre de mecanismos técnicos (1.4.0, §99). La columna «Estado semántico» del §6.2 dice lo que el examen encontró, con este vocabulario propio de la 1.4.0, que **no sustituye** al estado de aprobación:

- **Coherente:** sin hallazgo de la 1.4.0; su directiva es compatible con la visión, las necesidades y las demás reglas.
- **Con hallazgo:** tiene al menos un hallazgo del §6.3 (``BRF-NN``); la directiva sigue vigente o aprobada.
- **Dependiente:** su aplicación completa depende de una decisión pendiente (``D-25`` a ``D-28``) o de un diseño pendiente.
- **Divergente:** el comportamiento vigente contradice una resolución aprobada (solo BR-13).

Una regla puede tener varios estados semánticos a la vez.

6.2 Ficha por regla
~~~~~~~~~~~~~~~~~~~

Agrupadas por el concepto al que pertenecen, con los nombres del :ref:`modelo conceptual <analysis-domain-model-2-conceptos>` y del :ref:`diccionario del dominio <analysis-domain-dictionary-3-terminos-del-dominio>` de la 1.4.0 (reconciliados en la segunda asignación de la 1.4.0); «sin entrada» señala lo que el diccionario no define todavía. «Necesidad» usa ``NEED-NN`` con su estado de validación; «BReq» solo figura cuando el catálogo de BReq declara la influencia (columna «Influido por»); «—» significa que **no hay relación declarada**, no que no deba existir. Evidencia: «main» = pruebas automáticas de ``main`` en Linux; «sin ejecución» = regla sin implementar, cuya única evidencia es la decisión de origen.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Concepto
     - Regla
     - Significado (lectura de la 1.4.0)
     - Procedencia y autoridad
     - Alcance
     - Condiciones y excepciones
     - Necesidad, BReq y proceso
     - Estado semántico
     - Evidencia
   * - Sitio · Condición externa
     - BR-01
     - Distingue una restricción de la sesión o de la IP de un contenido que exige cuenta
     - Resolución funcional 2026-11-26 (D-4); catálogo §2
     - UC-11, UC-03, UC-15
     - Excluye privado, edad y miembros; las firmas literales dependen de la versión de yt-dlp
     - NEED-02 (observada), NEED-11; BReq: —; P3
     - Con hallazgo (BRF-01)
     - Sin ejecución; T42 (restricción observada)
   * - Sitio · Condición externa
     - BR-02
     - El ritmo de peticiones a un sitio se regula por sitio y sin valor universal
     - D-3; valores pendientes de medición
     - UC-11, UC-15
     - Sin intervalo universal; parámetros ``site_request_*``
     - NEED-11, NEED-02; BReq: —; P2
     - Con hallazgo (BRF-01, BRF-02); dependiente de medición
     - Sin ejecución; T42 (93 extracciones en 73 min)
   * - Sitio · Condición externa
     - BR-03
     - No se envía trabajo a un sitio mientras lo restringe; la espera crece hasta un límite
     - D-4
     - UC-11
     - Plazo informado por el sitio (BR-41); nunca espera indefinida
     - NEED-02, NEED-11; BReq: —; P3
     - Con hallazgo (BRF-05); dependiente de medición
     - Sin ejecución
   * - Job · Aplazar
     - BR-04
     - Aplazar no es fallar: el job vuelve a pendiente sin gastar intento y conserva lo hecho
     - Resolución funcional 2026-11-26
     - UC-11
     - Nunca deja el job ``FAILED``
     - NEED-02 (observada); BReq-01; P3
     - Coherente
     - Sin ejecución
   * - Sitio · Condición externa
     - BR-05
     - Define el corte de conectividad por la causa del fallo
     - Resolución funcional 2026-11-26
     - UC-11 A2
     - En cualquier punto de la cadena de causas
     - NEED-02 (observada: 8 jobs ``FAILED`` por red en T42); BReq: —; P3
     - Coherente
     - Sin ejecución; T42
   * - Sitio · Condición externa
     - BR-06
     - Comprobar la conexión no consume peticiones al sitio
     - Resolución funcional 2026-11-26
     - UC-11 A2
     - El mecanismo (resolución y conexión TCP) está dentro de la regla
     - NEED-11, NEED-02; BReq: —; P3
     - Con hallazgo (BRF-01)
     - Sin ejecución
   * - Sitio · Condición externa
     - BR-07
     - Los reintentos transitorios los hace el componente de extracción, no la cola
     - D-3; experimento ``retries``; corrige R-24
     - UC-03, UC-11
     - La cola no añade reintento propio
     - NEED-02; BReq: —; P1
     - Con hallazgo (BRF-01, BRF-05; historia H-32)
     - Experimento ``retries``; sin ejecución en el producto
   * - Sitio · Condición externa
     - BR-41
     - Un plazo informado por el sitio se respeta; un rechazo de autenticación no es restricción temporal
     - D-4
     - UC-03, UC-11, UC-19
     - 403 o inicio de sesión: se informa sin repetir
     - NEED-11, NEED-02; BReq-01; P3
     - Con hallazgo (BRF-05)
     - Sin ejecución
   * - Condición externa (almacenamiento insuficiente; unidad sin entrada)
     - BR-08
     - El almacenamiento insuficiente es una condición de la unidad, no del job
     - D-12; historia H-32 (versión 2.0 retirada)
     - UC-17
     - Excluye acceso denegado y uso compartido; los códigos del sistema están dentro de la regla
     - NEED-02; BReq: —; P3
     - Con hallazgo (BRF-01, BRF-03)
     - Sin ejecución
   * - Condición externa (almacenamiento insuficiente; unidad sin entrada)
     - BR-09
     - Una unidad sin espacio o no disponible detiene solo sus jobs; nunca se borra ni se mueve nada para liberar espacio
     - D-12; D-2 (cuando nada es elegible)
     - UC-17
     - Continúa con otras unidades
     - NEED-02; BReq-01; P3; principio 3 de la visión
     - Coherente
     - Sin ejecución
   * - Condición externa (almacenamiento insuficiente; unidad sin entrada)
     - BR-26
     - El conflicto de uso compartido es transitorio y lo absorbe el componente de extracción
     - Resolución funcional 2026-11-26
     - UC-17 A6
     - La cola no aplaza
     - NEED-02; BReq: —; P3
     - Con hallazgo (BRF-01, BRF-03, BRF-05)
     - Sin ejecución
   * - Condición externa (almacenamiento insuficiente; unidad sin entrada)
     - BR-27
     - Distingue destino no disponible (condición de la unidad) de destino inválido (requiere acción del User)
     - D-12; códigos pendientes de Windows
     - UC-17
     - La invalidez no se aplaza
     - NEED-02; BReq: —; P3
     - Con hallazgo (BRF-01, BRF-03)
     - Sin ejecución
   * - Condición externa (almacenamiento insuficiente; unidad sin entrada)
     - BR-28
     - Antes de enviar se comprueba el destino; pasar la comprobación no garantiza el resultado
     - D-5; estimación y margen pendientes de medición
     - UC-17, UC-01 A10
     - Las reglas reactivas se aplican igual
     - NEED-02; BReq: —; P3
     - Dependiente de medición (SUP-P07)
     - Sin ejecución
   * - Motivo de fallo
     - BR-22
     - El motivo de un fallo se deriva de su causa más interna
     - Comportamiento vigente; :doc:`catálogo de condiciones de fallo </requirements/failure-conditions>`
     - UC-03 A2
     - Asigna el motivo un componente («clasificador»)
     - NEED-01 (causa comprensible); BReq: —; P1
     - Con hallazgo (BRF-01; H-03)
     - main
   * - Motivo de fallo
     - BR-25
     - Procedimiento para identificar la condición recorriendo la cadena de excepciones
     - D-12; experimento ``cause_chain``; corrige R-28
     - UC-17, UC-03, UC-11
     - Precedencia de códigos de Windows; texto como último recurso
     - NEED-02; BReq: —; P3
     - Con hallazgo (BRF-01)
     - Experimento ``cause_chain``
   * - Cola · envío
     - BR-10
     - En pausa no se envía trabajo; la pausa inmediata se trata como interrupción recuperable
     - D-6
     - UC-14
     - Los jobs detenidos siguen recuperables
     - NEED-01; BReq: —; P2
     - Coherente
     - Sin ejecución
   * - Cola · envío
     - BR-11
     - Toda espera o pausa se anuncia con motivo, alcance y hora estimada
     - Resolución funcional 2026-11-26
     - UC-11, UC-14
     - Se repite mientras dura
     - NEED-01 (sin vigilancia); BReq: —; P2
     - Con hallazgo (BRF-02)
     - Sin ejecución
   * - Cola · envío
     - BR-37
     - Fuera de la ventana programada no se envía trabajo; cerrar la ventana no cancela
     - D-13
     - UC-21
     - Deja terminar o interrumpe
     - NEED-01; BReq: —; P2
     - Con hallazgo (BRF-02)
     - Sin ejecución
   * - Cola · envío
     - BR-39
     - Los avisos se agrupan por suceso y alcance
     - D-14
     - UC-28
     - Los que requieren intervención incluyen la acción
     - NEED-01; BReq: —; P2
     - Coherente
     - Sin ejecución
   * - Cola · envío
     - BR-42
     - La intención de pausa del User persiste y el sistema no la cambia por su cuenta
     - D-6
     - UC-14, UC-23
     - Tras restaurar se informa del estado restaurado
     - NEED-01, NEED-02; BReq: —; P2
     - Con hallazgo (BRF-02)
     - Sin ejecución
   * - Cola · envío
     - BR-43
     - El límite global de ancho de banda se reparte entre jobs y fragmentos
     - D-20; reparto real pendiente de medición
     - UC-03, UC-21
     - Un cambio afecta a los jobs enviados después
     - NEED-07 (control de recursos; declarada como dirección); BReq: —; P2
     - Dependiente de medición
     - Sin ejecución
   * - Cola · envío
     - BR-45
     - Una programación se aplica una vez por apertura; un inicio perdido se informa
     - D-13; política por defecto pendiente
     - UC-21
     - ``missed_start_policy`` sin valor
     - NEED-01; BReq: —; P2
     - Con hallazgo (BRF-02); dependiente (política por defecto)
     - Sin ejecución
   * - Cola · envío
     - BR-46
     - Solo se envía trabajo elegible con recursos; prioridad, orden y desempate deciden entre ellos
     - Aprobada (2.6.0)
     - UC-14, UC-02, UC-21, UC-29, UC-31
     - Un job no elegible no bloquea a los elegibles; política anti-inanición pendiente
     - NEED-01; BReq-02; P2
     - Con hallazgo (BRF-04, BRF-06, BRF-07, BRF-11); dependiente (diseño §18.4)
     - Sin ejecución
   * - Job · Estado del job
     - BR-14
     - Reintentable y cancelable se derivan del estado del job
     - Comportamiento vigente; vocabulario §1.1
     - UC-05, UC-07
     - —
     - NEED-01; BReq-02; P1
     - Coherente
     - main
   * - Job · Estado del job
     - BR-15
     - Solo el reintento pedido por el User gasta un intento
     - Comportamiento vigente; D-2
     - UC-06, UC-07, UC-11, UC-17
     - Exclusiones enumeradas (recuperación, reintentos internos, aplazamiento, admisión)
     - NEED-02; BReq-02; P3
     - Coherente
     - main
   * - Playlist · Entrada de playlist
     - BR-16
     - Cancelar una playlist expandida cancela sus entradas no terminadas
     - Comportamiento vigente; T42-D10
     - UC-05 A4
     - —
     - NEED-01; BReq-02; P1
     - Coherente
     - main
   * - Job · Recuperación
     - BR-19
     - Al arrancar, los jobs interrumpidos vuelven a la cola sin gastar intentos y continúan
     - Comportamiento vigente; sin decisión de origen citada
     - UC-06; SUP-R01
     - Continúan desde sus parciales
     - NEED-02 (observada); BReq-01; P3
     - Con hallazgo (BRF-02, BRF-09)
     - main
   * - Playlist · Entrada de playlist
     - BR-20
     - Una entrada que el sitio marca no disponible se crea omitida
     - Comportamiento vigente; sin decisión de origen citada
     - UC-04 A3
     - —
     - NEED-01; BReq: —; P1
     - Con hallazgo (BRF-09)
     - main
   * - Job · Recuperación
     - BR-21
     - Si el formato guardado desapareció al reanudar, se reintenta una vez con el selector original
     - Comportamiento vigente; sin decisión de origen citada
     - UC-06 A1
     - Una sola vez
     - NEED-02; BReq: —; P3
     - Con hallazgo (BRF-09)
     - main
   * - Job · Recuperación
     - BR-23
     - Completar sin consultar al sitio exige evidencia local suficiente
     - D-9
     - UC-06 A11
     - Un archivo no vacío no basta
     - NEED-02; BReq-01; P3
     - Coherente
     - Sin ejecución
   * - Job · Aplazar (directos)
     - BR-24
     - Las transmisiones programadas esperan sin ocupar ejecución; las activas tienen duración máxima
     - D-10; duración máxima pendiente de medición
     - UC-03 (directos)
     - Una interrumpida continúa desde el momento actual salvo petición contraria; tramos perdidos informados
     - NEED-01; BReq: —; P1
     - Con hallazgo (BRF-01); dependiente de medición
     - Sin ejecución
   * - Job · Identidad del job
     - BR-47
     - Modificar conserva la identidad del job y recalcula la de la petición; lo incompatible solo se descarta con confirmación
     - Aprobada (2.6.0); ADR-0033
     - UC-29
     - Admisión según el estado; terminado no se modifica
     - NEED-02; BReq: —; P2
     - Con hallazgo (BRF-11)
     - Sin ejecución
   * - Identidad de la petición
     - BR-13
     - Comportamiento vigente de duplicado: misma media key y tipo de salida
     - Comportamiento vigente (migración 0002); diverge de D-16
     - UC-03 A1, UC-04 A2; SUP-R05
     - Calidad, contenedor y carpeta no distinguen
     - NEED-01; BReq-02; P1
     - Divergente (BR-32 la sustituirá)
     - main
   * - Identidad de la petición
     - BR-32
     - Define duplicado, variante y ampliación por la identidad de la petición
     - D-16; técnica revisada en la 2.3.0
     - UC-02, UC-03, UC-18, UC-19, UC-22
     - La carpeta es la parte local; las credenciales nunca forman parte
     - NEED-01, NEED-04 (impacto «duplicados»); BReq: —; P1
     - Coherente
     - Sin ejecución
   * - Opciones de obtención · Perfil de descarga
     - BR-33
     - Las opciones se fijan al encolar; cambiar un perfil no altera lo encolado
     - D-19
     - UC-02, UC-18, UC-20
     - Las referencias de acceso se resuelven al enviar
     - NEED-01; BReq-02; P1
     - Coherente
     - Sin ejecución
   * - Resultado · Propiedad de un resultado
     - BR-17
     - Un job nunca toca un archivo que no escribió
     - Comportamiento vigente; ADR-0030
     - UC-03 A7, UC-06
     - El mecanismo (reclamación con owner token) está dentro de la regla
     - NEED-02; BReq-02; P1; principio 3 de la visión
     - Con hallazgo (BRF-01, BRF-05)
     - main
   * - Resultado · Propiedad de un resultado
     - BR-18
     - Purgar registros nunca borra archivos
     - Comportamiento vigente; D-11 lo confirma
     - UC-10
     - —
     - NEED-02; BReq: —; P2; principio 3 de la visión
     - Coherente
     - main
   * - Resultado
     - BR-29
     - Define resultado, su tipo, su obligatoriedad y sus estados
     - D-15
     - UC-03, UC-24, UC-25, UC-26
     - Lo no pedido no es resultado; un pedido es obligatorio salvo marca de opcional
     - NEED-01, NEED-04; BReq: —; P1
     - Con hallazgo (BRF-04, BRF-12)
     - Sin ejecución
   * - Resultado
     - BR-30
     - Un job solo se completa con todos sus resultados obligatorios publicados, propios y verificados
     - D-15
     - UC-03, UC-05, UC-06, UC-07, UC-24
     - Los opcionales ausentes se registran; un fallo conserva lo válido
     - NEED-01, NEED-02; BReq: —; P1
     - Coherente
     - Sin ejecución
   * - Resultado · Propiedad de un resultado
     - BR-31
     - Un archivo es del producto solo si un job lo registró y conserva su reclamación
     - D-15, D-11
     - UC-03, UC-24, UC-25, UC-26
     - Estar en la carpeta de descargas no basta
     - NEED-02, NEED-04; BReq: —; P1
     - Con hallazgo (BRF-01, BRF-05)
     - Sin ejecución
   * - Resultado · Propiedad de un resultado
     - BR-36
     - Importar o restaurar nunca concede propiedad de archivos
     - Resolución funcional 2026-11-26
     - UC-22, UC-23
     - —
     - NEED-02; BReq: —; P3
     - Coherente
     - Sin ejecución
   * - Resultado
     - BR-38
     - Un resultado verificado existe, es propio y supera la comprobación de su tipo, por niveles
     - D-9; tolerancia pendiente de medición
     - UC-06, UC-25, UC-26
     - Nivel completo solo a petición; las herramientas concretas están dentro de la regla
     - NEED-02, NEED-04; BReq: —; P3
     - Con hallazgo (BRF-01); dependiente de medición
     - Sin ejecución
   * - Resultado
     - BR-52
     - Seis operaciones distintas sobre un resultado; solo eliminar y mover afectan al original
     - Aprobada (2.6.0)
     - UC-25
     - «Mover» no tiene flujo todavía
     - NEED-04 (hipótesis); BReq: —; P5
     - Con hallazgo (BRF-04, BRF-10)
     - Sin ejecución
   * - Resultado · Propiedad de un resultado
     - BR-53
     - Un archivo existente solo se reemplaza por petición explícita y de forma atómica
     - D-22
     - UC-02, UC-03
     - Si el existente es equivalente se ofrece reutilizarlo
     - NEED-02; BReq: —; P1; principio 3 de la visión
     - Coherente
     - Sin ejecución
   * - Perfil de acceso
     - BR-12
     - No se evaden los controles de los sitios; cookies y proxy solo como acceso legítimo del User
     - Decisión del Responsable 2026-11-26 (PO Tokens); D-1, D-7
     - UC-11, UC-01 A11
     - Nombra una técnica concreta (PO Tokens)
     - NEED-11, SH-07; BReq-07; P1; principio 6 de la visión
     - Con hallazgo (BRF-04, BRF-09)
     - Sin ejecución
   * - Perfil de acceso
     - BR-34
     - Las credenciales nunca se guardan; solo su referencia
     - D-1, D-7
     - UC-19, UC-20, UC-22, UC-23
     - La referencia se describe con un mecanismo de Windows
     - NEED-11; BReq-07; P1
     - Con hallazgo (BRF-03)
     - Sin ejecución
   * - Perfil de acceso
     - BR-35
     - Las credenciales se usan solo durante el job y se limpian siempre; el original del User no se escribe
     - D-1; ACL de Windows pendiente
     - UC-19
     - El mecanismo (copia temporal y limpieza al arrancar) está dentro de la regla
     - NEED-11; BReq-07; P1
     - Con hallazgo (BRF-01, BRF-02, BRF-03)
     - Sin ejecución
   * - Modo de acceso a la red
     - BR-40
     - Tres modos de acceso a la red con una precedencia fija
     - D-7
     - UC-01 A11, UC-19, UC-20
     - Expresada con los parámetros del componente de extracción y la configuración de Windows
     - NEED-11, NEED-07; BReq: —; P1
     - Con hallazgo (BRF-01, BRF-03)
     - Sin ejecución
   * - Modo privado
     - BR-49
     - El modo privado no deja historial ni metadatos al terminar y conserva lo necesario para recuperar
     - Aprobada (2.6.0), delimitada en la 2.7.0; D-21
     - UC-20
     - No decide telemetría, publicidad ni procesamiento remoto
     - NEED-07; BReq-07; P2
     - Coherente
     - Sin ejecución
   * - Solicitud externa · Procedencia del job
     - BR-48
     - Una solicitud de otra aplicación es una petición de encolado más, sin reglas propias
     - Aprobada (2.6.0); ADR-0032
     - UC-02
     - Sin URL válida o con cancelación no se crea nada
     - Sin necesidad declarada (perfil P-E, hipótesis); BReq: —; P1
     - Con hallazgo (BRF-04, BRF-10, BRF-11)
     - Sin ejecución
   * - Suscripción de contenido
     - BR-50
     - Seguir una fuente no descarga ni borra; distingue suscripción de contenido y comercial
     - Aprobada (2.6.0)
     - UC-30, UC-31
     - Lo presentado pasa a ser conocido
     - NEED-01 (inferida); BReq: —; P1
     - Coherente
     - Sin ejecución
   * - Dependencias multimedia (sin entrada en el diccionario)
     - BR-44
     - Las dependencias no cambian con trabajo en curso ni solas; solo versiones cualificadas
     - D-8
     - UC-27
     - Enumera las dependencias actuales por nombre
     - NEED-10, NEED-03; BReq-03; P4
     - Con hallazgo (BRF-01)
     - Sin ejecución
   * - Actualización de la aplicación
     - BR-51
     - Cada canal tiene su perfil; actualizar no pierde trabajo ni datos
     - Aprobada (2.6.0); R-35; ADR-0034
     - UC-32
     - No se actualiza con jobs en curso
     - NEED-03, NEED-10; BReq-03; P4
     - Con hallazgo (BRF-04, BRF-08); dependiente (D-27)
     - Sin ejecución
   * - Acceso comercial
     - BR-54
     - El estado comercial nunca altera el trabajo del User; solo puede condicionar la elegibilidad
     - Aprobada (2.6.0), revisada en la 2.7.0; ADR-0036
     - UC-41 (candidato)
     - Qué pasa con un job activo al vencer: pendiente
     - NEED-09; BReq-05; P6; principio 3 de la visión
     - Con hallazgo (BRF-06, BRF-08); dependiente (D-25, D-27)
     - Sin ejecución
   * - Resultado derivado
     - BR-55
     - Separa especificación, ejecución, integridad y reutilización de un resultado derivado
     - Aprobada en su orientación (2.7.0); diseño §18.2
     - UC-33 a UC-38, UC-29
     - Las condiciones por tipo de operación están por cualificar
     - NEED-05 (demanda: hipótesis); BReq-06; P5
     - Con hallazgo (BRF-04); dependiente (D-28)
     - Sin ejecución

**Recuento del examen:** 55 reglas examinadas: 17 coherentes, 35 con algún hallazgo, 1 divergente (BR-13) y 2 solo dependientes de una medición (BR-28, BR-43); 11 tienen alguna dependencia (decisión pendiente, diseño o medición). Ninguna regla cambia de sección, tipo, estado ni identificador. *Segunda asignación de la 1.4.0:* BR-47 pasa de coherente a «con hallazgo» por BRF-11; BRF-11 y BRF-12 salen del diccionario y del modelo de comportamiento del dominio.

.. _requirements-business-rules-63-hallazgos:

6.3 Hallazgos (1.4.0, §103)
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Cada hallazgo se mantiene como propuesta. «Tratamiento de identidad» aplica los criterios del :ref:`estándar de requisitos, §5.2 <standards-requirements-and-modeling-52-criterios-de-identidad-de-una-br-53>`.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Clase (§103)
     - Reglas
     - Hallazgo
     - Propuesta
     - Tratamiento de identidad
   * - BRF-01
     - Describen soluciones técnicas
     - BR-01, BR-02, BR-06, BR-07, BR-08, BR-17, BR-22, BR-24, BR-25, BR-26, BR-27, BR-31, BR-35, BR-38, BR-40, BR-44
     - La directiva lleva dentro su mecanismo: firmas de mensajes y códigos del sistema (BR-01, BR-08, BR-26, BR-27), campos o parámetros del componente de extracción (BR-02, BR-24, BR-40), herramientas (BR-38), nombres de dependencias (BR-44), mecanismos del diseño (owner token, conexión TCP, copia temporal, clasificador: BR-06, BR-17, BR-22, BR-31, BR-35). En BR-07 y BR-25 la regla **es** el mecanismo (delegación de reintentos; recorrido de la cadena de excepciones): el contrato de BR (:doc:`modelo de productos, §14.1, campo 22 </knowledge-base/methodology/work-product-model>`) ya cita BR-25 como contraejemplo
     - Separar la directiva de su mecanismo: el mecanismo pasa al :doc:`catálogo de condiciones de fallo </requirements/failure-conditions>`, a un ADR o al diseño, y la regla conserva lo que existiría sin el sistema. Para BR-07 y BR-25, estudiar si son restricciones de diseño (SUP o ADR) y no reglas de negocio
     - Aclaración o refinamiento: mismo identificador. Si BR-07 o BR-25 dejaran de ser reglas, sería una retirada con el artefacto sucesor declarado: decisión del Responsable, sujeta a la elección pendiente de la :ref:`identidad de una BR <knowledge-base-methodology-work-product-model-272-identidad-de-una-regla-de-negocio-cuando-cambia-su-significado>`
   * - BRF-02
     - Contradicen la visión (en la redacción)
     - BR-02, BR-11, BR-19, BR-35, BR-37, BR-42, BR-45
     - Se expresan respecto del comando ``run`` de la línea de comandos; la visión 2.0 (principio 2) pide reglas que todas las interfaces reutilicen. La directiva no depende de la interfaz; la redacción sí
     - Redactar respecto de la ejecución de la cola, sin nombrar el comando
     - Corrección editorial: mismo identificador
   * - BRF-03
     - Contradicen la visión (plataforma)
     - BR-08, BR-26, BR-27, BR-34, BR-35, BR-40
     - Nombran mecanismos de Windows (``winerror``, almacén de credenciales de Windows, ACL, configuración de Windows) en reglas que deben valer también en escritorio gráfico, Android e iOS (visión, §6)
     - Expresar la directiva para cualquier plataforma y dejar los códigos de cada una en las condiciones de fallo o en el diseño por plataforma
     - Aclaración: mismo identificador; la aplicabilidad real en Android e iOS queda sin cualificar
   * - BRF-04
     - Mezclan responsabilidades
     - BR-12, BR-29, BR-46, BR-48, BR-51, BR-52, BR-55
     - Reglas que reúnen definiciones de conceptos y directivas (BR-29: resultado, tipo, obligatoriedad y estados; BR-46: seis conceptos del envío y la selección; BR-52: seis operaciones; BR-55: especificación, ejecución, integridad y reutilización), una política y una regla de acceso (BR-12) o una regla con una decisión de arquitectura (BR-48: «el adaptador de cada plataforma»; BR-51: canales, actualización y compatibilidad de la persistencia). BR-12, BR-29 y BR-48 no figuraban entre las 15 compuestas (H-04)
     - Las definiciones de conceptos pasan al diccionario del dominio (con remisión desde la regla) y los estados, al modelo de estados; la división de las reglas compuestas sigue pendiente de H-04
     - Una división cambia la identidad de la regla original (§27.2): solo con decisión del Responsable; mientras tanto, mismo identificador
   * - BRF-05
     - Contradicen o duplican otras reglas
     - BR-03 y BR-41; BR-17 y BR-31; BR-07 y BR-26; BR-13 y BR-32
     - El plazo informado por el sitio está en BR-03 y en BR-41; BR-31 «generaliza» BR-17 a N resultados y las dos siguen definidas; la delegación de reintentos en el componente de extracción aparece en BR-07 y BR-26; BR-13 (vigente) y BR-32 (aprobada) definen el duplicado de forma distinta, con la divergencia de D-16 ya declarada
     - Candidatas a consolidación (BR-03/BR-41, BR-17/BR-31, BR-07/BR-26). BR-13 y BR-32: mantener la sustitución declarada y registrar ``SUPERSEDES`` al implementar BR-32
     - Consolidación o sustitución: identidades conservadas y relación de sustitución, con decisión del Responsable. BR-32 ya es la nueva obligación con su propia identidad: no se crea ninguna
   * - BRF-06
     - Contradicen otras reglas (incompletitud)
     - BR-46 y BR-54
     - BR-54 (2) admite que el acceso comercial condicione la elegibilidad; la definición de elegibilidad de BR-46 no incluye el acceso comercial
     - Cuando se resuelvan D-25 y D-27, revisar la definición de elegibilidad de BR-46
     - Añadir un caso de elegibilidad es un cambio semántico: tratamiento pendiente de la decisión de identidad (§27.2); no se crea ninguna regla
   * - BRF-07
     - Dependen de decisiones pendientes
     - BR-54 (D-25, D-27), BR-51 (D-27), BR-55 (D-28), BR-46 (diseño §18.4), BR-45 (política por defecto); con valores pendientes de medición: BR-02, BR-03, BR-24, BR-28, BR-38, BR-43
     - Las directivas están aprobadas, pero su aplicación completa no se puede especificar sin la decisión o la medición
     - Ninguna: se resuelven con las decisiones y mediciones citadas
     - Sin cambio
   * - BRF-08
     - Confunden condiciones comerciales y técnicas
     - BR-54, BR-51
     - BR-54 (4) enumera componentes del diseño (``JobStore``, ``MediaSource``, ``WorkerPool``) dentro de una regla comercial; BR-51 mezcla la distribución por canal (condición comercial, D-27) con la compatibilidad de la persistencia (ADR-0034)
     - Dejar en BR-54 la independencia como directiva («el trabajo del User no depende del estado comercial») y remitir los componentes a ADR-0036; separar en BR-51 lo comercial de lo técnico
     - Aclaración (BR-54) y división (BR-51): la división, solo con decisión del Responsable
   * - BRF-09
     - Carecen de autoridad registrada
     - BR-12, BR-19, BR-20, BR-21
     - Ninguna regla carece de autoridad: las vigentes la tienen en el comportamiento de ``main`` (entrada válida del contrato de BR). Pero BR-19, BR-20 y BR-21 no citan la decisión ni la necesidad de la que salen, y BR-12 tiene como estado una decisión del Responsable sin identificador ``D-n``
     - Registrar la procedencia de BR-19 a BR-21 (campaña o decisión) y la decisión de PO Tokens en el registro de decisiones
     - Sin cambio de identidad
   * - BRF-10
     - Sin contexto suficiente
     - BR-48, BR-52
     - BR-48 no tiene ninguna necesidad declarada (el perfil P-E de automatización es una hipótesis y no tiene ``NEED``); la operación «mover» de BR-52 no tiene flujo en ningún caso de uso
     - Proponer al coordinador una necesidad de automatización o declarar BR-48 justificada solo por ADR-0032; proponer el flujo de «mover» en UC-25 en la reconciliación de la 1.5.0
     - Sin cambio de identidad
   * - BRF-11
     - Término sin calificar (diccionario, DV-10; modelo conceptual, A-10)
     - BR-46, BR-47, BR-48
     - «Procedencia» designa aquí quién pidió el job (User, solicitud externa, suscripción); la visión 2.0 (principio 4) y NEED-05 usan la misma palabra para de qué contenido y de qué actividad procede un resultado. El diccionario separa «procedencia del job» (``job origin``) y «procedencia del resultado»
     - Calificar como «procedencia del job» en BR-46 («**procedencia del job** (quién pidió el job…)», «la procedencia del job asigna una prioridad predeterminada…»), en BR-47 («identificador, procedencia del job, historial de sucesos») y en BR-48 («con la procedencia del job "solicitud externa"»)
     - Corrección editorial: mismo identificador; no cambia ningún caso admitido
   * - BRF-12
     - Contradice otra autoridad (diccionario, DV-06)
     - BR-29
     - Los estados del resultado de BR-29 (en proceso, publicado, fallido, ausente, desaparecido después, no verificable) difieren de los del :ref:`análisis, §13.13 <requirements-requirements-analysis-1313-ciclo-de-vida-estados-elegibilidad-y-condiciones>` (no pedido, pedido obligatorio, pedido opcional, en proceso, publicado, fallido, ausente al consultar, no verificable). El §13.13 mezcla la obligatoriedad (atributo del resultado pedido) con el estado; su «no pedido» contradice la propia BR-29 («lo que no se pidió no es un resultado del job»); su «ausente al consultar» es el «desaparecido después» de BR-29, mientras que el «ausente» de BR-29 es un opcional no disponible. El :ref:`modelo de comportamiento, §1.4 <analysis-behavior-models-1-modelos-de-estados>` sigue a BR-29 (RT-01 a RT-09) y registra que ninguna regla dice cuándo un resultado es «no verificable» (RT-08, inferida)
     - BR-29 es la autoridad de los estados: corregir el §13.13 del análisis para que remita a BR-29 y trate la obligatoriedad como atributo (propuesta de texto entregada al coordinador, autoridad ajena). Al dividir BR-29 (BRF-04), los estados pasan al modelo de comportamiento y la regla conserva la definición y la obligatoriedad. Pendiente de regla: cuándo un resultado es «no verificable»
     - Sin cambio del texto de BR-29: mismo identificador. Enunciar la condición de «no verificable» sería un refinamiento si no admite casos nuevos

**Lo que el examen no encontró:** ninguna directiva contradice la visión 2.0 en su contenido (las contradicciones son de redacción, BRF-02 y BRF-03); ninguna regla impone un modelo de organización del contenido (visión, §9); ninguna regla carece por completo de autoridad.

.. _requirements-business-rules-64-reglas-y-modelo-conceptual:

6.4 Reglas y modelo conceptual (1.4.0, §102)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Relación de cada concepto con las reglas que lo definen, lo restringen o expresan una invariante suya. Los nombres siguen el :ref:`modelo conceptual <analysis-domain-model-2-conceptos>` y el :ref:`diccionario <analysis-domain-dictionary-3-terminos-del-dominio>` de la 1.4.0; de los seis grupos que la primera asignación marcó «sin concepto», tres tienen ya entrada (procedencia del job y conceptos del envío, modo privado, acceso comercial) y tres siguen sin ella (unidad de almacenamiento, credencial como entrada propia, dependencias multimedia): se mantienen como propuesta al análisis del dominio. No toda regla produce un FR: las reglas definicionales (BR-01, BR-05, BR-08, BR-14, BR-29, BR-32) y las invariantes se aplican como condiciones de varios pasos, no como funciones.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Concepto
     - Define
     - Restringe
     - Invariante o estado
   * - Cola
     - —
     - BR-10, BR-37, BR-42, BR-46
     - Intención de pausa persistente (BR-42); estado de la cola: en ejecución, en pausa, fuera de ventana
   * - Job
     - BR-14
     - BR-04, BR-15, BR-19, BR-23, BR-30, BR-47
     - Estados ``PENDING``, ``RUNNING``, ``COMPLETED``, ``FAILED``, ``CANCELLED``, ``SKIPPED``; «aplazar no gasta intento ni falla» (BR-04, BR-15); «completado solo con todos los obligatorios» (BR-30)
   * - Playlist · Entrada de playlist (DC-04, DC-05)
     - —
     - BR-16, BR-20
     - Cancelar el padre cancela los hijos no terminados
   * - Identidad de la petición
     - BR-32
     - BR-13, BR-47
     - Duplicado, variante y ampliación (BR-32); la identidad del job no cambia al modificar la petición (BR-47)
   * - Opciones de obtención (de la Petición, DC-06)
     - —
     - BR-33
     - Fijadas al encolar
   * - Resultado
     - BR-29, BR-38
     - BR-30, BR-52, BR-53
     - Estados del resultado (BR-29): en proceso, publicado, fallido, ausente, desaparecido, no verificable
   * - Propiedad de un resultado (la reclamación es su mecanismo técnico)
     - BR-31
     - BR-17, BR-36, BR-53
     - «Ningún job toca un archivo que no escribió» (BR-17, BR-31); «importar o restaurar no concede propiedad» (BR-36); «purgar no borra archivos» (BR-18)
   * - Sitio
     - BR-01
     - BR-02, BR-03, BR-41
     - Sitio restringido: no recibe trabajo (BR-03)
   * - Condición externa
     - BR-01, BR-05, BR-06, BR-08, BR-26, BR-27
     - BR-04, BR-09, BR-25, BR-28
     - Condición de la unidad frente a condición del job (BR-08, BR-27)
   * - Perfil de descarga (DC-14) · Perfil de acceso (DC-15) · Modo de acceso a la red
     - BR-40
     - BR-12, BR-33, BR-34, BR-35
     - «Las credenciales nunca se persisten» (BR-34)
   * - Ventana de ejecución
     - —
     - BR-37, BR-45
     - Una aplicación por apertura (BR-45)
   * - Suscripción de contenido
     - BR-50
     - BR-50
     - «Sincronizar nunca borra» (BR-50)
   * - Resultado derivado
     - BR-55
     - BR-55
     - Igualdad de petición no implica igualdad del resultado
   * - Unidad de almacenamiento (sin entrada; el diccionario la nombra dentro de «almacenamiento insuficiente»)
     - BR-08, BR-27
     - BR-09, BR-28
     - Condición de la unidad que detiene solo sus jobs
   * - Credencial (sin entrada propia; el perfil de acceso la referencia)
     - —
     - BR-34, BR-35
     - Nunca persistida; copia limitada al job
   * - Procedencia del job; prioridad, orden de la cola, elegibilidad (entradas del diccionario)
     - BR-46
     - BR-46, BR-48, BR-54
     - Un job no elegible no bloquea a los elegibles
   * - Modo privado (entrada del diccionario)
     - —
     - BR-49
     - No deja historial terminado
   * - Dependencias multimedia (sin entrada en el diccionario)
     - —
     - BR-44
     - No cambia con trabajo en curso
   * - Acceso comercial (DC-19)
     - —
     - BR-54
     - «El estado comercial no altera el trabajo del User»

**Ambigüedad terminológica:** «procedencia» significa en BR-46, BR-47 y BR-48 quién pidió el job, y en la visión 2.0 (principio 4) y en NEED-05 de qué contenido y de qué actividad procede un resultado. El análisis del dominio la registra como ambigüedad abierta (A-10) y el diccionario separa los dos términos; la calificación de las reglas está propuesta en BRF-11.

**Procesos (1.4.0, §102):** P1 (obtener) recibe las reglas de identidad, resultados y reclamación; P2 (operar la cola), las de ejecución; P3 (conservar y recuperar), las de condiciones externas y recuperación; P4 (entorno), BR-44 y BR-51; P5 (procesar y organizar), BR-52 y BR-55; P6 (acceso comercial), BR-54. **Objetivos:** ninguna regla se relaciona directamente con un objetivo; lo hace a través del BReq al que influye (20 reglas) o del caso de uso que restringe (las 55).

.. _requirements-business-rules-7-grupos-de-hallazgos-y-poblacion:

7. Grupos de hallazgos y población de las reglas
------------------------------------------------

Recuperación de los grupos ``BRF-01`` a ``BRF-12`` (§6.3) pedida por la instrucción ehangor 1.4.1 (§12): reconciliación de la población de 55 reglas con sus disposiciones individuales y aplicación del criterio de identidad de esa instrucción, contrastado con la convención vigente. **No cambia el texto, el tipo, la sección, el estado ni el identificador de ninguna regla** y no adelanta la reconciliación semántica reservada a la 1.5.0.

7.1 Grupos recuperados
~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Grupo
     - Clase (§6.3)
     - Reglas
     - Clase de cambio que implica su propuesta (§27.2)
     - Tratamiento (1.4.1, §12)
     - Decisión pendiente
   * - BRF-01
     - Describen soluciones técnicas
     - 16: BR-01, BR-02, BR-06, BR-07, BR-08, BR-17, BR-22, BR-24, BR-25, BR-26, BR-27, BR-31, BR-35, BR-38, BR-40, BR-44
     - Aclaración o refinamiento (separar el mecanismo); BR-07 y BR-25: posible retirada con sucesor
     - Conservar la identidad; si BR-07 o BR-25 pasan a SUP o ADR, retiro con fundamento e historial
     - Responsable: traslado de BR-07 y BR-25; §27.2 solo si una directiva cambia
   * - BRF-02
     - Contradicen la visión (redacción)
     - 7: BR-02, BR-11, BR-19, BR-35, BR-37, BR-42, BR-45
     - Corrección editorial
     - Conservar la identidad
     - Ninguna de identidad
   * - BRF-03
     - Contradicen la visión (plataforma)
     - 6: BR-08, BR-26, BR-27, BR-34, BR-35, BR-40
     - Aclaración
     - Conservar la identidad cuando pueda justificarse que no se admiten casos nuevos; la aplicabilidad en Android e iOS sigue sin cualificar
     - Ninguna de identidad mientras no cambie un caso admitido
   * - BRF-04
     - Mezclan responsabilidades
     - 7: BR-12, BR-29, BR-46, BR-48, BR-51, BR-52, BR-55
     - División (definiciones al diccionario y estados al modelo de comportamiento)
     - Preservar el antecedente y relacionar los elementos resultantes
     - Responsable (H-04) y §27.2 (alternativa de identidad)
   * - BRF-05
     - Contradicen o duplican otras reglas
     - 8: BR-03, BR-41; BR-17, BR-31; BR-07, BR-26; BR-13, BR-32
     - Consolidación (tres pares) y sustitución declarada (BR-13 por BR-32)
     - Justificar la identidad canónica y las sustituciones; BR-32 ya es la identidad nueva
     - Responsable (consolidación); ``SUPERSEDES`` al implementar BR-32
   * - BRF-06
     - Contradicen otras reglas (incompletitud)
     - 2: BR-46, BR-54
     - Cambio semántico (añadir un caso de elegibilidad)
     - Investigar identidad nueva y relación histórica
     - D-25, D-27 y §27.2
   * - BRF-07
     - Dependen de decisiones pendientes
     - 11: BR-02, BR-03, BR-24, BR-28, BR-38, BR-43, BR-45, BR-46, BR-51, BR-54, BR-55
     - Ninguna (se completan con la decisión o la medición)
     - Sin cambio; un valor medido pasa a parámetro (refinamiento)
     - D-25, D-27, D-28, diseño §18.4, mediciones
   * - BRF-08
     - Confunden condiciones comerciales y técnicas
     - 2: BR-51, BR-54
     - Aclaración (BR-54) y división (BR-51)
     - Conservar (BR-54); preservar antecedente y relacionar (BR-51)
     - Responsable (división de BR-51)
   * - BRF-09
     - Carecen de autoridad registrada
     - 4: BR-12, BR-19, BR-20, BR-21
     - Ninguna (se registra procedencia)
     - Sin cambio
     - Registro de la decisión de PO Tokens como ``D-n``
   * - BRF-10
     - Sin contexto suficiente
     - 2: BR-48, BR-52
     - Ninguna
     - Sin cambio
     - Necesidad de automatización; flujo de «mover» (1.5.0)
   * - BRF-11
     - Término sin calificar
     - 3: BR-46, BR-47, BR-48
     - Corrección editorial
     - Conservar la identidad
     - Ninguna de identidad
   * - BRF-12
     - Contradice otra autoridad
     - 1: BR-29
     - Ninguna sobre BR-29 (se corrige el análisis); refinamiento si se enuncia «no verificable»
     - Mantener la evidencia y la disposición pendiente (contradicción)
     - Coordinador (análisis §13.13); Responsable (división, BRF-04)

7.2 Población frente a disposiciones individuales
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Recuento sobre el §6.2 y el §6.3 de esta configuración (lectura de las 55 fichas y de las 12 filas de grupos):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Medida
     - Valor
     - Explicación
   * - Reglas definidas
     - 55
     - §1 (10) y §2 (45); coincide con ``check_requirements_model`` («55 BR»)
   * - Pertenencias a grupos
     - 69
     - Suma de las reglas de cada grupo (16 + 7 + 6 + 7 + 8 + 2 + 11 + 2 + 4 + 2 + 3 + 1); una regla puede estar en varios
   * - Reglas en al menos un grupo
     - 39
     - Unión de los 12 grupos
   * - Reglas en ningún grupo
     - 16
     - BR-04, BR-05, BR-09, BR-10, BR-14, BR-15, BR-16, BR-18, BR-23, BR-30, BR-33, BR-36, BR-39, BR-49, BR-50, BR-53: todas «coherentes» en su ficha
   * - Fichas «con hallazgo»
     - 35
     - Fichas que citan al menos un ``BRF-NN`` en su estado semántico
   * - Miembros de un grupo sin la marca en su ficha
     - 4
     - BR-28 y BR-43 (solo en BRF-07; su ficha dice «Dependiente de medición»); BR-13 y BR-32 (solo en BRF-05; fichas «Divergente» y «Coherente»)
   * - Recuento del examen (§6.2)
     - 17 + 35 + 1 + 2 = 55
     - Coherentes, con hallazgo, divergente (BR-13) y solo dependientes (BR-28, BR-43); 39 = 35 + 4

**Diferencias explicadas.** (1) BRF-07 agrupa dependencias, no defectos: sus 11 reglas son exactamente las 11 que el examen da «con alguna dependencia», y solo BR-46 lleva la marca BRF-07 en su ficha; las demás expresan la dependencia con la palabra «dependiente». (2) **BR-32 figura en BRF-05 y su ficha dice «Coherente»**: la contradicción del par está en BR-13 (vigente, divergente de D-16) y la sustitución ya está declarada, de modo que el examen no la contó como hallazgo de BR-32; la ficha de BR-13 tampoco cita BRF-05. Es una diferencia de marcado, no de población. *Propuesta:* citar BRF-05 en la ficha de BR-13 al revisar el §6 en la 1.5.0 y conservar BR-32 coherente con la nota «sustituye a BR-13 (BRF-05)». Las fichas de la 1.4.0 no se modifican aquí para preservar su registro.

7.3 Criterio de identidad de la 1.4.1 frente a la convención vigente
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Convención vigente: :ref:`estándar de requisitos, §5.2 <standards-requirements-and-modeling-52-criterios-de-identidad-de-una-br-53>` y :ref:`modelo de productos, §27.2 <knowledge-base-methodology-work-product-model-272-identidad-de-una-regla-de-negocio-cuando-cambia-su-significado>` (criterio: ¿cambia el conjunto de situaciones que la regla define, obliga o prohíbe?; elección para cambios sustanciales abierta, recomendación «d»: identificador nuevo solo hacia delante).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Cambio (1.4.1, §12)
     - Tratamiento de la 1.4.1
     - Clase vigente equivalente
     - Contraste
   * - Corrección ortográfica
     - Conservar identidad
     - Corrección editorial
     - Coincide
   * - Mejora de redacción sin cambio semántico
     - Conservar identidad
     - Corrección editorial
     - Coincide
   * - Aclaración de una condición existente
     - Conservar identidad cuando pueda justificarse
     - Aclaración; refinamiento
     - Coincide; la justificación exigida es el criterio vigente: que no se admitan ni excluyan casos
   * - Cambio sustantivo de significado
     - Investigar nueva identidad y relación histórica
     - Cambio semántico; sustitución
     - Compatible: la convención deja la elección abierta (§27.2) y la 1.4.1 no la cierra; ningún cambio sustantivo se aplica mientras el Responsable no decida
   * - División de una regla
     - Preservar antecedente y relacionar elementos resultantes
     - División
     - Coincide con el §5.2 («preservar la correspondencia»); la identidad de la regla original sigue sujeta al §27.2
   * - Consolidación de equivalentes
     - Justificar identidad canónica y sustituciones
     - Consolidación
     - Amplía el §5.2: además de la trazabilidad, pide elegir y justificar cuál identidad queda (precedente: UC-12 y UC-13 retirados en UC-11)
   * - Retiro
     - Preservar fundamento e historial
     - Retirada
     - Coincide (§4; el identificador no se reutiliza)
   * - Contradicción
     - Mantener evidencia y disposición pendiente
     - — (no es una clase de cambio)
     - **Nueva**: la convención clasifica cambios, no hallazgos; la 1.4.1 añade un estado de espera que corresponde a BRF-05 (BR-13 y BR-32), BRF-06 y BRF-12

7.4 Reglas y candidatos funcionales de la 1.4.1
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Efecto de los 56 candidatos de la :doc:`trazabilidad </requirements/traceability>`, §12 sobre el catálogo. **No se crea ninguna regla ni se asigna ningún identificador:** las propuestas sin identificador quedan para el Responsable.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Regla o propuesta
     - Candidatos
     - Efecto
     - Clase de cambio (§7.3)
   * - Especificación de procesamiento (BR-55, 1)
     - ``C-04`` (traducción técnica); traducciones por propósito (:doc:`capacidades </analysis/capabilities>`, §14.2)
     - El propósito de una traducción entra entre los «atributos que afectan al resultado», que la regla ya fija «por operación»
     - Refinamiento: mismo identificador (no admite casos nuevos; concreta uno previsto)
   * - Reutilización (BR-55, 4)
     - ``G-06``, ``E-04``
     - Una traducción con otro propósito no es reutilizable en lugar de la pedida
     - Consecuencia del refinamiento anterior
   * - Operaciones sobre un resultado (BR-52)
     - ``B-06``, ``C-08``, ``E-09``, ``F-05``
     - Ya cubre exportar cualquier resultado; la omisión está en UC-34, no en la regla
     - Sin cambio
   * - Resultado de un job (BR-29)
     - ``E-08``, ``G-03``
     - Los resultados derivados son resultados de su job (reclamación); el alcance de UC-25 sobre ellos está por aclarar (BRF-12 sigue abierto)
     - Sin cambio
   * - Propuesta sin identificador: conservar la revisión anterior
     - ``B-05``, ``B-08``, ``C-06``, ``G-07``
     - Hoy es criterio de aceptación de UC-33 (4) y UC-34 (4); si se quiere que valga para todo resultado derivado editable, sería una regla de conducta nueva
     - Regla nueva (decisión del Responsable)
   * - Propuesta sin identificador: una traducción no sustituye a otra de distinto propósito
     - ``C-04``, ``E-03``, ``E-10``
     - Directiva derivable de BR-55 refinada; solo sería regla propia si el Responsable quiere enunciarla aparte
     - Ninguna mientras se exprese en BR-55
   * - Exclusión de la clonación de voz
     - ``E-03``
     - Ya es un límite de la visión (§9), no una regla; una voz por hablante elegida o diseñada no la contradice
     - Sin cambio

**Población tras esta sección:** 55 reglas, 0 propuestas con identificador, 2 propuestas sin identificador.
