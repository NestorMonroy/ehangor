.. _engineering-mechanism-inventory:

========================
Inventario de mecanismos
========================

:Responsabilidad: autoridad persistente sobre los mecanismos ejecutables y las automatizaciones propias del repositorio: qué existe, qué contrato cumple cada uno, quién lo invoca, qué responsabilidades mezclaba, qué disposición recibió y dónde está. Incluye la matriz de responsabilidades internas del verificador del modelo de requisitos y la organización de ``tools/``, ``scripts/`` y ``.githooks/``.
:Estado: establecido en la instrucción ehangor 1.2.0 (§29 a §50, §82, §107), 2026-11-27, sobre la base ``cf43cf5``; ampliado en la 1.2.1 (§62 a §83, §116), 2026-11-28, con la infraestructura de lectura RST (§12), la reconciliación de las responsabilidades mezcladas (§13) y la organización (§14); ampliado en la 1.3.0 (§63 a §69, §83 a §87, §91, §100), 2026-11-28, con los mecanismos de diagramas (D5 a D7, agente de diagramas) y los de conversión a RST (D8, D9 y §15). Se mantiene cuando un mecanismo se crea, se traslada, se divide o se retira; no se crea un inventario por instrucción. Ampliado en la 1.4.3 (§153 a §156), 2026-11-30, con la evaluación AS-IS de los mecanismos del producto heredado (§16), por asignación de la coordinación; los §1 a §15 siguen cubriendo solo las automatizaciones del repositorio.
:Fuentes: el árbol versionado (``git ls-files``), el código de cada mecanismo y sus pruebas. Las tablas están escritas a mano: ningún generador las mantiene. Las cifras citan la orden que las produjo.
:Relación: el :doc:`modelo de verificación </quality/verification-model>` explica qué garantiza cada verificador, sus gates, su cobertura y sus controles de anulación; el :doc:`caso de desarrollo </engineering/development-case>` dice cómo se usan las herramientas.

1. Método y población
---------------------

Población: todos los archivos versionados que se ejecutan o que configuran una ejecución, no solo ``scripts/``. Se examinaron ``git ls-files`` completo (fuera de ``docs/source/``), los puntos de entrada de ``pyproject.toml`` (``[project.scripts]``), las secciones de configuración de herramientas (``[tool.ruff]``, ``[tool.mypy]``, ``[tool.pytest.ini_options]``, ``[tool.importlinter]``, ``[tool.uv]``), los ``conftest.py``, los hooks (``scripts/hooks/`` en ``cf43cf5``, la instalación en ``.git/hooks``), los archivos ``.ps1`` y ``.sh``, y ``docs/source/conf.py``. No hay ``Makefile``, CI (``.github/``) ni otros puntos de entrada.

**Regla de conteo.** Un **mecanismo** tiene un punto de entrada propio o lo ejecuta automáticamente otra herramienta (Git, pytest, Sphinx, ``run_checks.py``). Un **módulo de apoyo** solo lo importan mecanismos. Con esa regla, en ``cf43cf5`` había **27 mecanismos** y 2 módulos de apoyo; tras la 1.2.0 había **29 mecanismos** (se añaden ``check_compliance.py``, separado del verificador del modelo, y ``check_toctree.py``) y **6 módulos de apoyo**. **Corrección (auditoría de la 1.2.1, C3):** la tabla del §3 omitía ``tools/documentation/check_toctree.py``, por lo que el recuento publicado era 28; se añade como D2. Tras la 1.2.1 hay **32 mecanismos** (D3 ``check_links.py``, V4 ``requirements_sources.py`` y D4 ``check_report_identity.py``) y **16 módulos de apoyo** (se añaden ``document_structure.py``, ``markdown_reader.py``, ``rst_reader.py``, ``source_documents.py``, ``decision_register.py``, ``iteration_plan.py`` y los cuatro módulos de la matriz de cumplimiento: ``compliance_vocabulary.py``, ``compliance_changes.py``, ``compliance_criteria.py``, ``compliance_metrics.py``). Tras la 1.3.0 hay **37 mecanismos** (D5 ``check_diagrams.py``, D6 ``render_diagrams.py`` y D7 ``acquire_plantuml.py``, del agente de diagramas; D8 ``convert_markdown.py`` y D9 ``compare_conversion.py``) y **18 módulos de apoyo** (se añaden ``tools/documentation/diagrams/plantuml.py`` y ``tools/documentation/rst_standard.py``).

.. _engineering-mechanism-inventory-2-distinciones-conceptuales-31:

2. Distinciones conceptuales (§31)
----------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Concepto
     - Responsabilidad
     - Ejemplo en ehangor
   * - Script
     - Forma de implementación de una operación
     - ``scripts/acquire_ffmpeg.py``, ``.githooks/pre-push``
   * - Tool
     - Instrumento que ofrece una capacidad
     - ``tools/requirements/check_requirements_model.py``
   * - Command
     - Interfaz con la que se usa una capacidad
     - ``uv run python -m tools.verification.run_checks``, ``uv run ehangor``
   * - Gate
     - Condición de control
     - Los siete de ``run_checks.py`` (``format`` … ``tests``)
   * - Verifier
     - Comprueba una condición y emite veredicto
     - ``check_compliance.py``, ``ruff``, ``lint-imports``
   * - Generator
     - Produce una representación derivada
     - ``--write`` del verificador del modelo (matriz de completitud, catálogo de FR, trazabilidad)
   * - Experiment
     - Instrumento de investigación o cualificación
     - ``tools/experiments/process_tree_termination.py``
   * - Procedure
     - Secuencia documentada de actividades
     - Procedimiento de commit y publicación del caso de desarrollo
   * - Evidence
     - Resultado que respalda una afirmación
     - Registro de ``run_checks.py --record``; resultados de T33
   * - State
     - Situación de una entidad o ejecución
     - ``core.hooksPath`` local; ``state/`` del producto (excluido de Git)

Un mismo mecanismo puede ser script, ofrecer un comando, actuar como verificador y participar en un gate: ``check_compliance.py`` es las cuatro cosas. Su ubicación responde a su responsabilidad principal (aquí, gobierno).

.. _engineering-mechanism-inventory-3-inventario:

3. Inventario
-------------

``U`` = lo invoca una persona; ``M`` = solo lo invocan otros mecanismos.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Mecanismo (ubicación vigente)
     - Tipo
     - Ámbito (§30)
     - Invocación
   * - P1
     - ``ehangor`` (``[project.scripts]`` → ``ehangor/__main__.py:main``; también ``python -m ehangor``)
     - Command del producto
     - Producto
     - U
   * - S1
     - ``scripts/acquire_ffmpeg.py``
     - Command operativo
     - Dependencias externas
     - U
   * - S2
     - ``scripts/windows/validation_campaign.ps1``
     - Procedure ejecutable
     - Validación del producto
     - U (Windows)
   * - V1
     - ``tools/verification/run_checks.py``
     - Orquestador de gates
     - Herramientas
     - U; M (``pre-push``, campaña S2)
   * - V2
     - ``tools/requirements/check_requirements_model.py`` (con ``decision_register.py`` e ``iteration_plan.py``)
     - Verifier y generator
     - Herramientas (requisitos)
     - U; M (gate ``requirements``)
   * - V4
     - ``tools/requirements/requirements_sources.py``
     - Biblioteca de extracción y comparador de representaciones
     - Herramientas (requisitos)
     - U (comparación); M (V2)
   * - V3
     - ``tools/governance/check_compliance.py``
     - Verifier y generator
     - Herramientas (gobierno)
     - U; M (gate ``requirements``)
   * - D1
     - ``tools/documentation/document_disposition.py``
     - Verifier y generator
     - Herramientas (documentación)
     - U; M (gate ``docs``, solo verificación)
   * - D2
     - ``tools/documentation/check_toctree.py``
     - Verifier
     - Herramientas (documentación)
     - U
   * - D3
     - ``tools/documentation/check_links.py``
     - Verifier
     - Herramientas (documentación)
     - U; M (gate ``docs``)
   * - D4
     - ``tools/documentation/check_report_identity.py``
     - Verifier
     - Herramientas (documentación)
     - U; M (gate ``docs``)
   * - D5
     - ``tools/documentation/diagrams/check_diagrams.py``
     - Verifier
     - Herramientas (documentación)
     - U; M (gate ``docs``)
   * - D6
     - ``tools/documentation/diagrams/render_diagrams.py``
     - Generator
     - Herramientas (documentación)
     - U
   * - D7
     - ``tools/documentation/diagrams/acquire_plantuml.py``
     - Command operativo
     - Dependencias externas
     - U
   * - D8
     - ``tools/documentation/convert_markdown.py`` (**retirado** en la 1.4.0; §15.8)
     - Instrumento de migración (generator)
     - Herramientas (documentación)
     - —
   * - D9
     - ``tools/documentation/compare_conversion.py`` (**retirado** en la 1.4.0; §15.8)
     - Verifier (comparador)
     - Herramientas (documentación)
     - —
   * - R1
     - ``tools/repository/check_commit_message.py``
     - Verifier
     - Herramientas (repositorio)
     - U; M (R2)
   * - R2
     - ``tools/repository/git_hooks.py``
     - Dispatcher, activación y política de hooks
     - Herramientas (repositorio)
     - U (``install``, ``check``); M (R3, R4)
   * - R3
     - ``.githooks/commit-msg``
     - Punto de entrada de Git
     - Herramientas (repositorio)
     - M (Git)
   * - R4
     - ``.githooks/pre-push``
     - Punto de entrada de Git
     - Herramientas (repositorio)
     - M (Git)
   * - R5
     - Activación de hooks (``core.hooksPath`` local; antes copias en ``.git/hooks``)
     - State
     - Gestión operativa
     - M (Git)
   * - I1
     - ``tools/research/reference_inventory.py``
     - Verifier y generator de investigación
     - Investigación
     - U
   * - I2
     - ``tools/research/predecessor_disposition.py`` (**retirado** en la 1.3.0; §15.3)
     - Generator de investigación
     - Investigación
     - —
   * - I3
     - ``tools/research/android_17_absence_searches.sh``
     - Experiment de investigación
     - Investigación
     - U
   * - E1
     - ``tools/experiments/architecture_inventory.py``
     - Experiment
     - Investigación
     - U
   * - E2
     - ``tools/experiments/requirements_qualification.py``
     - Experiment
     - Investigación
     - U
   * - E3
     - ``tools/experiments/process_tree_termination.py``
     - Experiment
     - Investigación
     - U; M (S2)
   * - E4
     - ``tools/experiments/execution_alternatives.py``
     - Experiment
     - Investigación
     - U
   * - E5
     - ``tools/experiments/technical_literals.py`` (1.4.0, §131)
     - Experiment
     - Herramientas (documentación)
     - U
   * - C1
     - ``[tool.ruff]`` de ``pyproject.toml``
     - Configuración de verifier
     - Herramientas
     - M (gates ``format``, ``lint``)
   * - C2
     - ``[tool.mypy]``
     - Configuración de verifier
     - Herramientas
     - M (gate ``types``)
   * - C3
     - ``[tool.importlinter]`` (14 contratos)
     - Configuración de verifier
     - Herramientas
     - M (gate ``architecture``)
   * - C4
     - ``[tool.pytest.ini_options]`` (marcadores ``windows``, ``network``, que el gate deselecciona con ``-m "not windows and not network"``, y ``ffmpeg``, que solo clasifica las pruebas dependientes de la build gestionada y no deselecciona)
     - Configuración de verifier
     - Pruebas
     - M (gate ``tests``)
   * - C5
     - Entorno: ``[tool.uv]``, ``[dependency-groups]``, ``uv.lock``
     - Preparación del entorno
     - Dependencias
     - U (``uv sync``)
   * - C6
     - ``doc/conf.py`` (solo RST y sin extensiones desde la 1.4.0: MyST y Mermaid retirados)
     - Configuración y ganchos de Sphinx
     - Documentación
     - M (gate ``docs``)
   * - C7
     - ``.gitignore``
     - Política de exclusión
     - Persistencia
     - M (Git)
   * - T1
     - ``tests/conftest.py`` (servidor local, aislamiento autouse, guarda de datos reales, conteo por población)
     - Ganchos de pytest
     - Pruebas
     - M (pytest)
   * - T2
     - ``tests/command_line/conftest.py`` (programas externos, omisión si faltan)
     - Ganchos de pytest
     - Pruebas
     - M (pytest)

Módulos de apoyo: ``tests/real_environment_guard.py`` y ``tests/doubles/`` (en ``cf43cf5``); ``tools/documentation/layout.py``, ``tools/documentation/anchors.py``, ``tools/documentation/generated_sections.py`` y ``tests/populations.py`` (nuevos en la 1.2.0); ``tools/documentation/document_structure.py``, ``markdown_reader.py`` (retirado en la 1.4.0, §15.9), ``rst_reader.py``, ``source_documents.py``, ``readme_reader.py`` (1.4.0; lo importa D3), ``tools/requirements/decision_register.py``, ``iteration_plan.py`` (1.2.1, ingeniería) y ``tools/governance/compliance_vocabulary.py``, ``compliance_changes.py``, ``compliance_criteria.py``, ``compliance_metrics.py`` (1.2.1, obligaciones; los importa V3); ``tools/documentation/diagrams/plantuml.py`` (1.3.0, diagramas; lo importan D5 y D6) y ``tools/documentation/rst_standard.py`` (1.3.0; lo importa D3).

.. _engineering-mechanism-inventory-4-matriz-de-contratos-34:

4. Matriz de contratos (§34)
----------------------------

