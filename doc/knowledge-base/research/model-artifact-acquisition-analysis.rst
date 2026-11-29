.. _knowledge-base-research-model-artifact-acquisition-analysis:

=================================================
Adquisición de modelos y artefactos de ejecución
=================================================

:Responsabilidad: conocimiento investigado sobre cómo las referencias obtienen, identifican, verifican, instalan, recuperan y eliminan modelos y otros artefactos de ejecución (pesos, proyectores, tokenizers, bibliotecas nativas, paquetes de motor), y qué mecanismos existentes de ehangor cubren esas responsabilidades, con la evidencia, la cobertura y la disposición de cada hallazgo. No es un diseño, una selección de mecanismo ni una autorización para implementar.
:Estado: investigación del 2026-11-29 (instrucción ehangor 1.4.2, Parte VIII, §47 a §51, y §83 a §84). Análisis estático de código, documentación, pruebas e historial de commits. **No se compiló ni se ejecutó ninguna aplicación ni ninguna prueba de las referencias.** Lo único ejecutado es el cálculo propio del SHA-256 de los artefactos versionados en OGAM y su comparación con los metadatos públicos de Hugging Face (§5). Amplía, sin sustituirlos, el :doc:`análisis de inferencia local, §11 </knowledge-base/research/on-device-inference-analysis>` y el :doc:`análisis de aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>` de la 1.4.1.
:Fuentes: OGAM (``https://github.com/off-grid-ai/OGAM``, commit ``25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90``, árbol ``4a7b299efe5490a8c035403dfba3bc413be1c423``, 2026-11-28; submódulo ``pro`` no poblado: ``mobile-pro`` es privado); su historial de commits (clon solo de commits, ``--filter=tree:0``, 7488 commits, sin árboles ni contenidos); SmolChat-Android (``https://github.com/shubham0204/SmolChat-Android``, commit ``af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3``); PocketPal AI (``25b1c1c495c8a280e5579b4ddd670c2587ddbea2``, ya investigado en la 1.4.1); la API pública de Hugging Face (``/api/models/<repo>?blobs=true``, consultada el 2026-11-29); y el código y las autoridades de ehangor en ``3a96c90``. Solo se citan rutas, líneas y símbolos; no se copia código.
:Relación con ehangor: insumo de UC-39 (pasos 4 a 6 y A3 a A7), del :doc:`diseño, §18.6 </architecture/03-target-architecture-and-evolution>`, de CAP-AI-03 y CAP-AI-07 del :doc:`modelo de capacidades </analysis/capabilities>`, de los riesgos R-50 y R-53, y de la matriz diferencial de responsabilidades de la instrucción (§97: Model Management, Model Artifact Group, Retry, Job Recovery). Preserva ADR-0038, ADR-0039 y ADR-0040.

1. Método, evidencia y alcance
------------------------------

**Investigación diferencial (§15).** Antes de cada hallazgo se recuperó lo ya establecido en la 1.4.1: el ciclo de vida y los estados conceptuales de modelos (análisis de inferencia, §11.1 y §11.2), la información de catálogo (§11.3), los mecanismos existentes de ehangor para descargas (§11.4 y §13.6, hallazgo INF-20) y la verificación de PocketPal AI solo por tamaño y firma GGUF (aplicaciones de IA local, §5.1; riesgo R-53). Esos hallazgos se citan y no se repiten; este documento añade lo que la 1.4.1 no inspeccionó: el mecanismo de descargas de OGAM por dentro, los grupos de artefactos, los artefactos versionados en Git y la obtención y el registro de SmolChat.

**Niveles de evidencia (§16).** Cada hallazgo declara su nivel con estas abreviaturas:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Abreviatura
     - Nivel
     - Qué prueba
   * - DE
     - Declarado
     - Que un documento del proyecto lo afirma (diseño, README, comentario, mensaje de commit); no que el código lo haga
   * - IN
     - Inspeccionado
     - Que el código lo contiene (``ruta:línea``, símbolo); no que se ejecute así en un dispositivo
   * - PT
     - Cubierto por pruebas
     - Que hay una prueba identificada cuya aserción lo cubre; **no ejecutada**
   * - EJ
     - Ejecutado
     - Comprobación propia ejecutada (solo SHA-256 y metadatos de Hugging Face, §5)
   * - II
     - Inferencia del investigador
     - Deducción razonada sobre el comportamiento; puede ser falsa
   * - PR
     - Propuesto
     - Juicio o alternativa para ehangor; no aprobado

**Límites.** El submódulo ``pro`` de OGAM no está disponible: los proveedores de descarga de TTS y de vídeo, que el código dice registrar desde ``pro`` (``src/services/modelDownloadService/registerProviders.ts:2-3``), y los paquetes compartidos ``@offgrid/*`` (``package.json:44-55``, ``file:../shared/packages/...``, entre ellos ``@offgrid/models``, que contiene el catálogo y las reglas de pertenencia de proyectores) quedan **no verificados**. La biblioteca de descargas de SmolChat (Ketch) no se clonó: lo que se dice de ella es declarado.

2. Evolución de las descargas de OGAM (§47)
-------------------------------------------

2.1 Documentos y cronología
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Documento o hito
     - Fecha (commit)
     - Naturaleza
     - Contenido pertinente
   * - ``docs/DOWNLOAD_ARCHITECTURE_V2.md`` (687 líneas)
     - Anterior al 2026-04-27 (II: describe la reescritura que fusiona la PR #322)
     - Contrato de implementación («el documento manda sobre el código», l. 5)
     - Dos refactorizaciones fallidas: ``download-refactor-attempt`` dejó dos fuentes de verdad con un orquestador que leía del almacén antiguo como respaldo; ``download-refactor-3`` pasó de una a dos tablas y sustituyó eventos por sondeo cada segundo (l. 9-25). Autoridad: SQLite (Room) es la verdad durable y el almacén JS una proyección reconstruida (l. 44-56). Identidad estable ``ModelKey`` que sobrevive a los reintentos (l. 154-187)
   * - ``docs/DOWNLOAD_ARCHITECTURE_V3.md`` (261 líneas)
     - ``2c40578`` (2026-04-27, merge de ``final-download-refactor``)
     - «Estado actual» de esa rama (l. 3)
     - Esquema ``downloads`` con ``expectedSha256``, ``modelKey``, ``mmProjDownloadId``, ``metadataJson`` (l. 22-46); hidratación al arrancar (l. 218-228); proyector de visión con fallo no fatal y reparación (l. 252-260)
   * - ``docs/design/MODEL_DOWNLOAD_SERVICE.md`` (86 líneas)
     - ``788eeea`` (2026-06-29); servicio en ``8382c91`` (2026-06-30)
     - Arquitectura de referencia, «Status: PROPOSED» (l. 3)
     - «No hay un único responsable de descargar»: seis caminos por tipo de modelo (l. 15-22) y cinco modos de fallo nativos (l. 24-30); plan en cinco etapas (l. 74-80)
   * - Registro de proveedores y reconciliación al arrancar
     - ``5accce5`` (2026-06-30), **revertido** por ``d7a50b1`` el mismo día
     - Cambio de código
     - ``d7a50b1``: «don't run service reconcile at boot yet (races existing recovery)»

**Hallazgo MA-01 (DE + IN): V2 y V3 se contradicen y el código sigue a V3, no a V2.** V2 elimina los estados ``retrying`` y ``waiting_for_network`` (l. 60-74) y ordena que un proyector fallido haga fallar toda la descarga (l. 38-40, 179-181). En ``25ed01f`` ambos estados existen (``src/services/modelDownloadService/storeStatus.ts:25-30``; ``android/.../download/DownloadManagerModule.kt``, observador de WorkManager: ``BLOCKED`` se persiste como ``WAITING_FOR_NETWORK``) y el proyector fallido deja el modelo como solo texto con reparación (V3, l. 252-259; ``textProvider.ts:179-183`` reintenta el proyector). V2 es la intención de una reescritura; V3, el estado posterior; ninguno describe ``25ed01f`` completo. **Disposición:** NOT_APPLICABLE como evidencia de funcionamiento; útil como evidencia de la **lección de proceso** (§2.3).

2.2 Problemas que motivaron la consolidación y su estado actual
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Cada antecedente de §47 se contrasta con el código de ``25ed01f``. «Corregido» significa que el código inspeccionado ya no presenta el defecto descrito; no que se haya comprobado en un dispositivo.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Antecedente (§47)
     - Evidencia histórica
     - Estado en ``25ed01f``
     - Evidencia actual
   * - Responsables distintos por familia de modelo
     - MODEL_DOWNLOAD_SERVICE.md l. 7, 15-22 (DE)
     - **Parcialmente corregido.** Un agregador único lista y controla (``ModelDownloadService``), pero la descarga sigue por varios caminos: nativo con cola (texto, imagen zip, STT, Qwen3-ASR), bucle en proceso para imagen multiarchivo (id sintético ``image-multi:``), ``RNFS.downloadFile`` para embeddings, tokenizers de Core ML y paquetes de motor, y el *fetcher* de ExecuTorch para el clasificador de imágenes
     - IN: ``imageProvider.ts:15-16, 49, 80``; ``rag/embedding.ts:158``; ``utils/coreMLModelUtils.ts:41``; ``enginePacks/index.ts:152``; ``contentSafety/imageSafety.ts:60``
   * - Eventos de finalización perdidos
     - MDS l. 28: evento descartado si aún no hay oyente JS (iOS ``hasListeners``) (DE)
     - **Mitigado, no eliminado.** ``stopObserving`` ya no pone ``hasListeners`` a falso; los oyentes JS se registran en el constructor del servicio; el estado nativo se persiste y la hidratación lo recupera. La guarda ``guard hasListeners`` sigue antes de emitir
     - IN: ``ios/DownloadManagerModule.swift:309-320, 1244, 1431, 1612``; ``src/services/backgroundDownloadService.ts:64-69``; ``App.tsx`` (hidratación antes de registrar proveedores)
   * - Recuperación incompleta
     - MDS l. 26: iOS marca los huérfanos como fallidos y exige reintento manual (DE)
     - **Persiste en iOS, mitigada.** Los huérfanos sin tarea viva siguen pasando a ``failed``; pero iOS ya traspasa las descargas a una sesión ``URLSession`` en segundo plano al pasar la aplicación a segundo plano, y la reconciliación del proveedor de texto **re-encola** las interrumpidas en iOS. Imagen multiarchivo y STT se marcan ``failed`` con «Tap retry». **La reconciliación del servicio no se invoca al arrancar** (véase MA-03)
     - IN: ``ios/DownloadManagerModule.swift:358-370, 387, 452, 764-781``; ``textProvider.ts:242-267``; ``imageProvider.ts:186-196``; ``sttProvider.ts:146-156``; ``App.tsx:279-286``
   * - Archivos parciales
     - MDS l. 30: iOS nunca borra los parciales al cancelar (DE)
     - **Android corregido; iOS sin cambio en lo inspeccionado.** El *worker* de Android borra el parcial al cancelar y lo conserva al pausar; ``cancelDownload`` de iOS cancela tareas y olvida la descarga, sin borrar archivos ya movidos de un grupo multiarchivo (II: el temporal de una tarea ``URLSessionDownloadTask`` en curso lo gestiona el sistema; no verificado)
     - IN: ``WorkerDownload.kt:306-314``; ``ios/DownloadManagerModule.swift:1036-1063``
   * - Descargas agrupadas con estados inconsistentes
     - MDS l. 29: un error de un archivo no se propaga al padre (iOS) (DE)
     - **Corregido.** ``handleError`` cancela las tareas hermanas no terminadas y marca el padre ``failed``; los reintentos transitorios (hasta cinco, con espera exponencial y ``resumeData``) preceden al fallo
     - IN: ``ios/DownloadManagerModule.swift:1557-1606``
   * - Progreso condicionado a la pantalla visible
     - MDS l. 27: ``stopProgressPolling`` al salir de la pantalla (DE); ``c4b1430`` (2026-03-15) «stop polling kill on Download Manager unmount»
     - **Corregido en JS.** ``stopBackgroundDownloadPolling`` no tiene llamadores; ``stopProgressPolling`` solo se invoca en ``cleanup``. En iOS el progreso sigue saliendo de un temporizador de 1,5 s
     - IN: ``src/services/modelManager/index.ts:292-294`` (sin llamadores, búsqueda en ``src/``); ``backgroundDownloadService.ts:626-628``; ``ios/DownloadManagerModule.swift:1207-1218``
   * - Diferencias Android–iOS
     - MDS l. 15-22 (DE)
     - **Persisten, modeladas como datos.** ``resumable`` es ``true`` solo en Android para texto e imagen zip; STT y embeddings, ``false`` en ambos; el reintento en iOS vuelve a descargar desde cero
     - IN: ``textProvider.ts:31-37, 185-192``; ``imageProvider.ts:80``; ``sttProvider.ts:21-27``; ``embeddingProvider.ts:46``

**Hallazgo MA-02 (IN): la consolidación se hizo con un agregador y capacidades declaradas, no con un mecanismo único de descarga.** El contrato ``DownloadProvider`` (``types.ts:96-150``) deja la descarga dentro de cada proveedor; las capacidades (``pause``, ``resume``, ``cancel``, ``retry``, ``remove``, ``resumable``, ``determinateProgress``, ``types.ts:56-64``) son datos que la interfaz lee y que el servicio usa para **rechazar** una operación no admitida (``index.ts:221-224``). La etapa 2 del plan (grupo de N archivos sobre el camino nativo) no se completó para imagen multiarchivo. **Disposición:** EXTENDS_EXISTING para ehangor como **conocimiento**: declarar qué admite cada tipo de adquisición evita controles muertos (UC-05 A7 ya trata «nada que cancelar»). No es un mecanismo a incorporar.

**Hallazgo MA-03 (IN + DE): el «único responsable» no es el responsable de la recuperación.** ``App.tsx:279-286`` registra los proveedores pero no llama a ``modelDownloadService.reconcile()``: el comentario explica que la recuperación existente (``hydrateDownloadStore``, ``reattachTextDownloadRecovery`` y la restauración de la cola) y la reconciliación del servicio serían **dos escritores** del mismo almacén. La reconciliación se activó y se revirtió el mismo día (``5accce5``, ``d7a50b1``). La recuperación de OGAM vive, por tanto, en tres sitios: la hidratación desde la base nativa, la reconexión de los finalizadores de texto y la restauración de la cola persistida (``restoreQueuedDownloads.ts``). **Disposición:** EXTENDS_EXISTING (evidencia a favor de la regla de ehangor de un solo proceso que cambia el estado de los jobs: ``ehangor/jobs/job_request.py``, docstring de ``JobRequest``; UC-06).

2.3 Lección de proceso
~~~~~~~~~~~~~~~~~~~~~~

V2 (l. 19-25) atribuye los fracasos anteriores a añadir código nuevo sin borrar el antiguo: dos fuentes de verdad que se contradicen. ``25ed01f`` conserva restos de esa misma pauta: el receptor ``DownloadCompleteBroadcastReceiver`` del administrador de descargas del sistema sigue registrado en el manifiesto (``android/app/src/main/AndroidManifest.xml:137-143``, ``exported="true"``) y probado, aunque ningún código actual encola en ese administrador (no hay ``DownloadManager.Request`` en ``android/app/src/main``; §3.4). **Disposición:** EXTENDS_EXISTING (refuerza §99 de la instrucción: un segundo mecanismo de descargas se convierte en una segunda fuente de verdad).

3. ModelDownloadService (§48)
-----------------------------

3.1 Estructura
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Archivo
     - Responsabilidad inspeccionada (IN)
   * - ``index.ts``
     - Registro de proveedores por tipo (``register``, l. 61-88; reemplaza si se registra de nuevo); lista combinada y detección de transiciones con traza ``[DL-SM]`` (l. 134-184); despacho de ``pause``, ``resume``, ``retry``, ``cancel`` y ``remove`` al proveedor dueño, con rechazo si la descarga no existe o no tiene la capacidad (l. 199-235); cancelación de un inicio aún en cola (l. 244-249); reemisión de inicios en cola tras reiniciar (l. 256-266); reconciliación (l. 121-132, no invocada)
   * - ``types.ts``
     - Tipos ``text``, ``image``, ``video``, ``stt``, ``tts``, ``embedding`` (l. 19); estados ``queued``, ``downloading``, ``paused``, ``completed``, ``error`` (l. 21-26); capacidades (l. 56-64); vista uniforme ``ModelDownload`` (l. 67-87); contrato ``DownloadProvider`` (l. 96-150)
   * - ``uniformId.ts``
     - Identidad uniforme ``<tipo>:<id canónico>``; normaliza prefijos (``whisper-``, ``image:``, ``video:``) en un solo sitio para que la lista y la interfaz no diverjan (l. 18-31, error que corrige descrito en l. 10-16); ``queuedUniformId`` hace que un inicio en cola y la descarga iniciada tengan la misma identidad (l. 52-56)
   * - ``storeStatus.ts``
     - Traducción del estado del almacén al del servicio (``waiting_for_network`` → ``paused``; ``retrying`` y ``processing`` → ``downloading``; ``cancelled`` y ``failed`` → ``error``) y predicado único «en curso» (l. 17-40)
   * - ``registerProviders.ts``
     - Registra ``text``, ``image``, ``stt`` y ``embedding`` (l. 16-20); ``tts`` y ``video`` se registran desde ``pro`` (l. 2-3, no verificado)
   * - ``useModelDownloads.ts``
     - Gancho reactivo con agrupación de notificaciones de 200 ms (l. 16, 26-35)

**Proveedores adicionales o distintos de los que enumera §48.** El tipo ``video`` existe en ``types.ts:19`` y en ``ModelDownloadStartRequest`` (l. 29), con su proveedor en ``pro`` (no verificado). ``embedding`` sí está en el núcleo. No existe un proveedor ``tts`` en el repositorio público.

3.2 Mecanismo nativo subyacente
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

El servicio no descarga: delega en ``backgroundDownloadService`` y este en los módulos nativos.

- **Cola y concurrencia (IN):** como máximo tres descargas lógicas a la vez; el resto espera en una cola FIFO persistida para sobrevivir a un cierre (``backgroundDownloadService.ts:20-28, 86-104``); un archivo dependiente (*sidecar*: proyector, cabeza MTP) no ocupa plaza (l. 77-85). El motivo declarado: 25 descargas simultáneas congelaban iOS (l. 21-24).
- **Android (IN):** ``WorkerDownload`` es un ``CoroutineWorker`` promovido a servicio en primer plano de tipo ``dataSync`` (``WorkerDownload.kt:50-58``); comprueba el espacio libre antes de empezar (l. 109-117); reanuda con ``Range: bytes=<n>-`` (l. 150-155) **sin** ``If-Range`` ni ETag; si el servidor responde 200 a una petición con parcial, borra y empieza de cero (l. 193-196); un 416 borra el archivo y falla (l. 197-200); reintenta los fallos transitorios hasta cinco veces conservando el parcial (l. 119-131; ``MAX_TRANSIENT_RETRIES``, l. 323); un corte con bytes nuevos se reanuda en el mismo *worker* (l. 73-100); solo acepta URL de hosts de Hugging Face (``isHostAllowed``, l. 412-416; ``DownloadManagerModule.kt:69``).
- **iOS (IN):** sesión ``URLSession`` por omisión en primer plano y traspaso a una sesión ``background`` al pasar a segundo plano (``ios/DownloadManagerModule.swift:325-370, 387, 452``); reintentos transitorios con ``resumeData`` (l. 1566-1590; ``maxAutoRetries``, l. 230).

**Hallazgo MA-04 (IN): en Android el SHA-256 esperado solo se calcula cuando el tamaño final difiere en más de un 0,1 %.** ``streamToFile`` (``WorkerDownload.kt:206-281``; regla de tamaño y hash en l. 252-278): si el tamaño coincide con el esperado dentro de la tolerancia, la descarga se da por completa **sin calcular el hash**, aunque ``expectedSha256`` esté presente; el hash solo decide si un tamaño discrepante es aceptable. Además, ``skipSizeValidation`` (l. 247-252) desactiva la comparación de tamaño para entradas curadas cuya URL está fijada a un commit («la URL es la garantía de integridad») y para Whisper (§4.2), con lo que tampoco se llega al hash. En iOS el módulo de descargas no calcula SHA-256 (búsqueda sin resultados en ``ios/DownloadManagerModule.swift``). La verificación de contenido sí existe en otros caminos: imagen multiarchivo, embeddings y paquetes de motor (§4). **Disposición:** EXTENDS_EXISTING de R-53 (§7): el patrón de PocketPal (tamaño y firma) reaparece en OGAM con el hash disponible y no usado.

3.3 Responsabilidades y operaciones por proveedor
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Responsabilidades del servicio (IN, salvo indicación):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Responsabilidad
     - Dónde está
     - Observación
   * - Registro
     - ``index.ts:61-88``; ``registerProviders.ts``
     - Un proveedor por tipo; registro idempotente
   * - Identidad
     - ``uniformId.ts``; ``ModelKey`` = ``<repo>/<archivo>`` (V3 l. 50-61)
     - **Sin revisión** en la identidad: dos revisiones del mismo archivo tienen la misma identidad (II)
   * - Descarga
     - Proveedores → ``startModelDownload``, ``whisperService``, ``imageModelDownloadOwner``, ``embeddingModelChanger``
     - Cuatro caminos de inicio distintos detrás de un contrato
   * - Persistencia
     - Room ``downloads`` (Android); estado persistido en iOS (``persistStateLocked``); cola en ``queuedDownloadPersistence.ts``; descargas activas en ``activeDownloadPersistence.ts``
     - El almacén JS no se persiste (V2 l. 325)
   * - Progreso
     - Eventos nativos → ``downloadStore`` → servicio; gancho con agrupación de 200 ms
     - Progreso combinado de pesos y proyector (V3 l. 260)
   * - Pausa y reanudación
     - ``textProvider.ts:128-149``; ``imageProvider.ts:103-118``; ``sttProvider.ts:80-93``
     - Capacidad ``pause`` solo con estado activo; ``resume`` solo en ``paused``
   * - Reintento
     - ``textProvider.ts:161-194``; ``imageProvider.ts:131-156``; ``sttProvider.ts:105-128``; ``embeddingProvider.ts:65-67``
     - Distingue: nunca iniciado (rechazado por espacio) → reinicio; terminado pero no instalado (``finalize_failed``) → reinstalar desde los bytes en disco; Android → reanudar el mismo trabajo; iOS → descargar de nuevo
   * - Cancelación
     - Cada proveedor; ``cancelQueuedStart`` para lo que aún no empezó
     - Cancela también el proyector (texto)
   * - Eliminación
     - ``textProvider.ts:196-215``; ``imageProvider.ts:158-180``
     - «El disco es el primer dueño durable»: no se borra el registro si falla el borrado (texto, l. 211-214); la imagen descarga antes el modelo de memoria
   * - Recuperación
     - ``reconcile`` por proveedor (no invocado, MA-03); hidratación y restauración de cola
     - §2.2
   * - Errores
     - Códigos de motivo (``network_lost``, ``disk_full``, ``file_corrupted``, ``http_416``, ``download_interrupted``…; V2 l. 213-238) y traza ``[DL-SM]``
     - Cada operación rechazada o fallida deja una línea de traza (``index.ts:203-232``)

Operaciones que **admite efectivamente** cada proveedor (IN; «—» = no admitida por la capacidad declarada):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Proveedor
     - Inicio
     - Pausa / reanudación
     - Sobrevive al cierre
     - Reintento
     - Cancelación
     - Eliminación
     - Verificación de contenido
   * - ``text`` (GGUF, proyector, partes)
     - Sí
     - Sí, mientras esté activa
     - Android sí; iOS se re-encola y se descarga de nuevo
     - Sí (cuatro casos, §3.3)
     - Sí, con proyector
     - Sí
     - Hash solo si el tamaño discrepa (MA-04)
   * - ``image`` zip (MNN, QNN)
     - Sí
     - Sí
     - Android sí; iOS no
     - Sí; si el zip terminó y falló la extracción, descarga completa de nuevo
     - Sí
     - Sí (borra también el zip conservado)
     - Integridad de extracción por reglas de archivos (§4.1)
   * - ``image`` multiarchivo (Core ML, Hugging Face)
     - Sí
     - Sí (en proceso)
     - **No** (id sintético, sin fila nativa)
     - Sí, mediante operaciones inyectadas por la interfaz (``setImageDownloadOps``, l. 39-44)
     - Sí, inyectada
     - Sí
     - Tamaño exacto y SHA-256 por archivo si están en el descriptor
   * - ``stt`` (Whisper, Qwen3-ASR)
     - Sí
     - Sí
     - **No** (``resumable: false``)
     - Sí: cancela, borra la fila y vuelve a descargar
     - Sí
     - Sí
     - Whisper: ninguna; Qwen3-ASR: tamaño exacto, hash solo si discrepa (§4.2)
   * - ``embedding``
     - — (lo inicia el cambiador de modelo)
     - —
     - No
     - Sí
     - Sí
     - Solo el modelo instalado y no en uso
     - Tamaño exacto y SHA-256 si existe (``rag/embedding.ts:172-177``)
   * - ``tts``, ``video``
     - No verificado (``pro``)
     - No verificado
     - No verificado
     - No verificado
     - MDS l. 22: Kokoro no cancelable por el *fetcher* de ExecuTorch (DE)
     - No verificado
     - No verificado

3.4 Pruebas nativas de descarga (aserciones)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``android/app/src/test/java/ai/offgridmobile/download/DownloadManagerModuleTest.kt`` (338 líneas, Robolectric, **no ejecutadas**). Lo que sus aserciones cubren (PT):

- Lista de hosts permitidos: acepta ``huggingface.co``, ``cdn-lfs.huggingface.co``, ``cas-bridge.xethub.hf.co`` y subdominios; rechaza dominios parecidos (``nothuggingface.co``, ``cdn.evil-huggingface.co``), cadenas no URL y vacías (l. 33-90). La prueba de ``http://`` acepta el esquema inseguro (l. 83-88).
- Nombre de trabajo único por descarga (l. 92-102); valores del enum de estados, incluido ``PAUSED`` (l. 106-130); constantes (l. 134-152).
- ``computeFileSha256`` contra vectores conocidos («hello» y vacío) y salida en minúsculas (l. 156-198): prueba la **función**, no que el *worker* la llame.
- ``calculateTotalBytes``: el ``Content-Length`` real prevalece sobre una estimación sembrada (regresión: los tamaños redondeados de Whisper hacían que la comprobación del 0,1 % borrara cada modelo como corrupto), respaldo a la estimación cuando falta la longitud, y suma de lo existente en una respuesta 206 (l. 221-287).
- Servicio en primer plano de tipo ``dataSync`` y canal de notificación (l. 292-311); carpeta de descargas dentro del almacenamiento de la aplicación y ``isInsideAny`` contra ``..`` y prefijos hermanos (l. 313-337).

**Hallazgo MA-05 (PT + IN): una prueba nombra un comportamiento que no prueba y que el código contradice.** ``failedStatusIsUsedForAllTransientErrors`` (l. 207-217) solo comprueba que dos valores de enum son distintos; su comentario dice que todos los errores transitorios terminan en ``FAILED``, pero ``handleDownloadException`` devuelve ``Result.retry()`` y pone ``QUEUED`` para los transitorios mientras queden intentos (``WorkerDownload.kt:119-131``). Ninguna prueba de este archivo cubre la regla de MA-04 (cuándo se calcula el hash). **Disposición:** EXTENDS_EXISTING (ilustra §16: el nombre de una prueba no es evidencia; refuerza que ehangor pruebe la verificación como comportamiento, no como función auxiliar).

``DownloadCompleteBroadcastReceiverTest.kt`` (218 líneas, PT): el receptor ignora otra acción, la ausencia del id y los ids no registrados (sin interacción con el administrador del sistema, l. 96-115); tolera JSON corrupto (l. 117-122); persiste ``completed`` con ``localUri`` y ``completedAt``, o ``failed`` con un motivo legible (l. 126-178); no escribe si el cursor es nulo o vacío (l. 182-202); solo modifica la entrada correspondiente (l. 206-217).

**Hallazgo MA-06 (IN + II): esas pruebas cubren un camino sin productor.** El receptor atiende ``DownloadManager.ACTION_DOWNLOAD_COMPLETE`` y guarda en ``SharedPreferences`` (``DownloadCompleteBroadcastReceiver.kt:18-40``), pero en ``android/app/src/main`` nadie encola en el administrador de descargas del sistema: todas las descargas pasan por ``WorkerDownload.enqueue`` (``DownloadManagerModule.kt:112, 145, 188``). Sigue declarado y exportado en el manifiesto. II: es residuo de la arquitectura anterior a WorkManager. SmolChat registra el mismo abandono del administrador del sistema («Models are downloading directly instead of using the Android system's download service», ``CHANGELOG.md:3``). **Disposición:** NOT_APPLICABLE como mecanismo; EXTENDS_EXISTING como evidencia de que dos referencias independientes abandonaron el administrador de descargas del sistema por no controlar reanudación, progreso ni finalización.

4. Grupos de artefactos de un modelo (§49)
------------------------------------------

4.1 Grupos observados
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Grupo (referencia)
     - Miembros
     - Identidad del conjunto
     - Integridad individual
     - Integridad conjunta y criterio de disponibilidad
     - Estado parcial
     - Evidencia
   * - Texto con visión (OGAM)
     - Pesos GGUF, proyector ``mmproj`` (copia por cuantización), cabeza MTP opcional
     - ``ModelKey`` de los pesos; el proyector se enlaza por ``mmProjDownloadId`` y su pertenencia se decide por el **tallo del nombre** (nombre y variante, sin cuantización)
     - Hash solo si el tamaño discrepa (MA-04)
     - Pesos presentes → modelo disponible; sin proyector → disponible **como solo texto** (``isVisionModel: false``) con reparación
     - Degradación explícita, visible y reparable
     - IN ``mmproj.ts:1-84``; V3 l. 252-260; V2 l. 183-193; ``mtpHeadDownload.ts``. Regla de pertenencia en ``@offgrid/models`` (no verificado)
   * - GGUF dividido (OGAM)
     - Partes con ``size`` y ``sha256`` opcional
     - Primera parte con el tamaño total
     - Como texto
     - Suma de tamaños de las partes
     - No inspeccionado en detalle
     - IN ``src/types/index.ts:63``; ``textProvider.ts:50-55``; ``huggingface.ts:191-197``
   * - Qwen3-ASR (OGAM)
     - Pesos GGUF y proyector de audio
     - Entrada del catálogo ``@offgrid/models`` con roles ``primary`` y ``mmproj``
     - Tamaño exacto; hash solo si discrepa
     - «Descargado» = **ambos archivos existen** (``isModelDownloaded``) o ambos superan 10 MB (``downloadedQwenAsrModel``); el proyector se baja primero y los pesos al final
     - Un archivo ya presente con tamaño exacto declarado **se salta sin comprobarlo**
     - IN ``qwenAsrModel.ts:48-62``; ``whisperModelFiles.ts:35-44, 59-80``; ``whisperModelDownloads.ts:23-36, 184-191``
   * - Whisper (OGAM)
     - Un archivo
     - ``whisper-<id>``
     - **Ninguna:** tamaño de catálogo redondeado → ``skipSizeValidation`` → sin hash (MA-04)
     - Archivo de 10 MB o más
     - —
     - IN ``whisperModelDownloads.ts:24-28, 226-227``; ``whisperModelFiles.ts:13-18``
   * - Imagen MNN o QNN (OGAM)
     - Zip con ``pos_emb.bin``, ``token_emb.bin``, ``tokenizer.json``, ``unet.mnn`` o ``unet.bin`` y pares ``*.mnn`` / ``*.mnn.weight``
     - ``image:<id>``
     - Archivos presentes y no vacíos
     - Reglas por *backend* sin lista por modelo; un parcial ya no se marca listo (motivo: un modelo sin ``clip_v2.mnn.weight`` producía un error engañoso de «hardware no compatible»)
     - Extracción incompleta → ``ImageModelIncompleteError``; se conserva el zip para reintentar
     - IN ``imageModelIntegrity.ts:1-60``
   * - Imagen multiarchivo (OGAM)
     - Árbol de archivos de Hugging Face o Core ML
     - Id sintético ``image-multi:``
     - Tamaño exacto y SHA-256 si el descriptor los trae; una parte se reutiliza solo si tamaño **y** hash coinciden
     - ``validateMultifileComplete``: lista no vacía, cada archivo presente, tamaño y hash
     - No reanudable tras cierre
     - IN ``imageModelIntegrity.ts:200-216``; ``imageDownloadActions.ts:189-199``
   * - Core ML: tokenizer (OGAM)
     - ``merges.txt``, ``vocab.json``
     - Ruta del modelo
     - **Ninguna**; ``resolve/main`` sin fijar
     - Core ML: «directorio no vacío»; el fallo del tokenizer **solo se registra como aviso**
     - Un miembro del grupo puede faltar sin que el grupo falle
     - IN ``utils/coreMLModelUtils.ts:31-48``; ``imageModelIntegrity.ts:51-53``
   * - Embeddings (OGAM)
     - Un GGUF
     - ``<repo>@<revisión de 40 hex>/<archivo>`` en los recomendados
     - Tamaño exacto y SHA-256; parcial ``.part`` y movimiento al final
     - Archivo verificado
     - No reanudable
     - IN ``huggingFaceModelBrowser.ts:372-389``; ``rag/embedding.ts:140-182``
   * - Paquete de motor Android (OGAM)
     - Zip con ``librnllama*.so`` por ABI
     - Versión del motor, *build* de llama.cpp, versión de React Native, *hash* del puente Java/JS y ABI
     - Manifiesto firmado con ed25519 y clave fijada; SHA-256 del zip y de **cada** archivo; hosts permitidos
     - Instalación a prueba: el siguiente arranque ejecuta una petición de prueba; si falla, se rechaza y se vuelve al motor incluido; si la aplicación cae antes de la prueba, se descarta tras dos arranques
     - Rechazo explícito con retorno al motor incluido
     - IN ``enginePacks/manifest.ts:1-80``; ``enginePacks/index.ts:13-30, 131-155``. Solo Android: iOS no carga código nativo descargado (l. 14-15)
   * - Modelo incluido por la tienda (OGAM)
     - Pesos y proyector como *Play AI packs* o *Background Assets* de Apple
     - La misma clave que la descarga normal (sin segunda copia)
     - La construcción descarga cada archivo de su fila de catálogo, **comprueba su SHA-256 y empaqueta la licencia**
     - Si los paquetes no llegan, la descarga normal es el respaldo
     - Se muestra como una fila de descarga
     - DE ``4a79d99`` y ``abd6c19`` (2026-11-19); IN ``bundledModel/index.ts:1-12``; ``third_party/README.md`` (licencia fijada al commit ``b36554cf``)
   * - ASR Moonshine (SmolChat)
     - Zip por modelo
     - Nombre del modelo
     - **Ninguna**
     - «Descargado» = **existe el directorio** (``isSpeech2TextModelDownloaded``)
     - Una extracción parcial cuenta como descargada (§6.3)
     - IN ``llm/ModelsRepository.kt:59-61``; ``manage_asr/ManageASRViewModel.kt:143-164``

**Hallazgo MA-07 (IN): ninguna referencia tiene una identidad de conjunto con integridad conjunta; cada grupo resuelve la completitud con una regla propia.** En OGAM conviven seis criterios: existencia de todos los archivos, tamaño mínimo de 10 MB, reglas de archivos por *backend*, tamaño y hash por archivo, directorio no vacío y manifiesto firmado con hash por archivo. El único que **verifica el conjunto contra una identidad publicada** es el de los paquetes de motor (manifiesto firmado), que además separa «instalado» de «aceptado» mediante una ejecución de prueba. **Disposición:** NEW_CANDIDATE (concepto *Model Artifact Group* para la matriz §97, §9.3): un modelo es disponible solo cuando todos sus miembros obligatorios están verificados contra la identidad del conjunto; un miembro opcional ausente produce una disponibilidad degradada y declarada, no una disponibilidad completa.

**Hallazgo MA-08 (IN): la pertenencia de un proyector por nombre es una heurística que ya falló.** ``mmproj.ts:1-13`` documenta que había tres reglas divergentes de pertenencia y que la más laxa emparejó un proyector E4B con un modelo E2B, causa de fallos de inicialización multimodal (2026-07-14). La regla actual es estricta pero sigue derivándose de nombres de archivo. **Disposición:** EXTENDS_EXISTING (UC-39 paso 2 y §11.3 del análisis de inferencia: la relación entre miembros debe venir del catálogo o de los metadatos, no del nombre; II).

4.2 Criterios candidatos para ehangor
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Propuestas (PR), no diseño: dimensiones que una autoridad futura tendría que fijar si UC-39 se especifica, extraídas de lo observado:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dimensión (§49)
     - Lo observado que lo motiva
     - Criterio candidato
   * - Identidad del conjunto
     - ``ModelKey`` sin revisión (OGAM); identidad por revisión de 40 hex en embeddings recomendados y VoiceBlueprintPro (1.4.1, §11.3)
     - Origen, revisión inmutable y lista de miembros con su rol; otra revisión es otro modelo (UC-39 A5)
   * - Dependencias y versiones compatibles
     - Proyector por tallo de nombre (MA-08); paquete de motor ligado a *build* de llama.cpp, React Native y *hash* del puente
     - La compatibilidad entre miembros y con el runtime se declara en el catálogo, no se deduce de nombres
   * - Integridad individual
     - Hash calculado solo ante tamaño discrepante (MA-04); Whisper sin verificación
     - SHA-256 de cada miembro contra la revisión fijada, **siempre**; el tamaño solo como comprobación temprana
   * - Integridad conjunta
     - Manifiesto firmado de los paquetes de motor; ``verify_build`` de ehangor rechaza archivos de más (``scripts/acquire_ffmpeg.py:123-146``)
     - El conjunto instalado tiene exactamente los miembros del manifiesto
   * - Estado parcial y disponibilidad
     - Qwen3-ASR «descargado» si existen los dos archivos; SmolChat «descargado» si existe el directorio; OGAM visión degradada a texto
     - Parcial ≠ disponible; degradado solo si el miembro ausente es opcional y el catálogo lo declara
   * - Instalación
     - Publicación de ehangor por carpeta temporal y ``rename`` (``install_build``, l. 182-202); OGAM mueve archivo a archivo
     - Publicación atómica del conjunto completo
   * - Eliminación
     - OGAM: no se borra el registro si el disco rechaza el borrado (``textProvider.ts:211-214``)
     - El registro sigue al disco; UC-39 A7 (no con un job activo)
   * - Recuperación
     - Reutilización de partes solo con tamaño y hash (OGAM multiarchivo)
     - Un miembro ya presente se reutiliza solo si verifica

5. Artefactos incluidos en Git en OGAM (§51)
--------------------------------------------

5.1 Inventario
~~~~~~~~~~~~~~

Tamaños de los archivos del árbol de trabajo de ``25ed01f``; SHA-256 calculados en este análisis (EJ). No hay Git LFS para ellos (``.gitattributes`` solo cubre ``releases/*.apk``). El paquete del clon superficial ocupa 345 MiB.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Artefacto
     - Tamaño
     - Procedencia
     - Licencia
     - Relación con la aplicación
   * - ``assets/ggml-hexagon/libggml-htp-v{73,75,79,81,85}.so`` (5)
     - 5 181 000 B
     - *Backend* Hexagon de llama.cpp, actualizado con llama.rn (``10e8fd4``, 2026-09-18, DE); no hay manifiesto ni hash registrado en el repositorio
     - MIT (llama.cpp), II: no declarada junto a los archivos
     - Aceleración NPU del motor de texto en Snapdragon (§35 de la instrucción, otro responsable)
   * - ``assets/qnnlibs/`` (23 ``.so``: ``libQnnHtp``, ``libQnnHtpV68`` a ``V81`` con ``Skel`` y ``Stub``, ``libQnnSystem``, ``libstable_diffusion_core``)
     - 149 763 264 B
     - Añadidas con el módulo nativo de local-dream (``8b8c87d``, 2026-02-04, DE); ``LocalDreamModule.kt:253-264`` las copia de ``assets`` al almacenamiento al cargar
     - **No declarada en el repositorio.** Las bibliotecas QNN pertenecen al SDK de Qualcomm AI Engine Direct (II: licencia propietaria del fabricante; no verificada)
     - Generación de imágenes en NPU
   * - ``assets/models/all-MiniLM-L6-v2-Q8_0.gguf``
     - 25 008 064 B; SHA-256 ``263215c3cadd6e16740741a7624ab4cbb6c8e777688bd5331ecfbf5681c2f8ed``
     - **Coincide byte a byte** con ``all-MiniLM-L6-v2-Q8_0.gguf`` de ``second-state/All-MiniLM-L6-v2-Embedding-GGUF``, revisión ``544f204f2eaa2d71361ffc74d6df7170285b286a`` (EJ, API de Hugging Face, 2026-11-29). El repositorio no registra el origen ni el hash
     - Apache-2.0 según la ficha del repositorio de Hugging Face (DE)
     - Modelo de embeddings incluido para RAG (``rag/embedding.ts:11``; ``docs/ARCHITECTURE.md:246``)
   * - ``assets/models/nsfw_384_xnnpack_fp32.pte``
     - 22 615 432 B; SHA-256 ``53d0be62ecb5e1d5221d2e7998b71e266d799739aeedd57af7710774f07adf1e``
     - ``Marqo/nsfw-image-detection-384`` exportado a un programa ExecuTorch XNNPACK con ``scripts/content-safety/export_nsfw_classifier.py`` (``executorch==1.0.0``); sin hash fijado ni revisión del modelo de origen (DE, ``scripts/content-safety/README.md``; ``c634352``, 2026-11-23)
     - Apache-2.0 (DE)
     - Clasificador aplicado a cada imagen generada (``contentSafety/imageSafety.ts:21``)
   * - ``assets/index.android.bundle``
     - 1 751 382 B
     - Paquete JavaScript generado
     - El del proyecto (MIT)
     - Artefacto de construcción versionado
   * - ``jniLibs/arm64-v8a/libstable_diffusion_core.so``; ``ios/all-MiniLM-L6-v2-Q8_0.gguf``; ``ios/nsfw_384_xnnpack_fp32.pte``
     - Las copias de iOS tienen el mismo SHA-256 que las de Android (Git las guarda una vez)
     - Como arriba
     - Como arriba
     - Inclusión por plataforma

**Impacto en construcción y distribución (IN + II).** ``android/app/build.gradle:162-164`` declara ``noCompress 'gguf', 'pte'`` para que los modelos se copien byte a byte del APK; ``EmbeddingModelAssetTest.kt`` comprueba existencia, tamaño mayor de 1 MB y la firma ``GGUF`` (PT), no el hash. Unos 203 MB de artefactos viajan en cada APK para Android (II: las bibliotecas QNN de todas las versiones de Hexagon se incluyen aunque un dispositivo use una sola) y en el historial de Git cada actualización añade otra copia (II).

**Hallazgo MA-09 (IN): el mismo proyecto aplica la estrategia contraria para otros binarios.** ``scripts/video/build-hexagon.sh`` construye las bibliotecas Hexagon de vídeo **fuera** de Git, con el SDK fijado por versión y SHA-256 (l. 5-6), y borra un archivo que no verifica antes de reanudar con ``curl -C -`` para no reanudar indefinidamente sobre bytes malos (l. 39-45); los paquetes de motor y el modelo incluido por la tienda también se obtienen y verifican fuera del repositorio (§4.1). La documentación del repositorio, además, ya no coincide con lo versionado: ``docs/GPU-ACCELERATION-INVESTIGATION.md:302-306`` lista ``libggml-htp-v69.so``, que no existe en ``25ed01f``. **Disposición:** NOT_APPLICABLE como estrategia para ehangor (§51 de la instrucción). **ALREADY_COVERED** por ADR-0038 y ADR-0039 (binarios fuera del repositorio, manifiesto versionado con SHA-256 y licencia, instalación en los datos del usuario) y por ADR-0040 (material de terceros separado, sin modificar, con su procedencia). La lección de ``build-hexagon.sh`` sobre reanudar un archivo inválido es aplicable a una futura reanudación (§8.3).

6. SmolChat-Android: Hugging Face, descarga y registro (§83 y §84)
------------------------------------------------------------------

6.1 Módulo ``hf-model-hub-api``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Biblioteca Kotlin con Ktor y licencia Apache-2.0 (cabeceras de cada archivo). IN:

- **Búsqueda:** ``HFModelSearch.searchModels`` consulta ``/api/models`` con ``search``, ``filter``, ``sort``, ``direction``, ``limit``, ``full`` y ``config``; ``HFModelsAPI.kt`` fija ``filter = "gguf,conversational"``. La paginación sigue la cabecera ``Link`` y guarda la URL siguiente en la instancia; **si la respuesta no trae ``Link``, devuelve una lista vacía sin leer el cuerpo** (``HFModelSearch.kt``, ``?: return emptyList()``), y ``HFModels.getSearch()`` crea una instancia nueva en cada llamada mientras el ``PagingSource`` ignora el número de página. II: la última página o una búsqueda de una sola página se pierden, y cada carga pide de nuevo la primera página.
- **Metadatos:** ``HFModelInfo.ModelInfo`` lee identidad, autor, ``private``, ``disabled``, etiquetas, descargas, *likes* y fechas. **No lee licencia, ficha (``cardData``) ni el ``sha`` de la revisión.**
- **Árbol y selección:** ``HFModelTree`` consulta ``/api/models/<id>/tree/main`` (``HFEndpoints.kt:28``): rama fija, sin revisión. ``HFModelFile`` tiene ``type``, ``oid``, ``size`` y ``path`` y **descarta el objeto ``lfs``** donde la API publica el SHA-256 del contenido; ``oid`` es el identificador Git del archivo, no el SHA-256 de un archivo LFS (II, según la documentación pública de la API). El filtrado GGUF es por sufijo de ruta (``DownloadModelsViewModel.kt:200``), sin distinguir proyectores ni partes.
- **Pruebas:** ``HFModelTests.kt`` llama a la red real; las aserciones son mínimas (lista no vacía, como mucho cinco resultados, mensaje de error ante id inválido) (PT, no ejecutadas).

6.2 Descarga y registro
~~~~~~~~~~~~~~~~~~~~~~~

- **Descarga (IN + DE):** ``DownloadService`` (``ui/screens/manage_asr/DownloadService.kt``) usa la biblioteca Ketch 2.0.5 (``app/build.gradle.kts:141``), basada en WorkManager según su documentación; pausa y reanudación son **declaradas por la biblioteca y no inspeccionadas**. Un estado ``FAILED`` con progreso 100 se trata como éxito (l. 70-71); hasta cinco reintentos (l. 72-74). Las URL son ``resolve/main`` (``ViewHFModelScreen.kt:188``; ``PopularModelsList.kt:86-106``; ``ASRModels.kt``). El diálogo aún dice que el modelo irá a la carpeta de descargas y que hay que elegirlo a mano (``ViewHFModelScreen.kt:183-184``), lo que el código ya no hace.
- **Registro (IN):** al terminar, en la corrutina que observa la descarga, ``GGUFReader`` lee la longitud de contexto y la plantilla de chat, y ``appDB.addModel`` inserta el modelo con **``url = ""``** (``DownloadModelsViewModel.kt:91-107``; ``AppDB.kt:195-206``). II: si el proceso muere entre el fin de la transferencia y esa corrutina, el archivo queda sin registrar.
- **Persistencia (IN):** ``LLMModel`` (``data/ModelsDB.kt``) guarda id autoincremental, nombre, URL, ruta, contexto y plantilla. Ni hash, ni revisión, ni tamaño, ni licencia.
- **Recuperación (IN):** al construirse, ``llm/ModelsRepository`` borra las filas cuyo archivo no existe; no detecta archivos sin fila. ``checkIfModelsDownloaded`` devuelve verdadero si existe **cualquier** ``.gguf`` en la carpeta de la aplicación. ``services/ModelsRepository.kt`` es un duplicado que ningún archivo importa.
- **Eliminación (IN):** borra el archivo y la fila (``ModelsRepository.deleteModel``).

6.3 Extracción de los modelos ASR
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``ManageASRViewModel.unzipModel`` (l. 143-164, IN): extrae en el directorio final, sin carpeta temporal; ``Files.copy`` sin reemplazo, de modo que una segunda extracción tras una parcial falla (II); el nombre de cada entrada se une a la ruta de destino sin comprobar que quede dentro (sin protección contra *zip slip*; II: el origen es un repositorio fijo del autor); y la rama ``__MACOSX`` hace ``continue`` sin avanzar a la siguiente entrada (II: bucle infinito si el zip la contiene). El modelo cuenta como descargado si existe el directorio.

6.4 Qué se sabe antes y después de descargar
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Momento
     - SmolChat
     - OGAM
   * - Antes
     - Identidad del repositorio, autor, etiquetas, popularidad, fechas; ruta, tamaño y ``oid`` de cada archivo en ``main``
     - Archivos, tamaños y SHA-256 de LFS de Hugging Face (``huggingface.ts:346-360``); revisión fijada solo para la reparación de visión y los recomendados; requisitos de memoria del catálogo (no verificado)
   * - Después
     - Longitud de contexto y plantilla de chat (``GGUFReader``)
     - Metadatos GGUF y comprobaciones de carga (fuera de este análisis)
   * - Nunca
     - SHA-256, revisión, licencia
     - Licencia por modelo en la descarga general (II: solo el modelo incluido por la tienda empaqueta su licencia)

6.5 Comprobaciones pedidas por §84
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Comprobación
     - SmolChat
     - OGAM
     - PocketPal AI (1.4.1)
     - ehangor (existente)
   * - SHA-256
     - No
     - Parcial: solo ante tamaño discrepante en Android (MA-04); siempre en imagen multiarchivo, embeddings y paquetes de motor
     - No para GGUF; sí para Phonon TTS
     - Sí para la build multimedia (``sha256_of``, ``verify_build``); no para medios (UC-26 ausente)
   * - Revisión fijada
     - No (``main``)
     - Parcial (embeddings recomendados, reparación, curados ``offgrid/*``)
     - No examinado en 1.4.1
     - Sí para la build multimedia (URL fechada del manifiesto, ADR-0038)
   * - Reanudación
     - Declarada por Ketch (no verificada)
     - Android sí (``Range`` sin validador); iOS solo dentro de la sesión
     - Sí con ``Range`` e ``If-Range``
     - Medios sí (``continuedl``); build multimedia no (INF-20)
   * - Recuperación tras reinicio
     - No propia
     - Hidratación, re-encolado y restauración de la cola (MA-03)
     - Sí (motor nativo)
     - Sí para jobs (UC-06, ``RecoverInterruptedJobs``)
   * - Transacción de instalación
     - No (registro en callback; extracción en destino)
     - Por archivo (mover y registrar); no por conjunto
     - *Sentinel* de instalación ASR
     - Sí para la build multimedia (temporal y ``rename``); medios: parciales por job y movimiento final
   * - Identidad de conjuntos
     - No
     - Reglas ad hoc por grupo (MA-07)
     - No examinado
     - Sí para la build multimedia (manifiesto con lista exacta de archivos)

**Hallazgo MA-10 (IN): SmolChat no aporta mecanismos de adquisición nuevos para ehangor; sí contraejemplos.** Su valor para §84 es mostrar lo que falta cuando la descarga, el registro y la extracción no forman una transacción: archivos sin registrar, modelos parciales considerados disponibles y procedencia (``url``) no conservada. **Disposición:** NOT_APPLICABLE como mecanismo; EXTENDS_EXISTING como evidencia para UC-39 (pasos 5 y 6, criterios de aceptación 1 y 2).

7. PocketPal AI como referencia (riesgo R-53)
---------------------------------------------

La 1.4.1 estableció que PocketPal AI acepta un GGUF descargado si su tamaño difiere menos de un 0,1 % y empieza por la firma ``GGUF``, sin SHA-256, y descarta el ``sha256`` de las reglas de dispositivo (aplicaciones de IA local, §5.1; riesgo R-53). **Corroborado** en ``25b1c1c`` (``src/services/downloads/DownloadManager.ts:76-97``, IN). OGAM tiene la misma tolerancia del 0,1 % y, a diferencia de PocketPal, sí recibe y persiste el SHA-256 de LFS (``DownloadEntity.expectedSha256``), pero solo lo usa para desempatar un tamaño discrepante (MA-04). SmolChat ni siquiera lo obtiene (§6.1). Las tres referencias de chat comparten, por tanto, el mismo hueco por motivos distintos. **Disposición:** EXTENDS_EXISTING de R-53 (propuesta de ampliación en las propuestas integrables).

8. Comparación con la adquisición existente de ehangor (§50)
------------------------------------------------------------

8.1 Mecanismos existentes
~~~~~~~~~~~~~~~~~~~~~~~~~

Recuperados del código en ``3a96c90`` (IN). Las líneas citadas en la 1.4.1 (``37c76d4``) siguen siendo válidas para ``scripts/acquire_ffmpeg.py``.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Responsabilidad
     - Mecanismo existente
     - Alcance real
   * - Cola y concurrencia
     - Cola persistente en SQLite y *pool* de procesos *worker* (``ehangor/job_queue/run_queue.py``; ADR-0034)
     - Trabajos de cualquier tipo que se puedan expresar como job
   * - Job y estados
     - ``JobKind`` (``EXPANSION``, ``DOWNLOAD``), siete ``JobStatus`` y ``ALLOWED_TRANSITIONS`` (``ehangor/jobs/job_kind.py``, ``job_status.py``, ``job_lifecycle.py:5-22``)
     - El ciclo de vida no depende de qué se descarga
   * - Identidad y duplicados
     - ``MediaKey`` (extractor e identificador) para no descargar dos veces (``ehangor/jobs/media_key.py``; ADR-0012)
     - Solo medios
   * - Reintento
     - ``Job.retry`` con ``attempt_count`` que **conserva** la carpeta de parciales para reanudar (``ehangor/jobs/job.py:107-123``; UC-07)
     - Genérico
   * - Recuperación
     - ``RecoverInterruptedJobs`` y ``Job.recover_from_interruption`` (``job.py:230-246``; UC-06)
     - Genérico
   * - Cancelación
     - Petición registrada y aplicada por el único proceso que cambia estados (``job_request.py``); terminación del árbol de procesos (``ehangor/workers/``)
     - Genérico para un trabajo en proceso aparte
   * - Parciales
     - Carpeta por job con *owner token*; una carpeta ajena se aparta, no se reutiliza (``job.py:144-164``; ``ehangor/media_extraction/partial_files.py``; ADR-0030)
     - Genérico
   * - Reanudación
     - yt-dlp con ``continuedl`` y ``paths.temp`` en la carpeta de parciales (``ehangor/media_extraction/yt_dlp_parameters.py:75, 84, 135-136``)
     - **Solo medios**; ``download`` de ``scripts/acquire_ffmpeg.py:149-159`` copia la respuesta entera
   * - Integridad y procedencia
     - Manifiesto versionado (``third_party/ffmpeg/SOURCE.md``) con URL fechada, SHA-256 del zip, de cada archivo y de ``LICENSE.txt``; ``verify_build`` rechaza archivos de más (``scripts/acquire_ffmpeg.py:85-146``); verificación en cada localización con caché por tamaño y fecha (``ehangor/ffmpeg_discovery/managed_build.py``, ``checksum_cache.py``; ADR-0006)
     - **Solo la build multimedia**; los medios no se verifican (UC-26 ausente)
   * - Publicación atómica
     - Extracción en temporal del mismo sistema de archivos y ``rename`` (``install_build``, l. 182-202); yt-dlp mueve el terminado desde la carpeta de parciales
     - Build multimedia y medios
   * - Ubicación de dependencias
     - ``<datos del usuario>/ehangor/ffmpeg/<build>/`` (ADR-0039); el repositorio guarda el manifiesto, no los binarios (ADR-0038)
     - Build multimedia
   * - Motivos de fallo
     - ``FailureReason`` (``NETWORK`` … ``WORKER_CRASHED``, ``UNKNOWN``; ``ehangor/jobs/failure_reason.py``)
     - Sin integridad, licencia ni espacio como motivos propios (UC-17 ausente)

8.2 Matriz de adquisición por tipo de artefacto
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Cobertura con el vocabulario de §98. «Reutilizable» significa que el mecanismo existente cumple la responsabilidad sin un contrato distinto; las condiciones adicionales son las que la evidencia de este análisis muestra necesarias (PR).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Artefacto
     - Reutilizable tal cual
     - Condiciones adicionales
     - Cobertura
     - Disposición
   * - Vídeo y audio
     - Todo §8.1 salvo la integridad
     - Verificación del resultado sin descargar de nuevo (UC-26)
     - Cubierta (obtención); parcialmente cubierta (verificación)
     - ALREADY_COVERED
   * - Subtítulos (de la fuente)
     - Igual que vídeo y audio (los obtiene yt-dlp en el mismo job)
     - Ninguna nueva en este análisis
     - Cubierta
     - ALREADY_COVERED
   * - Modelos (pesos)
     - Cola, job, reintento, recuperación, cancelación, carpeta de parciales, publicación atómica, manifiesto con SHA-256, ubicación en los datos del usuario
     - (1) Identidad por origen, revisión y archivo en lugar de ``MediaKey``; (2) SHA-256 **siempre** contra la revisión fijada (MA-04, R-53); (3) reanudación HTTP con validador (``If-Range`` o equivalente) y descarte de un parcial que no verifica (MA-09); (4) registro con procedencia y licencia (UC-39 paso 6); (5) espacio previo (UC-17); (6) motivo de fallo de integridad
     - Parcialmente cubierta
     - EXTENDS_EXISTING (INF-20 sigue vigente)
   * - Proyectores, tokenizers y configuración
     - Lo mismo que los pesos
     - Pertenencia declarada por el catálogo, no por el nombre (MA-08); disponibilidad del conjunto (MA-07)
     - Requiere ampliación conceptual
     - NEW_CANDIDATE (*Model Artifact Group*)
   * - Runtimes y bibliotecas nativas
     - Manifiesto, SHA-256 por archivo, lista exacta, publicación atómica y ubicación fuera del repositorio (patrón de ADR-0038 y ADR-0039)
     - Compatibilidad con plataforma, ABI y versión del puente; licencia por componente (R-50); no extender ADR-0039 automáticamente (R-50)
     - Parcialmente cubierta
     - EXTENDS_EXISTING; ADR-0039 se preserva
   * - Engine Packs (actualización de motor sin actualizar la aplicación)
     - Manifiesto y SHA-256
     - Firma del manifiesto con clave fijada, instalación a prueba con ejecución de comprobación, retorno al motor incluido y descarte tras fallos de arranque (§4.1); en iOS no es posible cargar código descargado
     - No necesaria bajo las condiciones actuales
     - DEFERRED (sin necesidad de ehangor que la exija; §36 de la instrucción, otro responsable)

**Hallazgo MA-11 (IN + PR): no hay una diferencia contractual que justifique una segunda cola de descargas.** Lo que distingue la adquisición de un modelo de la de un medio es la **identidad**, la **fuente de verdad de la integridad** (manifiesto y hash frente a ninguno), la **completitud de un conjunto** y el **registro con procedencia y licencia**. Ninguna de esas diferencias toca el orden, la concurrencia, los estados, el reintento, la cancelación ni la recuperación de un trabajo, que es el contrato de la cola. Las referencias tampoco la justifican: OGAM llegó a un servicio único después de varios caminos paralelos que se contradecían (§2), y su límite de tres descargas simultáneas (§3.2) es una regla de admisión, no otra cola. La diferencia que sí podría ser contractual es que una operación de procesamiento **necesite** un modelo que falta (disparador de UC-39): es una dependencia entre trabajos, no una cola distinta. **Disposición:** ALREADY_COVERED por el diseño §18.3 y §18.6 y el análisis de inferencia §13.6 (una sola cola; ampliar ``JobKind`` en lugar de duplicar); la dependencia entre trabajos queda DEFERRED como pregunta (§11).

8.3 Lo que la reanudación de modelos tendría que respetar
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

UC-39 paso 4 y A3 siguen sin mecanismo (INF-20, CONFLICT menor preservado; el diseño §18.6 ya lleva la corrección). Este análisis añade condiciones observadas (PR), sin elegir implementación:

- Reanudar solo si el servidor confirma que el recurso es el mismo (``If-Range`` con ETag fuerte, como PocketPal, 1.4.1; OGAM reanuda con ``Range`` sin validador y depende de que el servidor responda 200 para reiniciar, ``WorkerDownload.kt:193-196``). Con una URL de revisión inmutable el riesgo baja, pero no desaparece si la URL no está fijada (OGAM ``resolve/main`` por omisión, ``huggingface.ts:279-287``).
- Un parcial que no verifica se descarta antes de reanudar (MA-09).
- El hash se calcula al final siempre, no solo ante discrepancia (MA-04).
- La carpeta de parciales con *owner token* de ehangor (ADR-0030) ya resuelve que un intento no reanude los parciales de otro trabajo; OGAM no tiene equivalente (II).

9. Matriz de responsabilidades de adquisición
---------------------------------------------

9.1 Frente a ehangor
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Responsabilidad
     - Evidencia de referencia
     - ehangor
     - Cobertura
     - Disposición
   * - Identidad del artefacto
     - ``ModelKey`` sin revisión (OGAM); nombre de archivo (SmolChat); revisión fijada (VoiceBlueprintPro, 1.4.1)
     - ``MediaKey`` (medios); nombre de build en el manifiesto (ffmpeg); DC-18 «nombre y versión (inferido)»
     - Parcialmente cubierta
     - EXTENDS_EXISTING (UC-39 pasos 2 y 6)
   * - Descarga y concurrencia
     - Cola única con admisión (OGAM, MA-11)
     - Cola y *pool* (ADR-0034)
     - Cubierta
     - ALREADY_COVERED
   * - Reanudación
     - OGAM Android (``Range``); PocketPal (``If-Range``)
     - Medios sí; resto no (INF-20)
     - Parcialmente cubierta
     - EXTENDS_EXISTING (§8.3)
   * - Integridad individual
     - Hash ignorado con tamaño correcto (MA-04); paquetes de motor verificados siempre
     - ``verify_build``, ``verify_managed_build``
     - Cubierta para dependencias; no cubierta para medios (UC-26)
     - ALREADY_COVERED (dependencias); EXTENDS_EXISTING (modelos)
   * - Integridad conjunta y disponibilidad
     - Seis criterios en OGAM (MA-07); directorio existente en SmolChat
     - Lista exacta de archivos del manifiesto (ffmpeg)
     - Requiere ampliación conceptual
     - NEW_CANDIDATE
   * - Publicación atómica
     - Archivo a archivo (OGAM); destino directo (SmolChat)
     - Temporal y ``rename``
     - Cubierta
     - ALREADY_COVERED
   * - Registro, procedencia y licencia
     - ``url = ""`` (SmolChat); licencia empaquetada solo para el modelo incluido (OGAM)
     - Manifiesto con licencia (ffmpeg); UC-39 paso 6 sin implementación
     - Parcialmente cubierta
     - EXTENDS_EXISTING (UC-39, R-37)
   * - Reintento
     - Cuatro casos en OGAM (§3.3)
     - ``Job.retry`` conserva parciales
     - Cubierta
     - ALREADY_COVERED; el caso «terminado pero no instalado» es una condición a recordar (PR)
   * - Recuperación tras cierre
     - Tres escritores en OGAM (MA-03)
     - Un solo proceso cambia estados (UC-06)
     - Cubierta
     - ALREADY_COVERED
   * - Cancelación
     - Capacidad declarada por tipo (MA-02)
     - Cooperativa y por árbol de procesos
     - Cubierta para trabajos en proceso aparte
     - ALREADY_COVERED
   * - Eliminación
     - El registro sigue al disco (OGAM)
     - UC-39 A7 (propuesto); archivos ajenos nunca se borran (ADR-0030)
     - Parcialmente cubierta
     - EXTENDS_EXISTING
   * - Artefactos en el repositorio
     - 203 MB de binarios y modelos en Git (OGAM)
     - ADR-0038, ADR-0039, ADR-0040
     - No aplicable como estrategia
     - NOT_APPLICABLE

9.2 Propuesta para la matriz diferencial (§97)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Solo para las cuatro responsabilidades de §97 que toca este análisis; la matriz es de otro responsable y se entrega como propuesta (PR).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Responsabilidad
     - Necesidad
     - Contrato esperado
     - Implementación existente
     - Cobertura
     - Disposición
   * - Model Management
     - NEED-05, NEED-07 (CAP-AI-03)
     - UC-39: obtener, verificar, registrar con procedencia y licencia, eliminar
     - Ninguna para modelos; patrón de obtención verificada de ffmpeg
     - Parcialmente cubierta (orientación sí, implementación ausente)
     - ALREADY_COVERED en orientación; EXTENDS_EXISTING por MA-04, MA-10 y MA-11
   * - Model Artifact Group
     - NEED-07
     - Identidad del conjunto, miembros con rol, integridad individual y conjunta, disponibilidad solo con miembros obligatorios verificados
     - ``verify_build`` (lista exacta) para la build multimedia
     - Requiere ampliación conceptual
     - NEW_CANDIDATE (MA-07, MA-08)
   * - Retry
     - NEED-02
     - Repetición controlada que conserva lo reutilizable
     - ``Job.retry``; UC-07
     - Cubierta
     - ALREADY_COVERED
   * - Job Recovery
     - NEED-02 (CAP-AI-07)
     - Continuar tras cierre sin dos escritores
     - ``RecoverInterruptedJobs``; UC-06
     - Cubierta para la obtención; reanudación HTTP de modelos no cubierta
     - ALREADY_COVERED; EXTENDS_EXISTING (INF-20)

10. Disposición de los hallazgos
--------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Hallazgo
     - Evidencia
     - Nuevo o reutilizado
     - Disposición
     - Autoridad afectada
   * - MA-01
     - V2 y V3 se contradicen; el código sigue a V3
     - DE + IN (§2.1)
     - Nuevo
     - NOT_APPLICABLE
     - —
   * - MA-02
     - Consolidación por agregador con capacidades como datos
     - IN (§2.2)
     - Nuevo
     - EXTENDS_EXISTING
     - UC-05 A7; UC-39
   * - MA-03
     - La reconciliación del servicio no se invoca: tres escritores de recuperación
     - IN + DE (§2.2)
     - Nuevo
     - EXTENDS_EXISTING
     - UC-06; CAP-AI-07
   * - MA-04
     - SHA-256 solo ante tamaño discrepante (Android); ninguno en iOS ni en Whisper
     - IN (§3.2)
     - Nuevo
     - EXTENDS_EXISTING
     - R-53; UC-39 paso 5
   * - MA-05
     - Prueba que nombra un comportamiento que no prueba
     - PT + IN (§3.4)
     - Nuevo
     - EXTENDS_EXISTING
     - Modelo de verificación (conocimiento)
   * - MA-06
     - Receptor del administrador del sistema sin productor; abandono compartido con SmolChat
     - IN + II (§3.4)
     - Nuevo
     - NOT_APPLICABLE / EXTENDS_EXISTING
     - §99 de la instrucción
   * - MA-07
     - Sin identidad ni integridad de conjunto; seis criterios de completitud
     - IN (§4.1)
     - Nuevo
     - NEW_CANDIDATE
     - Matriz §97; UC-39
   * - MA-08
     - Pertenencia del proyector por nombre, con fallo documentado
     - IN (§4.1)
     - Nuevo
     - EXTENDS_EXISTING
     - UC-39 paso 2; análisis de inferencia §11.3
   * - MA-09
     - Binarios y modelos en Git frente a obtención verificada fuera de Git en el mismo proyecto
     - IN + EJ (§5)
     - Nuevo
     - NOT_APPLICABLE (estrategia); ALREADY_COVERED (ADR-0038, ADR-0039, ADR-0040)
     - ADR-0038, ADR-0039, ADR-0040
   * - MA-10
     - SmolChat sin hash, revisión, transacción ni identidad de conjunto
     - IN (§6)
     - Nuevo
     - NOT_APPLICABLE / EXTENDS_EXISTING
     - UC-39
   * - MA-11
     - Sin diferencia contractual para una segunda cola de descargas
     - IN + PR (§8.2)
     - Corrobora la 1.4.1 (§13.6)
     - ALREADY_COVERED
     - Diseño §18.3 y §18.6
   * - R-53 (1.4.1)
     - PocketPal sin SHA-256 en GGUF
     - IN (§7)
     - Corroborado
     - EXTENDS_EXISTING (ampliación con OGAM y SmolChat)
     - Lista de riesgos
   * - INF-20 (1.4.1)
     - Solo los medios reanudan
     - IN (§8.1)
     - Corroborado en ``3a96c90``
     - CONFLICT menor preservado / EXTENDS_EXISTING
     - Diseño §18.6; UC-39 paso 4

11. No aplicable y pendientes
-----------------------------

**No aplicable a ehangor (explícito):**

- Incluir modelos, bibliotecas nativas o paquetes generados en el repositorio (MA-09; ADR-0038 a ADR-0040).
- El administrador de descargas del sistema Android y su receptor (MA-06).
- Las reglas de pertenencia de proyectores por nombre de archivo como fuente de verdad (MA-08).
- La interfaz de usuario de descargas de OGAM y SmolChat (diálogos, tarjetas, agrupación de progreso): ehangor no es una aplicación de chat (análisis de aplicaciones de IA local, §1).
- Paquetes de motor por ahora: no hay necesidad que los exija (DEFERRED, no NOT_APPLICABLE).

**Preguntas abiertas (DEFERRED, sin decisión):**

- ¿Una operación que necesita un modelo ausente crea un trabajo de adquisición del que depende, o falla y pide al User obtenerlo (disparador de UC-39)? Afecta a la relación entre jobs, no a la cola (MA-11).
- ¿La identidad de un modelo en ehangor incluye la revisión inmutable del origen (UC-39 A5 apunta a que sí)? DC-18 la deja inferida.
- ¿Un miembro opcional ausente (proyector) produce un modelo disponible con capacidad reducida o un modelo no disponible? OGAM eligió lo primero; no hay regla en ehangor.

12. Propuestas para autoridades compartidas
-------------------------------------------

Este documento no modifica autoridades compartidas. Las propuestas exactas (fila de disposición documental, entrada de índice, filas del inventario de referencias, ampliación de R-53 y filas para la matriz §97) quedan en el registro de hallazgos del responsable de esta investigación para su integración por la coordinación. En resumen:

- **Riesgos:** ampliar R-53 con OGAM (hash disponible y no calculado con tamaño correcto; Whisper sin verificación) y SmolChat (SHA-256 descartado del árbol de Hugging Face).
- **Inventario de referencias:** añadir a OGAM los hallazgos MA-01 a MA-09 y el clon de historial; a SmolChat, MA-06 y MA-10.
- **Matriz §97:** §9.2.

13. Limitaciones e investigación pendiente
------------------------------------------

- No se ejecutó ninguna prueba ni aplicación: «corregido» y «persiste» se refieren al código inspeccionado (§2.2).
- ``pro`` y ``@offgrid/*`` no están disponibles: proveedores TTS y vídeo, catálogo y regla de pertenencia de proyectores sin verificar.
- Ketch no se inspeccionó: la reanudación y la recuperación de SmolChat quedan como declaradas por la biblioteca.
- La licencia de las bibliotecas QNN y su condición de redistribución no se verificaron.
- El historial de OGAM se consultó solo por mensajes de commit (sin árboles): las fechas de los cambios de archivos concretos no se reconstruyeron.
- Pendiente para una etapa posterior, si el Responsable lo autoriza: comprobar con un servidor local controlado (sin pesos reales) el comportamiento de reanudación con ``Range`` sin validador frente a un recurso cambiado, que aquí es inferencia.
