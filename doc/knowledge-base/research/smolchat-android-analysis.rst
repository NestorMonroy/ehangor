.. _knowledge-base-research-smolchat-android-analysis:

======================================================================
Análisis de SmolChat-Android: construcción nativa, JNI y ciclo de vida
======================================================================

:Responsabilidad: investigar SmolChat-Android como referencia de integración nativa Kotlin–JNI–C++–llama.cpp en Android: organización de módulos, construcción con NDK y CMake, artefactos, selección de bibliotecas por características de CPU, Vulkan, contratos de la API de inferencia, parámetros, lectura de metadatos GGUF, ``mmap`` y ``mlock``, seguridad del ciclo de vida de los contextos nativos, compatibilidad JNI, benchmark integrado y pruebas, con la evidencia de cada afirmación, su disposición y la autoridad de ehangor que afecta.
:Estado: investigación diferencial del 2026-11-29 (instrucción ehangor 1.4.2, Partes XI a XIII, §58 a §74, y Parte XVI, §88 a §90). No se construyó la aplicación ni el AAR: el entorno no tiene Android SDK ni NDK (§23). Se ejecutaron experimentos aislados fuera del repositorio (configuración CMake simulada, bibliotecas JNI compiladas para x86_64 y un arnés Java propio con archivos GGUF sintéticos); sus resultados se etiquetan como «Ejecutado» y su alcance se limita en cada caso. Ninguna afirmación es una cualificación.
:Fuentes: clon ``/tmp/ref141/SmolChat-Android``; revisiones exactas de los submódulos adquiridas en ``/tmp/ref142`` (§1); investigaciones previas de ehangor: :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>` (§4 y §6), :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>` (§4.2, §8 y §12.5), :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>` (§4, XeBench), :doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>` (§10.3) y :doc:`inventario de referencias </knowledge-base/research/reference-inventory>`; para el contraste con la residencia de modelos de Off Grid AI, el documento :doc:`residencia de modelos y memoria </knowledge-base/research/model-residency-and-memory-analysis>` del mismo punto de integración.
:Referencia: ``https://github.com/shubham0204/SmolChat-Android``, rama ``main``, commit ``af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3`` (2026-11-15), árbol ``b7d2e3c1db51c22fdcdbe0675530d83228cc2494``. Licencia Apache-2.0 (``LICENSE``). Solo se citan rutas, líneas y símbolos; no se copia código a ehangor.
:Relación con ehangor: evidencia para la integración nativa futura (R-33, R-39, R-42, R-45, R-46; SUP-P10) y para la matriz diferencial de responsabilidades (§97 de la instrucción): *Native Context Lifecycle*, *Native Operation Serialization* y *Backend Selection*. No es una decisión, no selecciona Kotlin, JNI ni llama.cpp y no diseña componentes. Las propuestas para autoridades compartidas se entregan a la coordinación y no se aplican aquí.

