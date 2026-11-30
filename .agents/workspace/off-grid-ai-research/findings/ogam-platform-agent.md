# Hallazgos — agente ogam-platform (ehangor 1.4.2)

Producto: doc/knowledge-base/research/off-grid-ai-analysis.rst (worktree /tmp/w142-ogam-platform, rama ws/ogam-platform).

## Identidades verificadas (hito 1)
- OGAM local /tmp/ref141/OGAM: commit 25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90, árbol 4a7b299efe5490a8c035403dfba3bc413be1c423,
  fecha 2026-11-28 05:56:05 +0000, asunto "chore(beta): 0.0.128-beta.1 (build 1795840681)", clon superficial.
  ls-tree -r -t: 4038 = 3561 blob + 476 tree + 1 commit (submódulo pro -> mobile-pro @1674d818014776596a83e3427c20fea2d423a277).
  package.json version 0.0.128, engines node >=20.
- off-grid-ai/mobile-pro y off-grid-ai/shared: ls-remote pide credenciales (GIT_TERMINAL_PROMPT=0) -> no accesibles públicamente. No reintentado.
- Desktop: clonado --depth 1 en /tmp/ref142/ogam-desktop: commit fe1b086f7cb9855928287dd056614c59d5c9537d, árbol 6f885c17fd8ebac1ce21403f2d3527b7d6df91f9,
  2026-11-27 16:26:31 +0000 "chore: bump version to 0.0.61". 3530 entradas = 3250 blob + 279 tree + 1 submódulo pro -> desktop-pro.
  LICENSE = AGPL-3.0 (NO MIT). .nvmrc = 22. Tamaño 1,3 GB (supera presupuesto ~1 GB: capturas png/mp4 en docs/ y e2e/; registrado como limitación).

## Paquetes compartidos (hito 2) — nivel Inspeccionado salvo indicación
- package.json:42-53 12 deps file:../shared/packages/<p>. Repo hermano off-grid-ai/shared (NO accesible sin credenciales).
- package-lock.json:130-262: cada paquete name/version 0.0.1/license "AGPL-3.0-only" (Declarado en lockfile). 13º paquete transitivo
  @offgrid/automation (dep de sync; metro.config.js:22,135; setup-mobile lo construye por nombre). Deps transitivas declaradas:
  models->features,minisearch; rag->@langchain/textsplitters; sync->@noble/hashes,automation,failures,models,bonjour-service,tweetnacl,js-sha512;
  notes-editor->tiptap,marked; i18n bin offgrid-i18n, peer react.
- Versionado: 0.0.1 en todos; la versión efectiva es el commit de shared elegido por CI (rama coincidente o base; release usa shared-ref) -> no reproducible desde OGAM solo (inferencia).
- Consumo: Metro mapea a dist/ (metro.config.js:17-138), Jest a src/ para sync, design, writing, notes (jest.config.js:56-83); TS lee dist/.
- Importaciones reales en src/ (git grep): models 90 archivos (CATALOG, ModelEntry, Resident, ResidentType, splitGgufPartNames, mtpHeadForPrimaryFile, MobileWhisperCatalogModel,...),
  sync 35 (SyncEngine, RnTcpModule, RnZeroconf, hasProAccess, TransferredModelManifest), features 28 (modelReadiness, FEATURE_NAMES, Readiness),
  i18n 19 (t, activeLocale), rag 19 (rag/documents: StoredDocument, DocumentSource, searchRemoteComputer, splitCitations), speech 12 (transcriptionLanguages, whisperModelFor, planWavTrim, liveTranscriptParts),
  design 3 (COLORS_*, TYPOGRAPHY), ui 3 (sampleProgressRate), failures 2 (visibleToolText, taskReferenceFromResult); notes, notes-editor, writing: 0 en src/ (solo __tests__/pro y metro) -> consumidos por pro.
- Contratos inspeccionables sin shared: nombres de símbolos importados y su uso en src/, mocks/pruebas en __tests__, comentarios de metro.config.js. NO inspeccionable: implementación, firmas exactas (sin .d.ts).
- pro tiene stub (src/bootstrap/proStub.js -> module.exports=null; metro.config.js:138; jest.config.js:67-68 y proDependentTestPaths) -> build open-core declarado sin pro.
  shared NO tiene stub -> sin ../shared falla TS2307, depcruise no-phantom-deps y jest (comentario en .github/actions/setup-mobile/action.yml). => No existe construcción pública independiente (Inspeccionado; no Ejecutado).
- CONTRADICCIÓN licencias: OGAM LICENSE MIT, pero consume 12(+1) paquetes AGPL-3.0-only (declarado lockfile) y desktop es AGPL-3.0.

