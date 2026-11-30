# Hallazgos — agente ai-apps (ehangor 1.4.1, Parte XI §61–§68, §128, §53 apps)

Worktree: /tmp/w141-ai-apps (rama ws/ai-apps desde research/multimedia-and-local-inference 37c76d4)

## Clones disponibles en /tmp/ref141 (para otros agentes)
Todos `git clone --depth 1 --filter=blob:limit=5m` salvo MNN (`--depth 1 --filter=blob:none --sparse`,
sparse: apps docs transformers/llm include project/android). Fecha de adquisición 2026-11-29.

| dir | URL | rama | commit | fecha commit | licencia (LICENSE raíz) |
|---|---|---|---|---|---|
| pocketpal-ai | https://github.com/a-ghorbani/pocketpal-ai | main | 25b1c1c495c8a280e5579b4ddd670c2587ddbea2 | 2026-11-25 | MIT |
| google-ai-edge-gallery | https://github.com/google-ai-edge/gallery | main | e4624ebf590d9b20da531f4f60b0a03f03609321 | 2026-11-27 | Apache-2.0 |
| MNN | https://github.com/alibaba/MNN | master | 73d5297bc3cfa9ad274488aec25e6cb1acc7d474 | 2026-11-27 | Apache-2.0 |
| OGAM | https://github.com/off-grid-ai/OGAM | main | 25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90 | 2026-11-28 | MIT |
| open-edge-ai-core-app | https://github.com/open-edge-ai-app/core-app | main | 345a9218f306a1aa9fdcb446fd4c98e258182a98 | 2026-05-22 | MIT |
| SmolChat-Android | https://github.com/shubham0204/SmolChat-Android | main | af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3 | 2026-11-15 | Apache-2.0 |
| ChatterUI | https://github.com/Vali-98/ChatterUI | master | 1753a4ab86d8e78aa0b7985ab7ffd5bae1571dcb | 2026-10-01 | AGPL-3.0 |
| OfflineLLM | https://github.com/jegly/OfflineLLM | main | e4ecda77f49fd014de4231b15c3413bc3b3ae4fb | 2026-11-26 | (por verificar) |
| Local-LLM | https://github.com/Leo00703/Local-LLM | main | 1fcd95b26fa5d02016d90f5876f2da841d44c5f6 | 2026-11-10 | MIT (c) Andriy Druk |
| PrismLocal | https://github.com/gthgomez/PrismLocal | main | c827d2e0cab1743ed23efe5e0eabe98195b86a54 | 2026-11-26 | Apache-2.0 |
| AIPaca | https://github.com/dojekon/AIPaca | main | b0bb7d39ab7af5e7df0a3397e4218f2ac1906e41 | 2026-11-02 | GPL-3.0 |
| local-llms-on-android | https://github.com/dineshsoudagar/local-llms-on-android | main | d3088b86cace6cf6c6a8fbec2d5301447aa4c026 | 2026-11-25 | MIT |
| hushai-android | https://github.com/hushai-app/hushai-android | main | 2f6f9593d23c09814ece01705b2f4c9194b725fd | 2026-02-26 | Apache-2.0 |
| llmobi | https://github.com/12ziyad/llmobi | main | f2bbeb7ba08b3eddc5f52b643d1e7fa98cd8769e | 2026-10-31 | Apache-2.0 |
| mobileLLM | https://github.com/nanguoyu/mobileLLM | main | de7b465aada75cd5c0b4975b02bf56b36d067861 | 2026-10-27 | MIT |
| local-llm-ios | https://github.com/ndajiya/local-llm-ios | main | cc4e2d3f25dfe77e9ef9e629ee6ddc7e3134ac88 | 2026-11-05 | MIT (+LICENSES/Apple-Sample-Code-License) |
| Local-AI-Studio | https://github.com/marcosdelgado0408/Local-AI-Studio | main | 09d43bcd3f8f3c73ce50f4fa6c44043c63038981 | 2026-03-12 | MIT |
| lantern | https://github.com/RabiatS/lantern | main | 042c6d70e47142b11e9a1bacde0d6a11f67b1eaf | 2026-09-18 | sin LICENSE |
| awesome-mobile-llm | https://github.com/stevelaskaridis/awesome-mobile-llm | master | 5ca886eaa9c70d92caac712976ccb431dcdd758b | 2026-10-27 | Apache-2.0 (catálogo) |
| awesome-build-local-ai-apps | https://github.com/nobodywho-ooo/awesome-build-local-ai-apps | main | 8c6c2176a27c0c82e56c363f76430a135cb19dfd | 2026-08-20 | sin LICENSE (catálogo) |

