.. _knowledge-base-research-inference-qualification-analysis:

=============================================
Análisis de cualificación de inferencia local
=============================================

:Responsabilidad: investigar cómo se evalúan y cualifican combinaciones de modelo, runtime, hardware y configuración para una actividad, a partir de las referencias de benchmarks y cualificación (PocketPal Device Rules, XeBench, Edge LLM Bench y cuatro tablas públicas), y dejar una metodología candidata de cualificación para ehangor: unidad de cualificación, métricas por dominio, corpus candidato, procedimiento experimental reproducible y veredictos, con un experimento aislado. No selecciona modelos, runtimes ni configuraciones, no fija umbrales de aceptación y no diseña componentes.
:Estado: investigación de la instrucción ehangor 1.4.1 (Parte XVIII, §98 a §105, y §40 y §41 en lo que toca a la evaluación de la traducción técnica), 2026-11-29. Todo lo que propone es **candidato**; ninguna categoría, métrica, umbral ni veredicto queda aprobado.
:Fuentes: repositorios ``a-ghorbani/pocketpal-device-rules``, ``a-ghorbani/xebench`` y ``john-rocky/edge-llm-bench`` (identidad en el §2); páginas ``pocketpal.dev/leaderboard/results``, ``benchmarks.layla-cloud.com``, ``tokforge.ai/leaderboard`` y ``ananasdda.github.io/pocket-ai-lab/benchmarks`` consultadas el 2026-11-29; literatura de evaluación de traducción citada en el §7.2; categorías vigentes del :doc:`modelo de verificación </quality/verification-model>` y del :doc:`estándar de verificación y evidencia </standards/verification-and-evidence>`; experimento :download:`whisper-cpp-cpu-transcription.json </quality/experiments/whisper-cpp-cpu-transcription.json>`.
:Reproducción: clonar cada repositorio del §2 y fijar el commit indicado (``git checkout <commit>``); las páginas web cambian, así que lo citado de ellas vale solo para la fecha de consulta; el experimento se repite con los guiones incluidos en su JSON (``provenance.scripts``).

.. _knowledge-base-research-inference-qualification-analysis-1-proposito-y-relacion-con-las-autoridades-132:

1. Propósito y relación con las autoridades (§132)
--------------------------------------------------

- **Propósito:** responder qué significa que una combinación de inferencia sea apta para una actividad de ehangor (transcribir, traducir, generar subtítulos, voz o doblaje, resumir, buscar) y cómo se demostraría, sin confundir que un modelo «carga» o «responde» con que esté cualificado.
- **Población:** las siete referencias del §98, la unidad de cualificación del §101, las métricas del §102, el corpus del §103, el procedimiento del §104, los veredictos del §105 y un experimento.
- **Autoridad:** documento especializado de la base de conocimiento; no sustituye a las autoridades compartidas. Lo que afecta a ellas queda como propuesta en el §13.
- **Relación:** amplía la propuesta de cualificación del dispositivo SUP-P10 (:doc:`especificación suplementaria </requirements/supplementary-specification>`, propuesto en la 2.7.0), los riesgos R-38, R-39 y R-42 (:doc:`lista de riesgos </project-management/risk-list>`), los casos de uso UC-33 a UC-39 (:doc:`modelo de casos de uso </requirements/use-case-model>`), la capacidad C16 (:doc:`capacidades </analysis/capabilities>`) y las necesidades NEED-05 y NEED-07 (:doc:`interesados y necesidades </business/stakeholders-and-needs>`).
- **Mantenimiento:** las identidades de referencia y las fechas de consulta permiten repetir la investigación; una revisión nueva de una referencia se registra como fila nueva, sin reescribir la anterior.

Clasificación de la evidencia (§21), usada en todo el documento: **AP** afirmación del proyecto; **OD** observación documental; **OC** observación de código o de datos versionados (ruta y línea); **PE** comportamiento cubierto por pruebas existentes no ejecutadas; **PX** prueba ejecutada; **RX** resultado experimental; **IN** inferencia del investigador; **EA** evaluación de aplicabilidad; **PC** propuesta candidata.

.. _knowledge-base-research-inference-qualification-analysis-2-referencias-y-disponibilidad-98:

2. Referencias y disponibilidad (§98)
-------------------------------------

**Repositorios** (adquiridos el 2026-11-29 en ``/tmp/ref141/``, solo lectura):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Referencia
     - Origen y ubicación
     - Rama y commit
     - Fecha
     - Clon
     - Contenido
     - Licencia
     - Disposición
   * - PocketPal Device Rules
     - ``https://github.com/a-ghorbani/pocketpal-device-rules``; ``/tmp/ref141/pocketpal-device-rules``
     - ``main``, ``87da0ef2266a19b0e792f931c009ee60483ab29e``
     - 2026-11-24
     - ``--filter=blob:none`` (historial de commits completo, necesario para el antecedente de Qwen3.5-9B)
     - 12 archivos: cuatro ficheros de reglas JSON, dos esquemas, ``tools/check_rules.py``, ``tools/render_matrix.py``, ``README.md``, dos flujos de CI; sin pruebas unitarias
     - **Sin licencia declarada** en el árbol (no hay ``LICENSE``; el README no declara una). Se usa solo como fuente de investigación
     - ``EXTENDS_EXISTING`` (SUP-P10, R-39)
   * - XeBench
     - ``https://github.com/a-ghorbani/xebench``; ``/tmp/ref141/xebench``
     - ``main``, ``1d7a74dbf35dd1c0c3e207964e13c7e710a5078e``
     - 2026-11-01
     - ``--filter=blob:none``
     - 658 archivos: app React Native, guiones de captura y publicación, ``METHODOLOGY.md``, ``docs/RUN-CONDITIONS.md``, ``docs/REFERENCE-RUNS.md``, datos publicados (``data/benchmarks.json``) y 60 paquetes de evidencia; 28 archivos en ``tests/`` (no ejecutados)
     - Apache-2.0 (``LICENSE``); los pesos de los modelos, con su licencia propia (``MODELS.md``)
     - ``EXTENDS_EXISTING`` (SUP-P10, R-42)
   * - Edge LLM Bench
     - ``https://github.com/john-rocky/edge-llm-bench``; ``/tmp/ref141/edge-llm-bench``
     - ``main``, ``76711d45aee03541835a02cb1624cbbb3d112c31``
     - 2026-11-29
     - ``--filter=blob:none`` (945 MB por los registros en bruto)
     - 36 004 archivos: arnés para Mac, iPhone, Android y Windows; ``methodology/``; ``docs/asr-rtf-v1.md``; conjuntos de evaluación (``evaldata/asr``, ``evaldata/tts``); registros en bruto
     - MIT (``LICENSE``); el audio de ``evaldata/asr`` es LibriSpeech, CC BY 4.0 (su ``manifest.json``)
     - ``EXTENDS_EXISTING`` (métodos); sus resultados, ``NOT_APPLICABLE`` como resultados de ehangor
   * - whisper.cpp (experimento)
     - ``https://github.com/ggml-org/whisper.cpp``; clon propio completo en ``/tmp/ref141/qual-exp/whisper-src``
     - ``master``, ``79b11911d9d38c4be2fc7dc8b4efeff3324c090f``
     - 2026-11-26
     - ``--depth 1``
     - Código completo; compilado fuera del árbol
     - MIT (``LICENSE``)
     - Instrumento del experimento (§11); no es una selección

**Restricción de adquisición (OC):** el clon ``/tmp/ref141/whisper.cpp`` del agente de inferencia, en el mismo commit, tiene un *sparse checkout* sin ``src/`` ni ``ggml/``; ``cmake`` falla con ``install TARGETS given target "parakeet" which does not exist``. No es una incompatibilidad del runtime: se resolvió con un clon completo propio del mismo commit, sin modificar el ajeno.

**Páginas** (consultadas el 2026-11-29 hacia las 02:33 UTC con ``curl`` a través del proxy del entorno; la herramienta de lectura web las rechazó por no estar en su lista permitida y la búsqueda no las devolvió, así que el contenido se leyó del HTML descargado):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Página
     - HTTP
     - SHA-256 del HTML
     - Qué se pudo verificar
     - Metodología y fuentes (OD)
   * - ``https://pocketpal.dev/leaderboard/results``
     - 200
     - ``f53e9283…21ed``
     - 12 902 envíos incrustados (8 866 filas agrupadas), del 2024-12-20 al 2026-11-29
     - Envíos de la comunidad desde la app PocketPal; cada envío lleva dispositivo, memoria total, modelo y archivo, ``pp``/``tg`` configurados, ``ppAvg``/``tgAvg``, capas en GPU, *flash attention*, tipo de caché K/V, hilos, contexto, versión de la app y memoria máxima. 1 735 envíos con ``tgAvg`` 0 y valores implausibles (p. ej., un prefill de 237 967 tok/s en un iPhone 12 Pro): sin filtrado visible
   * - ``https://benchmarks.layla-cloud.com/``
     - 200
     - ``62feeb58…8868``
     - Solo el título y la descripción (aplicación de una sola página que requiere JavaScript)
     - La descripción dice «throughput across models, phones, and acceleration backends»; metodología **no verificable** sin ejecutar su JavaScript (``UNVERIFIED``)
   * - ``https://tokforge.ai/leaderboard/``
     - 200
     - ``1dabf8a7…bc34``
     - Instantánea estática del 2026-11-28: 172 ejecuciones «verificadas», 103 dispositivos, 53 chips, 89 compilaciones de modelos
     - Envíos desde la app TokForge; cada fila declara backend, cuantización, prefill, decode, TTFT, RAM, versión y **método de combinación** (``best3``, ``median3``, ``warmup1_median2``): mezcla métodos distintos en una misma clasificación
   * - ``https://ananasdda.github.io/pocket-ai-lab/benchmarks/``
     - 200
     - ``87c95740…37db``
     - 40 ejecuciones de 18 modelos en **un** iPhone Air (A19, iOS 26.6.1), app 1.2.0, del 2026-09-03 al 2026-10-23
     - Protocolo publicado: espera térmica, carga en frío, calentamiento, tres decodificaciones de 200 tokens, ``pp512``/``tg128``, suite de calidad de 118 tareas con corrección determinista; marca «throttled» si el decode cae más del 20 %

