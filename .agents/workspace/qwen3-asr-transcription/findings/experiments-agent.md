# Hallazgos del agente `experiments` — ehangor 1.4.2 (ola 3)

Worktree: /tmp/w142-experiments (rama ws/experiments desde research/model-resources-and-native-integration = 541c955).
Experimentos fuera del repositorio: /tmp/exp142/experiments. Estado: EN CURSO.

## E1 — Qwen3-ASR 0.6B en CPU (§39, §102–§104)
### Identidades verificadas (2026-11-29 ~23:07Z)
- HF ggml-org/Qwen3-ASR-0.6B-GGUF revisión b98bf4381df3b400b929dcaff0dc83b6dafe221b (lastModified 2026-11-21T11:49:58Z;
  = HEAD actual), cardData.license apache-2.0, base_model Qwen/Qwen3-ASR-0.6B (rev 5eb144179a02acc5e5ba31e748d22b0cf3e303b0,
  license:apache-2.0; coincide con .src_sha PRIMARY=5eb1441…). README: requiere llama.cpp con PR #32571.
- Descargados por resolve/<rev> con TLS normal: Qwen3-ASR-0.6B-Q8_0.gguf 804 749 536 B
  sha256 05c9e10cecb37f6fc0cac0e786195dba82f12c15021f0b8a09473dbf3b6f090d (= oid LFS);
  mmproj-Qwen3-ASR-0.6B-Q8_0.gguf 214 392 544 B sha256 3b5e371a03e7d14bc1b5a66f38ff3c5eec3a99b3f96deb72b3814da9adafb16d (= oid LFS).
- llama.cpp: /tmp/ref141/llama.cpp (918fe46) es checkout parcial (sparse, sin src/) → no se modifica; nuevo fetch --depth 1 del
  MISMO commit 918fe468dbaae80bcdaf975c1b368023f2578ead (árbol bdbdb2597716650d5f3742a4316d54ec8473abf7, 2026-11-28T23:03:31+01:00)
  en /tmp/exp142/experiments/src/llama.cpp. Contiene mtmd qwen3a (tools/mtmd/mtmd-audio.cpp:581-606, mtmd-graph.cpp:960).
  Build: Release, GGML_NATIVE=ON, BUILD_SHARED_LIBS=OFF, LLAMA_CURL=OFF, LLAMA_OPENSSL=OFF; objetivos llama-mtmd-cli, llama-server.
- Corpus (SHA-256 recomprobados): en 052852e6…cae9, es 7ee4ccfa…bf66, es-long 0d754688…fef7a. VAD silero_vad.onnx a35ebf52…af28.

### Método previsto
- Emulación de OGAM qwenAsrEngine.ts:65-86: un turno de usuario solo con audio; idioma fijado → prompt formateado +
  `language <Name><asr_text>`; temperature 0; n_predict 1024; n_ctx 4096; CPU (-ngl 0), -t 2. Vía llama-server
  (/apply-template + /completion con multimodal_data). Un proceso por repetición; RSS por wait4.
- VAD (scripts/vad_segment.py, misma configuración que asr_worker.py de la campaña: umbral 0.5, silencio/habla mín. 0.25 s,
  habla máx. 15 s): es-long → 109 segmentos, 252,224 s de habla; límites IDÉNTICOS a sherpa-parakeet-v3-vad-es-long de la campaña.
  VAD 2,17 s pared / 1,97 s CPU (fuera del proceso medido de Qwen; se informa aparte).

## E2 — Model2Vec, orden de lotes (SR-12 / SE-02 (a)) [EJECUTADO, 23:13Z]
- Referencia: Sentence-Embeddings-Android 3945171c033e9369f340bed1b82aa118ac4f0dda, rs-model2vec/src/static_model.rs:58-89 compilado
  SIN modificar mediante `#[path]` desde un arnés aislado /tmp/exp142/experiments/m2v-harness (Cargo.lock copiado de la referencia:
  tokenizers 0.19.1, rayon 1.10.0, rayon-core 1.12.1, safetensors 0.5.3, memmap2 0.9.5, anyhow 1.0.97; rustc/cargo 1.97.0).
  SHA-256: main.rs d18e741e…964d, Cargo.toml f3843686…f00c, Cargo.lock 874f1374…55c9, binario f49ee433…f9d2d.
