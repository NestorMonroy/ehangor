.. _project-management-execution-register:

=======================
Registro de ejecuciones
=======================

:Responsabilidad: identificar cada ejecución de una instrucción operativa de ``ehangor``: instrucción de procedencia, fecha, alcance, configuraciones inicial, examinada y publicada, resultado, obligaciones relacionadas, decisiones, limitaciones, evidencia y frontera de continuación. Fija además qué identifica cada commit de una ejecución y qué verificaciones exige un cambio posterior a la verificación.
:Estado: autoridad persistente desde la instrucción ehangor 1.2.1 (§34 a §41, §112, §113 y §117), 2026-11-28. Una entrada por ejecución: se abre al empezar y se completa al cerrar. Sustituye a los informes por instrucción, que no se vuelven a crear (§6).
:Fuentes de los datos: ``git log``, ``git show``, ``git diff``, ``git merge-base --is-ancestor`` y el *reflog* de ``origin/main`` y ``origin/develop`` del clon de trabajo, consultados el 2026-11-28; los registros JSON de ``quality/experiments/``; el :doc:`registro de ramas </project-management/repository-branches>`. Lo que solo consta en un informe retirado se marca como **declarado**.

1. Responsabilidad y autoridades relacionadas
---------------------------------------------

Este registro identifica ejecuciones y remite al resto; no repite su contenido.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Responsabilidad
     - Autoridad
     - Qué toma este registro
   * - Veredicto de cada obligación
     - :doc:`Matriz de cumplimiento </project-management/compliance-matrix>`
     - El prefijo de las obligaciones (``I100-…``, ``I110-…``) y el recuento del §5.1, por referencia
   * - Frontera de continuación: hecho, pendiente, bloqueos, decisiones
     - :doc:`Plan de continuidad </project-management/continuity-plan>`
     - La sección de cada ejecución
   * - Ramas, su SHA final y su cierre
     - :doc:`Registro de ramas </project-management/repository-branches>`
     - Las ramas de cada ejecución
   * - Solicitudes de cambio y hallazgos
     - :ref:`Registro de hallazgos <requirements-traceability-6-solicitudes-de-cambio-y-hallazgos>`
     - La solicitud ``S-n`` de cada instrucción y los hallazgos citados
   * - Política de evidencia y registro de cierre
     - :ref:`Modelo de verificación, §9 <quality-verification-model-9-politica-de-evidencia>`
     - Las rutas de los registros de cada ejecución
   * - Procedimiento de agentes
     - :doc:`Coordinación de agentes </project-management/agent-coordination>`
     - Los agentes y ramas de cada ejecución
   * - Transición desde ``queued-media-downloader``
     - :doc:`Sucesión </project-management/succession/index>`
     - Nada: la sucesión es la ejecución 1.0.0 y no recibe ejecuciones posteriores

**Por qué un documento nuevo y aquí.** Ninguna autoridad existente registra la identidad de una ejecución: la matriz da veredictos por obligación sin configuraciones; el plan de continuidad, la frontera sin SHA ni evidencia; el registro de ramas, ramas y no alcance ni resultado; el registro de hallazgos, una fila por solicitud sin configuración; el gobierno (§7.3) registra cambios de las instrucciones del predecesor. Las ejecuciones son registros de la gestión del proyecto, por eso el registro está en ``project-management/``, junto a la matriz, el plan y el registro de ramas.

2. Campos de una entrada
------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Contenido
     - Fuente comprobable
   * - Identidad
     - ``RUN-<versión de la instrucción>``; una segunda ejecución de la misma instrucción llevaría el sufijo ``-b``
     - Este registro
   * - Instrucción de procedencia
     - Versión, título y solicitud de cambio ``S-n``
     - Registro de hallazgos
   * - Fecha
     - Primer y último commit de la ejecución (UTC)
     - ``git log --format=%aI``
   * - Alcance
     - Una línea; el detalle está en la instrucción y en la matriz
     - Instrucción
   * - Configuración inicial
     - Ramas permanentes y SHA al empezar
     - ``git rev-parse``, registro de ramas
   * - Ramas
     - Rama de trabajo y ramas auxiliares
     - Registro de ramas
   * - Configuración examinada
     - Commit sobre el que se ejecutaron las siete verificaciones, con el registro que lo prueba
     - Campo ``commit`` del registro JSON
   * - Commits de evidencia
     - Commits posteriores a la examinada, con su clase de cambio (§3.2)
     - ``git diff --stat``
   * - Configuración publicada
     - SHA final de la rama permanente y hora de publicación
     - *Reflog* de la referencia remota, ``git ls-remote``
   * - Resultado
     - Códigos de salida y poblaciones, por referencia al registro
     - Registro JSON
   * - Obligaciones
     - Prefijo en la matriz
     - Matriz, §4 y §5.1
   * - Decisiones
     - Decisiones tomadas o pendientes, por referencia
     - Plan de continuidad, gobierno
   * - Limitaciones
     - Lo no verificado y por qué
     - —
   * - Evidencia
     - Rutas de los registros versionados
     - ``quality/experiments/``
   * - Frontera de continuación
     - Sección del plan de continuidad
     - Plan de continuidad

.. _project-management-execution-register-3-identidad-de-configuraciones-y-evidencia-posterior:

3. Identidad de configuraciones y evidencia posterior
-----------------------------------------------------

3.1 Distinciones
~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Término
     - Qué identifica
     - Cómo se prueba
   * - Commit examinado
     - El árbol sobre el que se ejecutaron las verificaciones, con el árbol de trabajo limpio
     - ``commit`` y ``worktree_clean`` del registro de ``run_checks.py --record``
   * - Commit que introduce evidencia
     - El que versiona el registro de un commit anterior; nunca puede ser el examinado
     - ``git log --diff-filter=A -- <registro>``
   * - Commit de publicación
     - El SHA que queda en la rama permanente remota
     - *Reflog* de ``origin/<rama>`` o ``git ls-remote``
   * - Configuración funcional
     - ``ehangor/``, las pruebas de los componentes del producto (``tests/<componente>/``), ``pyproject.toml``, ``uv.lock``, ``scripts/`` y los manifiestos de dependencias
     - ``git diff <examinado> <publicado> -- <rutas>``
   * - Configuración de herramientas
     - ``tools/``, ``.githooks/``, las demás pruebas de ``tests/`` y ``docs/source/conf.py``
     - Ídem
   * - Configuración documental
     - El resto de ``docs/source/``, incluidos los registros de evidencia
     - Ídem

Una configuración publicada es **equivalente** a la examinada en una clase solo si ``git diff`` entre ambas está vacío para las rutas de esa clase. La presencia de un registro de evidencia no la hace equivalente.

3.2 Qué verificaciones exige un cambio posterior
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase del cambio entre el commit examinado y el publicado
     - Verificaciones que se repiten sobre el publicado
   * - Funcional o de herramientas
     - Las siete (``run_checks.py --record``), con su registro
   * - Documental con cambio de contenido, enlaces, ``toctree`` o matriz de cumplimiento
     - ``requirements`` (``check_requirements_model`` y ``check_compliance``), ``docs`` (construcción con ``-W``), ``check_toctree`` y, por prudencia, ``pytest tests/documentation`` (construye con el ``conf.py`` real; unos segundos); si cambian catálogos de ``requirements/``, ``pytest tests/tools/requirements/test_markdown_rst_equivalence.py``
   * - Solo registros de evidencia nuevos (``.json``) y entradas de este registro o del registro de ramas
     - Las de la fila anterior: las entradas son documentos y pueden romper enlaces

``format``, ``lint``, ``types`` y ``architecture`` solo leen código Python y ``pyproject.toml``; un cambio documental no los afecta. El resto de ``tests`` tampoco, mientras ninguna prueba lea el contenido de ``docs/source/``: el 2026-11-28 las únicas lecturas de la raíz documental real son ``conf.py``, ``index.md`` y la existencia de ``knowledge-base/references/`` (``grep -rn "ROOT /" tests``), y un cambio en esos tres archivos es de herramientas. Si una prueba nueva leyera documentos, la fila documental incluiría ``tests``. Desde ``f9c385b`` (1.2.1), ``tests/tools/requirements/test_markdown_rst_equivalence.py`` lee los catálogos de ``requirements/``: un cambio documental en ellos exige también esa prueba. Actualización de la 1.4.0: la raíz es ``doc/``, ``index.md`` es ``index.rst``, ``knowledge-base/references/`` ya no contiene material de terceros y esa prueba es ahora ``tests/tools/requirements/test_rst_fixture_representation.py``.

3.3 Procedimiento de cierre
~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Congelar la candidata ``C`` con el árbol limpio y ejecutar ``run_checks.py --record`` fuera del repositorio.
2. Crear un commit de evidencia ``E`` que solo añada el registro de ``C``, las entradas de este registro y del de ramas y las líneas que los citan. Si hacen falta otros cambios (por ejemplo, veredictos que dependen de esa evidencia), van en ``E`` y la clasificación del §3.2 lo refleja.
3. Clasificar ``git diff --stat C E`` con el §3.2 y ejecutar sobre el árbol de ``E`` las verificaciones que correspondan; el *hook* ``pre-push`` repite además las siete al publicar.
4. Publicar ``E``. La configuración publicada es ``E``; la examinada sigue siendo ``C``, y ninguna respuesta afirma que las siete verificaciones se ejecutaron sobre ``E`` si no consta un registro de ``E``.
5. **No se crea otro commit para documentar la verificación de E.** Sus códigos de salida van en la respuesta de cierre, y la ejecución siguiente los asienta en su propia entrada al recuperar el estado (instrucción 1.2.1, §17), donde vuelve a verificar la configuración publicada. Así la cadena termina en ``E``.

3.4 Caso: ``dd9523d`` frente a ``2a7e964`` (1.2.0)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Examinado:** ``dd9523de2b17a9928463b0450d578772ded92f2a`` (:download:`closure-1-2-0-checks.json <../quality/experiments/closure-1-2-0-checks.json>`: siete verificaciones, código 0, árbol limpio, 2026-11-27T23:46:35Z; el registro del clon limpio también es de ``dd9523d``).
- **Publicado:** ``2a7e9640e42ea61600bd49c5e019110d873e2217`` en ``develop`` (*reflog* de ``origin/develop``: 2026-11-28 00:04:31 UTC).
- **Diferencia:** ``git diff --stat dd9523d 2a7e964`` da 9 archivos, todos en ``docs/source/``: los dos registros JSON, el informe de la 1.2.0, el índice de sucesión, 15 veredictos de la matriz de cumplimiento, el registro de ramas, el registro de hallazgos y la matriz de disposición (CSV y vista). ``git diff dd9523d 2a7e964 -- ehangor tests tools scripts .githooks pyproject.toml uv.lock docs/source/conf.py`` está vacío.
- **Clasificación:** funcional y de herramientas equivalentes; documental distinta (contenido, matriz y ``toctree``). Exigía la fila documental del §3.2. Ningún registro versionado de la 1.2.0 prueba que se ejecutara sobre ``2a7e964``; el *hook* ``pre-push`` debió ejecutar las siete al publicar, pero su salida no se conservó.
- **Verificación en la 1.2.1** (2026-11-28T01:06Z a 01:07Z, clon local nuevo en ``2a7e964``, árbol limpio, Linux-6.18.44 x86_64, Python 3.13.18, Sphinx 8.2.3, ``uv.lock`` SHA-256 ``6af0478f…7f77``, igual al de ``dd9523d``), con ``uv run --frozen``:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Orden
     - Código
     - Resultado
   * - ``python -m tools.requirements.check_requirements_model``
     - 0
     - 0 enlaces rotos; modelo correcto
   * - ``python -m tools.governance.check_compliance``
     - 0
     - 406 obligaciones, 406 aplicables
   * - ``python -m tools.documentation.check_toctree --root docs/source``
     - 0
     - 0 entradas rotas, 0 huérfanos, 237 documentos
   * - ``sphinx-build -E -W --keep-going -q -b html docs/source <salida temporal>``
     - 0
     - Sin avisos
   * - ``pytest -q -p no:cacheprovider tests/documentation``
     - 0
     - 10 satisfactorias

Las pruebas de ``tests/documentation/`` construyen documentaciones mínimas con el ``conf.py`` real; el diff no cambió ``conf.py``, pero la auditoría de la 1.2.1 las cuenta como afectadas y se ejecutaron igualmente. Las filas I120-123 e I120-126 de la matriz, que pasaron a ``SATISFIED`` en ``2a7e964``, citan evidencia de ``dd9523d``, no del commit que las cambió.

