.. _knowledge-base-research-off-grid-ai-analysis:

=====================================================
Off Grid AI: plataforma, aceleración e ingeniería
=====================================================

:Responsabilidad: investigar de forma diferencial la organización, los paquetes compartidos, la aplicación de escritorio, la construcción y las dependencias privadas, el enrutamiento de modelos, la aceleración por hardware, Qualcomm Hexagon y QNN, los Engine Packs, la documentación de ingeniería, las pruebas, la integración continua y las licencias de Off Grid AI (OGAM), con el nivel de evidencia de cada hallazgo y su disposición respecto de ehangor.
:Estado: análisis estático del 2026-11-29 (instrucción ehangor 1.4.2, Partes IV, VI y X: §17 a §21, §32 a §36 y §55 a §57; licencias según §144 y §145). No se compiló ni se ejecutó OGAM ni su aplicación de escritorio, no se ejecutó ninguna prueba ni se descargó ningún peso de modelo. Las bibliotecas binarias se inspeccionaron con ``file``, ``strings`` y ``sha256sum``, sin cargarlas. Todo lo propuesto es candidato y no está aprobado.
:Fuentes: OGAM en ``/tmp/ref141/OGAM`` (commit ``25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90``) y Off Grid AI Desktop en ``/tmp/ref142/ogam-desktop`` (commit ``fe1b086f7cb9855928287dd056614c59d5c9537d``), §1; la investigación previa del :doc:`análisis de aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>` y su ficha del :doc:`inventario de referencias </knowledge-base/research/reference-inventory>`. Solo se citan rutas, líneas, símbolos y commits; no se copia código.
:Alcance: este documento no cubre Model Residency, Memory Budget, expulsión, presión de memoria, concurrencia ni el carril nativo (Parte V), las descargas y artefactos (Parte VIII), ASR y TTS (Parte VII), recuperación y embeddings (§44 a §46) ni Personal Mesh (Parte IX): los menciona solo como referencia cruzada a las investigaciones de esas Partes de la 1.4.2.
:Relación con ehangor: insumo para NEED-03, NEED-05, NEED-07, NEED-08 y NEED-10; para C09, C13, C15 y C16 del :doc:`modelo de capacidades </analysis/capabilities>`; para UC-33 a UC-39 del :doc:`modelo de casos de uso </requirements/use-case-model>`; para SUP-P10 de la :doc:`especificación suplementaria </requirements/supplementary-specification>`; y para R-37, R-39, R-42, R-43 y R-46 de la :doc:`lista de riesgos </project-management/risk-list>`. No es una decisión ni una selección de lenguaje, runtime, modelo ni arquitectura.

1. Identidad y revisión
-----------------------

**Método diferencial.** El :doc:`análisis de aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>` (1.4.1) ya registró la identidad de OGAM, su pila (React Native, ``@ogai/llama.rn``, ``whisper.rn``, ``react-native-executorch``, LiteRT), el gestor de residencia multimodalidad, el RAG con MiniLM y la afirmación de que Hexagon solo acelera ``Q4_0`` y ``Q8_0``. Aquí no se repite: se corrobora lo que corresponde a la revisión, se corrige lo que estaba incompleto y se amplía donde hay evidencia nueva demostrable.

.. list-table:: Identidad verificada de las referencias
   :header-rows: 1
   :widths: auto

   * - Campo
     - OGAM (aplicación móvil)
     - Off Grid AI Desktop
   * - Origen
     - ``https://github.com/off-grid-ai/OGAM``, rama ``main``
     - ``https://github.com/off-grid-ai/desktop``, rama por defecto; su ``README.md`` publica las versiones en ``off-grid-ai/OGAD`` (nombre distinto; la API de GitHub devolvió 403; ``git ls-remote`` de ``off-grid-ai/OGAD`` devuelve el mismo HEAD ``fe1b086`` que ``off-grid-ai/desktop`` el 2026-11-29: identidad corroborada a nivel de commit; que sea un renombrado o una redirección es inferencia)
   * - Copia local
     - ``/tmp/ref141/OGAM`` (1.4.1; no se reclonó, §13)
     - ``/tmp/ref142/ogam-desktop`` (``git clone --depth 1``, 2026-11-29)
   * - Commit
     - ``25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90`` (2026-11-28 05:56:05 +0000, «chore(beta): 0.0.128-beta.1»)
     - ``fe1b086f7cb9855928287dd056614c59d5c9537d`` (2026-11-27 16:26:31 +0000, «chore: bump version to 0.0.61»)
   * - Árbol del commit
     - ``4a7b299efe5490a8c035403dfba3bc413be1c423``
     - ``6f885c17fd8ebac1ce21403f2d3527b7d6df91f9``
   * - Entradas (``git ls-tree -r -t``)
     - 4038 = 3561 blobs + 476 árboles + 1 submódulo
     - 3530 = 3250 blobs + 279 árboles + 1 submódulo
   * - Versión declarada
     - ``0.0.128`` (``package.json``)
     - ``0.0.61`` (``package.json``)
   * - Licencia principal
     - MIT (``LICENSE``, «Copyright (c) 2026 Mohammed Ali Chherawalla»)
     - **AGPL-3.0** (``LICENSE``; ``package.json`` ``"license": "AGPL-3.0-only"``)
   * - Submódulo
     - ``pro`` → ``https://github.com/off-grid-ai/mobile-pro.git`` en ``1674d818014776596a83e3427c20fea2d423a277``
     - ``pro`` → ``https://github.com/off-grid-ai/desktop-pro.git`` en ``3abd368077b13064f60942b8794386bec5e337c1``
   * - Profundidad
     - Superficial (1 commit), sin filtro *sparse*
     - Superficial (1 commit); 1,3 GB, sobre todo capturas PNG y vídeos de ``docs/`` y ``e2e/``

**Commit frente a árbol (§14).** La instrucción presenta ``25ed01f…`` como «árbol Git». Es el SHA del **commit**; el del árbol es ``4a7b299…``. Las 4038 entradas sí corresponden a ese árbol (recorrido recursivo con árboles incluidos). El submódulo cuenta como una entrada de tipo ``commit``, no como contenido.

**Disponibilidad de componentes relacionados.** ``git ls-remote`` sin credenciales (``GIT_TERMINAL_PROMPT=0``) devolvió solicitud de credenciales para ``off-grid-ai/mobile-pro`` y para ``off-grid-ai/shared``: ninguno es accesible públicamente. No se intentó ningún otro acceso (§21). ``off-grid-ai/desktop`` respondió con ``fe1b086…``.

2. Organización del producto
----------------------------

Recuento de rutas del árbol (``git ls-tree -r --name-only``) y responsabilidad inspeccionada.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Ruta
     - Rutas
     - Responsabilidad (Inspeccionado salvo indicación)
   * - ``src/``
     - 771
     - TypeScript de la aplicación: servicios (``src/services``: inferencia, residencia, descargas, RAG, Engine Packs, LiteRT, enrutamiento), pantallas, *stores* Zustand, ``bootstrap`` (registros de extensión y ``proStub.js``)
   * - ``android/``
     - 195
     - Módulos nativos Kotlin (61 en ``app/src/main/java``: LiteRT, LocalDream, Engine Packs, descargas, sincronización, vídeo, residencia de la malla), 19 pruebas JUnit, binarios en ``assets/`` (§9), CMake del runtime de vídeo, *packs* de modelo para Play (``chat_model``, ``chat_mmproj``)
   * - ``ios/``
     - 80
     - Módulos Swift (Core ML para imagen, descargas, *hash* en flujo, sincronización, residencia de la malla), 3 archivos XCTest, ``Podfile.lock`` y ``Package.resolved``
   * - ``native/``
     - 10
     - Runtime de vídeo para iOS (``native/video``: ``VideoRuntime.hpp``, ``GpuBudgets.hpp``, ``OffgridVideo.podspec``, ``RUNTIME-LICENSE`` MIT de stable-diffusion.cpp) y una prueba C++ pura
   * - ``catalog/``
     - 2
     - ``models.json``: modelos añadidos tras una versión, descargados bajo demanda; su ``README.md`` declara que la forma es la de ``ModelEntry`` de ``@offgrid/models``, compartida con el escritorio
   * - ``third_party/``
     - 2
     - Solo la licencia LFM Open License v1.0 del modelo LFM3-VL-2B empaquetado como Play AI pack; **no hay avisos de procedencia de las bibliotecas Hexagon y QNN** (§9)
   * - ``pro/``
     - 1 (submódulo)
     - Funciones de pago (voz, vídeo, sincronización, herramientas; ``rules.md:5``), privado
   * - ``scripts/``
     - 122
     - Construcción del runtime de vídeo (Hexagon SDK en Docker), actualización de motores, cobertura, secuenciador de Jest, recorridos E2E, pruebas físicas de sincronización
   * - ``docs/``
     - 948
     - Diseño, estrategia, investigaciones, planes, registros de dispositivo, capturas (§11)
   * - ``__tests__/``
     - 1191
     - Jest: ``integration`` 474, ``unit`` 319, ``pro`` 143, ``rntl`` 93, ``harness`` 58, ``device`` 34, ``hardening`` 20, ``contracts`` 10
   * - ``patches/``
     - 8
     - ``patch-package`` sobre ocho dependencias nativas (descargador en segundo plano, *async-storage*, voz, *device-info*, *gesture-handler*, *tcp-socket*, *video-player*, *zip-archive*)
   * - ``fastlane/``
     - 26
     - Publicación en tiendas (metadatos, ``RELEASING.md``)
   * - ``.github/``
     - 16
     - Tres acciones compuestas (``setup-mobile``, ``setup-android``, ``setup-ios``) y ocho *workflows* (§12)