- Modelo: minishlab/potion-base-8M @ bf8b056651a2c21b8d2565580b8569da283cab23 (HEAD, 2026-03-27, license:mit), descargado por
  resolve/<rev> con TLS normal (no se ejecutó download_models.sh, que usa wget --no-check-certificate, download_models.sh:35):
  model.safetensors 30 236 760 B sha256 f65d0f325faadc1e121c319e2faa41170d3fa07d8c89abd48ca5358d9a223de2 (= oid LFS);
  tokenizer.json 683 666 B sha256 e67e803f624fb4d67dea1c730d06e1067e1b14d830e2c2202569e3ef0f70bb50. config: 256 dims, normalize true.
- HECHO NUEVO: rs-model2vec/embeddings.safetensors versionado en la referencia (sha 7b92697b…b73b3f, mismo tamaño y forma [29528,256] F32)
  NO coincide con ninguna revisión de potion-base-8M (el oid LFS f65d0f32… es el mismo en las 17 revisiones con archivo); los datos del
  tensor difieren (coseno mediano por fila 0,44; ninguna fila igual). tokenizer.json idéntico. Identidad del archivo versionado: NO VERIFICADA.
- Método: referencia por frase = encode(vec![s]) (lote de uno); cada fila del lote se empareja bit a bit con las referencias para
  recuperar la permutación. Casos: dos frases (larga 3931 palabras, corta 2) — forma de MainActivity.kt:183 y Model2VecTest.kt:27 —
  y 32 frases de 1 a ~4000 palabras; 200 iteraciones por caso; un proceso por número de hilos (rayon build_global admite uno).
- Resultados (carga de la VM 3,7–3,8; 2 vCPU):
  threads=1: 0/200 desordenadas (2 frases) y 0/200 (32 frases).
  threads=2: 10/200 (2 frases, permutación [1,0]); 97/200 (32 frases; 34 permutaciones distintas; 19,1 filas desplazadas de media).
  threads=4: 23/200 (2 frases); 62/200 (32 frases; 32 permutaciones distintas; 18,2 filas desplazadas).
  Longitud de salida siempre igual a la entrada; todas las filas emparejadas (sin valores alterados, solo reordenados).
  Cadena vacía → 256 de 256 valores NaN (confirma la división por ids.len()=0, observación (c)).
- Conclusión: la inferencia SR-12 (a) queda CONFIRMADA por ejecución (Ejecutado): con más de un hilo el orden de salida de encode()
  no corresponde al de la entrada, de forma no determinista. JNI (lib.rs:60-93) copia las filas en el orden del Vec → el desorden llega a
  Kotlin (Model2Vec.kt:20-25; Inspeccionado, no ejecutado en Android). La demo (MainActivity.kt:52 numThreads=2, :183-184) solo calcula el
  coseno de dos vectores, que es simétrico: su resultado no cambia (hecho matemático); cualquier uso que asocie vector↔texto por posición sí.
  La frecuencia depende de la planificación y de la carga: NO es una tasa característica.
- Observación lateral (Inspeccionado): Model2Vec.kt:22 llama a encode(handle, availableProcessors) con 2 argumentos y la función JNI
  (lib.rs:61-65) declara solo `model`; el número de hilos real lo fija create() → build_global (static_model.rs:26-28).
