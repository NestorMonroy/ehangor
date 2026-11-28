.. _knowledge-base-research-sphinx-analysis:

======================================
Análisis de la documentación de Sphinx
======================================

:Responsabilidad: estudiar cómo organiza, construye, verifica y gobierna su documentación un proyecto que usa una raíz ``doc/`` sin ``source/``, en reStructuredText, para informar la :doc:`estrategia documental </engineering/documentation-strategy>` de ehangor. No es una dependencia nueva: ehangor ya construye con Sphinx.
:Estado: análisis estático, instrucción ehangor 1.1.1 (§36 a §42), 2026-11-27.
:Referencia: ``https://github.com/sphinx-doc/sphinx.git``, rama ``master``, commit ``035a07c32c3241fd3356f4d827800c1f88525272`` (2026-10-29, «Add missing hyphen to CVE and CWE role formats (#14797)»). Versión declarada en ``sphinx/__init__.py``: ``9.3.0``, ``version_info = (9, 3, 0, 'beta', 0)``. Licencia BSD de dos cláusulas (``LICENSE.rst``).
:Obtención y tratamiento: clon superficial (``--depth 1``) en un directorio temporal; solo lectura. Git informó de dos archivos de pruebas que no pudo convertir de codificación al extraerlos (``tests/roots/test-root/wrongenc.inc`` y ``tests/roots/test-warnings/wrongenc.inc``); están fuera de ``doc/`` y no afectan a este análisis.
:Reproducción: ``git clone --depth 1 --branch master https://github.com/sphinx-doc/sphinx.git`` y ``git -C sphinx checkout 035a07c32c3241fd3356f4d827800c1f88525272`` si ``master`` avanzó (requiere historia).

.. _knowledge-base-research-sphinx-analysis-1-arbol-doc-37:

1. Árbol ``doc/`` (§37)
-----------------------

El repositorio versiona 2 059 archivos; 209 están en ``doc/``.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Área de ``doc/``
     - Archivos
     - Contenido
   * - ``usage/``
     - 52
     - Guía de uso (24 en ``usage/extensions/``)
   * - ``changes/``
     - 49
     - Un archivo por serie de versiones anteriores (``0.1.rst`` a ``9.0.rst``) más ``index.rst``
   * - ``_static/``
     - 40
     - Imágenes, diagramas y su ``Makefile``
   * - ``extdev/``
     - 17
     - API para extensiones
   * - ``development/``
     - 16
     - Tutoriales y guías para extender Sphinx
   * - ``tutorial/``
     - 9
     - Tutorial inicial
   * - ``internals/``
     - 6
     - Contribución, organización, publicación, política de IA, código de conducta
   * - ``man/``
     - 5
     - Páginas de manual de las herramientas
   * - ``_themes/``
     - 4
     - Tema propio ``sphinx13``
   * - ``_templates/``
     - 1
     - ``contents.html``
   * - Raíz de ``doc/``
     - 10
     - ``conf.py``, ``index.rst``, ``glossary.rst``, ``Makefile``, ``make.bat``, ``faq.rst``, ``support.rst``, ``latex.rst``, ``examples.rst``, ``authors.rst``

