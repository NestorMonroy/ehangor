# corrections — ehangor 1.4.2 (corrección de QA142-T y QA142-S)

Worktree /tmp/w142-corrections, rama ws/corrections desde a250e61. Estado: TERMINADO (2026-11-30). HEAD ws/corrections = 7e0a1b6 (15 commits sobre a250e61).

## Hito 1 — hallazgos técnicos (QA142-T) verificados y aplicados
| Hallazgo | Verificación contra la fuente | Resultado | Archivo | Commit |
|---|---|---|---|---|
| T-01 | OGAM 25ed01f `src/utils/acceleration.ts:1-17` (comentario + `ACCELERABLE_QUANTS`); llama.cpp 0ec4027 (/tmp/ref142/llama.cpp-0ec4027) `ggml-hexagon.cpp:3370-3392` static_assert Q4_1, IQ4_NL, Q4_K..Q2_K, BF16; `htp-common.h:54` htp_can_rt_repack | Aplicado; disposición anterior conservada (§162) | off-grid-ai-analysis.rst §9, matriz §8, OGP-12 | c8426c1 |
| T-10 | arrastre de T-01 | Aplicado | local-ai-applications-analysis.rst §8 tabla, §14.3, §14.4 | c8426c1 |
| T-02 | package-lock.json:230-236 (`@offgrid/automation: "*"` como dependencia de sync, sin entrada) | Aplicado | off-grid §13 | 8565287 |
| T-03 | README.md:92 no nombra Gemma; MANUAL_TEST_CHECKLIST.md:98 (T015 gemma-style), RESIDENCY_TEST_MISMATCHES.md:44 | Aplicado (también risk-list R-42 «Ampliado en la 1.4.2») | off-grid §8, §9; risk-list.rst | c8426c1 (celda de la matriz), 8565287 |
| T-04 | README.md:143 (142 vacía); src/services/llmHelpers.ts:91-93 backendForcesF16Cache, :116-120 flash attn; LocalDreamModule.kt:203-205 | Aplicado (ruta corregida además a src/services/) | off-grid §4, §9 | c8426c1, 8565287 |
| T-05 | memoryBudget.test.ts:24-31 aserta `toBe(modelMemoryBudgetMB(...))`; 0,70 solo en comentarios (test:26-27, memoryBudget.ts:16,109) | Aplicado; resultado anterior conservado; on-device §19 no contiene «70 % corroborado» (verificado con grep) | model-residency §4.2 | f8842ff |
| T-06 | modelResidency/index.ts:243 markUsed, :404 llamada en ensureResident (:396), sin llamadores en src (git grep) | Aplicado (también fila de API l.193) | model-residency §3, RES-01 | f8842ff |
| T-11 | arrastre de T-05 | Aplicado | local-ai §14.3 | f8842ff |
| T-07 | qwenAsrEngine.ts:45-51 sin n_threads | Aplicado | speech §11.8 | b4a070a |
| T-08 | asr-cpu-comparison.json es-long: base 54 (0,0734), moonshine 46, parakeet-vad 46, parakeet entero 45 (0,0611) | Aplicado | speech §11.5 | b4a070a |
| T-09 | SmolChat af1ad0a ManageASRViewModel.kt:152-154 `continue` sin getNextEntry | Aplicado en speech; NO se añade SC-* en smolchat-android-analysis porque ese documento excluye ASR/descargas (l. 948) y el hallazgo ya existía en model-artifact-acquisition-analysis.rst §6.3 (II); se remite allí | speech §4 | b4a070a |

Observación (no aplicada, fuera de los hallazgos): la celda OpenCL «I (... ``utils/acceleration.ts:6-11``)» de la matriz §8 de off-grid tiene el mismo patrón (comentario); no auditada, se deja.
Propuesta para la matriz (coordinación): I142-22 dice «fracciones 0,50 / 0,60 / 0,70 confirmadas por pruebas» → «0,50 y 0,60 confirmadas por aserciones exactas; 0,70 (Android) y 0,78 (iOS) solo en comentarios (QA142-T-05)».