- Documentado (23:20Z): search-and-retrieval-analysis.rst nuevo §7.3 (método, tabla, alcance Android, identidad de la tabla, trazabilidad
  §162 de SR-12 UNVERIFIED→EXTENDS_EXISTING (R-42) y corrección de la atribución «demo con potion-base-8M»); fila SR-12 del §11;
  propuesta R-42 del §12 ampliada; §13 actualizado. Evidencia doc/quality/experiments/model2vec-batch-order.json.
  Commits ws/experiments: ac6a526 (JSON), 8b4eed1 (documento). Pesos potion borrados (23:16Z).
- E1 en curso: en rep1 WER 0,0532, RSS 2248,7 MiB, carga 1,29 s, CPU 66,2 s (82,3 s de audio).

## E1 — RESULTADOS Qwen3-ASR 0.6B Q8_0 + mmproj Q8_0, llama.cpp 918fe46 CPU (23:16–23:31Z) [EJECUTADO]
uptime inicio 1.29/2.22/1.75, fin 1.65/1.69/1.72. 12 procesos llama-server (4 combinaciones × 3), todos exit 0, sin errores HTTP,
transcripción idéntica (SHA) en las 3 repeticiones de cada combinación; todas las repeticiones «limpias» (criterio de la campaña).
Binarios: llama-server 8f9e3367…e567, llama-mtmd-cli 4f8dee0e…f3f1 (mtmd-cli compilado, NO usado: se usó llama-server).
| combinación | WER (S/D/I) | CER | RSS máx MiB | RTF CPU | RTF motor | carga s | CPU s |
| en (82,3 s, entero) | 0,0532 (8/2/0) | 0,017 | 2249,4 | 0,795 | 0,465 | 1,29 | 65,5 |
| es (82,7 s, entero) | 0,0594 (8/4/1) unicode; 0,0502 folded | 0,0123 | 2249,3 | 0,900 | 0,523 | 1,40 | 74,5 |
| es-long entero (309,8 s) | 0,9443 (0/695/0) | 0,944 | 2427,3 | 0,530 | 0,292 | 1,39 | 164,2 |
| es-long + VAD (109 seg.) | 0,0693 (36/8/7) unicode; 0,0679 folded | 0,0227 | 2834,2 | 0,605 | 0,362 | 1,29 | 187,4 |
- Tokens de prompt: en 1084, es 1089, es-long entero 4040 (≈13,0 por s de audio: deriva de medidas; coincide con qwenAsrEngine.ts:14).
- MODO DE FALLO OBSERVADO (es-long entero): prompt de 4040 tokens ADMITIDO en n_ctx 4096; la generación se corta por límite de
  contexto tras 56 tokens (stop_type «limit», truncated=true, log «truncated = 1»), HTTP 200, sin error: el texto cubre solo el comienzo
  (695 omisiones de 736). La reserva de 1024 tokens de salida de OGAM no existe en el runtime: n_predict es un máximo, no una reserva
  [Ejecutado con llama-server; con llama.rn NO ejecutado → inferencia que el comportamiento sea el mismo]. Con >≈315 s el prompt
  excedería 4096 (no probado).
- Con VAD (misma segmentación que la campaña, límites idénticos) el mismo modelo transcribe el corpus largo: 109/109 «eos».
- Comparación con la campaña (mismo corpus, normalización y máquina; mismos números de la campaña): en: igual WER que Parakeet v3
  entero (0,053, 8/2/0); es corto: menor que todos los de la campaña (mejor previo Moonshine tiny-streaming-es 0,105); es-long+VAD 0,069
  dentro del rango 0,061–0,073 de los mejores. Coste: RTF CPU 0,80 (en) frente a 0,289 de whisper base.en; RSS 2,2–2,8 GiB frente a
  250–500 MiB de Whisper/Moonshine. Sesgo: no se verificó si LibriSpeech o MLS forman parte del entrenamiento de Qwen3-ASR.
