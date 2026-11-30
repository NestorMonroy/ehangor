.. _index:

=======
ehangor
=======

Documentación del producto ehangor: un descargador de contenidos con cola persistente construido sobre la librería yt-dlp, sucesor de ``queued-media-downloader``.

Cada sección tiene una responsabilidad principal. Las secciones se ordenan desde el porqué (negocio y producto) hasta el cómo (arquitectura, ingeniería y calidad); la base de conocimiento reúne los fundamentos con los que se elaboran las demás.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Sección
     - Responsabilidad
     - Autoridad
   * - :doc:`Negocio </business/index>`
     - Objetivos de negocio, modelo de negocio, propuesta de valor y modelo comercial
     - Responsable
   * - :doc:`Producto </product/index>`
     - Visión, alcance y hoja de ruta del producto
     - Responsable
   * - :doc:`Análisis </analysis/index>`
     - Modelos de análisis: contexto, actores, procesos, capacidades, dominio, estados e interacciones
     - Analista, con aprobación del Responsable
   * - :doc:`Requisitos </requirements/index>`
     - Reglas de negocio, requisitos de negocio, casos de uso, requisitos funcionales y suplementarios, trazabilidad
     - Analista, con aprobación del Responsable
   * - :doc:`Arquitectura </architecture/index>`
     - Diseño implementado, arquitectura objetivo y registro de decisiones (ADR)
     - Arquitecto
   * - :doc:`Ingeniería </engineering/index>`
     - Caso de desarrollo y procedimientos técnicos
     - Arquitecto
   * - :doc:`Gestión del proyecto </project-management/index>`
     - Gobernanza, riesgos, planes de iteración, sucesión desde el predecesor
     - Responsable
   * - :doc:`Calidad </quality/index>`
     - Experimentos y evidencia de cualificación
     - Evaluador y Arquitecto
   * - :doc:`Base de conocimiento </knowledge-base/index>`
     - Fundamentos conceptuales, metodología y material de referencia
     - Analista

El desarrollo mediante agentes de IA se organiza fuera de esta documentación, en ``.agents/`` (``.agents/README.md``): contexto común, roles, skills y el espacio de trabajo persistente con hallazgos, evidencia y medios experimentales por actividad. Sus reglas están en la :doc:`coordinación de agentes </project-management/agent-coordination>`.

La documentación se construye con ``uv run python -m tools.verification.run_checks`` (verificación ``docs``) o directamente con ``uv run sphinx-build -W --keep-going -b html doc doc/_build/html``.

.. toctree::
   :hidden:
   :maxdepth: 2

   business/index
   product/index
   analysis/index
   requirements/index
   architecture/index
   engineering/index
   project-management/index
   quality/index
   knowledge-base/index
   standards/index
