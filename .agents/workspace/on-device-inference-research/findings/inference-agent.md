# Hallazgos inference — ehangor 1.4.1 (Partes XII–XVII, §69–§97)

## Estado
- Worktree /tmp/w141-inference, rama ws/inference desde research/multimedia-and-local-inference (37c76d4).
- Adquisición de referencias en curso en /tmp/ref141/.

## Referencias adquiridas (2026-11-29, /tmp/ref141, depth 1, blob:none, sparse salvo omnivoice.cpp/cactus completos)
| nombre | URL | commit |
|---|---|---|
| llama.cpp | https://github.com/ggml-org/llama.cpp | 918fe468dbaae80bcdaf975c1b368023f2578ead |
| whisper.cpp | https://github.com/ggml-org/whisper.cpp | 79b11911d9d38c4be2fc7dc8b4efeff3324c090f |
| sherpa-onnx | https://github.com/k2-fsa/sherpa-onnx | 4ef1e51d7f177e426bf5e72243604b1249ec315c |
| LiteRT-LM | https://github.com/google-ai-edge/LiteRT-LM | 8ae00588de12a6b1ad30d06b6701da5ae67e0935 |
| executorch | https://github.com/pytorch/executorch | 48afcd7b824eb6e1a8e82c5916699c9a0812fa28 |
| mlc-llm | https://github.com/mlc-ai/mlc-llm | ca6274826acda36fc87c9f40218a8819318ff6bb |
| mlx | https://github.com/ml-explore/mlx | 6f36d7e7e099bc7927a0ac62f77e32d2bfa9359b |
| mlx-swift | https://github.com/ml-explore/mlx-swift | 00afc1ddefbd31b5440d6423ae7ad34941e13108 |
| cactus | https://github.com/cactus-compute/cactus | bb6ee020e6139b1fbd782fb6d7a9ecca4c80025b |
| omnivoice.cpp | https://github.com/ServeurpersoCom/omnivoice.cpp | a650381a67905fd6ad08b323ed026b042a07b623 (2026-11-17) |
- onnxruntime: clon FALLÓ (git: "could not read Username"; add_repo: sin acceso a microsoft/onnxruntime). Se usará documentación web (onnxruntime.ai) => evidencia documental solamente.
- omnivoice.cpp upstream identificado en VBP backend/engines/omnivoice_gguf/README.md:22 y scripts/build-omnivoice-tts.sh:79; VBP fija runtime 886fc079838ca7400cb2b42b36e2a65aa1daabe8 (quant_map.json _meta).

## §75 verificación (HF API ?blobs=true, sin descargar pesos)
- Fuente de la tabla: VBP mobile/contract/models.json (11 modelos). Tamaños y sha256 de TODOS los archivos coinciden con HF en las revisiones fijadas (script /tmp/scripts141inf/hfverify.py).
- Totales: zipformer-en-20M int8 43.6 MB; piper lessac medium 64.0; whisper tiny int8 103.6; base int8 160.6; supertonic3 int8 145.3; kitten fp16 166.9; kokoro int8 multi 177.2; zipvoice distill int8 186.9 (incl. vocos 54.2 desde GitHub release); pocket-tts int8 198.3; qwen3-1.7B Q4_K_M 1107.4; omnivoice 1390.7 = base Q8_0 656.4 + tokenizer F32 734.3 (id del catálogo dice q4-k-m: inconsistencia interna VBP).
- CONFLICT licencia OmniVoice: Serveurperso/OmniVoice-GGUF rev 3616093 card apache-2.0; main 0170941 (2026-09-09) cc-by-nc-4.0; k2-fsa/OmniVoice README: código Apache-2.0, modelo pre-entrenado CC-BY-NC (datos Emilia). VBP desktop README sigue diciendo Apache-2.0; catálogo móvil dice CC-BY-NC.
- Pocket TTS upstream kyutai/pocket-tts: cc-by-4.0, gated auto; checkpoints actuales 24l ~1.3 GB (inglés) / 672 MB (es, pt) -> 198 MB es la conversión int8 de sherpa, no la familia.
- Whisper tiny 37.76M params F32 (151 MB); int8 sherpa 103.6 MB (decoder int8 89.9 MB) => tamaño real >> params×8/8 = 37.8 MB.
- Qwen3-1.7B safetensors total 2,031,739,904 params BF16; Q4 teórico 1.016 GB vs Q4_K_M real 1.107 GB.