- RSS con 109 peticiones (2834) > entero (2427) > corto (2249): observado; causa NO investigada (hipótesis: búferes de cómputo/asignador).
- Veredicto: (Qwen3-ASR-0.6B Q8_0+mmproj Q8_0 @b98bf43, llama.cpp 918fe46 llama-server CPU, Linux x86_64 2 vCPU compartida, n_ctx 4096,
  n_predict 1024, idioma fijado, lectura en/es ≤ 83 s o troceada con VAD) → EXECUTABLE_NOT_QUALIFIED (D141-07 pendiente).
  es-long entero → modo de fallo observado de la configuración (truncado silencioso), no INCOMPATIBLE.
- Pesos borrados 23:33Z (URL, revisión y SHA-256 conservados en el JSON). Evidencia: /tmp/exp142/experiments/out/qwen3-asr-cpu-transcription.json.

## ESTADO: TERMINADO (23:50Z). Commits en ws/experiments (sin push), cada uno toca solo su archivo:
- ac6a526 Add evidence of the Model2Vec batch order run (doc/quality/experiments/model2vec-batch-order.json)
- 8b4eed1 Confirm the Model2Vec batch reordering finding (search-and-retrieval-analysis.rst: §7.3 nuevo, fila 7.2 corregida, SR-12, §12, §13)
- 82a47b9 Add evidence of the Qwen3-ASR CPU transcription (doc/quality/experiments/qwen3-asr-cpu-transcription.json)
- be4d951 Record the Qwen3-ASR execution in speech analysis (speech-processing-analysis.rst: §11.8 nuevo con trazabilidad §162;
  :Estado:, :Fuentes:, §2, §3.3, §7, §10, §11.6, §13, SP-01, SP-13 nuevo, §16)
- Gates: 7/7 PASSED + check_links (0 rotos) + check_compliance OK, con las dos filas CSV aplicadas en el árbol de trabajo y la vista
  regenerada; después restaurados (git checkout). SIN las filas, la población documental no cuadra (304 archivos): la integración
  DEBE añadirlas y regenerar la vista una vez.

# PROPUESTAS INTEGRABLES

## 1. Filas CSV para doc/engineering/document-disposition.csv (exactas; copia en /tmp/exp142/experiments/proposals/rows.csv)
quality/experiments/qwen3-asr-cpu-transcription.json,Resultados en bruto de un experimento,Evidencia,"Nuevo en la instrucción ehangor 1.4.2 (§188, actividad pendiente de §102–§104): transcripción aislada con Qwen3-ASR 0.6B en llama.cpp sobre CPU de Linux (inglés y español), 2026-11-29",PRESERVE,doc/quality/experiments/qwen3-asr-cpu-transcription.json,NONE,Evidencia estructurada durable citada desde el análisis del procesamiento de voz (§11.8); sin pesos ni audio en Git,Entorno de una sola VM compartida; llama-server en lugar de llama.rn; no describe un dispositivo móvil,Enlaces desde su documento resueltos
quality/experiments/model2vec-batch-order.json,Resultados en bruto de un experimento,Evidencia,"Nuevo en la instrucción ehangor 1.4.2 (§188): verificación por ejecución del orden de los lotes de Model2Vec de Sentence-Embeddings-Android, 2026-11-29",PRESERVE,doc/quality/experiments/model2vec-batch-order.json,NONE,Evidencia estructurada durable citada desde el análisis de búsqueda y recuperación (§7.3); sin pesos en Git,Frecuencias dependientes de la planificación y de la carga de una VM compartida; módulo Rust ejecutado en Linux sin JNI ni Android,Enlaces desde su documento resueltos

## 2. Índices: ninguno (no hay documentos RST nuevos).

## 3. reference-inventory.rst (campos §14), si el inventario recoge artefactos de experimentos
- llama.cpp (fila existente 918fe46): añadir «1.4.2 ola 3: fetch --depth 1 completo del mismo commit en /tmp/exp142/experiments/src/llama.cpp
  (árbol bdbdb2597716650d5f3742a4316d54ec8473abf7), compilado (Release, GGML_NATIVE=ON, estático); llama-server ejecutado con Qwen3-ASR
  (speech-processing-analysis §11.8, SP-13); evidencia E».