**Artefactos incorporados en Git** (no LFS; ``.gitattributes`` solo lleva a LFS ``releases/*.apk``): las 5 bibliotecas ``ggml-hexagon`` (≈1 MB cada una), 21 bibliotecas de ``qnnlibs`` (≈190 MB en total), el modelo de embeddings ``all-MiniLM-L6-v2-Q8_0.gguf`` (25 MB, también en ``ios/``), el modelo de clasificación ``nsfw_384_xnnpack_fp32.pte`` (22,6 MB, también en ``ios/``) y ``android/app/src/main/assets/index.android.bundle`` (1,7 MB, un *bundle* JavaScript compilado y versionado). **Artefactos adquiridos bajo demanda:** pesos de modelos (catálogo), Engine Packs (§10), la LFM3-VL-2B como Play AI pack. Los detalles de descarga son de la Parte VIII.

**Diferencia con el escritorio.** La aplicación móvil integra los motores **en proceso** mediante bindings; el escritorio ejecuta **binarios upstream fijados como procesos** (§4).

3. Paquetes compartidos ``@offgrid/*``
--------------------------------------

**Adquisición.** ``package.json:42-53`` declara doce dependencias ``file:../shared/packages/<nombre>``. Apuntan a un repositorio hermano, ``off-grid-ai/shared``, que la acción ``setup-mobile`` clona dentro del espacio de trabajo y mueve a ``../shared`` (comentario en ``.github/actions/setup-mobile/action.yml``). Ese repositorio **no es accesible públicamente** (§1).

**Versión y licencia declaradas.** ``package-lock.json:130-262`` registra para cada paquete ``version`` ``0.0.1`` y ``license`` ``AGPL-3.0-only`` (Declarado, en el *lockfile*). Revela además un decimotercer paquete transitivo, ``@offgrid/automation`` (dependencia de ``sync``; ``setup-mobile`` lo construye por nombre). La versión ``0.0.1`` no identifica nada: la revisión efectiva es el commit de ``shared`` que elige la CI, la rama coincidente con la ejecución o la rama base, y en publicación ``shared-ref: main`` (``.github/workflows/release.yml:43``), **no fijado** (inferencia: una publicación no es reproducible desde OGAM solo).

**Consumo.** Metro resuelve cada paquete a su ``dist/`` construido (``metro.config.js:17-138``); Jest resuelve ``sync``, ``design``, ``writing`` y ``notes`` a su ``src/`` (``jest.config.js:56-83``); TypeScript lee ``dist/``. La CI ejecuta ``npm ci`` en ``shared`` y ``npm run build`` (tsup) en cada paquete consumido, con caché por commit de ``shared``.

.. list-table:: Responsabilidad real, por los símbolos importados en ``src/`` (``git grep``)
   :header-rows: 1
   :widths: auto

   * - Paquete
     - Archivos de ``src/`` que lo importan
     - Símbolos importados más frecuentes y responsabilidad observada
     - Diferencia con lo supuesto por el nombre
   * - ``@offgrid/models``
     - 90
     - ``CATALOG``, ``ModelEntry``, ``Resident``, ``ResidentType``, ``splitGgufPartNames``, ``mtpHeadForPrimaryFile``, ``MobileWhisperCatalogModel``, ``REASONING_BUDGET_AUTO``, ``MobileBackend``, ``ModalityPlacement``, ``isVideoRequest``
     - Más que catálogo: tipos de residencia, política de *backend* por modalidad y la regla de petición de vídeo, compartidos con el escritorio
   * - ``@offgrid/sync``
     - 35
     - ``SyncEngine``, ``RnTcpModule``, ``RnZeroconf``, ``hasProAccess``, ``TransferredModelManifest``
     - Incluye la comprobación de acceso Pro
   * - ``@offgrid/features``
     - 28
     - ``modelReadiness``, ``FEATURE_NAMES``, ``Readiness``, ``permissionReadiness``
     - Lista de funciones, niveles y disponibilidad (*readiness*)
   * - ``@offgrid/i18n``
     - 19
     - ``t``, ``activeLocale``, ``resolveLocale``; además sustituye el *runtime* JSX de React para el código propio (``metro.config.js:40-52``)
     - Interviene en la representación, no solo en las cadenas
   * - ``@offgrid/rag``
     - 19
     - ``@offgrid/rag/documents``: ``StoredDocument``, ``DocumentSource``, ``searchRemoteComputer``, ``splitCitations``
     - Incluye la búsqueda en un equipo emparejado
   * - ``@offgrid/speech``
     - 12
     - ``transcriptionLanguages``, ``whisperModelFor``, ``planWavTrim``, ``liveTranscriptParts``
     - Decisiones de turno de voz y elección de modelo Whisper, no un motor
   * - ``@offgrid/design``, ``@offgrid/ui``, ``@offgrid/failures``
     - 3, 3 y 2
     - *Tokens* de diseño; ``sampleProgressRate``; ``visibleToolText``, ``taskReferenceFromResult``
     - ``ui`` aporta aquí una utilidad de progreso
   * - ``@offgrid/notes``, ``@offgrid/notes-editor``, ``@offgrid/writing``
     - 0
     - Solo en ``__tests__/pro`` y en ``metro.config.js``
     - Los consume ``pro/``, no el núcleo

**Contratos inspeccionables sin el código.** Los nombres de los símbolos y su uso en ``src/``, los *mocks* y pruebas de ``__tests__`` y los comentarios de ``metro.config.js``. **No inspeccionables:** implementación, firmas exactas (no hay declaraciones ``.d.ts`` en el repositorio) y comportamiento.

**Corrección a la 1.4.1.** La investigación anterior registró «``@offgrid/rag`` y ``@offgrid/speech`` y las extensiones Pro fuera del repositorio». La evidencia nueva es que **los doce paquetes** (más ``automation``) están fuera, en un repositorio privado; los doce con licencia declarada AGPL-3.0-only y ``automation``, transitivo, sin entrada propia ni licencia en el *lockfile* (corrección de la coordinación con la evidencia del :doc:`inventario </knowledge-base/research/reference-inventory>`), y que **ninguno tiene sustituto**: ``pro`` sí lo tiene (§5).

4. Aplicación de escritorio
---------------------------

**Relación con OGAM.** Producto hermano del mismo autor (``README.md`` de ambos), con los mismos paquetes compartidos: 14 dependencias ``file:../shared/packages/...`` (las doce de OGAM más ``automation`` y ``use``), un paquete propio (``file:./packages/clipboard``), una dependencia de desarrollo ``file:../executorch-speech`` y ``@offgrid/operator-ui`` desde ``github:off-grid-ai/ui-library#41d375bf066769e685f9e09a0b4022094b5b6861``, que su acción ``setup-desktop`` describe como paquete de interfaz privado. Mismo patrón de núcleo abierto: submódulo ``pro`` privado con sustituto (``electron.vite.config.ts:71-83``, «Mirrors mobile/metro.config.js»).

**Organización.** Electron ``^39.2.6`` con ``electron-vite``; ``src/main`` (proceso principal, servicios), ``src/renderer``, ``src/preload``, ``src/shared``; ``electron/coreml-sd`` (paquete Swift para imagen en macOS); ``native/`` (llavero, ubicación).

**Integración de runtimes (Inspeccionado).** Cada motor es un **proceso independiente** lanzado con ``spawn``: ``src/main/llm/dedicated-llama-runtime.ts`` (``llama-server`` con escalera de *backends* ``selectLocalEngines``, degradación con ``demoteBackend`` ante fallos de GPU reconocidos por expresión regular, límite de reinicios en una ventana de 120 s y puerto privado libre), ``src/main/sd-server.ts``, ``src/main/transcription/whisper-server.ts`` y ``src/main/tts-onnx.ts``. Usa ``onnxruntime-node`` ``1.30.0``, ``kokoro-js`` ``1.2.1`` y ``@huggingface/transformers`` ``4.3.2``. ``resources/engine-pins.json`` fija los binarios con su SHA-256 por plataforma: llama.cpp ``ggml-org`` ``b12810`` (8 *hashes*), la bifurcación ``PrismML-Eng/llama.cpp`` ``prism-b12232-f702476`` (6), stable-diffusion.cpp ``master-1127-79dc7ca`` (3), whisper.cpp ``v1.9.5`` (2), sherpa-onnx ``v2.0.3`` (3), FFmpeg ``n9.0.2`` y MLX ``0.32.4`` (runtime «Kev» de macOS); ``scripts/update-engine-pins.mjs`` los actualiza tomando los SHA-256 que publica cada proyecto y deja un motor en su *pin* si falta algún artefacto.

**Construcción y distribución.** ``electron-builder`` ``26.16.1``: macOS ``dmg`` y ``zip`` (actualización con ``electron-updater``), Windows ``nsis-web``, Linux ``AppImage`` y ``deb`` (``electron-builder.yml``; hay además configuración ``msix``/``appx`` y ``snap``). Node: ``"engines": {"node": ">=22 <23"}``, ``.nvmrc`` ``22`` y ``node-version: '22'`` en ``setup-desktop``.

**Compatibilidad de datos.** Se comparte por contratos (``@offgrid/models``, ``@offgrid/sync``) y por un formato de transferencia probado contra el código real del escritorio (``BlobChannelE2ETest``, §12). La base de datos difiere: ``op-sqlite`` con FTS5 en móvil y ``better-sqlite3`` en escritorio (inferencia: la compatibilidad es de protocolo de sincronización, no de archivo).

**Electron frente a iOS en Apple Silicon.** ``README.md:143`` de OGAM declara que la versión de App Store se ejecuta en Mac con Apple Silicon «via Mac Catalyst / iPad compatibility». Esa modalidad usa los componentes de iOS (``llama.rn`` en proceso, Core ML para imagen), no los de Electron (``llama-server``, MLX, ``onnxruntime-node``). Son dos aplicaciones distintas en el mismo equipo.

5. Construcción y dependencias privadas
---------------------------------------

**Requisito declarado.** ``README.md:146-161``: ``git clone``, ``npm install`` y «Requires Node.js 20+, JDK 17 / Android SDK 36, Xcode 15+». ``docs/ARCHITECTURE.md:1281-1313`` repite los pasos con la URL antigua ``alichherawalla/off-grid-mobile``. **Ninguno menciona ``../shared``.**

**Entorno de CI.** ``.github/actions/setup-mobile/action.yml`` fija ``node-version: '26'`` y lo justifica: las suites RAG ejecutan una base de datos real con ``node:sqlite`` (``__tests__/harness/sqliteFake.ts``), ausente en Node 20, tras una bandera en Node 22 y con un fallo de segmentación en el cierre bajo ``--forceExit`` en Node 24. Las construcciones que se publican usan el mismo Node para reutilizar ``node_modules``. Con el *token* ``PRO_SUBMODULE_PAT`` la acción busca la rama coincidente de ``mobile-pro`` y de ``shared`` (``git ls-remote --exit-code``), los clona, construye ``shared`` y guarda cachés; sin *token* (bifurcaciones, ``workflow_dispatch``) **no clona ni ``pro`` ni ``shared``**.

**Contraste Node 20 frente a Node 26.** No es una contradicción de requisito de ejecución: ``engines`` ``>=20`` es la declaración del paquete; Node 26 es una exigencia de la **suite de pruebas** (``node:sqlite``) que la CI extiende a la construcción por caché. Ninguna de las dos versiones se adopta como requisito de ehangor.

**Contradicción sobre la construcción abierta (Inspeccionado).** ``jest.config.js:3-10`` afirma que la CI de núcleo abierto sin *token* queda verde con ``@offgrid/pro`` sustituido por ``src/bootstrap/proStub.js`` (``module.exports = null``). ``setup-mobile`` afirma lo contrario para ``shared``: sin él fallan ``tsc`` (TS2307), la regla ``no-phantom-deps`` de dependency-cruiser y las suites de Jest. Como ``shared`` no tiene sustituto, **no existe una construcción pública independiente**: la aplicación básica, las pruebas y la publicación necesitan el repositorio privado ``shared``; ``pro`` solo es necesario para las funciones Pro y para que las suites dependientes de Pro se ejecuten. No se ejecutó ninguna construcción para comprobarlo (nivel: Inspeccionado, no Ejecutado).

.. list-table:: Necesidad de cada componente privado (Inspeccionado; inferencia donde se indica)
   :header-rows: 1
   :widths: auto

   * - Actividad
     - ``off-grid-ai/shared``
     - ``mobile-pro`` (``pro/``)
   * - Desarrollo local
     - Necesario (``file:`` sin sustituto)
     - Opcional (``proStub.js``)
   * - Pruebas (Jest, ``tsc``, depcruise, knip)
     - Necesario
     - Opcional: sin él se omiten 16 rutas de prueba (``proDependentTestPaths``)
   * - Construcción de la aplicación básica
     - Necesario (Metro mapea a ``../shared/packages/*/dist``)
     - Opcional
   * - Funciones Pro
     - Necesario
     - Necesario
   * - Publicación (``release.yml``)
     - Necesario, rama ``main`` sin fijar
     - Necesario, commit fijado por el submódulo
   * - Actualización de motores (``engine-updates.yml``)
     - Necesario (``shared-ref: main``)
     - Necesario (``pro-ref: main``)

