.. _knowledge-base-research-speech-processing-analysis:

==================================================
Análisis del procesamiento de voz (ASR y TTS)
==================================================

:Responsabilidad: investigar de forma diferencial cómo las referencias reconocen y generan voz (Off Grid AI y SmolChat-Android, con Moonshine, whisper.cpp, sherpa-onnx y llama.cpp como upstream), separar el dictado y la voz conversacional de la transcripción y la voz persistentes que necesita ehangor, recuperar el experimento de whisper.cpp de la 1.4.1 y ampliarlo con una campaña comparativa aislada en CPU (inglés y español), y dejar la segmentación de contenido extenso, la aplicabilidad y las disposiciones con su evidencia. No selecciona modelos, motores ni runtimes, no fija umbrales, no diseña componentes y no cualifica ninguna combinación.
:Estado: investigación de la instrucción ehangor 1.4.2 (Parte VII, §37 a §43; Parte XV, §81 y §82; Parte XIX, §100 a §105), 2026-11-29. Todo lo que propone es **candidato**; ningún veredicto es ``QUALIFIED`` porque no hay criterios de aceptación aprobados (decisión D141-07 pendiente). Ampliado el mismo día en la ola 3 (§188 de la instrucción) con la ejecución de Qwen3-ASR 0.6B en CPU (§11.8).
:Fuentes: clones de Off Grid AI (OGAM y escritorio), SmolChat-Android, moonshine, whisper.cpp, sherpa-onnx y llama.cpp (identidades en el §2); fichas y árboles de Hugging Face consultados el 2026-11-29 (revisiones en el §2); paquetes de PyPI con su SHA-256; investigaciones previas que este documento no repite: :doc:`análisis de inferencia local </knowledge-base/research/on-device-inference-analysis>`, :doc:`análisis de aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, :doc:`análisis de cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>` y :doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`; evidencias :download:`whisper-cpp-cpu-transcription.json </quality/experiments/whisper-cpp-cpu-transcription.json>`, :download:`asr-cpu-comparison.json </quality/experiments/asr-cpu-comparison.json>` y :download:`qwen3-asr-cpu-transcription.json </quality/experiments/qwen3-asr-cpu-transcription.json>`.
:Reproducción: fijar cada clon en el commit del §2; los pesos se obtienen de las URL con revisión y se comprueban con el SHA-256 del JSON de la campaña; los guiones se ejecutaron fuera del repositorio (``/tmp/exp142/speech/scripts``, ruta de procedencia que el JSON registra con su SHA-256) y se conservan por contenido en ``.agents/workspace/asr-cpu-comparison/scripts/``. Las páginas y árboles de Hugging Face cambian: lo citado vale para la fecha de consulta y la revisión indicada.

Convenciones de evidencia (§16 de la instrucción): **D** declarado (documentación del proyecto); **I** inspeccionado (ruta, líneas, símbolo); **P** cubierto por pruebas identificadas y leídas, **no ejecutadas**; **E** ejecutado aquí; **V** evaluado contra un criterio explícito; **R** restringido (fuente no accesible o condicionada); **IN** inferencia del investigador; **PR** propuesta. Disposiciones del §162 y cobertura del §98 de la instrucción.

1. Propósito, método y relación con las autoridades
---------------------------------------------------