1. Identidad, método y relación con la 1.4.1
---------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Valor verificado el 2026-11-29
   * - Revisión efectiva (§58)
     - ``af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3``, «build: add GitHub Actions workflow to deploy website via GitHub Pages»; ``git ls-remote`` devuelve el mismo ``HEAD``: no hay revisión más reciente. **Corrección:** la instrucción llama «árbol Git» a ``af1ad0a…``; es el **commit**. Su árbol es ``b7d2e3c1…``
   * - Entradas del árbol
     - 333 (``git ls-tree -r -t``): 97 árboles, 234 blobs y 2 enlaces de submódulo (*gitlinks*); coincide con el antecedente
   * - Submódulo ``external/llama.cpp``
     - ``0ec4027a2a0183de87c007069adddc06e665f7de`` (2026-10-30, «opencl: add fwht (#31434)»); ``.gitmodules`` apunta a ``github.com/ggerganov/llama.cpp``. No inicializado en el clon. Adquirido aparte en ``/tmp/ref142/llama.cpp-0ec4027`` (árbol ``98da7d38716c646aa2a0f7bc97ddd00bd9bd137d``) porque ``/tmp/ref141/llama.cpp`` está en ``918fe46`` (2026-11-28) y es un clon parcial al que le faltan objetos de ``0ec4027``
   * - Submódulo ``external/cpu_features``
     - ``4539c9bfc334f65acdf9db346a7411b789bd542a`` (2026-09-30; versión 0.11.0 en su ``CMakeLists.txt``). Adquirido en ``/tmp/ref142/cpu_features-4539c9b`` (árbol ``f2beff59b7b1233dc1f81a2c53a43fa94681d7e2``). ``HEAD`` remoto de ``google/cpu_features``: ``4814778e…``, distinto del submódulo y no usado
   * - Licencias
     - SmolChat Apache-2.0; llama.cpp y ggml MIT (``LICENSE`` de ``0ec4027``); cpu_features Apache-2.0 (§21)

**Niveles de evidencia** (instrucción, §16): **DEC** declarado por el proyecto; **INS** inspeccionado en código (ruta y línea); **PRU** cubierto por pruebas identificadas, no ejecutadas; **EJE** ejecutado en este entorno; **RES** restringido; **INF** inferencia del investigador a partir de lo inspeccionado. Una línea citada sin otra marca es INS. «No encontrado» significa no encontrado con la búsqueda indicada en ``af1ad0a``.

**Qué ya estaba investigado (§15).** La 1.4.1 registró: siete bibliotecas por extensiones ARM elegidas con ``cpu_features``, ``stopCompletion``, ASR con Moonshine y que ``smolvectordb`` no aparece referenciado desde ``app/`` (:doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, tablas de los §4 y §6; disposición ``EXTENDS_EXISTING`` sobre R-39). No investigó el alcance real de los *flags*, Vulkan, los contratos, el ciclo de vida, ``mmap``, ``GGUFReader``, el benchmark ni las pruebas. Este documento reutiliza aquello y **corrige** una interpretación: las variantes no optimizan los kernels de ggml (§9, hallazgo SC-VAR-01).

2. Organización de módulos (§59)
--------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Responsabilidad y artefacto
     - Uso efectivo por la aplicación
     - Evidencia
   * - ``settings.gradle.kts``
     - Incluye ``:smolvectordb`` (l. 3), ``:app``, ``:smollm`` y ``:hf-model-hub-api`` (l. 33-35); repositorios Google, Maven Central, JitPack y Sonatype *snapshots* (l. 24-29)
     - —
     - INS
   * - ``app/``
     - Aplicación Compose (``io.shubham0204.smollmandroid``): chat, tareas, descarga de modelos, ASR, servidor compatible con OpenAI; produce el APK
     - Depende solo de ``:smollm`` y ``:hf-model-hub-api`` (``app/build.gradle.kts:95-96``)
     - INS
   * - ``smollm/``
     - Biblioteca Android con el JNI sobre llama.cpp: ``SmolLM``, ``GGUFReader`` y nueve bibliotecas compartidas propias por ABI arm64 (§9); produce un AAR
     - Usado: ``SmolLMManager``, ``OpenAIServerManager``, ``DownloadModelsViewModel``
     - INS
   * - ``smolvectordb/``
     - Biblioteca Android con JNI propio (``VectorDB.cpp``, ``smolvectordb.cpp``): inserción y vecino más cercano; produce un AAR
     - **Incluido en Gradle pero no usado**: no figura en las dependencias de ``app`` y ``git grep`` no encuentra ``smolvectordb`` en ``app/``. ``./gradlew assembleRelease`` en la raíz lo construye sin empaquetarlo (INF: semántica de Gradle)
     - INS; corrobora la 1.4.1
   * - ``hf-model-hub-api/``
     - Biblioteca JVM pura (``java-library``) con cliente Ktor/OkHttp para la API de Hugging Face; produce un JAR
     - Usado por ``data/HFModelsAPI.kt`` y la descarga de modelos (fuera de alcance: agente de adquisición)
     - INS
   * - ``external/llama.cpp``, ``external/cpu_features``
     - Submódulos fuente, compilados dentro de la construcción CMake de ``smollm`` (``add_subdirectory``, ``smollm/src/main/cpp/CMakeLists.txt:4-5``)
     - Sí, a través de ``smollm``
     - INS
   * - ``docs/``
     - ``integrating_smollm.md``, ``build_arm_flags.md``, ``update_llamacpp_submodule.md``, ``release-checklist.md``
     - Documentación; **desactualizada** en varios puntos (§3, §19)
     - INS
   * - ``gradle/``
     - Catálogo ``libs.versions.toml`` (AGP 8.13.0, Kotlin 2.0.0, Moonshine 0.0.56) y *wrapper*
     - —
     - INS
   * - ``.github/workflows/``
     - ``build.yml`` (ramas ``feat/*``) y ``build_and_release.yml`` (etiquetas ``v*``): JDK 17, NDK r27c, ``assembleRelease``, publicación del APK; ``deploy_website.yml``
     - No ejecutan pruebas ni producen AAR o AAB
     - INS

**Pruebas por módulo:** ``smollm/src/androidTest/.../SmolLMTest.kt`` (instrumentada), ``smolvectordb/src/androidTest/.../SmolVectorDBTests.kt`` (instrumentada), ``hf-model-hub-api/src/test/java/HFModelTests.kt`` (JVM, contra la red) y ``app/src/test/.../ExampleUnitTest.kt`` (trivial). Análisis en el §20.

**Reutilizables y experimentales (INF):** ``smollm`` es el único módulo pensado para reutilizarse fuera (lo documenta ``docs/integrating_smollm.md``); ``smolvectordb`` es experimental en este repositorio (sin consumidor); ``hf-model-hub-api`` es reutilizable en cualquier JVM.

3. Módulo ``smollm`` y su AAR (§60)
-----------------------------------

``docs/integrating_smollm.md`` indica ``gradlew :smollm:assemble`` (l. 10), recoger el AAR de ``smollm/build/outputs`` (l. 13) e incluirlo con ``implementation(files("libs/smollm.aar"))`` (l. 22). **No se construyó** (sin SDK ni NDK, §23); lo que sigue es el contenido esperado deducido de la configuración (INF), no un inventario de un artefacto real.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Contenido esperado o condición
     - Fundamento
   * - Artefactos
     - ``assemble`` produce variantes *debug* y *release* (``smollm-debug.aar``, ``smollm-release.aar``); el nombre ``smollm.aar`` del documento exige renombrar
     - INF (convenciones de AGP)
   * - Código
     - ``classes.jar`` con ``SmolLM``, ``SmolLM$InferenceParams``, ``SmolLM$DefaultInferenceParams`` y ``GGUFReader``; *release* sin R8 (``isMinifyEnabled = false``, ``smollm/build.gradle.kts:61``); ``consumer-rules.pro`` vacío
     - INS + INF
   * - Bibliotecas nativas arm64-v8a
     - ``libsmollm.so``, siete ``libsmollm_v8*.so``, ``libggufreader.so``, ``libsmollm_cpu_features.so`` y, por ``BUILD_SHARED_LIBS=ON`` (l. 41), ``libllama.so``, ``libllama-common.so``, ``libggml.so``, ``libggml-base.so``, ``libggml-cpu.so`` y ``libcpu_features.so``; ``libc++_shared.so`` por ``ANDROID_STL=c++_shared`` (l. 47)
     - INS (objetivos de ``CMakeLists.txt``) + EJE parcial (la construcción para el anfitrión produce ``libcpu_features.so`` compartida, §9) + INF (empaquetado)
   * - Otras ABIs
     - Sin ``abiFilters`` en ``smollm`` ni en ``app``: se espera armeabi-v7a (``libsmollm.so`` y ``libsmollm_v7a.so``), x86 y x86_64 (solo ``libsmollm.so``) además de las comunes
     - INS (ausencia de ``abiFilters``) + INF (valor por defecto de AGP)
   * - Manifiesto
     - ``smollm/src/main/AndroidManifest.xml`` vacío (sin permisos); el espacio de nombres ``io.shubham0204.smollm`` y ``minSdk`` 26 se fusionan en el del consumidor
     - INS
   * - Dependencias
     - ``kotlinx-coroutines-core:1.10.1`` como ``implementation`` (l. 81). Un AAR incluido con ``files(...)`` no lleva POM: el consumidor debe declarar esa dependencia
     - INS + INF (semántica de Gradle)
   * - Condiciones de integración
     - ``minSdk`` ≥ 26; NDK 27.2 para reconstruir; un único ``libc++_shared.so`` en la aplicación (el comentario de l. 42-46 lo exige); ``System.loadLibrary`` desde el bloque estático de ``SmolLM`` (§8)
     - INS
   * - Restricciones de distribución
     - Apache-2.0 (SmolChat, cpu_features) y MIT (llama.cpp, ggml y lo que ``llama-common`` enlaza: nlohmann/json y cpp-httplib, MIT). La construcción no copia avisos de licencia al AAR: la atribución queda a cargo del integrador
     - INS (licencias) + INF (ausencia de paso de avisos)

**Divergencias documentales (INS):** el documento usa ``smollm.create`` (l. 32), que no existe (el método es ``load``, ``SmolLM.kt:171``), y presenta ``getResponse`` como ``Flow<String>`` (l. 34), cuando el flujo lo devuelve ``getResponseAsFlow`` y ``getResponse`` devuelve ``String`` (``SmolLM.kt:268, 290``). ``README.md`` (l. 83) dice que cada chat instancia ``SmolLM``; la aplicación usa una sola instancia (``SmolLMManager`` es ``@Single``, ``SmolLMManager.kt:42-44``).

4. Separación de artefactos (§61)
---------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Artefacto
     - Responsabilidad
     - En SmolChat
     - ¿Desde el mismo repositorio?
   * - GGUF
     - Representación del modelo
     - Consumido, nunca producido; importado o descargado por la aplicación
     - No aplica (lo produce otra cadena: conversión y cuantización)
   * - SO
     - Biblioteca nativa
     - Producidos por CMake dentro de Gradle (§3)
     - Sí
   * - AAR
     - Biblioteca Android
     - ``:smollm`` y ``:smolvectordb`` (``assemble``); no publicado por la CI
     - Sí
   * - APK
     - Aplicación instalable
     - ``assembleRelease``, publicado en GitHub Releases (``build_and_release.yml:45-72``)
     - Sí
   * - AAB
     - Distribución en tienda
     - No construido por la CI; ``dependenciesInfo { includeInBundle = true }`` (``app/build.gradle.kts:34-37``) anticipa su uso; la tarea ``bundleRelease`` existe en cualquier módulo de aplicación (INF)
     - Sí, sin configuración adicional (INF)
   * - XCFramework, DYLIB
     - Distribución Apple
     - No producidos por SmolChat
     - No en SmolChat; el mismo llama.cpp los produce con ``build-xcframework.sh`` (presente en ``0ec4027``)
   * - DLL
     - Biblioteca Windows
     - No producida
     - No en SmolChat; llama.cpp la produce con su CMake (INF)

**Conclusión (INF):** un repositorio produce SO, AAR, APK y, sin cambios estructurales, AAB; los artefactos Apple y Windows no requieren otro repositorio sino otra cadena de herramientas (Xcode, MSVC o clang para Windows) sobre la misma fuente de llama.cpp. No se presupone una organización para ehangor (instrucción, §5).

5. Cadena de construcción Android (§62)
---------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Valor
     - Alcance
     - Evidencia
   * - Compile SDK
     - 36
     - ``smollm`` (l. 24), ``app`` (l. 11), ``smolvectordb`` (``release(36)``, l. 8)
     - INS
   * - Minimum SDK
     - 26
     - ``smollm`` (l. 28) y ``app`` (l. 16); **24** en ``smolvectordb`` (l. 12)
     - INS
   * - Target SDK
     - 36
     - Solo ``app`` (l. 17)
     - INS
   * - NDK
     - 27.2.12479018
     - Los tres módulos nativos y ``app``; la CI instala ``r27c`` (``build.yml:23-30``)
     - INS
   * - CMake
     - 3.22.1
     - ``smollm`` (l. 75) y ``smolvectordb``; ``cmake_minimum_required(VERSION 3.22.1)``
     - INS
   * - Java y Kotlin JVM target
     - 17
     - Todos los módulos; JDK 17 en la CI
     - INS
   * - Biblioteca estándar de C++
     - ``c++_shared``
     - **Solo** ``smollm`` (l. 47), justificado por compartir ``libc++`` entre ``libllama`` y ``libllama-common``; ``smolvectordb`` usa el valor por defecto del NDK (``c++_static``, INF)
     - INS
   * - Tipo de construcción nativa
     - Release
     - Argumento CMake de ``smollm`` (l. 37) y ``smolvectordb`` (l. 22), también en la variante *debug* de Gradle (INF: el argumento fija ``CMAKE_BUILD_TYPE`` para ambas)
     - INS
   * - Páginas de 16 KB
     - ``-DANDROID_SUPPORT_FLEXIBLE_PAGE_SIZES=ON``
     - ``smollm`` (l. 36) y ``smolvectordb`` (l. 21); como argumento de la cadena del NDK afecta a todos los objetivos de esa construcción, incluidos llama.cpp y ggml (INF). La alineación efectiva de los ``.so`` **no se verificó**
     - INS; sin EJE
   * - Opciones de llama.cpp
     - ``BUILD_SHARED_LIBS=ON``, ``LLAMA_BUILD_COMMON=ON``, ``LLAMA_CURL=OFF``, ``GGML_LLAMAFILE=OFF``
     - ``smollm`` (l. 41-50); el resto de opciones de ggml queda por defecto (§9)
     - INS
   * - Minificación
     - R8 activado
     - Solo ``app`` en *release* (l. 41); ``smollm`` y ``smolvectordb`` sin R8
     - INS
   * - ABIs
     - Sin ``abiFilters``
     - Ningún módulo filtra: las cuatro ABIs del NDK (INF)
     - INS

**Divergencia menor:** ``build_and_release.yml`` se dispara con etiquetas ``v*`` (l. 4-6) y ``docs/release-checklist.md`` (l. 22) crea ``git tag <new-version-number>`` sin prefijo.

6. Responsabilidades de las herramientas (§63)
----------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Fase
     - Herramientas y responsabilidad en SmolChat
   * - Adquisición de dependencias
     - Git (submódulos ``external/``, ``git submodule update --init --recursive``, ``README.md``); Gradle (artefactos Maven: AndroidX, Compose, Ktor, Moonshine, coroutines); SDK Manager (plataforma 36, NDK 27.2, CMake 3.22.1)
   * - Configuración
     - Gradle/AGP invoca CMake con la cadena del NDK (``android.toolchain.cmake``) y los argumentos de ``externalNativeBuild``; CMake configura llama.cpp, ggml y cpu_features con ``add_subdirectory``
   * - Compilación
     - Clang del NDK compila C/C++ (JNI propio, llama.cpp, ggml, cpu_features); ``kotlinc`` y ``javac`` compilan Kotlin/Java; el compilador de Compose transforma la interfaz
   * - Enlace
     - ``lld`` del NDK enlaza los ``.so``; el JNI se enlaza contra ``libllama``, ``libllama-common``, ``libggml*``, ``android``, ``log`` y ``vulkan`` (§9)
   * - Empaquetado
     - AGP coloca los ``.so`` en ``jni/<abi>/`` del AAR o ``lib/<abi>/`` del APK, aplica R8 a ``app`` y firma el APK (``signingConfigs``)
   * - Carga
     - ART carga las clases; ``System.loadLibrary`` del bloque estático de ``SmolLM`` y ``GGUFReader`` carga los ``.so``; el enlazador dinámico de Android resuelve ``DT_NEEDED``; JNI resuelve los métodos ``external`` por nombre (§17)
   * - Ejecución
     - Kotlin (corrutinas) llama al JNI; ``LLMInference`` llama a la API C de llama.cpp; ggml ejecuta los grafos en el backend CPU (único disponible, §10)

**Precisión terminológica:** el NDK es la cadena de Android. iOS usa Xcode y clang de Apple; no se denomina «NDK».

7. ABI, ISA, arquitectura, variante, *flags*, biblioteca, runtime y backend (§64)
---------------------------------------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Concepto
     - En SmolChat
   * - ABI
     - ``arm64-v8a``, ``armeabi-v7a``, ``x86``, ``x86_64`` (directorios de empaquetado; ``Build.SUPPORTED_ABIS``, ``SmolLM.kt:110``)
   * - ISA
     - AArch64 (A64) y sus extensiones opcionales (FP16, DotProd, I8MM, SVE); A32/T32 con NEON en 32 bits
   * - Arquitectura
     - Versiones ARMv8-A, ARMv8.2-A, ARMv8.4-A usadas en ``-march`` (``CMakeLists.txt:125-134``)
   * - Variante de construcción
     - Un objetivo CMake por combinación (``smollm_v8_2_fp16_dotprod``…); no es una variante Gradle
   * - *Flags* del compilador
     - ``-march=…`` y ``-O3`` aplicados **solo** a las unidades del JNI (§9)
   * - Biblioteca nativa
     - ``libsmollm_<variante>.so`` (JNI), ``libllama.so``, ``libggml-cpu.so``…
   * - Runtime
     - llama.cpp/ggml ``0ec4027``
   * - Backend
     - CPU de ggml; Vulkan no construido (§10)

Dos dispositivos ``arm64-v8a`` pueden diferir en extensiones; por eso SmolChat consulta extensiones y no solo la ABI. Pero la selección de una biblioteca JNI por extensiones **no** equivale a usar esas extensiones en los kernels (§9).

8. Detección de instrucciones con ``cpu_features`` (§65)
--------------------------------------------------------

**Mecanismo (INS):** ``SmolLM`` carga ``smollm_cpu_features`` (``SmolLM.kt:33``) y llama a ``getCPUFeatures()``, que recorre las características de ``cpu_features`` y devuelve sus nombres separados por espacios, con dos alias (``fp16`` si ``fphp``; ``dotprod`` si ``asimddp``) (``CPUFeatures.cpp:17-38``). En Linux y Android, ``GetAarch64Info`` combina la línea ``Features`` de ``/proc/cpuinfo`` con ``getauxval`` (``AT_HWCAP``/``AT_HWCAP2``) mediante «o» lógico (``cpu_features``: ``src/impl_aarch64_linux_or_android.c``, ``GetAarch64Info``). La información la da el núcleo del sistema operativo.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Característica o condición
     - Comprobación en ``SmolLM.kt``
     - Observación
   * - FP16
     - ``contains("fp16") || contains("fphp")`` (l. 38)
     - ``fphp`` es FP16 escalar; la aritmética vectorial (``asimdhp``) no se comprueba
   * - DOTPROD
     - ``contains("dotprod") || contains("asimddp")`` (l. 39)
     - —
   * - SVE
     - ``contains("sve")`` (l. 40)
     - Comprobación por **subcadena**: también coincide con ``sve2``, ``sveaes``, ``svei8mm``… (INF: sin consecuencia práctica conocida porque esas extensiones implican SVE)
   * - I8MM
     - ``contains("i8mm")`` (l. 41)
     - También coincide con ``svei8mm``
   * - ASIMD y «al menos ARMv8.2»
     - ``asimd && crc32 && aes`` (l. 42-45)
     - Heurística: AES y CRC32 no marcan ARMv8.2 (AES es opcional); la condición solo se usa junto con FP16
   * - «Al menos ARMv8.4»
     - ``dcpop && uscat`` (l. 46)
     - ``dcpop`` es de ARMv8.2 y ``uscat`` de ARMv8.4
   * - 32 bits
     - ``Build.SUPPORTED_32_BIT_ABIS[0] == "armeabi-v7a"`` (l. 87) cuando la primera ABI no es ``arm64-v8a``
     - Carga ``smollm_v7a``
   * - Genérica
     - Emulador (``Build.HARDWARE`` contiene ``goldfish`` o ``ranchu``, l. 59-61) u otra ABI
     - Carga ``libsmollm`` (sin ``-march``)

**Selección (l. 63-100):** de más a menos específica: ``v8_4_fp16_dotprod_i8mm_sve``, ``v8_4_fp16_dotprod_sve``, ``v8_4_fp16_dotprod_i8mm``, ``v8_4_fp16_dotprod``, ``v8_2_fp16_dotprod``, ``v8_2_fp16`` y, por último, ``v8``.

**Información incorrecta y *fallback* (INF):** si el núcleo infra-informa (por ejemplo, un núcleo antiguo sin el bit ``HWCAP2`` de I8MM) se carga una variante menos específica: es seguro y solo pierde lo que la variante aporte. Si sobre-informa, la variante podría ejecutar una instrucción no soportada (``SIGILL``); el riesgo se limita al código JNI porque ggml es común a todas (§9). No hay *fallback* ante un fallo de carga: ``System.loadLibrary`` no está protegido, así que un ``UnsatisfiedLinkError`` en el bloque estático deja la clase ``SmolLM`` sin inicializar (``ExceptionInInitializerError`` y, después, ``NoClassDefFoundError``). En ARM con núcleos heterogéneos, ``/proc/cpuinfo`` y ``HWCAP`` describen el conjunto común que el núcleo expone (INF; no verificado en dispositivos).

**EJE (anfitrión x86_64):** la biblioteca ``smollm_cpu_features`` compilada para el anfitrión devuelve características x86 (por ejemplo ``avx512_fp16``, que contiene la subcadena ``fp16``); ilustra la fragilidad de la comprobación por subcadena, aunque en x86 la selección ARM no se ejecuta (``/tmp/exp142/smolchat/run-smollm.log``; conservado en ``.agents/workspace/smolchat-android-research/results/``).

.. _knowledge-base-research-smolchat-android-analysis-9-variantes:

9. Variantes de bibliotecas y alcance real de las optimizaciones (§66)
----------------------------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Objetivo CMake
     - *Flags* (``CMakeLists.txt``)
     - Cargado cuando
   * - ``smollm`` (todas las ABIs)
     - ``-DGGML_USE_CPU -O3`` (l. 111-120)
     - Emulador, x86 o *fallback* de ABI
   * - ``smollm_v7a`` (solo armeabi-v7a)
     - ``-march=armv7-a -mfpu=neon-vfpv4 -mfloat-abi=softfp -O3`` (l. 121-123)
     - Dispositivo de 32 bits
   * - ``smollm_v8``
     - ``-march=armv8-a`` (l. 125)
     - arm64 sin FP16
   * - ``smollm_v8_2_fp16``
     - ``-march=armv8.2-a+fp16`` (l. 127)
     - v8.2 y FP16
   * - ``smollm_v8_2_fp16_dotprod``
     - ``-march=armv8.2-a+fp16+dotprod`` (l. 128)
     - v8.2, FP16 y DotProd
   * - ``smollm_v8_4_fp16_dotprod``
     - ``-march=armv8.4-a+fp16+dotprod`` (l. 131)
     - v8.4, FP16 y DotProd
   * - ``smollm_v8_4_fp16_dotprod_sve``
     - ``+sve`` (l. 132)
     - Además SVE
   * - ``smollm_v8_4_fp16_dotprod_i8mm``
     - ``+i8mm`` (l. 133)
     - Además I8MM
   * - ``smollm_v8_4_fp16_dotprod_i8mm_sve``
     - ``+i8mm+sve`` (l. 134)
     - Todas
   * - ``ggufreader`` y ``smollm_cpu_features`` (adicionales)
     - Sin ``-march`` (l. 137-178)
     - Siempre

Las funciones ``build_library_arm64`` añaden además ``-DGGML_USE_CPU -DGGML_USE_CPU_AARCH64`` y definiciones ``GGML_SYSTEM_ARCH``, ``GGML_CPU_KLEIDIAI`` y ``GGML_OPENMP`` **al objetivo JNI** (l. 85-100).

**SC-VAR-01 — Las variantes optimizan el JNI, no ggml (INS + EJE).**

- ``build_library`` compila **solo** ``LLMInference.cpp`` y ``smollm.cpp`` (l. 38-44) y enlaza los objetivos ``llama`` y ``llama-common`` (l. 69-72), que con ``BUILD_SHARED_LIBS=ON`` son bibliotecas compartidas construidas **una vez** para la ABI.
- ggml se configura en ``add_subdirectory`` (l. 4) con sus opciones por defecto. En compilación cruzada ``GGML_NATIVE`` vale ``OFF`` (``ggml/CMakeLists.txt:105-107`` de ``0ec4027``); sin ``GGML_CPU_ARM_ARCH`` ni ``GGML_CPU_ALL_VARIANTS``, ``ggml/src/ggml-cpu/CMakeLists.txt`` (l. 209-253) no añade ``-march``: los kernels quedan en la línea base del triple ``aarch64-linux-android``.
- ``set(GGML_CPU_KLEIDIAI ON)`` y ``set(GGML_OPENMP ON)`` dentro de la función (l. 87-89) son variables de ámbito de función evaluadas **después** de configurar ggml; no activan KleidiAI (opción ``OFF`` por defecto, ``ggml/CMakeLists.txt:153``), que además requeriría descargar sus fuentes.
- Las capacidades de los kernels se deciden al compilar: ``ggml_cpu_has_dotprod``, ``ggml_cpu_has_sve`` y ``ggml_cpu_has_matmul_int8`` dependen de ``__ARM_FEATURE_*`` (``ggml/src/ggml-cpu/ggml-cpu.c:3836-3858``).
- **EJE:** configuración CMake del ``CMakeLists.txt`` de SmolChat con los submódulos exactos, simulando ``arm64-v8a`` con el compilador del anfitrión (``/tmp/exp142/smolchat/build-arm64-sim``; ``CMakeCache.txt``, ``compile_commands.json`` y ``build.ninja`` conservados en ``.agents/workspace/smolchat-android-research/results/host-build/build-arm64-sim/``). En ``compile_commands.json`` el ``-march`` aparece **solo** en los siete objetivos ``smollm_v8*``; ``ggml-cpu``, ``ggml-base``, ``llama`` y ``llama-common`` no lo tienen. La orden de enlace de cada variante es ``-landroid -llog libllama-common libllama libggml libggml-cpu libggml-base libllama-common-base.a -lvulkan``. No se añadió KleidiAI ni Vulkan.
- **EJE:** ``clang 18 --target=aarch64-linux-android26`` sin ``-march`` define ``__ARM_NEON`` y ``__ARM_FEATURE_FMA`` pero no ``__ARM_FEATURE_DOTPROD``, ``__ARM_FEATURE_FP16_VECTOR_ARITHMETIC``, ``__ARM_FEATURE_MATMUL_INT8`` ni ``__ARM_FEATURE_SVE``; con ``-march=armv8.2-a+fp16+dotprod`` sí define DOTPROD y FP16. Limitación: clang del anfitrión, no el del NDK r27c (ambos de la serie 18, INF); la simulación no compila objetos ARM.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - ¿Afectan las variantes a…?
     - Respuesta
   * - 1. El código JNI
     - Sí (``smollm.cpp``)
   * - 2. El código de integración
     - Sí (``LLMInference.cpp``, incluidas las funciones en línea de las cabeceras que incluye)
   * - 3. El código de llama.cpp
     - No (``libllama.so`` común)
   * - 4. Los kernels de ggml
     - No (``libggml-cpu.so`` común, en línea base ARMv8-A con NEON)
   * - 5. El procesamiento efectivo de tensores
     - No: lo hace ``libggml-cpu.so`` (INF a partir de 3 y 4)

**Consecuencia:** el *runtime* de SmolChat en ``af1ad0a`` no está optimizado para DotProd, I8MM ni SVE aunque cargue una biblioteca con esos nombres. La nota de ``build_arm_flags.md`` (l. 10-12) sobre ``.so`` de menos de 1 MB es coherente con que las variantes solo contengan el JNI. **Alternativa observada:** el ejemplo ``examples/llama.android`` de la misma revisión de llama.cpp construye con ``GGML_BACKEND_DL=ON`` y ``GGML_CPU_ALL_VARIANTS=ON`` (``lib/build.gradle.kts:32-34``), que generan variantes de ``ggml-cpu`` para Android (``android_armv8.0_1`` … ``android_armv9.2_2``, ``ggml/src/CMakeLists.txt:534-542``) y las puntúan en tiempo de ejecución (``ggml/src/ggml-cpu/arch/arm/cpu-feats.cpp``); la 1.4.1 ya lo registró (:doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §8). **Disposición:** la 1.4.1 dio ``EXTENDS_EXISTING`` (R-39) con la lectura «CPU ARM (dotprod, i8mm, SVE)»; la evidencia nueva **contradice esa interpretación** (no la disposición): se conserva ``EXTENDS_EXISTING`` sobre R-39 con la corrección de que nombre de biblioteca, *flags* del JNI y aceleración de los kernels son hechos distintos (instrucción, §66 y §162).

10. Vulkan (§67)
----------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Nivel
     - Estado en ``af1ad0a``
     - Evidencia
   * - Dependencia presente
     - Sí: ``vulkan`` en ``target_link_libraries`` del JNI (``CMakeLists.txt:71``)
     - INS
   * - Biblioteca enlazada
     - En la orden de enlace, sí (EJE, simulación); que el ``.so`` final conserve ``DT_NEEDED`` de ``libvulkan.so`` **no se verificó**: en el anfitrión, ``ld`` con ``--as-needed`` la descartó porque el JNI no usa símbolos de Vulkan; el comportamiento de ``lld`` del NDK queda pendiente
     - EJE parcial; RES
   * - Backend construido
     - No: ``GGML_VULKAN`` no se fija y vale ``OFF`` (``ggml/CMakeLists.txt:224``); la configuración simulada no menciona Vulkan
     - INS + EJE
   * - Backend disponible
     - No: ``ggml_backend_load_all()`` (``LLMInference.cpp:27``) con ``GGML_BACKEND_DL=OFF`` no encuentra módulos dinámicos
     - INS + INF
   * - Backend seleccionado
     - No: ``n_gpu_layers`` y dispositivos por defecto; solo el CPU registrado
     - INS + INF
   * - Inferencia ejecutada en Vulkan
     - No
     - INF
   * - Rendimiento mejorado
     - Sin evidencia
     - —

``README.md`` (l. 128) lo lista como trabajo futuro, coherente con lo anterior. ``benchModel`` informa los backends registrados distintos de CPU (``LLMInference.cpp:381-396``): con esta construcción la columna quedaría vacía (INF). **Disposición:** ``ALREADY_COVERED`` por SUP-P10 y la 1.4.1 («detectar una GPU no prueba que se use»); se añade el caso de una dependencia enlazada sin backend.

11. Código prioritario y flujo Kotlin–JNI–C++–llama.cpp (§68)
-------------------------------------------------------------

Equivalentes vigentes: ``SmolLM.kt``, ``GGUFReader.kt``, ``smollm.cpp``, ``LLMInference.cpp``, ``LLMInference.h``, ``GGUFReader.cpp``, ``CPUFeatures.cpp`` (``smollm/src/main``) y ``SmolLMManager.kt`` (``app/.../llm``). Todos existen en ``af1ad0a``.

#. **Interfaz y estado de la aplicación:** ``ChatScreenViewModel.loadModel`` construye ``InferenceParams`` desde el chat (l. 226-282) y llama a ``SmolLMManager.load``.
#. **Gestor:** ``SmolLMManager`` mantiene **una** instancia ``SmolLM`` (l. 44) y lanza corrutinas en ``Dispatchers.Default`` para cargar (l. 87) y generar (l. 166).
#. **Kotlin:** ``SmolLM.load`` lee el GGUF con ``GGUFReader`` (l. 173-177) y llama a ``loadModel`` nativo, que devuelve el puntero (``nativePtr``, l. 113 y 178-189).
#. **JNI:** ``Java_io_shubham0204_smollm_SmolLM_loadModel`` crea ``new LLMInference()`` y convierte ``std::exception`` en ``IllegalStateException`` (``smollm.cpp:4-27``); el resto de funciones reinterpretan el ``jlong`` como ``LLMInference*`` sin comprobarlo (l. 29-112).
#. **C++:** ``LLMInference::loadModel`` llama a ``ggml_backend_load_all``, ``llama_model_load_from_file``, ``llama_init_from_model`` y construye la cadena de muestreo ``min_p`` → ``temp`` → ``dist`` (``LLMInference.cpp:11-77``).
#. **Generación:** ``startCompletion`` aplica la plantilla (Jinja con reserva al renderizador clásico, l. 142-162) y tokeniza; cada ``completionLoop`` hace un ``llama_decode`` y un ``llama_sampler_sample``, convierte el token y acumula hasta tener UTF-8 válido (l. 212-267).
#. **llama.cpp/ggml:** ``0ec4027``, backend CPU.

12. API de inferencia por operación (§69)
-----------------------------------------

Estado común: ``nativePtr`` (no ``@Volatile``) en Kotlin; en C++, ``_model``, ``_ctx``, ``_sampler``, ``_batch``, ``_messages`` (``vector<llama_chat_message>`` con cadenas ``strdup``), ``_response``, ``_cacheResponseTokens`` y métricas (``LLMInference.h:8-73``). **Precondición transversal no aplicada:** ``verifyHandle()`` usa ``assert`` de Kotlin (``SmolLM.kt:330-332``); en ART las aserciones de Java no se evalúan (INF: comportamiento de ``Class.desiredAssertionStatus`` en Android), y el JNI no comprueba nulos. **EJE:** con el JNI compilado para el anfitrión, ``getContextSizeUsed(0)`` termina la JVM con ``SIGSEGV`` en ``LLMInference::getContextSizeUsed`` (``/tmp/exp142/smolchat/hs_err_null_*.log``, no conservado porque incluye el entorno del proceso; la llamada, la señal y el marco ``LLMInference::getContextSizeUsed() const`` están en ``.agents/workspace/smolchat-android-research/results/run-smollm.log``).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Operación
     - Contrato, parámetros y transformación
     - Estado, resultado y errores
     - Cancelación y recursos
     - Pruebas
   * - ``load(modelPath, params)``
     - ``suspend`` en ``Dispatchers.IO``; contexto y plantilla: parámetro, GGUF o valor por defecto (``SmolLM.kt:171-190``)
     - Asigna ``nativePtr`` **sin cerrar el anterior**; fallo de carga o contexto → ``IllegalStateException`` (``smollm.cpp:13-22``); el KDoc anuncia ``FileNotFoundException`` y retorno booleano que el código no implementa
     - Adquiere modelo (``mmap``), contexto (KV) y muestreador; no cancelable una vez en nativo; el ``GGUFReader`` interno no se libera (§14)
     - Indirecta (``@Before``)
   * - ``addUserMessage``, ``addSystemPrompt``, ``addAssistantMessage``
     - Añaden un mensaje con rol a ``_messages`` (``LLMInference.cpp:79-82``)
     - Sin validación; ``addSystemPrompt`` «una vez al principio» solo por documentación
     - Memoria ``strdup`` liberada en ``clearMessages`` o el destructor
     - ``addSystemPrompt`` en ``@Before``
   * - ``clearMessages``
     - Libera mensajes y limpia la memoria KV (l. 84-96)
     - —
     - —
     - Ninguna
   * - ``getResponseAsFlow(query)``
     - ``Flow<String>`` frío: ``startCompletion`` y bucle ``completionLoop`` hasta ``"[EOG]"``; ``finally`` llama ``stopCompletion`` (``SmolLM.kt:268-280``)
     - Borra la KV en cada turno y reprocesa la conversación (``LLMInference.cpp:121``); ``"context size reached"`` o fallo de ``llama_decode`` → excepción (l. 218-226); trozos vacíos mientras el UTF-8 está incompleto
     - Cooperativa entre tokens (``emit`` comprueba la cancelación); el *prefill* es un único ``llama_decode`` con ``n_batch = n_ctx`` (l. 49) sin ``abort_callback``: no se interrumpe
     - ``getResponse_AsFlow_works``
   * - ``getResponse(query)``
     - Igual, bloqueante, devuelve ``String`` (``SmolLM.kt:290-301``)
     - Si ``completionLoop`` lanza, ``stopCompletion`` no se llama
     - Sin cancelación
     - Ninguna
   * - ``getResponseGenerationSpeed``
     - Tokens/s de la última respuesta sin el *prefill* (l. 98-104)
     - 0 si no hubo tokens
     - —
     - ``getResponseAsFlowGenerationSpeed_works``
   * - ``getTimeToFirstToken``
     - Duración del primer ``llama_decode`` + muestreo (l. 106-112, 235-238)
     - No incluye plantilla ni tokenización
     - —
     - Ninguna
   * - ``getContextLengthUsed``
     - ``llama_memory_seq_pos_max + 1`` calculado **antes** de decodificar (l. 217)
     - Valor del paso anterior
     - —
     - Ninguna
   * - ``benchModel(pp, tg, pl, nr)``
     - §18
     - Errores solo registrados
     - Sin cancelación; usa el mismo contexto
     - ``benchmarkModel_works``
   * - ``close()``
     - Si ``nativePtr ≠ 0``: ``delete`` y puesta a 0 (``SmolLM.kt:323-328``; ``LLMInference.cpp:277-288``)
     - Sin sincronización con una generación en curso (§16)
     - Libera mensajes, contexto, modelo, *batch* y muestreador
     - ``@After``

**Comportamiento de** ``storeChats`` **(INS, no ejecutado):** solo se consulta en ``stopCompletion`` (``LLMInference.cpp:270-275``); ``startCompletion`` añade siempre el mensaje del usuario (l. 133) y ``completionLoop`` añade la respuesta al llegar a EOG sin consultarlo (l. 244-247, con una copia ``strdup`` que se pierde). Con ``storeChats = false`` la instancia sigue acumulando historial, contra lo que declara ``README.md`` (l. 87-88) para las tareas. La aplicación mitiga en parte: las tareas borran sus mensajes en la base de datos (``ChatScreenViewModel.kt:739-742``), pero la instancia nativa no se reinicia entre consultas.

**Chat frente a inferencia general (INF):** son específicas de chat la lista de mensajes con roles, la plantilla de chat, ``storeChats`` y el reprocesado de la conversación por turno; son generales la carga del modelo, el contexto, el muestreo, la decodificación token a token con UTF-8 incremental, las métricas (velocidad, TTFT, contexto usado) y el benchmark. La API no ofrece completado sin plantilla, gramáticas, embeddings, guardado de estado ni varias secuencias.

13. ``InferenceParams`` (§70)
-----------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Parámetro
     - Por defecto (``SmolLM.kt:147-156``)
     - Origen en la aplicación
     - Aplicación efectiva en llama.cpp
   * - Temperatura
     - 0,8
     - Chat o ajustes globales (``SharedPrefStore.kt:23``)
     - ``llama_sampler_init_temp`` (``LLMInference.cpp:65``)
   * - Min-p
     - 0,1
     - Ídem (l. 22)
     - ``llama_sampler_init_min_p`` solo si ≥ 0,01 (l. 62-64): valores menores desactivan el filtro sin aviso
   * - Contexto
     - ``null`` → ``<arquitectura>.context_length`` del GGUF o 1024
     - 2048 global (l. 24); opción «tomar del modelo» (``EditChatSettingsScreen.kt:155, 327-337``) y valor guardado al importar desde el GGUF (``DownloadModelsViewModel.kt:96-106``)
     - ``n_ctx`` **y** ``n_batch`` = contexto (l. 48-49); 0 = el del modelo (``llama-context.cpp:225``)
   * - Plantilla de chat
     - ``null`` → ``tokenizer.chat_template`` o plantilla ChatML por defecto (l. 120-124)
     - Del modelo o editada; se descarta si no contiene ``{%`` ni ``{{`` (``ChatScreenViewModel.kt:242``)
     - ``common_chat_templates_init``; Jinja con ``tools = "[]"`` y reserva clásica (l. 142-162)
   * - Hilos
     - 4
     - Deslizador acotado por ``availableProcessors`` (``EditChatSettingsScreen.kt:164``)
     - Solo ``n_threads`` (generación); ``n_threads_batch`` queda en ``GGML_DEFAULT_N_THREADS`` = 4 (``llama-context.cpp:4053-4054``; ``ggml.h:232``): **el** *prefill* **no usa los hilos elegidos**
   * - Historial
     - ``storeChats = true``
     - ``!chat.isTask`` (``ChatScreenViewModel.kt:240``)
     - Ver §12: no impide acumular
   * - ``mmap`` / ``mlock``
     - ``true`` / ``false``
     - Chat o ajustes globales
     - §15

**Validación y valores incompatibles (INF):** no hay validación de rangos. El contexto declarado por el modelo (por ejemplo 131 072 en el experimento del §14) se acepta sin estimar la memoria de la caché KV; un fallo de asignación se traduce en ``IllegalStateException`` si llama.cpp devuelve nulo, pero una presión de memoria del sistema puede terminar el proceso antes. No hay configuración específica de dispositivo salvo el límite de hilos. **Disposición:** ``EXTENDS_EXISTING`` sobre R-45 y SUP-P10 (contexto declarado ≠ contexto viable; los parámetros elegidos deben comprobarse en su aplicación efectiva).

14. ``GGUFReader`` (§71)
------------------------

**Mecanismo (INS):** ``gguf_init_from_file`` con ``no_alloc = true`` (``GGUFReader.cpp:9-10``) lee cabecera, pares clave-valor y descriptores de tensores **sin leer pesos**. Solo se exponen ``<arquitectura>.context_length`` leído como ``u32`` (l. 15-28) y ``tokenizer.chat_template`` (l. 30-41). No hay ``gguf_free`` ni ``close()``: cada ``load`` pierde el contexto GGUF (vocabulario incluido), en ``SmolLM.load`` y en dos puntos de ``DownloadModelsViewModel`` (l. 97 y 165). La importación comprueba solo los cuatro bytes de ``GGUF`` (``DownloadModelActivity.kt:237-243``).

**EJE (arnés Java propio con el** ``libggufreader`` **compilado para el anfitrión y GGUF sintéticos escritos con un generador propio,** ``/tmp/exp142/smolchat/run-gguf.log``\ **; conservado en** ``.agents/workspace/smolchat-android-research/results/``\ **):**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Archivo
     - Resultado
   * - Válido, ``context_length`` ``u32`` = 131 072, con plantilla
     - Devuelve 131 072 y la plantilla: el valor declarado, sin relación con la viabilidad
   * - Sin ``general.architecture``
     - ``-1`` → ``null`` en Kotlin → contexto por defecto
   * - ``context_length`` como ``u64``
     - ``GGML_ASSERT(type_to_gguf_type<T>::value == type)`` (``gguf.cpp:196``): **aborta el proceso**
   * - No GGUF y GGUF truncado
     - ``gguf_init_from_reader`` rechaza el *magic* o los pares; manejador 0
   * - Manejador 0 sin guarda (como en Android, §12)
     - ``SIGSEGV`` en ``gguf_get_n_kv``
   * - Plantilla con un emoji (UTF-8 de 4 bytes)
     - ``NewStringUTF`` en HotSpot 21 devuelve contenido alterado (bytes como ``U+00F0 U+009F…``, longitud 9). En ART **no verificado**

**Metadatos consultables sin cargar el modelo (INS sobre ``gguf.h``):** arquitectura, contexto, plantilla, tokenizador (claves ``tokenizer.*``), recuento y tipos de tensores (de donde se derivan cuantización y número de parámetros) y cualquier otra clave. SmolChat solo usa dos.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Paso
     - ¿Lo hace SmolChat?
   * - Identificación (``magic``)
     - Sí, en la importación
   * - Lectura de metadatos
     - Parcial (dos claves)
   * - Validación estructural
     - Solo la que hace ``gguf_init_from_file``; un tipo inesperado aborta
   * - Compatibilidad (arquitectura soportada por la revisión de llama.cpp, cuantización, memoria)
     - No
   * - Ejecución
     - Al cargar y generar
   * - Cualificación
     - No

**Disposición:** ``EXTENDS_EXISTING`` sobre SUP-P10 y la gestión de modelos de la 1.4.1 (§11 de :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`): la lectura de metadatos sirve para identificar y proponer, no para declarar compatibilidad.

15. ``mmap`` y ``mlock`` (§72)
------------------------------

- **Traducción (INS):** ``useMmap``/``useMlock`` → ``LLAMA_LOAD_MODE_MMAP``, ``MLOCK``, ``MMAP_MLOCK`` o ``NONE`` (``LLMInference.cpp:30-39``; ``include/llama.h:209-215``). El valor por defecto de SmolChat (``MMAP``) se pasa explícito, no como ``LLAMA_LOAD_MODE_AUTO`` (por defecto de llama.cpp, ``llama-model.cpp:3420``): se omite la comprobación de ``mmap_support`` de los dispositivos (l. 1612-1620), irrelevante con solo CPU (INF).
- **mmap (INS):** ``use_mmap`` (``llama-model-loader.cpp:564``); ``init_mappings(prefetch = true)`` usa ``MAP_POPULATE`` salvo rangos perezosos y aplica ``posix_madvise`` (``llama-mmap.cpp:488-522``). Las páginas de pesos son memoria respaldada por el archivo: el sistema puede descartarlas y releerlas (INF, ya en la 1.4.1, §12.2).
- **mlock (INS):** bloquea mapeos y búferes de anfitrión (``llama-model.cpp:1603, 1914, 1989-2000``); **un fallo de** ``mlock`` **es un aviso, no un error** (``llama-mmap.cpp:724-733``). En Android el límite ``RLIMIT_MEMLOCK`` de una aplicación es pequeño (INF, no verificado en dispositivo): ``useMlock = true`` puede no bloquear nada sin que la aplicación lo sepa.
- **Sin** ``mmap`` **(INF):** los pesos se copian a memoria anónima; mayor residencia y tiempo de carga.
- **Liberación:** ``llama_model_free`` en el destructor (``LLMInference.cpp:285``); con las fugas del §16 la liberación no ocurre.
- **Presión de memoria:** la aplicación no implementa ``onTrimMemory`` ni ``onLowMemory`` (``git grep`` sin coincidencias); solo descarga en ``ChatActivity.onStop`` si no hay inferencia (``ChatActivity.kt:271-277``; ``ChatScreenViewModel.kt:285-292``). La memoria mostrada usa ``ActivityManager.MemoryInfo``, con ``availMem`` presentado como «usada» (``ChatScreenViewModel.kt:848-854``).

**Contraste con Off Grid AI (INF):** SmolChat no tiene presupuesto de memoria, registro de residentes, desalojo ni reacción a avisos de memoria; delega todo en ``mmap`` y en el sistema. Off Grid AI ejecuta ``handleMemoryWarning`` bajo el mismo *lock* FIFO que cargas y descargas (``src/services/modelResidency/index.ts:102-106, 129-146``, commit ``25ed01f``). El análisis de residencia, presupuesto y presión de memoria corresponde a :doc:`residencia de modelos y memoria </knowledge-base/research/model-residency-and-memory-analysis>`. **Disposición:** ``EXTENDS_EXISTING`` sobre la 1.4.1 (§12.2 y §12.3 de :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`): ``mmap`` reduce la memoria anónima pero no sustituye a la admisión de recursos.

.. _knowledge-base-research-smolchat-android-analysis-16-ciclo-de-vida:

16. Seguridad del ciclo de vida (§73)
-------------------------------------

**Propiedad (INS):** el objeto ``LLMInference`` pertenece a la instancia ``SmolLM`` a través de ``nativePtr``; la aplicación tiene una para el chat (``SmolLMManager``) y otra para el servidor (``OpenAIServerManager.kt:98``), que pueden estar cargadas a la vez (INF). La carga parcial está bien tratada en el JNI: si ``loadModel`` lanza, ``smollm.cpp`` borra el objeto (l. 16-21) y el destructor tolera punteros nulos de llama.cpp (INF: ``llama_free(nullptr)`` y ``llama_model_free(nullptr)``). Las excepciones de C++ se convierten en ``IllegalStateException``; ``SIGSEGV``, ``abort()`` y ``GGML_ASSERT`` terminan el proceso (ya en la 1.4.1, INF-RT-3, R-33).

**SC-LIFE-01 — Condiciones de carrera y fugas en la ruta del chat (INS; INF; no ejecutado):**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Caso
     - Secuencia
     - Efecto posible
   * - a. Cambio de modelo o de chat sin descargar
     - ``SmolLM.load`` asigna ``nativePtr`` sin cerrar el anterior (``SmolLM.kt:178-189``); ``switchChat`` y ``UpdateChatModel`` llaman a ``loadModel()`` sin ``unloadModel()`` (``ChatScreenViewModel.kt:812-823, 369-372``)
     - La instancia anterior (modelo y caché KV) queda sin liberar
   * - b. ``close`` durante la generación
     - ``unload()`` cancela el trabajo sin esperarlo y llama a ``close()`` (``SmolLMManager.kt:129-145``) mientras ``completionLoop`` puede estar en ``llama_decode``; después, el ``finally`` del flujo llama a ``stopCompletion(nativePtr = 0)``
     - Uso tras liberar; desreferencia nula
   * - c. Indicador adelantado
     - ``stopResponseGeneration`` pone ``isInferenceOn = false`` (l. 252-257) antes de que termine la llamada nativa; ``unloadModel`` solo comprueba ese indicador
     - Habilita el caso b
   * - d. Nueva consulta sobre una anterior
     - ``getResponse`` cancela el trabajo previo sin esperar (l. 164); el ``startCompletion`` nuevo y el ``completionLoop``/``stopCompletion`` viejo usan el mismo ``LLMInference``
     - Carrera sobre ``_messages``, ``_response`` y el contexto (sin sincronización en C++)
   * - e. Benchmark concurrente
     - ``benchmark`` lanza ``benchModel`` sin *lock* ni comprobación (l. 238-250)
     - Uso concurrente del contexto si coincide con una generación
   * - f. Cargas solapadas
     - ``load`` cancela la carga previa sin esperar (l. 83); dos ``loadModel`` nativos pueden solaparse
     - Una instancia se pierde; ``isInstanceLoaded`` puede no reflejar el puntero vigente

El ``ReentrantLock`` de ``SmolLMManager`` protege el estado Kotlin, no las llamadas nativas: la generación ocurre fuera del *lock*. ``nativePtr`` no es ``@Volatile`` (visibilidad entre hilos no garantizada, INF).

**Contraste dentro del mismo repositorio (INS):** el servidor serializa con ``Mutex`` y cierra antes de cargar (``OpenAIServerManager.kt:97, 141-143, 295, 516-533, 590-593``). **Contraste con Off Grid AI (INS en** ``25ed01f``\ **):** ``nativeLane`` (``src/services/whisperService.ts:63-70, 110-118``) ejecuta un trabajo nativo a la vez por contexto, y su comentario describe el mismo tipo de fallo (en Android, una liberación libera los pesos que un codificador en curso sigue leyendo: ``SIGSEGV``); ``ModelResidencyManager.runExclusive`` serializa cargas y descargas (``index.ts:129-146``). **Disposición:** ``EXTENDS_EXISTING``. La 1.4.1 dio ``ALREADY_COVERED`` a la concurrencia y el ciclo de vida (§12.5 de :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`: «Mutex o serialización por contexto … lo impone el runtime»). Se conserva esa disposición para la necesidad, y la evidencia nueva añade que **cancelar un trabajo no equivale a terminar la operación nativa**: liberar exige esperar a que la operación en curso termine (instrucción, §98). Propuesta para la matriz en el §22.

17. Compatibilidad JNI (§74)
----------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - SmolChat (``af1ad0a``)
     - VoiceBlueprintPro (``e9a2a637``)
   * - Declaraciones Kotlin
     - Métodos ``external`` privados de clase (``SmolLM.kt:334-365``; ``GGUFReader.kt:51-57``); ``getCPUFeatures`` ``@JvmStatic`` en el *companion* (l. 107-108)
     - ``internal object NativeBridge`` (``LocalEngine.kt:37-43``) y ``internal object NativeMp3Bridge`` (``PhoneAudioExport.kt:10``) en ``com.devtunasoft.voiceblueprint.mobile.local``
   * - Símbolos C
     - ``Java_io_shubham0204_smollm_SmolLM_*``, ``…_GGUFReader_*`` y, para ``getCPUFeatures``, las dos formas ``SmolLM`` y ``SmolLM_00024Companion`` (``CPUFeatures.cpp:82-92``)
     - ``Java_com_voiceblueprint_mobile_local_NativeBridge_*`` (``omni.cpp:5, 6, 23``; ``llama.cpp:6-7``) y ``Java_com_voiceblueprint_mobile_local_NativeMp3Bridge_*`` (``mp3.c:5, 14, 21, 24``)
   * - Coincidencia paquete–símbolo
     - Sí
     - No: falta ``devtunasoft``
   * - Registro dinámico
     - No (sin ``RegisterNatives`` ni ``JNI_OnLoad``)
     - No: ``git grep 'RegisterNatives|JNI_OnLoad'`` sin resultados; ningún paquete ``com.voiceblueprint.mobile.*``; ``CMakeLists.txt`` sin alias ni ``--defsym`` (l. 6-23)
   * - Visibilidad
     - ``-fvisibility=hidden`` con ``JNIEXPORT``; ``--exclude-libs,ALL``
     - ``-fvisibility=hidden``, ``--exclude-libs,ALL``, ``-Bsymbolic``, ``max-page-size=16384``
   * - Binarios
     - Ninguno publicado en el repositorio; **EJE:** compilados para x86_64 (§23)
     - Ninguno

**EJE (SmolChat, anfitrión):** ``nm -D --defined-only`` muestra que solo se exportan los ``Java_*`` (11 en ``libsmollm.so``, 3 en ``libggufreader.so``, 2 en ``libsmollm_cpu_features.so``); clases Java propias con el mismo nombre binario resolvieron los métodos por nombre tras ``System.load``. ``libsmollm_cpu_features.so`` depende de ``libcpu_features.so`` (``readelf -d``), un ``.so`` más que empaquetar. R8 (solo en ``app``): las reglas por defecto de AGP conservan los nombres de clases con métodos nativos (INF; sin SDK para inspeccionarlas).

**VoiceBlueprintPro:** se amplía la discrepancia del §10.3 de su :doc:`análisis </knowledge-base/research/voiceblueprintpro-analysis>` con ``NativeMp3Bridge``, que tiene la misma divergencia, y se descartan las vías alternativas buscadas (registro dinámico, paquete coincidente, alias de enlace). **No se declara un fallo de ejecución:** no hay binarios ni ejecución, y ART resuelve primero por nombre corto y luego por nombre con firma, ambos con el paquete Java (INF). **Disposición:** se mantiene ``UNVERIFIED`` para la inferencia en el teléfono de VoiceBlueprintPro; ``EXTENDS_EXISTING`` del §10.3.

18. Benchmark integrado (§88)
-----------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - SmolChat (``LLMInference::benchModel``, ``LLMInference.cpp:290-407``; ``SmolLMManager.kt:233-250``; ``BenchmarkModelScreen.kt:66-170``)
   * - Preparación y carga
     - Usa el modelo y el contexto ya cargados para el chat; no recarga ni registra la carga
   * - *Prompt processing*
     - ``pp`` tokens con id 1 en la secuencia 0, posiciones 0…pp-1, KV vacía; un ``llama_process`` (l. 306-322)
   * - *Text generation*
     - ``tg`` pasos de ``pl`` tokens (id 0) desde KV vacía (l. 326-343): no mide generación tras un *prompt*
   * - TTFT
     - No se mide en el benchmark (sí en el chat, §12)
   * - Tokens por segundo
     - ``pp / t_pp`` y ``pl·tg / t_tg``; media y desviación sobre ``nr`` (l. 347-373)
   * - Contexto y configuración
     - ``n_ctx`` del chat; la aplicación fija 512/128/1/3 (``SmolLMManager.kt:233-236``). Si ``pp > n_batch`` (= contexto) ``llama_process`` falla y **solo se registra** (l. 319-321): el resultado se informa igual
   * - Backend
     - Lista de backends registrados distintos de CPU (l. 381-396)
   * - Repeticiones
     - ``nr`` = 3, sin calentamiento ni enfriamiento
   * - Recursos
     - No mide memoria, temperatura ni energía
   * - Persistencia
     - Ninguna: la pantalla extrae la columna ``t/s`` del texto Markdown (``BenchmarkModelScreen.kt:70-83``) y lo descarta al salir
   * - Identidad
     - Descripción, tamaño y parámetros del modelo (l. 375-379); sin hash del archivo, dispositivo, revisión de llama.cpp ni variante JNI cargada

**Contraste con XeBench (reutilizado):** XeBench exige identidad del artefacto por SHA-256, primer plano, condiciones térmicas, repeticiones en frío con mediana e IQR, evidencia de colocación del backend y recálculo de veredictos (:doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §4). El benchmark de SmolChat es una medición rápida de desarrollo, no un procedimiento de cualificación. **Disposición:** ``ALREADY_COVERED`` (SUP-P10, metodología candidata de la 1.4.1); se añade que un benchmark que no propaga errores puede informar velocidades de una decodificación fallida.

19. *Flags* ARM y la tabla del Samsung M02 (§89)
------------------------------------------------

``docs/build_arm_flags.md`` (l. 36-42) informa, con SmolLM2-360M-Instruct en un Samsung M02: ``-march=armv7-a -mfpu=neon-vfpv4 -mfloat-abi=softfp`` → pp512 4,7 y tg128 7,5; ``-march=armv7-a`` → 11 y 8,4; sin *flags* → 11 y 8,4 (DEC).

- **Significado y condiciones (INS):** según el propio documento (l. 46-51), los *flags* se aplicaban a **todas** las fuentes de llama.cpp compiladas en un único objetivo. El ``CMakeLists.txt`` actual ya no lo hace (§9): la tabla corresponde a un diseño anterior. No constan la revisión de llama.cpp, la cuantización (el enlace apunta al árbol del repositorio, con varias), los hilos, el número de repeticiones, la varianza, la ABI del proceso ni la fecha.
- **Por qué la configuración más especializada rinde menos (hipótesis, no verificadas):** que ``-march=armv7-a`` coincida con «sin *flags*» sugiere que es el valor por defecto del triple; la diferencia la introducen ``-mfpu=neon-vfpv4 -mfloat-abi=softfp``. Posibles causas: rutas NEON o FP16 de ggml en 32 bits menos eficientes en ese núcleo que el código que el compilador generaba por defecto, conversiones FP16 adicionales o vectorización automática desfavorable. Ninguna se midió.
- **Paradoja actual (INS):** ``smollm_v7a`` usa justamente la configuración más lenta de la tabla (``CMakeLists.txt:122``), aunque hoy solo afecta al JNI.
- **No se extrapola** a otros dispositivos, modelos ni revisiones. Una optimización declarada no es una optimización demostrada. **Disposición:** ``ALREADY_COVERED`` (R-39, SUP-P10).

20. Pruebas instrumentadas (§90)
--------------------------------

Ninguna prueba se ejecutó (sin dispositivo ni SDK) y la CI no las ejecuta (§2).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Prueba
     - Qué comprueba realmente
   * - ``getResponse_AsFlow_works`` (``SmolLMTest.kt:62-68``)
     - ``assert(responseTokens.isNotEmpty())``
   * - ``getResponseAsFlowGenerationSpeed_works`` (l. 70-78)
     - Velocidad 0 antes y > 0 después, con ``assert``
   * - ``getContextSize_works`` (l. 80-87)
     - ``GGUFReader`` devuelve 8192 para un modelo concreto, con ``assert``
   * - ``benchmarkModel_works`` (l. 89-100)
     - Texto no vacío, con ``assert``
   * - ``SmolVectorDBTests.testInsertAndNearestNeighbor``
     - ``assertEquals`` de JUnit sobre un resultado
   * - ``HFModelTests`` (JVM)
     - API real de Hugging Face (red); ``assertEquals`` y ``assertThrows``
   * - ``ExampleUnitTest``
     - ``2 + 2 = 4``

**Observaciones (INS + INF):** las cuatro pruebas de ``SmolLMTest`` usan ``assert`` de Kotlin; en ART no se evalúa (§12), así que solo fallarían por una excepción o un fallo nativo. Las pruebas JVM de Gradle sí habilitan aserciones por defecto. El modelo es un archivo fijo en ``/data/local/tmp`` (l. 29) que hay que copiar a mano; ``contextSize = 0`` en ``@Before`` (l. 52) deja ``n_ctx`` al del modelo y ``n_batch = min(n_ctx, 0)`` (``llama-context.cpp:342``), comportamiento no verificado.

**Brechas:** cancelación concurrente; ``close`` o cambio de modelo durante la generación (§16); GGUF corruptos o con tipos inesperados (§14); presión de memoria; fallos nativos y recuperación del proceso; selección de variantes de CPU y su *fallback*; seguridad (plantillas Jinja hostiles, rutas); calidad funcional de las respuestas; servidor; ASR. **Disposición:** ``ALREADY_COVERED`` (instrucción, §16: una prueba identificada no demuestra comportamiento; R-33).

21. Licencias por componente
----------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Componente
     - Licencia
     - Evidencia
   * - SmolChat-Android (``app``, ``smollm``, ``smolvectordb``, ``hf-model-hub-api``)
     - Apache-2.0
     - ``LICENSE``; cabeceras de ``smollm``
   * - llama.cpp y ggml ``0ec4027``
     - MIT
     - ``LICENSE``
   * - Enlazados por ``llama-common``: nlohmann/json, cpp-httplib
     - MIT
     - ``vendor/nlohmann/json.hpp`` (SPDX), ``vendor/cpp-httplib/LICENSE``; ``common/CMakeLists.txt:139, 154``. ``cpp-httplib`` queda dentro del binario aunque ``LLAMA_CURL=OFF`` (INF)
   * - cpu_features ``4539c9b``
     - Apache-2.0
     - ``LICENSE``
   * - Dependencias Maven de ``app`` (Moonshine, Ktor, Koin, Markwon, Room…)
     - No verificadas aquí
     - Fuera de alcance (otros agentes)

Reutilización (instrucción, §145): solo investigación y comprensión contractual; no se copia código.

.. _knowledge-base-research-smolchat-android-analysis-22-disposiciones:

22. Disposiciones y autoridades afectadas
-----------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Hallazgo
     - Evidencia
     - Cobertura en ehangor
     - Disposición
     - Autoridad
   * - SC-VAR-01 Variantes JNI sin kernels optimizados (§9)
     - INS + EJE
     - Requiere ampliación conceptual (biblioteca seleccionada ≠ aceleración)
     - ``EXTENDS_EXISTING`` (corrige la interpretación de la 1.4.1)
     - R-39; SUP-P10; aplicaciones de IA local §6
   * - SC-SEL-01 Detección y selección por ``cpu_features`` sin *fallback* (§8)
     - INS + INF
     - Parcialmente cubierta (R-39)
     - ``EXTENDS_EXISTING``
     - R-39
   * - SC-VUL-01 Vulkan enlazado, no construido (§10)
     - INS + EJE
     - Cubierta (SUP-P10)
     - ``ALREADY_COVERED``
     - SUP-P10
   * - SC-API-01 Precondiciones no aplicadas (``assert``) y punteros sin comprobar (§12)
     - INS + EJE (host)
     - Cubierta (R-33)
     - ``ALREADY_COVERED``
     - R-33
   * - SC-API-02 ``storeChats`` no impide historial (§12)
     - INS
     - No aplicable a ehangor (comportamiento de la referencia)
     - ``NOT_APPLICABLE``
     - —
   * - SC-PAR-01 Hilos de *prefill* no aplicados; contexto declarado sin validar (§13)
     - INS
     - Parcialmente cubierta (R-45, SUP-P10)
     - ``EXTENDS_EXISTING``
     - R-45; SUP-P10
   * - SC-GGUF-01 Lectura de metadatos ≠ compatibilidad; abortos por tipo (§14)
     - INS + EJE
     - Parcialmente cubierta
     - ``EXTENDS_EXISTING``
     - SUP-P10; gestión de modelos (inferencia local §11)
   * - SC-MEM-01 ``mlock`` silencioso; sin reacción a presión (§15)
     - INS + INF
     - Parcialmente cubierta
     - ``EXTENDS_EXISTING``
     - Inferencia local §12.2-§12.3; residencia (documento del agente de recursos)
   * - SC-LIFE-01 Carreras y fugas en cambio de modelo y ``close`` (§16)
     - INS + INF
     - Requiere ampliación conceptual (cancelación de trabajo ≠ terminación nativa)
     - ``EXTENDS_EXISTING`` (se conserva ``ALREADY_COVERED`` de la necesidad)
     - Inferencia local §12.5; R-33; matriz §97
   * - SC-JNI-01 JNI de SmolChat coherente; VBP ampliado con ``NativeMp3Bridge`` (§17)
     - INS + EJE (SmolChat)
     - No verificada (VBP)
     - ``UNVERIFIED`` (VBP); ``EXTENDS_EXISTING`` del §10.3
     - Análisis de VoiceBlueprintPro §10.3
   * - SC-BEN-01 Benchmark sin propagación de errores ni identidad (§18)
     - INS
     - Cubierta (metodología 1.4.1)
     - ``ALREADY_COVERED``
     - SUP-P10
   * - SC-ARM-01 Tabla M02 obsoleta y no extrapolable (§19)
     - DEC + INS
     - Cubierta
     - ``ALREADY_COVERED``
     - R-39
   * - SC-TST-01 Pruebas que no fallan por aserción en ART (§20)
     - INS + INF
     - Cubierta (R-33, §16 de la instrucción)
     - ``ALREADY_COVERED``
     - —
   * - SC-DOC-01 Documentación de la referencia desactualizada (§3, §5, §19)
     - INS
     - No aplicable
     - ``NOT_APPLICABLE``
     - —

**No aplicable a ehangor:** la interfaz de chat, Markwon y Prism4j, la descarga desde Hugging Face y el servidor (tratados por otros agentes), y el comportamiento concreto de ``storeChats``. Ningún hallazgo se convierte en requisito.

**Propuestas para la matriz diferencial (§97 de la instrucción; las integra la coordinación):**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Responsabilidad
     - Necesidad y contrato esperado
     - Evidencia en SmolChat
     - Cobertura en ehangor
     - Disposición
   * - *Native Context Lifecycle*
     - Un contexto nativo tiene un único propietario; liberar exige que ninguna operación lo use; cambiar de modelo libera o reutiliza el anterior de forma explícita; los fallos de carga parcial no dejan recursos
     - Carga parcial correcta (``smollm.cpp:13-22``); cambio de modelo con fuga y ``close`` sin esperar (§16)
     - Parcialmente cubierta: la cancelación de trabajos existe; la terminación segura de operaciones nativas no está demostrada
     - ``EXTENDS_EXISTING``
   * - *Native Operation Serialization*
     - Las operaciones incompatibles sobre un mismo contexto (generar, *benchmark*, cargar, liberar) se serializan; la serialización cubre la llamada nativa, no solo el estado de la aplicación
     - Ruta de chat sin serialización de las llamadas nativas; servidor con ``Mutex`` (§16); Off Grid AI ``nativeLane``
     - Requiere ampliación conceptual (la 1.4.1 lo registró como impuesto por el runtime)
     - ``EXTENDS_EXISTING``
   * - *Backend Selection*
     - Distinguir backend construido, disponible, seleccionado y ejecutado; elegir variantes de CPU con evidencia de qué código usa las extensiones
     - Variantes JNI con ggml común (§9); Vulkan enlazado sin backend (§10); ``llama.android`` con variantes de ``ggml-cpu`` puntuadas
     - Cubierta como principio (SUP-P10); ampliación con la distinción biblioteca/kernels
     - ``EXTENDS_EXISTING``

23. Experimentos y reproducibilidad
-----------------------------------

**Restricción del entorno (RES):** ``sdkmanager``, ``ndk-build`` y ``$ANDROID_HOME`` no existen; no se descargaron SDK ni NDK (varios GB). No se construyeron AAR, APK ni ``.so`` ARM. Procedimiento para quien disponga de la cadena: inicializar los submódulos en un clon desechable, instalar plataforma 36, NDK 27.2.12479018 y CMake 3.22.1, ejecutar ``./gradlew :smollm:assembleRelease`` y examinar el AAR con ``unzip -l`` y ``llvm-readelf -d -l`` (``DT_NEEDED``, alineación ``LOAD`` de 16 KB) y ``llvm-objdump -d`` sobre ``libggml-cpu.so`` buscando instrucciones ``sdot``/``smmla`` para confirmar el §9.

**Experimentos ejecutados** (fuera del repositorio, ``/tmp/exp142/smolchat``; no se copia nada a ehangor —desde la 1.4.3 los guiones, el arnés y los registros se conservan por contenido en ``.agents/workspace/smolchat-android-research/``—; el árbol de trabajo usa una copia de ``smollm/src/main/cpp`` y enlaces simbólicos a ``/tmp/ref142``):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Experimento
     - Pregunta
     - Resultado
   * - Configuración CMake simulada ``arm64-v8a`` (``build-arm64-sim``, ``configure.log``)
     - ¿Llegan los ``-march`` de las variantes a ggml?
     - No (§9)
   * - ``clang --target=aarch64-linux-android26 -dM -E``
     - ¿Qué extensiones activa la línea base?
     - NEON y FMA; no DotProd, FP16 vectorial, I8MM ni SVE (§9)
   * - Construcción x86_64 de ``ggufreader``, ``smollm_cpu_features`` y ``smollm`` con cabecera ``android/log.h`` sustituta y bibliotecas vacías para ``android``, ``log`` y ``vulkan`` (``build-host-x86_64``, ``build-host.log``)
     - ¿Qué símbolos exporta el JNI y de qué depende?
     - Solo ``Java_*``; ``libcpu_features.so`` compartida (§17)
   * - Arnés Java propio y GGUF sintéticos (``scripts/make_gguf.py``, ``data/``, ``run-gguf.log``, ``run-emoji.log``)
     - ¿Qué valida ``GGUFReader``?
     - §14
   * - Puntero nulo (``run-smollm.log``, ``hs_err_null_*.log``)
     - ¿Hay guarda nativa?
     - No: ``SIGSEGV`` (§12)

Todo es evidencia **Ejecutado** en un anfitrión x86_64 con HotSpot 21; no es comportamiento observado en Android ni en ART. No se usaron pesos de modelos.

24. Limitaciones y trabajo pendiente
------------------------------------

- Sin construcción Android: el contenido del AAR, la alineación de 16 KB, el ``DT_NEEDED`` de Vulkan y el empaquetado de ``libc++_shared.so`` son inferencias.
- Las carreras del §16 son inferencias del código; corroborarlas exige un dispositivo, un modelo y una prueba de estrés (``close`` y cambio de modelo durante la generación) con HWASan, que el propio ``smollm/build.gradle.kts`` (l. 51-54) deja comentado.
- El comportamiento de ``NewStringUTF`` con UTF-8 de 4 bytes en ART y el límite ``RLIMIT_MEMLOCK`` en Android no se verificaron.
- La tabla del Samsung M02 no se reprodujo (sin dispositivo).
- Servidor Ktor, *foreground services*, Moonshine, descargas y Hugging Face: fuera de este documento.