4.1 Interfaz y contexto
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Propósito y responsabilidad
     - Punto de entrada
     - Consumidores
     - Dependencias e importaciones
     - Configuración
     - Plataforma
     - Frecuencia
     - Estado
   * - P1
     - Capacidades del producto (encolar, ejecutar, listar, cancelar, reintentar, purgar, diagnosticar)
     - ``ehangor.__main__:main``
     - Usuario; pruebas de ``tests/command_line/``
     - yt-dlp; biblioteca estándar
     - ``config.toml``, variables ``EHANGOR_*``
     - Windows x64 (objetivo), Linux
     - Uso del producto
     - Vigente; fuera del alcance de este inventario salvo su identificación
   * - S1
     - Obtener y verificar la build gestionada de ffmpeg (ADR-0038) e instalarla fuera del repositorio (ADR-0039)
     - ``python -m scripts.acquire_ffmpeg [--archive ZIP] [--manifest SOURCE.md] [--directory CARPETA]``
     - Usuario (README, UC-01), mensajes del producto (``ffmpeg_discovery``), S2, ``tests/ffmpeg_discovery/test_managed_ffmpeg_build.py``
     - ``ehangor.command_line.composition_root``, ``ehangor.ffmpeg_discovery.file_system_ffmpeg_locator``, ``ehangor.ffmpeg_discovery.managed_build``; ``urllib``, ``zipfile``, ``hashlib``
     - ``third_party/ffmpeg/SOURCE.md``
     - Cualquiera; la build es de Windows
     - Una vez por usuario y máquina (ADR-0039)
     - Vigente
   * - S2
     - Ejecutar la campaña de validación en Windows identificada por commit
     - Dot-sourcing de ``scripts/windows/validation_campaign.ps1``
     - Evaluador en Windows
     - V1, E3, S1, ``ehangor``
     - Variables de la sesión
     - Windows
     - Por campaña
     - Vigente; no se ejecuta en esta instrucción (§5)
   * - V1
     - Ejecutar los siete gates en orden con stop-on-error; registrar la ejecución
     - ``python -m tools.verification.run_checks [--record RUTA] [-- ARGS]``
     - Usuario, R4, S2
     - ``tools.documentation.layout``; subprocesos ruff, mypy, lint-imports, V2, V3, D3, D1, D4, sphinx-build, pytest
     - ``CHECKS``, ``DOCS_COMMAND``
     - Linux y Windows
     - Antes de cada publicación
     - Vigente; adaptado en la 1.2.0
   * - V2
     - Consistencia estructural del modelo de requisitos y de sus vistas generadas (§8), en Markdown o RST
     - ``python -m tools.requirements.check_requirements_model [--write] [--root] [--documentation-root]``
     - V1 (gate ``requirements``), usuario
     - V4; ``tools.documentation.generated_sections``, ``source_documents``, ``layout``
     - Rutas sin sufijo, relativas a la raíz documental
     - Cualquiera
     - Cada ejecución de V1
     - Vigente; dividido en la 1.2.0; lectura separada en la 1.2.1 (§12)
   * - V4
     - Extraer los artefactos del modelo de requisitos de la estructura común; comparar la representación de dos raíces
     - ``python -m tools.requirements.requirements_sources [--root] [--documentation-root] [--compare-root] [--compare-documentation-root] [--json]``
     - V2, ``decision_register``, ``iteration_plan``; usuario al convertir documentos
     - ``source_documents``, ``document_structure``, ``layout``
     - —
     - Cualquiera
     - Cada ejecución de V2; al convertir
     - Nuevo (1.2.1)
   * - V3
     - Consistencia estructural de la matriz de cumplimiento
     - ``python -m tools.governance.check_compliance [--write] [--root] [--documentation-root]``
     - V1 (gate ``requirements``), usuario
     - ``tools.documentation.generated_sections``, ``layout``
     - Ídem
     - Cualquiera
     - Cada ejecución de V1
     - Nuevo (separado de V2)
   * - D1
     - Una fila de disposición por documento; mide formato, referencias (Markdown y RST) y dependencias
     - ``python -m tools.documentation.document_disposition --data CSV [--output MD o RST] [--root]``
     - Usuario (matriz de disposición documental); V1 (gate ``docs``, sin ``--output``)
     - ``git ls-files``; ``layout``, ``generated_sections``, ``source_documents``
     - ``--root`` (por defecto la raíz documental)
     - Cualquiera
     - Cada ejecución de V1
     - Vigente; en el gate desde la 1.2.1
   * - D2
     - Entradas de ``toctree`` rotas y documentos huérfanos en RST (la lectura de MyST se retiró en la 1.4.0)
     - ``python -m tools.documentation.check_toctree --root RAÍZ [--root-document] [--suffix] [--exclude]``
     - Usuario
     - —
     - —
     - Cualquiera
     - Bajo demanda; gate al adoptar ``doc/``
     - Vigente (1.2.0); no es gate porque ``-W`` ya detecta los huérfanos
   * - D3
     - Enlaces, anclas, etiquetas y términos de los documentos y de ``README.md``
     - ``python -m tools.documentation.check_links [--root] [--documentation-root]``
     - V1 (gate ``docs``), usuario
     - ``source_documents``, ``layout``
     - —
     - Cualquiera
     - Cada ejecución de V1
     - Nuevo (1.2.1), separado de V2
   * - D4
     - Ningún documento narrativo identificado por versión operativa o fecha
     - ``python -m tools.documentation.check_report_identity --root RAÍZ [--allow RUTA]``
     - V1 (gate ``docs``), usuario
     - ``layout``
     - ``--allow``
     - Cualquiera
     - Cada ejecución de V1
     - Nuevo (1.2.1, agente de registros); en el gate desde la 1.2.1
   * - D5
     - Frescura de los diagramas PlantUML: cada ``.puml`` con su SVG válido, sellado y al día, sin Java
     - ``python -m tools.documentation.diagrams.check_diagrams [--root RAÍZ]``
     - V1 (gate ``docs``), usuario
     - ``plantuml.py``
     - Versión, JAR y disposición fijados en ``plantuml.py``
     - Cualquiera (sin Java)
     - Cada ejecución del gate
     - Vigente (1.3.0)
   * - D6
     - Generar los SVG de las fuentes PlantUML y sellarlos
     - ``python -m tools.documentation.diagrams.render_diagrams [--force] [FUENTE ...]``
     - Usuario
     - ``plantuml.py``; Java, JAR fijado, Graphviz
     - Ídem
     - Con Java 21 y Graphviz
     - Al cambiar una fuente
     - Vigente (1.3.0)
   * - D7
     - Obtener y verificar el JAR fijado de PlantUML fuera del repositorio
     - ``python -m tools.documentation.diagrams.acquire_plantuml [--from-file JAR]``
     - Usuario
     - ``plantuml.py``; red
     - ``PLANTUML_JAR`` o caché del usuario
     - Cualquiera
     - Una vez por entorno
     - Vigente (1.3.0)
   * - D8
     - Convertir documentos Markdown (MyST) de la raíz documental a la forma del estándar RST, por lotes, y adaptar los Markdown que quedan
     - ``python -m tools.documentation.convert_markdown [--root] [--documentation-root] [--paths …] [--referrer …] [--label-scheme módulo:función] [--dry-run]``
     - Usuario (coordinación de la conversión)
     - ``myst_parser`` (analizador de MyST), ``markdown_it``, ``docutils``, ``anchors``, ``generated_sections``, ``markdown_reader``
     - Esquema de etiquetas (por omisión ``slug_label``, estrategia documental §19)
     - Cualquiera
     - Una vez por lote
     - Retirado en la 1.4.0 (§15.8)
   * - D9
     - Comparar la representación estructurada de una raíz antes y después de convertir: lectores de los verificadores, bloques de cada documento y modelo de requisitos
     - ``python -m tools.documentation.compare_conversion --root ANTES [--documentation-root] --compare-root DESPUÉS [--compare-documentation-root] [--paths …] [--json] [--accept]``
     - Usuario (cada lote)
     - D8 (resolución de enlaces), lectores comunes, ``rst_reader``, V4
     - Diferencias aceptadas con su motivo (``--accept``)
     - Cualquiera
     - Una vez por lote
     - Retirado en la 1.4.0 (§15.8)
   * - R1
     - Convenciones de mensajes de commit, sin remolques (1.2.1)
     - ``python tools/repository/check_commit_message.py ARCHIVO``; función ``commit_message_problems``
     - R2, usuario
     - —
     - Longitudes 50 y 72
     - Cualquiera
     - Cada commit
     - Vigente
   * - R2
     - Despachar los hooks; activarlos y comprobar su activación; política de publicación
     - ``python -m tools.repository.git_hooks commit-msg|pre-push|install|check``
     - R3, R4, usuario
     - R1; ``git``; V1
     - ``core.hooksPath``
     - Cualquiera con ``sh``
     - Cada commit y push
     - Vigente; activación rediseñada en la 1.2.0
   * - R3, R4
     - Puntos de entrada que Git ejecuta
     - ``.githooks/commit-msg``, ``.githooks/pre-push``
     - Git
     - ``uv``, R2
     - —
     - ``sh`` (Git for Windows lo incluye)
     - Cada commit / push
     - Vigentes
   * - R5
     - Que Git ejecute los puntos de entrada
     - ``install`` de R2
     - Git
     - —
     - ``.git/config`` local (no versionado)
     - —
     - Una vez por clon
     - Vigente
   * - I1
     - Correspondencia uno a uno de un inventario con el árbol de su commit
     - ``python tools/research/reference_inventory.py ...``
     - Usuario
     - ``git ls-tree`` del clon de referencia
     - CSV de datos
     - Cualquiera
     - Por investigación
     - Vigente
   * - I2
     - Inventario y disposición del predecesor (instrucción 1.0.0)
     - ``python -m tools.research.predecessor_disposition ...``
     - Usuario
     - ``git ls-tree``, ``git show`` del predecesor
     - Tabla de correspondencia fija (histórica)
     - Cualquiera
     - Ejecutado una vez
     - Vigente como reproducción de un registro histórico
   * - I3
     - Búsquedas de ausencia con población, patrón y código
     - ``sh tools/research/android_17_absence_searches.sh CLON CLON``
     - Usuario
     - ``git grep``
     - —
     - ``sh``
     - Por investigación
     - Vigente
   * - E1–E4
     - Experimentos de diseño y de requisitos (ver el caso de desarrollo)
     - ``python tools/experiments/<nombre>.py``
     - Usuario; E3 también S2
     - yt-dlp (E2, E4), ``ehangor`` (E2, E4), grimp (E1)
     - Opciones ``--output``/``--json``
     - E4 solo Linux; E3 Linux y Windows
     - Por experimento
     - Vigentes
   * - E5
     - Literales técnicos de la fuente RST frente al sitio construido: literales que faltan, caracteres alterados por la tipografía de Sphinx, literales anidados (estándar RST, R17)
     - ``python tools/experiments/technical_literals.py --html SITIO [--documentation-root doc] [--output RUTA]``
     - Usuario (tras construir)
     - ``html.parser``, ``rst_standard.literal_lines``
     - Sitio construido con la configuración real
     - Cualquiera
     - Cuando cambia la representación de literales o la configuración de Sphinx
     - Vigente (1.4.0)
   * - C1–C4
     - Configuración de los verificadores de terceros de los gates
     - ``pyproject.toml``
     - V1
     - —
     - —
     - Cualquiera
     - Cada ejecución de V1
     - Vigentes
   * - C5
     - Entorno reproducible (grupos ``dev`` y ``docs``)
     - ``uv sync``
     - Usuario, S2
     - ``uv.lock``
     - ``environments`` (Windows AMD64, Linux x86_64)
     - Ambas
     - Una vez por clon y tras cambios
     - Vigente
   * - C6
     - Construcción de la documentación con las mismas anclas que el verificador
     - ``sphinx-build`` (gate ``docs``)
     - V1, ``tests/documentation/``
     - ``tools.documentation.anchors``, ``tools.documentation.layout``
     - —
     - Cualquiera
     - Cada ejecución de V1
     - Adaptado en la 1.2.0
   * - C7
     - Excluir estado, cachés, builds y binarios
     - Git
     - —
     - —
     - —
     - —
     - Continua
     - Vigente
   * - T1, T2
     - Aislar las pruebas de los datos reales; servir contenido local; contar por población
     - pytest
     - Gate ``tests``
     - ``tests/real_environment_guard.py``, ``tests/populations.py``
     - Opción ``--population-summary``
     - Cualquiera
     - Cada ejecución
     - Vigentes; T1 ampliado en la 1.2.0

4.2 Efectos, resultados y calidad
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Lee
     - Modifica
     - Efectos secundarios
     - Códigos de salida
     - Resultados y evidencia
     - Pruebas
     - Riesgos
     - Duplicaciones
   * - S1
     - Manifiesto; zip descargado o ``--archive``
     - ``<datos del usuario>/ehangor/ffmpeg/<build>/``, fuera del repositorio (ADR-0039); rechaza un destino que, resuelto, cae dentro del proyecto
     - Red (URL fechada)
     - 0 lista; 1 no coincide; 2 ilegible, sin descarga o destino dentro del repositorio
     - Build verificada por SHA-256
     - 17 en ``tests/scripts/`` (12 hasta la 1.3.0; 5 añadidas por ADR-0039); 8 de ubicación en ``tests/command_line/test_ffmpeg_locations.py``; 10 en ``tests/ffmpeg_discovery/test_managed_ffmpeg_build.py`` (4 deseleccionadas, 2 omitidas sin build)
     - Importa módulos internos del producto, no su API pública (import-linter no examina ``scripts/``)
     - El manifiesto también lo lee el producto (``recorded_checksums``): se reutiliza, no se duplica
   * - S2
     - Estado de Windows
     - Carpetas de la campaña
     - Procesos, colas aisladas
     - Los de cada paso
     - Registros de la campaña
     - Ninguna automática
     - Cambios de ruta solo revisados por lectura (no hay Windows aquí)
     - —
   * - V1
     - Salida de cada verificador
     - Archivo de ``--record``; ``docs/build/html`` (vía Sphinx)
     - Subprocesos
     - Código del primer verificador que falla; 0 si todos pasan
     - Resumen; registro JSON (formato 2) con rama y población de pytest
     - 7 en ``tests/tools/verification/``
     - —
     - Ninguna: es el único orquestador
   * - V2
     - Documentos Markdown o RST de la raíz documental
     - Solo con ``--write``: secciones generadas de ``use-case-model``, ``functional-requirements``, ``traceability``, en el formato de cada documento
     - —
     - 0, 1, 2
     - Problemas y la línea ``population:``
     - 71 en ``test_check_requirements_model.py``, 15 de equivalencia y 36 negativos en ``tests/tools/requirements/``
     - Lee el subconjunto de Markdown de su contrato, no CommonMark (§12.4)
     - Ninguna: los enlaces salieron a D3
   * - V4
     - Estructura común de los documentos
     - ``--json``, si se pide
     - —
     - 0 equivalentes, 1 diferencias, 2 rehúsa
     - Representación y diferencias
     - En las 15 de equivalencia
     - Compara lo que extrae, no el texto fuera de los artefactos
     - —
   * - V3
     - ``project-management/compliance-matrix.md``
     - Solo con ``--write``: la vista por ámbitos
     - —
     - 0, 1, 2 (sin matriz o sin obligaciones)
     - Población (obligaciones, aplicables) y problemas
     - 151 en ``tests/tools/governance/`` (1.2.1) (con ``docs/source`` y ``doc``)
     - Estructural: no descubre obligaciones ni juzga evidencia
     - —
   * - D1
     - ``git ls-files`` de la raíz documental, CSV
     - ``--output`` (entre marcas si existen, Markdown o RST)
     - —
     - 0, 1, 2
     - Tabla de disposición
     - 9 en ``tests/tools/documentation/``
     - —
     - Ninguna: la reescritura entre marcas es la de ``generated_sections.py`` (1.2.1)
   * - D2
     - Documentos de la raíz
     - —
     - —
     - 0, 1, 2
     - Entradas rotas, huérfanos, alcanzables
     - ``tests/tools/documentation/test_check_toctree.py``
     - Detección por texto de ``toctree``, no por Sphinx
     - La construcción con ``-W`` detecta los huérfanos (por eso no es gate)
   * - D3
     - Documentos de la raíz y ``README.md``
     - —
     - —
     - 0, 1, 2
     - Problemas propios y de terceros
     - 14 en ``test_check_links.py``
     - ``:ref:`` y ``:doc:`` se comprueban contra la población, no se resuelven como Sphinx
     - Sphinx comprueba lo publicado; D3 además ``README.md`` con reglas de GitHub
   * - D4
     - Nombres de los documentos
     - —
     - —
     - 0, 1, 2
     - Rutas que combinan término de informe y versión
     - 9 funciones de prueba (23 casos parametrizados) en ``test_check_report_identity.py``
     - Un identificador de sesión sin versión ni fecha no se detecta
     - —
   * - D5
     - Fuentes ``.puml`` y SVG de la raíz
     - —
     - —
     - 0 (también con cero fuentes, deliberado), 1, 2
     - Fuentes y archivos con problemas
     - 72 en ``tests/tools/documentation/diagrams/`` (con D6, D7 y ``plantuml.py``)
     - No garantiza los mismos bytes entre entornos
     - —
   * - D6
     - Fuentes ``.puml``
     - SVG junto a cada fuente
     - Java y Graphviz en una carpeta temporal
     - 0, 1, 2
     - SVG sellados
     - Ídem
     - Requiere Java y el JAR fijado
     - —
   * - D7
     - JAR descargado o ``--from-file``
     - Caché del usuario
     - Red (Maven Central)
     - 0 listo; 1 no coincide; 2 sin descarga
     - JAR verificado por SHA-256
     - Ídem
     - —
     - Patrón de S1
   * - D8
     - Documentos Markdown de la raíz; ``README.md`` y referentes
     - Escribe el ``.rst`` y borra el ``.md`` de cada documento del lote; adapta enlaces y etiquetas ``(x)=`` de los Markdown que quedan y ``.md``\ →\ ``.rst`` en los referentes; nada si rehúsa o con ``--dry-run``
     - —
     - 0 convertido o nada que hacer; 2 rehúsa sin escribir
     - Lista de documentos convertidos y adaptados
     - Retiradas con D8 en la 1.4.0 (eran 18 en ``test_convert_markdown.py`` y 1 de construcción)
     - RST no anida marcas en línea (§15.1)
     - —
   * - D9
     - Dos raíces documentales; JSON de aceptaciones
     - ``--json``, si se pide
     - —
     - 0 equivalentes; 1 diferencias o aceptación obsoleta; 2 sin veredicto
     - Diferencias, aceptadas con su motivo, poblaciones y bloques
     - Retiradas con D9 en la 1.4.0 (eran 18 en ``test_compare_conversion.py``)
     - Compara lo que leen los lectores y los bloques, no la presentación (realce dentro de enlaces)
     - Amplía V4 (requisitos) a todos los documentos; V4 se reutiliza dentro
   * - R1
     - Archivo del mensaje
     - —
     - —
     - 0, 1, 2 (uso o archivo ilegible, 1.2.1)
     - Asunto, longitud, incumplimientos, remolques
     - 13 en ``tests/tools/repository/``
     - —
     - —
   * - R2
     - Mensaje, referencias publicadas, ``git status``
     - ``core.hooksPath``; borra copias propias y el stub de Git LFS de ``.git/hooks``
     - Ejecuta V1 en ``pre-push``
     - 0; 1 rechazo; 2 uso
     - Mensajes de rechazo
     - 15 en ``tests/tools/repository/`` (incluido un clon limpio)
     - Un hook ajeno impide activar (decisión deliberada)
     - —
   * - R3, R4
     - Argumentos y entrada estándar de Git
     - —
     - —
     - Los de R2; 2 si falta ``uv``
     - —
     - Las de R2
     - ``pre-push`` usa una tubería cuyo último comando es el que decide (documentado en el propio hook)
     - —
   * - I1
     - Clon de referencia, CSV
     - ``--output`` (Markdown o RST)
     - —
     - 0, 1, 2
     - Inventario de kaupamex-docs
     - 7 en ``tests/tools/research/``
     - —
     - Ninguna desde la 1.2.1 (``generated_sections.py``)
   * - I2
     - Clon del predecesor
     - ``--output``
     - —
     - 0, 1
     - Inventario del predecesor (registro histórico)
     - Ninguna
     - Sin pruebas; reproducción de un registro cerrado
     - —
   * - I3
     - Clones
     - —
     - —
     - Código de cada búsqueda
     - Salida completa conservada en su documento
     - Ninguna
     - —
     - —
   * - E1–E4
     - Código fuente, servidores locales, temporales
     - ``--output``/``--json``
     - Procesos y servidores locales en 127.0.0.1
     - 0 (E1, E2, E4); E3 escribe tabla
     - Resultados en ``quality/experiments/``
     - Ninguna (no son código de producción ni los ejecuta pytest, por diseño)
     - —
     - —
   * - C6
     - Raíz documental
     - ``docs/build/html``
     - —
     - Los de Sphinx
     - Sitio
     - 10 en ``tests/documentation/``
     - —
     - Ver V2
   * - T1, T2
     - Ubicaciones reales del usuario (solo huella)
     - Temporales
     - Servidor HTTP local
     - Sesión fallida si cambian datos reales
     - Tabla y JSON por población
     - 4 (``test_real_environment_guard.py``) y 17 (``test_populations.py``)
     - —
     - —