## Construcción y CI (hito 3)
- README.md:146-161 "git clone; npm install" + "Requires Node.js 20+" (Declarado); docs/ARCHITECTURE.md:1281-1313 igual pero URL antigua alichherawalla/off-grid-mobile. Ninguno menciona ../shared -> CONTRADICCIÓN con package.json file: deps (Inspeccionado).
- .github/actions/setup-mobile/action.yml: node-version '26' (comentario: node:sqlite ausente en 20, con flag en 22, segfault en teardown en 24 bajo --forceExit; 26 lo corrige) -> Node 26 es requisito de la suite Jest RAG (harness sqliteFake.ts), no del runtime de la app. package.json engines >=20. Desktop .nvmrc 22.
  Con private-token (PRO_SUBMODULE_PAT): elige rama coincidente de mobile-pro y shared (ls-remote --exit-code), checkout pro y off-grid-ai/shared en ../shared, npm ci en shared, build de cada paquete consumido (tsup), caché por commit de shared. Sin token: no pro y NO shared.
  CONTRADICCIÓN: jest.config.js:3-10 afirma que open-core CI sin PAT queda verde con stub de pro; setup-mobile dice que sin shared fallan TS2307, depcruise y jest. -> la construcción "open-core" depende de shared privado.
- ci.yml: jobs gates(actionlint, eslint, tsc --noEmit, depcruise, knip, test-native-video.sh C++), jest 8 shards (--maxWorkers=1 --workerIdleMemoryLimit=1GB, NODE_OPTIONS 4096; motivo: --runInBand creció heap 0.4->6.3 GB; paralelo flaky por CPU; ref b18e65f5, 2dbf3e75), coverage merge (scripts/merge-coverage.js; umbrales en job único), android (JUnit), ios (macos, XCTest), changes (filtra native/video), video-android/ios (build desde fuente), ci (agregador). Consolidación: antes 4 jobs con setup duplicado que derivó (uno perdió PRO_SUBMODULE_PAT y nunca provisionó shared); Jest serial 37 de 55 min. Android Lint 68 min -> sacado de CI (local). Build Android NO en CI (runner colgado 3h+), gate local.
  testSequencer scripts/jest-sequencer.js equilibra shards por tiempos (scripts/jest-timings.json).