## Runtimes (observación de código/documental, commits arriba)
- llama.cpp MIT. include/llama.h: abort_callback "currently works only with CPU execution" (l.412-416); llama_load_mode MMAP/MLOCK/DIRECT_IO (l.208-215); lazy_mode (l.220-224); type_k/type_v KV cache EXPERIMENTAL (l.406-407); n_gpu_layers (l.338); progress_callback aborta carga (l.349-352); llama_state_seq_* (l.889-957); llama_model_free/llama_free (l.562/569). docs/build.md backends: CPU,BLAS,Metal,SYCL,CUDA,MUSA,HIP,Vulkan,CANN,ZenDNN,KleidiAI,OpenCL,WebGPU,OpenVINO,Hexagon. GGML_CUDA_FA_QUANTS: combinaciones K/V no compiladas caen a f16 con aviso (build.md:337). tools/quantize/README.md tabla Llama-3.1-8B (hardware no indicado): IQ3_XS 3.50 bpw 708 pp/71.7 tg < Q4_K_S 4.67 bpw 818/76.7; F16 pp 923 mayor que todos. "memory and disk requirements are the same" (l.165).
  Android: examples/llama.android lib (com.arm.aichat) InferenceEngineImpl.kt: System.loadLibrary("ai-chat") l.135, Dispatchers.IO.limitedParallelism(1) l.124, cancelación por bandera entre tokens l.118/240; JNI cpp/ai_chat.cpp (Java_com_arm_aichat_internal_InferenceEngineImpl_*), ggml_backend_load_all_from_path l.51; CMakeLists ABI arm64-v8a(KleidiAI)/x86_64; build.gradle.kts abiFilters l.19, GGML_BACKEND_DL/GGML_CPU_ALL_VARIANTS l.33-34. iOS: build-xcframework.sh (ios, macos, visionos, tvos; Metal), docs/xcframework.md, examples/llama.swiftui.
- whisper.cpp MIT. README Memory usage: tiny 75 MiB disco / ~273 MB mem; base 142 MiB / ~388 MB. WHISPER_CHUNK_SIZE 30 (include/whisper.h:36); abort_callback l.578; whisper_vad_params l.196-203 (samples_overlap, max_speech_duration_s); offset_ms/duration_ms/no_context/max_len/split_on_word l.496-513. Core ML encoder en ANE (README §Core ML). Android: examples/whisper.android LibWhisper.kt lee /proc/cpuinfo y elige libwhisper_vfpv4/_v8fp16_va (l.97-128), single-thread executor l.16; jni.c sin abort.
- sherpa-onnx Apache-2.0. Funciones: ASR, TTS, diarización, VAD, separación (spleeter/UVR), etc. Plataformas tabla README. c-api.h: SherpaOnnxGeneratedAudioCallback "Return 0 to stop early" (l.2528-2537); familias TTS vits/matcha/kokoro/kitten/zipvoice/pocket/supertonic (l.2443). JNI: sherpa-onnx/jni/common.h SafeJNI l.191-207 convierte excepciones C++ a Java. Kotlin System.loadLibrary("sherpa-onnx-jni"). build-ios.sh usa onnxruntime 1.28.2 xcframework estática de csukuangfj/onnxruntime-libs (l.9-19); build-android-*.sh shared/static libonnxruntime.
- LiteRT-LM Apache-2.0, v0.20.0. c/engine.h threading l.100-121: tras cancel la sesión NO se reutiliza; c/conversation.h:733-748 litert_lm_conversation_cancel_process solo solicita. Kotlin Config.kt Backend CPU/GPU/NPU l.140-158; NativeLibraryLoader.kt l.76. Formato .litertlm.
- ExecuTorch BSD. README: .pte por target, tabla plataformas/backends (Android XNNPACK/Vulkan/Qualcomm/MediaTek/Samsung; iOS XNNPACK/CoreML/MLX exp; etc.), compat .pte >=1 release; extension/android/jni/jni_layer_llama.cpp stop() l.570.
- MLC LLM Apache-2.0. Cuantizaciones q0f16,q0f32,q3f16_1,q4f16_1,q4f32_1,q4f16_awq (configure_quantization.rst:21); model_artifact_manifest.rst: estimated_device_memory_bytes = solo parámetros, cota inferior (l.88-91); android/mlc4j JSONFFIEngine.java abort l.32.
- MLX MIT (Apple silicon, unified memory, CUDA Linux); memory_management set_memory_limit/cache/wired. mlx-swift MIT: running-on-ios.md jetsam, Memory.cacheLimit.
- MNN Apache-2.0 (73d5297, clon ai-apps). README: core .so ~800KB Android; FP16/Int8; Metal/OpenCL/Vulkan/CUDA; MNN-Pocket-0.3B INT4 173 MB (afirmación del proyecto).
- omnivoice.cpp MIT. ABI C omnivoice.h ov_cancel_cb cooperativo entre chunks (l.133-136); defaults chunk_duration_sec 15, chunk_threshold_sec 30 (l.258; ARCHITECTURE.md:696-697), crossfade 0.3 s (ARCHITECTURE.md long-form). Backends CPU/CUDA/ROCm/Metal/Vulkan; buildtermux.sh (Android vía Termux, no app). Q8_0 del backbone Qwen3 612M.
- cactus Apache-2.0 (bb6ee02): ahora paquete Python (Needle/Whistle/Mirage); SDK general anterior => cactus-engine (PyPI), rama legacy. Sin bindings móviles en HEAD.