Otros entornos: ``setup-android`` instala Java 17, el NDK ``27.1.12297006`` y construye el runtime de vídeo (stable-diffusion.cpp parcheado, ``shaderc`` y las bibliotecas DSP de Hexagon con el Hexagon SDK en Docker, ``scripts/video/build-hexagon.sh``). La construcción Android completa **no** se ejecuta en CI (el *runner* se colgó repetidamente más de 3 h; queda como verificación local, ``ci.yml``, nota final).

6. Model Routing
----------------

**Documento.** ``docs/design/MODEL_ROUTING.md``: «Status: proposal, for review · Last updated: 2026-06-20» (Declarado). Distingue dos ejes: **destino de generación** (texto o imagen: el *prompt* se enruta a uno) y **modalidad de entrada y salida** (STT antes, TTS después: no son destinos). Propone ``modelOrchestrator.orchestrateTurn``, un gestor de residencia, un clasificador SmolLM2-135M fijado en memoria y una puerta: solo se clasifica si hay al menos dos destinos disponibles.

.. list-table:: Implementado frente a propuesto
   :header-rows: 1
   :widths: auto

   * - Concepto
     - Estado en el código
     - Evidencia
   * - Destino de generación (texto, imagen) y **vídeo**
     - Implementado; el vídeo no estaba en el diseño
     - Inspeccionado: ``src/screens/ChatScreen/useChatGenerationActions.ts:307`` ``resolveTurnKind``
   * - Modalidad de entrada y salida
     - STT transcribe antes y TTS habla después; fuera del enrutador
     - Inspeccionado (mismo archivo); detalle en la Parte VII
   * - Selección explícita
     - Modo manual (solo con forzado), ``forceImageMode``, ``forceVideoMode``, ``imageEnabled=false``
     - Inspeccionado: ``useChatGenerationActions.ts:336`` ``shouldRouteToImageGenerationFn``
   * - Repetición determinista
     - Un turno repetido usa su tipo registrado (``recordedKind``) sin clasificar
     - Inspeccionado: ``resolveTurnKind``
   * - Puerta «hay elección»
     - Equivalente: sin modelo de imagen seleccionado no se clasifica
     - Inspeccionado: ``shouldRouteToImageGenerationFn``
   * - Clasificador
     - Heurísticas (``IMAGE_PATTERNS``, ``TEXT_PATTERNS``), caché de 100 entradas, LLM opcional (SmolLM2-135M, ``bartowski/SmolLM2-135M-Instruct-GGUF``, aprovisionado en segundo plano), por defecto ``text``
     - Inspeccionado: ``src/services/intentClassifier.ts``, ``classifierModel.ts:6``, ``classifierProvisioning.ts``; Cubierto por pruebas: ``__tests__/unit/services/intentClassifier.test.ts``
   * - ``modelOrchestrator`` / ``orchestrateTurn``
     - **No existe** (``git grep`` vacío en ``src`` y ``__tests__``)
     - Propuesto
   * - Clasificador fijado en memoria (fase 3)
     - No verificado aquí; pertenece a residencia (Parte V)
     - —
   * - Selección de motor por modalidad
     - ``placeOtherModalities``: embeddings en GPU solo si el coseno con CPU es ≥ 0,99 y es más rápido (medido); vídeo en CPU en Android con Adreno (Hexagon da salida constante y Adreno se cae); imagen según la variante instalada (QNN o Core ML en NPU, MNN en CPU); STT y TTS por regla fija
     - Inspeccionado: ``src/services/modalityPlacement.ts``

**Contraste con ehangor.** ehangor no recibe peticiones abiertas que deban interpretarse: el usuario elige la actividad (transcribir, traducir, resumir, subtitular, generar voz, doblar; UC-33 a UC-38) y el propósito de cada operación está determinado. **Un clasificador de intención no procede** (NOT_APPLICABLE). Sí son trasladables como conocimiento: separar el destino de generación de la modalidad de entrada y salida, registrar el tipo de operación para que una repetición sea determinista (relacionado con R-42 y con la reutilización de resultados), y colocar una operación en un acelerador solo tras **comprobar su equivalencia con la CPU** (relacionado con SUP-P10).