mlc-llm lo adquirió otro agente (/tmp/ref141/mlc-llm ca6274826acda36fc87c9f40218a8819318ff6bb).
API de GitHub no disponible en la sesión (403): estado fork/renombrado no verificable por API;
los clones a las URL de §61 respondieron sin error.

## Progreso
- [x] adquisición
- llama.rn adquirido (sparse: README, package.json, src/*.ts, cpp/jsi, ios/*.mm, android java+CMake) en /tmp/ref141/llama.rn
  https://github.com/mybigday/llama.rn main a8b691b5be592ab540265f0d528d8f0c9ed7ce68 (2026-11-17) v0.13.0-rc.12 MIT
  (PocketPal fija 0.13.0-rc.11 + patch: la revisión leída NO es exactamente la usada).

## PocketPal (25b1c1c) — hallazgos con ruta:línea
- RN 0.87.1, llama.rn 0.13.0-rc.11, whisper.rn 0.7.4, onnxruntime-react-native (package.json). patches/ con llama.rn y whisper.rn.
- JSI: llama.rn instala funciones globales (src/jsi.ts:21+ llamaInitContext...), Android RNLlamaModule.java:28 install -> JNI installJSIBindings:54; iOS RNLlama.mm:95/118 installJSIBindings.
- Carga: ModelStore.initContext 2340 (fase 1 fuera de mutex: checkMemoryAndConfirm 2367; fase 2 en contextOperationMutex 2390, last-one-wins pendingModelId), proceedWithInitialization initLlama 2479, initMultimodal 2504 (mmproj).
- Liberación: _releaseContextInternal 2629 (generationSlot.abortActive) / releaseEngine releaseMultimodal + context.release 2678; auto-release al pasar a background handleAppStateChange 1296-1330.
- Memoria: utils/memoryEstimator.ts getModelMemoryRequirement (pesos + KV por capas/ctx/cache_type + compute buffer)*1.1; sin metadatos *1.2.
- Descarga Android: DownloadEngine.kt Range/If-Range con ETag (206-207), .part (381), backoff exponencial (135-153); DownloadScheduler.kt:85 UIDT (SDK>=34, setUserInitiated:110) o WorkManager. iOS RNFS.downloadFile background (DownloadManager.ts:397-400).
- Verificación: tamaño con tolerancia 0.001 + magia GGUF (DownloadManager.ts:76-97); sin SHA-256 (sha256 de device-rules se descarta al parsear, deviceRules/types.ts comentario RuleCandidate).
- Importación: ModelStore.addLocalModel 3144 (stat + lectura GGUF metadata).
- Benchmark: BenchmarkScreen.tsx:168 context.bench(pp,tg,pl,nr) + pico memoria cada 1s; envío opcional api/benchmark.ts submitBenchmark (Firebase).
- Device rules: services/deviceRules (classify.ts:140 tier = matriz ramBand x socClass), rulesUrls.ts jsDelivr pocketpal-device-rules rules.<platform>.v2.json, bundled fallback store/bundledDeviceRules.
- ASR: services/asr/engines/whisper/index.ts initWhisper 196 (useCoreMLIos), transcribeData 238 (PCM de micrófono), tiers base/small/large-turbo GGML (asr/constants.ts:163-185), sentinel de instalación; presupuesto memoria whisperFits.ts.
- TTS: engines kokoro/kitten/supertonic/phonon/system (services/tts/engines).
- Servidor local OpenAI-compatible: services/localApiServer/connection.ts (/v1/models, /v1/chat/completions, auth API key constantTimeEquals, MAX_OPEN_CONNECTIONS 8, MAX_ADMITTED 2), LocalApiServerStore puerto 8080, loopback o LAN, gated por Plus.
- Servidores remotos (LM Studio/llama-server detect): api/servers/detect.ts — procesamiento en otro equipo.
- Aceleradores: hexagonDetection.ts (Hexagon 690-810), iOS LlamaMetalGate.swift (Metal off si <iOS18 o <Apple6), llama.rn CMake OPENCL/HEXAGON.

## Google AI Edge Gallery (e4624eb) — hallazgos
- Repo solo contiene Android (Android/src, Kotlin/Compose, minSdk 31 targetSdk 37 app/build.gradle.kts:37-38). iOS/macOS: solo enlaces App Store/DMG en README.md:15-17 (sin código) -> iOS UNVERIFIED en código. litertlm-android 0.18.1 (gradle/libs.versions.toml:23,80).
- Tareas: data/Tasks.kt:201-214 (LLM_CHAT, LLM_PROMPT_LAB, LLM_ASK_IMAGE, LLM_ASK_AUDIO=Audio Scribe [strings.xml:69], SMART_ALBUM=Instant Media Search, VIDEO_MOMENT_FINDER, AGENT_CHAT, MOBILE_ACTIONS, TINY_GARDEN, XR_LANGUAGE_TEACHER).
- LiteRT-LM: ui/llmchat/LlmChatModelHelper.kt:204-227 Backend CPU/GPU/NPU; visionBackend GPU, audioBackend CPU (comentario "must be CPU for Gemma 3n"); Engine(engineConfig) 272; cancelación conversation.cancelProcess 471; close 446.
- Audio Scribe: clip máx 30 s, 16 kHz (data/Consts.kt:89,92) -> no apto para conferencias largas sin segmentación.
- Video Moment Finder: customtasks/videomomentfinder; ventanas de 2 s, 2 frames/ventana, topK 5 (VideoMomentFinderViewModel.kt:73-76); VideoAudioExtractor.kt:47,97 decodifica audio a PCM 16 kHz mono por ventana (MediaExtractor/MediaCodec); embeddings multimodales (frames+audio) con EmbeddingGemma-2 vía MediaPipe UniversalEmbedder (services/semanticretrieval/OnDeviceEmbedder.kt:29,80) y SqliteVectorStore (SemanticRetrievalService.kt:33,225); búsqueda por texto -> timestamps (searchForMoment 709).
- Instant Media Search: customtasks/smartalbum, indexación en WorkManager foreground (SmartAlbumIndexingWorker.kt:56).
- ASR: MediaPipe AudioTranscriber (services/asr/SpeechProcessorAsrService.kt:24), ML Kit, sistema; allowlist 1_0_23 incluye Parakeet TDT 0.6B v3 litertlm; TTS MediaPipe TextToSpeech (services/tts/MediaPipeTtsEngine.kt:25) con Kokoro/PocketTTS/Phonon litertlm.
- Descarga: WorkManager DownloadWorker foreground (worker/DownloadWorker.kt:168), reanudación Range (793) + determineResumeAction (644), zip extractor, token HF opcional (DownloadRepository.kt:217).
- Benchmark: ui/benchmark (prefill/decode speed, TTFT BenchmarkResultsViewer.kt:525-566).
- Allowlist model_allowlists/1_0_23.json (JSON con coma final, no estricto): Gemma-4 E2B/E4B, Gemma-3n, EmbeddingGemma-2, Qwen2.5-1.5B, etc.; minDeviceMemoryInGb.
- AICore (Gemini Nano del sistema) runtime/aicore.

## MNN (73d5297, sparse) — hallazgos
- README.md:143-162 matriz backends (CPU ARMv8/v9 SME2/x86, GPU OpenCL/Vulkan/Metal/CUDA, NPU CoreML/Hexagon/NeuroPilot/HIAI/NNAPI/QNN) con calificación S/A/B/C; README.md:171 INT4/INT8 no implica ejecución entera de todos los operadores.
- MNN-Pocket-0.3B (README news 2026/11/04, afirmación del proyecto: 173 MB INT4, 350 tok/s iPhone 18 Pro); Hexagon backend 3.6.1.
- docs/transformers/llm.md:545-569: attention_mode (FlashAttention, KV-INT8, KV-TQ3/TQ4 CPU), use_mmap (pesos a disco), kvcache_mmap, tmp_path (almacenamiento híbrido), chunk/chunk_limits, backend_type, precision, memory=low (cuantización en tiempo de ejecución). Omni: audio_model, talker (Qwen2.5-Omni) 517-525, 635-637.
- MNN Chat Android: apps/Android/MnnLlmChat; JNI cpp/llm_mnn_jni.cpp (LlmSession_initNative 91, submitNative 144, resetNative 390, releaseNative 460, setWavformCallbackNative 401); cpp/video (video_decoder/processor); diffusion/sana JNI; asr/AsrService.kt usa sherpa-mnn (com.k2fsa.sherpa.mnn) con AudioRecord; benchmark/ (energía batería, memoria, leaderboard); qnn/ hexagon/ módulos; servidor API OpenAI/Anthropic en foreground service (api/openai/service/OpenAIService.kt:68,126).
- Descarga: apps/frameworks/model_downloader (HF, ModelScope, Modelers) ModelFileDownloader.kt:190 Range reanudación; DownloadForegroundServiceManager.
- iOS: apps/iOS/MNNLLMChat (Swift + LLMInferenceEngineWrapper.mm). TaoAvatar: apps/Android/MnnTaoAvatar (LLM+ASR+TTS+A2BS+NNR locales, iOS "coming later" README). mnn_tts framework C++ multiplataforma (apps/frameworks/mnn_tts/README.md).
- README MnnLlmChat: probado solo en OnePlus 13 y Xiaomi 14 Ultra (advertencia del proyecto).

## AIPaca (b0bb7d3) — GPL-3.0-or-later
- llama-server como proceso independiente: EngineManager.kt ProcessBuilder 252, binario nativeLibraryDir/libllama-server.so 100/355, LD_LIBRARY_PATH+ADSP_LIBRARY_PATH 257-260, puerto efímero ServerSocket(0) 91-93, host 127.0.0.1 o 0.0.0.0 (LAN) 353-354, /health polling 500 ms hasta 180 s (awaitHealthy 313, probeHealth 327), exit-watcher, log ring 500, unload destroy + waitFor 5 s + destroyForcibly 179-185.
- EngineService.kt FGS specialUse 39-45, acción Stop 62/106.
- Fallback CPU si GPU/NPU falla: ui/models/ModelsViewModel.kt:284-295 (ProfilePolicy.cpuFallback).
- Preflight.kt: RAM = archivo + 384 MiB; disco = total*1.1 + 128 MiB; niveles térmicos. ContextMemory.kt estima KV desde GGUF (SWA).
- Descargas: DownloadEngine.kt probe Range, N partes (1-8 conexiones) en RandomAccessFile, SHA-256 MessageDigest 174, ETag 71; DownloadManager.kt partes persistidas Room (download_parts) 276/367, WorkManager + FGS dataSync, Wi-Fi only.
- Perfiles: docs/PROFILES.md, profiles-repo (index.json, devices/, profiles/, schema v1), remotos con ETag/304; deviceKey vendor-soc/ramGb.
- Bench: BenchRunner.kt libllama-bench.so (pp512/tg128 x3 según README).
- Engine reproducibilidad: scripts/engine-version.txt llama.cpp 785322d (HEAD al construir; README advierte fijar revisión).
- Cancelación chat: ChatViewModel.stop 253 cancela streamJob (cliente HTTP engine/chat/ChatClient.kt).
- API OpenAI-compatible con API key y LAN (README; ServerViewModel).

## PrismLocal (c827d2e) — Apache-2.0 (+ llama.cpp MIT vendorizado bbeb89d, cpp/LLAMA_CPP_VERSION.md)
- JNI: cpp/llmhost_jni.cpp (nativeCreateEngine 216, nativeLoadModelWithSettings 257, nativeUnloadModel 305, nativeStartGenerationChat 364, nativeRunBenchmark 429, nativeCancelGeneration 467, nativeDrainTokens 476, nativeEncode 521). Engine.cpp C++20: cancelación atómica entre lotes en decodeTokensAt 841-872; mmap con fallback 902-938; Engine::encode 2164 (solo pooling NONE).
- Servicio: service/InferenceService.kt (foreground), ThermalBatteryGovernor, MemoryGovernor/MemoryPressureReconciler.
- RAG: storage/DocumentChunker.kt:43 (512 car., solapamiento 64, cortes por límites), RagManager.kt:96-107 (ingesta atómica: todo o nada), VectorStore.kt SQLite tabla con BLOB embedding + encoder_identity + revision + dim (748-761), búsqueda coseno escaneo completo (search 387, selectTopK 30); identidad del codificador = sha256 del modelo cargado (InferenceService.kt:2242-2247) -> cambiar de modelo invalida índices; embeddings del MISMO modelo generativo (InferenceService.kt:430 engine.encode).
- RUNTIME_LIMITS.md: ctx 512-16384, tope de carga 4.10 GiB, mmap fallback, transcript de chat a archivos privados con promoción de temporales.
- Cloud opcional: cloud/prismatix (api.prismatix.ai) + Supabase auth -> no puramente offline en todas las rutas (inferencia: módulo opcional; verificar gating).

## OGAM / Off Grid AI (25ed01f) — MIT; v0.0.128 (package.json)
- RN; llama.rn fork npm:@ogai/llama.rn@0.13.0-b12722, whisper.rn, react-native-executorch, op-sqlite, background-downloader. Paquetes @offgrid/rag y @offgrid/speech = file:../shared/packages (NO incluidos en el repo -> UNVERIFIED en código). Pro (sync, TTS Kokoro) en paquetes de extensión no incluidos.
- Motores de texto: services/engines.ts TEXT_ENGINES=[liteRTService, llmService] (LiteRT + llama.rn), capacidades derivadas por motor.
- ASR: whisperService.ts (whisper.rn + RealtimeTranscriber), qwenAsrEngine.ts (Qwen3-ASR GGUF + proyector de audio mtmd vía llama.rn; ASR_CONTEXT_TOKENS 4096 ≈ "unos minutos" de audio, ~13 tokens/s del codificador).
- Residencia de modelos multimodalidad: services/modelResidency (budget.ts, residents.ts: veto del propietario para no expulsar un modelo en uso, p. ej. TTS reproduciendo), memoryBudget.ts (fracción segura por dispositivo/plataforma; iOS increased-memory-limit).
- RAG: services/rag (embedding.ts:11 all-MiniLM-L6-v2-Q8_0.gguf, modelo de embeddings dedicado; database.ts document_id = SHA-256 del archivo).
- Equipos vinculados: pairedComputerSearch.ts (búsqueda en Off Grid AI Desktop emparejado), remoteServerManager (servidores OpenAI-compatibles LAN: Ollama, LM Studio), docs/PERSONAL_MESH.md (sincronización directa sin relay, puerto 37878, cifrada, Pro), docs/VIDEO_GENERATION.md (trabajos OGAD remotos con mismo job ID en reintento -> recuperación).
- Imagen/video: stable-diffusion.cpp, local-dream (QNN), Core ML; native/video.
- README: Hexagon NPU experimental solo Q4_0/Q8_0, K-quant cae a CPU (afirmación del proyecto).

## Resto (proporcional)
- Open Edge AI core-app (345a921, 2026-05-22, MIT): Android RN shell + Kotlin com.openedgeai (LiteRT-LM 0.11.0 y MediaPipe tasks-genai/text/vision 0.10.35, android/app/build.gradle:124-127; LiteRtLmReflector por reflexión; EmbedManager MediaPipe TextEmbedder; VectorDBHelper SQLite; workers de indexado; GenerationForegroundService); iOS SwiftUI separado: Apple Foundation Models (AIEngineFoundationModelClient.swift) + LiteRT-LM xcframework compilado localmente (ios/Frameworks/README.md: Google no publica binario iOS). Último commit hace ~6 meses.
- SmolChat (af1ad0a, Apache-2.0): Kotlin/Compose; módulo smollm JNI llama.cpp (submódulo) con 7 variantes ARM por características CPU (smollm/src/main/cpp/CMakeLists.txt:125-134; selección SmolLM.kt:33-73 via cpu_features); stopCompletion 278; ASR Moonshine (llm/speech2text/MyTranscriber.java:9-10); módulo smolvectordb JNI (no referenciado por app/ en grep).
- ChatterUI (1753a4a, AGPL-3.0, v0.8.8): Expo/RN, cui-llama.rn 1.12.2; guardar/cargar caché KV de sesión (lib/engine/Local/LlamaLocal.ts:289-341) -> reanudación; modo remoto (APIs); iOS no disponible (README:48).
- OfflineLLM (e4ecda7, Apache-2.0 con banner ASCII): sin permiso INTERNET (app/src/main/AndroidManifest.xml:13-16); wrapper nativo adaptado de SmolChat (README:202); Vulkan opt-in (smollm/build.gradle.kts); importación GGUF manual.
- Local-LLM (1fcd95b, MIT, (c) Andriy Druk): fork personal de andriydruk/LMPlayground (README); llama.cpp submódulo fijado + parches; servidores remotos LM Studio/Ollama/llama-server con escaneo de red y Tailscale; medidor de KV real; TTFT.
- Pocket LLM local-llms-on-android (d3088b8, MIT): Kotlin; LiteRT-LM + ONNX Runtime + sherpa-onnx (pocket_llm_src/app/build.gradle.kts:115-164); servidor LAN OpenAI + Web UI; traductor offline (Pro Play); dictado Whisper; recuperación de carga interrumpida (README).
- HushAI (2f6f959, 2026-02-26, Apache-2.0): JNI mínimo solo llama.h, FetchContent llama.cpp tag b7446 (app/src/main/cpp/CMakeLists.txt:14-17); tiers Qwen3 0.6/1.7/4B por RAM (README).
- llmobi (f2bbeb7, Apache-2.0): llama.cpp + SQLite, accesos directos por modelo; catálogo vía API Cloudflare Workers (api/ wrangler.toml, schema.sql) -> dependencia de Internet para catálogo; native/llama.cpp.ref; VALIDATION.md.
- mobileLLM (de7b465, MIT): SwiftUI iPhone+Mac; Packages LLMEngineMLX (mlx-swift fork PrismML revisión fijada e40e0a5, Package.swift:18-21), LLMEngineLlama, LLMEngineApple; App/ContinuedProcessingBridge.swift BGContinuedProcessing (iOS 26) para trabajos largos; agentes; servicios online opcionales.
- OnDevice LLM / local-llm-ios (cc4e2d3, MIT + Apple Sample Code License en LICENSES/): MLX, llama.cpp, whisper.cpp (Services/Voice/WhisperService.swift:53-100 whisper_full), SFSpeechRecognizer on-device para archivo (AudioTranscriptionService.swift), RAG (Services/RAG), ModelResidency.swift (LLM+VLM simultáneos, prefetch page cache), RecoveryState.swift (modo recuperación tras cierre no limpio), APIs locales OpenAI/Anthropic/Ollama autenticadas + canal Mac emparejado (Services/Bridge, ARCHITECTURE.md:12,46), BackgroundAssets.
- Local AI Studio (09d43bc, 2026-03-12, MIT): el repo SOLO contiene README, LICENSE, .gitignore, .gitattributes (git ls-tree) -> código NO público pese a describir arquitectura MLX.
- Lantern (042c6d7, sin LICENSE): MLX Swift; DeviceCapability.swift:106 os_proc_available_memory; MemoryPressureMonitor.swift:38,54 (descarta contexto en warning, descarga pesos en critical/background); benchmark (TTFT, decode, pico memoria, 2 min sostenido cada 10 s con estado térmico, JSON/CSV) (README).
- MLC LLM (/tmp/ref141/mlc-llm ca62748, sparse, adquirido por otro agente; Apache-2.0): android/MLCChat + mlc4j (JSONFFIEngine.java, MLCEngine.kt, OpenAIProtocol.kt: protocolo OpenAI en proceso), ios/MLCChat + MLCSwift; mlc-package-config.json con estimated_vram_bytes por modelo (Phi-3.5, Qwen3, gemma-2) y librerías de modelo compiladas.
- Layla (sin código; App Store id6456886656, Layla Network Pty Ltd, v7.7.1): GGUF personalizado, Stable Diffusion, LiteRT imagen, Kokoro/Phonon/PocketTTS, conexión a PC/Layla Server/Cloud, flagship 8GB+ (afirmaciones del listado).
- Private LLM (sin código; App Store id6448106860, Numen Technologies, v1.9.18): "mlc-llm based inference engine", OmniQuant, Siri & Shortcuts, iPhone/iPad/Mac (listado). privatellm.app no accesible (allowlist).
- Locally AI by LM Studio (sin código; App Store id6741426692, Element Labs Inc, v1.67.0): "Powered by Apple MLX", Apple Foundation Models (1.65.0), LM Link E2E cifrado a LM Studio en computadora (1.57.0; blog lmstudio.ai/blog/locally-lm-link 2026-06-04: adquisición de Locally por LM Studio).
- Catálogos §128: awesome-mobile-llm lista Off Grid como alichherawalla/off-grid-mobile (URL anterior; §61 usa off-grid-ai/OGAM, que clona). Descubiertos (DEFERRED, sin verificar): Private Mind (Software Mansion, ExecuTorch), NobodyWho, Cactus, Runanywhere, react-native-litert-lm, OmniInfer, Lemonade.

## Producto y commits (ws/ai-apps)
- doc/knowledge-base/research/local-ai-applications-analysis.rst (nuevo; 13 secciones: inventario 22, clasificación §62 en 3 tablas, fichas profundas §5.1-5.5, otras §6, sin código §7, estrategias §8, declarado vs efectivo §9, aplicabilidad H-01..H-17 §10, licencias §11, propuestas §12, limitaciones §13).
- doc/knowledge-base/index.rst (fila research + toctree), doc/engineering/document-disposition.csv (fila PRESERVE/NONE) + .rst regenerado (population 282, problems 0).
- Commits: 39e6ad9 Add the local AI applications analysis; d35b050 Register the local AI applications analysis.
- sphinx-build -E -W rc 0; run_checks sobre d35b050 (árbol limpio): 7/7 PASSED (1142 passed, 16 deselected).

## Propuestas para autoridades compartidas (no modificadas)
1. reference-inventory: 22 apps + llama.rn a8b691b (dependencia de PocketPal).
2. SUP-P10: evidencia terna modelo-runtime-hardware (MNN README/llm.md); separar estimación previa / clasificación / benchmark sin adoptar categorías.
3. risk-list: ampliar R-39 (MNN, Off Grid Hexagon AP), R-31 (AiPaca proceso Android vs mobileLLM BGContinuedProcessing iOS 26), R-42 (identidad del codificador por vector, PrismLocal); riesgo nuevo: verificación de descarga solo tamaño+firma acepta modelo corrupto de igual tamaño (PocketPal).
4. capabilities: C19 anotar H-11 (Video Moment Finder) como alternativa junto a búsqueda textual sin inferencia; C09 H-01/H-05/H-06.
5. domain-dictionary: valorar "residencia de modelo", "identidad del codificador", "equipo vinculado".

## Limitaciones
- Sin API GitHub (403): fork/rename no verificables por API. Sitios layla-network.ai y privatellm.app no en allowlist -> fichas App Store.
- MNN sparse (source/ no leído). llama.rn leído en rc.12 (PocketPal usa rc.11+patch).
- Licencias de modelos y binarios de proveedor no verificadas.