- Artefacto de modelo: ggml-org/Qwen3-ASR-0.6B-GGUF | https://huggingface.co/ggml-org/Qwen3-ASR-0.6B-GGUF | revisión b98bf4381df3b400b929dcaff0dc83b6dafe221b
  (2026-11-21) | apache-2.0 | Q8_0 804 749 536 B 05c9e10c…f090d; mmproj Q8_0 214 392 544 B 3b5e371a…fb16d | base Qwen/Qwen3-ASR-0.6B 5eb14417 |
  disponibilidad: borrado tras el experimento | investigación §3.3, §11.8 | disposición EXTENDS_EXISTING | evidencia D, E.
- Artefacto de modelo: minishlab/potion-base-8M | revisión bf8b056651a2c21b8d2565580b8569da283cab23 (2026-03-27) | MIT | model.safetensors
  30 236 760 B f65d0f32…3de2 | borrado tras el experimento | search-and-retrieval §7.3 | evidencia E.
- Sentence-Embeddings-Android (fila propuesta por retrieval): añadir «módulo rs-model2vec ejecutado aislado en Linux (SR-12 confirmado);
  embeddings.safetensors versionado (7b92697b…) no es potion-base-8M en ninguna revisión: identidad no declarada».

## 4. Riesgos (risk-list.rst)
- R-45 ampliar: «Qwen3-ASR con contexto 4096 (OGAM): un audio de 310 s se admite y la salida se trunca sin error (HTTP 200, stop
  limit, truncated) tras 56 tokens; los 1024 tokens de salida no son una reserva en llama.cpp (speech-processing-analysis §11.8, SP-13).»
- R-42 ampliar: «Un codificador por lotes puede devolver los vectores en otro orden que la entrada sin error (Model2Vec de
  Sentence-Embeddings-Android con ≥2 hilos; search-and-retrieval-analysis §7.3, SR-12).»

## 5. Cambios a otras autoridades (no editadas)
- model-residency-and-memory-analysis.rst (responsable de recursos): dato — OGAM presupuesta tamaño+512 MB (≈1,5 GB) para Qwen3-ASR;
  RSS medido con llama-server en Linux CPU 2249–2834 MiB (crece con el nº de peticiones); comparación no directa (binding y SO distintos).
- inference-qualification-analysis.rst: citar qwen3-asr-cpu-transcription.json como ejecución adicional (EXECUTABLE_NOT_QUALIFIED).

## 6. Métricas del agente
- Hallazgos: 2 experimentos ejecutados. Nuevos: 3 (SP-13; truncado silencioso por encima de la cota; tabla de la demo Model2Vec no es
  potion-base-8M). Corroborados por ejecución: 4 (SR-12 (a); SR (c) NaN con cadena vacía; ≈13 tokens/s de qwenAsrEngine.ts:14;
  SHA-256 de los Q8_0 del §3.3). Reutilizados: corpus, VAD, normalización y métricas de la campaña. No verificados: comportamiento
  en llama.rn/Android/iOS; causa del crecimiento del RSS; identidad de la tabla de la demo; detección automática de idioma.
  No aplicables: llama-mtmd-cli (compilado, no usado).

## Limitaciones
- llama-server sustituye a llama.rn; VM de 2 vCPU compartida (carga 1,3–1,9 en E1; 3,7–3,8 en E2); corpus de lectura; idioma siempre fijado.
- Frecuencias de desorden de Model2Vec dependen de la planificación: no son una tasa.
- Pesos borrados (Qwen 23:33Z, potion 23:16Z). Quedan en /tmp/exp142/experiments: fuente+build de llama.cpp, arnés Rust, segmentos VAD,
  guiones, crudos (runs/raw-qwen3-asr.json, runs/m2v/*.json).
