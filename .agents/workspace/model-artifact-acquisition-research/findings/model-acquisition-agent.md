# Hallazgos — agente model-acquisition (ehangor 1.4.2, Parte VIII §47–§51, §83–§84)

Worktree: /tmp/w142-model-acquisition (rama ws/model-acquisition desde research/model-resources-and-native-integration = 3a96c90).
Producto previsto: doc/knowledge-base/research/model-artifact-acquisition-analysis.rst

## Referencias
- OGAM /tmp/ref141/OGAM commit 25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90 (árbol 4a7b299e...), 2026-11-28; submódulo `pro` NO poblado (mobile-pro privado).
- Historial: /tmp/ref142/ogam-history (clon bare --filter=tree:0, 3.7 MB, solo commits; 7488 commits). Justificación: fechar los problemas y correcciones del §47. No modifica /tmp/ref141.
- SmolChat /tmp/ref141/SmolChat-Android af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3 (pendiente).

## Hito 1 — §47 evolución (OGAM)
Documentos: docs/DOWNLOAD_ARCHITECTURE_V2.md (687 l., contrato de reescritura), docs/DOWNLOAD_ARCHITECTURE_V3.md (261 l., "estado actual en rama final-download-refactor", merge PR #322 2c40578 2026-04-27), docs/design/MODEL_DOWNLOAD_SERVICE.md (86 l., "Status: PROPOSED", commit 788eeea 2026-06-29; servicio 8382c91 2026-06-30).
- V2 l.9-25: dos refactors fallidos (download-refactor-attempt: dos fuentes de verdad; download-refactor-3: 2 tablas + polling 1 s). Declarado.
- V2 l.60-74: elimina `retrying`/`waiting_for_network`. CONTRADICCIÓN con código: storeStatus.ts:25-30 y DownloadManagerModule.kt (BLOCKED→WAITING_FOR_NETWORK) siguen. V3 l.142 las lista. V2 = intención, V3 = estado posterior.
- V2 l.38-40,179-181: mmproj fallido falla todo; V3 l.252-259: mmproj fallido registra solo texto + "Repair Vision". Código: textProvider.retry reintenta mmproj (l.179-183), visionRepair. V3 vigente.
- MDS l.15-30 tabla de 6 caminos y 5 modos de fallo nativos. Estado en HEAD (Inspeccionado):
  1 iOS huérfanos → failed: PERSISTE (ios/DownloadManagerModule.swift:764-781) pero mitigado: sesión URLSession background con traspaso (l.358-370, 387, 452) y reconcile iOS de texto re-encola (textProvider.ts:242-267); imagen/STT → failed "Tap retry" (imageProvider.ts:186-196, sttProvider.ts:146-156).
  2 progreso ligado a pantalla: CORREGIDO en JS (stopBackgroundDownloadPolling sin llamadores; c4b1430 2026-03-15 "stop polling kill on Download Manager unmount"); iOS sigue dependiendo de timer 1.5 s (l.1207-1218).
  3 evento perdido sin listener: MITIGADO (stopObserving no pone hasListeners=false l.314-320; listeners en constructor de backgroundDownloadService.ts:64-69; estado persistido + hydrate); la guarda `guard hasListeners` sigue (l.1244, 1431, 1612).
  4 error multi-archivo no cascada: CORREGIDO (handleError cancela hermanas y marca failed l.1593-1606).
  5 parciales huérfanos al cancelar iOS: cancelDownload no borra archivos (l.1036-1063) → PERSISTE en lo inspeccionado (UNVERIFIED si URLSession limpia temp). Android borra parcial en CANCELLED (WorkerDownload.kt:310-313).
- App.tsx:279-286: modelDownloadService.reconcile() NO se llama ("two writers"); d7a50b1 2026-06-30 revirtió 5accce5. => el "single owner" es agregador de lista/control; la recuperación sigue en hydrateDownloadStore + reattachTextDownloadRecovery + restoreQueuedDownloads. Hallazgo nuevo.
- Etapas MDS: 1 hecha (agregador); 2 parcial (multi-file imagen sigue `image-multi:` sintético no reanudable, imageProvider.ts:15-16,49,80); 3 parcial (STT resumable:false); 4 TTS en pro (no verificable); 5 parcial.

## Hito 2 — §48 ModelDownloadService
- types.ts:19 tipos text|image|video|stt|tts|embedding; registerProviders.ts:16-20 registra text,image,stt,embedding; tts y video "viven en pro" (l.2-3) → UNVERIFIED (submódulo vacío). Proveedor adicional: embedding (no listado en §48? sí listado). video es adicional.
- Capacidades como datos (types.ts:56-64), service refusa op sin capacidad (index.ts:221-224).
- Identidad: uniformId.ts `${type}:${canonical}`; texto = modelKey repo/file; queuedUniformId (l.52-56). Sin revisión en la identidad.
- Cola: backgroundDownloadService MAX_CONCURRENT_DOWNLOADS=3 FIFO persistida (l.28, 86-104), sidecar no cuenta (l.80-85).
- Nativo Android WorkerDownload: Range sin If-Range/ETag (l.150-155), 200 tras parcial borra y reinicia (l.193-195), 416 borra y falla, reintentos transitorios ≤5 (l.125), FGS dataSync, disco previo StatFs (l.108-116), allowlist hosts HF (l.405-416; DownloadManagerModule.kt:69).
- **SHA-256 solo si el tamaño difiere >0,1 %** (WorkerDownload.kt:254-276): con tamaño correcto no se calcula hash aunque exista expectedSha256. iOS: sin SHA en DownloadManagerModule.swift. skipSizeValidation para curados offgrid/* "URL fijada a commit" (l.249-253).
- Matriz por proveedor: ver documento.
- Pruebas: DownloadManagerModuleTest.kt (hosts, workName, enum, constantes, computeFileSha256 con vectores conocidos, calculateTotalBytes, FGS dataSync, downloadsDir, isInsideAny). failedStatusIsUsedForAllTransientErrors solo compara enums (no prueba comportamiento) y su comentario contradice el código (isRetryable → Result.retry). DownloadCompleteBroadcastReceiverTest.kt: receptor del DownloadManager del sistema (SharedPreferences); NINGÚN productor actual encola en DownloadManager del sistema (grep sin DownloadManager.Request) → prueba de código residual; receptor exported=true en manifiesto l.137-143.

## Hito 3 — §49 grupos de artefactos (OGAM, Inspeccionado)
- Texto visión GGUF+mmproj: dos filas nativas enlazadas por mmProjDownloadId (DownloadEntity), sidecar sin slot (backgroundDownloadService.ts:80-85). Pertenencia del proyector por stem de nombre (mmproj.ts, regla en @offgrid/models UNVERIFIED). mmproj fallido → modelo registrado solo texto + reparación (V3 l.252-259) => degradación declarada, no "disponible completo". Copia de mmproj por cuantización (V2 l.183-193).
- GGUF dividido: parts con sha256 opcional (types/index.ts:63; textProvider weightsFrom l.52-55).
- Qwen3-ASR (ASR): primary+mmproj de catálogo @offgrid/models con sha256 opcional; descarga secuencial proyector→pesos (whisperModelDownloads.ts:23-36, 184-191); "descargado" = ambos existen (whisperModelFiles.ts:41-44) o ≥10 MB (l.59-80). Sin hash en disponibilidad. Archivo existente con exactSize se salta sin verificar (whisperModelDownloads.ts:185-188).
- Whisper: tamaño de catálogo redondeado → skipSizeValidation:true (l.226-227) → con la regla nativa (SHA solo si tamaño difiere) NO hay verificación de contenido.
- Imagen multi-archivo: validateMultifileComplete (imageModelIntegrity.ts:200-216) tamaño exacto y sha256 si presentes; reutilización de parte solo si sha256+tamaño (imageDownloadActions.ts:191-199). MNN/QNN zip: checkImageModelFiles reglas por backend (archivos base, unet, pares .mnn/.mnn.weight). CoreML: "directorio no vacío" (l.51-53) + tokenizer merges.txt/vocab.json desde resolve/main sin fijar ni verificar, fallo solo warn (utils/coreMLModelUtils.ts:31-48) → miembro del grupo cuyo fallo no falla el grupo.
- Embedding: RNFS .part + tamaño exacto + sha256 si presente + move (rag/embedding.ts:140-182); no reanudable; modelos recomendados con revisión de 40 hex y sha256 (huggingFaceModelBrowser.ts:372-389).
- MTP head: sidecar (mtpHeadDownload.ts) vía performSidecarDownload.
- Engine Packs (runtime): manifiesto firmado ed25519 con clave fijada, sha256 de zip y de cada archivo, hosts permitidos, prueba en el siguiente arranque y rechazo/fallback (enginePacks/manifest.ts:1-80, index.ts:14-30,131-155); descarga RNFS.downloadFile (no reanudable, fuera de la cola). Solo Android.
- Bundled model (Play AI packs / Apple Background Assets): 4a79d99/abd6c19 2026-11-19: build obtiene cada archivo de su fila de catálogo, comprueba sha256 y empaqueta la licencia. third_party/README.md: licencia LFM fijada a commit b36554cf.
- Otros caminos de descarga fuera del servicio: RNFS.downloadFile en coreMLModelUtils, rag/embedding, enginePacks, remoteImageGeneration; executorch BareResourceFetcher (contentSafety/imageSafety.ts:60).

## Hito 4 — §51 artefactos en Git (OGAM)
- android/app/src/main/assets: ggml-hexagon 5 .so (v73,v75,v79,v81,v85) 5 181 000 B; qnnlibs 23 .so 149 763 264 B (libQnnHtp*, Skel/Stub v68–v81, libQnnSystem, libstable_diffusion_core 11 459 208 B); models 47 623 496 B (MiniLM 25 008 064 B; nsfw 22 615 432 B); index.android.bundle 1 751 382 B (JS generado). jniLibs/arm64-v8a/libstable_diffusion_core.so también. ios/ copias idénticas (mismo blob) de MiniLM y nsfw. Sin LFS (solo releases/*.apk). Pack del clon superficial 345 MiB.
- SHA-256 calculados (Ejecutado): MiniLM 263215c3…c2f8ed = second-state/All-MiniLM-L6-v2-Embedding-GGUF, revisión 544f204f2eaa2d71361ffc74d6df7170285b286a, apache-2.0 (verificado contra API HF 2026-11-29). Repo no registra procedencia ni hash del archivo. nsfw 53d0be62…07adf1e: Marqo/nsfw-image-detection-384 Apache-2.0 exportado a ExecuTorch con scripts/content-safety/export_nsfw_classifier.py (README; c634352 2026-11-23); reproducible declarado, sin hash fijado.
- QNN: commit 8b8c87d 2026-02-04 "local-dream native module with binary and QNN libraries"; LocalDreamModule.kt:253-264 copia assets/qnnlibs al almacenamiento. Licencia NO declarada en el repo (Qualcomm AI Engine Direct: propietaria, inferencia no verificada). Hexagon htp: 10e8fd4 2026-09-18 "update llama.rn and Hexagon libraries"; docs/GPU-ACCELERATION-INVESTIGATION.md:302-306 lista v69 que ya no existe (deriva documental).
- Contraste interno: scripts/video/build-hexagon.sh construye las .so de vídeo fuera de Git con SDK fijado por versión y SHA-256 (l.5-6, 41-48) y elimina archivo malo antes de reanudar con curl -C -. => OGAM mismo usa ambas estrategias.
- build.gradle:162-164 noCompress 'gguf','pte'; EmbeddingModelAssetTest.kt comprueba existencia, >1 MB y magia GGUF (no hash).

## Hito 5 — SmolChat §83–§84 (af1ad0a, Inspeccionado)
- hf-model-hub-api (Apache-2.0, ktor): HFEndpoints.kt:28 tree fijo `tree/main`; HFModelTree.HFModelFile(type, oid, size, path) sin campo lfs → sha256 de LFS descartado; HFModelInfo (id, author, private, disabled, tags, downloads, likes, lastModified, createdAt) sin licencia/cardData/sha de revisión; HFModelSearch: filtro "gguf,conversational" (HFModelsAPI.kt), paginación por cabecera Link con estado en instancia; `?: return emptyList()` sin Link (HFModelSearch.kt l.~70) descarta página única/última; HFModels.getSearch() crea instancia nueva por llamada y el PagingSource ignora pageNumber → cada load pide la primera página (inferencia del investigador sobre comportamiento). Pruebas HFModelTests.kt: red real (integración), aserciones mínimas (no vacío, ≤5).
- Selección: ViewModel filtra tree por sufijo "gguf" (DownloadModelsViewModel.kt:200); sin distinguir mmproj/partes.
- Descarga: DownloadService (manage_asr/DownloadService.kt) con Ketch 2.0.5 (app/build.gradle.kts:141; reanudación/pausa DECLARADAS por la biblioteca, NO inspeccionadas); FAILED con progress==100 → onSuccess (l.70-71); hasta 5 retry (l.72-74). URL resolve/main (ViewHFModelScreen.kt:188; PopularModelsList.kt:86-106; ASRModels.kt). Texto de UI obsoleto ("Downloads folder", l.183-184).
- Registro: en callback en proceso (corrutina de observación) → GGUFReader.load (ctx, chat template) → appDB.addModel(name, url="", path…) (DownloadModelsViewModel.kt:91-107; AppDB.kt:195-206). URL no se guarda. Sin transacción; si el proceso muere tras completar, no hay registro (inferencia).
- ModelsDB.kt LLMModel(id autoinc, name, url, path, contextSize, chatTemplate); sin hash, revisión, tamaño, licencia.
- llm/ModelsRepository.kt: init borra filas cuyo archivo no existe; checkIfModelsDownloaded = existe algún .gguf en filesDir; isSpeech2TextModelDownloaded = existe directorio. services/ModelsRepository.kt duplicado sin uso (ningún import).
- ASR Moonshine: zip desde resolve/main; unzipModel (ManageASRViewModel.kt:143-164): `continue` sin avanzar en __MACOSX (bucle infinito si aparece), sin protección zip-slip, Files.copy sin REPLACE_EXISTING, extracción en destino final; "descargado" = directorio existe → parcial = disponible.
- Verificación: no hay SHA-256, ni revisión fijada, ni transacción de instalación, ni identidad de conjunto, ni recuperación tras reinicio propia (solo la que dé Ketch, no verificada). Changelog l.3: abandonó DownloadManager del sistema.

## Hito 6 — §50 ehangor (3a96c90, Inspeccionado)
- Líneas de la 1.4.1 para scripts/acquire_ffmpeg.py siguen válidas (sha256_of 107, verify_build 123-146, download 149-159 sin reanudación, install_build 182-202).
- Job.retry conserva carpeta de parciales (job.py:107-123); partial_directory con owner token (job.py:144-164; partial_files.py; ADR-0030); recover_from_interruption (230-246); JobKind EXPANSION/DOWNLOAD; FailureReason sin integridad/licencia/espacio.
- Conclusión MA-11: sin diferencia contractual para segunda cola; diferencias = identidad, fuente de integridad, completitud de conjunto, registro con procedencia/licencia. Dependencia entre trabajos (operación necesita modelo ausente) = pregunta DEFERRED.
- Documento escrito: doc/knowledge-base/research/model-artifact-acquisition-analysis.rst (MA-01..MA-11).

## Contradicciones / correcciones registradas
- V2 vs V3 vs código (MA-01).
- Comentario de prueba failedStatusIsUsedForAllTransientErrors contradice WorkerDownload (MA-05).
- docs/GPU-ACCELERATION-INVESTIGATION.md lista libggml-htp-v69.so inexistente.
- SmolChat ViewHFModelScreen.kt:183-184 texto obsoleto.
- Inventario 1.4.1 dice para OGAM «paquetes @offgrid/rag, @offgrid/speech … fuera»: en realidad son 12 paquetes @offgrid/* (package.json:44-55), incluido @offgrid/models (catálogo).
- Ninguna contradicción con disposiciones previas de ehangor: INF-20 y R-53 corroborados; §13.6 (sin segunda cola) corroborado.

## Hipótesis / pendientes
- Reanudación Range sin validador ante recurso cambiado: inferencia; experimento con servidor local sin pesos posible si se autoriza.
- Licencia QNN no verificada. Ketch no inspeccionado. pro y @offgrid/* no disponibles.

## Métricas
- Hallazgos nuevos: 10 (MA-01..MA-10). Reutilizados/corroborados: 3 (R-53, INF-20, §13.6/MA-11). No verificados: 4 áreas (proveedores tts/video, @offgrid/models, Ketch, licencia QNN). No aplicables: 5 (artefactos en Git, DownloadManager del sistema, pertenencia por nombre, UI de descargas, V2 como evidencia).

## PROPUESTAS INTEGRABLES

### 1. Fila CSV para doc/engineering/document-disposition.csv
```
knowledge-base/research/model-artifact-acquisition-analysis.rst,"Conocimiento investigado sobre la adquisición de modelos y artefactos de ejecución en las referencias (descargas de OGAM y su evolución, ModelDownloadService por proveedor, grupos de artefactos, artefactos versionados en Git, Hugging Face y registro en SmolChat, PocketPal como referencia) frente a los mecanismos existentes de ehangor, con evidencia, cobertura y disposición por hallazgo",Canónica,"Nuevo en la instrucción ehangor 1.4.2 (§47–§51, §83–§84): análisis estático del 2026-11-29; solo se ejecutó el cálculo de SHA-256 de artefactos versionados de OGAM",PRESERVE,doc/knowledge-base/research/model-artifact-acquisition-analysis.rst,NONE,"Investigación especializada (1.4.2, Parte VIII): amplía el análisis de inferencia local §11 y §13.6 y el de aplicaciones de IA local sin duplicarlos; las propuestas para riesgos, inventario y matriz §97 quedan en el registro de hallazgos del agente","Referencias externas en `/tmp/ref141` y `/tmp/ref142` no persistentes: la evidencia queda en rutas, líneas y commits; submódulo `pro` y paquetes `@offgrid/*` no disponibles",Construcción con `-W`; enlaces del verificador
```

### 2. Entrada de índice (doc/knowledge-base/index.rst)
- En la celda de ``research/`` (línea ~30), tras «Inferencia local: modelos, runtimes y ejecución»: 
  `` :doc:`Adquisición de modelos y artefactos de ejecución </knowledge-base/research/model-artifact-acquisition-analysis>`, ``
- En el toctree, tras `research/on-device-inference-analysis`:
  `   research/model-artifact-acquisition-analysis`

### 3. Inventario de referencias (reference-inventory.rst)
a) Tabla «campos 1 a 13», fila nueva tras Off Grid AI (o nota en su fila):
```
   * - **Off Grid AI (historial)**. off-grid-ai, OGAM, solo commits
     - ``https://github.com/off-grid-ai/OGAM``
     - ``/tmp/ref142/ogam-history``
     - ``main`` en ``25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90`` (7488 commits)
     - 2026-11-28 (último commit)
     - clon *bare* ``--filter=tree:0``, sin árboles ni contenidos; 3,7 MB
     - Solo mensajes y fechas de commit; sin código
     - MIT (la del repositorio)
```
b) Campo «Licencia» de Off Grid AI: sustituir «paquetes ``@offgrid/rag``, ``@offgrid/speech`` y extensiones Pro fuera del repositorio» por «doce paquetes ``@offgrid/*`` (``package.json:44-55``, entre ellos ``@offgrid/models``, catálogo) y submódulo ``pro`` (``mobile-pro``, privado) fuera del repositorio; bibliotecas QNN en ``android/app/src/main/assets/qnnlibs`` sin licencia declarada».
c) Tabla «campos 14 a 20», fila Off Grid AI:
   - Investigación existente: añadir `` :doc:`adquisición de modelos y artefactos </knowledge-base/research/model-artifact-acquisition-analysis>` ``
   - Hallazgos: añadir «MA-01 a MA-09»
   - Aplicabilidad: añadir «evolución de descargas; grupos de artefactos; artefactos en Git (no aplicable como estrategia)»
   - Restricciones: añadir «``pro`` y ``@offgrid/*`` no disponibles; 203 MB de binarios y modelos versionados»
   - Investigación pendiente: «Licencia QNN; proveedores TTS y vídeo; reanudación sin validador (experimento con servidor local)»
d) Fila SmolChat (campos 14 a 20):
   - Investigación existente: añadir el nuevo documento
   - Hallazgos: «MA-06, MA-10» (sustituye «Sin hallazgo propio (§6)» para la adquisición)
   - Aplicabilidad: «Contraejemplo de adquisición sin transacción»
   - Investigación pendiente: «Biblioteca Ketch 2.0.5 (reanudación declarada)»
e) PocketPal AI: añadir «R-53 corroborado en 1.4.2 (adquisición de modelos, §7)».

### 4. Riesgos (doc/project-management/risk-list.rst) — ampliar R-53 (no crear riesgo nuevo)
Fila de detalle (línea ~600), columna de descripción, añadir al final:
« Ampliado en la 1.4.2 (:doc:`adquisición de modelos y artefactos </knowledge-base/research/model-artifact-acquisition-analysis>`, MA-04, MA-07, MA-10): OGAM recibe y persiste el SHA-256 de LFS pero en Android solo lo calcula si el tamaño final difiere más de un 0,1 % (``WorkerDownload.kt:252-278``), no lo calcula en iOS y no verifica los modelos Whisper (tamaño redondeado con ``skipSizeValidation``); SmolChat descarta el SHA-256 del árbol de Hugging Face y descarga de ``main``. Además, la completitud de un modelo de varios archivos se decide por existencia o tamaño mínimo: un conjunto parcial o con un miembro dañado puede considerarse disponible.»
Fila resumida (línea ~155), columna de tratamiento: añadir « siempre, no solo ante tamaño discrepante; disponibilidad solo con todos los miembros obligatorios verificados (Model Artifact Group)».

### 5. Matriz diferencial §97 (autoridad de otro responsable) — filas propuestas
| Responsabilidad | Necesidad | Contrato esperado | Implementación existente | Evidencia | Pruebas | Cobertura | Restricciones | Disposición | Relación funcional | Trabajo futuro |
|---|---|---|---|---|---|---|---|---|---|---|
| Model Management | NEED-05, NEED-07 (CAP-AI-03) | UC-39: obtener, verificar, registrar con procedencia y licencia, eliminar | Ninguna para modelos; obtención verificada de ffmpeg (scripts/acquire_ffmpeg.py; ADR-0038/0039) | MA-04, MA-10, MA-11 | test de acquire_ffmpeg (existentes); ninguna de modelos | Parcialmente cubierta | INF-20: sin reanudación HTTP genérica | ALREADY_COVERED en orientación; EXTENDS_EXISTING | UC-39, UC-17, UC-26 | Reanudación con validador; SHA-256 siempre |
| Model Artifact Group | NEED-07 | Identidad del conjunto con miembros y rol; integridad individual y conjunta; parcial ≠ disponible; degradación declarada para miembros opcionales | verify_build (lista exacta de archivos) solo para la build multimedia | MA-07, MA-08; OGAM (seis criterios), Engine Packs (manifiesto firmado) | Ninguna | Requiere ampliación conceptual | Sin catálogo de modelos en ehangor | NEW_CANDIDATE | UC-39 pasos 2, 5, 6; DC-18 | Concepto candidato en la reconciliación conceptual |
| Retry | NEED-02 | Repetición controlada que conserva lo reutilizable | Job.retry (job.py:107-123); UC-07 | MA-11; OGAM cuatro casos de reintento | tests de jobs existentes | Cubierta | Caso «terminado y no instalado» no modelado | ALREADY_COVERED | UC-07 | — |
| Job Recovery | NEED-02 (CAP-AI-07) | Continuar tras cierre con un único escritor de estado | RecoverInterruptedJobs; UC-06 | MA-03 (OGAM: tres escritores, reconcile revertido) | tests de recuperación existentes | Cubierta (obtención); reanudación de modelos no cubierta | — | ALREADY_COVERED; EXTENDS_EXISTING (INF-20) | UC-06, UC-39 A3 | — |

### 6. Otras autoridades
- Ninguna modificación propuesta a UC-39, diseño §18.6, ADR-0038/0039/0040 (se preservan). INF-20 se mantiene; la reconciliación del texto de UC-39 paso 4 sigue diferida a la 1.5.0 como ya indica §18.6.

## Hito 7 — verificación y commit
- Commit 639a1ba «Analyze model and runtime artifact acquisition» en ws/model-acquisition (solo el .rst nuevo; `git show --stat HEAD`: 1 archivo, 931 líneas). Sin push.
- Gates (run_checks, 7/7 PASSED: format, lint, types, architecture, requirements, docs, tests 1142 passed) con las propuestas 1 y 2 aplicadas SOLO en el árbol de trabajo y la vista document-disposition.rst regenerada en el árbol; después restaurados con git checkout.
- Sobre el commit limpio, sphinx -W falla únicamente por `toc.not_included` del documento nuevo: esperado hasta que la coordinación integre la entrada de índice (propuesta 2) y la fila CSV + regeneración de la vista (propuesta 1).
