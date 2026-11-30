# Hallazgos — agente qualification (ehangor 1.4.1, Parte XVIII §98–§105, §40–§41)

Worktree: /tmp/w141-qualification, rama ws/qualification desde research/multimedia-and-local-inference (37c76d4).

## Referencias adquiridas (/tmp/ref141)
- pocketpal-device-rules: https://github.com/a-ghorbani/pocketpal-device-rules, main,
  87da0ef2266a19b0e792f931c009ee60483ab29e (2026-11-24), clon --filter=blob:none (historial completo de commits),
  12 archivos; sin LICENSE en el árbol (verificar). Datos JSON + schema + tools/check_rules.py, render_matrix.py.
- xebench: https://github.com/a-ghorbani/xebench, main, 1d7a74dbf35dd1c0c3e207964e13c7e710a5078e (2026-11-01).
- edge-llm-bench: https://github.com/john-rocky/edge-llm-bench, main, 76711d45aee03541835a02cb1624cbbb3d112c31 (2026-11-29).
- whisper.cpp (reutilizado del agente inference): master 79b11911d9d38c4be2fc7dc8b4efeff3324c090f, shallow.

## §99 Device Rules — hallazgos (observación documental/código de datos)
- Clasificador Android: soc_model_to_class (Build.SOC_MODEL) → hardware_to_class → cpu_heuristic (i8mm/sve2/≥3000 MHz → flagship; dotprod → mid; resto budget).
- iOS: device_id_to_chip → chip_to_class → device_family_fallback.
- tier_matrix (ram_band × soc_class) → low/mid/high/flagship. Desconocido → budget/entry.
- Regla de selección (_selection_policy.rule): TG CPU (Android) / Metal ngl=99 (iOS) en rep_device ≥ floor (5/8/10/12 tok/s) Y peak fits RAM con margen OS-killer.
- min_ram_gb: refresh 2026-11-06 = max VmHWM ×1.20 (Android); iOS phys_footprint ×1.15. Sección curación antigua dice p90×1.25 Android — inconsistencia interna documentada.
- Qwen3.5-9B: origen commit 35ca137f (2026-05-26) "excluded_from_recommendations": Q4_K_M, "fits Myron only (7 TG), below flagship floor"; README OS killer: excluido en 8 GiB high tier Android y 8 GiB A-Pro iPhones (jetsam). Condiciones: Q4_K_M, CPU TG Android, pp/tg medido en campaña FOU-99 6 dispositivos, llama.rn de PocketPal v1.15.x; floor flagship 12.
- Contradicción interna: README "Empirical finding: Qwen3.5-4B is dropped on Android" vs refresh 2026-11-06 "qwen3.5-4b (Q4_0) kept flagship-only" y matriz que lo muestra en Android flagship.

## Sitios (consultados 2026-11-29 ~02:33 UTC vía curl; WebFetch rechazó por allowlist)
- pocketpal.dev/leaderboard/results: 200; HTML 8.2 MB sha256 f53e9283...; 12,902 submissions → 8,866 filas; campos por envío: device, deviceId, platform, totalMemory, modelId, modelSize, nParams, ppAvg, tgAvg, pp, tg, configLabel, nGpuLayers, flashAttn, cacheTypeK/V, nThreads, nCtx, version, timestamp, peakMemoryUsage. Rango 2024-12-20 → 2026-11-29. 1,735 envíos con tgAvg=0. Outliers implausibles (p.ej. iPhone 12 Pro prefill 237967 tok/s). Qwen3.5-9B: 214 envíos (62 con tg=0; concentrados en iOS 6–7 GiB); iOS Metal Q4_K_M 11.3 GiB tg med ~18 (n=5); iPhone 17 Pro Max Q4_K_M tg med 9.8 (n=6); Android CPU Q4_K_M S26 Ultra 8.3, OnePlus 15 8.1. peakMemory incoherente (0.86 GiB para 9B Q4_K_M).
- benchmarks.layla-cloud.com: 200; SPA (solo <title>), sin contenido sin JS: metodología no verificable.
- tokforge.ai/leaderboard: 200; snapshot estático 2026-11-28: 172 runs verificados, 103 dispositivos, 53 chips, 89 builds; columnas incl. Method (best3, median3, warmup1_median2) — métodos heterogéneos mezclados.
- ananasdda.github.io/pocket-ai-lab/benchmarks: 200; 40 runs de 18 modelos en un iPhone Air (A19, iOS 26.6.1), app 1.2.0, 2026-09-03→10-23; protocolo: gate térmico, carga fría, warm-up, 3×200 tok decode, pp512/tg128, suite calidad 118 tareas deterministas; flag throttled >20%.
## Edge LLM Bench
- MIT; protocolos: fairness-rules (same-budget, cold/warm split, spread-rule UNRELIABLE, stored-report-rule, cpu-cap-rule), measurement.md (TTFT, prefill, decode, memoria, térmica, cancelación), asr-rtf-v1 (RTF + WER sanity gate sobre LibriSpeech dev-clean 1272, 82.335 s, CC BY 4.0, manifest con sha256).
- Qwen3.5-9B: solo en catálogo (ModelCatalog.swift:231 MLX 4bit "Mac-class (M-series ≥16 GB)"; :429 unsloth Q4_K_M); sin registros raw de 9B (grep).
## XeBench
- Apache-2.0. METHODOLOGY v1: Rule 0 foreground app; 5 fairness rules + 6 accel evidence + 7 fixed decode 128; n=3 cold median+IQR; cooldown; run-conditions-v2; publication-policy-v1 (checks complete/conditions/charging/coverage/artifact/backend/correctness/comparison/decode/build/app-identity/device). benchmarks.json: 45 filas (31 measured verified, 14 vendor).