**Regla (§98):** ningún número de estas fuentes se presenta como reproducido por ehangor. Los datos de la comunidad se citan como observación documental de lo publicado, con su fecha.

.. _knowledge-base-research-inference-qualification-analysis-3-pocketpal-device-rules-99:

3. PocketPal Device Rules (§99)
-------------------------------

Datos curados que la app PocketPal descarga para recomendar modelos por defecto según el teléfono; el README declara que el repositorio «holds only the data — no scripts» y que su preparación queda fuera de alcance (OD, ``README.md``, sección «Updating the candidate lists»).

.. _knowledge-base-research-inference-qualification-analysis-31-esquema-y-canales:

3.1 Esquema y canales
~~~~~~~~~~~~~~~~~~~~~

- **Dos canales por URL (OD, README «Schema channels and version gating»):** ``rules.<plataforma>.json`` (esquema ``1.2.0-draft``, **congelado**, leído por PocketPal 1.16.0 a 1.17.x) y ``rules.<plataforma>.v2.json`` (``schema_version`` ``2.0.0``). Un mayor distinto de 2 hace que la app use sus reglas incluidas.
- **Campos raíz v2 (OC, ``schema/rules.v2.schema.json``):** ``$schema``, ``schema_version``, ``platform``, ``rules_version``, ``updated_at``, ``classifier``, ``tiers``; los ficheros añaden ``_quant_policy`` y ``_selection_policy`` (``rules.android.v2.json:7-38``) y iOS ``_status`` (``v1-partial-measured``).
- **Candidato:** obligatorios ``model``, ``hf_repo``, ``hf_filename``, ``size_bytes``; además ``display_name``, ``quant``, ``params``, ``sha256`` (oid LFS de Hugging Face), ``min_ram_gb``, ``obs_tg``, ``native_low_bit``, ``multimodal``, ``mmproj``, ``draft`` y ``min_app_version`` (OC). Un candidato con ``min_app_version`` superior a la app se descarta; si es el del ``mmproj``, se descarta todo el candidato; si es el del ``draft``, solo el borrador (OD).
- **Tope:** 15 candidatos por nivel en v2 (``maxItems: 15`` en el esquema; ``CAP_V2 = 15`` en ``tools/check_rules.py:38``), «a cap, not a target» (OD).
- **Comprobaciones de CI (OD/OC):** esquema, invariantes (lo que la app descartaría en silencio, duplicados, huecos del clasificador, congelación de v1 mediante ``GATED`` en ``tools/check_rules.py:42``), matriz del README, tamaño y SHA-256 frente a Hugging Face, URL y caché de la CDN. Son comprobaciones de **integridad de datos**, no de calidad del modelo (IN).

.. _knowledge-base-research-inference-qualification-analysis-32-clasificacion-identidad-de-soc-cpu-gpu-y-memoria:

3.2 Clasificación, identidad de SoC, CPU, GPU y memoria
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Android (``rules.android.v2.json``)
     - iOS y iPadOS (``rules.ios.v2.json``)
     - Evidencia
   * - Señales leídas
     - ``Build.SOC_MODEL`` (API 31+), ``Build.HARDWARE``, rasgos de ``/proc/cpuinfo`` (``i8mm``, ``sve2``, ``dotprod``), frecuencia máxima del núcleo grande, ``MemTotal``
     - ``utsname.machine`` (p. ej. ``iPhone16,1``), ``physicalMemory``
     - OD (README «How the app uses it»)
   * - Capa 1
     - ``soc_model_to_class``: coincidencia exacta del modelo de SoC (``SM8850`` → ``flagship``, ``SM6450`` → ``budget``…), líneas 73 y siguientes; el README le atribuye «~80% of the active install base»
     - ``device_id_to_chip``: identificador → chip (``iPhone14,2`` → ``A15``)
     - OC; el 80 % es AP
   * - Capa 2
     - ``hardware_to_class``: nombre en clave (``tokay`` → ``mid``, ``s5e9945`` → ``flagship``), línea 121
     - ``chip_to_class``: A10–A13 ``entry``; A14–A16, A17 y A18 ``mid``; A17 Pro, A18 Pro, A19, A19 Pro y M1–M5 ``flagship``
     - OC
   * - Capa 3
     - ``cpu_heuristic`` (línea 172): ``i8mm`` o ``sve2`` o ≥ 3 000 MHz → ``flagship``; ``dotprod`` → ``mid``; resto ``budget``. El README la ancla en las señales de despacho de llama.cpp
     - ``device_family_fallback``: prefijo e índice mayor del identificador (``iPhone`` ≥ 18 → ``flagship``; iPad ≥ 16 con ≥ 8 GiB → ``flagship``)
     - OC; el anclaje en llama.cpp es AP
   * - Desconocido
     - ``budget``
     - ``entry``
     - OD
   * - Memoria
     - ``ram_bands``: ``lt-4``, ``4-6``, ``6-8``, ``8-12``, ``12-plus`` (límites en bytes, línea 41)
     - ``lt-3``, ``3-4``, ``4-6``, ``6-8``, ``8-plus``
     - OC
   * - GPU y NPU
     - **No intervienen en la clasificación.** La pertenencia a un nivel se decide con el TG de **CPU**; «Accelerators may exceed floor but don't change membership» (``_selection_policy.rule``, línea 9)
     - El nivel se decide con Metal ``ngl=99`` (GPU), por estar Metal «universally available»
     - OC; la razón es AP

**Matriz de niveles (OC, ``tier_matrix``, línea 219 en Android):** ``(ram_band × soc_class) → tier``, con cuatro salidas ``low``, ``mid``, ``high`` y ``flagship``. Ejemplos en Android: ``6-8`` × ``flagship`` → ``high``; ``8-12`` × ``flagship`` → ``flagship``; ``12-plus`` × ``budget`` → ``mid``. El historial explica un ajuste: el representante de ``mid`` cambió del Pixel 9 al Pixel 7 porque el Pixel 9 (SoC ``mid`` con 8–12 GiB) cae en ``high`` según la propia matriz (OD, commit ``7a143afe``, nota ``_rep_devices_note`` retirada).

.. _knowledge-base-research-inference-qualification-analysis-33-recomendacion-umbrales-y-exclusiones:

3.3 Recomendación, umbrales y exclusiones
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Regla de admisión (OC, ``rules.android.v2.json:9``):** un candidato entra en el nivel T si el TG de CPU en el dispositivo representativo de T alcanza ``tier_floors_cpu_tg[T]`` **y** su memoria máxima de carga cabe en la banda de RAM de T con el margen del sistema operativo. iOS usa el TG de Metal (``rules.ios.v2.json:10``).
- **Umbrales:** 5, 8, 10 y 12 tok/s de generación para ``low``, ``mid``, ``high`` y ``flagship`` en ambas plataformas (OC). Son umbrales de **velocidad de chat** en un único dispositivo representativo por nivel.
- **Representantes (OC):** Android ``low`` OnePlus 6 / Helio G88; ``mid`` Pixel 7a / Pixel 8 (Tensor G2/G3); ``high`` Galaxy S23 / POCO X7 Pro; ``flagship`` POCO F8 Ultra (SD 8 Elite Gen 5). iOS ``low`` iPhone XR / 11; ``mid`` iPhone 13 Pro; ``high`` iPhone 15 / 16; ``flagship_A`` (A18 Pro, A19, A19 Pro) y ``flagship_M`` (M2–M5), y el umbral se comprueba en ``flagship_A``.
- **Margen de memoria (OD):** Android «leave ~25-35% of physical RAM as headroom» (pico ≥ ~3,5 GB en 8 GiB o ≥ ~6 GB en 12 GiB es riesgo de OOM); iOS, jetsam: ~1,7 GB en un iPhone de 6 GiB, ~3–3,5 GB en uno de 8 GiB, ~6 GB en un iPad M de 8+ GiB.
- **Orden y primario:** la lista de cada nivel está ordenada; la primera entrada de cada ``model`` es la recomendación primaria (OD). El README declara que el primario pasó a ser «the best general model per tier, not the smallest» (AP).
- **Exclusiones de cuantización:** las cuantizaciones *post-training* por debajo de 3 bits nunca son elegibles; los modelos entrenados de forma nativa a baja precisión (BitNet b1.58, Bonsai) sí, marcados ``native_low_bit`` (OD).
- **Modelos sin envíos:** entran como alternativas etiquetadas con memoria estimada por tamaño, hasta tener medidas (OD).
- **Cuantización primaria:** Android Q4_0 para modelos ≥ 3B por la aceleración de prefill de Hexagon («CPU 47 → Hex 247 PP» en phi-4-mini-reasoning) y menor memoria de carga; Q4_K_M para modelos < 1B. iOS Q4_K_M en todos los niveles; Metal tiene una vía rápida para Q1_0 que Android no tiene (OD, ``_quant_policy``). El README reconoce que «Q4_K_M vs Q4_0 on Metal has not been benchmarked» (AP de una limitación propia).

.. _knowledge-base-research-inference-qualification-analysis-34-memoria-medida-y-compatibilidad-de-runtimes:

3.4 Memoria medida y compatibilidad de runtimes
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **``min_ram_gb``:** el campo se describe como «p90 peak load memory + OS-killer headroom». En el refresco del 2026-11-06 se calculó como el máximo ``VmHWM`` de todos los teléfonos × 1,20 en Android y ``phys_footprint`` × 1,15 en iOS; los modelos de visión suman el proyector y 0,4 GiB (OD). La sección de curación anterior del mismo README dice «Android = p90 × 1.25»: **dos reglas distintas conviven en el README** (OD; ``CONFLICT`` interno de la referencia).
- **Telemetría de la comunidad:** el campo ``peak_memory_usage`` estuvo corrupto (``"[object Object]"``) hasta el 2026-06-10; tras corregirlo, el README lo declara ruidoso y descalibrado («overshoots Android, undershoots iOS») y conserva los valores medidos a mano (AP). En los envíos de ``pocketpal.dev`` del 2026-11-29 aparecen picos de 0,86 GiB para un Qwen3.5-9B Q4_K_M de 5,6 GB (OD), coherente con esa advertencia.
- **Compatibilidad de runtime:** la app deriva plantilla de chat, parámetros y palabras de parada del GGUF al cargar (OD). La compatibilidad se gestiona por la arquitectura GGUF (``general.architecture``) y la versión de ``llama.rn`` incluida en cada versión de la app: ``nanbeige`` 1.17.0, ``bailingmoe3`` 1.17.2, ``spark2_5`` 1.17.3, ``lfm3`` 1.22.0 y el runtime ``prism.hadamard`` 1.22.0, porque las versiones 1.17.0 a 1.20.x **cargan los Q2_0 de Ternary-Bonsai-2 pero producen una salida errónea** (OD). Es un caso documentado de *carga sin corrección*: compatibilidad aparente sin ejecución correcta (IN).
- **Medición del refresco 2026-11-06 (OD):** arnés de extremo a extremo en la app (llama.rn 0.13.0-rc.9, bibliotecas idénticas en todos los teléfonos), CPU, ``pp512``/``tg128``, ``nr=3``, un modelo por arranque en frío, cada modelo dos veces en orden directo e inverso, cada celda iniciada a ≤ 33 °C; los datos en bruto están en un repositorio privado (``rd-team/evaluation/benchmarks/2026-11-06-list-refresh/``), **no accesible** (``UNVERIFIED``).
- **Calidad:** la selección no tiene control de calidad. El propio README lo deja como pendiente: «Add a quality floor to gating […] a model can't be a default unless it clears a small fixed-prompt quality bar» (AP). La única comprobación de salida citada es de humo («Paris», «Red, Yellow, Blue» en un chat de iPhone 13 Pro).

.. _knowledge-base-research-inference-qualification-analysis-35-antecedente-de-qwen35-9b-en-moviles:

3.5 Antecedente de Qwen3.5-9B en móviles
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Condiciones exactas de la exclusión (OD/OC):**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Valor
     - Fuente
   * - Origen
     - Commit ``35ca137f341f8f38f7a4dce0dbb063e38eb08fe1`` (2026-05-26, «Populate v1 candidates from 6-device bench campaign»), lista ``excluded_from_recommendations``: «Qwen3.5-9B Q4_K_M — fits Myron only (7 TG), below flagship floor»
     - Historial
   * - Modelo y cuantización
     - Qwen3.5-9B, **solo Q4_K_M** (no se evaluó otra cuantización)
     - Ídem
   * - Campaña
     - FOU-99, seis teléfonos Android: POCO F8 Ultra (``Myron``, SM8850, 12 GiB), Galaxy S23 (8 GiB), POCO X7 Pro (7,5 GiB), Pixel 9 (12 GiB), Redmi Helio G88 (6 GiB), OnePlus 6
     - README, «Android — 6-device CPU bench campaign»
   * - Backend
     - CPU de Android (el umbral de nivel se mide en CPU)
     - ``_selection_policy``
   * - Motivo 1: velocidad
     - Solo cupo en el POCO F8 Ultra, con 7 tok/s de TG, por debajo del umbral ``flagship`` de 12
     - ``README.md:195``
   * - Motivo 2: memoria
     - Android: excluido en el nivel ``high`` de 8 GiB por el margen del *lowmemorykiller*; iOS: excluido en iPhone A-Pro de 8 GiB por jetsam
     - ``README.md:165-166``; ``rules.android.v2.json:38``; ``rules.ios.v2.json:45``
   * - Estado actual
     - La exclusión sigue en las notas de margen de los ficheros v2 (2026-11-06.1); ningún Qwen3.5 de 9B figura entre los candidatos
     - OC

**Datos publicados posteriores (OD, no reproducidos):**

- ``pocketpal.dev`` (2026-11-29): 214 envíos con «Qwen3.5-9B» en el identificador del modelo (incluye variantes de terceros y cuantizaciones de IQ1 a Q6_K); 62 con ``tgAvg`` 0, concentrados en iOS con 6–7 GiB (34 de 62). Ejemplos con ``pp512``/``tg128``: iPhone con 11,3 GiB, Metal, Q4_K_M, mediana de TG 18,1 (n = 5); iPhone 17 Pro Max, Metal, Q4_K_M, 9,8 (n = 6); Galaxy S26 Ultra, CPU, Q4_K_M, 8,3 (n = 1); OnePlus 15, CPU, Q4_K_M, 8,1 (n = 1). Un TG nulo no prueba un fallo de memoria: la página no dice por qué es nulo (IN).
- TokForge enlaza una página propia de Qwen3.5 9B (OD); no se analizó su contenido.
- Edge LLM Bench solo lo **cataloga**: ``ios/BenchmarkApp/Sources/Models/ModelCatalog.swift:229-236`` lo sitúa en «Medium — Mac-class (M-series with ≥16 GB)» (MLX 4 bits) y ``:429-436`` declara el GGUF Q4_K_M de ``unsloth``; no hay registros en bruto de 9B en ``results/raw`` (búsqueda de ``qwen3.5-9b`` sin coincidencias, OC).

**Conclusión acotada (IN):** la exclusión es una decisión de **recomendación por defecto para chat** con un umbral de velocidad y un margen de memoria, en una cuantización y un backend concretos y con la versión de llama.rn de la campaña. No demuestra que Qwen3.5-9B sea incompatible con móviles: los propios datos publicados muestran ejecuciones en teléfonos con 11–15 GiB. Para ehangor, una actividad por lotes (traducir una transcripción) no exige 12 tok/s interactivos; exige terminar con calidad, memoria y temperatura admisibles. El veredicto para ehangor sería ``UNVERIFIED`` hasta medirlo con el procedimiento del §9.

.. _knowledge-base-research-inference-qualification-analysis-36-contradicciones-y-aplicabilidad:

3.6 Contradicciones y aplicabilidad
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Contradicciones internas (OD):**

- El README afirma «Qwen3.5-4B is dropped on Android (real median tg 3.9–4.3)», mientras la tabla del refresco 2026-11-06 lo mantiene «flagship-only» (Q4_0, 18,0 TG en Myron) y la matriz generada lo muestra en Android ``flagship``. La explicación probable es el cambio de Q4_K_M a Q4_0 y de llama.rn, pero el README no la da (IN).
- Las dos reglas de ``min_ram_gb`` (× 1,20 y × 1,25) del §3.4.
- Valores ``obs_tg`` desfasados que el README reconoce (Android gemma-4-e4b 6,5 frente a 16,8 medidos).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento (§22)
     - Evaluación
   * - Problema
     - Elegir un modelo razonable por defecto para el teléfono del usuario sin incluirlo en el binario
   * - Actor
     - Usuario de una app de chat local
   * - Capacidad
     - Clasificación del dispositivo, recomendación ordenada, compatibilidad por versión de app e integridad de descarga
   * - Mecanismo
     - Datos curados (clasificador de tres capas, matriz RAM × SoC, umbrales de TG, margen de memoria, SHA-256 y ``min_app_version``)
   * - Evidencia
     - OC/OD de esta sección; campañas en bruto privadas (``UNVERIFIED``)
   * - Alternativas
     - Medir en el propio equipo y recordar la configuración (SUP-P10, Janas); XeBench (§4)
   * - Ventajas
     - Separa identidad de SoC, banda de RAM y nivel; ancla las heurísticas en señales de despacho del runtime; trata la compatibilidad de runtime como una condición versionada; verifica la integridad de cada archivo
   * - Restricciones
     - Sin licencia declarada; umbrales de chat; un dispositivo representativo por nivel; sin control de calidad; GPU y NPU excluidas de la decisión en Android
   * - Aplicabilidad
     - **Parcial.** Aplicable como conocimiento: separar la detección del hardware de la decisión; registrar la memoria máxima medida por plataforma con su margen; tratar la arquitectura del modelo y la versión del runtime como condición de compatibilidad; distinguir «carga» de «salida correcta». **No aplicable:** las categorías Low/Mid/High/Flagship ni los umbrales de 5–12 tok/s como criterios de ehangor (§99)
   * - Cobertura
     - SUP-P10 (propuesto) cubre detectar, comprobar, medir, conservar e invalidar; R-39 cubre la variabilidad del hardware
   * - Disposición
     - ``EXTENDS_EXISTING`` sobre SUP-P10 y R-39
   * - Trazabilidad
     - Este documento, §3; propuestas P-01 y P-02 del §13

.. _knowledge-base-research-inference-qualification-analysis-4-xebench-100:

4. XeBench (§100)
-----------------