La 1.4.1 ya investigó los runtimes de voz (whisper.cpp, sherpa-onnx, omnivoice.cpp), los modelos de ASR y TTS y sus licencias (:doc:`análisis de inferencia local </knowledge-base/research/on-device-inference-analysis>`), las aplicaciones de referencia en superficie (:doc:`análisis de aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, donde Qwen3-ASR quedó ``DEFERRED``), la metodología de cualificación con un experimento de whisper.cpp (:doc:`análisis de cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §11) y VoiceBlueprintPro como referencia funcional (:doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`). Este documento aplica el método diferencial del §15 de la instrucción: cita lo ya establecido y solo amplía donde aporta evidencia nueva demostrable:

- el código real de ASR y TTS de OGAM (catálogo, Qwen3-ASR, *fallback*, carril nativo, motores TTS), que la 1.4.1 solo vio en superficie;
- SmolChat con Moonshine y la biblioteca moonshine, no adquirida en la 1.4.1;
- la reproducción de control del experimento de la 1.4.1 y una campaña comparativa nueva con modelos multilingües, Moonshine, Zipformer y Parakeet, en inglés y en español;
- la separación entre dictado y transcripción de contenido extenso con la evidencia de cada referencia.

No modifica autoridades compartidas: las filas de disposición, índice, inventario y riesgos se entregan como propuestas (§15).

2. Referencias e identidades
----------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Referencia
     - Identidad
     - Licencia
     - Uso aquí
   * - Off Grid AI (OGAM)
     - ``https://github.com/off-grid-ai/OGAM``, commit ``25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90`` (2026-11-28), ``/tmp/ref141/OGAM``
     - MIT (``LICENSE``) para el núcleo abierto
     - Lectura de código y pruebas; no se instalaron dependencias ni se ejecutaron pruebas
   * - Submódulo ``pro`` y monorepo ``shared`` de Off Grid AI
     - ``off-grid-ai/mobile-pro`` y ``off-grid-ai/shared``: privados (``git ls-remote`` pide credenciales; ``.github/actions/setup-mobile/action.yml``, líneas 95 a 120)
     - No determinable
     - **R**: contienen los motores TTS (``@offgrid/pro/audio/engine``) y el catálogo y la lógica de voz (``@offgrid/models``, ``@offgrid/speech``)
   * - Off Grid AI Desktop
     - ``https://github.com/off-grid-ai/desktop``, commit ``fe1b086f7cb9855928287dd056614c59d5c9537d``, ``/tmp/ref142/ogam-desktop`` (adquirido por otro responsable de la 1.4.2)
     - Ver su ``LICENSE``
     - Solo para comprobar que no contiene los paquetes compartidos (su ``packages/`` tiene únicamente ``clipboard``)
   * - SmolChat-Android
     - ``https://github.com/shubham0204/SmolChat-Android``, commit ``af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3``, ``/tmp/ref141/SmolChat-Android``
     - Apache-2.0
     - Lectura de ``AudioTranscriptionService.kt``, ``MyTranscriber.java``, ``ASRModels.kt`` y la gestión de modelos ASR
   * - moonshine
     - ``https://github.com/moonshine-ai/moonshine``, ``main``, commit ``d8d8fa29d05ca67441a7719e70099f9f48917a93`` (2026-11-05), árbol ``5263a2456cfdf9ffad930a552c5c018c10b9b48f``, clon ``--depth 1`` en ``/tmp/ref142/moonshine`` (275 MB)
     - Código MIT salvo ``core/third-party``; modelos MIT salvo los no *streaming* de idiomas distintos del inglés (Moonshine Community License, no comercial) y TTS/G2P con licencias propias (``LICENSE``, líneas 1 a 24)
     - Catálogo de modelos, metadatos de archivos, API C y Android, VAD; ejecución con el paquete ``moonshine-voice`` 0.1.6
   * - whisper.cpp
     - commit ``79b11911d9d38c4be2fc7dc8b4efeff3324c090f``; binario ``whisper-cli`` de la 1.4.1 (SHA-256 ``e0b71515…872b``, el mismo registrado entonces)
     - MIT
     - Control de reproducibilidad y modelos multilingües
   * - sherpa-onnx
     - código ``4ef1e51d7f177e426bf5e72243604b1249ec315c`` (``/tmp/ref141/sherpa-onnx``); ejecución con las ruedas ``sherpa-onnx`` 2.0.3 y ``sherpa-onnx-core`` 2.0.3 de PyPI
     - Apache-2.0
     - Zipformer, Parakeet y Moonshine v1 en ONNX
   * - llama.cpp
     - commit ``918fe468dbaae80bcdaf975c1b368023f2578ead`` (``/tmp/ref141/llama.cpp``, checkout parcial)
     - MIT
     - Soporte declarado de Qwen3-ASR (``docs/multimodal.md``, líneas 119 a 121) y endpoint de transcripción del servidor
   * - VoiceBlueprintPro
     - commit ``e9a2a637d8710dfa7106c988c50be9525ce6d768`` (``/tmp/VoiceBlueprintPro``)
     - AGPL-3.0-only
     - Referencia funcional principal (§43); se cita su análisis de la 1.4.1

**Pesos y datos adquiridos para la campaña** (fuera de Git, en ``/tmp/exp142/speech``, no conservados por ser de terceros; SHA-256 por archivo en el JSON; guiones y entradas propias en ``.agents/workspace/asr-cpu-comparison/``):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Artefacto
     - Origen y revisión
     - Tamaño
     - Licencia declarada
   * - ``ggml-tiny.bin``, ``ggml-base.bin``
     - ``huggingface.co/ggerganov/whisper.cpp`` revisión ``5359861c739e955e79d9a303bcbc70fb988958b1``; SHA-256 ``be07e048…6e1b21`` y ``60ed5bc3…ba2efe`` (igual al oid LFS)
     - 77 691 713 B y 147 951 465 B
     - MIT (ficha)
   * - ``ggml-tiny.en.bin``, ``ggml-base.en.bin``
     - Los de la 1.4.1 (misma revisión y SHA-256), reutilizados sin descargar
     - 77 704 715 B y 147 964 211 B
     - MIT (ficha)
   * - Moonshine ``tiny-en``, ``base-en`` (no *streaming*), ``tiny-streaming-en`` (``quantized_26_11_02``), ``tiny-streaming-es`` (``quantized_26_08_24``)
     - ``https://download.moonshine.ai/model/<modelo>/<directorio>/<archivo>``; tamaños iguales a los de ``core/moonshine-model-file-metadata.generated.cpp`` en ``d8d8fa2``; el directorio fechado es la revisión (``core/moonshine-model-catalog.cpp``, líneas 38 a 61)
     - 43,9 MB; 141,0 MB; 45,4 MB; 32,3 MB
     - MIT (todas: inglés y *streaming*)
   * - ``sherpa-onnx-moonshine-tiny-en-int8``
     - ``csukuangfj/…`` revisión ``bf2b762c076d8ea61e2af0b3851c9564fb77552e``
     - 123,5 MB (preproceso, codificador y dos decodificadores)
     - ``LICENSE`` MIT en el repositorio; ficha sin campo de licencia
   * - ``sherpa-onnx-zipformer-small-en-2023-06-26`` (int8)
     - ``csukuangfj/…`` revisión ``e8add5377a6cb7b629b5a0e08d6afe7a73442814``; modelo de ``Zengwei/icefall-asr-librispeech-zipformer-small-2023-05-16``
     - 27,6 MB
     - Apache-2.0 (ficha)
   * - ``sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8``
     - ``csukuangfj/…`` revisión ``ed5d745623472f97cfc2e6c2916ee248798fc5a8``
     - 670,5 MB
     - CC-BY-4.0 (ficha)
   * - MLS español, partición de prueba
     - ``facebook/multilingual_librispeech`` revisión ``2e83e61823b4c47dcbcb1980bb88601274127609``, ``spanish/test-00000-of-00001.parquet`` (SHA-256 ``ffc32cb4…c99f3``)
     - 157,8 MB
     - CC BY 4.0 (ficha)

Descargas totales: unos 1,35 GB (pesos 1,19 GB y datos 0,16 GB), dentro del presupuesto de 2 GB. Qwen3-ASR (1,02 GB en Q8_0) no cabía junto con las alternativas priorizadas (§11.6); se descargó y ejecutó después, en la ola 3, y sus pesos se borraron al terminar (§11.8).

3. ASR en Off Grid AI (§37 a §41)
---------------------------------

3.1 Organización del servicio
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Un único servicio, ``WhisperService`` (``src/services/whisperService.ts``), posee la transcripción local con dos motores: ``whisper.rn`` (``^0.7.4``, ``package.json``, línea 112) para los modelos GGML de Whisper y ``llama.rn`` (bifurcación ``@ogai/llama.rn@0.13.0-b12722``, línea 71) para Qwen3-ASR (I). Si hay un servidor remoto de transcripción activo, ``transcribeFile`` lo usa antes que el local (líneas 558 a 576), con un ``AbortController`` como cancelación (I).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto (§37)
     - Observación
     - Evidencia
   * - Carga
     - ``loadModel`` desvía a Qwen3-ASR si la ruta corresponde a sus archivos; si no, libera Qwen3-ASR u otro Whisper, espera una liberación en curso, valida el archivo y llama a ``initWhisper`` (líneas 165 a 197). La validación solo comprueba existencia y tamaño mínimo de 10 MiB porque ``initWithModelPath`` nativo llama a ``abort()`` con un archivo inválido y termina el proceso (líneas 155 a 163; ``whisperModelFiles.ts``, línea 18)
     - I
   * - Configuración de decodificación
     - Una política para micrófono y archivo: ``temperature`` 0, ``translate`` falso, ``beamSize`` 5 solo con un idioma no inglés fijado; sin *prompt* de ejemplo para no copiar texto en clips cortos (``whisperDecodeOptions.ts``, líneas 8 a 23)
     - I
   * - Transcripción de archivo
     - ``context.transcribe(path, …)`` con ``onProgress``; devuelve **solo texto** limpio, sin segmentos ni tiempos (líneas 586 a 619)
     - I
   * - Micrófono
     - ``RealtimeTranscriber`` con ``audioSliceSec`` 30 para la vista previa; el texto final sale de una **segunda pasada sobre la grabación completa**, porque el transcriptor en vivo descarta el fragmento que aún decodifica (líneas 367 a 399)
     - I
   * - Normalización de salida
     - ``cleanTranscription`` elimina todo lo que esté entre corchetes o paréntesis y devuelve vacío si no queda ninguna letra o número Unicode (``whisperModels.ts``, líneas 66 a 91). IN: también elimina texto legítimo entre paréntesis
     - I; IN
   * - Cancelación
     - Whisper: ``stopFn`` detiene y libera el transcriptor en vivo; la pasada final de archivo sigue (líneas 421 a 447). Doble parada evitada con «agarrar y vaciar» atómico (líneas 476 a 492). Qwen3-ASR: ``cancel`` solo descarta el resultado y suelta la grabación; **no detiene la inferencia nativa** (líneas 663 a 669 y 512 a 516; ``qwenAsrEngine.ts`` no llama a ningún método de parada)
     - I
   * - Liberación
     - ``unloadModel`` detiene la transcripción activa, espera su fin y libera ambos contextos dentro del carril nativo (líneas 219 a 251)
     - I
   * - Errores
     - Permiso de micrófono denegado: error explícito sin contarse como fallo (líneas 349 a 353); modelo no cargado: ``No Whisper model loaded``; Qwen3-ASR: ``audio projector did not load``
     - I
   * - Residencia
     - ``transcriptionResidentSizeMB``: tamaño de catálogo para Whisper (200 MB si se desconoce) y tamaño más 512 MB para Qwen3-ASR («KV cache and compute buffers», ``whisperModels.ts``, líneas 56 a 64)
     - I. La relación con el presupuesto de memoria la investiga el responsable de recursos de la 1.4.2
   * - Integridad de descargas
     - Whisper: URL ``resolve/main`` **sin revisión**, tamaño en MB redondeado, ``exactSize: false`` y sin SHA-256 (``whisperModels.ts``, línea 14; ``whisperModelDownloads.ts``, línea 27). Qwen3-ASR: tamaño exacto y SHA-256 del catálogo compartido (líneas 28 a 35)
     - I; amplía R-53

3.2 Catálogo Whisper (§38)
~~~~~~~~~~~~~~~~~~~~~~~~~~

El catálogo integrado tiene diez entradas, cuatro solo en inglés y seis multilingües (``whisperModels.ts``, líneas 16 a 29); el catálogo remoto añade ``large-v3-turbo-q5_0`` (``catalog/models.json``, líneas 738 a 746) (I). Contraste con los archivos de ``ggerganov/whisper.cpp`` en la revisión ``5359861c`` (árbol de la API de Hugging Face, 2026-11-29):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Variante (id OGAM)
     - Declarado en OGAM («MB»)
     - Archivo en la revisión (bytes; MiB)
     - Lectura
   * - ``tiny`` / ``tiny.en``
     - 75
     - 77 691 713; 74,1 / 77 704 715; 74,1
     - MiB redondeados
   * - ``base`` / ``base.en``
     - 142
     - 147 951 465; 141,1 / 147 964 211; 141,1
     - MiB redondeados
   * - ``small`` / ``small.en``
     - 466
     - 487 601 967; 465,0 / 487 614 201; 465,0
     - MiB redondeados
   * - ``medium`` / ``medium.en``
     - 1500
     - 1 533 763 059; 1462,7 / 1 533 774 781; 1462,7
     - No coincide con ninguna unidad exacta (1533,8 MB decimales)
   * - ``large-v3-turbo``
     - 1550
     - 1 624 555 275; 1549,3
     - MiB redondeados
   * - ``large-v3``
     - 2952
     - 3 095 033 483; 2951,7
     - MiB redondeados
   * - ``large-v3-turbo-q5_0`` (remoto)
     - 574
     - 574 041 195; 547,4
     - Bytes en millones (MB decimales), otra unidad que el resto

**Hallazgos (I y E):** la tabla del §38 de la instrucción es correcta como resumen del catálogo de OGAM, pero sus cifras mezclan unidades y no son universales: el mismo modelo pesa 75 MiB en GGML F16, 103,6 MB en ONNX int8 de sherpa-onnx y 151 MB en *safetensors* F32 (ya establecido en el :doc:`análisis de inferencia local </knowledge-base/research/on-device-inference-analysis>`). Los modelos del experimento de la 1.4.1 (``tiny.en`` y ``base.en``) son exactamente los archivos que OGAM descarga hoy (mismo SHA-256 que el oid LFS), pero OGAM no fija revisión: la misma URL podría servir otro archivo mañana y la aplicación no lo detectaría. La memoria en ejecución no es el tamaño del catálogo: ``base.en`` ocupa 141 MiB en disco y 367 MiB de RSS máximo en la CPU medida (§8).

3.3 Qwen3-ASR mediante llama.rn (§39)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Observación
     - Evidencia
   * - Modelo
     - ``ggml-org/Qwen3-ASR-0.6B-GGUF`` («The 1.7B build is Desktop's», ``qwenAsrModel.ts``, líneas 19 y 20); dos archivos con papel ``primary`` y ``mmproj`` (líneas 49 a 62). La prueba de integración nombra ``Qwen3-ASR-0.6B-Q8_0.gguf`` y ``mmproj-Qwen3-ASR-0.6B-Q8_0.gguf`` (``__tests__/integration/audio/qwen3AsrTranscription.rendered.test.tsx``, líneas 26 y 27)
     - I; P
   * - Artefactos publicados
     - Revisión ``b98bf4381df3b400b929dcaff0dc83b6dafe221b`` (2026-11-21, apache-2.0): Q8_0 804 749 536 B (SHA-256 ``05c9e10c…f090d``) y proyector Q8_0 214 392 544 B (``3b5e371a…fb16d``), 971,9 MiB juntos; BF16 1 509 343 456 B y proyector BF16 378 575 584 B
     - D (árbol HF)
   * - Catálogo, tamaños, SHA-256, idiomas y RAM mínima
     - Vienen de ``@offgrid/models`` y ``@offgrid/speech`` (``file:../shared/packages/*``, ``package.json``, líneas 44 a 55), del monorepo privado ``shared``. La prueba afirma «needs the 3 GB its catalog entry measured» (línea 107) y que la lista de idiomas incluye filipino y cantonés (líneas 188 a 211)
     - **R**; P
   * - Disponibilidad
     - Solo se ofrece si el motor existe en la plataforma, la compilación de llama.cpp lo carga, la RAM alcanza ``minRamGb`` y el guardián de memoria lo admite (``isQwenAsrOffered``, líneas 79 a 91)
     - I
   * - Procesamiento de audio y formato
     - Un turno de usuario con ``input_audio`` en formato ``wav`` y la ruta del archivo; el proyector es el ``qwen3a`` de mtmd (``qwenAsrEngine.ts``, líneas 1 a 7 y 66 a 71). El archivo es la grabación del micrófono; no hay extracción desde vídeo
     - I
   * - Contexto y salida
     - ``ASR_CONTEXT_TOKENS = 4096`` y ``ASR_MAX_TRANSCRIPT_TOKENS = 1024`` (líneas 15 y 16), ``temperature`` 0 (línea 72). Comentario: «Room for a few minutes of audio (the encoder emits about 13 tokens a second)» (línea 14)
     - I (verificado)
   * - Aceleración
     - iOS: ``n_gpu_layers`` 99 (Metal) y proyector con GPU; Android: ``n_gpu_layers`` 0 y ``devices: ['CPU']`` (líneas 48 a 54)
     - I (verificado); la aceleración efectiva no se observó
   * - Idioma
     - Sin idioma: el modelo escribe ``language <Nombre><asr_text><texto>``; con idioma fijado se precarga ``language <Nombre><asr_text>`` en el turno del asistente (líneas 74 a 84); ``parseQwenAsrText`` se queda con lo que sigue a ``<asr_text>`` (líneas 27 a 32)
     - I; P (líneas 164 a 211 de la prueba)
   * - Liberación
     - ``release`` vacía la referencia antes de liberar y registra el error sin propagarlo (líneas 92 a 101); una carga previa siempre libera primero (línea 42)
     - I
   * - Segmentación y marcas temporales
     - **No hay**: una llamada por archivo, sin troceo, sin tiempos, resultado de texto único
     - I (ausencia en ``qwenAsrEngine.ts`` y en ``transcribeWithAsr``)
   * - Soporte upstream
     - llama.cpp declara Qwen3-ASR 0.6B y 1.7B (``docs/multimodal.md``, líneas 119 a 121), tiene el tipo de proyector ``QWEN3A`` (``gguf-py/gguf/constants.py``, línea 7652) y un endpoint ``/v1/audio/transcriptions`` en el servidor (``tools/server/server.cpp``, líneas 190 y 191) que trata el prefijo ``language XXX`` como razonamiento (``server-task.cpp``, línea 1330)
     - D; I

**Interpretación (IN):** con unos 13 tokens de audio por segundo, (4096 − 1024) / 13 ≈ 236 s es la cota teórica de audio por llamada, antes de contar el *prompt*; 1024 tokens de salida acotan además el texto (unas 700 a 800 palabras en inglés, según el tokenizador). La configuración está pensada para notas de voz; **no** demuestra la capacidad de transcribir archivos de varias horas, ni siquiera de varios minutos sin troceo externo (riesgo R-45). Que Android use CPU es una decisión de esta integración, no un límite del runtime.

**Verificación por ejecución (E, §11.8):** con la llamada de OGAM emulada sobre llama.cpp en CPU, el codificador produjo unos 13 tokens por segundo de audio (1084 tokens de *prompt* para 82,3 s; 4040 para 309,8 s), como dice el comentario. La cota no se manifiesta como rechazo: un *prompt* de 4040 tokens se admite en el contexto de 4096 y la generación se detiene por falta de contexto a los 56 tokens, con ``truncated`` verdadero, respuesta HTTP 200 y sin error; los 1024 tokens de salida son un máximo, no una reserva. El texto devuelto cubre solo el comienzo del audio. Con llama.rn no se ejecutó: que se comporte igual es inferencia.

3.4 *Fallback* de Qwen3-ASR a Whisper (§40)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Observación
     - Evidencia
   * - Causa
     - **Cualquier** excepción de ``asrEngine.transcribe`` (líneas 713 a 718); la causa va solo al registro
     - I
   * - Modelo solicitado frente a usado
     - Solicitado: Qwen3-ASR 0.6B. Usado: el Whisper **descargado más pequeño** compatible con el idioma (``.en`` solo si el idioma es ``en``; con detección automática se excluyen los ``.en``) (líneas 733 a 740)
     - I
   * - Configuración
     - Se libera Qwen3-ASR, se carga el Whisper elegido y se transcribe con la política de decodificación de Whisper (líneas 721 a 726); el Whisper queda cargado
     - I
   * - Estado del resultado
     - El resultado público es una cadena (``transcribeFile``) o un evento con texto; **no registra qué modelo lo produjo** ni que hubo sustitución. Sin texto y sin sustituto, el archivo se trata como fallo, no como silencio (líneas 593 a 597)
     - I
   * - Comunicación al usuario
     - Una línea en el compositor: «Qwen3-ASR couldn't transcribe that, so Whisper did.» o «…Try again, or download a Whisper model.» (líneas 41 a 43 y 703 a 711)
     - I; P (líneas 213 a 248 de la prueba)
   * - Criterio de sustitución
     - Tamaño mínimo; no calidad, no idioma más allá de ``.en``, no consentimiento
     - I. IN: degradación probable de calidad, no medida
   * - Preservación de información
     - La grabación se conserva para el reintento interno; el texto de Qwen3-ASR fallido no existe; no hay registro persistente de la sustitución
     - I
   * - Pruebas
     - Dos casos con dobles de ``llama.rn`` y ``whisper.rn`` que afirman el texto del aviso y el texto en el compositor. Dependen de ``@offgrid/models`` (privado): no ejecutables aquí
     - P; R

**Taxonomía propuesta para ehangor (PR).** OGAM mezcla en una sola operación dos sustituciones que tienen consecuencias distintas:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Tipo
     - Qué cambia
     - Consecuencia sobre el resultado
     - Lo que exige no degradar en silencio
   * - *Backend fallback*
     - Dispositivo de ejecución del mismo runtime (Metal → CPU, Vulkan → CPU)
     - Mismo modelo y pesos: el texto debería ser equivalente; cambian tiempo y memoria (no siempre idéntico: los núcleos difieren en precisión)
     - Registrar el backend efectivo
   * - *Runtime fallback*
     - Otro runtime con el **mismo** modelo en otro formato (whisper.cpp → sherpa-onnx Whisper)
     - Cambian conversión, cuantización y decodificación: el texto puede cambiar
     - Registrar runtime y artefacto efectivos; avisar si la calidad no está cualificada
   * - *Model fallback*
     - Otro modelo o familia (Qwen3-ASR → Whisper tiny)
     - Cambian calidad, idiomas, tiempos y licencia
     - Registrar modelo pedido y usado en el resultado, avisar, permitir rehacer con el modelo pedido
   * - *Execution Target fallback*
     - Otro destino (equipo vinculado, servidor remoto → local)
     - Cambian privacidad, transferencia de datos y recursos
     - Consentimiento previo (R-49) y registro del destino

El *fallback* de OGAM es *model fallback* y *runtime fallback* a la vez (llama.rn → whisper.rn); su aviso de una línea es comunicación, no procedencia: el texto resultante no lleva el modelo usado. En ehangor, donde la transcripción es un producto persistente (NEED-05), el modelo efectivo debería ser un atributo del resultado (IN; relación con :ref:`DC-21 <analysis-domain-model>` y con la cualificación por Q de la :doc:`metodología de cualificación </knowledge-base/research/inference-qualification-analysis>`).

3.5 Carril nativo y seguridad de contextos (§41)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``nativeLane`` es una cadena de promesas: ``enterNativeLane`` espera al trabajo anterior y devuelve la función que libera el carril (líneas 110 a 118). Lo toman la sesión en vivo con su pasada final (líneas 332 a 341), la transcripción de archivo (líneas 577 a 582), la pasada de Qwen3-ASR (líneas 675 a 687) y la liberación (líneas 236 a 249). El comentario documenta los fallos que motivaron el mecanismo: en iOS, un trabajo de archivo que terminaba limpiaba el trabajo que leía la retrollamada de audio (SIGSEGV en ``AudioInputCallback``); en Android, una liberación libraba los pesos que aún leía un codificador (SIGSEGV en ``wsp_ggml_vec_dot_f16``) (líneas 63 a 70) (I). Pruebas: «releases the context only after a running file transcription has finished» y «starts the next live session only after the previous one has finished its file pass» (``__tests__/unit/services/whisperService.test.ts``, líneas 675 a 753), con aserciones sobre el orden de eventos ``transcribed`` → ``release`` (P).

**Suficiencia (IN):** el carril serializa transcripción y liberación de **este** servicio; ``loadModel`` no entra en el carril (solo espera la liberación en curso), y el carril no coordina con los contextos de ``llama.rn`` de TTS (OuteTTS) ni del LLM, que tienen sus propios ciclos de vida. Es una exclusión de operaciones nativas incompatibles sobre un contexto, no una cola de trabajos ni un control de memoria: confirma lo establecido en la 1.4.1 («las referencias serializan el acceso a un contexto con un único hilo o despachador … restricción del contexto nativo, no una política de colas»). El estudio de Native Lane respecto del Model Residency corresponde al responsable de recursos de la 1.4.2.

3.6 Pruebas de ASR identificadas
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Leídas, no ejecutadas: no se instalaron dependencias y las suites de audio exigen ``pro`` y ``shared`` (``jest.config.js``, líneas 4 a 31). Aparte de las citadas: ``sttResidency.test.ts``, ``whisperRealtimeBlockedRecovers.redflow.test.tsx``, ``micDoubleTapRaceCollision.rendered.redflow.test.tsx``, ``whisperDeleteCancelsOther.redflow.test.ts`` y ``cleanTranscription.test.ts`` (rutas bajo ``__tests__/``). Todas usan dobles en el límite nativo: demuestran la lógica de orquestación, no la transcripción, ni la calidad, ni la ausencia de fallos nativos (VE4).

4. TTS en Off Grid AI (§42)
---------------------------

``docs/TTS_ENGINE_INTERFACE.md`` describe una interfaz enchufable en ``src/engine/`` con registro, activación, ``initialize``, ``speak``, ``stop``/``pause``/``resume``, ``release`` y ``destroy``, eventos tipados y tres motores (líneas 9 a 29, 33 a 55 y 81 a 87) (D). **Ese directorio no existe en el repositorio público** en ``25ed01f``: la implementación vive en el submódulo privado ``pro`` (alias ``@offgrid/pro/*`` → ``./pro/*``, ``tsconfig.json``, línea 7); ``src/services/index.ts``, línea 9, todavía cita ``src/engine/tts/engines/outetts/`` (contradicción documental, I). Lo único verificable son las pruebas públicas que importan ``@offgrid/pro/audio/engine/…`` (P, no ejecutables sin ``pro``):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Motor
     - Declarado (tabla del documento)
     - Afirmado por las pruebas públicas
     - Lectura
   * - Kokoro (``kokoro``)
     - 82 MB, *streaming*, sin clonación, «Production»
     - Puente React que monta el *hook* de ``react-native-executorch`` (``^0.11.1``); voz por omisión ``af_heart``; voz desconocida rechazada; reintento ante un flujo ocupado (código 104); ``generateAndSave`` **falso** (``KokoroEngine.extra.test.ts``, líneas 230 a 250 y 428 a 430); compuerta de versión del sistema en Android e iOS (líneas 196 a 222). En CPU con ExecuTorch en ambas plataformas (``src/services/modalityPlacement.ts``, línea 86)
     - Voz inmediata; no produce archivo persistente
   * - OuteTTS 0.3 (``outetts``)
     - 530 MB, sin *streaming*, clonación, «Production»
     - Contexto y vocoder en ``llama.rn``; una sola voz (``en-male-1``) pese a ``voiceCloning: true``; ``n_predict`` 1200; texto truncado a **300 caracteres**; ``generateAndSave`` escribe PCM y devuelve duración y forma de onda; ``stop`` durante la generación aborta la reproducción; una llamada nueva reemplaza a la anterior (``OuteTTSEngine.test.ts``, líneas 179 a 200, 340 a 365, 366 a 386, 418 a 437 y 490 a 510)
     - Archivo posible, pero de frases cortas; sin texto largo
   * - Qwen3-TTS 0.6B (``qwen3-tts``)
     - ~650 MB, clonación, «Stub (not registered)»
     - ``peakRamMB`` 600; descarga y estado de activos implementados; ``speak`` y ``generateAndSave`` **rechazan** «not yet implemented» (``Qwen3TTSEngine.test.ts``, líneas 57 a 69 y 445 a 455)
     - Sin inferencia: no es un motor

Registro, carga, pausa y liberación: ``EngineRegistry`` libera el motor anterior al activar otro (``__tests__/pro/audio/EngineRegistry.test.ts``, aserciones de orden ``stop`` antes de ``release``) (P). Idiomas: no consta en las pruebas públicas más que la voz inglesa por omisión de Kokoro y OuteTTS y una «single default multilingual voice» en Qwen3-TTS (línea 427) (P). Licencias de pesos: Kokoro apache-2.0 (ya establecido en la 1.4.1); OuteTTS y Qwen3-TTS no verificadas aquí (UNVERIFIED). **Ningún motor se declara cualificado por su estado «Production»**: el estado es documental y la implementación no es inspeccionable (R).

5. Voz conversacional frente a audio persistente (§43)
------------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Actividad (§43)
     - Resultado
     - Mecanismo de OGAM aplicable
     - Referencia funcional (VoiceBlueprintPro)
     - Lectura para ehangor
   * - Leer una respuesta
     - Audio inmediato
     - Kokoro con *streaming* de fragmentos PCM; un único dueño de la sesión de audio (``audioSessionManager``) para no silenciar el TTS tras el dictado (``whisperService.ts``, líneas 279 a 288 y 497 a 501)
     - No es su foco
     - NOT_APPLICABLE como capacidad propia (ehangor no es una aplicación de chat, §4 de la instrucción); la lección sobre el dueño único del recurso de audio es conocimiento general
   * - Narrar un documento
     - Archivo o secuencia de audio
     - Ninguno suficiente: Kokoro no guarda; OuteTTS guarda, pero trunca a 300 caracteres
     - Texto largo dividido por frases y unido con fundido (``backend/services/chunked_tts.py``)
     - Requiere segmentación del texto y ensamblado persistente (UC-37)
   * - Generar voz desde una traducción
     - Producto de información persistente
     - Ninguno: sin relación entre audio, texto y traducción de origen
     - Una síntesis por segmento; huellas por segmento y por idioma
     - UC-37 y UC-38; el audio debe conservar su relación con el segmento y la traducción (DC-26, NEED-05)
   * - Generar una pista traducida
     - Audio relacionado con el medio
     - Ninguno
     - Pistas WAV/MP3 por idioma y «stems» (``dub_export.py``)
     - UC-38 y NEED-13
   * - Doblar una conferencia
     - Audio sincronizado y organizado
     - Ninguno
     - Flujo de doblaje con separación, clonación por hablante y ajuste de duración
     - UC-38; R-47
   * - Regenerar un segmento
     - Sustitución selectiva
     - Ninguno (``generateAndSave`` reemplaza por mensaje)
     - Regeneración incremental por huella (``backend/services/incremental.py``, línea 23; ``plan_incremental``, línea 152)
     - Ya cubierto como referencia en el análisis de VoiceBlueprintPro, §7.1

**Conclusión (IN):** los mecanismos de voz de OGAM resuelven la voz **conversacional** (respuestas leídas, dictado corto) y su seguridad de ciclo de vida; ninguno resuelve el audio **persistente** que piden UC-37 y UC-38. VoiceBlueprintPro sigue siendo la referencia funcional principal para narración, voz desde traducción, pista traducida, doblaje y regeneración.

6. SmolChat y Moonshine (§81)
-----------------------------

6.1 SmolChat-Android
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Observación
     - Evidencia
   * - Dependencia
     - ``ai.moonshine:moonshine-voice`` 0.0.56 (``gradle/libs.versions.toml``, líneas 19 y 50; ``app/build.gradle.kts``, líneas 138 y 139). La biblioteca actual es 0.1.6 (``language-bindings/python/pyproject.toml``, línea 7, en ``d8d8fa2``): lo inspeccionado en moonshine es de una versión posterior a la que usa SmolChat
     - I
   * - Modelos
     - Tres: ``tiny-en``, ``base-en`` y ``base-zh`` (no hay ``base`` en español), en ZIP desde ``huggingface.co/shubhxm0204/moonshine-asr-models/resolve/main`` sin revisión; arquitectura ``TINY`` o ``BASE`` (``ui/screens/manage_asr/ASRModels.kt``, líneas 3 a 37)
     - I
   * - Integridad y desempaquetado
     - Sin SHA-256; el ZIP se extrae con ``Paths.get(destDir, zipEntry.name)`` sin validar la ruta de la entrada y luego se borra (``ManageASRViewModel.kt``, líneas 143 a 163). IN: expuesto a *zip slip* si el ZIP fuera hostil; una entrada ``__MACOSX`` provoca ``continue`` sin avanzar a la siguiente entrada (líneas 152 a 154): bucle sin fin con un ZIP creado en macOS que contenga esa carpeta (código Inspeccionado en ``af1ad0a``; efecto inferido, no ejecutado; QA142-T-09). Ya registrado en la :doc:`adquisición de artefactos de modelo </knowledge-base/research/model-artifact-acquisition-analysis>`, §6.3
     - I; IN
   * - Captura y eventos
     - ``MyTranscriber`` extiende ``Transcriber``: cuando hay modelo y permiso arranca un hilo ``MicCaptureProcessor`` y un bucle que añade audio a un flujo a 16 kHz (``llm/speech2text/MyTranscriber.java``, líneas 20 a 112). ``AudioTranscriptionService`` solo escucha ``LineCompleted`` y entrega el texto al hilo principal (``AudioTranscriptionService.kt``, líneas 44 a 51)
     - I
   * - Ciclo de vida
     - ``stop`` solo cambia una bandera: el hilo de captura no se interrumpe y el bucle sigue consumiendo audio del micrófono, descartándolo (``MyTranscriber.java``, líneas 79 a 109). Cada ``startTranscription`` añade otro *listener* sin quitar el anterior (``AudioTranscriptionService.kt``, línea 44). Cambiar de modelo vuelve a cargar, pero la señal de carga ya está completa y el flujo se creó una vez. IN: micrófono abierto tras «parar», textos duplicados tras varias sesiones y flujo ligado al primer modelo; no ejecutado
     - I; IN
   * - Alcance
     - Dictado al compositor del chat. Sin archivos, sin tiempos, sin segmentos persistentes, sin exportación
     - I

6.2 Biblioteca moonshine
~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Observación
     - Evidencia
   * - Variantes
     - Arquitecturas ``TINY``, ``BASE`` (no *streaming*), ``TINY_STREAMING``, ``BASE_STREAMING``, ``SMALL_STREAMING``, ``MEDIUM_STREAMING`` (``moonshine_api.py`` de la rueda 0.1.6, ``ModelArch``). Idiomas del catálogo: inglés (tiny, base, tiny/small/medium *streaming*), español (base no *streaming*, tiny y small *streaming*), alemán, japonés, coreano, vietnamita, ucraniano, chino, árabe y tagalo (``core/moonshine-model-catalog.cpp``, líneas 100 a 240)
     - I
   * - Formato y revisión
     - ONNX Runtime en formato ``.ort`` cuantizado; los *streaming* tienen ocho archivos (adaptador, ``cross_kv``, decodificador, codificador, *frontend*, configuración y tokenizador) y los no *streaming* tres (líneas 290 a 315). La revisión es el directorio fechado de la CDN (``quantized_26_11_02`` para inglés *streaming*, ``quantized_26_08_24`` para español) y la integridad se comprueba con tamaño y CRC32C de un archivo generado de 146 entradas (``moonshine-model-file-metadata.generated.cpp``, líneas 1 a 28)
     - I
   * - Tamaños (sin decodificador con atención)
     - tiny-en 43,9 MB; base-en 141,0 MB; tiny-streaming-en 45,4 MB; tiny-streaming-es 32,3 MB; base-es 64,8 MB
     - I (metadatos); E (descargas coincidentes)
   * - Licencias
     - Código MIT; modelos MIT por omisión. No comerciales (Moonshine Community License): los no *streaming* de árabe, japonés, coreano, mandarín, **español base**, ucraniano y vietnamita (``LICENSE``, líneas 1 a 24). TTS y G2P: licencias propias
     - D (licencia del repositorio)
   * - Capacidades
     - VAD Silero integrada que trocea el archivo en líneas (umbral 0,5, ventana 0,5 s, segmento máximo 15 s; ``core/transcriber.h``, líneas 183 a 188; ``transcriber.cpp``, líneas 654 a 677); tiempos por línea y por palabra (solo inglés publica el decodificador con atención: ``moonshine-model-catalog.cpp``, líneas 290 a 296); diarización opcional (``identify_speakers``); límite de 6,5 tokens por segundo contra alucinaciones (``transcriber.h``, línea 188); sesgo de términos y contexto (``moonshine-c-api.cpp``, líneas 152 a 158)
     - I
   * - Calidad declarada
     - «Small and tiny streaming measure 4.9 and 6.2 WER across FLEURS and MLS on a seeded 400-clip sample» para español (``moonshine-model-catalog.cpp``, líneas 120 a 123); inglés tiny *streaming* 15,5 WER en Common Voice y FLEURS (líneas 106 a 110)
     - D; no contrastado salvo lo medido en el §11
   * - Android
     - ``MicCaptureProcessor`` graba con ``AudioRecord`` hasta que el hilo se interrumpe y solo entonces llama a ``stop`` y ``release`` (``language-bindings/android/java/main/java/ai/moonshine/voice/MicCaptureProcessor.java``, líneas 46 a 87)
     - I (en ``d8d8fa2``, no en 0.0.56)

7. Dictado frente a transcripción multimedia (§82)
--------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Responsabilidad
     - OGAM
     - SmolChat
     - Biblioteca moonshine
     - whisper.cpp
     - sherpa-onnx
     - VoiceBlueprintPro (1.4.1)
   * - Captura de micrófono y dictado
     - Sí
     - Sí
     - Sí
     - Ejemplo ``stream``
     - Sí (ejemplos con micrófono)
     - Sí
   * - Reconocimiento en vivo o por flujo
     - Vista previa por fragmentos de 30 s; final por segunda pasada
     - Líneas completadas
     - Sí (modelos *streaming*)
     - Por ventana
     - Sí (*online*)
     - Fragmentos de 30 s
   * - Archivo
     - Solo grabaciones propias; también Qwen3-ASR
     - No
     - Sí (``transcribe_without_streaming``)
     - Sí
     - Sí
     - Sí
   * - Contenido extenso
     - No demostrado (Qwen3-ASR acotado por contexto, §3.3; E: 310 s enteros se truncan sin error, §11.8)
     - No
     - VAD con segmentos ≤ 15 s; E en 82 s
     - Ventanas de 30 s y VAD opcional; E en 82 s
     - VAD + reconocedor *offline* (``generate-subtitles.py``); E en 82 s
     - Sí, con recuperación parcial
   * - Marcas temporales
     - No expuestas
     - No
     - Por línea y por palabra (inglés)
     - Por segmento y por token
     - Por token (transductores)
     - Por segmento y palabra
   * - Segmentación
     - No
     - Por línea del motor
     - VAD
     - Por ventana y ``max_len``
     - VAD
     - Propia y por escena
   * - Hablantes
     - No
     - No
     - Diarización opcional
     - ``tinydiarize`` experimental
     - Diarización (pyannote)
     - pyannote o heurística
   * - Recuperación
     - No
     - No
     - No
     - No
     - No
     - Parcial (transcripción confirmada)
   * - Exportación
     - No
     - No
     - No
     - TXT, SRT, VTT, JSON
     - SRT en el ejemplo
     - Sí

Evidencia: §3, §6 y las celdas de whisper.cpp, sherpa-onnx y VoiceBlueprintPro proceden del :doc:`análisis de inferencia local </knowledge-base/research/on-device-inference-analysis>` y del :doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §4 (I/OC allí); «E en 82 s» remite a la campaña del §11. **No se atribuye a Moonshine ni a SmolChat transcripción multimedia completa:** SmolChat solo dicta; la biblioteca moonshine sí transcribe archivos con VAD y tiempos, pero la extracción del audio de un medio, la recuperación, la exportación y la relación con el medio quedan fuera de ella. Las alternativas upstream que cubren más responsabilidades son whisper.cpp (exportación de subtítulos, tiempos) y sherpa-onnx (VAD, diarización, subtítulos de ejemplo); ninguna cubre recuperación ni relación persistente con el medio, que son responsabilidad del producto (UC-33, NEED-02).

8. Experimento recuperado de la 1.4.1 (§100)
--------------------------------------------

El experimento está documentado íntegramente en el :ref:`análisis de cualificación, §11 <knowledge-base-research-inference-qualification-analysis-11-experimento-transcripcion-con-whispercpp-en-cpu>` y su JSON; aquí solo se recupera lo que pide el §100 y se comprueba la reproducibilidad:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Valor recuperado (fuente: ``whisper-cpp-cpu-transcription.json``)
   * - Hardware y CPU
     - Máquina virtual x86_64, 2 vCPU «Intel(R) Xeon(R) Processor @ 2.10GHz» (``lscpu`` de la 1.4.2; el JSON registra ``cpu_count`` 2 y ``system_info`` con AVX2, AVX-512, AVX-VNNI y AMX_INT8)
   * - Memoria
     - No registrada en el JSON de la 1.4.1; 8 023 MiB totales en la máquina de la 1.4.2 (``free -m``), sin intercambio
   * - Sistema operativo
     - ``Linux-6.18.44-fc-v880-x86_64-with-glibc2.39`` (Ubuntu 24.04.5 LTS)
   * - Runtime, revisión y *flags*
     - whisper.cpp ``79b11911…``, ``Release``, ``GGML_NATIVE=ON`` (binario atado a las extensiones de esta CPU), ``BUILD_SHARED_LIBS=OFF``, gcc 13.3.0, cmake 3.28.3; binario SHA-256 ``e0b71515…872b``. El JSON de la 1.4.1 dice «enlazado estático»; el responsable de cualificación de la 1.4.2 comprobó con ``file`` y ``ldd`` que es un PIE dinámico (``libgomp``, ``libstdc++``, ``libc``…) con whisper y ggml estáticos, y corrige esa descripción en su autoridad
   * - Modelos y hashes
     - ``ggml-tiny.en.bin`` ``921e4cf8…920b1f`` y ``ggml-base.en.bin`` ``a03779c8…6c6d002`` (revisión ``5359861c``)
   * - Corpus y duración
     - Diez enunciados de LibriSpeech dev-clean, hablante 1272, concatenados sin silencios: 82,335 s, 188 palabras de referencia, SHA-256 ``052852e6…9bcae9``
   * - Configuración
     - ``-l en -t 2``, haz 5, *best-of* 5, *flash attention* por omisión
   * - Repeticiones
     - 3 por modelo, cada una en un proceso nuevo, más 3 sondas de cancelación (SIGINT a los 3 s)
   * - Normalización
     - Minúsculas; guion → espacio; se conservan ``a-z``, ``0-9``, apóstrofo y espacio; sin expansión de números
   * - WER y CER
     - Distancia de Levenshtein por palabras con retroceso para S/D/I; CER sobre las palabras normalizadas unidas por espacios
   * - RSS
     - ``ru_maxrss`` de ``os.wait4`` del proceso hijo
   * - RTF
     - ``rtf_processing`` = (tiempo total − carga) / duración; ``rtf_wall`` = tiempo de pared / duración

**Reproducción de control (E).** Justificación: no repetir por repetir (§100), sino comprobar que las condiciones son reproducibles antes de comparar alternativas en la misma sesión. Con el mismo binario, los mismos modelos y el mismo flujo, la campaña del §11 obtiene exactamente el mismo WER (0,117 y 0,112), CER, recuentos de sustituciones, omisiones e inserciones y número de segmentos que la 1.4.1, con un RSS máximo que difiere en menos de 0,5 MiB (§11.3). El tiempo no se pudo comparar: la máquina estaba compartida y contendida (§11.2). La recuperación de condiciones es completa salvo la memoria total de la 1.4.1, que no se registró.

9. Interpretación diferencial (§101)
------------------------------------

El responsable de cualificación de la 1.4.2 analiza estadísticamente las transcripciones conservadas de la 1.4.1 (prueba pareada de las palabras discordantes y bandas de confianza) en el :doc:`análisis de cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`; aquí no se repite ese análisis, se añade lo que la campaña del §11 permite ver sobre las preguntas del §101:

- **Variabilidad entre repeticiones.** Nula en el texto: las tres repeticiones de cada combinación dieron la misma transcripción (mismo SHA-256) en las 23 combinaciones de ASR ejecutadas, también en la reproducción de la 1.4.1. La variabilidad relevante no es la del proceso sino la del **corpus**.
- **Tamaño y contenido del corpus.** Con 188 palabras, un error es 0,53 puntos de WER: la diferencia entre ``tiny.en`` (22 errores) y ``base.en`` (21) es **una palabra**. En español, el mismo ``ggml-base.bin`` pasa de 0,233 en el corpus corto (poesía de Unamuno, prosa de Cervantes, 4 hablantes, 219 palabras) a 0,073 en el largo (dos novelas del XIX, 2 hablantes, 736 palabras): el contenido mueve el WER tres veces más que cambiar de modelo.
- **Hablantes, ruido, terminología.** Todo el material es lectura limpia de audiolibros; no hay ruido, ni habla espontánea, ni terminología técnica: nada de esto permite extrapolar a conferencias (§12).
- **Inglés frente a multilingüe.** En el corpus inglés, los modelos solo ingleses ganan a sus pares multilingües (``tiny.en`` 0,117 frente a ``tiny`` 0,128; ``base.en`` 0,112 frente a ``base`` 0,138), y el ``base`` multilingüe queda **por detrás** del ``tiny`` multilingüe; las diferencias son de 2 a 5 palabras sobre 188. Un modelo ``.en`` no transcribe español, así que para ehangor la comparación pertinente no es «tiny frente a base» sino «una familia multilingüe frente a modelos por idioma».
- **Recursos.** ``base.en`` pide 1,45 veces la memoria y casi el doble de CPU que ``tiny.en`` para una palabra menos de error: en estas condiciones la mejora no justifica el coste, y nada indica que ``tiny.en`` sea mejor en general.

**Conclusión (IN):** las cifras de la 1.4.1 son reproducibles, pero su diferencia no es interpretable como superioridad de un modelo; cualquier comparación futura necesita un corpus por actividad (D141-07) con suficientes palabras y hablantes para que la diferencia que importe supere el ruido de muestreo.

10. Alternativas ASR (§102)
---------------------------

Cada alternativa es una combinación concreta (modelo exacto, revisión, formato, runtime); la familia sola no determina tamaño, licencia ni calidad (ya establecido en la 1.4.1). La columna «Campaña» remite al §11; «no» significa que no se ejecutó y por qué.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Alternativa
     - Modelo, revisión y formato
     - Idioma
     - Tamaño
     - Runtime y backend
     - Licencia
     - Tiempos, segmentación, flujo, archivos largos
     - Campaña
   * - Whisper tiny / base (multilingüe)
     - ``ggml-tiny.bin`` / ``ggml-base.bin`` F16, ``ggerganov/whisper.cpp`` ``5359861c``
     - 99 idiomas (declarado)
     - 74,1 / 141,1 MiB
     - whisper.cpp ``79b11911`` CPU (AVX-512 en esta máquina)
     - MIT
     - Segmento y token; ventana de 30 s; VAD opcional; flujo por ventana; archivo largo por ventanas internas
     - Sí (inglés y español, corto y largo)
   * - Whisper tiny.en / base.en
     - ``ggml-tiny.en.bin`` / ``ggml-base.en.bin`` F16, misma revisión
     - Inglés
     - 74,1 / 141,1 MiB
     - whisper.cpp CPU
     - MIT
     - Igual que el anterior
     - Sí (control de la 1.4.1)
   * - Whisper small y large-v3-turbo-q5_0 (justificación: catálogo de OGAM y mejor cobertura multilingüe declarada)
     - ``ggml-small.bin`` F16; ``ggml-large-v3-turbo-q5_0.bin``, misma revisión
     - 99 idiomas
     - 465,0 / 547,4 MiB
     - whisper.cpp
     - MIT
     - Igual
     - No: fuera de las prioridades y del presupuesto junto con las demás; candidatas para una campaña con corpus técnico
   * - Moonshine tiny-en / base-en (no *streaming*)
     - ``.ort`` cuantizados de ``download.moonshine.ai/model/{tiny,base}-en/quantized/…``; integridad por tamaño y CRC32C del catálogo de ``d8d8fa2``
     - Inglés
     - 43,9 / 141,0 MB
     - ``libmoonshine`` (ONNX Runtime incluido en la rueda 0.1.6) CPU
     - MIT
     - Línea (VAD interna, ≤ 15 s) y palabra; archivo con ``transcribe_without_streaming``
     - Sí (inglés)
   * - Moonshine tiny-streaming-en / tiny-streaming-es
     - ``quantized_26_11_02`` / ``quantized_26_08_24``
     - Inglés / español
     - 45,4 / 32,3 MB
     - ``libmoonshine`` CPU
     - MIT
     - Igual, más flujo incremental
     - Sí (inglés y español, corto y largo)
   * - Moonshine small-streaming-es, base-es
     - ``small-streaming-es/quantized_26_08_24``; ``base-es/quantized/base-es``
     - Español
     - small: no medido; base: 64,8 MB
     - ``libmoonshine``
     - small MIT; **base-es no comercial** (Moonshine Community License)
     - Igual
     - No: small sin tamaño verificado en el tiempo disponible; base-es descartado por licencia para cualquier uso de producto (D141-06)
   * - Moonshine tiny (v1) en sherpa-onnx
     - ``csukuangfj/sherpa-onnx-moonshine-tiny-en-int8`` ``bf2b762c``, ONNX int8
     - Inglés
     - 123,5 MB (cuatro grafos)
     - sherpa-onnx 2.0.3 (ONNX Runtime) CPU
     - MIT (``LICENSE`` del repositorio; ficha sin campo)
     - Sin VAD propia; con VAD de sherpa-onnx
     - Sí (inglés): mismo nombre de modelo, otro runtime y otro artefacto
   * - Zipformer small (inglés)
     - ``csukuangfj/sherpa-onnx-zipformer-small-en-2023-06-26`` ``e8add537``, transductor int8; entrenado con LibriSpeech (``Zengwei/icefall-asr-librispeech-zipformer-small-2023-05-16``)
     - Inglés
     - 27,6 MB
     - sherpa-onnx CPU
     - Apache-2.0
     - Token; *offline*; con VAD para archivos largos
     - Sí (inglés). **Sesgo de dominio:** se entrenó con LibriSpeech y el corpus inglés es LibriSpeech dev-clean
   * - Parakeet TDT 0.6B v3
     - ``csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8`` ``ed5d7456``, transductor TDT int8 exportado de ``nvidia/parakeet-tdt-0.6b-v3``
     - 25 idiomas europeos, con español (ficha)
     - 670,5 MB
     - sherpa-onnx CPU (también ``parakeet-cli`` de whisper.cpp con conversión GGML, no probado)
     - CC-BY-4.0
     - Token; la ficha exige trocear en silencios de 15 a 20 s («Long audio must be split at silences»)
     - Sí (inglés y español, entero y con VAD, corto y largo)
   * - Parakeet TDT-CTC 110M (inglés)
     - ``csukuangfj/sherpa-onnx-nemo-parakeet_tdt_ctc_110m-en-36000`` ``3af92f15`` (FP32, 458 MB); la variante int8 publicada está vacía (solo ``.gitattributes``)
     - Inglés
     - 458 MB
     - sherpa-onnx
     - Sin campo de licencia en la conversión (UNVERIFIED)
     - Token
     - No: «pequeño» en parámetros pero no en descarga; licencia de la conversión sin verificar
   * - Qwen3-ASR 0.6B
     - ``ggml-org/Qwen3-ASR-0.6B-GGUF`` ``b98bf438``, Q8_0 + proyector Q8_0 (lo que usa OGAM)
     - Multilingüe (lista exacta en el catálogo privado de OGAM; R)
     - 971,9 MiB
     - llama.cpp mtmd (``llama-mtmd-cli`` o ``/v1/audio/transcriptions``); en OGAM, llama.rn
     - apache-2.0 (ficha)
     - Sin tiempos ni segmentación; contexto de 4096 tokens en OGAM
     - Sí, en la ola 3 (§11.8); antes no (§11.6)
   * - Whisper en sherpa-onnx (int8)
     - ``csukuangfj/sherpa-onnx-whisper-tiny`` / ``-base`` (1.4.1)
     - 99 idiomas
     - 103,6 / 160,6 MB
     - sherpa-onnx
     - Conversiones sin licencia declarada (NOASSERTION, 1.4.1)
     - Igual que Whisper
     - No: el contraste de runtime ya lo da Moonshine (nativo frente a sherpa-onnx)

**Lectura (IN):** el número de parámetros no ordena estas alternativas. Zipformer small (27,6 MB) y Moonshine tiny (≈ 44 MB) son más pequeños que Whisper tiny, pero cubren un solo idioma; Parakeet v3 multiplica por nueve el tamaño de Whisper tiny y cubre 25 idiomas europeos, no 99; Qwen3-ASR añade el proyector y el contexto (512 MB en el presupuesto de OGAM). La licencia depende de la variante (Moonshine base-es frente a tiny-streaming-es) y de la conversión.

11. Campaña comparativa en CPU (§103 y §104)
--------------------------------------------

:Evidencia: :download:`asr-cpu-comparison.json </quality/experiments/asr-cpu-comparison.json>` (clase durable: resultado de un entorno que no se reproduce igual)
:Fecha: 2026-11-29, 21:40 a 22:35 UTC
:Justificación: §103: alternativas cuya adquisición y ejecución eran razonables (1,35 GB de descargas, ruedas precompiladas, sin compilar runtimes), mismo corpus inglés que la 1.4.1 y un corpus español de uso permitido con referencia
:Aislamiento: todo en ``/tmp/exp142/speech``; sin dependencias del producto; pesos, audio, entorno virtual y guiones fuera de Git (rutas y SHA-256 en el JSON). Guiones, configuración y registros de la campaña conservados por contenido en ``.agents/workspace/asr-cpu-comparison/`` (1.4.3)

11.1 Pregunta y configuración
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Pregunta:** en un entorno de CPU fijo, ¿cómo se comparan whisper.cpp (modelos ingleses y multilingües), Moonshine (runtime propio y sherpa-onnx), Zipformer y Parakeet en error, memoria, coste de CPU y carga sobre lectura corta en inglés y en español; se reproduce el resultado de la 1.4.1; y qué cambia al decodificar un archivo largo entero o troceado con VAD?

**Configuración:** whisper.cpp con el binario de la 1.4.1 (``-t 2``, haz 5, *best-of* 5); ``moonshine-voice`` 0.1.6 (``transcribe_without_streaming``); ``sherpa-onnx`` 2.0.3 (``num_threads=2``, búsqueda voraz; VAD Silero con umbral 0,5, silencio y habla mínimos 0,25 s, habla máxima 15 s). Cada repetición es un proceso nuevo; tres por combinación; ``OMP_WAIT_POLICY=PASSIVE`` en todos los procesos hijos. Corpus: **en** = el de la 1.4.1 (82,3 s, 188 palabras); **es** = seis enunciados de la partición de prueba de MLS español de cuatro hablantes (82,7 s, 219 palabras, SHA-256 ``7ee4ccfa…bf66``); **es-largo** = 21 enunciados consecutivos de dos capítulos y dos hablantes (309,8 s, 736 palabras, ``0d754688…fef7a``). Normalización: la de la 1.4.1 para inglés; para español, minúsculas Unicode conservando acentos (``es-unicode``) y, como ilustración, sin acentos (``es-folded``, porque MLS conserva grafías antiguas como «á» preposición). Las definiciones exactas de WER, CER, RSS y RTF están en ``method`` del JSON.

11.2 Contención de la máquina compartida
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La máquina virtual se compartió con otros procesos de la 1.4.2 (compilaciones y verificaciones documentales, carga media de hasta 10 sobre 2 vCPU). Cada repetición registra la CPU ajena consumida durante su ejecución (``foreign_cpu_s``). El texto, el WER y el RSS máximo **no dependen** de la contención (transcripciones idénticas en las tres repeticiones de todas las combinaciones); los tiempos de pared y de carga sí. Por eso se informa el **RTF de CPU** ((usuario + sistema) / duración, robusto salvo por cachés e hiperhilos compartidos) para todas las combinaciones, y el RTF de procesamiento y la carga solo de las repeticiones limpias (CPU ajena ≤ máx(0,5 s; 10 % de la CPU propia)). Un segundo pase solo de tiempos se abandonó porque la contención persistía.

11.3 Resultados en inglés (corpus de la 1.4.1)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Combinación
     - WER (S/D/I)
     - CER
     - RSS máx., MiB
     - RTF de CPU (mediana)
     - Segmentos
   * - whisper.cpp ``tiny.en``
     - 0,117 (20/2/0)
     - 0,054
     - 254,0
     - 0,149
     - 18
   * - whisper.cpp ``base.en``
     - 0,112 (18/3/0)
     - 0,054
     - 367,4
     - 0,289
     - 17
   * - whisper.cpp ``tiny`` (multilingüe)
     - 0,128 (20/4/0)
     - 0,058
     - 259,9
     - 0,139
     - 17
   * - whisper.cpp ``base`` (multilingüe)
     - 0,138 (22/3/1)
     - 0,058
     - 372,0
     - 0,278
     - 17
   * - Moonshine ``tiny-en`` (runtime propio)
     - 0,165 (27/2/2)
     - 0,068
     - 268,4
     - 0,135
     - 17 líneas
   * - Moonshine ``base-en`` (runtime propio)
     - 0,117 (17/3/2)
     - 0,055
     - 490,2
     - 0,213
     - 17 líneas
   * - Moonshine ``tiny-streaming-en`` (runtime propio)
     - 0,112 (18/2/1)
     - 0,048
     - 293,8
     - 0,158
     - 17 líneas
   * - Moonshine tiny v1, sherpa-onnx, archivo entero
     - 1,442 (90/14/167)
     - 0,910
     - 1656,5
     - 0,437
     - —
   * - Moonshine tiny v1, sherpa-onnx + VAD
     - 0,165 (25/5/1)
     - 0,069
     - 311,3
     - 0,114
     - 17
   * - Zipformer small, archivo entero
     - 0,069 (11/1/1)
     - 0,024
     - 2221,4
     - 0,095
     - —
   * - Zipformer small + VAD
     - 0,085 (12/4/0)
     - 0,036
     - 238,4
     - 0,065
     - 17
   * - Parakeet v3, archivo entero
     - 0,053 (8/2/0)
     - 0,019
     - 1997,7
     - 0,332
     - —
   * - Parakeet v3 + VAD
     - 0,074 (9/3/2)
     - 0,025
     - 1100,8
     - 0,301
     - 17

Línea base del intérprete con ``numpy``, ``sherpa_onnx`` y ``moonshine_voice`` importados y sin modelo: 62,8 MiB (los trabajadores Python la incluyen; whisper.cpp no). Carga en repeticiones contaminadas (orientativa): whisper.cpp 0,2 a 0,6 s; Moonshine 0,35 a 1,7 s; Zipformer 0,7 a 1,3 s; Parakeet 2,8 a 3,3 s. Liberación medida en los trabajadores Python: 0,01 a 0,21 s.

**Control de la 1.4.1:** ``tiny.en`` y ``base.en`` reproducen exactamente el WER, el CER, los recuentos S/D/I y el número de segmentos; el RSS máximo difiere en menos de 0,5 MiB (254,0 frente a 253,6; 367,4 frente a 366,9). El RTF de procesamiento no se pudo comparar por la contención.

11.4 Resultados en español
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Combinación
     - Corpus
     - WER ``es-unicode`` (S/D/I)
     - WER ``es-folded``
     - CER ``es-unicode``
     - RSS máx., MiB
     - RTF de CPU
     - RTF de procesamiento (repeticiones limpias)
   * - whisper.cpp ``tiny``
     - es (83 s)
     - 0,306 (55/3/9)
     - 0,279
     - 0,113
     - 271,5
     - 0,176
     - —
   * - whisper.cpp ``base``
     - es
     - 0,233 (40/6/5)
     - 0,219
     - 0,079
     - 382,6
     - 0,353
     - —
   * - Moonshine ``tiny-streaming-es``
     - es
     - 0,105 (18/3/2)
     - 0,078
     - 0,037
     - 258,8
     - 0,111
     - 0,062 (2 de 3)
   * - Parakeet v3, archivo entero
     - es
     - 1,000 (6/213/0)
     - 1,000
     - 0,974
     - 2002,7
     - 0,313
     - —
   * - Parakeet v3 + VAD
     - es
     - 0,132 (20/5/4)
     - 0,110
     - 0,050
     - 1091,1
     - 0,289
     - 0,132 (1 de 3)
   * - whisper.cpp ``tiny``
     - es-largo (310 s)
     - 0,160 (81/21/16)
     - 0,145
     - 0,044
     - 304,7
     - 0,189
     - 0,115 (3 de 3)
   * - whisper.cpp ``base``
     - es-largo
     - 0,073 (41/6/7)
     - 0,065
     - 0,020
     - 414,3
     - 0,342
     - 0,195 (3 de 3)
   * - Moonshine ``tiny-streaming-es``
     - es-largo
     - 0,063 (30/3/13)
     - 0,054
     - 0,018
     - 465,7
     - 0,114
     - 0,071 (3 de 3)
   * - Parakeet v3 + VAD
     - es-largo
     - 0,063 (30/7/9)
     - 0,057
     - 0,022
     - 1148,2
     - 0,240
     - 0,123 (3 de 3)
   * - Parakeet v3, archivo entero
     - es-largo
     - 0,061 (21/16/8)
     - 0,061
     - 0,030
     - 4036,5
     - 0,421
     - 0,249 (2 de 3)

Carga en repeticiones limpias: whisper.cpp 0,09 s (``tiny``) y 0,14 s (``base``); Moonshine 0,12 s; Parakeet 2,3 s (con VAD) y 4,3 s (entero, una de las dos limpias).

11.5 Observaciones
~~~~~~~~~~~~~~~~~~

- **Reproducibilidad (E):** 72 repeticiones (24 combinaciones, incluida la línea base) con código 0 y transcripción idéntica dentro de cada combinación; la reproducción de la 1.4.1 coincide en todo lo que no depende del tiempo.
- **Sesgo de dominio (IN):** Zipformer small se entrenó con LibriSpeech y el corpus inglés es LibriSpeech: su 0,069 no es comparable con el de los demás. Parakeet v3 y Moonshine *streaming* declaran evaluación con MLS o FLEURS; no se verificó si MLS formó parte de su entrenamiento.
- **Runtime frente a modelo (E):** Moonshine tiny en su runtime propio (0,165, 268 MiB) y Moonshine tiny v1 en sherpa-onnx con VAD (0,165, 311 MiB) dan el mismo WER; la misma familia en sherpa-onnx sin troceo falla (1,442). El resultado depende de la combinación modelo + runtime + segmentación, no del nombre del modelo (taxonomía del §3.4).
- **Español:** en el corpus corto (poesía y prosa del Siglo de Oro), ``tiny-streaming-es`` de Moonshine (32 MB) obtiene menos de la mitad del WER de ``ggml-base.bin`` (142 MiB) con un tercio de la CPU; en el corpus largo, Moonshine, Parakeet (con VAD y entero) y Whisper ``base`` quedan entre 0,061 y 0,073 (45 a 54 errores sobre 736 palabras: diferencias de hasta 9 palabras). Whisper ``tiny`` es claramente peor en español en ambos corpus (IN: el tamaño importa más en multilingüe que en inglés en este material).
- **Memoria:** Whisper y Moonshine se mantienen entre 250 y 500 MiB; Parakeet necesita 1,1 GB troceado y 2 a 4 GB entero. Ninguna cifra describe un teléfono (VE4).
- **Fallos silenciosos (E):** Parakeet entero en el corpus español corto produce seis palabras en inglés y se detiene a los 10,8 s; Moonshine v1 entero repite frases en bucle. Ambos terminan con código 0 y sin aviso: solo una métrica contra una referencia o un control de cobertura temporal los detecta.

11.6 Combinaciones no ejecutadas
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Combinación
     - Causa
     - Preparación y procedimiento
     - Veredicto
   * - Qwen3-ASR 0.6B Q8_0 + proyector Q8_0 (``b98bf438``) en llama.cpp CPU
     - 1 019 142 080 B de descarga: no cabía con las alternativas priorizadas en 2 GB; el checkout local de llama.cpp es parcial (sin ``src/``) y una compilación completa no estaba justificada dentro del presupuesto
     - Clon completo de llama.cpp en un commit fijo; ``cmake -DGGML_NATIVE=ON``; compilar ``llama-server`` y ``llama-mtmd-cli``; descargar los dos Q8_0 en la revisión fijada y comprobar SHA-256; ``llama-server -m … --mmproj … -c 4096 -t 2`` y enviar cada WAV a ``/v1/audio/transcriptions`` con idioma; tres repeticiones, misma normalización; repetir con el corpus de 310 s para observar la cota de contexto (§3.3)
     - ``UNVERIFIED`` en la campaña; **ejecutado en la ola 3** con este procedimiento, adaptado (§11.8): ``EXECUTABLE_NOT_QUALIFIED``
   * - Whisper small y large-v3-turbo-q5_0; Moonshine small-streaming-es; Parakeet TDT-CTC 110M
     - Fuera de prioridades y del presupuesto; el repositorio int8 de Parakeet 110M está vacío y la conversión FP32 no declara licencia
     - Mismo procedimiento del §11.1 con su URL y revisión
     - ``UNVERIFIED``
   * - Moonshine base-es (no *streaming*)
     - Licencia no comercial
     - No se descargó
     - ``UNVERIFIED``

11.7 Veredictos candidatos
~~~~~~~~~~~~~~~~~~~~~~~~~~

Para cada Q ejecutada ``(modelo @ revisión, runtime @ versión, CPU Linux x86_64 de 2 vCPU compartida, configuración del §11.1, transcripción de lectura en inglés o español)``: ``EXECUTABLE_NOT_QUALIFIED``. La inferencia se demostró con identidades completas, pero no hay criterios de aceptación aprobados (D141-07), los corpus son lectura de audiolibros sin terminología técnica ni ruido, los tiempos no se alinearon contra una referencia y los tiempos de pared están contaminados. Las combinaciones «archivo entero» de Parakeet en español corto y de Moonshine v1 se registran como **modo de fallo observado de esa configuración**, no como ``INCOMPATIBLE``: el mismo modelo funciona con troceo, y la regla de ``INCOMPATIBLE`` exige incompatibilidad del componente, no de un uso.

11.8 Qwen3-ASR 0.6B en CPU (ola 3, §188)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

:Evidencia: :download:`qwen3-asr-cpu-transcription.json </quality/experiments/qwen3-asr-cpu-transcription.json>` (clase durable)
:Fecha: 2026-11-29, 23:16 a 23:31 UTC; carga media de 1,3 a 1,9 durante las repeticiones (``uptime`` antes y después de cada una en el JSON)
:Justificación: §188: actividad pendiente del §11.6 que el entorno permitía; no se transfiere a la 1.5.0
:Aislamiento: ``/tmp/exp142/experiments``; pesos borrados al terminar (URL, revisión y SHA-256 en el JSON). Guiones, configuración y registros conservados por contenido en ``.agents/workspace/qwen3-asr-transcription/`` (1.4.3)

**Combinación.** Modelo ``ggml-org/Qwen3-ASR-0.6B-GGUF`` en ``b98bf4381df3b400b929dcaff0dc83b6dafe221b`` (apache-2.0; base ``Qwen/Qwen3-ASR-0.6B`` en ``5eb14417…``, apache-2.0): ``Qwen3-ASR-0.6B-Q8_0.gguf`` (804 749 536 B, ``05c9e10c…f090d``) y ``mmproj-Qwen3-ASR-0.6B-Q8_0.gguf`` (214 392 544 B, ``3b5e371a…fb16d``), los SHA-256 coinciden con el oid LFS y con el §3.3. Runtime: llama.cpp ``918fe468dbaae80bcdaf975c1b368023f2578ead`` (el checkout de ``/tmp/ref141`` es parcial, sin ``src/``; se obtuvo de nuevo el mismo commit con ``--depth 1``), compilado con ``GGML_NATIVE=ON`` y sin bibliotecas compartidas; contiene el preprocesador de audio ``qwen3a`` (``tools/mtmd/mtmd-audio.cpp``, líneas 581 a 606). Se usó ``llama-server`` en lugar de ``llama-mtmd-cli`` porque permite la precarga del idioma de OGAM y muchas peticiones en un proceso; ``llama-mtmd-cli`` se compiló pero no se usó.

**Llamada emulada (I sobre OGAM, E aquí).** La de ``qwenAsrEngine.ts``: contexto 4096 y ``n_predict`` 1024 (líneas 15 y 16), CPU sin capas en GPU (líneas 45 a 54; OGAM no fija hilos y usa el valor por omisión de llama.rn; el experimento usa dos hilos, ``-t 2``, los de la máquina), un turno de usuario solo con el audio y el idioma fijado precargado como ``language English<asr_text>`` o ``language Spanish<asr_text>`` (líneas 65 a 86), temperatura 0 y el mismo filtrado de ``parseQwenAsrText`` (líneas 28 a 32). El servidor formatea el turno (``/apply-template``) y transcribe con ``/completion``. llama.rn no se ejecutó: comparte el código del modelo de llama.cpp pero no el bucle de completado. Corpus, normalización, WER, CER y criterio de repetición limpia son los de la campaña (las funciones se cargan del propio guion de la campaña). El corpus de 310 s se probó entero (por encima de la cota del §3.3) y troceado con la VAD de la campaña: 109 segmentos con límites idénticos a los de Parakeet v3 + VAD; la VAD se ejecutó antes del proceso medido (2,2 s de pared y 2,0 s de CPU).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Combinación (3 de 3 repeticiones, código 0, texto idéntico)
     - WER (S/D/I)
     - CER
     - RSS máx., MiB
     - RTF de CPU
     - RTF del motor
     - Carga, s
     - Tokens de *prompt*; fin
   * - en (82,3 s), archivo entero
     - 0,053 (8/2/0)
     - 0,017
     - 2249,4
     - 0,795
     - 0,465
     - 1,29
     - 1084; ``eos``
   * - es (82,7 s), archivo entero
     - 0,059 (8/4/1); ``es-folded`` 0,050
     - 0,012
     - 2249,3
     - 0,900
     - 0,523
     - 1,40
     - 1089; ``eos``
   * - es-largo (309,8 s), archivo entero
     - 0,944 (0/695/0)
     - 0,944
     - 2427,3
     - 0,530
     - 0,292
     - 1,39
     - 4040; ``limit``, ``truncated``, 56 tokens generados
   * - es-largo, VAD de la campaña (109 segmentos)
     - 0,069 (36/8/7); ``es-folded`` 0,068
     - 0,023
     - 2834,2
     - 0,605
     - 0,362
     - 1,29
     - 4702 en total (máx. 121); 109 ``eos``

RTF de CPU = (usuario + sistema del proceso del servidor, carga incluida) / duración, como en la campaña; RTF del motor = tiempos de evaluación del *prompt* y de generación que informa el servidor / duración. Las doce repeticiones cumplen el criterio de repetición limpia.

**Resultados (E).**

- **Reproducibilidad:** 12 procesos con código 0 y sin errores HTTP; texto idéntico en las tres repeticiones de cada combinación.
- **Calidad en este material:** en inglés, el mismo WER y los mismos recuentos que Parakeet v3 entero (0,053; 8/2/0); en el español corto, el menor WER medido en la 1.4.2 (0,059 frente a 0,105 de Moonshine ``tiny-streaming-es``); en el español largo troceado, 0,069, dentro del intervalo de 0,061 a 0,073 de las mejores combinaciones del §11.4. No se verificó si LibriSpeech o MLS forman parte del entrenamiento de Qwen3-ASR (mismo sesgo posible que en el §11.5).
- **Coste:** RTF de CPU de 0,80 en inglés frente a 0,289 de Whisper ``base.en`` y 0,332 de Parakeet v3 (§11.3); RSS de 2,2 a 2,8 GiB, frente a 250 a 500 MiB de Whisper y Moonshine. El RSS crece con el número de peticiones en un mismo proceso (2249 MiB con una, 2834 MiB con 109); la causa no se investigó. Ninguna cifra describe un teléfono.
- **Presupuesto de OGAM (dato para el responsable de recursos):** OGAM reserva tamaño más 512 MB para Qwen3-ASR (§3.1, ``whisperModels.ts``, líneas 56 a 64), unos 1,5 GB con los tamaños publicados; el RSS medido aquí es mayor. La comparación no es directa (servidor HTTP en Linux frente a llama.rn en Android; páginas proyectadas en memoria contadas en el RSS) y queda como dato, no como conclusión.
- **Por encima de la cota (modo de fallo observado):** con 309,8 s en una llamada el *prompt* de 4040 tokens cabe en el contexto, la generación se detiene a los 56 tokens por falta de contexto y el servidor responde con éxito (``stop_type`` ``limit``, ``truncated`` verdadero). La transcripción cubre solo los primeros segundos: 695 omisiones de 736 palabras. Es otra degradación silenciosa como las del §11.5, distinta en su mecanismo: la salida se corta, no se repite ni cambia de idioma. Con algo más de 315 s el propio *prompt* superaría el contexto (inferencia; no probado).
- **Con troceo:** el mismo modelo y la misma configuración transcriben el corpus largo completo con la VAD de la campaña (109 de 109 respuestas terminadas en ``eos``).

**Veredicto candidato.** ``(Qwen3-ASR-0.6B Q8_0 + proyector Q8_0 @ b98bf438, llama.cpp 918fe46 llama-server en CPU, Linux x86_64 de 2 vCPU compartida, contexto 4096, salida máxima 1024, idioma fijado, lectura en inglés o español de hasta 83 s o troceada con VAD)``: ``EXECUTABLE_NOT_QUALIFIED`` (D141-07 pendiente). El archivo entero de 310 s se registra como **modo de fallo observado de esa configuración** (truncado silencioso), no como ``INCOMPATIBLE``: el modelo funciona con troceo.

**Trazabilidad de los cambios (§162).**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Disposición anterior
     - Evidencia nueva
     - Fundamento
     - Impacto
     - Disposición nueva
   * - SP-01 (capacidad de Qwen3-ASR)
     - EXTENDS_EXISTING (R-45); capacidad ``UNVERIFIED`` (no ejecutada)
     - Ejecución con la llamada de OGAM emulada: 3 de 3 en cada combinación, métricas de la tabla anterior
     - La inferencia es ejecutable con identidades completas; no hay criterios aprobados
     - Ninguno sobre requisitos; aporta datos a D141-07 y al presupuesto de residencia
     - EXTENDS_EXISTING (R-45); capacidad ``EXECUTABLE_NOT_QUALIFIED``
   * - §3.3, interpretación de la cota de ≈ 236 s
     - IN: «cota teórica de audio por llamada»
     - El runtime admite un *prompt* de hasta el contexto completo y trunca la salida sin error
     - La reserva de 1024 tokens no existe en llama.cpp: ``n_predict`` es un máximo
     - Amplía R-45: el riesgo no es solo no transcribir horas, sino devolver con éxito un texto parcial
     - EXTENDS_EXISTING (R-45), con evidencia E
   * - §11.6, combinación Qwen3-ASR
     - ``UNVERIFIED`` (no ejecutada por presupuesto)
     - Ejecutada con el procedimiento preservado, adaptado (``/completion`` con precarga de idioma en lugar de ``/v1/audio/transcriptions``)
     - El entorno de la ola 3 lo permitía (§188)
     - Cierra la actividad pendiente del §16
     - ``EXECUTABLE_NOT_QUALIFIED``; nuevo hallazgo SP-13

12. Métricas (§104)
-------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Métrica (§104)
     - Medida aquí
     - Cómo
     - General o crítica para el propósito del usuario
   * - WER; sustituciones, omisiones, inserciones
     - Sí
     - Levenshtein por palabras con retroceso, una sola implementación para todos los motores (§11.2)
     - General; crítica solo junto con la exactitud terminológica
   * - CER
     - Sí
     - Levenshtein por caracteres sobre las palabras normalizadas unidas por espacios
     - General; más estable que WER con morfología rica y acentos
   * - RTF
     - Sí (procesamiento, pared y CPU)
     - Procesamiento = tiempo del motor sin carga / duración; pared = proceso completo / duración; CPU = (usuario + sistema) / duración, robusta ante la contención de la máquina compartida
     - Crítica para contenido extenso (horas de conferencias)
   * - RSS máximo
     - Sí
     - ``ru_maxrss`` del hijo (``os.wait4``); línea base del intérprete medida aparte
     - Crítica en móviles (presupuesto de memoria de OGAM)
   * - Tiempo de carga y de liberación
     - Sí (carga en todos; liberación en los motores con API Python)
     - Marcas del motor (whisper.cpp) o del trabajador
     - General
   * - Tiempo de preparación
     - Parcial
     - Conversión del audio a 16 kHz fuera de la medida; la conversión a matriz ``ctypes`` de moonshine queda dentro del procesamiento
     - General
   * - Exactitud terminológica
     - No
     - Requiere un corpus técnico con lista de términos (corpus candidato de la metodología de cualificación)
     - **Crítica** para conferencias técnicas
   * - Marcas temporales
     - Parcial: número, monotonía y cobertura de segmentos; sin alineamiento de referencia
     - Límites de segmento o de VAD
     - Crítica para subtítulos y doblaje
   * - Continuidad entre segmentos, duplicados y palabras divididas
     - Parcial (§13): inserciones y omisiones con y sin VAD en 310 s
     - Comparación de WER y de recuentos S/D/I
     - Crítica para contenido extenso
   * - Comportamiento ante interrupciones
     - No en esta campaña (la cancelación de whisper.cpp se midió en la 1.4.1: terminación del proceso)
     - —
     - Crítica para trabajos largos (NEED-02)
   * - Reproducibilidad
     - Sí
     - Tres repeticiones por combinación; SHA-256 de cada transcripción; control contra la 1.4.1
     - Condición de toda evidencia

Las métricas críticas para el propósito del usuario (exactitud terminológica, tiempos alineados, continuidad en horas de audio, interrupción y reanudación) son justamente las que este corpus no permite medir: los veredictos del §11 lo reflejan.

13. Segmentación de contenido extenso (§105)
--------------------------------------------

**Lo ya establecido (1.4.1):** Whisper procesa ventanas de 30 s; whisper.cpp ofrece ``offset_ms``, ``duration_ms``, ``max_len``, ``split_on_word``, ``no_context`` y VAD; la segmentación depende de la operación y no se impone ningún tamaño (:doc:`análisis de inferencia local </knowledge-base/research/on-device-inference-analysis>`). **Lo nuevo:** cómo trocea cada referencia de este documento y qué cambia al medirlo.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Mecanismo
     - Dónde
     - Parámetros observados
     - Evidencia
   * - Ventana interna fija con contexto previo
     - whisper.cpp (archivo); ``RealtimeTranscriber`` de OGAM con ``audioSliceSec`` 30 (micrófono)
     - 30 s; el texto previo se pasa como contexto salvo ``no_context``
     - I (``whisperService.ts``, líneas 391 a 399)
   * - Segunda pasada sobre la grabación completa
     - OGAM (dictado)
     - Corrige las últimas palabras que el troceo en vivo pierde
     - I (líneas 374 a 388)
   * - VAD integrada que define líneas
     - moonshine ``transcribe_without_streaming``
     - Silero, umbral 0,5, ventana 0,5 s, segmento máximo 15 s
     - I (``core/transcriber.h``, líneas 183 a 188)
   * - VAD externa + reconocedor *offline*
     - sherpa-onnx ``generate-subtitles.py``; esta campaña
     - Ejemplo: umbral 0,2, silencio mínimo 0,25 s, habla mínima 0,25 s, habla máxima 5 s (``python-api-examples/generate-subtitles.py`` en ``4ef1e51``, líneas 785 a 795). Campaña: umbral 0,5, silencio y habla mínimos 0,25 s, habla máxima 15 s
     - I; E
   * - Ninguno
     - Qwen3-ASR en OGAM
     - Archivo entero en una llamada, acotado por el contexto
     - I (§3.3); E (§11.8: truncado silencioso a 310 s; con la VAD de la campaña, transcripción completa)
   * - Recomendación del publicador
     - Parakeet v3 (sherpa-onnx)
     - «Split at silences into 15-20 s chunks; never use fixed windows»; en su prueba de estrés, 184,6 s enteros dieron 66,50 % de WER y +1645 MB, frente a 14,91 % y +142 MB troceando
     - D (``README.md`` del paquete)

**Medido (E), archivo entero frente a troceo por VAD:**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Combinación
     - Entero: WER; RSS máximo
     - Con VAD: WER; RSS máximo
     - Lectura
   * - Parakeet v3, inglés 82 s
     - 0,053; 1998 MiB
     - 0,074 (17 segmentos); 1101 MiB
     - El troceo cuesta 4 palabras (cortes que rompen el contexto) y ahorra 0,9 GB
   * - Parakeet v3, español 83 s
     - 1,000 (6 palabras en inglés y parada a los 10,8 s); 2003 MiB
     - 0,132 (30 segmentos); 1091 MiB
     - Fallo grave sin troceo, sin error ni aviso: salida vacía en la práctica
   * - Parakeet v3, español 310 s
     - 0,061; **4037 MiB**
     - 0,063 (109 segmentos); 1148 MiB
     - Calidad equivalente; memoria 3,5 veces mayor entera, creciente con la duración
   * - Zipformer small, inglés 82 s
     - 0,069; 2221 MiB
     - 0,085 (17 segmentos); 238 MiB
     - Memoria 9 veces menor con troceo
   * - Moonshine tiny v1 (sherpa-onnx), inglés 82 s
     - 1,442 (167 inserciones: el modelo repite frases en bucle); 1657 MiB
     - 0,165 (17 segmentos); 311 MiB
     - El modelo sin VAD propia no tolera un archivo de 82 s
   * - Moonshine tiny-streaming-es (VAD interna), español 310 s
     - —
     - 0,063 (97 líneas); 466 MiB
     - La biblioteca trocea sola; la misma familia en otro runtime sin troceo falla (fila anterior)
   * - Whisper base (ventanas de 30 s), español 310 s
     - 0,073 (46 segmentos); 414 MiB
     - —
     - Memoria casi constante con la duración (383 MiB en 83 s)

**Lecturas (IN):**

- La segmentación no es una optimización: con transductores *offline* (Parakeet, Zipformer) y con Moonshine v1, decodificar el archivo entero hace crecer la memoria con la duración y puede producir salida vacía, en otro idioma o en bucle **sin ningún error**: una degradación silenciosa en el sentido del §40. El troceo es una responsabilidad de la transcripción de archivos, no un detalle del motor.
- El troceo tiene coste: cortar donde no hay pausa natural rompe palabras y contexto (Parakeet inglés: +4 errores; Zipformer: +3). En el corpus continuo de 310 s el coste desaparece, porque las pausas de la lectura coinciden con los cortes. No se observaron duplicados: la VAD de la campaña no solapa segmentos; con solapamiento (``samples_overlap`` de whisper.cpp) habría que eliminar duplicados al reconstruir.
- Los segmentos de la VAD empiezan en el primer instante con voz (0,52 s en el corpus inglés) y omiten los silencios: las marcas temporales deben conservar el desplazamiento absoluto de cada segmento para reconstruir el texto y alinear subtítulos.
- **Archivo frente a micrófono:** en el micrófono el troceo lo impone la latencia (fragmentos de 30 s en OGAM, líneas por VAD en moonshine y SmolChat) y el resultado se corrige después (segunda pasada de OGAM); en un archivo se dispone de todo el audio y se puede elegir el corte por silencios, reprocesar un segmento y conservar el progreso por segmento para reanudar (NEED-02). Ninguna referencia móvil implementa esto último.
- No se impone ningún tamaño (§105): 15 s es el valor del publicador de Parakeet y el máximo de moonshine; 5 s el del ejemplo de subtítulos; 30 s la ventana de Whisper. Cada valor responde a un modelo.

14. Registro de hallazgos y disposición
---------------------------------------

Diferencial (§15): «1.4.1» indica qué estaba investigado; «Nuevo» lo que aporta este documento. Cobertura según el §98 de la instrucción.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Hallazgo
     - 1.4.1 / nuevo
     - Evidencia
     - Necesidad o autoridad
     - Cobertura
     - Disposición
   * - SP-01
     - Qwen3-ASR en OGAM: GGUF Q8_0 + proyector, contexto 4096, salida 1024, Metal en iOS y CPU en Android; sin troceo ni tiempos; cota teórica ≈ 4 min por llamada (§3.3)
     - 1.4.1: ``DEFERRED``. Nuevo: verificación en código y artefactos publicados
     - I; D; R (catálogo)
     - UC-33; R-45
     - No cubierta para contenido extenso
     - EXTENDS_EXISTING (R-45); la capacidad, antes UNVERIFIED, queda ``EXECUTABLE_NOT_QUALIFIED`` en CPU de Linux (§11.8, trazabilidad del §162)
   * - SP-02
     - *Fallback* Qwen3-ASR → Whisper más pequeño, sin modelo usado en el resultado (§3.4)
     - Nuevo
     - I; P
     - NEED-05; DC-21; SUP-P10
     - No cubierta
     - NEW_CANDIDATE: distinguir *backend*, *runtime*, *model* y *Execution Target fallback* y registrar el modelo efectivo en el resultado (PR)
   * - SP-03
     - Catálogo Whisper sin revisión ni SHA-256, cifras en unidades mezcladas (§3.2)
     - 1.4.1: tamaños por formato. Nuevo: verificación byte a byte
     - I; E
     - R-53; UC-39
     - Parcialmente cubierta (R-53 lo observó en PocketPal)
     - EXTENDS_EXISTING (R-53)
   * - SP-04
     - Carril nativo: exclusión de transcripción y liberación de un contexto, motivada por SIGSEGV reales; no cubre carga, TTS ni LLM (§3.5)
     - 1.4.1: «restricción del contexto, no política de colas». Nuevo: mecanismo y pruebas concretos
     - I; P
     - C09; R-39
     - Requiere ampliación conceptual (seguridad del ciclo de vida nativo, distinta de la cola)
     - EXTENDS_EXISTING; el análisis de residencia corresponde al responsable de recursos
   * - SP-05
     - TTS de OGAM: documento desactualizado frente a código privado; Kokoro sin archivo, OuteTTS limitado a 300 caracteres, Qwen3-TTS sin inferencia (§4)
     - 1.4.1: «voz con Kokoro» (README). Nuevo: contradicción documental y límites reales según pruebas
     - D; P; R
     - UC-37
     - No cubierta para audio persistente
     - CONFLICT documental en la referencia (no en ehangor); NOT_APPLICABLE como evidencia de voz persistente
   * - SP-06
     - Voz conversacional frente a persistente: OGAM solo cubre la primera; VoiceBlueprintPro sigue siendo la referencia (§5)
     - 1.4.1: VoiceBlueprintPro como referencia funcional. Nuevo: contraste por actividad
     - IN sobre I/P
     - UC-37, UC-38; NEED-05, NEED-13; DC-24, DC-26
     - Cubierta por la referencia funcional, no por OGAM
     - ALREADY_COVERED (VoiceBlueprintPro); NOT_APPLICABLE (voz conversacional)
   * - SP-07
     - SmolChat solo dicta; ciclo de vida con micrófono abierto tras parar y *listeners* duplicados (inferencia) (§6.1)
     - 1.4.1: «ASR Moonshine». Nuevo: lectura del código
     - I; IN
     - UC-33
     - No aplicable a transcripción de medios
     - NOT_APPLICABLE (capacidad); conocimiento de riesgo de privacidad para NEED-07
   * - SP-08
     - Biblioteca moonshine: VAD integrada, tiempos por línea y palabra, modelos *streaming* MIT en español, licencia no comercial de los no *streaming* no ingleses (§6.2)
     - Nuevo (referencia adquirida en la 1.4.2)
     - I; D; E
     - UC-33; D141-06
     - Parcialmente cubierta (alternativa de motor)
     - NEW_CANDIDATE como alternativa investigada (no seleccionada)
   * - SP-09
     - Dictado no es transcripción multimedia: ninguna referencia móvil cubre recuperación, exportación ni relación con el medio (§7)
     - 1.4.1: «las referencias transcriben micrófono o clips cortos». Nuevo: matriz por responsabilidad
     - I; E
     - UC-33, UC-36; NEED-02, NEED-05
     - Parcialmente cubierta (whisper.cpp y sherpa-onnx cubren tiempos y exportación)
     - EXTENDS_EXISTING
   * - SP-10
     - Experimento de la 1.4.1 reproducido con el mismo binario, modelos y flujo: mismas transcripciones y WER (§8, §11)
     - 1.4.1: experimento. Nuevo: reproducibilidad demostrada en otra sesión
     - E
     - SUP-P10; metodología de cualificación
     - Cubierta
     - ALREADY_COVERED (corroborado)
   * - SP-11
     - Campaña comparativa en CPU, inglés y español, con contención medida (§11)
     - Nuevo
     - E; V (contra criterios declarados, no aprobados)
     - UC-33; D141-07
     - Diferida (sin criterios aprobados)
     - DEFERRED a D141-07; veredictos ``EXECUTABLE_NOT_QUALIFIED``
   * - SP-12
     - Segmentación: el troceo en silencios cambia la calidad del contenido extenso según el motor (§13)
     - 1.4.1: ventanas y VAD como opciones. Nuevo: medida en 310 s
     - E; D
     - UC-33, UC-36; R-45; DC-26
     - Requiere ampliación conceptual (segmentación como responsabilidad explícita de la transcripción de archivos)
     - EXTENDS_EXISTING
   * - SP-13
     - Qwen3-ASR 0.6B ejecutado en CPU con los límites de OGAM: error comparable o menor que el de las alternativas de la campaña en lectura, con 2,8 veces la CPU de Whisper ``base.en`` y 2,2 a 2,8 GiB de RSS; por encima de la cota trunca sin error; con VAD transcribe el corpus largo (§11.8)
     - Nuevo (ola 3)
     - E
     - UC-33; R-45; D141-07; presupuesto de residencia (responsable de recursos)
     - Diferida (sin criterios aprobados)
     - EXTENDS_EXISTING (R-45, SP-12); veredicto ``EXECUTABLE_NOT_QUALIFIED``; cualificación DEFERRED a D141-07

15. No aplicable
----------------

Explícitamente no aplicable a ehangor (§161 de la instrucción), con su motivo:

- **Voz conversacional como capacidad**: leer respuestas de un chat, la vista previa en vivo del dictado y el carril «Listen → Think → Speak» de ``docs/TTS_ENGINE_INTERFACE.md`` (líneas 112 a 130). ehangor no es una aplicación de chat (§4 de la instrucción). NOT_APPLICABLE.
- **Puente React de Kokoro** y el registro de motores TTS como patrón de interfaz: decisión de implementación de una aplicación React Native; ehangor no diseña componentes en esta etapa. NOT_APPLICABLE (como diseño); el conocimiento del ciclo de vida queda en el §4.
- **Criterio de *fallback* «el modelo descargado más pequeño»**: contradice la no degradación silenciosa de un producto persistente. NOT_APPLICABLE como criterio; la taxonomía del §3.4 sustituye la idea.
- **Modelos Moonshine no *streaming* de idiomas distintos del inglés** (incluido ``base-es``): licencia no comercial. NOT_APPLICABLE para uso de producto mientras D141-06 no diga otra cosa; siguen siendo investigables.
- **Catálogo de ZIP sin revisión de SmolChat** y su desempaquetado sin validar rutas: práctica que ehangor no debe adoptar (amplía R-53). NOT_APPLICABLE como mecanismo.
- **Qwen3-TTS de OGAM**: es un esqueleto sin inferencia. NOT_APPLICABLE como evidencia de capacidad.

16. Limitaciones e investigación pendiente
------------------------------------------

**Limitaciones:**

- El TTS de OGAM, el catálogo de Qwen3-ASR (tamaños, SHA-256, RAM mínima, idiomas) y la lógica de transcripción en vivo (``@offgrid/speech``) están en repositorios privados: lo dicho sobre ellos se apoya en pruebas públicas leídas, no en implementación (R).
- Ninguna prueba de OGAM ni de SmolChat se ejecutó; ningún comportamiento móvil se observó (no hay dispositivo). Los hallazgos de ciclo de vida de SmolChat (micrófono abierto, *listeners* duplicados) son inferencias del código.
- La campaña se hizo en una máquina virtual de 2 vCPU compartida con otros procesos; la contención se midió y las repeticiones contaminadas se repitieron (§11.3), pero los tiempos de pared no describen ningún otro equipo.
- Los corpus son lectura de audiolibros (LibriSpeech y MLS): sin ruido, sin terminología técnica, sin conferencias. Zipformer small y, probablemente, Parakeet v3 vieron datos del mismo dominio en su entrenamiento (§11.4).
- El audio español del parquet de MLS está en Opus (con pérdida); no se usó el FLAC original.

**Investigación pendiente:**

- Qwen3-ASR en dispositivo (llama.rn en Android con CPU y en iOS con Metal), sin idioma fijado (detección) y con un corpus técnico; causa del crecimiento del RSS con muchas peticiones (§11.8).
- Moonshine small-streaming-es y Whisper small con un corpus técnico en español, si D141-07 aprueba corpus y criterios.
- Alineamiento de marcas temporales contra una referencia con tiempos y medición de continuidad en horas de audio.
- Cancelación cooperativa y reanudación de transcripciones largas (``abort_callback`` de whisper.cpp; retrollamadas de sherpa-onnx), en relación con NEED-02.
- Licencias de OuteTTS 0.3 y Qwen3-TTS y de la conversión Parakeet 110M (UNVERIFIED).
- Contraste de ``moonshine-voice`` 0.0.56 (la versión de SmolChat) con 0.1.6 en la captura de micrófono.
