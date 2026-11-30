# Hallazgos vbp — VoiceBlueprintPro (ehangor 1.4.1, Parte V)

## Estado
- Worktree /tmp/w141-vbp, rama ws/vbp desde research/multimedia-and-local-inference (37c76d4).

## Identidad de la referencia (verificado 2026-11-29)
- Local: /tmp/VoiceBlueprintPro (no modificado). Remoto origin: https://github.com/DevTunaSoft/VoiceBlueprintPro
- HEAD main = e9a2a637d8710dfa7106c988c50be9525ce6d768 (2026-11-22 14:45 -0600, "Add recovery and developer handoff documentation")
- git ls-remote: refs/heads/main remoto = mismo commit -> no hace falta fetch; no se creó /tmp/ref141/VoiceBlueprintPro.
- Historial completo (no shallow): 89 commits, primero 3cd75d4 2026-11-08 "Initial commit"; 5b1a648 2026-11-09 separa de upstream.
- Ramas remotas abiertas: PR #1-#11 (dependabot, fixes, opencode).
- Licencia raíz AGPL-3.0-only (LICENSE, NOTICE); NOTICE: porciones derivadas de proyecto AGPL anterior; omnivoice/ Apache-2.0.
- Tamaño 154 MB.

## Persistencia (observación de código, e9a2a63)
- backend/core/db.py:40-343 _BASE_SCHEMA: voice_profiles (consent_*, kind clone/design, design_recipe), generation_history, dub_history (job_data JSON, content_hash, tracks), studio_projects (state_json), export_history, glossary_terms(project_id), jobs (type, project_id NULL, status, meta_json), job_events(seq), pronunciation_entries, call_sessions, remote_workers/remote_tasks/remote_task_attempts (comentario 219: legacy, sin código que los use: grep solo db.py y migraciones 0010/0011), cloud_sync_* (sin código; retirado en 5b1a648).
- backend/core/job_store.py: jobs pending->running->done/failed/cancelled; sweep_orphans_on_startup (170-188) marca failed los pending/running al arrancar; NO persiste el trabajo (docstring 7-8: "Phase 4.5 step-level resumability" no hecho); job_events cap 500.
- backend/core/job_queue.py: JobQueue en memoria, estados queued/running/done/failed/cancelled; cancel cooperativo (134-148); gpu_queue concurrencia 1 (208).
- backend/core/tasks.py: TaskManager en memoria + espejo en jobs/job_events; cancel = bandera; 'done' comprometido no se reporta como cancelado (149-158).
- backend/services/dub_pipeline.py: _dub_jobs dict en memoria (128) + dub_history.job_data (save_job 626, _persist_job 659 UPSERT). get_job 382 rehidrata desde SQLite. Revisiones: segments_rev / segments_write_rev (411-467) = contadores de concurrencia, NO historial de versiones. Tombstones _withdrawn_jobs (137-167). Caché por content_hash (find_cached_job 325) reutiliza vocals/no_vocals/scene_cuts de otro job.
- Identidades: dub job_id (8 hex de uuid4, dub_core.py:837) != task_id ("prep_<job_id>", 945).

## Transcripción
- Dos superficies: (a) /dub/transcribe/{job_id} (dub_core.py:2675) y /dub/transcribe-stream/{job_id} (1491): ASR sobre vocals_path o audio_path, segment_transcript, diarización pyannote o heurística, onset align, text_original por segmento, full_transcript; commit solo si segments_revision no cambió (start_rev). Reemplaza job["segments"] (no conserva transcripción anterior).
  (b) POST /transcribe (capture.py:52) sin job: language, model, mode, refine (LLM opcional -> refined_text aparte), diarize/num_speakers; tiempos None si el motor no los da (capture.py:32-40).
- Historial de transcripciones independientes: localStorage 'omni_transcriptions' (electron/src/shared/utils/transcriptionsStore.js:7-58), 200 entradas, campos id,text,language,duration_s,segments,timestamp,speakers?,refined_text?. SIN referencia al medio de origen. No está en SQLite.
- Registro ASR: asr_backend.py:2765-2777 (whisperx, faster-whisper, mlx-whisper, pytorch-whisper, nemo-parakeet, parakeet-mlx, moonshine, funasr, sherpa-onnx-asr, openai-compat-asr) + lazy faster-whisper-isolated, whisper-cpp (2722-2730).