## Hito 2 — hallazgos semánticos S-01 a S-06
| Hallazgo | Verificación | Resultado | Archivo | Commit |
|---|---|---|---|---|
| S-01 | retrieval.md l.43-66,165 frente a search-and-retrieval §3, §5, §9.2, §11: O-04→SR-03 (§5), O-07→SR-04, X-01→SR-13 (§9.2); O-06 y O-08 sin fila SR → filas del §3 («Búsqueda»; «Organización», «Importación», «Identidad», «Actualización», «Privacidad») | Aplicado | capabilities §15.3 (4), domain-model (4), traceability (1), domain-dictionary (1) | 1525cd7 |
| S-02 | business-rules.rst:299-313 (BR-53 archivos, D-22; BR-55 «Aprobada en su orientación»); UC-37 y UC-38 paso 1 eligen voz/texto/medio; proveedor solo en precondiciones de UC-33..35, 37, 38; traceability l.2471 | Aplicado (Q11, Q13, §9, §2.13 fila validez, l.1139, 1816, 2927, 3035; continuity §15.1 D141-08 y l.1610) | domain-model, continuity-plan | aeba8f8 |
| S-03 | VBP análisis §1-§2 (macOS/Linux no mantenidos); llama.cpp 0ec4027 docs/build.md:108,156; ogam-desktop fe1b086 engine-pins (linux/win, sin macOS) | Aplicado con matiz: el hallazgo dice «nada ejecutado», pero llama.cpp 918fe46 sí se compiló y ejecutó en Linux x86_64 (qwen3-asr-cpu-transcription.json); se registra como única ejecución propia, fuera de referencias | multiplatform §16.3 | 8f83a26 |
| S-04 | recuento propio de la tabla §144: 33 filas = 15 Inspeccionado + 13 Declarado/SHA + 1 sin declarar + 4 UNVERIFIED | Aplicado | reference-inventory métrica | 65bee27 |
| S-05 | HF API: distilled-600M f8d333a0, distilled-1.3B 7be3e246, 3.3B 1a07f7d1 → license:cc-by-nc-4.0 (coinciden revisiones) | Aplicado | reference-inventory fila NLLB (65bee27); continuity-plan (1be2ad7) | 65bee27, 1be2ad7 |
| S-06 | /tmp/exp142/playback/experiment.log (= product-platform-experiment.log, idénticos), run.sh c34d079b…, embed_subs_pp.py 087cf84a…; /tmp/exp142/retrieval fts | Aplicado: multilingual-muxing-experiment.json (8,2 KB), transcript-full-text-search.json (7,2 KB); generador con aserciones contra el registro (/tmp/corr-scripts/gen) | doc/quality/experiments; playback §14.6; search §9.2 | 4e1e386, 20c4fe5 |

Hallazgo nuevo durante S-06: playback §14.6 E4 cita 0,239 s / 0,052 s, que proceden de una primera ejecución cuyo registro se sobrescribió (product-platform.md:67); el registro conservado da 0,149 s / 0,043 s. Se añade la cifra conservada a la fila sin borrar la anterior.
Residuo S-01 (no aplicado, fuera del alcance pedido): quedan citas «hallazgos del agente playback/vbp/speech/linked-devices/ogam-resources» sin código (capabilities 1052, 1207; traceability 1865, 1931, 1949, 2413; domain-model 1804, 2639, 2678, 2717; inference-qualification 1934). Propuesta: sustituirlas por :doc: al documento integrado de cada frente.

## Hito 3 — S-07 a S-15
| Hallazgo | Verificación | Resultado | Archivo | Commit |
|---|---|---|---|---|
| S-07 | — | No aplicado: execution-register.rst reservado a la coordinación; propuesta abajo | — | — |
| S-08 | — | No aplicado: no se reescribe historia; propuesta para I142-151b abajo; esta rama no mezcla regeneración con semántica (ningún commit toca la vista ni el CSV) | — | — |
| S-09 | — | No aplicado (matriz); propuesta abajo | — | — |
| S-10 (documentos) | 4889794 integra speech (`git log --diff-filter=A`: 6c9f640 en ws/speech); linked-device:197 corregido en 541c955 (`git log -S localApiServer`); local-ai §4.1 fila SmolChat corregida en 5fc69de (`git log -S "servidor HTTP opcional (Ktor)"`) | Aplicado: inference-qualification §23, local-ai §14.4, linked-device §12.x | 3 documentos | a6b3e87 |
| S-10 (matriz) | — | No aplicado; propuesta abajo | — | — |
| S-11 | — | No aplicado (mensaje histórico); propuesta para I142-151b | — | — |
| S-12 | asr-cpu-comparison.json: Counter = 23 EXECUTABLE_NOT_QUALIFIED + 1 «NOT_APPLICABLE (measurement baseline)» | Aplicado | inference-qualification §23 | 5d21483 |
| S-13 | SmolChat af1ad0a OpenAIServerManager.kt:68 `host: String = "0.0.0.0"`; OpenAIServerService.kt:63 | Aplicado | risk-list R-54 | 8edd178 |
| S-14 | architecture/03-target… solo define adaptadores de canal (§18.7) y de plataforma (§17.3); `grep -i adaptador` sin «adaptador del runtime» | Aplicado: celdas Model Residency, Native Context Lifecycle, Native Operation Serialization (§19.4), §19.5 (disposición y trabajo futuro) y §19.6 marcadas «Propuesto (PC)», remitidas a decisión de diseño posterior | on-device §19 | 7e0a1b6 |
| S-15 | asr-cpu-comparison.json 166 KB | Informativo; no aplicado; registrar en la matriz (propuesta) | — | — |

