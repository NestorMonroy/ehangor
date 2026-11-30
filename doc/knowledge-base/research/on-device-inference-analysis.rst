.. _knowledge-base-research-on-device-inference-analysis:

===============================================
Inferencia local: modelos, runtimes y ejecución
===============================================

:Responsabilidad: conocimiento investigado sobre inferencia local (on-device, edge y local-first) para las capacidades de procesamiento de ehangor: vocabulario diferenciado, familias de modelos y tamaños verificados, runtimes y sus dimensiones, integración nativa, alternativas y modalidades de ejecución, ciclo de vida de modelos, recursos, admisión, selección de ejecución y procesamiento incremental, con la evidencia y la disposición de cada hallazgo frente a las autoridades vigentes.
:Estado: investigación del 2026-11-29 (instrucción ehangor 1.4.1, Partes XII a XVII, §69 a §97). Análisis estático de código y documentación, y consulta de metadatos públicos de Hugging Face sin descargar pesos. **No se compiló ni se ejecutó ningún runtime y no se midió nada en un dispositivo:** ninguna cifra de este documento es un resultado experimental propio, salvo las comprobaciones de tamaño y SHA-256 contra los metadatos publicados (§7). No es una decisión, una selección de runtime o de modelo, ni una arquitectura de ehangor. **Ampliado el 2026-11-29 (instrucción ehangor 1.4.2, Parte XVIII, §96 a §99):** §19 reconsidera la disposición del §12.5 con una matriz contractual de 19 responsabilidades frente al código de ehangor (``f797d18``), sin ejecución nueva.
:Fuentes: once clones de referencia en ``/tmp/ref141/`` con su commit (§1); el catálogo móvil de VoiceBlueprintPro (``mobile/contract/models.json`` en ``e9a2a637d8710dfa7106c988c50be9525ce6d768``), que es el origen de las cifras del §75 de la instrucción; la API pública de Hugging Face (``/api/models/<repo>/revision/<rev>?blobs=true``) y las fichas de modelo; los archivos ``LICENSE`` publicados; la documentación web de ONNX Runtime; y las autoridades de ehangor citadas en cada sección. Para el §19 (1.4.2): OGAM ``25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90``, SmolChat-Android ``af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3``, el código y las pruebas de ehangor en ``f797d18`` y las investigaciones de la 1.4.2 citadas en su §19.1. Solo se citan rutas, líneas y símbolos; no se copia código.
:Relación con ehangor: insumo de C16 (Procesamiento), UC-33 a UC-39 y SUP-P10 (propuesto), del :doc:`diseño, §18 </architecture/03-target-architecture-and-evolution>` y de los riesgos R-37 a R-39 y R-42. Complementa, sin sustituirla, la :doc:`matriz tecnológica del análisis de requisitos, §16.6 </requirements/requirements-analysis>` y el estudio de VoiceBlueprintPro de la misma instrucción.

1. Método, evidencia y referencias
----------------------------------

1.1 Clasificación de la evidencia
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Cada hallazgo declara su clase (instrucción 1.4.1, §21). Las abreviaturas se usan en las tablas:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Abreviatura
     - Clase
     - Qué prueba
   * - AP
     - Afirmación del proyecto
     - Que el proyecto lo declara (README, anuncio); no que funcione
   * - OD
     - Observación documental
     - Que un documento técnico, una ficha o un metadato publicado lo dice
   * - OC
     - Observación de código
     - Que el código o una cabecera lo contiene (``ruta:línea``, símbolo); no que se ejecute así
   * - PT
     - Prueba existente no ejecutada
     - Que hay una prueba que lo cubre; no que pase
   * - VM
     - Verificación de metadatos (propia)
     - Comparación ejecutada de tamaño y SHA-256 contra la API de Hugging Face en una revisión fijada; no descarga pesos
   * - II
     - Inferencia del investigador
     - Deducción razonada; puede ser falsa
   * - EA / PC
     - Evaluación de aplicabilidad / propuesta candidata
     - Juicio sobre ehangor; no aprobado

No hay en este documento pruebas ejecutadas de runtimes ni resultados experimentales en dispositivo: la cualificación experimental corresponde a otro responsable de la misma instrucción (Parte XVIII).

1.2 Referencias investigadas
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Clones del 2026-11-29 con ``--depth 1 --filter=blob:none``; salvo omnivoice.cpp y cactus (completos, son pequeños) se usó *sparse checkout* sobre README, ``docs/``, bindings, ejemplos, cabeceras públicas y archivos de construcción. Profundidad 1: no hay historial; ninguna afirmación depende de él.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Referencia
     - URL y ubicación local
     - Commit (rama por defecto)
     - Licencia del repositorio
     - Disposición
   * - llama.cpp
     - ``https://github.com/ggml-org/llama.cpp``; ``/tmp/ref141/llama.cpp``
     - ``918fe468dbaae80bcdaf975c1b368023f2578ead`` (2026-11-28)
     - MIT (``LICENSE``)
     - EXTENDS_EXISTING (§16.6 ya lo nombra por VoiceStudio y Edge0)
   * - whisper.cpp
     - ``https://github.com/ggml-org/whisper.cpp``; ``/tmp/ref141/whisper.cpp``
     - ``79b11911d9d38c4be2fc7dc8b4efeff3324c090f`` (2026-11-26)
     - MIT
     - EXTENDS_EXISTING
   * - sherpa-onnx
     - ``https://github.com/k2-fsa/sherpa-onnx``; ``/tmp/ref141/sherpa-onnx``
     - ``4ef1e51d7f177e426bf5e72243604b1249ec315c`` (2026-11-28)
     - Apache-2.0
     - EXTENDS_EXISTING
   * - LiteRT-LM
     - ``https://github.com/google-ai-edge/LiteRT-LM``; ``/tmp/ref141/LiteRT-LM``
     - ``8ae00588de12a6b1ad30d06b6701da5ae67e0935`` (2026-11-28; README: v0.20.0)
     - Apache-2.0
     - NEW_CANDIDATE (alternativa por cualificar)
   * - ExecuTorch
     - ``https://github.com/pytorch/executorch``; ``/tmp/ref141/executorch``
     - ``48afcd7b824eb6e1a8e82c5916699c9a0812fa28`` (2026-11-27)
     - BSD (``LICENSE``)
     - NEW_CANDIDATE (alternativa por cualificar)
   * - ONNX Runtime
     - ``https://github.com/microsoft/onnxruntime``; **sin clon**
     - No obtenido: ``git clone`` falló («could not read Username») y la sesión no tiene acceso al repositorio; solo documentación web
     - No verificada en esta ejecución
     - UNVERIFIED (código); EXTENDS_EXISTING (como dependencia de sherpa-onnx)
   * - MLC LLM
     - ``https://github.com/mlc-ai/mlc-llm``; ``/tmp/ref141/mlc-llm``
     - ``ca6274826acda36fc87c9f40218a8819318ff6bb`` (2026-11-21)
     - Apache-2.0
     - NEW_CANDIDATE (alternativa por cualificar)
   * - MNN
     - ``https://github.com/alibaba/MNN``; ``/tmp/ref141/MNN`` (clon de otro responsable de la instrucción, solo leído)
     - ``73d5297bc3cfa9ad274488aec25e6cb1acc7d474`` (2026-11-27)
     - Apache-2.0 (``LICENSE.txt``)
     - NEW_CANDIDATE (alternativa por cualificar)
   * - MLX
     - ``https://github.com/ml-explore/mlx``; ``/tmp/ref141/mlx``
     - ``6f36d7e7e099bc7927a0ac62f77e32d2bfa9359b`` (2026-11-29)
     - MIT
     - DEFERRED (solo Apple silicon y CUDA en Linux)
   * - MLX Swift
     - ``https://github.com/ml-explore/mlx-swift``; ``/tmp/ref141/mlx-swift``
     - ``00afc1ddefbd31b5440d6423ae7ad34941e13108`` (2026-11-17)
     - MIT
     - DEFERRED (iOS sin cualificar, R-31)
   * - Cactus
     - ``https://github.com/cactus-compute/cactus``; ``/tmp/ref141/cactus``
     - ``bb6ee020e6139b1fbd782fb6d7a9ecca4c80025b``
     - Apache-2.0, binarios precompilados incluidos (README, «License»)
     - NOT_APPLICABLE en su forma actual (§5.2)
   * - omnivoice.cpp
     - ``https://github.com/ServeurpersoCom/omnivoice.cpp``; ``/tmp/ref141/omnivoice.cpp``
     - ``a650381a67905fd6ad08b323ed026b042a07b623`` (2026-11-17). VoiceBlueprintPro fija ``886fc079838ca7400cb2b42b36e2a65aa1daabe8`` (``backend/engines/omnivoice_gguf/quant_map.json``, ``_meta``)
     - MIT
     - EXTENDS_EXISTING (§16.6 cita OmniVoice en VoiceBlueprintPro)

**Identificación de omnivoice.cpp (§72):** la referencia upstream se identificó en VoiceBlueprintPro, no se dedujo: ``backend/engines/omnivoice_gguf/README.md:22`` («Runtime source») y ``scripts/build-omnivoice-tts.sh:79`` (``git clone --recurse-submodules``). Es un port C++17/GGML de ``k2-fsa/OmniVoice`` (README de omnivoice.cpp, primera sección).

Los repositorios de referencia no se modificaron. Presupuesto de disco usado por los clones propios: unos 170 MB.

2. Fundamentos (Parte XII)
--------------------------

.. _knowledge-base-research-on-device-inference-analysis-glossary:

2.1 Glosario diferenciado (§69)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Definiciones de trabajo propias (II), contrastadas con el uso que hacen las referencias. Ningún término es sinónimo de otro: cada uno responde a una pregunta distinta (dónde, quién administra, qué conectividad, cómo se adapta).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Término
     - Pregunta que responde
     - Definición de trabajo
     - No es
     - Uso observado
   * - On-device AI
     - ¿En qué equipo ocurre la inferencia?
     - En el mismo dispositivo en que el Usuario usa la aplicación (teléfono, portátil)
     - Inferencia en otro equipo del Usuario, aunque esté en su casa
     - ExecuTorch, «running AI locally on phones, wearables, laptops» (README, primera sección, AP); whisper.cpp, «fully offline, on-device» en un iPhone 13 (README, AP)
   * - Edge AI
     - ¿Dónde está respecto del origen de los datos?
     - Cerca del origen o del consumo de los datos (dispositivo, pasarela, equipo de la red local), por oposición a un centro de datos remoto
     - Una garantía de privacidad ni de funcionamiento sin red
     - LiteRT-LM y Google AI Edge usan «edge» para dispositivo y navegador (README, AP)
   * - Local AI
     - ¿En qué infraestructura?
     - En infraestructura del Usuario o bajo su control físico: el dispositivo o un equipo propio de su red
     - Necesariamente on-device: un PC propio que atiende al teléfono es local, no on-device
     - llama.cpp: «locally and in the cloud» (README, «Description», AP)
   * - Local-first AI
     - ¿Qué se prioriza?
     - Política: preferir el procesamiento y el control locales cuando satisfacen calidad y recursos, sin prohibir otras modalidades autorizadas (§80)
     - Una técnica ni un lugar de ejecución
     - EA: coincide con NEED-07 («sin depender de servicios innecesarios»)
   * - Offline AI
     - ¿Funciona sin Internet?
     - Capacidad de completar la operación sin conectividad externa, una vez obtenidos los modelos
     - On-device: un equipo vinculado por la red local puede funcionar sin Internet; un modelo on-device que se descarga en el primer uso no es offline hasta tenerlo
     - Cactus descarga motor y pesos en el primer uso (README, «Install», AP)
   * - Self-hosted AI
     - ¿Quién administra la infraestructura?
     - Servidor o servicio que el Usuario instala y administra (en su red o en una nube contratada por él)
     - Proveedor externo; equipo vinculado sin servicio permanente
     - ``llama serve`` (README de llama.cpp), ``tts-server`` de omnivoice.cpp (README, AP)
   * - Hybrid AI
     - ¿Se combinan entornos?
     - Una actividad o un conjunto de actividades usan más de una modalidad (por ejemplo, transcripción on-device y voz en un equipo vinculado)
     - Distributed inference: la combinación puede ser por operación, sin repartir una misma inferencia
     - II
   * - Distributed inference
     - ¿Se reparte una misma inferencia?
     - Una única inferencia (un modelo) se divide entre varios dispositivos o aceleradores (capas, tensores)
     - Repartir operaciones distintas entre equipos
     - llama.cpp: ``llama_supports_rpc`` (``include/llama.h:580``) y ``split_mode`` multi-GPU (``include/llama.h:339``), OC
   * - Inference offloading
     - ¿Se delega trabajo?
     - Delegar una parte o toda la inferencia a otro recurso: GPU del mismo equipo (``n_gpu_layers``) u otro equipo
     - Siempre remoto: en llama.cpp el término es local (``n_gpu_layers``, ``include/llama.h:338``; ``offload_kqv``)
     - OC
   * - Hardware-aware inference
     - ¿Se adapta al hardware?
     - Elegir kernels, variantes de biblioteca o backend según capacidades detectadas (instrucciones, GPU, NPU)
     - Resource-aware: el hardware puede existir y estar ocupado
     - whisper.android carga ``libwhisper_v8fp16_va.so`` si ``/proc/cpuinfo`` declara fp16 (``LibWhisper.kt:97-128``); llama.android compila ``GGML_CPU_ALL_VARIANTS`` y elige en tiempo de ejecución (``build.gradle.kts:33-34``), OC
   * - Resource-aware inference
     - ¿Se adapta a los recursos disponibles ahora?
     - Admitir, diferir o ajustar la ejecución según memoria libre, presión, batería, temperatura y trabajos concurrentes
     - Reducir calidad en silencio (§89)
     - VoiceBlueprintPro exige ``min_ram_gb`` ≥ 6 para clonación y traducción en su catálogo (``scripts/export_mobile_models.py:112``, OC)

**Teléfono frente a otro equipo del Usuario (§69):** «local» abarca los dos; «on-device» solo el primero. Un teléfono que pide una transcripción a su PC realiza inferencia local, no on-device, y depende de la red local aunque no de Internet. La distinción importa para los perfiles (§82) y para la admisión (§89): en el segundo caso los pesos no están en el teléfono.

.. _knowledge-base-research-on-device-inference-analysis-ai-need:

2.2 Actividades que necesitan inferencia (§70)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La IA es una capacidad habilitadora de algunas actividades, no el producto (EA, coherente con C16 y NEED-05). La columna «Sin LLM generalista» indica una alternativa especializada verificada en las referencias.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Actividad
     - ¿Necesita inferencia?
     - Alternativa sin IA o especializada
     - Sin LLM generalista
     - Autoridad de ehangor
   * - Reproducción
     - No
     - Reproductor o aplicación externa
     - Sí
     - C19 (candidata); C04
   * - Selección de pista de audio
     - No
     - Metadatos del contenedor (ffprobe)
     - Sí
     - C19
   * - Importación de subtítulos
     - No
     - Lectura de SRT o VTT
     - Sí
     - UC-24 (información complementaria)
   * - Consulta de transcripciones
     - No
     - Lectura del resultado
     - Sí
     - C04
   * - Búsqueda exacta
     - No
     - Búsqueda textual o índice de texto completo
     - Sí
     - C17
   * - Transcripción
     - Sí (o resultado importado)
     - ASR especializado: Whisper, Zipformer, Parakeet (§3)
     - Sí
     - UC-33
   * - Traducción
     - Sí (o resultado importado)
     - MT especializada (MarianMT por par de idiomas; NLLB y M2M100 multilingües) o LLM
     - Sí: MarianMT, NLLB, M2M100 (§3)
     - UC-34
   * - Subtítulos desde transcripción
     - No para el formato; sí para la transcripción o traducción previas
     - Segmentación determinista con límites de línea y duración (whisper.cpp ``max_len``, ``split_on_word``, ``include/whisper.h:512-513``)
     - Sí
     - UC-36
   * - Generación de voz
     - Sí
     - TTS especializado (Piper, Kokoro, Kitten, Supertonic)
     - Sí
     - UC-37
   * - Clonación de voz
     - Sí, y **condicionada al consentimiento** del titular de la voz
     - Modelos de clonación (OmniVoice, Pocket TTS, ZipVoice)
     - Sí
     - UC-37, UC-43 (candidato)
   * - Identificación de hablantes
     - Sí
     - Diarización especializada (pyannote, Sortformer; sherpa-onnx)
     - Sí
     - UC-33 (atributo de la especificación, diseño §18.2)
   * - Separación de audio
     - Sí
     - Demucs; Spleeter y UVR en sherpa-onnx
     - Sí
     - UC-38 (doblaje)
   * - Detección de voz
     - Sí, con modelo diminuto (Silero VAD, unos 2 MB)
     - Umbral de energía como alternativa sin modelo (II)
     - Sí
     - UC-33 (preparación)
   * - Resumen
     - Sí
     - Modelo especializado o LLM pequeño; resumen extractivo sin IA generativa como alternativa (II)
     - Parcial
     - UC-35
   * - Búsqueda semántica
     - Sí, si se pide semántica
     - Embeddings (EmbeddingGemma, MiniLM multilingüe) o búsqueda textual
     - Sí
     - Sin caso de uso (CAP-AI-12 de la instrucción)
   * - Comprensión visual
     - Sí
     - OCR (Tesseract, PaddleOCR) para texto en imagen; VLM solo si se necesita descripción
     - Sí para texto en imagen
     - Sin caso de uso (CAP-AI-11 de la instrucción)

**Disposición:** ALREADY_COVERED en lo esencial por C16, UC-33 a UC-38 y el principio de no depender de servicios innecesarios (NEED-07); EXTENDS_EXISTING en la observación de que cada actividad tiene alternativa especializada sin LLM generalista, y de que el resultado importado (UC-24) es una alternativa de primera clase a la inferencia (§80).

3. Familias de modelos (§71)
----------------------------

Ejemplos verificados, no aprobados. «Revisión» es el commit del repositorio de Hugging Face consultado; «Tamaño» es la suma publicada de los archivos citados (VM u OD), no la memoria de inferencia. La licencia es la de los **pesos** según la ficha o el ``LICENSE`` publicado; no se deduce de la del runtime.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Familia
     - Responsabilidad
     - Modelo exacto (repositorio, revisión)
     - Formato y tamaño publicado
     - Licencia de pesos
     - Observaciones
   * - ASR
     - Voz a texto
     - ``openai/whisper-tiny`` (``169d4a43``), ``openai/whisper-base`` (``e37978b9``); conversiones sherpa-onnx ``csukuangfj/sherpa-onnx-whisper-tiny`` (``65176e2d``) y ``-base`` (``bb53ee20``)
     - safetensors F32: 151 MB (37,8 M parámetros) y 290 MB (72,6 M); ONNX int8: 103,6 MB y 160,6 MB; GGML de whisper.cpp: 75 MiB y 142 MiB (README)
     - Ficha HF: apache-2.0; ``openai/whisper`` ``LICENSE``: MIT; conversiones sherpa: sin licencia declarada (VoiceBlueprintPro las clasifica «NOASSERTION»)
     - Multilingüe; ventana fija de 30 s (``WHISPER_CHUNK_SIZE``, ``include/whisper.h:36``)
   * - ASR
     - Voz a texto en flujo
     - ``csukuangfj/sherpa-onnx-streaming-zipformer-en-20M-2023-02-17`` (``d42f2d9f``)
     - ONNX int8, 43,6 MB (encoder 42,8 MB)
     - apache-2.0 (ficha)
     - Solo inglés: no sirve para español sin otro modelo
   * - ASR
     - Voz a texto
     - ``nvidia/parakeet-tdt-0.6b-v3`` (``541d1f99``); ``csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8`` (``ed5d7456``)
     - safetensors F32 2,51 GB (627 M parámetros); GGUF q8_0 714 MB; ONNX int8 unos 670 MB
     - cc-by-4.0
     - whisper.cpp incluye ``examples/parakeet-cli`` y ``models/convert-parakeet-to-ggml.py`` (OC); la conversión trae ``test_wavs/es.wav``
   * - MT
     - Traducción
     - ``Helsinki-NLP/opus-mt-en-es`` (``5bc4493d``), ``opus-mt-es-en`` (``c96e2c53``)
     - PyTorch 312 MB por par y dirección; ONNX de ``Xenova/opus-mt-en-es`` unos 210 a 236 MB por archivo
     - apache-2.0
     - Un modelo por par y dirección
   * - MT
     - Traducción multilingüe
     - ``facebook/nllb-200-distilled-600M`` (``f8d333a0``); ``facebook/m2m100_418M`` (``55c2e61b``); ``google/madlad400-3b-mt`` (``fa184c67``)
     - 2,46 GB; 1,94 GB; 11,8 GB F32 y GGUF q4k 1,65 GB
     - NLLB: **cc-by-nc-4.0** (no comercial); M2M100: MIT; MADLAD-400: apache-2.0
     - La licencia de NLLB condiciona su uso comercial (R-37)
   * - LLM
     - Texto general (traducción, resumen)
     - ``Qwen/Qwen3-1.7B`` (``70d244cc``), GGUF ``unsloth/Qwen3-1.7B-GGUF`` (``d7f544ee``); ``Qwen/Qwen3-0.6B``; ``google/gemma-3-1b-it``; ``meta-llama/Llama-3.2-1B-Instruct``; ``HuggingFaceTB/SmolLM2-360M-Instruct``, ``SmolLM3-3B``
     - Qwen3-1.7B: 2 031 739 904 parámetros BF16 (4,06 GB); Q4_K_M 1 107 409 472 bytes; Q8_0 1,83 GB
     - Qwen3 y SmolLM: apache-2.0; Gemma: términos Gemma, acceso con aceptación manual; Llama 3.2: licencia comunitaria, acceso con aceptación
     - VoiceBlueprintPro: «translation quality is not guaranteed» (``models.json``, notas de licencia de ``qwen3-1-7b-q4-k-m``, OD)
   * - TTS
     - Texto a voz
     - Piper: ``csukuangfj/vits-piper-en_US-lessac-medium`` (``83f74707``); voces de ``rhasspy/piper-voices`` (``7d191292``)
     - ONNX 63,2 MB más datos de eSpeak NG; voces en español de 21 a 114 MB (``es_ES-davefx-medium`` 63,2 MB; ``es_MX-claude-high`` 63,1 MB)
     - Voces: ficha «mit», pero el conjunto Lessac remite a su propia licencia de datos; datos de eSpeak NG: GPL-3.0; runtime original ``rhasspy/piper``: MIT (archivado); sucesor ``OHF-Voice/piper1-gpl``: GPL-3.0
     - La licencia de la voz, la del motor y la de los datos de fonemización son tres cosas (§12)
   * - TTS
     - Texto a voz
     - Kokoro: ``hexgrad/Kokoro-82M`` (``f3ff3571``), conversión ``csukuangfj/kokoro-int8-multi-lang-v1_1`` (``155831f1``); Kitten: ``KittenML/kitten-tts-mini-0.1`` (``01d5d9ef``), conversión ``csukuangfj/kitten-mini-en-v0_1-fp16`` (``2472be3b``); Supertonic: ``Supertone/supertonic-3`` (``3cadd1ee``), conversión ``csukuangfj2/sherpa-onnx-supertonic-3-tts-int8-2026-05-11`` (``cca5a0e6``)
     - Kokoro pth 327 MB, int8 multi 177,2 MB; Kitten ONNX 166 MB, fp16 166,9 MB; Supertonic ONNX original unos 398 MB, int8 145,3 MB
     - Kokoro y Kitten: apache-2.0 (más eSpeak NG GPL-3.0 en la conversión); Supertonic: openrail (original) y MIT (conversión)
     - La conversión de Kokoro elegida por VoiceBlueprintPro admite inglés y mandarín, no español (notas de ``kokoro-multi-int8``, OD)
   * - Clonación de voz
     - Voz condicionada por una referencia; **solo con consentimiento**
     - OmniVoice: ``k2-fsa/OmniVoice`` (``3fc979d1``), GGUF ``Serveurperso/OmniVoice-GGUF`` (revisión fijada por VoiceBlueprintPro ``36160938``; actual ``01709416``)
     - safetensors 2,45 GB (612,6 M parámetros F32) más tokenizer de audio 806 MB; GGUF base Q8_0 656,4 MB, tokenizer F32 734,3 MB
     - **CC-BY-NC** para el modelo preentrenado (README de ``k2-fsa/OmniVoice``, «License»: por los datos de entrenamiento); código Apache-2.0. La ficha GGUF decía apache-2.0 en ``36160938`` y dice cc-by-nc-4.0 en ``01709416`` (§11, CONFLICT)
     - 646 idiomas según omnivoice.cpp (README, AP)
   * - Clonación de voz
     - Voz condicionada; **solo con consentimiento**
     - Pocket TTS: ``kyutai/pocket-tts`` (``db04f0e6``), conversión ``csukuangfj2/sherpa-onnx-pocket-tts-int8-2026-01-26`` (``e715955c``); ZipVoice: ``k2-fsa/ZipVoice`` (``889dd609``)
     - Pocket: checkpoints actuales de 24 capas 1,30 GB (inglés) y 672 MB (español, portugués); conversión int8 198,3 MB. ZipVoice: ``model.pt`` 491 MB; distill int8 186,9 MB (con vocoder Vocos de 54,2 MB)
     - Pocket: cc-by-4.0, acceso con aceptación automática; la conversión añade una restricción no comercial en su README (OD de VoiceBlueprintPro). ZipVoice: Apache-2.0; Vocos MIT; eSpeak NG GPL-3.0
     - La conversión de 198 MB no representa a la familia: el upstream publica ya modelos mayores y otros idiomas
   * - Diarización
     - Segmentar por hablante
     - ``pyannote/speaker-diarization-3.1`` (``84fd2591``), ``pyannote/speaker-diarization-community-1`` (``3533c8cf``); ``csukuangfj/sherpa-onnx-pyannote-segmentation-3-0`` (``9403a690``); ``nvidia/diar_sortformer_4spk-v1`` (``2617bffb``)
     - community-1: segmentación 5,9 MB y embedding 26,6 MB; sherpa int8 1,5 MB; Sortformer 494 MB
     - pyannote 3.1: MIT; community-1: cc-by-4.0 (ambos con acceso con aceptación); código ``pyannote-audio``: MIT; Sortformer: **cc-by-nc-4.0**
     - sherpa-onnx tiene ``SherpaOnnxOfflineSpeakerSegmentationPyannoteModelConfig`` (``c-api.h``, OC)
   * - Separación de fuentes
     - Separar voz, música y efectos
     - Demucs (``facebookresearch/demucs``); Spleeter y UVR en sherpa-onnx
     - No consultado en Hugging Face (Demucs se distribuye fuera de él)
     - Demucs, código: MIT (``LICENSE``); pesos: no verificado
     - sherpa-onnx: ``SherpaOnnxOfflineSourceSeparationSpleeterModelConfig`` y ``...UvrModelConfig`` (``c-api.h:4920-4932``, OC)
   * - Embeddings
     - Representación semántica
     - ``google/embeddinggemma-300m`` (``57c266a7``) y GGUF ``unsloth/embeddinggemma-300m-GGUF``; ``sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`` (``e8f8c211``); ``Qwen/Qwen3-Embedding-0.6B`` (``97b0c614``)
     - EmbeddingGemma: 302,9 M parámetros, F32 1,21 GB, Q8_0 329 MB, Q4_0 278 MB; MiniLM: 117,7 M, 471 MB; Qwen3-Embedding: 595,8 M, 1,19 GB
     - EmbeddingGemma: términos Gemma, aceptación manual; MiniLM y Qwen3-Embedding: apache-2.0
     - LiteRT-LM tiene ``EmbeddingEngine`` (``kotlin/.../EmbeddingEngine.kt``, OC)
   * - VLM
     - Imagen y texto
     - ``Qwen/Qwen3-VL-2B-Instruct`` (``89644892``); ``Qwen/Qwen2.5-VL-3B-Instruct`` (``66285546``); ``HuggingFaceTB/SmolVLM2-256M-Video-Instruct`` (``9cda5c16``); ``google/gemma-3n-E2B-it-litert-lm`` (``c03b6f60``)
     - Qwen3-VL-2B: 2,13 G parámetros, 4,26 GB; SmolVLM2: 256 M, 1,03 GB; Gemma 3n E2B ``.litertlm`` int4: 3,66 GB
     - Qwen3-VL: apache-2.0; **Qwen2.5-VL-3B: «qwen-research»**, no apache; SmolVLM2: apache-2.0; Gemma 3n: términos Gemma
     - Dentro de una misma familia la licencia cambia por tamaño y versión
   * - OCR
     - Texto en imagen
     - Tesseract; ``PaddlePaddle/PP-OCRv5_mobile_rec`` (``682f2053``)
     - PP-OCRv5 mobile rec: 16,5 MB
     - Tesseract: Apache-2.0; PaddleOCR: Apache-2.0
     - Sin runtime de los inventariados: dependen de su propio motor (II)
   * - VAD
     - Detectar voz
     - Silero VAD (``onnx-community/silero-vad``, ``e71cae96``); TEN VAD en sherpa-onnx (``SherpaOnnxTenVadModelConfig``)
     - ONNX unos 2,2 MB
     - Silero: MIT (``LICENSE`` de ``snakers4/silero-vad``)
     - whisper.cpp la usa para recortar el audio antes de transcribir (README, «Voice Activity Detection», OD)