.. _engineering-mechanism-inventory-5-separacion-de-naturalezas-gestion-operativa-y-persistencia-48-a-50:

5. Separación de naturalezas, gestión operativa y persistencia (§48 a §50)
--------------------------------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Naturaleza
     - Contenido en ehangor
     - Ubicación
   * - Producto
     - Paquete y su punto de entrada
     - ``ehangor/``, ``[project.scripts]``
   * - Documentación
     - Conocimiento, normativa, modelos, requisitos, procedimientos
     - ``doc/`` (raíz configurable: ``tools/documentation/layout.py``)
   * - Herramientas
     - Verificadores, orquestador, generadores, instrumentos y experimentos
     - ``tools/<área>/``; órdenes operativas en ``scripts/``; puntos de entrada de Git en ``.githooks/``
   * - Pruebas
     - Del producto y de las herramientas, por población
     - ``tests/<componente>/``, ``tests/tools/<área>/``, ``tests/scripts/``, ``tests/documentation/``
   * - Estado operativo
     - Activación de hooks; estado de la aplicación del usuario
     - ``.git/config`` local; ``state/`` y ``config.toml`` excluidos
   * - Evidencia
     - Registros de cierre, resultados de experimentos
     - ``doc/quality/experiments/``
   * - Artefactos generados
     - Secciones entre marcadores, sitio, builds
     - Secciones comprobadas por V2 y V3; ``docs/build/`` excluido; la build de ffmpeg, fuera del repositorio (ADR-0039)

