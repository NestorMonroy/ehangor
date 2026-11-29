.. _knowledge-base-research-voiceblueprintpro-analysis:

=============================
Análisis de VoiceBlueprintPro
=============================

:Responsabilidad: investigar VoiceBlueprintPro como referencia funcional principal de transcripción, traducción, subtítulos, voz, doblaje, organización de trabajos e inferencia local, con la evidencia de cada afirmación, su disposición y la autoridad de ehangor que afecta.
:Estado: análisis estático del 2026-11-29 (instrucción ehangor 1.4.1, Parte V, §23 a §32; evidencia de referencia para la Parte VII, §39 a §43). No se instalaron dependencias, no se compiló ni se ejecutó ninguna parte de VoiceBlueprintPro y no se ejecutó ninguna de sus pruebas: ninguna afirmación de este documento es un resultado de ejecución.
:Fuentes: clon local ``/tmp/VoiceBlueprintPro``; investigaciones previas de ehangor sobre VoiceStudio y VoiceBlueprintPro (:ref:`análisis de requisitos, §16 <requirements-requirements-analysis-16-descubrimiento-260-ia-privacidad-y-modelo-comercial>` y :ref:`§17 <requirements-requirements-analysis-17-consolidacion-270>`; :ref:`interesados y necesidades, §8 <business-stakeholders-and-needs-8-organizacion-en-productos-de-referencia>`; :ref:`modelo conceptual, §2.2 <analysis-domain-model-22-evaluacion-de-los-candidatos-de-la-1-4-0>`).
:Referencia: ``https://github.com/DevTunaSoft/VoiceBlueprintPro``, rama ``main``, commit ``e9a2a637d8710dfa7106c988c50be9525ce6d768`` (2026-11-22). Licencia de la aplicación AGPL-3.0-only (``LICENSE``, ``NOTICE``); los componentes tienen licencias propias (§13). Solo se citan rutas, líneas y símbolos; no se copia código.
:Alcance de la inspección: el clon es completo (89 commits, no superficial) y el árbol tiene 4 699 archivos versionados. Se leyeron los archivos y las líneas que se citan; en el resto solo se buscaron patrones con ``grep``. Una ausencia afirmada aquí significa «no encontrada con la búsqueda indicada en ``e9a2a63``».
:Relación con ehangor: evidencia para UC-33 a UC-40, UC-42 y UC-43, BR-55 y los conceptos candidatos DC-21 a DC-25. No es una decisión, no selecciona tecnología y no modifica ninguna autoridad compartida: las propuestas del §19 quedan pendientes del Responsable.