**Hallazgos de familia (II salvo indicación):**

- Una familia no tiene un tamaño ni una licencia: los dos dependen del modelo, la revisión, la conversión y los archivos auxiliares (Qwen2.5-VL-3B frente a Qwen3-VL-2B; Pocket TTS de 198 MB frente a 1,30 GB).
- La conversión a otro formato es un artefacto distinto, con licencia a veces distinta o no declarada (conversiones sherpa de Whisper sin ``LICENSE``; Pocket TTS con una restricción añadida en el README).
- Cuatro ejemplos de la instrucción tienen pesos **no comerciales** o restringidos en la revisión vigente: NLLB, OmniVoice, Sortformer y, según su conversión, Pocket TTS. Es un hecho de licencia, no una exclusión: la disposición la decide el Responsable (R-37).

4. Runtimes (§72 y §73)
-----------------------

4.1 Catálogo: finalidad, modelos, formatos, plataformas y backends
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Lo que un runtime declara admitir no prueba que un modelo concreto funcione en un dispositivo concreto (§74).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Runtime
     - Finalidad y modelos
     - Formatos y cuantizaciones
     - Plataformas
     - Backends (CPU, GPU, NPU)
     - Lenguajes y bindings
     - Evidencia
   * - llama.cpp
     - LLM y LLM multimodales sobre ggml (README, «Description»); modelos convertidos con ``convert_hf_to_gguf.py``
     - GGUF; F32, F16, BF16, Q8_0, k-quants (Q2_K a Q6_K), i-quants (IQ1_S a IQ4_NL) (``tools/quantize/README.md``)
     - Windows, Linux, macOS, Android (Gradle o Termux, ``docs/android.md``), iOS, visionOS y tvOS por XCFramework (``build-xcframework.sh``)
     - CPU (NEON, AVX, KleidiAI, SME2); GPU: Metal, CUDA, HIP, MUSA, Vulkan, SYCL, OpenCL, WebGPU; aceleradores: CANN, Hexagon, OpenVINO, zDNN (``docs/build.md``, secciones)
     - C (``include/llama.h``); Kotlin por JNI (``examples/llama.android``); Swift (``examples/llama.swiftui``)
     - OD, OC
   * - whisper.cpp
     - ASR Whisper; además Parakeet (``examples/parakeet-cli``) y VAD Silero
     - GGML ``.bin``; F16/F32 mixto; cuantización entera (README, «Quantization»)
     - macOS, iOS, Android, Linux, FreeBSD, WebAssembly, Windows (README, «Supported platforms»)
     - CPU (NEON, AVX, VSX); Metal; Core ML del encoder en el ANE; CUDA, Vulkan, ROCm, OpenVINO, NPU Ryzen AI, Ascend, Moore Threads (README)
     - C (``include/whisper.h``); Java, Go, Ruby, JavaScript (``bindings/``); Kotlin por JNI (``examples/whisper.android``); Objective-C y Swift (``examples/whisper.objc``, ``whisper.swiftui``)
     - OD, OC
   * - sherpa-onnx
     - Habla: ASR en flujo y fuera de línea, TTS, diarización, VAD, separación, identificación de idioma, alineación forzada (README, «Introduction»)
     - ONNX (sobre ONNX Runtime 1.28.2 por omisión, ``build-ios.sh:9``); int8, fp16 según la conversión
     - Android, iOS, Windows, macOS, Linux, HarmonyOS; x64, x86, arm64, arm32, riscv64 (README, tabla)
     - CPU; proveedores de ONNX Runtime (``provider``: ``cpu``, ``cuda``, ``coreml``, ``c-api.h:257``); NPU: RKNN, QNN, Ascend, Axera, OpenVINO (README)
     - C, C++, Python, JavaScript, Java, C#, Kotlin, Swift, Go, Dart, Rust, Pascal; Flutter y Tauri (README)
     - OD, OC
   * - LiteRT-LM
     - Orquestación de LLM sobre LiteRT (Gemma, Llama, Phi-4, Qwen; README, AP); visión y audio
     - ``.litertlm``; int4 en los modelos publicados; variantes por SoC (``gemma-4-E2B-it_Google_Tensor_G6.litertlm``)
     - Android, iOS, web, escritorio, IoT (README, AP)
     - ``Backend.CPU``, ``GPU`` y ``NPU`` (``kotlin/java/com/google/ai/edge/litertlm/Config.kt:140-158``)
     - C (``c/engine.h``), C++, Kotlin (estable), Python, Swift y JavaScript (vista previa), Flutter (comunidad) (README)
     - OD, OC
   * - ExecuTorch
     - Modelos PyTorch exportados con ``torch.export``; LLM, voz (Parakeet, Voxtral, Sortformer), visión (README, AP)
     - ``.pte`` por destino; compatibilidad de ``.pte`` estable durante al menos una versión siguiente (README, «Why ExecuTorch»)
     - Android, iOS, macOS, Linux, Windows, navegador, microcontroladores (README, tabla)
     - Android: XNNPACK, Vulkan, Qualcomm, MediaTek, Samsung; iOS: XNNPACK, Core ML, MLX experimental (README, tabla)
     - C++, Python, Swift/Objective-C, Kotlin/Java, JavaScript; JNI en ``extension/android/jni/``
     - OD, OC
   * - ONNX Runtime
     - Grafos ONNX generales
     - ONNX; operadores cuantizados con escalas constantes en XNNPACK (documentación del proveedor XNNPACK)
     - Según el proveedor; XNNPACK para Android, iOS, Windows y Linux
     - Proveedores: CPU, CUDA, TensorRT, DirectML, OpenVINO, QNN, NNAPI, Core ML (vista previa), XNNPACK, WebGPU; ROCm deprecado (onnxruntime.ai, «Execution Providers»)
     - Paquetes Maven y CocoaPods con XNNPACK (documentación)
     - OD (sin código)
   * - MLC LLM
     - LLM compilados con TVM; API compatible con OpenAI (README)
     - Pesos convertidos y biblioteca compilada por modelo; ``q0f16``, ``q0f32``, ``q3f16_1``, ``q4f16_1``, ``q4f32_1``, ``q4f16_awq`` (``docs/compilation/configure_quantization.rst:21``)
     - Linux, Windows, macOS, iOS, Android, navegador (README, tabla)
     - GPU: Vulkan, CUDA, ROCm, Metal, OpenCL en Android, WebGPU (README)
     - Python, JavaScript, Swift (``ios/MLCSwift``), Kotlin/Java (``android/mlc4j``)
     - OD, OC
   * - MNN
     - Inferencia general y LLM (MNN-LLM), difusión
     - Formato propio convertido desde TensorFlow, Caffe, ONNX y TorchScript; FP16 e Int8 (README, «Key Features»)
     - iOS 8+, Android 4.3+, embebidos POSIX (README, AP)
     - CPU (ARM, x64); Metal, OpenCL, Vulkan, CUDA; Hexagon desde 3.6.1 (README, «News», AP)
     - C++, Python; aplicaciones Android e iOS en ``apps/``
     - OD (clon de otro responsable)
   * - MLX y MLX Swift
     - Marco de arreglos para aprendizaje automático en Apple silicon; LLM y VLM en ``mlx-swift-lm`` (fuera de este clon)
     - safetensors; cuantización con ``QuantizedLinear`` (``running-on-ios.md``)
     - macOS, iOS en Apple silicon; Linux con CUDA o solo CPU (README de MLX, «Installation»)
     - CPU y GPU Metal con memoria unificada; CUDA en Linux
     - Python, C++, C, Swift
     - OD
   * - Cactus
     - Paquete Python con modelos propios (Needle, Whistle, Mirage) y adaptador MLX (README)
     - Pesos propios descargados en el primer uso
     - Python 3.9+; MLX solo Apple silicon y macOS 26
     - No investigado
     - Python; el SDK general anterior pasó a ``cactus-engine`` y a la rama ``legacy`` (README)
     - AP
   * - omnivoice.cpp
     - TTS OmniVoice con clonación y diseño de voz (README)
     - GGUF; backbone Q8_0, tokenizer de audio en su tipo nativo (README, «Model conversion»)
     - Linux, Windows (``buildcuda.cmd``, ``buildvulkan.cmd``), macOS (Metal); Android solo por Termux (``buildtermux.sh``), sin aplicación
     - CPU, CUDA, ROCm, Metal, Vulkan, SYCL (``buildsycl.sh``)
     - ABI C de un solo encabezado (``src/omnivoice.h``), consumible por ctypes, bindgen y cgo (README, «Embedding the library»); biblioteca compartida con ``OMNIVOICE_SHARED``
     - OD, OC

4.2 Ciclo de ejecución: carga, memoria, cancelación, concurrencia, liberación y errores
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

«No investigado» significa que no se buscó o no se encontró en los archivos leídos; no significa que no exista.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Runtime
     - Carga y memoria
     - Cancelación
     - Concurrencia
     - Liberación y errores
     - Pruebas y benchmarks
   * - llama.cpp
     - ``llama_load_mode``: ``MMAP``, ``MLOCK``, ``DIRECT_IO`` (``include/llama.h:208-215``); lectura perezosa de tensores (``llama_lazy_mode``, l. 220-224); ``no_alloc`` simula asignaciones sin cargar (l. 366); ``progress_callback`` aborta la carga devolviendo ``false`` (l. 350-353); ``ggml_backend_dev_memory`` informa memoria libre y total por dispositivo (``ggml/include/ggml-backend.h:190``)
     - ``abort_callback`` en ``llama_decode``: **«currently works only with CPU execution»** (``include/llama.h:412-416``)
     - ``n_threads`` y ``n_threads_batch`` (l. 1118); varias secuencias por contexto (``llama_state_seq_*``, l. 889-957)
     - ``llama_free`` y ``llama_model_free`` (l. 562, 569); estado guardable por secuencia (``llama_state_seq_save_file``, l. 910)
     - Tabla de rendimiento por cuantización en ``tools/quantize/README.md`` (hardware no indicado); ``tools/quantize/tests.sh`` (PT)
   * - whisper.cpp
     - Memoria declarada: tiny 75 MiB en disco, unos 273 MB en memoria; base 142 MiB y unos 388 MB (README, «Memory usage»); «Zero memory allocations at runtime» (README, AP)
     - ``abort_callback`` en ``whisper_full_params`` (``include/whisper.h:578``); el JNI de ``examples/whisper.android`` no lo expone (OC, ``jni.c`` sin ``abort``)
     - ``whisper_full_parallel`` con ``n_processors`` (l. 625-630); en Android, un solo hilo de despacho (``LibWhisper.kt:16``)
     - ``whisper_free`` (l. 272)
     - ``models/for-tests-ggml-*.bin`` (PT); ``examples/bench``
   * - sherpa-onnx
     - Rutas de modelo y ``num_threads`` por configuración
     - Retrollamada de generación de TTS: «Return 0 to stop early» (``c-api.h:2528-2537``)
     - Un objeto por modelo; no investigado más allá
     - ``SherpaOnnxDestroy...``; en JNI, ``SafeJNI`` convierte excepciones C++ en excepciones Java (``sherpa-onnx/jni/common.h:191-207``)
     - No investigado
   * - LiteRT-LM
     - No investigado en detalle
     - ``litert_lm_conversation_cancel_process`` solo solicita: la retrollamada puede seguir ejecutándose y la conversación **no se reutiliza** (``c/conversation.h:733-748``; ``c/engine.h:110-116``)
     - Las retrollamadas corren en hilos de la biblioteca compartidos por el motor; ejecución de un solo hilo opcional (``c/engine.h:100-108``)
     - Último error por hilo (``c/engine.h:117-121``); ``LiteRtLmJniException`` en Kotlin
     - Pruebas ``*_test.cc`` en ``c/`` (PT); ``Benchmark.kt``
   * - ExecuTorch
     - Selección de operadores y kernels al construir (README, «selective build»)
     - ``stop()`` del ejecutor LLM por JNI (``extension/android/jni/jni_layer_llama.cpp:570``)
     - No investigado
     - No investigado
     - ETDump y ETRecord para perfilar (README)
   * - MLC LLM
     - ``estimated_device_memory_bytes`` es solo el tamaño de los parámetros: «treat it as a lower bound» (``docs/compilation/model_artifact_manifest.rst:88-91``)
     - Función ``abort`` del motor JSON FFI (``android/mlc4j/.../JSONFFIEngine.java:32``)
     - No investigado
     - No investigado
     - No investigado
   * - MLX Swift
     - Caché de búferes limitada por ``Memory.cacheLimit``; jetsam termina procesos que usan demasiada memoria en iOS (``Source/MLX/Documentation.docc/Articles/running-on-ios.md``)
     - No investigado
     - No investigado
     - No investigado
     - No investigado
   * - omnivoice.cpp
     - Dos GGUF (base y tokenizer de audio); voces registradas residentes en RAM en ``tts-server`` (README, AP)
     - ``ov_cancel_cb`` cooperativo, consultado **entre fragmentos** de la síntesis larga: granularidad de unos ``chunk_duration_sec`` (``src/omnivoice.h:133-136``)
     - No investigado
     - ``ov_free``, ``ov_audio_free``; códigos de estado (``src/ov-error.h``)
     - ``tests/abi-c.c`` compilado en cada construcción con ``-Werror -pedantic`` (README, PT)

**Hallazgos de runtime:**

- **INF-RT-1 (OC):** la cancelación no es uniforme. llama.cpp solo aborta la decodificación en CPU; omnivoice.cpp cancela entre fragmentos (segundos); LiteRT-LM solicita y obliga a desechar la conversación; sherpa-onnx detiene la TTS desde la retrollamada; el JNI de ejemplo de whisper.cpp no ofrece cancelación. Confirma el :doc:`diseño, §18.4 </architecture/03-target-architecture-and-evolution>` («Cancelación de inferencia»: pedir, cancelación cooperativa, terminación efectiva y liberación son pasos distintos). **ALREADY_COVERED**, con evidencia nueva.
- **INF-RT-2 (OD):** las cifras de memoria publicadas son cotas o estimaciones de distinto alcance: MLC llama «cota inferior» a la de parámetros; whisper.cpp publica memoria total aproximada; llama.cpp dice que «memory and disk requirements are the same» para modelos cargados enteros (``tools/quantize/README.md:165``), lo que no incluye la caché KV ni el contexto. **EXTENDS_EXISTING** (diseño §18.4, «Tipos de evidencia de recursos»).
- **INF-RT-3 (OC):** el aislamiento de errores nativos en JNI convierte excepciones C++ (``SafeJNI``), pero un fallo de segmentación o un ``abort()`` nativo terminan el proceso entero (II: no hay mecanismo en el código leído que lo evite). **ALREADY_COVERED** por R-33 y el diseño §18.4.

5. Separación de conceptos técnicos (§74)
-----------------------------------------

Ejemplo trazado de punta a punta con el doblaje de VoiceBlueprintPro en escritorio (datos de ``backend/engines/omnivoice_gguf/``, OD); la columna de ehangor indica dónde está ya el concepto.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Concepto
     - Ejemplo verificado
     - No confundir con
     - En ehangor
   * - Capacidad funcional
     - Clonar una voz para doblar
     - El modelo que la realiza
     - C16; UC-37, UC-38
   * - Familia de modelos
     - Clonación de voz (TTS condicionado)
     - Una arquitectura
     - Sin concepto (§3 de este documento)
   * - Arquitectura del modelo
     - Modelo de lenguaje por difusión enmascarada sobre un backbone Qwen3 de 612 M (README de ``k2-fsa/OmniVoice``; README de omnivoice.cpp)
     - El modelo entrenado
     - Sin concepto
   * - Modelo
     - ``k2-fsa/OmniVoice``
     - Sus conversiones
     - DC-18 Modelo de inferencia
   * - Revisión
     - ``3fc979d1`` del original; ``36160938`` de la conversión GGUF fijada
     - La versión del runtime
     - DC-18, identidad «nombre y versión (inferido)»
   * - Pesos
     - ``omnivoice-base-Q8_0.gguf`` (656 395 008 bytes)
     - El formato
     - DC-18 («pesos y configuración»)
   * - Formato
     - GGUF
     - El runtime: un GGUF no es un runtime
     - Diseño §18.5
   * - Cuantización
     - Q8_0 en la base; F32 en el tokenizer de audio
     - El formato
     - Diseño §18.5
   * - Tokenizer
     - Tokenizer de audio (HuBERT, DAC, RVQ) en un GGUF aparte, de 734 MB; en Qwen3 GGUF, el tokenizer de texto va dentro del archivo
     - Un archivo opcional
     - Sin concepto
   * - Configuración
     - ``chunk_duration_sec`` 15 y ``chunk_threshold_sec`` 30 (``src/omnivoice.h:258``)
     - La especificación de procesamiento (BR-55): solo entra si cambia el resultado
     - BR-55 (1)
   * - Runtime
     - omnivoice.cpp ``886fc079``
     - El modelo: llama.cpp no es un modelo
     - Diseño §18.5
   * - Binding
     - Proceso independiente (``SubprocessBackend``) en VoiceBlueprintPro; ABI C ``ov_*`` para embeber
     - El runtime
     - Diseño §18.4 (aislamiento)
   * - Hardware backend
     - CPU, CUDA, Vulkan, Metal (``compute.py`` de VoiceBlueprintPro, que cita ``src/backend.h``)
     - El dispositivo
     - Diseño §18.5
   * - Dispositivo
     - Un PC con GPU concreta, o un teléfono concreto
     - El backend
     - SUP-P10 (propuesto)
   * - Sistema operativo
     - Windows x64, Linux, macOS
     - La plataforma de distribución
     - Plataformas del producto
   * - Operación de inferencia
     - ``ov_synthesize`` con referencia de voz
     - La actividad del Usuario
     - Job (DC-08) y ejecución (DC-21, candidato)
   * - Resultado
     - WAV mono de 24 kHz
     - La ejecución que lo produjo
     - DC-10, DC-11; BR-55 (2)

**La detección no es compatibilidad (§74):** llama.cpp puede ver una GPU por ``ggml_backend_dev_type`` (``ggml/include/ggml-backend.h:191``) y aun así un modelo puede no usarla (por ejemplo, combinaciones de caché KV cuantizada no compiladas en CUDA caen al kernel f16 con un aviso: ``docs/build.md:337``, ``GGML_CUDA_FA_QUANTS``), o puede no caber en su memoria. **Disposición:** ALREADY_COVERED por el diseño §18.5 y DC-18 («distinto de su runtime y su backend»); EXTENDS_EXISTING en tres conceptos sin representación (familia, arquitectura, tokenizer como archivo separado), que solo importan para el catálogo (§9.3) y no necesitan conceptos del dominio nuevos (II).

6. Modelos ligeros y cifras de la instrucción (§75)
---------------------------------------------------

6.1 Origen de las cifras
~~~~~~~~~~~~~~~~~~~~~~~~

