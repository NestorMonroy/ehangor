.. _knowledge-base-research-model-residency-and-memory-analysis:

======================================================
Residencia de modelos, memoria y ciclo de vida nativo
======================================================

:Responsabilidad: conocimiento investigado sobre cómo una aplicación local mantiene modelos cargados en memoria, cuánta memoria les concede, cómo los libera, cómo reacciona a la presión del sistema y cómo protege los contextos nativos frente a operaciones concurrentes; reconstruido a partir de Off Grid AI (OGAM) y contrastado con SmolChat-Android, con la evidencia, la cobertura y la disposición de cada responsabilidad frente a las autoridades vigentes de ehangor.
:Estado: investigación del 2026-11-29 (instrucción ehangor 1.4.2, Parte V, §22 a §31, §41 y la parte de residencia del §56). Análisis estático de código, pruebas y documentación. **No se compiló ni se ejecutó OGAM ni SmolChat, no se ejecutó ninguna de sus pruebas y no se midió nada en un dispositivo.** Las únicas operaciones ejecutadas son la generación del diagrama de §9.1 y la consulta de documentación pública de las plataformas. No es una decisión, un diseño ni una política de memoria de ehangor.
:Fuentes: OGAM ``https://github.com/off-grid-ai/OGAM`` ``25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90`` (árbol ``4a7b299efe5490a8c035403dfba3bc413be1c423``); SmolChat-Android ``https://github.com/shubham0204/SmolChat-Android`` ``af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3``; cabeceras de llama.cpp ``918fe468dbaae80bcdaf975c1b368023f2578ead``; Off Grid AI Desktop ``fe1b086f7cb9855928287dd056614c59d5c9537d`` (solo búsqueda); documentación de Android (``ActivityManager.MemoryInfo``, «Memory allocation among processes»), de Apple (``os_proc_available_memory``) y páginas de manual de Linux (``proc_pid_smaps(5)``, ``mlock(2)``), consultadas el 2026-11-29; código y autoridades de ehangor citados en cada sección. Solo se citan rutas, líneas y símbolos; no se copia código.
:Relación con ehangor: insumo del :ref:`diseño, §18.4 <architecture-03-target-architecture-and-evolution>` (admisión, recursos y cancelación de inferencia), de BR-46, SUP-P10, C16, UC-33 a UC-39 y de los riesgos R-33, R-39 y R-44. Amplía, sin sustituirla, la :ref:`investigación de inferencia local, §12 <knowledge-base-research-on-device-inference-analysis>` y la ficha de Off Grid AI del :ref:`análisis de aplicaciones de IA local <knowledge-base-research-local-ai-applications-analysis>`. No modifica la disposición de la investigación de inferencia, §12.5; entrega la evidencia contractual para su revisión (§12).

1. Método, evidencia y revisión
-------------------------------

1.1 Niveles de evidencia
~~~~~~~~~~~~~~~~~~~~~~~~

Cada hallazgo declara su nivel (instrucción 1.4.2, §16). Abreviaturas usadas en las tablas:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Abreviatura
     - Nivel
     - Qué prueba
   * - DE
     - Declarado
     - Que un documento o un comentario del proyecto lo afirma; no que el código lo haga
   * - DF
     - Declarado por el fabricante
     - Que la documentación oficial de la plataforma lo afirma, consultada en la fecha indicada
   * - IN
     - Inspeccionado
     - Que el código lo contiene (``ruta:línea``, símbolo); no que se ejecute así en un dispositivo
   * - CP
     - Cubierto por pruebas (no ejecutadas)
     - Que una prueba identificada lo afirma en sus aserciones; no que pase, y la prueba usa memoria simulada
   * - II
     - Inferencia del investigador
     - Razonamiento sobre el código o los documentos; puede ser falso
   * - PR
     - Propuesto
     - Disposición o alternativa para ehangor, no aprobada
   * - RE
     - Restringido
     - Evidencia inaccesible o condicionada (código privado, submódulo no inicializado)

No hay hallazgos de nivel Ejecutado, Evaluado ni Cualificado.