Arnés para comparar motores de inferencia en el mismo modelo, prompt, dispositivo y protocolo; alimenta ``pocketpal.dev/leaderboard/engines`` (AP, ``README.md``). ``METHODOLOGY.md`` distingue el contrato deseado del estado implementado: el corredor de referencia de CPU aplica las condiciones de ejecución, pero «backend execution, workload compatibility and quality remain unverified, so guards never pass» (OD). Las pruebas de ``tests/`` no se ejecutaron (PE).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Qué hace XeBench (evidencia)
     - Adaptable a la cualificación futura de ehangor (EA)
   * - Regla 0
     - Medir en una **app en primer plano**: en un POCO F8 Ultra sin root, un binario lanzado con ``adb shell`` quedó en el *cpuset* ``background`` (CPU 0–3, 384/883 MHz) y dio un pp512 ≈ 145 tok/s, ~5–10× por debajo (OD, METHODOLOGY «Rule 0»)
     - Sí, como regla: el contexto de ejecución (primer plano, servicio, proceso hijo) forma parte de la configuración de Q; una medición desde un contexto distinto del de uso no cualifica
   * - Motores y backends
     - llama.cpp (llama.rn), ExecuTorch (XNNPACK), LiteRT-LM y GENIE-X; CPU en la referencia; GPU (OpenCL) y NPU (Hexagon) en el protocolo de aceleradores (OD, ``README.md``)
     - Sí: un backend es una dimensión de Q, nunca un atributo implícito
   * - Evidencia del backend
     - Una fila de GPU o NPU solo se verifica con el informe del motor sobre dónde colocó el modelo o, para LiteRT-LM y GENIE-X, con líneas concretas del registro de la app (OD, regla 6; ``docs/RUN-CONDITIONS.md``)
     - Sí: «detectar una GPU no prueba que se use» (ya en SUP-P10); exigir evidencia de colocación
   * - Modelos, formatos y cuantizaciones
     - Gemma 4 E2B, Qwen3 1.7B y Gemma 3 1B en el tablero; Llama 3.2 1B Q4_K_M, Q4_0 y Q8_0 en la referencia; cada motor con «su mejor cuantización móvil»; la cuantización es columna obligatoria y no se afirma equivalencia de bits (OD, regla 2)
     - Sí: formato y cuantización son dimensiones de Q; una comparación entre formatos distintos declara que no es de calidad equivalente
   * - Identidad del artefacto
     - SHA-256 del modelo en la configuración; un modelo con otro hash nunca se mide (OD)
     - Sí, directamente
   * - Dispositivos
     - Tres teléfonos de laboratorio (Galaxy S23, POCO F8 Ultra, Pixel 9) en ``configs/devices.json``; la publicación rechaza un SoC que contradiga el modelo del dispositivo (OC)
     - Sí: identidad del dispositivo leída del sistema, no declarada
   * - Configuraciones
     - Ficheros versionados e **inmutables** una vez publicados (``xebenchapp/configs/cpu-reference-v3.json``: 3 repeticiones frías, ``cooldownSec`` 120, ``readinessTimeoutSec`` 900, ``maxDecodeTokens`` 128, ``nThreads`` 4, ``nCtx`` 2048, ``useMmap`` false, ``flashAttnType`` auto, ``modelSha256``) (OC)
     - Sí: una configuración cualificada se identifica por su contenido; cambiarla crea otra Q
   * - Corpus y prompts
     - Un único texto en inglés de ~430 palabras sobre metrología (``std-pp512-v1``, ``xebenchapp/src/harness/prompts.ts:61``), preplantillado una vez y enviado byte a byte igual a cada motor; recuento de tokens de cada motor registrado (OC/OD, regla 1)
     - Solo el principio (mismo texto, plantilla aplicada una vez, recuento por motor). El corpus no sirve: no representa ninguna actividad de ehangor
   * - Prefill, decode y TTFT
     - Contadores internos del motor cuando existen; derivados de TTFT o de *callbacks* cuando no, etiquetados como tales (``MeasureMethod``); TTFT medido en el mismo punto para todos (OD, regla 3)
     - Sí: cada número lleva su método de obtención
   * - Longitud de decodificación
     - 128 tokens fijos ignorando el fin de turno donde el motor lo permite; la publicación comprueba que cada repetición decodificó exactamente el presupuesto (OD, regla 7)
     - Parcial: útil para medir velocidad; en una actividad real se mide la tarea completa (p. ej., traducir un capítulo), no un presupuesto fijo
   * - Memoria
     - El contrato pide pico y delta de RAM; el corredor actual solo mide PSS en los extremos y RSS muestreado, y declara que «neither sampled RSS nor endpoint PSS is peak model memory» (OD)
     - Sí, la advertencia: definir qué memoria se mide (RSS máximo, PSS, ``phys_footprint``) y no llamarla pico si no lo es
   * - Repeticiones y estadística
     - n = 3 en frío, mediana con IQR, sin medias; «frío» definido y registrado; orden aleatorio con semilla registrada (OD, regla 4)
     - Sí
   * - Condiciones de ejecución
     - Enfriamiento, espera de preparación (estado térmico, temperatura de batería ≤ 40 °C y ≤ +2 °C, *headroom*, batería, ahorro de energía, pantalla, foco), muestreo a 1 Hz, marcas sin descartar mediciones; política de carga ``charging-policy-v3`` (OD, ``docs/RUN-CONDITIONS.md``). Declara que los umbrales «are protocol choices, not device-calibrated limits»
     - Sí, el mecanismo; los valores son del protocolo de XeBench, no criterios de ehangor
   * - Fase sostenida
     - Opcional, 5 minutos de decodificación con degradación entre el primer y el último minuto; **no implementada** en el corredor actual (OD)
     - Sí, como paso 14 del §9
   * - Energía
     - Android, aproximada con ``BatteryManager``; iOS no fiable sin hardware externo; no se publica como autoritativa (OD)
     - Sí, la cautela
   * - Calidad
     - Sin columna de calidad; «cross-engine tok/s is indicative, not a quality-adjusted verdict»; la calidad es el primer punto de v2 y el ROADMAP pide unir calidad y velocidad por identidad del artefacto: «Missing quality cannot qualify a comparison» (OD)
     - Sí, como principio central de la cualificación de ehangor
   * - Reproducibilidad y publicación
     - Registro en bruto inmutable por captura con manifiesto y sumas; ``publication_policy.py`` recalcula cada veredicto desde la evidencia y nunca confía en uno registrado; comprobaciones ``complete``, ``conditions``, ``charging``, ``coverage``, ``artifact``, ``backend``, ``correctness``, ``comparison``, ``decode``, ``build``, ``app-identity`` y ``device`` (OD; PE en ``tests/test_publication_policy.py``)
     - Sí: un veredicto se recalcula desde la evidencia conservada; «desconocido» nunca pasa
   * - Comparaciones y restricciones
     - Tablero con 45 filas: 31 medidas y verificadas en tres teléfonos, 14 tomadas de fuentes del fabricante (``provenance: vendor``) (OC, ``data/benchmarks.json``); no reclama equivalencia de calidad, ranking de GPU/NPU ni energía (OD, «Explicitly not claimed in v1»)
     - Sí: separar lo medido de lo citado; declarar lo que no se reclama

**Disposición:** ``EXTENDS_EXISTING`` sobre SUP-P10 y R-42 (variabilidad por runtime y backend); el código no se copia (§108) y XeBench no es una dependencia.

.. _knowledge-base-research-inference-qualification-analysis-5-edge-llm-bench-y-tablas-publicas:

5. Edge LLM Bench y tablas públicas
-----------------------------------

**Edge LLM Bench (OD salvo indicación):**

- Declara que no publica rankings entre runtimes y conserva todos los registros en bruto (``README.md``).
- Reglas de equidad con identificadores estables (``methodology/fairness-rules.md``): misma cuantización declarada por brazo; «"int4" is not a spec»; no mezclar modos ni presupuestos; las pruebas de decodificación que discrepan demasiado se marcan ``UNRELIABLE`` en lugar de puntuarse; un número sin informe guardado no es una medición; una ejecución cuyo techo de reloj de CPU cayó más del 15 % no es una medición.
- Separa **primer uso**, **frío** y **caliente** (``cold-warm-split``): las ganancias por calentamiento dependen del motor (medido: Core AI ~2,5×, LiteRT E2B ~1,1×, MLX ≈ igual), así que un orden en frío no implica el mismo orden en caliente.
- ``methodology/measurement.md`` define TTFT, prefill, decode, tiempo total, memoria (línea base, tras carga, pico durante la decodificación cada 100 ms, tras generar, tras descargar), estado térmico, almacenamiento, carga y modo de bajo consumo, y **latencia de cancelación** («Critical for chat-style apps»).
- ``docs/asr-rtf-v1.md`` define el RTF de ASR («seconds the engine spends transcribing / seconds of audio») con la carga excluida y aparte, tres ejecuciones en procesos nuevos, y un WER que es «a sanity gate on the protocol, **not** an accuracy leaderboard», porque el conjunto son diez enunciados de un hablante y el combinador de texto mueve el WER ±20 puntos. Ese conjunto (LibriSpeech dev-clean, hablante 1272, 82,335 s, CC BY 4.0, con SHA-256 por archivo) se reutilizó en el experimento del §11.
- ``endurance-chat-30m`` mantiene una conversación 30 minutos y registra cada turno (decode, ocupación de la caché KV, memoria y estado térmico).

**Tablas públicas:** los datos de PocketPal, TokForge y Pocket AI Lab son envíos o ejecuciones de terceros con métodos distintos (§2). Sirven para formular hipótesis y elegir qué medir; **no** como resultados reproducidos por ehangor ni como criterios. Pocket AI Lab es la única que publica una medida de calidad, con un conjunto propio de 118 tareas y una sola unidad de dispositivo (OD).

**Disposición:** métodos ``EXTENDS_EXISTING`` (procedimiento del §9); resultados ``NOT_APPLICABLE`` como evidencia de ehangor; Layla ``UNVERIFIED``.