7. Hardware Acceleration Strategy
---------------------------------

**Documento.** ``docs/HARDWARE_ACCELERATION_STRATEGY.md``: «Status: proposal / architecture reference (evidence-verified)». Sus dos puertas («React Native binding is mandatory»; «Only shipping capabilities count») y su verdad n.º 4 («measure, never assume») son coherentes con el código. Su propuesta central no está implementada: ``onnxruntime-react-native`` no aparece en ``package.json``, ``package-lock.json`` ni ``Podfile.lock``, y ``@offgrid/inference-router`` no existe entre los paquetes declarados.

.. list-table:: Estrategia declarada frente a dependencia efectiva
   :header-rows: 1
   :widths: auto

   * - Runtime o integración
     - Dependencia efectiva (Inspeccionado)
     - Integración efectiva
     - Divergencia con la estrategia
   * - llama.rn / llama.cpp
     - ``"llama.rn": "npm:@ogai/llama.rn@0.13.0-b12722"`` (bifurcación); ``Podfile.lock`` ``llama-rn (0.13.0-b12722)``
     - Texto y VLM en proceso (JSI); CPU, OpenCL, Metal, HTP; Engine Packs en Android (§10)
     - Coincide; la versión cambia por Engine Pack sin publicar la aplicación
   * - whisper.rn / whisper.cpp
     - ``whisper.rn`` ``^0.7.4`` (``0.7.4``)
     - STT; GPU en iOS y CPU en Android por regla (``modalityPlacement.ts``)
     - Coincide (detalle en la Parte VII)
   * - LiteRT
     - ``com.google.ai.edge.litertlm:litertlm-android:0.20.0`` (``android/app/build.gradle:228``); **sin módulo iOS**
     - Texto ``.litertlm`` en Android: NPU → GPU → CPU (``LiteRTModule.kt:212-227``); ``litert.ts`` «Android», ``isAvailable()`` = existe el módulo nativo
     - La estrategia atribuye a LiteRT ANE vía Core ML en iOS: no integrado
   * - ExecuTorch
     - ``react-native-executorch`` ``^0.11.1`` (``0.11.1``); ``"backends": ["xnnpack"]``, ``"libs": ["phonemis", "opencv"]`` (``package.json:166-174``)
     - Kokoro TTS (en ``pro``, no inspeccionable) y clasificador de contenido ``nsfw_384_xnnpack_fp32.pte``
     - La estrategia dice ``^0.8.1`` y Kokoro en ANE vía Core ML en iOS; el código dice «Kokoro run on the CPU through ExecuTorch on both platforms» (``modalityPlacement.ts:86``) y solo XNNPACK está configurado
   * - ONNX Runtime
     - **Ausente** en móvil; ``onnxruntime-node`` ``1.30.0`` en escritorio
     - Ninguna en móvil
     - Propuesto, no integrado
   * - Core ML
     - ``ios/CoreMLDiffusionModule.swift``; SwiftPM ``apple/ml-stable-diffusion`` ``1.1.1`` (``5a170d29…``)
     - Imagen en iOS
     - Coincide
   * - LocalDream (MNN y QNN)
     - ``LocalDreamModule.kt``; ``assets/qnnlibs/libstable_diffusion_core.so`` (ELF ejecutable PIE con MNN enlazado)
     - Imagen en Android como **proceso** (``ProcessBuilder``, ``LocalDreamModule.kt:454``); ``--cpu`` selecciona MNN, si no QNN
     - Coincide
   * - Kokoro
     - En ``pro/`` (no inspeccionable); descarga por el *fetcher* de ExecuTorch (``useVoiceDownloadItems.ts:133``)
     - TTS en CPU
     - Ver ExecuTorch
   * - stable-diffusion.cpp (vídeo)
     - Compilado desde fuente con ggml Vulkan, OpenCL y Hexagon (``android/app/src/main/cpp/CMakeLists.txt:26,66``); xcframework en iOS
     - Vídeo (Pro)
     - No figura en la tabla de runtimes de la estrategia

**Conclusión (Inspeccionado).** De los ocho runtimes de la tabla de §33, siete están integrados en alguna plataforma; ONNX Runtime no lo está en móvil. Dos afirmaciones de la estrategia sobre iOS (LiteRT con ANE, Kokoro con ANE) no tienen respaldo en el código de esta revisión.

8. Capas de compatibilidad
--------------------------

Para cada combinación, las diez capas de §34. Abreviaturas: **D** declarado por el proyecto; **I** inspeccionado; **P** cubierto por pruebas no ejecutadas; **DD** ejecución declarada por el proyecto en un dispositivo (``docs/DEVICE_TEST_FINDINGS.md``, 2026-07-11, OPPO CPH2707, SM8635); **NV** no verificado. Ninguna celda es una ejecución propia ni una cualificación: las capas 9 y 10 nunca son «Ejecutado» ni «Evaluado» en este documento.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Combinación
     - 1 Upstream
     - 2 Binding
     - 3 Integración
     - 4 Artefacto
     - 5 Modelo
     - 6 Cuantización
     - 7 Dispositivo
     - 8 SO
     - 9 Ejecución
     - 10 Calidad
   * - llama.rn, GGUF, CPU (Android, iOS)
     - D
     - I (bifurcación 0.13.0-b12722)
     - I
     - I (bundled o Engine Pack)
     - D (arquitecturas por build, ``minLlamaBuild``)
     - I (todas)
     - D
     - D
     - DD
     - NV
   * - llama.rn, OpenCL Adreno
     - D
     - I
     - I
     - NV (``.so`` en ``node_modules``)
     - D
     - D (comentario de la aplicación en ``utils/acceleration.ts:7-8``: OpenCL limitado a ``Q4_0``/``Q6_K`` por la bifurcación ``@ogai/llama.rn``, no inspeccionable aquí). Corregido en la 1.4.2 (QA142-T-12; antes «I»): en llama.cpp ``0ec4027`` la multiplicación de matrices de OpenCL admite además Q4_1, Q5_0, Q5_1, K-quants, MXFP4 e IQ4_NL (``ggml-opencl.cpp:11225-11317``), de modo que el conjunto depende de la revisión de llama.cpp
     - D (Adreno 700+); crash con KV cuantizada en Android 15 (D)
     - D
     - DD (B24: *timeout* 8 s, 24/36 capas)
     - NV
   * - llama.rn, Hexagon HTP
     - D (ggml-hexagon)
     - I (``devices: ['HTP0','CPU']``)
     - I (``HTP_ENABLED = true``)
     - I (5 ``libggml-htp``; §9)
     - D (arquitecturas ilegibles; «gemma-style» en ``docs/MANUAL_TEST_CHECKLIST.md:98``)
     - D (lista de elegibilidad de la aplicación: ``Q4_0``, ``Q8_0``; K-quant en CPU según comentario; no es la implementación de ggml-hexagon)
     - I (SM8450+)
     - NV
     - DD (B22: carga, genera basura en SM8635)
     - DD negativa
   * - llama.rn, Metal (iOS)
     - D
     - I
     - I
     - NV
     - D
     - D
     - D
     - D
     - NV
     - NV
   * - whisper.rn (Android, iOS)
     - D
     - I (0.7.4)
     - I
     - NV
     - D (Parte VII)
     - NV
     - D
     - D
     - DD (``transcribeFile``)
     - NV
   * - LiteRT-LM, GPU (Android)
     - D
     - I (AAR 0.20.0)
     - I
     - I (Maven)
     - D (``.litertlm``)
     - D (precompilado)
     - D
     - D
     - DD
     - NV
   * - LiteRT-LM, NPU (Android)
     - D
     - I (``Backend.NPU``)
     - I (cadena NPU → GPU → CPU)
     - NV (bibliotecas del proveedor)
     - D (artefacto específico)
     - D
     - NV
     - NV
     - NV (no ofrecido en la UI)
     - NV
   * - LiteRT-LM, CPU (Android)
     - D
     - I
     - I
     - I
     - DD (artefacto compilado para GPU)
     - D
     - D
     - D
     - DD negativa (B23: «Status 13»)
     - NV
   * - ExecuTorch, Kokoro (pro)
     - D
     - I (0.11.1, XNNPACK)
     - NV (en ``pro/``)
     - NV
     - NV
     - NV
     - D
     - D
     - DD (24000 Hz)
     - NV
   * - Core ML, imagen (iOS)
     - D
     - I (ml-stable-diffusion 1.1.1)
     - I
     - NV
     - D (``.mlpackage``)
     - D
     - D
     - D
     - NV
     - NV
   * - LocalDream, QNN (Android)
     - NV (licencia y versión no declaradas)
     - I (proceso)
     - I
     - I (21 ``.so`` en Git)
     - D (variantes ``*_npu_*``)
     - D
     - I (``qnnVariant`` por SoC)
     - NV
     - DD (modelos presentes)
     - NV
   * - LocalDream, MNN (Android)
     - D (MNN)
     - I (``--cpu``)
     - I
     - I
     - D (``unet.mnn``)
     - D
     - D
     - D
     - NV
     - NV
   * - stable-diffusion.cpp, vídeo Hexagon/Adreno
     - D
     - I (JNI propio)
     - I
     - I (compilado en CI)
     - D (Wan)
     - D
     - I (Adreno → CPU)
     - NV
     - D negativa (salida constante en Hexagon, caída en Adreno; ``modalityPlacement.ts``)
     - D negativa
   * - ONNX Runtime (móvil)
     - D
     - Ausente
     - Ausente
     - Ausente
     - —
     - —
     - —
     - —
     - —
     - —