- release.yml: pro-ref = commit fijado del submódulo, shared-ref main (NO fijado) -> publicación no reproducible respecto de shared (inferencia).
- engine-updates.yml: bot actualiza engines con PRO_SUBMODULE_PAT, pro-ref main, shared-ref main.
- setup-android: Java 17, NDK 27.1.12297006, runtime de vídeo stable-diffusion.cpp + Hexagon SDK en Docker (scripts/video/build-hexagon.sh).
- Artefactos en Git (no LFS): assets/ggml-hexagon/*.so (5, ~1 MB), assets/qnnlibs (21 .so, ~200 MB total aprox), all-MiniLM-L6-v2-Q8_0.gguf 25 MB, nsfw_384_xnnpack_fp32.pte 22.6 MB, index.android.bundle 1.7 MB (bundle JS compilado versionado). .gitattributes LFS solo releases/*.apk.

## Engine Packs (hito 4)
- Concepto: paquete de binarios llama.cpp (librnllama*.so + htp/libggml-htp-v*.so) por ABI, React Native y "bridge" de llama.rn; NO pesos. Solo Android.
- src/services/enginePacks/manifest.ts: manifiesto firmado ed25519 (tweetnacl), PACKAGES @ogai/llama.rn|@offgrid/llama.rn, schema 1, hosts permitidos mobile-runtime.getoffgridai.co y github.com, sha256 del zip y de cada archivo, librnllama.so obligatorio, rutas sin '..'; compareEngineVersions (bN por número). index.ts:27 manifestUrl https://mobile-runtime.getoffgridai.co/android/manifest.json; testPrompt -> accept/reject.
- EnginePackStore.kt: state.json atómico (tmp+rename); trial con MAX_TRIAL_LAUNCHES=2; re-verifica sha256 en cada arranque; rechaza archivos extra; rechazados nunca se reinstalan; mismatch RN/bridge/ABI -> descarta. EnginePackBoot.kt: Application.onCreate antes de RN -> RNLlama.setEnginePackDir (API del fork; no inspeccionable sin node_modules).
- running.ts: runningLlamaBuild; catálogo minLlamaBuild compara build del engine -> acopla modelo con versión de motor.
- EnginePackStoreTest.kt (13 casos, aserciones sobre BootChoice/estado; usa archivos temporales con contenido falso): Cubierto por pruebas (no ejecutado).

## Model Routing (hito 5)
- docs/design/MODEL_ROUTING.md: "Status: proposal, for review · Last updated 2026-06-20" (Declarado). Ejes: Generation target (text|image) vs I/O modality (STT/TTS, no destino). Propone modelOrchestrator.orchestrateTurn + residency manager + clasificador SmolLM2-135M fijado + gate "≥2 modelos".
- Implementado (Inspeccionado): src/screens/ChatScreen/useChatGenerationActions.ts:307-333 resolveTurnKind (recordedKind replay gana; forceVideoMode; imageEnabled=false->text; isVideoRequest de @offgrid/models si no manual y videoSeam.available; si no shouldRouteToImageGenerationFn); :336-450 manual->solo force; sin modelo de imagen seleccionado->text sin clasificar (equivale al gate); sin modelo de texto -> SmolLM2 si existe, si no heurística y ensureDefaultClassifier en segundo plano; autoDetectMethod 'llm' usa clasificador. intentClassifier.ts: caché 100 entradas (Map, desaloja 20%), IMAGE_PATTERNS/TEXT_PATTERNS, default 'text'; classifyToolsNeeded regex para herramientas.
  classifierModel.ts CLASSIFIER_REPO bartowski/SmolLM2-135M-Instruct-GGUF; classifierProvisioning.ts autoprovisión.
- NO implementado: modelOrchestrator/orchestrateTurn (git grep vacío en src y __tests__). Fase 3 "pinned classifier": no verificado aquí (ver ogam-resources). Ampliación: aparece "video" como tercer destino no previsto en el diseño.
- Engine/placement: modalityPlacement.ts placeOtherModalities: embeddings GPU solo si coseno>=0.99 con CPU y más rápido (medido); video Android con Adreno -> CPU (Hexagon da salida constante en Wan, Adreno crashea); imagen según variante instalada (qnn->NPU, coreml->NPU, sd->gpu iOS/cpu Android, por defecto MNN CPU Android/CoreML iOS); stt whisper.cpp gpu iOS/cpu Android (declarado en código, no medido); tts ExecuTorch CPU. LLM_PLACE cpu/opencl/metal/htp. ModalityPlacement/MobileBackend tipos de @offgrid/models (contrato compartido con desktop, no inspeccionable).
- Pruebas: __tests__/unit/services/intentClassifier.test.ts (68 refs), __tests__/integration/chat/noImageModelDrawSend.guard.test.ts.
- ehangor: el propósito de operación es explícito (transcribir, traducir...) -> no procede clasificador de intención. Reutilizable conceptualmente: separar destino de generación vs modalidad de E/S; registrar el tipo de turno para que la repetición sea determinista (recordedKind) ~ reproducibilidad de Attempt; placement medido con verificación de equivalencia (coseno) antes de usar acelerador.

## Aceleración / Hexagon / QNN (hito 6)
- HARDWARE_ACCELERATION_STRATEGY.md: "Status: proposal / architecture reference (evidence-verified)"; gate "React Native binding is mandatory"; propone onnxruntime-react-native (NO en app: package.json/Podfile.lock sin onnxruntime) y @offgrid/inference-router (no existe entre los 12). Doc dice executorch ^0.8.1; efectivo package.json ^0.11.1 / Podfile.lock 0.11.1, backends ["xnnpack"], libs phonemis, opencv (package.json:166-174).
- Efectivas (Inspeccionado): llama.rn = npm:@ogai/llama.rn@0.13.0-b12722 (fork; Podfile.lock llama-rn 0.13.0-b12722); whisper.rn ^0.7.4 (0.7.4); LiteRT-LM Android com.google.ai.edge.litertlm:litertlm-android:0.20.0 (android/app/build.gradle:228), sin módulo iOS (litert.ts "Android", isAvailable = !!NativeModules.LiteRTModule); ExecuTorch 0.11.1 (Kokoro TTS en pro; modelo nsfw_384_xnnpack_fp32.pte en assets); Core ML imagen iOS CoreMLDiffusionModule.swift + SwiftPM apple/ml-stable-diffusion 1.1.1 rev 5a170d29; LocalDream Android LocalDreamModule.kt ejecuta qnnlibs/libstable_diffusion_core.so (ELF PIE ejecutable, MNN enlazado; strings MNN_DATA_FORMAT) como proceso con LD_LIBRARY_PATH/DSP_LIBRARY_PATH/ADSP_LIBRARY_PATH (=runtimeDir) y --cpu => MNN, si no QNN; stable-diffusion.cpp (vídeo) compilado desde fuente con ggml Vulkan/OpenCL/Hexagon (android/app/src/main/cpp/CMakeLists.txt:26,66); ONNX Runtime: ausente.
- libggml-htp-v{73,75,79,81,85}.so: ELF 32-bit QUALCOMM DSP6; strings con rutas /home/runner/work/llama.rn-evergreen/llama.rn-evergreen/vendor/llama.cpp/ggml/src/ggml-hexagon/htp/*.c -> compiladas en CI de un repositorio "llama.rn-evergreen" (fork) desde llama.cpp vendorizado; commit llama.cpp exacto no determinado. sha256 prefijos v73 d600dbe6ffa462ce, v75 e36a36f7b455302d, v79 ea0e97d2eeee96bc, v81 62160e6cf33b4105, v85 83b637a23f6d4d50. Sin archivo de procedencia/licencia en repo (third_party/README.md solo LFM). Licencia del código fuente ggml MIT (upstream) — la del binario y su toolchain Hexagon SDK: no verificada.
  Divergencia docs: GPU-ACCELERATION-INVESTIGATION.md:302-307 y PERFORMANCE_IMPROVEMENTS.md:27 listan v69..v81 (sin v85) y HTP_ENABLED=false; código: src/config/featureFlags.ts:13 HTP_ENABLED = true.
- qnnlibs: libQnnHtp.so, libQnnSystem.so, libQnnHtpV{68,69,73,75,79,81}{,Skel,Stub}.so + libstable_diffusion_core.so (21). Binarios Qualcomm QNN (aarch64 + DSP6 Skel). Versión QNN no determinada por strings. Licencia/procedencia no declaradas en repo -> Restringido/UNVERIFIED. Uso exclusivo: LocalDream (imagen). Copiados de assets a runtimeDir con setExecutable (LocalDreamModule.kt ~253-281).
- Selección LLM HTP: llmHelpers.ts:27 HTP_DEVICES=['HTP0','CPU'] (CPU explícito: sin él, lista sin coincidencias -> llama.rn usa OpenCL por defecto y driver Adreno mataba la app); contextUsesHtp verifica si el contexto aterrizó en NPU; initContextWithFallback 2 intentos. hardware.ts:30 8gen1 SM8450/SM8475; :366 hasNPU = qualcomm && qnnVariant; :508 hasNpu = HTP_ENABLED && soc.hasNPU. utils/acceleration.ts:6-18 ACCELERABLE_QUANTS Q4_0,Q8_0 (HTP repack Q4_0/Q8_0/MXFP4; K-quant corre en CPU silenciosamente; OpenCL Q4_0/Q6_K). README.md:92 Gemma garbled en HTP (Declarado). Riesgo resultados incorrectos: Gemma garbled (LLM), Wan constante (vídeo) -> modalityPlacement fuerza CPU.
- Video Hexagon: parches scripts/video/android-hexagon*.patch renombran libggml-htp -> liboffgrid-video-htp-v* (aislar del de llama.rn); precision patch en supports_op.

## Documentación de ingeniería §55 (hito 7)
- ARCHITECTURE.md (1375 l.) y standards/CODEBASE_GUIDE.md (2238 l.): 0 menciones de LiteRT, HTP, residency, engine pack, @offgrid, Kokoro, Personal Mesh -> DESACTUALIZADOS respecto del código (Inspeccionado por conteo grep). ARCHITECTURE tabla Platform Support sin LiteRT/HTP; build guide URL antigua. CODEBASE_GUIDE §10 lista pruebas antiguas.
- MEMORY_TEST_MATRIX.md: criterio "cubierto" = prueba de integración en __tests__/integration/ que maneja el stack real con fakes en la frontera del dispositivo y aserta sobre superficie renderizada; pruebas unitarias del planificador NO cuentan (16 ago 2026: 28 pruebas en __tests__/integration/memory/). §7 ejes delgados: iOS 6 vs Android 25; backend no cambia estimación (sin prueba); tier de dispositivo no eje. Shortlist sin cubrir: longitud de contexto decide el ajuste; acuerdo estimación consultiva vs autoritativa (1.5x vs 2.2x texto); embedding como residente; swap de clasificador; no expulsar activo durante generación / TTS durante reproducción. Bloqueado por funciones inexistentes: rechazo con cifras, recomendación, señal de precarga fallida. (detalle de memoria -> ogam-resources)
- RESIDENCY_TEST_MISMATCHES.md: protocolo: cuando prueba no reproduce evidencia de dispositivo se registra (esperado/observado/traza/hipótesis: device-only, stale finding, harness gap, real divergence) en vez de forzar verde/rojo. Estados: 5 OPEN, 1 NARROWED; T119 y T118 RESOLVED; T015 HTP gibberish DEFERRED (native-only); T019 litert clamp drops tools; T021 mmproj estimate.
- GPU-ACCELERATION-INVESTIGATION.md (2026-04-22, "Investigation Complete"): §1 crash SIGSEGV Adreno 740 Android 15 con KV cuantizada en OpenCL (20 usuarios, 57 eventos 28 días - Declarado), solución quitar cache_type_k/v con OpenCL (f16); §2 HTP: dice HTP_ENABLED=false y libs v69-v81 -> desactualizado; compara con pocketpal-ai (device selection, mmap, parallel). Revisado "by Codex" al final.
- PERFORMANCE_IMPROVEMENTS.md (abril 2026): estado: Metal 99 capas; Adreno 0 por defecto; HTP no usado; n_threads=4; mejoras propuestas: activar HTP (cadena HTP->OpenCL->CPU, excluir SM7450 por llama.rn #279), subir GPU default, threads dinámicos... -> parcialmente superado (HTP activado hoy).
- DEVICE_TEST_FINDINGS.md (2026-07-11, OPPO CPH2707 SM8635, 11.8 GB): matriz backend: llama gguf CPU ok, GPU ok, NPU carga pero genera basura (B22); litert CPU falla Status 13 (B23, probablemente artefacto compilado GPU), GPU ok; B24 timeout 8000 ms GPU y offload parcial 24/36; B25 clamp 4096->880 elimina herramientas; B31 throttling térmico 30-47 s/token -> crash. Incluye sección CORRECTIONS ("I over-concluded") — práctica de retractación explícita.
  => evidencia de ejecución DECLARADA por el proyecto (un dispositivo), no reproducida.

## Pruebas §56 (hito 8) — Cubierto por pruebas (no ejecutado)
- LiteRTBackendFallbackTest (4): firstWorkingBackend(chain, try) -> una sola tentativa por nivel (evita apilar inits GPU largas -> ANR libGLESv2_adreno); aserta elegido y lista exacta de intentos; null si todos fallan. Implementación LiteRTModule.kt:212-227 NPU->GPU->CPU (skipGpu), timeouts por backend (NPU 90 s).
- LiteRTEngineCacheDirTest (6): resolveEngineCacheDir crea dir escribible, persiste contenido entre cargas, se recrea si el SO limpia caché, null (default del engine) si base null / no creable / no escribible.
- LiteRTTokenBudgetTest (9): clampMaxTokens(requested, availMb, modelMb) valores exactos (4096,6000,1500)->4096; (4096,3068,2000)->2000; (4096,2000,1800)->1024 piso; (4096,1850,1800)->333 sin forzar piso si sobrecomprometería; (4096,1700,1800)->1; nunca > requested; isUnusableContext(effective, requested).
- EnginePackStoreTest (13): ver hito 4.
- EmbeddingModelAssetTest (4): asset existe, >1 MB, magic "GGUF", noCompress (magia intacta). iOS EmbeddingModelBundleTests.swift (4) equivalente + copia a Documents.
- BlobChannelE2ETest (4): Robolectric sdk 34; host REAL de desktop empaquetado (scripts/blob-e2e/bundle-desktop-host.sh) en proceso node; sha256 byte a byte ambos sentidos; pairing ajeno rechazado; iPhone via harness. assumeTrue -> se OMITE si falta el bundle; ci.yml no ejecuta bundle-desktop-host.sh (git grep .github vacío) -> inferencia: en CI se omite. (Personal Mesh -> linked-devices)
- __tests__/contracts/ (10): contratos de módulos nativos y bindings (llama.rn, whisper.rn, CoreML vs LocalDream paridad, ragEmbedding, executorch libs). __tests__/specs/*.yaml (3).
- Distribución __tests__: integration 474, unit 319, pro 143, rntl 93, harness 58, device 34, hardening 20, contracts 10.

## CI §57 aplicabilidad (hito 9)
- depcruise reglas: no-circular, no-backward-layering-core, utils-stay-pure, engine-dip-no-concrete-in-ui, components-are-leaf-ui, core-not-to-pro-code, no-orphans, not-to-test-from-prod, not-to-dev-dep, no-phantom-deps, no-deprecated-core (0 violaciones, sin baseline). knip con entradas App.tsx, __tests__, pro/.
- C++: scripts/test-native-video.sh compila y ejecuta native/video/common/tests/*Test.cpp (GpuBudgetsTest.cpp) con c++ -std=c++17 -Wall -Werror.
- ehangor: ya dispone de 7 gates (format, lint, types, architecture, requirements, docs, tests) con un solo punto de entrada (tools.verification.run_checks) -> equivalente a "una definición compartida". Aplicable como conocimiento: (a) gates que no se ocultan entre sí (if: !cancelled()); (b) prueba omitida por precondición debe declararse (assumeTrue) y no contarse como evidencia; (c) prohibición de dependencia del núcleo hacia extensiones (core-not-to-pro) ~ regla de arquitectura existente. NO aplicable: sharding Jest, reciclaje de workers, caches de node_modules (no hay suite de ese tamaño).

## Escritorio (hito 10) — /tmp/ref142/ogam-desktop fe1b086f
- package.json: name off-grid-ai, productName "Off Grid AI Desktop", version 0.0.61, license AGPL-3.0-only, engines node ">=22 <23"; .nvmrc 22; setup-desktop node-version '22'. README descarga desde off-grid-ai/OGAD releases (nombre de repo distinto al clonado: posible renombrado; no verificado por API 403).
- Electron ^39.2.6, electron-vite, electron-builder 26.16.1: mac dmg+zip (electron-updater), win nsis-web, linux AppImage+deb (+snap/, msix/appx en build/).
- Dependencias compartidas: 14 file:../shared/packages (los 12 de móvil + automation + use) + ./packages/clipboard (propio) + devDep @offgrid/executorch-speech file:../executorch-speech + @offgrid/operator-ui github:off-grid-ai/ui-library#41d375bf (comentario setup-desktop: "private UI package"). Submódulo pro -> desktop-pro @3abd368077b13064f60942b8794386bec5e337c1. setup-desktop: CI_CROSS_REPO_TOKEN lee desktop-pro, shared y executorch-speech; "'false' builds core alone". electron.vite.config.ts:71-83 stub de pro (proExists) "Mirrors mobile/metro.config.js".
- Runtimes: procesos independientes (spawn) — src/main/llm/dedicated-llama-runtime.ts (llama-server; escalera de backends selectLocalEngines; demoteBackend en fallo GPU regex cuda/device lost; límite de reinicios en ventana 120 s; puerto privado libre), sd-server.ts, transcription/whisper-server.ts, tts-onnx.ts (helper). onnxruntime-node 1.30.0, kokoro-js 1.2.1, @huggingface/transformers 4.3.2, better-sqlite3(-multiple-ciphers). resources/engine-pins.json: llama.cpp ggml-org b12810 (8 sha256), Prism fork prism-b12232-f702476 (6), stable-diffusion.cpp master-1127-79dc7ca (3), whisper.cpp v1.9.5 (2), sherpa-onnx v2.0.3 (3), FFmpeg n9.0.2, MLX 0.32.4 ("Kev runtime" macOS); scripts/update-engine-pins.mjs mueve pins con sha256 publicados upstream. electron/coreml-sd (Swift package) imagen macOS.
- Diferencias: móvil = bindings en proceso (llama.rn JSI, whisper.rn, LiteRT-LM AAR, executorch); escritorio = binarios upstream fijados con sha256 ejecutados como servidores locales + ONNX Runtime. iOS app en Mac Apple Silicon (README.md:142 OGAM "runs natively ... via Mac Catalyst / iPad compatibility") usa los componentes iOS (llama.rn en proceso), NO los de Electron.
- Compatibilidad de datos: contratos compartidos @offgrid/models (ModelEntry, catálogo "Same shape as desktop's entries" catalog/README.md), @offgrid/sync; BlobChannelE2ETest prueba formato de transferencia contra host real de desktop. Base de datos: móvil op-sqlite (fts5) vs escritorio better-sqlite3 -> compatibilidad a nivel de protocolo de sync, no de archivo (inferencia).

## Contradicciones adicionales (hito 11)
- Kokoro: HARDWARE_ACCELERATION_STRATEGY.md afirma iOS Kokoro -> executorch CoreML -> ANE "(exists)"; código modalityPlacement.ts:~84 "On-device voices (Kokoro) run on the CPU through ExecuTorch on both platforms"; package.json react-native-executorch backends ["xnnpack"] -> inferencia: sin backend Core ML configurado.
- ehangor run_checks.py:245-249 se detiene en el primer gate que falla (stop-on-error, "not run"); OGAM ci.yml ejecuta todos los gates con if: !cancelled(). Alternativa documentable, no decisión.
- LICENSE OGAM: MIT, Copyright (c) 2026 Mohammed Ali Chherawalla. native/video/RUNTIME-LICENSE: MIT (c) 2023 leejet (stable-diffusion.cpp). third_party/LFM-Open-License-v1.0.txt: modelo LFM3-VL-2B empaquetado como Play AI packs (android/chat_model, chat_mmproj). docs/pro-licensing-plan.md: Pro por clave (Keygen+RevenueCat).

## Documento producido (hito 12)
- doc/knowledge-base/research/off-grid-ai-analysis.rst (16 secciones; hallazgos OGP-01..OGP-22; etiquetas citables:
  knowledge-base-research-off-grid-ai-analysis, ...-hexagon-qnn (§9), ...-engine-packs (§10)). Otros agentes: citar por ruta /knowledge-base/research/off-grid-ai-analysis.

# PROPUESTAS INTEGRABLES

## 1. Fila CSV de disposición (doc/engineering/document-disposition.csv; insertada tras multiplatform-organization-analysis en la verificación local)
knowledge-base/research/off-grid-ai-analysis.rst,"Investigar de forma diferencial la organización, los paquetes compartidos, la aplicación de escritorio, la construcción y las dependencias privadas, el enrutamiento, la aceleración, Hexagon y QNN, los Engine Packs, la documentación de ingeniería, las pruebas, la CI y las licencias de Off Grid AI, con evidencia y disposición por hallazgo",Canónica,"Nuevo en la instrucción ehangor 1.4.2 (Partes IV, VI y X: §17–§21, §32–§36, §55–§57; §144–§145), 2026-11-29: análisis estático sin ejecución",PRESERVE,doc/knowledge-base/research/off-grid-ai-analysis.rst,NONE,"Investigación especializada: la investigación profunda de OGAM (§160) no cabe en el análisis de aplicaciones de IA local (22 aplicaciones, ficha comparativa) ni en el inventario; amplía su evidencia sin duplicarla y la citan las demás investigaciones de OGAM de la 1.4.2 por ruta","Referencias en /tmp no persistentes (la evidencia queda en rutas, líneas y commits); repositorios privados shared y mobile-pro no inspeccionables; propuestas sin aprobar",Construcción con `-W`; enlaces del verificador
(Después: regenerar document-disposition.rst UNA vez con document_disposition --output, por la coordinación.)

## 2. Entrada de índice (doc/knowledge-base/index.rst)
- Fila research/ (línea 30): añadir tras el enlace de «Organización multiplataforma, construcción y distribución»:
  , :doc:`Off Grid AI: plataforma, aceleración e ingeniería </knowledge-base/research/off-grid-ai-analysis>`
- toctree: añadir `   research/off-grid-ai-analysis` tras `   research/multiplatform-organization-analysis`.

## 3. Inventario de referencias (doc/knowledge-base/research/reference-inventory.rst, §14)
### 3a. Tabla «Identidad, revisión y disponibilidad (campos 1 a 13)» — sustituir la fila de Off Grid AI y añadir la del escritorio
   * - **Off Grid AI**. off-grid-ai, OGAM (Android, iOS), versión 0.0.128
     - ``https://github.com/off-grid-ai/OGAM``
     - ``/tmp/ref141/OGAM``
     - ``main`` en ``25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90`` (commit; árbol ``4a7b299efe5490a8c035403dfba3bc413be1c423``)
     - 2026-11-28
     - limpio; superficial (1 commit); 4038 entradas = 3561 blobs + 476 árboles + submódulo ``pro`` → ``off-grid-ai/mobile-pro`` en ``1674d818014776596a83e3427c20fea2d423a277`` (privado, no accesible)
     - Copia de trabajo completa; documentación: 948 rutas en ``docs/``; pruebas: 1191 rutas en ``__tests__/`` más 19 JUnit y 3 XCTest (por nombre, no ejecutadas); dependencias: 12 paquetes ``@offgrid/*`` (+``automation``) en ``off-grid-ai/shared`` (privado, no accesible), ``@ogai/llama.rn`` 0.13.0-b12722, ``whisper.rn`` 0.7.4, ``react-native-executorch`` 0.11.1, ``litertlm-android`` 0.20.0
     - MIT (código del repositorio); paquetes ``@offgrid/*`` AGPL-3.0-only (declarado en ``package-lock.json``); ``qnnlibs`` y ``libggml-htp`` sin licencia declarada; LFM3-VL-2B con LFM Open License v1.0
   * - **Off Grid AI Desktop**. off-grid-ai, desktop (macOS, Windows, Linux; Electron), versión 0.0.61
     - ``https://github.com/off-grid-ai/desktop`` (publica en ``off-grid-ai/OGAD``; relación no verificada)
     - ``/tmp/ref142/ogam-desktop``
     - rama por defecto en ``fe1b086f7cb9855928287dd056614c59d5c9537d`` (commit; árbol ``6f885c17fd8ebac1ce21403f2d3527b7d6df91f9``)
     - 2026-11-27
     - limpio; superficial (1 commit); 3530 entradas = 3250 blobs + 279 árboles + submódulo ``pro`` → ``off-grid-ai/desktop-pro`` en ``3abd368077b13064f60942b8794386bec5e337c1`` (privado)
     - Copia de trabajo completa (1,3 GB por capturas); dependencias: 14 paquetes ``@offgrid/*`` de ``shared`` (privado), ``@offgrid/operator-ui`` (privado), ``onnxruntime-node`` 1.30.0; motores fijados con SHA-256 en ``resources/engine-pins.json`` (llama.cpp b12810, whisper.cpp v1.9.5, sherpa-onnx v2.0.3, stable-diffusion.cpp master-1127-79dc7ca, MLX 0.32.4, FFmpeg n9.0.2)
     - AGPL-3.0-only
### 3b. Tabla «Conocimiento y disposición (campos 14 a 20)» — sustituir la fila de Off Grid AI y añadir la del escritorio
   * - Off Grid AI
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`; :doc:`Off Grid AI: plataforma, aceleración e ingeniería </knowledge-base/research/off-grid-ai-analysis>`
     - H-06, H-12, H-13, H-15; OGP-01 a OGP-22
     - Residencia de varios modelos; índice semántico; Engine Packs; capas de compatibilidad; colocación verificada por modalidad
     - Sin construcción pública independiente (``shared`` privado); binarios de proveedor sin procedencia declarada; aceleración HTP con salida incorrecta declarada
     - Repositorio: permisiva, copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING``. Paquetes ``@offgrid/*``: copyleft fuerte (AGPL-3.0), solo conocimiento conceptual (cambio §162, OGP-21)
     - ``@ogai/llama.rn`` publicado; ``llama.rn-evergreen``; licencias QNN y modelos incluidos
     - Profunda (1.4.2)
   * - Off Grid AI Desktop
     - :doc:`Off Grid AI: plataforma, aceleración e ingeniería </knowledge-base/research/off-grid-ai-analysis>`, §4
     - OGP-06, OGP-07, OGP-21
     - Motores como procesos con *pins* SHA-256; escalera de *backends*; límite de reinicios
     - Dependencias privadas (``shared``, ``desktop-pro``, ``operator-ui``, ``executorch-speech``)
     - Copyleft fuerte (AGPL-3.0): solo conocimiento conceptual; no se copia la expresión; ``EXTENDS_EXISTING``
     - Relación ``desktop``/``OGAD``; integración MLX
     - Inicial (1.4.2)
(Nota: la columna «Profundidad en la 1.4.1» puede requerir renombrarse/ampliarse para 1.4.2: decisión del coordinador.)

## 4. Riesgos (doc/project-management/risk-list.rst) — propuestas, no aprobadas
- Ampliar R-39: «Un acelerador puede aceptar el modelo y producir salida incorrecta sin error (Off Grid AI: Gemma en Hexagon HTP, B22 en SM8635; Wan constante en Hexagon); detectar NPU y cargar no prueba corrección» (off-grid-ai-analysis §8, §9; OGP-11, OGP-14).
- Ampliar R-37 / R-46 o riesgo nuevo: «Bibliotecas de proveedor (Qualcomm QNN, HTP) incorporadas sin procedencia, versión ni licencia registradas impiden auditar y redistribuir; acoplan la capacidad a un binario no reproducible» (OGP-13).
- Ampliar R-42: «registrar el tipo de operación y el backend efectivo (no el pedido) para que una repetición sea determinista y comparable» (OGP-08, OGP-15).
- Corroboración R-43 (térmico, DD OGAM B31) — sin cambio de texto obligatorio.

## 5. Otras autoridades (propuestas)
- SUP-P10 (supplementary-specification): evidencia adicional — colocación por modalidad con comprobación de equivalencia (coseno ≥ 0,99) antes de usar GPU (modalityPlacement.ts) y verificación de aterrizaje en NPU (llmHelpers.ts contextUsesHtp); capas de compatibilidad (§8).
- local-ai-applications-analysis.rst §9 fila «Hexagon solo acelera Q4_0/Q8_0»: pasar de AP a OC (utils/acceleration.ts:6-18) con referencia a off-grid-ai-analysis §9; fila RAG/MiniLM: «los doce paquetes @offgrid/* (no solo rag y speech) están en el repositorio privado shared».
- tools/verification (solo alternativa documental, sin cambio): ejecutar todos los gates y fallar al final frente a stop-on-error; distinguir pruebas omitidas por precondición.

## Limitaciones
- Nada ejecutado; DD = evidencia de dispositivo declarada por OGAM. shared, mobile-pro, desktop-pro, operator-ui: no accesibles; no intentado acceso con credenciales.
- node_modules no instalado: comportamiento interno de @ogai/llama.rn (setEnginePackDir, carga HTP) no inspeccionado.
- Desktop clone 1,3 GB (> presupuesto ~1 GB orientativo) por capturas de docs/e2e; no borrado (regla de no eliminar clones).
- API GitHub 403: relación desktop/OGAD no verificada.

## Métricas
- Hallazgos registrados: 22 (OGP-01..22). Nuevos: 17; corroborados/reutilizados de 1.4.1: 3 (OGP-01 identidad, OGP-12 Hexagon Q4_0/Q8_0, OGP-22 térmico); con corrección a 1.4.1 o instrucción: 2 (OGP-01 término árbol/commit, OGP-02 paquetes); no verificados/restringidos parcialmente: 3 (OGP-13 licencias binarios, OGP-20 CI omite E2E, licencias modelos); NOT_APPLICABLE (total o parcial): 5 (OGP-04, 05, 08 clasificador, 17, más lista §15).

## Verificación y commit (hito 13)
- Commit: 52c1d1d9eb45290679c7cebe7b668214959328e9 en ws/ogam-platform (1 archivo: doc/knowledge-base/research/off-grid-ai-analysis.rst, 899 líneas). git show --stat: no toca autoridades prohibidas.
- Siete gates (run_checks) con las propuestas 1 y 2 aplicadas SOLO en árbol de trabajo (CSV + index + document-disposition.rst regenerado localmente): format, lint, types, architecture, requirements, docs, tests = PASSED (1142 passed, 16 deselected). Después: git checkout -- de los 3 archivos.
- Sobre el commit limpio sin integración: check_links 0 rotos; sphinx -W avisa "document isn't included in any toctree" y document_disposition "missing row" -> esperado: dependen de las propuestas 1 y 2 (autoridades compartidas que integra la coordinación).