.. _knowledge-base-research-inference-qualification-analysis-6-unidad-de-cualificacion-101:

6. Unidad de cualificación (§101)
---------------------------------

Propuesta candidata (PC): ``Q = (Model, Runtime, Hardware, Configuration, Use Case)``. Un veredicto se emite para una Q completa, nunca para un modelo aislado: el mismo modelo puede estar cualificado para transcribir en un equipo y no para traducir en ese equipo, o para traducir en un portátil y no en un teléfono.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Componente
     - Atributos que lo identifican
     - Por qué es necesario (evidencia)
   * - Modelo y revisión
     - Repositorio, revisión (commit), archivo, SHA-256, licencia de los pesos, tokenizer
     - Un mismo nombre cambia de contenido: Device Rules comprueba que ``size_bytes`` y ``sha256`` sigan coincidiendo con Hugging Face porque los repositorios «re-upload under the same name» (OD)
   * - Formato y cuantización
     - Formato (GGUF, ``.litertlm``, ONNX, MLX…), receta de cuantización exacta, artefactos asociados (proyector, borrador)
     - «"int4" is not a spec» (Edge LLM Bench); Q4_0 frente a Q4_K_M cambia el prefill 5× con Hexagon (Device Rules)
   * - Runtime y versión
     - Motor, versión o commit, *binding* y su versión, opciones de compilación
     - Ternary-Bonsai-2 carga en la app 1.17–1.20 con salida errónea (Device Rules); cada fila de XeBench lleva la versión del motor
   * - Backend
     - CPU, GPU (API), NPU; evidencia de colocación
     - Regla 6 de XeBench; la GPU detectada no prueba su uso (SUP-P10)
   * - Dispositivo
     - Identidad leída del sistema (modelo, SoC, rasgos de CPU, memoria total)
     - ``configs/devices.json`` de XeBench; clasificador de Device Rules
   * - Sistema operativo
     - Plataforma, versión, política de memoria (lowmemorykiller, jetsam)
     - Márgenes de memoria distintos por plataforma (Device Rules, §3.3)
   * - Configuración
     - Hilos, contexto, caché K/V, *flash attention*, ``mmap``, muestreo (temperatura, semilla, haz), segmentación, contexto de ejecución (primer plano, servicio)
     - Regla 0 de XeBench; ``cpu-reference-v3`` fija ``useMmap`` y ``flashAttnType``; R-42 (no determinismo)
   * - Recursos
     - Memoria máxima medida y su definición, almacenamiento, temperatura, energía cuando sea medible
     - §3.4; advertencias de memoria de XeBench
   * - Actividad
     - UC y propósito (transcripción literal, traducción para estudio, traducción para doblaje…), idiomas, duración del contenido
     - §40 y §41: una transcripción puede dar traducciones distintas según su propósito
   * - Corpus
     - Conjunto identificado por contenido (SHA-256), licencia, normalización de referencia
     - Manifiesto de Edge LLM Bench
   * - Criterios de aceptación
     - Métricas, método de cálculo, valores aceptables **con su justificación** y quién los aprueba
     - §102: sin umbrales arbitrarios

**Cuatro conceptos distintos (PC):**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Concepto
     - Qué afirma
     - Evidencia mínima
     - Qué no afirma
   * - Compatibilidad
     - El runtime declara o comprueba que admite el formato, la arquitectura y el backend en esa plataforma
     - Documentación, metadatos del archivo, versión del runtime (OD/OC)
     - Que cargue, que funcione ni que su salida sea correcta (caso Ternary-Bonsai-2)
   * - Ejecución
     - La Q cargó y produjo una salida con la configuración fijada, sin error, en el equipo identificado
     - Resultado experimental con código de salida, tiempos y recursos (RX)
     - Que la salida sea suficiente para la actividad
   * - Cualificación
     - La Q satisface los criterios de aceptación de la actividad sobre el corpus, con repeticiones y condiciones registradas
     - Resultado experimental contra criterios aprobados, veredicto recalculable desde la evidencia (RX + criterio)
     - Que sea la mejor opción ni que se recomiende
   * - Recomendación
     - Entre las Q cualificadas para una actividad y un equipo, una se propone por defecto
     - Cualificación más un criterio de preferencia declarado (calidad, coste, tiempo)
     - Que las demás no estén cualificadas

.. _knowledge-base-research-inference-qualification-analysis-7-metricas-102:

7. Métricas (§102)
------------------

Ninguna métrica lleva umbral: cada umbral se fija por actividad, con evidencia de su propósito, y lo aprueba el Responsable (PC). Los umbrales de 5–12 tok/s de Device Rules, el 20 % de Pocket AI Lab o el 15 % de Edge LLM Bench son elecciones de protocolo de cada referencia (OD), no criterios de ehangor.

.. _knowledge-base-research-inference-qualification-analysis-71-metricas-por-dominio:

7.1 Métricas por dominio
~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dominio
     - Métricas candidatas y método
     - Límites conocidos
   * - ASR
     - WER y CER con una **normalización declarada**; RTF de procesamiento (sin carga) y de reloj; tiempo de carga aparte; marcas temporales: desviación de inicio y fin frente a un alineamiento de referencia y monotonía de segmentos; error en términos especializados y entidades (Earnings-21 etiqueta 24 clases de entidad)
     - El WER depende de la normalización: en el §11 el mismo texto da 0,117 o 0,075 según se expandan o no «Mr.» y los números. Sin alineamiento de referencia no se mide la precisión temporal
   * - Traducción
     - §7.2
     - §7.2
   * - Subtítulos
     - Sincronización (desviación respecto del audio o de la transcripción alineada), legibilidad (caracteres por segundo, caracteres por línea, líneas, duración mínima y máxima), integridad (cobertura del texto fuente, sin pérdidas ni duplicados)
     - Los límites de legibilidad son convenciones de guías de estilo y del público; deben citarse, no inventarse
   * - TTS
     - Inteligibilidad medida con un ASR independiente (WER de la ida y vuelta), pronunciación de términos y nombres propios por revisión, naturalidad por evaluación humana (MOS o comparación), RTF
     - El WER de ida y vuelta depende del ASR usado; la naturalidad no tiene métrica automática fiable acordada
   * - Doblaje
     - Duración por segmento frente al original (relación y desviación), sincronización con las marcas, fidelidad semántica (§7.2), cumplimiento de la traducción para doblaje (§41)
     - Ajustar la duración puede degradar la fidelidad: deben medirse juntas
   * - LLM
     - Prefill, decode y TTFT con su método de obtención (§4); tiempo total de la tarea completa; tokens de entrada y salida por motor
     - Un decode alto no implica calidad (XeBench); la velocidad de chat no es el criterio de una tarea por lotes
   * - Búsqueda semántica
     - Relevancia y recuperación con juicios de relevancia: recall@k, MRR, nDCG sobre consultas con respuestas conocidas en el corpus
     - Exige un conjunto de consultas y juicios propios; no existe en ehangor
   * - Recursos
     - RAM máxima con su definición (RSS máximo del proceso, PSS, ``phys_footprint``), VRAM, almacenamiento (modelo, caché, intermedios)
     - RSS incluye páginas mapeadas del modelo (XeBench); iOS no cuenta igual las páginas de archivo limpias (Pocket AI Lab)
   * - Energía
     - Energía por tarea o por minuto de audio; en móvil, consumo de batería con su método
     - No fiable sin hardware externo en iOS; aproximada en Android (XeBench)
   * - Temperatura
     - Rendimiento sostenido: degradación entre el inicio y el final de una carga continua; estado térmico muestreado
     - El estado térmico del sistema es grueso; Edge LLM Bench prefiere el estado del sistema a sensores en bruto
   * - Continuidad
     - Recuperación tras interrupción (trabajo perdido, tiempo para reanudar), reutilización de resultados intermedios, latencia de cancelación y estado tras cancelar
     - Depende de que el runtime admita reanudar; ``whisper-cli`` no lo admite (§11)
   * - Distribución
     - Integridad de artefactos (SHA-256), reproducibilidad de la construcción, identidad de la app medida (instantáneas antes y después, XeBench)
     - —

.. _knowledge-base-research-inference-qualification-analysis-72-evaluacion-de-la-traduccion-tecnica-40-y-41:

7.2 Evaluación de la traducción técnica (§40 y §41)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Las propiedades del §40 (fidelidad semántica, integridad, terminología, consistencia, acrónimos, fórmulas, nombres propios, omisiones, adiciones, *spanglish* innecesario, naturalidad) no las mide una sola cifra. Métodos investigados (OD de las fuentes citadas):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Método
     - Qué mide
     - Límites
     - Uso candidato en ehangor (PC)
   * - MQM (Multidimensional Quality Metrics)
     - Anotación humana de errores por dimensión (exactitud, terminología, fluidez, estilo, *locale*…) y gravedad, contra una **especificación** que fija lo permitido (glosario, guía de estilo, público). Puntuación: penalización normalizada por palabras. Fuente: ``https://www.w3.org/community/mqmcg/mqm-terminology/``
     - Costoso; exige anotadores profesionales. Freitag et al. 2021 (``https://arxiv.org/abs/2104.14478``) usan pesos Major 5, Minor 1, puntuación menor 0,1 y no traducción 25, y estiman unas 951 valoraciones por sistema (en→de) para ordenar sistemas de forma fiable
     - Referencia principal: tipología de errores con exactitud (incluidas omisión y adición) y terminología, y una especificación por propósito (estudio, doblaje). Revisión humana de una muestra
   * - Métricas neuronales (COMET, XCOMET, MetricX)
     - Puntuación aprendida contra juicios humanos, con referencia o sin ella (estimación de calidad)
     - En WMT24 las mejores frente a MQM fueron MetaMetrics-MT, MetricX-24-Hybrid y XCOMET; se advierte posible sobreajuste a los dominios de WMT (``https://aclanthology.org/2024.wmt-1.2/``). Requieren un modelo adicional
     - Cribado y comparación entre Q; nunca veredicto único
   * - chrF y BLEU
     - Solapamiento de caracteres o n-gramas con una referencia
     - Kocmi et al. 2021 (``https://arxiv.org/abs/2107.10821``): «Do not use BLEU»; chrF es la mejor métrica de cadena y se recomienda como secundaria; diferencias de 1–2 puntos BLEU ordenaron mal 203 pares significativos. En WMT24 BLEU, spBLEU y chrF quedaron 23.º, 22.º y 20.º de 26
     - chrF como señal barata y reproducible sin modelo; BLEU no
   * - Terminología
     - Exactitud de términos por coincidencia exacta, solapamiento de ventana alrededor del término y 1-TERm (Alam et al. 2021, ``https://arxiv.org/abs/2106.11891``)
     - La coincidencia exacta se engaña añadiendo los términos al final; BLEU apenas lo penaliza
     - Con un glosario por conferencia: términos que deben conservarse sin traducir, términos con traducción fijada, consistencia del término en todo el documento
   * - Omisiones y adiciones
     - Categorías de exactitud de MQM; alineamiento de segmentos fuente y destino
     - Detección automática solo aproximada
     - Revisión dirigida de segmentos sin alinear o con relación de longitud anómala
   * - Revisión humana
     - Juicio experto con documento completo y contexto
     - Coste; variabilidad entre revisores
     - Obligatoria para cualificar una traducción técnica; las métricas automáticas solo priorizan qué revisar

**Propósito de la traducción (§41, IN y PC):** la misma transcripción origina productos distintos: la traducción para estudio prioriza terminología y fidelidad escrita; la de doblaje añade duración, sincronización y naturalidad hablada. Cada una se cualifica con su propia especificación MQM y su conjunto de métricas; una traducción para doblaje no sustituye a la de estudio ni a la inversa, y ambas conservan la relación con la transcripción y su revisión de origen (procedencia).

**Tamaño del modelo (§40):** ninguna fuente investigada permite presuponer que un modelo mayor traduce mejor una conferencia técnica; la relación se mide en la Q (IN). La suite de Pocket AI Lab, por ejemplo, puntúa más alto a un modelo de 4B que a uno de 7B (OD), con su propio conjunto de tareas y sin relación con la traducción técnica.

**Antecedente en ehangor:** el conjunto ACL 60/60 (inglés → diez idiomas, **sin español**) usa chrF como métrica principal y WER en minúsculas sin puntuación para el ASR (OD, ``https://iwslt.org/2023/multilingual``), un ejemplo de evaluación de presentaciones técnicas con terminología.

.. _knowledge-base-research-inference-qualification-analysis-8-corpus-candidato-103:

8. Corpus candidato (§103)
--------------------------

Fuentes cuyo uso permite la evaluación según su licencia declarada (OD, consulta del 2026-11-29). **No se descargó ni se distribuye nada** salvo los diez archivos de LibriSpeech del §11, que no se versionan. Cada uso futuro revisa las condiciones vigentes y registra la atribución.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Fuente
     - Licencia declarada
     - Cubre
     - Restricciones
   * - LibriSpeech (``openslr``; diez enunciados ya fijados por Edge LLM Bench)
     - CC BY 4.0 (manifiesto de Edge LLM Bench)
     - Hablantes distintos, lectura limpia, inglés
     - No es conferencia ni vocabulario técnico
   * - FLEURS (``https://huggingface.co/datasets/google/fleurs``)
     - CC BY 4.0 (tarjeta del conjunto)
     - 102 idiomas, incluidos ``en_us`` y ``es_419``; 2 009 frases paralelas de FLoRes: ASR y traducción con la **misma** frase en inglés y español
     - Habla leída; frases cortas
   * - Common Voice (Mozilla)
     - CC0 según Mozilla; la distribución actual pasa por Mozilla Data Collective con sus términos, que no pudieron leerse (``UNVERIFIED``)
     - Muchos hablantes y acentos (metadatos de acento), español e inglés
     - Frases leídas cortas; no identificar hablantes
   * - AMI Meeting Corpus (``https://groups.inf.ed.ac.uk/ami/download``)
     - CC BY 4.0 (señales, transcripción y parte de las anotaciones)
     - Conversaciones de varios hablantes, micrófonos de cabeza y de sala (ruido y reverberación), **diapositivas** y vídeo, sesiones divididas en reuniones de una hora
     - Inglés; series con escenario (ES, IS, TS) y sin escenario; la página leída no describe la temática
   * - Earnings-21 (``https://github.com/revdotcom/speech-datasets``)
     - CC BY-SA 4.0
     - ~39 h de llamadas de resultados, densas en entidades, números, fechas y cantidades; larga duración
     - Dominio financiero; compartir igual obliga a licenciar igual los derivados distribuidos
   * - ACL 60/60 (``https://aclanthology.org/2023.iwslt-1.2/``)
     - Sin licencia propia identificada en las páginas leídas; la Anthology licencia sus materiales desde 2016 con CC BY 4.0, pero eso no prueba la licencia del conjunto (``UNVERIFIED``)
     - Presentaciones técnicas de ACL 2022 (NLP, *machine learning*), terminología, hablantes de todo el mundo, audio sin segmentar, transcripciones y traducciones posteditadas
     - Sin español entre los destinos: habría que crear referencias en español
   * - MIT OpenCourseWare
     - CC BY-NC-SA (sin versión en la página leída: ``https://support.learn.mit.edu/hc/en-us/articles/42909882604315-What-are-the-requirements-of-use-for-MIT-OpenCourseWare``); la página no aclara si cubre los vídeos ni el contenido de terceros
     - Conferencias universitarias de ML, aprendizaje profundo, refuerzo, matemáticas, sistemas, con fórmulas y diapositivas, larga duración
     - No comercial y compartir igual; verificar curso a curso (``UNVERIFIED`` para vídeos)

**Cobertura de la lista del §103 (EA):**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Requisito
     - Fuente candidata
     - Estado
   * - Conferencias universitarias; ML, aprendizaje profundo, refuerzo, LLM; arquitectura de sistemas; matemáticas y fórmulas
     - MIT OCW (por curso); ACL 60/60 para NLP y ML
     - Licencias por verificar; sin referencias en español
   * - Ingeniería de software
     - Ninguna con licencia verificada en esta investigación
     - Pendiente
   * - Acrónimos y terminología especializada
     - ACL 60/60; Earnings-21 (entidades); glosarios propios por conferencia
     - Glosarios por crear
   * - Conversaciones, diferentes hablantes, audio con ruido
     - AMI
     - Disponible (CC BY 4.0)
   * - Diferentes acentos
     - Common Voice (metadatos), ACL 60/60 (hablantes no nativos), FLEURS
     - Términos de Common Voice por leer
   * - Presentaciones con diapositivas
     - AMI (diapositivas), MIT OCW, ACL 60/60
     - Parcial
   * - Contenido multilingüe
     - FLEURS (inglés y español paralelos)
     - Disponible (CC BY 4.0)
   * - Contenido de larga duración
     - Earnings-21, AMI, MIT OCW
     - Disponible salvo MIT OCW

**Brecha principal (IN):** no hay un conjunto con licencia verificada que reúna conferencia técnica en inglés y referencia profesional en español. Crearlo (transcripción revisada y traducción de referencia de material CC BY) sería un producto propio de una etapa posterior (``DEFERRED``).

.. _knowledge-base-research-inference-qualification-analysis-9-procedimiento-experimental-104:

9. Procedimiento experimental (§104)
------------------------------------

Procedimiento candidato (PC) de 19 pasos. La columna «§11» indica cómo se aplicó en el experimento.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Paso
     - Qué se hace y qué se registra
     - Fundamento
     - §11
   * - 1. Definir la actividad
     - UC, propósito, idiomas, duración; especificación de calidad (p. ej., MQM para estudio)
     - §101; §41
     - Transcripción en inglés (UC-33), sin especificación aprobada
   * - 2. Identificar el entorno
     - Dispositivo leído del sistema, SO, CPU y rasgos, memoria, contexto de ejecución
     - XeBench ``devices.json``; Regla 0
     - Linux, 2 vCPU Xeon con AVX-512/AMX, proceso hijo
   * - 3. Fijar el modelo
     - Repositorio, revisión, archivo, tamaño, SHA-256, licencia
     - Device Rules ``sha256``; XeBench ``modelSha256``
     - Hecho (SHA-256 igual al oid LFS)
   * - 4. Fijar el runtime
     - Commit o versión, opciones de compilación, compilador, SHA-256 del binario
     - Device Rules ``min_app_version``; XeBench ``build``
     - Hecho
   * - 5. Fijar la configuración
     - Fichero inmutable identificado por contenido: hilos, contexto, muestreo, segmentación, backend
     - XeBench, configuraciones inmutables
     - Hecho (orden exacta en el JSON)
   * - 6. Seleccionar el corpus
     - Conjunto con SHA-256 por archivo, licencia, referencia y regla de normalización
     - Manifiesto de Edge LLM Bench
     - Hecho (LibriSpeech, CC BY 4.0)
   * - 7. Establecer condiciones iniciales
     - Temperatura y estado térmico, batería y carga, procesos ajenos, caché de páginas, enfriamiento
     - ``run-conditions-v2``; Edge LLM Bench ``cpu-cap-rule``
     - Parcial: sin sensores térmicos en la VM; caché caliente tras la primera ejecución
   * - 8. Ejecutar pruebas
     - n ≥ 3 en procesos nuevos, orden aleatorio con semilla, frío y caliente separados
     - XeBench regla 4; Edge LLM Bench ``cold-warm-split``
     - 3 por modelo, procesos nuevos; orden fijo
   * - 9. Medir carga inicial
     - Tiempo de carga separado del procesamiento
     - Edge LLM Bench ``asr-rtf-v1``
     - Hecho
   * - 10. Medir procesamiento
     - RTF de procesamiento y de reloj; prefill y TTFT con su método
     - XeBench regla 3
     - Hecho (RTF)
   * - 11. Medir generación
     - Decode con su método; tiempo total de la tarea
     - XeBench reglas 3 y 7
     - No aplicable (ASR)
   * - 12. Medir memoria
     - Métrica declarada (RSS máximo, PSS, ``phys_footprint``) y muestreo
     - XeBench, advertencias de memoria
     - RSS máximo con ``wait4``
   * - 13. Medir calidad
     - Métricas del §7 contra la referencia, con normalización declarada; revisión humana cuando la especificación la exija
     - §7
     - WER y CER; sin revisión humana
   * - 14. Medir rendimiento sostenido
     - Carga continua suficiente; degradación entre inicio y final
     - XeBench, fase sostenida; ``endurance-chat-30m``
     - No hecho (82 s; sin temperatura)
   * - 15. Evaluar cancelación
     - Latencia desde la orden hasta la parada, estado y salida tras cancelar
     - Edge LLM Bench, latencia de cancelación
     - SIGINT a los 3 s, tres veces por modelo
   * - 16. Evaluar recuperación
     - Reanudar tras interrupción, trabajo perdido, reutilización de intermedios
     - R-42; continuidad
     - No evaluable con ``whisper-cli`` (sin reanudación)
   * - 17. Registrar restricciones
     - Lo no medido y por qué; accesos fallidos; desviaciones del protocolo
     - §16
     - Hecho (``limitations`` del JSON)
   * - 18. Preservar evidencia
     - Registro inmutable con identidades, órdenes y guiones; sin pesos ni audio en Git
     - Política de evidencia (durable); XeBench, registro en bruto
     - Hecho
   * - 19. Establecer un veredicto
     - Recalculado desde la evidencia contra los criterios; «desconocido» nunca pasa
     - XeBench ``publication_policy``; VE1
     - ``EXECUTABLE_NOT_QUALIFIED``

**Ausencia de hardware móvil:** no bloquea la metodología ni la cualificación en escritorio (§104); las Q de móvil quedan ``UNVERIFIED`` hasta medirse en el dispositivo y en primer plano (Regla 0).

.. _knowledge-base-research-inference-qualification-analysis-10-veredictos-candidatos-105:

10. Veredictos candidatos (§105)
--------------------------------

**Categorías vigentes en ehangor (OD):**

- Veredictos de verificadores: ``PASS`` 0, ``FAIL`` 1, ``REFUSED`` 2; «un rechazo nunca se convierte en 0»; distinción entre fallo del producto y fallo del instrumento (:ref:`modelo de verificación, §2 <quality-verification-model-2-contrato-de-veredictos>`).
- Criterios de cualificación de un verificador: declarar población y cegueras, distinguir «no hay incumplimientos» de «no pude medir», no pasar con población vacía (:ref:`modelo de verificación, §8 <quality-verification-model-8-criterios-de-cualificacion-de-un-verificador>`).
- Condiciones VE1 (población vacía nunca satisfactoria), VE4 (una prueba no ejecutada nunca cuenta como satisfactoria; la evidencia de Linux nunca valida Windows) y VE9 (consistencia estructural no es corrección semántica) del :ref:`estándar de verificación y evidencia, §3 <standards-verification-and-evidence-3-condiciones-y-verificacion>`.
- Estados de examen de referencias (``NOT_EXAMINED``, ``PARTIALLY_EXAMINED``, ``EXAMINED``, ``RECONCILED``, ``QUALIFIED``, ``EXCLUDED``, ``BLOCKED``) del :doc:`inventario de kaupamex-docs </knowledge-base/research/kaupamex-inventory>` y ``PARTIALLY_QUALIFIED`` del :doc:`registro de ejecuciones </project-management/execution-register>`.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Veredicto candidato
     - Interpretación
     - Contraste con lo vigente
     - Regla de emisión (PC)
   * - ``QUALIFIED``
     - Criterios satisfechos para la Q
     - Homónimo de ``QUALIFIED`` de las referencias, que significa «aplicabilidad evaluada»: otro objeto. Equivale a ``PASS`` con criterios aprobados
     - Todas las métricas del criterio medidas y satisfechas en todas las repeticiones; condiciones registradas
   * - ``QUALIFIED_WITH_LIMITATIONS``
     - Satisface condiciones delimitadas
     - Análogo a ``PARTIALLY_QUALIFIED``
     - Las limitaciones forman parte de la Q (p. ej., contenido ≤ N minutos, solo un idioma) y se declaran en el veredicto
   * - ``EXECUTABLE_NOT_QUALIFIED``
     - Inferencia demostrada sin cualificación suficiente
     - Sin equivalente: lo vigente no distingue ejecutar de cualificar. Cubre VE9 trasladado a la inferencia
     - La Q terminó sin error y produjo salida, pero faltan criterios, corpus representativo o métricas
   * - ``INCOMPATIBLE``
     - Incompatibilidad demostrada
     - Equivale a ``FAIL`` con un incumplimiento de compatibilidad probado
     - Solo con evidencia positiva (error reproducible, arquitectura no admitida por la versión, salida errónea demostrada); nunca por falta de entorno
   * - ``UNVERIFIED``
     - Evidencia insuficiente
     - Equivale a ``REFUSED`` (no se puede emitir veredicto) y respeta VE4
     - Por omisión de toda Q no medida, incluidas las de móvil sin dispositivo
   * - ``FAILED``
     - Incumplimiento observado
     - Equivale a ``FAIL``
     - Una métrica medida incumple el criterio aprobado, o la ejecución falla en la Q fijada

**Reglas (PC):** un veredicto se emite para una Q, con su fecha y la evidencia que lo respalda; se invalida cuando cambia cualquier componente de la Q (lo que SUP-P10 ya prevé para driver, runtime, modelo o hardware); se recalcula desde la evidencia, no desde un veredicto registrado (XeBench). Para evitar la homonimia con ``QUALIFIED`` de las referencias, se propone dar a estos veredictos un espacio de nombres propio (p. ej., «veredicto de cualificación de inferencia») en el diccionario del dominio (§13, P-04).

.. _knowledge-base-research-inference-qualification-analysis-11-experimento-transcripcion-con-whispercpp-en-cpu:

11. Experimento: transcripción con whisper.cpp en CPU
-----------------------------------------------------

:Evidencia: :download:`whisper-cpp-cpu-transcription.json </quality/experiments/whisper-cpp-cpu-transcription.json>` (clase durable: resultado de un entorno que no se reproduce igual)
:Fecha: 2026-11-29 02:38 UTC
:Justificación: comprobar en el entorno disponible que el procedimiento del §9 se puede aplicar de extremo a extremo con identidades completas, y observar qué cuesta medir cada paso; coste acotado (225 MB de pesos, 82 s de audio, ~90 s de ejecución)
:Aislamiento: todo en ``/tmp/ref141/qual-exp``; sin dependencias del producto; pesos, audio y binarios fuera de Git

**Pregunta:** ¿una compilación fijada de whisper.cpp transcribe en CPU de Linux un flujo corto en inglés de uso permitido, y qué carga, RTF, memoria máxima, error y cancelación muestra con una configuración fija?

**Configuración:** whisper.cpp ``79b11911d9d38c4be2fc7dc8b4efeff3324c090f`` (MIT), ``Release``, ``GGML_NATIVE=ON``, enlazado estático, gcc 13.3.0; modelos ``ggml-tiny.en.bin`` (77 704 715 B, SHA-256 ``921e4cf8…920b1f``) y ``ggml-base.en.bin`` (147 964 211 B, ``a03779c8…6c6d002``) de ``ggerganov/whisper.cpp`` en la revisión ``5359861c739e955e79d9a303bcbc70fb988958b1`` (tarjeta MIT), con el SHA-256 igual al oid LFS; ``-l en -t 2``, haz 5 y *best-of* 5 por omisión; audio: diez enunciados de LibriSpeech dev-clean del hablante 1272 (CC BY 4.0) concatenados según el manifiesto de Edge LLM Bench, 82,335 s, SHA-256 del flujo ``052852e6…9bcae9``. Hugging Face fue accesible desde el entorno.

**Resultados (RX):**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Medida
     - tiny.en
     - base.en
   * - Repeticiones con código 0
     - 3 de 3
     - 3 de 3
   * - Transcripciones idénticas entre repeticiones
     - Sí
     - Sí
   * - Carga (mediana; rango), ms
     - 124,6; 101,3–142,3
     - 135,5; 129,7–139,5
   * - RTF de procesamiento (mediana; rango)
     - 0,100; 0,098–0,105
     - 0,182; 0,180–0,183
   * - RSS máximo (mediana), MiB
     - 253,6
     - 366,9
   * - WER con la normalización del manifiesto
     - 0,117 (20 sustituciones, 2 omisiones, 0 inserciones sobre 188 palabras)
     - 0,112 (18, 3, 0)
   * - CER con la misma normalización
     - 0,054
     - 0,054
   * - WER con normalización extendida (ilustrativa)
     - 0,075
     - 0,069
   * - Segmentos; fin del último; offsets monótonos
     - 18; 81,78 s; sí
     - 17; 81,78 s; sí
   * - Cancelación (SIGINT a los 3 s): código; latencia
     - −2; 10–12 ms
     - −2; 12–20 ms

**Observaciones (RX e IN):**

- El modelo mayor tarda 1,8 veces más y usa 1,45 veces más memoria para una mejora de WER de 0,005 sobre 188 palabras (una palabra): en este corpus no hay evidencia de que el tamaño compense; con un corpus técnico podría ser distinto (IN). Es un ejemplo del §40: no presuponer que mayor es mejor.
- Buena parte del WER es normalización: «Mr.» frente a «MISTER», «20s» frente a «TWENTIES», «10» frente a «TEN», «Michelangelo» frente a «MICHAEL ANGELO». La normalización extendida solo mapea las formas observadas aquí, así que es ilustrativa y no una métrica: demuestra que un WER sin normalización declarada no es comparable.
- Errores de contenido reales que la revisión humana vería: «Layton» por «Leighton», «idles» por «idylls», «wraps» por «raps» (tiny), «Lynille's» (base); nombres propios y homófonos, justo el tipo de error del §40 que una conferencia técnica multiplicaría.
- La cancelación por SIGINT es **terminación del proceso** con la acción por omisión (código −2), no una cancelación cooperativa; con tiny ya se habían emitido 490 caracteres a la salida estándar antes de la señal, y no queda ningún resultado persistido de la ejecución interrumpida. La recuperación no se pudo evaluar: ``whisper-cli`` no reanuda.
- Con 2 vCPU y AVX-512/AMX, un RTF de 0,10–0,18 no dice nada de un teléfono ni de otro equipo (VE4 por analogía).

**Veredicto candidato:** ``EXECUTABLE_NOT_QUALIFIED`` para ambas Q ``(whisper tiny.en | base.en ggml F16 @ 5359861c, whisper.cpp 79b11911 CPU, Linux x86_64 2 vCPU, -t 2 haz 5, transcripción en inglés)``: la inferencia se demostró con identidades completas, pero no hay criterios de aceptación aprobados, el corpus no representa conferencias técnicas, no se midieron marcas temporales contra un alineamiento, ni rendimiento sostenido, ni recuperación.

**Opcional no ejecutado:** la traducción con un modelo pequeño se dejó ``DEFERRED``: sin referencia en español de uso permitido para conferencias técnicas (§8), un resultado de traducción no habría aportado evidencia proporcionada.

.. _knowledge-base-research-inference-qualification-analysis-12-registro-de-hallazgos-y-disposicion-21-y-134:

12. Registro de hallazgos y disposición (§21 y §134)
----------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Hallazgo
     - Evidencia
     - Disposición
     - Autoridad afectada
   * - QF-01
     - Device Rules separa identidad de SoC, banda de RAM y nivel, y decide con velocidad de chat en CPU y margen de memoria
     - OC (``rules.android.v2.json:9-219``)
     - ``EXTENDS_EXISTING``
     - SUP-P10; R-39
   * - QF-02
     - Los niveles Low/Mid/High/Flagship y los umbrales de 5–12 tok/s no se adoptan como criterios
     - EA (§99)
     - ``NOT_APPLICABLE``
     - —
   * - QF-03
     - La exclusión de Qwen3.5-9B es Q4_K_M, CPU de Android, 7 TG en un único teléfono frente a un umbral de 12, y margen de memoria en 8 GiB; no prueba incompatibilidad
     - OD/OC (commit ``35ca137f``; ``README.md:165-195``)
     - ``UNVERIFIED`` para ehangor
     - UC-34, UC-35; R-39
   * - QF-04
     - Una versión de runtime puede cargar un modelo y producir salida errónea (Ternary-Bonsai-2 en la app 1.17–1.20)
     - OD
     - ``EXTENDS_EXISTING``
     - SUP-P10 (comprobación de corrección); R-42
   * - QF-05
     - La telemetría de memoria de la comunidad es ruidosa; la memoria fiable se mide a mano y se define (VmHWM, ``phys_footprint``)
     - AP/OD
     - ``EXTENDS_EXISTING``
     - SUP-P10; C09
   * - QF-06
     - Medir en el contexto de ejecución real (Regla 0 de XeBench)
     - OD
     - ``NEW_CANDIDATE``
     - SUP-P10
   * - QF-07
     - El backend necesita evidencia de colocación; detectar no basta
     - OD
     - ``ALREADY_COVERED``
     - SUP-P10 («detectar una GPU no prueba…»)
   * - QF-08
     - Sin calidad no hay cualificación: velocidad sin calidad es indicativa
     - OD (XeBench METHODOLOGY y ROADMAP)
     - ``EXTENDS_EXISTING``
     - R-38
   * - QF-09
     - Unidad Q de cinco componentes y distinción compatibilidad, ejecución, cualificación y recomendación
     - PC (§6)
     - ``NEW_CANDIDATE``
     - Modelo conceptual; SUP-P10
   * - QF-10
     - Métricas por dominio sin umbrales; el WER exige normalización declarada
     - PC; RX (§11)
     - ``NEW_CANDIDATE``
     - UC-33 a UC-39
   * - QF-11
     - Evaluación de traducción técnica: MQM con especificación por propósito, chrF y métricas neuronales como cribado, métricas de terminología, revisión humana; BLEU no
     - OD (fuentes del §7.2)
     - ``NEW_CANDIDATE``
     - UC-34, UC-38; R-38
   * - QF-12
     - No hay corpus con licencia verificada de conferencia técnica en inglés con referencia en español
     - OD/IN (§8)
     - ``DEFERRED``
     - UC-33, UC-34
   * - QF-13
     - Procedimiento experimental de 19 pasos
     - PC (§9)
     - ``NEW_CANDIDATE``
     - SUP-P10
   * - QF-14
     - Veredictos de cualificación de inferencia; homonimia con ``QUALIFIED`` de las referencias
     - PC; OD (§10)
     - ``CONFLICT`` (terminológico)
     - Diccionario del dominio
   * - QF-15
     - whisper.cpp tiny.en y base.en ejecutan en CPU de Linux: ``EXECUTABLE_NOT_QUALIFIED``
     - RX (§11)
     - ``EXTENDS_EXISTING``
     - UC-33; C16; NEED-05; NEED-07
   * - QF-16
     - ``whisper-cli`` cancela por terminación y no reanuda; la recuperación de una transcripción larga requiere otro mecanismo
     - RX; IN
     - ``EXTENDS_EXISTING``
     - R-42; NEED-02
   * - QF-17
     - Las tablas públicas mezclan métodos y contienen valores implausibles; Layla no es legible sin JavaScript
     - OD (§2)
     - ``NOT_APPLICABLE`` como resultados; Layla ``UNVERIFIED``
     - —

.. _knowledge-base-research-inference-qualification-analysis-13-propuestas-para-autoridades-compartidas:

13. Propuestas para autoridades compartidas
-------------------------------------------

Este documento **no** modifica las autoridades compartidas. Propuestas para su responsable:

- **P-01 (especificación suplementaria, SUP-P10):** añadir que la medición se hace en el contexto de ejecución de uso (QF-06), que la comprobación de corrección se exige también cuando el runtime declara compatibilidad (QF-04) y que la configuración cualificada se identifica por la Q completa del §6.
- **P-02 (lista de riesgos, R-39):** registrar como hecho que una recomendación por velocidad de chat no es un criterio de actividad por lotes y que la memoria comunitaria es poco fiable (QF-03, QF-05).
- **P-03 (lista de riesgos, R-38):** citar MQM y las limitaciones de BLEU como evidencia del tratamiento; registrar la ausencia de corpus técnico inglés–español (QF-11, QF-12).
- **P-04 (diccionario del dominio y modelo conceptual):** términos candidatos «unidad de cualificación», «compatibilidad», «ejecución demostrada», «cualificación», «recomendación» y los seis veredictos del §10 con un nombre que no colisione con ``QUALIFIED`` de las referencias (QF-09, QF-14).
- **P-05 (inventario de referencias):** filas para PocketPal Device Rules, XeBench y Edge LLM Bench con la identidad del §2, la licencia de cada una (Device Rules sin licencia declarada) y su disposición.
- **P-06 (registro de ejecuciones y matriz de cumplimiento):** registrar el experimento del §11 y la cobertura de §98 a §105 con los estados de esta investigación.

.. _knowledge-base-research-inference-qualification-analysis-14-limitaciones-e-investigacion-pendiente:

14. Limitaciones e investigación pendiente
------------------------------------------

**Limitaciones:**

- Los datos en bruto de las campañas de Device Rules son privados; sus números se citan como afirmación documental.
- Las páginas web se leyeron del HTML descargado una sola vez; su contenido cambia a diario.
- Las pruebas de XeBench y Edge LLM Bench no se ejecutaron.
- Las licencias de corpus se tomaron de las páginas oficiales leídas; Common Voice, ACL 60/60 y los vídeos de MIT OCW quedan ``UNVERIFIED``.
- El experimento usa una VM de 2 vCPU sin GPU, sin sensores térmicos ni de energía, y un corpus de lectura de un hablante.

**Investigación pendiente (DEFERRED):**

- Crear un corpus propio de conferencias técnicas con licencia CC BY y referencia profesional en español, con glosario por conferencia.
- Definir, con el Responsable, criterios de aceptación por actividad (transcripción para estudio, traducción para estudio, traducción para doblaje) y una especificación MQM por propósito.
- Medir Q de móvil en dispositivo y en primer plano, incluida la Q de Qwen3.5-9B para traducción por lotes.
- Medir marcas temporales de ASR contra un alineamiento de referencia, rendimiento sostenido y recuperación con un runtime que admita reanudar o segmentación propia.
- Ejecutar la traducción con un modelo pequeño cuando exista una referencia en español de uso permitido.