## Familias §71 (HF API / LICENSE raw, 2026-11-29)
- NLLB-200-distilled-600M cc-by-nc-4.0 (2.46 GB fp32 bin). MarianMT opus-mt-en-es/es-en apache-2.0 312 MB fp32; Xenova ONNX ~210-236 MB por archivo. m2m100_418M MIT 1.94 GB. madlad400-3b-mt apache-2.0, q4k GGUF 1.65 GB.
- Parakeet tdt 0.6b v3 cc-by-4.0, 627M params; q8_0 GGUF 714 MB; sherpa int8 ~670 MB (encoder 652). whisper.cpp incluye parakeet-cli.
- pyannote/speaker-diarization-3.1 MIT gated; community-1 cc-by-4.0 gated (seg 5.9 MB, emb 26.6 MB); pyannote-audio código MIT; sherpa pyannote seg 3.0 int8 1.5 MB; Sortformer 4spk v1 cc-by-nc-4.0 124M.
- Demucs código MIT (facebookresearch/demucs); sherpa: spleeter/UVR configs.
- EmbeddingGemma-300m gemma terms gated, 303M; GGUF Q8_0 329-334 MB, Q4_0 278 MB. paraphrase-multilingual-MiniLM-L12-v2 apache 118M (471 MB fp32). Qwen3-Embedding-0.6B apache.
- VLM: Qwen2.5-VL-3B qwen-research (no apache); Qwen3-VL-2B apache 2.13B; SmolVLM2-256M apache; Gemma 3n E2B gemma gated (litertlm int4 3.66 GB); gemma-4-E2B litert-community apache-2.0 (por SoC ~2.9-3.5 GB).
- LLM: Qwen3-0.6B/1.7B apache; Gemma-3-1b gemma gated; Llama-3.2-1B llama3.2 gated; SmolLM2-360M apache (onnx q4 388 MB); SmolLM3-3B apache.
- OCR: Tesseract Apache-2.0; PaddleOCR Apache-2.0 (PP-OCRv5 mobile rec 16.5 MB).
- VAD: silero-vad MIT (ONNX ~2.2 MB).
- TTS: Kokoro-82M apache (pth 327 MB); Kitten mini 0.1 apache (166 MB onnx); Supertonic-3 openrail; Piper: rhasspy/piper MIT (archivado), sucesor OHF-Voice/piper1-gpl GPL-3.0 (embebe espeak-ng); voces piper-voices card mit, es: es_ES davefx medium 63.2 MB, es_MX claude high 63.1 MB, etc.
- Qwen3-1.7B config: 28 capas, 8 KV heads, head_dim 128 => KV f16 114,688 B/token (cálculo, no medición): 4096 tok ≈ 448 MiB.
## §82 perfiles: sumas de catálogo VBP (MB decimales): ASR 103.6–160.6; +Qwen3 Q4_K_M = 1211.0–1268.0; +OmniVoice 1390.7 = 2601.7–2658.7. Coinciden con 100–160 MB / 1.20–1.26 GB / 2.60–2.66 GB salvo redondeo (1.27 vs 1.26).

## ehangor (OC, 37c76d4) para §86/§97
- UC-39 paso 4 y diseño §18.6 dan por existente «descarga reanudable»; en código solo yt-dlp continuedl (ehangor/media_extraction/yt_dlp_parameters.py:84); scripts/acquire_ffmpeg.py download() sin reanudación (l.149-159), sí sha256 (107-147) y staging+rename (182-202); checksum_cache.py (tamaño+fecha). => INF-20 CONFLICT menor.
- behavior-models §1.1: DC-18 sin modelo de estados → los 11 estados §84 son dimensiones distintas (confirma).
- JobKind solo EXPANSION/DOWNLOAD; FailureReason sin categorías de inferencia; JobStatus 7 estados.
- IDs provisionales §119 R-01..R-18 colisionan con risk-list R-01..R-18 → doc usa «§119 n.º nn»; el checker de requisitos rechaza R-43 inexistente.

## Producto
- doc/knowledge-base/research/on-device-inference-analysis.rst (+ toctree knowledge-base/index.rst, fila CSV + vista regenerada).
- Commit 2e7b5b2 "Add on-device inference research" en ws/inference.
- Comprobaciones acotadas verdes sobre el árbol: sphinx -E -W, check_links, check_compliance, check_requirements_model, document_disposition (282/282).
- run_checks: 7 gates PASSED sobre 2e7b5b2 (árbol limpio; 1142 passed, 16 deselected).

## Propuestas a autoridades compartidas: ver §17 del documento (diseño §18.6/UC-39 paso 4; risk-list nuevos IDs libres; diccionario; DC-18 revisión+auxiliares; BR-55(1) cuantización; reference-inventory 11 refs; §16.6 remitir; capacidades sin crecer).
## Pendiente: cualificación en dispositivo (Whisper tiny int8 sherpa vs whisper.cpp), ONNX Runtime clon/licencia, contrastar con vbp INF-04/INF-08.