**Responsabilidad, público y autoridad por elemento** (de los índices y encabezados leídos; el público es el que declara cada índice):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Responsabilidad
     - Público
     - Autoridad y relaciones
     - Aplicabilidad a ehangor
   * - ``index.rst``
     - Portada y navegación en cuatro bloques
     - Todos
     - Raíz de los ``toctree``
     - Patrón de navegación por público (§50)
   * - ``usage/``, ``tutorial/``
     - Usar Sphinx
     - Autores de documentación
     - Documentos de usuario
     - Equivale a la guía de usuario de ehangor (fuera de la etapa)
   * - ``development/``, ``extdev/``
     - Extender Sphinx; API
     - Autores de extensiones
     - ``extdev`` usa ``autodoc`` sobre el código
     - Sin equivalente: ehangor no ofrece API pública
   * - ``internals/``
     - Gobernar el desarrollo del propio Sphinx: contribución, organización, publicación, políticas
     - Contribuidores y mantenedores
     - Normativa del proyecto, **no** arquitectura
     - Equivale a gobierno, caso de desarrollo e ingeniería de ehangor
   * - ``man/``
     - Páginas de manual de las cuatro herramientas; ``conf.py`` las declara en ``man_pages``
     - Usuarios de la línea de órdenes
     - Fuente de las páginas ``man`` generadas
     - ehangor no tiene CLI pública
   * - ``changes/``
     - Historial de versiones del producto (§6)
     - Usuarios que actualizan
     - Incluye ``CHANGES.rst`` de la raíz
     - Ver §6
   * - ``glossary.rst``
     - Términos del dominio
     - Todos
     - Destino de ``:term:``
     - Glosario de ehangor (§49)
   * - ``authors.rst``, ``examples.rst``, ``internals/code-of-conduct.rst``, ``changes/index.rst``
     - Presentan archivos de la raíz
     - Todos
     - **Incluyen** ``AUTHORS.rst``, ``EXAMPLES.rst``, ``CODE_OF_CONDUCT.rst`` y ``CHANGES.rst``: la autoridad está en la raíz y ``doc/`` no la duplica
     - Patrón aplicable a ``README.md`` y ``LICENSE``
   * - ``faq.rst``, ``support.rst``, ``latex.rst``
     - Preguntas, soporte, personalización de LaTeX
     - Usuarios
     - Independientes
     - No aplica
   * - ``_static/``, ``_templates/``, ``_themes/``
     - Recursos, plantilla HTML y tema propio
     - Construcción
     - Presentación
     - Recursos gráficos sí; tema propio no (Furo)
   * - ``conf.py``, ``Makefile``, ``make.bat``
     - Configuración y construcción
     - Mantenedores
     - Única configuración
     - Ver §3

Por tipo: 155 ``.rst``, 33 ``.png``, 7 ``.py``, 3 ``.svg``, 3 ``.dot``, 2 ``.html``, 1 ``.puml`` y otros siete. No hay ningún ``.md`` en ``doc/``, aunque ``index.rst`` anuncia que Sphinx admite MyST.

.. _knowledge-base-research-sphinx-analysis-2-lecturas-obligatorias-38:

2. Lecturas obligatorias (§38)
------------------------------

Se leyeron **completos** los doce archivos que exige la instrucción.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Archivo
     - Líneas
     - Lo que establece (hechos leídos)
   * - ``doc/Makefile``
     - 20
     - ``SOURCEDIR = .``, ``BUILDDIR = _build``; ejecuta ``../sphinx/cmd/build.py`` con el modo ``-M`` y delega en Sphinx cualquier objetivo
   * - ``doc/make.bat``
     - 35
     - Las mismas dos variables; mensaje de ayuda si no encuentra ``sphinx-build``
   * - ``doc/conf.py``
     - 372
     - Diez extensiones integradas; ``nitpicky = True``; ``show_warning_types = True``; ``exclude_patterns = ['_build']``; tema propio; ``intersphinx`` a tres proyectos; 82 excepciones en ``nitpick_ignore``; redirecciones de páginas movidas (§5)
   * - ``doc/index.rst``
     - 193
     - Portada y cuatro ``toctree`` con título: *The Basics*, *User guide*, *Community*, *Reference*
   * - ``doc/glossary.rst``
     - 118
     - Directiva ``glossary`` con 15 términos; la etiqueta ``.. _glossary:``
   * - ``doc/changes/index.rst``
     - 74
     - Incluye ``../../CHANGES.rst`` y un ``toctree`` de 48 series anteriores
   * - ``doc/development/index.rst``
     - 19
     - Etiqueta ``extending-sphinx``; tutoriales, guías y temas HTML
   * - ``doc/internals/index.rst``
     - 16
     - Contribución, política de IA, proceso de publicación, organización, código de conducta
   * - ``doc/extdev/index.rst``
     - 255
     - Objetos de una extensión, las cinco fases de construcción (diagrama Graphviz), metadatos de extensión y la API
   * - ``doc/usage/index.rst``
     - 22
     - Diez secciones de uso
   * - ``doc/tutorial/index.rst``
     - 38
     - Ocho pasos del tutorial
   * - ``doc/man/index.rst``
     - 22
     - Herramientas principales y adicionales

**Lecturas adicionales:** ``internals/organization.rst`` (completo), las secciones «Contribute documentation» y «Build the documentation» de ``internals/contributing.rst``, «Versioning», «Deprecating a feature» y «Deprecation policy» de ``internals/release-process.rst``, ``CONTRIBUTING.rst`` de la raíz, el inicio de ``CHANGES.rst``, ``.github/workflows/builddoc.yml``, el entorno ``docs`` de ``tox.ini`` y ``doc/_static/Makefile``.

