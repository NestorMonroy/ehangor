.. _knowledge-base-research-local-ai-applications-analysis:

==============================================
Aplicaciones de inteligencia artificial local
==============================================

:Responsabilidad: identificar, verificar y evaluar las aplicaciones de inteligencia artificial local de referencia (población inicial de 22), sus estrategias de integración y de ejecución y el conocimiento que aportan a ehangor, con la evidencia de cada afirmación y la disposición de cada hallazgo.
:Estado: análisis estático del 2026-11-29 (instrucción ehangor 1.4.1, Parte XI, §61 a §68, §128 y la parte de aplicaciones de §53). No se compiló ni se ejecutó ninguna aplicación, no se instaló ningún APK ni se descargó ningún peso de modelo: ninguna afirmación de este documento es un resultado de ejecución ni una prueba ejecutada. **Ampliado y corregido el 2026-11-29 (instrucción ehangor 1.4.2, Parte XVII, §92 y §93):** §14 compara de forma integral las referencias y OGAM frente a SmolChat; las correcciones de la 1.4.2 a las tablas de los §3, §4.1, §6, §8, §9, §10 y §11 conservan el texto anterior y se marcan «corregido en la 1.4.2» con su evidencia (§14.4).
:Fuentes: 19 repositorios públicos clonados en ``/tmp/ref141/`` (§2), ``mybigday/llama.rn`` como dependencia de PocketPal AI, el clon de MLC LLM adquirido para la investigación de inferencia, los catálogos de §128 y, para las tres aplicaciones sin código público, sus fichas oficiales de App Store y el blog oficial de LM Studio (§7). Solo se citan rutas, líneas, símbolos y commits; no se copia código.
:Alcance de la inspección: clones superficiales (``--depth 1``). No se leyeron enteros: se leyeron los archivos citados y en el resto solo se buscaron patrones. Las líneas citadas corresponden al commit indicado de cada repositorio.
:Relación con ehangor: insumo para NEED-02, NEED-04, NEED-05, NEED-07 y NEED-08, para C05, C09, C16, C17 y C19 del :doc:`modelo de capacidades </analysis/capabilities>`, para UC-33 a UC-39 del :doc:`modelo de casos de uso </requirements/use-case-model>`, para SUP-P10 y para R-31, R-33, R-37, R-38, R-39 y R-42 de la :doc:`lista de riesgos </project-management/risk-list>`. No es una decisión ni una selección de lenguaje, runtime, modelo ni arquitectura.

1. Propósito, población y límites
---------------------------------

**Propósito.** La instrucción 1.4.1 (§61) pide recuperar, verificar y evaluar 22 aplicaciones de inteligencia artificial local. Un documento especializado se justifica (§132) porque la población es nueva, su evidencia es de código en 19 repositorios externos y ninguna autoridad existente tiene la responsabilidad de describir aplicaciones de terceros con este detalle: el :doc:`inventario de referencias </knowledge-base/research/reference-inventory>` registra identidad y disposición, no fichas técnicas; el :doc:`análisis de requisitos </requirements/requirements-analysis>` registra los hallazgos funcionales de VoiceStudio y otras referencias anteriores; la :doc:`matriz canónica de aplicabilidad </knowledge-base/research/applicability-matrix>` cubre fundamentos y procedimientos, no aplicaciones. Este documento no crea una segunda base de conocimiento: sus propuestas para esas autoridades están en el §12.

**Población.** Las 22 aplicaciones de §61, más los dos catálogos de §128, usados solo para descubrir.

**Límites (§70).** ehangor no es una aplicación de chat ni un administrador genérico de modelos. Estas aplicaciones son casi todas aplicaciones de chat; su interés para ehangor está en los mecanismos (ciclo de vida de modelos, memoria, descarga, cancelación, recuperación, separación entre aplicación e inferencia, búsqueda sobre contenido, procesamiento multimedia), no en su producto. Ningún hallazgo propone una función de chat.

2. Método y clasificación de la evidencia
-----------------------------------------

Cada afirmación lleva una de estas clases (§21); la columna «Evidencia» de las tablas usa la abreviatura:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Abreviatura
     - Clase
     - Qué significa aquí
   * - AP
     - Afirmación del proyecto
     - README, notas de versión o ficha de tienda; no prueba funcionamiento
   * - OD
     - Observación documental
     - Documentación técnica del repositorio (``docs/``, archivos de diseño)
   * - OC
     - Observación de código
     - Ruta y línea leídas en el commit indicado
   * - PE
     - Comportamiento cubierto por pruebas existentes
     - Existe una prueba en el repositorio; **no se ejecutó**
   * - INF
     - Inferencia del investigador
     - Conclusión no leída literalmente; se indica su fundamento
   * - EA
     - Evaluación de aplicabilidad
     - Relación con ehangor (§10)
   * - PC
     - Propuesta candidata
     - Cambio propuesto a una autoridad (§12); no aprobado

No hay en este documento resultados experimentales, pruebas ejecutadas ni decisiones aprobadas. «Soporte declarado» (AP, OD) y «ejecución efectiva» (OC) se distinguen en todas las tablas y en el §9.

**Adquisición.** El 2026-11-29, en ``/tmp/ref141/<nombre>``, con ``git clone --depth 1 --filter=blob:limit=5m`` (MNN con ``--filter=blob:none --sparse`` sobre ``apps``, ``docs``, ``transformers/llm``, ``include`` y ``project/android``; ``llama.rn`` con *sparse* sobre sus fuentes TypeScript, JSI y Android). La API de GitHub no estaba disponible en la sesión (respuesta 403), así que no se pudo comprobar por API si un repositorio es una bifurcación o fue renombrado: las 19 URL de §61 respondieron al clon sin error ni redirección visible. La identidad de bifurcación se toma del propio repositorio cuando la declara (Local-LLM, OfflineLLM). No se ejecutaron scripts de instalación.

