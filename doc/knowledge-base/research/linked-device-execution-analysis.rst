.. _knowledge-base-research-linked-device-execution-analysis:

===================================================
Ejecución entre dispositivos y equipos vinculados
===================================================

:Responsabilidad: conocimiento investigado sobre la ejecución y el aprovechamiento de resultados entre dispositivos del Usuario: el Personal Mesh de Off Grid AI (lo público frente a lo Pro), la separación conceptual entre vincular, descubrir, autenticar, autorizar, sincronizar, portar resultados, inferir en remoto, delegar trabajos, distribuir cómputo y compartir recursos, el servidor de inferencia de SmolChat-Android y su seguridad efectiva, los servicios en primer plano de Android, el teléfono como proveedor de recursos y las necesidades que existen con independencia del mecanismo de comunicación, con la evidencia y la disposición de cada hallazgo frente a las autoridades vigentes.
:Estado: investigación del 2026-11-29 (instrucción ehangor 1.4.2, Partes IX y XIV, §52 a §54, §75 a §80 y, en lo que toca, §147). Análisis estático de código, pruebas y documentación; consulta de documentación oficial de Android y Ktor. **No se compiló ni se ejecutó ninguna aplicación, ninguna prueba ni ningún servidor, y no se expuso ningún servicio a la red.** Ninguna cifra es una medición propia. No es una decisión, un diseño de protocolo, una API ni una arquitectura de ehangor.
:Fuentes: Off Grid AI móvil (OGAM) ``https://github.com/off-grid-ai/mobile`` en el commit ``25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90`` (árbol ``4a7b299efe5490a8c035403dfba3bc413be1c423``); SmolChat-Android ``https://github.com/shubham0204/SmolChat-Android`` en ``af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3`` (árbol ``b7d2e3c1db51c22fdcdbe0675530d83228cc2494``); documentación oficial de Android (tiempos de espera de servicios en primer plano, tipos de servicio, ``PowerManager.WakeLock``, *wake locks* excesivos de Android vitals) y de Ktor (complemento CORS), consultada el 2026-11-29; las autoridades de ehangor citadas en cada sección. Solo se citan rutas, líneas y símbolos; no se copia código.
:Relación con ehangor: insumo de NEED-07, NEED-08, C09, UC-22, UC-23, del concepto candidato DC-28 y de las preguntas Q13 y Q15 del :doc:`modelo conceptual </analysis/domain-model>`, de los escenarios ES-08 y ES-10 de los :doc:`procesos </analysis/processes>` y del riesgo R-49. Amplía, sin sustituirlos, los §10.2 a §10.4 y §12.6 de la :doc:`investigación de inferencia local </knowledge-base/research/on-device-inference-analysis>` y corrige una clasificación de la :doc:`investigación de aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`.

1. Método, evidencia y referencias
----------------------------------

1.1 Niveles de evidencia
~~~~~~~~~~~~~~~~~~~~~~~~

Cada hallazgo declara su nivel (instrucción 1.4.2, §16). Abreviaturas de las tablas:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Abreviatura
     - Nivel
     - Qué prueba
   * - Dec
     - Declarado
     - Que el proyecto lo afirma (documento, comentario, cadena de interfaz); no que funcione
   * - Ins
     - Inspeccionado
     - Que el código lo contiene (``ruta:línea``, símbolo); no que se ejecute así
   * - Pru
     - Cubierto por pruebas
     - Que hay una prueba identificada cuyas aserciones se leyeron; **no se ejecutó**
   * - Doc
     - Documentación oficial de plataforma
     - Lo que afirma la documentación de Android o Ktor consultada; no verificado en un dispositivo
   * - II
     - Inferencia del investigador
     - Deducción razonada a partir de lo inspeccionado; puede ser falsa
   * - Prop
     - Propuesto
     - Juicio o alternativa para ehangor; no aprobado
   * - Res
     - Restringido
     - Evidencia condicionada por código no inspeccionable

Ningún hallazgo de este documento alcanza los niveles Ejecutado, Evaluado ni Cualificado.

1.2 Inspeccionabilidad de OGAM
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