**Uso de las prácticas del §39** (conteos en los ``.rst`` de ``doc/``):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Práctica
     - Uso observado
   * - ``toctree``
     - 35 directivas
   * - ``:ref:`` / ``:doc:`` / ``:term:``
     - 303 / 101 / 55
   * - Etiquetas explícitas
     - 155 en 88 archivos
   * - Inclusiones
     - 33 ``include`` o ``literalinclude``; las de la raíz evitan duplicar autoridades
   * - Generación desde el código
     - 281 directivas ``auto*`` (``autodoc``)
   * - Referencias externas
     - ``intersphinx`` a Python, Requests y Read the Docs; ``extlinks`` para la documentación de docutils
   * - Internacionalización
     - ``gettext_compact = False``; el flujo se describe en ``usage/advanced/intl.rst`` con la figura PlantUML (§8)
   * - Anotaciones de versión
     - 886 (§7)

.. _knowledge-base-research-sphinx-analysis-3-construccion-y-raices-40:

3. Construcción y raíces (§40)
------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dato
     - Valor
   * - Directorio fuente
     - ``doc/`` (``SOURCEDIR = .`` desde ``doc/``); ``conf.py`` está en él, así que el directorio de configuración coincide con el fuente
   * - Directorio de salida del ``Makefile``
     - ``doc/_build/``, ignorado en ``.gitignore`` y excluido en ``exclude_patterns``
   * - Directorio de salida de CI y de ``tox``
     - ``build/sphinx/`` en la raíz del repositorio: ``sphinx-build -M html ./doc ./build/sphinx --fail-on-warning``
   * - Avisos
     - ``--fail-on-warning`` en CI, ``tox`` y la guía de contribución; el ``Makefile`` no lo fija
   * - Linux y Windows
     - ``Makefile`` y ``make.bat`` fijan las mismas dos variables y el mismo modo ``-M``; difieren en cómo se localiza ``sphinx-build`` (``make.bat`` imprime ayuda y sale 1 si no lo encuentra)
   * - Resolución de rutas
     - Todo es relativo a ``doc/``: ``SOURCEDIR = .``; los recursos se citan con rutas absolutas desde la raíz fuente (``/_static/...``)
   * - Códigos de salida
     - Según ``man/sphinx-build.rst``: con ``--fail-on-warning``, sale 1 si hubo avisos, y desde 8.1 termina la construcción completa antes de salir
   * - Reproducibilidad
     - Dependencias del grupo ``docs`` en ``pyproject.toml`` y ``uv.lock``; la CI instala con ``uv pip install . --group docs``

**Implicaciones de usar** ``doc/`` **como raíz para ehangor:** la orden de construcción pasa de ``docs/source`` a ``doc``; el directorio de salida, el ``.gitignore`` y ``exclude_patterns`` deben declarar ``doc/_build/``; ninguna ruta de un documento puede depender de ``source/``. ehangor conserva ``uv`` y ``tools/verification/run_checks.py`` como forma de construir: no adopta el ``Makefile`` para reproducir la orden interna de Sphinx.

**Hecho relevante para ehangor:** el propio proyecto tiene **dos** directorios de salida según quién construye. El ``Makefile`` y la CI no coinciden. ehangor tiene una sola orden de construcción (``tools/verification/run_checks.py``); si adopta ``doc/`` y ``doc/_build/``, la orden y el ``.gitignore`` deben declarar el mismo directorio.

.. _knowledge-base-research-sphinx-analysis-4-nitpicky-y-sus-excepciones-39:

4. ``nitpicky`` y sus excepciones (§39)
---------------------------------------