## Traducción
- POST /dub/translate (dub_translate.py:458): provider (default env TRANSLATE_PROVIDER/google), nllb local, LLM (openai-compat) con quality fast|cinematic|autofit|agent, glossary manual + auto_glossary (cache en job["translation_context"][target], 389-425), reflect, dialect, condense (sugerencia plan.suggested_text, nunca aplicada automáticamente), duration plan fits/tight/impossible. Esquema schemas/requests.py:140-196.
- El endpoint NO persiste las traducciones en el servidor (solo el contexto). Las traducciones viven en el cliente: DubSegment.translations: Record<lang,text> + translate_errors por idioma (electron/.../dub/dub-session.ts:59-115), borrador localStorage 'voiceblueprint.dub.session.v1' (dub-draft.ts:5) y en studio_projects.state.dubSegments (project-format.ts:71-124).
- Servidor: tras renderizar un doblaje, segments_i18n[lang] (dub_generate.py:221-243) y text_original preservado (211).
=> Varias traducciones de una misma transcripción sin repetir ASR: sí, en el estado del editor (cliente) y por pista generada en el servidor; no como entidades con identidad/procedencia.

## Subtítulos
- Import SRT: POST /dub/import-srt/{job_id} (dub_core.py:292) reemplaza job["segments"]; parse_srt lenient (services/srt_parser.py:94), speaker_id relleno "Speaker 1"; captions de yt-dlp (/dub/use-downloaded-captions 500; parse_vtt_segments dub_pipeline.py:1398).
- Export: /dub/srt|vtt|ass/{job_id}?lang=&dual= (dub_export.py:1999,2050,2106); texto por pista segments_i18n; tiempos de fit (smart_fit/stretch_video) si aplica. Burn-in (dub_export.py:452-512, 866-871; karaoke ASS). Subtítulos blandos dentro del contenedor: no observado (grep -c:s/mov_text sin coincidencias en dub_export.py).
- VoiceStudio tenía /dub/validate-srt y /dub/from-srt (req-analysis §16.2); en VBP no existen (grep sin coincidencias).
- MP4 multipista: original (language=und, title=Original) + una pista por idioma con language=code (dub_export.py:1040-1060), disposition default.

## Voz
- Registro TTS tts_backend.py:3894-3904 + _LAZY_REGISTRY (indextts2, moss-tts-v15, dots-tts, omnivoice-subprocess, pockettts, confucius4-tts, audiocpp, audiocpp-dots, cosyvoice-gguf...) con licencias distintas (hints 3925-3945, ej. Breeze research/non-commercial).
- voice_profiles con consent_text/audio/recorded_at, consent_basis own_voice|speaker_permission (profiles.py:1242-1330). Gate efectivo solo en telefonía (services/telephony/calls.py:488). generation.py/dub_generate.py/speaker_clone.py: grep 'consent' sin coincidencias -> clonación en doblaje (speaker_clone.py desde vocals.wav) no condicionada a consentimiento registrado.
- Mobile Android PhoneDubStore.create exige consent=true (PhoneDub.kt require(consent...)).
- model_acceptance.py: aceptación de licencia por modelo con fingerprint de términos (no comercial), fail closed.

## Doblaje (flujo)
- ingest_pipeline (dub_pipeline.py:1456): download(yt-dlp)/upload -> extract -> hash SHA-256 del audio -> caché (reutiliza vocals/no_vocals/scene/thumb; NO segmentos) -> demucs (opcional; fallo = warning) -> scene -> thumb -> ready.
- transcribe (stream) -> edición en cliente -> /dub/translate (sin estado) -> /dub/generate/{job_id} (dub_generate.py:484) por idioma: TTS por segmento staged en dir privado (465-481, rmtree en finally), publicación atómica (1792-1863) dubbed_tracks[lang], segments_i18n, seg_hashes_by_lang, fit_plans; regen_only incremental (services/incremental.py: fingerprint de text,target_lang,profile_id,instruct,speed,direction,effect_preset).
- Render interrumpido: lo staged se borra -> se pierde el progreso del run (no hay dub_resume.py en VBP, a diferencia de VoiceStudio).
- Export mux (dub_export.py /dub/download).
- QC segunda pasada ASR (services/dub_qc.py) mide drift, no reemplaza texto.

## Longform
- services/longform_resume.py: manifiesto resume.json durable (plan + params) para audiobook/story; caché de capítulos por contenido. Único "checkpoint" durable del escritorio.

## Batch
- api/routers/batch.py: cola en memoria; retry reutiliza mismo job_id y borra output (rmtree) -> sin registro de intentos.

