.. _knowledge-base-index:

====================
Base de conocimiento
====================

Fundamentos con los que se elaboran y se verifican los demás documentos de ehangor. No describe el producto: describe los conceptos (qué es un requisito, una regla, una relación de trazabilidad), los métodos (cómo se integran BABOK, PMBOK, RUP, UML y GRAPPLE en este proyecto) y el material de referencia.

Organización
------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Carpeta
     - Responsabilidad
     - Documentos
   * - ``foundations/``
     - Conceptos: requisito y su jerarquía, reglas de negocio, proceso, procedimiento y valor
     - :doc:`Jerarquía de requisitos </knowledge-base/foundations/requirements-hierarchy>`, :doc:`Reglas de negocio </knowledge-base/foundations/business-rules>`, :doc:`Proceso, procedimiento y valor </knowledge-base/foundations/process-and-value>`
   * - ``traceability/``
     - Relaciones semánticas entre artefactos y cómo se verifican
     - :doc:`Relaciones semánticas </knowledge-base/traceability/semantic-relations>`
   * - ``methodology/``
     - Cómo se aplica cada marco en ehangor y con qué fuente
     - :doc:`Integración de marcos </knowledge-base/methodology/framework-integration>`, :doc:`GRAPPLE </knowledge-base/methodology/grapple>`, :doc:`Modelo de productos de trabajo </knowledge-base/methodology/work-product-model>`, :doc:`Metodología de investigación externa </knowledge-base/methodology/external-research>`
   * - ``research/``
     - Análisis de referencias externas y su reutilización
     - :doc:`Análisis de kaupamex-docs </knowledge-base/research/kaupamex-analysis>`, :doc:`Inventario de kaupamex-docs </knowledge-base/research/kaupamex-inventory>`, :doc:`Inventario de referencias </knowledge-base/research/reference-inventory>`, :doc:`LibVLCSharp en Android y Android 17 </knowledge-base/research/libvlcsharp-android-17>`, :doc:`vlc-android y Android 17 </knowledge-base/research/vlc-android-android-17>`, :doc:`Reproducción multilingüe y operaciones multimedia </knowledge-base/research/multimedia-playback-analysis>`, :doc:`Análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, :doc:`Aplicaciones de inteligencia artificial local </knowledge-base/research/local-ai-applications-analysis>`, :doc:`Análisis de cualificación de inferencia local </knowledge-base/research/inference-qualification-analysis>`, :doc:`Inferencia local: modelos, runtimes y ejecución </knowledge-base/research/on-device-inference-analysis>`, :doc:`Organización multiplataforma, construcción y distribución </knowledge-base/research/multiplatform-organization-analysis>`, :doc:`Off Grid AI: plataforma, aceleración e ingeniería </knowledge-base/research/off-grid-ai-analysis>`, :doc:`Residencia de modelos, memoria y ciclo de vida nativo </knowledge-base/research/model-residency-and-memory-analysis>`, :doc:`Adquisición de modelos y artefactos de ejecución </knowledge-base/research/model-artifact-acquisition-analysis>`, :doc:`Análisis de SmolChat-Android: construcción nativa, JNI y ciclo de vida </knowledge-base/research/smolchat-android-analysis>`, :doc:`Ejecución entre dispositivos y equipos vinculados </knowledge-base/research/linked-device-execution-analysis>`, :doc:`Búsqueda, recuperación e índices de embeddings </knowledge-base/research/search-and-retrieval-analysis>`, :doc:`Análisis del procesamiento de voz (ASR y TTS) </knowledge-base/research/speech-processing-analysis>`, :doc:`Análisis de Thyrox </knowledge-base/research/thyrox-analysis>`, :doc:`Análisis de la documentación de Sphinx </knowledge-base/research/sphinx-analysis>`, :doc:`Matriz canónica de aplicabilidad </knowledge-base/research/applicability-matrix>`
   * - ``references/``
     - Material de terceros distribuido con el proyecto
     - :doc:`Material de referencia </knowledge-base/references/index>`

La estructura candidata de la instrucción 1.1.0 (§21) incluía también ``ontology/`` y ``templates/``. No se crean aquí: la ontología del dominio es el :doc:`modelo conceptual </analysis/domain-model>` con su :doc:`diccionario del dominio </analysis/domain-dictionary>` (desde la 1.4.0; el :doc:`vocabulario </architecture/design-vocabulary>` conserva los términos de diseño), y desde la 1.2.0 las plantillas metodológicas, derivadas de los contratos del :doc:`modelo de productos de trabajo </knowledge-base/methodology/work-product-model>`, están en la :doc:`normativa </standards/templates/index>`, no en la base de conocimiento.

Procedencia
-----------

Los fundamentos se adaptan, no se copian, de la base cognitiva de ``kaupamex-docs`` (rama ``feature/vm-x2hokp-orm-root``, commit ``8fa9ef9bf46bf72ac2ffdb6468123b1a3e86cc4f``), con sus inconsistencias resueltas y sus ejemplos sustituidos por los de ehangor; de los documentos del predecesor; y de las fuentes que cada documento declara. Cada documento distingue lo que es una definición de referencia de lo que es una decisión de este proyecto.

.. toctree::
   :maxdepth: 1

   foundations/requirements-hierarchy
   foundations/business-rules
   foundations/process-and-value
   traceability/semantic-relations
   methodology/framework-integration
   methodology/grapple
   methodology/work-product-model
   methodology/external-research
   research/kaupamex-analysis
   research/kaupamex-inventory
   research/reference-inventory
   research/libvlcsharp-android-17
   research/vlc-android-android-17
   research/multimedia-playback-analysis
   research/voiceblueprintpro-analysis
   research/thyrox-analysis
   research/sphinx-analysis
   research/applicability-matrix
   research/local-ai-applications-analysis
   research/inference-qualification-analysis
   research/on-device-inference-analysis
   research/multiplatform-organization-analysis
   research/off-grid-ai-analysis
   research/model-residency-and-memory-analysis
   research/model-artifact-acquisition-analysis
   research/smolchat-android-analysis
   research/linked-device-execution-analysis
   research/search-and-retrieval-analysis
   research/speech-processing-analysis
   references/index