Ningún hallazgo de las dos auditorías resultó incorrecto. Matices: S-03 (sí existe una compilación propia de llama.cpp en Linux x86_64, la de Qwen3-ASR; se registra); T-09 (ya estaba en model-artifact-acquisition §6.3; no se crea SC-* porque smolchat-android-analysis excluye ASR y descargas, l. 948).

## Verificación
- Siete gates `run_checks` sobre 7e0a1b6 + filas CSV propuestas + vista regenerada SOLO en el árbol de trabajo: format, lint, types, architecture, requirements, docs (check_links 0 rotos, sphinx -E -W) y tests (1142 passed, 16 deselected): PASSED. Log: /tmp/corr-scripts/run_checks.log. Archivos restaurados con `git checkout --` antes de cerrar.
- Árbol limpio en 7e0a1b6 sin propuestas: check_links 0 rotos; check_compliance OK; check_requirements_model OK; sphinx -E -W OK; document_disposition --check-output: 2 «missing row» (los dos JSON nuevos; esperado, filas abajo).
- `git show --name-only` de los 15 commits: ninguno toca document-disposition.csv/.rst, knowledge-base/index.rst, compliance-matrix.rst ni execution-register.rst. Identidad autor/committer conforme; sin trailers; hook commit-msg activo.

## PROPUESTAS INTEGRABLES

### Filas CSV de disposición (doc/engineering/document-disposition.csv), al final
```
quality/experiments/multilingual-muxing-experiment.json,Resultados en bruto de un experimento,Evidencia,"Nuevo en la instrucción ehangor 1.4.2 (§117; persistido por QA142-S-06): experimento aislado de multiplexación multilingüe E1 a E9 con material sintético en Linux, 2026-11-29",PRESERVE,doc/quality/experiments/multilingual-muxing-experiment.json,NONE,Evidencia estructurada durable citada desde el análisis de reproducción multimedia (§14.6); transcrita del registro conservado; sin medios en Git,ffmpeg 6.1.1 del sistema y no la build gestionada; solo se conservó el registro de la segunda ejecución; tiempos indicativos,Enlaces desde su documento resueltos
quality/experiments/transcript-full-text-search.json,Resultados en bruto de un experimento,Evidencia,"Nuevo en la instrucción ehangor 1.4.2 (§126; persistido por QA142-S-06): búsqueda de texto completo FTS5 sobre segmentos sintéticos temporizados en cuatro idiomas, 2026-11-29",PRESERVE,doc/quality/experiments/transcript-full-text-search.json,NONE,Evidencia estructurada durable citada desde el análisis de búsqueda y recuperación (§9.2); corpus sintético propio sin contenido de terceros,Corpus de juguete; no es una evaluación de calidad; sin tokenizador ICU ni embeddings,Enlaces desde su documento resueltos
```
(Probadas: con ellas `document_disposition --output` da population 306, rows 306, problems 0.)