3. Inventario de las 22 referencias
-----------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - #
     - Proyecto
     - URL verificada y commit leído
     - Plataformas (código / declarado)
     - Código
     - Licencia (raíz)
     - Último commit
     - Profundidad
     - Disposición
   * - 1
     - PocketPal AI
     - ``https://github.com/a-ghorbani/pocketpal-ai`` ``main`` ``25b1c1c495c8a280e5579b4ddd670c2587ddbea2`` (versión 1.24.0, ``package.json``)
     - Android, iOS / ídem
     - Público
     - MIT
     - 2026-11-25
     - Profunda (§5.1)
     - EXTENDS_EXISTING
   * - 2
     - Google AI Edge Gallery
     - ``https://github.com/google-ai-edge/gallery`` ``main`` ``e4624ebf590d9b20da531f4f60b0a03f03609321``
     - Android / Android, iOS, macOS
     - Público solo Android
     - Apache-2.0
     - 2026-11-27
     - Profunda (§5.2)
     - EXTENDS_EXISTING y NEW_CANDIDATE
   * - 3
     - MLC Chat / MLC LLM
     - ``https://github.com/mlc-ai/mlc-llm`` ``main`` ``ca6274826acda36fc87c9f40218a8819318ff6bb`` (clon *sparse* de la investigación de inferencia)
     - Android, iOS / ídem
     - Público
     - Apache-2.0
     - 2026-11-21
     - Proporcional (§6)
     - DEFERRED
   * - 4
     - Alibaba MNN
     - ``https://github.com/alibaba/MNN`` ``master`` ``73d5297bc3cfa9ad274488aec25e6cb1acc7d474``
     - Android, iOS, escritorio / ídem
     - Público
     - Apache-2.0
     - 2026-11-27
     - Profunda (§5.3)
     - EXTENDS_EXISTING y DEFERRED
   * - 5
     - Layla
     - Sitio ``https://www.layla-network.ai/`` (no accesible desde la sesión); ficha App Store ``id6456886656`` (Layla Network Pty Ltd, versión 7.7.1)
     - — / iPhone, iPad, Mac, Android
     - No público
     - Comercial
     - —
     - Solo ficha (§7)
     - UNVERIFIED
   * - 6
     - Off Grid AI
     - ``https://github.com/off-grid-ai/OGAM`` ``main`` ``25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90`` (versión 0.0.128). El catálogo de §128 lo lista con la URL anterior ``alichherawalla/off-grid-mobile``
     - Android, iOS / ídem y macOS
     - Público parcial: los paquetes ``@offgrid/rag`` y ``@offgrid/speech`` y las extensiones Pro están fuera del repositorio. **Corregido en la 1.4.2:** están fuera los doce paquetes ``@offgrid/*`` (más ``@offgrid/automation``), en el repositorio privado ``off-grid-ai/shared``, y el submódulo privado ``pro`` (:doc:`Off Grid AI, §3 </knowledge-base/research/off-grid-ai-analysis>`, OGP-02)
     - MIT (código del repositorio). **Corregido en la 1.4.2:** los paquetes ``@offgrid/*`` declaran AGPL-3.0-only en ``package-lock.json`` (§11)
     - 2026-11-28
     - Proporcional ampliada (§6)
     - EXTENDS_EXISTING
   * - 7
     - Open Edge AI
     - ``https://github.com/open-edge-ai-app/core-app`` ``main`` ``345a9218f306a1aa9fdcb446fd4c98e258182a98``
     - Android, iOS / ídem
     - Público
     - MIT
     - 2026-05-22
     - Proporcional (§6)
     - DEFERRED
   * - 8
     - SmolChat
     - ``https://github.com/shubham0204/SmolChat-Android`` ``main`` ``af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3``
     - Android
     - Público
     - Apache-2.0
     - 2026-11-15
     - Proporcional (§6)
     - EXTENDS_EXISTING
   * - 9
     - ChatterUI
     - ``https://github.com/Vali-98/ChatterUI`` ``master`` ``1753a4ab86d8e78aa0b7985ab7ffd5bae1571dcb`` (versión 0.8.8)
     - Android / Android (iOS no disponible, ``README.md:48``)
     - Público
     - AGPL-3.0
     - 2026-10-01
     - Proporcional (§6)
     - DEFERRED
   * - 10
     - OfflineLLM
     - ``https://github.com/jegly/OfflineLLM`` ``main`` ``e4ecda77f49fd014de4231b15c3413bc3b3ae4fb``
     - Android
     - Público
     - Apache-2.0 (precedida de un rótulo ASCII en ``LICENSE``)
     - 2026-11-26
     - Proporcional (§6)
     - EXTENDS_EXISTING
   * - 11
     - Local-LLM
     - ``https://github.com/Leo00703/Local-LLM`` ``main`` ``1fcd95b26fa5d02016d90f5876f2da841d44c5f6``; bifurcación personal declarada de ``andriydruk/LMPlayground``
     - Android
     - Público
     - MIT (titular Andriy Druk, el del original)
     - 2026-11-10
     - Proporcional (§6)
     - DEFERRED
   * - 12
     - PrismLocal
     - ``https://github.com/gthgomez/PrismLocal`` ``main`` ``c827d2e0cab1743ed23efe5e0eabe98195b86a54``
     - Android
     - Público
     - Apache-2.0 (llama.cpp vendorizado, MIT)
     - 2026-11-26
     - Profunda (§5.5)
     - NEW_CANDIDATE y EXTENDS_EXISTING
   * - 13
     - AiPaca
     - ``https://github.com/dojekon/AIPaca`` ``main`` ``b0bb7d39ab7af5e7df0a3397e4218f2ac1906e41``
     - Android (``arm64-v8a``)
     - Público
     - GPL-3.0-or-later
     - 2026-11-02
     - Profunda (§5.4)
     - EXTENDS_EXISTING
   * - 14
     - Pocket LLM
     - ``https://github.com/dineshsoudagar/local-llms-on-android`` ``main`` ``d3088b86cace6cf6c6a8fbec2d5301447aa4c026``
     - Android
     - Público (las herramientas Pro de Google Play no)
     - MIT
     - 2026-11-25
     - Proporcional (§6)
     - DEFERRED
   * - 15
     - HushAI
     - ``https://github.com/hushai-app/hushai-android`` ``main`` ``2f6f9593d23c09814ece01705b2f4c9194b725fd``
     - Android
     - Público
     - Apache-2.0
     - 2026-02-26
     - Proporcional (§6)
     - NOT_APPLICABLE
   * - 16
     - llmobi
     - ``https://github.com/12ziyad/llmobi`` ``main`` ``f2bbeb7ba08b3eddc5f52b643d1e7fa98cd8769e``
     - Android
     - Público
     - Apache-2.0
     - 2026-10-31
     - Proporcional (§6)
     - NOT_APPLICABLE
   * - 17
     - Locally AI by LM Studio
     - Ficha App Store ``id6741426692`` (Element Labs Inc, versión 1.67.0); blog oficial ``https://lmstudio.ai/blog/locally-lm-link`` (2026-06-04)
     - — / iPhone, iPad, Mac
     - No público
     - Comercial (gratuita)
     - —
     - Solo ficha (§7)
     - UNVERIFIED
   * - 18
     - Private LLM
     - Sitio ``https://privatellm.app/`` (no accesible desde la sesión); ficha App Store ``id6448106860`` (Numen Technologies Limited, versión 1.9.18)
     - — / iPhone, iPad, Mac
     - No público
     - Comercial (pago único)
     - —
     - Solo ficha (§7)
     - UNVERIFIED
   * - 19
     - mobileLLM
     - ``https://github.com/nanguoyu/mobileLLM`` ``main`` ``de7b465aada75cd5c0b4975b02bf56b36d067861``
     - iOS, macOS
     - Público
     - MIT
     - 2026-10-27
     - Proporcional (§6)
     - EXTENDS_EXISTING
   * - 20
     - OnDevice Local AI Studio (OnDevice LLM)
     - ``https://github.com/ndajiya/local-llm-ios`` ``main`` ``cc4e2d3f25dfe77e9ef9e629ee6ddc7e3134ac88``
     - iOS, Mac Catalyst
     - Público
     - MIT; ``LICENSES/Apple-Sample-Code-License.txt`` para material de muestra de Apple
     - 2026-11-05
     - Proporcional ampliada (§6)
     - EXTENDS_EXISTING
   * - 21
     - Local AI Studio
     - ``https://github.com/marcosdelgado0408/Local-AI-Studio`` ``main`` ``09d43bcd3f8f3c73ce50f4fa6c44043c63038981``
     - — / iOS
     - **No público**: el árbol solo tiene ``README.md``, ``LICENSE``, ``.gitignore`` y ``.gitattributes`` (``git ls-tree``)
     - MIT (sin código al que aplicarla)
     - 2026-03-12
     - Solo README
     - UNVERIFIED
   * - 22
     - Lantern
     - ``https://github.com/RabiatS/lantern`` ``main`` ``042c6d70e47142b11e9a1bacde0d6a11f67b1eaf``
     - iOS, macOS
     - Público
     - **Sin licencia** (no hay ``LICENSE`` ni declaración en ``README.md``)
     - 2026-09-18
     - Proporcional (§6)
     - EXTENDS_EXISTING

**Identidad.** Las 22 identidades corresponden a las de §61. Dos observaciones: el catálogo ``awesome-mobile-llm`` (``5ca886eaa9c70d92caac712976ccb431dcdd758b``) lista Off Grid con ``alichherawalla/off-grid-mobile``, que no es la URL de §61; se usó la de §61 porque clona y su ``README.md`` es el del producto. «OnDevice Local AI Studio» se presenta en su repositorio como «OnDevice LLM» (``README.md``), con el *slug* ``ios-local-llm`` conservado. Local AI Studio (21) y OnDevice Local AI Studio (20) son proyectos distintos.

4. Clasificación de las aplicaciones (§62)
------------------------------------------

4.1 Integración y ejecución
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aplicación
     - Framework y lenguajes
     - Integración nativa
     - Runtimes (efectivos en código)
     - Formatos
     - Aceleradores
     - Modalidad de ejecución
   * - PocketPal AI
     - React Native 0.87.1; TypeScript, Kotlin, Swift/Objective-C++
     - JSI de ``llama.rn`` y ``whisper.rn`` (§5.1)
     - llama.cpp (``llama.rn`` 0.13.0-rc.11), whisper.cpp (``whisper.rn`` 0.7.4), ONNX Runtime para TTS
     - GGUF, GGML (Whisper), ONNX
     - Metal (condicionado), OpenCL y Hexagon vía ``llama.rn``; Core ML para el codificador Whisper
     - Biblioteca en proceso; servidor HTTP local opcional; servidores remotos
   * - Google AI Edge Gallery
     - Kotlin, Jetpack Compose (``minSdk`` 31, ``targetSdk`` 37)
     - Bibliotecas AAR (LiteRT-LM, MediaPipe)
     - LiteRT-LM 0.18.1, MediaPipe (embebedor, transcriptor, TTS), ML Kit, AICore
     - ``.litertlm``, ``.task``
     - CPU, GPU, NPU por modelo
     - Biblioteca en proceso; WorkManager para indexar
   * - MLC LLM
     - Kotlin/Java (``mlc4j``), Swift (``MLCSwift``)
     - FFI de TVM en proceso (``JSONFFIEngine``)
     - MLC LLM (modelos compilados por plataforma)
     - Pesos MLC más librería de modelo compilada
     - Vulkan/OpenCL (Android), Metal (iOS) (OD)
     - Biblioteca en proceso con protocolo OpenAI interno
   * - MNN (MNN Chat)
     - Kotlin y C++ (Android), Swift y Objective-C++ (iOS)
     - JNI propio (``llm_mnn_jni.cpp``)
     - MNN-LLM, sherpa-mnn (ASR), MNN TTS, difusión
     - ``.mnn`` y pesos MNN
     - CPU ARM y x86, OpenCL, Vulkan, Metal, CUDA, Core ML, Hexagon, QNN, NNAPI, HIAI, NeuroPilot (OD)
     - Biblioteca en proceso; servidor API en *foreground service*
   * - Off Grid AI
     - React Native; TypeScript, Objective-C++
     - JSI (bifurcación ``@ogai/llama.rn``), ``whisper.rn``, ``react-native-executorch``
     - llama.cpp, LiteRT, whisper.cpp, ExecuTorch, stable-diffusion.cpp
     - GGUF, ``.litertlm``, modelos de difusión
     - OpenCL, Hexagon (experimental), Metal, Core ML, QNN para imagen (AP)
     - Biblioteca en proceso; servidores LAN; equipo emparejado
   * - Open Edge AI
     - React Native (Android), SwiftUI (iOS)
     - Módulo nativo Kotlin con reflexión sobre LiteRT-LM
     - LiteRT-LM 0.11.0, MediaPipe 0.10.35; Apple Foundation Models en iOS
     - ``.litertlm``, ``.task``
     - Delegado por LiteRT-LM (no examinado)
     - Biblioteca en proceso; *foreground service* de generación
   * - SmolChat
     - Kotlin, Compose; C++
     - JNI propio, siete bibliotecas por características de CPU. **Corregido en la 1.4.2:** las siete variantes solo recompilan el JNI y la integración; ``libllama.so`` y ``libggml-cpu.so`` son comunes (:doc:`SmolChat, §9 </knowledge-base/research/smolchat-android-analysis>`, SC-VAR-01)
     - llama.cpp (submódulo), Moonshine (ASR)
     - GGUF
     - CPU ARM (dotprod, i8mm, SVE). **Corregido en la 1.4.2:** esas extensiones solo están en el JNI; los kernels de ggml quedan en ARMv8-A base con NEON; Vulkan enlazado sin *backend* construido (:doc:`SmolChat, §9 y §10 </knowledge-base/research/smolchat-android-analysis>`)
     - Biblioteca en proceso. **Corregido en la 1.4.2:** biblioteca en proceso; servidor HTTP opcional (Ktor) en un servicio en primer plano ``specialUse`` (:doc:`ejecución entre dispositivos, §4, §8 y §12.3 </knowledge-base/research/linked-device-execution-analysis>`)
   * - ChatterUI
     - Expo/React Native; TypeScript
     - ``cui-llama.rn`` 1.12.2
     - llama.cpp
     - GGUF
     - No examinado
     - Biblioteca en proceso; APIs remotas
   * - OfflineLLM
     - Kotlin; C++ (adaptado de SmolChat)
     - JNI
     - llama.cpp (submódulo)
     - GGUF
     - CPU ARM; Vulkan opcional (AP)
     - Biblioteca en proceso, sin red
   * - Local-LLM
     - Kotlin; C++
     - JNI propio sobre llama.cpp fijado con parches
     - llama.cpp
     - GGUF
     - No examinado
     - Biblioteca en proceso; servidores LAN y Tailscale (AP)
   * - PrismLocal
     - Kotlin, Compose; C++20
     - JNI propio con *mutex* y búfer de transporte
     - llama.cpp vendorizado ``bbeb89d76c41bc250f16e4a6fefcc9b530d6e3f3``
     - GGUF
     - KleidiAI en CPU ARM (OD)
     - Biblioteca en *foreground service*
   * - AiPaca
     - Kotlin, Compose
     - Ninguna en proceso: ejecutable ``libllama-server.so``
     - ``llama-server`` y ``llama-bench`` de llama.cpp ``785322d17f2d51e5185cf996a1f4e46d87640841``
     - GGUF
     - CPU, OpenCL, Hexagon
     - **Proceso independiente** con API HTTP local
   * - Pocket LLM
     - Kotlin
     - Bibliotecas AAR
     - LiteRT-LM, ONNX Runtime, sherpa-onnx
     - ``.litertlm``, ONNX
     - No examinado
     - Biblioteca en proceso; servidor LAN (AP)
   * - HushAI
     - Kotlin; C++
     - JNI mínimo solo sobre ``llama.h``
     - llama.cpp (etiqueta ``b7446``)
     - GGUF
     - CPU (NEON)
     - Biblioteca en proceso
   * - llmobi
     - Kotlin
     - JNI sobre llama.cpp
     - llama.cpp (referencia en ``native/llama.cpp.ref``)
     - GGUF
     - No examinado
     - Biblioteca en proceso; catálogo remoto
   * - mobileLLM
     - SwiftUI; paquetes Swift
     - Paquetes ``LLMEngineMLX``, ``LLMEngineLlama``, ``LLMEngineApple``
     - MLX (bifurcación fijada), llama.cpp, Apple Foundation Models
     - MLX, GGUF
     - Metal
     - Biblioteca en proceso; servicios en línea opcionales
   * - OnDevice LLM
     - SwiftUI; Objective-C++
     - Enlace C directo a llama.cpp y whisper.cpp
     - MLX, llama.cpp, whisper.cpp, Core ML, Speech de Apple
     - MLX, GGUF, GGML, Core ML
     - Metal, Neural Engine (Core ML)
     - Biblioteca en proceso; API local autenticada; canal con Mac emparejado
   * - Lantern
     - SwiftUI
     - Paquete MLX Swift
     - MLX
     - MLX
     - Metal
     - Biblioteca en proceso
   * - Layla, Private LLM, Locally AI
     - Sin código
     - —
     - Declarados: GGUF y LiteRT (Layla); motor basado en mlc-llm (Private LLM); MLX y Apple Foundation Models (Locally)
     - —
     - —
     - Ver §7
   * - Local AI Studio
     - Sin código
     - —
     - Declarado: MLX Swift
     - —
     - —
     - —

4.2 Ciclo de vida de modelos y recursos
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aplicación
     - Descarga e instalación
     - Verificación
     - Memoria
     - Cancelación y liberación
     - Recuperación
     - Benchmarks
   * - PocketPal AI
     - Hugging Face; Android: motor nativo reanudable con UIDT o WorkManager; iOS: descarga en segundo plano
     - Tamaño (tolerancia 0,1 %) y firma GGUF; sin SHA-256
     - Estimador por metadatos GGUF; liberación al pasar a segundo plano
     - Parada de completado; liberación ordenada multimodal y contexto
     - Descargas reanudables; *sentinel* de instalación ASR
     - ``bench`` de llama.rn con memoria pico; envío opcional
   * - Google AI Edge Gallery
     - *Allowlist* versionada; WorkManager en primer plano, reanudación por ``Range``; token opcional para modelos con acceso restringido
     - No examinada
     - ``minDeviceMemoryInGb`` por modelo (allowlist)
     - ``cancelProcess`` de la conversación; ``close`` del motor
     - Descargas reanudables
     - Prefill, decode y TTFT
   * - MNN
     - Hugging Face, ModelScope, Modelers; reanudación por ``Range``; servicio en primer plano
     - No examinada
     - ``use_mmap``, ``kvcache_mmap``, ``memory=low``, ``chunk`` (OD)
     - ``releaseNative``, ``resetNative``
     - Descargas reanudables
     - Velocidad, memoria y energía de batería
   * - AiPaca
     - Búsqueda HF; N partes paralelas persistidas; WorkManager y servicio ``dataSync``; solo Wi-Fi opcional
     - **SHA-256** y ETag
     - Archivo + 384 MiB de reserva; estimación de KV desde GGUF; niveles térmicos
     - Fin del proceso (``destroy``, espera, ``destroyForcibly``); cancelación del flujo HTTP
     - Partes reanudables tras matar la app; *fallback* a CPU
     - ``llama-bench`` (pp512/tg128 ×3, AP)
   * - PrismLocal
     - Hugging Face con WorkManager (OD)
     - SHA-256 (OD; identidad del modelo en código)
     - Tope de 4,10 GiB; gobernadores de memoria y térmico; ``mmap`` con *fallback*
     - Bandera atómica comprobada entre lotes de ``llama_decode``
     - Transcripción del chat con promoción de temporales (OD)
     - ``nativeRunBenchmark``
   * - Off Grid AI
     - Descargador en segundo plano, persistencia de descargas activas y en cola
     - SHA-256 del documento en RAG; integridad de modelos de imagen (``imageModelIntegrity.ts``)
     - Gestor de residencia multimodalidad con expulsión y veto
     - No examinada en detalle
     - Restauración de descargas en cola; reintento remoto con el mismo identificador de trabajo (OD)
     - No examinado
   * - OnDevice LLM
     - Descargas HF, Background Assets
     - Validación de paquetes de modelo de visión
     - Residencia LLM+VLM, precarga en caché de páginas
     - No examinada
     - Modo de recuperación tras cierre no limpio
     - ``BenchmarkService.swift``
   * - Lantern
     - Una descarga de HF, solo Wi-Fi por omisión (AP)
     - No examinada
     - ``os_proc_available_memory``; descarta contexto o pesos según la presión
     - No examinada
     - Recarga en el siguiente envío (AP)
     - TTFT, decode, memoria pico, dos minutos sostenidos con estado térmico, JSON y CSV (AP)
   * - mobileLLM
     - Catálogo con estimación de memoria (AP)
     - No examinada
     - Estimación previa (AP)
     - No examinada
     - Trabajo continuado con ``BGContinuedProcessing`` (iOS 26)
     - No examinado
   * - ChatterUI
     - Importación local
     - No examinada
     - No examinada
     - No examinada
     - Guardado y carga de la caché KV de la sesión
     - No examinado
   * - SmolChat, OfflineLLM, HushAI, llmobi, Local-LLM, Pocket LLM, Open Edge AI, MLC LLM
     - Importación local o catálogo propio (ver §6)
     - No examinada salvo indicación en §6
     - Selección por RAM (HushAI, AP); ``estimated_vram_bytes`` (MLC)
     - ``stopCompletion`` (SmolChat)
     - Recuperación de carga interrumpida (Pocket LLM, AP)
     - No examinado

4.3 Multimodalidad, Internet y otros equipos
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aplicación
     - Inferencia multimodal (efectiva en código)
     - Dependencia de Internet
     - Procesamiento en otros equipos
   * - PocketPal AI
     - Imagen (``mmproj``); ASR de micrófono; TTS
     - Descargas, reglas de dispositivo (jsDelivr), envío de benchmarks opcional
     - Servidores OpenAI-compatibles (LM Studio, ``llama-server``); servidor propio en LAN
   * - Google AI Edge Gallery
     - Imagen, audio (clip ≤ 30 s), embeddings multimodales de fotogramas y audio, ASR, TTS
     - Descargas y *allowlist*
     - No (AICore es del propio dispositivo)
   * - MNN
     - Texto, imagen, audio, difusión, Omni con voz (OD); vídeo (``cpp/video``)
     - Descargas
     - Servidor API propio (OpenAI y Anthropic)
   * - Off Grid AI
     - Imagen, vídeo generado, ASR (Whisper, Qwen3-ASR), RAG
     - Descargas, búsqueda web opcional
     - Servidores LAN, búsqueda y trabajos en Off Grid AI Desktop, sincronización directa
   * - OnDevice LLM
     - Visión, OCR, ASR de archivo y micrófono, RAG, imagen
     - Funciones opcionales de red (AP)
     - API local y canal con Mac emparejado
   * - AiPaca
     - No
     - Descargas y perfiles remotos
     - Su propio servidor expuesto en LAN
   * - PrismLocal
     - No en el núcleo examinado; voz (``VoiceIoManager``)
     - Descargas; módulo de nube opcional ``cloud/prismatix``
     - Proveedor en la nube opcional
   * - OfflineLLM
     - No
     - **Ninguna**: sin permiso ``INTERNET``
     - No
   * - Locally AI
     - Visión con Apple Foundation Models (AP)
     - Declara «100% Offline» (AP)
     - LM Link a LM Studio en una computadora, cifrado de extremo a extremo (AP)
   * - Resto
     - Ver §6
     - Descargas (todas las que descargan)
     - Local-LLM, Pocket LLM, Layla: servidores LAN o propios (AP)

5. Fichas de investigación profunda
-----------------------------------

5.1 PocketPal AI (§63)
~~~~~~~~~~~~~~~~~~~~~~

Commit ``25b1c1c495c8a280e5579b4ddd670c2587ddbea2``. ``llama.rn`` se leyó en ``mybigday/llama.rn`` ``a8b691b5be592ab540265f0d528d8f0c9ed7ce68`` (versión 0.13.0-rc.12, MIT), **una revisión posterior** a la que fija PocketPal (0.13.0-rc.11 con ``patches/llama.rn+0.13.0-rc.11.patch``): lo que se dice de ``llama.rn`` describe esa revisión, no necesariamente la integrada.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Tema (§63)
     - Hallazgo
     - Evidencia
   * - 1 Organización React Native
     - Estado en MobX con almacenes persistentes (``src/store``: ``ModelStore``, ``ASRStore``, ``TTSStore``, ``BenchmarkStore``, ``LocalApiServerStore``); servicios por dominio (``src/services``: ``downloads``, ``deviceRules``, ``asr``, ``tts``, ``localApiServer``); módulos nativos propios mínimos (hardware, descarga, voz)
     - OC ``package.json``; ``src/store``; ``src/services``; ``android/app/src/main/java/com/pocketpalai``
   * - 2, 6, 7 Bindings, JSI, JNI
     - ``llama.rn`` instala funciones globales JSI (``llamaInitContext``, ``llamaReleaseContext``, ``llamaStopCompletion``, ``llamaBench``, ``llamaEmbedding``, ``llamaInitMultimodal``…). En Android, ``RNLlamaModule.install`` obtiene el puntero del runtime JS y llama por JNI a ``installJSIBindings``; en iOS, ``RNLlama.mm`` instala los mismos *bindings* con el runtime del puente
     - OC ``llama.rn`` ``src/jsi.ts:21``, ``:65-120``; ``android/.../RNLlamaModule.java:28``, ``:36``, ``:54``; ``ios/RNLlama.mm:95``, ``:118``
   * - 3, 5 ``llama.rn`` y llama.cpp
     - Bibliotecas nativas cargadas desde Java (``rnllama_jni``); el CMake de Android activa OpenCL y Hexagon si están disponibles (``GGML_USE_OPENCL``, ``GGML_USE_HEXAGON``) y extrae las bibliotecas HTP de los *assets*
     - OC ``llama.rn`` ``android/.../RNLlama.java:160``, ``:182``, ``:256``; ``android/src/main/CMakeLists.txt:56-63``, ``:129-134``
   * - 4 ``whisper.rn``
     - Presente y efectivo: ``WhisperAsrEngine`` carga un modelo GGML con ``initWhisper`` (Core ML opcional en iOS) y transcribe un búfer PCM de 16 bits capturado del micrófono con ``transcribeData``; niveles ``base``, ``small`` y ``large-turbo`` cuantizados, descargados de Hugging Face; cancelación con ``stop``; una carga que termina tras ``release`` libera su contexto (contador de generación)
     - OC ``src/services/asr/engines/whisper/index.ts:39``, ``:196-201``, ``:238``, ``:260-273``; ``src/services/asr/constants.ts:148``, ``:163-185``
   * - 8 Integración iOS
     - ``LlamaMetalGate.swift`` desactiva Metal si el sistema es anterior a iOS 18 o la GPU no es Apple6 o posterior (las ``metallib`` llevan núcleos bf16); App Intents de Siri con un contexto llama propio en ``LlamaContextWrapper.mm``; el ``Podfile`` corrige rutas de cabeceras compartidas entre ``llama.rn`` y ``whisper.rn``
     - OC ``ios/PocketPal/LlamaMetalGate.swift:1-4``; ``ios/PocketPal/AppIntents/LlamaContextWrapper.mm:8-13``; ``ios/Podfile:45-68``
   * - 9, 10 Administración y descubrimiento
     - Búsqueda en Hugging Face con filtro ``gguf,conversational`` y detalles de archivos (``lfs``, ``oid``); modelos recomendados por reglas de dispositivo (5.1.1)
     - OC ``src/store/HFStore.ts:34``, ``:197``, ``:204``; ``src/api/hf.ts:26``
   * - 11 Descarga
     - Android: motor nativo con ``Range`` e ``If-Range`` (ETag fuerte), archivo ``.part`` y reintento con espera exponencial; planificación como *user-initiated data transfer* en Android 14+ (SDK 34) o WorkManager en versiones anteriores. iOS: ``RNFS.downloadFile`` con la opción de segundo plano. Cancelación con borrado del parcial
     - OC ``android/.../download/DownloadEngine.kt:135-153``, ``:206-207``, ``:351``, ``:381``; ``DownloadScheduler.kt:85``, ``:110``; ``src/services/downloads/DownloadManager.ts:397-400``, ``:622-683``. PE ``android/app/src/test/java/com/pocketpalai/download/`` (diez archivos de prueba)
   * - 12 Importación
     - ``addLocalModel`` registra un archivo local, lee su tamaño y obtiene los metadatos GGUF
     - OC ``src/store/ModelStore.ts:3144-3190``, ``:1991``
   * - 13 Verificación
     - Un archivo descargado se acepta si su tamaño difiere menos de 0,1 % del esperado y, si es ``.gguf``, si empieza por la firma GGUF. **No se verifica SHA-256** en estas descargas de modelos GGUF (``DownloadManager.ts``, líneas 76 a 97); el ``sha256`` que traen las reglas de dispositivo se descarta al interpretarlas. Los archivos fijados de Phonon TTS sí se verifican con SHA-256 (``phonon/index.ts``, líneas 330 a 337)
     - OC ``src/services/downloads/DownloadManager.ts:76-97``; ``src/utils/index.ts:562``; ``src/services/deviceRules/types.ts`` (comentario de ``RuleCandidate``)
   * - 14, 15 Configuración y carga
     - ``initContext`` en dos fases: fuera del *mutex*, resolución multimodal, borrador especulativo y comprobación de memoria con confirmación del usuario; dentro del *mutex*, «gana el último pedido» (``pendingModelId``), liberación del contexto anterior y ``initLlama`` con ``n_ctx``, ``n_gpu_layers``, ``devices``, ``flash_attn_type``, tipos de caché KV y ``use_mmap``; luego ``initMultimodal`` con el proyector
     - OC ``src/store/ModelStore.ts:562-680``, ``:2335-2440``, ``:2479-2530``
   * - 16, 17 Inferencia y contexto
     - Un único espacio de generación (``GenerationSlot``) con cola de adquisición; ``n_ctx`` por omisión 2048; el estimador reserva memoria para *checkpoints* de modelos con ventana deslizante (``state_cache_budget_mb``)
     - OC ``src/store/generationLease.ts:42-103``; ``src/utils/contextInitParamsVersions.ts:35``; ``src/utils/memoryEstimator.ts:78-80``, ``:126-134``
   * - 18, 19 Cancelación y liberación
     - Liberar aborta primero la generación activa, luego libera el proyector multimodal y después el contexto, y limpia el estado aunque falle; al pasar a segundo plano se libera el modelo si la liberación automática está activa y no hay motivos que la impidan
     - OC ``src/store/ModelStore.ts:2609-2700``, ``:1222-1244``, ``:1296-1330``
   * - Memoria
     - Requisito = (pesos + caché KV por capas, contexto y tipo de caché + búfer de cómputo) × 1,1, más proyector y borrador × 1,1; sin metadatos, tamaño × 1,2
     - OC ``src/utils/memoryEstimator.ts:23-143``. PE ``src/utils/__tests__/memoryEstimator.test.ts``
   * - 20 Benchmarks
     - ``context.bench(pp, tg, pl, nr)`` con muestreo de memoria pico cada segundo; el resultado guarda la configuración de inicialización y puede enviarse a un servicio del proyecto
     - OC ``src/screens/BenchmarkScreen/BenchmarkScreen.tsx:150-200``; ``src/api/benchmark.ts:22-61``; ``src/config/urls.ts:28``
   * - 21, 22 Clasificación y recomendaciones
     - Nivel ``low``/``mid``/``high``/``flagship`` por matriz de banda de RAM × clase de SoC; la clase sale de tablas por identificador de dispositivo o de SoC y, en último término, de heurísticas de CPU; un dispositivo no clasificable recibe el nivel más bajo. Las reglas se descargan de ``pocketpal-device-rules`` por jsDelivr con copia empaquetada
     - OC ``src/services/deviceRules/types.ts:6-50``; ``classify.ts:10-160``; ``rulesUrls.ts``; ``src/store/bundledDeviceRules/``. PE ``src/services/deviceRules/__tests__/classify.test.ts``
   * - Aceleradores
     - Tabla de versiones Hexagon (690 a 810) por SoC Snapdragon
     - OC ``src/utils/hexagonDetection.ts:1-40``
   * - Servidor local
     - API OpenAI-compatible (``/v1/models``, ``/v1/chat/completions``) sobre ``react-native-tcp-socket``, puerto 8080, *loopback* o LAN, clave de API comparada en tiempo constante, 8 conexiones abiertas y 2 peticiones admitidas; condicionado a la suscripción Plus
     - OC ``src/services/localApiServer/connection.ts:10-12``, ``:43-44``, ``:67``, ``:115``; ``src/store/LocalApiServerStore.ts:21-24``, ``:130``, ``:141``
   * - 23 Restricciones
     - Revisión de ``llama.rn`` fijada con parche; Metal condicionado por versión y GPU; servidor local condicionado comercialmente; verificación sin hash
     - OC (filas anteriores)
   * - 24 Integraciones
     - ``pocketpal-device-rules`` (reglas) e infraestructura de envío de benchmarks. La relación con ``xebench`` no aparece en el código leído; ambos repositorios son objeto de la investigación de cualificación (§99, §100)
     - OC ``rulesUrls.ts``; INF (ausencia de ``xebench`` en las búsquedas realizadas en ``src``)

**Lo que no aporta.** La interfaz de chat, los «Pals» y la tienda de compañeros (NOT_APPLICABLE por §70).

5.2 Google AI Edge Gallery (§64)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Commit ``e4624ebf590d9b20da531f4f60b0a03f03609321``. **El repositorio solo contiene la aplicación Android** (``Android/src``). La aplicación iOS (App Store) y la de macOS (DMG) solo se enlazan en ``README.md:15-17``; ``model_allowlists/ios_1_0_0.json`` lista tres modelos (Gemma 3n E2B y E4B, Gemma3 1B) pero no hay código iOS. No se presupone paridad: todo lo que sigue es de Android.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Funcionalidad (§64)
     - ¿Existe en la revisión?
     - Mecanismo
     - Evidencia
   * - Organización
     - Sí
     - Tareas integradas por identificador; tareas personalizadas en ``customtasks``; habilidades (*skills*) en JavaScript en ``assets/skills``
     - OC ``Android/src/app/src/main/java/com/google/ai/edge/gallery/data/Tasks.kt:201-214``
   * - LiteRT-LM
     - Sí
     - ``litertlm-android`` 0.18.1; ``EngineConfig`` con *backend* principal CPU/GPU/NPU, de visión GPU y de audio CPU («must be CPU for Gemma 3n»); ``Engine(engineConfig)``; ``ModelInfo`` para detectar decodificación especulativa
     - OC ``Android/src/gradle/libs.versions.toml:23``, ``:80``; ``.../ui/llmchat/LlmChatModelHelper.kt:204-227``, ``:272``
   * - Modelos y descarga
     - Sí
     - *Allowlist* versionada (``model_allowlists/1_0_23.json``: Gemma-4 E2B/E4B, Gemma-3n, EmbeddingGemma-2, Qwen2.5-1.5B, Parakeet TDT 0.6B, Kokoro, PocketTTS, Phonon) con ``minDeviceMemoryInGb``; ``DownloadWorker`` en primer plano, reanudación con ``Range`` según la respuesta, extracción de ZIP, token para modelos restringidos. El JSON de la versión 1.0.23 tiene una coma final y no es JSON estricto
     - OC ``model_allowlists/1_0_23.json``; ``.../worker/DownloadWorker.kt:168``, ``:644``, ``:793``; ``.../data/DownloadRepository.kt:217``
   * - Ejecución local y cancelación
     - Sí
     - ``conversation.cancelProcess()`` y cierre de conversación y motor
     - OC ``LlmChatModelHelper.kt:417-446``, ``:464-478``
   * - Benchmarks
     - Sí
     - Velocidad de prefill y de decode y TTFT, comparables con una línea base
     - OC ``.../ui/benchmark/BenchmarkResultsViewer.kt:525-566``
   * - Prompt Lab
     - Sí
     - Tarea de un turno con plantillas (forma libre, cambio de tono, resumen)
     - OC ``Tasks.kt:205``; ``.../ui/llmsingleturn/``; ``res/values/strings.xml:1258-1280``
   * - Audio Scribe
     - Sí (tarea ``llm_ask_audio``)
     - Audio grabado o importado como entrada de un LLM multimodal; **clip de 30 s como máximo**, 16 kHz
     - OC ``Tasks.kt:207``; ``res/values/strings.xml:69``; ``.../data/Consts.kt:89``, ``:92``
   * - Video Moment Finder
     - Sí
     - Importa un vídeo, lo divide en ventanas (2 s y 2 fotogramas por ventana por omisión), decodifica el audio de cada ventana a PCM mono de 16 kHz, calcula un embedding multimodal (fotogramas y audio) con EmbeddingGemma-2 mediante el ``UniversalEmbedder`` de MediaPipe, lo guarda en el ``SqliteVectorStore`` de MediaPipe por proyecto y busca por texto los *k* mejores (5) por similitud del coseno, devolviendo marcas de tiempo navegables y recortes
     - OC ``.../customtasks/videomomentfinder/VideoMomentFinderViewModel.kt:73-76``, ``:326``, ``:709-880``; ``VideoAudioExtractor.kt:47``, ``:97-127``; ``.../services/semanticretrieval/OnDeviceEmbedder.kt:29``, ``:80``; ``SemanticRetrievalService.kt:33``, ``:225``
   * - Instant Media Search
     - Sí (tarea ``smart_album``)
     - Indexación de la fototeca con embeddings en un ``CoroutineWorker`` en primer plano; búsqueda por texto y por imagen
     - OC ``.../customtasks/smartalbum/SmartAlbumIndexingWorker.kt:56``; ``SmartAlbumSearchViewModel.kt:62``
   * - Ask Image
     - Sí (``llm_ask_image``)
     - Imagen de cámara o galería como entrada del LLM
     - OC ``Tasks.kt:206``
   * - Reconocimiento de voz
     - Sí
     - ``AudioTranscriber`` de MediaPipe, ML Kit y el reconocedor del sistema; Parakeet TDT 0.6B en la *allowlist*
     - OC ``.../services/asr/SpeechProcessorAsrService.kt:24-26``; ``AsrEngineType.kt:20-40``
   * - Generación de voz
     - Sí
     - ``TextToSpeech`` de MediaPipe con modelos ``.litertlm``, ML Kit y TTS del sistema
     - OC ``.../services/tts/MediaPipeTtsEngine.kt:23-26``
   * - Aceleradores
     - Sí
     - Por modelo en la *allowlist* (``gpu,cpu``) y elección del usuario; NPU/TPU mediante ``nativeLibraryDir``
     - OC ``LlmChatModelHelper.kt:206-217``
   * - Restricciones por plataforma
     - —
     - Android 12 o posterior (``minSdk`` 31); iOS 17 declarado (AP, ``README.md:61``) sin código; la combinación de *backends* depende del modelo (comentarios sobre Gemma 3n)
     - OC ``Android/src/app/build.gradle.kts:37-38``

**Aprovechamiento del contenido multimedia.** Video Moment Finder es el único mecanismo de las 22 aplicaciones que indexa el contenido de un vídeo propio del usuario por ventanas temporales y lo consulta con lenguaje natural para volver a una marca de tiempo: es la forma más cercana, entre las referencias, al escenario de §4 (puntos 13, 14 y 16). Su granularidad es visual y sonora, no textual: no transcribe; el texto de la consulta se compara con el embedding de fotogramas y audio. Audio Scribe, en cambio, no sirve para conferencias largas sin una segmentación externa por su límite de 30 s (OC ``Consts.kt:89``; INF).

5.3 Alibaba MNN (§65)
~~~~~~~~~~~~~~~~~~~~~

Commit ``73d5297bc3cfa9ad274488aec25e6cb1acc7d474`` (clon *sparse*: no se leyó ``source/``, donde están operadores, *kernels* y *backends*; lo que se dice de ellos es documental).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Tema (§65)
     - Hallazgo
     - Evidencia
   * - Motor y *backends*
     - Matriz de arquitectura × precisión con calificación S/A/B/C: CPU (ARMv7a, ARMv8, ARMv9 SME2, x86 SSE/AVX2/AVX512, RISC-V), GPU (OpenCL, Vulkan, Metal, CUDA), NPU (Core ML, Hexagon, NeuroPilot, HIAI, NNAPI, QNN). Advertencia del propio proyecto: la calificación INT8/INT4 cubre rutas cuantizadas, incluida la cuantización solo de pesos, y **no implica ejecución entera de todos los operadores**; Hexagon LLM documenta pesos INT4 simétricos con activaciones FP16
     - OD ``README.md:143-171``
   * - Cuantización y representaciones
     - Exportación con precisión de *embeddings* de 16, 8 o 4 bits; ``attention_mode`` combina FlashAttention con caché KV sin cuantizar, INT8 o TurboQuant de 3 y 4 bits (solo CPU; recomendado para modelos de 4B o más); en Metal solo INT8
     - OD ``docs/transformers/llm.md:349``, ``:530-556``
   * - Memoria y almacenamiento híbrido
     - ``use_mmap`` escribe pesos a disco cuando falta memoria (recomendado en teléfonos), ``kvcache_mmap`` hace lo mismo con la caché KV, ``tmp_path`` fija el directorio; ``chunk`` y ``chunk_limits`` limitan los tokens por paso; ``memory=low`` activa cuantización en tiempo de ejecución
     - OD ``docs/transformers/llm.md:557-569``
   * - LLM, multimodal y audio
     - Modelos Omni con imagen y audio de entrada y voz de salida (``talker``, ``dit``, ``bigvgan``; Qwen2.5-Omni: 50 tokens de voz por segundo); en MNN Chat, ``setWavformCallbackNative`` entrega audio generado
     - OD ``docs/transformers/llm.md:517-525``, ``:635-637``; OC ``apps/Android/MnnLlmChat/app/src/main/cpp/llm_mnn_jni.cpp:401``
   * - MNN Chat Android
     - JNI propio (``initNative``, ``submitNative``, ``resetNative``, ``releaseNative``), decodificación de vídeo en C++ (``cpp/video``), difusión y Sana; ASR con ``sherpa-mnn`` desde ``AudioRecord``; módulos QNN y Hexagon; benchmark con memoria y energía de batería; servidor OpenAI y Anthropic en un servicio en primer plano
     - OC ``llm_mnn_jni.cpp:91``, ``:144``, ``:390``, ``:460``; ``.../android/asr/AsrService.kt:10-20``; ``.../android/benchmark/BatteryEnergyMonitor.kt``; ``.../mnnllm/api/openai/service/OpenAIService.kt:68``, ``:126``
   * - Descarga y distribución
     - Descargador común para Hugging Face, ModelScope y Modelers con reanudación por ``Range``; Google Play y versiones publicadas (AP)
     - OC ``apps/frameworks/model_downloader/android/src/main/java/com/alibaba/mls/api/download/ModelFileDownloader.kt:190-194``; ``.../source/ModelSources.kt``
   * - MNN Chat iOS
     - Swift con envoltorio Objective-C++ del motor
     - OC ``apps/iOS/MNNLLMChat/MNNLLMiOS/InferenceEngine/LLMInferenceEngineWrapper.mm``
   * - TaoAvatar
     - LLM, ASR, TTS, audio a *blendshapes* y renderizado neuronal locales; iOS «más adelante»
     - AP ``apps/Android/MnnTaoAvatar/README.md``
   * - TTS multiplataforma
     - Plantilla C++ común con JNI (AAR) y *framework* iOS
     - OD ``apps/frameworks/mnn_tts/README.md``
   * - Construcción
     - La app depende de una compilación previa de la biblioteca con opciones explícitas (``MNN_LOW_MEMORY``, ``MNN_BUILD_LLM``, ``MNN_OPENCL``, ``LLM_SUPPORT_VISION``, ``LLM_SUPPORT_AUDIO``, ``MNN_BUILD_DIFFUSION``, páginas de 16 KB)
     - OD ``apps/Android/MnnLlmChat/README.md`` (sección *Development*)
   * - Restricción declarada
     - Probado solo en OnePlus 13 y Xiaomi 14 Ultra; en equipos de gama baja puede fallar
     - AP ``apps/Android/MnnLlmChat/README.md``

**Modelo, runtime y hardware.** La documentación de MNN hace explícita la dependencia que pide §65: una optimización existe para un par *backend*-precisión concreto (TurboQuant solo CPU, FlashAttention sin efecto en Metal, Hexagon solo con INT4 simétrico) y no para todos los modelos (TurboQuant pierde precisión en modelos de menos de 1B). Esto confirma, con evidencia documental de un tercero, la premisa de R-39 y de SUP-P10: la compatibilidad no es una propiedad del modelo solo, sino de la terna modelo-runtime-hardware (EA).

5.4 AiPaca (§66)
~~~~~~~~~~~~~~~~

Commit ``b0bb7d39ab7af5e7df0a3397e4218f2ac1906e41``. Referencia de separación entre aplicación e inferencia.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento (§66)
     - ¿Lo usa?
     - Mecanismo
     - Evidencia
   * - ``llama-server``
     - Sí
     - Ejecutable ``libllama-server.so`` empaquetado como biblioteca nativa y lanzado desde ``nativeLibraryDir``
     - OC ``app/src/main/java/com/aipaca/android/engine/EngineManager.kt:100``, ``:355``
   * - Proceso independiente
     - Sí
     - ``ProcessBuilder`` con argumentos del perfil, entorno filtrado, ``LD_LIBRARY_PATH`` y ``ADSP_LIBRARY_PATH``; lector de registro en anillo (500 líneas) y vigilante de salida
     - OC ``EngineManager.kt:252-260``, ``:300-310``, ``:356-362``
   * - *Foreground service*
     - Sí
     - ``EngineService`` de tipo ``specialUse`` con acción «Detener» en la notificación
     - OC ``engine/EngineService.kt:39-45``, ``:62``, ``:106``
   * - API HTTP local y compatible con OpenAI
     - Sí
     - Puerto efímero (``ServerSocket(0)``) o fijo; ``127.0.0.1`` o ``0.0.0.0`` si se habilita la LAN; clave de API
     - OC ``EngineManager.kt:91-99``, ``:353-354``; AP ``README.md`` (tabla *Features*)
   * - Comprobación de disponibilidad
     - Sí
     - Sondeo de ``/health`` cada 500 ms durante 180 s como máximo; fallo con el final del registro
     - OC ``EngineManager.kt:313-338``, ``:364-366``
   * - Gestión de modelos
     - Sí
     - Importación por SAF, carga y descarga; metadatos GGUF para estimar memoria de contexto (SWA, KV compartida)
     - OC ``engine/ContextMemory.kt:55-62``; OD ``docs/ARCHITECTURE.md``
   * - Descargas recuperables
     - Sí
     - Sondeo de ``Range``; N partes (1 a 8 conexiones) escritas en ``RandomAccessFile``; partes persistidas en Room (``download_parts``), reanudables aunque se mate la app; ETag; **SHA-256**; WorkManager y servicio ``dataSync``; solo Wi-Fi opcional
     - OC ``data/download/DownloadEngine.kt:71``, ``:174``; ``data/download/DownloadManager.kt:104-139``, ``:267-276``, ``:367-391``
   * - Perfiles de ejecución
     - Sí
     - Catálogo JSON (``index.json``, ``devices/``, ``profiles/``, esquema v1), clave de dispositivo ``fabricante-SoC/RAM``; perfiles remotos con ETag y 304, refresco cada 24 h por Wi-Fi; los empaquetados tienen prioridad
     - OD ``docs/PROFILES.md``; ``profiles-repo/schema``; OC ``data/profiles/remote/ProfileFetcher.kt``, ``ProfileRepository.kt``
   * - Benchmarks
     - Sí
     - ``libllama-bench.so`` en proceso aparte
     - OC ``engine/BenchRunner.kt:133``
   * - Control de acceso
     - Parcial
     - Clave de API para la API; ``TokenCipher`` para el token de Hugging Face
     - OC ``data/settings/TokenCipher.kt``; AP ``README.md``
   * - Cancelación
     - Sí
     - Chat: cancelación de la corrutina del flujo HTTP; motor: ``destroy``, espera de 5 s y ``destroyForcibly``; una carga cancelada mata el proceso recién creado
     - OC ``ui/chat/ChatViewModel.kt:253-254``; ``EngineManager.kt:106-108``, ``:162-185``
   * - Recuperación
     - Sí
     - Si GPU o NPU no arrancan, se relanza con el perfil de CPU; un fallo del proceso no tumba la aplicación (estado ``Error``)
     - OC ``ui/models/ModelsViewModel.kt:284-295``; ``EngineManager.kt:300-308``
   * - Reproducibilidad del motor
     - Parcial
     - El script compila el ``HEAD`` de llama.cpp y registra el commit; el ``README`` advierte que hay que fijarlo para builds reproducibles
     - OC ``scripts/engine-version.txt``; AP ``README.md``

**Ventajas frente a una biblioteca integrada (EA, con fundamento en las filas anteriores).** (1) Aislamiento de fallos: un aborto del motor nativo termina un proceso hijo y la aplicación lo detecta y lo informa. (2) Liberación completa de memoria al matar el proceso, sin depender de que el runtime libere bien. (3) Contrato estable (HTTP compatible con OpenAI) que permite cambiar o actualizar el motor sin recompilar la aplicación y que sirve igual a clientes locales y de la LAN. (4) Fallback de *backend* reiniciando el proceso con otros argumentos.

**Restricciones.** (1) **No es trasladable a iOS**: el :doc:`registro de riesgos </project-management/risk-list>` ya recoge en R-31 que en iOS no hay subprocesos (evidencia documental de ehangor). (2) En Android, ejecutar binarios desde ``nativeLibraryDir`` y mantener un servicio ``specialUse`` son condiciones de plataforma y de tienda que deben cualificarse (INF; relacionado con R-35 y R-36). (3) Doble sobrecoste: serialización HTTP y arranque del proceso (hasta 180 s de espera de salud). (4) GPL-3.0-or-later en la aplicación: el mecanismo se estudia, no se copia (§11).

5.5 PrismLocal (§67)
~~~~~~~~~~~~~~~~~~~~

Commit ``c827d2e0cab1743ed23efe5e0eabe98195b86a54``. llama.cpp vendorizado en ``bbeb89d76c41bc250f16e4a6fefcc9b530d6e3f3`` (``app/src/main/cpp/LLAMA_CPP_VERSION.md``), con servidor, ejemplos y herramientas desactivados.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Tema (§67)
     - Hallazgo
     - Evidencia
   * - JNI y runtime C/C++
     - Motor C++20 con un *handle* por motor; carga con ajustes, descarga, reinicio de conversación, generación de chat, benchmark, cancelación por identificador de generación, drenaje de tokens por lotes y codificación a vector
     - OC ``app/src/main/cpp/llmhost_jni.cpp:216``, ``:257``, ``:305``, ``:314``, ``:364``, ``:429``, ``:467``, ``:476``, ``:521``
   * - Inferencia y cancelación
     - Bandera atómica comprobada antes y entre los lotes de ``llama_decode`` (código ``-999`` para cancelación); carga con ``mmap`` y reintento sin él si falla
     - OC ``app/src/main/cpp/Engine.cpp:841-872``, ``:902-938``
   * - Servicios Android
     - ``InferenceService`` en primer plano posee la generación y el estado; ``ThermalBatteryGovernor`` pausa con estado térmico ``SEVERE`` o batería < 15 % (AP); ``MemoryGovernor`` y ``MemoryPressureReconciler``
     - OC ``app/src/main/java/com/prismai/llmhost/service/``; AP ``README.md``
   * - SQLite y persistencia
     - Tabla de fragmentos con texto, BLOB de embedding, revisión del algoritmo, identidad del codificador y dimensión; memoria de usuario en otra tabla; transcripción del chat en archivos privados con promoción de temporales
     - OC ``storage/VectorStore.kt:740-770``; ``storage/MemoryStore.kt:251``; OD ``RUNTIME_LIMITS.md``
   * - RAG y recuperación de documentos
     - Fragmentación de 512 caracteres con solapamiento de 64 y corte en límites de párrafo o frase; ingesta **atómica**: se calculan todos los embeddings y solo si todos se obtienen se sustituyen las filas del documento en una transacción; tamaño máximo de documento por ingesta
     - OC ``storage/DocumentChunker.kt:11-18``, ``:43-62``; ``storage/RagManager.kt:35-55``, ``:71-80``, ``:96-107``
   * - Embeddings
     - Los produce **el mismo modelo generativo cargado** (``engine.encode`` → ``Engine::encode``), solo con modelos sin *pooling* (``LLAMA_POOLING_TYPE_NONE``)
     - OC ``service/InferenceService.kt:430-432``; ``bridge/NativeLlmBridge.kt:236-246``; ``Engine.cpp:2164-2232``
   * - Búsqueda semántica
     - Coseno sobre todas las filas compatibles (selección de los *k* mejores en Kotlin, sin índice vectorial); filtrado por documento
     - OC ``storage/VectorStore.kt:30``, ``:387-430``
   * - Identidad de los vectores
     - La identidad del codificador es el SHA-256 del modelo activo más la revisión y una época: dos vectores solo se comparan si la identidad coincide; cambiar de modelo deja los índices anteriores incompatibles
     - OC ``storage/VectorStore.kt:121-150``; ``service/InferenceService.kt:2242-2247``
   * - Privacidad
     - Inferencia y RAG locales; existe además un cliente de un enrutador en la nube y autenticación Supabase (``cloud/``)
     - OC ``cloud/prismatix/PrismatixConfig.kt:24``; ``cloud/auth/SupabaseAuthConfig.kt:6``

**Aporte a la consulta de transcripciones (EA).** Tres mecanismos son trasladables como conocimiento a la búsqueda entre conferencias (escenario §4, punto 16): la ingesta atómica por documento (no deja un índice mezclado tras un fallo, relacionado con NEED-02), la **identidad del codificador por vector** (impide comparar vectores de modelos distintos, relacionado con R-42) y la fragmentación con solapamiento. No es trasladable el uso del modelo generativo como codificador: acopla el índice al modelo de chat que esté cargado y obliga a reindexar al cambiarlo (INF a partir de ``InferenceService.kt:2242-2247``); Off Grid AI (MiniLM dedicado) y Gallery (EmbeddingGemma-2) usan un modelo de embeddings propio. Para transcripciones, además, la búsqueda exacta no necesita inferencia (§70): un índice textual cubre la búsqueda por términos y la semántica es un complemento.

6. Otras aplicaciones (§68)
---------------------------

Profundidad proporcional a su aportación diferencial.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aplicación
     - Aportación diferencial
     - Evidencia
     - Disposición
   * - Off Grid AI
     - (1) **Gestor de residencia de modelos para varias modalidades** (texto, ASR, TTS, imagen) con presupuesto físico por dispositivo y plataforma, expulsión y veto del propietario («no expulsar un modelo en uso, p. ej. TTS reproduciendo»). (2) Dos motores de texto (LiteRT y llama.rn) con capacidades derivadas del motor. (3) ASR con Qwen3-ASR (GGUF y proyector de audio de llama.cpp ``mtmd``), con un contexto de 4096 tokens que el código describe como «unos minutos» de audio a unos 13 tokens por segundo, y con Whisper en tiempo real. (4) RAG con un modelo de embeddings dedicado (``all-MiniLM-L6-v2-Q8_0.gguf``) y documento identificado por SHA-256. (5) Equipo emparejado: búsqueda en Off Grid AI Desktop, servidores OpenAI de la LAN, sincronización directa cifrada sin relay (puerto 37878) y trabajos remotos de vídeo que conservan el identificador al reintentar
     - OC ``src/services/modelResidency/residents.ts:1-30``; ``src/services/memoryBudget.ts:1-20``; ``src/services/engines.ts``; ``src/services/qwenAsrEngine.ts:1-20``; ``src/services/whisperService.ts:1-2``; ``src/services/rag/embedding.ts:11-16``; ``src/services/rag/database.ts:2``; ``src/services/pairedComputerSearch.ts``; OD ``docs/PERSONAL_MESH.md``; ``docs/VIDEO_GENERATION.md:13``, ``:58``
     - EXTENDS_EXISTING (C09, NEED-08, R-39); DEFERRED (Qwen3-ASR, a la investigación de modelos). **Ampliado en la 1.4.2:** la política de residencia está en el paquete privado ``@offgrid/models`` y solo se conoce por pruebas; ningún residente se fija en producción; la contabilidad diverge de la memoria real en varios caminos (:doc:`residencia de modelos y memoria </knowledge-base/research/model-residency-and-memory-analysis>`, RES-01 a RES-10); la sincronización entre equipos y la delegación de tareas son Pro, no del núcleo público (:doc:`ejecución entre dispositivos, §2 </knowledge-base/research/linked-device-execution-analysis>`)
   * - OnDevice LLM
     - (1) ``RecoveryState``: registro atómico de cierre limpio; si la sesión anterior no cerró bien, el siguiente arranque entra en modo seguro sin cargas pesadas automáticas. (2) ``ModelResidency``: decide si LLM y VLM caben a la vez y precarga pesos en la caché de páginas. (3) Transcripción de **archivos** con ``SFSpeechRecognizer`` en modo local y Whisper con ``whisper_full``. (4) APIs locales OpenAI, Anthropic y Ollama autenticadas y canal con Mac emparejado
     - OC ``IOSLocalLLM/Services/RecoveryState.swift:1-12``; ``ModelResidency.swift:1-8``; ``AudioTranscriptionService.swift:1-20``; ``Voice/WhisperService.swift:53-100``; OD ``ARCHITECTURE.md:12``, ``:46``
     - EXTENDS_EXISTING (C05, NEED-02, C09)
   * - mobileLLM
     - ``BGContinuedProcessing`` de iOS 26 para continuar trabajos largos con la aplicación en segundo plano, con GPU solo si el dispositivo la admite, y estrategia de «fallar si no puede empezar ya»; motores separados por paquete (MLX, llama.cpp, Apple)
     - OC ``App/ContinuedProcessingBridge.swift:1-10``; ``Packages/LLMEngineMLX/Package.swift:18-21``
     - EXTENDS_EXISTING (R-31, NEED-02)
   * - Lantern
     - Comprobación previa por modelo (RAM, memoria asignable por el proceso, disco, Metal) con veredicto «sí», «sí con aviso» o «no en este teléfono»; respuesta a la presión de memoria (descartar contexto en aviso, descargar pesos en crítico o en segundo plano, recargar al siguiente envío); benchmark como instrumento con exportación JSON y CSV
     - OC ``Lantern/Core/Device/DeviceCapability.swift:106``; ``Lantern/Core/Memory/MemoryPressureMonitor.swift:38``, ``:54``; AP ``README.md``
     - EXTENDS_EXISTING (C09, SUP-P10)
   * - ChatterUI
     - Guardado y carga de la caché KV de la sesión en archivo para reanudar sin recalcular el prompt
     - OC ``lib/engine/Local/LlamaLocal.ts:289-341``
     - DEFERRED (C05; checkpoints de §94, investigación de procesamiento incremental)
   * - OfflineLLM
     - Garantía verificable de funcionamiento sin red: el manifiesto no declara ``INTERNET`` ni el estado de red, con un comentario que lo prohíbe; importación manual de GGUF
     - OC ``app/src/main/AndroidManifest.xml:13-16``
     - EXTENDS_EXISTING (NEED-07)
   * - SmolChat
     - Siete bibliotecas nativas compiladas para combinaciones de extensiones ARM (``armv8``, ``fp16``, ``dotprod``, ``i8mm``, ``SVE``) y elección en tiempo de ejecución con ``cpu_features``; ASR Moonshine. El módulo ``smolvectordb`` no aparece referenciado desde ``app/`` en las búsquedas realizadas
     - OC ``smollm/src/main/cpp/CMakeLists.txt:125-134``; ``smollm/src/main/java/io/shubham0204/smollm/SmolLM.kt:33-73``; ``app/.../llm/speech2text/MyTranscriber.java:9-10``. **Ampliado en la 1.4.2:** las variantes no optimizan los kernels de ggml (:doc:`SmolChat, §9 </knowledge-base/research/smolchat-android-analysis>`); ``smolvectordb`` no figura en las dependencias de ``app`` (``app/build.gradle.kts:95-96``; :doc:`búsqueda y recuperación, §6 </knowledge-base/research/search-and-retrieval-analysis>`, SR-08); servidor compatible con OpenAI en Ktor (:doc:`ejecución entre dispositivos, §4 </knowledge-base/research/linked-device-execution-analysis>`)
     - EXTENDS_EXISTING (R-39), conservada; la lectura «optimizada para dotprod, i8mm y SVE» se corrige (SC-VAR-01)
   * - Pocket LLM
     - LiteRT-LM, ONNX Runtime y sherpa-onnx en una sola aplicación Kotlin; servidor LAN con interfaz web; traductor sin conexión y dictado con Whisper declarados
     - OC ``pocket_llm_src/app/build.gradle.kts:115-164``; AP ``README.md``
     - DEFERRED
   * - Local-LLM
     - Servidores remotos (LM Studio, Ollama, ``llama-server``) con descubrimiento por escaneo, comprobación de disponibilidad antes de listarlos y acceso por Tailscale; medidor de ocupación de la caché KV real; TTFT
     - AP ``README.md`` (sección *Additions in this fork*)
     - DEFERRED (§81, equipos vinculados)
   * - MLC LLM
     - Motor en proceso con protocolo OpenAI interno sobre FFI; catálogo de empaquetado con ``estimated_vram_bytes``; la investigación de inferencia registra que ese valor solo cuenta parámetros (cota inferior)
     - OC ``android/mlc4j/src/main/java/ai/mlc/mlcllm/JSONFFIEngine.java``, ``OpenAIProtocol.kt:19-22``; ``android/MLCChat/mlc-package-config.json:6-33``
     - DEFERRED (investigación de runtimes)
   * - Open Edge AI
     - LiteRT-LM cargado por reflexión en Android y Apple Foundation Models en iOS; LiteRT-LM para iOS solo compilándolo localmente; último commit de mayo de 2026
     - OC ``android/app/build.gradle:124-127``; ``android/.../core/LiteRtLmReflector.kt``; ``ios/OpenEdgeAI/AIEngineFoundationModelClient.swift``; OD ``ios/Frameworks/README.md``
     - DEFERRED
   * - HushAI
     - Puente JNI que solo usa ``llama.h`` para resistir cambios de ``common/`` y fija la etiqueta de llama.cpp con ``FetchContent``
     - OC ``app/src/main/cpp/CMakeLists.txt:14-17``; AP ``README.md``
     - NOT_APPLICABLE (aplicación de chat; el patrón de fijación ya está en ADR-0038 para ffmpeg)
   * - llmobi
     - Un acceso directo por modelo; catálogo servido por una API en Cloudflare Workers (depende de Internet para el catálogo)
     - OC ``api/wrangler.toml``, ``api/schema.sql``
     - NOT_APPLICABLE
   * - Local AI Studio
     - Sin código: solo README
     - OC ``git ls-tree``
     - UNVERIFIED

7. Aplicaciones sin código público
----------------------------------

Solo hay afirmaciones del proyecto (AP). No se inventa acceso ni comportamiento; las fichas fueron consultadas el 2026-11-29.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aplicación
     - Fuente oficial
     - Afirmaciones (AP)
     - Lo que no se pudo verificar
   * - Layla
     - App Store ``id6456886656``; el sitio ``layla-network.ai`` no fue accesible desde la sesión
     - Layla Network Pty Ltd; iPhone, iPad, Mac (M1+); pago con compras integradas; modelos GGUF propios, Stable Diffusion, imagen con LiteRT, más de 100 voces (Phonon, Kokoro, clonación con PocketTTS), conexión a PC, a Layla Server o a Layla Cloud y a puntos OpenAI; solo teléfonos insignia con 8 GB o más
     - Runtime, gestión de memoria, recuperación; sus etiquetas de privacidad declaran recogida de datos no vinculada a la identidad
   * - Private LLM
     - App Store ``id6448106860``; el sitio ``privatellm.app`` no fue accesible desde la sesión
     - Numen Technologies Limited; iPhone, iPad, Mac y visionOS; pago único; «mlc-llm based inference engine», cuantización OmniQuant, Siri y Atajos, sin conexión
     - Todo lo de ejecución; la relación con MLC LLM es declarada
   * - Locally AI by LM Studio
     - App Store ``id6741426692``; blog ``lmstudio.ai/blog/locally-lm-link`` (2026-06-04)
     - Element Labs Inc; gratuita; iOS 18.1 y macOS 26; «Powered by Apple MLX»; Apple Foundation Models desde la 1.65.0; LM Link (1.57.0) conecta con LM Studio en una computadora con cifrado de extremo a extremo; el blog informa que LM Studio adquirió Locally en 2026
     - Si LM Link es directo o con relay (el blog no lo dice); runtime efectivo

8. Comparación de estrategias de integración y ejecución (§53)
--------------------------------------------------------------

Esta sección contrasta las aplicaciones de inteligencia artificial de §53 (PocketPal AI, Google AI Edge Gallery, MNN, Open Edge AI) con las demás de la población. La comparación con Electron Cash, VoiceBlueprintPro y VLC pertenece a otras investigaciones de la misma instrucción.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Estrategia
     - Referencias (efectivas en código)
     - Problema que resuelve
     - Compromisos que introduce
   * - Biblioteca integrada vía puente de un *framework* multiplataforma (JSI)
     - PocketPal AI, Off Grid AI, ChatterUI (``llama.rn``, ``whisper.rn``)
     - Una interfaz para Android e iOS con el runtime nativo en el mismo proceso; llamadas asíncronas sin serializar por el puente clásico
     - Dependencia de un *binding* de terceros que hay que fijar y parchear (§5.1); cabeceras ggml duplicadas entre ``llama.rn`` y ``whisper.rn`` (``ios/Podfile:66-68``); un fallo nativo tumba la aplicación
   * - Biblioteca integrada vía JNI propio
     - PrismLocal, SmolChat, OfflineLLM, HushAI, Local-LLM, MNN Chat
     - Control total del ciclo de vida, la cancelación y la memoria; variantes por CPU (SmolChat). **Precisado en la 1.4.2:** el control es posible, no garantizado: el chat de SmolChat libera el contexto sin esperar a la operación nativa y sus variantes solo afectan al JNI (:doc:`SmolChat, §9 y §16 </knowledge-base/research/smolchat-android-analysis>`)
     - Mantenimiento del puente frente a cambios de llama.cpp (HushAI evita ``common/``); solo Android
   * - Biblioteca de proveedor (AAR o paquete) con formato propio
     - Gallery, Open Edge AI, Pocket LLM (LiteRT-LM, MediaPipe)
     - Aceleración GPU/NPU integrada y modelos preparados por el proveedor
     - Formato ``.litertlm`` específico; disponibilidad desigual por plataforma (sin binario iOS publicado, ``ios/Frameworks/README.md`` de Open Edge AI); combinaciones de *backend* fijadas por modelo
   * - Motor propio con *backends* por SoC
     - MNN
     - Rendimiento por hardware y almacenamiento híbrido (``mmap`` de pesos y KV)
     - Formato ``.mnn`` y conversión previa; calificación desigual por *backend* (§5.3)
   * - Modelos compilados
     - MLC LLM (y Private LLM, declarado)
     - Rendimiento por compilación específica de GPU
     - Librería de modelo por plataforma y versión; catálogo cerrado en la app
   * - Proceso independiente con API HTTP local
     - AiPaca
     - Aislamiento de fallos, liberación completa, contrato estable
     - Solo Android (R-31); arranque lento; condiciones de tienda por cualificar (§5.4)
   * - Servidor HTTP local expuesto por la propia app
     - PocketPal AI, MNN Chat, AiPaca, OnDevice LLM, Pocket LLM; SmolChat (añadido en la 1.4.2: Ktor en un servicio en primer plano)
     - Reutilizar el modelo cargado desde otras apps o equipos
     - Superficie de ataque (por eso claves de API y límites de conexión, §5.1); consumo continuo
   * - Equipos vinculados (procesamiento en otro equipo del usuario)
     - Off Grid AI, OnDevice LLM, Local-LLM, PocketPal AI; Locally AI y Layla (declarado)
     - Ejecutar modelos mayores que los que caben en el teléfono
     - Disponibilidad de red, emparejamiento, cifrado y reintento; **no es procesamiento en el teléfono** (§69)
   * - Modelo del sistema operativo
     - Gallery (AICore), Open Edge AI y mobileLLM (Apple Foundation Models); Locally AI (declarado)
     - Sin descarga y con aceleración del fabricante
     - Disponibilidad por dispositivo y versión; modelo no elegible ni versionable por la app

**Núcleo compartido frente a aplicaciones nativas (INF).** Entre las referencias con código, solo dos comparten código entre Android e iOS por encima del runtime: PocketPal AI y Off Grid AI (React Native). Open Edge AI usa React Native solo en Android y una aplicación SwiftUI separada en iOS; MNN y MLC LLM comparten el motor C++ y escriben dos aplicaciones nativas. Ninguna comparte un núcleo de procesamiento de contenido (trabajos, resultados, recuperación) entre plataformas: comparten, como mucho, el runtime. Esto no contradice la orientación de ehangor hacia un núcleo único, pero indica que esas aplicaciones no son evidencia a favor ni en contra de ella.

9. Soporte declarado frente a ejecución efectiva
------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Afirmación (AP u OD)
     - Observación de código (OC)
     - Conclusión
   * - Gallery está en Android, iOS y macOS (``README.md:15-17``)
     - Solo hay código Android
     - iOS y macOS: UNVERIFIED en código
   * - Off Grid AI hace RAG con MiniLM y voz con Kokoro (``README.md``)
     - El embebedor MiniLM está en ``src/services/rag``; los paquetes ``@offgrid/rag`` y ``@offgrid/speech`` y las extensiones Pro no están en el repositorio. **Corregido en la 1.4.2:** los doce paquetes ``@offgrid/*`` (no solo ``rag`` y ``speech``) están en el repositorio privado ``shared``; Kokoro está en el submódulo privado ``pro`` y corre en CPU con ExecuTorch (:doc:`Off Grid AI, §3 y §7 </knowledge-base/research/off-grid-ai-analysis>`)
     - Parcialmente verificable
   * - Local AI Studio usa MLX con arquitectura limpia (``README.md``)
     - No hay código
     - UNVERIFIED
   * - PrismLocal descarga modelos verificados con SHA-256 (``README.md``)
     - La identidad del modelo usa ``sha256`` (``InferenceService.kt:2244``); la verificación de descarga no se leyó
     - Parcialmente verificado
   * - MNN-LLM supera a llama.cpp en prefill y decode en CPU Android (``apps/Android/MnnLlmChat/README.md``)
     - No hay experimento propio
     - Afirmación del proyecto; no se adopta como dato
   * - Hexagon de Off Grid AI solo acelera ``Q4_0`` y ``Q8_0`` (``README.md:92``)
     - No se leyó el código de selección de *backend*. **1.4.2 (OC de la política de la aplicación, no del *backend*; QA142-T-10):** ``ACCELERABLE_QUANTS = ['Q4_0', 'Q8_0']`` y el comentario de que un K-quant carga pero corre en CPU sin aviso (``src/utils/acceleration.ts:5-18``; :doc:`Off Grid AI, §9 </knowledge-base/research/off-grid-ai-analysis>`, OGP-12)
     - Afirmación del proyecto, coherente con la documentación de MNN para su propio *backend* Hexagon (§5.3) pero no comprobada. **1.4.2:** verificado en código (elegibilidad); la aceleración efectiva en dispositivo sigue sin medirse. **Corrección QA142-T-10:** lo verificado es la lista de elegibilidad y un comentario de la aplicación (Declarado en código), no el *backend*; en llama.cpp ``0ec4027`` ggml-hexagon ya define tipos K-quant, por lo que la restricción depende de la revisión de llama.cpp de las ``libggml-htp`` incluidas, no determinada
   * - PocketPal AI tiene benchmarks y clasificación de dispositivos
     - Sí, con pruebas existentes (no ejecutadas) para la clasificación
     - Verificado en código

10. Aplicabilidad a ehangor
---------------------------

Evaluación según §22. «Cobertura» indica la autoridad existente; «Disposición», la de §134. Ninguna fila selecciona un runtime, un modelo ni un lenguaje.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Hallazgo
     - Problema y actor
     - Mecanismo de referencia
     - Evidencia
     - Alternativas
     - Restricciones
     - Cobertura
     - Disposición
   * - H-01 Estimación de memoria antes de cargar
     - Evitar cierres por falta de memoria al ejecutar una operación (Usuario)
     - Pesos + KV por capas y contexto + búfer de cómputo, con margen (PocketPal); archivo + reserva fija (AiPaca); comprobación previa con veredicto (Lantern)
     - OC §5.1, §5.4, §6
     - Medición en ejecución (benchmarks)
     - Fórmulas de LLM; ASR y TTS tienen otro perfil (PocketPal usa ``runtimeBytes`` fijos por nivel ASR, ``asr/constants.ts:163-185``)
     - C09, SUP-P10, R-39
     - EXTENDS_EXISTING
   * - H-02 Clasificación de dispositivos por matriz RAM × SoC
     - Recomendar qué puede ejecutarse en un equipo
     - Reglas versionadas y descargables con copia empaquetada (PocketPal); perfiles por dispositivo y modelo (AiPaca)
     - OC §5.1, §5.4
     - Medición directa en el equipo
     - §99 prohíbe adoptar automáticamente las categorías ``low``…``flagship`` y usar umbrales de chat como criterio de traducción técnica
     - SUP-P10
     - EXTENDS_EXISTING
   * - H-03 Descarga de modelos reanudable y verificada
     - No perder descargas grandes ni aceptar archivos corruptos (NEED-02)
     - ``Range``/``If-Range`` con ``.part`` (PocketPal); partes persistidas y SHA-256 (AiPaca); UIDT en Android 14+ o WorkManager
     - OC §5.1, §5.4
     - Descarga sin reanudación con reintento completo
     - PocketPal no verifica hash en las descargas GGUF: la verificación por tamaño y firma no detecta una corrupción de igual tamaño (INF). **Ampliado en la 1.4.2:** OGAM recibe el SHA-256 pero en Android solo lo calcula si el tamaño final difiere y no lo calcula en iOS ni para Whisper; SmolChat descarta el SHA-256 y descarga de ``main`` sin revisión fijada; la completitud de un modelo de varios archivos se decide por existencia o tamaño (:doc:`adquisición de modelos y artefactos </knowledge-base/research/model-artifact-acquisition-analysis>`, MA-04, MA-07, MA-10; R-53)
     - UC-39, C05
     - EXTENDS_EXISTING
   * - H-04 Carga con «gana el último pedido» y *mutex* único de contexto
     - Evitar condiciones de carrera al cambiar de modelo
     - Fase sin bloqueo para preguntar al usuario y fase con *mutex* para la operación nativa (PocketPal)
     - OC ``ModelStore.ts:2335-2440``
     - Cola estricta de operaciones
     - Diseño interno de una app de chat; aquí solo como conocimiento
     - C09, UC-39
     - DEFERRED (Analysis and Design)
   * - H-05 Liberación ordenada y en segundo plano
     - No retener memoria cuando el Usuario no usa la operación
     - Abortar generación → liberar proyector → liberar contexto; liberación al pasar a segundo plano (PocketPal); descarte por presión de memoria (Lantern)
     - OC §5.1, §6
     - Mantener residente
     - Contradice procesar en segundo plano un trabajo largo: requiere decidir qué operaciones continúan (relación con H-09)
     - C09, R-33
     - EXTENDS_EXISTING
   * - H-06 Residencia de varios modelos por modalidad
     - Encadenar ASR, traducción y TTS sin exceder la memoria (escenario §4, puntos 4 a 10)
     - Presupuesto por dispositivo, expulsión y veto del modelo en uso (Off Grid AI); LLM+VLM simultáneos (OnDevice LLM)
     - OC §6
     - Un solo modelo residente cada vez
     - Políticas propias de cada app
     - C09, C16
     - EXTENDS_EXISTING
   * - H-07 Cancelación cooperativa en el runtime
     - Detener una operación larga a petición (UC-33 a UC-38)
     - Bandera atómica entre lotes de decodificación (PrismLocal); ``cancelProcess`` (Gallery); ``stop`` de ``whisper.rn`` (PocketPal); matar el proceso (AiPaca)
     - OC §5.1, §5.2, §5.4, §5.5
     - —
     - La granularidad depende del runtime; en un proceso aparte la cancelación es total pero pierde el estado
     - C03, C16
     - EXTENDS_EXISTING
   * - H-08 Separación aplicación-inferencia en proceso independiente
     - Aislar fallos y liberar memoria por completo
     - ``llama-server`` como proceso hijo con salud, registro y *fallback* (AiPaca)
     - OC §5.4
     - Biblioteca integrada (mayoría)
     - Imposible en iOS (R-31); condiciones de tienda en Android
     - R-31, R-33
     - EXTENDS_EXISTING (CONFLICT con un núcleo único si se exigiera la misma estrategia en todas las plataformas: INF)
   * - H-09 Continuación de trabajos largos en iOS
     - Que una transcripción o un doblaje largos no se pierdan al salir de la app (NEED-02)
     - ``BGContinuedProcessing`` con estrategia de inicio inmediato (mobileLLM)
     - OC ``ContinuedProcessingBridge.swift``
     - Procesar solo en primer plano; delegar a un equipo vinculado
     - Solo iOS 26 o posterior; GPU solo si el dispositivo la admite
     - R-31, NEED-02
     - EXTENDS_EXISTING
   * - H-10 Recuperación tras cierre no limpio
     - No entrar en un ciclo de fallos al relanzar tras un cierre por memoria
     - Registro atómico de cierre limpio y modo seguro (OnDevice LLM); caché KV de sesión (ChatterUI)
     - OC §6
     - Reintento automático
     - —
     - C05, NEED-02
     - EXTENDS_EXISTING
   * - H-11 Búsqueda semántica multimodal por ventanas temporales de un vídeo
     - Encontrar un momento de una conferencia y saltar a él (escenario §4, puntos 13, 14 y 16)
     - Ventanas de fotogramas y audio con embeddings multimodales en SQLite y resultados con marca de tiempo (Gallery)
     - OC §5.2
     - Búsqueda textual sobre la transcripción con marcas de tiempo (sin inferencia, §70); embeddings de texto de los segmentos
     - Granularidad visual y sonora, no léxica; indexación costosa; modelo de embeddings específico
     - C19 (candidata), C17; escenario §4
     - NEW_CANDIDATE
   * - H-12 Índice semántico de documentos con identidad del codificador e ingesta atómica
     - Buscar entre transcripciones y productos derivados (NEED-04)
     - Fragmentación con solapamiento, ingesta todo o nada, identidad del codificador por vector (PrismLocal); modelo de embeddings dedicado (Off Grid AI)
     - OC §5.5, §6
     - Búsqueda exacta textual (sin inferencia)
     - El codificador generativo de PrismLocal no es trasladable; búsqueda por fuerza bruta. **Ampliado en la 1.4.2:** en OGAM la identidad del codificador es un identificador por documento, no el contenido del modelo, y un cambio de codificador vacía todos los vectores (:doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, SR-02, SR-03); ninguna referencia liga el vector a la revisión de su entrada
     - NEED-04, C17, R-42
     - NEW_CANDIDATE (sin cambio)
   * - H-13 Transcripción local de audio largo
     - Transcribir conferencias completas (UC-33)
     - Las referencias transcriben **micrófono o clips cortos** (PocketPal, Gallery ≤ 30 s, Off Grid AI «unos minutos»); solo OnDevice LLM transcribe un archivo (``SFSpeechRecognizer``) y tiene ``whisper_full``
     - OC §5.1, §5.2, §6
     - Segmentación propia (§93) con un motor ASR
     - Ninguna referencia demuestra transcripción de una conferencia larga con recuperación
     - UC-33, C16, R-38
     - EXTENDS_EXISTING (la brecha confirma que la segmentación y la recuperación no se resuelven con estas apps)
   * - H-14 Funcionamiento sin red verificable
     - Demostrar privacidad y operación sin conexión (NEED-07)
     - Manifiesto sin permiso ``INTERNET`` (OfflineLLM)
     - OC ``AndroidManifest.xml:13-16``
     - Modo sin red configurable
     - Impide descargar modelos dentro de la app: exige importación manual
     - NEED-07, BR-49
     - EXTENDS_EXISTING
   * - H-15 Procesamiento en un equipo vinculado del usuario
     - Ejecutar modelos mayores en un equipo propio (NEED-08)
     - Servidores OpenAI de la LAN, emparejamiento, sincronización directa cifrada, reintento con el mismo identificador de trabajo (Off Grid AI, Local-LLM, PocketPal AI)
     - OC y OD §6
     - Procesar solo en el teléfono
     - Seguridad, disponibilidad y consistencia; distinto de la inferencia en el dispositivo
     - NEED-08, §81
     - DEFERRED (investigación de equipos vinculados)
   * - H-16 Benchmark como instrumento reproducible
     - Cualificar dispositivos con datos comparables
     - Prefill, decode, TTFT, memoria pico, ejecución sostenida con estado térmico, configuración registrada con el resultado (PocketPal, Gallery, Lantern, MNN con energía)
     - OC y AP §5, §6
     - XeBench (§100)
     - Métricas de chat; no sustituyen la calidad de transcripción o traducción (§99)
     - SUP-P10, R-39
     - EXTENDS_EXISTING (a la investigación de cualificación)
   * - H-17 Interfaz de chat, personajes y tiendas de modelos
     - —
     - Todas las aplicaciones
     - AP
     - —
     - —
     - §70
     - NOT_APPLICABLE

11. Licencias por componente
----------------------------

Solo se registran las licencias leídas en los archivos ``LICENSE`` de los clones; las de modelos y binarios de terceros no se verificaron (pendiente). GPL, AGPL y la ausencia de licencia no detuvieron la investigación: el conocimiento se describe, el código no se copia.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Componente
     - Licencia leída
     - Consecuencia para ehangor (INF)
   * - Aplicaciones: PocketPal AI, Off Grid AI, Open Edge AI, Local-LLM, Pocket LLM, mobileLLM, OnDevice LLM
     - MIT
     - Reutilizable con atribución; aquí solo se estudian. **Corregido en la 1.4.2 para Off Grid AI:** MIT cubre solo el código del repositorio; los doce paquetes ``@offgrid/*`` de los que depende toda construcción declaran AGPL-3.0-only (``package-lock.json:130-262``) y la aplicación de escritorio es AGPL-3.0: para esos contratos, copyleft fuerte y solo conocimiento conceptual (:doc:`Off Grid AI, §13 y OGP-21 </knowledge-base/research/off-grid-ai-analysis>`; disposición anterior «permisiva», nueva «MIT con dependencias AGPL», §14.4)
   * - Aplicaciones: Gallery, MNN, SmolChat, OfflineLLM, PrismLocal, HushAI, llmobi; MLC LLM
     - Apache-2.0
     - Reutilizable con atribución y aviso de patentes
   * - AiPaca
     - GPL-3.0-or-later
     - Copiar código obligaría a GPL; solo mecanismos
   * - ChatterUI
     - AGPL-3.0
     - Ídem, con obligación por uso en red
   * - Lantern
     - Sin licencia
     - Todos los derechos reservados por omisión: solo conocimiento
   * - OnDevice LLM, material de muestra de Apple
     - Apple Sample Code License (``LICENSES/``)
     - Condiciones propias de Apple
   * - Runtimes: llama.cpp, whisper.cpp
     - MIT (``/tmp/ref141/llama.cpp`` y ``whisper.cpp``)
     - —
   * - Runtimes: LiteRT-LM, sherpa-onnx, MNN, MLC LLM
     - Apache-2.0
     - —
   * - Runtime: MLX Swift
     - MIT
     - —
   * - ``llama.rn``
     - MIT (``package.json``)
     - —
   * - Modelos y pesos (Gemma, Qwen, Parakeet, Kokoro, MiniLM, EmbeddingGemma…)
     - No verificadas en esta investigación
     - Pendiente; R-37 ya recoge que la licencia del modelo puede diferir de la del motor
   * - Binarios de proveedor (bibliotecas HTP de Hexagon, ``libOpenCL``, AICore)
     - No verificadas
     - Pendiente

12. Propuestas para autoridades compartidas
-------------------------------------------

Propuestas candidatas (PC). Este documento no modifica esas autoridades.

#. :doc:`Inventario de referencias </knowledge-base/research/reference-inventory>`: añadir las 22 aplicaciones con la identidad, el commit, la licencia y la disposición del §3, y ``mybigday/llama.rn`` ``a8b691b5be592ab540265f0d528d8f0c9ed7ce68`` como dependencia examinada de PocketPal AI, con autoridad de preservación en este documento.
#. SUP-P10 (:doc:`especificación suplementaria </requirements/supplementary-specification>`): citar como evidencia externa que la compatibilidad depende de la terna modelo-runtime-hardware (§5.3) y que las referencias separan estimación previa, clasificación del dispositivo y benchmark (H-01, H-02, H-16), sin adoptar sus categorías.
#. :doc:`Lista de riesgos </project-management/risk-list>`: ampliar R-39 con la evidencia de MNN (§5.3) y de Off Grid AI sobre Hexagon (AP); ampliar R-31 con el contraste AiPaca (proceso independiente en Android) y mobileLLM (``BGContinuedProcessing`` en iOS 26); ampliar R-42 con la identidad del codificador por vector (H-12); proponer un riesgo nuevo: «una verificación de descarga solo por tamaño y firma acepta un modelo corrupto de igual tamaño» (H-03).
#. :doc:`Modelo de capacidades </analysis/capabilities>`: anotar en C19 (candidata) el mecanismo H-11 como alternativa investigada, junto con la búsqueda textual sin inferencia, y en C09 los mecanismos H-01, H-05 y H-06.
#. :doc:`Diccionario del dominio </analysis/domain-dictionary>`: valorar si «residencia de modelo», «identidad del codificador» y «equipo vinculado» son términos del dominio o de diseño; esta investigación no lo decide.

13. Limitaciones e investigación pendiente
------------------------------------------

**Limitaciones.**

- Análisis estático sobre clones superficiales; nada se compiló ni se ejecutó. Las pruebas citadas como PE existen pero no se ejecutaron.
- MNN es un clon *sparse*: operadores, *kernels* y *backends* (``source/``) no se leyeron.
- ``llama.rn`` se leyó en una revisión posterior a la que integra PocketPal AI.
- Sin API de GitHub: no se comprobó por API la condición de bifurcación o renombrado; estrellas, actividad e *issues* no se consultaron.
- Los sitios ``layla-network.ai`` y ``privatellm.app`` no fueron accesibles desde la sesión; se usaron las fichas de App Store.
- En las aplicaciones de profundidad proporcional, las celdas «no examinado» indican falta de lectura, no ausencia.

**Investigación pendiente.**

- Verificar las licencias de los modelos de las *allowlists* y catálogos (Gallery, PocketPal AI, MNN, Off Grid AI) y de los binarios de proveedor.
- Leer la verificación de descarga de PrismLocal y de Gallery.
- Contrastar las afirmaciones de rendimiento de MNN y de Off Grid AI con un experimento proporcionado (§104), si la cualificación lo requiere.
- Leer ``@offgrid/rag`` y ``@offgrid/speech`` si se publican.
- Descubrimientos de §128 no investigados (DEFERRED, sin verificar en fuente primaria): Private Mind (Software Mansion, ExecuTorch), NobodyWho, Cactus, Runanywhere, ``react-native-litert-lm``, OmniInfer y Lemonade.

.. _knowledge-base-research-local-ai-applications-analysis-14-integral-comparison:

14. Comparación integral de referencias (instrucción 1.4.2, Parte XVII)
-----------------------------------------------------------------------

Ampliación del 2026-11-29 (instrucción ehangor 1.4.2, §92 y §93). Ninguna fila convierte una referencia en dependencia ni selecciona tecnología.

14.1 Ubicación, método y evidencia
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Por qué aquí.** La comparación de la Parte XVII es una comparación **entre referencias**; este documento ya es la autoridad que compara aplicaciones por integración, runtimes, aceleradores y modalidad (§4.1 y §8) y contiene las filas de OGAM y de SmolChat que la 1.4.2 corrige (§14.4). La :doc:`investigación de inferencia local </knowledge-base/research/on-device-inference-analysis>` conserva otra responsabilidad: la cobertura de las responsabilidades de **ehangor** (su §19). Poner la comparación allí mezclaría la evaluación de ehangor con la de las referencias; ponerla aquí evita además un documento paralelo. Las referencias del §92 que no son aplicaciones de inteligencia artificial (Electron Cash, VLC, mpv, FFmpeg) solo se **citan** por su autoridad, sin repetir su investigación.

**Evidencia** (instrucción 1.4.2, §16): **Declarado**, **Inspeccionado** (ruta, línea), **Cubierto por pruebas**, **Ejecutado**, **Restringido** e *inferencia del investigador*. Las afirmaciones de la instrucción se tratan como hipótesis que hay que comprobar en la revisión investigada; «verificada» significa que el código o el documento de la referencia, en esa revisión, la sostiene.

14.2 Responsabilidades prioritarias (§92)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Referencia y revisión
     - Responsabilidad según la instrucción
     - Verificación
     - Precisión de la 1.4.2
     - Autoridad
   * - VoiceBlueprintPro ``e9a2a637``
     - Transcripción, traducción, voz y doblaje
     - Verificada (Inspeccionado; pruebas identificadas, no ejecutadas)
     - Aporta también el modelo de pedido inmutable y *checkpoint* por segmento; la inferencia en el teléfono sigue sin corroborar (discrepancia JNI ampliada con ``NativeMp3Bridge``)
     - :doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §4 a §10
   * - Electron Cash ``eb43136``
     - Organización multiplataforma
     - Verificada
     - Núcleo Python con interfaces por plataforma; Android con Chaquopy; la cadena iOS es histórica, no vigente; no aporta nada sobre inferencia ni multimedia
     - :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §3
   * - VLC ``a75e766`` y mpv ``33b4c05``
     - Reproducción
     - Verificada
     - Incluye selección de pistas y subtítulos; licencias LGPL y GPL por componente
     - :doc:`reproducción multimedia </knowledge-base/research/multimedia-playback-analysis>`, §2, §7 y §14
   * - FFmpeg ``fd87ea0`` (fuentes) y build ``n9.0.2-39-g7adfbe40dc``
     - Procesamiento multimedia
     - Verificada
     - **No es solo una referencia:** es dependencia de ehangor con build gestionada y verificada fuera del repositorio (ADR-0038, ADR-0039; ``scripts/acquire_ffmpeg.py``)
     - :doc:`reproducción multimedia </knowledge-base/research/multimedia-playback-analysis>`, §7; :doc:`inventario </knowledge-base/research/reference-inventory>`
   * - PocketPal AI ``25b1c1c``
     - Administración de modelos móviles
     - Verificada
     - Estimación de memoria, descarga reanudable, reglas de dispositivo y benchmark; **no** verifica el hash de las descargas GGUF (R-53); su servidor local es de PocketPal, no de OGAM (§14.4)
     - §5.1; :doc:`adquisición de modelos y artefactos </knowledge-base/research/model-artifact-acquisition-analysis>`, §7
   * - Google AI Edge Gallery ``e4624eb``
     - Comprensión multimodal
     - Parcialmente verificada
     - Solo hay código Android; iOS y macOS, declarados, sin código en el repositorio
     - §5.2 y §9
   * - MNN ``73d5297``
     - Optimización y motores de inferencia
     - Parcialmente verificada (clon disperso)
     - Los *kernels* y *backends* (``source/``) no se leyeron; las cifras de rendimiento son afirmaciones del proyecto
     - §5.3
   * - OGAM ``25ed01f``
     - Residencia, memoria, coordinación de runtimes
     - Verificada con restricción
     - La política de residencia está en ``@offgrid/models`` (privado): solo verificable por pruebas; no existe construcción pública independiente; los paquetes compartidos son AGPL-3.0-only
     - :doc:`residencia de modelos y memoria </knowledge-base/research/model-residency-and-memory-analysis>`; :doc:`Off Grid AI </knowledge-base/research/off-grid-ai-analysis>`
   * - SmolChat ``af1ad0a``
     - Integración nativa Android y construcción
     - Verificada
     - Las variantes por CPU no optimizan ggml; tiene además un servidor de inferencia (Ktor); el AAR no se construye en CI
     - :doc:`análisis de SmolChat-Android </knowledge-base/research/smolchat-android-analysis>`
   * - Moonshine (``moonshine-voice`` 0.0.56 en SmolChat; repositorio ``d8d8fa2``, agente ``speech``)
     - ASR especializado
     - Parcialmente verificada
     - Verificado como dependencia de SmolChat (``gradle/libs.versions.toml:19``; ``app/build.gradle.kts:138-139``, Inspeccionado); licencia MIT salvo los modelos sin *streaming* de idiomas distintos del inglés, incluido el español (Declarado); su calidad para ehangor no está evaluada
     - :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §23
   * - PocketPal Device Rules ``87da0ef``
     - Cualificación según dispositivo
     - Precisada
     - Es **clasificación y recomendación** por RAM y SoC con umbrales de chat, no cualificación de una actividad; sus categorías no se adoptan
     - :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §3
   * - XeBench ``1d7a74d``
     - Evaluación reproducible
     - Verificada en su método
     - Veredicto recalculado desde la evidencia; sin calidad todavía («Missing quality cannot qualify a comparison»); no es dependencia
     - :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §4

**Lectura (inferencia del investigador).** Ninguna referencia cubre por sí sola la combinación que ehangor necesita (contenido extenso, recuperación por segmento, resultados con procedencia): cada una aporta una responsabilidad, y ninguna la convierte en dependencia obligatoria (§92).

14.3 OGAM frente a SmolChat (§93)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Revisiones: OGAM ``25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90``; SmolChat-Android ``af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3``. Las doce primeras filas son las de la instrucción; las demás, ampliaciones.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dimensión
     - OGAM
     - SmolChat
     - Afirmación de la instrucción
   * - Aplicación
     - React Native 0.83.1 (``package.json:77``), con módulos nativos Kotlin (``android/app/src/main/java/ai/offgridmobile/``) y Swift/Objective-C (``ios/``)
     - Android nativo con Jetpack Compose; cuatro módulos Gradle
     - Verificada en ambas
   * - Integración principal LLM
     - ``llama.rn`` como bifurcación publicada ``@ogai/llama.rn@0.13.0-b12722`` (``package.json:71``); además LiteRT en Android (``android/app/build.gradle:228``)
     - JNI propio sobre llama.cpp (``smollm``), con la integración en ``LLMInference.cpp``
     - Verificada; se precisa que OGAM usa una **bifurcación** y un segundo motor de texto
   * - Lenguaje de aplicación
     - TypeScript (``typescript`` ``^5.8.3``, ``package.json:152``) más Kotlin y Swift en los módulos nativos
     - Kotlin; C++ en el JNI
     - Verificada
   * - Runtimes
     - llama.cpp, whisper.cpp, LiteRT (Android), ExecuTorch, stable-diffusion.cpp, MNN y QNN en un proceso aparte para imagen, Core ML (iOS) (:doc:`Off Grid AI, §7 </knowledge-base/research/off-grid-ai-analysis>`)
     - llama.cpp (submódulo ``0ec4027``) para LLM; la biblioteca Moonshine para ASR (su runtime interno no se inspeccionó)
     - Verificada
   * - Model Residency
     - Gestor con registro, presupuesto, expulsión y *lock* FIFO global; política en paquete privado; divergencias con la memoria real (:doc:`residencia, §2 y §9 </knowledge-base/research/model-residency-and-memory-analysis>`)
     - **No cubierta:** una instancia por función (chat y servidor), sin registro ni coordinación de memoria; descarga en ``onStop`` si no hay inferencia
     - «Investigar cobertura» de SmolChat: **ausente**
   * - Memory Budget
     - Fracciones por plataforma y RAM; 50 % y 60 % con aserciones exactas en pruebas, 70 % (Android) y 78 % (iOS) solo en comentarios; la política está en un paquete privado (corregido por QA142-T-11; antes «verificadas por pruebas, no por código»)
     - **Ausente:** delega en ``mmap``; muestra ``availMem`` como memoria «usada» (:doc:`SmolChat, §15 </knowledge-base/research/smolchat-android-analysis>`)
     - «Política identificada» en OGAM: verificada con restricción; SmolChat: **ausente**
   * - ASR
     - Whisper (``whisper.rn`` 0.7.4) y Qwen3-ASR (llama.cpp con proyector de audio), con respaldo Qwen3-ASR → Whisper avisado (``src/services/whisperService.ts:703-731``)
     - Moonshine (``moonshine-voice`` 0.0.56) para dictado
     - Verificada; se añade el respaldo entre motores
   * - Construcción
     - npm, Gradle y CocoaPods; **sin construcción pública independiente**: depende del repositorio privado ``shared`` (OGP-03)
     - Gradle con módulos ``app``, ``smollm``, ``smolvectordb`` y ``hf-model-hub-api``; CMake y NDK 27.2; la CI produce solo el APK (:doc:`SmolChat, §2 y §5 </knowledge-base/research/smolchat-android-analysis>`)
     - Precisada: «dependencias compartidas» son privadas; el AAR de SmolChat no se publica en CI
   * - Servidor de inferencia
     - En el núcleo público no se encontró un servidor compatible con OpenAI en el teléfono (``git grep -i localApiServer`` sin resultados; Inspeccionado): el teléfono es **cliente** de servidores de la LAN (``src/services/networkDiscovery.ts``); los únicos servidores HTTP locales son el subproceso de imagen en ``localhost:18081`` (``LocalDreamModule.kt:30-31``) y el canal de archivos de sincronización (``sync/BlobServer.kt``); lo que haya en ``pro`` es Restringido
     - Ktor 3.0.2 (CIO) en un servicio en primer plano ``specialUse`` (``app/build.gradle.kts:145-147``; :doc:`ejecución entre dispositivos, §4 a §8 </knowledge-base/research/linked-device-execution-analysis>`)
     - OGAM: investigado (ausente en el núcleo público); SmolChat: verificada
   * - iOS
     - Proyecto ``ios/OffgridMobile.xcodeproj`` con ``Podfile``; LiteRT sin módulo iOS
     - Ninguna (no hay directorio iOS)
     - Verificada
   * - Vectorización
     - RAG con embebedor MiniLM en ``src/services/rag`` y motor ``@offgrid/rag`` privado; vaciado y re-embedding al cambiar de codificador (SR-03)
     - ``smolvectordb`` existe pero **no está integrado**; dimensión fija 328; sin RAG (SR-08)
     - Precisada: la «biblioteca vectorial identificada» de SmolChat no la usa la aplicación
   * - Licencia principal
     - MIT del repositorio; paquetes ``@offgrid/*`` AGPL-3.0-only (Declarado en ``package-lock.json``)
     - Apache-2.0 (``LICENSE``); llama.cpp MIT; cpu_features Apache-2.0
     - Precisada para OGAM: la licencia efectiva de una construcción no es solo MIT
   * - Seguridad del contexto nativo
     - Carril nativo por contexto para ASR y espera de las llamadas nativas antes de liberar el texto
     - El chat libera sin esperar y no serializa; el servidor sí, con ``Mutex`` (SC-LIFE-01)
     - Ampliación
   * - Presión de memoria
     - ``handleMemoryWarning`` bajo el mismo *lock*; en Android depende de ``AppState`` de React Native (no verificado)
     - Sin ``onTrimMemory`` ni ``onLowMemory``
     - Ampliación
   * - Sustitución de modelo
     - Avisada (ASR)
     - Silenciosa en el servidor (``OpenAIServerManager.kt:557-567``)
     - Ampliación
   * - Aceleración
     - OpenCL, Hexagon HTP (la aplicación solo marca como acelerables ``Q4_0`` y ``Q8_0``), Metal, Core ML, NPU de LiteRT; comprobación de equivalencia y de aterrizaje en NPU
     - Solo CPU; variantes que afectan al JNI; Vulkan enlazado sin *backend*
     - Ampliación
   * - Adquisición de modelos
     - SHA-256 solo ante tamaño discrepante en Android; ninguno en iOS ni en Whisper (MA-04)
     - API de Hugging Face; sin SHA-256 ni revisión fijada (MA-10)
     - Ampliación
   * - Actualización del motor
     - Engine Packs firmados, a prueba y con retorno (OGP-16)
     - Submódulo de llama.cpp fijado; actualización por recompilación
     - Ampliación
   * - Pruebas e integración continua
     - 1191 rutas en ``__tests__/`` más JUnit y XCTest (no ejecutadas); la CI necesita el repositorio privado
     - Cuatro archivos de prueba (dos instrumentadas); la CI no ejecuta pruebas
     - Ampliación
   * - Otros equipos del Usuario
     - Cliente de servidores de la LAN; sincronización y delegación de tareas en Pro (no inspeccionable)
     - Servidor para otros clientes; ninguna selección de destino
     - Ampliación

**Lectura (inferencia del investigador).** Las dos referencias resuelven problemas distintos: OGAM coordina **varios modelos en un mismo proceso** y por eso necesita residencia, presupuesto y serialización; SmolChat integra **un runtime** en Android con una construcción nativa propia y deja la memoria al sistema. Para ehangor, OGAM informa la matriz de responsabilidades (:ref:`inferencia local, §19 <knowledge-base-research-on-device-inference-analysis-19-differential-coverage-matrix>`) y SmolChat, la construcción nativa y sus límites.

14.4 Correcciones trazables de la 1.4.1 (§162)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Las tablas anteriores conservan el texto de la 1.4.1 y añaden la corrección marcada.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Ubicación
     - Disposición o afirmación anterior
     - Evidencia nueva
     - Fundamento
     - Impacto
     - Nueva disposición
   * - §4.1 y §8, SmolChat, modalidad
     - «Biblioteca en proceso»
     - Servidor Ktor en un servicio en primer plano ``specialUse`` (``server/OpenAIServerManager.kt``, ``OpenAIServerService.kt``, ``AndroidManifest.xml:67-74``)
     - Inspección en el mismo commit que la 1.4.1 (:doc:`ejecución entre dispositivos, §12.3 </knowledge-base/research/linked-device-execution-analysis>`)
     - Columna de modalidades y estrategia «servidor HTTP local»
     - Biblioteca en proceso; servidor HTTP opcional en servicio en primer plano
   * - §4.1 y §6, SmolChat, aceleradores
     - «CPU ARM (dotprod, i8mm, SVE)»; EXTENDS_EXISTING (R-39)
     - ``-march`` solo en los objetivos del JNI; ggml común sin esas extensiones (Inspeccionado y configuración simulada Ejecutada)
     - :doc:`SmolChat, §9 </knowledge-base/research/smolchat-android-analysis>`, SC-VAR-01
     - Interpretación de la aceleración; R-39
     - EXTENDS_EXISTING (R-39) conservada; la aceleración se corrige: biblioteca seleccionada ≠ *kernels* optimizados
   * - §3 y §9, Off Grid AI, alcance público
     - «Los paquetes ``@offgrid/rag`` y ``@offgrid/speech`` y las extensiones Pro están fuera»
     - Doce paquetes ``@offgrid/*`` (más ``automation``) en el repositorio privado ``shared``
     - :doc:`Off Grid AI, §3 </knowledge-base/research/off-grid-ai-analysis>`, OGP-02
     - Reproducibilidad de la referencia
     - EXTENDS_EXISTING (sin cambio de disposición; afirmación corregida)
   * - §11, Off Grid AI, licencia
     - «MIT: reutilizable con atribución» (en el inventario: «Permisiva»)
     - 12 entradas ``"license": "AGPL-3.0-only"`` en ``package-lock.json`` (comprobado)
     - MIT solo cubre el código del repositorio (OGP-21)
     - Modalidad de reutilización (§145)
     - MIT con dependencias AGPL-3.0-only: solo conocimiento conceptual para los contratos compartidos
   * - §9, Off Grid AI, Hexagon
     - Afirmación del proyecto no comprobada
     - ``src/utils/acceleration.ts:5-18``
     - :doc:`Off Grid AI, §9 </knowledge-base/research/off-grid-ai-analysis>`, OGP-12
     - Nivel de evidencia
     - Declarado en código (comentario y lista de elegibilidad de la aplicación); dependiente de la revisión de llama.cpp, no determinada para las ``libggml-htp`` incluidas (ALREADY_COVERED, sin corroborar en el *backend*). Antes: «Verificado en código (ALREADY_COVERED, corroborado)»; corregido por QA142-T-10
   * - §10, H-03
     - Solo PocketPal sin hash
     - OGAM y SmolChat tampoco verifican siempre; completitud de conjuntos por existencia o tamaño
     - :doc:`adquisición </knowledge-base/research/model-artifact-acquisition-analysis>`, MA-04, MA-07, MA-10
     - R-53; Model Artifact Group
     - EXTENDS_EXISTING (sin cambio)

**Corrección en otra autoridad (aplicada después por la coordinación en ``541c955``, QA142-S-10; se conserva el texto de la propuesta).** La :doc:`investigación de ejecución entre dispositivos </knowledge-base/research/linked-device-execution-analysis>`, §2.6, atribuye a la 1.4.1 el registro de un «servidor local de OGAM» (``localApiServer``); el registro de la 1.4.1 lo sitúa en PocketPal AI (``src/services/localApiServer/`` existe en ``25b1c1c``) y en OGAM ``25ed01f`` no aparece. Se entrega como propuesta a su responsable.

14.5 Alternativas de integración y separación de responsabilidades (§94 y §95)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Ya cubiertas por la :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §16.5 (las siete cadenas del §94 con los doce criterios) y §16.6 (las nueve responsabilidades del §95). No se duplican: la diferencia entre OGAM y SmolChat en quién mantiene la copia del motor (bifurcación del *binding* frente a submódulo) ya está en aquella §16.5. Lo único que esta comparación añade es la dimensión de actualización del motor de la tabla del §14.3 (Engine Packs frente a recompilación).

14.6 Disposición y métricas
~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **§92:** 12 referencias contrastadas: 6 verificadas, 1 verificada con restricción (OGAM), 4 parcial o precisada (Gallery, MNN, Moonshine, Device Rules), 1 verificada en su método (XeBench); una precisión de categoría (FFmpeg es dependencia). **EXTENDS_EXISTING** sobre el inventario de referencias.
- **§93:** 12 dimensiones de la instrucción contrastadas (6 verificadas, 3 precisadas y 3 marcadas «investigar» resueltas; ninguna refutada por completo) y 8 añadidas. Dos «investigar cobertura» resueltas: SmolChat **no** tiene residencia ni presupuesto de memoria. Un «investigar por separado» resuelto: el núcleo público de OGAM no expone un servidor de inferencia en el teléfono. **EXTENDS_EXISTING**.
- **Correcciones de la 1.4.1:** 6 en este documento (§14.4) y 1 propuesta a otra autoridad.