**Gestión operativa (§49).** Necesidades reales comprobadas: frontera de continuación y pendientes (cubiertas por el :doc:`plan de continuidad </project-management/continuity-plan>`), coordinación de trabajo paralelo (ramas de :doc:`repositorio </project-management/repository-branches>`), registro de ejecuciones (registro de V1 y evidencia versionada). No se encontró una necesidad de sesiones, identidad de ejecutores, asignación o recuperación que los mecanismos existentes no cubran; no se crea infraestructura ni ``.ehangor/``.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Política (§50)
     - Qué
   * - Versionar
     - Código, pruebas, documentación, ``pyproject.toml``, ``uv.lock``, ``.githooks/``, manifiesto de ffmpeg, CSV de datos de tablas generadas, secciones generadas comprobadas
   * - Preservar históricamente
     - Registros de cierre, informes de sucesión, inventario del predecesor, resultados de experimentos; no se reescriben al trasladar herramientas
   * - Generar bajo demanda
     - Sitio Sphinx, resumen de poblaciones (``--population-summary``), registros de V1 que no son de cierre, salidas de E1–E4
   * - Mantener temporalmente
     - Carpetas de fixtures, salidas intermedias de una sesión (fuera del repositorio; no se citan como evidencia)
   * - Excluir de Git
     - ``.venv/``, cachés, ``state/``, ``config.toml``, ``third_party/ffmpeg/*/`` (protección ante una build en la ubicación anterior; ADR-0039), ``docs/build/`` (``.gitignore``)
   * - Eliminar tras cualificar
     - Copias de hooks en ``.git/hooks`` sustituidas por ``core.hooksPath`` (las retira ``install``)

Los datos reales del usuario nunca se guardan en el repositorio; la guarda de T1 hace fallar la sesión si una prueba los cambia.

.. _engineering-mechanism-inventory-6-responsabilidades-mezcladas-35:

6. Responsabilidades mezcladas (§35)
------------------------------------

Criterio: cohesión (una razón de cambio), acoplamiento (qué depende de qué), contrato (veredicto y efectos) y razón de cambio. No se dividió nada por número de líneas.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Hallazgo
     - Criterio
     - Decisión
   * - V2 (antes ``scripts/check_requirements_model.py``) verificaba requisitos y además cumplimiento de instrucciones operativas
     - Responsabilidades distintas (§37): la matriz cambia con cada instrucción, los requisitos con el producto; ninguna comparte código salvo los marcadores
     - ``SPLIT`` → V3 (§7)
   * - ``docs/source/conf.py`` importaba el verificador de requisitos para calcular anclas
     - La construcción documental dependía de una herramienta de requisitos
     - ``SPLIT`` de la convención de anclas → ``tools/documentation/anchors.py``
   * - V2 contenía la mecánica genérica de secciones generadas, necesaria también para V3
     - Duplicación inevitable si se separaba sin extraerla
     - ``SPLIT`` → ``tools/documentation/generated_sections.py``
   * - V2 tenía 18 rutas fijas ``docs/source/…``; D1, V1 y C6 su propia copia o suposición de profundidad
     - Rutas fijas innecesarias (§91)
     - ``ADAPT``: una constante (``layout.py``) y ``--documentation-root``
   * - V2 mezcla aún enlaces (calidad documental), registro de decisiones (gobierno) y plan de E3 (gestión)
     - Siguen ligados a la interpretación del modelo (``defined_identifiers``, ``UseCaseCounts``); separarlos exige una biblioteca del modelo de requisitos
     - ``DEFER`` con condiciones (§8)
   * - V2 genera vistas y verifica
     - Solo modifica documentos con ``--write``, dentro de marcas, sin alterar estados
     - Cohesionado: se conserva
   * - R2 combina despacho, activación y política de publicación
     - Una sola razón de cambio (gobierno del repositorio); la validación semántica está en R1
     - Se conserva; las cinco distinciones del §45 están en §9
   * - La prueba de stop-on-error de V1 estaba entre las de R2
     - Población mal atribuida
     - Trasladada a ``tests/tools/verification/``
   * - S1 importa módulos internos del producto y el producto cita su orden en mensajes
     - Acoplamiento en ambos sentidos con una interfaz pública
     - ``PRESERVE``; su traslado exige cambiar mensajes del producto (§9)
   * - D1, I1 y ``generated_sections.py`` reescriben texto entre marcas, cada uno a su manera
     - Duplicación de mecánica (semánticas de salida distintas)
     - ``DEFER`` ``MERGE`` cuando D1 o I1 cambien
   * - V1 orquesta y además registra evidencia
     - El registro describe esa misma ejecución
     - Cohesionado: se conserva

Estado de cada hallazgo tras la instrucción 1.2.1, con sus criterios de cohesión: §13.

.. _engineering-mechanism-inventory-7-matriz-de-disposicion-46:

7. Matriz de disposición (§46)
------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Ubicación en ``cf43cf5``
     - Disposición
     - Ubicación vigente
     - Justificación
   * - P1
     - ``ehangor/__main__.py``
     - ``PRESERVE``
     - Igual
     - Producto, no herramienta
   * - S1
     - ``scripts/acquire_ffmpeg.py``
     - ``PRESERVE`` (traslado ``DEFER``)
     - Igual
     - Su interfaz ``python -m scripts.acquire_ffmpeg`` está en mensajes del producto (``ehangor/ffmpeg_discovery/``, SUP-U01) y en README, LICENSE, ``SOURCE.md``, ADR-0038 y UC-01; trasladarlo cambiaría el producto (§107)
   * - S2
     - ``scripts/windows/validation_campaign.ps1``
     - ``PRESERVE`` + ``ADAPT``
     - Igual
     - Procedimiento operativo del evaluador; solo cambian las dos rutas que invoca
   * - V1
     - ``scripts/run_checks.py``
     - ``MOVE`` + ``REFACTOR`` + ``ADAPT``
     - ``tools/verification/run_checks.py``
     - Orquestación; gates con varios verificadores; registro ampliado (§104, §105)
   * - V2
     - ``scripts/check_requirements_model.py``
     - ``MOVE`` + ``SPLIT`` + ``ADAPT``
     - ``tools/requirements/check_requirements_model.py``
     - Consistencia de requisitos; sale el cumplimiento, las anclas y las secciones generadas
   * - V3
     - (dentro de V2)
     - ``SPLIT``
     - ``tools/governance/check_compliance.py``
     - Control de gestión (§37, §82)
   * - D1
     - ``scripts/experiments/document_disposition.py``
     - ``MOVE`` + ``ADAPT``
     - ``tools/documentation/document_disposition.py``
     - Herramienta documental, no experimento
   * - R1
     - ``scripts/check_commit_message.py``
     - ``MOVE``
     - ``tools/repository/check_commit_message.py``
     - Convención Git
   * - R2
     - ``scripts/git_hooks.py``
     - ``MOVE`` + ``REFACTOR``
     - ``tools/repository/git_hooks.py``
     - Activación con ``core.hooksPath`` (§9)
   * - R3, R4
     - ``scripts/hooks/``
     - ``MOVE`` + ``ADAPT``
     - ``.githooks/``
     - Puntos de entrada que Git ejecuta directamente
   * - R5
     - Copias en ``.git/hooks``
     - ``SUPERSEDE``
     - ``core.hooksPath = .githooks``
     - Las copias quedaban desactualizadas
   * - I1
     - ``scripts/experiments/reference_inventory.py``
     - ``MOVE``
     - ``tools/research/``
     - Instrumento de investigación
   * - I2
     - ``scripts/experiments/predecessor_disposition.py``
     - ``MOVE``
     - ``tools/research/``
     - Inventario de un repositorio externo; su tabla de correspondencia no cambia (registro histórico)
   * - I3
     - ``scripts/experiments/android_17_absence_searches.sh``
     - ``MOVE``
     - ``tools/research/``
     - Instrumento de investigación
   * - E1–E4
     - ``scripts/experiments/``
     - ``MOVE``
     - ``tools/experiments/``
     - Experimentos reproducibles
   * - C1–C5, C7
     - ``pyproject.toml``, ``.gitignore``
     - ``PRESERVE`` (+ ``ADAPT`` de rutas: ``mypy files``, comentarios)
     - Igual
     - Configuración vigente
   * - C6
     - ``doc/conf.py``
     - ``ADAPT``
     - Igual
     - Anclas desde ``tools/documentation/``; raíz del repositorio por ``pyproject.toml``
   * - T1
     - ``tests/conftest.py``
     - ``ADAPT``
     - Igual
     - Conteo por población (§53)
   * - T2
     - ``tests/command_line/conftest.py``
     - ``PRESERVE``
     - Igual
     - —

Ningún mecanismo se eliminó (``REMOVE``/``ARCHIVE``: ninguno). Mecanismos trasladados: **14** (V1, V2, D1, R1, R2, R3, R4, I1, I2, I3, E1–E4); además, 8 módulos de pruebas de herramientas. Separados: **1 verificador** (V3) y **2 módulos de apoyo** (anclas, secciones generadas).

.. _engineering-mechanism-inventory-8-responsabilidades-internas-de-checkrequirementsmodelpy-36-a-40:

8. Responsabilidades internas de ``check_requirements_model.py`` (§36 a §40)
----------------------------------------------------------------------------

Población: 113 símbolos de nivel superior en ``cf43cf5`` (``ast`` del archivo: funciones, clases y constantes). Las constantes se agrupan con la función que las usa. «Pruebas» nombra las pruebas por su prefijo en ``tests/tools/requirements/test_check_requirements_model.py`` (salvo indicación). Ninguna función tiene efectos secundarios salvo las marcadas con ``--write``.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Símbolo
     - Responsabilidad
     - Artefactos examinados
     - Dependencias
     - Consumidores
     - Pruebas
     - Ubicación en ``cf43cf5``
     - Disposición
     - Ubicación vigente o candidata
   * - ``DOCUMENTATION`` y 15 rutas de artefactos (``USE_CASE_DIRECTORY`` … ``PLAN``)
     - Localizar artefactos canónicos
     - —
     - ``layout.DOCUMENTATION_ROOT``
     - Todas
     - ``test_the_model_is_verified_under_the_configured_documentation_root``, ``test_a_documentation_root_that_does_not_exist_is_refused``
     - V2
     - ``ADAPT`` (relativas a la raíz)
     - V2 + ``document_path``
   * - ``THIRD_PARTY_DIRECTORY``
     - Apartar material de terceros
     - ``knowledge-base/references/``
     - —
     - ``link_problems``, ``identifier_problems``, ``conf.py``
     - ``test_a_broken_link_in_third_party_material_*``
     - V2
     - ``MOVE``
     - ``layout.THIRD_PARTY_MATERIAL``
   * - ``github_anchor``, ``anchors_of``, ``HEADING``, ``CODE_BLOCK``
     - Convención de anclas
     - Encabezados
     - ``unicodedata``
     - ``link_problems``, ``conf.py``
     - ``tests/tools/documentation/test_anchors.py`` (3)
     - V2
     - ``SPLIT``
     - ``tools/documentation/anchors.py``
   * - ``link_problems``, ``LINK``
     - Enlaces y anclas rotos (calidad documental)
     - Todo Markdown + ``README.md``
     - ``anchors_of``
     - ``main``
     - ``test_a_broken_link_fails``, ``test_a_broken_anchor_fails``
     - V2
     - ``SPLIT`` (1.2.1)
     - D3 ``tools/documentation/check_links.py``, verificador propio del gate ``docs``, con Markdown y RST; las tres pruebas se trasladaron a ``test_check_links.py``
   * - ``REFERENCES``, ``defined_identifiers``, ``identifier_problems``
     - Identificadores citados definidos (UC, BR, SUP, D, R, FR)
     - Catálogos, análisis, riesgos, especificaciones
     - ``functional_requirements``
     - ``main``, ``decision_problems``
     - ``test_an_undefined_identifier_fails``, ``test_audit_findings_*``, ``test_a_cited_fr_must_exist``
     - V2
     - ``PRESERVE``
     - V2
   * - ``RETIRED_RULES``, ``without_section``, ``duplicate_definition_problems``
     - Identificadores únicos en su catálogo
     - Especificaciones, BR, SUP, análisis
     - —
     - ``main``
     - ``test_a_business_rule_defined_twice_fails`` y tres más
     - V2
     - ``PRESERVE``
     - V2
   * - ``section``
     - Extraer una sección ``##``
     - Markdown
     - —
     - Varias
     - Indirectas
     - V2
     - ``PRESERVE``
     - V2
   * - ``FLOW_STATES``, ``FLOW_STATE``, ``FLOW``, ``flow_state``
     - Estado explícito de flujos
     - Especificaciones
     - —
     - ``use_case_counts``
     - ``test_flow_state_comes_only_*``, ``test_a_flow_without_a_mark_fails``
     - V2
     - ``PRESERVE``
     - V2
   * - ``UseCaseCounts``, ``use_case_counts``, ``use_case_rows``
     - Interpretar una especificación de UC
     - Especificaciones
     - ``flow_state``, ``section``
     - Matrices, diseño, plan
     - Indirectas en casi todas
     - V2
     - ``PRESERVE``
     - V2 (núcleo del modelo)
   * - ``MATRIX_START/END``, ``completeness_matrix``, ``matrix_problems``
     - Generar y comprobar la matriz de completitud
     - ``use-case-model.md``
     - ``generated_section_problems``
     - ``main``
     - ``test_the_generated_matrix_*``, ``test_an_outdated_matrix_*``
     - V2
     - ``PRESERVE``
     - V2
   * - ``generated_section_problems``
     - Comparar o reescribir una sección entre marcas (``--write``)
     - Documento indicado
     - —
     - V2, V3
     - ``tests/tools/documentation/test_generated_sections.py`` (4)
     - V2
     - ``SPLIT``
     - ``tools/documentation/generated_sections.py``
   * - ``marked_rows``
     - Filas de una tabla entre marcas
     - Documento indicado
     - —
     - Plan, decisiones, V3
     - Ídem
     - V2
     - ``SPLIT``
     - Ídem
   * - ``FunctionalRequirement``, ``STEP``, ``SYSTEM_STEP``, ``INLINE_LINK``, ``functional_requirements``, ``functional_requirements_catalog``, ``functional_problems``
     - Derivar el catálogo **preliminar** de FR (§40)
     - Flujos básicos
     - ``use_case_counts``
     - ``main``, ``defined_identifiers``, trazabilidad
     - ``test_fr_are_derived_only_*``, ``test_an_outdated_fr_catalog_*``, ``test_a_fr_catalog_without_markers_fails``
     - V2
     - ``PRESERVE``
     - V2 (no produce FR aprobados ni renumera)
   * - ``UC_RANGE``, ``use_cases_in``, ``relation_rows``, ``related``, ``TraceabilityRow``, ``traceability_rows``, ``traceability_matrix``, ``traceability_problems``
     - Trazabilidad descendente y su matriz
     - BReq, procesos, capacidades
     - ``use_case_rows``, ``generated_section_problems``
     - ``main``
     - ``test_the_traceability_matrix_*``, ``test_ranges_*``, ``test_a_use_case_without_capability_fails``
     - V2
     - ``PRESERVE``
     - V2
   * - ``marked_table_rows``, ``coverage_problems``, ``design_problems`` y estados de diseño y plataforma
     - Realización y aplicabilidad por plataforma de cada UC
     - ``architecture/target-architecture-and-evolution.rst``
     - ``use_case_rows``
     - ``main``
     - ``test_the_design_tables_*``, ``test_available_on_windows_requires_*``
     - V2
     - ``PRESERVE``
     - V2 (consistencia requisitos→diseño)
   * - ``COMPLIANCE``, ``OBLIGATION_TABLE``, ``SCOPES_*``, ``OBLIGATION_ID``, ``COMPLIANCE_STATES``, ``NOT_APPLICABLE_STATE``, ``consolidated_state``, ``compliance_scopes``, ``obligation_row_problems``, ``compliance_problems``
     - Cumplimiento de instrucciones operativas
     - ``compliance-matrix.md``
     - ``generated_section_problems``, ``marked_rows``
     - ``main``
     - 12 pruebas, trasladadas y ampliadas a 45 en ``tests/tools/governance/``
     - V2
     - ``SPLIT``
     - V3
   * - ``has_cycle``, ``dependency_problems``, ``pending_identifiers``, ``planning_context``, ``planning_row_problems``, ``flow_coverage_problems``, ``candidate_flows``, ``candidate_planning_problems``, ``use_case_coverage_problems``, ``plan_problems``, ``proposal_problems`` y estados de planificación
     - Cobertura del plan de E3 (gestión) y propuestas frente a aprobados
     - Plan de E3, hoja de ruta, registro de decisiones, BR, SUP
     - ``use_case_rows``, ``marked_rows``
     - ``main``
     - ``test_the_e3_plan_*``, ``test_each_planning_state_*``, ``test_a_proposal_is_not_mixed_*`` y otras
     - V2
     - ``SPLIT`` (1.2.1) + ``MOVE`` ``DEFER``
     - ``tools/requirements/iteration_plan.py`` (módulo); traslado a ``tools/governance/`` propuesto a su responsable (§13)
   * - ``DECISION``, ``DECISION_TABLE``, ``DECISION_STATES``, ``decision_problems``
     - Registro de decisiones completo (gobierno)
     - ``governance.md``, análisis
     - ``defined_identifiers``, ``marked_rows``
     - ``main``
     - ``test_the_decision_register_*``, ``test_a_missing_decision_register_fails``
     - V2
     - ``SPLIT`` (1.2.1) + ``MOVE`` ``DEFER``
     - ``tools/requirements/decision_register.py`` (módulo); traslado a ``tools/governance/`` propuesto (§13)
   * - ``REFUSED``, ``REQUIRED_INPUTS``, ``refusal_reasons``
     - Rehusar sin población
     - README, raíz, especificaciones, modelo
     - —
     - ``main``
     - ``test_an_empty_root_*``, ``test_an_empty_use_case_population_*`` y dos más
     - V2
     - ``ADAPT`` (``REQUIRED_INPUTS`` pasa a la función)
     - V2
   * - ``main``
     - Interfaz, orden de comprobaciones y veredicto
     - —
     - Todas
     - V1, usuario
     - ``test_a_coherent_model_passes``
     - V2
     - ``ADAPT`` (``--documentation-root``)
     - V2

**1.2.1:** la interpretación (``section``, ``flow_state``, ``use_case_counts``, ``defined_identifiers``, ``functional_requirements``, ``relation_rows``, ``marked_table_rows``, ``pending_identifiers``) pasó a V4 ``requirements_sources.py``, que lee la estructura común en vez del texto Markdown; la generación de vistas, a ``View`` de ``generated_sections.py``. Preservación medida en §12.3.

Preservación demostrada: la salida del verificador sobre el repositorio es idéntica antes y después (salvo la línea de enlaces durante el traslado), las 83 pruebas de ``cf43cf5`` siguen existiendo (69 en V2, 12 trasladadas a V3 y 2 de anclas trasladadas a ``tests/tools/documentation/``) y el gate ``requirements`` sigue fallando ante los mismos defectos porque ejecuta V2 y V3.

.. _engineering-mechanism-inventory-9-organizacion-de-herramientas-41-a-45:

9. Organización de herramientas (§41 a §45)
-------------------------------------------

``tools/``. Se crearon solo los subdirectorios con un mecanismo cuya responsabilidad principal les corresponde: ``documentation``, ``requirements``, ``governance``, ``verification``, ``research``, ``experiments`` y ``repository``. **No se creó** ``tools/dependencies/``: su único candidato (S1) permanece en ``scripts/``. Ningún directorio está vacío. ``tools/`` no tiene ``__init__.py``: son paquetes de espacio de nombres que se ejecutan con ``python -m`` desde la raíz.

``scripts/`` **(§44).** Se conserva con una responsabilidad diferenciada: **órdenes operativas que ejecuta quien instala o valida el producto** (S1 y S2), no herramientas de ingeniería. No hay puntos de entrada duplicados.

``.githooks/`` **(§45).**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Distinción
     - En ehangor
   * - Punto de entrada
     - ``.githooks/commit-msg`` y ``.githooks/pre-push`` (versionados, modo 755)
   * - Mecanismo de verificación
     - R1 (mensaje) y V1 (gates), invocados por R2
   * - Configuración de activación
     - ``core.hooksPath = .githooks`` en ``.git/config`` local, puesto por ``install``; relativo, vale para cada worktree
   * - Política
     - Condiciones de publicación de ``push_problems`` en R2 y el procedimiento del caso de desarrollo
   * - Evidencia de ejecución
     - Mensajes de rechazo y salida de V1; códigos reales

Activación demostrada tras un clon limpio (2026-11-27, clon local de la rama en ``20a0732``, entorno nuevo): antes de ``install``, ``check`` terminó con 1 y un commit con el mensaje inválido «bad subject.» se creó (código 0); ``install`` terminó con 0; después, ``check`` terminó con 0, el mismo mensaje fue rechazado (código 1) y un mensaje válido se aceptó (código 0). La prueba ``test_a_clean_clone_validates_nothing_until_it_activates_the_hooks`` repite esa demostración en cada ejecución de la suite. **Un clon con hooks copiados antes de la 1.2.0 debe ejecutar** ``install`` **una vez**: hasta entonces sus copias llaman a ``scripts.git_hooks``, que ya no existe.

.. _engineering-mechanism-inventory-10-traslados-ejecutados-47:

10. Traslados ejecutados (§47)
------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Paso
     - Cómo se cumplió
   * - \1. Contrato
     - §4
   * - \2. Consumidores
     - ``git grep`` de cada ruta y módulo antiguo en todo el árbol: en ``cf43cf5``, 251 líneas en 100 archivos citaban ``scripts/`` o ``scripts.`` seguidos del nombre de uno de los mecanismos de ``scripts/`` (incluidos S1 y S2, que no se trasladaron)
   * - \3. Rutas dependientes
     - Ídem; más ``HOOK_SOURCES``, ``SCRIPTS`` de las pruebas y ``myst_heading_slug_func``
   * - \4. Importaciones
     - ``scripts.check_commit_message`` (R2), ``scripts.run_checks`` (pruebas de documentación), ``scripts.check_requirements_model.github_anchor`` (C6)
   * - \5. Pruebas
     - Las 8 pruebas de herramientas, trasladadas a ``tests/tools/<área>/``, ``tests/scripts/`` y ``tests/documentation/``
   * - \6. Documentación
     - 58 documentos con líneas que citaban rutas trasladadas; los registros históricos se conservan
   * - \7. Efectos secundarios
     - §4.2
   * - \8. Disposición
     - §7
   * - \9. Línea base
     - ``pytest`` en ``cf43cf5``: 689 satisfactorias, 2 omitidas, 15 deseleccionadas (706 recogidas); verificador del modelo: OK
   * - \10. Cambio
     - Commits de solo ``git mv`` separados de los de contenido
   * - \11. Referencias
     - Commits de rutas en código y en documentos
   * - \12. Comprobaciones
     - Suites acotadas en cada paso; las siete al final
   * - \13. Evidencia
     - Este documento y los controles de anulación del :ref:`modelo de verificación <quality-verification-model-11-infraestructura-de-verificacion-120>`

Las pruebas del producto no cambiaron: la población ``product`` tiene 561 pruebas recogidas, las mismas que en ``cf43cf5`` (706 − 145 de herramientas y reglas de dependencias).

.. _engineering-mechanism-inventory-11-pendientes:

11. Pendientes
--------------

- Trasladar ``iteration_plan.py`` y ``decision_register.py`` a ``tools/governance/`` (responsable: agente de obligaciones; §13, fila 5). No se movieron porque ``tools/governance/`` tiene otro responsable en la 1.2.1. **1.3.0:** la conversión no lo necesita (§15.7); sigue diferido.
- Adaptar a RST el verificador de cumplimiento V3: hecho en la 1.2.1 (``2a19894``; lee la matriz con los lectores comunes y escribe sus vistas en el formato del documento, §12.2 y §12.3); la matriz no se convierte en esta instrucción.
- Trasladar S1 a ``tools/dependencies/`` solo si se decide cambiar los mensajes del producto que citan su orden.
- Probar en Windows las dos rutas cambiadas en S2 durante la próxima campaña autorizada.
- Condiciones del estándar RST que solo admiten revisión (§15.2).
- Disposición de I2 propuesta a su responsable (§15.3).

.. _engineering-mechanism-inventory-12-infraestructura-de-lectura-rst-121-62-a-76:

12. Infraestructura de lectura RST (1.2.1, §62 a §76)
-----------------------------------------------------

12.1 Responsabilidades separadas (§64)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Responsabilidad
     - Mecanismo
     - Contrato
   * - Resolución de raíz documental
     - ``layout.py`` (``DOCUMENTATION_ROOT``) y ``--documentation-root``
     - Una constante; las rutas canónicas son relativas a ella
   * - Resolución de artefacto y lectura
     - ``source_documents.py``
     - Un artefacto se nombra sin sufijo y se resuelve a su documento ``.rst``; si solo existe con otro sufijo (``.md`` incluido desde la 1.4.0), rehúsa (``UnresolvedSourceError``)
   * - Interpretación de formato
     - ``rst_reader.py`` (documentos); ``readme_reader.py`` (enlaces y anclas de ``README.md``, 1.4.0); hasta la 1.4.0 también ``markdown_reader.py``
     - Producen ``DocumentStructure``; un documento que no se puede interpretar lanza ``InterpretationError`` (veredicto 2)
   * - Representación estructurada
     - ``document_structure.py``
     - Título, campos, encabezados, listas de primer nivel, tablas, regiones entre marcas, referencias, anclas, etiquetas, términos, negritas; texto en línea con ``source`` y segmentos neutrales
   * - Extracción de artefactos
     - V4 ``requirements_sources.py``
     - ``UseCaseCounts``, ``FunctionalRequirement``, identificadores definidos, filas de relaciones y de tablas; rehúsa si una tabla consumida no es uniforme
   * - Validación estructural y semántica
     - V2, ``iteration_plan.py``, ``decision_register.py``, D3
     - Mismas reglas y mensajes que antes, más las cuatro nuevas de §12.3
   * - Generación de vistas
     - ``generated_sections.py`` (``View``, ``render_view``, ``replace_between_markers``)
     - Tabla con barras o ``list-table`` según el documento de destino; determinista; solo entre marcas
   * - Construcción Sphinx
     - ``conf.py`` (sufijos ``.md`` y ``.rst``), gate ``docs``
     - La raíz actual no tiene ``.rst``; los fixtures RST se construyen con la misma configuración

No hay un lector único ni una plataforma documental: cada consumidor usa la estructura común y solo lo que necesita.

12.2 Qué lee cada mecanismo (§63, §65)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Mecanismo
     - Entradas (rutas sin sufijo, relativas a la raíz)
     - Estructura Markdown que lee
     - Equivalente RST
     - Salidas y efectos
   * - V2 + V4 (UC)
     - ``requirements/use-cases/uc-NN-*``
     - Título ``# UC-NN``; campos ``- **Estado:**``, ``- **Verificación:**`` de la lista de cabecera; lista numerada de «Flujo básico»; viñetas ``- **AN.**`` [estado: …]\`\` de «Flujos alternativos» y «Excepciones»; lista numerada de «Criterios de aceptación»; negrita «Windows»
     - Título con ``=``; lista de campos tras el título; ``1.`` explícito; viñeta con negrita y literal :literal:`\`\`[estado: …]\`\``; ``include`` resuelto
     - Conteos, problemas (sin título o Estado, título distinto del archivo, flujo básico sin pasos, marca inválida)
   * - V4 (catálogos)
     - ``requirements/use-case-model``, ``business-rules`` (por sección), ``supplementary-specification``, ``requirements-analysis``, ``project-management/risk-list``
     - Filas de tabla con barras cuya primera celda es ``UC-NN``, ``BR-NN``, ``SUP-XNN``, ``D-N``, ``R-NN``; encabezados ``### D-N.``; secciones ``## N. Reglas …``
     - ``list-table`` (cualquier tabla de docutils); subsección ``~`` para ``D-N.``
     - Identificadores definidos y duplicados
   * - V4 (relaciones)
     - ``requirements/business-requirements``, ``analysis/processes``, ``analysis/capabilities``
     - Filas ``BReq-N``, ``PN``, ``CN``; UC citados (y rangos «UC-NN a UC-MM») en el resto de la fila
     - Ídem en ``list-table``
     - Matriz de trazabilidad
   * - V2 (diseño), ``iteration_plan.py``, ``decision_register.py``
     - ``architecture/target-architecture-and-evolution``, ``project-management/iteration-plan-e3``, ``project-management/governance``, ``product/product-roadmap``
     - Tablas entre ``<!-- nombre:start -->`` y ``<!-- nombre:end -->``; filas ``HN.``
     - Tablas entre comentarios ``.. nombre:start`` / ``.. nombre:end``
     - Problemas de cobertura y estados
   * - V2 (vistas)
     - ``use-case-model``, ``functional-requirements``, ``traceability``
     - Contenido entre marcas comparado con el calculado
     - Ídem con ``list-table``
     - Con ``--write``, reescribe entre marcas en el formato del documento
   * - V2 (referencias)
     - Todos los documentos propios ``.md`` y ``.rst``
     - Identificadores en el texto (expresiones de ``REFERENCES``)
     - Las mismas: son símbolos, no marcas de formato
     - ``undefined …``
   * - D3
     - Todos los documentos y ``README.md``
     - Enlaces Markdown con ruta y ancla, fuera de bloques de código; anclas de GitHub
     - ``:doc:``, ``:ref:`` (etiquetas globales), ``:term:`` (glosario), enlaces con URI relativa
     - Problemas propios y de terceros
   * - D1
     - ``git ls-files`` de la raíz, CSV
     - Enlaces Markdown
     - ``:doc:`` y enlaces relativos de RST (1.2.1)
     - Tabla de disposición (Markdown o RST)
   * - I1
     - Árbol del commit de referencia, CSV
     - —
     - —
     - Inventario (Markdown o RST)
   * - D2
     - Documentos de la raíz
     - Bloques ``{toctree}`` de MyST
     - ``.. toctree::``
     - Entradas rotas, huérfanos
   * - V3
     - ``project-management/compliance-matrix.md`` (ruta con sufijo)
     - ``marked_rows`` sobre texto: tablas entre ``compliance-obligations``, ``compliance-changes``, ``compliance-criteria``, vista ``compliance-scopes`` (escrita con ``generated_section_problems`` en Markdown)
     - Lectores comunes (``source_documents``): tablas de las regiones ``compliance-*`` y tabla de correspondencia por su encabezado; vistas con ``view_problems`` en el formato del documento (``2a19894``)
     - Problemas; vista por ámbitos con ``--write``

Necesitan soporte RST para migrar sin pérdida: todos los de la tabla salvo I1 (sus entradas no son documentos) y D2 (ya lee RST). V3 lee RST desde ``2a19894``.

12.3 Cualificación por mecanismo (§76)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Mecanismo
     - Soporte equivalente
     - Pruebas discriminantes
     - Límites
     - Correspondencia con artefactos reales
     - Preservación
     - Contrato
     - Estado
   * - V2 + V4
     - UC, flujos, estados, criterios, BR, SUP, D, R, BReq, procesos, capacidades, horizontes, tablas entre marcas, vistas
     - 15 de equivalencia, 36 negativos, 71 del verificador
     - §12.4
     - Diferencial completo sobre ``docs/source`` (abajo) y prueba de lectura sin pérdida contra conteos del texto
     - Salida y vistas idénticas; 0 diferencias semánticas
     - Docstrings de V2 y V4; 0/1/2
     - Cualificado
   * - D3
     - Enlaces, anclas, ``:ref:``, ``:doc:``, ``:term:``, etiquetas duplicadas
     - 14
     - ``:ref:`` y ``:doc:`` contra la población, sin resolución de Sphinx
     - ``docs/source``: 0 rotos, 11 de terceros, igual que antes
     - Mismos mensajes y conteos
     - 0/1/2
     - Cualificado
   * - Generación de vistas (V2, D1, I1)
     - Tabla con barras y ``list-table``; marcas de los dos formatos; conversión de código, negrita y cursiva
     - 7 de ``test_generated_sections.py``, 3 de equivalencia de vistas, 1 de D1, 1 de I1
     - Las referencias se reducen a texto en las celdas
     - D1 e I1 byte a byte iguales sobre sus datos reales; las tres vistas del modelo, iguales a las publicadas
     - Determinismo comprobado (dos escrituras iguales)
     - §11.4 del modelo de verificación
     - Cualificado
   * - D1 (medición)
     - Formato y referencias de RST
     - 1
     - ``:ref:`` no cuenta como referencia entre documentos
     - Salida idéntica sobre ``docs/source``
     - —
     - 0/1/2
     - Cualificado
   * - Construcción
     - ``.rst`` en ``conf.py``; raíz ``doc`` temporal con referencias, navegación, directivas, inclusión, etiquetas, términos, recursos
     - 10 de construcción RST
     - No se construye una raíz real en RST
     - Fixture del modelo
     - La construcción vigente no cambia (gate ``docs``)
     - Gate ``docs``
     - Cualificado
   * - V3
     - Matriz en Markdown o RST por los lectores comunes; vistas en el formato del documento (``2a19894``)
     - Equivalencia, negativos y controles R19 a R22 en ``tests/tools/governance/`` (:doc:`matriz, §5.4 </project-management/compliance-matrix>`)
     - Rehúsa una matriz en dos formatos, en formato no reconocido o con tabla no uniforme; no existe matriz real en RST
     - Matriz real en Markdown: 543 obligaciones, OK
     - Misma población y mismos problemas sobre la matriz Markdown
     - 0/1/2
     - Cualificado

Diferencial sobre ``docs/source`` (2026-11-28, ``267451a`` frente al árbol de esta rama, script fuera del repositorio): casos de uso con todos sus conteos, flujos pendientes y propuestos, 133 FR con su capacidad, identificadores definidos, duplicados, referencias no definidas, enlaces, trazabilidad, identificadores pendientes, horizontes, filas del plan y del registro, y el texto de las tres vistas: **idénticos**. Única diferencia: las celdas de las tablas de diseño se comparan sin las comillas invertidas del código (texto neutral), sin efecto en ninguna regla. Poblaciones: 43 UC (41 especificaciones), 437 flujos (41 básicos y 396 alternativos o de excepción), 213 pasos, 133 FR, 137 criterios, 55 BR, 76 SUP, 28 D, 42 R.

12.4 Límites declarados
~~~~~~~~~~~~~~~~~~~~~~~

- (Hasta la 1.4.0; retirado, §15.9.) El lector Markdown interpretaba el subconjunto que fija el contrato del verificador (encabezados ATX, lista de cabecera, listas en la columna 0, tablas con barras, marcas HTML), no CommonMark ni MyST; la construcción interpreta lo publicado. Una tabla Markdown es inválida solo si su separador no tiene tantas celdas como el encabezado (regla de GitHub): ``SUP-U06`` de ``requirements/supplementary-specification.md`` tiene una celda de más, que GitHub descarta y el verificador conserva.
- El lector RST usa docutils con sustitutos de ``toctree``, ``glossary``, ``code-block``, ``literalinclude``, ``only`` y de los roles ``ref``, ``doc``, ``term``: conserva el destino, no lo resuelve. Cualquier otra directiva o rol, y todo aviso de docutils, rehúsa.
- La marca de estado de un flujo en RST es un literal (:literal:`\`\`[estado: …]\`\``); con comillas simples es una referencia de título y no cuenta (prueba negativa). Es una decisión de representación que el estándar RST (§7, R14) aún no fija con esa precisión: dependencia anotada para la revisión normativa.
- Condiciones del estándar RST: el lector acepta cualquier forma válida de docutils; desde la 1.3.0, D3 (con ``rst_standard.py``) comprueba en cada documento propio en RST la parte automática de R1, R2, R3, R6 y R15 (§15.2). Lo que no admite criterio automático (campos por familia, estabilidad de la etiqueta al mover, tablas de catálogo fuera de marcas, números citados) queda en revisión o en la comparación de la conversión.
- El lector RST conserva ``:download:`` (1.3.0) como referencia ``download``; D3 exige que el archivo exista.

12.5 Compatibilidad durante la transición (§74)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

El soporte de los dos formatos es transitorio: un artefacto existe en un solo formato (la resolución rehúsa los duplicados), no hay catálogos paralelos, y ``.md`` dejará de ser un sufijo reconocido para documentos propios cuando la raíz esté en RST y se cumplan las condiciones de la :ref:`estrategia documental, §5 <engineering-documentation-strategy-5-condiciones-para-migrar-y-para-retirar-originales>`. La orden de comparación de V4 es el instrumento para demostrar, documento a documento, que una conversión conserva la representación.

12.6 Población de tipos documentales (1.3.0, §66)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Los 17 tipos documentales cuya estructura lee algún verificador o generador, y la clase de documento de cada uno. Todos tenían soporte RST cualificado antes de convertirse (§12.3 y §15) y la comparación de su lote los dio equivalentes (estrategia documental, §22). Los demás documentos son **narrativos**, **plantillas**, **evidencia** o **configuración**: no tienen lector semántico especializado (1.3.0, §66 y §86) y se verifican con ``check_links``, ``check_toctree``, ``rst_standard`` (R1, R2, R3, R6, R15) y la construcción real de Sphinx.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Tipo documental
     - Clase (§66)
     - Mecanismo que lo interpreta
     - Lote
   * - Especificación de caso de uso (41)
     - Catálogo estructurado
     - V2 + V4 (UC)
     - F
   * - Modelo de casos de uso
     - Catálogo estructurado con vista generada
     - V4, V2 (vistas)
     - F
   * - Reglas de negocio
     - Catálogo estructurado
     - V4
     - F
   * - Especificación suplementaria
     - Catálogo estructurado
     - V4
     - F
   * - Análisis de requisitos (decisiones ``D-N``)
     - Catálogo estructurado y registro
     - V4
     - F
   * - Lista de riesgos
     - Registro
     - V4
     - C
   * - Requisitos de negocio
     - Catálogo estructurado
     - V4 (relaciones)
     - F
   * - Procesos
     - Modelo
     - V4 (relaciones)
     - E
   * - Capacidades
     - Modelo
     - V4 (relaciones)
     - E
   * - Arquitectura objetivo (tablas de diseño)
     - Modelo con regiones marcadas
     - V2 (diseño)
     - E
   * - Plan de iteración E3
     - Registro con regiones marcadas
     - ``iteration_plan.py``
     - C
   * - Gobierno (registro de decisiones)
     - Registro con regiones marcadas
     - ``decision_register.py``
     - C
   * - Hoja de ruta del producto
     - Registro con regiones marcadas
     - V2
     - E
   * - Catálogo de FR preliminares
     - Vista generada
     - V2 (vistas)
     - F
   * - Trazabilidad
     - Vista generada y registro de hallazgos
     - V2 (vistas), V4
     - F
   * - Matriz de cumplimiento
     - Matriz con regiones y vista generada
     - V3
     - C
   * - Matriz de disposición e inventario de kaupamex
     - Vista generada desde datos (CSV)
     - D1, I1
     - D, B

13. Responsabilidades mezcladas: reconciliación (1.2.1, §77 a §81)
------------------------------------------------------------------

Población: las 11 filas del §6 más una encontrada en esta instrucción (fila 12). Criterios del §79 por fila.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - #
     - Hallazgo (§6)
     - Responsabilidad y razón de cambio
     - Consumidores
     - Dependencias
     - Entradas → salidas; efectos
     - Pruebas
     - Contrato y relación
     - Disposición 1.2.1
   * - 1
     - V2 verificaba cumplimiento
     - Matriz de cumplimiento: cambia con cada instrucción
     - V1
     - ``generated_sections``, módulos ``compliance_*``
     - Matriz → problemas; ``--write`` en la vista
     - 141 de gobierno
     - 0/1/2; V3
     - ``PRESERVE`` (resuelto en la 1.2.0)
   * - 2
     - ``conf.py`` importaba el verificador para anclas
     - Convención de anclas: cambia con la de GitHub
     - ``conf.py``, D3
     - ``unicodedata``
     - Encabezado → ancla
     - 3
     - ``anchors.py``
     - ``PRESERVE`` (resuelto)
   * - 3
     - Mecánica de secciones generadas dentro de V2
     - Escribir y comparar vistas entre marcas
     - V2, V3, D1, I1
     - ``document_structure``
     - Vista → texto; reescritura solo entre marcas
     - 7
     - ``generated_sections.py``
     - ``ADAPT`` (1.2.1): vistas en Markdown o RST
   * - 4
     - Rutas fijas
     - Localizar artefactos
     - V2, V4, D1, D3, V1, ``conf.py``
     - ``layout.py``
     - Raíz + nombre sin sufijo → documento
     - 2 de raíz configurable, 5 de resolución
     - ``source_documents.resolve``
     - ``ADAPT`` (1.2.1): sin sufijo
   * - 5
     - V2 mezclaba enlaces, decisiones y plan
     - Enlaces: calidad documental; registro: gobierno; plan: gestión
     - V1
     - V4 (biblioteca del modelo, condición del §8 cumplida)
     - Documentos → problemas
     - 14 (D3); las del plan y el registro siguen en ``test_check_requirements_model.py``
     - D3 en el gate ``docs``; módulos ``iteration_plan.py``, ``decision_register.py``
     - ``SPLIT`` ejecutado; ``MOVE`` a ``tools/governance/`` ``DEFER`` (otro responsable)
   * - 6
     - V2 genera vistas y verifica
     - Ambas derivan del mismo cálculo; ``--write`` solo entre marcas
     - V1, usuario
     - V4, ``generated_sections``
     - —
     - Vistas de equivalencia
     - —
     - ``PRESERVE``: cohesión demostrada (una razón de cambio: el modelo)
   * - 7
     - R2: despacho, activación y política
     - Gobierno del repositorio
     - Git, usuario
     - R1, V1
     - —
     - 15
     - §9
     - ``PRESERVE``
   * - 8
     - Prueba de stop-on-error mal atribuida
     - —
     - —
     - —
     - —
     - —
     - —
     - ``PRESERVE`` (trasladada en la 1.2.0)
   * - 9
     - S1 importa módulos internos del producto
     - Obtener la build: cambia con el manifiesto
     - Usuario, producto (mensajes)
     - Producto
     - Manifiesto → build verificada
     - 12 + 12 dependientes de ffmpeg
     - §4
     - ``DEFER``: moverla exige cambiar mensajes del producto
   * - 10
     - D1, I1 y ``generated_sections.py`` reescribían entre marcas cada uno a su manera
     - Escritura entre marcas
     - D1, I1, V2, V3
     - —
     - —
     - 7 + 1 + 1
     - ``replace_between_markers``
     - ``MERGE`` ejecutado (salidas byte a byte iguales)
   * - 11
     - V1 orquesta y registra
     - El registro describe la misma ejecución
     - Usuario, R4
     - —
     - —
     - 8
     - —
     - ``PRESERVE``
   * - 12
     - V2 mezclaba lectura de archivos, interpretación de Markdown, extracción, validación y escritura de tablas
     - Cada una cambia por un motivo distinto (formato, artefacto, regla, vista)
     - V2, D3, D1
     - docutils (lector RST)
     - §12.1
     - Lectores 14, equivalencia 15, negativos 36
     - §12.1
     - ``SPLIT`` ejecutado (1.2.1)

**Resultado:** 12 hallazgos; resueltos o con cohesión demostrada 10 (1, 2, 3, 4, 6, 7, 8, 10, 11, 12); con traslado diferido 2 (5, por responsable ajeno; 9, porque cambiaría el producto). Ninguna responsabilidad tiene dos implementaciones.

14. Organización e independencia (1.2.1, §82, §83, §116)
--------------------------------------------------------

- ``scripts/`` conserva S1 y S2: son órdenes que opera quien instala o valida el producto, citadas por el producto (S1) o por el evaluador (S2). No se trasladó nada más a ``tools/``.
- Ningún mecanismo propio necesita los clones de Thyrox, Kaupamex o Sphinx: las pruebas usan fixtures en ``tests/`` y carpetas temporales; I1 solo lee un clon cuando se le pasa con ``--repository``. El lector RST usa docutils y la construcción Sphinx, dependencias declaradas en ``uv.lock``; ``types-docutils`` (0.21) se añadió al grupo ``dev`` para el gate ``types``.
- FFmpeg: las 12 pruebas que dependen de ffmpeg llevan el marcador ``ffmpeg`` (regla en ``tests/populations.py``) y se cuentan aparte; la adquisición reproducible con S1 está en el :ref:`modelo de verificación, §12.6 <quality-verification-model-126-ffmpeg-116>`.

.. _engineering-mechanism-inventory-15-conversion-a-rst-mecanismos-y-condiciones-130-63-a-69-83-a-87-91-100:

15. Conversión a RST: mecanismos y condiciones (1.3.0, §63 a §69, §83 a §87, §91, §100)
---------------------------------------------------------------------------------------

Hechos medidos el 2026-11-28 en la rama ``ws/rsttools`` (raíz ``docs/source`` de la rama de trabajo integrada en ``951c7cf``), con las órdenes citadas. Ningún documento canónico se convirtió en el repositorio: la conversión real la hace la coordinación por lotes.

15.1 Convertidor (D8): elección y límites (§40, §83, §87)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Alternativa
     - Comprobado
     - Resultado
   * - pandoc 3.1.3 (``-f gfm -t rst --wrap=none``) más un filtro
     - Sobre ``requirements/use-cases/uc-01-…``: 11 líneas de tabla de rejilla (``+---``, R15), título sin línea encima (R1), lista de cabecera como viñetas (R2), 7 enlaces con destino ``.md``
     - El filtro tendría que reescribir encabezados, tablas, campos, enlaces, marcas y bloques ``{toctree}``: sería el convertidor. pandoc no está en ``uv.lock`` (no reproducible en el entorno fijado) y su lectura de Markdown no es la de MyST
   * - Árbol de ``markdown-it`` con la configuración de MyST (``myst_parser.parsers.mdit.create_md_parser``, ``colon_fence``)
     - Las 178 conversiones del piloto (§15.5)
     - **Elegida** (``IMPLEMENT`` sobre ``PRESERVE`` del analizador): interpreta lo que hoy se publica, está fijado en ``uv.lock`` y produce directamente la forma del estándar

Forma producida y reglas: docstring de ``convert_markdown.py``. Etiquetas con el esquema de la :doc:`estrategia documental, §19 </engineering/documentation-strategy>` (``slug_label``, parametrizable con ``--label-scheme``): en el piloto, las 607 etiquetas de ``quality/experiments/rst-label-map.csv`` marcadas para convertir aparecen todas, más 15 de anclas citadas por documentos cambiados después de generar esa tabla (conviene regenerarla sobre el árbol que se convierta). Instrumento **de migración**: tiene pruebas suficientes para su contrato (18), no es gate y su retirada la decide la coordinación al terminar.

**Límites declarados.** RST no anida marcas en línea: el código o la cursiva dentro de una negrita o de un enlace pasan a texto de esa negrita o de ese enlace, y una negrita que contiene un enlace se parte alrededor de él (se pierde el realce del texto del enlace, no la referencia: 23 diferencias aceptadas del piloto, categoría S1). ``***x***`` conserva la marca exterior (1, S4). Un literal en línea no puede empezar ni terminar con espacio: el espacio queda fuera del literal. Una tabla con encabezado y sin filas no es representable con ``list-table``.

**Defectos de origen que rehúsa** (código 2, sin escribir): filas con más celdas que el encabezado (la publicación las recorta; el verificador las conserva), líneas de tabla sin fila separadora (la publicación las muestra como párrafo), texto pegado a una tabla (la publicación lo convierte en fila) y marcadores ``<x>`` que markdown-it toma por HTML (la publicación no los muestra; ``<s>`` tacha el texto). Sobre el árbol integrado: 12 avisos en 11 documentos (``convert_markdown --dry-run``, código 2). Los dos de documentos de esta autoridad se corrigieron en ``2d48408``; las correcciones de los demás se entregan como propuesta a la coordinación.

15.2 Condiciones R1, R2, R3, R6, R14 y R15 (§64)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Significado: :ref:`estándar de representación RST, §16 <standards-rst-representation-16-condiciones-y-verificacion>`. Ninguna era observable antes: 0 documentos propios en RST.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Responsabilidad
     - Necesidad
     - Aplicabilidad
     - Mecanismo
     - Limitación
     - Verificación
     - Artefactos
     - Dependencia de la conversión
   * - R1
     - Quien convierte o escribe RST; D3
     - Una forma de encabezado para que los niveles y la comparación sean fiables
     - Documentos propios en RST
     - D8 la produce; D3 (``rst_standard._r1``) la comprueba sobre el subrayado de cada encabezado del árbol
     - No examina encabezados de archivos incluidos
     - Automática integrada (gate ``docs``)
     - Todos los ``.rst`` propios
     - Rige desde el primer ``.rst``; el piloto: 0 problemas
   * - R2
     - Ídem
     - Metadatos visibles y leídos por los verificadores
     - Ídem
     - D8 convierte la lista de cabecera en campos; D3 comprueba que la lista de campos sigue al título y que no hay ``.. meta::``
     - Qué campos exige cada familia: la familia no consta en el documento
     - Automática (posición, ``meta``); revisión (campos por familia)
     - Ídem
     - Ídem
   * - R3
     - Ídem
     - Identidad que sobrevive a los movimientos
     - Ídem
     - D8 pone la etiqueta del documento; D3 comprueba que existe antes del título
     - Su estabilidad al mover no es observable en un solo árbol
     - Automática (existencia); revisión o comparación de etiquetas antes y después del traslado (estabilidad)
     - Ídem
     - La etiqueta se fija al convertir; el traslado posterior no la cambia
   * - R6
     - Ídem
     - Una forma de tabla para el lector y los generadores
     - Tablas leídas por verificadores o generadores
     - D8 escribe toda tabla como ``list-table``; D3 exige ``list-table`` en las secciones generadas
     - Las tablas de catálogo fuera de marcas no se distinguen por sí mismas
     - Automática en secciones generadas; comparación estructural (D9) para los catálogos convertidos
     - Catálogos de requisitos, matriz de cumplimiento, vistas
     - Ídem
   * - R14
     - Quien convierte; D9
     - Los pasos citados por número y las marcas ``[estado: …]`` deben conservarse
     - Listas numeradas citadas; marcas leídas por el verificador
     - D8 escribe números explícitos y las marcas como literal; D9 compara números y textos de cada lista y el modelo de requisitos
     - «Cuando otro texto cita el número» es semántico
     - Automática por equivalencia al convertir; revisión para listas nuevas con ``#.``
     - Casos de uso (pasos, criterios, flujos)
     - Solo al convertir o editar
   * - R15
     - Quien convierte o escribe RST; D3
     - Tablas comparables en un diff
     - Documentos propios en RST
     - D8 no las produce; D3 rechaza bordes ``+---+`` fuera de bloques literales
     - —
     - Automática integrada
     - Todos los ``.rst`` propios
     - Rige desde el primer ``.rst``

Controles de anulación de R1, R2, R3, R6 y R15: :ref:`modelo de verificación, §13 <quality-verification-model-13-conversion-a-rst-130>`.

15.3 Generador I2 (§65)
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Atributo
     - Hecho
   * - Responsabilidad
     - Inventario del predecesor y matriz de disposición hacia ehangor (instrucción 1.0.0)
   * - Autoridad de entrada
     - Árbol del commit ``d40f2d1`` de ``queued-media-downloader`` y el árbol de trabajo de ehangor
   * - Consumidores
     - Ninguno automático (``git grep``: ni V1 ni pruebas); su salida es ``project-management/succession/predecessor-inventory.md``, registro histórico
   * - Formato actual
     - Markdown escrito directamente (no usa ``generated_sections``)
   * - Reproducibilidad
     - Ejecutado el 2026-11-28 contra ``/tmp/queued-media-downloader`` (solo lectura) con ``--output`` en ``/tmp``: termina con 0, pero 13 archivos quedan sin destino y la salida difiere en 107 líneas del registro publicado (``diff``); no reproduce el registro porque el árbol de ehangor cambió después
   * - Necesidad de salida RST
     - Ninguna: la matriz de disposición documental declara ``NONE`` para el registro (se conserva en Markdown, ``document-disposition.csv``)
   * - Disposición
     - Su responsabilidad terminó con la 1.0.0 y no puede regenerar su propio registro: no se mantiene por su existencia. **Retirado en la 1.3.0** por la coordinación (``REMOVE``; recuperable con ``git show 951c7cf:tools/research/predecessor_disposition.py``); su salida se conserva como registro histórico en ``project-management/succession/predecessor-inventory.md``

15.4 Comparación estructural (D9; §67, §68, §85, §86)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Reutiliza ``test_markdown_rst_equivalence.py`` (V4 ``snapshot`` y ``differences``) para el modelo de requisitos y la amplía a todos los documentos con dos niveles más: lo que leen los lectores de los verificadores y la secuencia de bloques de cada documento (narrativos incluidos). Dimensiones del §67: identidad (título, etiquetas por destino), estado y campos, texto (sin marcas), relaciones y referencias (por destino neutral), flujos, criterios y restricciones (modelo de requisitos y listas numeradas), procedencia (sin sufijo), orden y cardinalidad (secuencias, no conjuntos), recursos (``:download:``, código, diagramas). Rehúsa ante cualquier nodo que no sabe comparar; una aceptación sin diferencia correspondiente hace fallar.

.. _engineering-mechanism-inventory-155-piloto-sin-tocar-el-repositorio-89:

15.5 Piloto sin tocar el repositorio (§89)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Copia de ``docs/``, ``tools/``, ``README.md``, ``LICENSE`` y ``third_party/ffmpeg/SOURCE.md`` en ``/tmp/pilot130/repo``; correcciones de origen propuestas aplicadas a la copia; conversión de las 178 filas ``CONVERT`` de la matriz de disposición; ``conf.py`` copiado sin cambios (ya lee ``.md`` y ``.rst``). Evidencia estructurada y guiones: ``/tmp/ev130/rsttools-pilot-evidence.json`` y ``/tmp/ev130/rsttools/`` (fuera del repositorio; conservados en ``.agents/workspace/documentation-root-migration/results/rsttools-pilot/`` y ``.agents/workspace/documentation-root-migration/scripts/``).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Comprobación sobre la copia
     - Código
     - Resultado
   * - ``convert_markdown --paths <178>``
     - 0
     - 178 convertidos, 1 adaptado (``README.md``)
   * - ``check_links``
     - 0
     - 0 rotos; 11 de terceros (como antes)
   * - ``check_requirements_model``
     - 0
     - 43 UC, 41 especificaciones, 41 flujos básicos, 396 alternativos y de excepción, 213 pasos, 133 FR, 137 criterios, 55 BR, 76 SUP, 28 D, 42 R
   * - ``check_compliance``
     - 0
     - 545 obligaciones, 545 aplicables
   * - ``check_toctree``
     - 0
     - 0 rotas, 0 huérfanos, 237 de 237 alcanzables
   * - ``compare_conversion`` frente a la copia corregida
     - 0
     - 237 documentos (178 ``.md``\ →\ ``.rst``, 59 de terceros sin cambio), 69 984 bloques, 0 diferencias no aceptadas, 52 aceptadas (23 S1, 1 S4: límites del §15.1; 28 artefactos del lector Markdown: negrita con marcas interiores o dentro de código, enlace dentro de código, tabla o lista dentro de un elemento)
   * - ``requirements_sources`` frente al Markdown original
     - 1
     - 1 diferencia: SUP-U06 muestra el texto que la corrección de su barra hace visible
   * - ``sphinx-build -E -W --keep-going``
     - 0
     - 0 avisos
   * - Lote mixto (``requirements/``, ``requirements/use-cases/``, ``analysis/``: 58 convertidos, 57 Markdown adaptados; árbol de ``9f2b0e9``)
     - 0
     - Enlaces, requisitos, cumplimiento, comparación y construcción con ``-W``: sin problemas ni avisos

Orden de un lote (sobre la raíz futura): ``uv run python -m tools.documentation.convert_markdown --documentation-root doc --paths <rutas relativas a doc>``; comparación: ``uv run python -m tools.documentation.compare_conversion --root <copia previa> --documentation-root doc --compare-root . --compare-documentation-root doc --accept <aceptaciones> --json <evidencia>``.

15.6 MyST (§91)
~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dependencia
     - Dónde
     - Qué haría falta para retirarla
   * - Extensión ``myst_parser``, ``myst_heading_anchors``, ``myst_heading_slug_func``, ``myst_enable_extensions = ["colon_fence"]``
     - ``conf.py``
     - Ningún documento de la construcción en Markdown
   * - Gancho ``source-read`` de bloques :literal:`\`\`\`mermaid`
     - ``conf.py``
     - Retirado en la 1.4.0 con ``sphinxcontrib-mermaid`` (no queda ningún bloque Mermaid)
   * - 58 documentos de terceros (``knowledge-base/references/``) y ``succession/predecessor-inventory.md``
     - Raíz documental (``NONE`` en la matriz de disposición)
     - **Necesidad vigente**: se construyen en Markdown (R13). Retirar MyST exige sacarlos de la construcción o presentarlos de otro modo; es decisión de la coordinación
   * - ``myst-parser==4.0.1`` (y ``markdown-it-py``, ``mdit-py-plugins``)
     - ``pyproject.toml`` (grupo ``docs``), ``uv.lock``; ``run_checks.TOOLS``
     - Lo anterior, y retirar D8 y D9, que usan su analizador
   * - Lector Markdown, sufijo ``.md`` y ``(x)=``
     - ``markdown_reader.py``, ``source_documents.SUFFIXES``, ``check_links``, ``check_toctree`` (bloques ``{toctree}``)
     - Raíz sin Markdown propio (estrategia documental, §5)
   * - Pruebas con MyST
     - ``test_check_toctree.py``, ``test_documentation_build.py``, ``test_sphinx_build.py`` (diagramas), fixtures ``markdown/``
     - Se adaptan o retiran con lo anterior

No se retiró en la 1.3.0.

**Retirada (1.4.0, §125 a §131).** Las 58 fuentes de terceros salen de la raíz documental a ``reference-material/`` (ADR-0040) y ``succession/predecessor-inventory`` se convierte a RST: ningún documento de la construcción está en Markdown. Se retiran la extensión y su configuración de ``conf.py`` (con el filtro de avisos de terceros), ``myst-parser`` y ``mdit-py-plugins`` de ``pyproject.toml`` y ``uv.lock``, ``myst-parser`` de ``run_checks.TOOLS``, D8 y D9 con sus pruebas, la lectura de ``{toctree}`` de MyST en ``check_toctree``, las etiquetas ``(x)=`` y la raíz mixta en el lector Markdown y en ``check_links``, la clasificación de terceros (``layout.THIRD_PARTY_MATERIAL``, sustituida por ``REFERENCE_MATERIAL`` fuera de la raíz) y la conversión ``CONVERT`` de ``document_disposition``. Las pruebas de construcción y de diagramas se escriben en RST. ``check_links`` rechaza un ``.md`` dentro de la raíz documental. Se conservaron, con responsabilidad vigente: el lector Markdown y ``anchors.py`` (``README.md`` y ``third_party/``), ``markdown-it-py`` (dependencia de ``rich``, no de MyST) y el gancho ``source-read`` de Mermaid (sin entrada; su retirada es de la responsabilidad de Mermaid). La lectura de Markdown de los verificadores de requisitos y de cumplimiento se retiró después, en la misma instrucción (§15.9).

15.7 Separación de ``iteration_plan.py`` y ``decision_register.py`` (§100)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

No es necesaria por la conversión: los dos módulos leen la estructura común (V4), no el formato, y en el piloto el verificador da OK sobre el plan de E3 y el registro de decisiones en RST, con las mismas filas (``tables`` del modelo de requisitos, 0 diferencias). Su traslado sigue diferido por responsable (§11); no se hizo.

15.8 Uso en la conversión y defecto corregido (1.3.0, §89)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

D8 y D9 convirtieron y compararon los seis lotes (estrategia documental, §22). La auditoría independiente del lote F (F-01) y la de los lotes A a C (AUD-ABC-01) encontraron que un literal dentro de una negrita, escrito como texto de la negrita porque RST no anida marcas, perdía su forma en el sitio: la transformación tipográfica de Sphinx cambiaba ``--`` por una raya. ``compare_conversion`` no lo detectaba porque compara la fuente, no la página. D8 escapa desde ``0b96773`` las rayas, los puntos suspensivos y las comillas rectas de esos literales (prueba ``test_inline_code_inside_bold_keeps_its_dashes_on_the_site``; sin el escape falla). Se acepta como límite declarado que 113 literales anidados en negrita, cursiva o el texto de un enlace (54 en los lotes A a C y 59 en el F, contados por las auditorías en el HTML) pierdan su **formato** de código sin perder texto. **Recuperado en la 1.4.0 (§131):** recontados sobre el Markdown anterior a cada lote (``git show <lote>^``, analizador de MyST antes de retirarlo), había 231 contenedores con literal anidado: 188 negritas o cursivas y 43 textos de enlace. 148 negritas o cursivas recuperan el formato de código partiendo la marca alrededor del literal (estándar RST, §6.1). Quedan 40: 39 títulos de flujo de casos de uso (``**AN. …**`` seguido del literal ``[estado: …]``), que el modelo de requisitos lee como una sola negrita seguida de la marca (``requirements_sources.flow_state``, R14), y 1 en ``execution-register.rst``, fuera de la autoridad de la 1.4.0 (propuesta). Los 43 enlaces cuyo texto entero era un literal (nombres de archivos de evidencia, sin caracteres tipográficos) siguen como texto del enlace: un rol no admite texto literal. Medición en el sitio con E5 (``tools/experiments/technical_literals.py``): 0 literales que falten y 0 alteraciones significativas (antes 2: los apóstrofos de dos títulos de terceros); 8 negritas de títulos de flujo conservan caracteres escapados (antes 16), publicados sin alterar; :download:`evidencia </quality/experiments/technical-literals.json>`. **Disposición de D8 y D9 (coordinación, 1.3.0): ``PRESERVE``.** No queda documentación canónica propia en Markdown, pero se conservan porque (1) la verificación automática de R14 al convertir es ``compare_conversion`` (estándar RST, §16); (2) cualquier Markdown propio que llegue después (por ejemplo, si se decide convertir ``succession/predecessor-inventory.md``) necesita el mismo convertidor cualificado y su comparación, y reconstruirlos costaría más que mantenerlos; (3) tienen pruebas propias (37) y no dependen de referencias externas, por lo que su coste de mantenimiento es acotado. No es el caso de I2, cuya responsabilidad terminó (§15.3). Se retirarán si una instrucción posterior declara cerrada toda conversión. **Disposición 1.4.0: ``REMOVE``.** La 1.4.0 convirtió el último Markdown propio (``predecessor-inventory``, con D8 y D9 antes de retirarlos) y fija RST como único formato de la raíz documental, comprobado por ``check_links`` (R16 del estándar RST). Las razones de la 1.3.0 dejan de valer: (1) sin Markdown que convertir, R14 no tiene conversión que verificar; (2) no puede llegar Markdown propio a la raíz; (3) al retirar ``myst-parser``, D8 y D9 dejan de poder ejecutarse. Recuperables con ``git show d4e61aa:tools/documentation/convert_markdown.py``, ``git show d4e61aa:tools/documentation/compare_conversion.py`` y sus pruebas en ``tests/tools/documentation/``.



.. _engineering-mechanism-inventory-15-9-lectura-de-markdown-retirada-1-4-0-130:

15.9 Lectura de Markdown retirada (1.4.0, §130)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La auditoría de la 1.4.0 (QA140-07) aplicó el §130: no se conserva un lector Markdown permanente para documentos que ya no existen en la documentación activa. Cada lectura se clasificó por su entrada:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Lectura
     - Entrada
     - Responsabilidad vigente
     - Disposición
   * - Enlaces relativos y anclas de encabezados
     - ``README.md`` (Markdown por convención de la plataforma, fuera de la raíz)
     - Sí: ``check_links`` comprueba sus enlaces a la documentación con las reglas de GitHub
     - ``PRESERVE``, reducida a ``tools/documentation/readme_reader.py`` (enlaces y anclas; nada más) con ``anchors.py``
   * - Enlaces relativos (expresión regular propia)
     - ``README.md`` y ``third_party/*.md`` en ``document_disposition`` (conteo de referencias entrantes)
     - Sí: son referentes de la documentación fuera de la raíz; no es un lector de documentos
     - ``PRESERVE``
   * - Notación en línea de valores calculados (``markdown_inline``)
     - Celdas que escriben los generadores (:literal:`\`ruta\``, ``**Total**``) y campos del CSV de la matriz de disposición
     - Sí: es la notación de datos activos, no de documentos; se escribe siempre en RST
     - ``PRESERVE``, documentada como notación de valores en ``document_structure.py``
   * - Lector Markdown de documentos (``markdown_reader.py``: encabezados, metadatos, listas, tablas con barras, marcas en comentarios HTML)
     - Documentos de la raíz documental, ya inexistentes; solo lo ejercían pruebas
     - No
     - ``REMOVE`` (recuperable con ``git show eb93219:tools/documentation/markdown_reader.py``)
   * - Resolución y población con sufijo ``.md`` (``source_documents``)
     - Artefactos canónicos de los verificadores de requisitos y de cumplimiento
     - No
     - ``REMOVE``: solo ``.rst``; un artefacto que solo existe en Markdown se rehúsa como formato no reconocido (código 2)
   * - Escritura y lectura de vistas en Markdown (``generated_sections``: tablas con barras, marcas ``<!-- … -->``, ``marked_rows``), ``render_markdown`` y ``capability_markdown``
     - Documentos de destino Markdown, ya inexistentes
     - No
     - ``REMOVE``: las vistas se escriben solo en RST; ``document_disposition`` y ``reference_inventory`` rehúsan (2) un ``--output`` que no sea ``.rst``
   * - Sufijo ``.md`` de un artefacto que falta en los mensajes (``Sources.display``)
     - Mensajes de los verificadores
     - No
     - Cambia a ``.rst``

**Pruebas.** Se retiraron los 18 archivos del fixture Markdown (``tests/tools/requirements/fixtures/markdown/``: 17 documentos y su ``README.md``) y las pruebas que comparaban los dos formatos o solo describían Markdown; las que probaban comportamiento vigente se reescribieron en RST con las mismas expectativas (solo cambia el sufijo ``.md`` → ``.rst`` de un artefacto que falta):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Módulo
     - Casos antes → después
     - Cambio
   * - ``tests/tools/requirements/test_check_requirements_model.py``
     - 71 → 72
     - 38 pruebas con documentos Markdown en línea reescritas en RST (los 71 casos); 1 nueva: un catálogo en Markdown se rehúsa
   * - ``test_markdown_rst_equivalence.py`` → ``test_rst_fixture_representation.py``
     - 15 → 12
     - Retiradas las comparaciones Markdown-RST (poblaciones iguales, representación equivalente, celdas iguales, vista RST desde fuentes Markdown, parametrización Markdown); sus expectativas (poblaciones exactas, representación, primeras filas de las vistas, escritura determinista) se comprueban sobre el fixture RST; la comparación de raíces se prueba entre dos copias RST
   * - ``tests/tools/requirements/test_rst_negative_cases.py``
     - 36 → 20
     - Retirada la parametrización Markdown de cada caso (los 19 casos RST se conservan) y los dos casos de «dos formatos»; 1 nuevo: un artefacto en Markdown se rehúsa
   * - ``tests/tools/governance/test_check_compliance.py``
     - 177 → 172
     - Matriz mínima en RST; retirados los casos propios de tablas con barras (fila con 4 celdas, separador incompleto; en RST una tabla no uniforme se rehúsa y lo prueba ``test_a_non_uniform_obligation_table_is_refused``) y la comparación de filas entre formatos, sustituida por la lectura de las filas RST; «matriz en los dos formatos» pasa a «matriz en Markdown se rehúsa»
   * - ``tests/tools/documentation/test_document_readers.py``
     - 19 → 19
     - Retiradas las pruebas del lector Markdown; sus casos de marcas repetidas o sin pareja, primer párrafo de un campo y barra en una celda se comprueban en RST; nuevas: un ``.md`` no se lee, resolución solo ``.rst``, lector de ``README.md``
   * - ``tests/tools/documentation/test_generated_sections.py``
     - 7 → 6
     - Escritura, idempotencia y marcas que faltan sobre RST; retiradas ``marked_rows`` y la vista en Markdown; nueva: una vista no se escribe en un ``.md``
   * - ``test_document_disposition.py``, ``test_reference_inventory.py``, ``test_rst_standard.py``
     - 19 → 21, 7 → 7, 12 → 12
     - Vistas leídas del RST escrito; una salida ``.md`` se rehúsa; ``README.md`` no se examina con el estándar RST

**E5 y la búsqueda de equivalentes (§117, §122).** ``tools/experiments/technical_literals.py`` se creó en la 1.4.0 (§131) tras buscar un mecanismo propio o de referencia que comparase los literales de la fuente RST con la página construida:

- Propios: ``check_links`` y ``rst_standard.py`` (D3) examinan la fuente, no el HTML; ``compare_conversion`` (D9, retirado) comparaba representaciones de la fuente y por eso no detectó la raya de los literales anidados (§15.8); ``sphinx-build -W`` no avisa de la transformación tipográfica.
- Sphinx (``035a07c``): la transformación ``SphinxSmartQuotes`` (``sphinx/transforms/__init__.py``, línea 372) y las opciones ``smartquotes``, ``smartquotes_action`` y ``smartquotes_excludes`` (``sphinx/config.py``, líneas 289 a 291) previenen por configuración; ningún constructor (``sphinx/builders/``: ``linkcheck``, ``text``, ``xml``…) verifica que un literal se publique igual.
- kaupamex-docs (``8fa9ef9``): ``source/conf.py``, líneas 51 y 52, ``smartquotes_action = 'De'``; Thyrox (``59dfd027b``): la configuración de referencia de podman (``_references/podman-docs/docs/source/conf.py``, líneas 65 y 66, ``smartquotes_action = "qe"``) y los verificadores ``src/verify/check_binary_literal_citations.py`` (cita literal frente al ejecutable) y ``src/verify/check_rst_sintaxis.py`` (sintaxis con el analizador de Sphinx): ninguno compara fuente y sitio.
- Alternativa de configuración (desactivar o limitar ``smartquotes``): evitaría las rayas, pero cambia las comillas de cita en español, que no son datos, y no verifica nada. Se mantuvo la configuración y se creó el experimento E5, bajo demanda, sin dependencias nuevas (``html.parser`` y ``rst_standard.literal_lines``); evidencia en ``quality/experiments/technical-literals.json``.

.. _engineering-mechanism-inventory-16-inherited-implementation:

16. Evaluación AS-IS de la implementación heredada (1.4.3, §153 a §156)
-----------------------------------------------------------------------

:Alcance: los mecanismos del **producto** (``ehangor/``), no las automatizaciones del repositorio de los §3 a §15. La implementación es la del predecesor con la identidad nueva y ffmpeg fuera del repositorio (:doc:`clasificación de la arquitectura </architecture/architecture-classification>`, §3); su existencia no demuestra que satisfaga las necesidades futuras (§153).
:Método: lectura del código y de las pruebas en ``698bae0`` (rutas y líneas citadas); recuento de pruebas con ``uv run pytest --collect-only -q -m ""`` (Ejecutado, 2026-11-30: 1158 pruebas recogidas). No se ejecutó la suite completa ni nada en Windows.
:Disposiciones (§155): ``RETAIN``, ``REUSE``, ``ADAPT``, ``REFACTOR``, ``REPLACE``, ``RESTRICT``, ``RETIRE``, ``DEFER``. Son conclusiones de evaluación: no autorizan ninguna modificación (la implementación nueva no está autorizada).
:Relación: disposición de los ADR en la :ref:`auditoría de revalidación <architecture-decisions-index-revalidation-audit>`; acoplamientos A-1 a A-8 en la :doc:`arquitectura objetivo </architecture/target-architecture-and-evolution>`, §2.3 y §16.14.

16.1 Mecanismos
~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Mecanismo
     - Responsabilidad y contrato
     - Alcance y dependencias
     - Pruebas
     - Restricciones y acoplamiento
     - Portabilidad y reutilización
     - Disposición
   * - Integración yt-dlp
     - Expandir y descargar un job y traducir lo que ocurre a job events; contrato ``MediaSource`` (``media_extraction/media_source.py:23-39``), sin ``yt_dlp``. Un ``YoutubeDL`` nuevo por job (``yt_dlp_media_source.py:50-62``)
     - Adquisición desde URL. ``yt-dlp[default,deno]==2026.11.23`` (``pyproject.toml:9``); deno como runtime de retos (``yt_dlp_parameters.py:83``)
     - ``tests/media_extraction`` (114; 3 ``network``); contratos de textos de yt-dlp (``test_yt_dlp_format_error_contract.py``, ``test_yt_dlp_download_retry_contract.py``)
     - Depende de textos de error de yt-dlp (``failure_classifier.py:28-35``) y de un módulo interno (``yt_dlp.utils._jsruntime``, ``yt_dlp_javascript_runtime.py:9``), cubiertos por pruebas de contrato con la versión fijada. Solo ``media_extraction`` importa ``yt_dlp`` (contrato de ``import-linter``)
     - Escritorio. En iOS, condicionada por la guía 5.2.3 de la App Store y por la ausencia de procesos para deno y ffmpeg (multiplataforma, §17). El contrato ``MediaSource`` es reutilizable; la implementación, solo donde se use yt-dlp
     - ``RESTRICT``
   * - Integración FFmpeg
     - Localizar y verificar ffmpeg y ffprobe (orden de ADR-0006) y pasar su ruta a yt-dlp; la unión y la extracción de audio las ejecuta yt-dlp como procesos (``yt_dlp_parameters.py:96-100``)
     - ``ffmpeg_discovery/``; ``scripts/acquire_ffmpeg.py``; manifiesto ``third_party/ffmpeg/SOURCE.md``; build en los datos del usuario (``composition_root.py:100-128``)
     - ``tests/ffmpeg_discovery`` (25; 3 ``windows``, 1 ``network``); ``tests/scripts`` (17)
     - Build ``win64-lgpl-shared`` (``file_system_ffmpeg_locator.py:23``); rama de Windows probada con entradas simuladas
     - Solo donde ffmpeg es un ejecutable. Bibliotecas FFmpeg, otras builds y la estrategia por plataforma no están evaluadas (multiplataforma, §17.4)
     - ``RESTRICT``
   * - Cola de trabajos
     - Casos de uso de la cola y bucle de coordinación: ``RunQueue`` envía jobs a workers libres, aplica job events y procesa las job requests (``job_queue/run_queue.py:64-260``)
     - ``job_queue/``; depende de los contratos ``JobStore``, ``JobRequestInbox`` y ``WorkerPool``
     - ``tests/job_queue`` (83), con dobles en memoria y con workers reales (``test_cancellation_with_real_workers.py``, ``test_real_interruption_recovery.py``)
     - Importa el transporte del pool (``WorkerMessage``, ``POOL_WORKER_ID``, ``run_queue.py:19-24``): acoplamiento A-2. No importa procesos, señales ni APIs nativas (contrato AR-08)
     - Independiente de la plataforma salvo por A-2. Reutilizable como coordinación de descargas; no evaluada para otras operaciones (ADR-0034, ``REVALIDATE``)
     - ``ADAPT`` (separar la observación del transporte, como propone ADR-0034)
   * - Persistencia
     - ``JobStore`` y ``JobRequestInbox`` sobre SQLite; migraciones versionadas con ``user_version`` y atómicas (``job_storage/sqlite_migrations.py:31-49``); WAL y ``busy_timeout`` (``sqlite_connection.py:8-17``)
     - ``job_storage/``; 4 migraciones; ``sqlite3`` de la biblioteca estándar
     - ``tests/job_storage`` (52), incluida la apertura de una base del predecesor
     - Un escritor: el proceso de ``run``; los demás comandos escriben peticiones en la bandeja. ``state_directory`` por omisión dentro del clon (``settings_loader.py:74``)
     - Contratos reutilizables; SQLite en otras plataformas no evaluado aquí. La generalización de outputs (ADR-0033) está diferida
     - ``RETAIN``
   * - Concurrencia
     - Pool fijo de procesos ``spawn``, uno o más workers, reciclado tras ``max_jobs_per_worker`` (``workers/process_worker_pool.py:1-5``, ``312-327``)
     - ``workers/``; ``multiprocessing``; terminadores Job Object y ``killpg``
     - ``tests/workers`` (29; 4 ``windows``)
     - Mecanismo de escritorio (ADR-0008, ``RESTRICT``); validación de ehangor en Windows pendiente
     - No aplicable en iOS (sin procesos); en Android no soportado oficialmente por CPython. El contrato ``WorkerPool`` es reutilizable si se separa A-2
     - ``RESTRICT``
   * - Expansión de contenido
     - Averiguar si una URL es un contenido o una lista y publicar sus entradas por lotes (``media_extraction/yt_dlp_expansion.py:35-55``); jobs de expansión que generan descargas (ADR-0009)
     - ``media_extraction/``, ``jobs/`` (``JobKind``, ``PlaylistEntry``), ``job_queue/job_event_applier.py``
     - ``tests/media_extraction/test_yt_dlp_playlist_entries.py``; ``tests/jobs``
     - Ligada a los tipos de resultado de yt-dlp
     - El modelo (expansión que crea jobs hijos visibles y cancelables) es independiente de yt-dlp
     - ``RETAIN``
   * - Configuración
     - Cargar y validar ajustes con prioridad línea de comandos > ``EHANGOR_*`` > ``config.toml`` > valores por defecto (``configuration/settings_loader.py:1-14``)
     - ``configuration/``; ``tomllib``
     - ``tests/configuration`` (15)
     - ``project_root()`` supone el uso desde el clon instalado en modo editable (``settings_loader.py:21-27``); ``state_directory`` por omisión es ``<proyecto>/state``
     - Válida para la distribución por clon; otra forma de instalación necesita otra ubicación del estado
     - ``RESTRICT``
   * - Recuperación
     - Devolver a la cola los jobs ``RUNNING`` y cancelar los ``CANCELLATION_REQUESTED`` antes de ejecutar (``job_queue/recover_interrupted_jobs.py:29-50``); reanudar con el formato guardado y la carpeta de parciales por job (ADR-0010)
     - ``job_queue/``, ``media_extraction/partial_files.py``, ``jobs/job.py`` (``recover_from_interruption``)
     - ``tests/job_queue/test_recover_interrupted_jobs.py``, ``test_real_interruption_recovery.py``; pruebas de reanudación de ``tests/media_extraction``
     - La reanudación por ``.part`` es la de yt-dlp; la recuperación ante un cierre real se probó en Linux
     - Las reglas son independientes de la plataforma
     - ``RETAIN``
   * - Cancelación
     - Cooperativa (``JobCancelledError`` al publicar un evento no final, ``workers/worker_loop.py:70-88``; escucha en un hilo, ``workers/job_cancellation.py``) y forzada al vencer el plazo (``run_queue.py:174-192``)
     - ``job_queue/cancel_job.py``, ``workers/``
     - ``tests/job_queue/test_cancel_job.py``, ``test_cancellation_with_real_workers.py``; ``tests/workers``
     - La cooperativa no actúa durante la extracción ni durante ffmpeg (ADR-0008); la forzada exige procesos
     - La cooperativa es portable; la forzada solo en escritorio (ADR-0034, decisión 5: garantía menor documentada en móvil)
     - ``RETAIN``
   * - Identidad
     - ``job_id`` ``AUTOINCREMENT`` (migración 0003), ``owner_token`` (id + instante de creación, ``jobs/job.py:129``), ``MediaKey`` para duplicados, reclamación del nombre final (``media_extraction/output_claims.py``)
     - ``jobs/``, ``job_storage/``, ``media_extraction/``
     - ``tests/jobs/test_media_key.py``, ``tests/media_extraction/test_output_claims.py`` (3 ``windows``), ``tests/command_line/test_output_ownership.py``
     - Un output por job (``Job.output_path``, ``jobs/job.py:53``); la identidad del output es una ruta
     - La identidad por ruta no vale en almacenamiento por URI; generalización propuesta en ADR-0033 (``DEFER``)
     - ``RETAIN``
   * - Interfaces actuales
     - CLI (``command_line/``): comandos, presentación y ensamblaje del producto en ``composition_root.py`` (único que importa implementaciones)
     - ``command_line/``; ``argparse`` solo aquí (contrato AR-02)
     - ``tests/command_line`` (91; 1 ``network``), de extremo a extremo con servidor HTTP local
     - El ensamblaje del producto y la secuencia de ``run`` viven en la CLI (acoplamiento A-1); ``composition_root`` importa ``sqlite3``
     - La CLI es la primera interfaz (ADR-0032). Separar el ensamblaje se propone para cuando exista un segundo consumidor (ADR-0032, decisión 3)
     - ``ADAPT`` (condicionada a un segundo consumidor)
   * - Distribución
     - Clon, ``uv sync`` y obtención de la build de ffmpeg; guion de campaña ``scripts/windows/validation_campaign.ps1``
     - ``pyproject.toml`` (``[tool.uv] environments``), ``uv.lock``, ``scripts/``
     - ``tests/scripts`` (17); campaña T42 del predecesor incompleta
     - Smart App Control bloquea binarios sin firma (ADR-0026)
     - Solo escritorio con uv. La distribución a usuarios finales no está decidida (ADR-0026, Transición; SUP-C07, SUP-C12)
     - ``DEFER``
   * - Dependencias Python
     - Dependencia única del producto fijada (``yt-dlp[default,deno]``), árbol fijado en ``uv.lock``; herramientas en ``[dependency-groups]``
     - ``pyproject.toml``, ``uv.lock``; Python ≥ 3.11
     - Pruebas de contrato con la versión fijada; gates ``types``, ``lint``, ``architecture``
     - Plataformas de resolución: Windows AMD64 y Linux x86_64 (``pyproject.toml``, ``[tool.uv] environments``)
     - Python embebido en Android e iOS no cualificado (multiplataforma, §9.4 y §9.5)
     - ``RETAIN``

Ningún mecanismo recibe ``REPLACE`` ni ``RETIRE``: no hay evidencia que lo exija y la instrucción no autoriza una reescritura (§154).

16.2 Evaluación de las pruebas (§156)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Recuento por directorio de la recogida del 2026-11-30 (1158 en total; los verificadores, el gobierno, la documentación y las herramientas suman el resto, §1 de este documento y ``tests/populations.py``). Un grupo no es una población de ``tests/populations.py``: describe qué contrato demuestra la prueba.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Grupo
     - Dónde
     - Contrato que demuestra
     - Pertinencia futura
   * - Funcionales
     - ``tests/job_queue`` (83) y ``tests/command_line`` (91): casos de uso y comandos de extremo a extremo, con servidor HTTP local y medios generados
     - Los escenarios de UC-01 a UC-10 implementados, en la CLI y con yt-dlp real sin internet
     - Pertinentes mientras esos casos de uso sigan vigentes; la CLI como medio de prueba es específica de la primera interfaz
   * - De implementación
     - ``tests/jobs`` (152), ``tests/job_storage`` (52), ``tests/media_extraction`` (114), ``tests/workers`` (29), ``tests/ffmpeg_discovery`` (25), ``tests/configuration`` (15), ``tests/diagnostics`` (8)
     - El comportamiento de cada componente y los contratos con la versión fijada de yt-dlp
     - Pertinentes para la implementación Python; las de ``jobs`` expresan reglas del dominio que cualquier realización debe cumplir
   * - Arquitectónicas
     - ``tests/dependency_rules`` (5) y los 14 contratos de ``import-linter`` del gate ``architecture``
     - Que la configuración de ``import-linter`` distingue un grafo válido de uno inválido; las reglas de dependencia
     - El principio sigue; el mecanismo es de Python (ADR-0016 y ADR-0017, ``RESTRICT``)
   * - De regresión
     - Sin población propia: pruebas dentro de los grupos anteriores que reproducen defectos hallados (T19, T23, T44, T49, T50; por ejemplo ``tests/media_extraction/test_yt_dlp_parameters.py``, ``tests/command_line/test_run_command.py``)
     - Que un defecto corregido no reaparece
     - Pertinentes mientras exista el mecanismo; no se cuentan aparte (no hay marcador)
   * - De cualificación
     - Marcadores ``windows`` (10 recogidas; en Windows, además, las 6 del terminador parametrizadas) y ``network`` (5 del producto y 1 de herramientas); experimentos fuera de pytest (``doc/quality/experiments/``: T33, alternativas de ejecución)
     - Comportamiento en el entorno real: Job Objects, build de Windows, mayúsculas de NTFS, retos de YouTube
     - Pertinentes para la plataforma que cualifican; ninguna se ejecutó con ehangor en Windows
   * - De aceptación
     - No hay pruebas automatizadas de aceptación; la aceptación del alcance heredado depende de la campaña en Windows (T42, guion ``scripts/windows/validation_campaign.ps1``), incompleta en el predecesor
     - —
     - La aceptación de ehangor se define con sus criterios, no con los del alcance heredado

Una prueba verde demuestra el contrato que comprueba, no que ese contrato siga siendo pertinente para todo el producto. Ninguna prueba se elimina ni se marca como obsoleta en esta instrucción.