Las diez cifras del §75 de la instrucción son, redondeadas, los totales del catálogo móvil de VoiceBlueprintPro (``mobile/contract/models.json``, campo ``total_bytes``, OD). Se comprobaron todos los archivos de ese catálogo contra la API de Hugging Face en la revisión fijada de cada modelo: **tamaño y SHA-256 coinciden en los 64 archivos alojados en Hugging Face** (VM, 2026-11-29). El vocoder Vocos de ZipVoice (``https://github.com/k2-fsa/sherpa-onnx/releases/download/vocoder-models/...``) y el léxico de ZipVoice incluido en la aplicación no se comprobaron.

6.2 Verificación
~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Cifra de la instrucción
     - Modelo exacto del catálogo
     - Revisión
     - Archivos (bytes)
     - Total verificado
     - Runtime y RAM mínima declarada
     - Diferencia o advertencia
   * - Zipformer, 44 MB
     - ``sherpa-onnx-streaming-zipformer-en-20M-2023-02-17``, int8
     - ``d42f2d9f``
     - encoder 42 845 182; decoder 539 499; joiner 259 572; tokens 5 048
     - 43 649 301 (43,6 MB)
     - sherpa-onnx; 2 GB
     - Solo inglés y en flujo; «20M» es el nombre, no se verificó el número de parámetros
   * - Piper Lessac, 64 MB
     - ``vits-piper-en_US-lessac-medium``
     - ``83f74707``
     - modelo 63 201 425; tokens; 7 archivos de eSpeak NG
     - 64 017 021 (64,0 MB)
     - sherpa-onnx; 2 GB
     - Solo inglés; datos eSpeak NG GPL-3.0
   * - Whisper tiny, 100 MB
     - ``sherpa-onnx-whisper-tiny``, int8
     - ``65176e2d``
     - encoder 12 937 772; decoder 89 855 401; tokens 816 730
     - 103 609 903 (103,6 MB)
     - sherpa-onnx; 2 GB
     - El GGML de whisper.cpp pesa 75 MiB: mismo modelo, otro formato, otro tamaño
   * - Whisper base, 160 MB
     - ``sherpa-onnx-whisper-base``, int8
     - ``bb53ee20``
     - encoder 29 120 534; decoder 130 672 026; tokens 816 730
     - 160 609 290 (160,6 MB)
     - sherpa-onnx; 3 GB
     - GGML de whisper.cpp: 142 MiB
   * - Supertonic 3, 145 MB
     - ``sherpa-onnx-supertonic-3-tts-int8-2026-05-11``
     - ``cca5a0e6``
     - 4 ONNX (3,7 + 36,4 + 78,4 + 26,0 MB), configuración, índice y voz
     - 145 295 768 (145,3 MB)
     - sherpa-onnx; 3 GB
     - El original de Supertone pesa unos 398 MB en ONNX
   * - Kitten / Kokoro, 170 MB
     - Dos modelos: ``kitten-mini-en-v0_1-fp16`` y ``kokoro-int8-multi-lang-v1_1``
     - ``2472be3b``; ``155831f1``
     - Kitten: modelo fp16 166 061 300 más datos; Kokoro: modelo int8 114 299 010, voces 53 790 720, léxicos y FST
     - 166 885 231 (166,9 MB) y 177 194 132 (177,2 MB)
     - sherpa-onnx; 2 GB y 3 GB
     - «170 MB» agrupa dos modelos distintos; Kitten solo inglés; la conversión de Kokoro, inglés y mandarín
   * - ZipVoice, 187 MB
     - ``k2-fsa/ZipVoice``, ``zipvoice_distill`` int8 más Vocos
     - ``889dd609``
     - text encoder 5 570 211; fm decoder 124 657 100; Vocos 54 157 409 (GitHub); eSpeak NG; léxico
     - 186 929 112 (186,9 MB)
     - sherpa-onnx; 3 GB
     - Inglés y chino; el vocoder procede de otro repositorio
   * - Pocket TTS, 198 MB
     - ``sherpa-onnx-pocket-tts-int8-2026-01-26``
     - ``e715955c``
     - 5 ONNX (lm_main 76,3 MB; encoder 72,7 MB; decoder 22,7 MB; text conditioner 16,4 MB; lm_flow 10,0 MB) y vocabulario
     - 198 291 829 (198,3 MB)
     - sherpa-onnx; 3 GB
     - El upstream ``kyutai/pocket-tts`` publica ahora checkpoints de 1,30 GB (inglés) y 672 MB (español)
   * - Qwen3 1.7B cuantizado, 1.1 GB
     - ``unsloth/Qwen3-1.7B-GGUF``, ``Qwen3-1.7B-Q4_K_M.gguf``
     - ``d7f544ee``
     - 1 107 409 472 (tokenizer dentro del GGUF)
     - 1 107 409 472 (1,107 GB; 1,03 GiB)
     - llama.cpp; 6 GB
     - La conversión oficial ``Qwen/Qwen3-1.7B-GGUF`` solo publica Q8_0 (1,83 GB)
   * - OmniVoice Q8, 1.4 GB
     - ``Serveurperso/OmniVoice-GGUF``: base ``Q8_0`` más tokenizer ``F32``
     - ``36160938``
     - 656 395 008 más 734 300 704
     - 1 390 695 712 (1,39 GB)
     - omnivoice.cpp; 8 GB
     - **El identificador del catálogo es** ``omnivoice-q4-k-m`` **pero los archivos son Q8_0 y F32** (inconsistencia interna de VoiceBlueprintPro, OD). En escritorio, VoiceBlueprintPro usa base Q8_0 con tokenizer Q8_0 (945 MB) o Q4_K_M con tokenizer Q4_K_M (659 MB) (``quant_map.json``)

**Disposición:** las cifras son correctas como totales de archivos de **esas** conversiones (VM) y no como tamaños de familia (§75). La RAM mínima es una declaración de VoiceBlueprintPro, no una medición propia. EXTENDS_EXISTING (UC-39, paso 2: «tamaño, requisitos»). La inconsistencia de identificador de OmniVoice se comunica al estudio de VoiceBlueprintPro de la misma instrucción.

7. Cuantización (§76)
---------------------

7.1 Tamaño teórico frente a tamaño real
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``model_weight_bytes = parameter_count × bits_per_parameter / 8`` (fórmula de la instrucción). Aplicada a datos verificados (aritmética propia, II):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Modelo y cuantización
     - Parámetros (fuente)
     - Teórico
     - Archivo real
     - Explicación de la diferencia
   * - Qwen3-1.7B BF16
     - 2 031 739 904 (metadatos safetensors, VM)
     - 4,06 GB a 16 bits
     - 4,06 GB (dos archivos, 3 441 + 622 MB)
     - Coincide: sin cuantizar
   * - Qwen3-1.7B Q4_K_M
     - Ídem
     - 1,016 GB a 4 bits
     - 1,107 GB
     - Q4_K_M no es 4 bits por peso: la tabla de llama.cpp da 4,89 bits por peso de media en Llama 3.1 8B (``tools/quantize/README.md``, OD); escalas por bloque, tensores mantenidos a mayor precisión y metadatos (tokenizer dentro del GGUF). Equivale a unos 4,36 bits por peso en este archivo (II)
   * - Qwen3-1.7B Q8_0
     - Ídem
     - 2,03 GB a 8 bits
     - 1,83 GB
     - **Menor que el teórico:** el recuento de safetensors (2,03 G) no coincide con el «1.7B» del nombre; la ficha de Qwen declara 1,7 B y 1,4 B sin embeddings y los embeddings están ligados (``tie_word_embeddings: true`` en ``config.json``). El recuento de parámetros depende de cómo se cuentan los compartidos (II); Q8_0 son unos 8,5 bits por peso (tabla de llama.cpp)
   * - OmniVoice base Q8_0
     - 612 577 288 (metadatos safetensors, VM)
     - 613 MB a 8 bits; 651 MB a 8,5 bits
     - 656 MB
     - Coherente con Q8_0 a unos 8,5 bits por peso más metadatos (II)
   * - Whisper tiny int8 (sherpa-onnx)
     - 37 760 640 (metadatos safetensors, VM)
     - 37,8 MB a 8 bits
     - 103,6 MB
     - **2,7 veces el teórico.** El decoder int8 pesa 89,9 MB: hipótesis (II, no comprobada) de que la exportación cuantiza solo las multiplicaciones de matrices y conserva en float la tabla de embeddings del vocabulario (51 865 × 384) y tensores duplicados entre grafos
   * - Whisper tiny GGML (whisper.cpp)
     - Ídem
     - 75,5 MB a 16 bits
     - 75 MiB
     - Coherente con F16 (README, «Mixed F16 / F32 precision»)

**Conclusión:** el tamaño de archivo depende del formato, del exportador y de qué tensores se cuantizan; la fórmula solo acota. Y el tamaño de archivo no es la memoria de inferencia (§13.2).

7.2 Variantes, metadatos y kernels
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Variante
     - Qué observan las referencias
     - Evidencia
   * - FP32
     - Referencia o depuración; VoiceBlueprintPro solo la admite por anulación manual: «no quality gain over BF16» (``quant_map.json``, ``_extras``)
     - OD
   * - FP16 y BF16
     - GPU suele usar FP16 y CPU FP32 por omisión en LiteRT-LM (``Config.kt:167-168``); whisper.cpp mezcla F16 y F32
     - OC, OD
   * - INT8 y Q8_0
     - Q8_0 de llama.cpp: 8,50 bits por peso; int8 dinámico en las conversiones de sherpa-onnx
     - OD
   * - 4 bits
     - Q4_0, Q4_K_S, Q4_K_M, IQ4_XS en llama.cpp; ``q4f16_1`` en MLC (pesos de 4 bits, activaciones de 16)
     - OD
   * - Menos de 4 bits
     - IQ1_S (2,00 bits por peso) a IQ3_M en llama.cpp; ``q3f16_1`` en MLC
     - OD
   * - Mixtas
     - ``--tensor-type``, ``--output-tensor-type``, ``--token-embedding-type``, ``--target-bpw`` en ``llama-quantize``; el tokenizer de audio de OmniVoice «not uniform quants» (README de ``Serveurperso/OmniVoice-GGUF``)
     - OD
   * - Escalas y metadatos
     - Las escalas y puntos cero deben ser constantes para los operadores cuantizados de XNNPACK en ONNX Runtime (documentación del proveedor)
     - OD
   * - Calidad
     - La matriz de importancia (``--imatrix``) reduce la pérdida (``tools/quantize/README.md:6``); ninguna referencia da una medida de calidad comparable entre runtimes
     - OD; pendiente de cualificación

7.3 Menos bits que no mejoran el rendimiento
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Situaciones observadas (§76, «especialmente»):

#. **Kernels no especializados.** En la tabla de llama.cpp para Llama 3.1 8B (hardware no indicado, OD), ``IQ3_XS`` (3,50 bits por peso, 3,27 GiB) procesa el prompt a 708,71 t/s y genera a 71,67 t/s; ``Q4_K_S`` (4,67 bits por peso, 4,36 GiB) da 818,55 y 76,71. ``IQ1_S`` (2,00 bits) genera a 79,73 t/s, casi igual que ``Q2_K`` (3,16 bits, 79,85). Menos almacenamiento, igual o menos velocidad.
#. **Procesamiento del prompt dominado por cómputo.** En la misma tabla, ``F16`` procesa el prompt más rápido que cualquier cuantización (923,49 t/s): la cuantización ayuda sobre todo cuando manda el ancho de banda de memoria (generación), no en el cálculo por lotes (II, coherente con los datos).
#. **Combinación sin kernel compilado.** Una caché KV cuantizada cuya combinación de tipos no se compiló en CUDA cae al kernel f16 «with a warning» (``docs/build.md:337``): menos memoria esperada, sin la ruta rápida.
#. **Backend que no admite el tipo.** El aviso de llama.cpp de que ``abort_callback`` solo funciona en CPU y las listas de tipos por backend muestran que la compatibilidad depende del par cuantización y backend (OC); en un acelerador sin soporte, el grafo puede ejecutarse en CPU (II; en ONNX Runtime, la documentación describe el respaldo en CPU cuando un proveedor no es capaz de ejecutar un nodo).
#. **Tensores que no se cuantizan.** Whisper tiny int8 de sherpa-onnx ocupa 2,7 veces el teórico (§7.1).

**Disposición:** EXTENDS_EXISTING (diseño §18.5, «Formato y cuantización»); confirma R-38 (calidad por modelo) y aporta el riesgo candidato de degradación por cuantización (§15).

8. Optimizaciones y responsabilidades (§77)
-------------------------------------------

Quién aporta la técnica en las referencias. La columna «ehangor» indica si el producto tendría alguna responsabilidad; no obliga a implementarla.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Técnica
     - Pertenece a
     - Evidencia
     - ehangor
   * - Knowledge distillation
     - Modelo (entrenamiento)
     - ``zipvoice_distill``, NLLB «distilled» (nombres de modelo, OD)
     - Ninguna: elegir el modelo
   * - Pruning
     - Modelo; herramienta del runtime
     - ``llama-quantize --prune-layers`` (``tools/quantize/README.md:135``)
     - Ninguna
   * - Memory mapping
     - Runtime con el sistema operativo
     - ``LLAMA_LOAD_MODE_MMAP`` (``include/llama.h:211``); exige alineación del GGUF (l. 546)
     - Ninguna, salvo no copiar ni comprimir el archivo del modelo (II)
   * - KV cache quantization
     - Runtime (opción de la aplicación)
     - ``type_k``, ``type_v`` [EXPERIMENTAL] (``include/llama.h:406-407``)
     - Configuración, si se expone
   * - Flash attention
     - Runtime (kernels por backend)
     - ``llama_flash_attn_type`` (``include/llama.h:193``); ``whisper_context_params.flash_attn`` (``include/whisper.h:118``)
     - Ninguna
   * - Operator fusion
     - Runtime o compilador
     - ExecuTorch delega regiones del grafo a backends (README); MLC compila con TVM
     - Ninguna
   * - Hardware-specific kernels
     - Runtime
     - KleidiAI y ``GGML_CPU_ALL_VARIANTS`` (``examples/llama.android/lib/build.gradle.kts:33-34``); variantes ``.so`` de whisper.android
     - Empaquetar las variantes que el runtime necesite
   * - Model compilation
     - Runtime o cadena de herramientas
     - MLC (biblioteca compilada por modelo); ExecuTorch (``.pte`` por destino); Core ML del encoder de whisper.cpp
     - Gestionar un artefacto más por modelo y destino (catálogo)
   * - Lazy loading
     - Runtime y aplicación
     - ``llama_lazy_mode`` (``include/llama.h:220-224``); VoiceBlueprintPro descarga pesos en el primer uso (``omnivoice_gguf/README.md``)
     - Aplicación: cuándo cargar (§13.5)
   * - Model unloading
     - Aplicación
     - ``llama_model_free``; ``unload()`` en llama.android (``InferenceEngineImpl.kt:107``)
     - Aplicación: cuándo liberar
   * - Offloading
     - Runtime (mecanismo) y aplicación (decisión)
     - ``n_gpu_layers``, ``tensor_split``, ``offload_kqv``
     - Decisión de configuración o de admisión
   * - Context management
     - Runtime (mecanismo) y aplicación (tamaño, reinicio)
     - ``llama_state_seq_*``; ``no_context`` en whisper.cpp (``include/whisper.h:500``)
     - Aplicación: tamaño de contexto por operación
   * - Incremental processing
     - Aplicación (ventanas, segmentos) con apoyo del runtime
     - Fragmentación de omnivoice.cpp (§14); VAD de whisper.cpp
     - Aplicación (§14)

**Disposición:** EXTENDS_EXISTING (diseño §18.4, «Reutilización de runtimes», hipótesis por medir). Ninguna técnica justifica por sí sola un mecanismo propio de ehangor (II).

9. Matrices
-----------

9.1 Modelo–Runtime
~~~~~~~~~~~~~~~~~~

«Sí (OC)» indica una configuración o un ejemplo en el código del runtime; «Sí (OD)», una declaración documental; «Conversión» exige convertir el modelo; vacío, no investigado. Ninguna celda es una ejecución comprobada.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Modelo
     - llama.cpp
     - whisper.cpp
     - sherpa-onnx
     - LiteRT-LM
     - ExecuTorch
     - omnivoice.cpp
     - Otros
   * - Whisper
     - —
     - Sí (OC)
     - Sí (OC, ``SherpaOnnxOfflineWhisperModelConfig``)
     - —
     - —
     - —
     - ONNX Runtime (II)
   * - Zipformer
     - —
     - —
     - Sí (OC, transducer en flujo)
     - —
     - —
     - —
     - —
   * - Parakeet
     - —
     - Sí (OC, ``parakeet-cli``)
     - Sí (OC, ``SherpaOnnxOfflineNemoEncDecCtcModelConfig``; TDT como transducer, II)
     - —
     - Sí (OD, README)
     - —
     - —
   * - Qwen3 (LLM)
     - Sí (OD, GGUF publicado)
     - —
     - —
     - Sí (OD, README)
     - Conversión
     - —
     - MLC, MNN (OD)
   * - Gemma
     - Sí (OD)
     - —
     - —
     - Sí (OD, ``.litertlm`` publicados)
     - Sí (OD, Gemma 4)
     - —
     - MNN (II)
   * - Piper, Kokoro, Kitten, Supertonic
     - —
     - —
     - Sí (OC, ``vits``, ``kokoro``, ``kitten``, ``supertonic``)
     - —
     - —
     - —
     - Piper propio (GPL-3.0)
   * - OmniVoice
     - —
     - —
     - —
     - —
     - —
     - Sí (OC)
     - PyTorch original
   * - Pocket TTS, ZipVoice
     - —
     - —
     - Sí (OC, ``pocket``, ``zipvoice``)
     - —
     - —
     - —
     - PyTorch original
   * - pyannote (segmentación)
     - —
     - —
     - Sí (OC)
     - —
     - —
     - —
     - pyannote-audio (PyTorch)
   * - Silero VAD
     - —
     - Sí (OC, ``whisper_vad_params``)
     - Sí (OC)
     - —
     - —
     - —
     - ONNX Runtime
   * - EmbeddingGemma
     - Sí (OD, GGUF publicado)
     - —
     - —
     - Sí (OD, ``EmbeddingEngine``)
     - —
     - —
     - —
   * - Qwen3-VL, SmolVLM2
     - SmolVLM y Qwen2.5-VL sí (OD, ``docs/multimodal.md``); Qwen3-VL no verificado
     - —
     - —
     - —
     - Sí (OD, multimodal)
     - —
     - MNN (AP, Qwen3-VL)
   * - MarianMT, NLLB
     - —
     - —
     - —
     - —
     - —
     - —
     - ONNX Runtime con conversión ONNX (OD de ``Xenova/opus-mt-en-es``); CTranslate2 (no investigado en esta instrucción)

9.2 Runtime–Plataforma
~~~~~~~~~~~~~~~~~~~~~~

Declaración de cada proyecto (AP u OD). «Por cualificar» en todo: ninguna combinación se ha ejecutado en esta investigación.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Runtime
     - Windows
     - Linux
     - macOS
     - Android
     - iOS
     - NPU declarada
   * - llama.cpp
     - CPU, CUDA, Vulkan, SYCL, OpenCL
     - CPU, CUDA, HIP, Vulkan, SYCL
     - CPU, Metal, BLAS
     - CPU (KleidiAI), OpenCL, Vulkan, Hexagon
     - Metal (XCFramework)
     - CANN, Hexagon, OpenVINO
   * - whisper.cpp
     - CPU, CUDA, Vulkan
     - CPU, CUDA, Vulkan, ROCm, OpenVINO
     - CPU, Metal, Core ML
     - CPU
     - CPU, Metal, Core ML (ANE)
     - Core ML (ANE), Ryzen AI, Ascend
   * - sherpa-onnx
     - CPU (x64, x86, arm64)
     - CPU; CUDA (II, por el proveedor ``cuda``)
     - CPU; Core ML (II, por el proveedor ``coreml``)
     - CPU (4 ABI); NPU de la tabla sin plataforma indicada
     - CPU; Core ML (II)
     - RKNN, QNN, Ascend, Axera, OpenVINO
   * - LiteRT-LM
     - CPU, GPU (README: CLI en Windows)
     - CPU, GPU
     - CPU, GPU
     - CPU, GPU, NPU
     - Vista previa (Swift)
     - NPU por SoC (artefactos por Tensor G5, G6, MediaTek)
   * - ExecuTorch
     - XNNPACK, OpenVINO; CUDA y Vulkan experimentales
     - XNNPACK, OpenVINO; CUDA, Vulkan y WebGPU experimentales
     - XNNPACK, Core ML; MLX y Metal experimentales
     - XNNPACK, Vulkan, Qualcomm, MediaTek, Samsung
     - XNNPACK, Core ML; MLX experimental
     - Qualcomm, MediaTek, Samsung, Ethos-U, NXP
   * - ONNX Runtime
     - CPU, CUDA, TensorRT, DirectML, OpenVINO, QNN
     - CPU, CUDA, TensorRT, OpenVINO
     - CPU, Core ML (vista previa)
     - CPU, XNNPACK, NNAPI, QNN
     - CPU, XNNPACK, Core ML (vista previa)
     - QNN, NNAPI, OpenVINO, CANN (vista previa)
   * - MLC LLM
     - Vulkan, CUDA
     - Vulkan, CUDA, ROCm
     - Metal
     - OpenCL (GPU)
     - Metal
     - —
   * - MNN
     - CPU, CUDA (AP)
     - CPU, CUDA (AP)
     - CPU, Metal (AP)
     - CPU, OpenCL, Vulkan, Hexagon (AP)
     - CPU, Metal (AP)
     - Hexagon (AP)
   * - MLX y MLX Swift
     - —
     - CUDA o CPU
     - CPU y GPU (Apple silicon)
     - —
     - CPU y GPU (Apple silicon)
     - —
   * - omnivoice.cpp
     - CPU, CUDA, Vulkan
     - CPU, CUDA, ROCm, Vulkan, SYCL
     - CPU, Metal
     - Solo Termux
     - —
     - —

**Hallazgo INF-PL-1 (II):** solo sherpa-onnx, llama.cpp, whisper.cpp, ExecuTorch, ONNX Runtime y MNN declaran las cinco plataformas del producto; omnivoice.cpp, el único runtime verificado para OmniVoice, no declara Android (salvo Termux) ni iOS. La clonación de voz con OmniVoice on-device en móvil no tiene, en las referencias leídas, un runtime móvil documentado; VoiceBlueprintPro la declara en su catálogo móvil con ``min_ram_gb`` 8 y runtime omnivoice.cpp (OD), lo que queda por cualificar. **UNVERIFIED**.

.. _knowledge-base-research-on-device-inference-analysis-capability-model:

9.3 Capacidad–Modelo
~~~~~~~~~~~~~~~~~~~~

Qué capacidades y casos de uso de ehangor necesitan inferencia (autoridad: :doc:`capacidades </analysis/capabilities>` y casos de uso).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Capacidad o caso de uso
     - ¿Inferencia?
     - Familias
     - Alternativa sin inferencia local
   * - C01 a C15, C17, C18
     - No
     - —
     - —
   * - C19 Reproducción y consulta (candidata)
     - No para reproducir; sí si se pide subtitulado o doblaje en vivo (no es caso de uso)
     - —
     - Resultados ya generados
   * - UC-33 Transcribir
     - Sí
     - ASR; VAD; diarización (si se pide)
     - Subtítulos del sitio (UC-24); equipo vinculado (§10.3)
   * - UC-34 Traducir
     - Sí
     - MT o LLM
     - Traducción importada; proveedor externo autorizado
   * - UC-35 Resumir
     - Sí
     - LLM o modelo especializado
     - Proveedor externo autorizado
   * - UC-36 Generar subtítulos
     - Solo para la transcripción o traducción previas
     - (Las de UC-33 y UC-34)
     - Formato determinista a partir de un resultado existente
   * - UC-37 Generar voz
     - Sí
     - TTS; clonación con consentimiento
     - Equipo vinculado
   * - UC-38 Doblar
     - Sí
     - ASR, MT o LLM, TTS o clonación, separación de fuentes; alineación
     - Composición de resultados existentes (diseño §18.3)
   * - UC-39 Administrar modelos
     - No (administra los modelos)
     - —
     - —
   * - UC-40 Colecciones
     - No; sí si se pide búsqueda semántica (sin caso de uso)
     - Embeddings
     - Búsqueda textual
   * - UC-43 Voces (candidato)
     - Sí, para crear una voz reutilizable
     - Clonación
     - —

**Disposición:** ALREADY_COVERED por C16 y UC-33 a UC-39; la búsqueda semántica y la comprensión visual (CAP-AI-11 y CAP-AI-12 de la instrucción) siguen sin caso de uso: DEFERRED.

10. Integración y ejecución (Parte XIV)
---------------------------------------

10.1 Integración móvil en las referencias (§78)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Archivos reales localizados (OC). Los de VoiceBlueprintPro los documenta su estudio; aquí solo se citan los que se leyeron para este análisis.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - llama.cpp
     - whisper.cpp
     - sherpa-onnx
     - LiteRT-LM, ExecuTorch, MLC, omnivoice.cpp
   * - Kotlin y JNI
     - ``examples/llama.android/lib/src/main/java/com/arm/aichat/internal/InferenceEngineImpl.kt`` (``external fun``, l. 83-110); ``lib/src/main/cpp/ai_chat.cpp`` (``Java_com_arm_aichat_internal_InferenceEngineImpl_*``)
     - ``examples/whisper.android/lib/src/main/java/com/whispercpp/whisper/LibWhisper.kt``; ``lib/src/main/jni/whisper/jni.c``
     - ``sherpa-onnx/kotlin-api/*.kt``; ``sherpa-onnx/jni/*.cc``
     - LiteRT-LM: ``kotlin/java/com/google/ai/edge/litertlm/LiteRtLmJni.kt``; ExecuTorch: ``extension/android/jni/jni_layer_llama.cpp``; MLC: ``android/mlc4j/src/main/java/ai/mlc/mlcllm/JSONFFIEngine.java``
   * - Swift y C
     - ``examples/llama.swiftui/llama.cpp.swift/LibLlama.swift``; ``include/llama.h``
     - ``examples/whisper.swiftui``, ``whisper.objc``; ``include/whisper.h``
     - ``swift-api-examples/SherpaOnnx.swift`` con ``SherpaOnnx-Bridging-Header.h``; ``sherpa-onnx/c-api/c-api.h``
     - LiteRT-LM: ``Package.swift``, ``c/engine.h``; MLC: ``ios/MLCSwift``; omnivoice.cpp: ``src/omnivoice.h`` (ABI C)
   * - JSI (React Native)
     - No encontrado en los archivos leídos
     - No encontrado
     - No encontrado (existe un envoltorio de terceros, ``react-native-sherpa-onnx``, no investigado)
     - No encontrado
   * - FFI de otros lenguajes
     - —
     - Go, Ruby, JavaScript (``bindings/``)
     - Dart (``flutter/sherpa_onnx/lib``), Rust, Go, C#, Pascal
     - omnivoice.cpp: ctypes, bindgen, cgo (README)
   * - XCFramework
     - ``build-xcframework.sh``; ``docs/xcframework.md`` (``binaryTarget`` con suma de comprobación)
     - README, «XCFramework»
     - ``build-ios.sh`` (ONNX Runtime estático como XCFramework, l. 9-19)
     - —
   * - Bibliotecas compartidas o estáticas, por ABI
     - ``lib/build.gradle.kts``: ``abiFilters`` ``arm64-v8a`` y ``x86_64`` (l. 19), ``BUILD_SHARED_LIBS=ON``, ``GGML_BACKEND_DL=ON`` (l. 27-33); ``cpp/CMakeLists.txt`` falla con otro ABI
     - Variantes ``libwhisper_vfpv4.so``, ``libwhisper_v8fp16_va.so``, ``libwhisper.so``
     - ``build-android-arm64-v8a.sh``, ``-armv7-eabi``, ``-x86-64``, ``-x86``: ``libonnxruntime.a`` enlazada en ``libsherpa-onnx-jni.so`` o ambas compartidas (l. 4-13)
     - MLC: ``tvm4j_runtime_packed`` por ``ANDROID_ABI`` (``android/mlc4j/CMakeLists.txt:96``)
   * - Carga de bibliotecas
     - ``System.loadLibrary("ai-chat")`` (``InferenceEngineImpl.kt:135``); ``ggml_backend_load_all_from_path`` con ``nativeLibDir`` (``ai_chat.cpp:51``)
     - Elección por ``/proc/cpuinfo`` (``LibWhisper.kt:97-128``)
     - ``System.loadLibrary("sherpa-onnx-jni")`` (p. ej. ``AudioTagging.kt:82``)
     - LiteRT-LM: ``NativeLibraryLoader.kt:76``, registra el fallo; NPU desde ``nativeLibraryDir`` o módulos de Google Play (``Config.kt:152-158``)
   * - Errores nativos
     - Estado ``Error(e)`` en ``StateFlow`` (``InferenceEngineImpl.kt:181``)
     - No investigado
     - ``SafeJNI`` (``jni/common.h:191-207``)
     - LiteRT-LM: ``LiteRtLmJniException``; último error por hilo
   * - Cancelación
     - Bandera entre tokens (``_cancelGeneration``, l. 118 y 240)
     - No expuesta en el JNI
     - Retrollamada que devuelve 0
     - LiteRT-LM: solicitud y descarte; ExecuTorch: ``stop()``; MLC: ``abort``; omnivoice.cpp: ``ov_cancel_cb``
   * - Serialización y recursos
     - ``Dispatchers.IO.limitedParallelism(1)`` (l. 124); máquina de estados ``InferenceEngine.State``
     - ``Executors.newSingleThreadExecutor()`` (``LibWhisper.kt:16``)
     - No investigado
     - LiteRT-LM: hilos de la biblioteca; ejecución de un solo hilo opcional
   * - Catálogos de modelos
     - No hay catálogo en el ejemplo: el Usuario elige un archivo GGUF (``GgufMetadataReader``, ``docs/android.md``)
     - ``models/download-ggml-model.sh`` y ``.cmd``
     - Modelos publicados como activos de GitHub Releases (VoiceBlueprintPro los admite en ``valid_asset_url``, ``scripts/export_mobile_models.py``)
     - MLC: ``mlc-model-manifest.json`` (``docs/compilation/model_artifact_manifest.rst``); omnivoice.cpp: ``models.sh``, ``checkpoints.sh``

**Hallazgos (II):**

- La integración Kotlin con runtimes C/C++ se resuelve siempre con JNI propio por runtime; ninguna referencia comparte un contrato de inferencia entre runtimes. En las aplicaciones, ese contrato común lo pone la aplicación (VoiceBlueprintPro, ``mobile/contract/SPEC.md``, OD).
- Las referencias serializan el acceso a un contexto con un único hilo o despachador (llama.android, whisper.android). Es una restricción del contexto nativo, no una política de cola: es compatible con una cola de jobs única de la aplicación.
- ``GGML_BACKEND_DL`` y las variantes de CPU cargadas en tiempo de ejecución contradicen la idea de «una ``.so`` por ABI»: hay varias por ABI. Relevante para R-36 (páginas de 16 KB): cada biblioteca nativa adicional debe cumplirlo.

**Disposición:** EXTENDS_EXISTING (diseño §18.9, «integraciones nativas de inferencia... alternativas por cualificar»; R-36). NEW_CANDIDATE: ninguna.

10.2 Biblioteca integrada, proceso, servicio, equipo vinculado y servidor propio (§79)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Comparación con los criterios de la instrucción. Evidencia: referencias leídas, el código de ehangor y riesgos registrados; ninguna celda es una medición.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Criterio
     - Biblioteca integrada
     - Proceso independiente
     - Servicio local
     - Equipo vinculado
     - Servidor propio
   * - Ejemplo observado
     - llama.android, whisper.android, sherpa-onnx Kotlin
     - VoiceBlueprintPro ``SubprocessBackend`` con omnivoice.cpp (``omnivoice_gguf/README.md``); pool de procesos de ehangor para yt-dlp (``ehangor/workers/process_worker_pool.py``, ADR-0008, ADR-0034)
     - ``llama serve``, ``tts-server`` de omnivoice.cpp, ``cactus-mlx server``
     - Sin referencia de implementación investigada
     - Los mismos servidores en otra máquina
   * - Aislamiento
     - Ninguno: un fallo nativo termina la aplicación (INF-RT-3)
     - Fallo confinado al proceso; ehangor ya clasifica ``WORKER_CRASHED`` (``ehangor/jobs/failure_reason.py``)
     - Igual que proceso, más un contrato de comunicación
     - Total respecto del cliente
     - Total
   * - Memoria
     - Compartida con la aplicación y la interfaz
     - Separada; el sistema puede terminarlo por presión
     - Separada; residente mientras viva
     - La del otro equipo; ninguna para pesos en el cliente
     - La del servidor
   * - Ciclo de vida y cancelación
     - Cooperativa, según el runtime (§4.2)
     - Cooperativa o terminación del proceso (ehangor: ``posix_process_tree_terminator.py``, ``windows_process_tree_terminator.py``)
     - Petición de cancelación por el contrato
     - Por el contrato, con interrupción de red posible
     - Ídem
   * - Recuperación
     - Reiniciar la aplicación
     - Reiniciar el proceso; reencolar (UC-06)
     - Reconectar
     - Reanudar o reintentar cuando vuelva (§10.4)
     - Ídem
   * - Concurrencia
     - Limitada por el contexto nativo
     - Un proceso por operación o reutilizable
     - Varias peticiones; el servicio serializa
     - Depende del otro equipo
     - Ídem
   * - Seguridad
     - Superficie mínima
     - Archivos temporales y argumentos
     - Puerto local expuesto: autenticación necesaria
     - Identidad, autorización y transporte (§10.4)
     - Ídem, en red no confiable
   * - Restricciones de plataforma
     - Disponible en todas
     - **iOS: sin subprocesos** según la documentación consultada (R-31); Android: ejecutar binarios descargados está restringido (R-35) y Chaquopy no admite la mayoría de ``multiprocessing`` (diseño §18.9)
     - Igual que proceso en móvil; un servicio en segundo plano tiene límites del sistema
     - Ninguna en el cliente salvo red
     - Ninguna en el cliente
   * - Comunicación y rendimiento
     - Llamada directa
     - Archivos, tuberías o colas: copia de audio
     - Serialización y red local
     - Transferencia de entradas y resultados (audio, video)
     - Transferencia por Internet

**Disposición:** ALREADY_COVERED en orientación por el diseño §18.4 («el aislamiento en un proceso propio permite terminarla»; «no se impone un modelo por worker ni un único runtime compartido») y por R-31, R-33 y R-35; EXTENDS_EXISTING con las tres últimas columnas, que el diseño no compara. No se selecciona alternativa (§79).

10.3 Modalidades de ejecución (§80)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Modalidad
     - Pesos en el cliente
     - Privacidad
     - Coste del Usuario
     - Cubierto hoy por
   * - On-device
     - Sí
     - Máxima
     - Almacenamiento, memoria, batería, temperatura
     - UC-39; diseño §18.4
   * - Companion device (equipo vinculado)
     - No
     - Datos en otro equipo del Usuario
     - Red local; disponibilidad del otro equipo
     - Sin caso de uso (§10.4)
   * - Self-hosted server
     - No
     - Depende de la infraestructura
     - Administración
     - Sin caso de uso
   * - External provider autorizado
     - No
     - Datos a un tercero; requiere consentimiento y credenciales
     - Coste del proveedor
     - UC-34 y UC-35 lo prevén (proveedor); perfiles de acceso (UC-19)
   * - Imported result
     - No
     - Máxima
     - Ninguno
     - UC-24; reutilización (BR-55 (4))
   * - No inference
     - No
     - Máxima
     - Ninguno
     - C01 a C15

La preferencia local (local-first) se aplica cuando cumple calidad y recursos; no impide usar un resultado existente o un equipo autorizado (§80). **Disposición:** EXTENDS_EXISTING (NEED-07, BR-55 (4)); las modalidades 2 y 3 no tienen caso de uso: DEFERRED.

.. _knowledge-base-research-on-device-inference-analysis-companion:

10.4 Equipos vinculados (§81)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Solo necesidades, escenarios, restricciones y alternativas; ningún protocolo, API ni servidor (§81).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Necesidad
     - Restricción
     - Alternativas a investigar
   * - Descubrimiento y vinculación
     - El teléfono encuentra un equipo del Usuario y lo vincula una vez
     - Las redes locales pueden aislar clientes; el descubrimiento en red local requiere permisos en iOS y Android (II, sin verificar)
     - Descubrimiento automático en red local; código o QR de vinculación; dirección manual
   * - Identidad, autenticación y autorización
     - Solo equipos vinculados por el Usuario; el equipo solo acepta clientes vinculados
     - Sin cuentas ni servidores de ehangor (diseño §18.7, alternativas no seleccionadas)
     - Claves por par vinculado; revocación local
   * - Disponibilidad y red
     - Saber si el equipo está encendido y alcanzable antes de pedir
     - El equipo puede dormir o salir de la red
     - Comprobación previa; aplazamiento como condición externa (DC-12, BR-04)
   * - Transporte y seguridad
     - Cifrado y autenticación mutua
     - Red local no confiable
     - Transporte cifrado estándar; sin exposición a Internet por omisión
   * - Transferencia de entradas y resultados
     - Enviar audio o video y recibir texto o audio
     - Tamaño de los medios; batería y datos móviles
     - Enviar solo el audio extraído; reanudación de transferencia
   * - Interrupción, recuperación, estado y cancelación
     - El trabajo sigue identificado aunque se corte la conexión
     - Dos colas (cliente y equipo) pueden divergir
     - El job sigue siendo del cliente (una sola cola, BR-14); el equipo es un destino de ejecución (§13.4)
   * - Propiedad de los datos y desvinculación
     - Los datos enviados son del Usuario; al desvincular se borran
     - Retención en el equipo
     - Inventario de datos del equipo según SUP-D03

**Escenarios:** teléfono sin memoria para el doblaje que lo pide al PC; PC apagado durante un trabajo (aplazar, no fallar); Usuario fuera de casa (equipo no alcanzable: modalidad no disponible, sin degradar a otra en silencio). **Disposición:** NEW_CANDIDATE como necesidad (no como capacidad: CAP-AI-05 de la instrucción, «Execution Target Selection», encaja como ampliación de C16 y C09; II); la decisión corresponde al Responsable.

10.5 Perfiles funcionales (§82)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Las cifras de la instrucción se reconstruyen como sumas de modelos del catálogo de VoiceBlueprintPro (VM de §6.2; aritmética propia, en MB decimales). Excluyen aplicación, bibliotecas, temporales, resultados y memoria de inferencia (§82).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Perfil
     - Composición que reproduce la cifra
     - Suma verificada
     - Cifra de la instrucción
     - Advertencias
   * - Consumo y estudio
     - Ningún modelo
     - 0
     - Sin modelos obligatorios
     - —
   * - Transcripción local
     - Whisper tiny o base int8
     - 103,6 a 160,6 MB
     - 100 a 160 MB
     - Coincide. Sin VAD ni diarización
   * - Transcripción y traducción
     - Lo anterior más Qwen3-1.7B Q4_K_M
     - 1 211,0 a 1 268,0 MB
     - 1,20 a 1,26 GB
     - Coincide salvo redondeo (1,27). La traducción usa un LLM generalista; MarianMT por par (unos 300 MB por dirección en PyTorch) sería la alternativa especializada (§2.2), no verificada en el móvil. RAM declarada 6 GB
   * - Doblaje local
     - Lo anterior más OmniVoice (base Q8_0 y tokenizer F32)
     - 2 601,7 a 2 658,7 MB
     - 2,60 a 2,66 GB
     - Coincide. **Pesos de OmniVoice no comerciales** (§3); sin runtime móvil documentado (INF-PL-1); sin separación de fuentes; RAM declarada 8 GB
   * - Procesamiento en otro equipo
     - Ningún peso en el cliente
     - 0
     - Sin pesos en el cliente
     - Depende de §10.4

**Disposición:** EXTENDS_EXISTING (UC-39, SUP-P10); no son ediciones ni planes comerciales (§82) y no constituyen requisitos de instalación.

11. Administración de modelos (Parte XV)
----------------------------------------

11.1 Ciclo de vida (§83)
~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Etapa
     - ¿Actividad del Usuario o responsabilidad interna?
     - Cobertura en ehangor
     - Observación en las referencias
   * - Discovery
     - Usuario (consulta la lista)
     - UC-39, paso 1
     - Catálogo fijado de VoiceBlueprintPro; elección de archivo en llama.android
   * - Identification
     - Interna
     - DC-18 (identidad «nombre y versión (inferido)»)
     - Repositorio más revisión de 40 hexadecimales (``export_mobile_models.py``, ``REVISION``)
   * - Compatibility
     - Interna, mostrada al Usuario
     - UC-39 A2 (propuesto); SUP-P10 (propuesto)
     - ``min_ram_gb`` declarado; ``no_alloc`` de llama.cpp para simular
   * - Licensing
     - Usuario (acepta)
     - UC-39, paso 3; E1; R-37
     - ``requires_acceptance`` y huella de términos (``terms_fingerprint``) en ``models.json`` (OD)
   * - Acquisition y download
     - Usuario decide; descarga interna
     - UC-39, paso 4; A3 (propuesto)
     - Descarga en el primer uso (VoiceBlueprintPro, Cactus)
   * - Verification
     - Interna
     - UC-39, paso 5; E4; UC-26
     - SHA-256 por archivo fijado (VoiceBlueprintPro); ``check_tensors`` (``include/llama.h:363``)
   * - Installation
     - Interna
     - UC-39, paso 5 («escritura atómica»)
     - Par completo de archivos o nada (``omnivoice_gguf/README.md``)
   * - Qualification
     - Interna o pedida por el Usuario
     - SUP-P10 (propuesto); Parte XVIII de la instrucción
     - ``llama-bench``; benchmarks de LiteRT-LM
   * - Configuration
     - Usuario (predeterminado) e interna (hilos, backend)
     - UC-39 A6 (propuesto)
     - ``num_threads``, ``provider`` en ``config`` del catálogo
   * - Loading, execution y unloading
     - Interna
     - Diseño §18.4 (reutilización de runtimes, hipótesis)
     - §4.2
   * - Update
     - Usuario
     - UC-39 A5 (propuesto): otra versión es un modelo distinto
     - Revisión fijada que solo cambia con ``--pin`` y revisión de licencia (``export_mobile_models.py``, docstring)
   * - Removal
     - Usuario
     - UC-39 A7 (propuesto): no con un job activo
     - —
   * - Recovery
     - Interna
     - UC-39 A4 (propuesto): modelo dañado se marca
     - Archivo de cero bytes o enlace roto no cuentan como instalados (``omnivoice_gguf/README.md``)

11.2 Estados conceptuales (§84)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Los once términos de la instrucción no son estados de un único modelo: pertenecen a dimensiones distintas de las :doc:`dimensiones de estado de ehangor </analysis/behavior-models>` (§1.2), y un modelo puede estar en varios a la vez. **INSTALLED no equivale a QUALIFIED.** No se implementa ni se dibuja una máquina de estados.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Término
     - Dimensión de ehangor
     - Respecto de qué
     - Coexiste con
   * - DISCOVERED
     - Hecho de catálogo (no es estado)
     - Catálogo
     - Todos
   * - COMPATIBLE
     - Condición calculada
     - Modelo, runtime, backend y dispositivo
     - DOWNLOADABLE, INSTALLED
   * - DOWNLOADABLE
     - Condición calculada
     - Origen accesible y licencia aceptable
     - COMPATIBLE o no
   * - INSTALLED
     - Estado del dominio (archivos presentes y registrados)
     - Instalación
     - FAILED (verificación), RESTRICTED
   * - VERIFIED
     - Resultado de una comprobación
     - Integridad y procedencia en un momento
     - INSTALLED
   * - EXECUTABLE
     - Resultado de una comprobación
     - Una ejecución demostrada en un dispositivo y backend
     - No implica QUALIFIED
   * - QUALIFIED
     - Resultado de una comprobación
     - **Una actividad** y sus criterios (idioma, calidad, tiempo) en un dispositivo
     - Puede estar cualificado para transcribir inglés y no español
   * - ACTIVE
     - Preferencia del Usuario
     - Una operación (predeterminado)
     - RESIDENT o no
   * - RESIDENT
     - Estado técnico interno
     - Un proceso en un momento
     - No se persiste como estado del dominio
   * - RESTRICTED
     - Condición (licencia, plataforma, política)
     - Un uso (por ejemplo, comercial)
     - INSTALLED, QUALIFIED
   * - FAILED
     - Resultado de una comprobación o de una ejecución
     - La última comprobación
     - INSTALLED

**Disposición:** ALREADY_COVERED por el modelo de comportamiento vigente, que no asigna modelo de estados al Modelo de inferencia (DC-18: «se crean, se modifican o se eliminan sin condiciones intermedias que las reglas distingan»); la tabla muestra que los términos de la instrucción son, salvo INSTALLED, resultados de comprobación, condiciones calculadas o estado técnico, lo que **confirma** esa decisión en lugar de contradecirla (II). EXTENDS_EXISTING: QUALIFIED es relativo a una actividad, no al modelo.

.. _knowledge-base-research-on-device-inference-analysis-catalog:

11.3 Información de catálogo (§85)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Campos observados en el catálogo de VoiceBlueprintPro (``mobile/contract/models.json``) y en el manifiesto de MLC (``mlc-model-manifest.json``), frente a lo que §85 pide. Sin elegir representación (JSON, SQLite, YAML: §85).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Información (§85)
     - VoiceBlueprintPro
     - MLC LLM
     - ehangor
   * - Identidad, familia, revisión
     - ``id``, ``name``, ``repo``, ``revision`` (40 hexadecimales obligatorios)
     - ``schema_version``; pesos y biblioteca enlazados
     - DC-18 (identidad inferida)
   * - Capacidad e idiomas
     - ``capability`` (``tts``, ``asr``, ``asr-stream``, ``clone``, ``translate``); ``languages``
     - Funciones exportadas por rol
     - UC-39, paso 2 («operaciones»)
   * - Formato, cuantización, archivos
     - ``files`` con ``path``, ``size``, ``sha256``, ``role`` (``encoder``, ``tokenizer``, ``espeak-data``...)
     - Tamaños calculados por forma de los parámetros
     - UC-39, paso 2 («formato, tamaño»)
   * - Origen y hashes
     - URL fijada (``resolve/<revision>``) o activo de GitHub Releases validado
     - —
     - UC-39, paso 6 («procedencia»); patrón de ``third_party/ffmpeg/SOURCE.md`` (ADR-0039)
   * - Runtime, backends, plataformas
     - ``runtime``; ``config.provider``; ``min_ram_gb``
     - ``required_features``, ``max_storage_buffer_binding_size``
     - Diseño §18.5
   * - Memoria
     - ``min_ram_gb`` (declarada)
     - ``estimated_device_memory_bytes`` (cota inferior)
     - SUP-P10 (propuesto)
   * - Configuración
     - ``config`` por runtime (hilos, voz, frecuencia de muestreo)
     - —
     - UC-39 A6
   * - Licencias y restricciones
     - ``licence`` con ``category``, ``requires_acceptance``, ``commercial_inference``, ``redistribution``, ``voice_rights``, ``evidence_url`` y ``evidence_revision``
     - —
     - UC-39, paso 3; R-37
   * - Rendimiento, calidad, cualificación
     - No en el catálogo
     - No
     - Parte XVIII de la instrucción

**Hallazgo INF-CAT-1 (OD):** VoiceBlueprintPro separa la **revisión de la evidencia de licencia** de la revisión de los pesos (``evidence_revision`` frente a ``revision``) y fija la huella de los términos. El caso OmniVoice (§3) muestra por qué: la licencia de la ficha cambió entre revisiones del mismo repositorio. **EXTENDS_EXISTING** (UC-39, paso 6; R-37): la licencia de un modelo se registra con la revisión de la evidencia, no solo con el nombre.

11.4 Descarga bajo demanda frente a lo que ya existe (§86)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Mecanismos existentes de ehangor (OC en este repositorio, ``37c76d4``):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Necesidad (§86)
     - Mecanismo existente
     - Cobertura para modelos
   * - Instalación separada de aplicación y dependencias
     - ADR-0038 y ADR-0039: la build de ffmpeg fuera del repositorio, en ``<datos del usuario>/ehangor/ffmpeg/<build>/``, una vez por usuario y máquina
     - Patrón aplicable: ``<datos del usuario>/ehangor/<modelos>`` (PC, sin decidir). En móvil, los datos de la aplicación los fija el sistema (II)
   * - Versiones fijadas y procedencia
     - Manifiesto versionado ``third_party/ffmpeg/SOURCE.md`` con SHA-256 del zip y de ``LICENSE.txt`` (``scripts/acquire_ffmpeg.py``, ``read_manifest``)
     - Mismo patrón: manifiesto de modelos con revisión y SHA-256 por archivo
   * - Verificación SHA-256
     - ``sha256_of`` y ``verify_build`` (``scripts/acquire_ffmpeg.py:107-147``); caché de sumas por tamaño y fecha (``ehangor/ffmpeg_discovery/checksum_cache.py``, ADR-0006)
     - Directa; la caché evita recalcular cientos de MB en cada arranque
   * - Archivos incompletos y publicación atómica
     - Extracción en carpeta temporal del mismo sistema de archivos y ``rename`` (``install_build``, l. 182-202); parciales de medios en ``partial_directory()`` por job (``ehangor/jobs/job.py:144``)
     - Directa
   * - Descargas parciales y reanudación
     - Medios: yt-dlp con ``continuedl`` (``ehangor/media_extraction/yt_dlp_parameters.py:84``). ffmpeg: **sin reanudación** (``download`` copia la respuesta entera, ``scripts/acquire_ffmpeg.py:149-159``)
     - **Brecha:** ningún mecanismo existente reanuda una descarga HTTP genérica. UC-39 A3 lo propone
   * - Espacio disponible y reservas
     - UC-17 (aceptado, implementación ausente); R-22 (comprobación previa con falsa seguridad)
     - Brecha compartida con los medios
   * - Concurrencia de descargas
     - Cola y pool de workers (UC-02, ADR-0034)
     - Si la descarga de un modelo es un job, hereda la concurrencia; no está decidido (II)
   * - Consentimiento, licencia, conectividad
     - UC-39, paso 3; E1; condiciones externas (DC-12)
     - UC-39 lo cubre en orientación
   * - Actualización y eliminación
     - UC-39 A5 y A7 (propuestos)
     - Cubierto en orientación

**Disposición:** ALREADY_COVERED en orientación por UC-39 y el diseño §18.6 («Reutiliza los mecanismos existentes para descargas y resultados»). **EXTENDS_EXISTING con una corrección factual (CONFLICT menor):** el diseño §18.6 y UC-39, paso 4, dan por existente la «descarga reanudable», pero en el código solo hay reanudación de medios por yt-dlp; la obtención de ffmpeg no reanuda. La ampliación natural es reutilizar verificación, manifiesto y publicación atómica de la obtención de ffmpeg y añadir reanudación a ese mismo mecanismo, **sin un segundo sistema de descargas** (§86; PC).

12. Recursos y selección de ejecución (Parte XVI)
-------------------------------------------------

12.1 Hardware discovery (§87)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Información
     - Cómo la obtienen las referencias
     - Detección
     - Disponibilidad
     - Compatibilidad
     - Ejecución demostrada
   * - CPU, arquitectura, instrucciones, núcleos
     - ``/proc/cpuinfo`` en whisper.android (``LibWhisper.kt:173``, ``WhisperCpuConfig.kt:63``); variantes de CPU de ggml elegidas en tiempo de ejecución
     - Sí
     - Núcleos ocupados: no
     - Por variante de biblioteca
     - No
   * - GPU, fabricante, controladores
     - ``ggml_backend_dev_type``, ``ggml_backend_dev_get_props`` (``ggml-backend.h:191-192``); mensaje ``ggml_vulkan: Using ...`` (``docs/build.md:557-558``)
     - Sí
     - Parcial
     - No: un tipo no compilado cae a otro kernel (§7.3)
     - No
   * - NPU
     - LiteRT-LM: bibliotecas de NPU desde ``nativeLibraryDir`` o módulos de Play (``Config.kt:152-158``); artefactos por SoC
     - Por presencia de bibliotecas
     - No investigado
     - Solo con artefactos por SoC
     - No
   * - RAM, memoria disponible, presión
     - Sistema operativo; jetsam en iOS (``running-on-ios.md``)
     - Sí
     - Momentánea
     - —
     - —
   * - VRAM
     - ``ggml_backend_dev_memory`` (libre y total por dispositivo, ``ggml-backend.h:190``)
     - Sí
     - Momentánea
     - Depende de la caché KV y el contexto
     - No
   * - Almacenamiento, batería, temperatura, red
     - Sistema operativo (no investigado en las referencias)
     - —
     - —
     - —
     - —
   * - Backends disponibles
     - ``llama_supports_gpu_offload``, ``llama_supports_mmap`` (``include/llama.h:577-580``); ``systemInfo()`` en llama.android
     - Sí (compilados)
     - —
     - Por modelo
     - No

**Distinción (§87):** detectar (existe), disponer (está libre ahora), ser compatible (el par modelo, runtime y backend puede ejecutarse) y ejecución demostrada (se ejecutó con criterios) son cuatro conclusiones distintas, de fuentes distintas. **Disposición:** ALREADY_COVERED por SUP-P10 (propuesto: «detectar hardware y backends; identificar compatibilidad por modelo; comprobar corrección...; invalidar si cambia el driver...») y el diseño §18.4 (recursos diferenciados); EXTENDS_EXISTING con la tabla.

12.2 Consumo de memoria (§88)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``total_memory ≈ weights + cache + activations + runtime + application`` (instrucción), más sistema operativo, bibliotecas y operaciones multimedia concurrentes (ffmpeg, yt-dlp en ehangor, R-02).

- **Pesos frente a descarga:** whisper.cpp publica 75 MiB en disco y unos 273 MB en memoria para tiny (3,6 veces) y 142 MiB frente a unos 388 MB para base (OD). El tamaño de descarga no es la RAM necesaria.
- **Caché KV (cálculo propio, II, no medición):** con la configuración publicada de Qwen3-1.7B (28 capas, 8 cabezas KV, dimensión 128), la caché en F16 ocupa 2 × 28 × 8 × 128 × 2 = 114 688 bytes por token: unos 448 MiB con 4 096 tokens y unos 4,4 GiB con el máximo de 40 960. Una caché Q8_0 la reduciría a algo más de la mitad, con las salvedades de §7.3.
- **mmap:** con ``LLAMA_LOAD_MODE_MMAP`` las páginas de los pesos son memoria del archivo que el sistema puede descartar; la memoria residente y la virtual divergen (II).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Tipo de memoria
     - Significado de trabajo (II)
     - Fuente de la observación
   * - Física total
     - RAM instalada
     - Sistema operativo
   * - Disponible
     - La que el sistema puede dar sin presión
     - Sistema operativo
   * - Asignable
     - La que el proceso puede reservar antes de que el sistema lo limite o lo termine (jetsam en iOS)
     - ``running-on-ios.md``
   * - Residente
     - Páginas del proceso en RAM
     - Sistema operativo
   * - Virtual
     - Espacio de direcciones (incluye archivos mapeados)
     - Sistema operativo
   * - Compartida
     - Páginas compartidas entre procesos o con la GPU (memoria unificada en Apple silicon)
     - README de MLX
   * - VRAM dedicada
     - Memoria de la GPU discreta
     - ``ggml_backend_dev_memory``
   * - Máxima
     - Pico durante la operación
     - Medición; no hay cifras propias
   * - Presión
     - Señal del sistema de escasez
     - Sistema operativo

**Disposición:** EXTENDS_EXISTING (diseño §18.4, «Recursos diferenciados» ya enumera RAM, VRAM y memoria unificada; R-39).

12.3 Resource admission (§89)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Entradas observadas o razonadas para admitir o continuar: modelo y revisión, runtime y backend, recursos medidos o declarados, configuración (contexto, hilos), calidad requerida, concurrencia, estado energético y térmico, almacenamiento, restricciones del sistema y trabajos existentes. El diseño §18.4 ya clasifica la evidencia (recurso inexistente, ocupado, estimación, capacidad medida, presupuesto del runtime, fallo efectivo) y el orden de decisión de BR-46 (elegibilidad, recursos, prioridad, orden, desempate).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Ante insuficiencia
     - Cuándo procede
     - Qué no debe ocurrir
     - Cobertura
   * - Diferir
     - Recurso ocupado o temporal
     - Marcar ``FAILED`` una condición externa (BR-04)
     - BR-04, DC-12, BR-46
   * - Liberar recursos
     - Modelos residentes no usados
     - Liberar mientras una operación los usa (diseño §18.4)
     - Diseño §18.4
   * - Reducir concurrencia
     - Varias operaciones compiten
     - —
     - BR-46; ``worker_count``
   * - Otro modelo cualificado
     - Hay otro **cualificado para la misma actividad**
     - Cambiar a uno de menor calidad sin decirlo
     - Sin regla: **brecha** (EXTENDS_EXISTING)
   * - Otro backend
     - CPU en lugar de GPU
     - Ocultar que será más lento
     - Sin regla
   * - Otro dispositivo autorizado
     - Equipo vinculado disponible
     - Enviar datos a un equipo no autorizado
     - Sin caso de uso (§10.4)
   * - Importar un resultado existente
     - Existe un resultado reutilizable
     - Reutilizar sin las condiciones de BR-55 (4)
     - BR-55 (4)
   * - Comunicar la restricción
     - Siempre que no se pueda cumplir la calidad pedida
     - Reducir calidad en silencio
     - Diseño §18.4, «se informa antes de crear el job»

**Hallazgo INF-ADM-1 (OD de VoiceBlueprintPro):** la selección automática de cuantización en escritorio elige el menor cuantizado para la clase ``cpu`` «while native capacity is unverified» (``omnivoice_gguf/README.md``, «Quant variants») y una caché mayor sustituye a la seleccionada si falta la elegida. Es una reducción o un aumento de precisión automáticos documentados, no silenciosos; muestra que la regla «no reducir calidad en silencio» necesita decir qué atributos son parte de la especificación (BR-55 (1): «modelo y versión cuando cambian el resultado») para que una sustitución de cuantización se registre como cambio de especificación o como atributo de ejecución. **EXTENDS_EXISTING** (BR-55 (1), por cualificar por operación).

12.4 Model routing (§90)
~~~~~~~~~~~~~~~~~~~~~~~~

Seis decisiones, no seis componentes (§90). Relaciones (II):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Decisión
     - Pregunta
     - Depende de
     - Restringe a
     - Cobertura
   * - Execution policy
     - ¿Bajo qué condiciones se ejecuta? (solo local, permitir equipo vinculado, permitir proveedor, solo con cargador)
     - Preferencias del Usuario, licencias, privacidad
     - Todas las demás
     - NEED-07; SUP-D03; perfiles de acceso (UC-19)
   * - Model selection
     - ¿Qué modelo satisface la actividad?
     - Actividad, idioma, calidad, licencia, política
     - Runtime selection
     - UC-39 A6 (predeterminado)
   * - Execution target selection
     - ¿Dónde se realiza?
     - Política; modelos instalados en cada destino; disponibilidad
     - Runtime y backend del destino
     - Sin caso de uso (§10.4)
   * - Runtime selection
     - ¿Qué runtime puede ejecutarlo?
     - Formato del modelo; plataforma del destino
     - Backend selection
     - Diseño §18.5
   * - Backend selection
     - ¿Qué recurso usa?
     - Runtime compilado; hardware; cualificación
     - Resource admission
     - SUP-P10
   * - Resource admission
     - ¿Hay recursos suficientes ahora?
     - Las cuatro anteriores; estado del equipo; trabajos existentes
     - Inicio o aplazamiento del job
     - BR-46; diseño §18.4

El orden no es estrictamente secuencial: una admisión negativa puede devolver a la selección de modelo o de destino (alternativas de §12.3), siempre dentro de la política y sin reducir la calidad pedida. **Disposición:** ALREADY_COVERED en parte (BR-46, diseño §18.4 y §18.5, SUP-P10); EXTENDS_EXISTING en la relación explícita entre las seis; las CAP-AI-02, CAP-AI-04, CAP-AI-05 y CAP-AI-08 de la instrucción son responsabilidades de C16 y C09, no capacidades nuevas (II, propuesta para el Responsable).

12.5 Concurrencia y ciclo de vida (§91)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Mecanismo
     - Observado en
     - ¿Necesario para ehangor? (II)
   * - Mutex o serialización por contexto
     - Despachador de un hilo (llama.android, whisper.android); LiteRT-LM prohíbe llamadas concurrentes al motor desde retrollamadas (``c/engine.h:108-113``)
     - Sí, si se integra una biblioteca: lo impone el runtime
   * - Leases y locks
     - Reclamaciones de nombres finales por job en ehangor (``owner_token``, ``ehangor/jobs/job.py:129``)
     - Ya existe para salidas; no demostrado para modelos
   * - Admission control
     - BR-46; diseño §18.4
     - Sí, ya previsto
   * - Límites de concurrencia
     - ``worker_count``; una generación a la vez en Edge0 (análisis §16.3)
     - Sí, por recurso, no solo por worker (diseño §18.4)
   * - Lazy loading y model unloading
     - §8
     - Por medir (diseño §18.4, hipótesis)
   * - Offloading
     - ``n_gpu_layers``
     - Configuración, no mecanismo propio
   * - Reutilización de recursos
     - Modelos residentes en ``tts-server``
     - Por medir
   * - Aislamiento
     - Proceso independiente (§10.2)
     - Según plataforma (R-31, R-33)
   * - Cancelación
     - §4.2
     - Sí; ya prevista (UC-05, diseño §18.4)

**Disposición:** ALREADY_COVERED (diseño §18.4: «No se impone un modelo por worker ni un único runtime compartido»). No se demuestra necesidad de mecanismos adicionales (§91).

**Reconsiderada en la 1.4.2 (§162).** La disposición anterior se conserva aquí como registro. Con evidencia nueva de OGAM, de SmolChat y del código de ehangor, la nueva disposición es **EXTENDS_EXISTING**: se mantiene ALREADY_COVERED para la admisión como concepto, la cancelación en pasos, el aislamiento por proceso en escritorio y la cola única, y se retira «no se demuestra necesidad de mecanismos adicionales» para residencia, expulsión, presupuesto de memoria, ciclo de vida del contexto nativo y serialización de operaciones nativas (:ref:`§19.2 <knowledge-base-research-on-device-inference-analysis-19-differential-coverage-matrix>`).

.. _knowledge-base-research-on-device-inference-analysis-12-6-privacidad-y-control-del-usuario-110:

12.6 Privacidad y control del Usuario (§110)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Ejecutar en local no garantiza la privacidad por sí mismo: «edge» y «local» describen dónde ocurre la inferencia, no qué sale del dispositivo (§2.1). Las referencias lo confirman: PocketPal AI ejecuta los modelos en el teléfono, pero descarga reglas de dispositivo de un CDN y puede enviar los resultados de sus benchmarks a un servicio del proyecto (:doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §4 y §5.1, punto 20); VoiceBlueprintPro extrae la voz de los hablantes sin exigir consentimiento salvo en las llamadas salientes y en el doblaje en el teléfono Android (:doc:`VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §7.2). Para cada pregunta del §110, la condición que permite al Usuario conocer la respuesta y lo que ya existe. Las condiciones son propuestas de esta investigación (EA), no requisitos.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Pregunta del Usuario
     - Condición necesaria (propuesta)
     - Lo que existe
     - Estado
   * - Dónde se procesa su información
     - Cada resultado registra la modalidad y el destino de ejecución (§10.3); ninguna modalidad se sustituye por otra en silencio (§10.4)
     - Modalidades del §10.3; el destino de ejecución es candidato (DC-28) y pregunta abierta (Q13) del :doc:`modelo conceptual </analysis/domain-model>`
     - Pendiente de decisión (Q13)
   * - Qué archivos se transfieren
     - Ninguna transferencia a otro equipo o proveedor sin la decisión explícita del Usuario y sin que el resultado lo registre
     - Riesgo R-49 (transferencia no autorizada); las modalidades de equipo vinculado y servidor propio no tienen caso de uso (§10.3)
     - DEFERRED con las modalidades
   * - Qué modelos se utilizan
     - La procedencia del resultado incluye el modelo con su revisión inmutable
     - DC-18 incluye la revisión en la identidad del modelo; contenido mínimo de procedencia propuesto en el modelo conceptual
     - Candidato
   * - Qué modelos se descargan
     - La descarga es una acción del Usuario con origen, revisión, tamaño, licencia y verificación SHA-256 visibles antes de aceptarla
     - UC-39 (administrar modelos, aceptar licencia); R-37 y R-53; la descarga reanudable no es un mecanismo existente (§11.4)
     - EXTENDS_EXISTING (UC-39)
   * - Qué proveedores intervienen
     - Un proveedor externo solo interviene con un perfil de acceso configurado por el Usuario y queda en la procedencia
     - UC-34 y UC-35 admiten un proveedor configurado por el Usuario (precondición); aviso de salida y tratamiento de la clave en UC-34 A5 (propuesto) y SUP-SEC01
     - EXTENDS_EXISTING (flujos propuestos); procedencia candidata
   * - Qué datos se conservan
     - Los originales no se modifican y los resultados intermedios se conservan o descartan según una política visible
     - BR-52 y BR-53; en el :doc:`modelo conceptual </analysis/domain-model>`, el avance recuperable son los segmentos y resultados intermedios válidos para la especificación vigente
     - ALREADY_COVERED para originales; intermedios candidatos
   * - Qué resultados se generan
     - Cada resultado derivado es consultable con sus entradas y su especificación
     - Resultado derivado y BR-55; UC-25 (gestionar resultados)
     - ALREADY_COVERED en lo especificado
   * - Qué información sale del dispositivo
     - Toda salida de red distinta de la obtención pedida (descargas de modelos o reglas, envío de métricas, proveedores) es identificable y se puede desactivar
     - ES-05 de los :doc:`procesos </analysis/processes>` (traducir con proveedor saca texto del equipo); NEED-07
     - EXTENDS_EXISTING (NEED-07)
   * - Qué recursos se utilizan
     - El producto informa de la memoria, el almacenamiento y la aceleración que pide una operación antes de admitirla
     - Hardware discovery y admisión (§12.1 y §12.3)
     - Candidato (C09)
   * - Qué permisos se requieren
     - Cada permiso de plataforma se pide cuando una operación lo necesita y se explica su motivo
     - Restricciones de Android e iOS (servicios en primer plano, ejecución en segundo plano) en la :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §9
     - Investigación; sin caso de uso

**Disposición:** EXTENDS_EXISTING sobre NEED-07 y C16; ninguna condición se convierte aquí en requisito. La elección de las condiciones corresponde a la reconciliación de la 1.5.0 y, en lo que depende del destino de ejecución, a la decisión sobre Q13.

13. Procesamiento incremental, recuperación y reutilización (Parte XVII)
------------------------------------------------------------------------

13.1 Contenido extenso y ventanas (§92)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Ventana
     - Dónde aparece
     - Origen de la cifra
     - Evidencia
   * - 30 s fija
     - Whisper procesa ventanas de 30 s (``WHISPER_CHUNK_SIZE 30``)
     - Arquitectura del modelo (entrada del encoder), no elección de la aplicación
     - OC, ``include/whisper.h:36``
   * - 15 s objetivo, activada por encima de 30 s
     - Síntesis larga de omnivoice.cpp, con fundido de 0,3 s
     - Configuración del runtime; se puede cambiar (``--chunk-duration``, ``--chunk-threshold``)
     - OC, ``src/omnivoice.h:258``; ``docs/ARCHITECTURE.md:696-697``
   * - Adaptativa por voz
     - VAD: segmentos con ``min_silence_duration_ms``, ``max_speech_duration_s``, ``speech_pad_ms``, ``samples_overlap``
     - Señal de audio
     - OC, ``include/whisper.h:196-203``
   * - Adaptativa por texto
     - Troceo por puntuación con presupuesto de caracteres derivado de la duración (omnivoice.cpp)
     - Texto
     - OD, ``docs/ARCHITECTURE.md`` («Text chunking»)
   * - 10, 20 y 60 s
     - No encontradas como valores por omisión en las referencias leídas
     - —
     - Ausencia en los archivos leídos (no prueba general)

Ninguna cifra se impone (§92). La elección depende de la operación: en ASR la ventana del modelo y la VAD; en TTS la puntuación; en traducción y resumen, unidades lingüísticas con contexto (II).

13.2 Segmentación física frente a semántica (§93)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Unidad
     - Física o semántica
     - Riesgo al cortar
     - Mecanismo observado
   * - Fragmento físico de archivo
     - Física
     - Ninguno lingüístico; no sirve para reanudar inferencia
     - Partes ``.part`` de yt-dlp
   * - Ventana de audio
     - Física
     - Palabras divididas en el borde; duplicados en el solapamiento
     - ``samples_overlap`` de la VAD; ``offset_ms`` y ``duration_ms`` (``include/whisper.h:496-497``)
   * - Segmento ASR
     - Producida por el modelo
     - Marcas temporales desplazadas al reconciliar
     - ``token_timestamps``, ``split_on_word``
   * - Frase y párrafo
     - Semántica
     - —
     - Troceo por puntuación de omnivoice.cpp
   * - Intervención de hablante
     - Semántica (diarización)
     - Cambio de hablante dentro de una ventana
     - pyannote, Sortformer
   * - Capítulo
     - Semántica o metadato
     - —
     - Capítulos del sitio (información complementaria)
   * - Unidad de traducción
     - Semántica
     - Pérdida de contexto entre unidades
     - ``no_context`` de whisper.cpp muestra que el contexto previo se pasa como prompt (``include/whisper.h:500``)
   * - Segmento de subtítulo
     - De presentación
     - Límites de línea y duración
     - ``max_len`` (``include/whisper.h:512``)
   * - Segmento de doblaje
     - De producción
     - Desincronización si cambia la duración de la voz
     - Fundido entre fragmentos (omnivoice.cpp)

Dividir un archivo en fragmentos no demuestra una división semánticamente correcta (§93). Reconciliar exige identidad y orden de segmentos, marcas temporales en una base común y eliminación de duplicados del solapamiento; ninguna referencia leída ofrece un contrato general de reconciliación (II). **Disposición:** EXTENDS_EXISTING (diseño §18.3, «Recuperación por operación y segmento»; DC-25 Resultado intermedio, candidato).

13.3 Checkpoints (§94)
~~~~~~~~~~~~~~~~~~~~~~

Información mínima para continuar sin repetir operaciones válidas (II, contrastada con el diseño §18.2 y §18.3 y con BR-55):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Información
     - ¿Por qué?
     - Cobertura
   * - Identidad de las entradas y su resumen
     - Saber que la entrada no cambió
     - Identidad del contenido (media key); resumen (UC-26)
   * - Especificación (operación, idioma, modelo y revisión, configuración que afecta al resultado)
     - Saber que el resultado parcial sigue siendo válido
     - BR-55 (1); diseño §18.2
   * - Posición procesada y segmentos completados, con su identidad y sus marcas temporales
     - Continuar desde el siguiente
     - Diseño §18.3 («artefacto de recuperación»)
   * - Resultados parciales con resumen
     - Detectar corrupción
     - BR-55 (3)
   * - Referencia de voz (para clonación) y su autorización
     - Repetir con la misma voz y el mismo consentimiento
     - DC-24 Voz (candidato)
   * - Estado de la semilla del muestreo
     - Reproducir un fragmento generativo
     - omnivoice.cpp encadena el contador Philox entre fragmentos (``docs/ARCHITECTURE.md``, «Long-form TTS pipeline»); llama.cpp guarda estado por secuencia (``llama_state_seq_save_file``)
   * - Errores e intentos
     - Diagnóstico y reintento
     - ``attempt_count`` (``ehangor/jobs/job.py:50``); job events
   * - Estado
     - Recuperar tras el cierre
     - ``JobStatus`` y recuperación (UC-06)

13.4 Recuperación (§95)
~~~~~~~~~~~~~~~~~~~~~~~

Vocabulario (II): **recuperación** corrige un trabajo que un cierre dejó a medias (en ehangor, ``recover_from_interruption``: ``RUNNING`` vuelve a ``PENDING``, ``ehangor/jobs/job.py:230``); **reanudación** continúa desde un checkpoint sin repetir lo válido; **reintento** vuelve a ejecutar lo que falló (UC-07, ``Job.retry`` incrementa ``attempt_count``); **nueva ejecución** realiza otra vez una especificación ya terminada, con otro resultado posible (BR-55 (2)).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Escenario
     - Tratamiento existente o previsto
     - Brecha para inferencia
   * - Cancelación voluntaria
     - UC-05; cancelación cooperativa (``ehangor/workers/job_cancellation.py``)
     - La granularidad depende del runtime (§4.2)
   * - Terminación de proceso, cierre de aplicación, reinicio
     - UC-06; ``RecoverInterruptedJobs``
     - Reanudar por segmento: diseño §18.3, pendiente
   * - Presión de memoria
     - ``WORKER_CRASHED`` si muere el worker; R-39
     - En iOS, jetsam termina la aplicación entera si la inferencia es integrada (§10.2)
   * - Falta de almacenamiento
     - UC-17 (ausente); R-22
     - Mismo tratamiento que los medios
   * - Interrupción de red
     - Condición externa (DC-12; implementación pendiente, R-21)
     - Descarga de modelo y equipo vinculado
   * - Descarga incompleta
     - Medios: parciales de yt-dlp; ffmpeg: no reanuda
     - §11.4
   * - Pérdida del equipo vinculado
     - Ninguno
     - Condición externa candidata (§10.4)
   * - Cambio de modelo o de configuración
     - BR-55 (4): «ninguna modificación lo invalidó»
     - Qué atributos invalidan se fija por operación (diseño §18.2)
   * - Corrupción de resultados
     - BR-55 (3); UC-26
     - —

13.5 Regeneración selectiva (§96)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Regla de partida (BR-55 (1) y (4), aprobada en su orientación): un resultado sigue siendo reutilizable si su especificación no cambió en un atributo que afecte al resultado y su integridad se comprueba. Propagación por dependencia (II):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Cambia
     - Invalida
     - No invalida
   * - Contenido original
     - Todo lo derivado de él
     - Resultados de otros contenidos
   * - Transcripción (un segmento)
     - Traducción, subtítulos y voz de ese segmento
     - Los demás segmentos, si la segmentación no cambia
   * - Traducción o criterios terminológicos
     - Subtítulos traducidos y voz de los segmentos afectados
     - La transcripción
   * - Idioma de destino
     - Traducción y todo lo que depende de ella
     - Transcripción
   * - Hablante (diarización)
     - Asignación de voces de las intervenciones afectadas
     - El texto
   * - Voz o referencia de voz
     - Audio generado con ella
     - Texto, traducción, subtítulos
   * - Modelo o revisión
     - Los resultados de esa operación **si** el modelo forma parte de la especificación de esa operación
     - Resultados de otras operaciones; ejecuciones con atributos solo de ejecución (backend, hilos)
   * - Marcas temporales
     - Subtítulos y sincronización del doblaje
     - El texto

No toda modificación obliga a regenerar todo, y no se reutiliza un resultado cuya validez no pueda establecerse (§96). **Disposición:** ALREADY_COVERED en orientación (BR-55; diseño §18.2 y §18.3; R-42); EXTENDS_EXISTING con la tabla de propagación, por cualificar por operación.

13.6 Mecanismos existentes de ehangor (§97)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Mecanismo
     - Implementación (``37c76d4``)
     - Cobertura conceptual para inferencia
     - Brecha
   * - Cola
     - ``ehangor/job_queue/``; peticiones por SQLite (ADR-0034)
     - Una sola cola para todas las operaciones (diseño §18.3: operaciones independientes y etapas internas)
     - ``JobKind`` solo tiene ``EXPANSION`` y ``DOWNLOAD`` (``ehangor/jobs/job_kind.py``): ampliar, no duplicar
   * - Job y estados
     - ``JobStatus`` con siete estados y ``ALLOWED_TRANSITIONS`` (``ehangor/jobs/job_lifecycle.py``)
     - Suficientes para una operación de inferencia completa
     - Progreso por segmento: estado de ejecución, no del dominio (modelos de comportamiento §1.2)
   * - Reintentos
     - ``Job.retry``, ``attempt_count`` (``ehangor/jobs/job.py:111-120``); UC-07
     - Reintento de una operación
     - Distinguir reintento de reanudación por segmento
   * - Cancelación
     - Cooperativa en el worker y terminación del árbol de procesos (``ehangor/workers/``)
     - Igual para un runtime en proceso aparte
     - Biblioteca integrada: solo cooperativa (§4.2)
   * - Recuperación
     - ``RecoverInterruptedJobs`` (UC-06)
     - Directa
     - Reanudación por segmento (diseño §18.3, pendiente)
   * - Persistencia
     - ``SqliteJobStore``, migraciones (``ehangor/job_storage/``)
     - Directa para jobs
     - Artefactos de recuperación e intermedios: dónde viven, pendiente (diseño §18.3)
   * - Motivos de fallo
     - ``FailureReason`` (``NETWORK`` ... ``WORKER_CRASHED``, ``UNKNOWN``)
     - Parcial
     - Faltan categorías de inferencia (recurso insuficiente, licencia, modelo dañado): diseño §18.8, «Errores»
   * - Descargas
     - yt-dlp con parciales por job; obtención de ffmpeg
     - §11.4
     - Reanudación HTTP genérica
   * - Verificación e integridad
     - SHA-256 y caché de sumas; UC-26 (ausente para medios)
     - Directa para modelos
     - —

**Conclusión (II, PC):** los escenarios de inferencia caben en la cola, el job, los reintentos, la cancelación, la recuperación y la persistencia existentes, ampliados con nuevos tipos de job, motivos de fallo y evidencia de recuperación por segmento. No se encuentra ninguna necesidad que exija una segunda cola, un segundo sistema de trabajos o un segundo sistema de recuperación (§97). **Disposición:** ALREADY_COVERED (diseño §18.3 y §18.6; ADR-0035 en orientación).

**Revisada en la 1.4.2 sin cambio de disposición:** la comparación contractual con OGAM y SmolChat confirma la conclusión y la precisa: las responsabilidades de recursos y de contexto nativo que la cola no cubre necesitan contratos diferenciados, no una segunda cola (:ref:`§19.6 <knowledge-base-research-on-device-inference-analysis-19-6-consolidation>`).

14. Licencias por componente (§106 y §107)
------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Componente
     - Licencia observada
     - Condición relevante (II salvo cita)
   * - Runtimes: llama.cpp, whisper.cpp, MLX, MLX Swift, omnivoice.cpp
     - MIT
     - Aviso de copyright al redistribuir
   * - Runtimes: sherpa-onnx, LiteRT-LM, MLC LLM, MNN, Cactus
     - Apache-2.0
     - Aviso y ``NOTICE`` al redistribuir
   * - Runtime: ExecuTorch
     - BSD
     - Aviso al redistribuir
   * - ONNX Runtime (dependencia de sherpa-onnx; binarios de ``csukuangfj/onnxruntime-libs``, ``build-ios.sh:15``)
     - No verificada en esta ejecución
     - Los binarios proceden de un repositorio de terceros, no del proyecto: procedencia por cualificar
   * - Piper (motor)
     - MIT (``rhasspy/piper``, archivado); GPL-3.0 (``OHF-Voice/piper1-gpl``)
     - Elegir la versión condiciona la licencia del motor (§107: uso independiente o integración conforme)
   * - Datos de eSpeak NG (fonemización de Piper, Kitten, Kokoro, ZipVoice)
     - GPL-3.0 (notas de ``models.json``)
     - Componente de datos con licencia propia, distinta de la del modelo
   * - Pesos: Qwen3, SmolLM, MiniLM, MarianMT, Kokoro, Kitten, ZipVoice, MADLAD, Qwen3-VL, Qwen3-Embedding
     - apache-2.0
     - —
   * - Pesos: Whisper (original), M2M100, Silero VAD, pyannote 3.1
     - MIT (Whisper: ``LICENSE`` de ``openai/whisper``; la ficha HF dice apache-2.0)
     - Conversiones sin licencia declarada: «NOASSERTION»
   * - Pesos: Parakeet, pyannote community-1, Pocket TTS (original)
     - cc-by-4.0
     - Atribución
   * - Pesos no comerciales: NLLB, OmniVoice (preentrenado), Sortformer; Pocket TTS (conversión int8, según su README)
     - cc-by-nc-4.0 o restricción no comercial
     - Afecta al modelo comercial aprobado (C18, NEED-09): R-37
   * - Pesos con términos propios: Gemma, EmbeddingGemma, Llama 3.2, Qwen2.5-VL-3B («qwen-research»), Supertonic (OpenRAIL)
     - Términos del titular; acceso con aceptación en Gemma y Llama
     - Restricciones de uso y de redistribución por cualificar
   * - Referencias de voz
     - Del titular de la voz
     - Consentimiento obligatorio para clonar (UC-37, UC-43); VoiceBlueprintPro: «use only a reference voice you have permission to clone» (notas de ``pocket-tts-int8-en``)
   * - Resultados generados
     - No investigado
     - ``commercial_outputs: unknown`` en todas las entradas de ``models.json``

Las licencias no impiden investigar comportamiento ni contratos (§107). **Disposición:** EXTENDS_EXISTING (R-37; diseño §18.5, «Licencias»).

15. Disposición de hallazgos (§134)
-----------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Hallazgo
     - Evidencia
     - Disposición
     - Autoridad afectada
   * - INF-01
     - Glosario diferenciado; teléfono frente a equipo del Usuario
     - II, OC (§2.1)
     - EXTENDS_EXISTING
     - Diccionario del dominio (propuesta, §17)
   * - INF-02
     - Cada actividad tiene alternativa especializada sin LLM generalista; el resultado importado es alternativa de primera clase
     - OD, OC (§2.2)
     - ALREADY_COVERED / EXTENDS_EXISTING
     - C16; UC-24; NEED-07
   * - INF-03
     - Familia, tamaño y licencia dependen del modelo, revisión y conversión; cuatro ejemplos con pesos no comerciales
     - VM, OD (§3)
     - EXTENDS_EXISTING
     - UC-39; R-37
   * - INF-04
     - Licencia de OmniVoice: apache-2.0 en la revisión fijada de la conversión GGUF, CC-BY-NC en la vigente y en el original; el README del motor de escritorio de VoiceBlueprintPro (``backend/engines/omnivoice_gguf/README.md``, línea 10) dice Apache-2.0; su registro de licencias (``backend/config/model_licenses.json``) y su catálogo móvil dicen CC-BY-NC-4.0
     - OD (§3, §11.3)
     - CONFLICT (en la referencia, no en ehangor)
     - R-37; estudio de VoiceBlueprintPro
   * - INF-05
     - Cancelación no uniforme entre runtimes
     - OC (§4.2)
     - ALREADY_COVERED
     - Diseño §18.4
   * - INF-06
     - Cifras de memoria publicadas son cotas o estimaciones de alcance distinto; descarga ≠ RAM
     - OD (§4.2, §12.2)
     - EXTENDS_EXISTING
     - Diseño §18.4; SUP-P10
   * - INF-07
     - Separación de 17 conceptos técnicos; detección ≠ compatibilidad
     - OC, OD (§5)
     - ALREADY_COVERED / EXTENDS_EXISTING
     - DC-18; diseño §18.5
   * - INF-08
     - Las cifras del §75 son totales verificados de conversiones concretas del catálogo de VoiceBlueprintPro, no tamaños de familia; identificador de OmniVoice inconsistente
     - VM (§6)
     - EXTENDS_EXISTING
     - UC-39
   * - INF-09
     - Tamaño teórico frente a real; menos bits sin mejor rendimiento
     - OD, II (§7)
     - EXTENDS_EXISTING
     - Diseño §18.5; R-38
   * - INF-10
     - Optimizaciones pertenecen al runtime o al modelo salvo carga, liberación, contexto e incremental
     - OC (§8)
     - EXTENDS_EXISTING
     - Diseño §18.4
   * - INF-11
     - Matrices Modelo–Runtime, Runtime–Plataforma, Capacidad–Modelo
     - OC, OD (§9)
     - EXTENDS_EXISTING
     - Análisis de requisitos §16.6
   * - INF-12
     - OmniVoice sin runtime móvil documentado
     - OD (§9.2)
     - UNVERIFIED
     - UC-37, UC-38; R-39
   * - INF-13
     - Integración móvil: JNI propio por runtime; serialización por contexto; varias ``.so`` por ABI
     - OC (§10.1)
     - EXTENDS_EXISTING
     - Diseño §18.9; R-36
   * - INF-14
     - Cinco alternativas de ejecución comparadas
     - OC, OD (§10.2)
     - EXTENDS_EXISTING
     - Diseño §18.4; R-31, R-33, R-35
   * - INF-15
     - Modalidades companion y self-hosted sin caso de uso
     - II (§10.3)
     - DEFERRED
     - C16; NEED-07
   * - INF-16
     - Equipos vinculados: necesidades y restricciones
     - II (§10.4)
     - NEW_CANDIDATE (necesidad)
     - C16, C09; SUP-D03
   * - INF-17
     - Perfiles reconstruidos como sumas verificadas
     - VM (§10.5)
     - EXTENDS_EXISTING
     - UC-39; SUP-P10
   * - INF-18
     - Estados del §84 son dimensiones distintas; confirma que DC-18 no tiene máquina de estados; QUALIFIED es relativo a una actividad
     - II (§11.2)
     - ALREADY_COVERED / EXTENDS_EXISTING
     - Modelos de comportamiento §1.1 y §1.2
   * - INF-19
     - Revisión de la evidencia de licencia separada de la revisión de los pesos
     - OD (§11.3)
     - EXTENDS_EXISTING
     - UC-39, paso 6; R-37
   * - INF-20
     - La «descarga reanudable» que el diseño §18.6 da por existente solo existe para medios (yt-dlp); la obtención de ffmpeg no reanuda
     - OC (§11.4)
     - CONFLICT (menor, factual) / EXTENDS_EXISTING
     - Diseño §18.6; UC-39, paso 4
   * - INF-21
     - Detección, disponibilidad, compatibilidad y ejecución demostrada
     - OC (§12.1)
     - ALREADY_COVERED
     - SUP-P10
   * - INF-22
     - Alternativas ante insuficiencia; sustitución automática de cuantización en VoiceBlueprintPro
     - OD (§12.3)
     - EXTENDS_EXISTING
     - BR-46; BR-55 (1); diseño §18.4
   * - INF-23
     - Relaciones entre las seis decisiones de enrutamiento
     - II (§12.4)
     - EXTENDS_EXISTING
     - BR-46; diseño §18.4 y §18.5
   * - INF-24
     - Ventanas: 30 s de Whisper es del modelo; 15/30 s de omnivoice.cpp, configuración; 10, 20 y 60 s no encontradas
     - OC (§13.1)
     - EXTENDS_EXISTING
     - Diseño §18.3
   * - INF-25
     - Checkpoints, recuperación y regeneración selectiva
     - II (§13.3 a §13.5)
     - ALREADY_COVERED / EXTENDS_EXISTING
     - BR-55; diseño §18.2 y §18.3; DC-21, DC-25
   * - INF-26
     - Sin necesidad de segunda cola, segundo sistema de trabajos ni de recuperación
     - OC (§13.6)
     - ALREADY_COVERED
     - ADR-0034, ADR-0035; diseño §18.3
   * - INF-27
     - Cactus cambió de SDK general a paquete Python; ya no es un runtime móvil integrable en su HEAD
     - AP (§1.2)
     - NOT_APPLICABLE
     - Inventario de referencias
   * - INF-28
     - ONNX Runtime sin clon: solo documentación
     - Ausencia (§1.2)
     - UNVERIFIED
     - Inventario de referencias
   * - INF-29 (1.4.2)
     - Disposición del §12.5 reconsiderada: la cobertura se apoyaba en la ausencia de una imposición, no en un contrato; la serialización la hace quien integra, no el runtime
     - Inspeccionado (ehangor, OGAM, SmolChat); II (§19.2)
     - EXTENDS_EXISTING (antes ALREADY_COVERED)
     - Diseño §18.4; BR-46; SUP-P10
   * - INF-30 (1.4.2)
     - La cancelación cooperativa de ehangor solo se observa en el siguiente evento publicado; una operación que no publica se detiene terminando el árbol de procesos
     - Inspeccionado (``worker_loop.py:70-88``; ``run_queue.py:174-192``); Cubierto por pruebas (§19.5)
     - EXTENDS_EXISTING
     - Diseño §18.4; UC-05; R-33
   * - INF-31 (1.4.2)
     - Workers persistentes conservan estado entre jobs: un modelo cargado en un worker quedaría residente sin que la cola lo sepa
     - Inspeccionado (``worker_loop.py:122``; ``process_worker_pool.py:312-327``); II
     - EXTENDS_EXISTING
     - Diseño §18.4; R-39
   * - INF-32 (1.4.2)
     - Matriz diferencial de 19 responsabilidades: 4 cubiertas, 8 parciales, 3 no cubiertas, 3 diferidas, 1 no aplicable
     - Inspeccionado; II (§19.4 y §19.5)
     - Por responsabilidad (§19.4)
     - C03, C05, C09, C13, C16, C17
   * - INF-33 (1.4.2)
     - Consolidación sin segundo mecanismo; contratos diferenciados para admisión, residencia, expulsión, contexto nativo, *backend* y sustitución de modelo
     - II, PC (§19.6)
     - ALREADY_COVERED (INF-26 confirmado) / EXTENDS_EXISTING
     - ADR-0034, ADR-0035; diseño §18.4

16. Riesgos candidatos (§119): equivalencias con el registro
------------------------------------------------------------

**Advertencia de identidad:** los identificadores provisionales del §119 de la instrucción (numerados R-01 a R-18 en la instrucción) **coinciden con identificadores vigentes** de la :doc:`lista de riesgos </project-management/risk-list>` (por ejemplo, R-01 es allí el pool de procesos con *spawn*). Aquí se escriben como «§119 n.º nn» y no deben registrarse con esos números (§136). Propuesta, no modificación del registro; no se asignan probabilidades ni severidades (§119).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Riesgo del §119
     - Equivalencia en el registro
     - Disposición
     - Evidencia de esta investigación
   * - §119 n.º 01 Modelos demasiado grandes
     - R-39 (variabilidad del hardware)
     - EXTENDS_EXISTING
     - Doblaje local 2,6 GB de pesos; OmniVoice exige 8 GB declarados (§10.5)
   * - §119 n.º 02 Degradación por cuantización
     - R-38 (calidad variable)
     - EXTENDS_EXISTING
     - §7.2: ninguna referencia mide calidad comparable
   * - §119 n.º 03 Memoria insuficiente
     - R-39; R-02 (memoria de ffmpeg o deno)
     - EXTENDS_EXISTING
     - Memoria ≈ 3,6 veces el archivo según el README de whisper.cpp (OD); 3,4 y 2,6 veces medido en CPU (cualificación, §11); jetsam (§12.2)
   * - §119 n.º 04 Sobrecalentamiento
     - Ninguno
     - NEW_CANDIDATE
     - Sin evidencia propia; diseño §18.4 enumera «condiciones térmicas» como recurso
   * - §119 n.º 05 Batería
     - Ninguno
     - NEW_CANDIDATE
     - Ídem («batería»)
   * - §119 n.º 06 Contexto insuficiente
     - Ninguno
     - NEW_CANDIDATE
     - Caché KV crece con el contexto (§12.2); ventanas (§13.1)
   * - §119 n.º 07 Dependencia de un runtime
     - Ninguno directo (R-07 vigente es yt-dlp)
     - NEW_CANDIDATE
     - Cactus cambió de forma en su HEAD (INF-27); OmniVoice depende de un único runtime C++ (INF-12)
   * - §119 n.º 08 Diferencias entre plataformas
     - R-39; R-31, R-33, R-36
     - EXTENDS_EXISTING
     - §9.2
   * - §119 n.º 09 Descargas interrumpidas
     - R-05 (reanudación de medios); R-21
     - EXTENDS_EXISTING
     - §11.4, INF-20
   * - §119 n.º 10 Pérdida de procesamiento
     - Cubierto por NEED-02 y UC-06; R-25
     - EXTENDS_EXISTING
     - §13.4
   * - §119 n.º 11 Licencias incompatibles
     - R-37
     - EXTENDS_EXISTING
     - INF-03, INF-04
   * - §119 n.º 12 Resultados no reproducibles
     - R-42
     - ALREADY_COVERED
     - Semilla encadenada en omnivoice.cpp (§13.3)
   * - §119 n.º 13 Traducción incorrecta
     - R-38
     - ALREADY_COVERED
     - «translation quality is not guaranteed» (VoiceBlueprintPro, §3)
   * - §119 n.º 14 Desincronización audiovisual
     - Ninguno
     - NEW_CANDIDATE
     - Duración de la voz generada frente al segmento (§13.2)
   * - §119 n.º 15 Dependencia obligatoria de IA
     - Ninguno
     - NEW_CANDIDATE
     - §2.2 y §10.3 muestran que se evita con modalidades sin inferencia
   * - §119 n.º 16 Arquitectura prematura
     - Ninguno
     - NOT_APPLICABLE a esta parte
     - Gobierno de la instrucción
   * - §119 n.º 17 Transferencia no autorizada
     - R-41 (datos del SDK de anuncios), por analogía
     - NEW_CANDIDATE
     - Equipo vinculado y proveedor externo (§10.4)
   * - §119 n.º 18 Incorporación indiscriminada de referencias
     - Ninguno
     - NOT_APPLICABLE a esta parte
     - Gobierno de la instrucción (§108)

Riesgo adicional no listado en el §119: **procedencia de binarios nativos de terceros** (sherpa-onnx descarga ONNX Runtime precompilado de ``csukuangfj/onnxruntime-libs``; Cactus incluye binarios precompilados). Equivalencia parcial: R-03 y R-12 (build de ffmpeg y su licencia). NEW_CANDIDATE.

17. Propuestas para autoridades compartidas
-------------------------------------------

Este documento no modifica autoridades compartidas (contexto de la instrucción). Propuestas concretas para quien las administre:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Autoridad
     - Propuesta
   * - :doc:`Diseño, §18.6 </architecture/03-target-architecture-and-evolution>` y UC-39, paso 4
     - Corregir «descarga reanudable» como mecanismo existente: hoy solo yt-dlp reanuda medios; la reanudación de modelos es una ampliación de la obtención verificada (INF-20)
   * - :doc:`Lista de riesgos </project-management/risk-list>`
     - Registrar los NEW_CANDIDATE de §16 con los siguientes identificadores libres del registro, sin reutilizar los números del §119; ampliar R-37 con la revisión de la evidencia de licencia (INF-19) y el caso OmniVoice (INF-04)
   * - :doc:`Diccionario del dominio </analysis/domain-dictionary>`
     - Añadir, como términos de soporte sin concepto del dominio nuevo, on-device, local, local-first, offline, equipo vinculado y modalidad de ejecución (INF-01)
   * - :doc:`Modelo conceptual </analysis/domain-model>`, DC-18
     - Precisar que la identidad incluye la revisión inmutable y que los archivos auxiliares (tokenizer, vocoder, datos de fonemización) forman parte del modelo con licencias propias (INF-03, INF-07)
   * - :doc:`Reglas de negocio </requirements/business-rules>`, BR-55 (1)
     - Al cualificar por operación, decidir si la cuantización es atributo de la especificación o de la ejecución (INF-22)
   * - :doc:`Inventario de referencias </knowledge-base/research/reference-inventory>`
     - Añadir las once referencias del §1.2 con su commit, licencia y disposición; registrar ONNX Runtime como no obtenido
   * - :doc:`Análisis de requisitos, §16.6 </requirements/requirements-analysis>`
     - Remitir a las matrices del §9 en lugar de duplicarlas
   * - :doc:`Capacidades </analysis/capabilities>`
     - No incrementar la población: CAP-AI-01 a CAP-AI-09 de la instrucción son responsabilidades de C16, C09 y C05 (§12.4); CAP-AI-11 y CAP-AI-12 quedan diferidas sin caso de uso

18. Limitaciones e investigación pendiente
------------------------------------------

- **Sin ejecución:** esta investigación no compiló ni ejecutó ningún runtime; la única ejecución de la 1.4.1 es el experimento de whisper.cpp en CPU del :doc:`análisis de cualificación </knowledge-base/research/inference-qualification-analysis>`, §11 (``EXECUTABLE_NOT_QUALIFIED``); ninguna combinación de §9 está cualificada. Corresponde a la Parte XVIII (cualificación) con el corpus y el procedimiento de esa parte.
- **Clones superficiales y dispersos:** solo se leyeron los archivos citados; la ausencia de un mecanismo (por ejemplo, JSI o cancelación en whisper.android) se refiere a los archivos leídos.
- **ONNX Runtime** sin clon: su código, su licencia y la procedencia de los binarios de ``csukuangfj/onnxruntime-libs`` quedan por verificar.
- **MNN** se leyó del clon de otro responsable; solo su README.
- **Parámetros:** el recuento de parámetros de Qwen3-1.7B (2,03 G en safetensors frente a 1,7 B declarado) y la composición del decoder int8 de Whisper tiny son hipótesis no comprobadas.
- **Memoria:** salvo el RSS máximo medido en el experimento de whisper.cpp en CPU (253,6 MiB con tiny.en y 366,9 MiB con base.en; ``doc/quality/experiments/whisper-cpp-cpu-transcription.json``), todas las cifras de memoria son declaraciones o cálculos.
- **Pesos no descargados:** las licencias de pesos fuera de Hugging Face (Demucs) y de datos (Lessac) no se verificaron.
- **Frontera de continuidad:** el siguiente paso es cualificar en dispositivo, con pesos de menos de 600 MB, al menos Whisper tiny int8 en sherpa-onnx y en whisper.cpp (mismo modelo, dos formatos: §6.2) para medir memoria máxima frente a tamaño de archivo; y contrastar con el estudio de VoiceBlueprintPro la inconsistencia del identificador de OmniVoice (INF-08) y la de su licencia (INF-04).

.. _knowledge-base-research-on-device-inference-analysis-19-differential-coverage-matrix:

19. Reconsideración de recursos y matriz diferencial de cobertura (instrucción 1.4.2, Parte XVIII)
--------------------------------------------------------------------------------------------------

Ampliación del 2026-11-29 (instrucción ehangor 1.4.2, §96 a §99). Esta sección no sustituye las anteriores: recupera la disposición del §12.5 y la reconsidera con una comparación **contractual**, responsabilidad por responsabilidad, entre lo que ehangor ya tiene y lo que muestran Off Grid AI (OGAM) y SmolChat-Android. No diseña componentes, no selecciona runtimes y no autoriza ninguna implementación (instrucción 1.4.2, §5): identificar una responsabilidad no es autorizarla.

19.1 Método, evidencia y fuentes
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Niveles de evidencia (instrucción 1.4.2, §16).** **Declarado** (equivale a AP u OD del §1.1), **Inspeccionado** (OC: ruta, línea, símbolo), **Cubierto por pruebas** (PT: prueba identificada y aserciones leídas, no ejecutada por separado), **Ejecutado**, **Propuesto** (PC) y **Restringido**, más *inferencia del investigador* (II). Ninguna fila de esta sección es un resultado experimental propio.

**Revisión de ehangor.** Todas las rutas de ehangor se inspeccionaron en la rama de integración de la 1.4.2 (``f797d18``, que no cambia código respecto de ``develop`` ``3a96c90``). Las pruebas citadas se identificaron por nombre y se leyeron sus aserciones; solo se ejecutan dentro del gate ``tests`` del repositorio, no una a una.

**Insumos de la misma instrucción**, cuya evidencia sobre las referencias se reutiliza sin repetirla: :doc:`residencia de modelos y memoria </knowledge-base/research/model-residency-and-memory-analysis>` (§2 a §12), :doc:`análisis de SmolChat-Android </knowledge-base/research/smolchat-android-analysis>` (§8 a §16 y §22), :doc:`adquisición de modelos y artefactos </knowledge-base/research/model-artifact-acquisition-analysis>` (§4, §8 y §9), :doc:`ejecución entre dispositivos </knowledge-base/research/linked-device-execution-analysis>` (§3 y §12), :doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>` (§4, §5, §10 y §11) y :doc:`Off Grid AI: plataforma, aceleración e ingeniería </knowledge-base/research/off-grid-ai-analysis>` (§6 a §8 y §14). Las afirmaciones sobre **ehangor** de esos documentos se volvieron a comprobar en el código; las afirmaciones sobre OGAM que deciden una fila se comprobaron en ``25ed01f`` cuando se indica.

**Referencias.** OGAM ``https://github.com/off-grid-ai/OGAM`` ``25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90`` (la política de ``@offgrid/models`` está en un repositorio privado: solo se conoce por pruebas y comentarios, :doc:`residencia, §14 </knowledge-base/research/model-residency-and-memory-analysis>`); SmolChat-Android ``https://github.com/shubham0204/SmolChat-Android`` ``af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3``.

19.2 Recuperación y reconsideración de la disposición del §12.5 (§96 y §162)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento (§162)
     - Contenido
   * - Disposición anterior
     - «**ALREADY_COVERED** (diseño §18.4: "No se impone un modelo por worker ni un único runtime compartido"). No se demuestra necesidad de mecanismos adicionales (§91).» (§12.5, instrucción 1.4.1). La tabla del mismo §12.5 atribuía la serialización por contexto al runtime («lo impone el runtime») y dejaba la carga y descarga perezosas y la reutilización de recursos «por medir»
   * - Evidencia nueva
     - (1) OGAM necesitó, además de un *lock* FIFO global para cargar y descargar (``src/services/modelResidency/index.ts:141-153``, Inspeccionado en ``25ed01f``), un carril nativo por contexto para **todas** las operaciones de transcripción (``src/services/whisperService.ts:111-118``) porque sus fallos nativos ocurrieron entre uso y liberación, no en la carga (:doc:`residencia, §11 </knowledge-base/research/model-residency-and-memory-analysis>`); aun así su contabilidad de residentes diverge de la memoria real (RES-02 a RES-05). (2) SmolChat libera el contexto del chat sin esperar a la operación nativa en curso y no serializa las llamadas del chat, mientras su servidor sí lo hace con un ``Mutex`` (SC-LIFE-01; :doc:`SmolChat, §16 </knowledge-base/research/smolchat-android-analysis>`). (3) En ehangor la cola envía un job por worker libre sin estado de modelos ni de memoria (``ehangor/job_queue/run_queue.py:245-260``), los workers son procesos persistentes que conservan lo que creó su ``MediaSource`` entre jobs (``ehangor/workers/worker_loop.py:122``; ``ehangor/workers/process_worker_pool.py:312-327``) y la cancelación cooperativa solo se observa en el siguiente evento publicado (``ehangor/workers/worker_loop.py:70-88``): una operación que no publica se detiene únicamente terminando el árbol de procesos (``run_queue.py:174-192``; prueba ``test_job_without_progress_is_terminated_with_its_child_after_the_grace_period``, ``tests/job_queue/test_cancellation_with_real_workers.py:166``)
   * - Fundamento
     - La frase citada del diseño **no impone** un modelo de residencia, pero tampoco **asigna** las responsabilidades de residencia, expulsión, presupuesto de memoria, ciclo de vida del contexto nativo y serialización de operaciones nativas: la cobertura se apoyaba en la ausencia de una imposición, no en un contrato. Las dos referencias muestran además que la serialización no la «impone el runtime»: llama.cpp no la proporciona y la tuvo que añadir quien integra la biblioteca (OGAM) o la omitió (chat de SmolChat). Criterio del §98: «la cola puede controlar trabajos sin administrar memoria residente» y «la cancelación de trabajos no demuestra cancelación segura de operaciones nativas»
   * - Impacto
     - Ningún cambio de código, de requisitos ni de identidades. Afecta, cuando se reconcilien, a la redacción del diseño, §18.4, a BR-46 (qué es un recurso), a SUP-P10 (medir la huella tras cargar) y a la cualificación. No justifica una segunda cola, un segundo sistema de trabajos, de descargas o de recuperación ni un coordinador nuevo (§19.6)
   * - Nueva disposición
     - **EXTENDS_EXISTING** para concurrencia y ciclo de vida, con la cobertura por responsabilidad de la matriz (§19.4): Model Residency y Native Operation Serialization no cubiertas; Model Eviction, Memory Budget, Resource Admission y Native Context Lifecycle parcialmente cubiertas. Se **conserva ALREADY_COVERED** para lo que sí tenía contrato: admisión como concepto (BR-46, diseño §18.4), cancelación en pasos (diseño §18.4), aislamiento por proceso en escritorio (ADR-0034) y una única cola (§13.6)

**Contradicción entre las propuestas recibidas y su resolución.** El responsable de residencia propuso cambiar la disposición a EXTENDS_EXISTING (:doc:`residencia, §12.3 </knowledge-base/research/model-residency-and-memory-analysis>`); el de SmolChat, conservar ALREADY_COVERED «para la necesidad» y añadir la evidencia (:doc:`SmolChat, §16 </knowledge-base/research/smolchat-android-analysis>`). Ambas coinciden en los hechos y difieren en el alcance de la frase. Se resuelve dividiéndola: lo que tenía contrato conserva ALREADY_COVERED y la afirmación «no se demuestra necesidad de mecanismos adicionales» se retira, porque la evidencia nueva demuestra necesidades contractuales (no componentes) en cuanto ehangor integre una biblioteca de inferencia en un proceso que no termina por job.

19.3 Criterio de cobertura (§98)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Categorías: **Cubierta**, **Parcialmente cubierta**, **No cubierta**, **No aplicable**, **No necesaria bajo las condiciones actuales**, **Requiere ampliación conceptual**, **Diferida** y **No verificada**. Una responsabilidad está **cubierta** solo si existe un contrato de ehangor (requisito, regla, diseño aprobado o código) que diga qué se garantiza para esa responsabilidad, con evidencia en código o en una autoridad vigente; la coincidencia de nombres no cuenta (la cola ordena trabajos, no modelos residentes). «Condiciones actuales» significa: ehangor obtiene contenido en escritorio con un pool de procesos, sin ninguna capacidad de inferencia implementada. Las disposiciones usan las categorías del §162 de la instrucción 1.4.2 y la autoridad afectada de ehangor.

19.4 Matriz resumida
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Responsabilidad (§97)
     - Cobertura (§98)
     - Disposición
     - Relación funcional
     - Consolidación (§99)
   * - Job Management
     - Cubierta (datos por ampliar)
     - ALREADY_COVERED; EXTENDS_EXISTING en tipos y motivos
     - NEED-01, NEED-02; C03; UC-02, UC-03
     - Se consolida: el mismo job
   * - Queue Management
     - Cubierta para trabajos
     - ALREADY_COVERED
     - NEED-01; C03; BR-46; UC-03
     - Se consolida: la misma cola
   * - Retry
     - Cubierta
     - ALREADY_COVERED
     - NEED-02; C03; UC-07
     - Se consolida
   * - Job Recovery
     - Cubierta para la obtención; por segmento, requiere ampliación conceptual
     - ALREADY_COVERED; EXTENDS_EXISTING (§18.3, INF-20)
     - NEED-02; C05; UC-06
     - Se consolida: la misma recuperación
   * - Resource Admission
     - Parcialmente cubierta
     - EXTENDS_EXISTING
     - NEED-07; C09; BR-46; UC-33 a UC-38
     - Contrato diferenciado en la admisión existente
   * - Memory Budget
     - Parcialmente cubierta; no necesaria bajo las condiciones actuales
     - EXTENDS_EXISTING (estructura); NOT_APPLICABLE (cifras de OGAM)
     - NEED-07; C09; SUP-P10
     - Entrada de la admisión, no servicio propio
   * - Model Management
     - Parcialmente cubierta
     - ALREADY_COVERED en orientación; EXTENDS_EXISTING
     - NEED-05, NEED-07; C13, C16; UC-39, UC-17, UC-26
     - Se consolida con la obtención verificada y la cola
   * - Model Residency
     - No cubierta; requiere ampliación conceptual
     - EXTENDS_EXISTING
     - NEED-07; C09, C16; diseño §18.4
     - Contrato diferenciado (admisión y adaptador del runtime). Ubicación **Propuesta (PC)**: el «adaptador del runtime» no lo define el diseño; queda para una decisión de diseño posterior (QA142-S-14)
   * - Model Eviction
     - Parcialmente cubierta
     - EXTENDS_EXISTING
     - NEED-07; C09; diseño §18.4
     - Contrato diferenciado, con la residencia
   * - Co-residency
     - No necesaria bajo las condiciones actuales; diferida
     - DEFERRED
     - C09, C16; UC-33 a UC-38
     - Resultado de la admisión, no responsabilidad propia
   * - Model Pinning
     - No necesaria bajo las condiciones actuales
     - NOT_APPLICABLE (por ahora)
     - —
     - La protección del modelo en uso pertenece a Model Eviction
   * - Native Context Lifecycle
     - Parcialmente cubierta (proceso aislado sí; biblioteca integrada no)
     - EXTENDS_EXISTING
     - NEED-02; C16; UC-05; R-33
     - Contrato diferenciado del adaptador del runtime. Ubicación **Propuesta (PC)**: el «adaptador del runtime» no lo define el diseño; queda para una decisión de diseño posterior (QA142-S-14)
   * - Native Operation Serialization
     - No cubierta en proceso; no necesaria bajo las condiciones actuales
     - EXTENDS_EXISTING
     - C16; R-33
     - Contrato diferenciado por contexto; nunca una segunda cola. Ubicación **Propuesta (PC)** (§19.6; QA142-S-14)
   * - Runtime Selection
     - Parcialmente cubierta (orientación)
     - ALREADY_COVERED en parte; EXTENDS_EXISTING (§12.4, sin cambio)
     - C16; diseño §18.5
     - Decisión dentro de la operación, no componente
   * - Backend Selection
     - Parcialmente cubierta; requiere ampliación conceptual
     - EXTENDS_EXISTING
     - C09, C16; SUP-P10; R-39
     - Contrato de cualificación y registro
   * - Model Fallback
     - No cubierta; requiere ampliación conceptual
     - EXTENDS_EXISTING (BR-55 (1); INF-22, sin cambio)
     - NEED-07; C16; BR-55; UC-33 a UC-39
     - Regla de la especificación; no es Retry
   * - Execution Target Selection
     - No cubierta; diferida
     - DEFERRED (Q13; INF-15 e INF-16, sin cambio)
     - NEED-07, NEED-08; C09, C16
     - Condición de la ejecución del mismo job
   * - Model Artifact Group
     - Parcialmente cubierta como patrón; requiere ampliación conceptual para modelos
     - NEW_CANDIDATE (concepto, DC-18)
     - NEED-07; C05, C13; UC-39; DC-18
     - Se consolida con la obtención verificada
   * - Embedding Index Lifecycle
     - No cubierta; diferida
     - DEFERRED
     - NEED-04; C17; R-42; DC-26, DC-27
     - Un reindexado sería un job más

19.5 Detalle por responsabilidad
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Cada entrada tiene los diez campos del §97. «Implementación existente» se refiere a ehangor; la evidencia de las referencias se cita por su documento.

**Job Management (solicitudes, estados y trabajos).**

- *Necesidad:* que cada petición del Usuario sea un trabajo persistente con identidad, estado y causa de fallo comprensible (NEED-01, NEED-02).
- *Contrato esperado:* identidad estable; estados y transiciones válidas; tipo de operación; motivo de fallo clasificado; persistencia entre reinicios.
- *Implementación existente:* entidad ``Job`` inmutable (``ehangor/jobs/job.py:31-253``); siete estados (``ehangor/jobs/job_status.py:6-15``) con ``ALLOWED_TRANSITIONS`` (``ehangor/jobs/job_lifecycle.py:5-22``); ``SqliteJobStore`` y bandeja de peticiones por SQLite (ADR-0034). ``JobKind`` solo tiene ``EXPANSION`` y ``DOWNLOAD`` (``ehangor/jobs/job_kind.py:6-10``) y ``FailureReason`` no tiene categorías de recurso, modelo, licencia ni integridad (``ehangor/jobs/failure_reason.py:6-17``).
- *Evidencia:* Inspeccionado. OGAM y SmolChat no aportan un sistema de trabajos que ehangor no tenga (OGAM delega tareas sincronizadas a un escritorio con identidad de ejecución, :doc:`ejecución entre dispositivos, §2 </knowledge-base/research/linked-device-execution-analysis>`).
- *Pruebas:* ``tests/jobs/test_job_lifecycle.py:37`` y ``:48`` (transición permitida solo si figura en el diagrama); ``tests/jobs/test_job.py``; ``tests/job_storage/test_sqlite_job_store.py:315`` (los jobs sobreviven al cierre de la base de datos).
- *Cobertura:* Cubierta; los tipos de operación y motivos de fallo de inferencia son datos por ampliar, no otro contrato.
- *Restricciones:* el job viaja entre procesos (inmutable, serializable); el progreso por segmento es estado de ejecución, no del dominio (§13.6).
- *Disposición:* ALREADY_COVERED (sin cambio respecto de §13.6); EXTENDS_EXISTING en ``JobKind`` y ``FailureReason`` (diseño §18.8, «Errores»).
- *Relación funcional:* NEED-01, NEED-02; C03; UC-02, UC-03, UC-33 a UC-38.
- *Trabajo futuro:* nuevos tipos de job y motivos de fallo cuando se implementen las operaciones de procesamiento (etapa posterior, no autorizada).

**Queue Management (orden y concurrencia de trabajos).**

- *Necesidad:* ejecutar los trabajos pendientes en un orden determinista y con concurrencia acotada (NEED-01).
- *Contrato esperado:* qué job se envía, cuándo y a qué ejecutor; desempate determinista; elegibilidad, prioridad y recursos (BR-46).
- *Implementación existente:* un job pendiente por worker libre (``ehangor/job_queue/run_queue.py:245-260``), en orden de identificador (``ehangor/job_storage/sqlite_job_store.py:128-134``); la concurrencia es ``worker_count`` (``ehangor/workers/process_worker_pool.py:80-115``). La prioridad, la elegibilidad y la disponibilidad de recursos de BR-46 están aprobadas y **sin implementar** (:doc:`reglas de negocio </requirements/business-rules>`, BR-46).
- *Evidencia:* Inspeccionado. OGAM ordena **operaciones sobre modelos** con un *lock* FIFO global, no trabajos del Usuario (:doc:`residencia, §9 </knowledge-base/research/model-residency-and-memory-analysis>`): mismo nombre de «orden», otra responsabilidad.
- *Pruebas:* ``test_jobs_are_submitted_as_running_only_to_idle_workers_oldest_first`` (``tests/job_queue/test_run_queue.py:170``); ``test_each_worker_runs_one_job_at_a_time`` (``tests/workers/test_process_worker_pool.py:152``).
- *Cobertura:* Cubierta para el orden y la concurrencia de trabajos; la cola **no** controla memoria ni modelos cargados (§98).
- *Restricciones:* ``worker_count`` no basta como límite cuando las operaciones usan recursos distintos (diseño §18.4).
- *Disposición:* ALREADY_COVERED.
- *Relación funcional:* NEED-01; C03; BR-46; UC-03, UC-14.
- *Trabajo futuro:* implementar BR-46 (etapa posterior); el envío consultaría la admisión de recursos en lugar de contar solo workers libres.

**Retry (repetición controlada).**

- *Necesidad:* repetir un trabajo fallido o cancelado sin perder lo reutilizable (NEED-02).
- *Contrato esperado:* solo desde estados finales repetibles; nuevo intento contado; conserva lo registrado y los parciales.
- *Implementación existente:* ``Job.retry`` (``ehangor/jobs/job.py:111-123``; repetibles: ``FAILED`` y ``CANCELLED``, l. 25); ``RunQueue._retry`` con descendientes (``ehangor/job_queue/run_queue.py:206-218``); ``RetryJob`` (``ehangor/job_queue/retry_job.py:28-61``). Distinto de los reintentos internos de red de yt-dlp, que son de la dependencia (``tests/media_extraction/test_yt_dlp_download_retry_contract.py``).
- *Evidencia:* Inspeccionado. OGAM distingue cuatro casos de reintento de descarga (:doc:`adquisición, §9 </knowledge-base/research/model-artifact-acquisition-analysis>`), que caben en el mismo contrato.
- *Pruebas:* ``test_retried_failed_job_runs_again_as_a_new_attempt`` y ``test_retrying_a_playlist_is_idempotent_and_never_downloads_twice`` (``tests/job_queue/test_run_queue_job_requests.py:168``, ``:327``); ``tests/job_queue/test_retry_job.py:43``.
- *Cobertura:* Cubierta.
- *Restricciones:* el reintento repite el job entero; reanudar por segmento es Job Recovery. Sustituir el modelo no es reintentar (Model Fallback).
- *Disposición:* ALREADY_COVERED.
- *Relación funcional:* NEED-02; C03; UC-07.
- *Trabajo futuro:* —

**Job Recovery (continuación y recuperación).**

- *Necesidad:* que un cierre inesperado no pierda el trabajo hecho (NEED-02).
- *Contrato esperado:* tras un cierre, los trabajos en curso vuelven a la cola y los que se cancelaban quedan cancelados, con un único escritor de estado; reanudación desde la evidencia conservada.
- *Implementación existente:* ``RecoverInterruptedJobs`` (``ehangor/job_queue/recover_interrupted_jobs.py:29-50``) y ``Job.recover_from_interruption`` (``ehangor/jobs/job.py:230-246``); parciales propios por job (``job.py:144-164``) que yt-dlp reanuda. Un worker caído deja su job ``FAILED`` con ``WORKER_CRASHED`` (``process_worker_pool.py:340-365``) y no se reintenta solo.
- *Evidencia:* Inspeccionado. OGAM marca una carga copiada «en curso» y, si el siguiente arranque la encuentra, carga mapeado para no repetir el cierre (:doc:`residencia, §2.4 </knowledge-base/research/model-residency-and-memory-analysis>`). En ehangor no hay reintento automático tras ``WORKER_CRASHED``, así que no puede formarse un ciclo de cierres (II).
- *Pruebas:* ``tests/job_queue/test_recover_interrupted_jobs.py:48`` y ``:73``; ``test_download_interrupted_for_real_resumes_from_its_partial_file`` (``tests/job_queue/test_real_interruption_recovery.py:112``).
- *Cobertura:* Cubierta para la obtención; la recuperación por segmento de una operación de inferencia requiere ampliación conceptual (diseño §18.3: dónde vive la evidencia de recuperación) y la descarga de modelos no reanuda (INF-20).
- *Restricciones:* un modelo cargado no se recupera: se vuelve a cargar.
- *Disposición:* ALREADY_COVERED; EXTENDS_EXISTING (diseño §18.3; INF-20).
- *Relación funcional:* NEED-02; C05; UC-06, UC-39 A3.
- *Trabajo futuro:* evidencia de recuperación por segmento (diseño §18.3, pendiente de cualificación).

**Resource Admission (disponibilidad antes de ejecutar).**

- *Necesidad:* no iniciar una operación que no puede completarse con los recursos del equipo, y decir por qué (NEED-07).
- *Contrato esperado:* antes de enviar o cargar, decidir con recursos declarados y medidos —incluidos memoria y modelos cargados— si se ejecuta, se aplaza, se elige una alternativa cualificada o se informa; nunca reducir la calidad en silencio (§12.3).
- *Implementación existente:* ninguna en código: el envío solo cuenta workers libres (``run_queue.py:251-254``). BR-46 limita los recursos a «workers, espacio, red»; el diseño, §18.4, enumera además RAM, VRAM, memoria unificada, NPU, batería, condiciones térmicas, «sesiones de inferencia y modelos cargados» y los tipos de evidencia.
- *Evidencia:* Inspeccionado (ehangor); OGAM decide con ``makeRoomFor`` antes de cargar y bajo el *lock* global (:doc:`residencia, §2.2 y §9 </knowledge-base/research/model-residency-and-memory-analysis>`); SmolChat no admite nada (:doc:`SmolChat, §15 </knowledge-base/research/smolchat-android-analysis>`).
- *Pruebas:* ninguna en ehangor.
- *Cobertura:* Parcialmente cubierta (especificada en el diseño; BR-46 no incluye memoria ni modelos; sin implementar).
- *Restricciones:* la admisión no conoce motores concretos (diseño §18.4); en móvil la memoria disponible cambia por decisión del sistema (:doc:`residencia, §10 </knowledge-base/research/model-residency-and-memory-analysis>`).
- *Disposición:* EXTENDS_EXISTING (antes: ALREADY_COVERED en parte, §12.4).
- *Relación funcional:* NEED-07; C09; BR-46; UC-33 a UC-38.
- *Trabajo futuro:* que BR-46, al reconciliarse, nombre la memoria y los modelos cargados como recursos.

**Memory Budget (límites computacionales).**

- *Necesidad:* que la suma de lo cargado no supere lo que el sistema permite al proceso (NEED-07).
- *Contrato esperado:* distinguir techo físico, memoria disponible y memoria asignable al proceso, y memoria limpia (páginas de archivo mapeadas) frente a sucia; estimar antes y **medir después** de cargar; métricas con el mismo significado en cada plataforma.
- *Implementación existente:* ninguna en código; el diseño, §18.4, trata RAM, VRAM y memoria unificada como recursos y respeta el «presupuesto explícito del runtime»; SUP-P10 (propuesto) mide en la cualificación.
- *Evidencia:* OGAM: fracciones por plataforma y RAM, verificadas solo por pruebas porque la política está en un paquete privado; su métrica de huella en Android mide el uso del sistema, no el del proceso (:doc:`residencia, §4 y §10 </knowledge-base/research/model-residency-and-memory-analysis>`). SmolChat: sin presupuesto; delega en ``mmap`` (:doc:`SmolChat, §15 </knowledge-base/research/smolchat-android-analysis>`).
- *Pruebas:* ninguna en ehangor.
- *Cobertura:* Parcialmente cubierta (enunciada como recurso); no necesaria bajo las condiciones actuales (la obtención no carga modelos).
- *Restricciones:* las cifras de OGAM son decisiones de su producto y no se trasladan.
- *Disposición:* EXTENDS_EXISTING (estructura); NOT_APPLICABLE (cifras).
- *Relación funcional:* NEED-07; C09; SUP-P10; R-39.
- *Trabajo futuro:* medir huella tras cargar en la cualificación (SUP-P10).

**Model Management (modelos disponibles).**

- *Necesidad:* obtener, verificar, registrar y eliminar modelos con procedencia, revisión y licencia (NEED-05, NEED-07).
- *Contrato esperado:* UC-39: obtención con espacio previo, verificación de integridad antes de publicar, registro con procedencia y licencia, propiedad del Usuario respetada.
- *Implementación existente:* ninguna para modelos. Patrón existente para un artefacto: ``scripts/acquire_ffmpeg.py`` verifica la lista exacta y el SHA-256 de cada archivo (``verify_build``, l. 123-146), extrae a un lado y publica con un renombrado (``install_build``, l. 182-202); no reanuda (``download``, l. 149-159); verificación al localizar en ``ehangor/ffmpeg_discovery/managed_build.py:31`` con caché de sumas (``checksum_cache.py:18``).
- *Evidencia:* Inspeccionado. OGAM y SmolChat no aportan una necesidad que exija otro sistema de descargas (MA-11).
- *Pruebas:* ``tests/scripts/test_acquire_ffmpeg.py`` (17 pruebas, l. 107 a 347: archivo con otra suma rechazado sin instalar nada, build dañada sustituida, URL que no responde sin dejar build); ``tests/ffmpeg_discovery/test_managed_ffmpeg_build.py``.
- *Cobertura:* Parcialmente cubierta (orientación y patrón; sin implementación para modelos; sin reanudación).
- *Restricciones:* INF-20; el diseño §18.6 conserva el texto de UC-39, paso 4, hasta la 1.5.0.
- *Disposición:* ALREADY_COVERED en orientación; EXTENDS_EXISTING (MA-04, MA-10, MA-11).
- *Relación funcional:* NEED-05, NEED-07; C13, C16; UC-39, UC-17, UC-26.
- *Trabajo futuro:* reanudación con validador y SHA-256 siempre (:doc:`adquisición, §8.3 </knowledge-base/research/model-artifact-acquisition-analysis>`).

**Model Residency (modelos cargados).**

- *Necesidad:* saber qué modelos están cargados, dónde y con qué huella, para que la admisión no sobreasigne memoria y no se dupliquen modelos (NEED-07).
- *Contrato esperado:* toda carga y liberación de un contexto queda registrada en la misma contabilidad que consulta la admisión; la contabilidad se corrige con la medición.
- *Implementación existente:* **ninguna**. La cola no tiene estado de modelos; los workers son procesos persistentes que crean su ``MediaSource`` una vez y la conservan entre jobs (``worker_loop.py:122``) hasta reciclarse tras ``max_jobs_per_worker`` (``process_worker_pool.py:312-327``; prueba ``tests/workers/test_process_worker_pool.py:413``). Si un runtime de inferencia viviera en un worker, su modelo quedaría residente entre jobs sin que la cola lo supiera, y con ``worker_count > 1`` podría haber una copia por worker (II).
- *Evidencia:* OGAM: registro de residentes, presupuesto y expulsión bajo *lock* global, con divergencias entre contabilidad y memoria real (RES-02 a RES-05); SmolChat: dos instancias de modelo sin coordinación (chat y servidor) (:doc:`residencia, §2 y §6 </knowledge-base/research/model-residency-and-memory-analysis>`).
- *Pruebas:* ninguna en ehangor; en OGAM, pruebas unitarias no ejecutadas.
- *Cobertura:* No cubierta; requiere ampliación conceptual.
- *Restricciones:* el diseño, §18.4, deja la reutilización de runtimes como hipótesis por medir.
- *Disposición:* EXTENDS_EXISTING (contrato de la admisión y, como ubicación **Propuesta (PC)**, del adaptador de cada runtime, elemento que el diseño no define; no un componente nuevo; QA142-S-14).
- *Relación funcional:* NEED-07; C09, C16; diseño §18.4; R-39.
- *Trabajo futuro:* decidir, cuando se cualifique un runtime, si el modelo vive en el worker, en un proceso propio o se carga por operación (diseño §18.4).

**Model Eviction (liberación).**

- *Necesidad:* liberar memoria cuando hace falta sin perder el trabajo hecho ni liberar lo que una operación usa.
- *Contrato esperado:* qué se libera y cuándo; nunca durante el uso (esperar o detener la operación antes); liberación verificada midiendo después.
- *Implementación existente:* enunciado en el diseño, §18.4 («un recurso no se declara liberado mientras la operación lo usa»); el reciclado de workers libera en bloque todo lo que retiene un proceso en escritorio (``process_worker_pool.py:312-327``), sin decisión por modelo.
- *Evidencia:* OGAM: prioridad, veto del modelo en uso para imagen y embeddings, detención de texto y transcripción antes de liberar (:doc:`residencia, §7 </knowledge-base/research/model-residency-and-memory-analysis>`).
- *Pruebas:* ``test_worker_is_recycled_after_max_jobs_per_worker`` (liberación por proceso, no por modelo).
- *Cobertura:* Parcialmente cubierta (enunciado sin contrato; liberación gruesa por proceso en escritorio).
- *Restricciones:* expulsar y recargar en cada alternancia desperdicia trabajo (:doc:`residencia, §7 </knowledge-base/research/model-residency-and-memory-analysis>`).
- *Disposición:* EXTENDS_EXISTING.
- *Relación funcional:* NEED-07; C09; diseño §18.4.
- *Trabajo futuro:* —

**Co-residency (coexistencia).**

- *Necesidad:* que varios modelos coexistan cuando una actividad los alterna.
- *Contrato esperado:* qué combinaciones caben por dispositivo y actividad, como resultado de la admisión.
- *Implementación existente:* ninguna.
- *Evidencia:* análisis de escenarios (:doc:`residencia, §8 </knowledge-base/research/model-residency-and-memory-analysis>`): solo el procesamiento incremental alternado (ASR y traducción por segmentos) y la búsqueda semántica junto a la traducción podrían necesitarla.
- *Pruebas:* ninguna.
- *Cobertura:* No necesaria bajo las condiciones actuales; diferida a la cualificación por dispositivo.
- *Restricciones:* depende del tamaño de los modelos cualificados.
- *Disposición:* DEFERRED.
- *Relación funcional:* C09, C16; UC-33 a UC-38.
- *Trabajo futuro:* comprobar en la cualificación si los escenarios B y E del análisis de residencia se presentan.

**Model Pinning (protección).**

- *Necesidad:* no demostrada.
- *Contrato esperado:* un modelo marcado no se expulsa.
- *Implementación existente:* ninguna.
- *Evidencia:* en OGAM el campo existe pero ningún residente se fija en producción; solo en pruebas y en un documento de diseño (:doc:`residencia, §7 </knowledge-base/research/model-residency-and-memory-analysis>`; ``git grep pinned`` en ``src`` de ``25ed01f`` sin uso de residencia, Inspeccionado).
- *Pruebas:* ninguna.
- *Cobertura:* No necesaria bajo las condiciones actuales.
- *Restricciones:* —
- *Disposición:* NOT_APPLICABLE por ahora; la protección del modelo **en uso** es parte de Model Eviction.
- *Relación funcional:* —
- *Trabajo futuro:* —

**Native Context Lifecycle (recursos nativos).**

- *Necesidad:* que un contexto nativo tenga un propietario y se libere solo cuando ninguna operación lo usa.
- *Contrato esperado:* carga parcial sin fugas; cambio de modelo explícito (liberar lo anterior); liberación tras la terminación efectiva de la operación en curso; la cancelación de un job no se da por completa hasta entonces o hasta terminar el proceso.
- *Implementación existente:* ehangor no tiene contextos nativos propios. En escritorio la terminación del árbol de procesos tras el plazo libera todo lo del proceso (``run_queue.py:174-192``; ``process_worker_pool.py:147-162``); la cancelación cooperativa solo se ve en el siguiente evento (``worker_loop.py:70-88``). El diseño, §18.4, separa pedir, cancelar cooperativamente, terminar y liberar.
- *Evidencia:* SmolChat libera sin esperar a la operación nativa (SC-LIFE-01); OGAM espera las llamadas nativas registradas antes de liberar (:doc:`residencia, §11 </knowledge-base/research/model-residency-and-memory-analysis>`; :doc:`SmolChat, §16 </knowledge-base/research/smolchat-android-analysis>`).
- *Pruebas:* ``test_job_without_progress_is_terminated_with_its_child_after_the_grace_period`` y ``test_real_download_stops_at_its_next_progress_and_keeps_its_partial_file`` (``tests/job_queue/test_cancellation_with_real_workers.py:166`` y ``:136``): demuestran la terminación de procesos y la parada cooperativa, **no** la seguridad de un contexto nativo dentro de un proceso que sigue vivo.
- *Cobertura:* Parcialmente cubierta: cubierta por terminación de proceso cuando la operación está aislada en su proceso; no cubierta para una biblioteca integrada en un proceso que no termina por job (móvil, donde ADR-0034 no se impone).
- *Restricciones:* R-33 (un fallo nativo termina el proceso); en iOS no hay proceso aparte (R-31).
- *Disposición:* EXTENDS_EXISTING.
- *Relación funcional:* NEED-02; C16; UC-05; R-33.
- *Trabajo futuro:* contrato de terminación de la operación nativa antes de liberar; su ubicación en un adaptador de cada runtime es **Propuesta (PC)**, porque el diseño no define ese elemento (QA142-S-14).

**Native Operation Serialization (operaciones incompatibles).**

- *Necesidad:* excluir uso concurrente, uso tras liberar y liberación durante el uso sobre un mismo contexto.
- *Contrato esperado:* exclusión por contexto que cubre la llamada nativa completa, no solo el estado de la aplicación.
- *Implementación existente:* ninguna sobre contextos. La exclusión de ehangor es de otro nivel: un job por worker (prueba ``tests/workers/test_process_worker_pool.py:152``) y ``owner_token`` para salidas y parciales (``ehangor/jobs/job.py:129-142``), no para modelos. Dentro de un job de un worker de escritorio las operaciones son secuenciales por construcción (II).
- *Evidencia:* OGAM, carril nativo por contexto (``whisperService.ts:111-118``) y ``contextMutex`` de texto; SmolChat, ``Mutex`` en el servidor y ninguno en el chat (:doc:`residencia, §11 </knowledge-base/research/model-residency-and-memory-analysis>`; :doc:`SmolChat, §16 </knowledge-base/research/smolchat-android-analysis>`).
- *Pruebas:* ninguna en ehangor.
- *Cobertura:* No cubierta para operaciones en proceso; no necesaria bajo las condiciones actuales.
- *Restricciones:* el runtime no la proporciona: la hace quien integra.
- *Disposición:* EXTENDS_EXISTING.
- *Relación funcional:* C16; R-33.
- *Trabajo futuro:* granularidad (contexto, modelo o recurso) al cualificar un runtime; **no** se resuelve con una segunda cola.

**Runtime Selection (selección de motor).**

- *Necesidad:* que cada operación se ejecute con un runtime capaz para su modelo, formato y plataforma.
- *Contrato esperado:* selección con evidencia de cualificación y registro del runtime efectivo junto al resultado cuando afecta a la reproducibilidad.
- *Implementación existente:* ninguna en código; orientación en el diseño, §18.5, y en las seis decisiones del §12.4 y las matrices del §9.
- *Evidencia:* OGAM coloca cada modalidad con reglas y mediciones (``modalityPlacement.ts``) y elige entre LiteRT y llama.rn por formato (:doc:`Off Grid AI, §6 y §7 </knowledge-base/research/off-grid-ai-analysis>`); SmolChat tiene un solo runtime de texto (llama.cpp) y no selecciona.
- *Pruebas:* ninguna en ehangor.
- *Cobertura:* Parcialmente cubierta (orientación sin contrato de registro).
- *Restricciones:* principio de independencia tecnológica (instrucción 1.4.2, §4); sin selección definitiva.
- *Disposición:* ALREADY_COVERED en parte; EXTENDS_EXISTING (§12.4, sin cambio).
- *Relación funcional:* C16; diseño §18.5.
- *Trabajo futuro:* —

**Backend Selection (selección de *backend*).**

- *Necesidad:* usar un acelerador solo cuando está construido, disponible, seleccionado y produce resultados correctos.
- *Contrato esperado:* distinguir construido, disponible, seleccionado y efectivo; comprobar equivalencia antes de usar un acelerador; registrar el *backend* efectivo, no el pedido.
- *Implementación existente:* principio en SUP-P10 (propuesto); nada en código.
- *Evidencia:* OGAM: comprobación de aterrizaje en NPU y coseno ≥ 0,99 frente a CPU (OGP-09, OGP-15) y salida incorrecta sin error en aceleradores (OGP-14); SmolChat: variantes que solo recompilan el JNI (SC-VAR-01), selección por ``cpu_features`` sin respaldo (SC-SEL-01) y Vulkan enlazado sin *backend* (SC-VUL-01).
- *Pruebas:* ninguna en ehangor.
- *Cobertura:* Parcialmente cubierta; requiere ampliación conceptual (efectivo frente a pedido; corrección).
- *Restricciones:* R-39.
- *Disposición:* EXTENDS_EXISTING.
- *Relación funcional:* C09, C16; SUP-P10; R-39.
- *Trabajo futuro:* incorporar estas distinciones a la unidad de cualificación (:doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`).

**Model Fallback (sustitución de modelo).**

- *Necesidad:* que, si un modelo no puede ejecutarse, otro cualificado para la misma actividad pueda sustituirlo sin engañar al Usuario.
- *Contrato esperado:* solo un modelo cualificado para la misma actividad; aviso al Usuario; registro como cambio de especificación o como atributo de ejecución (BR-55 (1)); nunca en silencio.
- *Implementación existente:* ninguna; el §12.3 lo registró como brecha y el diseño, §18.4, exige informar antes de crear el job.
- *Evidencia:* OGAM sustituye Qwen3-ASR por el Whisper descargado más pequeño que admita el idioma y avisa en una línea (``src/services/whisperService.ts:703-731``, Inspeccionado en ``25ed01f``), pero lo hace fuera del *lock* de residencia (:doc:`residencia, §2.5 </knowledge-base/research/model-residency-and-memory-analysis>`); el servidor de SmolChat sustituye en silencio el modelo pedido por el cargado o el primero (``OpenAIServerManager.kt:557-567``, Inspeccionado en ``af1ad0a``); VoiceBlueprintPro cambia de cuantización de forma documentada (INF-ADM-1).
- *Pruebas:* ninguna en ehangor.
- *Cobertura:* No cubierta; requiere ampliación conceptual.
- *Restricciones:* la calidad pedida no se reduce en silencio (§12.3).
- *Disposición:* EXTENDS_EXISTING (BR-55 (1); INF-22, sin cambio).
- *Relación funcional:* NEED-07; C16; BR-55; UC-33 a UC-39.
- *Trabajo futuro:* decidir al cualificar por operación si el modelo es atributo de la especificación o de la ejecución.

**Execution Target Selection (selección de dispositivo).**

- *Necesidad:* elegir dónde se procesa y qué sale del equipo (NEED-07, NEED-08).
- *Contrato esperado:* por operación, destino elegido o confirmado por el Usuario; indisponibilidad del destino → aplazar o informar, nunca sustituir en silencio; destino como condición de la ejecución.
- *Implementación existente:* ninguna (sin caso de uso, §10.4).
- *Evidencia:* :doc:`ejecución entre dispositivos, §3, §9 y §12 </knowledge-base/research/linked-device-execution-analysis>` (OGAM dirige tareas a un escritorio nombrado y no sincroniza los ajustes del dispositivo; SmolChat no selecciona destino).
- *Pruebas:* ninguna en ehangor.
- *Cobertura:* No cubierta; diferida a la decisión Q13.
- *Restricciones:* R-49; iOS sin segundo plano indefinido.
- *Disposición:* DEFERRED (INF-15 e INF-16, sin cambio); EXTENDS_EXISTING en evidencia.
- *Relación funcional:* NEED-07, NEED-08; C09, C16; UC-33 a UC-38.
- *Trabajo futuro:* caso de uso si el Responsable decide Q13; no implica inferencia distribuida.

**Model Artifact Group (conjuntos de archivos).**

- *Necesidad:* que un modelo de varios archivos solo esté disponible cuando todos sus miembros obligatorios están verificados (NEED-07).
- *Contrato esperado:* identidad del conjunto, miembros con rol, integridad individual y conjunta, parcial distinto de disponible, degradación declarada para miembros opcionales, licencia por miembro.
- *Implementación existente:* el patrón ya existe para **un** grupo: la build multimedia se verifica como conjunto exacto de archivos con SHA-256 por miembro y se publica entera o nada (``scripts/acquire_ffmpeg.py:123-146``, ``:182-202``); no hay grupos de modelos.
- *Evidencia:* OGAM decide la completitud por existencia o tamaño mínimo; SmolChat da por descargado un directorio que existe (:doc:`adquisición, §4 y §6 </knowledge-base/research/model-artifact-acquisition-analysis>`).
- *Pruebas:* ``test_file_of_the_manifest_missing_from_the_archive_is_rejected`` e ``test_installed_build_with_a_file_outside_the_manifest_is_replaced`` (``tests/scripts/test_acquire_ffmpeg.py:168``, ``:195``), para la build.
- *Cobertura:* Parcialmente cubierta como patrón; requiere ampliación conceptual para modelos (roles, opcionales, licencias por miembro).
- *Restricciones:* sin catálogo de modelos en ehangor.
- *Disposición:* NEW_CANDIDATE (precisión de DC-18; MA-07, MA-08).
- *Relación funcional:* NEED-07; C05, C13; UC-39 pasos 2, 5 y 6; DC-18.
- *Trabajo futuro:* concepto en la reconciliación conceptual.

**Embedding Index Lifecycle (compatibilidad y regeneración).**

- *Necesidad:* buscar por significado sin mezclar vectores incompatibles (NEED-04), solo si la búsqueda semántica entra en el alcance.
- *Contrato esperado:* un vector solo se compara con vectores de la misma identidad (codificador por contenido, configuración, revisión de la entrada y unidad); el índice anterior sigue válido hasta publicar el nuevo completo, o se declara la degradación a búsqueda textual.
- *Implementación existente:* ninguna.
- *Evidencia:* OGAM vacía todos los vectores al cambiar de codificador y reindexa de forma perezosa (``src/services/rag/embedding.ts:74-89``, Inspeccionado; SR-03); contraejemplos SmolVectorDB y Document-QA (:doc:`búsqueda y recuperación, §4, §6, §7 y §10 </knowledge-base/research/search-and-retrieval-analysis>`).
- *Pruebas:* ninguna en ehangor.
- *Cobertura:* No cubierta; diferida (sin caso de uso de búsqueda semántica). La búsqueda textual no la necesita.
- *Restricciones:* motor ``@offgrid/rag`` privado; ningún codificador multilingüe cualificado.
- *Disposición:* DEFERRED.
- *Relación funcional:* NEED-04; C17; R-42; DC-26, DC-27.
- *Trabajo futuro:* decidir si la búsqueda semántica entra en el alcance.

.. _knowledge-base-research-on-device-inference-analysis-19-6-consolidation:

19.6 Consolidación y contratos diferenciados (§99)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Se consolidan en lo existente (sin segundo mecanismo):** Job Management, Queue Management, Retry y Job Recovery (la cola, el job, el reintento y la recuperación de ehangor, ampliados con datos: tipos de operación, motivos de fallo y evidencia por segmento); Model Management y Model Artifact Group (la obtención verificada de ``scripts/acquire_ffmpeg.py`` como patrón y, si una descarga es un trabajo, la misma cola); Embedding Index Lifecycle (un reindexado sería un job más). Ninguna evidencia de OGAM ni de SmolChat justifica una segunda cola, un segundo sistema de trabajos, un segundo mecanismo de descargas, un segundo coordinador ni un segundo sistema de recuperación: las ampliaciones de §13.6 (INF-26) se confirman.

**Necesitan contrato diferenciado:** Resource Admission (con Memory Budget como entrada y Co-residency como resultado), Model Residency y Model Eviction, Native Context Lifecycle y Native Operation Serialization, Backend Selection y Model Fallback. Son diferenciadas porque garantizan cosas que la cola no garantiza: la cola decide **qué trabajo** se ejecuta; la admisión, **si hay recursos**; la residencia, **qué está cargado**; el contrato del contexto nativo, **qué operación toca un contexto** dentro de un proceso.

**Diferenciar no es separar en servicios (II, PC).** Esos contratos pueden ser obligaciones de la admisión existente (BR-46, diseño §18.4) y de un adaptador de cada runtime, dentro del proceso donde viva la operación. **Cada ubicación es Propuesta (PC):** el diseño define adaptadores de canal y de plataforma (:doc:`diseño </architecture/03-target-architecture-and-evolution>`, §17.3 y §18.7), no un «adaptador del runtime»; dónde residen Model Residency, Native Context Lifecycle y Native Operation Serialization queda para una decisión de diseño posterior (QA142-S-14). La separación en procesos o servicios es una decisión técnica posterior que depende de la cualificación (diseño §18.4, «Reutilización de runtimes») y no se toma aquí.

**Antipatrón observado.** OGAM tiene dos exclusiones distintas (un *lock* global para cargas y descargas y un carril por contexto para operaciones) y su respaldo de ASR cruza ambas sin pasar por la primera (:doc:`residencia, §2.5 </knowledge-base/research/model-residency-and-memory-analysis>`): cuando un contrato diferenciado tiene dos implementaciones que no se conocen, aparecen liberaciones fuera de la contabilidad. Para ehangor (II): un solo punto que registre carga y liberación de contextos, consultado por la admisión.

19.7 Diferencias respecto de la 1.4.1 y métricas de cobertura (§175)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Métrica
     - Valor
     - Detalle
   * - Responsabilidades investigadas
     - 19
     - Las del §97
   * - Cubiertas
     - 4
     - Job Management, Queue Management, Retry, Job Recovery (para la obtención)
   * - Parcialmente cubiertas
     - 8
     - Resource Admission, Memory Budget, Model Management, Model Eviction, Native Context Lifecycle, Runtime Selection, Backend Selection, Model Artifact Group
   * - No cubiertas
     - 3
     - Model Residency, Native Operation Serialization, Model Fallback (además, Execution Target Selection y Embedding Index Lifecycle no están cubiertas pero se cuentan como diferidas)
   * - Diferidas
     - 3
     - Co-residency, Execution Target Selection, Embedding Index Lifecycle
   * - No aplicables o no necesarias
     - 1
     - Model Pinning
   * - Disposiciones reconsideradas
     - 3
     - §12.5: ALREADY_COVERED → EXTENDS_EXISTING (cambio, §19.2); §13.6 (INF-26) y §12.4 (INF-23): revisadas y confirmadas sin cambio
   * - Contradicciones
     - 2
     - Entre las propuestas de residencia y de SmolChat sobre el §12.5 (resuelta en §19.2); entre la atribución «la serialización la impone el runtime» del §12.5 y la evidencia de OGAM y SmolChat (resuelta: la hace quien integra)

**Diferencia respecto de la 1.4.1.** La 1.4.1 evaluó la concurrencia y el ciclo de vida con una lista de mecanismos (§12.5) y concluyó por ausencia de imposición; la 1.4.2 evalúa contratos por responsabilidad, inspecciona de nuevo el código de ehangor (cancelación cooperativa solo en eventos publicados; workers persistentes) y separa cinco responsabilidades que la 1.4.1 agrupaba: residencia, expulsión, presupuesto de memoria, ciclo de vida del contexto nativo y serialización de operaciones nativas. La conclusión de §13.6 (sin segunda cola ni segundo sistema de trabajos o de recuperación) no cambia.
