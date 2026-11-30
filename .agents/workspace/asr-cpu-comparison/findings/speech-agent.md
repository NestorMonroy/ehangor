# Hallazgos del agente `speech` — ehangor 1.4.2

Worktree: /tmp/w142-speech (rama ws/speech desde research/model-resources-and-native-integration = 3a96c90).
Producto: doc/knowledge-base/research/speech-processing-analysis.rst (único autor) y JSON de campaña
en doc/quality/experiments/. Estado: EN CURSO (se actualiza por hito).

## Fuentes e identidades
- OGAM: /tmp/ref141/OGAM, commit 25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90 (2026-11-28T05:56:05Z).
- OGAM desktop: /tmp/ref142/ogam-desktop, commit fe1b086f7cb9855928287dd056614c59d5c9537d (clonado por otro agente; solo lectura).
- SmolChat-Android: /tmp/ref141/SmolChat-Android, commit af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3.
- moonshine: https://github.com/moonshine-ai/moonshine, /tmp/ref142/moonshine, --depth 1, commit
  d8d8fa29d05ca67441a7719e70099f9f48917a93 (2026-11-05T17:18:42-08:00), árbol 5263a2456cfdf9ffad930a552c5c018c10b9b48f, 275 MB.
- whisper.cpp 79b11911d9d38c4be2fc7dc8b4efeff3324c090f; binario whisper-cli de la 1.4.1 reutilizado
  (/tmp/ref141/qual-exp/whisper-build/bin/whisper-cli, SHA-256 e0b71515…872b = el registrado en el JSON 1.4.1).
- HF ggerganov/whisper.cpp revisión 5359861c739e955e79d9a303bcbc70fb988958b1 (lastModified 2024-10-29), licencia mit.
- HF ggml-org/Qwen3-ASR-0.6B-GGUF revisión b98bf4381df3b400b929dcaff0dc83b6dafe221b (2026-11-21), apache-2.0.
- Hugging Face API y resolve funcionan desde el entorno (comprobado 2026-11-29).

## H1 — OGAM ASR (§37) [Inspeccionado]
- whisperModels.ts:14-29 catálogo de 10 entradas Whisper (4 .en + 6 multi) con URL `resolve/main` (SIN revisión fija)
  y tamaño en «MB» redondeado; sin SHA-256 (whisperModelDownloads.ts:27 `exactSize:false`, sin sha256).
- Validación de archivo Whisper solo por tamaño mínimo 10 MiB (whisperModelFiles.ts:18, :123-153) porque
  `initWithModelPath` nativo llama a abort() con un archivo inválido (whisperService.ts:155-163).
- Qwen3-ASR: id `ggml-org/Qwen3-ASR-0.6B-GGUF` (qwenAsrModel.ts:20); dos archivos primary+mmproj con sha256 y tamaño
  exacto desde el catálogo compartido `@offgrid/models` (qwenAsrModel.ts:49-62; whisperModelDownloads.ts:33-35).
  `@offgrid/models` y `@offgrid/speech` son dependencias `file:../shared/packages/*` (package.json:44-55) del monorepo
  PRIVADO off-grid-ai/shared (.github/actions/setup-mobile/action.yml:105-120; ls-remote pide credenciales) → RESTRINGIDO:
  tamaños, sha, minRamGb y lista de idiomas del catálogo NO inspeccionables. La prueba
  __tests__/integration/audio/qwen3AsrTranscription.rendered.test.tsx:26-27,107 nombra Q8_0 (pesos+mmproj) y «3 GB».
- HF a la revisión b98bf43: Qwen3-ASR-0.6B-Q8_0.gguf 804 749 536 B (sha 05c9e10c…f090d); mmproj-…-Q8_0.gguf
  214 392 544 B (sha 3b5e371a…fb16d); BF16 1 509 343 456 B y mmproj BF16 378 575 584 B. Q8_0 total 1 019 142 080 B (971,9 MiB).
- Presupuesto de residencia: transcriptionResidentSizeMB = tamaño + 512 MB para Qwen3-ASR (whisperModels.ts:56-64);
  Whisper = tamaño de catálogo, 200 si desconocido.
- qwenAsrEngine.ts:15-16 ASR_CONTEXT_TOKENS=4096, ASR_MAX_TRANSCRIPT_TOKENS=1024 [VERIFICADO, Inspeccionado];
  :48-50 iOS n_gpu_layers 99 (Metal) y Android n_gpu_layers 0 + devices ['CPU'] [VERIFICADO]; mmproj use_gpu solo iOS (:54).
  Comentario :14 «Room for a few minutes of audio (the encoder emits about 13 tokens a second)». Inferencia: (4096-1024)/13 ≈ 236 s
  de audio como máximo teórico por llamada; NO hay segmentación, marcas temporales ni troceo en el motor → no transcribe horas.