Conclusión: la configuración publicada de la 1.2.0 es ``2a7e964``; la examinada por las siete verificaciones, ``dd9523d``; las verificaciones documentales de ``2a7e964`` dan 0. Afirmar «siete verificaciones sobre ``2a7e964``» seguiría siendo falso.

4. Ejecuciones
--------------

RUN-1.0.0
~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Contenido
   * - Instrucción
     - 1.0.0, transición desde ``queued-media-downloader`` (:ref:`S-01 <requirements-traceability-6-solicitudes-de-cambio-y-hallazgos>`)
   * - Fecha
     - 2026-11-26T23:55Z (``fd20093``, primer commit, sin padres) a 2026-11-27T01:13Z (``050afa5``)
   * - Alcance
     - Establecer ``ehangor`` desde el predecesor ``d40f2d1`` con historia propia, documentación en ``docs/source/``, ffmpeg fuera del repositorio y la línea base de análisis
   * - Configuración inicial
     - Repositorio nuevo; predecesor en ``d40f2d1b621c53b7fa1f45beb4294aeff5154e93``, intacto (:doc:`sucesión </project-management/succession/index>`)
   * - Ramas
     - ``main``
   * - Examinada
     - ``4c7677605efde8f91dd60f6e5fbd4c47d4ac27d4``: siete verificaciones por el *hook* ``pre-push`` y desde un clon limpio (declarado en el :ref:`informe final, §4 <project-management-succession-final-report-4-publicacion-y-clon-limpio>`; sin registro JSON, que no existía)
   * - Commits de evidencia
     - ``050afa5``: solo el §4 del informe final (documental)
   * - Publicada
     - ``main`` = ``050afa5abbe77335b3bfa9c150f306782fbbbba3`` (*reflog*: ``4c76776`` a las 01:07:25 y ``050afa5`` a las 01:15:21 UTC del 2026-11-27)
   * - Resultado
     - Siete verificaciones con código 0, 657 pruebas satisfactorias (declarado, informe final, §1 y §4)
   * - Obligaciones
     - ``I100-…`` en la :doc:`matriz </project-management/compliance-matrix>`
   * - Decisiones
     - ADR-0037 (identidad) y ADR-0038 (ffmpeg); pendientes en el plan de continuidad
   * - Limitaciones
     - Windows sin verificar; salidas de las verificaciones no versionadas
   * - Evidencia
     - :doc:`Informe final </project-management/succession/final-report>` (registro de la sucesión), :doc:`equivalencia de pruebas </project-management/succession/test-equivalence>`, :doc:`inventario del predecesor </project-management/succession/predecessor-inventory>`
   * - Frontera
     - :ref:`Plan de continuidad, §1 a §5 <project-management-continuity-plan-4-trabajo-pendiente>`

.. _project-management-execution-register-run-110:

RUN-1.1.0
~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Contenido
   * - Instrucción
     - 1.1.0, reconciliación y cualificación de fundamentos (:ref:`S-02 <requirements-traceability-6-solicitudes-de-cambio-y-hallazgos>`)
   * - Fecha
     - 2026-11-27T19:38Z (``18a2de0``) a 2026-11-27T20:38Z (``5e1af48``)
   * - Alcance
     - Reconciliar la 1.0.0, preservar las investigaciones de Android 17, analizar kaupamex-docs y Thyrox, y establecer el método de investigación, el modelo de productos de trabajo y la estrategia documental
   * - Configuración inicial
     - ``main`` = ``origin/main`` = ``050afa5abbe77335b3bfa9c150f306782fbbbba3``; rama ``analyze-libvlcsharp-android`` en el mismo commit con trabajo sin publicar (declarado; matriz, I110-06)
   * - Ramas
     - ``analyze-libvlcsharp-android`` (``18a2de0``, ``bb96157``) e ``instruction-1-1-0`` (``80dd76f``, ``a33b961``, ``d0e4e4f``, ``195d6fe``, ``5e1af48``), integradas en ``main`` por *fast-forward* (:ref:`registro de ramas, §3 <project-management-repository-branches-3-ramas-temporales-cerradas>`)
   * - Examinada
     - ``195d6feadf5c445ef22b40c2f9a64f130cd12886``: siete verificaciones por el *hook* ``pre-push`` y desde un clon limpio de GitHub (declarado; sin registro JSON)
   * - Commits de evidencia
     - ``5e1af48``: solo el §6 del informe de la 1.1.0 (documental)
   * - Publicada
     - ``main`` = ``5e1af48105de00aa3b2b585385cfc37ce2e02691`` (*reflog*: ``bb96157`` 19:57:04, ``195d6fe`` 20:30:48, ``5e1af48`` 20:43:44 UTC)
   * - Resultado
     - Declarado: 665 pruebas satisfactorias de 680 recogidas (15 deseleccionadas: 10 ``windows``, 5 ``network``), siete verificaciones con código 0. Clon limpio de ``195d6fe``: 410 archivos, ``uv sync`` 0, ``ehangor --version`` → ``ehangor 0.1.0``, hooks ``install`` y ``check`` 0; sin la build de ffmpeg, siete verificaciones en verde con 663 satisfactorias y 2 omitidas; con la build obtenida por ``scripts.acquire_ffmpeg``, 665 satisfactorias
   * - Obligaciones
     - ``I110-…`` en la :doc:`matriz </project-management/compliance-matrix>`; las citas a «informe de la 1.1.0, §N» remiten al informe retirado (§5)
   * - Decisiones
     - Las cinco que requieren aprobación del :ref:`plan de continuidad, §8 <project-management-continuity-plan-8-pendientes-reconciliados-110-66>`
   * - Limitaciones
     - Salidas de las verificaciones no versionadas; ``kaupamex_reference`` ``PARTIALLY_QUALIFIED`` y método de derivación de FR ``PROPOSED`` en su cierre
   * - Evidencia
     - :doc:`Búsquedas de ausencia de Android 17 </quality/experiments/android-17-absence-searches>`; informe retirado (§5)
   * - Frontera
     - :ref:`Plan de continuidad, §6 a §8 <project-management-continuity-plan-6-secuencia-de-continuidad-110>`

RUN-1.1.1
~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Contenido
   * - Instrucción
     - 1.1.1, cierre de brechas y cualificación (:ref:`S-03 <requirements-traceability-6-solicitudes-de-cambio-y-hallazgos>`)
   * - Fecha
     - 2026-11-27T21:14Z (``7923bc4``) a 2026-11-27T22:06Z (``2409ffe``)
   * - Alcance
     - Matriz de cumplimiento como autoridad persistente, inventarios de referencias, prácticas de BABOK, PMBOK 8 y UML, preparación de ``doc/``, política de evidencia y registro de cierre
   * - Configuración inicial
     - ``main`` = ``5e1af48105de00aa3b2b585385cfc37ce2e02691`` (:ref:`matriz, §5.2 <project-management-compliance-matrix-52-poblaciones-del-producto-111>`)
   * - Ramas
     - ``close-qualification-gaps``, 15 commits desde ``5e1af48`` (``git rev-list --count 5e1af48..2409ffe``)
   * - Examinada
     - ``b8ee8f7ba4d2aaa8e9fd9af9dea447b18abf06e1`` (``closure-1-1-1-checks.json``, árbol limpio, 2026-11-27T21:54:50Z)
   * - Commits de evidencia
     - ``da8f949`` (registro de ``b8ee8f7``, matriz de disposición, modelo de verificación) y ``2409ffe`` (registro del clon limpio y las mismas dos tablas): solo documentales
   * - Publicada
     - ``main`` = ``2409ffe8a0f4de7f1573e956af9805a41568b820`` (*reflog*: ``da8f949`` 22:00:46, ``2409ffe`` 22:11:42 UTC). El clon limpio verificó ``da8f949``; ``2409ffe`` no tiene registro propio
   * - Resultado
     - Siete verificaciones con código 0 en ``b8ee8f7`` y en el clon limpio de ``da8f949`` (registros JSON). Conteos de pytest declarados en el :ref:`modelo de verificación, §9 <quality-verification-model-9-politica-de-evidencia>`, no en los registros (formato 1, sin totales): 691 satisfactorias y 15 deseleccionadas; en el clon, 689, 2 omitidas por la build de ffmpeg y 15
   * - Obligaciones
     - ``I111-…`` en la :doc:`matriz </project-management/compliance-matrix>`
   * - Decisiones
     - Plan de continuidad, §9
   * - Limitaciones
     - La respuesta final no se versionó: I111-91 e I111-99 a I111-101 son ``NOT_VERIFIED``. Registros en formato 1 (sin rama ni población de pytest)
   * - Evidencia
     - :download:`closure-1-1-1-checks.json <../quality/experiments/closure-1-1-1-checks.json>`, :download:`closure-1-1-1-clean-clone.json <../quality/experiments/closure-1-1-1-clean-clone.json>`
   * - Frontera
     - :ref:`Plan de continuidad, §9 <project-management-continuity-plan-9-continuidad-tras-la-111-84-a-89>`

.. _project-management-execution-register-run-120:

RUN-1.2.0
~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Contenido
   * - Instrucción
     - 1.2.0, normativa, productos de trabajo e infraestructura propia (:ref:`S-04 <requirements-traceability-6-solicitudes-de-cambio-y-hallazgos>`)
   * - Fecha
     - 2026-11-27T22:37Z (``cf43cf5``) a 2026-11-27T23:58Z (``2a7e964``)
   * - Alcance
     - Normativa propia, contratos individuales de productos de trabajo, separación de herramientas en ``tools/``, matriz por obligación individual, ``develop`` y política de ramas, Thyrox como referencia
   * - Configuración inicial
     - ``main`` = ``origin/main`` = ``2409ffe8a0f4de7f1573e956af9805a41568b820``; ``develop`` no existía y se creó desde ``main`` (:ref:`registro de ramas, §1 <project-management-repository-branches-1-estado-inicial-de-la-120>`)
   * - Ramas
     - Trabajo: ``analysis/engineering-and-documentation-governance``, desde ``develop`` = ``2409ffe`` (primer commit ``cf43cf5``). Frentes en la tabla de abajo
   * - Examinada
     - ``dd9523de2b17a9928463b0450d578772ded92f2a`` (rama de trabajo, árbol limpio, 2026-11-27T23:46:35Z) y el clon limpio de ``develop`` en el mismo commit (23:56:21Z)
   * - Commits de evidencia
     - ``2a7e964``: documental con veredictos (§3.4)
   * - Publicada
     - ``develop`` = ``2a7e9640e42ea61600bd49c5e019110d873e2217`` (*fast-forward* local 23:49:48 a ``dd9523d`` y 00:01:22 a ``2a7e964``; *reflog* de ``origin/develop``: ``dd9523d`` 23:52:56, ``2a7e964`` 00:04:31 UTC). ``main`` sin cambios
   * - Resultado
     - Siete verificaciones con código 0 en ``dd9523d``: 787 satisfactorias, 0 omitidas, 15 deseleccionadas; en el clon limpio, 785 y 2 omitidas (build de ffmpeg). Poblaciones en el campo ``tests`` de los registros. Las pruebas de los componentes del producto (561 recogidas) son los mismos archivos que en la 1.1.1 (``git diff --name-status 2409ffe 2a7e964 -- tests`` solo cambia ``conftest.py`` y las pruebas de herramientas)
   * - Obligaciones
     - ``I120-…`` en la :doc:`matriz </project-management/compliance-matrix>`; las citas a «informe de la 1.2.0, §N» remiten al informe retirado (§5)
   * - Decisiones
     - Uso de agentes por orden del Responsable (``I120-05a``; :ref:`coordinación de agentes, §1 <project-management-agent-coordination-1-autorizacion>`); pendientes en el plan de continuidad, §10
   * - Limitaciones
     - Borrado remoto de ramas rechazado (H-37). ``2a7e964`` cambió entradas de los gates ``requirements`` y ``docs`` (y de las pruebas de documentación, según la auditoría) sin registro de que se repitieran; verificado en la 1.2.1 (§3.4). Método del clon limpio declarado y no registrado en el JSON: repositorios de referencia renombrados y hooks activados con ``install`` (``check`` pasó de 1 a 0). Diferencias del informe en el §5.2
   * - Evidencia
     - :download:`closure-1-2-0-checks.json <../quality/experiments/closure-1-2-0-checks.json>`, :download:`closure-1-2-0-clean-clone.json <../quality/experiments/closure-1-2-0-clean-clone.json>`; informe retirado (§5)
   * - Frontera
     - :ref:`Plan de continuidad, §10 <project-management-continuity-plan-10-continuidad-tras-la-120-106-110-a-113>`

