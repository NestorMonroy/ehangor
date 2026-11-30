.. _knowledge-base-research-inference-qualification-analysis:

=============================================
Análisis de cualificación de inferencia local
=============================================

:Responsabilidad: investigar cómo se evalúan y cualifican combinaciones de modelo, runtime, hardware y configuración para una actividad, a partir de las referencias de benchmarks y cualificación (PocketPal Device Rules, XeBench, Edge LLM Bench y cuatro tablas públicas), y dejar una metodología candidata de cualificación para ehangor: unidad de cualificación, métricas por dominio, corpus candidato, procedimiento experimental reproducible y veredictos, con un experimento aislado. No selecciona modelos, runtimes ni configuraciones, no fija umbrales de aceptación y no diseña componentes.
:Estado: investigación de la instrucción ehangor 1.4.1 (Parte XVIII, §98 a §105, y §40 y §41 en lo que toca a la evaluación de la traducción técnica), 2026-11-29. **Ampliado en la 1.4.2** (Parte XX, §106 a §112, y §100 y §101 en su faceta metodológica), 2026-11-29: unidad de cualificación de dieciséis dimensiones y su aplicación retroactiva al experimento (§15), condiciones e interpretación pareada del experimento sin repetirlo (§16), modelos pequeños (§17), corpus diferenciados con licencias consultadas (§18), contenido técnico (§19), calidad de traducción (§20), rendimiento (§21), veredictos y DV-17 (§22), aportación de la campaña ASR (§23) y elementos para D141-07 (§24); corrección de una imprecisión del §11 con trazabilidad. Todo lo que propone es **candidato**; ninguna categoría, métrica, umbral ni veredicto queda aprobado.
:Fuentes: repositorios ``a-ghorbani/pocketpal-device-rules``, ``a-ghorbani/xebench`` y ``john-rocky/edge-llm-bench`` (identidad en el §2); páginas ``pocketpal.dev/leaderboard/results``, ``benchmarks.layla-cloud.com``, ``tokforge.ai/leaderboard`` y ``ananasdda.github.io/pocket-ai-lab/benchmarks`` consultadas el 2026-11-29; literatura de evaluación de traducción citada en el §7.2; categorías vigentes del :doc:`modelo de verificación </quality/verification-model>` y del :doc:`estándar de verificación y evidencia </standards/verification-and-evidence>`; experimento :download:`whisper-cpp-cpu-transcription.json </quality/experiments/whisper-cpp-cpu-transcription.json>`. **1.4.2:** fichas de corpus en Hugging Face y páginas oficiales (OpenSLR, Europarl-ST, Mozilla Data Collective, ACL Anthology) consultadas el 2026-11-29 hacia las 20:55 UTC, con la revisión de cada ficha en el §18.2; artículo de ACL 60/60 (``https://aclanthology.org/2023.iwslt-1.2.pdf``); Amrhein y Sennrich (``https://arxiv.org/abs/2202.05148``), Zouhar et al. 2024 (``https://arxiv.org/abs/2408.15366``) y Kocmi et al. 2024 (``https://arxiv.org/abs/2406.11580``); hallazgos de los agentes ``speech`` y ``ogam-resources`` de la 1.4.2 citados donde se usan; artefactos conservados del experimento en ``/tmp/ref141/qual-exp`` (guiones, salida bruta y registros de compilación conservados además por contenido en ``.agents/workspace/whisper-cpp-cpu-transcription/``, 1.4.3).
:Reproducción: clonar cada repositorio del §2 y fijar el commit indicado (``git checkout <commit>``); las páginas web cambian, así que lo citado de ellas vale solo para la fecha de consulta; el experimento se repite con los guiones incluidos en su JSON (``provenance.scripts``); el análisis pareado del §16.3, con el guion descrito allí sobre las transcripciones conservadas en el JSON y el manifiesto de Edge LLM Bench.

.. _knowledge-base-research-inference-qualification-analysis-1-proposito-y-relacion-con-las-autoridades-132:

1. Propósito y relación con las autoridades (§132)
--------------------------------------------------

- **Propósito:** responder qué significa que una combinación de inferencia sea apta para una actividad de ehangor (transcribir, traducir, generar subtítulos, voz o doblaje, resumir, buscar) y cómo se demostraría, sin confundir que un modelo «carga» o «responde» con que esté cualificado.
- **Población:** las siete referencias del §98, la unidad de cualificación del §101, las métricas del §102, el corpus del §103, el procedimiento del §104, los veredictos del §105 y un experimento.
- **Autoridad:** documento especializado de la base de conocimiento; no sustituye a las autoridades compartidas. Lo que afecta a ellas queda como propuesta en el §13.
- **Relación:** amplía la propuesta de cualificación del dispositivo SUP-P10 (:doc:`especificación suplementaria </requirements/supplementary-specification>`, propuesto en la 2.7.0), los riesgos R-38, R-39 y R-42 (:doc:`lista de riesgos </project-management/risk-list>`), los casos de uso UC-33 a UC-39 (:doc:`modelo de casos de uso </requirements/use-case-model>`), la capacidad C16 (:doc:`capacidades </analysis/capabilities>`) y las necesidades NEED-05 y NEED-07 (:doc:`interesados y necesidades </business/stakeholders-and-needs>`).
- **Ampliación de la 1.4.2:** las secciones 15 a 24 se añaden después del §14 para conservar las etiquetas existentes; los registros del §12, las propuestas del §13 y las limitaciones del §14 incorporan lo nuevo con la marca «1.4.2».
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

Propuesta candidata (PC): ``Q = (Model, Runtime, Hardware, Configuration, Use Case)``. La 1.4.2 despliega esta forma resumida en dieciséis dimensiones de identidad de evidencia (§15). Un veredicto se emite para una Q completa, nunca para un modelo aislado: el mismo modelo puede estar cualificado para transcribir en un equipo y no para traducir en ese equipo, o para traducir en un portátil y no en un teléfono.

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

La 1.4.2 añade reglas de emisión y la propuesta sobre DV-17 en el §22.

**Reglas (PC):** un veredicto se emite para una Q, con su fecha y la evidencia que lo respalda; se invalida cuando cambia cualquier componente de la Q (lo que SUP-P10 ya prevé para driver, runtime, modelo o hardware); se recalcula desde la evidencia, no desde un veredicto registrado (XeBench). Para evitar la homonimia con ``QUALIFIED`` de las referencias, se propone dar a estos veredictos un espacio de nombres propio (p. ej., «veredicto de cualificación de inferencia») en el diccionario del dominio (§13, P-04).

.. _knowledge-base-research-inference-qualification-analysis-11-experimento-transcripcion-con-whispercpp-en-cpu:

11. Experimento: transcripción con whisper.cpp en CPU
-----------------------------------------------------

:Evidencia: :download:`whisper-cpp-cpu-transcription.json </quality/experiments/whisper-cpp-cpu-transcription.json>` (clase durable: resultado de un entorno que no se reproduce igual)
:Fecha: 2026-11-29 02:38 UTC
:Justificación: comprobar en el entorno disponible que el procedimiento del §9 se puede aplicar de extremo a extremo con identidades completas, y observar qué cuesta medir cada paso; coste acotado (225 MB de pesos, 82 s de audio, ~90 s de ejecución)
:Aislamiento: todo en ``/tmp/ref141/qual-exp``; sin dependencias del producto; pesos, audio y binarios fuera de Git. Guiones, salida bruta y registros de compilación conservados por contenido en ``.agents/workspace/whisper-cpp-cpu-transcription/`` (1.4.3)

**Pregunta:** ¿una compilación fijada de whisper.cpp transcribe en CPU de Linux un flujo corto en inglés de uso permitido, y qué carga, RTF, memoria máxima, error y cancelación muestra con una configuración fija?

**Configuración:** whisper.cpp ``79b11911d9d38c4be2fc7dc8b4efeff3324c090f`` (MIT), ``Release``, ``GGML_NATIVE=ON``, enlazado estático, gcc 13.3.0 [**corrección 1.4.2:** «enlazado estático» es impreciso; ``BUILD_SHARED_LIBS=OFF`` enlaza estáticamente whisper y ggml, pero el ejecutable es dinámico con ``libc``, ``libstdc++``, ``libm``, ``libgcc_s`` y ``libgomp``; §15.2]; modelos ``ggml-tiny.en.bin`` (77 704 715 B, SHA-256 ``921e4cf8…920b1f``) y ``ggml-base.en.bin`` (147 964 211 B, ``a03779c8…6c6d002``) de ``ggerganov/whisper.cpp`` en la revisión ``5359861c739e955e79d9a303bcbc70fb988958b1`` (tarjeta MIT), con el SHA-256 igual al oid LFS; ``-l en -t 2``, haz 5 y *best-of* 5 por omisión; audio: diez enunciados de LibriSpeech dev-clean del hablante 1272 (CC BY 4.0) concatenados según el manifiesto de Edge LLM Bench, 82,335 s, SHA-256 del flujo ``052852e6…9bcae9``. Hugging Face fue accesible desde el entorno.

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

- El modelo mayor tarda 1,8 veces más y usa 1,45 veces más memoria para una mejora de WER de 0,005 sobre 188 palabras (una palabra): en este corpus no hay evidencia de que el tamaño compense; con un corpus técnico podría ser distinto (IN). Es un ejemplo del §40: no presuponer que mayor es mejor. (1.4.2: el análisis pareado del §16.3 lo corrobora; la diferencia no es distinguible del azar.)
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
   * - QF-18
     - 1.4.2: unidad de cualificación de dieciséis dimensiones como identidad de evidencia, no como entidades; «no aplicable» distinto de «desconocido»
     - PC (§15.1)
     - ``EXTENDS_EXISTING`` (amplía QF-09)
     - SUP-P10; modelo conceptual (sin concepto nuevo)
   * - QF-19
     - 1.4.2: el experimento de la 1.4.1 registra siete dimensiones, siete parcialmente, una implícita y ninguna de criterios; faltan memoria total, distribución, SHA-256 del manifiesto y parámetros efectivos
     - EA (§15.2)
     - ``EXTENDS_EXISTING`` (QF-15)
     - Experimento ``whisper-cpp-cpu-transcription``
   * - QF-20
     - 1.4.2: «enlazado estático» del §11 es impreciso; el ejecutable es dinámico con libc, libstdc++, libm, libgcc_s y libgomp
     - OC (``file``, ``ldd``)
     - ``CONFLICT`` resuelto: anterior «enlazado estático»; evidencia nueva ``ldd``; sin impacto en resultados; texto corregido con nota
     - Este documento, §11
   * - QF-21
     - 1.4.2: la diferencia de WER entre tiny.en y base.en (22 frente a 21 errores) no es distinguible del azar; base.en cuesta 1,82 veces el RTF y 1,45 veces la memoria
     - EA (§16.3; McNemar exacta p = 1,0)
     - ``EXTENDS_EXISTING`` (corrobora la observación del §11)
     - UC-33; D141-07
   * - QF-22
     - 1.4.2: ``GGML_NATIVE=ON`` ata el binario a la ISA anfitriona; reproducir en otro equipo exige recompilar y es otra Q
     - IN sobre la opción de compilación; OC del binario
     - ``NEW_CANDIDATE``
     - SUP-P10 (invalidación por hardware); R-39
   * - QF-23
     - 1.4.2: la combinación de menor costo es el conjunto de Q cualificadas no dominado en un vector de costos; la preferencia entre no dominadas es del Responsable; Qwen3.5-9B no es requisito
     - PC (§17)
     - ``NEW_CANDIDATE``
     - D141-06; D141-07; UC-33 a UC-38
   * - QF-24
     - 1.4.2: inventario de 23 corpus con licencia leída en la ficha o la página oficial; seis ``UNVERIFIED`` (licencia solo declarada por espejos o no legible) y dos con la licencia solo en los metadatos de la ficha (FLEURS sin versión en el texto, LJSpeech)
     - OD (§18.2)
     - ``EXTENDS_EXISTING`` (§8)
     - UC-33 a UC-38; inventario de referencias (propuesta)
   * - QF-25
     - 1.4.2: sigue sin existir un corpus con licencia verificada de conferencia técnica en inglés con referencia profesional en español y tiempos
     - OD/IN (§18.1)
     - ``DEFERRED`` (mantiene QF-12)
     - UC-33, UC-34, UC-36, UC-38
   * - QF-26
     - 1.4.2: las licencias NC, ND y SA y las condiciones de acceso de FLORES+ condicionan qué cualificación y qué conservación son posibles
     - OD (§18.3)
     - ``NEW_CANDIDATE``
     - R-37 (por analogía con los pesos); D141-06; D141-07
   * - QF-27
     - 1.4.2: precisión general no es precisión técnica; en ACL 60/60 los términos técnicos fueron la mayoría de los errores de ASR
     - OD (§19)
     - ``EXTENDS_EXISTING``
     - R-38; UC-33; UC-34
   * - QF-28
     - 1.4.2: COMET es poco sensible a números y entidades, puntúa salidas vacías o en otro idioma y cambia con la versión y con la cuantización QINT8 en CPU
     - OD (§20)
     - ``EXTENDS_EXISTING`` (QF-11)
     - R-38
   * - QF-29
     - 1.4.2: ESA como evaluación humana de menor costo que MQM
     - OD (§20)
     - ``NEW_CANDIDATE``
     - R-38; D141-07
   * - QF-30
     - 1.4.2: catorce métricas de rendimiento con definición y perfiles por actividad; los tokens por segundo no son criterio único
     - PC (§21)
     - ``EXTENDS_EXISTING`` (§7.1)
     - SUP-P10
   * - QF-31
     - 1.4.2: reglas de emisión añadidas (sin hardware → ``UNVERIFIED``; dimensión desconocida → ``UNVERIFIED``; con fallback, veredicto de la Q efectivamente ejecutada)
     - PC (§22)
     - ``EXTENDS_EXISTING`` (QF-14)
     - SUP-P10
   * - QF-32
     - 1.4.2: quinto uso de «cualificado» (nivel de evidencia de la instrucción) y propuesta de equivalencia con los veredictos favorables sin renombrar autoridades ajenas
     - OD/PC (§22)
     - ``CONFLICT`` terminológico abierto (DV-17)
     - Diccionario del dominio (DV-17); A-16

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
- **P-07 (1.4.2; especificación suplementaria, SUP-P10):** identificar la configuración cualificada por las dieciséis dimensiones del §15.1 y añadir las reglas de emisión del §22 (sin hardware, ``UNVERIFIED``; con fallback, la Q efectivamente ejecutada) (QF-18, QF-31).
- **P-08 (1.4.2; diccionario del dominio, DV-17):** añadir el quinto uso (nivel de evidencia «Cualificado») y la regla de equivalencia del §22, y aclarar que A-16 (resuelta) y DV-17 (abierta) no se contradicen (QF-32).
- **P-09 (1.4.2; inventario de referencias):** registrar los corpus del §18.2 como referencias de evaluación, con la revisión de la ficha, la licencia y su estado (QF-24, QF-26).
- **P-10 (1.4.2; lista de riesgos):** riesgos candidatos de licencias de corpus de evaluación (NC, ND, SA y condiciones de acceso) y de sesgo de las métricas neuronales cuantizadas al evaluar en el propio equipo (QF-26, QF-28).
- **P-11 (1.4.2; plan de continuidad, D141-07):** los elementos del §24 como preparación metodológica de la decisión.

.. _knowledge-base-research-inference-qualification-analysis-14-limitaciones-e-investigacion-pendiente:

14. Limitaciones e investigación pendiente
------------------------------------------

**Limitaciones:**

- Los datos en bruto de las campañas de Device Rules son privados; sus números se citan como afirmación documental.
- Las páginas web se leyeron del HTML descargado una sola vez; su contenido cambia a diario.
- Las pruebas de XeBench y Edge LLM Bench no se ejecutaron.
- Las licencias de corpus se tomaron de las páginas oficiales leídas; Common Voice, ACL 60/60 y los vídeos de MIT OCW quedan ``UNVERIFIED``.
- El experimento usa una VM de 2 vCPU sin GPU, sin sensores térmicos ni de energía, y un corpus de lectura de un hablante.
- 1.4.2: las licencias de corpus son las declaradas en fichas y páginas leídas el 2026-11-29; la página oficial de AMI no respondió ese día, la de MuST-C no fue legible, TED-LIUM no se encontró en OpenSLR y los términos de Mozilla Data Collective no se leyeron sin registro. La interpretación jurídica de NC, ND y SA para cualificar un producto queda para el Responsable.
- 1.4.2: el análisis pareado del §16.3 trata las palabras como independientes; con diez enunciados de un hablante los intervalos reales son más anchos.

**Investigación pendiente (DEFERRED):**

- Crear un corpus propio de conferencias técnicas con licencia CC BY y referencia profesional en español, con glosario por conferencia.
- Definir, con el Responsable, criterios de aceptación por actividad (transcripción para estudio, traducción para estudio, traducción para doblaje) y una especificación MQM por propósito.
- Medir Q de móvil en dispositivo y en primer plano, incluida la Q de Qwen3.5-9B para traducción por lotes.
- Medir marcas temporales de ASR contra un alineamiento de referencia, rendimiento sostenido y recuperación con un runtime que admita reanudar o segmentación propia.
- Ejecutar la traducción con un modelo pequeño cuando exista una referencia en español de uso permitido.
- 1.4.2: confirmar la licencia del original de ACL 60/60 y crear su referencia en español si la licencia admite adaptaciones; construir el corpus técnico propio con las condiciones del §19.
- 1.4.2: registrar en los próximos experimentos las dimensiones que faltaron (§15.2) y separar ejecuciones en frío y en caliente.

.. _knowledge-base-research-inference-qualification-analysis-15-unidad-de-cualificacion-ampliada-106:

15. Unidad de cualificación ampliada (§106 de la 1.4.2)
-------------------------------------------------------

Las secciones 15 a 23 amplían este documento en la instrucción ehangor 1.4.2 (Parte XX y §100–§101 en su faceta metodológica). Siguen la clasificación de la evidencia del §1; su equivalencia con los niveles del §16 de la 1.4.2 es: OD y AP ≈ *Declarado*; OC ≈ *Inspeccionado*; PE ≈ *Cubierto por pruebas*; PX y RX ≈ *Ejecutado*; EA ≈ *Evaluado*; PC ≈ *Propuesto*; IN es inferencia del investigador. Ningún resultado de esta ampliación alcanza el nivel *Cualificado* (§22).

.. _knowledge-base-research-inference-qualification-analysis-151-dieciseis-dimensiones-de-identidad:

15.1 Dieciséis dimensiones de identidad
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La Q de cinco componentes del §6 se conserva como **forma resumida**; cada componente se despliega en las dimensiones que la evidencia necesita para que un resultado sea interpretable (PC). Las dimensiones son **identidad de evidencia**: campos que un registro experimental debe contener, no entidades, clases, tablas ni servicios de ehangor (§106: «No conviertas cada dimensión en una entidad de software»). Tampoco son términos del dominio (:ref:`diccionario, §1.1 <analysis-domain-dictionary-11-terminos-tecnicos-de-inferencia>`).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dimensión (componente de la Q del §6)
     - Identidad requerida
     - Por qué cambia la interpretación del resultado (evidencia)
   * - Model (Model)
     - Repositorio, nombre y revisión (commit) del modelo
     - Un mismo nombre se vuelve a subir con otro contenido (Device Rules, §3.4, OD); OGAM descarga Whisper por ``resolve/main`` sin revisión fija, de modo que la misma URL puede servir otro archivo (agente ``speech``, 1.4.2, ``whisperModels.ts:14-29``, OC)
   * - Model Format (Model)
     - Representación (GGUF, ggml, ONNX, MLX…) y cuantización exacta, leída del archivo cuando sea posible
     - «"int4" is not a spec» (Edge LLM Bench, §5); Q4_0 frente a Q4_K_M cambia el prefill con Hexagon (Device Rules, §3.3)
   * - Model Artifacts (Model)
     - Cada archivo (pesos, proyector, borrador, tokenizer, VAD) con tamaño y SHA-256
     - Qwen3-ASR exige dos archivos (pesos y ``mmproj``) que se cualifican juntos (agente ``speech``, 1.4.2, ``qwenAsrModel.ts:48-61``, OC); XeBench no mide un modelo con otro hash (§4)
   * - Runtime (Runtime)
     - Motor y revisión (commit o versión publicada)
     - Ternary-Bonsai-2 carga con salida errónea en una versión de runtime y correcta en otra (§3.4)
   * - Binding (Runtime)
     - Capa de integración y su revisión (``llama.rn``, ``whisper.rn``, JNI propio, proceso CLI, API local), o «ninguna» si se invoca un proceso
     - La compatibilidad en PocketPal la fija la versión de ``llama.rn`` incluida en cada versión de la app (§3.4); el fallback de OGAM cambia a la vez de modelo y de binding (``llama.rn`` → ``whisper.rn``, agente ``speech``, OC)
   * - Build Configuration (Runtime)
     - Compilador y versión, generador, opciones (``GGML_NATIVE``, backends habilitados), tipo de enlace y SHA-256 de cada artefacto construido
     - Con ``GGML_NATIVE=ON`` el binario usa las instrucciones del equipo de compilación y no es trasladable a otra CPU (IN sobre la opción de CMake; §16.2)
   * - ABI (Runtime)
     - Arquitectura y ABI binaria (x86_64, ``arm64-v8a``…), biblioteca C y bibliotecas dinámicas de las que depende el artefacto
     - El ejecutable del §11 depende dinámicamente de ``libc``, ``libstdc++``, ``libm``, ``libgcc_s`` y ``libgomp`` (``ldd``, 1.4.2, OC): otra distribución puede no ejecutarlo
   * - ISA (Hardware)
     - Extensiones disponibles **y** las que el runtime declara usar (``system_info``)
     - Device Rules clasifica por ``i8mm``, ``sve2`` y ``dotprod`` (§3.2); whisper.cpp informa AVX-512 y AMX en el §11
   * - Backend (Runtime)
     - CPU, GPU (API) o NPU, con evidencia de colocación
     - Regla 6 de XeBench (§4); OGAM fuerza CPU en Android y Metal en iOS para Qwen3-ASR (agente ``speech``, ``qwenAsrEngine.ts:230-232``, OC)
   * - Hardware (Hardware)
     - Dispositivo leído del sistema: modelo de CPU o SoC, núcleos, memoria total, GPU, almacenamiento; máquina virtual o física
     - Un RTF de 2 vCPU no dice nada de un teléfono (§11)
   * - Operating System (Hardware)
     - Sistema, versión y núcleo; política de memoria (lowmemorykiller, jetsam)
     - Márgenes de memoria distintos por plataforma (§3.3)
   * - Execution Configuration (Configuration)
     - Contexto, hilos, haz, *best-of*, temperatura y su política de reintento, *flash attention*, ``mmap``, segmentación, idioma, contexto de ejecución (primer plano, servicio, proceso hijo)
     - Regla 0 de XeBench (§4); OGAM limita Qwen3-ASR a 4 096 tokens de contexto y 1 024 de salida (agente ``speech``, ``qwenAsrEngine.ts:197-198``, OC)
   * - Resource Conditions (Configuration)
     - Memoria total y libre al empezar, caché de páginas fría o caliente, otros procesos y modelos residentes, concurrencia, estado térmico y de energía cuando sean medibles
     - La carga del §11 refleja un archivo ya en caché (``limitations`` del JSON); la co-residencia y la concurrencia cambian la memoria máxima admisible (investigación de recursos de la 1.4.2)
   * - Use Case (Use Case)
     - Actividad (UC), propósito (estudio, doblaje, consulta), idiomas, duración y tipo de contenido
     - La misma transcripción da productos distintos según su propósito (§7.2)
   * - Corpus (Use Case)
     - Conjunto identificado por contenido (SHA-256 por archivo y del manifiesto), licencia, referencia y regla de normalización
     - El WER del §11 vale 0,117 o 0,075 según la normalización (§7.1)
   * - Acceptance Criteria (Use Case)
     - Métricas, método de cálculo, valores aceptables con su fundamento, número de repeticiones y autoridad que los aprueba
     - Sin criterios no puede emitirse ``QUALIFIED`` (§10); su ausencia es la causa del veredicto del §11

**Reglas de uso (PC):**

- **Identidad de la Q:** la tupla de las dieciséis identidades. Dos resultados son comparables solo si difieren en las dimensiones que se pretende comparar y en ninguna otra, o si el registro declara las demás diferencias.
- **«No aplicable» frente a «desconocido»:** una dimensión puede no aplicar (por ejemplo, *Binding* cuando se invoca un proceso) y se registra como tal con su motivo; una dimensión relevante sin registrar es *desconocida* y, como en XeBench, «desconocido» nunca pasa (§9, paso 19).
- **Invalidación:** cambiar cualquier dimensión crea otra Q; el veredicto anterior no se traslada (lo que SUP-P10 ya prevé para driver, runtime, modelo o hardware).
- **Proporcionalidad:** registrar una dimensión cuesta poco cuando se automatiza en el instrumento del experimento (salida de ``system_info``, ``ldd``, ``/proc/meminfo``); no exige ningún componente del producto.

.. _knowledge-base-research-inference-qualification-analysis-152-aplicacion-retroactiva-al-experimento-de-la-141:

15.2 Aplicación retroactiva al experimento de la 1.4.1
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Contraste de :download:`whisper-cpp-cpu-transcription.json </quality/experiments/whisper-cpp-cpu-transcription.json>` con las dieciséis dimensiones (EA). «Registrada» significa que el JSON permite reconstruir el valor; lo comprobado el 2026-11-29 en la 1.4.2 sobre los artefactos conservados en ``/tmp/ref141/qual-exp`` se indica aparte y **no** modifica el JSON.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dimensión
     - Registrada
     - Dónde (campo del JSON)
     - Qué falta o se corrige
   * - Model
     - Sí
     - ``provenance.models[].source`` y ``repository_revision`` (``5359861c…``)
     - —
   * - Model Format
     - Parcial
     - ``provenance.models[].format``: «ggml (whisper.cpp), F16 weights as distributed»
     - Declarado por la ficha; no leído de la cabecera del archivo
   * - Model Artifacts
     - Sí
     - ``size_bytes``, ``sha256``, ``sha256_matches_hf_lfs_oid``
     - 1.4.2: los dos archivos conservados mantienen el SHA-256 registrado
   * - Runtime
     - Sí
     - ``provenance.runtime.commit`` (``79b11911…``) y ``commit_date``
     - —
   * - Binding
     - No aplica (implícito)
     - ``provenance.command``: proceso ``whisper-cli``
     - No se declaró «ninguno» como valor explícito
   * - Build Configuration
     - Sí
     - ``provenance.runtime.build``, ``compiler``, ``cmake``, ``binary_sha256``
     - 1.4.2: el binario conservado mantiene el SHA-256 ``e0b71515…``
   * - ABI
     - Parcial
     - ``machine`` (x86_64); ``platform`` (glibc 2.39)
     - **Corrección:** el §11 decía «enlazado estático»; ``BUILD_SHARED_LIBS=OFF`` solo enlaza estáticamente whisper y ggml, y el ejecutable es ELF x86-64 PIE **dinámico** con ``libgomp``, ``libstdc++``, ``libm``, ``libgcc_s`` y ``libc`` (``file`` y ``ldd`` en la 1.4.2, OC)
   * - ISA
     - Sí
     - ``system_info`` (AVX2, AVX-512, AVX512_VNNI, AVX512_BF16, AMX_INT8, F16C, FMA…)
     - Falta advertir que ``GGML_NATIVE=ON`` ata el binario a esa ISA
   * - Backend
     - Sí
     - ``system_info``: solo CPU (con OpenMP y *repack*); ningún backend de GPU compilado
     - —
   * - Hardware
     - Parcial
     - ``cpu_count`` 2; ``limitations``: «2 vCPU Intel Xeon @ 2.10GHz»; máquina virtual
     - **Memoria total no registrada.** 1.4.2: el entorno actual informa 8 216 208 kB de ``MemTotal`` y el mismo modelo de CPU; que sea la misma máquina es IN
   * - Operating System
     - Parcial
     - ``platform``: Linux 6.18.44, glibc 2.39
     - Distribución no registrada (el compilador sugiere Ubuntu 24.04; el entorno actual declara Ubuntu 24.04.5 LTS)
   * - Execution Configuration
     - Parcial
     - ``provenance.command``: ``-l en -t 2``; haz 5, *best-of* 5 y *flash attention* declarados «por omisión»
     - Los valores por omisión no se capturaron de la salida del programa; la política de temperatura y reintento no se registró
   * - Resource Conditions
     - Parcial
     - ``limitations``: caché de páginas caliente tras la primera ejecución; ejecuciones secuenciales de un proceso
     - Memoria libre, otros procesos, estado térmico (no medible en la VM) y concurrencia no registrados
   * - Use Case
     - Parcial
     - ``applicability``: UC-33; ``experiment.question``
     - Sin propósito ni especificación de calidad
   * - Corpus
     - Sí
     - ``provenance.audio`` (SHA-256 por parte, licencia, orden, ``stream_frames``); ``audio.sha256``; ``reference_normalization``
     - El SHA-256 del manifiesto de referencia no se registró; 1.4.2: ``863f0774…a61daae`` en el commit ``76711d45`` de Edge LLM Bench
   * - Acceptance Criteria
     - No
     - ``experiment.verdict_reason``: «no acceptance criteria exist»
     - Pendiente de D141-07

**Balance (EA):** siete dimensiones registradas, siete parciales, una implícita y una ausente. Las ausencias no cambian el veredicto ``EXECUTABLE_NOT_QUALIFIED``, que ya se fundaba en la falta de criterios y de representatividad; sí limitan la reproducción fuera de esta máquina (§16.2). La corrección de «enlazado estático» es una imprecisión del §11, no un cambio de resultado; se conserva el texto original con la nota (§162).

.. _knowledge-base-research-inference-qualification-analysis-16-condiciones-e-interpretacion-del-experimento-de-la-141-100-y-101:

16. Condiciones e interpretación del experimento de la 1.4.1 (§100 y §101)
--------------------------------------------------------------------------

**El experimento no se repite** (§100): sus resultados están conservados con identidades completas, los artefactos mantienen sus SHA-256 y la pregunta del §101 se responde con la evidencia existente. La campaña ASR nueva de la 1.4.2 la ejecuta el agente ``speech`` (§23).

.. _knowledge-base-research-inference-qualification-analysis-161-condiciones-recuperadas:

16.1 Condiciones recuperadas
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento (§100)
     - Valor registrado
     - Fuente
   * - Hardware, CPU y memoria
     - Máquina virtual, 2 vCPU «Intel Xeon @ 2.10GHz»; memoria total no registrada
     - ``cpu_count``, ``limitations``
   * - Sistema operativo
     - Linux 6.18.44, glibc 2.39, x86_64
     - ``platform``, ``machine``
   * - Runtime, revisión y *flags*
     - whisper.cpp ``79b11911d9d38c4be2fc7dc8b4efeff3324c090f``; ``Release``, ``GGML_NATIVE=ON``, ``BUILD_SHARED_LIBS=OFF``, ``WHISPER_BUILD_TESTS=OFF``; gcc 13.3.0; CMake 3.28.3
     - ``provenance.runtime``
   * - Modelo y *hashes*
     - ``ggml-tiny.en.bin`` ``921e4cf8…920b1f`` y ``ggml-base.en.bin`` ``a03779c8…6c6d002`` en ``ggerganov/whisper.cpp`` ``5359861c``
     - ``provenance.models``
   * - Corpus y duración
     - Diez enunciados de LibriSpeech dev-clean, hablante 1272, concatenados sin silencio; 82,335 s; 1 317 359 tramas; 188 palabras de referencia
     - ``provenance.audio``; ``error_rates.reference_words``
   * - Configuración
     - ``-l en -t 2``; haz 5 y *best-of* 5 por omisión; *flash attention* por omisión
     - ``provenance.command``
   * - Repeticiones
     - Tres por modelo, en procesos nuevos, orden fijo; transcripciones idénticas en las tres
     - ``repetitions_per_model``; ``summary.identical_transcripts``
   * - Normalización textual
     - Minúsculas; guion → espacio; solo ``a-z``, ``0-9``, apóstrofo y espacio; sin expansión de números ni abreviaturas
     - ``reference_normalization``
   * - Cálculo de WER y CER
     - Distancia de edición por palabras con recuento de sustituciones, omisiones e inserciones; CER por caracteres sobre las palabras normalizadas unidas por espacios
     - ``provenance.scripts.run_whisper_experiment.py`` (fuente íntegra y SHA-256)
   * - Medición de RSS
     - ``ru_maxrss`` de ``os.wait4`` del proceso hijo
     - ``provenance.memory_measurement``
   * - Cálculo de RTF
     - De procesamiento: (``total_time`` − ``load_time``) / duración; de reloj: tiempo del proceso / duración
     - ``provenance.rtf_definition``

.. _knowledge-base-research-inference-qualification-analysis-162-reproducibilidad:

16.2 Reproducibilidad
~~~~~~~~~~~~~~~~~~~~~

- **En este entorno (EA):** se puede repetir. El binario, los dos modelos, las diez partes y el flujo concatenado conservados en ``/tmp/ref141/qual-exp`` tienen los SHA-256 registrados (comprobado el 2026-11-29 en la 1.4.2), y los guiones están íntegros en el JSON. La repetición de control de tiny.en hecha por el agente ``speech`` dio el mismo WER y un RSS máximo a 0,3 MiB del registrado (§23).
- **En otro equipo x86_64:** hay que recompilar. ``GGML_NATIVE=ON`` compila para la CPU anfitriona (AVX-512, AMX) y el ejecutable depende de las bibliotecas dinámicas de la distribución; otra CPU puede no ejecutar el binario o ejecutar otras rutas de código, con otro RTF (IN). El resultado de calidad debería coincidir si la decodificación es determinista, pero no está demostrado fuera de esta máquina.
- **Lo que falta para reproducir con garantías:** memoria total y libre, distribución, versión de Python de los guiones, SHA-256 del manifiesto de referencia, orden aleatorio con semilla y separación de ejecuciones en frío y en caliente (paso 8 del §9), y los parámetros efectivos impresos por el programa en lugar de «por omisión».
- **Lo que no se puede reproducir aquí:** temperatura, energía y rendimiento sostenido (máquina virtual sin sensores); cualquier conclusión sobre móvil (Regla 0 de XeBench).

.. _knowledge-base-research-inference-qualification-analysis-163-interpretacion-diferencial-de-tinyen-frente-a-baseen:

16.3 Interpretación diferencial de tiny.en frente a base.en
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Análisis pareado de las transcripciones conservadas (EA, sin nueva ejecución):** guion propio ``wer_paired.py`` (SHA-256 ``45b48b75…332a5e``, ejecutado fuera del repositorio, en ``/tmp/exp142/qualification/scripts``; conservado por contenido en ``.agents/workspace/inference-qualification-research/scripts/``) que alinea cada transcripción con la referencia y compara palabra a palabra.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Medida
     - Valor
   * - Errores (sustituciones + omisiones + inserciones) sobre 188 palabras
     - tiny.en 22; base.en 21
   * - Intervalo de Wilson al 95 % del WER (palabras tratadas como independientes)
     - tiny.en 0,079–0,171; base.en 0,074–0,165
   * - Palabras que solo falla tiny.en / solo base.en / ambos
     - 5 / 4 / 17
   * - Prueba exacta de McNemar sobre las discordantes
     - p = 1,0
   * - *Bootstrap* por palabras (10 000 remuestreos, semilla 20261129), IC 95 % de WER(tiny) − WER(base)
     - −0,027 a +0,037
   * - De los 17 errores comunes, atribuibles a la normalización
     - 8 («mister» ×4, «twenties», «ten», «michael angelo»)

**Conclusión acotada (IN):** bajo estas condiciones la diferencia de WER (una palabra) **no es distinguible del azar**: los intervalos se solapan casi por completo, las discordancias son 5 frente a 4 y el intervalo de la diferencia contiene el cero. Frente a esa diferencia, base.en cuesta 1,82 veces el RTF de procesamiento (0,182 frente a 0,100), 1,45 veces la memoria máxima (366,9 frente a 253,6 MiB) y 1,9 veces el almacenamiento (148 frente a 78 MB). **En este corpus y este equipo, la mejora observada no justifica el incremento de recursos.** El análisis por palabras subestima la varianza: los errores están correlacionados dentro de un enunciado y solo hay diez enunciados de un hablante, así que los intervalos reales son más anchos.

**Por qué no se generaliza (§101):**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Factor
     - Condición del experimento
     - Efecto conocido o esperado
   * - Variabilidad
     - Decodificación determinista: tres repeticiones idénticas; la variabilidad medida es nula y la del corpus no se estimó
     - La repetición no sustituye a un corpus mayor
   * - Tamaño del corpus
     - 188 palabras, 82 s
     - Una diferencia de una palabra es ruido (tabla anterior)
   * - Hablantes
     - Uno
     - En ACL 60/60 la diferencia de WER entre hablantes llega a 62,2 puntos en el peor caso y 8,0 en el mejor (Salesky et al. 2023, sección «Demographic fairness», OD)
   * - Complejidad y terminología
     - Prosa literaria leída; los errores son nombres propios y homófonos
     - Un vocabulario técnico podría separar los modelos (hipótesis, §19)
   * - Ruido
     - Lectura limpia
     - Sin evidencia sobre audio de sala o de reunión (AMI, §18)
   * - Duración
     - 82 s, por debajo de dos ventanas de 30 s de Whisper por enunciado largo
     - Los errores de continuidad entre ventanas y las alucinaciones de contenido largo no se observan aquí
   * - Configuración
     - Haz 5, *best-of* 5, 2 hilos
     - Otra configuración cambia RTF y posiblemente WER; cada una es otra Q
   * - Modelos solo ingleses frente a multilingües
     - Solo ``.en``
     - Nada se sabe de ``tiny``/``base`` multilingües ni del español. En ACL 60/60, Whisper *base* multilingüe clasificó como no inglesas el 15 % de las frases de desarrollo y el 26 % de las de evaluación; fijar el inglés mejoró el WER un 23 % y aún quedó un 16 % por detrás del *base* solo inglés (Salesky et al. 2023, misma sección, OD): la identificación del idioma es una dimensión de la configuración. El español es objeto de la campaña del agente ``speech`` (§23)

**Disposición:** la interpretación del §11 («no hay evidencia de que el tamaño compense») se **corrobora** con un análisis pareado y se precisa: no hay evidencia de diferencia, en ningún sentido. No se establece que tiny.en sea superior (§101).

.. _knowledge-base-research-inference-qualification-analysis-17-modelos-pequenos-y-especializados-107:

17. Modelos pequeños y especializados (§107)
--------------------------------------------

**Ya investigado (1.4.1):** las familias especializadas por actividad y la necesidad o no de inferencia están en la :ref:`investigación de inferencia en dispositivo, §2.2 <knowledge-base-research-on-device-inference-analysis-ai-need>` y su §3 (ASR, MT, TTS, LLM con revisión y licencia); el antecedente de Qwen3.5-9B, en el §3.5 de este documento. Aquí solo se añade **cómo cualificarlos**, sin repetir el catálogo.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dimensión (§107)
     - Qué es y cómo se mide en la Q
     - Error que evita
   * - Capacidad
     - Lo que el modelo puede hacer: tarea, idiomas, entradas y salidas (marcas temporales, segmentos), longitud admitida. Se comprueba con la ficha y con una ejecución
     - Tomar «puede ejecutarse» por «puede hacer la tarea» (Qwen3-ASR en OGAM no emite marcas temporales ni segmenta, agente ``speech``)
   * - Calidad
     - Métricas del §7, §19 y §20 sobre el corpus de la actividad
     - Tomar una puntuación general (MMLU, la suite de Pocket AI Lab) por calidad en la actividad
   * - Costo computacional
     - Tiempo de la tarea completa, RTF o tokens procesados por segundo, energía cuando sea medible
     - Medir solo el decode de un chat corto (§21)
   * - Tamaño
     - Bytes de todos los artefactos (§15.1) y almacenamiento de la caché
     - Contar parámetros en vez de bytes efectivos de la cuantización
   * - Contexto
     - Ventana máxima y ventana necesaria para la unidad de trabajo (capítulo, segmento de 30 s, glosario)
     - Que una traducción por documento no quepa y se trocee sin coherencia terminológica
   * - Memoria
     - Memoria máxima con su definición (§7.1) y la que queda para otros modelos residentes
     - Admitir un modelo que solo cabe solo
   * - Rendimiento
     - Métricas del §21 en condiciones sostenidas
     - Extrapolar del primer minuto
   * - Reutilización
     - Si el mismo artefacto sirve a varias actividades (un LLM que resume y traduce) frente a varios modelos especializados, y qué cuesta tenerlos residentes o recargarlos
     - Elegir el modelo más pequeño por actividad y pagar recargas constantes, o un modelo grande para todo

**Combinación de menor costo que satisface los criterios (PC):** para cada actividad, (1) decidir si necesita inferencia (§2.2 de la investigación de inferencia en dispositivo: la búsqueda exacta y el formato de subtítulos no la necesitan); (2) listar las Q candidatas ordenadas por un **vector** de costo (memoria máxima, tiempo de la tarea, almacenamiento, energía), no por parámetros; (3) cualificar en ese orden; (4) la combinación elegible es el conjunto de Q cualificadas que **no está dominado** en todas las dimensiones de costo por otro conjunto cualificado; (5) entre las no dominadas, la preferencia (menos memoria o menos tiempo) la fija el Responsable, porque es un criterio de producto y no un resultado experimental. Si dos actividades comparten un modelo, el costo se evalúa para el conjunto (reutilización y residencia), no por actividad aislada.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Actividad
     - Familias candidatas (investigación de inferencia en dispositivo, §3)
     - Qué domina el costo
     - Estado de cualificación
   * - Transcripción en inglés
     - Whisper ``.en``, Moonshine, Zipformer, Parakeet
     - Duración del audio (RTF), memoria del codificador
     - tiny.en y base.en ``EXECUTABLE_NOT_QUALIFIED`` (§11); resto: agente ``speech`` (§23)
   * - Transcripción en español
     - Whisper multilingüe, Qwen3-ASR, Parakeet v3
     - Ídem; identificación del idioma
     - ``UNVERIFIED`` en este documento; agente ``speech`` (§23)
   * - Traducción técnica en→es
     - MT especializada (MarianMT por par; M2M100; MADLAD-400; NLLB con licencia no comercial) o LLM pequeño
     - Longitud del documento, contexto para la terminología
     - ``UNVERIFIED``: sin corpus técnico con referencia en español (§18)
   * - Resumen
     - LLM
     - Contexto y longitud de entrada
     - ``UNVERIFIED``
   * - Subtítulos
     - Sin modelo para el formato; dependen de la transcripción y la traducción
     - Ninguno propio
     - No necesita cualificación de inferencia; sí de legibilidad y sincronización (§7.1)
   * - Voz y doblaje
     - TTS especializado; clonación condicionada al consentimiento
     - RTF de síntesis, duración por segmento
     - ``UNVERIFIED``
   * - Búsqueda semántica
     - Modelo de *embeddings*
     - Indexación del corpus del Usuario
     - ``UNVERIFIED``; sin caso de uso aprobado (diccionario, §1.1)

**Qwen3.5-9B (reutilizado del §3.5):** su exclusión en PocketPal es una decisión de recomendación para chat (Q4_K_M, CPU de Android, umbral de 12 tok/s, margen de memoria en 8 GiB) y no prueba incompatibilidad. Tampoco es un requisito: ninguna evidencia de ehangor muestra que una actividad necesite un modelo de 9B, y la regla de esta sección exige empezar por las Q de menor costo. Si un modelo pequeño no alcanza los criterios de traducción técnica, la Q de 9B se mide con el procedimiento del §9 (``UNVERIFIED`` hasta entonces). **Un modelo pequeño no se elige porque se ejecute** (§107): se elige si está cualificado y no dominado.

.. _knowledge-base-research-inference-qualification-analysis-18-corpus-diferenciados-108:

18. Corpus diferenciados (§108)
-------------------------------

Amplía el §8. Fichas consultadas el 2026-11-29 hacia las 20:55 UTC (README de la ficha en Hugging Face, API ``/api/datasets/<id>`` para la revisión, la licencia y el acceso, y páginas oficiales con ``curl``); **no se descargó ningún corpus**. Las copias de las fichas leídas estaban fuera del repositorio, en ``/tmp/exp142/qualification``, y no se conservan (copias de terceros); sus huellas SHA-256 abreviadas (``hashes.txt``) se conservan en ``.agents/workspace/inference-qualification-research/results/dataset-card-hashes.txt``. La licencia es la **declarada** por el titular (OD); cuando solo la declara un tercero que redistribuye el conjunto («espejo»), el estado es ``UNVERIFIED``. Ninguna licencia se extiende a los modelos entrenados con el corpus.

.. _knowledge-base-research-inference-qualification-analysis-181-referencia-necesaria-por-actividad:

18.1 Referencia necesaria por actividad
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Actividad
     - Referencia necesaria
     - Candidatos con licencia verificada (§18.2)
     - Brecha
   * - ASR en inglés
     - Audio y transcripción inglesa con normalización declarada
     - LibriSpeech, MLS (inglés), VoxPopuli (incluido inglés con acento L2), AMI, Earnings-21, FLEURS, People's Speech
     - Conferencia técnica: ACL 60/60 tiene licencia ``UNVERIFIED``
   * - ASR en español
     - Audio y transcripción española
     - MLS (español), VoxPopuli (es), FLEURS (``es_419``)
     - Common Voice ``UNVERIFIED``; nada técnico ni de conferencia
   * - Traducción inglés–español
     - Original y traducción de referencia
     - FLORES+ (``eng_Latn``–``spa_Latn``), WMT24++ (``en-es_MX``), Europarl-ST (en→es, no comercial), TED/WIT3 (no comercial, sin obras derivadas)
     - Ninguno técnico
   * - Traducción técnica
     - Terminología, contexto y criterios (glosario, especificación MQM)
     - Ninguno en español; ACL 60/60 tiene terminología etiquetada pero no español
     - Corpus propio (§19)
   * - Subtítulos
     - Texto y referencias temporales
     - AMI (``begin_time``/``end_time`` por segmento), Earnings-21 (``ts``/``endTs`` por token), Europarl-ST (``segments.lst`` con inicio y fin; no comercial)
     - Subtítulos en español con tiempos y licencia permisiva: no encontrados
   * - TTS
     - Texto, pronunciación e inteligibilidad
     - CML-TTS (español), LJSpeech (inglés), MLS; textos de FLEURS/FLORES+ para la ida y vuelta con ASR
     - Léxico de pronunciación técnica: propio
   * - Doblaje
     - Audio, traducción y sincronización
     - Europarl-ST como aproximación (audio en→es con segmentos; no comercial)
     - Sin corpus de doblaje en→es con licencia verificada
   * - Búsqueda textual
     - Consultas y coincidencias conocidas
     - Construible sobre cualquier corpus de texto: la coincidencia exacta es determinista
     - Normalización del español (acentos, mayúsculas) a definir
   * - Búsqueda semántica
     - Consultas y relevancia conocida
     - MIRACL (es y en, juicios de hablantes nativos), SciFact (científico)
     - Relevancia sobre transcripciones de conferencias: propia
   * - Comprensión visual
     - Imágenes y referencias pertinentes
     - MMMU (ficha Apache-2.0, preguntas universitarias con imágenes)
     - Diapositivas: SlideVQA ``UNVERIFIED``; ChartQA bajo GPL-3.0 (ficha)

.. _knowledge-base-research-inference-qualification-analysis-182-inventario-de-corpus-candidatos:

18.2 Inventario de corpus candidatos
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Corpus
     - URL y revisión de la ficha
     - Licencia exacta (estado)
     - Tamaño
     - Idioma
     - Dominio
     - Hablantes y acentos
     - Duración
     - Técnico
   * - LibriSpeech
     - ``https://www.openslr.org/12/``; ``openslr/librispeech_asr`` ``71cacbfb7e23``
     - CC BY 4.0 (página oficial: «License: CC BY 4.0»)
     - ~1 000 h; dev-clean 337 MB
     - Inglés
     - Audiolibros leídos (LibriVox)
     - Particiones *clean* y *other* por dificultad
     - Enunciados cortos
     - No
   * - MLS
     - ``https://www.openslr.org/94/``; ``facebook/multilingual_librispeech`` ``2e83e61823b4``; inglés en ``parler-tts/mls_eng`` ``faf6604dcf0b``
     - CC BY 4.0 (página oficial)
     - ~44 500 h inglés, ~6 000 h el resto; español 220 701 / 2 408 / 2 385 enunciados (entrenamiento, desarrollo, prueba)
     - Ocho idiomas, incluidos inglés y español
     - Audiolibros leídos
     - No descritos en la ficha
     - Enunciados cortos
     - No
   * - VoxPopuli
     - ``facebook/voxpopuli`` ``42f01879c780``
     - CC0 para el conjunto; el audio original, bajo el aviso legal del Parlamento Europeo (reutilización con el elemento completo y la fuente citada, según la copia del aviso en el README de Europarl-ST)
     - Transcrito: inglés 543 h, español 166 h
     - 18 idiomas
     - Debates del Parlamento Europeo 2009–2020
     - Inglés 1 313 hablantes, español 305; inglés con 15 acentos L2, 29 h (solo prueba)
     - Intervenciones parlamentarias
     - No
   * - FLEURS
     - ``google/fleurs`` ``70bb2e84b976``
     - CC BY 4.0 en los metadatos; el texto de la ficha dice «Creative Commons license (CC-BY)» sin versión
     - 2 009 frases n-paralelas; ~1 000 / 400 / 400 por idioma
     - 102 idiomas (``en_us``, ``es_419``)
     - Frases de FLoRes leídas
     - Hablantes distintos entre entrenamiento y evaluación
     - Frases
     - No
   * - AMI Meeting Corpus
     - ``edinburghcstr/ami`` ``46f28f2503e2``; página oficial inaccesible el 2026-11-29 (conexión reiniciada), leída en la 1.4.1
     - CC BY 4.0
     - 100 h
     - Inglés
     - Reuniones con diapositivas y pizarra
     - Mayoría no nativos; tres salas; micrófonos cercanos y de campo
     - Reuniones completas
     - Parcial (diseño de producto en las series con escenario)
   * - Earnings-21
     - ``Revai/earnings21`` ``33b26fbc8bb1``
     - CC BY-SA 4.0
     - 39 h, 44 archivos
     - Inglés
     - Llamadas de resultados de nueve sectores
     - Varios por llamada
     - Larga duración
     - Entidades, números y cantidades
   * - Earnings-22
     - Solo espejo ``anton-l/earnings22`` ``366fae9390a1``
     - CC BY-SA 4.0 declarada por el espejo (``UNVERIFIED``)
     - No verificado
     - Inglés
     - Llamadas de resultados
     - No verificado
     - Larga duración
     - Entidades
   * - People's Speech
     - ``MLCommons/peoples_speech`` ``f10597c5d3d3``
     - Mezcla por elemento: CC BY 2.0, 2.5, 3.0 y 4.0 y CC BY-SA 3.0 y 4.0
     - 30 000+ h
     - Inglés
     - Diverso
     - «diverse set of speakers»
     - Variable
     - No determinado
   * - ACL 60/60
     - ``https://aclanthology.org/2023.iwslt-1.2/``; espejo ``ymoslem/acl-6060``
     - Sin licencia explícita en el artículo («publicly available through the ACL Anthology»); el espejo declara CC BY 4.0 (``UNVERIFIED``)
     - Dos conjuntos de cinco charlas, ~1 h cada uno (~11,5 min por charla); espejo 468 + 416 segmentos, ~196 MB
     - Inglés → diez idiomas, **sin español**
     - Presentaciones de ACL 2022 (NLP, ML)
     - Acentos de todos los continentes, nativos y no nativos; 3:7 mujeres:hombres
     - ~11,5 min por charla, sin segmentar
     - Sí, con terminología etiquetada
   * - TED-LIUM
     - ``https://www.openslr.org/51/`` (no encontrado el 2026-11-29); espejo ``distil-whisper/tedlium``
     - CC BY-NC-ND 3.0 declarada por el espejo (``UNVERIFIED``)
     - No verificado
     - Inglés
     - Charlas TED
     - No verificado
     - Charlas completas
     - Divulgativo
   * - Common Voice
     - Ficha ``mozilla-foundation/common_voice_17_0``: desde octubre de 2025, solo en Mozilla Data Collective
     - Términos de Mozilla Data Collective no legibles sin registro (``UNVERIFIED``)
     - No verificado
     - Muchos, incluidos inglés y español
     - Frases leídas
     - Metadatos de acento
     - Frases
     - No
   * - FLORES+
     - ``openlanguagedata/flores_plus`` ``286d1e920e5a`` (acceso con aceptación)
     - CC BY-SA 4.0; condiciones de acceso: no volver a alojarlo donde lo indexen rastreadores y no usarlo como datos de entrenamiento si se evalúa con él
     - Desarrollo y prueba de FLORES; tamaño exacto no leído (ficha restringida)
     - ``eng_Latn``, ``spa_Latn`` y más de 200 variedades
     - General (texto)
     - —
     - —
     - No
   * - WMT24++
     - ``google/wmt24pp`` ``fd7405c06494``
     - Apache-2.0
     - 55 pares; categoría 10K–100K segmentos en total
     - Inglés → español de México (``en-es_MX``)
     - *news*, *social*, *speech*, *literary* y *canary*
     - —
     - —
     - No; referencia = post-edición; excluir ``is_bad_source``
   * - TED (WIT3)
     - ``IWSLT/ted_talks_iwslt`` ``39479634113d``
     - CC BY-NC-ND 4.0
     - 2014–2016
     - Inglés → más de 100 idiomas; español entre los casi completos
     - Charlas TED (texto)
     - —
     - —
     - Divulgativo
   * - MuST-C (en–es)
     - Página oficial no legible (``ict.fbk.eu/must-c`` redirige a una página genérica); espejo de texto ``kudo-research/mustc-en-es-text-only``
     - CC BY-NC-ND 4.0 declarada por el espejo (``UNVERIFIED``)
     - No verificado
     - Inglés → español
     - Charlas TED con audio
     - No verificado
     - Charlas
     - Divulgativo
   * - Europarl-ST v1.1
     - ``https://www.mllp.upv.es/europarl-st/`` y su ``README.md``
     - CC BY-NC 4.0 para la construcción del corpus; «All rights of the data belong to the European Union and respective copyright holders»
     - en→es 81 h de entrenamiento; es→en 22 h; desarrollo y prueba de 3 a 6 h
     - Nueve idiomas, 72 direcciones
     - Debates del Parlamento Europeo 2008–2012
     - Diputados
     - Intervenciones; ``segments.lst`` con inicio y fin en segundos
     - No
   * - CoVoST 2
     - ``facebook/covost2`` ``369b47c4c20a``
     - CC BY-NC 4.0
     - es→en 79 015 / 13 221 / 13 221
     - Español → inglés (no hay inglés → español)
     - Frases de Common Voice
     - —
     - Frases
     - No
   * - CML-TTS
     - ``ylacombe/cml-tts`` ``48aedd7a8ea0``
     - CC BY 4.0
     - Español 168 524 / 3 148 / 3 080 muestras; 24 kHz
     - Siete idiomas, incluido español
     - Audiolibros (LibriVox)
     - No descritos
     - Enunciados
     - No
   * - LJSpeech
     - ``keithito/lj_speech`` ``1532a199abd2``
     - «unlicense» en los metadatos de la ficha
     - No leído en la ficha
     - Inglés
     - Lectura
     - Una hablante
     - Enunciados
     - No
   * - MIRACL
     - ``miracl/miracl`` ``5be20db95097``
     - Apache-2.0
     - es: 648 consultas y 6 443 juicios (desarrollo); en: 799 y 8 350
     - 18 idiomas
     - Wikipedia
     - —
     - —
     - No
   * - SciFact (BEIR)
     - ``BeIR/scifact`` ``b3b5335604bf``
     - CC BY-SA 4.0
     - No leído
     - Inglés
     - Afirmaciones científicas
     - —
     - —
     - Sí (ciencia)
   * - MS MARCO
     - ``microsoft/ms_marco``
     - Ficha: «More Information Needed» (``UNVERIFIED``)
     - —
     - Inglés
     - Búsqueda web
     - —
     - —
     - No
   * - MMMU
     - ``MMMU/MMMU`` ``876ce5cb130f``
     - Apache-2.0 en la ficha, con un descargo sobre los derechos de las fuentes
     - 10K–100K
     - Inglés
     - Preguntas universitarias con imágenes
     - —
     - —
     - Sí (varias disciplinas)

**No aplicable (EA):** IWSLT 2017 (``IWSLT/iwslt2017``, CC BY-NC-ND) no tiene par inglés–español.

.. _knowledge-base-research-inference-qualification-analysis-183-condiciones-de-uso-y-conservacion:

18.3 Condiciones de uso y conservación
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Ningún corpus entra en Git** (regla del §11); se conservan fuera del repositorio con su identidad (revisión de la ficha, SHA-256 de lo usado, licencia y atribución).
- **Atribución (BY):** cada resultado que cite un corpus lleva su atribución.
- **Compartir igual (SA: FLORES+, Earnings-21, SciFact):** obliga a licenciar igual los derivados **distribuidos** (por ejemplo, una referencia corregida que se publique); no impide la evaluación interna.
- **No comercial (NC: Europarl-ST, CoVoST 2, TED):** limita su uso a investigación; no sirven para cualificar un producto comercial si la cualificación se considera uso comercial. Esa interpretación es jurídica y queda para el Responsable (IN).
- **Sin obras derivadas (ND: TED, MuST-C, TED-LIUM):** se pueden usar tal cual para evaluar; una traducción o una referencia nueva hecha sobre ellos es una adaptación que no se puede distribuir.
- **Condiciones de acceso de FLORES+:** no publicarlo en lugares indexables y mantenerlo fuera de datos de entrenamiento. Por eso no se versiona ni un fragmento.
- **Reconsulta:** las licencias y condiciones se vuelven a leer antes de cada uso; lo citado vale para la fecha de consulta.

.. _knowledge-base-research-inference-qualification-analysis-19-contenido-tecnico-109:

19. Contenido técnico (§109)
----------------------------

**Precisión general frente a precisión técnica (OD e IN):** en ACL 60/60 los términos técnicos fueron la mayoría de los errores de ASR; el 86 % de la terminología etiquetada se transcribió bien, el 8 % lo corrigieron los posteditores y el 6 % un experto del dominio (Salesky et al. 2023, apartado de posedición de la transcripción); en traducción, entre el 70 % y el 75 % de los términos etiquetados se tradujeron bien y entre el 2 % y el 5 % de las palabras quedaron en inglés, sobre todo terminología y nombres (mismo artículo, apartado de traducción automática). Un WER bajo puede ocultar que los errores se concentran en las palabras que más importan al usuario: en el §11, los errores de contenido fueron nombres propios y homófonos. Por eso la calidad técnica se mide aparte del WER global.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Tipo de contenido
     - Riesgo específico
     - Medida candidata (PC)
   * - Machine Learning, Deep Learning, Reinforcement Learning, LLM, Transformers
     - Términos ingleses que deben conservarse («fine-tuning», «embedding») o traducirse de forma fija; nombres de modelos y conjuntos de datos
     - Exactitud y consistencia de términos contra un glosario por conferencia (§7.2, «Terminología»)
   * - Ingeniería de software y arquitectura
     - Identificadores, comandos y nombres de bibliotecas que no deben traducirse ni normalizarse
     - Términos protegidos: coincidencia exacta en transcripción y traducción
   * - Matemáticas y fórmulas
     - Fórmulas dictadas («x sub i al cuadrado») frente a notación escrita; símbolos ambiguos al oído
     - Revisión humana de cada fórmula; regla de normalización declarada para números y símbolos
   * - Acrónimos
     - Deletreo frente a lectura («R-L» frente a «RL»), expansión indebida
     - Lista de acrónimos con su forma esperada; errores contados aparte
   * - Terminología especializada y entidades
     - Errores en nombres y cantidades
     - Error por clase de entidad (Earnings-21 etiqueta clases de entidad, §8)
   * - Larga duración
     - Continuidad entre ventanas, alucinación, deriva terminológica
     - Métricas por segmento y por documento; consistencia del término a lo largo del documento
   * - Diferentes acentos
     - Brechas entre hablantes (ACL 60/60: hasta 62,2 puntos de WER), identificación errónea del idioma
     - WER por hablante y su dispersión, no solo el agregado

**Propuesta de corpus técnico propio (PC, ``DEFERRED`` como producción):** no hay un corpus con licencia verificada que reúna conferencia técnica en inglés, transcripción revisada, traducción profesional al español y tiempos (§18.1). Composición candidata: charlas y clases de ML, aprendizaje profundo, refuerzo, LLM, Transformers, ingeniería de software, arquitectura y matemáticas; duraciones de minutos a más de una hora; hablantes nativos y no nativos; grabaciones de laptop y de sala; para cada pieza, transcripción verbatim revisada, traducción técnica escrita y, aparte, traducción para doblaje (§20), glosario con términos protegidos y acrónimos, y alineamiento temporal.

**Condiciones legales para construirlo (PC; la interpretación jurídica es del Responsable):**

1. **Material fuente:** obras con licencia que permita adaptaciones (CC BY o CC BY-SA; CC0), o grabaciones propias, o permiso escrito del titular. Las licencias ND no sirven, porque la transcripción revisada y la traducción son adaptaciones; las NC limitan la cualificación a investigación.
2. **Personas grabadas:** la voz es un dato personal; hace falta el consentimiento del hablante para su uso en evaluación y, si se sintetiza o clona voz, el consentimiento específico ya exigido para la clonación (investigación de inferencia en dispositivo, §2.2).
3. **Referencias producidas:** su autoría y licencia se fijan al encargarlas (traductores y revisores), con la licencia compatible con la del material fuente (SA obliga a la misma).
4. **Conservación:** fuera de Git, con identidad por contenido y atribución; una parte de evaluación nunca se usa para ajustar modelos.
5. **Candidatos a verificar:** ACL 60/60 (técnico, acentos variados, terminología; falta confirmar la licencia del original y crear la referencia en español) y los cursos de MIT OpenCourseWare con licencia por curso (CC BY-NC-SA según la 1.4.1, §8: no comercial).

.. _knowledge-base-research-inference-qualification-analysis-20-calidad-de-traduccion-110:

20. Calidad de traducción (§110)
--------------------------------

Recupera el §7.2 (métodos y fuentes de la 1.4.1) y lo convierte en criterios operativos. Ninguno lleva umbral.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Criterio
     - Definición operativa (PC)
     - Detección
     - Traducción técnica escrita
     - Traducción para doblaje
   * - Significante y significado
     - Se traduce el significado; la forma (orden, registro) puede cambiar si el significado se conserva
     - Humana (MQM: exactitud frente a fluidez)
     - Prioriza el significado exacto
     - Prioriza el significado comunicable en el tiempo disponible
   * - Fidelidad semántica
     - Sin errores de sentido (MQM, *mistranslation*)
     - Humana; métricas neuronales como cribado
     - Máxima
     - Máxima en el contenido técnico; se admite condensar lo redundante
   * - Integridad
     - Todo el contenido fuente tiene correspondencia
     - Alineamiento de segmentos; relación de longitudes anómala
     - Obligatoria
     - Puede condensarse lo redundante, con la condensación declarada
   * - Omisiones y adiciones
     - Contenido perdido o inventado (MQM, *omission* y *addition*)
     - Humana dirigida por el alineamiento
     - Error
     - Omisión de redundancia admitida si la especificación lo dice; adición nunca
   * - Conservación de términos técnicos
     - Los términos protegidos se conservan; los de traducción fijada se traducen según el glosario
     - Automática contra glosario (coincidencia exacta y de ventana, 1-TERm; §7.2)
     - Obligatoria
     - Obligatoria; la pronunciación del término conservado pasa a la voz (§7.1, TTS)
   * - Consistencia
     - Un término se traduce igual en todo el documento
     - Automática (recuento de variantes por término)
     - Obligatoria
     - Obligatoria
   * - Contexto
     - La traducción usa el contexto del documento (referentes, terminología previa)
     - Humana con el documento completo
     - Necesario
     - Necesario, más el visual de la escena o la diapositiva
   * - Nombres propios
     - No se traducen salvo forma establecida; ortografía exacta
     - Automática contra lista; humana
     - Exactos
     - Exactos y pronunciables
   * - Fórmulas
     - La notación y su lectura se conservan; nada se «simplifica»
     - Humana
     - Notación escrita
     - Lectura hablada coherente con la notación en pantalla
   * - Acrónimos
     - Forma esperada por lista; expansión solo si el glosario la fija
     - Automática contra lista
     - Forma escrita
     - Forma hablada (deletreada o leída) según la lista
   * - *Spanglish* innecesario
     - Palabra inglesa conservada cuando existe término español establecido y no está protegida por el glosario
     - Automática (palabras inglesas fuera del glosario) y humana
     - Error de estilo o de terminología
     - Ídem, con mayor peso por la naturalidad oral
   * - Naturalidad
     - El español se lee o se oye como texto original del registro esperado
     - Humana (MQM, fluidez y estilo; o valoración directa)
     - Registro técnico escrito
     - Registro oral y ajuste de duración por segmento (§7.1, doblaje)

**Métricas automáticas y sus límites (OD salvo indicación):**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Métrica
     - Límite documentado
     - Uso candidato (PC)
   * - BLEU
     - «Do not use BLEU» y mala ordenación con diferencias de 1–2 puntos (Kocmi et al. 2021, §7.2)
     - No
   * - chrF
     - La mejor métrica de cadena de Kocmi et al. 2021, pero puesto 20 de 26 frente a MQM en WMT24 (§7.2)
     - Señal barata y reproducible sin modelo
   * - COMET y variantes
     - Poco sensible a discrepancias en números y entidades (Amrhein y Sennrich, ``https://arxiv.org/abs/2202.05148``); puntúa positivo una hipótesis vacía y alto una salida en otro idioma; las versiones del paquete dan puntuaciones distintas; la cuantización QINT8 en CPU desplaza las puntuaciones y debilita la correlación con juicios humanos; no hay forma definida de usar varias referencias (Zouhar et al. 2024, ``https://arxiv.org/abs/2408.15366``)
     - Cribado con versión, modelo y precisión registrados como una Q más; nunca veredicto. La advertencia sobre QINT8 importa para evaluar en el propio equipo
   * - XCOMET, MetricX
     - Entre las mejores frente a MQM en WMT24, con posible sobreajuste a sus dominios (§7.2)
     - Ídem
   * - Estimación de calidad sin referencia
     - Hereda los límites anteriores; sensible a la *translationese* (Zouhar et al. 2024)
     - Priorizar qué revisar cuando no hay referencia
   * - Terminología (exactitud, 1-TERm)
     - La coincidencia exacta se engaña añadiendo los términos (§7.2)
     - Junto a la revisión humana

**Evaluación humana:** MQM (tipología de errores con gravedad contra una especificación, §7.2); **valoración directa** (DA, puntuación continua de cada segmento); y **ESA** (*Error Span Annotation*), que combina la puntuación continua de DA con el marcado de tramos de error por gravedad de MQM y, según sus autores, ofrece anotaciones más rápidas y baratas que MQM al mismo nivel de calidad sin exigir expertos MQM (Kocmi et al. 2024, ``https://arxiv.org/abs/2406.11580``, OD). Para ehangor (PC): MQM con una especificación por propósito para cualificar; ESA o DA como alternativa de menor costo cuando no haya revisores MQM, con la limitación declarada.

**Sin umbrales arbitrarios (PC):** un valor aceptable se fundamenta (1) en una especificación MQM aprobada por propósito, (2) contra una **línea base** medida en el mismo corpus (por ejemplo, la referencia humana revisada o el resultado aceptado de otra Q) y (3) con un número de segmentos que permita distinguir sistemas (Freitag et al. 2021 estiman unas 951 valoraciones por sistema para ordenar de forma fiable, §7.2). Lo fija el Responsable con esa evidencia (D141-07).

.. _knowledge-base-research-inference-qualification-analysis-21-cualificacion-de-rendimiento-111:

21. Cualificación de rendimiento (§111)
---------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Métrica
     - Definición y método (PC; fuente)
     - Por qué no basta sola
   * - Prompt Processing (PP)
     - Tokens de entrada por segundo, con el método de obtención (contador del motor o derivado) (XeBench, regla 3, §4)
     - Depende de la longitud de entrada; una traducción de un capítulo es casi todo PP
   * - Text Generation (TG)
     - Tokens de salida por segundo, con presupuesto declarado (XeBench, regla 7)
     - Es la cifra de chat; no refleja la tarea completa
   * - TTFT
     - Tiempo hasta el primer token, medido en el mismo punto para todos los motores
     - Importa en interacción; poco en lotes
   * - RTF
     - Tiempo de procesamiento / duración del medio, con la carga excluida y aparte (Edge LLM Bench, ``asr-rtf-v1``, §5)
     - Varía con el contenido (silencios, densidad de habla) y la segmentación
   * - Tiempo total de actividad
     - De la orden a la entrega del resultado completo, carga incluida
     - Es la medida que percibe el Usuario en una tarea por lotes
   * - Memoria máxima
     - Con su definición (RSS máximo, PSS, ``phys_footprint``) y método (§7.1); RSS incluye páginas mapeadas del modelo
     - Un pico momentáneo puede no repetirse; uno raro puede provocar la terminación del proceso por el sistema
   * - Memoria residente
     - Memoria mantenida entre tareas con el modelo cargado
     - Determina la co-residencia con otros modelos
   * - Tiempo de carga
     - Con caché de páginas fría y caliente por separado (Edge LLM Bench, ``cold-warm-split``)
     - El §11 solo midió en caliente
   * - Tiempo de liberación
     - Desde la orden de descarga hasta que la memoria vuelve a la línea base (Edge LLM Bench, memoria tras descargar)
     - OGAM serializa la liberación por inestabilidad nativa (agente ``speech``, ``nativeLane``)
   * - Rendimiento sostenido
     - Degradación entre el inicio y el final de una carga continua (XeBench, fase sostenida; ``endurance-chat-30m``)
     - El primer minuto no predice una hora
   * - Consumo energético
     - Energía por tarea o por minuto de medio, con método declarado; aproximada en Android, no fiable en iOS sin hardware externo (§4)
     - No medible en la VM del §11
   * - Presión térmica
     - Estado térmico del sistema muestreado; una ejecución con estrangulamiento se marca y no se descarta (XeBench; Pocket AI Lab marca «throttled» con más del 20 %)
     - Sus umbrales son elecciones de protocolo de cada referencia
   * - Concurrencia
     - Rendimiento y memoria con otras actividades o modelos activos
     - OGAM serializa las operaciones de residencia con una cadena de promesas FIFO (``runExclusive``, hallazgos del agente ``ogam-resources`` de la 1.4.2, OC): la concurrencia efectiva puede ser nula aunque la interfaz admita varias tareas
   * - Recuperación
     - Trabajo perdido y tiempo para reanudar tras interrupción; latencia y estado tras cancelar (Edge LLM Bench, latencia de cancelación)
     - ``whisper-cli`` termina por señal y no reanuda (§11)

**Perfiles por actividad (IN):** una conversación breve depende de TTFT y TG; la traducción de una transcripción de una hora depende de PP, contexto, tiempo total, memoria máxima y rendimiento sostenido; la transcripción larga, de RTF sostenido, segmentación y recuperación. Por eso los tokens por segundo no son criterio único (§111) y los umbrales de chat de Device Rules no se adoptan (QF-02).

.. _knowledge-base-research-inference-qualification-analysis-22-veredictos-y-divergencia-dv-17-112:

22. Veredictos y divergencia DV-17 (§112)
-----------------------------------------

**Se conservan los seis veredictos candidatos del §10** con su contraste con lo vigente (``PASS``/``FAIL``/``REFUSED``, VE1, VE4, VE9). Reglas añadidas (PC):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Situación observada
     - Veredicto
     - No es
   * - Falta el hardware, el sistema o el dispositivo de la Q
     - ``UNVERIFIED``
     - ``INCOMPATIBLE`` (§112)
   * - El modelo cargó y produjo salida, sin criterios o sin corpus representativo
     - ``EXECUTABLE_NOT_QUALIFIED``
     - ``QUALIFIED`` (§112)
   * - Error reproducible del runtime con el formato o la arquitectura, o salida errónea demostrada con un runtime que declara compatibilidad
     - ``INCOMPATIBLE``
     - ``FAILED`` (no se llegó a medir la actividad)
   * - Una métrica medida incumple un criterio aprobado, o la ejecución falla en la Q fijada sin causa de compatibilidad probada
     - ``FAILED``
     - ``INCOMPATIBLE``
   * - Una dimensión relevante del §15.1 es desconocida
     - ``UNVERIFIED`` hasta registrarla
     - Cualquier veredicto favorable
   * - Criterios satisfechos solo bajo condiciones delimitadas (duración, idioma, memoria libre)
     - ``QUALIFIED_WITH_LIMITATIONS``, con las limitaciones como parte de la Q
     - ``QUALIFIED``
   * - La Q se ejecuta con un fallback a otro modelo o runtime (OGAM: Qwen3-ASR → Whisper)
     - El veredicto es de la Q **efectivamente ejecutada**, que debe quedar registrada
     - Un veredicto de la Q solicitada

**DV-17 — cinco usos de «cualificado» (OD):** la divergencia del :ref:`diccionario, §6 <analysis-domain-dictionary-6-coherencia-y-divergencias>` enumera cuatro; la 1.4.2 añade un quinto.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Uso
     - Objeto que califica
     - Autoridad que lo administra
   * - Estado «cualificado» de un concepto
     - Concepto del modelo conceptual
     - :doc:`Modelo conceptual </analysis/domain-model>`, §2.1
   * - ``QUALIFIED`` (y los otros cinco)
     - Unidad de cualificación de inferencia
     - Este documento (candidato); su nombre normativo, SUP-P10 (especificación suplementaria)
   * - ``QUALIFIED`` y ``PARTIALLY_QUALIFIED`` de referencias
     - Aplicabilidad evaluada de una referencia
     - Inventario de referencias; registro de ejecuciones
   * - *device qualification*
     - Comprobación técnica del equipo
     - :doc:`Vocabulario </architecture/design-vocabulary>`, §1.3
   * - Nivel de evidencia «Cualificado» (**nuevo**)
     - Un hallazgo: «satisfacción demostrada de criterios de una actividad»
     - Instrucción 1.4.2, §16 (convención de la ejecución, no autoridad de ehangor)

**Propuesta para distinguirlos sin renombrar autoridades ajenas (PC):**

1. **Calificar siempre por el objeto**, como ya fija A-16: «concepto cualificado», «veredicto de cualificación de inferencia ``QUALIFIED``», «referencia con aplicabilidad evaluada (``QUALIFIED``)», «cualificación del dispositivo», «evidencia de nivel Cualificado». El término sin calificar no se usa fuera del modelo conceptual.
2. **Relación entre el quinto uso y el segundo:** un hallazgo alcanza el nivel de evidencia *Cualificado* **si y solo si** existe un veredicto de cualificación de inferencia ``QUALIFIED`` o ``QUALIFIED_WITH_LIMITATIONS`` para una Q completa (§15.1) con criterios aprobados. Así el nivel no tiene criterio propio y no puede divergir del veredicto.
3. **Los identificadores en inglés son literales** (``QUALIFIED``) y la prosa española los acompaña con su objeto; ningún documento traduce ``QUALIFIED`` por «cualificado» a secas.
4. **No se renombra** ``QUALIFIED`` del inventario ni el estado del modelo conceptual: no los administra este documento. Se propone a sus responsables una nota de remisión (§13, P-08).
5. **Nombre normativo del veredicto:** sigue reservado a quien administre SUP-P10 (DV-17, última columna); este documento solo usa la forma candidata.

**Observación (IN):** el modelo conceptual da A-16 por «resuelta en el diccionario» y el diccionario mantiene DV-17 «abierta». No es contradicción: A-16 es la ambigüedad de redacción, que la regla de calificar resuelve; DV-17 es la divergencia entre autoridades, que sigue abierta hasta que SUP-P10 fije el nombre. Conviene que el diccionario lo diga (P-08).

.. _knowledge-base-research-inference-qualification-analysis-23-aportacion-de-la-campana-asr-de-la-142:

23. Aportación de la campaña ASR de la 1.4.2
--------------------------------------------

La campaña experimental de ASR de la 1.4.2 (§102–§105) es responsabilidad del agente ``speech`` y su autoridad es :doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>` (rama de trabajo ``ws/speech``; el documento no existía aún en la rama de integración en el momento de esta ampliación y se citaba por ruta; **integrado después** en ``4889794`` y enlazado ya con :doc:, QA142-S-10). Este documento no reproduce sus resultados: integra solo lo metodológico.

**Estado de la integración (2026-11-29, hacia las 21:30 UTC):** se integran los hallazgos del agente ``speech`` registrados hasta ese momento: inspección de OGAM, SmolChat y Moonshine, y el arranque de su campaña. Sus resultados experimentales completos no estaban disponibles. Consecuencias metodológicas:

- **Revisión del modelo:** OGAM descarga Whisper desde ``resolve/main`` sin revisión fija ni SHA-256 y valida el archivo solo por un tamaño mínimo (agente ``speech``, ``whisperModels.ts:14-29``, ``whisperModelFiles.ts:18``, OC): con esa adquisición la dimensión *Model* de la Q no es reconstruible (§15.1).
- **Artefactos compuestos:** Qwen3-ASR exige pesos y ``mmproj``, con SHA-256 en un catálogo privado (agente ``speech``, OC/Restringido): ambos son *Model Artifacts* de una misma Q.
- **Fallback:** la sustitución de Qwen3-ASR por el Whisper descargado más pequeño no conserva en el resultado qué modelo se usó (agente ``speech``, ``whisperService.ts:713-740``, OC): de ahí la regla del §22 sobre la Q efectivamente ejecutada.
- **Capacidad frente a ejecución:** el motor de Qwen3-ASR de OGAM limita el contexto a 4 096 tokens sin segmentación ni marcas temporales (agente ``speech``, ``qwenAsrEngine.ts:196-198``, OC; la duración máxima por llamada es inferencia de ese agente): un ejemplo de la dimensión *Capacidad* del §17.
- **Catálogo:** los tamaños de los modelos Whisper de la revisión ``5359861c`` coinciden con los archivos del §11 (agente ``speech``), lo que confirma la identidad de los artefactos del experimento.
- **Reproducción de control:** la campaña repitió tiny.en con el binario y el flujo de la 1.4.1 como control: tres de tres con WER 0,117 idéntico y RSS máximo de 253,9 MiB frente a 253,6 (agente ``speech``, RX). Corrobora la reproducibilidad en este entorno del §16.2 sin que este documento repita el experimento.
- **Condiciones de recursos:** con otros agentes compilando en la misma máquina, el instrumento de la campaña espera reposo y registra el tiempo de CPU ajeno por repetición, y repite las contaminadas (agente ``speech``). Es la dimensión *Resource Conditions* (§15.1) registrada en lugar de supuesta.
- **Corpus en español:** la campaña usa seis enunciados de la partición de prueba de MLS en español (cuatro hablantes, 82,73 s; revisión ``2e83e618`` de la ficha), uno de los corpus de licencia verificada del §18.2; su tamaño tiene los mismos límites de generalización que el del §16.3.
- **Licencia por modalidad:** Moonshine declara MIT salvo los modelos sin *streaming* de idiomas distintos del inglés (incluido el español), bajo una licencia comunitaria no comercial, y su catálogo identifica archivos por tamaño y CRC32C, no por SHA-256 (agente ``speech``, OD/OC): la licencia y la forma de identidad del artefacto dependen del idioma y la modalidad, es decir, de dimensiones de la Q.
- **Sin ejecución por presupuesto:** Qwen3-ASR (1,02 GB) no se descargó por el presupuesto de disco (agente ``speech``): según el §22 su veredicto es ``UNVERIFIED``, no ``INCOMPATIBLE``.

**Integración posterior (coordinación, 1.4.2):** la campaña quedó integrada en :doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>`, §11: 24 combinaciones con tres repeticiones cada una (72 procesos con código 0 y transcripción idéntica por combinación): 23 ``EXECUTABLE_NOT_QUALIFIED`` por la regla del §22 y la línea base de medición, no aplicable (``NOT_APPLICABLE (measurement baseline)`` en ``asr-cpu-comparison.json``; corregido por QA142-S-12, antes «todas ``EXECUTABLE_NOT_QUALIFIED``») mientras D141-07 siga pendiente. Qwen3-ASR se ejecutó después en CPU (§11.8 de ese documento; ``doc/quality/experiments/qwen3-asr-cpu-transcription.json``), también ``EXECUTABLE_NOT_QUALIFIED``, y deja de ser ``UNVERIFIED``. Consecuencias para la unidad Q: decodificar un archivo largo entero es un modo de fallo silencioso (Parakeet en español, Moonshine v1 y Qwen3-ASR por encima de su cota de tokens truncan o repiten sin error), de modo que la continuidad entre segmentos y la cobertura temporal son criterios necesarios y no solo el WER; la segmentación (VAD) forma parte de la *Execution Configuration*. Lo escrito arriba sobre resultados «no disponibles» describe el estado al preparar esta sección.

.. _knowledge-base-research-inference-qualification-analysis-24-elementos-preparados-para-d141-07:

24. Elementos preparados para D141-07
-------------------------------------

D141-07 («¿Qué criterios de aceptación y qué corpus convierten un modelo ``EXECUTABLE_NOT_QUALIFIED`` en cualificado?», :doc:`plan de continuidad </project-management/continuity-plan>`, §14.2) la decide el Responsable y la prepara el agente de decisiones. Recomendaciones metodológicas, **sin umbrales** (PC):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Recomendación
     - Fundamento
   * - Corpus
     - Uno por actividad (§18.1), identificado por contenido; separar un conjunto de desarrollo de uno de evaluación que no se use para ajustar
     - §108; condiciones de FLORES+ (§18.3)
   * - Idiomas
     - Inglés y español por separado en ASR; dirección inglés → español en traducción; variedad del español declarada (``es_419``, ``es_MX``, ``spa_Latn``)
     - Corpus disponibles (§18.2); brecha de identificación del idioma (§16.3)
   * - Contenido técnico
     - Corpus técnico propio con glosario por pieza; mientras no exista, ningún veredicto de traducción técnica pasa de ``EXECUTABLE_NOT_QUALIFIED``
     - §19
   * - Criterios
     - Por actividad y propósito: WER y CER con normalización declarada, error en términos y entidades, MQM por propósito, legibilidad y sincronización de subtítulos, inteligibilidad de voz; aprobados con su fundamento
     - §7, §19, §20
   * - Repeticiones
     - Al menos tres en procesos nuevos, orden aleatorio con semilla, frío y caliente separados; para comparar calidad, más segmentos y no más repeticiones cuando la decodificación sea determinista
     - §9 paso 8; §16.3
   * - Calidad
     - Revisión humana obligatoria en traducción técnica; métricas automáticas como cribado con su versión y precisión registradas
     - §20
   * - Recursos
     - Memoria máxima y residente con su definición, tiempo total, carga y liberación; condiciones de memoria libre y co-residencia registradas
     - §21; §15.1
   * - Configuración
     - Configuración inmutable identificada por contenido; cambiarla crea otra Q
     - §4 (XeBench); §15.1
   * - Restricciones
     - Licencias NC, ND y SA del corpus; consentimiento de voz; ausencia de hardware móvil → ``UNVERIFIED``
     - §18.3; §19
   * - Veredictos
     - Los seis del §10 con las reglas del §22; nombre normativo en SUP-P10
     - §22; DV-17

**Umbrales:** se fijan con la línea base medida en el mismo corpus y la especificación aprobada (§20); los de las referencias (5–12 tok/s, 20 %, 15 %) no se adoptan.
