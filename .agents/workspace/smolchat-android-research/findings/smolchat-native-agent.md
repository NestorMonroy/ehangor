# Hallazgos — agente smolchat-native (ehangor 1.4.2, Partes XI–XIII §58–§74, XVI §88–§90)

Worktree: /tmp/w142-smolchat-native (rama ws/smolchat-native desde research/model-resources-and-native-integration = 3a96c90).
Producto: doc/knowledge-base/research/smolchat-android-analysis.rst (autor único).

## Referencias (identidad verificada 2026-11-29)
- SmolChat-Android /tmp/ref141/SmolChat-Android: commit af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3
  (2026-11-15 09:26:52 +0530), árbol b7d2e3c1db51c22fdcdbe0675530d83228cc2494; `git ls-remote HEAD` = af1ad0a
  (sin avance remoto). 333 entradas (`ls-tree -r -t`), 236 rutas no-árbol = 234 blobs + 2 gitlinks.
  CORRECCIÓN §58: la instrucción llama «árbol» a af1ad0a; es commit.
- Gitlinks: external/llama.cpp -> 0ec4027a2a0183de87c007069adddc06e665f7de (2026-10-30, «opencl: add fwht (#31434)»);
  external/cpu_features -> 4539c9bfc334f65acdf9db346a7411b789bd542a (2026-09-30, cpu_features 0.11.0 en CMakeLists).
  .gitmodules: llama.cpp url github.com/ggerganov/llama.cpp (redirige a ggml-org); cpu_features url github.com/google/cpu_features.
- Adquiridos: /tmp/ref142/llama.cpp-0ec4027 (fetch --depth 1 del gitlink exacto; árbol 98da7d38716c646aa2a0f7bc97ddd00bd9bd137d; 223 MB);
  /tmp/ref142/cpu_features-4539c9b (árbol f2beff59b7b1233dc1f81a2c53a43fa94681d7e2; 1.4 MB). Justificación: /tmp/ref141/llama.cpp
  es 918fe46 (2026-11-28) y parcial (blob:none) — le faltan blobs de 0ec4027 sin fetch perezoso; no se modificó.
  google/cpu_features HEAD remoto = 4814778e45acc394b37ca0837441ad32a2305bb1 (≠ gitlink; no relevante para el análisis).
- Licencias: SmolChat Apache-2.0 (LICENSE); llama.cpp MIT (LICENSE «Copyright (c) 2023-2026 The ggml authors»); cpu_features Apache-2.0.

## Progreso
- [x] contexto, instrucción (§1–§6, §14–§16, §58–§74, §88–§90, §97–§99, §145, §153, §158, §161–§162)
- [x] previo 1.4.1: local-ai-applications-analysis.rst l.336-342, 923-926 (EXTENDS_EXISTING R-39), 1000-1001;
      reference-inventory.rst l.1021-1028, 1202-1209; /tmp/ctx141/findings/ai-apps.md l.16,112; VBP §10.3 l.672-675.
      La 1.4.1 solo registró: 7 variantes ARM + cpu_features, stopCompletion, Moonshine, smolvectordb no usado (grep). Nada sobre
      alcance real de flags, Vulkan, ciclo de vida, mmap, GGUFReader, benchmark, pruebas.
- [ ] módulos / build / variantes / Vulkan / API / ciclo de vida / JNI / bench / pruebas / documento / gates

## Hallazgos (progresivos)
- H-DOC-01 docs/update_llamacpp_submodule.md dice que el submódulo está en `llama.cpp` en la raíz; está en external/llama.cpp
  (.gitmodules). Inspeccionado. Divergencia documental menor.

### Hito 1 — módulos, construcción, variantes, Vulkan (2026-11-29)
- H-MOD-01 settings.gradle.kts:3,33-35 incluye :smolvectordb, :app, :smollm, :hf-model-hub-api. app/build.gradle.kts:95-96 depende SOLO de
  :smollm y :hf-model-hub-api. :smolvectordb incluido y construible (assembleRelease raíz lo construye) pero NO empaquetado ni usado por app
  (git grep sin coincidencias en app/). Inspeccionado. Corrobora 1.4.1 (que lo vio por grep). ALREADY_COVERED+precisión.
- H-MOD-02 hf-model-hub-api es java-library JVM puro (Ktor client okhttp) — pruebas JVM contra la API real de HF (red). Inspeccionado. Cross-ref agente model-acquisition.
- H-BLD-01 §62 verificado: smollm/build.gradle.kts:24 compileSdk 36; :25 ndk 27.2.12479018; :28 minSdk 26; :36 ANDROID_SUPPORT_FLEXIBLE_PAGE_SIZES=ON;
  :37 Release; :41 BUILD_SHARED_LIBS=ON; :47 c++_shared (comentario: libllama y libllama-common comparten libc++); :48-50 LLAMA_BUILD_COMMON=ON,
  LLAMA_CURL=OFF, GGML_LLAMAFILE=OFF; :66-70 Java/Kotlin 17; :75 CMake 3.22.1; :61 isMinifyEnabled=false. ALCANCE: app/build.gradle.kts:11-17
  repite compileSdk 36, NDK, minSdk 26 y añade targetSdk 36; app release isMinifyEnabled=true (R8) :41. smolvectordb: minSdk 24, sin c++_shared
  (STL por defecto c++_static), flexible page sizes ON. Sin abiFilters en ningún módulo => AGP construye las 4 ABIs del NDK (inferencia: comportamiento
  por defecto de AGP, no ejecutado). CI (.github/workflows/build.yml, build_and_release.yml): NDK r27c (= 27.2.12479018), JDK 17, assembleRelease,
  solo APK; NO ejecuta pruebas; no produce AAB ni AAR. Tag trigger 'v*' vs release-checklist «git tag <new-version-number>» (sin v): divergencia menor.
- H-BLD-02 flexible page sizes: el argumento CMake se pasa; la alineación efectiva de 16 KB de los .so no se verificó (sin NDK). Declarado/Inspeccionado, no Ejecutado.
- H-VAR-01 (CLAVE) smollm/src/main/cpp/CMakeLists.txt:4 add_subdirectory(llama.cpp) y :69-72 los 7+1+1 objetivos JNI enlazan llama, llama-common (compartidas).
  build_library (:38-44) compila SOLO LLMInference.cpp y smollm.cpp. Los -march (:125-134, :122) se aplican SOLO a esas dos unidades.
  ggml-cpu se configura en add_subdirectory con GGML_NATIVE=OFF (llama.cpp 0ec4027 ggml/CMakeLists.txt:105-107, cross-compiling),
  GGML_CPU_ARM_ARCH="" y GGML_CPU_ALL_VARIANTS=OFF => ggml/src/ggml-cpu/CMakeLists.txt:209-253 no añade -march: kernels a línea base del triple.
  set(GGML_CPU_KLEIDIAI ON)/GGML_OPENMP en build_library_arm64 (:87-94) son variables de ámbito de función posteriores al add_subdirectory y
  definiciones de compilación del objetivo JNI: no activan KleidiAI en ggml (opción por defecto OFF, ggml/CMakeLists.txt:153).
  ggml_cpu_has_dotprod/sve/matmul_int8 son de compilación (ggml-cpu.c:3836-3858).
  EJECUTADO (configuración CMake simulada en host, /tmp/exp142/smolchat/build-arm64-sim, compile_commands.json): -march aparece SOLO en
  smollm_v8* ; ggml-cpu, ggml-base, llama, llama-common sin -march; enlace de cada variante: libllama-common, libllama, libggml, libggml-cpu,
  libggml-base, libllama-common-base.a, -landroid -llog -lvulkan. clang 18 --target=aarch64-linux-android26 sin -march define __ARM_NEON y
  __ARM_FEATURE_FMA, NO DOTPROD/FP16_VECTOR/MATMUL_INT8/SVE. Limitación: simulación con compilador host (las sondas HAVE_* fallan por arquitectura),
  no NDK; las conclusiones de propagación de flags no dependen del compilador.
  => Las variantes optimizan (1) el código JNI y (2) el de integración; NO (3) llama.cpp, (4) kernels GGML ni (5) el procesamiento de tensores.
  CONFLICT con la caracterización 1.4.1 («siete bibliotecas … CPU ARM (dotprod, i8mm, SVE)», local-ai-applications-analysis.rst l.341, 923-926).
  Disposición anterior EXTENDS_EXISTING (R-39) -> se conserva EXTENDS_EXISTING pero con corrección de la interpretación (evidencia nueva).
- H-VAR-02 docs/build_arm_flags.md:46-51 describe compilar todas las fuentes de llama.cpp en un único objetivo con los flags: OBSOLETO respecto de
  CMakeLists.txt actual. La tabla Samsung M02 (:38-42) corresponde a ese diseño anterior; revisión, cuantización, hilos, repeticiones y ABI no constan.
- H-SEL-01 Selección: SmolLM.kt:30-101 bloque init del companion; carga smollm_cpu_features, getCPUFeatures() (CPUFeatures.cpp: cpu_features
  GetAarch64Info = /proc/cpuinfo «Features» OR getauxval HWCAP/HWCAP2, impl_aarch64_linux_or_android.c), comprobaciones por subcadena
  (String.contains) sobre lista separada por espacios; alias fp16<-fphp, dotprod<-asimddp (CPUFeatures.cpp:33-38). v8.2 = asimd&&crc32&&aes (heurística:
  AES/CRC32 no son marcadores de v8.2; AES es opcional) ; v8.4 = dcpop&&uscat. Emulador (Build.HARDWARE goldfish/ranchu) o ABI no arm => libsmollm.
  armeabi-v7a => smollm_v7a. Sin try/catch: UnsatisfiedLinkError => ExceptionInInitializerError de SmolLM (fallo, no fallback). Información
  incorrecta: infra-detección => variante menos específica (seguro); sobre-detección => posible SIGILL limitado al código JNI (porque ggml es común).
- H-VUL-01 Vulkan: CMakeLists.txt:71 enlaza «vulkan» al JNI; GGML_VULKAN no se fija (OFF por defecto, ggml/CMakeLists.txt:224); README.md:128 lo lista
  como trabajo futuro; LLMInference.cpp:27 ggml_backend_load_all() con GGML_BACKEND_DL=OFF no añade backends. Dependencia presente: sí (enlace);
  biblioteca enlazada: sí en la orden de enlace (DT_NEEDED en el .so final NO verificado); backend construido: no; disponible: no; seleccionado: no;
  inferencia ejecutada: no; rendimiento mejorado: sin evidencia. benchModel informa backends != CPU (LLMInference.cpp:381-396) => cadena vacía esperada.
- H-DOC-02 docs/integrating_smollm.md: menciona smollm.create (no existe; es load()), getResponse como Flow (es getResponseAsFlow; getResponse devuelve String).
  README.md:83 «cada chat instancia SmolLM»: SmolLMManager es @Single con una instancia (SmolLMManager.kt:42-44). Divergencias documentales.

### Hito 2 — API, parámetros, GGUFReader, mmap/mlock, ciclo de vida, JNI, benchmark, pruebas (2026-11-29)
- H-API-01 Flujo: SmolLMManager (@Single, app/.../llm/SmolLMManager.kt:42-44) -> SmolLM.kt (nativePtr Long, no @Volatile, :113) -> external
  (SmolLM.kt:334-365) -> smollm.cpp (Java_io_shubham0204_smollm_SmolLM_*) -> LLMInference (LLMInference.cpp) -> llama.cpp 0ec4027
  (llama_model_load_from_file, llama_init_from_model, sampler chain min_p/temp/dist, common_chat_templates_apply, common_tokenize,
  llama_decode, llama_sampler_sample, common_token_to_piece). Inspeccionado.
- H-API-02 verifyHandle usa Kotlin assert (SmolLM.kt:330-332; GGUFReader.kt:35,45). En ART las aserciones no se evalúan (inferencia:
  Class.desiredAssertionStatus de libcore) => sin guarda efectiva; JNI no comprueba nulos. EJECUTADO en host (HotSpot 21, arnés propio):
  getContextSizeUsed(0) => SIGSEGV en LLMInference::getContextSizeUsed (/tmp/exp142/smolchat/hs_err_null_*.log).
- H-API-03 storeChats: solo se consulta en stopCompletion (LLMInference.cpp:270-275); startCompletion añade siempre el mensaje de usuario (:133)
  y completionLoop añade la respuesta en EOG sin consultar _storeChats (:244-247; strdup filtrado por doble copia). => storeChats=false no impide
  acumular historial dentro de la instancia. Inspeccionado (no ejecutado). README.md:87-88 declara lo contrario para tareas.
- H-API-04 startCompletion borra la memoria KV en cada turno (:121) y reprocesa toda la conversación; n_batch = n_ctx (:49) => prefill en un
  único llama_decode no interrumpible (no hay abort_callback). Cancelación = cooperativa entre tokens: flow{} comprueba cancelación en emit
  (SmolLM.kt:268-280); getResponse() bloqueante sin cancelación (:290-301).
- H-PAR-01 InferenceParams (SmolLM.kt:147-156): minP 0.1, temp 0.8, storeChats true, contextSize null (GGUF o 1024), chatTemplate null (GGUF o
  plantilla ChatML por defecto), numThreads 4, useMmap true, useMlock false. App: valores globales DEFAULT_GLOBAL_* (SharedPrefStore.kt:21-27, contexto
  2048) y opción «tomar contexto del modelo» (EditChatSettingsScreen.kt:155,327-337) sin validación por memoria; hilos limitados por
  availableProcessors (:164). minP < 0.01 omite el muestreador (LLMInference.cpp:62-64). n_threads aplicado; n_threads_batch NO (queda
  GGML_DEFAULT_N_THREADS=4, llama-context.cpp:4053-4054; ggml.h:232) => los hilos elegidos no gobiernan el prefill. Sin validación de rangos.
- H-GGUF-01 GGUFReader.cpp: gguf_init_from_file(no_alloc=true) lee cabecera, KV y descriptores de tensores sin pesos; solo extrae
  <arch>.context_length (u32) y tokenizer.chat_template. No libera (no hay gguf_free ni close) => fuga por cada load (DownloadModelsViewModel.kt:97,165;
  SmolLM.kt:173). EJECUTADO (arnés Java propio + libggufreader host + GGUF sintéticos propios, /tmp/exp142/smolchat/run-gguf.log):
  válido u32 => 131072 (valor declarado, sin relación con viabilidad); sin arquitectura => -1 => null; context_length u64 => GGML_ASSERT abort
  (gguf.cpp:196) => proceso terminado; no-GGUF y truncado => handle 0 (gguf_init_from_reader rechaza magic / KV); con handle 0 y sin guarda
  => SIGSEGV en gguf_get_n_kv. Plantilla con emoji (UTF-8 de 4 bytes) => NewStringUTF en HotSpot devuelve contenido alterado
  (U+00F0 U+009F…, longitud 9); en ART NO verificado. Importación: comprobación de magic de 4 bytes (DownloadModelActivity.kt:237-243).
  Lectura ≠ validación estructural ≠ compatibilidad (arquitectura soportada, cuantización, memoria) ≠ ejecución ≠ cualificación.
- H-MEM-01 mmap/mlock: LLMInference.cpp:30-40 traduce a llama_load_mode MMAP/MLOCK/MMAP_MLOCK/NONE (llama.h:209-215). Por defecto MMAP
  explícito (no AUTO: omite la comprobación mmap_support de dispositivos, llama-model.cpp:1612-1620). use_mmap -> llama-model-loader.cpp:564;
  init_mappings(prefetch=true) -> MAP_POPULATE salvo rangos perezosos (llama-mmap.cpp:492-493) + madvise. mlock: llama_mlock::grow_to; el fallo
  de mlock es AVISO, no error (llama-mmap.cpp:724-733) => useMlock=true puede no bloquear nada sin que la app lo sepa. Liberación: llama_model_free
  en ~LLMInference. Presión de memoria: la app no implementa onTrimMemory/onLowMemory (git grep sin coincidencias); descarga solo en onStop de
  ChatActivity si no hay inferencia (ChatActivity.kt:271-277; ChatScreenViewModel.kt:285-292). Contraste OGAM: ver
  doc/knowledge-base/research/model-residency-and-memory-analysis.rst (agente ogam-resources); OGAM handleMemoryWarning bajo el lock FIFO
  (src/services/modelResidency/index.ts:102-106,129-146).
- H-LIFE-01 (CLAVE) Carreras/fugas en la ruta de chat (Inspeccionado; inferencia del investigador; NO ejecutado):
  (a) SmolLM.load asigna nativePtr sin cerrar el anterior (SmolLM.kt:178-189); switchChat y UpdateChatModel llaman loadModel() sin unload
  (ChatScreenViewModel.kt:812-823, 369-372) => la instancia LLMInference anterior (modelo + contexto KV) queda sin liberar.
  (b) unload(): cancel() no espera (SmolLMManager.kt:129-145) y close() libera mientras completionLoop puede estar en llama_decode =>
  uso tras liberar; después el finally llama stopCompletion(nativePtr=0) => desreferencia nula.
  (c) stopResponseGeneration pone isInferenceOn=false antes de que termine la llamada nativa (:252-257), lo que habilita unloadModel()
  (guardado solo por isInferenceOn).
  (d) getResponse cancela el job previo sin esperar (:164) => startCompletion nuevo y stopCompletion/completionLoop viejos concurrentes
  sobre el mismo LLMInference (vectores _messages/_response sin sincronización).
  (e) benchmark() lanza benchModel sin lock (:238-250) concurrente con generación posible.
  (f) load() cancela modelInitJob sin esperar (:83): dos loadModel nativos pueden solaparse y uno se pierde.
  Contraste dentro del mismo repo: OpenAIServerManager serializa con Mutex y cierra antes de cargar (server/OpenAIServerManager.kt:97,143,295,518,590-593).
  Contraste OGAM: nativeLane (src/services/whisperService.ts:63-70,110-118) documenta el mismo tipo de fallo (liberación con codificador en curso,
  SIGSEGV) y lo evita serializando; ModelResidencyManager.runExclusive (index.ts:129-146).
- H-JNI-01 SmolChat: nombres estáticos Java_io_shubham0204_smollm_* coinciden con paquete io.shubham0204.smollm; getCPUFeatures exporta las dos
  formas (SmolLM y SmolLM_00024Companion) para @JvmStatic (CPUFeatures.cpp:82-92). Sin RegisterNatives/JNI_OnLoad. EJECUTADO (host): nm -D muestra
  solo Java_* exportados (11 en libsmollm, 3 en libggufreader, 2 en libsmollm_cpu_features) por -fvisibility=hidden + JNIEXPORT; System.load +
  resolución por nombre funcionó desde clases Java propias con el mismo nombre binario. Host: libsmollm NO tiene NEEDED de libandroid/liblog/libvulkan
  (ld del host con --as-needed); en NDK/lld NO verificado. cpu_features se construye como libcpu_features.so (BUILD_SHARED_LIBS=ON) => .so adicional.
  R8: app minify=true; reglas por defecto de AGP conservan clases con métodos nativos (inferencia, no inspeccionado: sin SDK).
- H-JNI-02 VBP (e9a2a637): re-verificado: Java_com_voiceblueprint_mobile_local_NativeBridge_* (omni.cpp:5,6,23; llama.cpp:6,7) y ADEMÁS
  Java_com_voiceblueprint_mobile_local_NativeMp3Bridge_* (mp3.c:5,14,21,24) frente a clases com.devtunasoft.voiceblueprint.mobile.local
  (LocalEngine.kt:1,37; PhoneAudioExport.kt:10). git grep RegisterNatives|JNI_OnLoad: 0; ningún paquete com.voiceblueprint.mobile.*; CMakeLists sin
  alias/defsym (mobile/native/android/CMakeLists.txt:6-23). Sin binarios compilados. Disposición anterior UNVERIFIED (inferencia) se mantiene;
  amplía con NativeMp3Bridge (EXTENDS_EXISTING del §10.3). No se declara fallo de ejecución.
- H-BEN-01 benchModel (LLMInference.cpp:290-407): pp tokens id=1 en seq 0, tg tokens id=0 desde KV vacía, pl secuencias, nr repeticiones; media y
  desviación; errores de llama_process solo se registran (:319-321,339-341) y el tiempo se informa igual; sin calentamiento; pp > n_batch (n_ctx)
  falla en silencio; backend = backends registrados != CPU. App: 512/128/1/3 (SmolLMManager.kt:233-236); pantalla extrae la columna t/s
  (BenchmarkModelScreen.kt:70-83); sin persistencia, sin memoria, sin temperatura, sin identidad de dispositivo/modelo (sha). Prueba
  benchmarkModel_works solo comprueba texto no vacío. Contraste XeBench: ALREADY_COVERED en inference-qualification-analysis.rst §4.
- H-ARM-01 build_arm_flags.md:36-42 tabla Samsung M02: flags armv7 aplicados (según el propio documento :46-51) a todo llama.cpp en un único objetivo;
  diseño actual distinto. Sin revisión de llama.cpp, cuantización, hilos, repeticiones, varianza ni ABI de usuario. «armv7-a» = «<None>» sugiere que
  -march=armv7-a es el valor por defecto del triple; la diferencia la introducen -mfpu=neon-vfpv4 -mfloat-abi=softfp. Hipótesis (no verificadas):
  rutas NEON/FP16 de ggml en 32 bits menos eficientes en ese núcleo, coste de conversiones fp16, efecto del autovectorizador. Paradoja: el
  objetivo actual smollm_v7a usa precisamente la configuración más lenta, aunque hoy solo afecta al JNI. No extrapolar.
- H-TST-01 Pruebas: SmolLMTest.kt (androidTest) 4 pruebas con assert de Kotlin (no evaluado en ART => solo detectan excepciones/crashes); modelo
  fijo /data/local/tmp/smollm2-360m-instruct-q8_0.gguf; getContextSize_works espera 8192; contextSize=0 en setup (n_ctx del modelo; n_batch=min(n_ctx,0)
  => comportamiento no verificado). SmolVectorDBTests 1 prueba con assertEquals real. HFModelTests JVM (Gradle habilita aserciones) contra la red.
  ExampleUnitTest trivial. CI no ejecuta pruebas. Brechas: cancelación concurrente, cambio de modelo, close durante generación, corrupción de GGUF,
  presión de memoria, fallo nativo/recuperación, variantes de CPU/selección, seguridad (plantillas, rutas), calidad funcional, servidor, ASR.

## Documento
doc/knowledge-base/research/smolchat-android-analysis.rst (único autor). Etiqueta: knowledge-base-research-smolchat-android-analysis.
Secciones 1–24; hallazgos SC-VAR-01, SC-SEL-01, SC-VUL-01, SC-API-01/02, SC-PAR-01, SC-GGUF-01, SC-MEM-01, SC-LIFE-01, SC-JNI-01, SC-BEN-01,
SC-ARM-01, SC-TST-01, SC-DOC-01 (tabla §22). Cita el documento de ogam-resources por ruta literal (no :doc:, para no romper la construcción
si se integra en otro orden; la coordinación puede cambiarlo a :doc: tras integrar ambos).

## PROPUESTAS INTEGRABLES (no aplicadas en mis commits)

### 1. Fila CSV (doc/engineering/document-disposition.csv), insertar tras la fila de multiplatform-organization-analysis.rst
```
knowledge-base/research/smolchat-android-analysis.rst,"Investigar SmolChat-Android como referencia de integración nativa Kotlin–JNI–C++–llama.cpp en Android (módulos, construcción NDK y CMake, artefactos, variantes por CPU, Vulkan, contratos de inferencia, GGUF, mmap/mlock, ciclo de vida, JNI, benchmark y pruebas) con evidencia y disposición de cada hallazgo",Canónica,"Nuevo en la instrucción ehangor 1.4.2 (Partes XI–XIII, §58–§74, y XVI, §88–§90), 2026-11-29: análisis estático y experimentos aislados fuera del repositorio, sin construcción Android",PRESERVE,doc/knowledge-base/research/smolchat-android-analysis.rst,NONE,Investigación especializada: la 1.4.1 solo registró SmolChat en el análisis de aplicaciones de IA local; la profundidad nativa (§58–§74) no cabe allí sin mezclar responsabilidades,Interpretar inferencias del código como comportamiento observado en Android; desactualización respecto de nuevas revisiones de SmolChat o llama.cpp,Construcción con `-W`; enlaces del verificador
```
Luego regenerar document-disposition.rst UNA vez (coordinación).

### 2. Índice (doc/knowledge-base/index.rst)
- En la celda de la fila ``research/`` (l. 30), tras «:doc:`Organización multiplataforma, construcción y distribución </knowledge-base/research/multiplatform-organization-analysis>`,»
  añadir: «:doc:`Análisis de SmolChat-Android </knowledge-base/research/smolchat-android-analysis>`,»
- En el toctree, tras «research/multiplatform-organization-analysis» añadir la línea «   research/smolchat-android-analysis».

### 3. Inventario de referencias (reference-inventory.rst; campos del §14)
a) SmolChat (actualizar fila existente l.1021-1028):
   Identidad: shubham0204, SmolChat-Android | URL https://github.com/shubham0204/SmolChat-Android | Rama main | Commit af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3
   (2026-11-15) | Árbol b7d2e3c1db51c22fdcdbe0675530d83228cc2494 (corrige «árbol af1ad0a» de la instrucción: es commit) | Licencia Apache-2.0 |
   Submódulos: external/llama.cpp -> 0ec4027a2a0183de87c007069adddc06e665f7de; external/cpu_features -> 4539c9bfc334f65acdf9db346a7411b789bd542a
   (no inicializados en /tmp/ref141; adquiridos en /tmp/ref142) | Dependencias nativas: llama.cpp/ggml (MIT, con nlohmann/json y cpp-httplib MIT),
   cpu_features (Apache-2.0) | Disponibilidad: clon superficial /tmp/ref141/SmolChat-Android; ls-remote HEAD = af1ad0a (2026-11-29) |
   Investigaciones: 1.4.1 aplicaciones de IA local; 1.4.2 smolchat-android-analysis | Hallazgos: SC-VAR-01 (variantes JNI sin kernels
   optimizados), SC-LIFE-01 (carreras en cambio de modelo/close), SC-GGUF-01, SC-JNI-01 … | Aplicabilidad: referencia de integración nativa Android;
   no dependencia | Restricciones: sin construcción Android en el entorno; pruebas no ejecutadas | Disposición: EXTENDS_EXISTING (R-39) con corrección |
   Evidencia: INS + EJE (experimentos /tmp/exp142/smolchat, no Android).
b) Nueva fila: llama.cpp en la revisión del gitlink de SmolChat
   Identidad: ggml-org, llama.cpp (revisión fijada por SmolChat) | URL https://github.com/ggml-org/llama.cpp (gitmodules: github.com/ggerganov/llama.cpp) |
   Rama: — (gitlink) | Commit 0ec4027a2a0183de87c007069adddc06e665f7de (2026-10-30, «opencl: add fwht (#31434)») | Árbol 98da7d38716c646aa2a0f7bc97ddd00bd9bd137d |
   Versión ggml 0.28.0, libllama 0.8.0 (configuración CMake) | Licencia MIT | Disponibilidad /tmp/ref142/llama.cpp-0ec4027 (fetch --depth 1, 223 MB) |
   Relación: distinta de /tmp/ref141/llama.cpp (918fe46, 2026-11-28) | Investigación: smolchat-android-analysis §9, §10, §14, §15 |
   Hallazgos: GGML_NATIVE OFF en cruzado; variantes CPU solo con GGML_CPU_ALL_VARIANTS+GGML_BACKEND_DL (examples/llama.android) |
   Disposición: EXTENDS_EXISTING | Evidencia INS + EJE (configuración simulada).
c) Nueva fila: cpu_features
   Identidad: google, cpu_features 0.11.0 | URL https://github.com/google/cpu_features | Commit 4539c9bfc334f65acdf9db346a7411b789bd542a (2026-09-30) |
   Árbol f2beff59b7b1233dc1f81a2c53a43fa94681d7e2 | HEAD remoto 4814778e45acc394b37ca0837441ad32a2305bb1 (no usado) | Licencia Apache-2.0 |
   Disponibilidad /tmp/ref142/cpu_features-4539c9b (1.4 MB) | Investigación: smolchat-android-analysis §8 | Hallazgo: /proc/cpuinfo OR getauxval |
   Aplicabilidad: detección de extensiones de CPU (§91 de la instrucción, prioridad) | Disposición: EXTENDS_EXISTING (R-39) | Evidencia INS + EJE (host x86_64).

### 4. Riesgos (risk-list.rst) — propuestas, no nuevos IDs asignados por mí
- Ampliar R-39 (variabilidad de hardware): «Seleccionar una biblioteca por extensiones de CPU no garantiza que los kernels las usen: en
  SmolChat af1ad0a las siete variantes solo recompilan el JNI y ggml queda en ARMv8-A base (smolchat-android-analysis §9)».
- Ampliar R-33 (fallos nativos terminan el proceso): «Cancelar un trabajo no termina la operación nativa en curso; liberar un contexto sin
  esperar produce uso tras liberar (SmolChat SC-LIFE-01; OGAM nativeLane documenta el fallo equivalente)».
- Candidato nuevo (si la coordinación lo considera distinto de R-33): «Lectura de metadatos GGUF con tipos inesperados aborta el proceso
  (GGML_ASSERT) antes de cualquier validación; un catálogo que lea metadatos debe aislar o validar tipos».

### 5. Matriz diferencial §97 (autoridad que designe la coordinación)
Native Context Lifecycle | Necesidad: recursos nativos con propietario único y liberación segura | Contrato esperado: liberar solo sin operaciones en curso;
  cambio de modelo explícito; carga parcial sin fugas | Implementación existente (ehangor): cancelación de jobs; sin contextos nativos propios |
  Evidencia: SmolChat smollm.cpp:13-22 (carga parcial bien), SmolLM.kt:178-189 + ChatScreenViewModel.kt:812-823 (fuga), SmolLMManager.kt:129-145
  (close sin esperar) | Pruebas: ninguna en la referencia | Cobertura: Parcialmente cubierta | Restricciones: no ejecutado | Disposición: EXTENDS_EXISTING |
  Relación funcional: toda capacidad con inferencia local | Trabajo futuro: contrato de terminación de operación nativa antes de liberar.
Native Operation Serialization | Necesidad: operaciones incompatibles sobre un contexto serializadas | Contrato: la exclusión cubre la llamada nativa |
  Implementación existente: owner_token de salidas (no modelos) | Evidencia: SmolChat chat sin serializar vs servidor con Mutex
  (OpenAIServerManager.kt:97,143,295); OGAM nativeLane whisperService.ts:63-70,110-118 | Cobertura: Requiere ampliación conceptual |
  Disposición: EXTENDS_EXISTING | Trabajo futuro: decidir granularidad (contexto, modelo, recurso) sin crear una segunda cola (§99).
Backend Selection | Necesidad: elegir backend/variante con evidencia | Contrato: distinguir construido/disponible/seleccionado/ejecutado; variante de CPU
  verificada en los kernels | Implementación existente: SUP-P10 (principio) | Evidencia: SmolChat §9 (JNI-only), §10 (Vulkan enlazado sin backend);
  llama.android GGML_CPU_ALL_VARIANTS | Cobertura: Cubierta como principio; ampliación conceptual | Disposición: EXTENDS_EXISTING.

### 6. Matriz de construcción (para el agente product-platform)
| Artefacto | Herramientas/versión | ABI | Variantes | STL | Páginas 16 KB | CI | Pruebas en CI | Evidencia |
| SO (smollm) | NDK 27.2.12479018, CMake 3.22.1, clang NDK | arm64-v8a, armeabi-v7a, x86, x86_64 (sin abiFilters, INF) | 7 arm64 JNI + v7a + universal; ggml común sin -march | c++_shared | FLEXIBLE_PAGE_SIZES=ON (no verificado) | build.yml/build_and_release.yml (r27c) | No | INS + EJE simulado |
| AAR (smollm, smolvectordb) | AGP 8.13.0, Gradle wrapper | ídem | — | c++_shared / c++_static | ídem | No construido en CI | No | INS |
| APK (app) | AGP 8.13.0, Kotlin 2.0.0, JDK 17, R8 | ídem | — | — | — | Sí (assembleRelease, GitHub Releases) | No | INS |
| AAB | bundleRelease (no configurado en CI) | — | — | — | — | No | — | INF |
| JAR (hf-model-hub-api) | Kotlin JVM 17 | — | — | — | — | indirecto | No | INS |
| XCFramework/DYLIB/DLL | no en SmolChat; llama.cpp build-xcframework.sh / CMake | — | — | — | — | — | — | INS (existencia del script) |

### 7. Cambios a otras autoridades (propuestas)
- local-ai-applications-analysis.rst l.341 («CPU ARM (dotprod, i8mm, SVE)») y l.923-926: añadir «(solo en el JNI; ggml común sin esas
  extensiones, ver smolchat-android-analysis §9)», conservando la disposición EXTENDS_EXISTING (R-39) y su fecha (§162).
- voiceblueprintpro-analysis.rst §10.3: añadir NativeMp3Bridge (mp3.c:5,14,21,24 vs PhoneAudioExport.kt:10) y que no se encontraron
  RegisterNatives/JNI_OnLoad/paquete coincidente/alias de enlace; disposición UNVERIFIED sin cambio.
- on-device-inference-analysis.rst §12.5: nota «ALREADY_COVERED se conserva; evidencia nueva SmolChat SC-LIFE-01: cancelación de trabajo ≠
  terminación de la operación nativa» (§162: disposición anterior, evidencia nueva, fundamento, impacto, nueva disposición = sin cambio + ampliación).

## Métricas
Hallazgos nuevos: 11 (SC-VAR-01, SC-SEL-01 detalle, SC-API-01/02, SC-PAR-01, SC-GGUF-01, SC-MEM-01, SC-LIFE-01, SC-BEN-01, SC-TST-01, NativeMp3Bridge).
Reutilizados: 4 (XeBench, mmap 1.4.1 §12.2, INF-RT-3/R-33, llama.android ALL_VARIANTS 1.4.1 §8). Corroborados: 3 (smolvectordb no usado,
7 variantes + cpu_features, discrepancia VBP NativeBridge). Contradicción de interpretación: 1 (variantes ≠ aceleración de kernels).
No verificados: 6 (AAR real, 16 KB, DT_NEEDED vulkan en lld, ART NewStringUTF 4 bytes, RLIMIT_MEMLOCK Android, carreras en dispositivo).
No aplicables: 3 (storeChats, documentación desactualizada, UI de chat).

## Limitaciones / pendiente
Sin SDK/NDK (no descargado por instrucción): no hay AAR/APK/.so ARM. Experimentos solo en host x86_64 + HotSpot. Sin modelos (no autorizados).
Pendiente con dispositivo: estrés close/cambio de modelo con HWASan; objdump de libggml-cpu.so (sdot/smmla); tabla M02.

## Commits y verificación
- b9a35498e15863a91259d61102cc7990563f824e «Add SmolChat-Android native integration analysis» (rama ws/smolchat-native; solo doc/knowledge-base/research/smolchat-android-analysis.rst).
- Siete gates (run_checks) PASSED con las propuestas 1 y 2 aplicadas solo en el árbol de trabajo y document-disposition.rst regenerado en el árbol
  (no confirmado); después restaurados con git checkout. sphinx-build -E -W: rc 0. git show --stat HEAD: 1 archivo, ningún archivo prohibido.
- Sin el índice el documento queda huérfano: integrar la propuesta 2 junto con el commit.