Frentes paralelos (ramas locales ``ws/*``, nunca publicadas, cerradas tras integrar; nombres según el :ref:`registro de ramas, §3 <project-management-repository-branches-3-ramas-temporales-cerradas>`). El SHA final de cada frente es el segundo padre de su merge; todos parten de ``cf43cf5`` salvo la segunda entrega de obligaciones, que parte de ``2a8922c``:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Frente
     - Commits
     - SHA final
     - Merge en la rama de trabajo
   * - ``ws/standards``
     - 9
     - ``42e7e73``
     - ``01fd9c9``
   * - ``ws/references``
     - 6
     - ``9e8f82d``
     - ``2dc31b7``
   * - ``ws/obligations``
     - 3
     - ``47e9ac5``
     - ``7dcd249``
   * - ``ws/work-products``
     - 6
     - ``cd09422``
     - ``d3faf1f``
   * - ``ws/engineering-tools``
     - 18
     - ``3deaf98``
     - ``2a8922c``
   * - Obligaciones de la 1.2.0 (segunda entrega del frente de obligaciones, declarado)
     - 2
     - ``bfb907b``
     - ``df5ca96``

Los conflictos que resolvió cada merge constan en su mensaje (``git log -1 <merge>``); su auditoría corresponde a la 1.2.1 (§23).

.. _project-management-execution-register-run-121:

RUN-1.2.1
~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Contenido
   * - Instrucción
     - 1.2.1, recuperación, auditoría y cierre de las obligaciones de la 1.2.0
   * - Fecha
     - 2026-11-28T00:59Z (``267451a``) a la publicación
   * - Alcance
     - Instrucción 1.2.1, §1 a §3
   * - Configuración inicial
     - ``develop`` = ``origin/develop`` = ``2a7e9640e42ea61600bd49c5e019110d873e2217``; ``main`` = ``2409ffe`` (:doc:`registro de ramas, §4 </project-management/repository-branches>`)
   * - Ramas
     - Trabajo: ``analysis/qualification-closure``, desde ``2a7e964`` (``267451a``, procedimiento de agentes; ``9a7cd2c``, estado de ramas). Agentes, desde ``267451a``, cada uno en su *worktree* ``/tmp/wt121-<agente>``: ``ws/audit``, ``ws/analysis``, ``ws/standards``, ``ws/engineering``, ``ws/obligations``, ``ws/records``; después, ``ws/obligations-2`` (desde ``3dcf0c4``) y las del ciclo de corrección ``ws/analysis-qa`` y ``ws/standards-qa`` (desde ``982765d``). SHA finales e integración en el :doc:`registro de ramas </project-management/repository-branches>`, §5
   * - Coordinación
     - VM-a753 (:doc:`coordinación de agentes </project-management/agent-coordination>`). Asignaciones (§29), cada una con su contrato escrito, archivos autorizados exclusivos y reglas comunes: ``ws/audit`` (QA inicial, solo lectura: §20 a §25 y §40; resultado en el §7); ``ws/analysis`` (§42 a §49, §57 a §61, §97, §98: modelo de productos, relaciones, jerarquía, FR no generados, plantillas); ``ws/standards`` (§50 a §56, §99, §100 y la parte normativa del §41: ``standards/*.md``, estrategia documental); ``ws/engineering`` (§62 a §83, §116: ``tools/`` salvo gobernanza, pruebas, ``conf.py``, inventario de mecanismos, modelo de verificación); ``ws/obligations`` y ``ws/obligations-2`` (§9, §10, §87 a §96 y fase 2: matriz de cumplimiento y ``tools/governance/``); ``ws/records`` (§34 a §41, §112, §113, §117: este registro, ``succession/``, control de identidad de informes y, por autorización expresa de su contrato, solo las líneas de otros documentos que enlazaban a los informes retirados). Integraciones en la rama de trabajo: ``d01e18b`` (records), ``796b5e1`` (analysis), ``15dfb0d`` (standards), ``85ab99e`` (obligations; conflicto en la matriz nombrado en el mensaje), ``f9c385b`` (engineering, avance rápido), ``2d0815c`` (obligations fase 2, avance rápido). Ciclo de corrección tras el QA final (§8): ``ws/analysis-qa`` (merge ``4b0f50f``) y ``ws/standards-qa`` (merge ``8f69bd1``), sin conflictos
   * - Examinada
     - ``87788135235398343da597b26d265c60976beb19`` (candidata): :download:`closure-1-2-1-checks.json <../quality/experiments/closure-1-2-1-checks.json>`, siete verificaciones con código 0, árbol limpio, 1033 recogidas / 1018 satisfactorias / 15 deseleccionadas (con la build de ffmpeg del clon de trabajo); :download:`closure-1-2-1-clean-clone.json <../quality/experiments/closure-1-2-1-clean-clone.json>`, clon limpio de la misma candidata con Thyrox, kaupamex-docs, Sphinx y el predecesor ocultos (movidos fuera de su ruta durante la ejecución y restaurados; sus HEAD y árboles sin cambios): 510 archivos, ``uv sync`` 0, ``ehangor --version`` → ``ehangor 0.1.0``, hooks ``install`` y ``check`` 0, siete verificaciones con código 0, 1033 / 1016 / 2 omitidas (build gestionada de ffmpeg ausente) / 15
   * - Evidencia de cierre
     - El commit que introduce los dos registros, sus filas de disposición, esta entrada y los veredictos de cierre de la matriz: solo documental y de evidencia; según el §3.2 exige ``requirements``, ``docs`` y ``check_toctree``, que se ejecutan sobre él antes de publicar y se informan en la respuesta de cierre; su asiento en este registro corresponde a la ejecución siguiente (§3.3)
   * - Publicada, resultado
     - ``develop`` = ``origin/develop`` = ``b2574759a6b0edfab709fa54bb431c6526f3244a`` (evidencia de cierre; avance rápido desde ``2a7e964``; el *hook* ``pre-push`` ejecutó las siete verificaciones antes del envío). Verificación de ``b257475`` antes de publicar: siete verificaciones con código 0 y ``check_toctree`` sin problemas (declarado; su registro quedó en un archivo temporal no versionado). Rama de trabajo cerrada en local, nunca publicada. Asentado en la 1.3.0 (§3.3)
   * - Obligaciones
     - ``I121-…`` de la :doc:`matriz de cumplimiento </project-management/compliance-matrix>` (137)
   * - Evidencia
     - Verificación documental de ``2a7e964`` (§3.4); auditoría de la 1.2.0 (§7); auditoría final y reauditorías (§8); registros de cierre de la fila «Examinada»
   * - Frontera
     - :doc:`Plan de continuidad </project-management/continuity-plan>`, §11

RUN-1.3.0
~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Contenido
   * - Instrucción
     - 1.3.0, reconciliación normativa, reorganización documental (``doc/``), transición controlada a RST y cualificación de la infraestructura documental 
   * - Fecha
     - 2026-11-28 (desde ``9f2b0e9``)
   * - Alcance
     - Instrucción 1.3.0, §1 a §3
   * - Configuración inicial
     - ``develop`` = ``origin/develop`` = ``b2574759a6b0edfab709fa54bb431c6526f3244a``; ``main`` = ``origin/main`` = ``2409ffe``; árbol limpio, sin *stash*, un *worktree*, hooks activos; 4 ramas remotas integradas sin commits exclusivos (borrado: HTTP 403 de nuevo)
   * - Ramas
     - Trabajo: ``docs/documentation-reorganization``, desde ``b257475``
   * - Coordinación
     - VM-a753 (:doc:`coordinación de agentes </project-management/agent-coordination>`, reconciliada con la 1.3.0 en ``9f2b0e9``). Preparación concurrente, desde ``9f2b0e9``: ``ws/norms`` (normativa y reutilización, §36–§56, §113), ``ws/inventory`` (línea base, inventario, disposición, rutas y anclas, §57–§62), ``ws/rsttools`` (condiciones RST, I2, convertidor y comparación, §63–§69), ``ws/diagrams`` (PlantUML, §92–§98) Integraciones: ``ws/norms`` (merge ``50bab43``), ``ws/diagrams`` y ``ws/inventory`` (merges sin conflicto) y ``ws/rsttools`` (avance rápido), todas sin conflicto. Ejecución por la coordinación: correcciones previas a la conversión, traslado, consumidores, conversión por lotes A a F y correcciones de las auditorías. Verificación por lotes (§128), agentes independientes de solo lectura sobre ``2430545``: ``audit-abc`` (lotes A a C), ``audit-de`` (D y E), ``audit-f`` (F). Reconciliación de obligaciones: ``ws/obligations`` desde ``d1e0363``
   * - Incidencias
     - (1) El agente ``inventory`` hizo un commit con ``--no-verify`` en un clon desechable fuera del repositorio; lo descartó y repitió la simulación sin commit (no afecta a ninguna rama). (2) Los commits de los lotes B y C solo añadieron ``doc/`` y dejaron fuera las adaptaciones del ``README.md`` que hizo el convertidor: 1 y 3 enlaces rotos en esos commits aislados, corregidos en ``dec0081``; la verificación de cada lote se hizo sobre el árbol de trabajo, no sobre el commit (AUD-ABC-07). (3) El lote E se convirtió antes de que el commit del lote D terminara (una tubería ocultó el código de salida); se descartaron los cambios sin commit y se repitieron D y E. (4) Dos pruebas que leen la documentación real seguían esperando ``.md`` tras el lote F; las verificaciones por lote no incluían la suite y el fallo apareció en las siete verificaciones (``b499e80``, ``f0f54fe``)
   * - Verificación por lotes
     - Lote F: sin pérdida de contenido; defecto F-01 (literales en negrita con raya en el sitio) corregido en ``0b96773`` y ``d4ab588``. Lotes A a C: matriz de cumplimiento preservada celda a celda; AUD-ABC-01 (mismo defecto) corregido por ``d4ab588``; frases de ubicación y mediciones históricas corregidas en ``bf1f448`` y ``e51339d``. Lotes D y E: su agente quedó a la espera de una autorización del entorno que nadie respondió; los cubrió la auditoría integral (§9): sin pérdidas
   * - Examinada, publicada, resultado
     - ``33e94ff92409b02efd27ba60067e07c4843f5804`` (candidata): :download:`closure-1-3-0-checks.json <../quality/experiments/closure-1-3-0-checks.json>`, siete verificaciones con código 0, árbol limpio, 1203 recogidas / 1187 satisfactorias / 16 deseleccionadas (con la build de FFmpeg del clon de trabajo); :download:`closure-1-3-0-clean-clone.json <../quality/experiments/closure-1-3-0-clean-clone.json>`, clon limpio de la misma candidata con Thyrox, kaupamex-docs, Sphinx y el predecesor ocultos (movidos fuera de su ruta durante la ejecución y restaurados; sus HEAD sin cambios): 540 archivos, ``uv sync`` 0, ``ehangor --version`` → ``ehangor 0.1.0``, hooks ``install`` y ``check`` 0, siete verificaciones con código 0 (incluida la construcción con ``-W`` y la comprobación de diagramas con el JAR fijado del caché del usuario), 1203 / 1185 / 2 omitidas (build gestionada de FFmpeg ausente) / 16. Publicada: el commit de evidencia que sigue a la candidata, solo documental (requisitos, documentación y cumplimiento ejecutados sobre él), integrado en ``develop`` por avance rápido desde ``b257475`` y enviado con el ``pre-push``; publicada ``7f88cfdcdd215ee52584a939ca06ea932e07f90c`` = ``origin/develop`` (``pre-push`` con las siete verificaciones en código 0; comprobado al empezar la 1.4.0). ``main`` sin cambios. Ramas de agentes (``ws/*``) cerradas en local, nunca publicadas; rama de trabajo cerrada en local tras la publicación
   * - Frontera
     - :doc:`Plan de continuidad </project-management/continuity-plan>`, §12.2 y §12.3

RUN-1.4.0
~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Contenido
   * - Instrucción
     - 1.4.0, visión del producto, análisis estratégico, del negocio y del dominio, transición definitiva a RST, PlantUML como única herramienta de diagramas y ubicación externa de FFmpeg
   * - Fecha
     - 2026-11-28 a 2026-11-29 (desde ``1d00df7``)
   * - Alcance
     - Instrucción 1.4.0, §1 a §3
   * - Configuración inicial
     - ``develop`` = ``origin/develop`` = ``7f88cfdcdd215ee52584a939ca06ea932e07f90c`` (publicación de la 1.3.0, con el ``pre-push`` de las siete verificaciones en código 0); ``main`` = ``origin/main`` = ``2409ffe``; árbol limpio, sin *stash*, un *worktree*, hooks activos; 4 ramas remotas integradas sin commits exclusivos (borrado: la conexión se cortó; antes, HTTP 403)
   * - Ramas
     - Trabajo: ``analysis/product-vision-and-domain``, desde ``7f88cfd``
   * - Coordinación
     - VM-a753 (:doc:`coordinación de agentes </project-management/agent-coordination>`, reconciliada con la 1.4.0 en ``f5394da``). Contexto común y contexto específico del análisis en archivos fuera del repositorio; hallazgos persistidos por agente. Investigación (solo lectura): ``current-state`` (estado actual, predecesor, problemas, contradicciones) y ``references`` (organización en productos de referencia, fundamentos, inventario). Ejecución concurrente con el análisis: ``ws/plantuml`` (19 diagramas, merge ``f3db241``), ``ws/ffmpeg`` (ubicación externa, ``9a40eff``), ``ws/markdown`` (material de referencia, inventario del predecesor, MyST, literales, ``ebd01d4``). Bloque estratégico por la coordinación (visión 2.0, análisis estratégico, interesados y necesidades: ``2a3a95b``, ``0f844b6``). Análisis: ``ws/business`` (objetivos, valor, modelo de negocio, contexto, actores, procesos, capacidades, hoja de ruta), ``ws/domain`` (modelo conceptual, diccionario, comportamiento), ``ws/requirements`` y ``ws/requirements2`` (reglas, BReq, StReq, trazabilidad, FR y UC). Propiedad temporal de autoridades declarada en el contexto del análisis; la visión, solo la coordinación. Retirada de Mermaid por la coordinación (``261d966``). Obligaciones: ``ws/obligations``. Auditoría independiente y reverificación: ``audit`` (§10). Correcciones de la auditoría: ``ws/requirements3``, ``ws/domain2``, ``ws/markdown2`` y la coordinación
   * - Incidencias
     - (1) Dos agentes asignaron ADR-0039 a decisiones distintas; la coordinación lo detectó antes de integrar y el de material de referencia renumeró a ADR-0040 con un commit nuevo. (2) Cada agente añadió filas a la matriz de disposición y su vista generada entró en conflicto en cada integración; se resolvió regenerándola desde el CSV fusionado. (3) ``check_diagrams`` informaba como huérfanos los SVG copiados en ``doc/_build`` tras una construcción local; corregido con una prueba discriminante (``7eae489``). (4) Un único intento de borrar una rama remota terminó con la conexión cortada; no se repitió
   * - Examinada, publicada, resultado
     - ``0b8e06fc92b08c6c0b5022068351b9f54af075ec`` (candidata): :download:`closure-1-4-0-checks.json <../quality/experiments/closure-1-4-0-checks.json>`, siete verificaciones con código 0, árbol limpio, 1158 recogidas / 1142 satisfactorias / 0 omitidas / 16 deseleccionadas (producto 569 / 554 / 15); :download:`closure-1-4-0-clean-clone.json <../quality/experiments/closure-1-4-0-clean-clone.json>`, clon limpio de la misma candidata con Thyrox, kaupamex-docs, Sphinx y el predecesor ocultos (movidos fuera de su ruta y restaurados; sus HEAD y árboles sin cambios): 594 archivos, ``uv sync`` 0, ``ehangor --version`` → ``ehangor 0.1.0``, hooks ``install`` y ``check`` 0, ``scripts.acquire_ffmpeg`` 0 con la build ya presente y verificada en la carpeta de datos del usuario (ningún binario dentro del clon), siete verificaciones con código 0, 1158 / 1142 / 0 / 16, subconjunto FFmpeg 12 / 8 / 4 deseleccionadas. Publicada: el commit de evidencia que sigue a la candidata (registros, filas de disposición, este campo y las obligaciones de cierre), integrado en ``develop`` por avance rápido desde ``7f88cfd`` y enviado con el ``pre-push``; publicada ``37c76d45042dd678dcee58c89f52bf57d30c886f`` = ``origin/develop`` (``pre-push`` con las siete verificaciones en código 0; comprobado al empezar la 1.4.1). ``main`` sin cambios. Ramas de agentes (``ws/*``) y rama de trabajo cerradas en local, nunca publicadas
   * - Frontera
     - :doc:`Plan de continuidad </project-management/continuity-plan>`, §13


RUN-1.4.1
~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Contenido
   * - Instrucción
     - 1.4.1, consolidación de investigación funcional, análisis del dominio, reproducción multilingüe, viabilidad multiplataforma e inteligencia artificial local
   * - Fecha
     - 2026-11-29 (desde ``37c76d4``)
   * - Alcance
     - Instrucción 1.4.1, §1 a §166; naturaleza de investigación, evaluación y documentación, sin implementación ni selección de tecnología
   * - Configuración inicial
     - ``develop`` = ``origin/develop`` = ``37c76d45042dd678dcee58c89f52bf57d30c886f`` (publicación de la 1.4.0); ``main`` = ``origin/main`` = ``2409ffe``; árbol limpio
   * - Ramas
     - Trabajo: ``research/multimedia-and-local-inference``, desde ``37c76d4``
   * - Coordinación
     - VM-a753. Contexto común y contexto de investigación (clases de evidencia, disposiciones y aplicabilidad) en archivos fuera del repositorio; hallazgos persistidos por agente; referencias adquiridas fuera del repositorio, con clones superficiales y *sparse* por el espacio en disco. Investigación: ``ws/vbp`` (VoiceBlueprintPro), ``ws/playback`` (reproducción multilingüe, con experimento sintético), ``ws/ai-apps`` (22 aplicaciones de IA local), ``ws/inference`` (inferencia en dispositivo), ``ws/qualification`` (cualificación, con experimento de transcripción en CPU), ``ws/multiplatform`` (Electron Cash y organización multiplataforma). Análisis: ``ws/functional`` (dominios, 56 candidatos, C19, CAP-AI, productos), ``ws/conceptual`` (modelo conceptual y diccionario), ``ws/inventory`` (inventario de referencias). Por la coordinación: riesgos R-43 a R-53, necesidades NEED-04 a NEED-07 y NEED-13, visión 2.1, contraste de P-01 a P-18, correcciones factuales y continuidad (§14). Obligaciones: ``ws/obligations``. Auditoría independiente: ``audit``
   * - Incidencias
     - (1) La unión automática de conflictos rompió una celda de tabla del índice de la base de conocimiento; se corrigió a mano y se añadió una corrección para las integraciones siguientes. (2) Un cuerpo de commit de integración superó 72 caracteres y el hook lo rechazó; se acortó. (3) Las páginas y la API de GitHub devuelven 403 desde el entorno; la clonación funciona, por lo que la lectura se limitó a repositorios clonables (ONNX Runtime no se pudo clonar). (4) Los identificadores provisionales de la instrucción (R-01 a R-18, A-01 a G-08) chocan con identidades existentes y no se usan como tales
   * - Auditoría independiente
     - Agente ``audit`` sin participación en el trabajo, en solo lectura sobre ``a9ff759`` (§137 a §140): cobertura completa en lo verificable; VoiceBlueprintPro contrastado con su clon; reutilización y prohibiciones cumplidas (todo el cambio en ``doc/``, sin dependencias, pesos ni binarios); siete verificaciones con código 0. 18 hallazgos (QA141-01 a QA141-18: cinco de severidad media, nueve baja y cuatro informativos), corregidos por la coordinación: alcance de «sin ejecución» y «sin mediciones» frente al experimento de transcripción; identificadores de riesgo erróneos en D141-01 y D141-05; NEED-13 y NEED-06 como declaradas; evidencia de I141-124b (22 regeneraciones; eficacia de la acción preventiva por comprobar); C19 sin renombrar; alcance de la verificación SHA-256 de PocketPal; licencia de OmniVoice en VoiceBlueprintPro; línea de Chaquopy; P-02 sin identificador; métricas del inventario; texto duplicado; referencia principal en NEED-05; dependencias de flujos propuestos y ampliaciones de riesgos en la frontera; nota de reconciliación en la reproducción; escenarios ES-09 y ES-10. Reverificación del mismo agente sobre ``0b8258f``: los 18 resueltos, siete verificaciones con código 0, y tres hallazgos nuevos corregidos después: QA141-19 (media; una corrección cambió por error el texto del incumplimiento histórico I140-158, restituido), QA141-20 (baja; explicación de la fila de referencias sin investigación por profundidad) y QA141-21 (informativo; este registro de la reverificación). Segunda reverificación sobre ``98aa34c`` (privacidad del §110, cobertura de los 56 grupos y poblaciones vigentes): QA141-19 a QA141-21 corregidos y tres hallazgos de severidad baja corregidos después: QA141-22 (cobertura de proveedores en la sección de privacidad), QA141-23 (consentimiento en el doblaje de Android) y QA141-24 (el grupo BC no estaba cubierto antes del cierre). Juicio sobre la preparación para la 1.5.0: justificada; las reservas de QA141-02 a QA141-04 quedan resueltas
   * - Examinada, publicada, resultado
     - ``bd57403ce3b7f990be43135e47c553ec9530ac02`` (candidata): :download:`closure-1-4-1-checks.json <../quality/experiments/closure-1-4-1-checks.json>`, siete verificaciones con código 0, árbol limpio, 1158 recogidas / 1142 satisfactorias / 0 fallidas / 0 errores / 0 omitidas / 16 deseleccionadas; :download:`closure-1-4-1-clean-clone.json <../quality/experiments/closure-1-4-1-clean-clone.json>`, clon limpio de la misma candidata con Thyrox, kaupamex-docs, Sphinx y el predecesor ocultos (movidos fuera de su ruta y restaurados; sus HEAD sin cambios): 605 archivos, ``uv sync`` 0, ``ehangor --version`` → ``ehangor 0.1.0``, hooks ``install`` y ``check`` 0, ``scripts.acquire_ffmpeg`` 0 con la build ya presente y verificada en la carpeta de datos del usuario, siete verificaciones con código 0, 1158 / 1142 / 0 / 16. Publicada: el commit de evidencia que sigue a la candidata (registros, filas de disposición, este campo y las obligaciones de cierre), integrado en ``develop`` por avance rápido desde ``37c76d4`` y enviado con el ``pre-push``; ``origin/develop`` = ``3a96c906cacf83e2beb212a55f85bb96d0044b13`` comprobado al reanudar (``git fetch`` y ``git rev-parse``, inicio de la 1.4.2). ``main`` sin cambios. Ramas de agentes (``ws/*``) y rama de trabajo cerradas en local, nunca publicadas
   * - Frontera
     - :doc:`Plan de continuidad </project-management/continuity-plan>`, §14


RUN-1.4.2
~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Contenido
   * - Instrucción
     - 1.4.2, profundización diferencial de inferencia nativa, administración de modelos y recursos, cualificación de capacidades, reproducción multilingüe y preparación de decisiones del producto
   * - Fecha
     - 2026-11-29 (desde ``3a96c90``)
   * - Alcance
     - Instrucción 1.4.2, §1 a §192; investigación diferencial, experimentación aislada y documentación, sin implementación ni selección de tecnología
   * - Configuración inicial
     - Rama activa ``develop``; ``develop`` = ``origin/develop`` = ``3a96c906cacf83e2beb212a55f85bb96d0044b13`` (publicación de la 1.4.1); ``main`` = ``origin/main`` = ``2409ffe8a0f4de7f1573e956af9805a41568b820``; árbol limpio, sin archivos no versionados, *stash* vacío, un solo *worktree* (``/tmp/ehangor``); ramas locales ``develop`` y ``main``; remotas ``develop``, ``main`` y cuatro ramas integradas cuyo borrado no está permitido (``analysis/engineering-and-documentation-governance``, ``analyze-libvlcsharp-android``, ``close-qualification-gaps``, ``instruction-1-1-0``); remoto ``origin`` = ``https://github.com/NestorMonroy/ehangor``; hooks por ``core.hooksPath`` = ``.githooks`` (``commit-msg`` y ``pre-push``); sin trabajo pendiente de integración; identidad de autor y de *committer* del último commit conforme a la convención
   * - Ramas
     - Trabajo: ``research/model-resources-and-native-integration``, desde ``3a96c90``
   * - Coordinación
     - VM-a753. Regla preventiva de I141-124b aplicada desde el reparto: el contexto de los frentes prohíbe en sus commits el CSV de disposición, su vista, los índices compartidos, el inventario, la matriz, el registro, la continuidad y los riesgos; los frentes entregan propuestas y la coordinación las aplica con una regeneración por punto de integración. Ola 1: ``ws/ogam-platform``, ``ws/ogam-resources``, ``ws/model-acquisition``, ``ws/speech``, ``ws/retrieval``, ``ws/smolchat-native``, ``ws/linked-devices``, ``ws/qualification``, ``ws/product-platform``, ``ws/domain``. Ola 2: ``ws/coverage`` (matriz diferencial y comparación integral), ``ws/inventory`` (inventario, licencias y riesgos), ``ws/decisions`` (D141-01 a D141-09) y ``ws/obligations`` (obligaciones I142). Ola 3: ``ws/experiments`` (Qwen3-ASR en CPU y orden de Model2Vec) y ``ws/corrections`` (hallazgos de la auditoría). Delegaciones secuenciales y exclusivas mientras duró cada tarea: el plan de continuidad a ``ws/decisions`` (§15.1), el inventario y la lista de riesgos a ``ws/inventory``, la matriz de cumplimiento a ``ws/obligations`` y las autoridades señaladas por la auditoría a ``ws/corrections``; la coordinación editó esas mismas autoridades antes y después de cada delegación, nunca a la vez (QA142-S-07: más de un responsable por autoridad dentro de la ejecución, frente al responsable único de la coordinación de agentes, §5). Hallazgos persistidos por frente fuera del repositorio y su contenido con autoridad asentado en las investigaciones
   * - Incidencias
     - (1) Disco compartido: el frente de voz llegó a 1,8 GB de su presupuesto de 2 GB con 6,5 GB libres; tras el aviso de la coordinación borró los pesos ya medidos, conservando URL, revisión y SHA-256. (2) El hook rechazó dos asuntos de fusión de 51 caracteres; se acortaron. (3) Un guion de la coordinación que actualizaba filas de la matriz tomó como fin de la última fila de una tabla el comienzo de la siguiente y rompió la ``list-table``; ``check_compliance`` lo rechazó, se restauró el archivo y se repitió con el límite correcto. (4) La comprobación de claves duplicadas del CSV dio un falso positivo por buscar subcadenas; se corrigió comparando la primera columna. (5) La máquina de 2 vCPU tuvo carga de hasta 10 con varios frentes compilando: los tiempos de pared de los experimentos cortos no son representativos y se registra el tiempo de CPU. (6) Las páginas y la API de GitHub devuelven 403; ``off-grid-ai/shared`` y ``off-grid-ai/mobile-pro`` piden credenciales y no se intentó acceder. (7) QA142-S-08: los commits ``541c955`` y ``a250e61`` mezclan la regeneración de la vista con cambios semánticos de la coordinación; no se reescriben. (8) QA142-S-09: con la regeneración por punto de integración, los commits intermedios de la línea de integración entre una fusión con documentos nuevos y su integración no pasan el gate ``docs`` (13 de 20 en ``3a96c90..a250e61``); la configuración publicada sí. (9) QA142-S-11: el mensaje de ``f797d18`` dice «cinco frentes» y fueron seis; no se reescribe. (10) QA142-S-15: ``asr-cpu-comparison.json`` (166 KB, con transcripciones) supera el «JSON pequeño» del contexto de los frentes; la coordinación lo aceptó al integrarlo porque las transcripciones son la evidencia del WER
   * - Auditoría independiente
     - Dos auditores sin participación en el trabajo, en solo lectura sobre ``a250e61``. Técnico (§163 y §164): unas 110 afirmaciones contrastadas con el código de las referencias y con los tres JSON de evidencia (WER recalculado sin discrepancias); 11 hallazgos (QA142-T-01 a T-11: cuatro medios, seis bajos y uno informativo), entre ellos la aceleración de Hexagon limitada a Q4_0 y Q8_0 elevada indebidamente a «Inspeccionado» y la fracción de memoria del 70 % de Android dada por corroborada con una prueba tautológica; §179 cumplida con reservas y §180 cumplida. Semántico y de gobierno (§165 a §168): 15 hallazgos (QA142-S-01 a S-15: ocho medios, seis bajos y uno informativo), entre ellos fuentes citadas que solo existían fuera del repositorio, bases de Q11 y Q13 más débiles de lo declarado, compatibilidad en cinco plataformas sin sustento, licencias contadas como verificadas sin estarlo, experimentos ejecutados sin evidencia versionada y delegaciones de autoridades compartidas; §181, §183 y §185 cumplidas y §184 con mejora demostrada. Correcciones: 21 en ``ws/corrections`` (dos experimentos pasan a evidencia versionada) y las de coordinación (S-07, S-08, S-09, S-11, S-15) registradas en este registro y en la matriz sin reescribir historia. Reverificación de los mismos auditores sobre ``3979a6c``: T-01 a T-11 resueltos y S-01 a S-15 corregidos o registrados sin reescribir; ocho hallazgos nuevos corregidos después: QA142-T-12 (nivel de evidencia de la restricción OpenCL, mismo patrón que T-01), T-13 a T-15 (línea citada, etiqueta de elevación y un SHA-256 de una ejecución sin registro atribuido a su fuente), T-16 (este resumen se adelantó a la reverificación), QA142-S-16 (citas a frentes como fuente, sustituidas por los documentos integrados en lo introducido en la 1.4.2; las heredadas de la 1.4.1 se registran), S-17 (el cierre de I141-124b sin reservas no estaba justificado: queda abierto y la acción preventiva se amplía en la coordinación de agentes, §5) y S-18 (filas de la matriz incoherentes con ese registro, coherentes al quedar abierto). Juicios finales: §179, §180, §181, §183 y §185 cumplidas; §184 con mejora demostrada en las regeneraciones
   * - Examinada, publicada, resultado
     - ``81ce94b3dacc849912e5ef86bcae3ab59dd03fdb`` (candidata; 70 commits desde ``3a96c90``, 16 de ellos fusiones, 33 archivos, todos en ``doc/``; ``ehangor/``, ``tools/``, ``tests/``, ``scripts/``, ``pyproject.toml`` y ``uv.lock`` sin cambios): :download:`closure-1-4-2-checks.json <../quality/experiments/closure-1-4-2-checks.json>`, siete verificaciones con código 0, árbol limpio, 1158 recogidas / 1142 satisfactorias / 0 fallidas / 0 errores / 0 omitidas / 16 deseleccionadas; :download:`closure-1-4-2-clean-clone.json <../quality/experiments/closure-1-4-2-clean-clone.json>`, clon limpio de la misma candidata con Thyrox, kaupamex-docs, Sphinx, el predecesor, las referencias de la 1.4.2 (``/tmp/ref142``) y los experimentos (``/tmp/exp142``) ocultos y restaurados sin cambios: 621 archivos, ``uv sync`` 0, ``ehangor --version`` → ``ehangor 0.1.0``, hooks ``install`` y ``check`` 0, ``scripts.acquire_ffmpeg`` 0 con la build ya presente y verificada, siete verificaciones con código 0, 1158 / 1142 / 0 / 16. Regeneraciones de la vista en la ejecución: seis, todas de la coordinación, una por punto de integración (``f797d18``, ``541c955``, ``a250e61``, ``e316eab``, ``81ce94b`` y este commit de evidencia), ninguna de los frentes. Publicada: este commit de evidencia, integrado en ``develop`` por avance rápido desde ``3a96c90`` y enviado con el ``pre-push``; ``origin/develop`` = ``5d155136a326e6920aa25f46049591af0326cd15`` comprobado al reanudar (``git fetch`` y ``git rev-parse``, inicio de la 1.4.3). Métricas de la configuración publicada frente a ``3a96c90``: 71 commits (16 fusiones), 35 archivos, ninguno eliminado ni fuera de ``doc/``; las de la candidata ``81ce94b`` (70 commits, 33 archivos) no incluyen el commit de evidencia. ``main`` sin cambios
   * - Frontera
     - :doc:`Plan de continuidad </project-management/continuity-plan>`, §15


RUN-1.4.3
~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Contenido
   * - Instrucción
     - 1.4.3, preservación del conocimiento, reconciliación metodológica, independencia tecnológica, revalidación de la solución existente y adaptación del desarrollo mediante agentes de inteligencia artificial
   * - Fecha
     - 2026-11-29 (desde ``5d15513``)
   * - Alcance
     - Instrucción 1.4.3, §1 a §232; mejora del desarrollo de ehangor (organización, agentes, contexto, preservación, metodología, documentación) y análisis del producto; sin funcionalidad nueva del producto ni selección de tecnología
   * - Configuración inicial
     - Rama activa ``develop``; ``develop`` = ``origin/develop`` = ``5d155136a326e6920aa25f46049591af0326cd15`` (publicación de la 1.4.2); ``main`` = ``origin/main`` = ``2409ffe8a0f4de7f1573e956af9805a41568b820``; árbol limpio, *stash* vacío, un solo *worktree*; ramas locales ``develop`` y ``main``; remotas ``develop``, ``main`` y las cuatro ramas integradas sin permiso de borrado; hooks por ``core.hooksPath`` = ``.githooks``; dependencias de ``uv.lock`` sin cambios desde la 1.4.2; directorios temporales de las ejecuciones anteriores todavía disponibles (contextos, hallazgos, experimentos y referencias en ``/tmp``), sin trabajo pendiente de integración en Git
   * - Ramas
     - Trabajo: ``process/agent-development-reconciliation``, desde ``5d15513``
   * - Coordinación
     - Coordinador con contexto común persistente en ``.agents/context/common.md`` (``b76c634``), creado antes de que ningún agente ramificara. Agentes en *worktrees* propios (``/tmp/w143-<actividad>``, ramas ``ws/<actividad>``), cada uno con su carpeta en ``.agents/workspace/<actividad>/`` y persistencia progresiva. Primera ola desde ``b76c634`` o ``c882fdf``: ``thyrox-evaluation``, ``agent-roles-and-skills``, ``knowledge-recovery``, ``semantic-document-identity``, ``domain-and-requirements-independence``, ``stakeholder-reconciliation``, ``methodological-reconciliation``. Segunda ola desde ``698bae0``: ``architecture-revalidation``, ``knowledge-recovery-second-pass``, ``cross-authority-reconciliation``. Tercera ola desde ``37adc62``: ``obligations-reconciliation`` y ``continuity-and-metrics``. Actividad propia del coordinador: ``integration-consistency`` (``8a9befc``). Cada rama se integró con ``git merge --no-ff --no-commit``, filas de disposición, entradas de índice y vista regenerada en el mismo commit de fusión (:doc:`coordinación de agentes </project-management/agent-coordination>`, §5). Hasta ``065758e`` inclusive, el guion de cierre del coordinador ejecutaba las comprobaciones sin detenerse ante un fallo; desde ``7368367`` se detiene ante cualquier fallo de enlaces, navegación, cumplimiento o ``sphinx-build -W`` antes del commit. Los guiones se conservan en ``.agents/workspace/integration-consistency/scripts/``. Fusiones: ``b59875f``, ``387782a``, ``351a05d``, ``2d0082b``, ``065758e``, ``7368367``, ``698bae0``, ``3d1a272``, ``37adc62``, ``4c7d65c``. Correcciones del coordinador tras integrar: manifiestos que faltaban en cuatro actividades, índice del workspace y propuestas de la segunda pasada (``adff5b0``, ``c250cf2``)
   * - Incidencias
     - INC1: el guion de cierre del coordinador usaba ``git add -A`` e incluyó en la fusión ``b59875f`` el verificador de ``integration-consistency`` sin commitear; se cambió a ``git add -u`` y la actividad se completó en ``8a9befc``. INC2: el bucle de fusión continuó tras un conflicto y creó ``e3d9b90`` con marcadores de conflicto en ``system-context.rst``; se resolvió y se enmendó la fusión aún no publicada (``7368367``), que además reapuntó tres ``:doc:`` de ``agent-coordination.rst`` a ``/architecture/00-vocabulary``, documento renombrado por una rama paralela. Esos tres enlaces rotos ya estaban en las fusiones ``2d0082b`` y ``065758e``, que se crearon con ``check_links`` fallando porque el guion de entonces no se detenía ante el fallo (la explicación inicial de que ``check_links`` no detecta destinos ``:doc:`` es errónea: los detecta; auditoría de coordinación, AC-06 y AC-09). Desde ``7368367`` el guion rechaza conflictos y marcadores y se detiene ante cualquier fallo de comprobación. Esta incidencia es una reincidencia de la causa de I141-124b en la línea de la 1.4.3 (I143-88). INC4: el commit inicial ``614e13c`` se enmendó, antes de que ningún agente ramificara y sin publicarse, a ``b76c634`` para incluir la vista regenerada; tampoco se declaró al hacerlo (AC-05). INC5: varias autoridades transversales tuvieron más de un responsable en la ejecución, contra la regla de responsable único de la coordinación de agentes, §5: la matriz de cumplimiento (coordinador en ``c882fdf``, ``semantic-document-identity`` al renombrar rutas, ``obligations-reconciliation``), el plan de continuidad (``domain-and-requirements-independence`` y ``continuity-and-metrics``) y el inventario de mecanismos (``architecture-revalidation``), cuyas asignaciones las delegaron sin exclusividad para toda la ejecución (AC-01). INC6: la fusión ``00f213b``, que introdujo ``check_agent_workspace``, se creó con 18 faltas de manifiesto en seis carpetas porque ese verificador aún no estaba en el guion de cierre ni en el gate; se corrigieron en ``356cb9b``, que además lo incorporó al gate ``requirements``, y el guion de cierre conservado lo ejecuta desde entonces. Línea de integración de la 1.4.3 (``5d15513..ff35a4a``, 30 commits *first-parent*, ``check-integration-line.sh``): 27 pasan; fallan ``2d0082b``, ``065758e`` (enlaces) y ``00f213b`` (workspace); resultado en ``.agents/workspace/integration-consistency/results/``. Veredictos que propuso ``obligations-reconciliation`` y que la coordinación acepta con su evidencia: I143-82, I143-202 e I143-211b ``NONCOMPLIANT`` con registro abierto, además de I143-88. Disposición de los hallazgos de la auditoría de coordinación que no figuraban en otro registro: n.º 2 (alcances de escritura concurrentes que se contenían) y n.º 4 (commits en ráfaga tras 19 a 27 minutos sin commit) se aceptan como incidencias de esta ejecución sin corrección retroactiva, con la regla corregida en la plantilla de asignación (n.º 2) y la persistencia progresiva de la coordinación de agentes, §81, vigente (n.º 4); n.º 8 (regeneraciones de la vista sin cambio de disposición) se explica y se mantiene por diseño (coordinación de agentes, §19.3); n.º 13 (un solo autor en todos los commits) no se corrige: la identidad Git es la fijada por el Responsable para el proyecto, y la independencia entre agentes se documenta por carpeta, rama y hallazgos, no por autor. INC3: en la sonda sintética se usó ``core.hooksPath=/dev/null``, una omisión de hooks; se descartó el *worktree* y se repitió con hooks activos. Agentes: ``knowledge-recovery`` dejó archivos del inventario de referencias en el commit siguiente (``709f605``); ``cross-authority-reconciliation`` incluyó ``thyrox-analysis.rst`` en ``75fad01`` sin nombrarlo en el mensaje; ``knowledge-recovery-second-pass`` reescribió siete manifiestos con otra sangría y la restauró en ``8a1a921``. Ninguna se corrigió reescribiendo historia. Dos agentes leyeron declaraciones del Responsable que solo constan fuera del repositorio (procesamiento en servidor; usuarios de ejemplo); no se usaron como decisiones y quedan como preguntas al Responsable
   * - Examinada, publicada, resultado
     - ``6e052e04910b72f1aa70f08bf2b969a0408a1f87`` (candidata; 205 commits desde ``5d15513``, 18 de ellos fusiones, 31 en la línea *first-parent*; rutas cambiadas: 862 en ``.agents/``, 106 en ``doc/``, 4 en ``tools/``, 5 en ``tests/``, ``README.md`` y ``pyproject.toml``; ninguna eliminada; ``ehangor/``, ``scripts/`` y ``uv.lock`` sin cambios): :download:`closure-1-4-3-checks.json <../quality/experiments/closure-1-4-3-checks.json>`, siete verificaciones con código 0, árbol limpio, 1196 recogidas / 1180 satisfactorias / 0 fallidas / 0 errores / 0 omitidas / 16 deseleccionadas (38 pruebas nuevas del verificador del espacio de trabajo); :download:`closure-1-4-3-clean-clone.json <../quality/experiments/closure-1-4-3-clean-clone.json>`, clon limpio de la misma candidata con Thyrox y sus copias, kaupamex-docs, Sphinx, el predecesor, ``/tmp/ref141``, ``/tmp/ref142``, ``/tmp/exp142`` y ``/tmp/exp141-playback`` ocultos y restaurados sin cambios: 1488 archivos, ``uv sync`` 0, ``ehangor --version`` → ``ehangor 0.1.0``, hooks ``install`` y ``check`` 0, ``scripts.acquire_ffmpeg`` 0 con la build ya presente y verificada, siete verificaciones con código 0, mismas cifras de pruebas (lo que no es el registro de ``run_checks`` lo afirma este campo, no el JSON). Línea de integración: 27 de 30 commits *first-parent* hasta ``ff35a4a`` pasan; ``6e052e0`` y este commit de evidencia, comprobados por el guion de cierre. Obligaciones I143: 112 ``SATISFIED``, 9 ``PARTIAL``, 3 ``PENDING`` (publicación y respuesta final, que se verifican al reanudar), 5 ``NOT_VERIFIED`` y 4 ``NONCOMPLIANT`` con registro abierto. Las clases «Diferida deliberadamente» de I143-12, 19, 76, 80, 81 y 165 y el paso de I143-200 a ``SATISFIED`` los aplicó la coordinación en este commit, sobre la propuesta de ``obligations-reconciliation``. Publicada: este commit de evidencia, integrado en ``develop`` por avance rápido desde ``5d15513`` y enviado con el ``pre-push``; la correspondencia de ``origin/develop`` se comprueba al reanudar. ``main`` sin cambios (``2409ffe``)
   * - Frontera
     - :ref:`Plan de continuidad, §16.4 <project-management-continuity-plan-16-4-frontera>` (decisiones del Responsable y frontera) y §16.5 (preparación de la 1.5.0, que no se inicia); métricas inicial y de cierre en el §16.3. Abiertos: I141-124b (no se cierra: la medida no se demostró eficaz en toda la línea de la 1.4.3), I143-82, I143-88, I143-202 e I143-211b. Preguntas al Responsable sobre declaraciones que solo constan fuera del repositorio (procesamiento en servidor; usuarios de ejemplo) en la respuesta de cierre, no versionada

5. Informes operativos retirados
--------------------------------

La instrucción 1.2.1 (§34, §38 y §39) retira de la estructura documental activa los informes por instrucción posteriores a la transición. La historia de Git los conserva sin cambios; se leen con la orden de la tabla. El :doc:`informe final </project-management/succession/final-report>` de la 1.0.0 no se retira: es el cierre de la transición y pertenece a la sucesión.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Ruta
     - Ejecución
     - Existió
     - Lectura
   * - ``docs/source/project-management/succession/report-1-1-0.md``
     - RUN-1.1.0
     - Desde ``195d6fe`` (contenido final en ``5e1af48``; enlaces actualizados en ``5451974``) hasta su retirada en la 1.2.1
     - ``git show 2a7e964:docs/source/project-management/succession/report-1-1-0.md``
   * - ``docs/source/project-management/succession/report-1-2-0.md``
     - RUN-1.2.0
     - Desde ``2a7e964`` hasta su retirada en la 1.2.1
     - ``git show 2a7e964:docs/source/project-management/succession/report-1-2-0.md``

5.1 Dónde queda cada parte
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Parte del informe
     - Naturaleza
     - Autoridad vigente o lugar de preservación
   * - 1.1.0, §1 (informe cuantitativo) y 1.2.0, §1 (métricas)
     - Histórica: cifras en su fecha
     - Cada fila nombra su autoridad: matriz (§5.1), modelo de productos (§21), normativa, inventario de mecanismos, matriz de disposición, registro de ramas, registro de hallazgos. La cifra en su fecha, en Git
   * - 1.1.0, §2 (cumplimiento por 32 ámbitos)
     - Histórica y sustituida
     - La matriz por obligación individual desde la 1.2.0
   * - 1.1.0, §3 (aplicabilidad)
     - Histórica
     - :doc:`Matriz de aplicabilidad </knowledge-base/research/applicability-matrix>`, reconciliada en la 1.2.0
   * - 1.2.0, §2 (pruebas por población)
     - Duplicada
     - Campo ``tests`` de los registros JSON de la 1.2.0
   * - Respuestas (1.1.0, §4; 1.2.0, §3)
     - Históricas
     - Git. El estado vigente de cada tema está en la autoridad que cita la propia respuesta
   * - Estado de cierre (1.1.0, §5; 1.2.0, §4)
     - Histórico
     - Git; el estado vigente, en las autoridades
   * - 1.1.0, §6 y cabecera de la 1.2.0 (configuraciones, publicación, clon limpio, frentes)
     - Identidad de la ejecución
     - RUN-1.1.0 y RUN-1.2.0 de este registro

5.2 Diferencias encontradas al reconciliar el informe de la 1.2.0
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Comprobadas sobre el contenido publicado (§40), no sobre la respuesta de la 1.2.0.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Cifra
     - Informe
     - Autoridad y configuración
     - Valor correcto
     - Corrección
   * - Obligaciones por estado
     - 357 ``SATISFIED``, 27 ``PARTIAL``, 1 ``PENDING``, 1 ``DEFERRED``, 17 ``NOT_VERIFIED``, 3 ``NONCOMPLIANT``
     - Matriz, filas del §4 en ``2a7e964`` (orden del §5.1 de la matriz)
     - Las mismas
     - Ninguna. En ``dd9523d``, en cambio, la tabla del §5.1 decía 95/4/17 para la 1.2.0 mientras las filas daban 98 ``SATISFIED``, 2 ``PARTIAL`` y 16 ``PENDING``; ``2a7e964`` las igualó
   * - Documentos con disposición
     - 249
     - Matriz de disposición en ``2a7e964``: 252
     - 252 en la configuración publicada (249 en ``dd9523d``, antes de los dos registros JSON y del propio informe)
     - Se deriva de la matriz de disposición; no se copia aquí. El plan de continuidad, §10, fecha ambas cifras desde ``ed99e59``
   * - Pruebas
     - 787 (785), 2 omitidas, 15 deseleccionadas, por población
     - Registros JSON de ``dd9523d``
     - Las mismas
     - Ninguna
   * - Contratos cualificados
     - 35 cualificados; 5 pendientes
     - Modelo de productos, §21, en ``2a7e964``: la fila Total dice 35, pero las filas suman 36 «Sí»; 4 contratos con campos desconocidos
     - Sin decidir: la autoridad es incoherente
     - La recalcula el responsable del modelo; aquí no se copia
   * - Mecanismos propios
     - 28
     - Inventario de mecanismos en ``2a7e964``: 28 filas, sin ``tools/documentation/check_toctree.py`` (existe desde ``2bbb041``)
     - 29
     - En el inventario (responsable de ingeniería)
   * - Responsabilidades mezcladas separadas
     - 1
     - Inventario, §7: 1 verificador y 2 módulos de apoyo
     - 1 verificador y 2 módulos
     - Ninguna aquí; el informe se retira
   * - Dependencias de rutas
     - 14
     - Estrategia documental, §14: 15 filas (también en ``2409ffe``)
     - 15
     - En la estrategia, si se decide repetir la cifra
   * - Pruebas de la 1.1.1
     - 691 satisfactorias, 706 recogidas
     - ``closure-1-1-1-checks.json`` (formato 1) no tiene totales
     - No verificable con evidencia estructurada
     - Se marca como declarada (RUN-1.1.1)

Fuente de las filas añadidas tras la tabla de pruebas: auditoría inicial de la 1.2.1 (agente de auditoría, ``ws/audit``), comprobada aquí con ``grep -c check_toctree docs/source/engineering/mechanism-inventory.md`` = 0.

6. Prevención de nuevos informes por instrucción
------------------------------------------------

**Criterio verificable.** Ningún documento narrativo (``.md``, ``.rst``, ``.txt``, ``.html``) de la raíz documental, fuera del material de terceros, lleva en su nombre un término de informe (``report``, ``informe``, ``compliance``, ``closure``, ``summary``, ``status``, ``execution``, ``instruction`` y sus equivalentes en español) junto a una versión operativa o una fecha. La ejecución se registra con una entrada en este registro; los veredictos, en la matriz; la frontera, en el plan de continuidad; la evidencia, como registro estructurado en ``quality/experiments/``, que sí puede llevar la ejecución en su nombre (§37). No se prohíben números, fechas ni versiones en general: los identificadores (``adr-0038-…``, ``uc-03-…``), las tareas (``t42-results.md``) y la evidencia JSON quedan fuera.

**Control.** ``uv run python -m tools.documentation.check_report_identity`` aplica el criterio: 0 sin informes por versión, 1 si hay alguno (los nombra), 2 si la raíz no existe o no tiene documentos narrativos. Sus pruebas están en ``tests/tools/documentation/test_check_report_identity.py``. Límite: un nombre con un identificador de sesión arbitrario, sin versión ni fecha, no se detecta; tampoco un término fuera de la lista (por ejemplo ``resultados-1-2-1.md``: «resultados» no es término de informe, para no afectar a ``t42-results.md``), una versión compacta sin separadores (``closure-121.md``) ni un año aislado (``status-2026.md``). Comprobado con ``classify()`` el 2026-11-28 (QA final de la 1.2.1); el control es acotado y no sustituye la revisión.

7. Auditoría de los resultados de la 1.2.0 (1.2.1, §20 a §25)
-------------------------------------------------------------

Auditoría independiente de quienes produjeron el trabajo (agente ``ws/audit``, solo lectura, sobre ``267451a``). Método: para cada merge, ``git show --remerge-diff --format= <merge> -- <archivo>``; para cada frente, ``git diff cf43cf5 <tip>`` y ``git diff <tip> 2a7e964 -- <archivos del frente>`` comprobando línea a línea si lo añadido sigue presente y explicando cada ausencia; matriz de cumplimiento comparada fila a fila. «Base común» de los frentes: ``cf43cf5``.

7.1 Resultado por frente
~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Frente (tip → merge)
     - Cambios
     - Conflictos
     - Diferencias con ``2a7e964``
     - Clasificación (§25)
     - Corrección (1.2.1)
   * - ``ws/standards`` (``42e7e73`` → ``01fd9c9``)
     - 25 archivos, +977/−160; 7 estándares e índice
     - Ninguno en su merge; el merge posterior ``2a8922c`` editó sin conflicto rutas y redacción de sus siete estándares (§7.2)
     - 37 de 777 líneas no literales, todas explicadas (filas sustituidas por las del frente de obligaciones con los mismos enlaces, fusiones, esbozo sustituido)
     - Preservado
     - —
   * - ``ws/references`` (``9e8f82d`` → ``2dc31b7``)
     - 10 archivos, +1346/−392; ``check_toctree.py`` y 23 pruebas
     - Ninguno
     - 1 ruta trasladada; ``check_toctree.py`` ausente del inventario de mecanismos
     - Contenido preservado; mecanismo perdido en el inventario
     - Añadido al inventario (integración de ingeniería, ``f9c385b``)
   * - ``ws/obligations`` (``47e9ac5`` → ``7dcd249``)
     - 1 archivo, +407/−308
     - Tabla de la matriz: versión del frente + 11 enlaces reapuntados; nada del receptor perdido
     - I100-79 e I100-09 citaban rutas trasladadas
     - Parcialmente correcto
     - Rutas corregidas (``17221ba``)
   * - ``ws/work-products`` (``cd09422`` → ``d3faf1f``)
     - 12 archivos, +2183/−98
     - ``work-product-model.md`` y ``standards/templates/index.md``: versión del frente, 3 enlaces reapuntados, ``toctree`` oculto retirado; sin pérdidas
     - 11 líneas no literales (enlaces, rutas)
     - Integración preservada; resultado del frente inconsistente (§21: 36 «Sí» frente a total 35; §20: 58 artefactos frente a 57)
     - Recuentos corregidos (integración de análisis, ``796b5e1``)
   * - ``ws/engineering-tools`` (``3deaf98`` → ``2a8922c``)
     - 100 archivos, +2514/−855
     - 4 archivos resueltos por bloque combinando ruta nueva y contenido del receptor; además, cambio de comportamiento de ``check_compliance.py`` dentro del merge
     - Cifras obsoletas en el modelo de verificación (73/45, 777/760)
     - Parcialmente correcto
     - Control de anulación del merge registrado y cifras actualizadas en el modelo de verificación (``f9c385b``); regla G19 y C6
   * - Ronda de obligaciones de la 1.2.0 (``bfb907b`` → ``df5ca96``)
     - Solo la matriz, +214/−57
     - Ninguno
     - —
     - Preservado; nombre de rama no verificable
     - Registro de ramas (``dfbf685``)

7.2 Resoluciones de conflicto (§23)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Merge
     - Archivo
     - Resultado
     - Clasificación
   * - ``7dcd249``
     - ``compliance-matrix.md``
     - Tabla del frente + 11 enlaces a ``standards/``
     - Correcto
   * - ``d3faf1f``
     - ``work-product-model.md``
     - Versión del frente con 3 enlaces reapuntados, sin ``toctree`` oculto
     - Correcto
   * - ``d3faf1f``
     - ``standards/templates/index.md``
     - Índice del frente; navegación desde ``standards/index.md``
     - Correcto
   * - ``2a8922c``
     - ``development-case.md``
     - Ruta del frente + prohibición del receptor
     - Correcto
   * - ``2a8922c``
     - ``document-disposition.md``
     - «Estado» del receptor + ruta del frente
     - Correcto
   * - ``2a8922c``
     - ``kaupamex-inventory.md``
     - Ruta nueva + frase del receptor
     - Correcto
   * - ``2a8922c``
     - ``compliance-matrix.md``
     - Ruta nueva + texto completo del receptor
     - Correcto
   * - ``2a8922c``
     - Siete estándares, modelo de productos y plantilla de experimento (sin conflicto)
     - Ediciones hechas dentro del merge: rutas ``scripts/`` → ``tools/`` y cambios de redacción normativa (p. ej., 16 líneas en ``engineering-mechanisms.md``); ``git show --remerge-diff --format= --stat 2a8922c``: 15 archivos, +92/−60
     - Correcto en contenido; trazabilidad deficiente (cambios no anunciados en el mensaje)
   * - ``2a8922c``
     - ``tools/governance/check_compliance.py`` (sin conflicto)
     - Cambio de comportamiento hecho en el merge; control de anulación reproducido (anulando ``correspondence()`` fallan 2 de 2 pruebas y la matriz real da 60 problemas)
     - Correcto en comportamiento; trazabilidad deficiente

Ninguna de las tres integraciones con conflicto nombraba sus archivos en conflicto en el mensaje; la condición G19 del :doc:`estándar de Git </standards/git-branches-commits-and-hooks>` lo exige desde la 1.2.1, y las integraciones de la 1.2.1 la cumplen. Las diferencias entre el informe retirado y las autoridades (§40) están en el §5.2; el caso del commit publicado, en el §3.4.

8. Auditoría final independiente de la 1.2.1 (§118 a §121)
----------------------------------------------------------

Agente de QA sin participación en el trabajo auditado, en un *worktree* desprendido de solo lectura sobre la configuración integrada ``982765d``; contrastó obligaciones, artefactos, código, pruebas, historial y referencias, y repitió cinco controles de anulación (control de informes; regla R9 del verificador de cumplimiento, también sobre la matriz real; rechazo de población vacía del lector; rechazo de remolques; control de informes en el gate ``docs``): todos fallaron al anular y volvieron a verde al restaurar. Registro de su ejecución de las siete verificaciones: código 1 (``format``).

8.1 Hallazgos y corrección
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Hallazgo
     - Severidad
     - Problema
     - Corrección
     - Responsable
   * - QA-01
     - Bloqueante
     - ``format`` falla en ``test_document_readers.py``
     - ``845341d``
     - Coordinación
   * - QA-02
     - Mayor
     - Normativa con controles integrados descritos como propuestos o bajo demanda
     - ``fa84a6a`` a ``b4293be`` (merge ``8f69bd1``): clases medidas sobre el código
     - Normativa
   * - QA-03
     - Mayor
     - 25 campos de contrato con solo «común (§3).»
     - ``65b1030`` (merge ``4b0f50f``)
     - Análisis
   * - QA-04
     - Mayor
     - Poblaciones de pruebas sin commit examinado
     - ``5d290f8``
     - Coordinación (ingeniería)
   * - QA-05
     - Mayor
     - Entregables pendientes ocultos en I120-114
     - ``cfc9af8``: criterios I120-114.1 a .6
     - Coordinación (obligaciones)
   * - QA-06
     - Mayor
     - Conductas sin rastro dentro de registros satisfechos (I121-06, I121-31)
     - ``b6fa311``: divididas en ``a``/``b``
     - Coordinación (obligaciones)
   * - QA-07 a QA-09, QA-14, QA-20
     - Menor
     - Cifras y evidencias inexactas de la matriz; I110-03b mal clasificada
     - ``b6fa311``; cabecera al cerrar
     - Coordinación (obligaciones)
   * - QA-10
     - Menor
     - Registro de ramas: ascendencias incorrectas; SHA de las ramas de agentes sin registrar
     - ``9b9541f``
     - Coordinación
   * - QA-11, QA-12, QA-15, QA-18, QA-19
     - Menor
     - Fila del 249, ediciones del merge ``2a8922c``, límites del control de informes, excepción frente a sustitución, etiquetas de enlaces a informes retirados
     - ``1805ed0``; límites también en CM13 (``8f69bd1``)
     - Coordinación (registros)
   * - QA-13
     - Menor
     - Notas de agente desactualizadas; marcador ``ffmpeg`` ausente de C4
     - ``65b1030``, ``5d290f8``
     - Análisis; coordinación
   * - QA-16
     - Menor
     - El validador nombraba el remolque de sesión de una herramienta
     - ``757a5ff``: forma genérica
     - Coordinación (ingeniería)
   * - QA-17
     - Menor
     - JAR de PlantUML obtenido por una vía alternativa tras HTTP 403
     - Límite registrado en el estándar RST, §10; DN-08 debe repetir con fuente oficial (``3906a2f``)
     - Normativa

Granularidad (§89): de 39 filas satisfechas muestreadas, las agregadas eran I120-114, I111-90, I121-31 e I121-06; I120-114, I121-31 e I121-06 están corregidas e I111-90 queda como agregado conocido (I121-89).

8.2 Reauditoría (§121)
~~~~~~~~~~~~~~~~~~~~~~

Segundo agente de QA, independiente, en un *worktree* desprendido sobre ``fd96e7e`` (configuración con las correcciones del §8.1). Resultado: de los 20 hallazgos, 13 resueltos, 5 parciales y 1 no resuelto (cabecera de la matriz, diferida al cierre); 9 de 10 cambios de estado aplicados. Hallazgos nuevos:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Hallazgo
     - Severidad
     - Problema
     - Corrección
   * - RQA-01
     - Bloqueante
     - ``lint`` falla en una línea de 108 caracteres que introdujo la corrección de QA-16
     - ``79d14b3``
   * - RQA-02
     - Mayor
     - El patrón genérico de remolques de sesión no tenía prueba discriminante (anularlo dejaba todo en verde)
     - ``79d14b3``: prueba de un remolque fuera del último párrafo; control de anulación (1 de 14 falla) en el :doc:`modelo de verificación </quality/verification-model>`, §12.4
   * - RQA-03
     - Menor
     - Tablas manuales de población de la matriz (§5.1, §5.5) sin actualizar tras dividir I121-06 e I121-31
     - ``d6a844b``
   * - RQA-04
     - Menor
     - G7 no contaba como revisión semántica (13 en el estándar de Git, 57 en total)
     - ``70ab05d``
   * - RQA-05
     - Menor
     - El modelo de verificación remitía en presente al registro de cierre aún inexistente
     - ``d6a844b`` (remite al commit de evidencia del cierre)
   * - RQA-06
     - Menor
     - R11 decía 238 documentos alcanzables; son 237
     - ``70ab05d``
   * - RQA-07
     - Menor
     - RUN-1.2.1 no listaba las ramas del ciclo de corrección
     - ``d6a844b``
   * - RQA-08
     - Trivial
     - Texto añadido sin separador en la tabla del §24 del modelo de productos
     - ``70ab05d``

Parciales del §8.1 completados en ``d6a844b``: QA-04 (I121-108, I121-109 con el commit de cada cifra), QA-05 (I111-90 nombrado como agregado conocido en I121-89), QA-10 (I121-107, I121-14a) y QA-17 (I121-14b). QA-08 se completó en parte en ``79d14b3`` (unidad de las pruebas de ``check_report_identity`` en el §12.4 del modelo de verificación) y en el resto tras la segunda reauditoría (§8.3). QA-20 (cabecera de la matriz) se cierra al identificar la configuración candidata (§8.3). Pendientes de QA: 30 tras la primera auditoría, 15 tras la reauditoría, ninguno sin corrección asignada tras esta vuelta; las siete verificaciones se repiten sobre la candidata (:ref:`RUN-1.2.1 <project-management-execution-register-run-121>`).

8.3 Segunda reauditoría (§121, §152)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Tercer agente de QA, independiente, sobre ``0b4fdbf``: las siete verificaciones con árbol limpio terminan con código 0 (1033 recogidas, 1016 satisfactorias, 2 omitidas, 15 deseleccionadas); el control de anulación del caso nuevo de remolques falla al anular y vuelve a verde al restaurar. Sin bloqueantes; 10 hallazgos corregibles:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Hallazgo
     - Severidad
     - Problema
     - Corrección
   * - RQA2-01
     - Mayor
     - I121-121 e I121-125 satisfechas antes de las actividades de las que dependen
     - ``e7115fd``: vuelven a ``PENDING``
   * - RQA2-06
     - Mayor
     - Determinación del §152 excesiva (piloto RST sin tabla de anclas y antes de la reorganización) y sin todo su fundamento (autorización para mover el árbol, rutas sin recalcular)
     - ``08eb848``: redacción contrastada en el :doc:`plan de continuidad </project-management/continuity-plan>`, §11
   * - RQA2-02, RQA2-03
     - Menor
     - 23 controles en lugar de 24; subdivididos 27/22 en lugar de 26/21
     - ``e7115fd``
   * - RQA2-04
     - Menor
     - El plan y el inventario daban la vista de V3 sin salida RST
     - ``08eb848``, ``98299e3``
   * - RQA2-05
     - Menor
     - Dependencias de rutas dadas por cumplidas sin recalcular
     - ``08eb848``: condición «a recalcular al iniciar el paso 1»
   * - RQA2-07, RQA2-08
     - Menor
     - I121-33 presentaba como hecho el contenido declarado de las entregas; I121-119 no nombraba dos poblaciones
     - ``e7115fd``
   * - RQA2-09
     - Menor
     - Atribución de QA-08 y QA-20 en el §8.2
     - ``e7115fd`` (§8.2)
   * - RQA2-10
     - Trivial
     - Un commit corrigió dos hallazgos
     - Sin reescritura; los commits de cierre separan responsabilidades

Parciales de la vuelta anterior completados: RQA-03 (fila normativa del §5.5 de la matriz con las clases vigentes), RQA-05 (el registro de cierre se cita como futuro hasta el commit de evidencia), RQA-07 (campo «Ramas» de RUN-1.2.1) y QA-08 (unidades y rutas de las pruebas del gate ``docs`` y de D4), en ``98299e3`` y ``e7115fd``. Pendientes de QA: 30 → 15 → 15 (sin bloqueantes) → 0 sin corrección aplicada. La verificación dirigida de esta vuelta es la ejecución de las siete verificaciones y el clon limpio sobre la configuración candidata (RUN-1.2.1).

.. _project-management-execution-register-9-auditoria-integral-de-la-1-3-0-129-a-131:

9. Auditoría integral de la 1.3.0 (§129 a §131)
-----------------------------------------------

Agente de verificación independiente, de solo lectura, sobre la configuración integrada ``0e2f2e1``. Comprobó raíz y organización, formato y excepciones, preservación global (poblaciones iguales en ``1d129ac`` y ``0e2f2e1``; comparación del modelo de requisitos ``EQUIVALENT``; reconversión desde cero idéntica salvo las ediciones deliberadas posteriores), lectores, generadores y verificadores (``--write`` sin cambios), diagramas, reutilización e independencia, 40 obligaciones I130 satisfechas, las siete verificaciones (código 0; 561 pruebas del producto; ``ehangor/`` sin cambios desde ``b257475``), Git (60 mensajes válidos, merges sin conflicto) y cuatro controles de anulación de mecanismos nuevos (todos fallaron al anular y volvieron a verde). **Lotes D y E: sin pérdidas** (texto visible idéntico en las 58 páginas del lote E; en el D, solo la vista de disposición y ediciones deliberadas). Ningún defecto impide el objetivo, ninguna regresión, ninguna pérdida.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Hallazgo
     - Clase y severidad
     - Problema
     - Corrección
   * - QA130-01
     - Inconsistencia de referencia; media
     - El estándar RST, §16, seguía con R1, R2, R3, R6 y R15 pendientes, R8 pendiente de DN-08 y «Sin documentos RST» como evidencia
     - ``da0e9e2``: clases y evidencias medidas sobre el árbol convertido; recuento de la normativa
   * - QA130-02
     - Inconsistencia de referencia (vista generada desfasada); baja
     - La vista de la matriz de disposición difería de su regeneración en siete celdas y ningún gate lo comparaba
     - ``22f9bc2``: vista regenerada y ``--check-output`` en el gate ``docs`` (prueba y anulación)
   * - QA130-03
     - Defecto estructural (control evitable); media-baja
     - Borrar la tabla de incumplimientos entera dejaba pasar la matriz con tres obligaciones ``NONCOMPLIANT``
     - ``817d0cf``: la tabla solo es opcional sin incumplimientos (R31)
   * - QA130-04, QA130-05
     - Inconsistencia de referencia; menor
     - ``conf.py`` decía que no había ``.rst``; la comparación no declaraba la exclusión de ``predecessor-inventory.md``
     - ``ea16e43``
   * - QA130-06
     - Inconsistencia de referencia (texto de enlace); baja, tratada como mejora opcional
     - 23 textos visibles de enlace nombran el archivo ``.md`` anterior (el destino es correcto)
     - No se cambia: es texto citado de los documentos; no impide el objetivo (§131)
   * - QA130-08
     - Evidencia insuficiente (estado de obligaciones); baja
     - Evidencias de I130-66, I130-106, I130-107 e I130-128 redactadas sobre ``d1e0363``
     - ``ac02892``: estados y evidencias actualizados
   * - QA130-07
     - Informativo
     - No hay fuentes PlantUML en ``doc/``
     - Ninguna: la conversión de modelos UML no es obligatoria (§92)

.. _project-management-execution-register-9-1-reverificacion-130:

9.1 Reverificación (§130)
~~~~~~~~~~~~~~~~~~~~~~~~~

Agente de verificación independiente sobre ``ac02892``: QA130-02 a QA130-05 y QA130-08 resueltos; QA130-01 parcial; QA130-06 y QA130-07 sin corregir con justificación; siete verificaciones con código 0 (1203 recogidas, 1185 satisfactorias, 2 omitidas sin la build de FFmpeg, 16 deseleccionadas); anulaciones de ``--check-output`` y R31 discriminantes. Evaluó la determinación sobre la 1.4.0 como justificada en el fondo y algo insuficiente en su formulación. Hallazgos nuevos, todos de severidad baja o informativa, corregidos en el commit que sigue a ``b7f4dd6``:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Hallazgo
     - Problema
     - Corrección
   * - RQA130-01, RQA130-02
     - Clase de R6 (revisión) y de R8 (``check_diagrams``) incoherente con su columna y con el recuento
     - Columnas y recuentos alineados en el estándar RST y en la normativa (automática integrada 31, candidata 20, revisión 64)
   * - RQA130-03
     - Ninguna prueba protegía que el gate ``docs`` ejecutara ``--check-output``
     - Aserción en ``test_run_checks.py``
   * - RQA130-04
     - Un párrafo de la matriz seguía diciendo que la tabla de incumplimientos era opcional
     - Reescrito como límite inicial corregido por R31
   * - RQA130-05
     - Obligaciones I130 con pendientes ya cumplidos
     - I130-27, 28, 87, 89, 104, 105, 127, 130 y 131 actualizadas con su evidencia
   * - RQA130-06
     - I130-07b no citaba el commit con ``--no-verify`` del clon desechable
     - I130-07b pasa a ``NONCOMPLIANT`` con su registro de incumplimiento (resuelto, hecho consumado)
   * - RQA130-07
     - Clases de QA130-02, QA130-03 y QA130-06 distintas del informe; QA130-08 omitido
     - Alineadas; QA130-08 añadido
   * - RQA130-08
     - La determinación sobre la 1.4.0 exageraba las plantillas disponibles y no decía que depende del clon limpio y de la publicación
     - Plan de continuidad, §12.3, corregido

.. _project-management-execution-register-10-auditoria-de-la-1-4-0:

10. Auditoría independiente de la 1.4.0 (§188 a §192)
-----------------------------------------------------

Agente de verificación independiente, sin participación en la producción, sobre ``ad90989`` (solo lectura): auditoría metodológica de la visión, el análisis estratégico, los interesados y necesidades, los objetivos, el modelo de negocio, el contexto, los procesos, las capacidades, el modelo conceptual, el diccionario, el comportamiento, las reglas, los BReq, los StReq y la trazabilidad, con las preguntas del §189; auditoría documental y técnica (§190) y de alcance (§216). Veredicto: metodológico conforme con defectos; documental y técnico conforme; alcance conforme. Decisiones comerciales del §49 y D-25 a D-28 intactas; Project y Collection no se imponen; el §225 tiene disposición explícita. Siete verificaciones con código 0 (1180 recogidas, 1164 satisfactorias, 16 deseleccionadas).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Hallazgo
     - Clase y severidad
     - Problema
     - Corrección
   * - QA140-01
     - Inconsistencia de referencia; alta
     - La trazabilidad, §8 a §10, describía el estado previo a la integración (cobertura, relaciones, condición del modelo conceptual)
     - ``055a07a``: reconciliada con las autoridades integradas
   * - QA140-02
     - Brecha de justificación; media
     - Una alternativa propuesta al Responsable (NEED-07 con OBJ-01) se aplicó en la tabla de relaciones como decidida
     - ``9f8b415`` (visión y necesidades): NEED-07 vuelve a OBJ-05 y la alternativa queda como decisión pendiente
   * - QA140-03
     - Inconsistencia de referencia; media
     - El diccionario mantenía abiertas divergencias ya aplicadas (DV-11, DV-13, DV-14) y ambigüedades A-06 y A-10
     - ``5f0c176``
   * - QA140-04
     - Defecto semántico; media
     - El diagrama de resultados y organización afirmaba pertenencia única a una colección, pendiente en RC-24 y Q1
     - ``fd1263c``: extremos pendientes sin multiplicidad; RC-10 pendiente
   * - QA140-05, 06, 08, 09
     - Inconsistencia de referencia o mejora; baja
     - Alcance implementado en la visión, §1; referencia a la visión, §12; criterios de la 1.0 reescritos sin registrarlo; posicionamiento con un mecanismo
     - ``9f8b415``
   * - QA140-07
     - Incumplimiento parcial (§130); media-baja
     - Lectura permanente de Markdown en lectores, verificadores y *fixtures*
     - ``88c328e`` y ``f91ce48``: solo se leen enlaces y anclas de ``README.md``
   * - QA140-10
     - Mejora opcional
     - Borde discontinuo de los candidatos descrito y no dibujado
     - ``fd1263c``
   * - QA140-11
     - Brecha de justificación; baja
     - El catálogo de StReq aplicó la alternativa (b) del §27.3 sin su premisa de elicitación
     - ``57de198`` y ``cbfb554``: premisa no cumplida declarada
   * - QA140-12
     - Bloqueo externo; informativo
     - La build gestionada de FFmpeg (win64) no se ejecuta en Linux
     - Limitación declarada en ADR-0039; sin corrección posible en el entorno

.. _project-management-execution-register-10-1-reverificacion:

10.1 Reverificación (§166, §191)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

El mismo agente sobre ``1aa5cc4``: QA140-01 a QA140-11 resueltos; matriz de cumplimiento sin estados ``SATISFIED`` sin evidencia; sin regresiones de identificadores entre visión, interesados y necesidades, objetivos, BReq, StReq y trazabilidad; ``develop`` y ``main`` intactas; siete verificaciones con código 0 (1158 recogidas, 1142 satisfactorias, 16 deseleccionadas: 23 pruebas de lectura de Markdown retiradas con ``88c328e``). Hallazgos nuevos, corregidos en el commit que sigue a ``1aa5cc4``:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Hallazgo
     - Clase y severidad
     - Problema
     - Corrección
   * - RQA140-01
     - Evidencia insuficiente; media
     - I140-112, I140-133 e I140-173 en ``PARTIAL`` con su pendiente ya hecho; I140-180 con evidencia antigua
     - Filas actualizadas
   * - RQA140-02
     - Inconsistencia; baja
     - Cabecera de la matriz sobre ``261d966``; línea de cierre que daba I140-158 por abierto
     - Corregidas
   * - RQA140-03
     - Inconsistencia; baja
     - El plan de continuidad, §13.1, listaba como pendiente la lectura de Markdown ya retirada
     - Corregido; en su lugar, la falta de verificador de los enlaces de ``third_party/ffmpeg/SOURCE.md`` (RQA140-06)
   * - RQA140-04
     - Brecha de justificación; media-baja
     - La determinación sobre la 1.5.0 daba UC-01 a UC-32 como independientes de decisiones pendientes
     - Reformulada: UC-01 a UC-31 con las dependencias condicionadas que quedan (BRF-01, BRF-03; UC-32 depende de D-27)
   * - RQA140-05
     - Inconsistencia; baja
     - El catálogo de StReq clasificaba NEED-02 como declarada
     - Corregido: observada
   * - RQA140-06
     - Mejora; baja
     - Ningún verificador examina los enlaces de ``third_party/ffmpeg/SOURCE.md``
     - Registrado como pendiente en el plan de continuidad, §13.1; no se crea un verificador nuevo (proporcionalidad, §175)