El repositorio de OGAM declara un submódulo ``pro`` (``off-grid-ai/mobile-pro``, enlazado en ``1674d818014776596a83e3427c20fea2d423a277``) y doce dependencias ``file:../shared/packages/*`` de un repositorio hermano ``off-grid-ai/shared`` (``package.json:42-53``), entre ellas ``@offgrid/sync``. Ambos repositorios piden credenciales (``git ls-remote`` del 2026-11-29); el análisis de plataforma de esta misma instrucción lo corrobora. Consecuencias para este documento:

- ``createNativeSync`` (``src/services/sync/nativeSync.ts:145``) no tiene llamadores en ``src/``: el Personal Mesh se orquesta desde ``pro`` (II, búsqueda con ``git grep``).
- El emparejamiento, el *handshake*, la derivación de claves, la membresía y su revocación, el registro de operaciones y la reconciliación están en ``@offgrid/sync`` o en ``pro``: **no inspeccionables**. Lo que de ellos se diga procede de comentarios, documentación, nombres de símbolos importados o aserciones de pruebas que tampoco pueden ejecutarse sin esos repositorios (Res).
- Lo inspeccionable es el código nativo Android e iOS del canal de archivos y de la residencia en segundo plano, el cableado React Native y la inferencia remota contra servidores de la red local, que no forma parte del Personal Mesh.

1.3 Recuperación diferencial (§15)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Tema
     - Lo que ya existía (1.4.1)
     - Aporte de este documento
   * - Personal Mesh
     - Mención como afirmación del proyecto: «sincronización directa cifrada sin relay (puerto 37878)», Pro (:doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, fila de Off Grid AI del §6)
     - Código nativo inspeccionado, pruebas leídas por aserción, frontera pública/Pro, contradicciones internas (§2)
   * - Servidor de SmolChat
     - SmolChat clasificado como «biblioteca en proceso» sin servidor (misma investigación, tabla de integración del §3)
     - **Corrección:** biblioteca en proceso **más** servidor HTTP opcional en un servicio en primer plano; contrato, configuración y seguridad efectivos (§4 a §7)
   * - Equipos vinculados
     - Necesidades, restricciones y alternativas del teléfono que usa un PC (:ref:`inferencia local, §10.4 <knowledge-base-research-on-device-inference-analysis-companion>`); ES-10
     - Dirección inversa y simétrica (§9) y necesidades por resultado, no por cómputo (§10)
   * - Servicios en primer plano
     - Límite de 6 h cada 24 h de ``dataSync`` y ``mediaProcessing`` (:doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §9.4)
     - Tipos ``connectedDevice`` y ``specialUse``, *wake lock* con tope de 4 h, tabla de propiedades de continuidad (§8)
   * - AiPaca
     - ``llama-server`` como proceso aparte en un servicio ``specialUse``, ``127.0.0.1`` o ``0.0.0.0`` con clave de API (misma investigación, §5.4)
     - Se reutiliza como contraste en §7 y §8; no se reinspecciona

2. Personal Mesh de OGAM (§52)
------------------------------

2.1 Aspectos pedidos por la instrucción
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Lo observado
     - Público / Pro
     - Evidencia
   * - Alcance
     - Compartir datos directamente entre teléfono y computadora «sin relay»; requiere Pro activo en cada equipo
     - Pro
     - Dec ``docs/PERSONAL_MESH.md:3-8``
   * - Vinculación
     - Una vez, en la misma red Wi-Fi, con un código que muestra un equipo y se teclea en el otro; además, admisión silenciosa sin código de un equipo que ya pertenece a la misma licencia (``resolveMeshAdmission``)
     - Pro (lógica en ``@offgrid/sync``)
     - Dec ``PERSONAL_MESH.md:7``; Ins (cableado) ``src/services/sync/nativeSync.ts:75-81``, ``:219-240``; Pru ``__tests__/integration/sync/rnTransportPairing.test.ts:113-165``
   * - Descubrimiento
     - mDNS/NSD con ``react-native-zeroconf``; en iOS, además, ruta de proximidad (Nearby); reanuncio cuando cambia la dirección local (sondeo cada 15 s); dirección privada manual (VPN, *tailnet*) para un equipo ya emparejado
     - Público el cableado; orquestación Pro
     - Ins ``nativeSync.ts:40``, ``:153-163``, ``:205-263``, ``:311-323``; ``android/app/src/main/AndroidManifest.xml:7-8`` (``CHANGE_WIFI_MULTICAST_STATE``); Dec ``PERSONAL_MESH.md:45-62``
   * - Identidad
     - Instalación registrada contra la licencia en un proveedor externo de licencias (Keygen): «1 of 5 registered», sustitución del equipo menos activo, funcionamiento con el proveedor caído
     - Pro
     - Ins ``src/config/keygen.ts:12-15``; Dec ``docs/PERSONAL_MESH_TEST_MATRIX.csv`` filas 1 a 6, 27 a 29 y 37 a 39
   * - Autenticación
     - Secreto compartido derivado en el emparejamiento; la prueba comprueba que ambos lados obtienen el mismo ``sharedSecret`` y que un mensaje de aplicación llega íntegro; «Real NaCl handshake» es un comentario
     - Pro (``@offgrid/sync``)
     - Pru ``rnTransportPairing.test.ts:149-163`` (no ejecutable sin ``@offgrid/sync``); Res
   * - Autorización
     - Equipos del mismo asiento de licencia; no se localizó una autorización por operación en código público. Las tareas de computadora se dirigen a **un** escritorio nombrado (§3)
     - Pro
     - Res; Pru ``__tests__/integration/pro/companionTaskRouting.integration.test.ts:1-80``
   * - Visibilidad
     - Dos controles independientes: «Discoverable to new devices» (anunciarse para nuevos emparejamientos) y «Find nearby devices» (buscar); el modo oculto persiste tras reiniciar sin anunciarse antes
     - Público el cableado (``setDiscoverable``, ``setBrowsing``)
     - Dec ``PERSONAL_MESH.md:14-27``; Ins ``nativeSync.ts:411-423``
   * - Cifrado
     - Mensajes: según la documentación, tráfico cifrado entre emparejados (no inspeccionable). Archivos: AES-GCM por tramas, autenticando orden y final (§2.2)
     - Archivos: nativo público; clave desde Pro
     - Dec ``PERSONAL_MESH.md:13-14``; Ins ``android/app/src/main/java/ai/offgridmobile/sync/BlobFrameCipher.kt:20-98``
   * - Comunicación
     - TCP directo en el puerto 37878 (configurable 1024 a 65535, igual en todos los equipos, con reinicio); en Android, si el puerto está ocupado, reintento en un puerto efímero que se anuncia; canal HTTP aparte para archivos grandes
     - Mixto
     - Dec ``PERSONAL_MESH.md:29-41``; Ins ``nativeSync.ts:351-364``; ``BlobServer.kt``
   * - Persistencia
     - Pares emparejados, membresía y revocaciones pendientes en persistencias inyectadas; base ``offgrid-sync.sqlite``
     - Pro
     - Ins (interfaces) ``nativeSync.ts:42-83``; Pru (nombre de la base) ``companionTaskRouting.integration.test.ts``; Res
   * - Sincronización
     - Entidades: proyecto, conversación, mensaje, documento de conocimiento, archivo compartido, notas, ajustes de modelo, lanzamiento, ejecución y control de tareas, preferencias de escritura. Los ajustes que describen el **dispositivo** (backend, NPU, OpenCL, decodificación especulativa) no se sincronizan deliberadamente
     - Entidades públicas; motor Pro
     - Ins ``src/services/sync/mutation.ts:25-45``, ``:146-158``
   * - Revocación
     - «Evict»: libera el asiento y, si el equipo está desconectado, deja la limpieza de credenciales en cola hasta que vuelva; la interfaz no debe decir que se borró
     - Pro
     - Ins (firmas) ``nativeSync.ts:102-108``; Dec matriz filas 22 a 26; Res
   * - Restricciones
     - Pro obligatorio; misma red para emparejar; identidad dependiente de un proveedor comercial externo; iOS sin ejecución indefinida en segundo plano (unos 30 s); repositorios privados para construir y probar
     - —
     - Dec ``PERSONAL_MESH.md:7-11``; Ins ``ios/MeshResidencyModule.swift:7-17``, ``:28-33``

2.2 Canal de archivos (inspeccionado)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

El canal rápido para archivos grandes (modelos, archivos compartidos) es la parte del Personal Mesh mejor inspeccionable:

- **El receptor aloja.** El equipo que recibe abre un ``ServerSocket(0)`` (puerto efímero, sin dirección de enlace explícita: todas las interfaces) solo mientras hay una transferencia pendiente, y lo cierra cuando no queda ninguna: «an open port with no purpose is only exposure» (Ins ``BlobServer.kt:47-70``). El emisor solo necesita una conexión saliente.
- **Superficie mínima.** Solo ``PUT /blob/<requestId>``; un *token* Bearer de un solo uso comparado en tiempo constante y con caducidad; cualquier error responde ``404`` (Ins ``BlobServer.kt:86-101``, ``:163-173``, ``:203-227``).
- **Integridad por trama.** AES/GCM sin relleno, etiqueta de 128 bits, *nonce* de 12 bytes con el índice de la trama en sus últimos cuatro, y datos asociados con el índice y una marca de última trama, de modo que ni el orden ni la longitud pueden cambiar sin que falle la etiqueta (Ins ``BlobFrameCipher.kt:62-91``). Cada trama se verifica antes de escribirse; el tamaño final debe coincidir; un fallo descarta lo recibido (y trunca el archivo si no puede borrarlo) (Ins ``BlobServer.kt:98``, ``:117-160``).
- **Sin TLS.** El transporte es HTTP en claro con la carga cifrada en la aplicación; la clave no viaja: se deriva del secreto de emparejamiento en ``@offgrid/sync`` (Ins ``BlobCrypto.kt:10-12``; la derivación es Res).
- **Memoria acotada.** El emisor cifra trama a trama con longitud fija declarada para que ``HttpURLConnection`` no acumule el cuerpo (Ins ``BlobUploader.kt:57``); una cancelación desconecta la conexión en curso (``:31``).
- **Reanudación existe pero no está probada.** El código acepta un desplazamiento en tramas enteras (Ins ``BlobServer.kt:130-148``; ``BlobUploader.kt:77``), y la prueba de extremo a extremo declara «RESUME IS STILL UNTESTED»; el comentario del emisor documenta un error real de reanudación corregido (``InputStream.skip`` sustituido por un ``seek`` absoluto) (Dec ``BlobUploader.kt:64-77``; ``BlobChannelE2ETest.kt:68-76``).

2.3 Pruebas indicadas por la instrucción: aserciones
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Prueba
     - Qué afirma
     - Qué no demuestra
   * - ``android/app/src/test/java/ai/offgridmobile/sync/BlobChannelE2ETest.kt`` (Robolectric, sdk 34)
     - Cuatro trayectos con una carga de 10 MiB en tramas de 4 MiB (la última corta): Android→Mac y Mac→Android con SHA-256 idéntico del archivo recibido (``:47-97``, ``:100-155``); un archivo sellado con **otro** emparejamiento se rechaza y no deja nada en disco (``:158-212``); Android→iPhone con SHA-256 idéntico (``:222-271``). Todo por ``127.0.0.1``
     - **Los cuatro casos llaman a** ``assumeTrue`` **y se saltan** si falta el *bundle* del anfitrión de escritorio (``:48``, ``:101``, ``:159``, ``:224``), que se construye desde ``pro/main/sync/blob-channel-host.ts`` del repositorio de escritorio (submódulo privado) y desde ``@offgrid/sync`` (privado) (``scripts/blob-e2e/bundle-desktop-host.sh:8-21``). En un entorno público la prueba termina en verde sin probar nada. No cubre reanudación, redes reales, interrupción ni rendimiento
   * - ``android/app/src/test/java/ai/offgridmobile/sync/MeshResidencyServiceTest.kt`` (Robolectric, sdk 34)
     - Tipo ``connectedDevice`` en la constante y en el manifiesto; permisos ``FOREGROUND_SERVICE_CONNECTED_DEVICE`` y ``CHANGE_WIFI_MULTICAST_STATE`` (``:45-76``); ``begin`` resuelve ``background`` (``:78-101``); ``onTimeout`` retira el primer plano y la notificación y detiene el servicio, y un nuevo inicio vuelve a ``starting`` (``:103-130``); reinicio con *intent* nulo → ``START_NOT_STICKY`` (``:132-143``); *timeout* → ``foreground_only``/``timed_out`` (``:145-161``); parada inesperada → ``foreground_only``/``unavailable`` (``:179-195``); paradas antes o durante la promoción esperan para no provocar el fallo del sistema por promoción tardía (``:197-274``); inicio rechazado → ``foreground_only`` (``:276-287``)
     - Ciclo de vida del servicio en un simulador de Android: no prueba que los *sockets* sigan vivos, que el proceso sobreviva a la presión de memoria ni los límites reales del sistema

2.4 Residencia en segundo plano
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``MeshResidencyService`` (Ins ``android/app/src/main/java/ai/offgridmobile/sync/MeshResidencyService.kt``) mantiene alcanzable el equipo con la aplicación en segundo plano: servicio en primer plano de tipo ``connectedDevice`` (``:100-101``), canal silencioso de importancia baja (``:137-152``), ``START_NOT_STICKY`` porque los *sockets* pertenecen al motor JavaScript y un reinicio solo del servicio mostraría una alcanzabilidad falsa (``:61-63``), ``onTimeout`` atendido (``:66-70``), generaciones para descartar inicios obsoletos y un plazo de promoción de 5 s (``:103``, ``:164-213``). No adquiere *wake lock*. El módulo declara alcanzabilidad indefinida en Android (``backgroundGraceSeconds`` nulo, ``MeshResidencyModule.kt:23-29``) y el de iOS declara ``survivesBackground: false`` con unos 30 s de gracia (``ios/MeshResidencyModule.swift:7-17``, ``:28-33``). Los estados ``foreground_only`` con motivo (``promotion_denied``, ``promotion_timeout``, ``timed_out``, ``unavailable``) hacen visible que la alcanzabilidad se perdió en vez de seguir mostrando «Connected» (Ins ``src/services/sync/nativeMeshResidency.ts:28-37``).

2.5 Contradicciones internas de OGAM
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- ``src/services/sync/nativeMeshResidency.ts:7-9`` dice que Android mantiene un servicio ``dataSync``; el código nativo y la prueba usan ``connectedDevice``.
- La fila 21 de ``docs/PERSONAL_MESH_TEST_MATRIX.csv`` anota «START_STICKY path»; el servicio devuelve ``START_NOT_STICKY`` (``MeshResidencyService.kt:63``) y la prueba lo afirma.
- La matriz tiene 48 casos manuales y **ninguno tiene resultado** registrado; las columnas de plataforma solo contienen «n/a» en 14 filas. Es un plan, no evidencia de ejecución.

2.6 Inferencia remota en OGAM, fuera del Personal Mesh
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

En el núcleo público, el teléfono usa servidores compatibles con OpenAI de la red local (Ollama en 11434, LM Studio en 1234, la pasarela de Off Grid AI Desktop en 7878) encontrados por barrido de la subred con 2 s por sondeo (Ins ``src/services/networkDiscovery.ts:4-5``, ``:36-55``). La política de transporte admite HTTPS en cualquier dirección y HTTP solo en direcciones privadas, Tailscale, ``.local`` o nombres de una etiqueta; **la clave Bearer se envía en claro por HTTP en la red local** (diseño declarado, porque la pasarela de escritorio sirve HTTP); el descubrimiento automático nunca lleva una credencial guardada a un destino en claro y se rechazan las redirecciones (Ins ``src/services/remoteTransportPolicy.ts:1-82``). La búsqueda en la base de conocimiento del escritorio emparejado usa esa misma pasarela con su clave (Ins ``src/services/pairedComputerSearch.ts:1-32``). La 1.4.1 registró un servidor local con clave y límites de conexiones en PocketPal AI (``src/services/localApiServer/`` en ``25b1c1c``), no en OGAM: en el núcleo público de OGAM ``25ed01f`` no aparece ``localApiServer`` (``git grep``) ni otro servidor de inferencia (:doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §14.3). *Corregido por la coordinación (1.4.2): la redacción anterior atribuía ese servidor a OGAM.*

3. Separación conceptual (§53)
------------------------------

Qué implementa realmente cada referencia. «Sí» exige código inspeccionado o una prueba identificada; lo no inspeccionable se marca.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Capacidad
     - Personal Mesh (OGAM)
     - Resto de OGAM
     - SmolChat
     - ehangor hoy
   * - Device Pairing
     - Sí (código o licencia); lógica Res
     - —
     - No
     - No
   * - Device Discovery
     - Sí: mDNS/NSD, proximidad en iOS, dirección manual (Ins)
     - Barrido de subred de servidores LLM (Ins)
     - No: el Usuario copia la URL que muestra la pantalla
     - No
   * - Device Authentication
     - Sí, por secreto de emparejamiento; Res
     - Clave Bearer opcional hacia servidores remotos (Ins)
     - **No** (§7)
     - No
   * - Device Authorization
     - Pertenencia al asiento de licencia; por operación: no localizada
     - —
     - No
     - No
   * - Data Synchronization
     - Sí: proyectos, conversaciones, documentos, archivos, ajustes de intención, tareas (Ins de entidades; motor Res)
     - —
     - No
     - No; UC-22 exporta e importa jobs, no sincroniza (BR-36)
   * - Result Portability
     - Sí como efecto de la sincronización y del canal de archivos; la identidad del resultado es la del registro sincronizado (Res)
     - —
     - No
     - Parcial: la petición tiene identidad portable (BR-32); el resultado no (Q15)
   * - Remote Inference
     - No como función del Mesh
     - Sí: servidores compatibles con OpenAI en la red local y en la nube (Ins)
     - Sí, como **proveedor**: otro equipo usa el modelo del teléfono por HTTP (§4)
     - No
   * - Job Delegation
     - Sí: tarea de computadora dirigida a un escritorio nombrado, con el resultado sincronizado de vuelta (Pru de ``pro``)
     - Trabajos remotos de vídeo con el mismo identificador al reintentar (Dec, 1.4.1)
     - No
     - No (ES-10 lo plantea como necesidad)
   * - Distributed Inference
     - **No** encontrada
     - **No** encontrada
     - **No**
     - No
   * - Resource Sharing
     - Transferencia de modelos entre equipos (``registerTransferredModel``, Ins parcial ``src/services/modelManager/index.ts:332``)
     - Uso del modelo de otro equipo vía inferencia remota
     - Uso del modelo del teléfono vía su servidor
     - No

**Conclusiones.** (1) El Personal Mesh es **sincronización y transferencia** entre equipos emparejados con delegación de tareas a un destino nombrado; no es inferencia distribuida ni un mecanismo genérico de ejecución remota. (2) La inferencia remota de OGAM es independiente del Mesh y usa otro canal (HTTP con clave). (3) El servidor de SmolChat es inferencia remota sin emparejamiento, sin descubrimiento y sin autenticación. (4) Ninguna referencia reparte el cómputo de una misma inferencia entre equipos: cada ejecución ocurre entera en un equipo (II sobre la ausencia, búsqueda en el código accesible).

4. Servidor de inferencia de SmolChat (§75)
-------------------------------------------

Rutas bajo ``app/src/main/java/io/shubham0204/smollmandroid/``; Ktor 3.0.2 con el motor CIO (``app/build.gradle.kts:144-150``). Ninguna prueba cubre el servidor (en el repositorio solo hay ``ExampleUnitTest``, ``HFModelTests``, ``SmolLMTest`` y ``SmolVectorDBTests``): el nivel máximo es Ins. **Código existente no es funcionalidad cualificada.**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Fase
     - Comportamiento
     - Evidencia
   * - Inicialización
     - La pantalla actualiza la configuración e inicia ``OpenAIServerService`` con ``startForegroundService`` y un *intent* con puerto, host, modelo, contexto e hilos; el servicio pasa a primer plano, adquiere el *wake lock* y lanza ``startServer`` en su ámbito de corrutinas
     - Ins ``ui/screens/manage_server/ManageServerViewModel.kt:88-91``; ``server/OpenAIServerService.kt:61-108``, ``:205-215``
   * - Configuración
     - ``ServerConfig`` con valores por omisión; temperatura y min-p no viajan en el *intent* (§6)
     - Ins ``server/OpenAIServerManager.kt:66-74``; ``OpenAIServerService.kt:62-74``
   * - Selección de modelo al iniciar
     - El de la configuración o el primero de la base de datos
     - Ins ``OpenAIServerManager.kt:155-159``
   * - Carga
     - Se carga **antes** de abrir el puerto, con ``storeChats=false``, plantilla Jinja del modelo si la tiene, ``useMmap=true``, ``useMlock=false``; la instancia ``SmolLM`` del servidor es distinta de la del chat
     - Ins ``OpenAIServerManager.kt:98``, ``:589-625``; ``llm/SmolLMManager.kt:44``
   * - Solicitud
     - Borra el historial nativo, añade todos los mensajes salvo el último como sistema, asistente o usuario, y usa **el último, sea cual sea su rol,** como consulta
     - Ins ``OpenAIServerManager.kt:318-330``
   * - Streaming
     - SSE: fragmento inicial con el rol, fragmentos ``delta.content``, fragmento final con ``finish_reason`` y ``data: [DONE]``
     - Ins ``OpenAIServerManager.kt:335-417``
   * - Serialización
     - ``kotlinx.serialization`` con claves desconocidas ignoradas, valores por omisión codificados y nulos omitidos
     - Ins ``OpenAIServerManager.kt:105-109``; ``server/OpenAIApiModels.kt:24-120``
   * - Respuestas
     - Sin streaming: un mensaje completo con ``usage`` calculado como contexto usado menos piezas generadas
     - Ins ``OpenAIServerManager.kt:440-492``
   * - Errores
     - ``400`` por JSON inválido o mensajes vacíos; ``500`` ``server_error`` si no hay modelos, falla la carga o falla la inferencia. Un error **después** de las cabeceras SSE solo se registra: el cliente recibe un flujo truncado sin ``[DONE]``
     - Ins ``OpenAIServerManager.kt:259-316``, ``:429-437``, ``:493-509``
   * - Cancelación
     - No hay operación de cancelación ni identidad de solicitud. En streaming, si la escritura falla, el flujo termina y ``stopCompletion`` se llama en el ``finally``; sin streaming nada observa la desconexión y la generación sigue reteniendo el *mutex*
     - Ins ``smollm/src/main/java/io/shubham0204/smollm/SmolLM.kt:268-280``; II para la ausencia de detección sin streaming
   * - Liberación
     - ``stopServer`` espera el *mutex* (una generación en curso retrasa la parada, II), detiene Ktor (500 ms de gracia, 1 s de límite), cierra el modelo y marca el estado
     - Ins ``OpenAIServerManager.kt:516-546``
   * - Terminación
     - Acción «Stop» de la notificación o de la pantalla → para, libera, retira el primer plano, ``START_NOT_STICKY``. ``onDestroy`` para y cancela el ámbito. El inicio devuelve ``START_STICKY``: si el sistema recrea el servicio con *intent* nulo, ninguna rama lo atiende y queda un servicio sin servidor ni primer plano (II)
     - Ins ``OpenAIServerService.kt:52-59``, ``:111-119``

5. Contrato HTTP efectivo (§76)
-------------------------------

Subconjunto **mínimo** de la forma de la API de OpenAI; no es compatible con ella en general.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Ruta
     - Comportamiento efectivo
     - Diferencias y límites
     - Evidencia
   * - ``GET /health``
     - ``{"status":"ok","loaded_model":<nombre o ausente>}``
     - Siempre ``ok`` si el proceso responde; revela el modelo cargado
     - Ins ``OpenAIServerManager.kt:218-228``; ``OpenAIApiModels.kt:116-120``
   * - ``GET /openapi.json``
     - Texto constante OpenAPI 3.1.0
     - No se describe a sí misma; no declara ``temperature``, ``min_p`` ni esquemas de respuesta ni de seguridad; el enum de roles omite ``developer``, que el código acepta
     - Ins ``OpenAIApiModels.kt:122-206``
   * - ``GET /v1/models``
     - **Todos** los modelos descargados; ``id`` = nombre del modelo; ``created`` = hora de la petición; ``owned_by`` fijo
     - ``created`` no es estable; ``id`` no incluye revisión ni archivo
     - Ins ``OpenAIServerManager.kt:241-256``; ``OpenAIApiModels.kt:95-102``
   * - ``POST /v1/chat/completions``
     - Campos ``model``, ``messages`` (``role``, ``content`` solo cadena), ``temperature``, ``min_p``, ``max_tokens``, ``stream``
     - Sin ``n``, ``top_p``, ``stop``, ``tools``, ``response_format``, ``seed`` ni ``logprobs`` (se ignoran por ``ignoreUnknownKeys``); contenido en partes (texto e imagen) no deserializa (II por el tipo); ``max_tokens`` cuenta **emisiones del flujo**, no tokens del tokenizador (II); ``usage`` solo sin streaming
     - Ins ``OpenAIApiModels.kt:24-38``; ``OpenAIServerManager.kt:361-394``, ``:441-485``

**Identidad del modelo.** Un nombre desconocido no produce error: se usa el cargado, el configurado o el primero, y la respuesta lleva el nombre real (Ins ``OpenAIServerManager.kt:557-567``). Cambiar ``temperature`` o ``min_p`` entre solicitudes provoca una **recarga completa** del modelo (``:572-585``).

**Concurrencia.** Un ``Mutex`` de corrutinas serializa toda inferencia, carga, inicio y parada (Ins ``OpenAIServerManager.kt:97``, ``:143``, ``:295``, ``:518``). No hay cola visible, límite de espera, ``429`` ni ``503``: las solicitudes concurrentes esperan sin plazo (II). No hay reutilización de la caché KV entre solicitudes (II por el borrado del historial).

6. Configuración del servidor (§77)
-----------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Parámetro
     - Valor por omisión y dónde
     - Cómo se modifica
   * - Puerto
     - 8080: ``ServerConfig`` (``OpenAIServerManager.kt:67``) y *extra* del servicio (``OpenAIServerService.kt:62``)
     - Campo de la pantalla, acotado a 1024–65535 (``ManageServerActivity.kt:859-873``)
   * - Host
     - ``0.0.0.0`` en ambos lugares (``OpenAIServerManager.kt:68``; ``OpenAIServerService.kt:63``)
     - Solo dos opciones: «LAN (0.0.0.0)», preseleccionada, y «Localhost (127.0.0.1)» (``ManageServerActivity.kt:555-600``; ``res/values/strings.xml:137-138``)
   * - Contexto
     - 2048 (``OpenAIServerManager.kt:70``; ``OpenAIServerService.kt:65``); la pantalla lo inicializa con el contexto del primer modelo limitado a 4096 (``ManageServerViewModel.kt:70-79``)
     - Campo, mínimo 256
   * - Hilos
     - 4 (``OpenAIServerManager.kt:71``; ``OpenAIServerService.kt:66``)
     - Campo, acotado a 1–16
   * - Temperatura
     - 0,8 (``OpenAIServerManager.kt:72``)
     - **No configurable en la pantalla** ni transmitido por el *intent*: solo por el campo ``temperature`` de cada solicitud, con recarga
   * - Min-p
     - 0,1 (``OpenAIServerManager.kt:73``)
     - Ídem con ``min_p``

La configuración vive en el estado en memoria de un ``@Single``: no se persiste y vuelve a los valores por omisión tras la muerte del proceso (Ins ``OpenAIServerManager.kt:94-121``; II sobre la ausencia de persistencia por búsqueda). Estos valores **no** son una configuración recomendada para ehangor (§77).

7. Seguridad del servidor (§78)
-------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Situación efectiva
     - Evidencia
   * - Exposición
     - ``0.0.0.0`` por omisión: todas las interfaces, incluidas Wi-Fi, punto de acceso, USB y VPN; la dirección mostrada prefiere ``wlan``, ``ap``, ``eth`` y ``rndis``
     - Ins ``OpenAIServerManager.kt:161-166``, ``:628-660``
   * - CORS
     - ``anyHost()`` con ``GET``, ``POST`` y ``OPTIONS`` y cabeceras ``Content-Type`` y ``Authorization`` permitidas: cualquier origen web puede leer las respuestas. Ktor documenta que ``anyHost`` admite peticiones de origen cruzado desde cualquier origen y que el complemento solo configura orígenes, métodos y cabeceras
     - Ins ``OpenAIServerManager.kt:167-174``; Doc Ktor «CORS»
   * - Autenticación efectiva
     - **Ninguna.** Ninguna ruta lee ``Authorization`` ni otra credencial. Permitir la cabecera en CORS solo deja que un navegador la envíe; no autentica nada
     - Ins (las cuatro rutas, ``OpenAIServerManager.kt:218-514``)
   * - Autorización
     - Ninguna: todo cliente que alcance el puerto puede listar modelos e inferir
     - Ins
   * - Cifrado
     - Ninguno: HTTP en claro; prompts y respuestas viajan legibles por la red
     - Ins (``http://`` en ``OpenAIServerService.kt:78``)
   * - Identidad del cliente
     - No se registra: el registro guarda hora, método, ruta, estado y detalle, no la dirección del cliente
     - Ins ``OpenAIServerManager.kt:127-140``
   * - Límites
     - Ninguno de tamaño de cuerpo, número o longitud de mensajes, tasa o tiempo; un cliente puede retener el *mutex* indefinidamente
     - Ins por ausencia; II sobre la denegación de servicio
   * - Redes no confiables
     - Ninguna protección propia: en una Wi-Fi pública u hotel cualquier equipo de la red alcanza el modelo; una página web abierta en un navegador de esa red, **o en el propio teléfono contra** ``127.0.0.1``, puede usarlo por CORS
     - II a partir de lo inspeccionado y de la semántica de CORS; no ejecutado
   * - Información revelada
     - Nombres de todos los modelos descargados (``/v1/models``) y del cargado (``/health``)
     - Ins
   * - Consentimiento
     - El propietario arranca el servidor a mano y ve una notificación persistente con la URL; la pantalla describe la LAN como una opción más, sin advertencia
     - Ins ``OpenAIServerService.kt:79-87``, ``:159-190``; ``strings.xml:127``, ``:137``, ``:176``
   * - Revocación
     - Solo parar el servidor; no hay clientes conocidos que revocar
     - Ins
   * - Privacidad del registro
     - El registro no guarda el contenido de las solicitudes, salvo el mensaje de una excepción de deserialización
     - Ins ``OpenAIServerManager.kt:264-275``

**Contraste.** AiPaca expone ``llama-server`` en ``127.0.0.1`` por omisión y en ``0.0.0.0`` solo si se habilita la LAN, con clave de API (1.4.1, §5.4). OGAM rechaza HTTP hacia direcciones públicas y no lleva credenciales a destinos en claro por descubrimiento automático (§2.6). El canal de archivos de OGAM abre su puerto solo mientras hay una transferencia y exige un *token* de un solo uso (§2.2). SmolChat no tiene ninguna de esas medidas. **No se arrancó el servidor ni se hizo ningún experimento**: los hallazgos de esta tabla son de inspección y no requieren corroboración dinámica para la disposición; una corroboración, si se pidiera, debería hacerse solo en *loopback* aislado.

8. Servicios en primer plano de Android (§79)
---------------------------------------------

8.1 Elementos observados
~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - SmolChat (servidor)
     - OGAM (residencia del Mesh)
   * - Android ``Service``
     - ``OpenAIServerService``, no exportado
     - ``MeshResidencyService``
   * - Tipo de servicio en primer plano
     - ``specialUse`` con la propiedad ``PROPERTY_SPECIAL_USE_FGS_SUBTYPE`` «Local OpenAI/OpenAPI compatible LLM HTTP inference server» (``AndroidManifest.xml:67-74``)
     - ``connectedDevice`` (``MeshResidencyService.kt:100-101``)
   * - Canal de notificación
     - Importancia baja, notificación persistente con URL y acción «Stop» (``OpenAIServerService.kt:142-190``)
     - Importancia baja, silenciosa, persistente (``MeshResidencyService.kt:137-162``)
   * - ``CoroutineScope`` y ``SupervisorJob``
     - Dos ámbitos ``SupervisorJob() + Dispatchers.IO``: el del servicio, cancelado en ``onDestroy``, y el del gestor, que no se cancela nunca (es un ``@Single``) (``OpenAIServerService.kt:41``, ``:117``; ``OpenAIServerManager.kt:96``)
     - No usa corrutinas: candados y callbacks
   * - *Wake lock* parcial
     - ``PARTIAL_WAKE_LOCK`` adquirido con un tope de 4 h (``OpenAIServerService.kt:121-130``)
     - Ninguno
   * - Inicio
     - ``startForegroundService`` y ``startForeground`` inmediato en ``onStartCommand``
     - Ídem, con generación y plazo de promoción de 5 s
   * - Detención
     - Acción de parada o ``onDestroy``
     - ``stop`` que espera a la promoción pendiente
   * - Liberación
     - Para Ktor, cierra el modelo, libera el *wake lock*
     - Retira primer plano y notificación
   * - Reinicio tras terminar el proceso
     - ``START_STICKY`` sin rama para *intent* nulo (§4)
     - ``START_NOT_STICKY`` deliberado
   * - ``onTimeout``
     - No implementado
     - Implementado

8.2 Verificación del *wake lock* de 4 h
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- La documentación de ``PowerManager.WakeLock.acquire(long timeout)`` dice que el bloqueo «will be released after the given timeout expires» (Doc). El *wake lock* de SmolChat es por tanto un **tope de seguridad**: si el Usuario no para el servidor, a las 4 h el sistema lo libera solo y no se renueva; el servicio y el puerto siguen, pero la CPU puede dormir con la pantalla apagada y las solicitudes dejar de atenderse a tiempo (II). No garantiza 4 h de servicio ni continuidad después.
- Android vitals considera excesivos los *wake locks* parciales que suman 2 h o más en 24 h, cuenta los mantenidos en segundo plano o con un servicio en primer plano y no exime a estos; por encima del 5 % de sesiones puede afectar a la visibilidad en Google Play (Doc «Excessive partial wake locks»). Un servidor que retenga el *wake lock* hasta su tope superaría ese umbral (II).
- El límite de 6 h cada 24 h con ``onTimeout`` se aplica **solo** a ``dataSync`` y ``mediaProcessing`` para aplicaciones con *target* 35 o superior; ``shortService`` tiene límites propios (Doc «Foreground service timeouts»). ``specialUse`` no tiene prerrequisitos de ejecución pero su caso de uso se revisa en Play Console; ``connectedDevice`` exige, entre otros, permisos de red como ``CHANGE_WIFI_MULTICAST_STATE`` y está pensado para interacciones con dispositivos externos (Doc «Foreground service types»). La afirmación de OGAM de que ``connectedDevice`` no está sujeto al presupuesto de 6 h coincide con esa documentación; su uso para una conexión entre equipos propios es una interpretación del proyecto que solo la revisión de Play confirmaría (II).
- Esto **amplía sin contradecir** la :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §9.4: el presupuesto de 6 h afecta a ``dataSync`` y ``mediaProcessing``; otros tipos evitan ese presupuesto pero no la terminación por memoria, la revisión de la tienda ni los límites de energía.

8.3 Propiedades de continuidad
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Propiedad
     - Significado
     - SmolChat
     - OGAM Mesh
     - Qué aporta un servicio en primer plano
   * - Background execution
     - Continuar sin interfaz visible
     - Sí mientras viva el servicio (Ins)
     - Sí en Android; unos 30 s en iOS (Ins)
     - Lo permite, con notificación obligatoria
   * - Persistent execution
     - Conservar el estado necesario
     - No: configuración y estado en memoria (Ins)
     - Pares y membresía persistidos (Res)
     - Nada: la persistencia es del producto
   * - Process recovery
     - Recuperación tras terminar el proceso
     - No: ``START_STICKY`` sin rama para *intent* nulo (II)
     - No deliberadamente: ``START_NOT_STICKY``; el motor se rehace al abrir la aplicación (Ins)
     - Nada: el sistema puede matar el proceso por memoria aunque tenga mayor prioridad
   * - Job resumption
     - Continuar desde resultados parciales
     - No: una solicitud interrumpida se pierde (Ins)
     - Transferencias con desplazamiento en código, no probadas (Ins, §2.2)
     - Nada: exige identidad del trabajo y resultados parciales persistidos
   * - Uninterrupted inference
     - Ausencia de interrupción
     - No garantizada: *wake lock* con tope, presión de memoria, parada del Usuario (II)
     - No aplica (no infiere)
     - Nada: un servicio en primer plano **no** garantiza continuidad indefinida

**Conclusión.** Un servicio en primer plano compra visibilidad y prioridad, no persistencia, recuperación ni reanudación. En ehangor esas tres son responsabilidades de los mecanismos ya existentes (cola persistente y recuperación, UC-06; reanudación de jobs; R-33 para las limitaciones móviles) y no del tipo de servicio (EXTENDS_EXISTING).

9. El teléfono como proveedor de recursos (§80)
-----------------------------------------------

Solo necesidades, restricciones y alternativas; ningún protocolo, API, servidor ni rol fijo de cliente o servidor. La dirección PC→teléfono ya está en el :ref:`§10.4 de la investigación de inferencia local <knowledge-base-research-on-device-inference-analysis-companion>` y en ES-10.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Escenario
     - Necesidad del Usuario
     - Restricciones
     - Alternativas a investigar
     - Referencia observada
   * - Una computadora usa un modelo instalado en el teléfono
     - Procesar en la computadora con un modelo que solo está en el teléfono (por ejemplo, porque lo descargó ahí o porque la computadora no tiene aceleración adecuada)
     - Batería, temperatura y memoria del teléfono; el teléfono deja de estar disponible si se bloquea, cambia de red o el sistema lo suspende (iOS: unos 30 s); servicio en primer plano con notificación en Android; exposición de red (§7)
     - Ejecutar en el teléfono y devolver el resultado; copiar el modelo a la computadora si su licencia y su formato lo permiten (transferencia de modelo, como OGAM); no usar el teléfono
     - SmolChat (servidor HTTP); OGAM (transferencia de modelos)
   * - Un teléfono usa otro teléfono autorizado
     - Procesar en el teléfono con más memoria o con el modelo necesario
     - Ambos con batería y temperatura limitadas; sistemas que suspenden en segundo plano; descubrimiento en red local con permisos (II)
     - Igual que el anterior; transferencia de resultados en lugar de cómputo
     - OGAM: canal de archivos Android→iPhone probado en su prueba de extremo a extremo (Pru, que se salta sin repositorios privados)
   * - Un dispositivo produce resultados mientras otro los consume
     - Transcribir o traducir en un equipo y leer, escuchar o reproducir en otro, después o a la vez
     - El consumidor no necesita el modelo; el productor puede no estar disponible cuando el consumidor lo pide
     - Portabilidad de resultados (§10): copia explícita, exportación e importación, sincronización
     - OGAM: sincronización de conversaciones y documentos; ``taskRun`` sincronizado de vuelta
   * - Cambio de responsabilidad según la actividad
     - El mismo equipo obtiene contenido en una actividad y procesa en otra; un teléfono procesa transcripción pero pide el doblaje a la computadora
     - Ningún equipo es siempre cliente ni siempre proveedor; la decisión depende de la actividad, del modelo disponible y de los recursos en ese momento
     - Destino de ejecución elegido por operación (DC-28, Q13); preferencia local cuando cumple calidad y recursos (inferencia local, §10.3)
     - OGAM: la tarea de computadora nombra su destino; los ajustes de dispositivo no se sincronizan
   * - Equipos con distintas familias de modelos
     - Que un resultado indique con qué modelo y en qué equipo se obtuvo, y que el producto no suponga que todos los equipos tienen los mismos modelos
     - El nombre del modelo no basta para la identidad (SmolChat usa el nombre; ``created`` no es estable); un resultado obtenido con otro modelo no es intercambiable sin decirlo (BR-55 (1))
     - Procedencia con modelo y revisión (DC-18 y contenido mínimo de procedencia del modelo conceptual); capacidades declaradas por equipo
     - OGAM: no sincroniza backend ni NPU porque «describen el dispositivo»

**Inferencia remota no exige procesamiento distribuido.** En todos los escenarios la operación ocurre entera en un equipo; lo que cruza la red son entradas, resultados o modelos. Ninguna referencia investigada reparte una inferencia entre equipos y ninguna necesidad registrada de ehangor lo pide (§4 de la instrucción prohíbe la infraestructura distribuida sin justificación funcional). **Disposición:** EXTENDS_EXISTING sobre ES-10 y NEED-07; la elección de destinos es la pregunta Q13.

10. Necesidades independientes del mecanismo (§54)
--------------------------------------------------

Lo que el Usuario necesita en cada escenario, cualquiera que sea el transporte (archivo copiado, exportación, sincronización, red local). No se diseñan protocolos.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Escenario (§54)
     - Necesidad independiente del mecanismo
     - Autoridad existente
     - Cobertura (§98)
   * - Obtener contenido desde un dispositivo
     - Que la petición conserve su identidad al pasar a otro equipo
     - BR-32 (identidad portable de la petición); UC-22 (exportar e importar jobs)
     - Cubierta para la petición
   * - Procesarlo desde otro
     - Que el medio llegue al equipo que procesa; trasladar la cola no traslada los archivos
     - ES-08; UC-22 (rutas informativas, A4); BR-36
     - Parcialmente cubierta: el traslado del medio no tiene caso de uso
   * - Consultar los resultados posteriormente
     - Que el resultado conserve identidad, procedencia y revisiones fuera de la instalación que lo produjo
     - Q15; tabla de propiedades del modelo conceptual («Portabilidad entre dispositivos: Insuficiente»)
     - No cubierta (pendiente de Q15)
   * - Conservar transcripciones sin conservar los modelos
     - Que un resultado sea utilizable sin el modelo que lo generó y que su procedencia lo nombre
     - BR-55 (4) (reutilización); contenido mínimo de la procedencia (modelo y revisión); perfil «consumo y estudio» sin modelos (inferencia local, §10.5); R-48
     - Cubierta en orientación; la procedencia es candidata
   * - Utilizar traducciones sin repetir inferencia
     - Que la reutilización compruebe la misma especificación (modelo incluido) en vez de recalcular
     - BR-55 (4); UC-33 A1
     - Cubierta en la instalación; fuera de ella depende de Q15
   * - Reproducir audio generado en otro equipo
     - Que el audio generado se pueda llevar a otro equipo con su relación con el contenido original y su procedencia
     - Resultado derivado (DC-11); BR-52 (la exportación es copia, no resultado); NEED-13 y C19 (consumo)
     - Parcialmente cubierta: como exportación sí; como resultado con procedencia en otra instalación, Q15
   * - Recuperar resultados sincronizados o importados
     - Que un resultado traído de fuera se distinga de uno generado aquí y no conceda la propiedad de archivos que esta instalación no escribió
     - BR-36 (importar nunca concede propiedad); Q9 (resultado aportado por el Usuario: con o sin job); origen «importado» en la procedencia
     - Parcialmente cubierta: jobs sí (BR-36); resultados, Q9 y Q15

**Necesidades transversales** (Prop: propuestas de esta investigación, no requisitos): (N1) saber en qué equipo se obtuvo un resultado y con qué modelo; (N2) que nada salga del equipo sin una decisión del Usuario (R-49, NEED-07); (N3) que un equipo no disponible aplace o informe, sin sustituir el destino en silencio (ES-10); (N4) que importar o sincronizar no conceda propiedad (BR-36); (N5) poder dejar de confiar en un equipo y saber qué datos quedaron en él.

11. Privacidad y seguridad en la ejecución vinculada (§147)
-----------------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Tema
     - Evidencia de las referencias
     - Condición para ehangor (propuesta)
   * - Inferencia remota
     - SmolChat: prompts y respuestas en claro y sin autenticación (§7). OGAM: clave en claro por HTTP en la red local por diseño (§2.6)
     - La inferencia en otro equipo es una salida de datos: visible y elegida (R-49; condiciones del :doc:`§12.6 de inferencia local </knowledge-base/research/on-device-inference-analysis>`)
   * - Exposición de servidores
     - SmolChat escucha en todas las interfaces por omisión y con CORS abierto; OGAM abre el puerto de archivos solo durante la transferencia
     - Ningún servicio escuchando por omisión; si existiera, solo el tiempo necesario y nunca accesible desde un navegador por CORS abierto (riesgo propuesto en los hallazgos)
   * - Identidad de dispositivos
     - OGAM la ata a un asiento de licencia de un proveedor externo; SmolChat no la tiene
     - Identidad del equipo independiente de proveedores de pago (diseño, §18.7, aceptado); cuentas y servidor de licencias son alternativas no seleccionadas
   * - Autorización
     - OGAM: pertenencia al asiento; SmolChat: ninguna
     - Autorización explícita por equipo vinculado y revocable (R-49)
   * - Cifrado
     - OGAM: AES-GCM por tramas para archivos (Ins), mensajes según documentación; SmolChat: ninguno
     - Cifrado y autenticación mutua en cualquier transporte entre equipos (inferencia local, §10.4)
   * - Transferencia de archivos
     - OGAM: verificación por trama, descarte de parciales, tamaño exacto; reanudación sin probar
     - Integridad verificable del archivo recibido y ningún parcial presentado como completo (coincide con UC-17 y SUP-SEC05 para documentos importados)
   * - Consentimiento
     - SmolChat: arranque manual y notificación, sin advertencia; OGAM: emparejamiento con código, visibilidad controlable, notificación de residencia
     - Consentimiento por destino y por tipo de dato; visibilidad del equipo desactivable
   * - Eliminación y revocación
     - OGAM: revocación encolada para equipos desconectados y prohibición de decir «borrado» cuando solo está en cola (Dec)
     - Al desvincular, el producto informa de qué quedó en el otro equipo sin afirmar un borrado que no puede comprobar (SUP-D03)

Ejecutar en local no garantiza la privacidad: un servidor local mal expuesto convierte el modelo local en un servicio de red (§147; inferencia local, §12.6).

12. Aplicabilidad y disposición
-------------------------------

12.1 Hallazgos
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Hallazgo
     - Nivel
     - Autoridad afectada
     - Disposición
   * - LD-01
     - El Personal Mesh es sincronización, transferencia y delegación a un destino nombrado; no inferencia distribuida (§3)
     - Ins, Pru, Res
     - DC-28, Q13; ES-10
     - EXTENDS_EXISTING
   * - LD-02
     - Identidad y autorización ligadas a un asiento de licencia de un proveedor externo
     - Ins, Dec
     - Diseño §18.7; ADR-0036
     - NOT_APPLICABLE como mecanismo
   * - LD-03
     - Canal de archivos: receptor que aloja temporalmente, *token* de un solo uso, AES-GCM por tramas con orden y final autenticados, descarte de parciales
     - Ins; Pru (se salta)
     - R-49; UC-17; SUP-SEC05
     - EXTENDS_EXISTING (criterios de integridad y exposición; no un diseño)
   * - LD-04
     - La prueba de extremo a extremo del canal se salta sin repositorios privados; la reanudación no está probada
     - Ins
     - Inventario de referencias (evidencia)
     - UNVERIFIED (funcionamiento); evidencia restringida
   * - LD-05
     - Ajustes de dispositivo no portables frente a intención y resultados portables
     - Ins
     - DC-28; BR-55 (1); Q15
     - EXTENDS_EXISTING
   * - LD-06
     - Residencia en segundo plano con ``connectedDevice``, ``START_NOT_STICKY``, ``onTimeout`` y estados honestos de alcanzabilidad; iOS sin segundo plano indefinido
     - Ins; Pru
     - R-33; multiplataforma §9.4
     - EXTENDS_EXISTING
   * - LD-07
     - Contradicciones internas de OGAM (``dataSync`` frente a ``connectedDevice``; ``START_STICKY`` en la matriz; matriz sin resultados)
     - Ins
     - Inventario de referencias
     - EXTENDS_EXISTING (calidad de la evidencia)
   * - LD-08
     - SmolChat incluye un servidor HTTP en un servicio en primer plano ``specialUse``; la 1.4.1 lo clasificó como solo biblioteca en proceso
     - Ins
     - Aplicaciones de IA local, tabla de integración
     - CONFLICT con la clasificación anterior → corrección (§12.3)
   * - LD-09
     - Contrato HTTP mínimo, no compatible en general con OpenAI; identidad de modelo por nombre con sustitución silenciosa; recarga al cambiar el muestreo; una inferencia a la vez sin límites
     - Ins
     - DC-18 (identidad del modelo); C09
     - EXTENDS_EXISTING (contraejemplo)
   * - LD-10
     - Servidor sin autenticación, sin cifrado, con CORS abierto y escuchando en todas las interfaces por omisión
     - Ins; II (explotación)
     - R-49; riesgo nuevo propuesto
     - NEW_CANDIDATE (riesgo)
   * - LD-11
     - *Wake lock* parcial con tope de 4 h: libera solo; no garantiza servicio; cuenta para *wake locks* excesivos
     - Ins; Doc
     - R-33; C07
     - EXTENDS_EXISTING
   * - LD-12
     - Un servicio en primer plano no da persistencia, recuperación, reanudación ni inferencia ininterrumpida
     - Ins; Doc
     - UC-06; R-33
     - ALREADY_COVERED en principio (la recuperación es de la cola) + EXTENDS_EXISTING (tabla del §8.3)
   * - LD-13
     - El teléfono también puede ser proveedor; ningún equipo es cliente o servidor fijo; inferencia remota ≠ distribuida
     - II; Prop
     - ES-10; DC-28; Q13
     - EXTENDS_EXISTING
   * - LD-14
     - Necesidades del §54 por resultado: identidad portable del resultado, procedencia con modelo, origen importado sin propiedad
     - Prop
     - Q15; Q9; BR-36; BR-55 (4); UC-22
     - EXTENDS_EXISTING (refuerza Q15)
   * - LD-15
     - Instancias ``SmolLM`` distintas para chat y servidor: dos modelos pueden residir a la vez sin presupuesto común
     - Ins; II
     - Matriz de responsabilidades (Model Residency, Co-residency)
     - EXTENDS_EXISTING (contraejemplo; lo evalúa el frente de recursos)

12.2 Disposición frente a las autoridades indicadas
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Autoridad
     - Efecto de la evidencia nueva
     - Disposición
   * - NEED-07 (controlar recursos, privacidad y dónde se procesa)
     - El servidor de SmolChat muestra que «local» puede convertirse en servicio de red sin que el Usuario lo perciba; el canal de OGAM muestra exposición acotada
     - EXTENDS_EXISTING
   * - NEED-08 (usar el producto en cada contexto)
     - Los contextos pueden cooperar por resultados sin exigir los mismos modelos; iOS limita la disponibilidad en segundo plano
     - EXTENDS_EXISTING
   * - C09 (administración de recursos)
     - Compartir recursos entre equipos solo aparece como inferencia remota completa o transferencia de modelos; la admisión sigue siendo por equipo
     - EXTENDS_EXISTING; sin capacidad nueva
   * - UC-22 y UC-23
     - UC-22 traslada jobs sin resultados y UC-23 restaura la misma instalación: ninguno porta resultados. La sincronización de OGAM no es comparable con un intercambio explícito y versionado
     - ALREADY_COVERED en su alcance; la portabilidad de resultados queda en Q15
   * - DC-28 Destino de ejecución
     - Los valores que el Usuario distingue se confirman (esta instalación, equipo propio vinculado, proveedor externo) y se precisa que el destino puede ser un teléfono y que cambia por operación
     - EXTENDS_EXISTING (propuesta al responsable del modelo conceptual en los hallazgos)
   * - Q13
     - Evidencia nueva a favor de registrar el destino con el resultado: la prueba de ``pro`` de OGAM espera que la ejecución de una tarea sincronizada de vuelta lleve ``executionDevice`` y ``requestingDeviceId`` (Pru no ejecutable; el lado de escritorio de la prueba es un simulador); SmolChat no registra nada y es un contraejemplo de opacidad
     - Sigue abierta (decisión del Responsable); evidencia añadida
   * - Q15
     - Todas las necesidades del §54 salvo la de obtener dependen de una identidad portable del resultado
     - Sigue abierta; prioridad reforzada
   * - R-49
     - Evidencia concreta de transferencia no autorizada posible por exposición de un servicio local sin autenticación
     - EXTENDS_EXISTING; riesgo complementario propuesto (exposición de servicios)

12.3 Corrección trazable de la 1.4.1 (§162)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Disposición anterior:** SmolChat, «Biblioteca en proceso» (:doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, tabla de estrategias de integración).
- **Evidencia nueva:** servidor Ktor en ``server/`` ejecutado en un servicio en primer plano ``specialUse`` (§4 y §8).
- **Fundamento:** inspección de ``OpenAIServerManager.kt``, ``OpenAIServerService.kt`` y ``AndroidManifest.xml:67-74`` en el mismo commit que investigó la 1.4.1.
- **Impacto:** la columna de modalidades de esa tabla y la comparación de seguridad de los modos de integración.
- **Nueva disposición:** «Biblioteca en proceso; servidor HTTP opcional en servicio en primer plano». El documento de la 1.4.1 no se modificó en este frente; la corrección se entregó como propuesta y **se aplicó después** en el :doc:`análisis de aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §4.1 (fila SmolChat-Android, ``5fc69de``; QA142-S-10).

13. No aplicable
----------------

- El emparejamiento y la identidad ligados a una licencia comercial y a un proveedor externo de licencias (NOT_APPLICABLE: el diseño, §18.7, aceptado, establece que la identidad y el procesamiento no dependen de proveedores de pago, y deja el servidor de licencias, las cuentas y los identificadores persistentes de dispositivo como alternativas no seleccionadas).
- La sincronización de conversaciones, notas, preferencias de escritura y portapapeles (NOT_APPLICABLE: ehangor no es una aplicación de chat, §4 de la instrucción).
- La tarea de «Computer Use» en un escritorio (NOT_APPLICABLE como actividad; solo se conserva el patrón «el destino se nombra y el resultado vuelve con él»).
- La compatibilidad con la API de OpenAI como objetivo del producto y los valores de configuración del servidor de SmolChat (NOT_APPLICABLE: §76 y §77).
- El barrido de subredes en busca de servidores (NOT_APPLICABLE como mecanismo; ruido de red y descubrimiento no consentido, II).
- Cualquier protocolo, puerto, formato de trama o tipo de servicio concreto (fuera de alcance: §5 y §54 de la instrucción).
- La inferencia distribuida (sin referencia que la implemente y sin necesidad registrada).

14. Propuestas para autoridades compartidas
-------------------------------------------

El texto exacto se entrega a la coordinación en los hallazgos de este frente (``/tmp/ctx142/findings/linked-devices.md``, sección «PROPUESTAS INTEGRABLES»; conservado en ``.agents/workspace/linked-device-execution-research/findings/linked-devices-agent.md``): fila de disposición documental y entrada de índice de este documento; actualización del inventario de referencias para OGAM y SmolChat; riesgo nuevo de servicio expuesto sin autenticación y ampliaciones de R-49 y R-33; fila «Execution Target Selection» de la matriz diferencial (§97); propuestas al responsable del modelo conceptual sobre DC-28, Q13 y Q15; y la corrección de la clasificación de SmolChat. Este documento no modifica ninguna de esas autoridades.

15. Limitaciones e investigación pendiente
------------------------------------------

- **No inspeccionable:** emparejamiento, derivación de claves, cifrado de mensajes, membresía, revocación y reconciliación del Personal Mesh (``pro`` y ``@offgrid/sync`` privados). Lo afirmado sobre ellos es Dec o Pru no ejecutable.
- **No ejecutado:** ninguna prueba de OGAM ni de SmolChat; ningún servidor arrancado. Las conductas marcadas II (cancelación sin streaming, ``START_STICKY`` con *intent* nulo, CORS desde un navegador, denegación de servicio) admitirían corroboración en *loopback* aislado si una decisión posterior lo requiere.
- **Plataforma:** la conducta real de ``connectedDevice`` y ``specialUse`` bajo presión de memoria, Doze y revisión de Play no se verificó; la documentación de Android consultada no menciona tiempos de espera para esos tipos.
- **iOS:** solo se leyó la declaración de residencia (unos 30 s); el canal de archivos Swift no se inspeccionó en detalle.
- **Escritorio de Off Grid AI:** su anfitrión de transferencias y su pasarela están en el submódulo privado de escritorio; no se inspeccionaron.
- **Pendiente para la 1.5.0:** decisiones Q13 y Q15 del Responsable; caso de uso, si se decide, para el destino de ejecución y para la portabilidad de resultados; cualquier corroboración dinámica de los hallazgos II.
