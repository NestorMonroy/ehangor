# Hallazgos — agente coverage (ehangor 1.4.2, ola 2; Partes XVII y XVIII, §92–§99; correcciones de la ola 1)

Worktree: /tmp/w142-coverage (rama ws/coverage desde research/model-resources-and-native-integration = f797d18).
Autoridad exclusiva en esta ola: on-device-inference-analysis.rst, local-ai-applications-analysis.rst,
voiceblueprintpro-analysis.rst.

## Progreso
- [x] hito 0: contexto (common.md, research.md, instrucción §1–§6, §15–§16, §92–§99, §145, §153, §158, §161–§162, §175).
- [x] hito 1: lectura de propuestas §97 y PROPUESTAS INTEGRABLES de ogam-resources, model-acquisition, smolchat-native,
  linked-devices, retrieval, ogam-platform, product-platform; documentos integrados (residencia §12, adquisición §9.2,
  búsqueda §10–§11, SmolChat §9, §15–§17, OGAM §6–§7, §14, ejecución vinculada §2.6, §12.3, multiplataforma §16).
- [x] hito 2: verificación propia del código de ehangor (f797d18) — ver abajo.
- [x] hito 3: matriz §97 y reconsideración §96 en on-device §19 (19.1–19.7), puntero en §12.5 y §13.6, INF-29..INF-33 en §15, cabecera ampliada.
- [x] hito 4: Parte XVII en local-ai §14 (14.1–14.6); decisión de ubicación justificada en §14.1.
- [x] hito 5: correcciones aplicadas (local-ai §3, §4.1, §6, §8, §9, §10 H-03 y H-12, §11; VBP §10.3; on-device §12.5, §13.6).
- [x] hito 6: gates 7/7 PASSED (vista regenerada SOLO en el árbol y restaurada); 4 commits.

## Verificación propia de ehangor (f797d18; Inspeccionado salvo indicación)
- JobKind solo EXPANSION, DOWNLOAD (ehangor/jobs/job_kind.py:6-10).
- JobStatus 7 estados (job_status.py:6-15); ALLOWED_TRANSITIONS (job_lifecycle.py:5-22).
- FailureReason 9 valores sin recurso/memoria/modelo/licencia/integridad (failure_reason.py:6-17).
- Job.retry conserva formato y parciales, attempt_count+1 (job.py:111-123); RETRIABLE_STATUSES FAILED/CANCELLED (job.py:25).
- owner_token (job.py:129-142); partial_directory (job.py:144-164); recover_from_interruption (job.py:230-246).
- RunQueue: _submit_pending_jobs un job por worker libre (run_queue.py:245-260); get_next_pending ORDER BY id
  (sqlite_job_store.py:128-134); _retry con descendientes (run_queue.py:206-218); _cancel PENDING→CANCELLED,
  RUNNING→CANCELLATION_REQUESTED + plazo (run_queue.py:220-243); terminación tras plazo (run_queue.py:174-192).
- Cancelación cooperativa SOLO en el siguiente publish (worker_loop.py:70-88: «la cancelación se ve en el siguiente avance
  de yt-dlp»): un job sin avance (operación larga sin eventos) solo se detiene terminando el árbol.
- RecoverInterruptedJobs (recover_interrupted_jobs.py:29-50).
- ProcessWorkerPool: spawn, worker_count procesos persistentes, max_jobs_per_worker (process_worker_pool.py:80-115, 312-327);
  terminate_worker_running (147-162); _replace_crashed_workers → WORKER_CRASHED (340-365).
- MediaSource creada una vez por worker (worker_loop.py:122): estado en proceso persiste entre jobs.
- acquire_ffmpeg: verify_build lista exacta + SHA-256 (scripts/acquire_ffmpeg.py:123-146); download sin reanudación
  (149-159); install_build staging + rename (182-202); acquire (205-228).
- Pruebas con aserciones leídas: test_job_without_progress_is_terminated_with_its_child_after_the_grace_period
  (tests/job_queue/test_cancellation_with_real_workers.py:166); test_real_download_stops_at_its_next_progress...
  (:136, seconds_to_stop<5, parcial conservado); test_worker_is_recycled_after_max_jobs_per_worker
  (tests/workers/test_process_worker_pool.py:413); test_jobs_are_submitted_as_running_only_to_idle_workers_oldest_first
  (tests/job_queue/test_run_queue.py:170); test_retried_failed_job_runs_again_as_a_new_attempt
  (tests/job_queue/test_run_queue_job_requests.py:168); test_interrupted_jobs_are_requeued_or_cancelled
  (tests/job_queue/test_recover_interrupted_jobs.py:48); test_download_interrupted_for_real_resumes_from_its_partial_file
  (tests/job_queue/test_real_interruption_recovery.py:112); tests/scripts/test_acquire_ffmpeg.py (17 pruebas, :107-347).
  No ejecutadas individualmente (solo dentro del gate tests).