## Móvil (VBP-específico)
- mobile/contract/SPEC.md M2 (197-366): sherpa-onnx v1.13.8 (TTS/ASR), omnivoice.cpp 886fc07 (clone), llama.cpp b11716 (traducción); LocalEngine (synthesize, clone, design, transcribe, streamTranscribe, translate, cancelables); catálogo models.json con revision + sha256 + licencia; descarga reanudable por rangos; Run on: This phone / My computer.
- mobile/native/pins.json: pins con sha256 (AAR sherpa, xcframework llama).
- Android JNI: mobile/native/android/omni.cpp, llama.cpp, mp3.c; símbolos Java_com_voiceblueprint_mobile_local_* vs paquete Kotlin com.devtunasoft.voiceblueprint.mobile.local (LocalEngine.kt:1, 37-44); sin RegisterNatives (grep). Inferencia: enlace JNI estático no resolvería -> UNVERIFIED en dispositivo. Desde 3cd75d4.
- Android PhoneDub.kt: PhoneDubRequest (model pins SHA-256, sourceHash, consentAt) inmutable + PhoneDubCheckpoint atómico (nextFrame, segments con translations por idioma, renders con sha256/fingerprint, outputs). Modelo de recuperación más rico que el escritorio.
- iOS: VoiceBlueprintKit Package.swift sin dependencia de sherpa/llama; DubCheckpoint de iOS es seguimiento de trabajo en el equipo (AppModel.swift:102-126).
- DEVELOPMENT_STATUS.md: empaquetado Android bloqueado; CI no verde.

## Producto (2026-11-29)
- doc/knowledge-base/research/voiceblueprintpro-analysis.rst (21 secciones; hallazgos VBP-01..VBP-25 con clase, disposición y autoridad).
- toctree en doc/knowledge-base/index.rst (tabla y toctree, tras vlc-android-android-17).
- Fila en doc/engineering/document-disposition.csv (PRESERVE, NONE) y vista regenerada (282 filas, 0 problemas).
- Commits en ws/vbp: 7976099 "Add the VoiceBlueprintPro analysis"; fcf7e0b "Register the VoiceBlueprintPro analysis".
- sphinx-build -E -W: exit 0; check_links: 0 broken (sobre árbol de trabajo antes de commit).

## Propuestas para autoridades compartidas (NO aplicadas)
1. reference-inventory.rst: fila propia de VoiceBlueprintPro como referencia funcional principal: URL https://github.com/DevTunaSoft/VoiceBlueprintPro, main e9a2a637d8710dfa7106c988c50be9525ce6d768, clon completo 89 commits, AGPL-3.0-only (app), omnivoice/ Apache-2.0, pesos por modelo (NLLB y OmniVoice no comerciales), autoridad = voiceblueprintpro-analysis. Mantener fila VoiceStudio d9061408c con atribución histórica.
2. domain-model.rst: preguntas §17 del análisis (Transcript con tiempos opcionales y procedencia; Translation por propósito con revisiones; Segment con id estable; Speaker atributo != Voice; separar pedido inmutable/avance recuperable para DC-21; Revision como versión conservada != contador de concurrencia).
3. UC-34: flujo alternativo "traducción con propósito" (lectura/doblaje) y glosario como entrada; UC-33: transcripción sin marcas temporales; UC-42: glosario del proyecto.
4. risk-list: evidencia para R-37 (NLLB/OmniVoice no comerciales en docs/licensing/model-inventory.md de VBP) y R-38 (sin evaluación de fidelidad).
5. stakeholders-and-needs §8: añadir VBP Android (pedido inmutable + checkpoint) como ejemplo de "resultado derivado" recuperable; atribución separada de VoiceStudio.

## Limitaciones
- Solo estático; dinámica no realizada (PyTorch/modelos). Pruebas no ejecutadas.
- No leídos: CHANGELOG, mayoría de electron/src, iOS app, native/desktop-bridge.
- JNI mismatch = inferencia sin compilar.

## Pendiente
- Ejecutar aislado tests puros (test_srt_parser, test_redub_incremental huellas, test_job_store).
- Integración iOS de sherpa/llama; tests/evals/suites/dub_translation_naturalness.yaml; comparar checkpoint Android con dub_resume.py de VoiceStudio.

## Verificación final
- run_checks sobre fcf7e0b (árbol limpio): format, lint, types, architecture, requirements, docs, tests PASSED (1142 passed, 16 deselected). Log /tmp/vbp-gates.log.