- Sin cancelación de inferencia Qwen: `asrSession.cancel` solo descarta el resultado (whisperService.ts:663-668, :512-516); no se llama
  a stopCompletion. temperature 0; idioma fijado por prefill `language <Name><asr_text>` (qwenAsrEngine.ts:74-84).
- Whisper decode: temperature 0, translate false, beamSize 5 solo con idioma no inglés fijado (whisperDecodeOptions.ts:15-23).
- Live: RealtimeTranscriber con audioSliceSec 30 para vista previa; texto final = segunda pasada sobre la grabación completa
  (whisperService.ts:374-388, :391-399). Archivo: context.transcribe con onProgress; resultado solo texto (sin segmentos ni tiempos expuestos).
- cleanTranscription (whisperModels.ts:75-91) elimina [..] y (..) → puede borrar texto legítimo entre paréntesis (inferencia).

## H2 — Fallback Qwen3-ASR → Whisper (§40) [Inspeccionado + Cubierto por pruebas, no ejecutado]
- whisperService.ts:713-740: cualquier excepción de Qwen → elige el Whisper DESCARGADO MÁS PEQUEÑO compatible con el idioma
  (`.en` solo si language==='en'); libera Qwen, carga Whisper, transcribe. Aviso de una línea:
  "Qwen3-ASR couldn't transcribe that, so Whisper did." / "…Try again, or download a Whisper model." (:42-43).
- El resultado devuelto es solo `string` (transcribeFile) o {text, notice} interno; el modelo efectivamente usado NO se conserva en el
  resultado; la causa solo va al log. Criterio de sustitución = tamaño mínimo (degradación probable de calidad, no evaluada).
  Tras el fallback el modelo cargado queda Whisper; el comentario dice «The next turn loads it again» (:722).
- Pruebas: qwen3AsrTranscription.rendered.test.tsx:213-248 afirman el texto del aviso y el texto en el compositor (dobles de llama.rn y
  whisper.rn). Dependen de @offgrid/models (privado) → no ejecutables aquí.
- Para ehangor: es MODEL fallback (cambia modelo y familia) + RUNTIME fallback (llama.rn→whisper.rn); no es backend fallback.

## H3 — nativeLane (§41) [Inspeccionado + Cubierto por pruebas]
- whisperService.ts:63-70,110-118: cadena de promesas que serializa sesión live (con su pasada de archivo), transcripción de archivo y
  liberación. Motivo documentado: SIGSEGV iOS AudioInputCallback y Android wsp_ggml_vec_dot_f16 al liberar pesos con encoder activo.
- loadModel NO entra en el carril (espera contextReleasePromise); solo unloadModel, transcribeFile y sesiones lo toman.
- Pruebas __tests__/unit/services/whisperService.test.ts:675-753 (liberar tras archivo; segunda sesión espera la pasada de archivo).
- El carril es por servicio: no coordina con TTS (OuteTTS sobre llama.rn) ni con el LLM.