1. Identidad de la referencia (§23 y §24)
-----------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Valor verificado el 2026-11-29
   * - Nombre e identidad
     - VoiceBlueprintPro, «local-first AI voice production suite» de DevTunaSoft (``README.md``, líneas 1 a 5)
   * - URL de origen
     - ``https://github.com/DevTunaSoft/VoiceBlueprintPro``, leída de ``git remote -v`` del clon (no supuesta)
   * - Ubicación local
     - ``/tmp/VoiceBlueprintPro``; no se modificó. No se creó copia en ``/tmp/ref141``: ``git ls-remote`` muestra ``refs/heads/main`` en el mismo commit que el clon, así que no hacía falta historial más reciente
   * - Rama y commit
     - ``main`` en ``e9a2a637d8710dfa7106c988c50be9525ce6d768`` (2026-11-22 14:45 −0600, «Add recovery and developer handoff documentation»); coincide con la revisión ``e9a2a63`` de las investigaciones previas
   * - Historial
     - 89 commits desde ``3cd75d4`` (2026-11-08, «Initial commit»). ``5b1a648`` (2026-11-09) retira cuenta, nube, patrocinio y colaboradores. Por sus asuntos, los commits posteriores son de marca, de alcance de plataformas (Windows y Android; ``48bfdba`` retira los trabajos de publicación de iOS), de CI y de endurecimiento; ningún asunto anuncia una capacidad de IA nueva (inferencia a partir de los asuntos, no de los diferenciales)
   * - Ramas abiertas
     - Once solicitudes de cambio remotas (PR #1 a #11: Dependabot, versión de OmniVoice en Android, modelos móviles en Windows, validación de exportación de proyectos, supervisor de tareas)
   * - Estado declarado
     - «No official VoiceBlueprintPro release is published yet»; destinos Windows x64 (ARM64 experimental) y Android; macOS, Linux e iOS no mantenidos (``README.md``, aviso inicial). ``DEVELOPMENT_STATUS.md``: empaquetado de Android bloqueado por recursos ausentes, pruebas de CI desalineadas, CI completa no verde
   * - Código, documentación y pruebas
     - Backend Python (``backend/``, FastAPI y SQLite), escritorio Electron (``electron/``), aplicaciones nativas Android (Kotlin) e iOS (Swift) (``mobile/``), puente nativo Rust (``native/desktop-bridge``), paquete ``omnivoice/``; documentación en ``docs/`` (Markdown); 928 archivos de prueba en ``tests/`` y ``backend/tests/``, más pruebas Kotlin y Swift
   * - Profundidad del clon
     - Completo
   * - Investigaciones previas
     - §16.2, §17.3 y §17.4 del análisis de requisitos y el §8 de interesados y necesidades, hechas sobre todo con VoiceStudio ``d9061408c`` y con VoiceBlueprintPro solo por diferencias en ``backend/``
   * - Autoridad donde se preserva
     - Este documento; las propuestas para el inventario de referencias están en el §19

1.1 Atribución histórica: VoiceStudio frente a VoiceBlueprintPro
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

VoiceStudio deja de ser la referencia principal (§23). Los hallazgos de ehangor obtenidos de VoiceStudio conservan su atribución; sus preguntas se repitieron sobre VoiceBlueprintPro:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Hallazgo histórico (atribuido a VoiceStudio)
     - Resultado en VoiceBlueprintPro ``e9a2a63``
   * - ``dub_resume.py``: copia de recuperación de cada segmento terminado bajo ``<job>/.resume/<idioma>/``
     - **Ausente** (búsqueda de ``dub_resume`` sin coincidencias, como ya registraba el §16.2). El render de doblaje prepara la voz en un directorio privado que se borra al salir (``backend/api/routers/dub_generate.py``, ``_render_staging``, líneas 465 a 481): un render interrumpido pierde la voz de esa ejecución (§11.3)
   * - ``POST /dub/validate-srt`` y ``POST /dub/from-srt``
     - **Ausentes** (búsqueda sin coincidencias). Existen ``POST /dub/parse-subtitle-text`` y ``POST /dub/import-srt/{job_id}`` (``backend/api/routers/dub_core.py``, líneas 250 y 292), que reemplazan los segmentos de un job de doblaje existente
   * - ``incremental.py``, ``chunked_tts``, ``sentence_chunker``, ``inference_cancellation``, ``gpu_gateway``, ``subprocess_asr``
     - Presentes; el §17.3 ya estableció su igualdad con versiones de VoiceStudio. Aquí se citan con rutas de VoiceBlueprintPro
   * - ``studio_projects`` con estado editable y glosario por proyecto; ``jobs.project_id`` anulable
     - Presentes (``backend/core/db.py``, líneas 94 a 135); el contenido del estado del proyecto se lee aquí por primera vez en el cliente de VoiceBlueprintPro (§9.2)
   * - ``voice_profiles`` con campos de consentimiento
     - Presentes; aquí se comprueba además dónde se exige el consentimiento (§7.2)
   * - Aplicaciones móviles
     - El §17.3 registró 299 rutas propias, 168 en ``mobile/android`` y 113 en ``mobile/ios``, «con otro contenido» que VoiceStudio. Se investigan aquí por primera vez (§10); nada de ellas se atribuye a VoiceStudio

1.2 Clasificación de la evidencia y disposición
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Cada afirmación lleva una clase del §21 y, entre paréntesis, el grado del :ref:`modelo de evidencia de ehangor, §17.1 <requirements-requirements-analysis-17-consolidacion-270>`:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Código
     - Clase (§21)
     - Grado equivalente
   * - AP
     - Afirmación del proyecto (README, documentos de estado)
     - Capacidad declarada (L1)
   * - OD
     - Observación documental (guías, especificaciones)
     - Capacidad declarada (L1)
   * - OC
     - Observación de código, con ruta y línea
     - Mecanismo identificado (L2) o flujo reconstruido (L3), según se indique
   * - PT
     - Comportamiento cubierto por pruebas existentes, **no ejecutadas**
     - Contrato corroborado (L4) solo en el sentido de que la prueba existe y lo describe
   * - PE / RE
     - Prueba ejecutada / resultado experimental
     - **Ninguno en este documento** (L5 no alcanzado)
   * - IN
     - Inferencia del investigador
     - —
   * - EA / PC
     - Evaluación de aplicabilidad / propuesta candidata
     - —

Las disposiciones son las del §134 (ALREADY_COVERED, EXTENDS_EXISTING, NEW_CANDIDATE, CONFLICT, NOT_APPLICABLE, DEFERRED, UNVERIFIED) y se resumen en el §15.

2. Propósito, actores, actividades y plataformas (§24)
------------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Observación
     - Evidencia
   * - Propósito
     - Estudio de producción de voz local: clonación y diseño de voz, generación, doblaje, transcripción y dictado, narración larga (audiolibros e historias), administración de modelos, trabajos en cola y automatización
     - AP: ``README.md``, «What VoiceBlueprintPro is»; ``MASTER_HANDOFF.md``, «Product»
   * - Actores
     - Usuario de escritorio; cliente móvil emparejado; clientes de automatización (API local, MCP en ``backend/mcp_server.py``); interlocutor de una llamada telefónica (``services/telephony``). No hay cuentas ni roles de usuario (retirados en ``5b1a648``)
     - OC (L2) y AP
   * - Objetivos del usuario
     - Obtener voz en otro idioma conservando al hablante, transcribir, dictar en otras aplicaciones, narrar textos largos
     - AP: ``README.md``, «How to use the app»; ``backend/services/speaker_clone.py``, docstring («same speaker, new language»)
   * - Modalidades de uso
     - Escritorio interactivo; cola por lotes (``backend/api/routers/batch.py``); API local y compatible con OpenAI (``backend/api/routers/openai_compat.py``); servidor en la red local (``backend/services/network_share.py``); móvil en el propio teléfono o contra el equipo emparejado (§10)
     - OC (L2); OD: ``mobile/contract/SPEC.md``, líneas 7 a 11 y 324 a 334
   * - Plataformas
     - Windows x64 y Android como destinos de publicación; ARM64 de Windows experimental; macOS, Linux e iOS con código pero no mantenidos
     - AP: ``README.md``, aviso inicial; ``48bfdba``
   * - Diferencias entre componentes
     - El escritorio guarda el trabajo en SQLite y en ``localStorage`` del renderizador; el doblaje en el teléfono Android guarda un pedido inmutable y un checkpoint atómico por trabajo (§10.2). Son dos modelos de trabajo distintos dentro del mismo producto
     - OC (L3)

2.1 Funcionalidades por grado de corroboración
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Grado
     - Funcionalidades
   * - Implementadas con flujo reconstruido (OC, L3) y pruebas existentes (PT)
     - Ingesta de video o audio local y por URL con yt-dlp; transcripción por fragmentos con diarización; edición de segmentos con revisión de concurrencia; traducción por segmento con motores intercambiables; doblaje por idioma con regeneración incremental; exportación de subtítulos SRT, VTT y ASS por pista; MP4 con varias pistas de audio; transcripción sin job con historial en el cliente; reanudación de narraciones largas por manifiesto
   * - Experimentales o con aviso propio
     - ARM64 de Windows; motores TTS aislados en procesos o entornos propios (por ejemplo ``moss-tts-v15``, ``dots-tts``, ``confucius4-tts``, ``audiocpp``), activados por variables de entorno (``backend/services/tts_backend.py``, líneas 3800 a 3832); ``nemo-parakeet`` sin instalación segura (``backend/services/asr_backend.py``, sugerencia de instalación)
   * - Declaradas sin implementación corroborada
     - Doblaje, clonación y traducción en el teléfono: la especificación existe (OD) y el código Kotlin existe (OC), pero el empaquetado de Android está bloqueado (AP) y el enlace JNI tiene una discrepancia de nombres (IN, §10.3). Reanudación por pasos del doblaje de escritorio: el docstring de ``backend/core/job_store.py`` (líneas 7 y 8) la remite a una «Phase 4.5» que no aparece en ``docs/ROADMAP.md`` actual. «Crash-safe jobs, checkpointing» figura como dirección futura, no como estado («Planned does not mean implemented», ``README.md``, «Our direction»)

3. Cobertura de las perspectivas (§19)
--------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Perspectiva
     - Cobertura en este análisis
   * - Funcional
     - Completa para transcripción, traducción, subtítulos, voz, doblaje, proyectos y trabajos (§4 a §9)
   * - Documental
     - README, documentos de estado y recuperación de la raíz, ``docs/electron-transcriptions.md``, ``docs/electron-projects.md``, ``docs/licensing/model-inventory.md``, ``mobile/contract/SPEC.md``. No se leyó ``CHANGELOG.md`` (458 KB) salvo búsquedas
   * - Estructural
     - Distribución de directorios y responsabilidades (§1 y §2)
   * - Estática
     - Símbolos y flujos citados con ruta y línea
   * - Contractual
     - Esquemas de petición (``backend/schemas/requests.py``), endpoints y eventos SSE de los flujos del §11
   * - Dinámica
     - **No realizada.** El backend necesita PyTorch, transformers y modelos de varios GB (``pyproject.toml``); ejecutar el código de una referencia fuera de un entorno aislado no estaba justificado para responder las preguntas de la Parte V
   * - Persistencia
     - Esquema SQLite completo y almacenamiento del cliente (§9)
   * - Pruebas
     - Inventario de las pruebas que cubren cada flujo; ninguna ejecutada (§12)
   * - Construcción
     - Pines nativos móviles y ``Package.swift`` (§10); no se reconstruyó nada
   * - Operación
     - Instalación por motor y descarga de modelos (§10.1)
   * - Recursos
     - Cola GPU serial, presupuesto de memoria advisorio, aislamiento por proceso (§10.1)
   * - Seguridad
     - Consentimiento de voz, aceptación de licencias, credenciales en el intercambio de proyectos (§7, §9, §13)
   * - Licencias
     - Por componente (§13)
   * - Aplicabilidad
     - §14 a §18

4. Transcripción (§25 y §39)
----------------------------

VoiceBlueprintPro tiene **dos superficies de transcripción con modelos de datos distintos**: la transcripción dentro de un job de doblaje y la transcripción independiente («Transcriptions» y dictado).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Capacidad (§25)
     - ¿La tiene? Cómo
     - Evidencia
   * - Archivos de audio
     - Sí, en las dos superficies. ``POST /transcribe`` recibe audio sin job (``backend/api/routers/capture.py``, líneas 52 a 62); el doblaje admite ``input_type="audio"`` (``dub_core.py``, líneas 816 a 856)
     - OC (L3)
   * - Contenido audiovisual
     - Sí, en el doblaje: se extrae el audio y, si hay separación, se transcribe la voz aislada (``vocals_path``) o, si no, el audio mezclado (``dub_core.py``, líneas 2731 a 2733)
     - OC (L3)
   * - Reconocimiento de idioma
     - Sí: el idioma lo devuelve el motor; la elección del usuario prevalece; si no hay idioma se marca ``source_lang_detection_missing`` en lugar de suponer uno (``dub_core.py``, ``_source_language_state``, líneas 810 a 813)
     - OC (L3)
   * - Selección de modelo
     - Sí: registro de motores ASR ``whisperx``, ``faster-whisper``, ``mlx-whisper``, ``pytorch-whisper``, ``nemo-parakeet``, ``parakeet-mlx``, ``moonshine``, ``funasr``, ``sherpa-onnx-asr``, ``openai-compat-asr`` y, por carga diferida, ``faster-whisper-isolated`` y ``whisper-cpp`` (``backend/services/asr_backend.py``, líneas 2722 a 2777). ``load_active_asr_backend`` degrada al siguiente motor sano si el elegido está roto
     - OC (L2)
   * - Importación de transcripciones existentes
     - Sí, como subtítulos: SRT importado (``dub_core.py``, línea 292) y subtítulos publicados por el sitio obtenidos con yt-dlp (``POST /dub/use-downloaded-captions/{job_id}``, línea 500). No hay importación de texto plano sin tiempos como transcripción
     - OC (L3)
   * - Segmentación
     - Sí: ``segment_transcript`` sobre el resultado del motor y los cortes de escena (``dub_core.py``, línea 2786); la transcripción en flujo trabaja por fragmentos de 30 s configurables (``TRANSCRIBE_CHUNK_S``, línea 1032) salvo motores que exigen el archivo entero (líneas 1810 a 1823)
     - OC (L3)
   * - Marcas temporales
     - Sí, por segmento y por palabra cuando el motor las da (``word_timestamps=True``). En ``POST /transcribe`` un tiempo que el motor no determinó se devuelve como ``None``, no como 0 (``capture.py``, ``_timing``, líneas 32 a 40)
     - OC (L3)
   * - Identificación de hablantes
     - Sí: pyannote si está instalado y su licencia aceptada, si no una heurística por silencios con aviso (``dub_core.py``, líneas 2790 a 2812; docstring de ``dub_transcribe_stream``, líneas 1509 a 1517). Los hablantes son etiquetas ``speaker_id`` en cada segmento, no entidades
     - OC (L3)
   * - Conservación del texto original
     - Sí, por segmento: ``text_original`` se fija al transcribir y ninguna traducción lo sobrescribe (``dub_core.py``, líneas 2829 y 2830; ``dub_generate.py``, líneas 209 a 211)
     - OC (L3)
   * - Refinamiento
     - Sí, opcional y solo en la transcripción independiente: limpieza por LLM local que se guarda aparte como ``refined_text`` sin reemplazar el texto (``capture.py``, líneas 351 a 360; ``docs/electron-transcriptions.md``)
     - OC (L3); OD
   * - Corrección
     - Sí, en el editor de doblaje: ``POST /dub/sync-transcript/{job_id}`` guarda el texto y los tiempos editados mientras no exista doblaje (``dub_core.py``, líneas 565 a 604); al editar un texto se descartan sus tiempos por palabra
     - OC (L3)
   * - Consulta del historial
     - Doblaje: últimas 30 filas de ``dub_history`` (línea 633). Transcripción independiente: ``localStorage`` del renderizador, clave ``omni_transcriptions``, 200 entradas (``electron/src/shared/utils/transcriptionsStore.js``, líneas 7 y 39 a 58)
     - OC (L3)
   * - Búsqueda
     - Solo en el cliente: búsqueda en el historial y ``segment-find`` en el editor. No hay índice en el backend (búsqueda de ``fts5``/``MATCH`` sin coincidencias)
     - OC (L2)
   * - Exportación de texto completo y de segmentos
     - Sí: texto desde el historial (cliente) y ``GET /dub/segments-text/{job_id}`` y ``GET /dub/export-segments/{job_id}`` (``dub_export.py``, líneas 385 y 2150)
     - OC (L2)
   * - Exportación de subtítulos
     - Sí (§6)
     - OC (L3)
   * - Recuperación de trabajos
     - Parcial: si la transcripción ya se confirmó, una reconexión reproduce el resultado guardado en lugar de repetir el ASR (marca ``transcription_complete``, ``dub_core.py``, líneas 1599 a 1625 y 2531). El trabajo parcial **no** se conserva: los fragmentos viven en memoria y el cliente declara la transcripción «request-scoped» y no la relanza tras recargar (``electron/src/renderer/src/features/dub/dub-session.ts``, línea 1010)
     - OC (L3)
   * - Regeneración
     - Global: una nueva transcripción reemplaza los segmentos del job. ``reanalyze_speakers`` vuelve a etiquetar hablantes sin repetir el ASR ni tocar texto y tiempos editados (docstring, líneas 1505 a 1507). No hay transcripción selectiva de segmentos
     - OC (L3)

**Qué conserva cada resultado y cómo se relaciona con el original.**

- *Transcripción de doblaje:* es un campo del job de doblaje (``segments``, ``full_transcript``, ``source_lang``) dentro de ``dub_history.job_data`` (§9.1); la relación con el medio es de contención (el job contiene la copia del medio y su resumen SHA-256 del audio extraído). No tiene identidad propia ni historial de versiones: una nueva pasada, una importación SRT o una corrección **reemplazan** la lista y solo incrementan contadores (§9.4). OC (L3).
- *Transcripción independiente:* entrada de ``localStorage`` con ``id``, ``text``, ``language``, ``duration_s``, ``segments``, ``timestamp`` y, si los hay, ``speakers`` y ``refined_text``. **No guarda ninguna referencia al archivo de origen** (``transcriptionsStore.js``, líneas 42 a 53). OC (L3).
- *Marcas temporales opcionales:* la superficie independiente admite segmentos sin tiempos y «muestra la mitad del intervalo que se conoce» (``capture.py``, líneas 32 a 40); el doblaje rechaza en el borrador segmentos sin ``start < end`` (``electron/src/renderer/src/features/dub/dub-draft.ts``, líneas 26 a 38). Es decir: la transcripción como texto no exige tiempos; los subtítulos y el doblaje sí. OC (L3).

5. Traducción (§26, §40 y §41)
------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto (§26)
     - Observación
     - Evidencia
   * - Motores
     - Argos y NLLB-200 sin conexión; Google (web gratuita), DeepL, Microsoft, Google Cloud, Amazon y MyMemory en línea; LLM compatible con OpenAI (``backend/services/translation_engines.py``, ``REGISTRY``, líneas 52 a 136)
     - OC (L2)
   * - Modelos especializados y LLM
     - NLLB-200 (``facebook/nllb``, licencia no comercial según ``docs/licensing/model-inventory.md``); cualquier LLM configurado por el usuario (OpenAI, OpenRouter, Ollama, LM Studio...)
     - OC (L2); OD
   * - Local frente a remoto
     - Ambas; el proveedor por omisión del endpoint es ``google`` (variable ``TRANSLATE_PROVIDER``, ``dub_translate.py``, línea 461). Las claves se leen del entorno
     - OC (L3)
   * - Idiomas de origen y destino
     - El origen es obligatorio: sin él la petición se rechaza con ``source_language_required`` (``dub_translate.py``, líneas 474 a 478); destino por segmento posible (``TranslateSegment.target_lang``)
     - OC (L3)
   * - Segmentación lingüística
     - Se traduce por segmento de la transcripción; NLLB agrupa filas por idioma de destino y reintenta una a una si falla un lote (líneas 576 a 620)
     - OC (L3)
   * - Contexto, glosarios y criterios terminológicos
     - Glosario manual por proyecto (``glossary_terms``, ``backend/api/routers/glossary.py``) y, con LLM, glosario automático: una pasada sobre toda la transcripción extrae tema y términos, que se fusionan con el manual (el manual prevalece) y se inyectan en cada segmento; se guarda en ``job["translation_context"][destino]`` (``backend/services/translation_quality.py``, líneas 1 a 24; ``dub_translate.py``, líneas 389 a 425). Los motores de MT no usan glosario
     - OC (L3)
   * - Refinamiento
     - Con LLM: «reflect» (crítica y reescritura por segmento) y calidades ``cinematic``, ``autofit`` y ``agent``. Un fallo del refinamiento conserva la traducción directa
     - OC (L3)
   * - Traducciones alternativas
     - No como alternativas de un mismo segmento e idioma. Se conservan los campos de diagnóstico ``translate_literal`` y ``translate_critique`` en el cliente (``dub-session.ts``, líneas 89 y 90)
     - OC (L2)
   * - Importación de traducciones externas
     - Sí, en el cliente: pegar o leer un archivo y alinearlo con los segmentos (``electron/src/renderer/src/features/dub/paste-translation.tsx``)
     - OC (L2)
   * - Edición
     - Sí, en el editor del cliente, con deshacer y rehacer en memoria (``dub-session.ts``, líneas 455 a 467)
     - OC (L3)
   * - Conservación de revisiones
     - **No.** No hay historial de versiones de una traducción; el deshacer se pierde al recargar y se vacía al recibir una nueva transcripción
     - OC (L3)
   * - Exportación
     - Por pista generada: SRT, VTT o ASS con el texto de ese idioma (§6)
     - OC (L3)
   * - Traducción para lectura frente a doblaje
     - Un solo texto por idioma y segmento sirve para las dos. La adaptación al doblaje se expresa como **anotaciones y sugerencias**, no como otra traducción: veredicto de duración ``fits``/``tight``/``impossible`` antes de sintetizar (``backend/services/duration_planner.py``) y, opcionalmente, ``plan.suggested_text`` condensado que el usuario aplica a mano y nunca se aplica solo (``schemas/requests.py``, líneas 183 a 189; ``dub_translate.py``, ``_apply_condense_pass``, línea 1119)
     - OC (L3)
   * - Restricciones temporales
     - Sí: ``slot_seconds``, ``start`` y ``end`` por segmento alimentan la predicción de duración y el ajuste ``autofit``/``agent`` (``schemas/requests.py``, líneas 149 a 157; ``POST /dub/agent-fit``, ``dub_translate.py``, línea 1405)
     - OC (L3)
   * - Evaluación de fidelidad
     - No hay métrica de fidelidad semántica (búsqueda de ``bleu``, ``comet`` y ``chrf`` sin coincidencias). Hay una medida de **inteligibilidad** posterior al doblaje: se transcribe la voz generada y se compara con el texto pedido; la diferencia marca la línea para revisión sin sobrescribir la traducción (``backend/services/dub_qc.py``, docstring). Existe una suite de evaluación de naturalidad ``tests/evals/suites/dub_translation_naturalness.yaml`` (no leída en detalle)
     - OC (L2)

**¿Se conservan varias traducciones de una misma transcripción sin repetir el ASR?** Sí, pero **en el estado del editor del cliente y por pista generada en el servidor, no como resultados con identidad**:

- El endpoint ``POST /dub/translate`` no guarda traducciones en el servidor (solo el contexto del glosario automático). Las traducciones viven en el segmento del cliente como ``translations: Record<idioma, texto>`` con ``translate_errors`` por idioma (``dub-session.ts``, líneas 59 a 108); se guardan en el borrador ``voiceblueprint.dub.session.v1`` de ``localStorage`` (``dub-draft.ts``, línea 5) y, al guardar un proyecto, en ``studio_projects.state_json.dubSegments`` (``electron/src/renderer/src/features/projects/project-format.ts``, líneas 71 a 124). OC (L3).
- En el servidor, cada doblaje generado deja el texto de su idioma en ``job["segments_i18n"][idioma]``; ``job["segments"]`` guarda solo el último idioma generado con ``text_original`` intacto (``dub_generate.py``, ``_sync_job_segments``, líneas 175 a 243). Una traducción que no se dobló no queda en el servidor. OC (L3); PT: ``tests/test_dub_per_lang_subtitles.py``, ``tests/test_dub_cleanup_preserves_translations.py``.
- En Android, el checkpoint del doblaje en el teléfono guarda ``translations`` por idioma de destino en cada segmento y, al editar el texto de origen, descarta solo las traducciones que dependían del texto cambiado (``mobile/android/core/local/src/main/kotlin/com/devtunasoft/voiceblueprint/mobile/local/PhoneDub.kt``, líneas 19, 118 y 201). OC (L3); PT: ``PhoneDubTest.kt``, ``oneEditedTranslationReusesAllOtherSegmentsAndLanguageOutputs`` (línea 194).

6. Subtítulos (§27)
-------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto (§27)
     - Observación
     - Evidencia
   * - Origen
     - Tres: los segmentos de la transcripción, un SRT importado y los subtítulos publicados por el sitio (yt-dlp, VTT)
     - OC (L3)
   * - Relación con transcripción y traducción
     - Los subtítulos no son un resultado propio: se **generan al exportar** a partir de los segmentos del job y, con ``?lang=``, del texto de esa pista (``dub_export.py``, ``dub_export_srt``, líneas 1999 a 2046)
     - OC (L3)
   * - Identidad de segmentos
     - Identificador estable por segmento (``id``) que la generación y la exportación usan para casar texto, metadatos y caché de voz; los segmentos antiguos sin ``id`` usan el índice
     - OC (L3)
   * - Marcas temporales y sincronización
     - Tiempos originales o, si la pista se generó con ``smart_fit`` o ``stretch_video``, tiempos de la línea temporal ajustada (``backend/services/fitted_subtitles.py``)
     - OC (L3); PT: ``tests/test_fitted_subtitles.py``
   * - Importación
     - SRT tolerante a desviaciones de formato, con recuento de entradas descartadas o retemporizadas (``backend/services/srt_parser.py``, líneas 1 a 19 y ``parse_srt``, línea 94); el hablante se rellena con ``"Speaker 1"``. VTT de yt-dlp (``backend/services/dub_pipeline.py``, ``parse_vtt_segments``, línea 1398)
     - OC (L3); PT: ``tests/test_srt_parser.py``
   * - Exportación y formatos
     - SRT, VTT y ASS (karaoke por palabra) por pista (``dub_export.py``, líneas 1999, 2050 y 2106)
     - OC (L3)
   * - Edición
     - En el editor (texto y tiempos); el marcado de un subtítulo importado se reutiliza solo mientras el texto siga siendo el importado (``cue_source_id``, ``srt_parser.py``, ``vouch_cue_source``, línea 341)
     - OC (L3)
   * - Bilingües
     - Sí: ``dual=1`` pone la traducción sobre el original en cursiva
     - OC (L3)
   * - Seleccionables (pista de subtítulos en el contenedor)
     - **No observado**: la exportación MP4 mezcla pistas de audio, pero no se encontró ninguna pista de subtítulos (búsqueda de ``-c:s`` y ``mov_text`` sin coincidencias en ``dub_export.py``); los subtítulos se entregan como archivos aparte o incorporados
     - OC (L2)
   * - Incorporados a la imagen
     - Sí (SRT o ASS quemados con re-codificación, ``dub_export.py``, líneas 452 a 512 y 866 a 871); no se combinan con ``stretch_video``
     - OC (L3)
   * - Sin marcas temporales fiables
     - No se inventan: en la transcripción independiente un tiempo desconocido es ``None``; el doblaje exige tiempos válidos. La división para lectura (17 caracteres por segundo) se aplica solo al exportar, no al transcribir (comentario de ``dub_core.py``, líneas 2823 a 2827). La procedencia de los tiempos (reconocidos, importados, ajustados) **no se registra** como atributo del segmento
     - OC (L3)

7. Generación de voz (§28)
--------------------------

7.1 Motores, configuración y regeneración
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto (§28)
     - Observación
     - Evidencia
   * - TTS y motores
     - Registro ``omnivoice``, ``cosyvoice``, ``kittentts``, ``mlx-audio``, ``voxcpm2``, ``moss-tts-nano``, ``gpt-sovits``, ``sherpa-onnx`` y, por carga diferida, ``indextts2``, ``moss-tts-v15``, ``dots-tts``, ``omnivoice-subprocess``, ``pockettts``, ``confucius4-tts``, ``audiocpp``, ``audiocpp-dots``, ``cosyvoice-gguf`` (``backend/services/tts_backend.py``, líneas 3800 a 3904)
     - OC (L2)
   * - Voces
     - ``voice_profiles`` con ``kind`` ``clone`` o ``design``, referencia de audio y texto, instrucción, idioma, semilla, receta de diseño (``backend/core/db.py``, líneas 41 a 65)
     - OC (L2)
   * - Pronunciación
     - Diccionario por idioma aplicado como sustitución de texto antes de sintetizar (``pronunciation_entries``, ``db.py``, líneas 171 a 185)
     - OC (L2)
   * - Velocidad, pausas, dirección
     - ``speed``, ``direction`` e ``instruct`` por segmento en el doblaje; ``ssml_lite`` y ``expression`` en la generación (no leídos en detalle)
     - OC (L2)
   * - Generación por segmentos
     - Texto largo dividido por frases y unido con fundido corto (``backend/services/chunked_tts.py``, adaptado de voicebox, MIT); en el doblaje, una síntesis por segmento
     - OC (L2)
   * - Regeneración selectiva
     - Sí: huella por segmento de ``text``, ``target_lang``, ``profile_id``, ``instruct``, ``speed``, ``direction`` y ``effect_preset`` (``backend/services/incremental.py``, línea 23); solo se sintetizan los segmentos cuya huella cambió (``plan_incremental``, línea 152). Las huellas se guardan por idioma (``seg_hashes_by_lang``)
     - OC (L3); PT: ``tests/test_redub_incremental.py``
   * - Normalización y exportación
     - Sonoridad (``backend/services/loudness.py``), WAV y MP3 por pista, «stems» (``dub_export.py``, líneas 1894, 2188 y 2279)
     - OC (L2)
   * - Voice cloning y voice design
     - Ambos; el doblaje **extrae automáticamente** una referencia por hablante de la voz separada para clonarlo en el otro idioma (``speaker_clone.py``; extracción dentro de la transcripción, ``dub_core.py``, líneas 2383 a 2517)
     - OC (L3)

7.2 Consentimiento, derechos y licencias de voz
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- Registro: ``POST /profiles/{id}/consent`` guarda texto y grabación de consentimiento y marca ``verified_own_voice``; ``POST /profiles/{id}/attestation`` guarda la base ``own_voice`` o ``speaker_permission`` (``backend/api/routers/profiles.py``, líneas 1242 a 1330). OC (L3); PT: ``tests/test_profile_consent.py``.
- Exigencia: el consentimiento solo **condiciona** las llamadas telefónicas salientes, que admiten una voz propia verificada o una voz diseñada (``backend/services/telephony/calls.py``, línea 488). La búsqueda de ``consent`` en ``generation.py``, ``dub_generate.py`` y ``speaker_clone.py`` no da coincidencias: **la clonación en la generación y en el doblaje no comprueba un consentimiento registrado**. OC (L2); la conclusión sobre la ausencia es IN a partir de la búsqueda.
- El intercambio de proyectos elimina los campos de consentimiento y verificación y no los instala al importar (``backend/services/project_bundle.py``, ``_SECRET_KEYS``, línea 33; docstring, líneas 1 a 7). OC (L2).
- En Android, crear un doblaje en el teléfono exige ``consent`` verdadero y guarda ``consentAt`` en el pedido (``PhoneDub.kt``, líneas 16, 43 y 59). OC (L3); PT: ``noConsentNoSpeechAndMalformedCheckpointsFailClosed`` (línea 107).
- Licencias de modelos: un modelo cuya categoría no es comercial no se usa hasta que el usuario acepta sus términos; la aceptación queda ligada a la huella de los términos y una licencia desconocida falla cerrada (``backend/services/model_acceptance.py``, docstring). El propio proyecto declara que no es una barrera de seguridad ni una autorización legal. OC (L2); AP.

**Evaluación (EA):** en ehangor la clonación de voz está fuera del dominio (Visión, disposición desde ``7dc9842``; UC-37 y UC-43). La extracción automática de la voz de los hablantes del original, que es la promesa central del doblaje de VoiceBlueprintPro, no se adapta (§16). Sí son pertinentes, como condición de cualquier generación, la aceptación de licencias ligada a la huella de los términos y el registro de consentimiento con base declarada.

8. Doblaje (§29)
----------------

8.1 Flujo real
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Etapa
     - Carácter
     - Entrada y salida
     - Evidencia
   * - Ingesta (subida o URL con yt-dlp)
     - Obligatoria
     - Medio → ``original.<ext>`` en el directorio del job; job de doblaje en memoria y en ``dub_history``
     - OC (L3): ``dub_core.py``, líneas 816 a 1029; ``dub_pipeline.py``, ``ingest_pipeline``, línea 1456
   * - Extracción de audio y resumen
     - Obligatoria
     - Audio extraído; SHA-256 del audio (``dub_pipeline.py``, línea 1638)
     - OC (L3)
   * - Reutilización por contenido
     - Alternativa automática
     - Si otro job tiene el mismo resumen y sus «stems» de alta calidad, se copian voz aislada, fondo, cortes de escena y miniatura; **la transcripción no se reutiliza** (``find_cached_job``, líneas 325 a 371; el job nuevo arranca con ``segments: None``)
     - OC (L3)
   * - Separación de voz y fondo (Demucs)
     - Opcional; su fallo es un aviso y se transcribe el audio mezclado
     - ``vocals.wav``, ``no_vocals.wav``
     - OC (L3): ``dub_pipeline.py``, líneas 1718 a 1760
   * - Cortes de escena y miniatura
     - Opcionales; se omiten en trabajos solo de audio
     - ``scene_cuts``, ``thumb.jpg``
     - OC (L3)
   * - Transcripción y hablantes
     - Obligatoria, salvo que se importe SRT o se usen los subtítulos del sitio (alternativas)
     - Segmentos con ``speaker_id``, referencias de voz por hablante y por segmento
     - OC (L3): §11.1
   * - Revisión del guion
     - Opcional (punto de control de interfaz ``asr`` → ``translate`` → ``done``, ``checkpoint-banner.tsx``; no es un checkpoint de procesamiento)
     - Segmentos editados en el cliente
     - OC (L2)
   * - Traducción
     - Obligatoria salvo traducción pegada (alternativa)
     - Texto por idioma en el cliente
     - OC (L3): §11.2
   * - Planificación de duración y condensación
     - Opcional
     - Veredictos y sugerencias, sin cambiar el texto
     - OC (L3)
   * - Síntesis por segmento
     - Obligatoria
     - WAV por segmento, preparados en un directorio privado
     - OC (L3): §11.3
   * - Ajuste temporal
     - Alternativas: ``concise``, ``smart_fit``, ``stretch_video``, ``strict_slot``
     - Plan de ajuste por idioma
     - OC (L2): ``backend/services/fit_planner.py``, ``video_retime.py``
   * - Mezcla con el fondo
     - Opcional («preserve background»)
     - Pista doblada por idioma
     - OC (L2): ``dub_background.py``, ``dub_mix.py``
   * - Control de calidad por segunda transcripción
     - Opcional, posterior
     - Desviación por segmento (``qc_drift``, ``qc_flagged``)
     - OC (L2): ``POST /dub/qc/{job_id}``, ``dub_export.py``, línea 1660
   * - Exportación
     - Obligatoria para obtener un archivo
     - MP4 con pista original (``language=und``) y una por idioma, subtítulos, WAV, MP3, «stems»
     - OC (L3): ``dub_export.py``, líneas 1025 a 1060
   * - Música y sonido ambiental por separado
     - Inexistente como etapa propia: el fondo es un solo «stem» ``no_vocals``
     - —
     - OC (L2)
   * - Guion adaptado como producto distinto de la traducción
     - Inexistente (§5)
     - —
     - OC (L3)

8.2 Uso independiente de los resultados intermedios
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Transcripción:** utilizable sin doblar: el original puede exportarse con subtítulos sin ninguna pista generada (``dub_export.py``, líneas 719 a 723; ``POST /dub/sync-transcript``), y la superficie independiente no crea job. OC (L3).
- **Traducción:** utilizable en el cliente (subtítulos tras generar una pista; texto copiado o exportado del editor); en el servidor solo persiste cuando se generó la pista de ese idioma (§5). OC (L3).
- **Voz aislada y fondo:** exportables como «stems» y reutilizados por otros jobs con el mismo contenido. OC (L3).
- **Voz por segmento:** vista previa por segmento (``GET /dub/preview/{job_id}/{segment_index}``) y exportación por segmentos. OC (L2).
- **Pista doblada:** WAV o MP3 sin video. OC (L2).

9. Organización, trabajos y persistencia (§30)
----------------------------------------------

9.1 Esquemas de almacenamiento reales
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Almacén
     - Contenido y relaciones
     - Evidencia
   * - SQLite ``jobs`` y ``job_events``
     - ``id``, ``type``, ``project_id`` anulable sin clave foránea, ``status``, tiempos, ``error``, ``meta_json``; eventos SSE por job con secuencia, como máximo 500 por job. **No guardan el trabajo**, solo metadatos para reconectar y listar
     - OC (L3): ``backend/core/db.py``, líneas 122 a 146; ``backend/core/job_store.py``, líneas 1 a 19
   * - SQLite ``dub_history``
     - Una fila por job de doblaje con ``job_data`` (el job entero en JSON: rutas, ``segments``, ``segments_i18n``, ``dubbed_tracks``, planes de ajuste, huellas, contexto de traducción), ``content_hash``, ``tracks``
     - OC (L3): ``db.py``, líneas 82 a 93; ``dub_pipeline.py``, ``_persist_job``, líneas 659 a 688
   * - SQLite ``studio_projects``
     - ``name``, ``video_path``, ``audio_path``, ``duration``, ``state_json`` libre: instantánea del editor con ``dubJobId``, ``dubSegments`` (con sus traducciones), idiomas, opciones de traducción, exportación y ajuste
     - OC (L3): ``db.py``, líneas 94 a 103; ``backend/api/routers/projects.py``; ``project-format.ts``, líneas 71 a 124
   * - SQLite ``glossary_terms``
     - Términos ``source``/``target`` por ``project_id`` (sin clave foránea), con marca ``auto``
     - OC (L2): ``db.py``, líneas 111 a 120
   * - SQLite ``generation_history``, ``export_history``
     - Tomas generadas (con ``starred``) referidas a un perfil de voz; exportaciones con destino
     - OC (L2)
   * - SQLite ``remote_workers``, ``remote_tasks``, ``remote_task_attempts``, ``cloud_sync_*``
     - Tablas heredadas sin código que las use (búsqueda de ``remote_task`` y ``cloud_sync``: solo ``db.py`` y migraciones ``0010``, ``0011``, ``0014``, ``0015``); comentario «Legacy tables kept for existing installs» (línea 219). Contienen el único modelo explícito de **intentos** (``attempt_number``, ``lease_expires_at``, ``idempotency_key``, ``max_attempts``)
     - OC (L2); IN: residuo de la función retirada en ``5b1a648``
   * - Memoria del proceso
     - ``_dub_jobs`` (caché de jobs de doblaje), ``TaskManager.active_tasks``, ``JobQueue`` GPU serial, cola de lotes
     - OC (L3): ``dub_pipeline.py``, línea 128; ``backend/core/tasks.py``; ``backend/core/job_queue.py``; ``batch.py``, líneas 1 a 9
   * - ``localStorage`` e IndexedDB del renderizador
     - Historial de transcripciones (200), borrador del doblaje, historias y audiolibros
     - OC (L3): ``transcriptionsStore.js``; ``dub-draft.ts``; ``docs/electron-projects.md``
   * - Archivos
     - Directorio por job de doblaje con medio, audio, «stems», referencias por pasada (``refs/<run>/``), WAV por segmento y pistas; ``resume.json`` de narraciones largas
     - OC (L3)

9.2 Conceptos de trabajo
~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Concepto (§30)
     - Representación en VoiceBlueprintPro
     - Evidencia
   * - Project
     - ``studio_projects``: instantánea guardada del editor que **referencia** un job de doblaje por ``state.dubJobId``. Borrar el proyecto no borra el medio ni el audio generado (``docs/electron-projects.md``). El proyecto no es el trabajo: el mismo job puede quedar sin proyecto y ``jobs.project_id`` es anulable
     - OC (L3); OD
   * - Job
     - Tres sentidos: (a) el **job de doblaje** (``job_id`` de ocho caracteres de un UUID, ``dub_core.py``, línea 837), que es en la práctica el espacio de trabajo de un medio y contiene transcripción, traducciones generadas y pistas; (b) la **tarea** de ``TaskManager`` con identidad propia (``prep_<job_id>``, ``dub_<job_id>_<segundos>``, ``dub_core.py``, línea 945; ``dub_generate.py``, línea 1877) espejada en ``jobs``; (c) el **job de lote**. La transcripción en flujo **no es una tarea** ni aparece en ``jobs``
     - OC (L3)
   * - Execution
     - No hay concepto propio. Cada render es una tarea nueva con su ``task_id``; nada registra dispositivo, motor ni versión de la ejecución
     - OC (L3)
   * - Attempt
     - No en el código vivo. El reintento de un lote reutiliza el mismo ``job_id`` y borra su salida (``batch.py``, líneas 928 a 996); solo las tablas heredadas tienen ``remote_task_attempts``
     - OC (L3)
   * - Result
     - Las pistas ``dubbed_tracks[idioma]`` (ruta, idioma, duración, estrategia, segmentos de origen) y los archivos exportados; no hay entidad de resultado con identidad, propietario ni procedencia
     - OC (L3): ``dub_generate.py``, líneas 1806 a 1813
   * - Workflow
     - No hay motor de flujos: el doblaje es una secuencia fija conducida por el cliente; la tubería móvil también es fija (``PhoneDub.run``)
     - OC (L3)
   * - Estados
     - Persistidos ``pending``, ``running``, ``done``, ``failed``, ``cancelled`` (``job_store.py``); en memoria ``queued`` en lugar de ``pending`` (``job_queue.py``, líneas 27 a 32): dos vocabularios para lo mismo. El cliente añade fases de interfaz y ``recovery`` (``preparing``, ``generating``, ``transcribing``; ``dub-session.ts``, línea 150)
     - OC (L3)
   * - Cancelación
     - Cooperativa por bandera: la tarea comprueba ``is_cancelled`` entre segmentos; un evento ``done`` ya confirmado no se convierte en cancelado (``tasks.py``, líneas 149 a 158); ``POST /dub/abort/{job_id}`` mata los procesos registrados del job y marca ``aborted`` (``dub_core.py``, líneas 607 a 631). IN: ``abort`` llama ``cancel_task(job_id)``, pero las tareas se registran como ``prep_<job_id>`` o ``dub_<job_id>_<segundos>``, así que esa llamada no encontraría ninguna tarea; la parada efectiva depende de matar procesos y de la marca. Solo los motores en proceso aislado pueden terminarse antes de que vuelva la llamada nativa (``backend/services/inference_cancellation.py``)
     - OC (L3); IN
   * - Reintentos
     - Manuales; ningún reintento automático de una operación de IA. La descarga con yt-dlp reintenta errores transitorios (``_YT_DOWNLOAD_RETRIES``, ``dub_pipeline.py``, línea 1021)
     - OC (L2)
   * - Recuperación
     - Al arrancar, todo job ``pending`` o ``running`` pasa a ``failed`` con el mensaje «Re-run from the task's project» (``job_store.py``, líneas 170 a 188; llamado en ``backend/main.py``, línea 1064). El job de doblaje se rehidrata desde ``dub_history`` (``get_job``, líneas 382 a 402). Narraciones largas: manifiesto durable ``resume.json`` (``backend/services/longform_resume.py``)
     - OC (L3); PT: ``tests/test_job_store.py``, ``test_sweep_orphans_flips_running_to_failed``
   * - Identidad
     - Del job de doblaje (``job_id``) y de la tarea, distintas; del contenido, SHA-256 del audio extraído (no del archivo original); del segmento, ``id`` estable
     - OC (L3)
   * - Procedencia
     - Implícita: una pista guarda idioma, estrategia y tiempos de origen; no guarda modelo, versión, motor, parámetros completos ni la transcripción o traducción de la que deriva. La huella del segmento sirve para invalidar la caché, no como procedencia
     - OC (L3)
   * - Revisiones
     - Contadores de concurrencia, no historial: ``segments_rev`` (reemplazos de la fuente) y ``segments_write_rev`` (cualquier reemplazo). Una transcripción que termina después de una importación o de un doblaje publicado se descarta en lugar de sobrescribirlos (``dub_pipeline.py``, líneas 411 a 467; ``dub_core.py``, líneas 2520 a 2540)
     - OC (L3); PT: ``tests/test_dub_source_revision.py``
   * - Reutilización
     - Por contenido (stems), por huella de segmento (voz), por manifiesto de capítulos (narración larga) y por reproducción del resultado de una transcripción confirmada. Un borrado del usuario deja una marca temporal que impide que una operación en curso vuelva a escribir el job (``_withdrawn_jobs``, líneas 137 a 167)
     - OC (L3)
   * - Historial frente a propiedad
     - Borrar una entrada del historial conserva el directorio si otro job apunta a él (``job_dir_referenced_by_others``, líneas 273 a 309)
     - OC (L3)

10. Inferencia y ejecución nativa (§31)
---------------------------------------

10.1 Escritorio
~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Capacidad (§31)
     - Observación
     - Evidencia
   * - Runtimes nativos y bibliotecas C/C++
     - PyTorch y transformers en proceso; CTranslate2 (faster-whisper, WhisperX, Argos); whisper.cpp como binario externo; audio.cpp y omnivoice.cpp (GGML) como servidores o binarios; ONNX (sherpa-onnx, KittenTTS)
     - OC (L2)
   * - Catálogo de modelos y descarga
     - Catálogo con estado de la caché de Hugging Face (``backend/services/model_catalogue.py``); revisiones inmutables por SHA de commit en lugar de ramas (``backend/services/hf_revisions.py``); descarga segmentada opcional por rangos, reanudable y verificada, con la cabecera de autorización solo hacia los hosts de Hugging Face (``backend/services/segmented_download.py``)
     - OC (L2)
   * - Selección de dispositivo
     - Sonda de capacidades del equipo que nunca falla (``backend/core/device_caps.py``) y resolución determinista de dónde correrá cada motor, sin respaldo silencioso (``backend/services/engine_routing.py``)
     - OC (L2)
   * - Administración de recursos
     - Cola GPU serial de concurrencia 1 (``job_queue.py``, línea 208); un único pool vigilado (``backend/services/gpu_gateway.py``); aviso de memoria libre no bloqueante (``backend/services/memory_budget.py``); motores en proceso aislado que se pueden matar (``backend/services/subprocess_asr.py``)
     - OC (L2)
   * - Ejecución en otro equipo
     - El backend puede escuchar en la red local con PIN (``network_share.py``); los clientes móviles lo usan como «My computer» (§10.2). La infraestructura de trabajadores remotos quedó solo como tablas sin código
     - OC (L2)
   * - Segmentación, checkpoints y regeneración selectiva
     - Segmentación por fragmentos en el ASR; ningún checkpoint del doblaje en escritorio; regeneración selectiva por huella (§7.1)
     - OC (L3)

10.2 Móvil (específico de VoiceBlueprintPro)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Capacidad
     - Observación
     - Evidencia
   * - Aplicaciones
     - Nativas Android (Kotlin/Compose, API mínima 29) e iOS (Swift/SwiftUI, iOS 17) que implementan un mismo contrato; «Phone first»: con los modelos descargados todo funciona sin equipo; emparejar añade los motores del equipo
     - OD: ``mobile/contract/SPEC.md``, líneas 1 a 11 y 182
   * - Runtimes, uno por capacidad
     - sherpa-onnx ``v1.13.8`` (TTS con voces predefinidas, dictado, transcripción); omnivoice.cpp ``886fc079838ca7400cb2b42b36e2a65aa1daabe8`` (clonación); llama.cpp ``b11716`` (traducción)
     - OD: ``SPEC.md``, líneas 199 a 215; OC: ``mobile/native/pins.json`` con SHA-256 de los artefactos
   * - Interfaz de plataforma
     - ``LocalEngine``: ``synthesize``, ``clone``, ``design``, ``transcribe``, ``transcribeSegments``, ``streamTranscribe``, ``translate``, cancelables y con progreso
     - OC (L2): ``mobile/android/core/local/src/main/kotlin/com/devtunasoft/voiceblueprint/mobile/local/LocalEngine.kt``, líneas 18 a 29
   * - JNI y C API
     - Android: ``NativeBridge`` carga ``vs_omni`` y ``vs_llama`` (``LocalEngine.kt``, líneas 37 a 44); el lado C++ está en ``mobile/native/android/omni.cpp``, ``llama.cpp`` y ``mp3.c``, con cancelación y progreso por retrollamada (``control.h``)
     - OC (L2); discrepancia en §10.3
   * - XCFrameworks
     - El de llama.cpp se descarga con suma de comprobación (``pins.json``); el paquete ``mobile/ios/VoiceBlueprintKit/Package.swift`` solo declara los objetivos ``VSLame``, ``VSNative`` y ``VoiceBlueprintKit``, sin sherpa ni llama: la integración de iOS no se localizó en este análisis
     - OC (L2); UNVERIFIED
   * - Catálogo de modelos
     - ``mobile/contract/models.json`` generado desde un origen con repositorio, revisión fija, archivos con tamaño y SHA-256, capacidad, idiomas, RAM recomendada y licencia con huella de términos
     - OD: ``SPEC.md``, líneas 217 a 270
   * - Descarga bajo demanda
     - Solo cuando el usuario la inicia; rangos paralelos acotados, reanudación tras interrupción, verificación antes de «Ready», Wi-Fi por omisión, reintentos con espera exponencial
     - OD: ``SPEC.md``, líneas 275 a 310
   * - Ajuste al dispositivo
     - ``min_ram_gb`` es una recomendación con aviso, no una barrera
     - OD: ``SPEC.md``, líneas 316 a 322
   * - Dónde se ejecuta cada tarea
     - «Run on: This phone / My computer», recordado por tarea
     - OD: ``SPEC.md``, líneas 324 a 334
   * - Checkpoints y regeneración selectiva (Android)
     - Doblaje en el teléfono con pedido inmutable ``request.json`` (identidades de modelo como SHA-256 de su entrada de catálogo, resumen del origen, ``consentAt``) y ``checkpoint.json`` atómico: avance del ASR por fotogramas (``nextFrame``), segmentos con traducciones por idioma, renders con SHA-256 y huella, salidas. El ASR reanuda desde el último fragmento guardado; un cambio de modelo o la retirada de una licencia bloquea incluso el trabajo en caché
     - OC (L3): ``PhoneDub.kt``, líneas 16 a 24, 31 a 64, 139 y 166 a 177; PT: ``PhoneDubTest.kt``, líneas 49 a 302 (``cancelledCloneResumesWithoutRetranslatingCompletedText``, ``changedModelOrWithdrawnLicenceBlocksEvenCachedWork``, ``cancelledRegenerationRetainsPublishedOutputsAndResumesOnlyTheChangedCue``)

10.3 Discrepancia del enlace JNI
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Los símbolos exportados se llaman ``Java_com_voiceblueprint_mobile_local_NativeBridge_*`` (``mobile/native/android/omni.cpp``, líneas 5, 6 y 23; ``llama.cpp``, líneas 6 y 7), mientras que la clase Kotlin es ``com.devtunasoft.voiceblueprint.mobile.local.NativeBridge`` (``LocalEngine.kt``, líneas 1 y 37). No hay ``RegisterNatives`` (búsqueda sin coincidencias). La discrepancia existe desde ``3cd75d4``. **Inferencia:** por la regla de nombres de JNI, el enlace estático no resolvería esas funciones y la clonación y la traducción en el teléfono fallarían al llamarlas; no se compiló ni se ejecutó. Junto con el bloqueo declarado del empaquetado de Android, la inferencia en el teléfono queda **UNVERIFIED**. El valor para ehangor está en el modelo de pedido y checkpoint, no en el binario.

**Ampliado en la 1.4.2 (2026-11-29, sin cambio de disposición).** *Disposición anterior:* UNVERIFIED para la inferencia en el teléfono. *Evidencia nueva (Inspeccionado en* ``e9a2a637``\ *):* la misma divergencia afecta a ``NativeMp3Bridge``, la exportación MP3 en el teléfono: la clase es ``internal object NativeMp3Bridge`` en ``com.devtunasoft.voiceblueprint.mobile.local`` (``mobile/android/core/local/.../PhoneAudioExport.kt``, línea 10) y los símbolos son ``Java_com_voiceblueprint_mobile_local_NativeMp3Bridge_*`` (``mobile/native/android/mp3.c``, líneas 5, 14, 21 y 24). Se descartaron las vías que harían resolver los símbolos: ``git grep`` de ``RegisterNatives`` y ``JNI_OnLoad`` sin resultados, ningún archivo con ``package com.voiceblueprint.mobile`` y ``mobile/native/android/CMakeLists.txt`` sin alias de enlace ni ``--defsym``. *Fundamento:* contraste con la integración JNI coherente de SmolChat (:doc:`análisis de SmolChat-Android, §17 </knowledge-base/research/smolchat-android-analysis>`). *Impacto:* también la exportación de audio en el teléfono, no solo la clonación y la traducción, depende de un enlace que la inspección no puede confirmar. *Nueva disposición:* **UNVERIFIED** se mantiene (no hay binarios ni ejecución, y la resolución de ART por nombre corto o con firma usa en ambos casos el paquete Java: inferencia); el hallazgo se amplía (EXTENDS_EXISTING del §10.3).

11. Flujos reconstruidos (§20)
------------------------------

11.1 Transcribir (doblaje, en flujo)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Observación (OC, L3)
   * - Punto de entrada
     - ``GET /dub/transcribe-stream/{job_id}?num_speakers=&per_segment_refs=&reanalyze_speakers=`` (``dub_core.py``, línea 1491); variante síncrona heredada ``POST /dub/transcribe/{job_id}`` (línea 2675)
   * - Contratos
     - Precondición: job de doblaje ingerido (``audio_path`` o ``vocals_path``); modelo ASR instalado, si no, evento ``error`` tipado con ``asr_model_missing`` y oferta de descarga; licencia del modelo de diarización aceptada. Eventos SSE ``start``, ``segments``, ``warning``, ``final``, ``done``, ``error``, ``aborted``
   * - Transformaciones
     - Audio → fragmentos de 30 s → segmentos con palabras → deduplicación de bordes → diarización y nueva división por hablante → alineación al inicio del habla → referencias de voz por hablante y por segmento (``refs/<run>/``) → ``text_original`` y ``full_transcript``
   * - Estados
     - En el job: ``transcription_complete``; en el cliente: fase ``transcribing`` y ``recovery='transcribing'`` si falla
   * - Persistencia
     - Confirmación atómica bajo ``_dub_jobs_lock`` solo si ``segments_revision`` no cambió desde el inicio; si cambió, se descarta el resultado y se devuelven los segmentos vigentes (líneas 2520 a 2540)
   * - Errores
     - Fallo del motor → intento con la tubería PyTorch precargada solo si existe; si no, error explicativo; tiempo máximo por fragmento y por archivo; un ASR nativo colgado queda contabilizado para que un reintento no se solape (``run_transcribe_guarded``)
   * - Cancelación
     - ``job["aborted"]`` comprobado entre fragmentos; procesos del job terminados por ``/dub/abort``
   * - Recuperación
     - Reproducción del resultado confirmado; sin conservación de fragmentos parciales
   * - Pruebas (no ejecutadas)
     - ``tests/test_dub_transcribe.py``, ``tests/test_dub_source_revision.py``, ``backend/tests/test_asr_transcribe_timeout.py``, ``backend/tests/test_transcribe_diarization.py``
   * - Demostrado
     - Flujo reconstruido; comportamiento no verificado por ejecución

11.2 Traducir
~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Observación (OC, L3)
   * - Punto de entrada
     - ``POST /dub/translate`` (``dub_translate.py``, línea 458); revisión de líneas renderizadas que no caben, ``POST /dub/agent-fit`` (línea 1405)
   * - Contratos
     - ``TranslateRequest``: segmentos con ``id``, ``text``, ``target_lang``, ``direction``, ``slot_seconds``, ``start``, ``end``; ``target_lang``, ``provider``, ``source_lang``, ``job_id``, ``quality``, ``glossary``, ``dialect``, ``translation_instructions``, ``auto_glossary``, ``reflect``, ``condense`` (``backend/schemas/requests.py``, líneas 140 a 196). Respuesta: filas por segmento con ``text``, ``error``, ``plan``, ``rate_ratio``, ``quality_used``, ``dialect_applied``
   * - Transformaciones
     - Texto de origen → traducción directa por motor → (LLM) glosario automático y reflexión → ajuste de duración → veredictos de plan y sugerencia condensada
   * - Estados
     - Ninguno en el servidor; en el cliente, ``translations`` y ``translate_errors`` por idioma
   * - Persistencia
     - Solo ``translation_context`` en el job; el resto en el cliente (§5)
   * - Errores
     - Motor desconocido → 400; origen desconocido → 400 ``source_language_required``; par no admitido por NLLB → 400 ``unsupported_translation_language``; error de un segmento → fila con ``error`` sin hundir al resto; refinamiento que falla → traducción directa
   * - Cancelación
     - Plazo común para la fase LLM; las tareas pendientes se abandonan al vencer (``_apply_condense_pass``)
   * - Pruebas (no ejecutadas)
     - ``tests/test_dub_translate.py``, ``tests/test_dub_translation_quality.py``, ``tests/test_glossary_scrub.py``
   * - Demostrado
     - Flujo reconstruido; sin ejecución

11.3 Doblar (generar una pista)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Observación (OC, L3)
   * - Punto de entrada
     - ``POST /dub/generate/{job_id}`` (``dub_generate.py``, línea 484), que encola la tarea ``dub_<job_id>_<segundos>`` (líneas 1877 y 1878) y devuelve ``task_id``; progreso por ``GET /tasks/stream/{task_id}`` (``dub_export.py``, línea 266)
   * - Contratos
     - Segmentos con texto traducido, voz, instrucción, velocidad, dirección; idioma; estrategia de ajuste; ``regen_only`` para la regeneración incremental; ``voice_match`` ``per_line`` o ``consistent``
   * - Transformaciones
     - Por segmento: resolución de la referencia de voz → síntesis → WAV preparado → ensamblado con la estrategia de ajuste → mezcla con fondo → pista
   * - Estados
     - Tarea ``pending`` → ``running`` → ``done``/``failed``/``cancelled`` (``tasks.py``)
   * - Persistencia
     - Publicación atómica, solo si nada canceló ni sustituyó el render: pista, ``dubbed_tracks[idioma]``, segmentos sincronizados, ``segments_i18n``, planes de ajuste y huellas por idioma, ``_save_job`` (líneas 1792 a 1863)
   * - Errores
     - Evento ``error`` con causa estructurada (``core/failure.py``); publicación bloqueada si los segmentos de origen cambiaron (``source_segments_revision``)
   * - Cancelación
     - Bandera comprobada en cada segmento (líneas 852 y 1391); la publicación previa queda intacta
   * - Recuperación
     - Ninguna para un render interrumpido: el directorio preparado se borra en ``finally`` (líneas 465 a 481). Lo que sobrevive es la caché de segmentos de renders **publicados**, que la regeneración incremental reutiliza por huella
   * - Pruebas (no ejecutadas)
     - ``tests/test_redub_incremental.py``, ``tests/test_dub_subtitles_309.py``, ``tests/test_dub_per_lang_subtitles.py``
   * - Demostrado
     - Flujo reconstruido; sin ejecución

11.4 Recuperar un trabajo
~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Situación
     - Comportamiento observado
     - Evidencia
   * - El backend se reinicia con tareas activas
     - Las filas ``pending``/``running`` pasan a ``failed`` con un mensaje que pide relanzar desde el proyecto; la cola en memoria arranca vacía
     - OC (L3): ``job_store.py``, líneas 170 a 188; ``main.py``, línea 1064; ``batch.py``, líneas 6 a 9
   * - El cliente pierde el flujo SSE
     - Reconexión con ``after_seq`` y reproducción de eventos guardados; el cliente mantiene ``recovery`` hasta un evento terminal o una cancelación confirmada
     - OC (L3): ``job_store.py``, ``events_since``; ``dub-session.ts``, líneas 974 a 982
   * - La transcripción terminó pero el cliente no recibió el final
     - Reproducción del resultado confirmado sin repetir el ASR
     - OC (L3): ``dub_core.py``, líneas 1599 a 1625
   * - La transcripción se interrumpió
     - Se repite entera tras un «Retry» explícito; nunca se relanza sola
     - OC (L3): ``dub-session.ts``, líneas 1002 a 1016
   * - Un render se interrumpió
     - Se pierde la voz preparada de esa ejecución; la siguiente regenera lo que no tenga huella publicada
     - OC (L3)
   * - Narración larga interrumpida
     - ``GET /audiobook/jobs`` lista las reanudables por su ``resume.json``; ``POST /audiobook/resume/{job_id}`` reanuda con el plan guardado y los capítulos en caché por contenido
     - OC (L2): ``longform_resume.py``, líneas 1 a 13; PT: ``tests/test_longform_resume.py``
   * - Doblaje en el teléfono interrumpido
     - Reanuda desde ``checkpoint.json``: ASR desde ``nextFrame``, traducciones y renders verificados por SHA-256
     - OC (L3): ``PhoneDub.kt``, líneas 139 a 251; PT: ``PhoneDubTest.kt``

12. Pruebas y comportamiento demostrado (§32)
---------------------------------------------

- Hay pruebas que describen cada flujo del §11 (rutas citadas en cada tabla). **Ninguna se ejecutó**; su existencia corrobora el contrato que describen, no que hoy pasen.
- El propio proyecto declara una instantánea de verificación parcial (``DEVELOPMENT_STATUS.md``: ``test_project_bundle.py`` 34 aprobadas, ``test_mobile_contract.py`` con 3 fallos) y que la CI completa no está en verde. AP.
- Los resultados de ejecución que el README menciona (ejecuciones de empaquetado y de CI del 2026-11-07) son afirmaciones del proyecto con enlaces a GitHub Actions; no se consultaron.
- **Dinámica:** no se ejecutó nada (§3). Un experimento proporcionado futuro podría correr, en un entorno aislado y sin modelos, las pruebas puras ``tests/test_srt_parser.py``, ``tests/test_redub_incremental.py`` (parte de huellas) y ``tests/test_job_store.py``; se deja como investigación pendiente (§20).

13. Licencias por componente (§106 y §107)
------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Componente
     - Licencia observada
     - Evidencia
   * - Aplicación (backend, Electron, móvil)
     - AGPL-3.0-only; ``pyproject.toml`` menciona además una licencia comercial ofrecida por el autor
     - AP: ``LICENSE``, ``NOTICE``, ``package.json``, ``pyproject.toml``, líneas 11 a 14
   * - Porciones derivadas
     - «Derived from an earlier open-source project licensed under AGPL-3.0», que conservan sus avisos (``NOTICE``); el §17.3 del análisis de requisitos muestra la coincidencia con VoiceStudio sin extraer conclusiones de procedencia
     - AP; OD
   * - Paquete ``omnivoice/``
     - Apache-2.0 (código del autor original)
     - AP: ``NOTICE``
   * - Pesos de modelos
     - Por modelo: 70 registros en ``docs/licensing/model-license-data.json`` con categoría ``commercial`` (48), ``unknown`` (11), ``noncommercial`` (6), ``conditions`` (5). El inventario declara que ningún registro tiene el uso comercial revisado y aprobado, y que OmniVoice, OmniVoice-GGUF, NLLB y Llama-OuteTTS son no comerciales
     - OD: ``docs/licensing/model-inventory.md``; cuenta propia sobre el JSON
   * - Runtimes móviles
     - sherpa-onnx (licencia no registrada en ``pins.json``), omnivoice.cpp MIT, llama.cpp MIT
     - OC: ``mobile/native/pins.json``
   * - Adaptaciones de terceros
     - ``chunked_tts.py`` de voicebox (MIT); ``sentence_chunker.py`` de Patter (MIT); ``fit_planner.py`` declarado como reimplementación sin consultar código GPL
     - OC: docstrings
   * - Biblioteca LAME en iOS
     - Código fuente incluido en ``VoiceBlueprintKit/Sources/VSNative/Lame`` con su ``COPYING`` (LGPL según el proyecto LAME; no verificado en el archivo)
     - OC (L2); UNVERIFIED la licencia exacta
   * - Voces de referencia y resultados
     - Sin licencia propia: dependen del consentimiento (§7.2) y de la licencia del modelo (campos ``commercial_outputs`` y ``voice_rights`` del registro)
     - OD

**Condiciones para ehangor (EA):** la AGPL no impide investigar ni describir comportamiento y contratos (§107). Incorporar código exigiría cumplir la AGPL; durante esta instrucción no se copia código (§108). Las adaptaciones MIT citadas tienen origen propio (voicebox, Patter) que se puede investigar directamente. Los pesos tienen condiciones distintas del código: NLLB y OmniVoice son no comerciales aunque su runtime sea libre, como ya recoge R-37.

14. Productos de información que conserva y sus relaciones (§32 y §42)
----------------------------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Candidato de ehangor (§42)
     - En VoiceBlueprintPro
     - Clasificación observada
   * - Source Media
     - ``original.<ext>`` en el directorio del job; MP4 compatible con el navegador si hizo falta convertirlo
     - Atributo (ruta) del job de doblaje
   * - Source Audio
     - ``audio_path`` (16 kHz para ASR) y ``audio_hq.wav``; su SHA-256 identifica el contenido
     - Representación derivada; base de la reutilización
   * - Original Transcript
     - ``segments`` con ``text_original`` del job; entrada del historial del cliente
     - Atributo del job; sin identidad propia
   * - Reviewed Transcript
     - Los mismos ``segments`` tras ``sync-transcript``; ``refined_text`` en la superficie independiente
     - Reemplazo en el mismo atributo; el refinado sí se guarda aparte del bruto
   * - Translation
     - ``translations[idioma]`` del segmento en el cliente; ``segments_i18n[idioma]`` en el servidor tras doblar
     - Atributo por idioma; sin identidad ni revisión
   * - Technical Translation
     - Traducción con glosario manual o automático e instrucciones libres
     - No es un producto distinto: parámetros de la misma traducción
   * - Subtitle Track
     - Generada al exportar
     - Representación, no resultado guardado
   * - Dub Script
     - No existe; la adaptación es anotación (``plan``, ``suggested_text``)
     - Inexistente
   * - Generated Speech
     - WAV por segmento y idioma en caché, con huella
     - Resultado intermedio con identidad por huella
   * - Dubbed Audio Track
     - ``dubbed_tracks[idioma]``
     - Resultado
   * - Multilingual Media
     - MP4 exportado con pista original y pistas por idioma
     - Resultado de exportación, registrado en ``export_history``
   * - Summary, Glossary, Study Notes, Semantic Index
     - Solo el glosario (por proyecto y automático por idioma); no hay resúmenes de contenido, notas ni índice semántico (búsqueda sin coincidencias de un servicio de resumen de contenido; ``call_sessions.summary`` es de llamadas)
     - Glosario como dato de traducción; el resto inexistente

**Relaciones efectivas:** proyecto → (referencia) job de doblaje → (contiene) medio, audio, segmentos con texto original, traducciones por idioma, pistas por idioma → (exporta) archivos. Una pista no referencia explícitamente la traducción ni la transcripción de la que derivó: comparte con ellas los ``id`` de segmento y el job que las contiene.

15. Hallazgos y disposición (§134)
----------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Hallazgo
     - Clase
     - Disposición
     - Autoridad de ehangor afectada
   * - VBP-01
     - La transcripción es útil sin doblaje y sin marcas temporales: la superficie independiente admite tiempos desconocidos; los subtítulos y el doblaje sí los exigen
     - OC (L3)
     - EXTENDS_EXISTING
     - UC-33 (A8, Exportar), UC-34 (A3, Texto sin marcas de tiempo), UC-36; NEED-05
   * - VBP-02
     - La transcripción independiente no guarda referencia al medio de origen; la del doblaje no tiene identidad propia ni historial
     - OC (L3)
     - ALREADY_COVERED (ehangor ya exige procedencia de resultados: BR-55, DC-10, DC-11); sirve de contraejemplo
     - BR-55; DC-10, DC-11; UC-33 paso 6
   * - VBP-03
     - Varias traducciones por idioma de una misma transcripción sin repetir el ASR, conservadas por segmento en el cliente y por pista en el servidor, sin identidad ni revisión
     - OC (L3); PT
     - EXTENDS_EXISTING
     - UC-34 (A1, Varios idiomas; A7, Corregir); BR-55 (4)
   * - VBP-04
     - Editar el texto de origen invalida solo las traducciones y renders que dependían de él (Android) y solo los segmentos cuya huella cambió (escritorio)
     - OC (L3); PT
     - ALREADY_COVERED
     - UC-38 (A1, A3); UC-37 (A4); BR-55 (4)
   * - VBP-05
     - La adaptación al doblaje se expresa como veredicto de duración y sugerencia condensada aplicada a mano, no como una segunda traducción
     - OC (L3)
     - NEW_CANDIDATE (producto «guion adaptado» frente a anotación; decisión conceptual pendiente)
     - UC-34, UC-38; §41 de la instrucción; concepto Translation
   * - VBP-06
     - Glosario por proyecto y glosario automático por idioma inyectado en el LLM, con prevalencia del manual
     - OC (L3)
     - NEW_CANDIDATE (terminología técnica, §40)
     - UC-34; UC-42 (glosario del proyecto); NEED-05
   * - VBP-07
     - No hay evaluación de fidelidad semántica; solo inteligibilidad del doblaje por segunda transcripción, que mide y no sobrescribe
     - OC (L2)
     - EXTENDS_EXISTING (la medida de inteligibilidad); DEFERRED (fidelidad: otra referencia)
     - R-38; UC-38; metodología de cualificación (Parte XVIII)
   * - VBP-08
     - Revisión por contadores de concurrencia: una transcripción tardía no sobrescribe una importación o un doblaje publicados
     - OC (L3); PT
     - NEW_CANDIDATE (regla de no sobrescritura entre escritores concurrentes de un mismo producto)
     - BR-55; DC-23 Borrador; UC-33, UC-34, UC-36
   * - VBP-09
     - Tres sentidos de «job» (doblaje como espacio de trabajo, tarea de ejecución, lote) y la transcripción fuera de toda tarea
     - OC (L3)
     - CONFLICT con el uso de Job en ehangor solo si se tomara como modelo; se registra como contraejemplo de A-07
     - DC-08 Job; DC-21 Ejecución; A-07; DV-03
   * - VBP-10
     - Proyecto como instantánea del editor que referencia un job; borrar el proyecto conserva medios y resultados
     - OC (L3); OD
     - ALREADY_COVERED
     - UC-42 (A1); DC-22; IN-07
   * - VBP-11
     - Sin Execution ni Attempt en el código vivo; el reintento reutiliza la identidad y borra la salida; las únicas tablas de intentos son residuo sin código
     - OC (L3)
     - ALREADY_COVERED (ehangor ya distingue ejecución y define intento como propiedad del job); sirve de contraejemplo para DC-21
     - DC-21; BR-15; BR-55 (2)
   * - VBP-12
     - Recuperación al arrancar por barrido a ``failed`` y relanzamiento manual; sin reanudación por pasos del doblaje en escritorio
     - OC (L3); PT
     - ALREADY_COVERED (UC-33 A5, UC-37 A3, UC-38 A6 piden más)
     - NEED-02; C05; UC-38 (A6)
   * - VBP-13
     - Doblaje en el teléfono con pedido inmutable (pines de modelo por SHA-256, resumen del origen, consentimiento) y checkpoint atómico por etapa y segmento, con pruebas de reanudación
     - OC (L3); PT
     - EXTENDS_EXISTING
     - DC-21, DC-25; BR-55 (1, 2, 4); UC-33 (A5), UC-37 (A3), UC-38 (A6); NEED-02
   * - VBP-14
     - Reutilización por contenido limitada a «stems»: el mismo audio vuelve a transcribirse en un job nuevo
     - OC (L3)
     - ALREADY_COVERED (UC-33 A1 y BR-55 (4) ya proponen reutilizar la transcripción)
     - UC-33 (A1); BR-55 (4)
   * - VBP-15
     - Hablante como etiqueta del segmento con una referencia de voz por hablante; no hay entidad Speaker
     - OC (L3)
     - EXTENDS_EXISTING (confirma el contraejemplo «el hablante de una transcripción no es una voz»)
     - DC-24 Voz; UC-33 (A4); UC-43
   * - VBP-16
     - Clonación automática de los hablantes del original sin consentimiento registrado; el consentimiento solo se exige en telefonía y en el doblaje del teléfono
     - OC (L2); IN
     - NOT_APPLICABLE (clonación fuera del dominio)
     - Visión (exclusión ``7dc9842``); UC-37, UC-43
   * - VBP-17
     - Aceptación de licencia por modelo ligada a la huella de los términos, que falla cerrada y se puede retirar
     - OC (L2); OD
     - EXTENDS_EXISTING
     - UC-39; R-37
   * - VBP-18
     - Revisiones inmutables por SHA de commit para los repositorios de modelos y descarga segmentada verificada
     - OC (L2); OD
     - EXTENDS_EXISTING
     - UC-39; Parte XV (descarga bajo demanda)
   * - VBP-19
     - Una interfaz de inferencia por plataforma con un runtime por capacidad y «Run on: This phone / My computer»
     - OD; OC (L2)
     - DEFERRED (selección de runtimes y modalidades: Partes XIII y XIV)
     - NEED-08; C09; UC-39
   * - VBP-20
     - Inferencia en el teléfono no corroborada: empaquetado bloqueado y discrepancia de nombres JNI
     - AP; IN
     - UNVERIFIED
     - Ninguna autoridad; condición de uso de VBP-19
   * - VBP-21
     - MP4 multipista con idioma por pista y pista por omisión; subtítulos solo como archivos o incorporados
     - OC (L3)
     - EXTENDS_EXISTING
     - UC-38 (A7); C19 (reproducción multilingüe); §43 y §44 de la instrucción
   * - VBP-22
     - Los tiempos de subtítulos siguen el ajuste aplicado a cada pista; su procedencia no se registra
     - OC (L3)
     - EXTENDS_EXISTING
     - UC-36 (A4); §27 de la instrucción
   * - VBP-23
     - Recursos: cola GPU serial, aviso de memoria no bloqueante, aislamiento por proceso para poder cancelar
     - OC (L2)
     - ALREADY_COVERED (§17.5 del análisis de requisitos, atribuido a VoiceStudio, coincide)
     - C09; §17.5
   * - VBP-24
     - Sin resúmenes, notas, capítulos ni índice semántico
     - OC (L2)
     - NOT_APPLICABLE como referencia (otra referencia necesaria)
     - UC-35; §42
   * - VBP-25
     - Historial frente a propiedad: borrar del historial conserva un directorio al que apunta otro job; una marca impide que un trabajo en curso resucite lo borrado
     - OC (L3)
     - ALREADY_COVERED (§8 de interesados y necesidades, escenario «Historial frente a propiedad»)
     - UC-25; BR-31; NEED-04

16. Qué no se adapta y por qué
------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento de VoiceBlueprintPro
     - Motivo
   * - Clonación de voz de los hablantes del original y de referencias del usuario
     - Fuera del dominio de ehangor por la Visión; además, en VoiceBlueprintPro no está condicionada a consentimiento en la generación ni en el doblaje de escritorio
   * - Job de doblaje como contenedor JSON de todo el trabajo de un medio
     - Mezcla en un solo registro el contenido, los productos y su ejecución; impide identidad, revisión y procedencia por producto (BR-55) y confunde job con espacio de trabajo
   * - Traducciones y borradores guardados solo en el cliente
     - Rompen la reutilización entre dispositivos y la persistencia que pide NEED-02; un proyecto de ehangor no depende de la interfaz que lo editó (NEED-10)
   * - Dos vocabularios de estado (``queued``/``pending``) y tareas no listadas
     - Inconsistencia que ehangor evita con un ciclo de vida único del job
   * - Recuperación por barrido a ``failed`` y relanzamiento manual
     - Inferior a lo que UC-33 A5, UC-37 A3 y UC-38 A6 ya proponen
   * - Reintento que borra la salida anterior y reutiliza la identidad
     - Pierde el historial de intentos y los resultados parciales
   * - Tablas heredadas sin código (trabajadores remotos, sincronización en la nube)
     - Residuo de funciones retiradas; no son evidencia de comportamiento
   * - Telefonía, MCP, galería comunitaria, marca de agua, personas
     - Sin necesidad de ehangor identificada
   * - Soporte de plataformas declarado (Windows y Android) y CI de GitHub Actions
     - Decisiones del proyecto de referencia; ehangor tiene las suyas
   * - Proveedor de traducción en línea por omisión (``google``)
     - Contrario a no depender de servicios innecesarios (NEED-07) y a avisar antes de enviar texto fuera (UC-34 A5)

17. Conceptos del dominio a reconsiderar
----------------------------------------

Propuestas candidatas (PC) para el :ref:`modelo conceptual <analysis-domain-model>`; ninguna se aplica aquí.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Concepto
     - Evidencia de VoiceBlueprintPro
     - Pregunta para el modelo de ehangor
   * - Transcript
     - Dos superficies; texto bruto y refinado separados; tiempos opcionales; sin identidad ni procedencia en ninguna
     - ¿Transcripción como especialización de Resultado derivado (DC-11) con tiempos opcionales y procedencia obligatoria (importada, generada, revisada)?
   * - Translation
     - Varias por idioma sobre la misma transcripción; adaptación a doblaje como anotación
     - ¿Una traducción por (transcripción, idioma, propósito) con revisiones, y el guion adaptado como especialización o como anotación?
   * - Segment
     - ``id`` estable compartido por transcripción, traducciones, voz y subtítulos; huella de generación por segmento
     - ¿Segmento como parte con identidad estable dentro de un resultado, clave de la regeneración selectiva y de la alineación entre productos?
   * - Speaker
     - Etiqueta por segmento con referencia de voz asociada
     - ¿Hablante como atributo del segmento, distinto de Voz (DC-24), como ya dice su contraejemplo?
   * - Voice
     - ``voice_profiles`` con consentimiento, base declarada, receta de diseño
     - ¿Atributos de licencia y consentimiento de una voz aunque la clonación siga fuera del dominio?
   * - Project
     - Instantánea del editor que referencia un job
     - Confirma DC-22 como contexto que referencia y no contiene; añade el glosario como dato del proyecto
   * - Job / Execution / Attempt
     - Sin ejecución ni intento en el escritorio; pedido inmutable más checkpoint en Android
     - ¿Separar el pedido inmutable (especificación, BR-55 (1)) del avance recuperable (ejecución, DC-21) siguiendo el patrón del teléfono?
   * - Result / Revision / Provenance
     - Pistas sin procedencia; revisiones como contadores de concurrencia
     - ¿Revisión como versión conservada de un producto editable, distinta del contador de concurrencia, y procedencia con modelo, versión y entradas?

18. Necesidades y casos de uso afectados
----------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Autoridad
     - Efecto de la evidencia (PC; sin modificar la autoridad)
   * - :ref:`UC-33 <requirements-use-cases-uc-33-transcribe-media>`
     - Respalda A3 (detección registrada o ausencia explícita), A4 (hablantes con aviso si se usa heurística), A6 (corrección que descarta tiempos por palabra), A8 (exportación); muestra que A5 (reanudar) no está resuelto en escritorio y sí en el teléfono; añade «transcripción sin tiempos» y «texto refinado guardado aparte»
   * - :ref:`UC-34 <requirements-use-cases-uc-34-translate-transcript>`
     - Respalda A1, A4 (fila por segmento con error propio), A5 (proveedor remoto), A6 (traducción pegada); A7 (revisiones) no tiene equivalente; añade glosario, propósito de la traducción y veredicto de duración
   * - UC-35 (resumir)
     - Sin evidencia en VoiceBlueprintPro (VBP-24)
   * - :ref:`UC-36 <requirements-use-cases-uc-36-generate-subtitles>`
     - Respalda A1, A2, A5 (SRT, VTT, ASS) y A6 (incorporar); añade bilingües y tiempos que siguen el ajuste; las pistas seleccionables en el contenedor no tienen evidencia aquí
   * - :ref:`UC-37 <requirements-use-cases-uc-37-generate-speech>`
     - Respalda A1 (pronunciación, velocidad) y A4 (regenerar por huella); A3 y A5 parcialmente (cancelación cooperativa sin reanudación)
   * - :ref:`UC-38 <requirements-use-cases-uc-38-dub-media>`
     - Respalda A1, A3, A5, A7 y la composición sin diseñador de flujos; A6 solo en el teléfono; A2 (pistas del usuario) sin evidencia
   * - :ref:`UC-39 <requirements-use-cases-uc-39-manage-inference-models>`
     - Respalda revisión fija, verificación por SHA-256, aceptación de licencia ligada a términos, descarga reanudable y recomendación de RAM no bloqueante
   * - :ref:`UC-40 <requirements-use-cases-uc-40-manage-media-collections>`
     - Sin efecto: VoiceBlueprintPro no tiene colecciones; su «Library» es una vista de listas
   * - :ref:`UC-42 <requirements-use-cases-uc-42-manage-processing-projects>`
     - Respalda A1 y A2 (intercambio sin credenciales ni consentimientos, identidades nuevas); añade el glosario del proyecto
   * - :ref:`UC-43 <requirements-use-cases-uc-43-manage-voices>`
     - Respalda que la voz guarde atributos de licencia y consentimiento; la creación por clonación no aplica
   * - NEED-02, NEED-04, NEED-05, NEED-07, NEED-08
     - NEED-02 (no perder trabajo): contraejemplo en escritorio, ejemplo en el teléfono. NEED-04: historial frente a propiedad. NEED-05: transcripción, traducción, subtítulos y voz como productos. NEED-07: proveedor en línea por omisión no adaptado. NEED-08: teléfono y equipo con el mismo contrato

19. Respuestas a las preguntas del §32 y propuestas
---------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Pregunta (§32)
     - Respuesta
   * - ¿Qué capacidades implementa?
     - Las del §2.1: ingesta, transcripción con hablantes, edición, traducción con motores locales y remotos, doblaje con regeneración incremental, subtítulos, MP4 multipista, transcripción independiente, narración larga reanudable, administración de modelos y licencias
   * - ¿Qué problemas pretende resolver?
     - Producir voz en otro idioma conservando al hablante y el fondo, en local y sin cuentas (§2)
   * - ¿Cómo obtiene sus resultados?
     - Secuencia fija conducida por el cliente sobre un job de doblaje, con motores intercambiables y caché por contenido y por huella (§8 y §11)
   * - ¿Qué productos de información conserva?
     - Los del §14; la mayoría como atributos del job de doblaje o del estado del cliente
   * - ¿Cómo representa trabajos y proyectos?
     - Proyecto como instantánea que referencia un job; job de doblaje como espacio de trabajo; tareas con metadatos; sin ejecución ni intento (§9.2). En Android, pedido inmutable más checkpoint (§10.2)
   * - ¿Qué modelos y runtimes utiliza?
     - §4, §5, §7 y §10; en el teléfono, sherpa-onnx, omnivoice.cpp y llama.cpp con pines verificados
   * - ¿Qué restricciones presenta?
     - AGPL; pesos con licencias propias, varias no comerciales; sin versión publicada; Android bloqueado; dependencia de PyTorch y de GPU para la calidad; clonación sin consentimiento exigido; transcripción y render no reanudables en escritorio
   * - ¿Qué pruebas sustentan sus comportamientos?
     - Las citadas en el §11 y el §12, no ejecutadas
   * - ¿Qué capacidades se adaptan a ehangor?
     - Las marcadas EXTENDS_EXISTING o NEW_CANDIDATE en el §15, en especial VBP-03, VBP-05, VBP-06, VBP-08, VBP-13, VBP-17, VBP-18, VBP-21 y VBP-22
   * - ¿Qué capacidades no se adaptan?
     - §16
   * - ¿Qué conceptos del dominio deberían reconsiderarse?
     - §17
   * - ¿Qué necesidades y requisitos podrían verse afectados?
     - §18
   * - ¿Qué alternativas requieren otras referencias?
     - §20

**Propuestas para autoridades compartidas (no aplicadas; decide el Responsable o la coordinación):**

#. Inventario de referencias: registrar VoiceBlueprintPro como referencia funcional principal con URL de origen, commit completo ``e9a2a637d8710dfa7106c988c50be9525ce6d768``, historial completo, licencia por componente y este documento como autoridad; conservar la fila de VoiceStudio con su atribución histórica.
#. Modelo conceptual: evaluar las preguntas del §17, en especial separar pedido inmutable y avance recuperable (DC-21) y la revisión como versión conservada.
#. UC-34: valorar un flujo alternativo «Traducción con propósito» (lectura o doblaje) y el glosario como entrada; UC-33: «transcripción sin marcas temporales».
#. Riesgos: añadir como evidencia de R-37 las licencias no comerciales de NLLB y OmniVoice registradas por VoiceBlueprintPro, y de R-38 la ausencia de evaluación de fidelidad.

20. Referencias que hacen falta para lo que VoiceBlueprintPro no cubre
----------------------------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Necesidad no cubierta o no corroborada
     - Referencia que haría falta
   * - Evaluación de fidelidad semántica y terminológica de traducciones técnicas (§40)
     - Metodologías y métricas de evaluación de traducción automática con referencia y sin referencia, y corpus técnico propio (Parte XVIII)
   * - Resúmenes, capítulos, glosarios de estudio e índice semántico (UC-35, §42, §45)
     - Aplicaciones de IA local de la Parte XI y modelos de embeddings
   * - Inferencia móvil corroborada (§31)
     - PocketPal AI, Google AI Edge Gallery y MNN (Partes XI y XIV); Edge0 para el contrato de API nativa y presupuesto de memoria (§16.3 del análisis de requisitos)
   * - Pistas de subtítulos seleccionables en el contenedor y reproducción multilingüe (§43 y §44)
     - FFmpeg y las referencias multimedia de la Parte VIII (vlc-android, LibVLCSharp)
   * - Checkpoint del doblaje en escritorio
     - VoiceStudio ``dub_resume.py`` (atribución histórica, §16.2) y el modelo de Android de este documento
   * - Revisiones y procedencia de productos editables
     - Ninguna referencia de código revisada lo cubre; queda como investigación conceptual propia
   * - Alineación forzada y tiempos por palabra fiables
     - WhisperX y whisper.cpp directamente, no a través de VoiceBlueprintPro

21. Limitaciones y frontera
---------------------------

- Análisis estático; no se ejecutó código ni pruebas, ni se descargaron modelos.
- No se leyeron en detalle el CHANGELOG, la mayor parte de ``electron/src`` (1 917 archivos), la aplicación iOS, ``native/desktop-bridge`` ni las rutas de narración larga más allá del manifiesto.
- Las ausencias dependen de las búsquedas indicadas en cada caso.
- La discrepancia JNI (§10.3) es una inferencia sin compilación.
- **Pendiente:** ejecutar en un entorno aislado las pruebas puras citadas en el §12; leer la integración de iOS; leer ``tests/evals/suites/dub_translation_naturalness.yaml`` como posible base de un corpus de evaluación; comparar el checkpoint de Android con ``dub_resume.py`` de VoiceStudio.
