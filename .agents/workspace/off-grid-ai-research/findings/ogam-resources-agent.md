# Hallazgos — agente ogam-resources (ehangor 1.4.2, Parte V §22–§31, §41, §56 residencia)

Worktree: /tmp/w142-ogam-resources (rama ws/ogam-resources desde research/model-resources-and-native-integration = 3a96c90).
Referencias: OGAM /tmp/ref141/OGAM 25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90 (árbol 4a7b299e…); SmolChat-Android /tmp/ref141/SmolChat-Android af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3.
Previo leído: on-device-inference-analysis.rst §12 (l.1721-1965; disposición l.1961), local-ai-applications-analysis.rst (OGAM l.899-901, H-06 l.1123), /tmp/ctx141/findings/ai-apps.md.

## Progreso
- [x] contexto e instrucción (§1–§6, §14–§16, §22–§31, §41, §55–§56, §96–§99, §145, §153, §158–§162)
- [ ] residencia OGAM
- [x] residencia OGAM: index.ts/budget.ts/residents.ts/logging.ts/memoryBudget.ts leídos; consumidores localizados; pruebas unitarias leídas (aserciones).

## Hallazgos (provisionales, se consolidan en el RST)
- RESTRICCIÓN CLAVE: la política pura (planEviction, admissionBudgetMB, dirtyHeadroomMB, hasDirtyPressure, exceedsDirtyCeiling, fitsWithoutEviction, memoryWarningVictims, freesIdleSpeechForGeneration, phoneLoaderShare, mobileUseMmap, fitTier) está en `@offgrid/models` = file:../shared/packages/models (package.json:48; package-lock 4812-4815). NO está en OGAM ni en desktop fe1b086 (git grep sin definición); ls-remote off-grid-ai/shared pide credenciales. => Comportamiento de la política: solo "Cubierto por pruebas" vía aserciones de __tests__/unit/services/modelResidency.test.ts (no ejecutadas) + comentarios. UNVERIFIED en código.
- FIFO: runExclusive index.ts:139-153 (cadena de promesas opChain; await prev.catch; finally release). Pruebas unit 462-505, 557-588.
- Consumidores: activeModelService/index.ts:203,253,281,316,345,356,429,452,487,541; loaders.ts:351,392; whisperStore.ts:187-199; rag/embedding.ts:233-286,298,378; enginePacks/index.ts:80-81; fastestSettings.ts:114; modelPreloader.ts:52,67; loadPolicySync.ts:56; useChatGenerationActions.ts:1267,1417 (reclaimSttForGeneration); useResidentRows.ts:61 (evictByKey). TTS (Kokoro) en submódulo privado `pro` -> UNVERIFIED.
- Qwen3-ASR NO se registra en residencia por sí mismo: se carga dentro de whisperService (asrEngine) bajo la clave 'whisper' con sizeMB = tamaño + 512 MB (whisperModels.ts:56-63).
- canEvict: image (index.ts:435, !isGenerating), embedding (embedding.ts:237, !operationActive). Text y whisper NO tienen veto: la expulsión de text detiene la generación (llm.ts:394-402 stopCompletion + espera nativeWork + release + awaitMemoryReclaim); whisper detiene la transcripción (whisperService.ts:219-251).
- Whisper unload por store (whisperStore.ts:225,240,267) no llama a modelResidencyManager.release('whisper') -> posible entrada fantasma (inferencia; Inspeccionado).
- whisperStore.unloadModel y whisperService.unloadModel capturan errores -> el camino "unload rechazado => conservar residente" (index.ts:369-376) nunca se activa para whisper (inferencia por inspección).
- Embedding por defecto (sin `selected`) no pasa por makeRoomFor (embedding.ts:239), solo register.
- Timeout de carga de embedding con onOrphan (embedding.ts:246-261): libera el lock ante un init nativo colgado; el contexto huérfano se libera después -> ventana de sobreasignación (inferencia).
- mmap: llmHelpers.ts:128-141 use_mmap = lowMemory || mobileUseMmap(platform,fileType,totalRam); Android con quant repacked (Q4_0/Q4_K_M/Q8_0) -> mmap off (copia, memoria sucia), salvo 4 GB. iOS siempre mmap. Pruebas loadParamsPerDevice.test.tsx:66-120; llmHelpers.branches.test.ts:72-93; lowMemoryLoad.rendered.test.tsx.
- Recuperación: lowMemoryLoads.ts marca IN_FLIGHT antes del init copiado; si el siguiente arranque lo encuentra, el modelo se carga siempre mapeado (startsInLowMemory).
- use_mlock:false en llmHelpers.ts:131, qwenAsrEngine.ts:49, embedding.ts:254, enginePacks/index.ts:85.
- Docs: MODEL_ROUTING.md §4/§5.2 dice "una generación residente a la vez" pero código/pruebas balanced mantienen texto+imagen co-residentes (unit test 51-61 "no forced mutual exclusion") -> CONFLICT documental interno de OGAM.
- MEMORY_TEST_MATRIX.md (16 ago 2026, "28 integration tests") está parcialmente desactualizado: hoy 42 archivos en __tests__/integration/memory; embedding cubierto por knowledge-base/embeddingSidecarResident (contradice "anything + embedding not covered").