1.2 Referencias y revisiones
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Referencia
     - Identidad
     - Estado del material
   * - OGAM
     - Commit ``25ed01f8…`` (2026-11-28), árbol ``4a7b299e…``; clon superficial de profundidad 1 en ``/tmp/ref141/OGAM``
     - Completo salvo el submódulo ``pro`` (``https://github.com/off-grid-ai/mobile-pro.git``, privado) y los paquetes ``@offgrid/*`` (``package.json:44-55``: ``file:../shared/packages/…``), que están fuera del repositorio
   * - ``@offgrid/models``
     - ``package.json:48``; ``package-lock.json:4812-4815`` (``"resolved": "../shared/packages/models", "link": true``)
     - **RE**: no está en OGAM ni en Off Grid AI Desktop ``fe1b086`` (búsqueda de las definiciones sin resultado); ``git ls-remote`` de ``off-grid-ai/shared`` pide credenciales. Contiene la política pura: ``planEviction``, ``admissionBudgetMB``, ``dirtyHeadroomMB``, ``hasDirtyPressure``, ``exceedsDirtyCeiling``, ``fitsWithoutEviction``, ``memoryWarningVictims``, ``freesIdleSpeechForGeneration``, ``phoneLoaderShare``, ``mobileUseMmap`` y ``fitTier`` (importaciones en ``src/services/modelResidency/index.ts:17-27``, ``src/services/memoryBudget.ts:43``, ``src/services/llmHelpers.ts:2``)
   * - SmolChat-Android
     - Commit ``af1ad0a6…``; árbol ``b7d2e3c1…``
     - Submódulo ``external/llama.cpp`` fijado en ``0ec4027a2a0183de87c007069adddc06e665f7de`` **no inicializado** (RE)
   * - llama.cpp
     - ``918fe468…`` en ``/tmp/ref141/llama.cpp``
     - Solo cabeceras públicas: no es la revisión que fija SmolChat ni la del *fork* ``@ogai/llama.rn`` de OGAM
   * - Documentación de plataformas
     - Páginas citadas en ``:Fuentes:``, consultadas el 2026-11-29
     - DF; pueden cambiar sin aviso

**Consecuencia de la restricción principal (RE).** El gestor de OGAM hace la entrada y salida (lectura de memoria, exclusión, descargas) y delega la decisión en ``@offgrid/models``. Las reglas de la política —qué cabe, qué se expulsa primero, qué presupuesto dinámico rige bajo presión— solo se conocen por **las aserciones de las pruebas** que la ejercitan (CP) y por los comentarios (DE). Ninguna fórmula de esa política se presenta aquí como inspeccionada.

1.3 Diferencial respecto de la 1.4.1 (§15)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Tema
     - Conocimiento de la 1.4.1
     - Aporte de esta investigación
   * - Residencia en OGAM
     - Existencia de un gestor multimodalidad con presupuesto, expulsión y veto (:ref:`aplicaciones de IA local <knowledge-base-research-local-ai-applications-analysis>`, ficha de Off Grid AI y H-06), con OC en ``residents.ts:1-30`` y ``memoryBudget.ts:1-20``
     - Contrato completo, consumidores, cadena real, defectos e inconsistencias (§2), políticas verificadas (§3), presupuesto con operadores y unidades (§4), presión (§10), Native Lane (§11)
   * - Tipos de memoria
     - Tabla de trabajo de nueve tipos marcada como II (inferencia local, §12.2)
     - Definiciones con fuente del fabricante y comparabilidad entre plataformas (§5)
   * - mmap
     - «Las páginas de los pesos son memoria del archivo que el sistema puede descartar» (II, inferencia local, §12.2)
     - Corroborado por la documentación de Android (DF) y matizado: en Android OGAM desactiva mmap para las cuantizaciones que llama.cpp reempaqueta (§6)
   * - Concurrencia
     - «ALREADY_COVERED … No se demuestra necesidad de mecanismos adicionales» (inferencia local, §12.5, línea 1961)
     - Evidencia contractual por responsabilidad, sin cambiar esa disposición (§12)

2. Mecanismo de residencia de OGAM (§22)
----------------------------------------

2.1 Archivos y responsabilidades
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Las seis rutas de la instrucción existen en la revisión leída (no cambiaron).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Ruta
     - Líneas
     - Responsabilidad
     - Nivel
   * - ``src/services/modelResidency/index.ts``
     - 499
     - ``ModelResidencyManager``: mapa de residentes, exclusión global, lectura de memoria, expulsiones, respuesta a avisos de memoria; instancia única ``modelResidencyManager`` (l. 498)
     - IN
   * - ``src/services/modelResidency/budget.ts``
     - 10
     - ``computeBudgetMB``: delega en ``modelMemoryBudgetMB`` con la política
     - IN
   * - ``src/services/modelResidency/residents.ts``
     - 65
     - Tipos ``ResidentSpec``, ``RegisteredResident``, ``EnsureResult``; ``MIN_BUDGET_MB = 1024`` (l. 24); atributos ``dirtyMemory``, ``prefersCopy``, ``startsMapped``, ``canEvict``, ``pinned``
     - IN
   * - ``src/services/modelResidency/logging.ts``
     - 56
     - Formato de las trazas ``[MEM-SM]`` de cada decisión (presupuesto, memoria disponible, residentes, plan)
     - IN
   * - ``src/services/memoryBudget.ts``
     - 190
     - Fracciones y reservas por política, umbral de aviso, crédito de memoria recuperable en Android, regla de ajuste de descargas y ``awaitMemoryReclaim``
     - IN
   * - ``src/services/activeModelService/``
     - 8 archivos, 1633 líneas
     - Carga y descarga de los modelos de texto e imagen a través del gestor (``index.ts``, ``loaders.ts``) y estimación de memoria (``memory.ts``)
     - IN

2.2 Contrato del gestor
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Operación
     - ``index.ts``
     - ¿Toma el lock?
     - Efecto
   * - ``runExclusive(label, fn)``
     - 141-153
     - Es el lock
     - Encadena ``fn`` detrás de la operación anterior (``opChain``); libera en ``finally`` aunque ``fn`` falle; el fallo anterior se ignora (``prev.catch``)
   * - ``makeRoomFor(spec, {override})``
     - 295-394
     - No: **el llamador debe tenerlo**
     - Refresca la memoria, calcula el presupuesto, planifica, comprueba el techo de memoria sucia, expulsa y devuelve ``{evicted, fits, budgetMB}``; si no cabe y no hay *override*, no expulsa nada
   * - ``ensureResident(spec, {load, unload})``
     - 396-421
     - No
     - ``makeRoomFor`` + carga + registro; **sin llamadores de producción** en ``src`` (solo pruebas)
   * - ``register(spec, unload)`` / ``unregister(key, symbol)``
     - 252-267
     - No (síncronas)
     - Registra un residente y devuelve un símbolo de propiedad; ``unregister`` solo borra si el símbolo coincide
   * - ``release(key)``
     - 424-426
     - No (síncrona)
     - Olvida la contabilidad sin descargar; no comprueba propietario
   * - ``evictByKey(key)``
     - 431-446
     - Sí
     - Expulsión pedida por el Usuario; respeta ``canEvict``; si la descarga falla, conserva el residente
   * - ``handleMemoryWarning()``
     - 102-126
     - Sí
     - Descarga los residentes que devuelve ``memoryWarningVictims`` (RE)
   * - ``reclaimSttForGeneration()``
     - 456-486
     - Sí (comprueba fuera y repite dentro)
     - Antes de generar, libera Whisper si el dispositivo es «ajustado» (``freesIdleSpeechForGeneration``, RE) y su propietario no lo veta
   * - ``canLoadWithoutEviction(spec)``
     - 239-241
     - No
     - Usado por el precargador para no expulsar nada al calentar
   * - ``markUsed(key)``
     - 243-246
     - No
     - Actualiza ``lastUsedAt``; **sin llamadores de producción efectivos** en ``src``: su único llamador es ``ensureResident`` (l. 404), que a su vez no tiene llamadores (QA142-T-06)
   * - ``setLoadPolicy`` / ``getBudgetMB`` / ``setBudgetOverrideMB``
     - 155-191
     - No
     - Política vigente (propietario único, l. 48-54) y presupuesto físico

**Estado administrado (IN, l. 45-61, 139):** mapa ``residents`` (clave de ranura: ``text``, ``image``, ``whisper``, ``embedding``…, no el modelo concreto), mapa de símbolos de registro, política, presupuesto forzado (pruebas), conjunto ``sessionOverrides`` de modelos aprobados con «Load Anyway» **solo en memoria** (se pierde al reiniciar, l. 55-61) y la cadena ``opChain``. Nada de la residencia se persiste: tras reiniciar no hay residentes (``docs/MEMORY_TEST_MATRIX.md``, §7: «nothing is resident after a relaunch», DE).

2.3 Consumidores
~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Consumidor
     - Uso (ruta:línea)
     - Clave y tamaño contabilizado
     - Veto ``canEvict``
   * - Texto (llama.rn o LiteRT)
     - ``activeModelService/index.ts:203`` (lock), 253 (``makeRoomFor``), 281 (``register``), 316 y 345 (descarga)
     - ``text``; ``estimateTextModelMemoryMB`` = (archivo + mmproj + caché KV según contexto y tipo de caché + *buffer* de cómputo) × 1,1 desde la cabecera GGUF (``memory.ts:47-86``); LiteRT con ``dirtyMemory`` (l. 244)
     - No: la expulsión **detiene** la generación (§7)
   * - Imagen (ONNX, Core ML, QNN)
     - ``index.ts:356``, 429-437; ``loaders.ts:392``
     - ``image``; ``dirtyMemory: true``; tamaño por ``estimateImageModelRam``
     - Sí: ``!onnxImageGeneratorService.isGenerating()`` (l. 435)
   * - Transcripción (Whisper o Qwen3-ASR)
     - ``stores/whisperStore.ts:187-199``
     - ``whisper``; Whisper = tamaño del catálogo; Qwen3-ASR = tamaño + 512 MB de caché y *buffers* (``whisperModels.ts:56-63``)
     - No: la expulsión **detiene** la transcripción (§11)
   * - Embeddings (RAG)
     - ``rag/embedding.ts:233-286``, 298, 378
     - ``embedding``; tamaño + 128 MB si el Usuario eligió el modelo; si no, constante ``EMBEDDING_RESIDENT_MB`` y **sin** ``makeRoomFor`` (l. 239)
     - Sí: ``!this.operationActive`` (l. 237)
   * - Prueba de *engine packs*
     - ``enginePacks/index.ts:80-81``
     - ``engine-pack-test`` (tipo ``text``)
     - —
   * - Medición de *backends* y de embeddings
     - ``fastestSettings.ts:114``; ``embedding.ts:298``
     - Solo el lock
     - —
   * - Precargador al arrancar
     - ``modelPreloader.ts:52``, 67
     - ``canLoadWithoutEviction``
     - —
   * - Sincronización de la política
     - ``loadPolicySync.ts:56``
     - ``setLoadPolicy``
     - —
   * - Pantalla de chat
     - ``useChatGenerationActions.ts:1267``, 1417
     - ``reclaimSttForGeneration`` antes de cada envío o regeneración
     - —
   * - Selector de modelos
     - ``components/models/useResidentRows.ts:61``
     - ``evictByKey``
     - —
   * - TTS (Kokoro y otros)
     - En el submódulo privado ``pro``
     - **RE**
     - Las pruebas lo suponen (``modelResidency.test.ts:961-985``)

**Qwen3-ASR no tiene registro propio (IN):** se carga dentro de ``whisperService`` (``qwenAsrEngine.ts:41-63``) y ocupa la ranura ``whisper``. No hay tipo de residente para traducción automática: OGAM traduce con el modelo de texto general (II).

2.4 Recuperación ante fallos
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Fallo
     - Tratamiento
     - Evidencia
   * - Descarga nativa rechazada durante una expulsión
     - El residente sigue contado y la carga entrante se rechaza: no se cuenta memoria «liberada» que no lo está
     - IN ``index.ts:362-380``; CP ``__tests__/integration/memory/failedUnloadOverCommits.redflow.test.ts``, ``sttReclaimFailedUnload.redflow.test.ts``
   * - El sistema mata la aplicación durante una carga copiada (Android)
     - Marca persistente antes del init nativo; si el arranque siguiente la encuentra, ese modelo se carga siempre mapeado («low-memory mode»)
     - IN ``lowMemoryLoads.ts:1-60``; ``llm.ts:276-278``; CP ``lowMemoryLoad.rendered.test.tsx``
   * - La memoria liberada tarda en volver
     - Tras ``context.release()`` se espera (máx. 2,5 s) a que la huella baje 200 MB antes de cargar otro modelo
     - IN ``memoryBudget.ts:165-190``, ``llm.ts:403-407``; DE (comentario: dispositivo del 2026-07-14); CP ``memoryBudget.test.ts:128-156``
   * - Init nativo colgado (embeddings)
     - Tiempo límite que libera el lock; el contexto huérfano se libera cuando llega
     - IN ``embedding.ts:228-262``
   * - Init nativo colgado (imagen SD)
     - Conserva el lock hasta que el init nativo termina; si después no puede descargarlo, lo registra como residente
     - IN ``loaders.ts:339-352``
   * - Init nativo lento (texto y LiteRT)
     - ``Promise.race`` con tiempo límite: al vencer, el error libera el lock **mientras el init nativo sigue** y ``onLoaded`` no registra el modelo
     - IN ``loaders.ts:120-137``, 208-229; consecuencia II (§2.5, RES-03)
   * - Archivo de Whisper inválido
     - Se valida antes del init porque ``initWithModelPath`` llama a ``abort()`` y mata el proceso
     - IN ``whisperService.ts:155-163``, 182-184

2.5 Defectos e inconsistencias encontrados
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Hallazgos de inspección; ninguno se reprodujo. Se registran porque muestran **qué responsabilidades exige** un gestor así, no para corregir OGAM.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Hallazgo
     - Evidencia
     - Nivel
   * - RES-01
     - El orden «LRU» es en la práctica el **orden de carga**: ``lastUsedAt`` solo se fija al registrar, porque ``markUsed`` solo se invoca desde ``ensureResident`` (``index.ts:404``), que no tiene llamadores en ``src`` (corregido por QA142-T-06; antes «``markUsed`` no tiene llamadores»)
     - ``index.ts:243-246``, 258, 415-419; búsqueda en ``src`` sin llamadores (``pro`` no verificable)
     - IN; consecuencia II
   * - RES-02
     - La descarga de Whisper pedida por el Usuario o al cambiar de modelo no borra la entrada ``whisper`` del mapa (no llama a ``release``): el presupuesto cuenta un residente que ya no está
     - ``whisperStore.ts:223-232``, 240, 267
     - IN; consecuencia II
   * - RES-03
     - Tras el tiempo límite de una carga de texto, un modelo puede quedar en memoria sin registrar mientras otra modalidad se admite contra un presupuesto que no lo cuenta (OGAM evita exactamente esto en la imagen SD)
     - ``loaders.ts:208-229`` frente a ``loaders.ts:339-352``
     - II
   * - RES-04
     - Core ML descarga su canalización ante un aviso de memoria por su cuenta; el evento ``LocalDreamError`` no se consume en ``src``, así que la entrada ``image`` sigue contada
     - ``ios/CoreMLDiffusionModule.swift:28-50``; búsqueda de ``LocalDreamError`` en ``src`` sin resultados
     - IN; consecuencia II
   * - RES-05
     - El respaldo de Qwen3-ASR a Whisper libera uno y carga otro **dentro del Native Lane pero fuera del lock de residencia**, sin actualizar el tamaño registrado de la ranura
     - ``whisperService.ts:713-731``
     - IN; consecuencia II
   * - RES-06
     - El modelo de embeddings predeterminado entra sin comprobar presupuesto
     - ``embedding.ts:239``
     - IN
   * - RES-07
     - Las descargas de Whisper nunca rechazan (``whisperStore.unloadModel`` y ``whisperService.unloadModel`` capturan el error), así que la protección ante una descarga rechazada (§2.4) no se activa para esa ranura
     - ``whisperStore.ts:223-232``; ``whisperService.ts:238-248``
     - IN; consecuencia II
   * - RES-08
     - El diseño dice «como máximo un modelo de generación residente» y el código y las pruebas mantienen texto e imagen a la vez en la política equilibrada
     - DE ``docs/design/MODEL_ROUTING.md``, §4 y §5.2; CP ``modelResidency.test.ts:51-61`` («no forced mutual exclusion»), ``residencyMatrix.modes.test.ts`` fila 1
     - CONFLICT interno de OGAM
   * - RES-09
     - La matriz de pruebas de memoria está parcialmente desactualizada: dice 28 pruebas (hoy hay 42 archivos en ``__tests__/integration/memory/``), que los embeddings no están cubiertos (``__tests__/integration/knowledge-base/embeddingSidecarResident.rendered.happy.test.tsx`` existe) y que el estimador de texto no expresa el contexto (``memory.ts:75-79`` lo usa)
     - DE ``docs/MEMORY_TEST_MATRIX.md`` (16 de agosto de 2026) frente a IN
     - IN
   * - RES-10
     - La cabecera de ``residencyMatrix.modes.test.ts`` declara TTS y embeddings «exentos, nunca expulsados», pero sus filas 6 y 7 y las pruebas unitarias los expulsan como *sidecars* pares
     - CP ``residencyMatrix.modes.test.ts`` (cabecera frente a filas 6 y 7); ``modelResidency.test.ts:146-163``
     - CP; contradicción en las propias pruebas

2.6 Pruebas de residencia y memoria (§56)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Ninguna se ejecutó. Todas sustituyen el sensor de memoria por un falso (``__tests__/harness/deviceMemory.ts``, ``nativeBoundary.ts``); demuestran la **contabilidad**, no el consumo real (``scripts/e2e/MODEL_RESIDENCY_JOURNEYS.md``: «The jest suite proves the accounting with faked RAM», DE).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Prueba
     - Entradas y precondiciones
     - Aserciones (resumen)
   * - ``__tests__/unit/services/modelResidency.test.ts`` (1200 líneas)
     - ``planEviction`` real de ``@offgrid/models``; gestor real con RAM y plataforma simuladas
     - Presupuesto = mín(fracción, RAM − reserva) (l. 27-33); orden de expulsión *sidecar* < imagen < texto (l. 123-144); un *sidecar* solo expulsa *sidecars* pares y nunca al LLM (l. 224-258); fijados nunca expulsados (l. 176-190); FIFO (l. 462-505); recuperación de STT serializada tras una carga en curso (l. 557-588); presión de memoria sucia (l. 611-658); doble cuenta de un residente recargado (l. 731-768); *override* (l. 771-958); veto ``canEvict`` (l. 961-1018); políticas (l. 1020-1190)
   * - ``__tests__/unit/services/memoryBudget.test.ts``
     - Funciones puras con plataforma explícita
     - Fracciones por tramo (l. 49-63), presupuestos (l. 66-81), umbral de aviso (l. 83-90), política agresiva (l. 92-126), espera de recuperación (l. 128-156), regla de ajuste de descargas (l. 158-171)
   * - ``__tests__/integration/memory/residencyMatrix.modes.test.ts``
     - Tabla de escenarios × tres políticas, 12 GB Android con 8 o 4 GB libres
     - Conjunto final de residentes y veredicto por fila; fila «oracle M6» esperada en rojo en la política agresiva (sobreasignación de un modelo sucio de 9 GB)
   * - ``memoryWarningEvictsSidecars``, ``sttReclaimedOnSend``, ``voiceNoteReclaimsStt``, ``whisperBlockedFreeRetry``, ``policyChangeEjectsResidents``, ``ejectAllUnloadsEveryType``, ``lowMemoryLoad`` y el resto de los 42 archivos de ``__tests__/integration/memory/``, más ``__tests__/integration/settings/loadParamsPerDevice.test.tsx``
     - Pantallas montadas sobre fronteras nativas falsas
     - Superficies visibles: tarjeta de rechazo, filas «In Memory», parámetros ``use_mmap`` y ``no_extra_bufts`` enviados a ``initLlama``
   * - ``__tests__/unit/services/whisperService.test.ts:675-750``
     - Contexto falso con trabajos diferidos
     - Native Lane: la liberación espera a la transcripción de archivo; una sesión nueva espera al pase de archivo de la anterior (§11)
   * - ``android/app/src/test/java/ai/offgridmobile/sync/MeshResidencyServiceTest.kt``
     - Robolectric sobre ``MeshResidencyService``
     - **No es residencia de modelos**: 11 pruebas sobre el servicio en primer plano ``connectedDevice`` que mantiene la Personal Mesh accesible en segundo plano (promoción, parada, tiempo límite, reinicio). La coincidencia de nombre no implica relación (§13)

**Huecos que OGAM declara (DE, ``MEMORY_TEST_MATRIX.md`` §3 y §4):** no hay prueba de que el modelo en generación nunca se expulse, de que TTS no se expulse durante la reproducción, de que el coste previsto coincida con la huella real tras cargar («needs a device») ni de que el *backend* cambie la estimación.

3. Políticas de residencia (§24)
--------------------------------

``LoadPolicy`` tiene tres valores: ``conservative``, ``balanced`` (predeterminado) y ``aggressive`` (``memoryBudget.ts:45-55``). La instrucción los llama Lean o Conservative, Balanced y Aggressive; el código usa ``conservative``. «Load Anyway» es un *override* separado que funciona en todas (l. 37-40).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - ``conservative``
     - ``balanced``
     - ``aggressive``
     - *Override* «Load Anyway»
   * - Activación
     - Ajuste del Usuario (``loadPolicySync.ts:56``)
     - Predeterminado (``index.ts:54``)
     - Ajuste del Usuario
     - Confirmación por carga; se recuerda por modelo hasta reiniciar (``index.ts:55-71``, 302-306)
   * - Presupuesto físico
     - El de ``balanced``
     - Fracción por tramo y reserva de 1500 MB (§4)
     - Fracción mayor y reserva de 800 MB (§4)
     - El de la política vigente, pero se expulsa todo lo expulsable
   * - Co-residencia
     - **Un modelo pesado a la vez**; los *sidecars* siguen co-residiendo y expulsan solo a sus pares (``index.ts:309-315``; CP ``residencyMatrix.modes.test.ts`` filas 1, 4, 6, 7)
     - Co-residen mientras quepan; si no, se expulsa por prioridad y orden (CP ``modelResidency.test.ts:51-61``, 123-163)
     - Como ``balanced`` con más presupuesto
     - Un modelo a la vez (``index.ts:315``; CP l. 1146-1163)
   * - Nueva solicitud que no cabe
     - Se rechaza sin expulsar nada (no deja el equipo vacío, ``index.ts:344-348``)
     - Igual
     - Igual
     - Se carga siempre; no hay suelo de supervivencia (``index.ts:381-392``; ``memoryBudget.ts:61-64``)
   * - Segunda barrera (modelo sucio)
     - Techo ``balanced`` para la memoria sucia que queda
     - Igual
     - **También** el techo ``balanced``: el presupuesto mayor solo vale para pesos limpios (``index.ts:327-342``)
     - No aplica
   * - Protección
     - Fijados (``pinned``) y veto ``canEvict``
     - Igual
     - Igual
     - Fijados
   * - Cambio de política con residentes cargados
     - Expulsa residentes (CP ``policyChangeEjectsResidents.rendered.redflow.test.tsx``)
     - —
     - —
     - —
   * - Errores
     - Rechazo ``OverridableMemoryError`` (texto) o tarjeta (imagen); bajo *override*, error no recuperable (``activeModelService/index.ts:255-266``; ``loaders.ts:403-409``)
     - Igual
     - Igual
     - —

**Escenarios por modalidad (§24).** Lo que OGAM muestra, sin presuponer que todas las combinaciones sean necesarias:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Modalidad
     - En OGAM
     - Comportamiento observado
   * - ASR
     - Ranura ``whisper`` (Whisper o Qwen3-ASR, nunca ambos: «the two never share memory», ``whisperService.ts:722``)
     - *Sidecar*: co-reside con un pesado si cabe; si no, se rechaza y el llamador libera el modelo de generación y reintenta (CP ``whisperBlockedFreeRetry``); se libera antes de generar en dispositivos ajustados (CP l. 507-555: 4 GB sí, 8 GB no; umbral exacto RE)
   * - LLM
     - Ranura ``text``
     - Pesado de máxima prioridad
   * - Traducción automática
     - Sin tipo propio
     - Usa el LLM (II); no hay evidencia de un modelo de traducción especializado residente
   * - TTS
     - Tipo ``tts`` (motor en ``pro``, RE)
     - *Sidecar*; el veto lo protege mientras reproduce (CP l. 961-985)
   * - Embeddings
     - Ranura ``embedding``
     - *Sidecar*; veto durante una operación
   * - VLM
     - El proyector ``mmproj`` se suma al tamaño del modelo de texto (``memory.ts:81``)
     - No es un residente aparte
   * - Auxiliares
     - Clasificador (tipo ``classifier``; fijado solo en el diseño y en pruebas: ningún ``pinned: true`` en ``src``), ``engine-pack-test``
     - El clasificador de herramientas usa la ranura ``text`` y desplaza al modelo de chat (DE ``MEMORY_TEST_MATRIX.md``, lista corta, punto 4)

**Evidencia declarada en dispositivo (DE, no reproducida):** en un iPhone, imagen Core ML de 3,6 GB, Kokoro de 0,3 GB y Whisper de 0,1 GB co-residen y el modelo de texto de 9B seleccionado «never becomes resident at any stage», con el mensaje «Not enough free memory to load this model» (``scripts/e2e/MODEL_RESIDENCY_JOURNEYS.md:55-70``); los artefactos ``.artifacts/e2e-flows/…`` que lo respaldarían no están versionados.

4. Memory Budget verificado (§25)
---------------------------------

4.1 Fórmula efectiva
~~~~~~~~~~~~~~~~~~~~

Inspeccionada en ``memoryBudget.ts:122-132`` y ``index.ts:174-191``:

- ``modelMemoryBudgetMB = max(0, min(totalMB × fracción(tramo, plataforma, política), totalMB − reserva(política)))``.
- ``getBudgetMB = round(max(MIN_BUDGET_MB, modelMemoryBudgetMB))`` con ``MIN_BUDGET_MB = 1024`` (``residents.ts:24``).
- **Unidades:** «MB» es ``bytes / 1024²`` (MiB) y «GB» es ``bytes / 1024³`` (GiB) (``index.ts:187``, ``hardware.ts:207``); la regla de ajuste de descargas usa en cambio ``sizeBytes / 1e9`` (GB decimales, ``memoryBudget.ts:161-163``). Dos unidades distintas en el mismo módulo (IN).
- **Memoria total:** ``DeviceInfo.getTotalMemory()`` (``hardware.ts:157-172``). Si la caché aún no está poblada, ``getTotalMemoryGB`` devuelve **4** (``hardware.ts:194-206``) y ``getAvailableMemoryGB`` devuelve 2 (l. 209-225). En Android, ``totalMem`` es «the total memory accessible by the kernel … not including below-kernel fixed allocations» (DF, ``ActivityManager.MemoryInfo``), por eso un teléfono de 12 GB informa 11 297 MB (CP ``memoryBudget.test.ts:22``).

4.2 Verificación de la hipótesis de la instrucción
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Valor de la hipótesis
     - Resultado
     - Evidencia
   * - Hasta 4 GB: 50 %
     - Corroborado para ``balanced`` en 4 GB y en 3 GB
     - DE ``memoryBudget.ts:13``, 110; CP ``memoryBudget.test.ts:50-53``, ``modelResidency.test.ts:32`` (3072 → 1536)
   * - Entre 6 y 8 GB: 60 %
     - Corroborado en 6 y 8 GB
     - DE ``memoryBudget.ts:15``; CP ``memoryBudget.test.ts:55-58``; ``modelResidency.test.ts:29`` (8192 → 4915)
   * - Categoría intermedia entre 4 y 6 GB, y entre 8 y 12 GB
     - **No verificada** para ``balanced`` (la función ``phoneLoaderShare`` es RE). En ``aggressive`` los operadores son ``≤ 4`` y ``≤ 8`` y el resto va al tramo alto (``memoryBudget.ts:106-108``)
     - RE; IN
   * - 12 GB o más en Android: 70 %
     - **Solo declarado**: 0,70 figura en comentarios (``memoryBudget.ts:16``, 109; ``memoryBudget.test.ts:26-27``); la prueba ``:24-31`` compara ``effectiveAvailableMB`` con ``modelMemoryBudgetMB`` y no aserta la fracción. Que el teléfono que informa 11 297 MB reciba el tramo alto es inferencia del comentario; el límite inferior del tramo es RE. *Antes (corregido por QA142-T-05):* «Corroborado, pero el tramo empieza por encima de 8 GB informados, no en 12: el teléfono “de 12 GB” informa ~11,03 GiB y recibe 0,70», con evidencia «CP ``memoryBudget.test.ts:21-31``; II sobre el límite exacto (RE)»; *fundamento:* la aserción ``expect(eff).toBe(modelMemoryBudgetMB(TOTAL_12GB, 'android'))`` compara la función con la política, no con 0,70 (prueba tautológica respecto de la fracción), igual que el caso de iOS de la fila siguiente; *impacto:* de la hipótesis 50/60/70 solo 50 % y 60 % quedan corroborados por aserciones exactas
     - DE ``memoryBudget.ts:16``; CP tautológica ``memoryBudget.test.ts:24-31``; RE
   * - 12 GB o más en iOS: 78 %
     - **Solo declarado**: las pruebas afirman «> 0,60» y «> Android», no 0,78
     - DE ``memoryBudget.ts:16``, 110; CP ``memoryBudget.test.ts:60-63``, 67-70 (un modelo de 7 GB cabe en 12 GB)
   * - Reserva de 1500 MB (equilibrada)
     - Corroborado como constante; también la usa ``conservative``
     - IN ``memoryBudget.ts:58``, 92-94; CP l. 77-80, 106-111
   * - Reserva de 800 MB (agresiva)
     - Corroborado como constante
     - IN ``memoryBudget.ts:60``; CP l. 106-111, 122-125
   * - Fracciones agresivas (no estaban en la hipótesis)
     - ≤ 4 GB: 0,60; ≤ 8 GB: 0,75; resto: 0,92 iOS y 0,88 Android
     - IN ``memoryBudget.ts:102-109``; CP l. 100-104, 113-120
   * - Umbral de aviso (no estaba en la hipótesis)
     - 0,40, 0,50 y 0,66 iOS o 0,60 Android, siempre ≤ presupuesto
     - IN ``memoryBudget.ts:116-139``; CP l. 83-90
   * - Regla de ajuste de descargas («Too big»), distinta del presupuesto
     - 62 % para modelos no mapeados y 70 % para un modelo de chat GGUF en iPhone
     - CP ``memoryBudget.test.ts:158-171``; ``lowMemoryLoad.rendered.test.tsx`` («past the shared fit rule's ceiling (62% of 7.3 GB)»); fórmula RE

**Cuándo manda la reserva (cálculo propio, II).** ``totalMB − reserva`` es menor que ``totalMB × f`` solo si ``totalMB × (1 − f) < reserva``. En ``balanced`` eso ocurre por debajo de unos 3000 MB (f = 0,50), es decir, solo en equipos con menos de 3 GB informados; en ``aggressive`` con f = 0,92, por debajo de 10 000 MB informados. En los tramos donde se aplican, la reserva casi nunca es el límite efectivo: el límite es la fracción.

4.3 Física, disponible y asignable
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Magnitud
     - Qué usa OGAM
     - Dónde
     - Nivel
   * - Física (techo)
     - Fracción de la RAM total; único límite para pesos limpios mapeados («a GGUF's loadability is bounded by physical RAM»)
     - ``index.ts:174-191``
     - IN; fundamento DE
   * - Disponible para el proceso (iOS)
     - ``os_proc_available_memory()``: «the current memory limit minus the memory footprint of your app … Memory limits can change during the app life cycle and don't necessarily correspond to the amount of physical memory» (DF); OGAM toma el **mínimo** con las páginas libres, inactivas y purgables del sistema (``host_statistics64``)
     - ``ios/DeviceMemoryModule.swift:58-95``; ``hardware.ts:104-120``
     - IN, DF
   * - Disponible (Android)
     - ``ActivityManager.MemoryInfo.availMem``, que es memoria del **sistema**: «This number should not be considered absolute: due to the nature of the kernel, a significant portion of this memory is actually in use» (DF); respaldo ``MemAvailable`` de ``/proc/meminfo``
     - ``DeviceMemoryModule.kt:24-38``; ``hardware.ts:79-90``, 146-156
     - IN, DF
   * - Disponible con crédito recuperable (Android, pesos limpios)
     - ``max(availMem, presupuesto físico)``, porque las aplicaciones en segundo plano pueden ser recuperadas; no se aplica a modelos sucios
     - ``memoryBudget.ts:68-89``; CP l. 21-46
     - IN
   * - Presupuesto de admisión bajo presión sucia
     - Si entra o ya hay un modelo sucio, **toda** carga respeta además la memoria libre real más lo que liberaría expulsar los propios residentes, menos un margen por política y plataforma
     - ``index.ts:199-224``; fórmula ``admissionBudgetMB`` y ``dirtyHeadroomMB`` RE; CP l. 611-729
     - IN parcial, RE
   * - Huella del proceso
     - iOS: ``phys_footprint`` de ``TASK_VM_INFO``. **Android: ``totalMem − availMem``**, que es memoria usada del sistema, no del proceso
     - ``DeviceMemoryModule.swift:66-78``; ``DeviceMemoryModule.kt:32``
     - IN
   * - Indicador de memoria baja (Android)
     - ``lowMemory`` se lee pero solo se registra en la sonda de arranque de desarrollo; no decide nada
     - ``DeviceMemoryModule.kt:33``; ``startupMemoryProbe.ts:54``
     - IN

**Desajuste semántico (IN, consecuencia II):** ``awaitMemoryReclaim`` espera a que la «huella del proceso» baje 200 MB (``memoryBudget.ts:174-190``). En iOS mide la huella propia; en Android mide la memoria usada de todo el sistema, que puede subir o bajar por otras aplicaciones. El nombre del campo es el mismo en las dos plataformas y su significado no.

4.4 Fundamento, limitaciones y disposición
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Fundamento declarado (DE):** casos de dispositivo citados en comentarios y documentos: un iPhone de 12 GB que rechazaba un modelo de 7 GB con una fracción plana del 60 % (``memoryBudget.ts:16-17``; ``memoryBudget.test.ts:1-5``); un modelo MoE de 21 GB en un teléfono de 24 GB (``memoryBudget.ts:31-32``; l. 113-120); un iPhone 12 de 4 GB «hard-capped ~2.2 GB» y terminado por jetsam con ~2200 MB residentes (``docs/STABILITY_FIX_PLAN.md:24``); un bucle de rechazo de LiteRT en Android de 12 GB corregido con el presupuesto físico (``docs/DEVICE_TEST_LOG.md:120``).
- **Limitaciones (II):** no hay en el repositorio una serie de mediciones que derive las fracciones; son valores ajustados caso a caso. El tamaño contabilizado es una estimación (archivo, caché KV y *buffers* × 1,1), no la huella medida; OGAM declara que esa comparación falta (``MEMORY_TEST_MATRIX.md`` §4). La política depende de ``com.apple.developer.kernel.increased-memory-limit`` y ``extended-virtual-addressing`` en iOS (``ios/OffgridMobile/OffgridMobile.entitlements:9-11``) y de ``android:largeHeap="true"`` (``AndroidManifest.xml:71``); otra aplicación sin esas condiciones no hereda las cifras.
- **Disposición:** las cifras son **NOT_APPLICABLE** como política de ehangor (instrucción, §25) y no se proponen. Es **EXTENDS_EXISTING** la estructura que revelan (diseño, §18.4; R-39): separar techo físico, memoria disponible y memoria asignable; distinguir pesos limpios mapeados de memoria sucia; volver a leer la memoria justo antes de decidir; medir después de liberar en lugar de predecir.

5. Clasificación de memoria (§26)
---------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Concepto
     - Definición (fuente)
     - Android
     - iOS
     - Comparabilidad
   * - Memoria física
     - RAM instalada; Android informa la accesible al núcleo (DF ``totalMem``) y desde la API 34 también la anunciada (DF ``advertisedMem``)
     - ``totalMem`` < RAM anunciada
     - Total del dispositivo; el límite del proceso es otro
     - Comparable solo como capacidad; nunca como presupuesto
   * - Memoria virtual
     - Espacio de direcciones; incluye archivos mapeados (II)
     - Grande con mmap
     - Ampliable con ``extended-virtual-addressing``
     - No comparable con la RAM: un modelo mapeado ocupa espacio virtual sin ocupar RAM
   * - RSS
     - «The number of shared and non-shared pages used by the app» (DF Android); «the amount of the mapping that is currently resident in RAM» (DF ``proc_pid_smaps``)
     - ``/proc/<pid>/smaps``
     - No es la métrica del límite
     - Comparable entre Linux y Android
   * - Peak RSS
     - Máximo de RSS durante la operación (II)
     - Muestreo
     - Muestreo de la huella
     - Depende del intervalo de muestreo
   * - PSS
     - «Non-shared pages … and an even distribution of the shared pages» (DF Android); «proportional share» (DF ``proc_pid_smaps``)
     - Métrica del sistema para sumar procesos (DF)
     - No disponible como tal (II)
     - Solo Linux y Android
   * - USS
     - «The number of non-shared pages used by the app» (DF Android)
     - Disponible
     - No disponible como tal (II)
     - Solo Linux y Android
   * - Limpia / sucia
     - «Clean pages contain an exact copy of a file … Clean pages can be deleted … dirty pages cannot» (DF Android)
     - Limpias: descartables por ``kswapd``; sucias: comprimibles en zRAM (DF)
     - La huella es lo que «must stay in RAM» (DF ``os_proc_available_memory``); OGAM declara que los pesos mapeados no cuentan para jetsam (DE ``index.ts:178-185``)
     - El concepto es común; la penalización no: en Android lo sucio va a zRAM, en iOS cuenta contra el límite del proceso
   * - Respaldada por archivo / anónima
     - «Anonymous … memory that does not belong to any file» (DF ``proc_pid_smaps``); «Cached: memory backed by a file on storage (for example, code or memory-mapped files)» (DF Android)
     - Pesos mapeados = archivo; caché KV y *buffers* = anónima (II)
     - Igual en concepto (II)
     - Comparable en concepto; el contador difiere
   * - Compartida
     - Páginas usadas por varios procesos o con la GPU (II)
     - ``Shared_Clean``/``Shared_Dirty``
     - Memoria unificada CPU/GPU (II)
     - Requiere interpretación por plataforma
   * - GPU
     - Memoria del acelerador; ``ggml_backend_dev_memory`` informa libre y total por dispositivo (inferencia local, §12.1)
     - OpenCL, Vulkan o QNN; en la memoria del sistema (II)
     - Metal sobre memoria unificada; OGAM limita las capas a lo que cabe (``llm.ts:294-300``)
     - No comparable con VRAM dedicada de escritorio
   * - Memoria unificada
     - CPU y GPU comparten la RAM (II)
     - SoC móviles en general (II)
     - Apple
     - Un modelo «en GPU» sigue ocupando la RAM del sistema
   * - Caché KV
     - Proporcional a capas × contexto × cabezas KV × dimensión × bytes por elemento (``memory.ts:79``; cálculo de inferencia local, §12.2)
     - Anónima; Q8_0 o F16 según *backend* (``llmHelpers.ts:119-127``)
     - Igual
     - Comparable como fórmula; el tipo de caché depende del *backend*
   * - Activaciones y *buffers* del runtime
     - Memoria de cómputo; OGAM la estima como (vocabulario + embedding) × lote × 4 bytes (``memory.ts:80``)
     - Anónima
     - Anónima
     - Estimación propia de OGAM, no medida
   * - Memoria de la aplicación
     - Interfaz, motor de JavaScript, bibliotecas (II)
     - Incluida en la reserva de OGAM
     - Incluida
     - La reserva no la mide: la supone
   * - Memoria del procesamiento multimedia
     - Decodificación, remuestreo y *buffers* de audio (II)
     - Grabación y lectura de PCM en OGAM
     - Ídem
     - No contabilizada por OGAM en la residencia (II); en ehangor la producen ffmpeg y yt-dlp (R-02)

**Tamaño de archivo frente a memoria residente.** OGAM no los equipara en el presupuesto de texto (añade caché y cómputo) pero sí para Whisper (tamaño del catálogo, ``whisperModels.ts:63``). Un archivo mapeado puede ocupar menos RAM que su tamaño (páginas no tocadas) o más una vez sumadas caché y activaciones (II).

**Lo que es comparable entre plataformas (II, a partir de DF):** la estructura de la fórmula (pesos + caché + activaciones + runtime + aplicación) y la distinción limpia/sucia. **No** son comparables: el contador que vigila el sistema (PSS y presión de ``lmkd`` en Android; huella y límite por proceso en iOS), el destino de la memoria sucia (zRAM frente a ninguno) ni el significado de «disponible». En escritorio (Windows, la primera plataforma de ehangor) no se consultaron fuentes en esta investigación: sus contadores quedan **no verificados**.

6. Memory mapping, mlock y presión: OGAM frente a SmolChat (§27, §72)
---------------------------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - OGAM
     - SmolChat-Android
   * - Decisión de ``mmap``
     - Calculada: ``use_mmap = lowMemory || mobileUseMmap(plataforma, tipo de cuantización, RAM)`` (``llmHelpers.ts:128``); en Android se **desactiva** para cuantizaciones que llama.cpp reempaqueta para ARM (Q4_0, Q4_K_M, Q8_0) porque los pesos se copian igualmente; se mantiene en 4 GB, en F16 y en iOS (CP ``llmHelpers.branches.test.ts:72-93``; ``loadParamsPerDevice.test.tsx:66-120``)
     - Ajuste por chat ``useMmap`` (predeterminado ``true``) y ``useMlock`` (``false``) (``ChatsDB.kt:81-82``; ``SharedPrefStore.kt:26-27``); el servidor fija ``true`` y ``false`` (``OpenAIServerManager.kt:607-608``)
   * - Paso a llama.cpp
     - Parámetros de ``initLlama`` de ``@ogai/llama.rn`` (*fork*, no inspeccionado, RE): ``use_mmap``, ``use_mlock: false``, ``no_extra_bufts``
     - JNI ``smollm.cpp:7-15`` → ``LLMInference::loadModel`` → ``load_mode`` ``LLAMA_LOAD_MODE_MMAP``, ``MLOCK``, ``MMAP_MLOCK`` o ``NONE`` (``LLMInference.cpp:31-38``)
   * - API de llama.cpp
     - ``use_extra_bufts`` «used for weight repacking» (``include/llama.h:364`` en ``918fe46``)
     - ``llama_load_mode`` (``include/llama.h:208-215`` en ``918fe46``); la revisión fijada ``0ec4027a`` no está disponible (RE)
   * - Modo de memoria baja
     - Si una copia no cabe en la memoria libre, carga mapeado y sin reempaquetar (``no_extra_bufts``), más lento, y lo dice al Usuario (CP ``lowMemoryLoad.rendered.test.tsx``: 7 GB Android con 1,9 GB libres)
     - No existe
   * - ``mlock``
     - Siempre ``false`` (``llmHelpers.ts:131``, ``qwenAsrEngine.ts:49``, ``embedding.ts:254``, ``enginePacks/index.ts:85``)
     - Opcional por chat
   * - Presupuesto y presión
     - §4 y §10
     - Ninguno: dos instancias ``SmolLM`` (chat, ``SmolLMManager.kt:44``; servidor, ``OpenAIServerManager.kt:98``) sin coordinación de memoria (II); ``getCurrentMemoryUsage`` presenta ``availMem`` como memoria «consumida» (``ChatScreenViewModel.kt:843-853``)
   * - Liberación
     - Detener, esperar el trabajo nativo, liberar y esperar la recuperación (``llm.ts:389-414``)
     - Destructor ``~LLMInference`` libera contexto y modelo (``LLMInference.cpp:277-288``) desde ``close()`` (§11.3)

**Modelo respaldado por archivo frente a memoria privada (§27).** Con mmap y sin reempaquetado, los pesos son páginas limpias de archivo: el núcleo las descarta y las vuelve a leer bajo demanda («demand paging», DF Android), y en iOS OGAM declara que no cuentan para jetsam (DE). Con copia (sin mmap, o con reempaquetado), los pesos son memoria anónima sucia: en Android pueden ir a zRAM comprimidos (DF) y en iOS cuentan para el límite del proceso (II a partir de DF). Por eso el mismo archivo GGUF puede caber en un dispositivo como mapeado y no como copia (CP ``lowMemoryLoad``), con un coste de velocidad declarado por OGAM. La penalización de los fallos de página sobre un modelo mapeado bajo presión (relectura del almacenamiento en cada generación) no se midió (II).

**``mlock`` (DF, man7 ``mlock(2)``):** bloquea páginas en RAM «preventing that memory from being paged to the swap area», y para un proceso sin privilegios el límite es ``RLIMIT_MEMLOCK``. Que una aplicación Android tenga un ``RLIMIT_MEMLOCK`` suficiente para bloquear un modelo no se verificó (II). Ninguna de las dos aplicaciones lo usa por omisión.

**No se generaliza entre sistemas (instrucción, §27):** zRAM y ``kswapd`` son de Android; jetsam y el límite por proceso son de iOS; Windows no se investigó.

7. Model Pinning y Model Eviction (§28)
---------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Condición
     - Comportamiento efectivo en OGAM
     - Evidencia
   * - Modelo fijado
     - Campo ``pinned``; nunca expulsado, ni en ``conservative`` ni bajo *override*. **Ningún residente se fija en producción**
     - CP ``modelResidency.test.ts:95-108``, 176-190, 1077-1099; IN búsqueda de ``pinned: true`` sin resultados en ``src``
   * - Protegido temporalmente / en uso
     - Veto del propietario ``canEvict``: se trata como fijado al planificar (``index.ts:86-93``); lo usan imagen y embeddings
     - IN; CP l. 961-1018
   * - En uso sin veto
     - Texto y transcripción: la expulsión **detiene** la operación y libera (``llm.ts:394-402``; ``whisperService.ts:219-251``)
     - IN; sin prueba (DE ``MEMORY_TEST_MATRIX.md`` §3)
   * - Inactivos y prioridad
     - Primero los no-*sidecar* no fijados, luego por tipo (*sidecar* < imagen < texto) y por ``lastUsedAt``; un *sidecar* entrante solo expulsa *sidecars* pares
     - CP l. 123-163, 207-258; regla RE; ``lastUsedAt`` efectivo = orden de carga (RES-01)
   * - Liberación voluntaria
     - Expulsión de un residente o de todos desde el selector
     - IN ``index.ts:431-446``, ``activeModelService/index.ts:541``; CP ``modelSelectorEjectResident``, ``ejectAllUnloadsEveryType``
   * - Por presión de memoria
     - Solo *sidecars* inactivos; los modelos de generación se conservan
     - IN ``index.ts:102-126``; CP l. 964-998, ``memoryWarningEvictsSidecars``
   * - Por cambio de actividad
     - Antes de cada envío se libera Whisper en dispositivos ajustados; al pasar a voz sin sitio, el llamador libera el modelo de generación y reintenta
     - IN ``index.ts:456-486``; CP l. 507-588; ``RESIDENCY_TEST_MISMATCHES.md`` T119
   * - Al terminar
     - Nada persiste; tras reiniciar no hay residentes
     - DE ``MEMORY_TEST_MATRIX.md`` §7
   * - Ante fallos
     - Descarga rechazada: se conserva (§2.4)
     - IN; CP
   * - Auxiliares
     - Embeddings y prueba de *engine packs* como *sidecars* o ranura de texto
     - IN
   * - Excepciones aprobadas en la sesión
     - «Load Anyway» recordado por modelo y en memoria
     - IN ``index.ts:55-71``; CP l. 899-958

**Desperdicio por carga y descarga repetidas (II salvo indicación).** OGAM lo reconoce como riesgo: «Memory thrash if the user alternates text/image every turn» (DE ``MODEL_ROUTING.md`` §8) y confía en que la caché de archivos del sistema acelere la segunda carga (DE §4, no medido). Fuentes de recarga observadas en el código: ``conservative`` expulsa a cada cambio de modelo pesado; en dispositivos ajustados Whisper se libera en **cada** envío y se recarga en la siguiente grabación (``index.ts:449-455``); el respaldo de Qwen3-ASR libera ASR y «the next turn loads it again» (``whisperService.ts:722``); cada descarga de texto espera hasta 2,5 s a la recuperación (``memoryBudget.ts:178``); el clasificador de herramientas desplaza y repone el modelo de chat (DE). Ningún coste está medido en el repositorio.

8. Co-residencia en escenarios de ehangor (§29)
-----------------------------------------------

Análisis propio a partir de la evidencia anterior (II y PR). No se fija una estrategia universal: cada fila depende del dispositivo, del runtime y de la cualificación (SUP-P10, :ref:`análisis de cualificación <knowledge-base-research-inference-qualification-analysis>`).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Escenario
     - Qué necesita coexistir
     - Qué puede ser secuencial
     - Qué compite
     - Qué se conserva
     - Qué es incompatible
     - Qué depende del dispositivo
   * - A. Transcribir una conferencia completa y después traducirla
     - Nada: ASR y traducción no se solapan
     - ASR completo, liberar, traducción
     - Decodificación multimedia (ffmpeg) con ASR; almacenamiento de segmentos
     - Transcripción y evidencia por segmento (diseño, §18.3); el modelo ASR no necesita conservarse
     - Liberar el contexto ASR mientras su codificador procesa un segmento (§11)
     - Si conviene mantener ASR caliente para otra conferencia
   * - B. Transcribir y traducir de forma incremental por segmentos
     - ASR y traducción si se alternan segmento a segmento
     - Por lotes de segmentos (ASR de N, después traducción de N), que reduce las recargas
     - Ambos modelos por la RAM y por el acelerador
     - Segmentos transcritos y traducidos con identidad (BR-55)
     - Expulsar un modelo en plena operación
     - Si caben ambos; si no, el tamaño del lote equilibra latencia y recargas (desperdicio de §7)
   * - C. Generar audio traducido mientras se consultan resultados anteriores
     - Solo TTS; la consulta textual no necesita modelo (inferencia local, §2.2); la semántica añadiría embeddings
     - Embeddings solo si se pide búsqueda semántica
     - TTS con la interfaz y la reproducción
     - Segmentos de audio generados
     - Ninguna inherente
     - Si los embeddings caben junto a TTS
   * - D. Reproducir contenido mientras un trabajo de inferencia está activo
     - Ningún modelo adicional: compiten reproductor e inferencia
     - —
     - CPU, GPU, ancho de banda de memoria, decodificador por hardware, temperatura y batería (R-43, R-44)
     - Posición de reproducción y progreso del trabajo
     - Ninguna inherente; el trabajo no debe degradar la reproducción (PR: prioridad de la experiencia interactiva)
     - Margen térmico y de memoria
   * - E. Mantener disponibles un modelo de embeddings y uno de traducción
     - Ambos, si el Usuario alterna búsqueda y traducción
     - Carga bajo demanda del pequeño (embeddings)
     - RAM
     - El índice y la identidad del codificador (R-42)
     - Mezclar vectores de modelos distintos
     - Si el modelo de traducción deja sitio para el de embeddings

**Observación (II):** en A, C y D no hace falta co-residencia de modelos; la necesidad real de B y E depende de la frecuencia de alternancia, y la responsabilidad que surge no es «mantener todo cargado» sino **decidir cuándo liberar sin perder el trabajo hecho** y **no liberar lo que una operación usa**.

9. Concurrencia y global FIFO lock (§30)
----------------------------------------

9.1 Cadena real de llamadas
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Cadena de una carga de modelo de texto, la más completa (IN). Los números siguen los ocho pasos de la instrucción.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Paso
     - Llamada
     - Ruta:línea
   * - 1. Solicitud de carga
     - ``activeModelService.loadTextModel``; ruta rápida **sin lock** si el modelo ya está cargado y responde
     - ``activeModelService/index.ts:188-200``
   * - 2. Adquisición de la exclusión
     - ``modelResidencyManager.runExclusive('load:text:<id>', …)``; dentro, se vuelve a comprobar
     - ``activeModelService/index.ts:203``, 213-219; ``modelResidency/index.ts:141-153``
   * - 3. Comprobación de presupuesto
     - ``estimateTextModelMemoryMB``; ``makeRoomFor`` → ``refreshMemoryInfo``, ``budgetForSpec``
     - ``activeModelService/index.ts:241``, 253; ``modelResidency/index.ts:301``, 307, 199-224
   * - 4. Selección de liberables
     - ``planFor`` → ``planEviction`` (RE); segunda barrera ``exceedsDirtyCeiling``; si no cabe, se rechaza sin expulsar
     - ``modelResidency/index.ts:285-293``, 316, 336-348
   * - 5. Liberación efectiva
     - ``await reg.unload()`` por víctima; las descargas registradas son las variantes que **no** toman el lock
     - ``modelResidency/index.ts:360-380``; p. ej. ``activeModelService/index.ts:284``, 327-350
   * - 6. Carga
     - ``doLoadTextModel`` → ``llmService.loadModel`` con tiempo límite; dentro, el ``contextMutex`` del servicio
     - ``activeModelService/index.ts:270``; ``loaders.ts:189-229``; ``llm.ts:92-96``, 252-292
   * - 7. Registro de residencia
     - ``register`` en ``onLoaded``, todavía dentro del lock
     - ``activeModelService/index.ts:278-286``
   * - 8. Liberación de la exclusión
     - ``release()`` en ``finally``
     - ``modelResidency/index.ts:150-152``

.. figure:: diagrams/model-residency-fifo-chain.svg
   :alt: Secuencia de una carga de modelo de texto en OGAM a través del lock FIFO global

   Cadena de carga de texto en OGAM ``25ed01f`` (fuente: ``diagrams/model-residency-fifo-chain.puml``).

Las cargas de transcripción (``whisperStore.ts:187-199``), embeddings (``embedding.ts:233-286``) y *engine packs* (``enginePacks/index.ts:80-81``) siguen la misma forma: ``runExclusive`` → ``makeRoomFor`` → carga → ``register`` dentro del lock.

9.2 Análisis
~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Hallazgo
     - Nivel
   * - Condiciones de carrera
     - ``register``, ``release``, ``unregister`` y ``markUsed`` son síncronas y se pueden llamar fuera del lock; la descarga de Whisper por el Usuario (RES-02), la descarga nativa de Core ML (RES-04) y el respaldo de ASR (RES-05) cambian la memoria fuera del lock. JavaScript es de un hilo: no hay carrera de datos sobre el mapa, pero sí **divergencia entre el mapa y la memoria real**
     - IN; II
   * - *Double admission*
     - Evitada cuando el llamador mantiene el lock desde ``makeRoomFor`` hasta ``register`` (el comentario de ``embedding.ts:275-280`` describe el defecto anterior: registrar después del lock dejaba una ventana de sobreasignación). Ventanas restantes: carga de texto o LiteRT que vence su tiempo límite (RES-03) y contexto huérfano de embeddings
     - IN; II
   * - Liberación durante inferencia
     - Imagen y embeddings: veto. Texto: ``stopCompletion`` y espera de todo trabajo nativo registrado (``nativeWork``) antes de ``release`` (``llm.ts:100-106``, 394-402). Transcripción: detener y entrar en el Native Lane (§11). TTS: RE
     - IN
   * - Inversión de bloqueos
     - En los caminos leídos el orden es siempre lock de residencia → ``contextMutex`` de ``llm.ts`` o → Native Lane de Whisper; no se encontró el orden inverso. La regla de no reentrar está escrita (``index.ts:134-137``) pero no se impone: una descarga registrada que llamara a un método público con lock bloquearía para siempre
     - IN; II limitada a los caminos leídos
   * - Bloqueos prolongados
     - ``runExclusive`` no tiene tiempo límite. Un init nativo colgado retiene el lock salvo donde hay ``Promise.race`` o ``withTimeout``; la imagen SD lo retiene a propósito; ``awaitMemoryReclaim`` añade hasta 2,5 s por descarga dentro del lock
     - IN
   * - Cancelación
     - Una operación encolada en ``opChain`` no se puede retirar: se ejecuta aunque ya no haga falta y se protege volviendo a comprobar el estado (``activeModelService/index.ts:213-219``; ``index.ts:471-473``). No hay cancelación de una carga nativa en curso
     - IN
   * - Excepciones
     - El lock se libera en ``finally`` y el error de la operación anterior no contamina la siguiente
     - IN; CP l. 484-496
   * - Liberación incompleta
     - Descarga rechazada → se conserva contada (§2.4); excepto Whisper, cuyas descargas no rechazan (RES-07)
     - IN; CP
   * - Propietarios
     - Cada residente aporta su función de descarga; ``unregister`` exige el símbolo de registro, de modo que un propietario antiguo no borra a su reemplazo; ``release(key)`` no lo exige
     - IN ``index.ts:252-267``, 424-426; CP l. 359-370
   * - Orden FIFO efectivo
     - Orden de **invocación** de ``runExclusive`` (asignación síncrona de ``opChain``); no hay prioridades ni reordenación
     - IN; CP l. 462-482
   * - Pruebas
     - Tres pruebas del lock y una de serialización de la recuperación de STT; ninguna de carga real concurrente entre modalidades
     - CP l. 462-505, 557-588

10. Memory Pressure en Android e iOS (§31)
------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Etapa
     - iOS
     - Android
   * - Detección
     - ``os_proc_available_memory`` y páginas libres del sistema (mínimo de ambas); huella ``phys_footprint`` (``DeviceMemoryModule.swift:58-95``; ``hardware.ts:104-120``)
     - ``availMem`` del sistema; ``lowMemory`` leído y no usado; respaldo ``MemAvailable`` (``DeviceMemoryModule.kt:24-38``; ``hardware.ts:146-156``)
   * - Notificación del sistema
     - Evento ``memoryWarning`` de ``AppState`` de React Native (``index.ts:77-83``); además ``CoreMLDiffusionModule`` observa ``didReceiveMemoryWarningNotification`` por su cuenta (``CoreMLDiffusionModule.swift:28-37``)
     - Ningún ``onTrimMemory`` ni ``ComponentCallbacks2`` en el código propio (búsqueda en ``android``, ``src`` y ``native``). Que ``AppState`` emita ``memoryWarning`` en Android depende de React Native, que no se inspeccionó (sin ``node_modules``): **UNVERIFIED**
   * - Decisión
     - ``memoryWarningVictims`` (RE): según las pruebas, *sidecars* inactivos sin veto; nunca modelos de generación (CP l. 964-998)
     - Igual, si llega el evento
   * - Actuación
     - Descarga bajo el lock y borrado del mapa (``index.ts:102-126``); Core ML descarga fuera del gestor (RES-04)
     - Igual
   * - Cambios durante una ejecución
     - Se vuelve a leer la memoria en cada ``makeRoomFor`` (``index.ts:299-301``), no durante una operación ya admitida
     - Igual
   * - Terminación del proceso
     - Jetsam no se intercepta; la sonda de arranque solo registra (``startupMemoryProbe.ts``, desarrollo)
     - Marca de carga copiada y modo de memoria baja al siguiente arranque (``lowMemoryLoads.ts``)
   * - Cambios de estado de la aplicación
     - La residencia no reacciona al paso a segundo plano (búsqueda de ``AppState`` ``change`` en el gestor sin resultados)
     - Igual; ``MeshResidencyService`` mantiene viva la Personal Mesh, no los modelos

**Contexto de plataforma (DF, Android «Memory allocation among processes»):** cuando ``kswapd`` no libera bastante, «the system uses onTrimMemory() to notify an app that memory is running low … If this is not sufficient, the kernel starts killing processes … It uses the low-memory killer (LMK)», que mata primero las aplicaciones en segundo plano. La señal nativa de Android que OGAM no usa existe; la de iOS sí llega por React Native.

**Disposición:** detección, notificación, decisión y actuación son cuatro responsabilidades distintas (instrucción, §31); en OGAM la decisión está centralizada (``index.ts:73-76``: «Residency owns the memory-pressure response») y la detección es asimétrica entre plataformas. Para ehangor: **EXTENDS_EXISTING** del diseño, §18.4 («Recurso ocupado: aplazar o elegir una alternativa»; «Fallo efectivo: se clasifica y se recupera»), que no menciona señales de presión del sistema (§12).

11. Native Lane y seguridad de contextos (§41, §73)
---------------------------------------------------

11.1 Mecanismo
~~~~~~~~~~~~~~

``WhisperService.nativeLane`` es una cadena de promesas propia del servicio (``whisperService.ts:63-70``, 110-118), distinta del lock global: ``enterNativeLane()`` espera a todos los trabajos anteriores y devuelve ``leave``.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Operación
     - ¿En el lane?
     - Ruta:línea
   * - Liberación del contexto (Whisper y Qwen3-ASR)
     - Sí; antes detiene la transcripción activa y espera ``transcriptionFullyStopped``
     - ``whisperService.ts:219-251``
   * - Sesión en tiempo real con su pase final de archivo
     - Sí, **desde el inicio hasta que el pase de archivo termina**
     - ``whisperService.ts:332-341``, 377-388, 444-446
   * - Transcripción de archivo
     - Sí
     - ``whisperService.ts:577-582``, 585-619
   * - Sesión de Qwen3-ASR (grabar y transcribir)
     - La transcripción sí; la grabación no usa el contexto
     - ``whisperService.ts:670-687``
   * - Carga del modelo
     - **No**; la serializa el lock de residencia cuando viene de ``whisperStore``
     - ``whisperService.ts:165-197``; ``whisperStore.ts:187``
   * - Transcripción remota
     - No (no toca el contexto nativo)
     - ``whisperService.ts:559-576``

11.2 Antecedentes de fallos nativos
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Solo están en el comentario del código (DE ``whisperService.ts:63-69``); no hay registro en ``docs/``:

- iOS: un trabajo de archivo que terminaba limpiaba el trabajo que leía el *callback* de audio en vivo, con ``SIGSEGV`` en ``AudioInputCallback`` (transcripción de archivo concurrente con captura).
- Android: una liberación liberaba los pesos que un codificador en curso seguía leyendo, con ``SIGSEGV`` en ``wsp_ggml_vec_dot_f16`` (liberar el contexto con el codificador activo).
- Causa declarada: «whisper.rn's own guards check a flag and then act, so overlapping jobs reached the native side together» (comprobar y actuar no es atómico).

Otros fallos de ciclo de vida que OGAM trata: ``abort()`` nativo ante un archivo inválido (§2.4); ``SIGSEGV`` de OpenCL con caché KV cuantizada en Adreno (DE ``docs/GPU-ACCELERATION-INVESTIGATION.md:31-34``); fallos nativos de LiteRT (DE ``docs/STABILITY_FIX_PLAN.md:49``, 93).

**Pruebas (CP, ``whisperService.test.ts:675-750``):** «releases the context only after a running file transcription has finished» (el orden de eventos es transcrito → liberado) y «starts the next live session only after the previous one has finished its file pass». No hay prueba del caso iOS de captura con archivo simultáneo ni del respaldo de ASR.

11.3 ¿Basta con serializar carga y liberación?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

No, según la propia evidencia de OGAM (IN, II):

- Los dos fallos históricos ocurrieron entre **operaciones de uso** (transcripción, captura) y liberación, o entre dos usos; el lock global de residencia (carga y liberación) no los cubría, y OGAM añadió el Native Lane para serializar **todos** los trabajos nativos de un contexto.
- En el texto, OGAM registra cada llamada nativa (``trackNativeWork``) y la liberación espera a todas (``llm.ts:100-106``, 397-399); la parada se reenvía si llega mientras arranca la generación (``llm.ts:108-129``).
- Lo que hay que proteger es el **contexto nativo** frente a cualquier operación incompatible (uso concurrente, uso tras liberar, liberación durante uso), no solo su carga.

**Contraste con SmolChat (IN, II; la investigación de su ciclo de vida corresponde a otro responsable):** ``SmolLMManager.unload()`` cancela las corrutinas de generación y de carga con ``cancel()`` (sin esperar a que terminen) y llama a ``close()`` de forma síncrona bajo ``stateLock`` (``SmolLMManager.kt:129-145``); ``close()`` destruye el contexto nativo (``SmolLM.kt:323-327``; ``LLMInference.cpp:277-288``). Si un ``completionLoop`` nativo está en curso en otro hilo, cancelar la corrutina no lo interrumpe; la carrera entre generación y liberación es posible por inspección (II, no reproducida).

**Diferencia con la exclusión de una cola de trabajos (instrucción, §41).** La cola de ehangor decide qué job entra en qué worker y lo cancela de forma cooperativa o terminando el árbol de procesos (§12). El Native Lane decide qué operación toca un **contexto** dentro de un mismo proceso. Son niveles distintos: dos jobs en workers distintos no comparten contexto; dos operaciones en el mismo proceso (una transcripción y una liberación por presión) sí. Terminar un proceso libera su memoria sin problemas de ciclo de vida (II); dentro de un proceso que no se termina —el caso de una biblioteca integrada en una aplicación móvil, donde ADR-0034 «no se impone»— la cancelación del job no demuestra la seguridad del contexto nativo.

12. Responsabilidades del §23 frente a ehangor
----------------------------------------------

12.1 Evidencia contractual de ehangor
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Mecanismo de ehangor
     - Contrato observado
     - Ruta:línea
   * - Envío de jobs
     - Un job pendiente por worker libre, en orden de identificador
     - ``ehangor/job_queue/run_queue.py:245-260``; ``ehangor/job_storage/sqlite_job_store.py:128-134``
   * - Concurrencia
     - ``worker_count`` procesos persistentes, reciclados tras ``max_jobs_per_worker`` jobs
     - ``ehangor/workers/process_worker_pool.py:68-115``, 312-327
   * - Cancelación
     - ``PENDING`` → ``CANCELLED``; ``RUNNING`` → ``CANCELLATION_REQUESTED``, petición cooperativa al worker y, si no confirma en el plazo, terminación del árbol de procesos
     - ``ehangor/job_queue/run_queue.py:161-192``, 220-243; ``ehangor/workers/job_cancellation.py:1-49``; ``process_worker_pool.py:147-159``, 274-285
   * - Recuperación
     - Jobs interrumpidos vuelven a ser recuperables
     - ``ehangor/job_queue/recover_interrupted_jobs.py``
   * - Propiedad de recursos
     - ``owner_token`` para reclamaciones de nombres y carpetas de parciales
     - ``ehangor/jobs/job.py:129-142``
   * - Disponibilidad de recursos
     - «workers, espacio, red» en BR-46; recursos diferenciados, tipos de evidencia y pasos de la cancelación de inferencia en el diseño
     - :ref:`BR-46 <requirements-business-rules>`; :ref:`diseño, §18.4 <architecture-03-target-architecture-and-evolution>`

**Hecho de diseño relevante (IN, consecuencia II):** los workers de ehangor son procesos **persistentes** que ejecutan varios jobs seguidos. Si una operación de inferencia se ejecutara dentro de un worker y su runtime conservara el modelo cargado, ese modelo quedaría residente entre jobs sin que la cola lo sepa, y con ``worker_count > 1`` podría haber una copia por worker. El diseño, §18.4, ya lo deja abierto («No se impone un modelo por worker ni un único runtime compartido», hipótesis por medir); la cola, en cambio, no tiene ningún estado sobre modelos cargados ni sobre memoria.

12.2 Responsabilidades y disposición propuesta
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Denominaciones de la instrucción, no componentes (§23). La cobertura usa las categorías del §98; la disposición es **propuesta** (PR) para la autoridad de cobertura.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Responsabilidad
     - OGAM / SmolChat
     - Contrato existente en ehangor
     - Cobertura
     - Disposición propuesta
   * - Model Management
     - Catálogo y descargas (fuera de este documento); SmolChat: registro en base de datos
     - UC-39; diseño, §18.6
     - Parcialmente cubierta (especificada, sin implementar)
     - ALREADY_COVERED en orientación (sin cambio)
   * - Model Selection
     - Selección del Usuario y enrutamiento texto/imagen
     - UC-39 A6; inferencia local, §12.4
     - Parcialmente cubierta
     - EXTENDS_EXISTING (sin cambio)
   * - Model Qualification
     - No hay: OGAM prueba *backends* (``fastestSettings.ts``) pero no cualifica por actividad
     - SUP-P10; análisis de cualificación
     - Requiere ampliación conceptual (en curso en otra autoridad)
     - EXTENDS_EXISTING (sin cambio)
   * - Model Loading
     - Parámetros del runtime (mmap, copia, *backend*, contexto) y modo de memoria baja
     - Diseño, §18.5 (modelo y runtime)
     - No aplicable como regla del producto: es configuración del runtime
     - NOT_APPLICABLE para el producto; conocimiento para la cualificación
   * - Model Residency
     - Mapa de residentes, políticas y co-residencia (§2, §3); SmolChat: una instancia por función, sin gestión
     - Ninguno: la cola no sabe qué modelos están cargados; el diseño, §18.4, lo deja como hipótesis («reutilización de runtimes»)
     - **No cubierta** (la cola controla trabajos, no memoria residente)
     - **Requiere ampliación conceptual**: contrato diferenciado de la cola, no necesariamente un componente (§99)
   * - Model Eviction
     - Prioridad, veto, presión, fallos de descarga (§7)
     - Diseño, §18.4: «Un recurso no se declara liberado mientras la operación lo usa»; inferencia local, §12.3: «Liberar recursos» ante «modelos residentes no usados»
     - Parcialmente cubierta (enunciado, sin contrato)
     - EXTENDS_EXISTING
   * - Memory Budget
     - Techo físico, disponible, asignable, limpio frente a sucio (§4)
     - Diseño, §18.4: RAM, VRAM y memoria unificada como recursos; «presupuesto explícito del runtime»; R-39
     - Parcialmente cubierta
     - EXTENDS_EXISTING (estructura); NOT_APPLICABLE (cifras)
   * - Resource Admission
     - ``makeRoomFor`` decide antes de cargar; rechazo con alternativa
     - BR-46 (recursos = workers, espacio, red); diseño, §18.4
     - Parcialmente cubierta: la memoria y los modelos cargados no son recursos de BR-46
     - EXTENDS_EXISTING
   * - Model Routing
     - Clasificador texto/imagen (``MODEL_ROUTING.md``)
     - Inferencia local, §12.4
     - Cubierta en orientación
     - ALREADY_COVERED (sin cambio)
   * - Execution Target Selection
     - Servidores de la LAN y equipo emparejado (fuera de este documento)
     - Sin caso de uso (inferencia local, §10.4)
     - Diferida
     - DEFERRED (sin cambio)
   * - Inference Execution
     - llama.rn, whisper.rn, LiteRT; SmolChat: JNI propio sobre llama.cpp
     - Principio de independencia tecnológica (instrucción, §4); diseño, §18.5
     - No aplicable (se delega en runtimes)
     - NOT_APPLICABLE

**Necesidades diferenciadas de ehangor (II, PR).** De las once, tres no se explican por la cola, el job ni la cancelación existentes: **residencia**, **expulsión** y **presupuesto de memoria**, más las dos que la instrucción añade en el §97: **ciclo de vida del contexto nativo** y **serialización de operaciones nativas** (§11). Diferenciarlas no exige servicios independientes ni una segunda cola (§99): pueden ser contratos de la admisión de recursos existente (BR-46, diseño §18.4) y del adaptador de cada runtime.

12.3 Evidencia para revisar la disposición de la inferencia local, §12.5
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Formato del §162. **Esta investigación no cambia la disposición**; la entrega a la autoridad de cobertura.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Contenido
   * - Disposición anterior
     - «ALREADY_COVERED (diseño §18.4: "No se impone un modelo por worker ni un único runtime compartido"). No se demuestra necesidad de mecanismos adicionales (§91).» (inferencia local, §12.5)
   * - Evidencia nueva
     - (1) Una aplicación con varias modalidades necesitó un gestor con presupuesto, expulsión, veto y lock global, y aun así presenta divergencias entre contabilidad y memoria real (RES-01 a RES-07). (2) Los fallos nativos de OGAM ocurrieron entre uso y liberación, no en la carga, y exigieron un mecanismo por contexto además del lock global (§11). (3) La cola de ehangor envía por worker libre y no tiene estado de modelos ni de memoria; los workers persisten entre jobs (§12.1). (4) La cancelación de ehangor termina procesos; en una biblioteca integrada sin proceso propio no hay equivalente (§11.3)
   * - Fundamento
     - La frase citada del diseño **no impone** un modelo de residencia, pero tampoco **asigna** las responsabilidades de residencia, expulsión, presupuesto y seguridad del contexto: la cobertura se apoyaba en la ausencia de una imposición, no en un contrato. Criterio del §98: «La cola puede controlar trabajos sin administrar memoria residente»
   * - Impacto
     - Ningún cambio de código ni de requisitos. Afecta a la redacción del diseño, §18.4, a BR-46 (qué es un recurso) y a SUP-P10 cuando se reconcilien; y a la cualificación (medir huella tras cargar, no solo estimar)
   * - Nueva disposición propuesta
     - **EXTENDS_EXISTING** para concurrencia y ciclo de vida: Model Residency y Model Eviction «Requiere ampliación conceptual»; Native Context Lifecycle y Native Operation Serialization «No cubiertas» (con la orientación del diseño §18.4 sobre la cancelación en pasos); sin segunda cola ni coordinador nuevo (§99). La decisión corresponde a la autoridad de cobertura de la ola 2

13. No aplicable a ehangor
--------------------------

- Las fracciones, reservas y umbrales de OGAM como política (§4.4).
- «Load Anyway» como experiencia: forzar una carga sin suelo de supervivencia es una decisión de producto de OGAM («the app does not impose a hard floor», ``memoryBudget.ts:61-64``) que ehangor no necesita adoptar ni rechazar ahora.
- Residencia de generación de imagen y vídeo (difusión, Core ML, QNN): ehangor no tiene esas capacidades.
- Clasificador de intención texto/imagen y su modelo fijado.
- ``MeshResidencyService``: residencia del **proceso** para la Personal Mesh, no de modelos (§2.6).
- Detalles de React Native (``AppState``, ``NativeModules``) y del *fork* ``@ogai/llama.rn``.
- Cabezas MTP, *engine packs* y medición de *backends* como mecanismos; su conocimiento corresponde a otros responsables (Partes VI y VIII).

14. Limitaciones e investigación pendiente
------------------------------------------

- **Política de ``@offgrid/models`` no inspeccionable (RE):** si el repositorio ``shared`` se publica o el Responsable obtiene acceso, inspeccionar ``planEviction``, ``admissionBudgetMB``, ``dirtyHeadroomMB``, ``memoryWarningVictims``, ``freesIdleSpeechForGeneration``, ``phoneLoaderShare`` y ``mobileUseMmap``, y cerrar las filas «no verificada» del §4.2.
- **TTS y residencia en ``pro`` (RE):** veto real durante la reproducción.
- **React Native en Android:** comprobar si ``AppState`` emite ``memoryWarning`` (requiere las fuentes de React Native de la versión que fija OGAM).
- **SmolChat:** la revisión ``0ec4027a`` de llama.cpp no está disponible; la carrera de ``unload`` frente a ``completionLoop`` es inferencia (corresponde a la investigación de SmolChat, §73).
- **Nada medido:** la diferencia entre mapeado y copia, el coste de recarga, la huella real frente a la estimada y el efecto de la presión requieren un experimento aislado en dispositivo, que esta tarea no incluye.
- **Windows:** contadores de memoria de escritorio no investigados (§5).
- **MEMORY_TEST_MATRIX.md** desactualizado (RES-09): cualquier conclusión sobre la cobertura de OGAM debe partir de las pruebas, no de esa matriz.