**Lectura.** La tabla confirma el principio de §34: la HTP pasa las capas 1 a 4 y 6 y falla en la 10 en el único dispositivo declarado; LiteRT CPU tiene binding e integración, pero el artefacto del modelo no es compatible con ese *backend*. Corrobora R-39 y SUP-P10 (detectar un acelerador no prueba que un modelo funcione en él).

.. _knowledge-base-research-off-grid-ai-analysis-hexagon-qnn:

9. NPU, Qualcomm Hexagon y QNN
------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - ``assets/ggml-hexagon/`` (texto, llama.rn)
     - ``assets/qnnlibs/`` (imagen, LocalDream)
   * - Contenido
     - ``libggml-htp-v73``, ``v75``, ``v79``, ``v81``, ``v85`` (``.so``; 1,02 a 1,05 MB)
     - ``libQnnHtp.so``, ``libQnnSystem.so``, ``libQnnHtpV{68,69,73,75,79,81}.so`` con sus ``Skel`` y ``Stub``, y ``libstable_diffusion_core.so`` (21 archivos)
   * - Tipo (``file``)
     - ELF 32-bit, QUALCOMM DSP6 (código para el DSP)
     - ``aarch64`` (lado CPU), DSP6 (``Skel``); ``libstable_diffusion_core.so`` es un **ejecutable PIE**, no una biblioteca
   * - Procedencia
     - Rutas incrustadas ``/home/runner/work/llama.rn-evergreen/llama.rn-evergreen/vendor/llama.cpp/ggml/src/ggml-hexagon/htp/*.c``: compiladas en la CI de un repositorio ``llama.rn-evergreen`` a partir de llama.cpp vendorizado (Inspeccionado, ``strings``); ``docs/FEEDBACK_2026-08-12.md:241`` declara que proceden del runtime de llama.rn
     - No declarada en el repositorio; la cadena de símbolos es de Qualcomm QNN; el ejecutable enlaza MNN (``MNN_DATA_FORMAT_*``)
   * - Versión
     - Commit de llama.cpp no determinado; SHA-256 (prefijo de 16): v73 ``d600dbe6ffa462ce``, v75 ``e36a36f7b455302d``, v79 ``ea0e97d2eeee96bc``, v81 ``62160e6cf33b4105``, v85 ``83b637a23f6d4d50``
     - Versión del SDK QNN no determinada
   * - Licencia
     - El código fuente de ggml es MIT upstream; la del binario (y del *toolchain* Hexagon SDK con que se compila) **no verificada**
     - **No declarada** en ``third_party/`` (Restringido; UNVERIFIED)
   * - Identidad de hardware y selección
     - SoC Qualcomm con ``qnnVariant`` (``hardware.ts:30``, 8 Gen 1 = SM8450/SM8475; ``:366``, ``:508`` ``hasNpu = HTP_ENABLED && soc.hasNPU``); la arquitectura ``vNN`` la elige el propio ggml-hexagon al abrir la sesión (NV en esta revisión)
     - ``qnnVariant`` del SoC elige la variante de modelo (``8gen1``, ``8gen2``, ``min``); los ``.so`` se copian a un directorio de ejecución y se exportan ``LD_LIBRARY_PATH``, ``DSP_LIBRARY_PATH`` y ``ADSP_LIBRARY_PATH`` (``LocalDreamModule.kt:203-205``, ``:253-281``)
   * - Condiciones y operadores
     - Solo texto; *repack* de ``Q4_0``, ``Q8_0`` (y MXFP4); un K-quant carga y corre en CPU sin aviso, según el comentario y la lista de elegibilidad de la aplicación (``src/utils/acceleration.ts:5-17``; Declarado en código, véase la corrección al final de esta sección); *flash attention* desactivada y KV en F16 para HTP (``src/services/llmHelpers.ts:92`` KV en F16 con ``backendForcesF16Cache``; ``:116-120`` *flash attention*)
     - Modelos preconvertidos por SoC
   * - *Fallback*
     - ``HTP_DEVICES = ['HTP0', 'CPU']`` (``llmHelpers.ts:27``): sin ``CPU`` explícito, si la sesión Hexagon no abre, llama.rn trata la lista como vacía y usa OpenCL, y el *driver* Adreno cerraba la aplicación; ``contextUsesHtp`` (``:30``) comprueba si el contexto aterrizó en la NPU e ``initContextWithFallback`` (``:223``) lo trata como intento fallido
     - ``--cpu`` (MNN) si no hay variante QNN
   * - Errores y riesgo de resultados incorrectos
     - Arquitecturas ilegibles en HTP (``README.md:92``, sin nombrarlas); modelos «gemma-style» según ``docs/MANUAL_TEST_CHECKLIST.md:98`` (T015, DEV-B22) y ``docs/RESIDENCY_TEST_MISMATCHES.md:44``; B22: «loads but generation is gibberish» en SM8635 (DD); RESIDENCY_TEST_MISMATCHES T015 abierto (sin superficie JS)
     - No documentados en esta revisión
   * - Divergencias documentales
     - ``GPU-ACCELERATION-INVESTIGATION.md:302-307`` y ``PERFORMANCE_IMPROVEMENTS.md:27`` listan v69 a v81 (sin v85) y ``HTP_ENABLED = false``; el código tiene v73 a v85 y ``HTP_ENABLED = true`` (``src/config/featureFlags.ts:13``)
     - —

El runtime de vídeo aísla sus propias bibliotecas HTP: ``scripts/video/android-hexagon.patch`` renombra ``libggml-htp-v`` a ``liboffgrid-video-htp-v`` y exige que la aplicación configure su directorio, para no mezclarlas con las de llama.rn.

**Corroboración de la 1.4.1 (corregida por la auditoría técnica QA142-T-01).** La afirmación «Hexagon solo acelera ``Q4_0`` y ``Q8_0``» (AP en la 1.4.1) se elevó en esta ejecución a **Inspeccionado** (``utils/acceleration.ts``), sin ejecución. *Disposición anterior conservada:* Inspeccionado; ALREADY_COVERED (corroborado). *Evidencia nueva:* ``src/utils/acceleration.ts:5-17`` es un comentario del proyecto y la lista de elegibilidad de la propia aplicación (``ACCELERABLE_QUANTS``, l. 18, que alimenta la insignia de modelos acelerables), no la implementación de ggml-hexagon; en llama.cpp ``0ec4027`` el *backend* Hexagon ya hace corresponder tipos HTP a ``Q4_1``, ``IQ4_NL``, ``Q4_K``, ``Q5_K``, ``Q6_K``, ``Q3_K``, ``Q2_K`` y ``BF16``, entre otros (``ggml/src/ggml-hexagon/ggml-hexagon.cpp:3370-3392``, ``static_assert`` de correspondencia de tipos), y ``htp_can_rt_repack`` (``ggml/src/ggml-hexagon/htp-common.h:54``) decide el reempaquetado en tiempo de ejecución (Inspeccionado en esa revisión, no ejecutado). *Fundamento:* lo inspeccionado es la política de OGAM; lo que acelera el *backend* depende de la revisión de llama.cpp con que se compilaron las ``libggml-htp`` incluidas, que no está determinada (tabla anterior, «Versión»). *Nueva disposición:* **Declarado en código; dependiente de la revisión de llama.cpp** (no corroborado en el *backend*). *Impacto:* OGP-12 y la fila correspondiente del :doc:`análisis de aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>` (§14.3 y §14.4); ninguna capacidad ni disposición de ehangor cambia.

**Riesgos para ehangor (propuestos).** (a) Incorporar binarios de proveedor sin procedencia, versión ni licencia registradas impide auditarlos y redistribuirlos (amplía R-37 y R-46). (b) Un acelerador puede producir **salida incorrecta sin error** (arquitecturas «gemma-style» en HTP, Wan en Hexagon): la ausencia de error no es evidencia de corrección (amplía R-39 y R-42).

.. _knowledge-base-research-off-grid-ai-analysis-engine-packs:

10. Engine Packs
----------------

**Concepto (Inspeccionado).** Un Engine Pack es el conjunto completo de bibliotecas del motor llama.cpp de llama.rn (``librnllama*.so`` y ``htp/libggml-htp-v*.so``) para **una ABI, una versión exacta de React Native y un *bridge* de llama.rn**. **No contiene pesos.** Solo existe en Android. Permite actualizar el motor (nuevas arquitecturas de modelo) sin publicar la aplicación.

**Adquisición y verificación** (``src/services/enginePacks/manifest.ts``, ``index.ts``). Manifiesto en ``https://mobile-runtime.getoffgridai.co/android/manifest.json`` (``index.ts:27``), firmado con ed25519 (``tweetnacl``) contra una clave fijada; esquema 1; paquete ``@ogai/llama.rn`` o ``@offgrid/llama.rn``; *hosts* permitidos ``mobile-runtime.getoffgridai.co`` y ``github.com`` con HTTPS; SHA-256 del zip y de **cada** archivo; ``librnllama.so`` obligatorio; rutas sin ``..``. ``compareEngineVersions`` ordena ``0.13.0-b12032.2`` comparando ``bN`` por número. El catálogo compara ``minLlamaBuild`` con ``runningLlamaBuild`` (``running.ts``): **el modelo declara qué motor necesita**.

**Almacenamiento y activación** (``android/.../enginepack/EnginePackStore.kt``, ``EnginePackBoot.kt``). ``EnginePackBoot.apply`` corre en ``Application.onCreate`` antes de React Native, elige el *pack* y llama a ``RNLlama.setEnginePackDir`` (API de la bifurcación, no inspeccionable sin ``node_modules``); ante cualquier error carga el motor incluido. ``EnginePackStore``: ``state.json`` escrito de forma atómica (temporal y ``rename``); un *pack* nuevo entra **a prueba**; ``testPrompt`` (``index.ts:73``) lo acepta o rechaza (``settleTrial``, ``:98``); si sigue a prueba tras ``MAX_TRIAL_LAUNCHES = 2`` arranques con JS se considera que se cayó y se rechaza; los arranques sin JS (trabajadores en segundo plano) no cuentan; **re-verifica el SHA-256 de cada archivo en cada arranque**; rechaza archivos no listados; un *pack* rechazado no se reinstala; un cambio de React Native, *bridge* o ABI lo descarta.

**Pruebas.** ``EnginePackStoreTest.kt`` (13 casos, archivos temporales con contenido ficticio; aserciones sobre ``BootChoice`` y el estado): nada instalado → motor incluido; instalado → a prueba y luego activo; dos arranques a prueba → descartado; arranques sin JS no cuentan; sin modelo para probar → sigue a prueba; prueba fallida → vuelve el aceptado; rechazado nunca se reinstala; archivo cambiado tras instalar → detectado en el arranque; otra versión de React Native o *hash* erróneo → no instala; otro *bridge* → descarta; archivo no listado o fuera del *pack* → rechaza. ``__tests__/unit/services/enginePackManifest.test.ts`` cubre el manifiesto. Cubierto por pruebas, no ejecutado.

.. list-table:: Separación de instalaciones
   :header-rows: 1
   :widths: auto

   * - Instalación
     - Mecanismo en OGAM
     - Integridad
   * - Aplicación
     - Tienda o APK; motor llama.cpp incluido, LiteRT-LM por Maven, ExecuTorch, whisper.rn
     - Firma de la aplicación
   * - Motor (Engine Pack)
     - Descargado, firmado, a prueba, con retorno al motor incluido
     - ed25519 del manifiesto y SHA-256 por archivo, re-verificado en cada arranque
   * - Bibliotecas de hardware
     - Incluidas en ``assets/`` (``ggml-hexagon``, ``qnnlibs``) o dentro del Engine Pack (``htp/``)
     - Sin manifiesto propio en ``assets/``
   * - Modelos
     - Catálogo y descargas (Parte VIII); ``minLlamaBuild`` liga modelo y motor
     - Parte VIII

**Aplicabilidad a ehangor.** ehangor ya separa conceptualmente la aplicación de sus herramientas gestionadas (la *build* gestionada de FFmpeg, C13 y C15). El Engine Pack aporta tres conocimientos: separar **motor** de **pesos** como artefactos con ciclo de vida propio; un artefacto nuevo **a prueba** con retorno automático al anterior; y que un modelo declare la **versión mínima de motor**. Disposición: EXTENDS_EXISTING (C13, C15; NEED-03, NEED-10). No implica diseñar un mecanismo equivalente (§5).

11. Documentación de ingeniería
-------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Documento
     - Problema y alternativas
     - Resultado y divergencias (Inspeccionado)
     - Aplicabilidad a ehangor
   * - ``docs/ARCHITECTURE.md`` (1375 líneas)
     - Referencia técnica general
     - 0 menciones de LiteRT, HTP, residencia, Engine Pack, ``@offgrid``, Kokoro o Personal Mesh (``grep -c``); tabla de plataformas sin LiteRT ni HTP; URL antigua. **Desactualizado**
     - Riesgo conocido en ehangor: un documento de arquitectura sin responsable de actualización diverge del código
   * - ``docs/standards/CODEBASE_GUIDE.md`` (2238 líneas)
     - Guía del código y flujos
     - Mismas ausencias; la tabla de pruebas de §10 corresponde a una época anterior. **Desactualizado**
     - Ídem
   * - ``docs/MEMORY_TEST_MATRIX.md``
     - Qué decide si un modelo carga, convive, se expulsa o se rechaza
     - Criterio: «cubierto» solo por una prueba de integración que maneja el stack real con dobles en la frontera del dispositivo y aserta sobre una superficie visible; las pruebas unitarias del planificador **no cuentan** (28 pruebas, 16 de agosto de 2026). Declara sus propios huecos (iOS 6 frente a Android 25; el *backend* no cambia la estimación; longitud de contexto)
     - Criterio de cobertura trasladable al §98 de la instrucción (cobertura por evidencia, no por nombre); el contenido de memoria corresponde a la Parte V
   * - ``docs/RESIDENCY_TEST_MISMATCHES.md``
     - Qué hacer cuando una prueba no reproduce la evidencia de dispositivo
     - Se registra (esperado, observado, traza, hipótesis: solo dispositivo, hallazgo obsoleto, hueco del arnés, divergencia real) en vez de forzar verde o rojo. 5 ``OPEN``, 1 ``NARROWED``, T118 y T119 resueltos
     - Práctica coherente con la regla de ehangor de no presentar deducciones como hechos
   * - ``docs/GPU-ACCELERATION-INVESTIGATION.md`` (2026-04-22)
     - Caída SIGSEGV en Adreno 740 con Android 15 y KV cuantizada en OpenCL; configuración HTP comparada con pocketpal-ai
     - Solución declarada: quitar ``cache_type_k``/``cache_type_v`` con OpenCL (F16); 20 usuarios y 57 eventos en 28 días (Declarado). Sección HTP desactualizada (§9)
     - Un fallo nativo (señal) no lo captura el manejo de errores del lenguaje anfitrión: relacionado con la separación por proceso (R-46)
   * - ``docs/PERFORMANCE_IMPROVEMENTS.md`` (abril de 2026)
     - Huecos de aceleración en llama.rn
     - Seis mejoras propuestas (activar HTP con cadena HTP → OpenCL → CPU excluyendo SM7450, subir capas GPU, hilos dinámicos…). Parcialmente superado: HTP ya activo
     - Ninguna directa
   * - ``docs/DEVICE_TEST_FINDINGS.md`` (2026-07-11)
     - Registro de una sesión con un dispositivo real y capturas
     - Matriz de *backends* (§8); B31: estrangulamiento térmico a 30-47 s por token y cierre; sección de **correcciones** que retracta conclusiones excesivas
     - Corrobora R-43 (térmico) como evidencia declarada; la retractación explícita es una práctica trasladable

12. Pruebas e integración continua
----------------------------------

**Pruebas prioritarias de §56 de este alcance** (Cubierto por pruebas; ninguna ejecutada). ``DownloadManagerModuleTest``, ``DownloadCompleteBroadcastReceiverTest``, ``MeshResidencyServiceTest`` y ``EmbeddingModelBundleTests.swift`` pertenecen a las Partes VIII, IX y VII; aquí solo se registran las que pertenecen a este alcance o son transversales.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Prueba
     - Entradas y precondiciones
     - Aserciones y condición de éxito
   * - ``litert/LiteRTBackendFallbackTest.kt`` (4)
     - ``LiteRTModule.firstWorkingBackend(chain, tryInit)`` (``LiteRTModule.kt:130``) con un conjunto de *backends* que funcionan
     - El elegido y la **lista exacta de intentos**: un intento por nivel (evita apilar inicializaciones GPU largas, ANR de ``libGLESv2_adreno``); GPU que falla → CPU; NPU y GPU fallan → CPU; GPU funciona → CPU nunca se intenta; todos fallan → ``null``
   * - ``litert/LiteRTEngineCacheDirTest.kt`` (6)
     - ``resolveEngineCacheDir(base)`` (``LiteRTModule.kt:114``) con ``TemporaryFolder``
     - Crea un directorio escribible; conserva contenido entre cargas; lo recrea si el SO limpia la caché; ``null`` (valor por defecto del motor) si la base es nula, no se puede crear o no es escribible
   * - ``litert/LiteRTTokenBudgetTest.kt`` (9)
     - ``clampMaxTokens(requested, availMb, modelMb)``; ``isUnusableContext``
     - Valores exactos: ``(4096, 6000, 1500)`` → 4096; ``(4096, 3068, 2000)`` → 2000; ``(4096, 2000, 1800)`` → 1024 (piso ``MIN_TOKEN_FLOOR``); ``(4096, 1850, 1800)`` → 333 (no fuerza el piso si sobrecompromete); ``(4096, 1700, 1800)`` → 1; nunca más de lo pedido; un contexto bajo el piso es inutilizable
   * - ``enginepack/EnginePackStoreTest.kt`` (13)
     - §10
     - §10
   * - ``rag/EmbeddingModelAssetTest.kt`` (4)
     - El *asset* ``all-MiniLM-L6-v2-Q8_0.gguf`` del APK
     - Existe; más de 1 MB; empieza por ``GGUF``; la magia intacta prueba ``noCompress 'gguf', 'pte'`` (``android/app/build.gradle:164``). No prueba que el modelo produzca embeddings correctos
   * - ``sync/BlobChannelE2ETest.kt`` (4)
     - Robolectric (SDK 34); **el código real del escritorio** empaquetado por ``scripts/blob-e2e/bundle-desktop-host.sh`` y ejecutado en un proceso Node
     - Igualdad SHA-256 byte a byte en ambos sentidos; un emparejamiento ajeno se rechaza y no deja nada; iPhone con arnés propio. Si falta el empaquetado, ``assumeTrue`` **omite** la prueba; ``ci.yml`` no ejecuta ``bundle-desktop-host.sh`` (inferencia: en CI se omite). Detalle en la Parte IX

Hay además 10 pruebas de contrato en ``__tests__/contracts/`` (``llama.rn``, ``whisper.rn``, paridad Core ML con LocalDream, embeddings, librerías de ExecuTorch) que fijan la forma de los módulos nativos y de los bindings.

**Integración continua** (``.github/workflows/ci.yml``).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Mecanismo
     - Implementación (Inspeccionado)
     - Problema que resolvió (Declarado en comentarios)
   * - Preparación compartida
     - Acción compuesta ``setup-mobile`` usada por todos los trabajos (CI, UAT, publicación, motores)
     - Antes, cuatro trabajos copiaban los pasos y uno perdió ``PRO_SUBMODULE_PAT`` y nunca preparó ``shared``
   * - Gates que no se ocultan
     - ``actionlint``, ``eslint``, ``tsc --noEmit``, dependency-cruiser, knip y pruebas C++ con ``if: ${{ !cancelled() }}``: todos se ejecutan aunque uno falle
     - Un gate rojo no oculta los demás
   * - dependency-cruiser
     - 11 reglas, 0 violaciones, sin línea base: ``no-circular``, ``no-backward-layering-core``, ``utils-stay-pure``, ``engine-dip-no-concrete-in-ui``, ``components-are-leaf-ui``, ``core-not-to-pro-code``, ``no-orphans``, ``not-to-test-from-prod``, ``not-to-dev-dep``, ``no-phantom-deps``, ``no-deprecated-core``
     - Capas, inversión de dependencia del motor, núcleo sin dependencias hacia Pro
   * - knip
     - Archivos, exportaciones, tipos y dependencias muertas; entradas ``App.tsx``, ``__tests__``, ``pro/``
     - Código muerto
   * - Pruebas C++
     - ``scripts/test-native-video.sh``: ``c++ -std=c++17 -Wall -Werror`` de ``native/video/common/tests/*Test.cpp``
     - Ayudantes puros del runtime de vídeo (presupuestos de VRAM)
   * - Jest particionado
     - 8 particiones; ``--maxWorkers=1 --workerIdleMemoryLimit=1GB``; ``NODE_OPTIONS=--max-old-space-size=4096``; ``scripts/jest-sequencer.js`` equilibra por tiempos registrados; cobertura cruda por partición y umbrales en un trabajo de fusión (``scripts/merge-coverage.js``)
     - En serie Jest ocupaba 37 de 55 minutos; ``--runInBand`` hacía crecer el *heap* de 0,4 a 6,3 GB; en paralelo fallaba por contención de CPU
   * - JUnit y XCTest
     - ``gradlew :app:testDebugUnitTest``; ``npm run test:ios`` en macOS; solo si cambian entradas nativas (trabajo ``changes``)
     - El *runner* macOS era el camino crítico (14 min)
   * - Excluido de CI
     - Android Lint (68 min frente a 36 s de ESLint) y la construcción Android completa (colgada más de 3 h)
     - Coste; quedan como verificación local
   * - E2E y dispositivo
     - ``__tests__/device/*.e2e.mjs``, ``scripts/e2e/*`` (recorridos), fuera de ``ci.yml``
     - Ejecución manual en dispositivo

**Aplicabilidad a ehangor sin herramientas nuevas.** ehangor ya tiene siete gates detrás de un único punto de entrada (``tools/verification/run_checks.py``), equivalente a la «preparación compartida». Dos diferencias documentables, como alternativas y no como decisiones: (a) ``run_checks`` **se detiene en el primer gate que falla** («not run (stop-on-error)», ``run_checks.py:245-259``), mientras OGAM ejecuta todos y falla al final; (b) OGAM separa una prueba **omitida por precondición** de una superada (``assumeTrue``): una omisión no debería contarse como evidencia. La regla ``core-not-to-pro-code`` tiene un equivalente conceptual en los contratos de ``import-linter`` del gate de arquitectura. No son aplicables: particiones, reciclaje de *workers*, cachés de ``node_modules`` y dependency-cruiser o knip (ecosistema JavaScript, sin suite de ese tamaño en ehangor).

13. Licencias por componente
----------------------------

La licencia MIT de OGAM **no se extiende** a sus dependencias, binarios ni modelos (§144).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Componente
     - Licencia
     - Evidencia
   * - Código del repositorio OGAM
     - MIT
     - ``LICENSE`` (Inspeccionado)
   * - Doce paquetes ``@offgrid/*``
     - AGPL-3.0-only
     - ``package-lock.json:130-262`` (Declarado; código no accesible)
   * - ``@offgrid/automation`` (transitivo de ``@offgrid/sync``)
     - No declarada en el *lockfile*
     - ``package-lock.json:236`` (solo como dependencia ``"*"`` de ``sync``, sin entrada propia; UNVERIFIED). Corregido por QA142-T-02: antes figuraba en la fila AGPL-3.0-only
   * - ``pro/`` (``mobile-pro``)
     - Privada; comercial por clave (``docs/pro-licensing-plan.md``)
     - Declarado
   * - Off Grid AI Desktop
     - AGPL-3.0-only
     - ``LICENSE``, ``package.json`` (Inspeccionado)
   * - Runtime de vídeo (stable-diffusion.cpp)
     - MIT
     - ``native/video/RUNTIME-LICENSE`` (Inspeccionado)
   * - ``@ogai/llama.rn`` y ``libggml-htp-v*.so``
     - No verificada para la bifurcación y los binarios (llama.cpp upstream es MIT)
     - UNVERIFIED
   * - ``qnnlibs`` (Qualcomm QNN) y ``libstable_diffusion_core.so``
     - No declarada en el repositorio
     - Restringido; UNVERIFIED
   * - LFM3-VL-2B (Play AI pack)
     - LFM Open License v1.0
     - ``third_party/LFM-Open-License-v1.0.txt`` (Inspeccionado)
   * - ``all-MiniLM-L6-v2-Q8_0.gguf``, ``nsfw_384_xnnpack_fp32.pte``
     - No declarada en el repositorio
     - UNVERIFIED

**Consecuencia (inferencia del investigador, no determinación jurídica).** Una aplicación OGAM distribuida combina código MIT con paquetes declarados AGPL-3.0-only; las obligaciones de la combinación no son las de MIT. Para ehangor la cuestión no cambia nada operativo en la 1.4.2 (no se copia código, §145), pero sí la disposición de reutilización registrada en el inventario (§14, OGP-21).

14. Hallazgos, evidencia y disposición
--------------------------------------

Columnas según §161 en forma compacta: el hallazgo, su evidencia (§16), la disposición (§162) y la autoridad de ehangor afectada. «Nuevo» indica si amplía la 1.4.1.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Hallazgo
     - Evidencia
     - Nuevo
     - Disposición
     - Autoridad
   * - OGP-01
     - ``25ed01f…`` es commit; árbol ``4a7b299…``; 4038 entradas corroboradas
     - Inspeccionado
     - Corrige la instrucción
     - ALREADY_COVERED (identidad), corrección de término
     - Inventario de referencias
   * - OGP-02
     - Doce paquetes ``@offgrid/*`` (+``automation``) en un repositorio privado, sin sustituto; responsabilidades reales distintas de sus nombres (§3)
     - Inspeccionado (uso), Declarado (*lockfile*)
     - Sí
     - EXTENDS_EXISTING
     - Inventario; :doc:`análisis de aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`
   * - OGP-03
     - No existe construcción pública independiente: ``shared`` es necesario para desarrollo, pruebas, aplicación básica y publicación; ``pro`` solo para Pro
     - Inspeccionado (no Ejecutado)
     - Sí
     - NEW_CANDIDATE (restricción de reproducibilidad de la referencia)
     - Inventario; R-46
   * - OGP-04
     - Publicación con ``shared-ref: main`` no fijado
     - Inspeccionado; inferencia
     - Sí
     - NOT_APPLICABLE como mecanismo; conocimiento para NEED-10
     - NEED-10
   * - OGP-05
     - Node 20 declarado frente a Node 26 en CI: exigencia de la suite (``node:sqlite``), no de ejecución; escritorio Node 22
     - Inspeccionado
     - Sí
     - NOT_APPLICABLE (no se adopta versión)
     - —
   * - OGP-06
     - Escritorio: motores upstream como procesos con *pins* SHA-256 por plataforma, escalera de *backends*, límite de reinicios
     - Inspeccionado
     - Sí
     - EXTENDS_EXISTING
     - C13, C16, R-46; :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`
   * - OGP-07
     - iOS en Apple Silicon y Electron son modalidades con componentes distintos
     - Declarado (README), Inspeccionado (dependencias)
     - Sí
     - EXTENDS_EXISTING
     - NEED-08
   * - OGP-08
     - MODEL_ROUTING es propuesta; implementado: enrutamiento texto/imagen/vídeo con selección explícita, repetición determinista y clasificador opcional; ``orchestrateTurn`` no existe
     - Inspeccionado; Cubierto por pruebas
     - Sí
     - NOT_APPLICABLE (clasificador de intención); EXTENDS_EXISTING (repetición determinista)
     - UC-33 a UC-38; R-42
   * - OGP-09
     - Colocación por modalidad con verificación de equivalencia GPU frente a CPU (coseno ≥ 0,99)
     - Inspeccionado
     - Sí
     - EXTENDS_EXISTING
     - SUP-P10
   * - OGP-10
     - Estrategia de aceleración: ONNX Runtime e ``inference-router`` propuestos, no integrados; LiteRT y Kokoro en ANE sin respaldo en código
     - Inspeccionado
     - Sí
     - EXTENDS_EXISTING (evidencia de documento estratégico ≠ implementación)
     - R-39
   * - OGP-11
     - Diez capas de compatibilidad por combinación; HTP falla en calidad, LiteRT CPU en artefacto
     - Inspeccionado; DD
     - Sí
     - EXTENDS_EXISTING
     - SUP-P10, R-39; :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`
   * - OGP-12
     - Hexagon solo ``Q4_0``/``Q8_0``; K-quant en CPU sin aviso (política de la aplicación)
     - Declarado en código (política de la aplicación); dependiente de la revisión de llama.cpp. Antes: Inspeccionado (y AP en la 1.4.1); corregido por QA142-T-01 (§9)
     - No corrobora el *backend*
     - ALREADY_COVERED (sin corroborar en el *backend*; antes «corroborado»)
     - R-39
   * - OGP-13
     - ``libggml-htp`` compiladas en la CI de ``llama.rn-evergreen``; QNN sin procedencia ni licencia declaradas
     - Inspeccionado (``strings``); Restringido
     - Sí
     - NEW_CANDIDATE (riesgo de procedencia de binarios de proveedor)
     - R-37, R-46
   * - OGP-14
     - Salida incorrecta sin error en aceleradores (arquitecturas «gemma-style» en HTP, Wan en Hexagon)
     - Declarado; DD
     - Sí
     - EXTENDS_EXISTING
     - R-39, R-42
   * - OGP-15
     - ``HTP_DEVICES`` con ``CPU`` explícito y comprobación de aterrizaje en NPU
     - Inspeccionado
     - Sí
     - EXTENDS_EXISTING (registrar el *backend* efectivo, no el pedido)
     - SUP-P10
   * - OGP-16
     - Engine Pack: motor sin pesos, firmado, a prueba, re-verificado, con retorno; ``minLlamaBuild`` liga modelo y motor
     - Inspeccionado; Cubierto por pruebas
     - Sí
     - EXTENDS_EXISTING
     - C13, C15, NEED-03, NEED-10
   * - OGP-17
     - ARCHITECTURE y CODEBASE_GUIDE desactualizados respecto del código
     - Inspeccionado (recuento)
     - Sí
     - NOT_APPLICABLE como fuente de arquitectura vigente
     - —
   * - OGP-18
     - Criterio de cobertura por prueba de integración y registro de discrepancias prueba-dispositivo
     - Declarado (documentos de método)
     - Sí
     - EXTENDS_EXISTING
     - Criterio de cobertura (§98); modelo de verificación
   * - OGP-19
     - CI: preparación compartida, gates que no se ocultan, omisión por precondición distinguida
     - Inspeccionado
     - Sí
     - EXTENDS_EXISTING (alternativas para ``run_checks``; sin herramientas nuevas)
     - ``tools/verification``
   * - OGP-20
     - Prueba E2E entre productos contra el código real del otro producto, omitida en CI
     - Inspeccionado; inferencia
     - Sí
     - DEFERRED (Parte IX)
     - R-49
   * - OGP-21
     - Paquetes compartidos y escritorio con AGPL-3.0-only frente a OGAM MIT
     - Declarado (*lockfile*), Inspeccionado (escritorio)
     - Sí
     - CONFLICT con la disposición de reutilización anterior (abajo)
     - Inventario de referencias
   * - OGP-22
     - Térmico: 30-47 s por token y cierre en uso sostenido
     - DD
     - Corrobora
     - ALREADY_COVERED
     - R-43

**Cambio de disposición (OGP-21, §162).** *Disposición anterior* (inventario, 1.4.1): «Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING``». *Evidencia nueva*: los paquetes de los que depende toda construcción declaran AGPL-3.0-only (``package-lock.json:130-262``) y la aplicación de escritorio es AGPL-3.0 (``LICENSE``). *Fundamento*: la licencia MIT solo cubre el código del repositorio OGAM; los contratos compartidos que aquí se estudian (catálogo, política de *backend*, sincronización) residen en paquetes AGPL. *Impacto*: ninguno en la 1.4.2 (no se copia código); para etapas posteriores, cualquier reutilización de expresión debe distinguir el repositorio MIT de los paquetes y del escritorio AGPL. *Nueva disposición propuesta*: OGAM (repositorio) «Permisiva; ``EXTENDS_EXISTING``»; paquetes ``@offgrid/*`` y escritorio «Copyleft fuerte (AGPL-3.0): solo conocimiento conceptual; no se copia la expresión».

15. No aplicable a ehangor
--------------------------

- Clasificador de intención (heurístico o LLM) para decidir la actividad: en ehangor la actividad la elige el usuario (UC-33 a UC-38).
- Modelo de núcleo abierto con submódulo privado y sustitutos: es una decisión comercial de la referencia, no una necesidad de ehangor.
- Versiones de Node.js y React Native, sus parches (``patch-package``) y la bifurcación de llama.rn.
- Particiones de Jest, reciclaje de *workers*, cachés de ``node_modules``, dependency-cruiser y knip.
- Bundle JavaScript compilado y bibliotecas de proveedor versionadas en Git sin LFS.
- La estrategia de un enrutador local o remoto por modalidad como «activo duradero» del producto (``HARDWARE_ACCELERATION_STRATEGY.md``, verdad n.º 6): es una orientación de negocio de la referencia.

16. Investigación pendiente
---------------------------

- Contenido del paquete ``@ogai/llama.rn`` publicado en npm (``RNLlama.setEnginePackDir``, carga de ``libggml-htp``, selección de arquitectura ``vNN``): requiere obtener el paquete, no el repositorio privado.
- Repositorio ``llama.rn-evergreen``: existencia pública, commit de llama.cpp de las ``libggml-htp`` y licencia de los binarios.
- Versión y licencia de las bibliotecas QNN y procedencia de ``libstable_diffusion_core.so`` (posiblemente local-dream, que ``README.md:211`` acredita): no verificadas.
- Licencias de ``all-MiniLM-L6-v2-Q8_0.gguf`` y ``nsfw_384_xnnpack_fp32.pte`` (§139 de la instrucción, D141-06).
- Ejecución de las pruebas JUnit citadas: requiere el entorno Android y ``../shared``; no realizable sin el repositorio privado para la suite completa, aunque las pruebas JVM de ``litert`` y ``enginepack`` no lo importan (por comprobar).
- Corroboración dinámica de cualquier capa 9 o 10 de §8: solo con hardware Qualcomm y Apple disponibles y autorizados.
- Comprobación de si ``off-grid-ai/desktop`` y ``off-grid-ai/OGAD`` son el mismo repositorio (la API de GitHub no estaba disponible).