### Hito 2 (residencia, presupuesto, presión, Native Lane, SmolChat, ehangor) — hallazgos adicionales
- markUsed y ensureResident: SIN llamadores de producción en src (git grep). LRU efectivo = orden de registro (último cargado), no último uso. pro privado no verificable.
- Ningún `pinned: true` en src: el pinning solo existe en pruebas y en el diseño (MODEL_ROUTING.md §5.3).
- Text load timeout (loaders.ts:208-229, Promise.race) libera el lock global mientras llmService.loadModel sigue en nativo -> modelo cargado no registrado (inferencia). SD sí retiene el lock hasta que el nativo termina (loaders.ts:339-352). Embedding: withTimeout + onOrphan (embedding.ts:246-261) libera el lock.
- CoreMLDiffusionModule.swift:28-50 descarga la canalización ante memory warning SIN pasar por residencia; LocalDreamError no se consume en src -> entrada 'image' fantasma (inferencia).
- DeviceMemoryModule Android: processAvailableBytes = ActivityManager availMem (sistema), footprintBytes = totalMem-availMem (uso del SISTEMA, no del proceso); awaitMemoryReclaim (memoryBudget.ts:174-190) usa footprintMB -> en Android mide caída de memoria usada del sistema (desajuste semántico, inspeccionado). iOS: os_proc_available_memory, phys_footprint, min con free+inactive+purgeable (hardware.ts:104-120).
- lowMemory (Android) solo se registra en startupMemoryProbe (dev); no decide nada.
- Android: OGAM no implementa onTrimMemory/ComponentCallbacks2; depende de AppState 'memoryWarning' de RN (no inspeccionado: sin node_modules) -> UNVERIFIED en Android.
- getTotalMemoryGB devuelve 4 por defecto si la caché no está poblada (hardware.ts:194-206).
- Fracciones: balanced via phoneLoaderShare (shared, no visible); comentario memoryBudget.ts:13-17,110-111; pruebas memoryBudget.test.ts:49-63 (0.50 en 4, 0.60 en 6 y 8, >0.60 en 12 iOS > Android), 21-31 (12 GB Android real 11297 MB -> 0.70). 0.78 iOS: solo comentario; prueba solo '>'. Agresiva (memoryBudget.ts:102-109): ≤4 0.60, ≤8 0.75, resto 0.92 iOS / 0.88 Android. Aviso: 0.40/0.50/0.66 iOS/0.60 Android (116-120). Fit rule de descarga distinta: 62 % y 70 % iPhone texto (memoryBudget.test.ts:158-171; lowMemoryLoad test 'past the shared fit rule's ceiling (62% of 7.3 GB)').
- Estimador de texto (activeModelService/memory.ts:47-86) ya incluye KV por contexto desde GGUF y modelPreloader usa el mismo (modelPreloader.ts:51) -> MEMORY_TEST_MATRIX §4 ("no test mentions contextLength", "1.5x vs 2.2x") desactualizado (inferencia sobre documento vs código).
- Declarado en dispositivo: MODEL_RESIDENCY_JOURNEYS.md:55-70: texto 9B nunca residente mientras imagen 3.6 GB + Kokoro 0.3 GB + Whisper 0.1 GB co-residen; artefactos .artifacts no versionados.
- MeshResidencyService(Test).kt = residencia del PROCESO (FGS connectedDevice para Personal Mesh), NO residencia de modelos. Trampa de nombre. 11 pruebas Robolectric sobre promoción/parada.
- Native Lane: whisperService.ts:63-70 (comentario con fallos históricos: iOS SIGSEGV en AudioInputCallback por job de archivo que limpiaba el job leído por el callback; Android SIGSEGV wsp_ggml_vec_dot_f16 por liberar pesos con encoder activo), enterNativeLane 110-118; dentro: release 236-249, sesión realtime 339-341 (hasta fullyStopped), archivo 577-582, ASR 675-687. Fuera: loadModel 165-197. Pruebas whisperService.test.ts:675-750 (2). Fallos históricos solo en comentario de código (no en docs/).
- Fallback Qwen3-ASR -> Whisper (whisperService.ts:713-731) libera ASR y carga Whisper dentro del lane pero FUERA del lock de residencia y sin actualizar sizeMB registrado (inferencia).
- llm.ts: contextMutex 92-96; doUnloadModel 389-414 (stopCompletion, espera nativeWork, release, awaitMemoryReclaim).
- SmolChat: useMmap/useMlock por chat (ChatsDB.kt:81-82; defaults SharedPrefStore.kt:26-27) -> JNI smollm.cpp:7-15 -> LLMInference.cpp:31-38 load_mode (MMAP/MLOCK/MMAP_MLOCK/NONE). Servidor fija true/false (OpenAIServerManager.kt:607-608). Sin presupuesto ni presión. Dos instancias SmolLM (SmolLMManager.kt:44, OpenAIServerManager.kt:98) sin coordinación de memoria. unload() cancela jobs sin join y cierra (SmolLMManager.kt:129-145). Etiqueta RAM: availMem como "used" (ChatScreenViewModel.kt:847-853). llama.cpp fijado 0ec4027a (submódulo no inicializado) ≠ referencia local 918fe46 (solo cabeceras; include/llama.h:208-215 load_mode; 364 use_extra_bufts).
- ehangor: run_queue.py:245-260 envía un job por worker libre, get_next_pending ORDER BY id (sqlite_job_store.py:128-134); cancelación cooperativa + plazo + terminate tree (run_queue.py:161-192; process_worker_pool.py:147-159, 274-285); workers persistentes reciclados tras max_jobs_per_worker (process_worker_pool.py:312-327) -> un modelo cargado en un worker viviría entre jobs y se duplicaría por worker (inferencia). BR-46 recursos = workers, espacio, red. Diseño §18.4.
- Fuentes web consultadas 2026-11-29: developer.android.com ActivityManager.MemoryInfo (availMem/totalMem/threshold/lowMemory/advertisedMem); developer.android.com/topic/performance/memory-management (clean/dirty, zRAM, kswapd, LMK, RSS/PSS/USS); developer.apple.com os_proc_available_memory; man7 proc_pid_smaps(5); man7 mlock(2).

## Producto
- doc/knowledge-base/research/model-residency-and-memory-analysis.rst (nuevo, único autor; 14 secciones).
- doc/knowledge-base/research/diagrams/model-residency-fifo-chain.puml + .svg (PlantUML 1.2026.10, render_diagrams; check_diagrams 0 problemas). Directorio diagrams/ nuevo bajo research/.

## PROPUESTAS INTEGRABLES (no aplicadas en commits; aplicadas solo en el árbol para gates y restauradas)

### 1. Filas CSV de disposición (doc/engineering/document-disposition.csv)
Insertar las dos de diagrams tras `knowledge-base/research/applicability-matrix.rst` y la del documento tras `knowledge-base/research/on-device-inference-analysis.rst` (texto exacto en /tmp/exp142/ogam-resources/csv-rows.csv; copia literal):
```
knowledge-base/research/diagrams/model-residency-fifo-chain.puml,Fuente PlantUML de un diagrama citado en knowledge-base/research/model-residency-and-memory-analysis.rst,Fuente de diagrama,"Nuevo en la instrucción ehangor 1.4.2 (§30): cadena real del lock FIFO global de OGAM en PlantUML",PRESERVE,doc/knowledge-base/research/diagrams/model-residency-fifo-chain.puml,NONE,Diagrama PlantUML (DN-08): fuente versionada junto a su SVG; no es un documento,,check_diagrams (gate docs); construcción con `-W`
knowledge-base/research/diagrams/model-residency-fifo-chain.svg,"SVG generado de diagrams/model-residency-fifo-chain.puml, citado con figure en knowledge-base/research/model-residency-and-memory-analysis.rst",Salida generada de su fuente,"Nuevo en la instrucción ehangor 1.4.2 (§30): cadena real del lock FIFO global de OGAM en PlantUML",PRESERVE,doc/knowledge-base/research/diagrams/model-residency-fifo-chain.svg,NONE,Generado con render_diagrams; se versiona junto a su fuente (DN-08),SVG desactualizado frente a su fuente,check_diagrams (gate docs); construcción con `-W`
knowledge-base/research/model-residency-and-memory-analysis.rst,"Conocimiento investigado sobre residencia de modelos, presupuesto y clasificación de memoria, mmap y presión, expulsión, co-residencia, concurrencia y ciclo de vida de contextos nativos, reconstruido desde OGAM y contrastado con SmolChat, con la evidencia contractual por responsabilidad frente a ehangor",Canónica,"Nuevo en la instrucción ehangor 1.4.2 (Parte V, §22–§31, §41, §56): análisis estático del 2026-11-29, sin ejecución",PRESERVE,doc/knowledge-base/research/model-residency-and-memory-analysis.rst,NONE,"Investigación especializada (1.4.2, §160 «Investigación de memoria» e «Investigación de residencia»): la profundidad sobre residencia y memoria no cabe en la investigación de inferencia local, §12, que se amplía sin modificarse; entrega la evidencia para la revisión de su §12.5","Política de @offgrid/models y submódulo pro no accesibles; referencias en /tmp no persistentes: la evidencia queda en rutas, líneas y commits",Construcción con `-W`; enlaces del verificador; check_diagrams
```

### 2. Índice (doc/knowledge-base/index.rst)
- toctree: añadir `   research/model-residency-and-memory-analysis` tras `   research/on-device-inference-analysis`.
- Lista de la fila «research» (línea 30): añadir tras el enlace de inferencia local: `:doc:`Residencia de modelos, memoria y ciclo de vida nativo </knowledge-base/research/model-residency-and-memory-analysis>``.

### 3. Inventario de referencias (reference-inventory.rst, campos §14)
- OGAM: sin cambio de identidad (25ed01f…, árbol 4a7b299e…, MIT, submódulo pro privado). Añadir en Investigaciones: «residencia y memoria (1.4.2, model-residency-and-memory-analysis)»; Restricción: «@offgrid/models (file:../shared/packages/models) no público: la política de residencia solo es verificable por pruebas»; Hallazgos: RES-01..RES-10; Disposición: NOT_APPLICABLE (cifras), EXTENDS_EXISTING (estructura).
- Off Grid AI Desktop fe1b086f7cb9855928287dd056614c59d5c9537d (clonado por otro agente en /tmp/ref142/ogam-desktop): usado solo para buscar la política compartida; tampoco contiene @offgrid/models (package.json:91 file:../shared/packages/models).
- SmolChat-Android: añadir submódulo external/llama.cpp fijado 0ec4027a2a0183de87c007069adddc06e665f7de (no inicializado) y external/cpu_features 4539c9bfc334f65acdf9db346a7411b789bd542a.
- Documentación de plataformas consultada 2026-11-29 (DF): developer.android.com ActivityManager.MemoryInfo; developer.android.com/topic/performance/memory-management; developer.apple.com/documentation/os/os_proc_available_memory; man7 proc_pid_smaps(5); man7 mlock(2).

### 4. Riesgos candidatos (risk-list.rst; numeración la asigna la coordinación)
- RC-RES-1: divergencia entre la contabilidad de modelos residentes y la memoria real (liberaciones fuera del coordinador, tiempo límite que deja un modelo cargado sin registrar, descargas nativas por presión no notificadas). Evidencia OGAM RES-02..RES-05. Afecta UC-33..UC-38 en móvil. Mitigación candidata: toda carga/liberación de un contexto pasa por la misma contabilidad; medir tras liberar.
- RC-RES-2: liberar un contexto nativo mientras una operación lo usa (SIGSEGV históricos de OGAM; carrera posible en SmolChat). Ampliación de R-33 y del diseño §18.4 (cancelación en pasos). Mitigación: serialización por contexto de todas las operaciones nativas, no solo carga/liberación.
- RC-RES-3: modelos residentes duplicados por worker persistente si la inferencia corre dentro de los workers del pool (process_worker_pool.py:312-327). Ampliación de R-39.
- RC-RES-4: métricas de memoria con el mismo nombre y distinto significado entre plataformas (Android footprint = uso del sistema en OGAM). Afecta a SUP-P10 y la cualificación.

### 5. Cambios propuestos a otras autoridades (no aplicados)
- on-device-inference-analysis.rst §12.5 (l.1961): NO modificar aquí; propuesta §162 completa en model-residency-and-memory-analysis §12.3 (anterior ALREADY_COVERED → propuesta EXTENDS_EXISTING; Residency/Eviction «Requiere ampliación conceptual»; Native Context Lifecycle y Native Operation Serialization «No cubiertas»). Para el agente de cobertura (ola 2).
- Diseño §18.4: cuando se reconcilie, distinguir techo físico / disponible / asignable y limpio/sucio; y que «sesiones de inferencia y modelos cargados» (ya listado como recurso) tenga contrato de liberación.
- BR-46: «disponibilidad de recursos (workers, espacio, red)» no incluye memoria ni modelos cargados (solo señalar; reconciliación 1.5.0).
- SUP-P10: medir huella tras cargar, no solo estimar (OGAM MEMORY_TEST_MATRIX §4 lo declara faltante).

### 6. Propuesta para la matriz diferencial del §97 (por responsabilidad)
| Responsabilidad | Necesidad | Contrato esperado | Implementación existente ehangor | Evidencia | Pruebas | Cobertura | Disposición | Trabajo futuro |
|---|---|---|---|---|---|---|---|---|
| Job Management | sí | estados y transiciones | ehangor/jobs/job.py, job_lifecycle.py, job_status.py | IN | tests existentes de jobs | Cubierta | ALREADY_COVERED | — |
| Queue Management | sí | orden y concurrencia de trabajos | run_queue.py:245-260; sqlite_job_store.py:128-134 (ORDER BY id); worker_count | IN | — (no inspeccionadas aquí) | Cubierta para trabajos | ALREADY_COVERED | BR-46 prioridad sin implementar |
| Retry | sí | repetición controlada | run_queue.py:206-218 | IN | — | Cubierta | ALREADY_COVERED | — |
| Job Recovery | sí | continuación | recover_interrupted_jobs.py; run_queue.py:161-172 | IN | — | Cubierta (descarga) | ALREADY_COVERED | recuperación por segmento §18.3 |
| Resource Admission | sí | disponibilidad antes de ejecutar | BR-46 (workers, espacio, red), §18.4 | DE | — | Parcialmente cubierta | EXTENDS_EXISTING | memoria y modelos cargados como recursos |
| Memory Budget | sí en móvil | límites físico/disponible/asignable; limpio/sucio | §18.4 (RAM, VRAM, unificada; presupuesto del runtime) | DE | — | Parcialmente cubierta | EXTENDS_EXISTING (estructura); NOT_APPLICABLE (cifras OGAM) | medición en cualificación |
| Model Management | sí | modelos disponibles | UC-39; §18.6 | DE | — | Parcialmente cubierta | ALREADY_COVERED (orientación) | — |
| Model Residency | condicional (B, E del §29) | qué permanece cargado y quién lo sabe | ninguno; workers persistentes podrían retener modelos sin estado en la cola | IN (ausencia) | — | No cubierta | Requiere ampliación conceptual | contrato, no componente (§99) |
| Model Eviction | condicional | qué se libera, cuándo, nunca en uso | §18.4 «un recurso no se declara liberado mientras la operación lo usa» | DE | — | Parcialmente cubierta | EXTENDS_EXISTING | — |
| Co-residency | condicional | coexistencia por dispositivo | ninguno | — | — | No necesaria bajo las condiciones actuales (escritorio, un job por worker) / Requiere ampliación en móvil | DEFERRED | cualificación por dispositivo |
| Model Pinning | no demostrada | protección | — | — | — | No necesaria bajo las condiciones actuales | NOT_APPLICABLE por ahora | — |
| Native Context Lifecycle | sí si se integra biblioteca | uso, parada, espera, liberación | §18.4 cancelación en pasos; proceso por job en escritorio | DE/IN | — | No cubierta (biblioteca integrada) / Cubierta por terminación de proceso en escritorio | EXTENDS_EXISTING | contrato por adaptador de runtime |
| Native Operation Serialization | sí si se integra biblioteca | operaciones incompatibles sobre un contexto | ninguno | — | — | No cubierta | EXTENDS_EXISTING | — |
| Runtime/Backend Selection, Model Fallback, Execution Target, Artifact Group, Embedding Index | fuera de mi alcance (otros agentes) | | | | | | | |

## Estado final
- Commit: 0f57541fa8f7f26298b47ef384e2d7a2033c1e9e (rama ws/ogam-resources) "Add the model residency and memory analysis" — 3 archivos nuevos (rst 1136 l., puml, svg). git show --stat: ningún archivo prohibido.
- Gates: con las propuestas aplicadas SOLO en el árbol (CSV + index + disposition.rst regenerado) => 7/7 PASSED (format, lint, types, architecture, requirements, docs, tests 1142 passed/16 deselected); logs /tmp/exp142/ogam-resources/gates-worktree2.log. Primera pasada sin regenerar disposition.rst: docs FAILED solo por "view out of date" (esperado). Archivos compartidos restaurados con git checkout antes del commit.
- Sobre el commit limpio (sin propuestas): check_links 0 rotos; check_diagrams 0 problemas; document_disposition: 3 "missing row" (las 3 filas propuestas) -> esperado hasta la integración. sphinx -W limpio también fallaría por toctree hasta integrar el índice.
- No se ejecutó document_disposition --output en ningún commit. Sin push.

## Métricas
- Hallazgos nuevos: ~25 (RES-01..RES-10; cadena FIFO 1–8; verificación de 9 valores del presupuesto; desajuste footprint Android; asimetría de presión Android/iOS; alcance del Native Lane y sus fallos; ruta mmap/mlock de SmolChat y su carrera unload/completionLoop; persistencia de workers de ehangor).
- Reutilizados: 4 (ficha OGAM y H-06 de local-ai; tabla de memoria §12.2, fórmula KV y disposición §12.5 de inferencia local).
- Corroborados: 5 (páginas mmap limpias II->DF; 50 %, 60 %, 70 % Android; reservas 1500/800).
- No verificados (RE/UNVERIFIED): 6 (0,78 iOS exacto; tramos intermedios balanced; política @offgrid/models; memoryWarning de RN en Android; TTS en pro; llama.cpp 0ec4027a de SmolChat).
- No aplicables: 7 (§13 del documento).

## Limitaciones / pendiente
- @offgrid/models y pro privados; nada ejecutado ni medido; Windows no investigado; SmolChat §73 en profundidad corresponde a otro agente.
- No se modificó on-device-inference-analysis.rst (disposición l.1961): propuesta §162 en el documento §12.3 para el agente de cobertura (ola 2).

## Para memoria (no escrito)
- Nada nuevo sobre el usuario.