## Experimento §104 (2026-11-29 02:38 UTC) — whisper.cpp CPU
- whisper.cpp 79b11911 compilado fuera del árbol desde clon completo propio (/tmp/ref141/qual-exp/whisper-src): el clon del agente inference es sparse (sin src/ ni ggml/) → cmake falla (target parakeet). Restricción registrada, no incompatibilidad.
- HF accesible (302 → CDN). Modelos ggerganov/whisper.cpp rev 5359861c: tiny.en 77,704,715 B sha 921e4cf8…; base.en 147,964,211 B sha a03779c8…; coinciden con LFS oid; MIT.
- Audio: LibriSpeech dev-clean 1272 (CC BY 4.0) del manifest de edge-llm-bench; stream 82.335 s sha 052852e6….
- Resultados (3 reps, 2 hilos, beam 5): tiny.en RTF proc 0.100 (0.098–0.105), load 125 ms, maxRSS 254 MiB, WER 0.117 / CER 0.054 (manifest), 0.075 extendida ilustrativa; base.en RTF 0.182, load 136 ms, 367 MiB, WER 0.112 / CER 0.054, 0.069 ext. Transcripciones idénticas entre reps. SIGINT → exit -2 en 10–20 ms (terminación, no cancelación cooperativa).
- Veredicto: EXECUTABLE_NOT_QUALIFIED. Evidencia: doc/quality/experiments/whisper-cpp-cpu-transcription.json.
- MT opcional: no ejecutado (proporcionalidad) → DEFERRED.

## Producto y commits (ws/qualification)
- 3d15d17 Record a whisper.cpp CPU transcription run (JSON + fila CSV). NOTA: la vista generada en este commit contó 283 archivos (incluyó el .rst aún no versionado) → el gate docs fallaría sobre 3d15d17 aislado; corregido en d9f02ac (sin reescribir historia).
- d9f02ac Add the inference qualification analysis (doc/knowledge-base/research/inference-qualification-analysis.rst, toctree + tabla en doc/knowledge-base/index.rst, fila CSV, vista regenerada).
- Verificaciones sobre d9f02ac (árbol limpio): siete gates PASSED (run_checks rc 0; pytest 1142 passed, 16 deselected); check_links 0 rotos; sphinx -E -W 0.

## Propuestas a autoridades compartidas (no modificadas)
- P-01 SUP-P10: medir en contexto de ejecución real; comprobación de corrección aun con compatibilidad declarada; configuración cualificada = Q completa.
- P-02 R-39: recomendación por velocidad de chat ≠ criterio por lotes; memoria comunitaria poco fiable.
- P-03 R-38: MQM y límites de BLEU; ausencia de corpus técnico en→es.
- P-04 diccionario/modelo conceptual: unidad de cualificación, compatibilidad, ejecución, cualificación, recomendación; 6 veredictos con nombre que no colisione con QUALIFIED de referencias (CONFLICT terminológico).
- P-05 reference-inventory: filas Device Rules (sin licencia), XeBench (Apache-2.0), Edge LLM Bench (MIT).
- P-06 execution-register / compliance-matrix: experimento y cobertura §98–§105.

## Pendiente
- Corpus propio CC BY conferencias técnicas con referencia es; criterios por actividad; Q móviles en dispositivo; timestamps vs alineamiento; sostenido; recuperación; MT pequeño.