- BR-46 «disponibilidad de recursos (workers, espacio, red)», sin implementar (business-rules.rst:264-268).
- Diseño §18.4 (03-target-architecture-and-evolution.rst:4809-4843): recursos diferenciados incl. «sesiones de inferencia y
  modelos cargados»; cancelación en pasos; «No se impone un modelo por worker ni un único runtime compartido» (hipótesis).

## Contradicciones detectadas
- C1 (entre agentes ola 1): ogam-resources propone para §12.5 EXTENDS_EXISTING; smolchat-native propone conservar
  ALREADY_COVERED «para la necesidad» + ampliación. Resuelto en on-device §19.2 (ver allí).
- C2 (en documento integrado, no mío): linked-device-execution-analysis §2.6 atribuye a OGAM un «servidor local» de la 1.4.1
  (``localApiServer``); en /tmp/ctx141/findings/ai-apps.md:55 ese hallazgo está en la sección de PocketPal (25b1c1c) y
  /tmp/ref141/pocketpal-ai/src/services/localApiServer/ existe; ``git grep -i localApiServer`` en OGAM 25ed01f: sin resultados.
  → propuesta de corrección al responsable de ese documento (abajo).
- C3: SmolChat «CPU ARM (dotprod, i8mm, SVE)» (local-ai §4.1) vs SC-VAR-01 (solo JNI). Corregido en local-ai.
- C4: OGAM licencia «MIT, reutilizable con atribución» (local-ai §11) vs paquetes @offgrid/* AGPL-3.0-only
  (package-lock.json: 12 entradas "license": "AGPL-3.0-only", verificado). Corregido en local-ai.

## Hito 3 — Matriz §97 (on-device-inference-analysis.rst §19)
Resultado (cobertura §98 / disposición §162):
- Cubiertas (4): Job Management (ALREADY_COVERED; EXTENDS_EXISTING en JobKind/FailureReason), Queue Management (ALREADY_COVERED),
  Retry (ALREADY_COVERED), Job Recovery (ALREADY_COVERED; EXTENDS_EXISTING por segmento/INF-20).
- Parciales (8): Resource Admission, Memory Budget, Model Management, Model Eviction, Native Context Lifecycle, Runtime Selection,
  Backend Selection, Model Artifact Group (este NEW_CANDIDATE como concepto DC-18; patrón existente verify_build).
- No cubiertas (3): Model Residency, Native Operation Serialization, Model Fallback (EXTENDS_EXISTING).
- Diferidas (3): Co-residency, Execution Target Selection (Q13), Embedding Index Lifecycle.
- No aplicable (1): Model Pinning.
- §162 en §19.2: §12.5 ALREADY_COVERED → EXTENDS_EXISTING (parcial: conserva ALREADY_COVERED para admisión como concepto,
  cancelación en pasos, aislamiento por proceso, cola única). §13.6/INF-26 y §12.4/INF-23 revisadas sin cambio.
- Hallazgos nuevos propios: INF-30 (cancelación cooperativa solo en publish; worker_loop.py:70-88), INF-31 (workers persistentes,
  worker_loop.py:122), INF-29, INF-32, INF-33. Contradicción C1 resuelta dividiendo la frase.

## Hito 4 — Parte XVII (local-ai-applications-analysis.rst §14)
- Ubicación: local-ai (autoridad de comparación entre referencias, contiene las filas OGAM/SmolChat corregidas); on-device
  conserva la cobertura de ehangor (§19). Sin documento paralelo.
- §92: 12 referencias: 6 verificadas (VBP, Electron Cash, VLC/mpv, FFmpeg, PocketPal, SmolChat), 1 con restricción (OGAM),
  4 parciales/precisadas (Gallery, MNN, Moonshine, Device Rules), 1 verificada en método (XeBench). FFmpeg: dependencia, no solo
  referencia. Device Rules: clasificación, no cualificación.
- §93: 12 dimensiones: 6 verificadas, 3 precisadas (construcción, vectorización, licencia), 3 «investigar» resueltas:
  SmolChat sin residencia ni presupuesto; OGAM núcleo público sin servidor de inferencia en el teléfono
  (git grep -i localApiServer vacío en 25ed01f; HTTP local solo LocalDreamModule.kt:30-31 localhost:18081 y sync/BlobServer.kt;
  pro Restringido). 8 dimensiones añadidas.
- §94–§95: citados (multiplatform §16.5, §16.6), no duplicados.

## Hito 5 — Correcciones aplicadas (§162 en local-ai §14.4)
- linked-devices P7 (SmolChat modalidad) — aplicada en §4.1, §8.
- smolchat-native (SC-VAR-01) — aplicada en §4.1, §6, §8; VBP §10.3 NativeMp3Bridge (verificado mp3.c:5,14,21,24;
  PhoneAudioExport.kt:10; sin RegisterNatives/JNI_OnLoad; sin package com.voiceblueprint.mobile; CMakeLists sin alias/--defsym).
- ogam-platform (12 paquetes; AGPL; Hexagon OC utils/acceleration.ts:5-18) — aplicada en §3, §9, §11.
- model-acquisition (MA-04, MA-07, MA-10; R-53) — aplicada en §10 H-03.
- retrieval (SR-02, SR-03, SR-08) — aplicada en §6 y H-12.
- ogam-resources / smolchat-native sobre §12.5 — resuelta en on-device §19.2.
- Referencias por ruta literal: ninguna en mis tres documentos (solo un JSON de evidencia). Encontradas en otros: ver P5.

## Commits (rama ws/coverage, sin push)
- 3281185 Reconsider resource coverage with a matrix (on-device, +486/-2)
- 5fc69de Correct local AI apps analysis with new evidence (local-ai, correcciones)
- d1cd413 Add the integral reference comparison (local-ai §14)
- 68e2354 Extend the VoiceBlueprintPro JNI discrepancy (VBP §10.3)
git diff --name-only f797d18..HEAD: solo los tres documentos asignados.

## Gates
- run_checks con la vista document-disposition.rst regenerada SOLO en el árbol: 7/7 PASSED (tests 1142 passed, 16 deselected);
  log /tmp/exp142-coverage-gates2.log. Sin regenerar: docs FAILED solo por «view out of date» (recuentos de enlaces entrantes).
- Sobre HEAD limpio: sphinx -E -W rc 0; check_links 0 rotos; disposition: «view out of date» (esperado; coordinación regenera).
- Diff de la vista: /tmp/exp142-coverage-view.diff (14 recuentos de enlaces entrantes).

# PROPUESTAS INTEGRABLES (no aplicadas en mis commits)

## P1. Disposición documental e índice
- Ningún documento nuevo: sin fila CSV ni entrada de índice. Filas existentes de on-device-inference-analysis,
  local-ai-applications-analysis y voiceblueprintpro-analysis siguen PRESERVE; si la coordinación anota la versión:
  «ampliado en 1.4.2 (Parte XVIII §19 / Parte XVII §14 / §10.3)».
- Regenerar document-disposition.rst UNA vez tras integrar (cambian recuentos de enlaces entrantes; diff de referencia
  /tmp/exp142-coverage-view.diff, sobre f797d18).

## P2. Al agente de decisiones / registro de riesgos (risk-list.rst; numeración de la coordinación)
- Ampliar R-33 (tratamiento): «La cancelación cooperativa de ehangor solo se observa en el siguiente evento publicado
  (worker_loop.py:70-88); una operación nativa que no publica solo se detiene terminando el proceso. En una biblioteca integrada
  en un proceso que no termina por job, cancelar el job no libera el contexto (on-device §19.5, INF-30)».
- Ampliar R-39: «Un worker persistente que cargue un modelo lo conserva entre jobs sin que la cola lo sepa; con worker_count > 1,
  una copia por worker (INF-31; coincide con RC-RES-3 de ogam-resources: integrar como uno)».
- Riesgo candidato (o ampliación de R-38/R-42): «Sustitución silenciosa de modelo» (SmolChat OpenAIServerManager.kt:557-567)
  frente a sustitución avisada (OGAM whisperService.ts:703-731): sin regla en ehangor (Model Fallback, No cubierta).
- Decisión candidata para el Responsable (no urgente, 1.5.0): ¿dónde vive un runtime de inferencia en escritorio
  (worker del pool, proceso propio por operación, proceso persistente)? Condiciona Model Residency, Native Context Lifecycle y
  la reutilización de runtimes del diseño §18.4. Alternativas y evidencia: on-device §19.5–§19.6. No se recomienda ahora.

## P3. Diseño §18.4 y BR-46 (reconciliación 1.5.0; solo señalar)
- BR-46: «disponibilidad de recursos (workers, espacio, red)» no incluye memoria ni modelos cargados (on-device §19.5 Resource
  Admission). Diseño §18.4: asignar (no implementar) los contratos diferenciados de §19.6 a la admisión y al adaptador del runtime.

## P4. Inventario de referencias (reference-inventory.rst, campos §14)
- On-device: «Investigaciones» de OGAM y SmolChat: añadir «matriz diferencial de cobertura (on-device §19, 1.4.2)».
- PocketPal AI: añadir hallazgo «servidor local OpenAI-compatible (src/services/localApiServer/, 25b1c1c) es de PocketPal,
  no de OGAM» (ver P5).
- Off Grid AI: «Servidor de inferencia en el teléfono: no encontrado en el núcleo público 25ed01f; pro Restringido»
  (local-ai §14.3).
- FFmpeg: precisar en Aplicabilidad «dependencia gestionada (ADR-0038/0039), además de referencia» (local-ai §14.2).

## P5. A otros responsables de documentos integrados (no son míos)
- linked-device-execution-analysis.rst §2.6, última frase: «La 1.4.1 ya registró el servidor local de OGAM con clave y límites de
  conexiones (/tmp/ctx141/findings/ai-apps.md, hallazgo sobre localApiServer)» → el hallazgo está en la sección PocketPal
  (25b1c1c) de ai-apps.md (l.42-58, l.55); /tmp/ref141/pocketpal-ai/src/services/localApiServer/ existe; en OGAM 25ed01f
  git grep -i localApiServer sin resultados. Texto propuesto: «La 1.4.1 registró un servidor local con clave y límites de
  conexiones en PocketPal AI (localApiServer), no en OGAM; en el núcleo público de OGAM 25ed01f no se encontró servidor de
  inferencia (aplicaciones de IA local, §14.3)». CONFLICT factual menor.
- smolchat-android-analysis.rst l.619: ruta literal ``doc/knowledge-base/research/model-residency-and-memory-analysis.rst`` →
  :doc:`residencia de modelos y memoria </knowledge-base/research/model-residency-and-memory-analysis>` (ambos ya integrados).
- inference-qualification-analysis.rst l.2017: ruta literal a speech-processing-analysis.rst (no integrado todavía): convertir
  a :doc: cuando se integre el documento del agente speech.

## P6. Capacidades / modelo conceptual (sin cambio de población)
- Model Artifact Group: NEW_CANDIDATE como precisión de DC-18 (coincide con model-acquisition MA-07/MA-08); no crear concepto
  aquí.

## Métricas (§175)
- Responsabilidades investigadas 19; cubiertas 4; parciales 8; no cubiertas 3; diferidas 3; no aplicables 1.
- Disposiciones reconsideradas 3 (§12.5 cambiada a EXTENDS_EXISTING; §13.6/INF-26 y §12.4/INF-23 confirmadas).
- Contradicciones 4: C1 (ogam-resources vs smolchat-native, resuelta); «serialización la impone el runtime» (1.4.1) vs evidencia
  (resuelta); C2 localApiServer (propuesta P5); C3/C4 correcciones en local-ai.
- Alternativas preparadas: 0 nuevas (no se diseñan componentes); 1 decisión candidata señalada (P2).
- Hallazgos nuevos propios: INF-29..INF-33; 3 «investigar» de §93 resueltos. Reutilizados: propuestas §97 de 6 agentes
  (verificadas las afirmaciones sobre ehangor). No verificados: política @offgrid/models y pro (Restringido).
- Diferencias con 1.4.1: de lista de mecanismos (§12.5) a contratos por responsabilidad; 5 responsabilidades separadas
  (residencia, expulsión, presupuesto, contexto nativo, serialización); conclusión sin segunda cola se mantiene.

## Limitaciones
- Nada ejecutado salvo gates; pruebas de ehangor identificadas por aserción, no ejecutadas por separado.
- OGAM: @offgrid/* y pro privados. Moonshine: solo como dependencia de SmolChat (campaña speech no integrada).

## Para memoria (no escrito)
- Nada nuevo sobre el usuario.