``nitpicky = True`` convierte en aviso toda referencia cruzada sin destino. Con ``--fail-on-warning``, ese aviso rompe la construcción. Las excepciones se declaran **una a una** en ``nitpick_ignore`` como pares (tipo, destino); hay 82. La mayoría llevan un comentario que nombra la API que produce la referencia (por ejemplo, ``# sphinx.application.Sphinx.connect``).

**Lo que se toma:** la regla, no la lista. Activar el modo estricto y declarar cada excepción como un par concreto con el motivo junto a ella. No se copia ninguna de las 82 excepciones: son propias de la API de Sphinx.

**Estado en ehangor:** la construcción ya usa ``-W`` (avisos como errores). ``nitpicky`` no está activo; ehangor no usa referencias de dominio de Python en sus documentos, así que su efecto se limitaría a ``:ref:``, ``:doc:`` y ``:term:``, que Sphinx ya avisa sin ``nitpicky``. Su activación se evalúa con la migración, no antes.

.. _knowledge-base-research-sphinx-analysis-5-identidad-persistente-y-paginas-movidas-39:

5. Identidad persistente y páginas movidas (§39)
------------------------------------------------

``conf.py`` define ``build_redirects``: al terminar una construcción HTML, escribe una página de redirección en cada ruta antigua que ya no existe (``changes.html`` → ``changes/index.html``, siete rutas de ``development/``). Sphinx cambia la ubicación de sus documentos, pero **conserva la dirección publicada**.

``index.rst`` y los índices de sección usan **etiquetas explícitas** (``.. _get-started:``, ``.. _user-guides:``, ``.. _extending-sphinx:``) y las referencias apuntan a la etiqueta, no a la ruta. En ``doc/`` hay 155 etiquetas explícitas en 88 archivos y 51 usos de ``:term:``.

**Lección para la** :doc:`gestión de configuración </standards/configuration-management>`\ **:** mover un documento cambia su nombre de documento; una etiqueta estable y una redirección conservan su identidad para quien enlaza. ehangor no publica su documentación en un sitio, así que la redirección no aplica hoy; la etiqueta estable sí.

.. _knowledge-base-research-sphinx-analysis-6-registro-de-cambios-changesrst-frente-a-docchanges-42:

6. Registro de cambios: ``CHANGES.rst`` frente a ``doc/changes/`` (§42)
-----------------------------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Naturaleza
     - Nombre
   * - ``CHANGES.rst`` (raíz, 106 líneas)
     - Registro **vivo** de la versión en desarrollo y la última publicada («Release 9.3.0 (in development)», «Release 9.2.0 (released Oct 20, 2026)»), con secciones fijas: dependencias, cambios incompatibles, obsolescencias, funciones añadidas, errores corregidos, pruebas
     - Sin versión en el nombre
   * - ``doc/changes/<serie>.rst`` (48 archivos)
     - **Registros históricos** cerrados, uno por serie (``9.0.rst`` reúne de 9.0.0 a 9.0.4)
     - La versión **es** el contenido
   * - ``doc/changes/index.rst``
     - Incluye el vivo y enlaza los históricos
     - Estable

La guía de contribución pide una línea en ``CHANGES.rst`` para todo cambio no trivial, y la de organización pide atribuir al autor en el commit y en esa línea.

**Seis cosas distintas**, que Sphinx no mezcla:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Concepto
     - En Sphinx
     - En ehangor
   * - Historial de versiones del producto
     - ``CHANGES.rst`` y ``doc/changes/``
     - No existe: ehangor no ha publicado versiones (0.1.0 sin etiquetas). **No se crea** a partir de las versiones de las instrucciones operativas
   * - Historial de modificaciones documentales
     - El historial de Git
     - El historial de Git
   * - Registro de decisiones
     - No hay registro de decisiones en ``doc/``
     - Registro de decisiones y ADR
   * - Informe de ejecución
     - No hay
     - Registros históricos de cada instrucción (``succession/``)
   * - Evidencia
     - No se versiona evidencia en ``doc/``
     - ``quality/experiments/`` y la evidencia de cierre
   * - Línea base
     - La publicación de una versión (flujo ``create-release.yml``); las etiquetas no se examinaron (clon superficial)
     - Commit aprobado y registrado (:doc:`gestión de configuración </standards/configuration-management>`)

**Lección:** un nombre con versión es correcto cuando el documento **es** el registro de esa versión y no cambiará; el documento vivo no lleva versión en su nombre. Es el mismo criterio que la :doc:`gestión de configuración </standards/configuration-management>` aplica a ehangor: la matriz de cumplimiento es canónica y sin versión; el informe de la 1.1.0 es un registro histórico.

.. _knowledge-base-research-sphinx-analysis-7-gobierno-y-contribucion-41:

7. Gobierno y contribución (§41)
--------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Lo que establece
   * - Organización
     - Los desarrolladores principales tienen escritura; cambios dudosos o extensos van por solicitud de cambio revisada por otro; los triviales pueden ir directos con las pruebas en verde
   * - Contribución documental
     - Se modifica ``doc/``; la guía reconoce con un ``todo`` que falta una guía documental más extensa
   * - Versionado y obsolescencia
     - Una función obsoleta en A.x sigue funcionando en A.x.x y B.x.x (con aviso) y se elimina en C.0.0; el aviso se nombra por la versión de eliminación (``RemovedInSphinxXXWarning``)
   * - Anotaciones de versión
     - 886 directivas ``versionadded``, ``versionchanged``, ``deprecated`` o ``versionremoved`` en ``doc/``
   * - Verificación
     - La CI construye con ``--fail-on-warning``; ``sphinx-lint`` está en el grupo de lint

**Documentos de uso frente a documentos de gobierno:** ``usage/``, ``tutorial/``, ``development/``, ``extdev/`` y ``man/`` explican cómo usar o extender el producto; ``internals/`` (contribución, política de IA, proceso de publicación, organización, código de conducta) gobierna el desarrollo del propio proyecto. Los dos conviven bajo la misma raíz y el mismo índice, en bloques de navegación distintos («User guide» frente a «Community»).

.. _knowledge-base-research-sphinx-analysis-8-graficos-plantillas-y-presentacion-39:

8. Gráficos, plantillas y presentación (§39)
--------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Hecho
   * - Diagramas
     - Tres ``.dot`` en ``_static/diagrams/``, insertados con la directiva ``graphviz`` (extensión integrada) y generados en cada construcción
   * - PlantUML
     - Un solo diagrama (``_static/translation.puml``). Sus salidas ``.svg`` y ``.png`` están **versionadas** y se generan con ``_static/Makefile`` (``plantuml -tsvg``, ``plantuml -tpng``), fuera de la construcción de Sphinx. El documento las inserta con ``figure:: /_static/translation.*``, y Sphinx elige el formato según el constructor
   * - Plantillas de presentación
     - ``_templates/contents.html`` y el tema ``_themes/sphinx13``: son plantillas **de presentación**. No hay plantillas metodológicas de documentos

**Lección para la dirección PlantUML de ehangor:** hay dos formas documentadas aquí. Generar en la construcción (como Graphviz) exige la herramienta en cada entorno; versionar la salida generada desde la fuente (como el ``.puml``) exige un control de que la salida corresponde a la fuente. ehangor decide entre ellas en la :doc:`estrategia documental </engineering/documentation-strategy>`.

9. Aplicabilidad
----------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Práctica de Sphinx
     - Clasificación
     - Condición
   * - Raíz ``doc/`` con ``conf.py`` y ``Makefile`` dentro, ``SOURCEDIR = .``
     - ``ADAPT``
     - Dirección aprobada de la 1.1.1; la migración física no empieza en esta instrucción
   * - Un solo directorio de salida ``doc/_build/``
     - ``ADAPT``
     - Mejor que el modelo de dos salidas de la referencia
   * - ``nitpicky`` con excepciones individuales y motivadas
     - ``DEFER``
     - Se evalúa con la migración
   * - Etiquetas explícitas estables
     - ``ADAPT``
     - Ya en uso en Markdown con anclas; se formaliza en el estándar de nombres
   * - Redirecciones de páginas movidas
     - ``NOT_APPLICABLE``
     - ehangor no publica un sitio
   * - Registro vivo sin versión y registros históricos con versión
     - ``ADAPT``
     - Criterio de la gestión de configuración
   * - Glosario con ``:term:``
     - ``ADAPT``
     - Al migrar a RST
   * - PlantUML con salida versionada y su receta
     - ``DEFER``
     - Requiere decidir generación en construcción o salida versionada con control
   * - Tema propio
     - ``NOT_APPLICABLE``
     - ehangor usa Furo

10. Límites
-----------

- Clon superficial: no se examinó la historia de ``doc/``.
- No se construyó la documentación de Sphinx: los hechos de construcción proceden de los archivos leídos, no de una ejecución.
- De los 209 archivos de ``doc/`` se leyeron completos los doce obligatorios y ``organization.rst``, y secciones de otros cinco; el resto se inventarió por ruta y tipo.