### Matriz de cumplimiento (compliance-matrix.rst)
- I142-22 (evidencia): «fracciones 0,50 / 0,60 / 0,70 confirmadas por pruebas y 0,78 en iOS solo por un comentario» → «fracciones 0,50 y 0,60 confirmadas por aserciones exactas; 0,70 (Android) y 0,78 (iOS) solo en comentarios (la prueba de 0,70 es tautológica; QA142-T-05, ``f8842ff``)». Ídem «sin llamadores de producción de ``markUsed``» → «``markUsed`` solo llamado desde ``ensureResident``, sin llamadores (QA142-T-06)».
- I142-155 (evidencia, S-10): añadir «Aplicadas: campaña ASR ya enlazada en la cualificación §23 (``a6b3e87``; integración en ``4889794``); ``localApiServer`` corregido en ejecución vinculada §2.6 (``541c955``). Auditorías QA142-T (11 hallazgos) y QA142-S (15) corregidas en ws/corrections (``c8426c1``..``7e0a1b6``) salvo S-07, S-08, S-09, S-11 y S-15, de la coordinación».
- I142-151b (evidencia, S-08, S-09, S-10, S-11): actualizar la evidencia superada de ``dd03102`` y añadir: «Residuos registrados (QA142-S): S-08, ``541c955`` y ``a250e61`` mezclan regeneración de la vista con cambios semánticos (no se reescribe historia; desde ws/corrections ninguna corrección toca la vista); S-09, 13 de 20 commits de la línea de primer padre contienen documentos nuevos sin fila de disposición (gate ``docs`` en rojo en puntos intermedios: 4a50bf7..fc91f2a, 4889794..2f4ea29, 57e6ed1), coste del agrupamiento “una regeneración por punto de integración”; S-11, el mensaje de ``f797d18`` dice cinco frentes con documentos y fueron seis (ogam-platform, retrieval, model-acquisition, ogam-resources, linked-devices, smolchat-native; 8 filas). Medida para lo siguiente: integrar cada ola en una rama local de integración y avanzar la rama de investigación solo tras añadir filas y regenerar, en un commit separado de las correcciones semánticas».
- S-15 (nueva observación en I142-151b o en la fila de §103): «``asr-cpu-comparison.json`` (166 KB, 6396 líneas con transcripciones) supera el “JSON pequeño” de research.md; aceptado por la coordinación al integrarlo (``be4d951``/``57e6ed1``) — o, si no lo autorizó, registrar la excepción».

### Registro de ejecuciones (execution-register.rst, RUN-1.4.2) — S-07
- Coordinación (añadir tras «Ola 1: …»): «Ola 2: ``ws/speech``, ``ws/domain``, ``ws/coverage``, ``ws/decisions``, ``ws/inventory``, ``ws/obligations``, ``ws/experiments``. Excepción a la regla preventiva, por delegación en exclusiva y temporal: ``continuity-plan`` → decisions (``b89ecd6``); ``reference-inventory`` y ``risk-list`` → inventory (``0712c41``, ``c762eb5``, ``6a7934f``, ``75fde6a``); ``compliance-matrix`` → obligations (``4467ed4``). La coordinación editó esas autoridades antes y después de cada ventana (continuidad: ``541c955``, ``91d0284``, ``a250e61``; matriz: ``24ef86f``, ``a250e61``; inventario y riesgos: ``541c955``, ``a250e61``), de forma secuencial y sin conflictos (15 merges con ``git show --cc`` vacío). Correcciones de auditoría: ``ws/corrections`` con delegación exclusiva y temporal de las autoridades afectadas (domain-model, domain-dictionary, capabilities, traceability, continuity-plan, reference-inventory, risk-list y documentos de investigación), salvo CSV y vista de disposición, índice, matriz y registro».
- Incidencias: «QA142-T (11) y QA142-S (15) auditorías independientes sobre ``a250e61``; correcciones en ``c8426c1``..``7e0a1b6``; dos JSON de evidencia nuevos (``multilingual-muxing-experiment.json``, ``transcript-full-text-search.json``); hallado al persistir: la cifra de E4 de la reproducción (0,239/0,052 s) procede de una ejecución sin registro conservado (la conservada da 0,149/0,043 s)».

### Otras autoridades (fuera de esta tarea)
- Residuo de S-01 (misma clase, sin código): citas «hallazgos del agente ``playback``/``vbp``/``speech``/``linked-devices``/``ogam-resources``» en capabilities.rst:1052, 1207; traceability.rst:1865, 1931, 1949, 2413; domain-model.rst:1804, 2639, 2678, 2717; inference-qualification-analysis.rst:1934, 2019-2025. Propuesta: sustituir por :doc: al documento integrado de cada frente (multimedia-playback, voiceblueprintpro, speech-processing, linked-device-execution, model-residency-and-memory).
- Observación no auditada: off-grid §8, fila OpenCL, columna 6 «I (… ``utils/acceleration.ts:6-11``)» tiene el mismo patrón que T-01 (comentario de la aplicación); revisar.

## Limitaciones
- No se ejecutó ningún experimento de nuevo: los JSON transcriben archivos de /tmp con SHA-256 registrados; el generador (/tmp/corr-scripts/gen/*.py) aserta que cada SHA citado aparece en el registro.
- La revisión de llama.cpp de las libggml-htp de OGAM sigue sin determinar (T-01).
- Métricas: 26 hallazgos de auditoría; 21 aplicados (T-01..T-11, S-01..S-06, S-10 documentos, S-12, S-13, S-14), 5 entregados como propuesta (S-07, S-08, S-09, S-11, S-15) + S-10 matriz; 0 incorrectos; 2 con matiz (S-03, T-09); 1 hallazgo nuevo (cifra E4); 1 residuo propuesto (S-01 sin código) y 1 observación (OpenCL).