## H4 — TTS (§42) [Declarado vs Restringido]
- docs/TTS_ENGINE_INTERFACE.md describe src/engine/** que NO existe en el repositorio público; la implementación está en el submódulo
  privado `pro` (@offgrid/pro/audio/engine/*, tsconfig.json:7; jest.config.js:4-31 ignora las suites si falta pro).
  Contradicción documental: services/index.ts:9 cita src/engine/tts/engines/outetts/.
- Pruebas públicas (no ejecutables sin pro): __tests__/pro/audio/engines/*.test.ts:
  OuteTTS: id outetts, streaming false, voiceCloning true, una sola voz, n_predict 1200, speaker en-male-1, trunca a 300 caracteres,
  generateAndSave escribe PCM base64 con duración y waveform (OuteTTSEngine.test.ts:179-200,340-365,405-437).
  Kokoro: voz por omisión af_heart, generateAndSave=false (KokoroEngine.extra.test.ts:230-234,428-430), puente React, reintento código 104.
  Qwen3-TTS: id qwen3-tts, peakRamMB 600, speak y generateAndSave rechazan «not yet implemented» (Qwen3TTSEngine.test.ts:57-69, 445-455).

## H5 — Catálogo Whisper §38 [Verificado contra HF 5359861]
- tiny 77 691 713 B (74,1 MiB); tiny.en 77 704 715; base 147 951 465 (141,1 MiB); base.en 147 964 211; small 487 601 967 (465,0 MiB);
  medium 1 533 763 059 (1462,7 MiB); large-v3-turbo 1 624 555 275 (1549,3 MiB); large-v3 3 095 033 483 (2951,7 MiB).
  Las cifras del catálogo son MiB redondeados salvo medium (1500 declara; 1462,7 MiB / 1533,8 MB). Los «1.50 GB» de la tabla de §38
  no corresponden a ninguna unidad exacta. Remoto añade large-v3-turbo-q5_0 574 041 195 B (catalog/models.json:738-746).
- Modelos del experimento 1.4.1 (tiny.en/base.en) = mismos archivos HF (SHA coincide). OGAM no fija revisión: la misma URL puede servir otro archivo.

## H6 — SmolChat + Moonshine (§81) [Inspeccionado]
- moonshine-voice 0.0.56 (gradle/libs.versions.toml:19,50); modelos tiny-en, base-en, base-zh (ASRModels.kt:3-37) en ZIP desde
  huggingface.co/shubhxm0204/moonshine-asr-models/resolve/main, sin revisión ni SHA; unzip sin validar rutas (ManageASRViewModel.kt:143-163) → zip slip (IN).
- MyTranscriber.java:79-112: stop solo cambia bandera; hilo MicCaptureProcessor no se interrumpe → micrófono sigue grabando (IN, no ejecutado);
  AudioTranscriptionService.kt:44 añade listener por sesión → duplicados (IN). Solo LineCompleted → dictado al compositor.
- moonshine d8d8fa2: catálogo core/moonshine-model-catalog.cpp (CDN download.moonshine.ai, directorios fechados como revisión), metadatos
  tamaño+CRC32C (146 entradas). Licencia: MIT salvo no-streaming no-inglés (incl. español base) = Community License no comercial.
  VAD Silero integrada en transcribe_without_streaming (transcriber.h:183-188: umbral 0.5, ventana 0.5 s, segmento máx 15 s; max_tokens_per_second 6.5).
  Tiempos por línea; por palabra solo inglés (decoder with attention). Diarización opcional. Python wheel 0.1.6 sha 04e438f3…c6f7.

## H7 — llama.cpp 918fe46: Qwen3-ASR declarado (docs/multimodal.md:119-121), QWEN3A (gguf-py constants.py:7652),
  /v1/audio/transcriptions (tools/server/server.cpp:190-191). whisper.cpp 79b1191 incluye examples/parakeet-cli.

## Campaña (en curso, /tmp/exp142/speech)
- Guiones: scripts/prepare_spanish_audio.py, scripts/asr_worker.py, scripts/run_asr_campaign.py (SHA en el JSON final).
- Corpus EN = 1.4.1 (SHA 052852e6…); corpus ES nuevo: MLS spanish/test rev 2e83e618…, 6 enunciados, 4 hablantes, 82,73 s,
  stream SHA 7ee4ccfa…bf66; audio original Opus en el parquet.
- Contención: otros agentes compilan/construyen Sphinx en la misma VM (carga 8,6). El driver espera reposo (<10 % ocupación 3 s) y registra
  foreign_cpu_s por repetición; las repeticiones contaminadas se repetirán.
- Control: whisper tiny.en 3/3 WER 0,117 idéntico a la 1.4.1; RSS 253,9 MiB (1.4.1: 253,6).

## Trabajo restante
Resultados de campaña, documento §8–§16, JSON, propuestas integrables.

## Aviso de coordinación (disco) — atendido 21:17
- No se descargarán más pesos. Borrados tras registrar SHA-256: parquet MLS es (ffc32cb4…c99f3, rev 2e83e618…), clips Opus .src
  (sha en audio/mls-es-raw/manifest_raw.json) y ruedas (moonshine_voice 0.1.6 04e438f3…c6f7; sherpa_onnx 2.0.3 fd9ae354…8408;
  sherpa_onnx_core 2.0.3 3c4e54ed…81e0; reinstalables desde PyPI). No se compila sherpa-onnx desde fuente (solo ruedas pip).
- Qwen3-ASR (1,02 GB) NO se descarga: excede presupuesto → no ejecutado, procedimiento preservado en el documento §11.6.

## Resultados campaña principal (runs/raw-campaign.json, 22:17Z; WER/CER/RSS válidos; tiempos de pared contaminados en las cortas)
id | RSS MiB | WER | CER | S/D/I/N | segs   (3/3 rep exit 0, transcripciones idénticas en todas)
- whisper tiny.en EN 254.0 | 0.117 | 0.0537 | 20/2/0/188 (=1.4.1) ; base.en 367.4 | 0.1117 | 0.0537 (=1.4.1)
- whisper tiny (multi) EN 259.9 | 0.1277 | 0.0575 ; base (multi) EN 372.0 | 0.1383 | 0.0575
- moonshine tiny-en 268.4 | 0.1649 ; base-en 490.2 | 0.117 ; tiny-streaming-en 293.8 | 0.1117 | 0.0481
- sherpa moonshine tiny v1 entero 1656.5 | 1.4415 (I=167, bucle de repetición) ; +VAD: pendiente (pasada de tiempos)
- zipformer small entero 2221.4 | 0.0691 ; +VAD 238.4 | 0.0851 (sesgo: entrenado en LibriSpeech)
- parakeet v3 entero EN 1997.7 | 0.0532 ; +VAD 1100.8 | 0.0745
- ES corto (219 pal., normalización unicode / plegada): whisper tiny 271.5 | 0.3059/0.2785 ; base 382.6 | 0.2329/0.2192 ;
  moonshine tiny-streaming-es 258.8 | 0.105/0.0776 ; parakeet entero 2002.7 | 1.0 (salida inglesa de 10,8 s: «And the alma…») ;
  parakeet +VAD 1091.1 | 0.1324/0.1096
- ES largo 309,76 s (736 pal.): whisper tiny 304.7 | 0.1603/0.1454 ; base 414.3 | 0.0734/0.0652 ; moonshine tiny-str-es 465.7 |
  0.0625/0.0543 (97 líneas) ; parakeet +VAD 1148.2 | 0.0625/0.0571 (109 seg.) ; parakeet entero 4036.5 | 0.0611/0.0611
- RTF CPU (usuario+sistema/duración, robusta a contención salvo hiperhilos): tiny.en 0.149, base.en 0.289, tiny 0.139, base 0.278,
  moon tiny 0.135, base 0.213, tiny-str-en 0.158, zipformer 0.095 (+VAD 0.065), parakeet 0.332 (+VAD 0.301); ES: whisper tiny 0.176,
  base 0.353, moon-es 0.111, parakeet 0.313 (+VAD 0.289); largo: whisper tiny 0.189, base 0.342, moon 0.114, parakeet+VAD 0.240, entero 0.421.
- Pasada de tiempos (runs/raw-timing.json) en curso con reintento por contaminación.
- 22:40 borrados pesos medidos: parakeet v3 int8 y sherpa moonshine tiny (SHA-256 por archivo en out/asr-cpu-comparison.json, model_files).

## ESTADO: TERMINADO (22:55Z). Commits en ws/speech (sin push):
- 0b0d056 Add evidence of the ASR CPU comparison (doc/quality/experiments/asr-cpu-comparison.json)
- 6c9f640 Add speech processing analysis (doc/knowledge-base/research/speech-processing-analysis.rst)
- git show --stat: solo esos dos archivos. Gates (7/7 PASSED) ejecutados con las propuestas aplicadas en el árbol de trabajo
  (CSV + vista regenerada + índice) y restaurados después. SIN las propuestas, el documento queda huérfano → sphinx -W falla: la
  integración DEBE añadir la entrada de índice y las dos filas CSV.

# PROPUESTAS INTEGRABLES

## 1. Filas CSV para doc/engineering/document-disposition.csv (añadir y regenerar la vista una vez)
knowledge-base/research/speech-processing-analysis.rst,"Investigar de forma diferencial el reconocimiento y la generación de voz en las referencias (OGAM, SmolChat, Moonshine, whisper.cpp, sherpa-onnx), separar dictado y voz conversacional de la transcripción y la voz persistentes, recuperar el experimento de whisper.cpp de la 1.4.1 y documentar una campaña comparativa ASR en CPU con su segmentación",Canónica,"Nuevo en la instrucción ehangor 1.4.2 (Parte VII §37–§43, Parte XV §81–§82, Parte XIX §100–§105): investigación; todo lo propuesto es candidato",PRESERVE,doc/knowledge-base/research/speech-processing-analysis.rst,NONE,Investigación especializada (1.4.2): ASR y TTS no tenían un análisis propio; amplía el análisis de inferencia local y la metodología de cualificación sin duplicarlos,Propuestas sin aprobar; repositorios privados de OGAM no inspeccionables; páginas de Hugging Face consultadas en una fecha,Construcción con `-W`; enlaces del verificador
quality/experiments/asr-cpu-comparison.json,Resultados en bruto de un experimento,Evidencia,"Nuevo en la instrucción ehangor 1.4.2 (§103): campaña comparativa ASR aislada en CPU de Linux (inglés y español), 2026-11-29",PRESERVE,doc/quality/experiments/asr-cpu-comparison.json,NONE,Evidencia estructurada durable citada desde el análisis del procesamiento de voz; sin pesos ni audio en Git,Entorno de una sola VM compartida y contendida; tiempos de pared no representativos,Enlaces desde su documento resueltos

## 2. doc/knowledge-base/index.rst
- En la celda de research/ añadir tras «Matriz canónica de aplicabilidad»:
  , :doc:`Análisis del procesamiento de voz (ASR y TTS) </knowledge-base/research/speech-processing-analysis>`
- En el toctree, tras «research/multiplatform-organization-analysis»: «   research/speech-processing-analysis»
  (diff exacto en /tmp/exp142/speech/proposed-index.diff)

## 3. reference-inventory.rst — filas (campos §14)
- moonshine | moonshine-ai/moonshine | https://github.com/moonshine-ai/moonshine | commit d8d8fa29d05ca67441a7719e70099f9f48917a93 |
  árbol 5263a2456cfdf9ffad930a552c5c018c10b9b48f | rama main | versión moonshine-voice 0.1.6 (pyproject) | fecha commit 2026-11-05 |
  licencia: código MIT salvo core/third-party; modelos MIT salvo no-streaming no inglés (Community License no comercial); TTS/G2P propias |
  submódulos: no examinados (clon --depth 1) | dependencias: ONNX Runtime (incluido en la rueda) | disponibilidad: /tmp/ref142/moonshine (275 MB) |
  investigación: speech-processing-analysis §6.2, §10, §11 | hallazgos SP-08, SP-12 | aplicabilidad: alternativa ASR investigada (no
  seleccionada) | restricciones: licencia por variante; CDN propia sin SHA-256 (CRC32C) | disposición NEW_CANDIDATE | evidencia I, D, E.
- Off Grid AI (fila existente): añadir «submódulo pro y monorepo shared privados: motores TTS y catálogo/voz no inspeccionables» y
  hallazgos SP-01..SP-05 (speech-processing-analysis §3–§4).
- SmolChat (fila existente): añadir hallazgos SP-07 (§6.1); moonshine-voice 0.0.56.
- Artefactos de modelos de la campaña (si el inventario los recoge): ver tabla §2 del documento (URL, revisión, licencia; SHA en el JSON).

## 4. Riesgos (risk-list.rst) — propuestas
- Ampliar R-53 con: OGAM descarga Whisper desde resolve/main sin revisión ni SHA-256 (whisperModels.ts:14; whisperModelDownloads.ts:27);
  SmolChat ZIP sin revisión ni SHA y desempaquetado sin validar rutas (ManageASRViewModel.kt:143-163).
- Ampliar R-45 con: Qwen3-ASR en OGAM con contexto 4096 y salida 1024 sin troceo (≈236 s teóricos por llamada).
- NUEVO candidato: «Degradación silenciosa de la transcripción de archivos largos sin segmentación: transductores offline y Moonshine v1
  decodificando el archivo entero producen salida vacía, en otro idioma o en bucle con código 0 y su memoria crece con la duración
  (Parakeet v3: 4,0 GB en 310 s; 1,1 GB troceado)» — evidencia asr-cpu-comparison.json; tratamiento propuesto: segmentación como
  responsabilidad explícita de la transcripción de archivos y control de cobertura temporal.
- NUEVO candidato: «Sustitución de modelo (fallback) sin registro del modelo efectivo en el resultado» (OGAM whisperService.ts:713-740).

## 5. Cambios a otras autoridades (no editadas)
- inference-qualification-analysis.rst (agente qualification): citar asr-cpu-comparison.json como segunda campaña; el control
  reproduce WER/CER/S-D-I/segmentos de la 1.4.1 y RSS ±0,5 MiB; métrica rtf_cpu para entornos contendidos; normalización es-unicode/es-folded.
- applicability-matrix / dictionary: término «fallback» con cuatro tipos (backend, runtime, model, Execution Target) — PR, §3.4.

## 6. Métricas del agente
- Hallazgos registrados: 12 (SP-01..SP-12). Nuevos: 6 (SP-02, SP-05, SP-07, SP-08, SP-11, SP-12 parcial); ampliados (EXTENDS_EXISTING): 4
  (SP-01, SP-03, SP-04, SP-09); corroborados: 2 (SP-06, SP-10); no verificados: Qwen3-ASR ejecución, TTS implementación, licencias
  OuteTTS/Qwen3-TTS/Parakeet 110M; no aplicables: 6 (§15 del documento).
- Campaña: 24 combinaciones × 3 repeticiones = 72 procesos, todos código 0, transcripciones idénticas por combinación.
