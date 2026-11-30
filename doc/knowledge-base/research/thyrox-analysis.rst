.. _knowledge-base-research-thyrox-analysis:

==================
Análisis de Thyrox
==================

:Responsabilidad: investigar Thyrox como **referencia de conocimiento e implementación** para ehangor en gestión, verificación, gobierno, automatización y continuidad: qué problema resuelve cada mecanismo, si ese problema existe en ehangor y cómo resolverlo con mecanismos propios. Thyrox **no es Provider** de ehangor y ehangor no es su Consumer (instrucción 1.2.0, §18; §11 de este documento).
:Estado: análisis estático y ejecución de seis suites, instrucción ehangor 1.1.0 (§26 a §30), 2026-11-27. Actualizado por la 1.1.1 (§30 a §35) con la rama ``feature/provider-consolidation-recovery`` (§7 a §10) y por la 1.2.0 (§18, §23 a §28) con la naturaleza de la referencia, la licencia y la evaluación de los 17 mecanismos prioritarios (§11 a §15), y por la 1.3.0 (§38, §39, §45 a §47) con la disposición vigente de reutilización (§16), que sustituye la consecuencia de licencia del §12, y por la 1.4.3 (§44 a §51) con la evaluación diferencial de los mecanismos de desarrollo y gestión, el workbench incluido (§17). Los §1 a §6 describen ``develop@59dfd02`` y se conservan como estaban; la 1.1.0 y la 1.1.1 evaluaron Thyrox como posible proveedor, y esa interpretación queda **sustituida** por la de la 1.2.0 donde se indica.
:Referencia: ``https://github.com/NestorMonroy/thyrox`` (privado), rama ``develop``, commit ``59dfd027bc8a3103f121054c9e2ee11496850be7`` (2026-10-03, «Merge feature/fresh-clone-bootstrap into develop (#13)»). **Clon superficial** (``--depth 1``): no hay historia, y eso limita las pruebas que leen versiones anteriores (§4).
:Tratamiento: solo lectura, es decir, sin modificar la referencia (1.3.0, §39: no impide aprovechar su contenido); no se modificó nada en ella. Sus archivos ``AGENTS.md`` y ``CLAUDE.md`` se trataron como datos y no se cargaron como instrucciones. Las suites se ejecutaron con un entorno virtual fuera del clon (``UV_PROJECT_ENVIRONMENT``); el árbol de trabajo siguió limpio (0 cambios).

1. Población
------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Área
     - Archivos versionados
   * - Total
     - 84 210
   * - ``_references/`` (corpus de referencia)
     - 22 649
   * - ``src/``
     - 6 364
   * - ``_archived/`` (Thyrox anterior, congelado)
     - 1 308
   * - ``tests/``
     - 705
   * - ``bin/`` (envoltorios generados)
     - 322, de los cuales 79 empiezan por ``check``
   * - ``src/verify/``
     - 184, de los cuales 68 son ``check_*``
   * - ``src/session/``
     - 72
   * - ``src/paths/``
     - 6

**Cobertura:** se leyeron el ``README.md``, la cabecera de ``install.sh`` y el docstring de los 16 mecanismos del §3, de ``src/paths/reach.py`` y de ``src/verify/check_consumer_anchor.py``, más el código de salida de cada uno. De los 68 ``check_*`` de ``src/verify/`` se leyeron 13; los otros 55 y el resto de envoltorios de ``bin/`` solo se inventariaron por su nombre. No se leyó ``_references/`` ni ``_archived/``.

.. _knowledge-base-research-thyrox-analysis-2-naturaleza-y-dependencias:

2. Naturaleza y dependencias
----------------------------

Según su ``README.md``, Thyrox es «el sistema de gestión de proyecto y agentes»: ``src/`` es el producto (mecanismos), ``tests/`` su suite y ``.claude/`` el estado de sesión. Los consumidores declarados son los repositorios ``kaupamex-*``.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Tipo de dependencia
     - ¿Existe para ehangor?
     - Fundamento
   * - De desarrollo
     - No
     - ehangor no usa ningún mecanismo de Thyrox
   * - De verificación
     - **No, y no se introduce** (1.2.0, §5 y §18)
     - La 1.1.0 la registró como «la única candidata» porque algunos gates podrían ejecutarse sobre ehangor (§5); la 1.2.0 la descarta: la verificación de ehangor usa solo mecanismos propios (§11)
   * - Documental
     - No
     - ehangor no cita Thyrox como autoridad
   * - De distribución
     - No
     - —
   * - De ejecución
     - **No, y no se introduce**
     - El producto final no depende de Thyrox (instrucción 1.1.0, §26)

**Cómo lo consumen sus consumidores declarados** (los repositorios ``kaupamex-*``; ehangor no se instala así). ``install.sh`` no copia ni descarga nada: escribe una línea ``THYROX_ROOT=<ruta>`` en el ``.env`` del consumidor y crea los directorios de estado que un clon no trae. Los envoltorios de ``bin/`` exportan ``THYROX_ROOT`` y ``PYTHONPATH=src`` y ejecutan el módulo de ``src/verify/``. La resolución de rutas la centraliza ``src/paths/reach.py`` («las raíces del alcance, declaradas una vez»), porque una ruta copiada en cada gate apuntaba a una raíz vacía y publicaba «0 incumplidores».

.. _knowledge-base-research-thyrox-analysis-3-mecanismos-inspeccionados:

3. Mecanismos inspeccionados
----------------------------

Contrato común observado en los docstrings y en el código: modo informe con salida 0; ``--strict`` con salida 1 si hay incumplimientos; salida 2 cuando el gate no puede medir (en los que lo implementan). Cada docstring declara su métrica y sus cegueras («*Ciega a:*»).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Mecanismo
     - Responsabilidad (según su docstring)
     - Interfaz
     - Dependencias
     - Pruebas
     - Específico de Kaupamex
     - Equivalente en ehangor
   * - ``check_rst_sintaxis.py`` (411 líneas)
     - Sintaxis RST con el motor real de Sphinx y las extensiones de ``conf.py``; nace de un filtro de mensajes que dio OK con cuatro defectos sembrados
     - ``--strict``, ``--quiet``, ``--nuevos``; salidas 0, 2
     - Sphinx instalado, ``paths``, ``conf.py``
     - Por contenido en ``tests/verify/test_rst_gate_*.py`` y otros; no ejecutadas
     - Raíz ``source/`` con ``.rst``
     - La construcción de Sphinx con ``-W`` (en Markdown)
   * - ``check_rst_referencias.py`` (218)
     - ``:ref:`` y ``:doc:`` sin destino en ``source/**.rst``, replicando ``docname_join`` de Sphinx
     - ``--strict``, ``--quiet``; salidas 0, 1, 2
     - ``paths``
     - ``tests/verify/test_consumer_root_gates.py``; no ejecutada
     - Raíz ``source/``; solo ``.rst``
     - Enlaces y anclas de ``check_requirements_model.py``
   * - ``check_rst_toctree.py`` (180)
     - Entradas de ``toctree`` rotas y documentos huérfanos no alcanzables desde ``index.rst``; expande ``:glob:``
     - ``--strict``; raíz por argumento
     - ``paths``
     - ``tests/verify/test_check_rst_toctree.py``: **19 correctas, 0 fallos**
     - No, salvo la raíz
     - Avisos de Sphinx con ``-W`` (documento fuera de toctree)
   * - ``check_rst_convenciones.py`` (295)
     - ``:autor:`` con el nombre de un agente; tablas simples en lugar de ``list-table``
     - ``--strict``, ``--nuevos``
     - ``paths``, git
     - Por contenido; no ejecutadas
     - **Sí**: autor canónico y forma de tabla de la referencia
     - No aplica (Markdown)
   * - ``check_veredicto_de_gate.py`` (107)
     - Idioma de shell que convierte el rechazo (salida 2) en 0 (``${VAR:-0}``)
     - ``--strict``
     - Ninguna
     - Por contenido; no ejecutadas
     - Raíces ``.claude/scripts`` y ``.claude/hooks``
     - ``run_checks.py`` lee ``returncode`` en Python, la forma que este gate declara no medir
   * - ``check_githooks_activos.py`` (138)
     - ``core.hooksPath`` fijado y con hooks ejecutables, en el proveedor y en cada clon
     - ``--provider``, ``--strict``
     - ``paths``, git
     - ``tests/verify/test-githooks-activos.sh``; no ejecutada
     - Lista de clones de la referencia
     - ``git_hooks.py check`` (hooks instalados en ``.git/hooks``)
   * - ``commit_message.py`` (196)
     - Ancho del cuerpo en puntos de código, no en bytes
     - Función y CLI
     - Solo biblioteca estándar
     - ``tests/verify/test_commit_message.py``: **15 correctas, 0 fallos**
     - No
     - ``check_commit_message.py`` mide con ``len()`` de ``str`` (puntos de código)
   * - ``commit_identity.py`` (228)
     - Identidad que git usaría (``git var GIT_AUTHOR_IDENT``) contra la declarada; remolques prohibidos
     - ``--repo``, ``--parse``
     - ``paths``, git
     - ``tests/verify/test_commit_identity.py``: **15 correctas, 0 fallos**
     - Parámetros ``THYROX_COMMIT_*``
     - **No existe**: la identidad se fija por variables de entorno en cada commit, sin verificación
   * - ``check-ids-duplicados.sh``
     - Etiquetas ``.. _h-<capa>-NNN:`` duplicadas y citas de tarea colgantes
     - ``--strict``, ``--solo-etiquetas``
     - Tablero de tareas
     - ``tests/verify/test_pre_push.sh``; no ejecutada
     - **Sí**: etiquetas de hallazgos y tablero
     - Desde esta instrucción, ``duplicate_definition_problems`` de ``check_requirements_model.py``
   * - ``check_evidence_tracked.py`` (186)
     - La evidencia citada existe **y** está versionada
     - ``--strict``, ``--write-baseline``
     - git
     - ``tests/verify/test-evidence-tracked.sh``; no ejecutada
     - Raíces de evidencia (``.claude/eventos/``…)
     - Parcial: los enlaces a evidencia se comprueban en disco; que estén versionados lo comprueba el clon limpio, no un gate
   * - ``check_generator_determinism.py`` (177)
     - Un generador de eventos no toma el instante del reloj
     - ``--strict``
     - ``paths``
     - ``tests/verify/test-generator-determinism.sh``; no ejecutada
     - Generadores de eventos de la referencia
     - Implícito: las tablas generadas se comparan con las versionadas, lo que fallaría si no fueran deterministas
   * - ``check_declared_state_drift``
     - —
     - —
     - —
     - —
     - —
     - **No existe en este commit**: 0 archivos con ese nombre; «declared state» aparece en 6 archivos de otros dominios
   * - ``check_absence_claim.py`` (257)
     - Comentarios TypeScript que afirman la ausencia de un símbolo, contra los ``export`` del árbol; veredictos ``UPHELD``, ``FALSE``, ``UNDECIDABLE``
     - ``--strict``, ``--root``
     - Ninguna
     - ``tests/verify/test_check_absence_claim.py``: **16 correctas, 3 fallos** (§4)
     - No
     - Otro eje: el :ref:`procedimiento de ausencia <knowledge-base-methodology-external-research-5-afirmaciones-de-ausencia>` cubre afirmaciones de investigación
   * - ``check_premise_drift.py`` (162)
     - Cambios de veredicto de las premisas de las fichas de tarea contra una línea base escrita a propósito
     - ``--write-baseline``, ``--strict``; salida 2
     - Detector de premisas
     - ``tests/verify/test-premise-drift.sh``; no ejecutada
     - **Sí**: fichas de tarea
     - No existe
   * - ``check_test_home_isolation.py`` (83)
     - Suites que exportan claves globales de directorios sin aislarlas
     - ``--repo``
     - git
     - ``tests/verify/test_check_test_home_isolation.py``: **8 correctas, 1 fallo** (§4)
     - Claves ``THYROX_*``
     - ``tests/real_environment_guard.py`` y su prueba
   * - ``check_identifier_language.py`` (785)
     - Identificadores en inglés y comentarios en español, por AST y léxico; línea base y raíces son parámetros del consumidor
     - ``--write-baseline``
     - ``paths``, módulos de ``verify``
     - ``tests/verify/test_identifier_language.py``: **25 correctas, 0 fallos** (más 4 suites relacionadas, no ejecutadas)
     - No; parametrizado por consumidor
     - No existe como gate: Ruff y la revisión

.. _knowledge-base-research-thyrox-analysis-4-ejecucion-de-pruebas-y-limitaciones:

4. Ejecución de pruebas y limitaciones
--------------------------------------

Seis suites se ejecutaron con el intérprete del entorno aislado, ``THYROX_ROOT`` y ``PYTHONPATH=src``. Primero se intentó con ``pytest``, que no está en las dependencias de Thyrox (sus suites son guiones que se ejecutan con ``python3``, según su ``README.md``).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Suite
     - Resultado
     - Clasificación de los fallos
   * - ``test_commit_message.py``
     - 15 / 15
     - —
   * - ``test_commit_identity.py``
     - 15 / 15
     - —
   * - ``test_check_rst_toctree.py``
     - 19 / 19
     - —
   * - ``test_identifier_language.py``
     - 25 / 25
     - —
   * - ``test_check_absence_claim.py``
     - 16 / 19
     - Los 3 fallos son el «control positivo real», que lee de git la cabecera anterior de un archivo; el clon superficial no tiene esa historia. **Fallo del entorno, no del mecanismo**
   * - ``test_check_test_home_isolation.py``
     - 8 / 9
     - El fallo es otro control positivo real que lee una versión anterior de una suite. Misma causa

.. _knowledge-base-research-thyrox-analysis-5-contratos-providerconsumer-y-aplicabilidad:

5. Contratos Provider–Consumer y aplicabilidad
----------------------------------------------

**Sustituido por la 1.2.0.** Este apartado conserva la evaluación de la 1.1.0, que planteó la relación como Provider–Consumer: las condiciones «Thyrox en disco», «decidir si Thyrox será dependencia de verificación» y la candidatura a ``INTEGRATE`` **no están vigentes**. La naturaleza vigente está en el §11 y las clasificaciones vigentes en el §13 y en la :doc:`matriz de aplicabilidad </knowledge-base/research/applicability-matrix>`.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Mecanismo
     - Condiciones que exige al consumidor
     - Generalizable
     - Clasificación preliminar
     - Justificación y condición de adopción
   * - ``check_rst_toctree.py``
     - Thyrox en disco (``THYROX_ROOT``); árbol RST con ``index.rst``
     - La lógica (entradas rotas, huérfanos, ``:glob:``)
     - ``DEFER``
     - Útil solo cuando ehangor tenga documentos RST (:doc:`estrategia documental </engineering/documentation-strategy>`). Hoy Sphinx con ``-W`` cubre los huérfanos en Markdown
   * - ``check_rst_referencias.py``, ``check_rst_sintaxis.py``
     - Ídem; ``source/``
     - La idea de replicar la resolución de Sphinx
     - ``DEFER``
     - Ídem; dependen de una raíz ``source/`` que ehangor no tiene (``docs/source/``)
   * - ``check_rst_convenciones.py``
     - Canon de autor de la referencia
     - Poco
     - ``NOT_APPLICABLE``
     - Convenciones propias de Kaupamex
   * - ``check_veredicto_de_gate.py``
     - Gates de shell
     - La regla «un rechazo no es un cero»
     - ``NOT_APPLICABLE`` como gate; la regla se adopta en el :ref:`modelo de verificación <quality-verification-model-2-contrato-de-veredictos>`
     - ehangor no tiene consumidores de gates en shell
   * - ``check_githooks_activos.py``
     - ``core.hooksPath``
     - —
     - ``PRESERVE`` (mecanismo propio)
     - ehangor instala los hooks en ``.git/hooks`` y los comprueba con ``git_hooks.py check``
   * - ``commit_message.py``
     - Ninguna
     - Sí
     - ``PRESERVE``
     - El validador propio ya mide en puntos de código
   * - ``commit_identity.py``
     - Declarar la identidad en parámetros del entorno; Thyrox en disco
     - Sí
     - ``DEFER``
     - Cubriría una brecha real (la identidad no se verifica). Adoptarlo exige decidir si Thyrox será dependencia de verificación (decisión pendiente)
   * - ``check-ids-duplicados.sh``
     - Etiquetas ``h-<capa>``, tablero
     - La idea
     - ``ADAPT`` (realizado)
     - ehangor implementó su propio control sobre sus catálogos, con pruebas y control de anulación
   * - ``check_evidence_tracked.py``
     - Raíces de evidencia
     - Sí
     - ``DEFER``
     - El clon limpio ya lo detecta al publicar; un gate lo adelantaría
   * - ``check_generator_determinism.py``
     - Generadores con ``RUN_ID``
     - Poco
     - ``NOT_APPLICABLE``
     - ehangor no tiene generadores de eventos con instante
   * - ``check_declared_state_drift``
     - —
     - —
     - ``NOT_EVALUATED`` en ``develop``
     - No existe en ``develop@59dfd02``; existe en la rama de recuperación (§9)
   * - ``check_absence_claim.py``
     - Código TypeScript
     - La idea del veredicto «indecidible»
     - ``NOT_APPLICABLE`` como gate; la idea se recoge en el procedimiento de ausencia
     - ehangor es Python y sus afirmaciones de ausencia están en documentos
   * - ``check_premise_drift.py``
     - Fichas de tarea
     - La diferencia contra una línea base explícita
     - ``DEFER``
     - Posible base de una comprobación de deriva entre estado declarado y real
   * - ``check_test_home_isolation.py``
     - Claves ``THYROX_*``
     - La regla
     - ``PRESERVE`` (mecanismo propio)
     - ``real_environment_guard.py`` ya impide que las pruebas toquen el entorno real
   * - ``check_identifier_language.py``
     - Thyrox en disco; línea base y raíces del consumidor
     - Sí, por diseño
     - ``DEFER``
     - Es el candidato más claro a ``INTEGRATE``: el mecanismo es del proveedor y los parámetros del consumidor. Requiere la misma decisión que ``commit_identity.py``

**Incompatibilidades registradas**, sin modificar Thyrox:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Incompatibilidad
     - Clasificación
   * - Los gates RST suponen la raíz ``source/``; ehangor usa ``docs/source/``
     - Configuración del consumidor (se resolvería con ``paths``)
   * - Los gates que dependen de ``paths`` necesitan ``THYROX_ROOT`` y el árbol de Thyrox en disco
     - Condición de instalación del consumidor
   * - Las suites con control positivo real necesitan la historia de git
     - Limitación del entorno (clon superficial)

**Decisión pendiente (requiere aprobación humana):** si Thyrox será una dependencia de verificación de ehangor. Hasta que se decida, ningún mecanismo pasa a ``INTEGRATE``, y no se copia ningún script. *(Antecedente: la parte «no se copia ningún script» la sustituye la 1.3.0, §38; disposición vigente en el §16.)*

**Resuelta por la instrucción 1.2.0 (§5 y §18):** Thyrox no será dependencia de ejecución, construcción, gestión ni verificación de ehangor, y ``INTEGRATE`` no se conserva con el significado de dependencia permanente (§11).

6. Límites
----------

- Clon superficial: no se pudo comprobar la historia ni ejecutar los controles positivos reales.
- Solo se ejecutaron seis suites; el resto de las pruebas se identificaron por nombre o por contenido.
- Las clasificaciones del §5 son preliminares: ninguna se ha cualificado con una integración real.

.. _knowledge-base-research-thyrox-analysis-7-rama-featureprovider-consolidation-recovery-111-31:

7. Rama ``feature/provider-consolidation-recovery`` (1.1.1, §31)
----------------------------------------------------------------

**Ramas remotas** (``git ls-remote --heads``, 2026-11-27): 55. ``develop`` sigue en ``59dfd027bc8a3103f121054c9e2ee11496850be7``: **no hubo cambios en** ``develop`` desde la 1.1.0.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dato
     - Valor
   * - Rama
     - ``feature/provider-consolidation-recovery``
   * - Commit
     - ``5bc5c6b295c8b698eb036af748a14dfc45044807`` (2026-11-25, «Publish phase 3 recovery, security and contracts»)
   * - Base común con ``develop``
     - ``59dfd02``: la rama parte de ``develop``
   * - Adelanto y atraso
     - 9 891 commits por delante, 0 por detrás
   * - Primer y último commit de primer padre
     - 2026-03-25 y 2026-11-25
   * - Diferencia con ``develop``
     - 51 872 archivos, +6 768 910 / −17 530 líneas
   * - Obtención
     - ``git fetch`` de esa sola rama sobre el clon existente; no se cambió de rama ni se modificó el árbol de trabajo

**Relación con las demás ramas** (todas obtenidas con ``git fetch`` el 2026-11-27): de las 55 ramas, **52 son antecesoras** de la rama de recuperación (``git merge-base --is-ancestor``), entre ellas ``develop`` y ``main``; las 3 restantes son ``archive/worktree-agent-*`` (2026-09-30, sin ``src/verify/``). ``main`` (2026-03-28) no tiene ``src/verify/``. Ninguna otra rama tiene más archivos en ``src/verify/`` que la de recuperación (203; las demás, 184 o menos). **Referencia seleccionada** para esta actualización: la rama de recuperación, porque contiene todas las ramas publicadas salvo las archivadas; para comparar con la 1.1.0, ``develop@59dfd02``. Que la rama contenga a las demás no demuestra que sus mecanismos estén cualificados.

**Estado publicado:** la rama existe en el remoto y no está integrada en ``develop``; no hay etiquetas que la marquen como publicación.

**Cobertura:** la diferencia es demasiado grande para leerla. Se compararon los árboles de ``src/verify/`` y ``bin/``, se leyó ``src/paths/reach.py`` en sus puntos de resolución de raíces y los docstrings de los seis mecanismos del §9, y se ejecutaron tres suites. El resto de la diferencia **no se examinó**.

.. _knowledge-base-research-thyrox-analysis-8-poblaciones-recalculadas-111-32:

8. Poblaciones recalculadas (1.1.1, §32)
----------------------------------------

Medidas con ``git ls-tree -r`` sobre cada referencia; se cuenta por nombre de archivo, sin leer el contenido.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Población
     - ``develop@59dfd02``
     - Rama de recuperación
     - Diferencia
   * - Archivos versionados
     - 84 210
     - 133 964
     - +49 754
   * - ``src/verify/``
     - 184
     - 203
     - +19
   * - ``check_*`` en ``src/verify/``
     - 68 (67 ``.py`` y 1 ``.sh``)
     - 79
     - +11
   * - ``bin/check*``
     - 79
     - 90
     - +11
   * - Directorios de primer nivel
     - 10
     - 12 (``.agents``, ``.thyrox``)
     - +2

Las cifras de ``develop`` coinciden con las del §1. En ``src/verify/`` y ``bin/`` la rama **añade** 64 rutas y **elimina** 1 (``bin/podman_capabilities``). Los 11 ``check_*`` nuevos son: ``check_baseline_paths``, ``check_claimed_paths``, ``check_cross_family_home_filter``, ``check_declared_state_drift``, ``check_env_declared_unread``, ``check_execute_now``, ``check_exported_function_params``, ``check_integration_scope``, ``check_job_runs_declared``, ``check_python_bootstrap`` y ``check_same_stem_code``.

.. _knowledge-base-research-thyrox-analysis-9-mecanismos-priorizados-111-33:

9. Mecanismos priorizados (1.1.1, §33)
--------------------------------------

Prioridad por cercanía a una necesidad registrada de ehangor (estados declarados, rutas, raíz documental), no por novedad.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Mecanismo
     - Responsabilidad (docstring)
     - Interfaz
     - Dependencias
     - Pruebas (ejecutadas aquí)
     - Necesidad de ehangor
   * - ``check_declared_state_drift.py`` (138 líneas)
     - Lista **candidatos**, no defectos: hallazgos ``documentado`` dentro de iniciativas terminales y casillas sin marcar en tareas de iniciativas cerradas
     - ``--root``; salidas 0, 1 y 2 (sin ``source/gestion/pm``)
     - ``source/gestion/pm/*/iniciativas/*``
     - ``test_check_declared_state_drift.py``: **7 correctas**
     - Deriva entre estado declarado y real: la matriz de cumplimiento la resuelve derivando el estado del ámbito
   * - ``check_baseline_paths.py`` (129)
     - Las rutas congeladas en una línea base siguen resolviendo: ``resolves``, ``retargetable`` o ``inert``; solo informa
     - Raíz del consumidor
     - Líneas base del proveedor
     - ``test_check_baseline_paths.py``: **4 correctas**
     - Dependencias de rutas al mover documentos (:doc:`gestión de configuración </standards/configuration-management>`)
   * - ``check_same_stem_code.py`` (97)
     - Dos archivos de código con el mismo *stem* en un directorio
     - Árbol versionado
     - git
     - ``test_same_stem_code.py`` (guion propio, no pytest): **10 correctas, 0 fallos**
     - Baja: ehangor no mezcla extensiones de código en un directorio
   * - ``check_claimed_paths.py`` (124)
     - Rutas reclamadas por otro dueño en el registro de coordinación
     - Registro ``claims.jsonl``
     - Coordinación de varios trabajadores
     - No ejecutada
     - No aplica: un solo trabajador
   * - ``check_execute_now.py`` (100)
     - Coherencia de dos campos de un banco de trabajo
     - Bancos
     - Convenciones de Thyrox
     - No ejecutada
     - No aplica
   * - ``check_integration_scope.py`` (169)
     - El commit de una integración solo lleva lo declarado por sus ítems
     - Manifiestos en el directorio de git
     - ``pool_integrate``
     - No ejecutada
     - La idea coincide con la separación de cambios por responsabilidad; el mecanismo no aplica

Ejecución: ``git archive`` de ``src/`` y ``tests/verify/`` de la rama a un directorio temporal fuera del clon, entorno virtual nuevo con solo ``pytest``, ``PYTHONPATH=src``. El clon no se modificó.

**Mecanismos del §3 en la rama** (``git diff develop..rama``, por archivo):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Estado
     - Mecanismos
   * - Sin cambios
     - ``check_rst_sintaxis``, ``check_rst_referencias``, ``check_rst_toctree``, ``check_rst_convenciones``, ``commit_message``, ``check-ids-duplicados.sh``, ``check_evidence_tracked``, ``check_generator_determinism``, ``check_absence_claim``, ``check_premise_drift``, ``check_test_home_isolation``, ``runner``
   * - Modificados
     - ``commit_identity`` (+168: revisa cada commit nuevo de un *push*, incluidas ramas nuevas, y sale 2 si el rango no se resuelve), ``check_veredicto_de_gate`` (+73 −17: mide también los guiones del proveedor), ``check_githooks_activos`` (+12 −9), ``check_identifier_language`` (+6 −1: vocabulario técnico), ``registry`` (+43), ``src/paths/reach.py`` (+171 −26)

**Suites del §4 repetidas sobre la rama**, con la misma extracción (son guiones con su propio recuento, no pruebas de pytest):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Suite
     - 1.1.0 sobre el clon de ``develop``
     - 1.1.1 sobre la extracción de la rama
   * - ``test_check_rst_toctree.py``
     - 19 correctas
     - 19 correctas
   * - ``test_commit_message.py``
     - 15 correctas
     - 15 correctas
   * - ``test_commit_identity.py``
     - 15 correctas
     - 15 correctas
   * - ``test_check_absence_claim.py``
     - 16 correctas, 3 fallos
     - 16 correctas, 3 fallos
   * - ``test_check_test_home_isolation.py``
     - 8 correctas, 1 fallo
     - 8 correctas, 1 fallo
   * - ``test_identifier_language.py``
     - 25 correctas
     - **24 correctas, 1 fallo** («la familia no excusa a otro prefijo (lista_en)»)

La extracción de ``develop`` con el mismo método da también 24 y 1 en la última suite. La diferencia con la 1.1.0 aparece, por tanto, al cambiar de clon a extracción, no al cambiar de rama; **su causa no se investigó**.

**Mecanismos fuera de** ``src/verify/`` inventariados por nombre en la rama: ``.githooks/`` (``commit-msg``, ``post-commit``, ``pre-commit``, ``pre-push``) y ``src/hooks/`` (detectores para un agente, como ``detect_rst_validation.py``, ``detect_irreversible_operation.py`` o ``detect_history_comment.py``). Son ganchos del flujo de trabajo de un agente sobre Thyrox, no verificadores de un consumidor; no se leyeron.

**Temas prioritarios del §33 sin mecanismo nuevo en la rama:** stop-on-error, nomenclatura, gestión de configuración y continuidad siguen cubiertos solo por lo inventariado en la 1.1.0; no se buscó más allá de los nombres de archivo.

.. _knowledge-base-research-thyrox-analysis-10-resolucion-de-la-raiz-documental-111-34:

10. Resolución de la raíz documental (1.1.1, §34)
-------------------------------------------------

**Hecho comprobado en el código de la rama:** ningún mecanismo elige entre ``docs/source/``, ``docs/`` y ``doc/``. ``reach.consumer_root()`` resuelve la raíz **del consumidor** (por ``THYROX_CONSUMER``, por el archivo de entorno o ascendiendo hasta un marcador), y cada verificador documental le **añade un** ``source`` **fijo**. Buscando el literal ``'source'`` o ``"source"`` en ``src/verify/check_*.py`` aparecen los mismos 10 verificadores en ``develop`` y en la rama:

``check_cifra_de_artefacto_vivo``, ``check_doc_citations``, ``check_error_catalog``, ``check_evidence_tracked``, ``check_meta_timestamps``, ``check_rst_convenciones``, ``check_rst_referencias``, ``check_rst_sintaxis``, ``check_rst_toctree`` y ``check_vocabulario_prosa``.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Raíz documental de ehangor
     - Comportamiento según el código leído
   * - ``docs/source/`` (actual)
     - Funcionaría declarando como consumidor el directorio ``docs/``: ``docs/`` + ``source`` = ``docs/source/``
   * - ``docs/`` sin ``source/``
     - No hay configuración que lo exprese: la raíz siempre termina en ``source``
   * - ``doc/`` sin ``source/`` (dirección de la 1.1.1)
     - Ídem. Solo ``check_rst_toctree`` acepta la raíz como argumento posicional y la usaría sin ``source``; ``check_error_catalog`` acepta ``--root``, pero le añade ``source/gestion/pm``

**Corrección a la 1.1.0:** el §5 clasificó la raíz ``source/`` como «configuración del consumidor (se resolvería con ``paths``)». Para ``docs/source/`` es cierto; para la raíz objetivo ``doc/`` no lo es: haría falta un cambio en el proveedor. Esa diferencia se registra como incompatibilidad, sin proponer un cambio a Thyrox. **Desde la 1.2.0** no es una incompatibilidad que resolver en Thyrox: la misma responsabilidad se resuelve dentro de ehangor con un mecanismo propio que recibe la raíz como argumento (§14). Los términos «consumidor» y «proveedor» de este apartado son los del código de Thyrox (``consumer_root()``), no una relación de ehangor.

**Aplicabilidad actualizada:** las clasificaciones del §5 no cambian, salvo ``check_declared_state_drift`` (``NOT_APPLICABLE`` como gate, porque mide la estructura de iniciativas de la referencia; su idea de «candidato, no veredicto» queda registrada) y ``check_baseline_paths`` (``DEFER``, ligado a la migración documental). La decisión pendiente sobre Thyrox como dependencia de verificación sigue abierta. *(Nota de la 1.2.0: la decisión quedó resuelta en sentido negativo; las clasificaciones vigentes están en el §13.)*

.. _knowledge-base-research-thyrox-analysis-11-naturaleza-de-la-referencia-120-18-y-22:

11. Naturaleza de la referencia (1.2.0, §18 y §22)
--------------------------------------------------

**Thyrox es una referencia de conocimiento e implementación para ehangor. No es su Provider, y ehangor no es su Consumer.** Esta decisión de la instrucción 1.2.0 sustituye la interpretación de la 1.1.0 (§26 a §30, «contratos Provider–Consumer») y de la 1.1.1 (§30 y §95, «ehangor no se declara consumidor cualificado», con la decisión pendiente de si Thyrox sería dependencia de verificación).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Queda sustituido
     - Vigente desde la 1.2.0
   * - Relación Provider–Consumer
     - Relación de investigación: Thyrox se lee para comprender problemas, contratos, pruebas y limitaciones
   * - Instalación de Thyrox (``THYROX_ROOT``, ``install.sh``)
     - Ningún mecanismo de ehangor necesita un clon, una ruta, un entorno ni la configuración de Thyrox
   * - Ejecutar sus gates con un contrato externo permanente
     - Un problema demostrado en ehangor se resuelve con un mecanismo propio, versionado y probado en ehangor (§14)
   * - Acceder a su repositorio para verificar ehangor
     - La verificación de ehangor usa su repositorio, sus dependencias declaradas, su configuración y sus pruebas
   * - Cambiar Thyrox para necesidades de ehangor (la raíz ``source/`` del §10)
     - La responsabilidad se resuelve dentro de ehangor; Thyrox no se modifica
   * - Depender de su coordinación, identidad o ejecución
     - Ni coordinación, ni sesiones, ni agentes: ehangor no construye una plataforma equivalente (§28 de la instrucción)

**Autoridades que contenían la interpretación** (búsqueda ``git grep -n -i -e provider -e consumer -e "dependencia de verificación" -e INTEGRATE -e thyrox -- docs/source`` sobre ``cf43cf5``, leída coincidencia por coincidencia; se descartaron las de otro significado, como el *consumer* del vocabulario del producto o ``JsChallengeProvider`` de yt-dlp):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Autoridad
     - Qué decía
     - Corrección
   * - Este análisis
     - Responsabilidad «posible proveedor»; §2 «De verificación: la única candidata»; §5 contratos y condiciones de adopción; §10 «cambio en el proveedor»
     - Responsabilidad sustituida; notas en §2, §5 y §10; §11 a §15
   * - :doc:`Matriz de aplicabilidad </knowledge-base/research/applicability-matrix>`
     - ``INTEGRATE`` = «consumo mediante una interfaz existente»; aprobaciones «Pendiente (decisión sobre Thyrox)» en 28, 31, 32, 39 y 41; condición «Thyrox como dependencia de verificación» en 28; «candidato más claro a ``INTEGRATE``» en 32
     - Vocabulario de la 1.2.0 y reclasificación con justificación
   * - :doc:`Inventario de referencias </knowledge-base/research/reference-inventory>`
     - Uso «posible proveedor de mecanismos de verificación»
     - Uso como referencia de conocimiento e implementación
   * - :ref:`Modelo de productos de trabajo, §6 <knowledge-base-methodology-work-product-model-6-contraste-con-las-fuentes-investigadas-111-64>`
     - «Sus mecanismos como dependencia (decisión pendiente)»
     - Fuera del alcance de este frente: cambio propuesto al integrador
   * - :doc:`Plan de continuidad </project-management/continuity-plan>`
     - Decisión 1 «¿Thyrox dependencia de verificación?» y condición de la recomendación
     - Ídem
   * - :doc:`Estrategia documental </engineering/documentation-strategy>`
     - «Posibles gates de Thyrox»; «``check_rst_toctree.py`` de Thyrox es el candidato si se decide consumirlo»
     - Ídem; el detector ya es propio (§14)
   * - :ref:`Trazabilidad, H-26 <requirements-traceability-6-solicitudes-de-cambio-y-hallazgos>`
     - «Configuración del consumidor», «sin cambiar el proveedor»
     - Ídem

Los registros históricos (informes de ``project-management/succession/`` y las obligaciones de la 1.1.0 y la 1.1.1 de la matriz de cumplimiento) **no se reescriben**: conservan la interpretación como procedencia.

**Referencias que siguen siendo necesarias solo para investigar:** Thyrox (este análisis), ``kaupamex-docs`` (:doc:`inventario </knowledge-base/research/kaupamex-inventory>`) y el código fuente de Sphinx (:doc:`análisis </knowledge-base/research/sphinx-analysis>`). Sphinx como **herramienta** instalada (grupo ``docs`` de ``pyproject.toml``) es otra cosa: es una dependencia de construcción declarada de ehangor, no una referencia (:ref:`investigación externa, §9 <knowledge-base-methodology-external-research-9-naturaleza-comun-de-las-referencias-120-19>`).

.. _knowledge-base-research-thyrox-analysis-12-disponibilidad-licencia-y-procedencia-120-23-y-24:

12. Disponibilidad, licencia y procedencia (1.2.0, §23 y §24)
-------------------------------------------------------------

**Disponibilidad de la referencia** (2026-11-27): ``git -C /tmp/thyrox fetch -q origin`` terminó con código 0, sin cambiar de rama (el clon sigue en ``develop``, con 0 cambios en el árbol de trabajo). ``origin/feature/provider-consolidation-recovery`` resuelve a ``5bc5c6b295c8b698eb036af748a14dfc45044807``, el mismo commit de la 1.1.1. Es suficiente para los 17 mecanismos del §13: los 17 existen en ese commit (búsqueda del §15). No se tomó la rama más reciente como evidencia de mayor calidad, y no se repitió el inventario general (§1 y §8).

**Licencia** (``git ls-tree -r --name-only 5bc5c6b``, 133 964 rutas):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Fuente de la licencia
     - Resultado
   * - Archivos ``LICENSE*``, ``LICENCE*`` o ``COPYING*``
     - 29 en todo el árbol; fuera de ``_references/`` solo ``src/packages/shell/vendor/ripgrep/COPYING`` (material de terceros). **Ninguno en la raíz**
   * - ``package.json`` de la raíz
     - ``"license": "UNLICENSED"``
   * - ``pyproject.toml`` de la raíz
     - Sin campo de licencia
   * - ``README.md``
     - Sin mención de licencia ni de *copyright*
   * - Cabeceras de ``src/verify/`` y ``src/paths/``
     - ``git grep -l -i -E "SPDX-License|Copyright"``: sin coincidencias

**Consecuencia en la 1.2.0 (antecedente; sustituida por la 1.3.0, §38, véase el §16):** no hay autorización para copiar implementaciones ni pruebas de Thyrox. Ningún mecanismo se clasifica ``PORT``. Se conserva el conocimiento conceptual (``ADOPT``, ``ADAPT``, ``REFERENCE``) y, donde hay una necesidad demostrada, se diseña una solución propia (§14), con la procedencia registrada según los diez pasos de la :ref:`investigación externa, §12 <knowledge-base-methodology-external-research-12-licencias-y-procedencia-120-23>`.

.. _knowledge-base-research-thyrox-analysis-13-evaluacion-de-los-mecanismos-prioritarios-120-25-y-26:

13. Evaluación de los mecanismos prioritarios (1.2.0, §25 y §26)
----------------------------------------------------------------

Población: los 17 mecanismos del §25 de la instrucción, en ``5bc5c6b``. Fuentes: docstrings y código leídos en la 1.1.0 y la 1.1.1 (§3 y §9), más la lectura en la 1.2.0 de ``check_rst_toctree.py`` completo, de los docstrings y ``main`` de ``check_unbounded_pipe.py`` y ``check_reference_root_resolution.py``, y de las opciones de ``argparse`` y los ``import`` de los 17. Las líneas son las del commit de la rama. «Evidencia en ehangor» se midió sobre ``2bbb041`` salvo donde se indica; donde no se midió, se dice.

**Criterios 1 a 8: problema, evidencia, responsabilidad, implementación, contrato, entradas, salidas y dependencias.**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Mecanismo
     - Problema que resuelve
     - Evidencia de que existe en ehangor
     - Responsabilidad
     - Implementación
     - Contrato
     - Entradas
     - Salidas
     - Dependencias
   * - ``check_rst_sintaxis.py`` (411)
     - Defectos RST que un filtro de mensajes escrito a mano ocultaba (dio OK con cuatro defectos sembrados)
     - No hay RST: ``find docs/source -name '*.rst'`` = 0. La lección ya se aplicó: el filtro de terceros de ``conf.py`` es por ruta, no por mensaje
     - Sintaxis con el motor real de Sphinx y las extensiones de ``conf.py``
     - Carga Sphinx y ``conf.py`` (``importlib``, ``subprocess``, ``tempfile``)
     - ``--strict``, ``--quiet``, ``--nuevos``; salidas 0 y 2
     - Raíz del consumidor + ``source/``
     - Mensajes de Sphinx clasificados
     - Sphinx, ``paths.reach``, ``conf.py``
   * - ``check_rst_referencias.py`` (218)
     - ``:ref:`` y ``:doc:`` sin destino
     - No hay RST. En Markdown, los enlaces y anclas ya los comprueba ``check_requirements_model.py``
     - Referencias cruzadas RST
     - Expresiones regulares y una réplica de ``docname_join``
     - ``--strict``, ``--quiet``; 0, 1, 2
     - ``source/**.rst``
     - Referencias sin destino
     - ``paths.reach``
   * - ``check_rst_toctree.py`` (180)
     - Entradas de ``toctree`` rotas y documentos huérfanos que un ``:doc:`` no ve
     - **Necesidad registrada:** condición 2 del :ref:`§5 de la estrategia documental <engineering-documentation-strategy-5-condiciones-para-migrar-y-para-retirar-originales>` para convertir a RST. ``conf.py`` aparta los avisos de ``knowledge-base/references/`` antes de ``-W`` (lo dice su docstring), así que un huérfano allí no haría fallar la construcción. **Defecto actual:** ninguno; el detector propio mide 0 entradas rotas y 0 huérfanos, 220 de 220 documentos alcanzables
     - Navegación
     - Recorrido desde ``index.rst`` con expresiones regulares; expande ``:glob:``; salta directivas literales
     - Informe con salida 0; ``--strict``: 1; sin salida 2 (si falta ``index.rst``, ``SystemExit`` con mensaje, código 1)
     - Raíz posicional o ``consumer_root()/source``
     - Líneas ``ROTA`` y ``HUERFANO`` y alcance medido
     - ``paths.reach`` (solo para la raíz por omisión)
   * - ``check_rst_convenciones.py`` (295)
     - ``:autor:`` con el nombre de un agente; tablas simples en lugar de ``list-table``
     - No hay RST; la regla de autoría de ehangor es otra (roles, no productos: :doc:`vocabulario </architecture/design-vocabulary>`)
     - Convenciones de la referencia
     - Expresiones regulares y git
     - ``--strict``, ``--nuevos``
     - ``source/**.rst``
     - Incumplimientos
     - ``paths.reach``, git
   * - ``check_veredicto_de_gate.py`` (163)
     - El idioma de shell ``${VAR:-0}`` convierte un rechazo (2) en 0
     - Población de shell: 3 archivos (``git ls-files -- '*.sh' 'scripts/hooks/*'``); ``git grep -n -E ':-0\}' -- '*.sh' 'scripts/hooks/*' scripts``: código 1, sin coincidencias
     - Contrato de veredictos en guiones
     - Expresiones regulares sobre guiones
     - ``--strict``, ``--root``, ``--baseline``, ``--write-baseline``, ``--quiet``; 0, 1 y 2
     - Raíces de guiones
     - Sitios que enmascaran
     - Ninguna
   * - ``check_githooks_activos.py`` (141)
     - Hooks no activos (``core.hooksPath`` sin fijar o no ejecutables)
     - ehangor instala sus hooks en ``.git/hooks`` con ``git_hooks.py install`` y los comprueba con ``git_hooks.py check``
     - Hooks efectivos
     - git y sistema de archivos
     - ``--provider``, ``--strict``, ``--quiet``
     - Clones declarados
     - Hooks inactivos
     - ``paths.reach``, git
   * - ``check_evidence_tracked.py`` (186)
     - Evidencia citada que no existe o no está versionada
     - Los enlaces se comprueban en disco (incluye archivos sin versionar); que estén versionados lo detecta el clon limpio al publicar. No se buscó un caso histórico
     - Preservación de evidencia
     - git y expresiones regulares
     - ``--strict``, ``--write-baseline``, ``--quiet``
     - Raíces de evidencia
     - Citas sin evidencia versionada
     - git
   * - ``check_generator_determinism.py`` (177)
     - Generadores de eventos que toman el instante del reloj
     - Las secciones generadas se comparan con las versionadas; un generador no determinista fallaría esa comparación. No se midió
     - Determinismo
     - AST
     - ``--strict``
     - Generadores de eventos
     - Llamadas al reloj
     - ``paths.reach``
   * - ``check_unbounded_pipe.py`` (438)
     - Bajo ``set -o pipefail``, un escritor sin fin seguido de un consumidor que corta sale 141 e invierte el veredicto
     - Población de shell: 3 archivos. ``pipefail``: código 1, sin coincidencias; escritores sin fin (``yes``, ``tail -f``, ``journalctl``): código 1, sin coincidencias
     - Patrones de ejecución problemáticos
     - Análisis léxico de tuberías
     - ``--root``, ``--baseline``, ``--write-baseline``, ``--quiet``; 0, 1 y 2 (raíz inexistente o sin guiones)
     - Guiones ``.sh``, ``.bash``
     - Sitios y alcance medido
     - Ninguna
   * - ``check_identifier_language.py`` (791)
     - Identificadores que no están en inglés o comentarios que no están en español
     - Convención de ehangor (identificadores en inglés, docstrings en español); Ruff comprueba el estilo de los nombres, no su idioma. No se midió ningún incumplimiento
     - Nomenclatura
     - AST y léxico, con línea base
     - ``paths``, ``--write-baseline``; salida 2
     - Raíces del consumidor
     - Identificadores fuera de idioma
     - ``paths.reach``, módulos de ``verify``
   * - ``check_absence_claim.py`` (257)
     - Comentarios TypeScript que afirman que un símbolo no existe
     - ehangor es Python; sus afirmaciones de ausencia están en documentos (:ref:`procedimiento <knowledge-base-methodology-external-research-5-afirmaciones-de-ausencia>`)
     - Cualificación de ausencias
     - Expresiones regulares contra los ``export``
     - ``files``, ``--root``, ``--quiet``, ``--strict``; 0, 1 y 2
     - Código TypeScript
     - ``UPHELD``, ``FALSE``, ``UNDECIDABLE``
     - Ninguna
   * - ``check_declared_state_drift.py`` (138)
     - Estados declarados que pueden haber caducado (hallazgos ``documentado`` en iniciativas terminales)
     - La matriz de cumplimiento deriva el estado del ámbito de sus obligaciones, con pruebas
     - Deriva de estado
     - Expresiones regulares y git
     - ``--root``; 0, 1 y 2
     - ``source/gestion/pm/*/iniciativas/*``
     - **Candidatos**, no defectos
     - git
   * - ``check_premise_drift.py`` (162)
     - Cambios de veredicto de las premisas de las fichas de tarea
     - ehangor no tiene fichas de tarea con premisas
     - Deriva de premisas
     - Diferencia contra una línea base escrita a propósito
     - ``--tasks-dir``, ``--baseline``, ``--strict``, ``--write-baseline``, ``--quiet``
     - Fichas de tarea
     - Premisas que cambiaron
     - ``lib.jsonl``, detector de premisas
   * - ``commit_message.py`` (196)
     - Ancho del cuerpo medido en bytes en lugar de puntos de código
     - ``check_commit_message.py`` mide con ``len()`` de ``str``
     - Convenciones Git
     - Biblioteca estándar (``unicodedata``)
     - Función y CLI
     - Mensaje
     - Incumplimientos
     - Ninguna
   * - ``commit_identity.py`` (396)
     - La identidad que git usaría no es la declarada; remolques prohibidos
     - **Brecha sin defecto observado:** la identidad se fija por variables de entorno en cada commit y nada la verifica; ``check_commit_message.py`` tampoco comprueba remolques. En la historia (``cf43cf5``, 31 commits): un único par autor/committer, el declarado, y 0 remolques
     - Identidad Git
     - ``git var GIT_AUTHOR_IDENT`` contra lo declarado; en la rama, cada commit nuevo de un *push*
     - ``--repo``, ``message_file``, ``remote``; salida 2 si el rango no se resuelve
     - Repositorio, mensaje, rango
     - Discrepancias
     - ``paths.reach``, git
   * - ``check_reference_root_resolution.py`` (159)
     - Rutas a los *addons* de Odoo compuestas a mano contra una sola raíz o con la lista de raíces duplicada
     - ehangor no tiene *addons* de Odoo ni un módulo ``reference_roots``
     - Resolución de raíces de una referencia de Kaupamex
     - AST y expresiones regulares
     - Raíces posicionales, ``--strict``, ``--quiet``; 0 y 1. **Sin salida 2:** una raíz inexistente se salta y el resultado es 0
     - Raíces de ``kaupamex-api`` y ``kaupamex-docs`` (``KAUPAMEX_ROOT``)
     - Incumplidores y alcance
     - Ninguna de Python; rutas de Kaupamex
   * - ``check_test_home_isolation.py`` (83)
     - Suites que exportan claves globales de directorios sin aislarlas
     - ``tests/real_environment_guard.py`` y su prueba impiden que las pruebas toquen el entorno real
     - Aislamiento de pruebas
     - Expresiones regulares sobre suites
     - ``--repo``, ``paths``
     - Suites
     - Exportaciones sin aislar
     - git

**Criterios 9 a 16: pruebas, limitaciones, equivalente propio, diferencias, costo, riesgos, clasificación y condiciones.** El costo es una estimación cualitativa a partir del tamaño y de las dependencias, no una medida.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Mecanismo
     - Pruebas (resultado medido)
     - Limitaciones
     - Equivalente propio
     - Diferencias
     - Costo de adaptación
     - Riesgos
     - Clasificación
     - Condiciones de incorporación
   * - ``check_rst_sintaxis.py``
     - Por contenido en ``tests/verify/test_rst_gate_*.py``; no ejecutadas
     - Raíz ``source/`` fija (§10); solo RST
     - ``sphinx-build -E -W`` (gate ``docs``)
     - ehangor hace fallar la construcción con cualquier aviso propio; no hay filtro por mensaje
     - Alto e innecesario
     - Duplicar la construcción
     - ``PRESERVE``
     - Ninguna: al entrar RST, la misma construcción lo valida
   * - ``check_rst_referencias.py``
     - ``tests/verify/test_consumer_root_gates.py``; no ejecutadas
     - Raíz ``source/``; réplica de la resolución de Sphinx, que puede divergir
     - ``check_requirements_model.py`` (Markdown) y ``-W``
     - ehangor usa anclas de GitHub, no etiquetas
     - Medio
     - Divergir de Sphinx
     - ``DEFER``
     - Primer documento RST (piloto del §5 de la estrategia documental) y lector RST del verificador propio; diseño propio
   * - ``check_rst_toctree.py``
     - 19 / 19 (1.1.0, 1.1.1 y 1.2.0, ejecutada como guion sobre una extracción)
     - Solo RST; salta las entradas con ``<`` (títulos explícitos sin comprobar); no respeta ``:orphan:``; completa con ``/index``, que Sphinx no hace; sin salida 2
     - Construcción con ``-W``, salvo el material de terceros
     - Ver §14
     - Bajo a medio
     - Divergencia semántica con Sphinx, mitigada (§14)
     - ``ADAPT`` (implementado)
     - Conectarlo a la orquestación de gates (pendiente del integrador)
   * - ``check_rst_convenciones.py``
     - Por contenido; no ejecutadas
     - Canon de autor de la referencia
     - Normativa propia de ehangor
     - Otra regla y otro formato
     - —
     - —
     - ``NOT_APPLICABLE``
     - —
   * - ``check_veredicto_de_gate.py``
     - Por contenido; no ejecutadas
     - Solo guiones de shell
     - ``run_checks.py`` lee ``returncode``; los hooks usan ``exec`` y ``|| exit $?``
     - La regla ya está en el :ref:`contrato de veredictos <quality-verification-model-2-contrato-de-veredictos>`
     - —
     - —
     - ``ADOPT`` (la regla); gate no aplicable
     - Si ehangor incorpora guiones que consuman códigos de salida, la regla se revisa en ellos; un gate solo con un caso medido
   * - ``check_githooks_activos.py``
     - ``test-githooks-activos.sh``; no ejecutada
     - Lista de clones de la referencia
     - ``git_hooks.py check`` y ``tests/test_git_hooks.py``
     - ``.git/hooks`` frente a ``core.hooksPath``
     - —
     - —
     - ``PRESERVE``
     - Reevaluar si ehangor pasa a ``core.hooksPath``
   * - ``check_evidence_tracked.py``
     - ``test-evidence-tracked.sh``; no ejecutada
     - Raíces de evidencia de la referencia
     - Enlaces en disco más clon limpio
     - Detecta al publicar, no al comprobar
     - Bajo (comparar enlaces con ``git ls-files``)
     - Falsos positivos con archivos nuevos aún sin añadir
     - ``DEFER``
     - Que la política de evidencia exija detectarlo antes de publicar; diseño propio
   * - ``check_generator_determinism.py``
     - ``test-generator-determinism.sh``; no ejecutada
     - Generadores de eventos con ``RUN_ID``
     - Comparación de secciones generadas
     - Mide el efecto, no la causa
     - —
     - —
     - ``PRESERVE``
     - —
   * - ``check_unbounded_pipe.py``
     - ``test_unbounded_pipe.py`` ejecutada como guion sobre una extracción: **59 correctas, 0 fallos**
     - Sus cegueras declaradas: escritor acotado pero grande, posición de la marca, consumidores que leen hasta el final, tuberías en variables o ``eval``
     - Política de stop-on-error del :ref:`modelo de verificación, §10 <quality-verification-model-10-controles-de-la-instruccion-111>`
     - ehangor no tiene población sobre la que medir
     - —
     - —
     - ``REFERENCE``
     - Si ehangor incorpora guiones con ``pipefail``, la regla se revisa en ellos
   * - ``check_identifier_language.py``
     - 25 / 25 en clon; 24 / 1 en extracción (§9)
     - Léxico y línea base propios de la referencia
     - Ruff (estilo de nombres) y revisión
     - No comprueba el idioma
     - Alto (791 líneas y léxico)
     - Falsos positivos con vocabulario técnico
     - ``DEFER``
     - Una norma propia que exija comprobar el idioma automáticamente y un caso medido
   * - ``check_absence_claim.py``
     - 16 / 19 (3 fallos del entorno, §4)
     - TypeScript
     - :ref:`Procedimiento de ausencia <knowledge-base-methodology-external-research-5-afirmaciones-de-ausencia>`
     - Afirmaciones en documentos, no en código
     - —
     - —
     - ``ADAPT`` (el concepto de veredicto indecidible, como «sin veredicto»)
     - —
   * - ``check_declared_state_drift.py``
     - 7 / 7 (§9)
     - Estructura de iniciativas de la referencia
     - Estado del ámbito derivado de sus obligaciones
     - ehangor deriva el estado en lugar de detectar su deriva
     - —
     - —
     - ``REFERENCE`` (la idea «candidato, no veredicto»)
     - —
   * - ``check_premise_drift.py``
     - ``test-premise-drift.sh``; no ejecutada
     - Fichas de tarea
     - Ninguno
     - —
     - —
     - —
     - ``REFERENCE``
     - —
   * - ``commit_message.py``
     - 15 / 15
     - —
     - ``check_commit_message.py`` y su prueba
     - Equivalentes en la medida
     - —
     - —
     - ``PRESERVE``
     - —
   * - ``commit_identity.py``
     - 15 / 15 (``test_commit_identity.py``); ``test_commit_identity_push.py`` no ejecutada
     - Parámetros ``THYROX_COMMIT_*``
     - No existe
     - —
     - Medio (consulta a ``git var`` en el hook)
     - Bloquear un *push* legítimo si la identidad declarada no está configurada
     - ``DEFER``
     - Que la normativa propia fije la identidad de los commits como norma y que el frente de herramientas la implemente en los hooks propios; diseño propio
   * - ``check_reference_root_resolution.py``
     - ``test_reference_root_resolution.py``: **no ejecutable** fuera del entorno de Thyrox (falla al recoger: ``KeyError: "raíz desconocida: 'docs'"`` de ``reach.root``)
     - Específico de Odoo; sin salida 2
     - La raíz documental llega por argumento (§14)
     - —
     - —
     - —
     - ``NOT_APPLICABLE``
     - —
   * - ``check_test_home_isolation.py``
     - 8 / 9 (1 fallo del entorno, §4)
     - Claves ``THYROX_*``
     - ``tests/real_environment_guard.py``
     - Equivalente en la regla
     - —
     - —
     - ``PRESERVE``
     - —

**Prácticas adoptadas:** la regla «un rechazo no es un 0» (``check_veredicto_de_gate.py``). **Adaptados:** el detector de navegación (``check_rst_toctree.py``, con implementación propia) y el veredicto indecidible (``check_absence_claim.py``, como concepto). **Trasladados:** ninguno (§12, en la 1.2.0). **Pruebas trasladadas:** ninguna; las del detector propio son nuevas (§14). Desde la 1.3.0 el traslado está autorizado; la reevaluación está en el §16.

.. _knowledge-base-research-thyrox-analysis-14-resolucion-propia-de-la-raiz-documental-y-de-la-navegacion-120-27-y-28:

14. Resolución propia de la raíz documental y de la navegación (1.2.0, §27 y §28)
---------------------------------------------------------------------------------

**Cómo lo resuelve Thyrox** (hecho, §10): ``reach.consumer_root()`` resuelve la raíz del consumidor y cada verificador documental le añade un ``source`` fijo. **Cómo lo resuelve ehangor:** el mecanismo recibe la raíz documental como argumento (``--root``), sin componerla ni leer variables de entorno. Hoy se invoca con ``--root docs/source``; con la raíz objetivo, con ``--root doc``. No se crea un adaptador para consumir Thyrox ni se incorpora ninguna ruta de Kaupamex.

**Mecanismo propio:** ``tools/documentation/check_toctree.py`` (commit ``2bbb041``), con pruebas en ``tests/tools/documentation/test_check_toctree.py``. Es el único mecanismo incorporado en la 1.2.0: la necesidad está demostrada por la condición 2 del §5 de la estrategia documental. **No está conectado a** ``run_checks.py``: la orquestación de gates la reorganiza otro frente, y su integración queda pendiente.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Thyrox (``check_rst_toctree.py``)
     - ehangor (``check_toctree.py``)
   * - Raíz
     - ``consumer_root()/source`` o argumento
     - ``--root``, obligatorio; documento raíz configurable (``--root-document``, por omisión ``index``)
   * - Sintaxis
     - RST
     - MyST (comillas invertidas, virgulillas, dos puntos; opciones en forma ``:clave:`` o YAML) y RST
   * - Semántica de una entrada
     - Completa con ``/index`` si no hay ``<entrada>.rst``
     - Nombre de documento de Sphinx, relativo al documento o a la raíz si empieza por ``/``; sin completar con ``/index``
   * - Títulos explícitos ``Título <destino>``
     - Se saltan sin comprobar
     - Se comprueba el destino
   * - ``self`` y direcciones externas
     - No tratados
     - No son documentos; no se comprueban
   * - ``:glob:``
     - Se expande
     - Se expande, sin incluir el propio documento; un patrón sin coincidencias es una entrada rota
   * - Huérfanos declarados (``:orphan:``, ``orphan: true``)
     - Ciego a ellos
     - Se informan aparte y no fallan
   * - Población
     - ``*.rst``
     - Sufijos configurables (por omisión ``.md`` y ``.rst``) menos los patrones de ``--exclude``
   * - Contrato
     - 0 en informe; 1 con ``--strict``; sin 2
     - 0 sin defectos; 1 con defectos; 2 si la raíz no existe, la población está vacía o falta el documento raíz
   * - Dependencias
     - ``paths.reach``, ``THYROX_ROOT``
     - Solo la biblioteca estándar

**Pruebas** (23, todas con ``tmp_path``): árbol navegable; entrada rota con su línea; huérfano; huérfanos declarados en MyST y en RST; ``:glob:`` que alcanza a sus documentos; ``:glob:`` sin coincidencias; ``*`` sin ``:glob:``; títulos explícitos; ``self`` y direcciones externas; sin completar con ``/index``; entradas absolutas, relativas y con sufijo; ``toctree`` dentro de un bloque literal de Markdown; bloques de dos puntos con opciones YAML; árbol RST bajo ``doc/``; bloques literales de RST; entradas de un documento huérfano; ``--exclude``; ``--suffix``; ``--root-document``; población vacía y sin documentos del sufijo (2); documento raíz ausente (2); raíz inexistente (2).

**Controles de anulación** (sobre ``2bbb041``, restaurado después; ninguna expectativa se cambió):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Anulación
     - Pruebas que fallaron
   * - No informar nunca de huérfanos
     - 4: huérfano, sin completar con ``/index``, entradas de un huérfano, ``--exclude``
   * - No informar nunca de entradas rotas
     - 7: entrada rota, ``:glob:`` sin coincidencias, ``*`` sin ``:glob:``, títulos explícitos, sin completar con ``/index``, árbol RST bajo ``doc/``, entradas de un huérfano
   * - Quitar el rechazo de la población vacía
     - 2: los dos casos de población vacía

Restaurado: 23 correctas.

**Ejecuciones reales** (orden ``uv run python tools/documentation/check_toctree.py --root <raíz>``):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Raíz
     - Resultado
     - Código
   * - ``docs/source/`` de ehangor (``2bbb041``)
     - 0 entradas rotas, 0 huérfanos, 0 huérfanos declarados; 220 de 220 documentos alcanzables
     - 0
   * - ``doc/`` de Sphinx (``035a07c``, extraída con ``git archive`` a un directorio temporal)
     - 0 entradas rotas, 0 huérfanos, 3 huérfanos declarados (``:orphan:``); 152 de 155 alcanzables
     - 0

La segunda ejecución contrasta la semántica con un árbol RST real con raíz ``doc/`` y sin ``source/``; es evidencia de que el detector lee ese árbol sin defectos falsos, no de que coincida con Sphinx en todos los casos.

**Independencia:** búsqueda ``git grep -n -i -e thyrox -e kaupamex -e /tmp/ -- tools tests/tools`` → código 0, 2 coincidencias, ambas en la nota de procedencia del docstring. El mecanismo no importa nada fuera de la biblioteca estándar.

**Cegueras declaradas:** no evalúa si el orden del índice tiene sentido; no detecta un documento alcanzable pero no enlazado desde ningún texto; no interpreta ``exclude_patterns`` de ``conf.py`` (se pasan con ``--exclude``); solo reconoce como literales las directivas ``code-block``, ``code``, ``sourcecode``, ``literalinclude`` y ``raw`` y los párrafos que terminan en ``::``.

15. Búsqueda de los mecanismos y límites de la 1.2.0
----------------------------------------------------

**Búsqueda de** ``check_unbounded_pipe.py`` **y** ``check_reference_root_resolution.py`` (no evaluados antes), en el commit ``5bc5c6b295c8b698eb036af748a14dfc45044807``, con git 2.43.0:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Paso
     - Población
     - Patrón
     - Resultado
     - Código
   * - Población de ``src/verify/``
     - ``git ls-tree -r --name-only <commit> -- src/verify``
     - —
     - 203 rutas
     - 0
   * - Existencia en la rama
     - ``git cat-file -e <commit>:<ruta>`` para ``src/verify/check_unbounded_pipe.py``, ``src/verify/check_reference_root_resolution.py``, ``tests/verify/test_unbounded_pipe.py`` y ``tests/verify/test_reference_root_resolution.py``
     - Ruta exacta
     - Los cuatro existen
     - 0 en los cuatro
   * - Existencia en ``develop@59dfd02``
     - Igual
     - Ruta exacta
     - Los cuatro existen: ya estaban en la población de la 1.1.0, inventariados solo por nombre
     - 0 en los cuatro
   * - Menciones fuera de ``_references/`` y ``_archived/``
     - ``git grep -l -F`` sobre el árbol del commit
     - ``check_unbounded_pipe``
     - 60 archivos, entre ellos ``bin/check_unbounded_pipe``, ``src/verify/registry.py`` y ``src/verify/check_unsized_writer_pipe.py`` (mecanismo hermano no evaluado)
     - 0
   * - Ídem
     - Ídem
     - ``check_reference_root_resolution``
     - 69 archivos, entre ellos ``bin/check_reference_root_resolution`` y ``src/verify/registry.py``
     - 0

Ninguno estaba ausente ni con otro nombre. Los 17 mecanismos del §25 existen en el commit con el nombre de la instrucción (``git ls-tree`` del commit filtrado por nombre exacto, excluidos ``_references/`` y ``_archived/``).

**Límites:**

- La licencia se comprobó por archivos, metadatos del paquete y cabeceras; no se consultó al titular. *(Resuelto en la 1.3.0, §38: el titular, el Responsable, autoriza copiar y trasladar;* ``PORT`` *se reconsidera con necesidad demostrada, §16.)*
- De los 17 mecanismos, solo ``check_rst_toctree.py`` se leyó completo en la 1.2.0; para los demás se usaron los docstrings, ``main``, las opciones y los ``import``.
- Tres suites se ejecutaron en la 1.2.0 (``test_unbounded_pipe.py``, ``test_check_rst_toctree.py`` y ``test_reference_root_resolution.py``, esta sin poder recogerse), con ``PYTHONPATH=src`` sobre una extracción con ``git archive``, en un entorno virtual temporal con solo ``pytest``; el clon no se modificó.
- El costo de adaptación es una estimación cualitativa, no una medida.

.. _knowledge-base-research-thyrox-analysis-16-disposicion-vigente-de-reutilizacion-130-38-39-y-45-a-47:

16. Disposición vigente de reutilización (1.3.0, §38, §39 y §45 a §47)
----------------------------------------------------------------------

**Disposición vigente.** Thyrox es del Responsable. Se autoriza investigar, copiar, trasladar, adaptar, ampliar e incorporar sus implementaciones, pruebas, *fixtures*, configuraciones, plantillas e historia, con la procedencia registrada (repositorio, commit, ruta y líneas). ``"license": "UNLICENSED"`` en ``package.json`` no es un impedimento (§38), y «solo lectura» significa no modificar el clon (§39). Siguen vigentes la independencia (§44: Thyrox no es Provider; lo incorporado funciona sin el clon) y el material de terceros que Thyrox contiene (por ejemplo, ``src/packages/shell/vendor/ripgrep/COPYING``), que conserva su licencia.

**Antecedentes que se conservan:** la consecuencia del §12 (1.2.0, commit ``0764648``), la obligación I121-85 de la 1.2.1 (§85: tratar Thyrox como ``UNLICENSED``, sin copiar código), registrada como cumplida en la :doc:`matriz de cumplimiento </project-management/compliance-matrix>`, y la nota del §5. Describen lo que rigió en su momento; no se reescriben.

**Clasificaciones revisadas por responsabilidad y necesidad (§46).** Población: los 17 mecanismos del §13 y las filas 28 a 43 y 61 a 62 de la :doc:`matriz de aplicabilidad </knowledge-base/research/applicability-matrix>`. Ninguna clasificación ``NOT_APPLICABLE`` ni ``REFERENCE`` tenía la licencia como razón: las dos ``NOT_APPLICABLE`` (``check_rst_convenciones.py``, ``check_reference_root_resolution.py``) se fundan en otra regla de autoría y en raíces de Odoo, y las tres ``REFERENCE`` (``check_unbounded_pipe.py``, ``check_declared_state_drift.py``, ``check_premise_drift.py``), en que ehangor no tiene la población que miden. La licencia solo determinaba **cómo** se incorporaba lo que sí se necesitaba:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Mecanismo
     - Clasificación
     - Qué cambia con la 1.3.0
   * - ``check_rst_toctree.py``
     - ``ADAPT`` (implementado)
     - Nada: el detector propio ``tools/documentation/check_toctree.py`` es suficiente y está probado (23 pruebas, tres controles de anulación), así que se conserva (§47). Su razón ya no es la licencia sino que su diseño cubre lo que el de Thyrox no cubre (§14: MyST, ``:orphan:``, títulos explícitos, salida 2)
   * - ``check_rst_referencias.py``
     - ``DEFER``
     - La condición deja de exigir «diseño propio»: cuando llegue el primer documento RST, se elige entre trasladar, adaptar o ampliar ``check_links.py`` (que ya lee ``:doc:`` y ``:ref:`` en RST) según necesidad y costo (§40)
   * - ``check_evidence_tracked.py``
     - ``DEFER``
     - Ídem: si la política de evidencia exige detectarlo antes de publicar, el traslado de su implementación y su prueba es admisible
   * - ``commit_identity.py``
     - ``DEFER``
     - Ídem: cuando la normativa fije la identidad como norma, su implementación (15 / 15 pruebas) puede trasladarse a los hooks propios sin ``paths.reach``
   * - ``check_identifier_language.py``
     - ``DEFER``
     - Ídem; el costo (791 líneas y léxico) sigue siendo el motivo de posponerlo, no la licencia
   * - Resto
     - Sin cambio
     - Sus clasificaciones no dependían de la licencia

**Reutilización de pruebas e historia.** Las suites de Thyrox (``tests/verify/…``) y su historia pueden aprovecharse como pruebas o *fixtures* de un mecanismo propio equivalente cuando aporten un caso que las pruebas propias no cubren (§37, §43 y §47); no se trasladan en bloque para aumentar la cuenta de mecanismos trasladados (§47).

.. _knowledge-base-research-thyrox-analysis-17-evaluacion-diferencial-de-los-mecanismos-de-desarrollo-y-gestion:

17. Evaluación diferencial de los mecanismos de desarrollo y gestión
--------------------------------------------------------------------

**Procedencia:** instrucción 1.4.3, §44 a §51, con los §35 a §42 como marco, 2026-11-30. **Población:** los 14 mecanismos del §46 y los tres opcionales (``model_coordinator``, ``resource_admission``, ``headless-pool``), localizados por contenido en ``5bc5c6b`` (rama ``feature/provider-consolidation-recovery``), no por coincidencia de nombre. Los §1 a §16 evaluaron gates de ``src/verify/``; ninguno de estos 17 mecanismos se había evaluado (solo ``check_claimed_paths``, ``check_execute_now`` y ``check_integration_scope``, en el §9, los rozan). **Método:** docstring o cabecera de cada realización y su lista de ``import``; lectura completa de ``src/workbench/manifest.py`` y de ``checkWorkbench``; diez suites ejecutadas sobre una extracción con ``git archive``; censo del workbench sobre los objetos Git. Los hallazgos operativos, con los órdenes que los reproducen, están en ``.agents/workspace/thyrox-evaluation/findings/``; este apartado es la autoridad consolidada y aquellos no la duplican. Ningún mecanismo de los 17 está cualificado: «Ejecutado» significa que sus pruebas pasaron en una extracción, no que su contrato se haya evaluado contra ehangor.

17.1 Referencias y autorización
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Ubicación
     - Estado comprobado el 2026-11-30
   * - ``/tmp/thyrox``
     - ``origin`` ``https://github.com/NestorMonroy/thyrox``; rama ``develop`` en ``59dfd02``, superficial, 0 cambios, ``git fsck --connectivity-only`` código 0. Contiene la rama remota ``feature/provider-consolidation-recovery`` en ``5bc5c6b`` con su historia hasta el injerto (9 892 commits): **el inventario la registraba «sin clon»**, pero se lee con ``git show`` y ``git archive`` (corregido en el :doc:`inventario de referencias </knowledge-base/research/reference-inventory>` en la 1.4.3, actividad ``cross-authority-reconciliation``). ``git ls-remote``: ``develop``, la rama de recuperación y ``main`` (``9dbaba5``) sin cambios
   * - ``/tmp/thyrox-dev``
     - Sin Git. Los 7 069 blobs de ``59dfd02:{src,tests}`` están con hash idéntico; 0 ausentes, 0 distintos; solo sobran 7 ``__pycache__``. La procedencia «por fechas, inferencia» del inventario pasa a **comprobada por contenido** (corregida en el inventario en la 1.4.3; recomprobada el 2026-11-30 por la actividad ``cross-authority-reconciliation`` con el mismo resultado)
   * - ``/tmp/thyrox-pcr``
     - Sin Git. Los 7 781 blobs de ``5bc5c6b:{src,tests}``, idénticos; 22 ``__pycache__`` de más. Ni esta copia ni la anterior contienen ``.claude/``: **el workbench solo es accesible por los objetos de** ``/tmp/thyrox``

**Autorización por elemento (§50).** Lo comprobado y lo declarado se separan:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Procedencia
     - Autorización aplicable
   * - Código y pruebas propios de los mecanismos (``src/workbench``, ``src/session``, ``src/task``, ``src/agents``, ``tests/``)
     - Commit ``5bc5c6b`` con autor «Nestor Monroy», la identidad que el contexto común de ehangor fija para el Responsable, en un repositorio de la cuenta ``NestorMonroy``. Es evidencia de autoría de commits y de titularidad de la cuenta, **no de que todo el contenido sea propio**
     - Declarada: el Responsable autoriza copiar y adaptar (1.3.0, §38; §16). Sin ``LICENSE`` en la raíz; ``"license": "UNLICENSED"`` (§12). En esta evaluación no se reutiliza código, así que la autorización no se ejerce
   * - ``src/packages/workbench/manifest.ts`` y ``src/packages/coordination/{claims,ledger}.ts``
     - Sus cabeceras los declaran portes del harness de ``kaupamex-docs``
     - Material declarado del Responsable (inventario de referencias). No se reutiliza código
   * - ``page_rank`` de ``src/task/closure_graph.py``
     - Su docstring lo declara «adaptación nativa de ``cytoscape.js``», leída en el *bundle* de un ejecutable de terceros guardado en ``_references/``
     - **Tercero; licencia no verificada.** No se reutiliza; la autorización del Responsable no cubre material de terceros (§16)
   * - ``src/peer_mailbox/inbox.py``
     - Su docstring lo declara «adaptación de ``ccnmt: packages/swarm/src/mailbox/index.ts``»
     - **Titular y licencia de** ``ccnmt`` **no identificados.** No se reutiliza código; la práctica adoptada (§17.3) es una regla de contexto, no una copia
   * - Las cinco claves del manifiesto del workbench (``manifest.py``, línea 45)
     - Concepto de contrato; la cabecera de ``manifest.ts`` lo deriva de los manifiestos de ``kaupamex-api: scripts/workbench/``
     - Se adapta el contrato, no el texto ni el código (§17.5); procedencia registrada aquí

17.2 Criterios 1 a 7: problema, contrato, evidencia, dependencias, restricciones, complejidad y cualificación
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Las rutas son de ``5bc5c6b``; «líneas» es el tamaño del archivo principal. La complejidad es una estimación cualitativa por tamaño y dependencias, no una medida.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Mecanismo
     - Problema que resuelve
     - Contrato efectivo
     - Evidencia (nivel)
     - Dependencias
     - Restricciones
     - Complejidad
     - Cualificación
   * - workbench
     - Que cada ejecución instrumentada sobreviva a la sesión dentro del repositorio, en lugar de archivos de trabajo en ``/tmp`` o ``/dev/shm`` (docstrings de ``src/workbench/manifest.py`` y ``src/lib/workbench.sh``)
     - Run ``<slug>-<ISO básico>`` bajo ``.claude/workbench/``; ``manifest.jsonl`` con registros etiquetados ``declaration``, ``launch`` y ``settle``, el posterior gana; cinco claves obligatorias ``question``, ``instrument``, ``metric``, ``blind_to``, ``destination`` (``manifest.py``:45); el andamiaje crea ``tests/``, ``outputs/``, ``probes/`` y un manifiesto vacío, **no conforme hasta declarar** (``manifest.py``:286); ``checkWorkbench`` (``manifest.ts``:299) lista claves ausentes, sufijo ISO, instrumento inexistente y piezas de la forma; informe 0, ``--strict`` 1
     - Inspeccionado; Ejecutado: ``test_manifest.py`` 37 / 0 y ``test_manifest_jsonl.py`` 37 / 0; censo del §17.5
     - Gobernador de rutas ``paths`` (``.env`` del árbol); Bun y el CLI de Thyrox para el gate; ``pre-commit``
     - Gate **prospectivo**: solo mide un ``manifest.jsonl`` añadido en el commit (``.githooks/pre-commit``:263–270); identidad temporal, contraria al §27; nombre histórico excluido (§22, §47)
     - Media: 767 líneas de Python, gemelo TS, gate y hook
     - No cualificado: 342 de 933 runs (36,7 %) cumplen sus cinco claves
   * - ``agent_store``
     - Roster de sesiones de agente vivas en el contenedor e historial de hallazgos entre sesiones para KNN
     - Un SQLite por repositorio con ``agent_sessions`` y ``findings_history``; se declara **índice reconstruible, no fuente de verdad** (DEC-07 del docstring)
     - Inspeccionado (docstring); pruebas no ejecutadas
     - SQLite; ``paths``, ``corpus``, ``measurement``, ``task``
     - El binario está versionado (``agent-results/agent_store.sqlite3``, 15 892 480 B), contra su propio DEC-07
     - Alta: 4 751 líneas
     - No cualificado
   * - ``execution-records``
     - Una fila por ejecución gestionada que el finalizador y el barrido de recuperación pueden escribir sin borrarse lo medido
     - ``executionId``, ``reference`` (``task:…`` o ``work:…``) y ``kind`` obligatorios; *upsert* idempotente y no destructivo; la conexión la abre el llamador (``executionRecordStore.ts``)
     - Inspeccionado; pruebas TS no ejecutadas (sin Bun)
     - Bun, ``@thyrox/store`` (SQLite o Postgres), primitiva de ejecución en contenedor
     - Atado al runtime de ejecución de Thyrox
     - Media: 162 líneas más SQL y migraciones
     - No cualificado
   * - ``task_source``
     - Tres lectores divergentes de fichas de tarea, uno con descarte silencioso
     - Lector único; la fuente es un directorio, un flujo o un iterable; una ficha ilegible o sin ``id`` se avisa en ``stderr`` y se omite
     - Ejecutado: ``test_task_source_store.py`` 14 / 0
     - ``paths``
     - Población de fichas de tarea JSON de la referencia
     - Baja: 334 líneas
     - No cualificado
   * - ``task_ids``
     - El ``#NNN`` de la lista de tareas del cliente se reinicia por sesión (el docstring declara 332 colisiones de 337)
     - ``TASK-<CAPA>-NNNN``; llave natural ``(session_id, task_id)``; acuñar es aditivo, sin renumerar ni reutilizar; mapa versionado
     - Ejecutado: ``test_task_ids.py``, 92 aserciones, 1 fallo («el directorio se crea»), causa no investigada
     - Store SQLite, ``paths``, ``task``
     - Capas propias de la referencia
     - Alta: 1 400 líneas
     - No cualificado
   * - ``local_plan``
     - El plan de un lote lo escribía el orquestador; aquí lo propone un modelo local
     - Filas extraídas de la respuesta y validadas por el mismo validador que las consume, con la procedencia del modelo; falla cerrado. «El modelo propone; los validadores deterministas deciden»
     - Ejecutado: ``test_local_plan.py`` 26 correctas
     - ``headless-pool``, catálogo de modelos locales, ``plan.jsonl``
     - Requiere modelos locales en el desarrollo
     - Media: 658 líneas
     - No cualificado
   * - ``implementation_order``
     - El KNN sobre el texto de las tareas no distingue dependencias reales (el docstring declara 1 de 5 vecinas)
     - Tarjan → Kahn → conteo de desbloqueo → KNN → **verificación de la premisa antes de despachar**
     - Inspeccionado; ``test-implementation-order.sh`` no ejecutada
     - Tablero, ``vecinos_de_tarea.py``, ``verificar_premisa.py``
     - Tablero de tareas de la referencia
     - Media: 544 líneas más dependencias
     - No cualificado
   * - ``closure_graph``
     - Cada hallazgo abierto registra un sucesor y cerrar uno destapa otros: hay que elegir qué cerrar primero
     - Grafo de hallazgos; PageRank para el desbloqueo y Kruskal para frentes independientes; descarta Floyd–Warshall por coste
     - Inspeccionado; no ejecutado
     - ``paths``; hallazgos RST de la referencia
     - ``page_rank`` de procedencia de terceros con licencia no verificada (§17.1)
     - Media: 674 líneas
     - No cualificado
   * - ``continuation_frontier``
     - Un cursor ``next_item`` ejecutaba de uno en uno un lote de ítems independientes
     - Conjunto de ítems sin asentar con dependencias aceptadas, que no corren, sin credencial expuesta y sin conflicto (``runnable_items``, línea 109); estados desde ``continuation.jsonl``; funciones puras
     - Ejecutado: ``test_continuation_frontier.py`` 26 / 0
     - Ninguna
     - Plan y registro del lote
     - Baja: 135 líneas
     - No cualificado
   * - ``node_next_task``
     - N nodos ociosos toman trabajo sin planificador central
     - Frontera más carril del nodo más reservas de otros nodos, con caducidad por vivacidad (``expired_owners``, ``next_for_node``, líneas 62 a 106)
     - Ejecutado: ``test_node_next_task.py`` 31 / 0
     - Ledger de claims, grafo de tareas
     - Varios nodos autónomos
     - Baja a media: 232 líneas
     - No cualificado
   * - ``task_continuation``
     - Consumir el plan declarado como DAG eligiendo la transición siguiente, sin crear trabajo
     - Frontera → GNU Parallel → una unidad en contenedor por ítem → verificación determinista en otra unidad → transición; integración serializada por candado; candidato elegido por muestreo de Thompson
     - Inspeccionado; no ejecutado
     - Podman, GNU Parallel, ``learning``, ``roster``, ``verify``
     - Es un runtime de agentes (§35)
     - Muy alta: 1 849 líneas
     - No cualificado
   * - claims
     - Dos trabajadores editan las mismas rutas; el ``diff`` solo ve lo que ya divergió
     - Ledger JSONL versionado ``claim``, ``release``, ``transfer``; solape por contención de prefijo (``findOverlaps``, ``claims.ts``:174); ``fileOverlapGate`` por ``git diff`` antes de integrar (``claims.ts``:205); se escribe sin el harness
     - Ejecutado: ``test_claim_fold.py`` 20 / 0; ledger plegado: 60 reservas activas al 2026-11-25, la más reciente del 2026-11-17
     - git; el harness para leer
     - Depende de que cada dueño libere: dos liberaciones las hizo un tercero, una «reserva sin release»
     - Media: 470 líneas TS más paridad Python
     - No cualificado
   * - mailbox
     - N agentes necesitan un medio durable para hablarse
     - Un archivo por destinatario, solo se añade; acuse durable e idempotente; deduplicación por ``request_id``; ``authority="none"`` es constante del escritor y el lector rechaza cualquier otra (``envelope.py``:30); sobre con frontera aleatoria
     - Ejecutado: ``tests/peer_mailbox`` 55 correctas
     - ``paths``
     - Procedencia ``ccnmt`` no identificada (§17.1)
     - Media: 789 líneas
     - No cualificado
   * - ``pool_integrate``
     - Integrar en el árbol principal los parches de N ítems aislados en *worktrees*
     - Aplica en orden solo los ``verificado``; clasifica ``conflicto``, ``no-aplica``, ``ya-aplicado``, ``sin-cerrar``, ``incoherente``; no hace commit; salidas 0, 1 y 2
     - Inspeccionado (cabecera); no ejecutado
     - Salida de ``headless-pool``, git
     - Formato de salida del pool
     - Baja: 101 líneas
     - No cualificado
   * - ``model_coordinator``
     - Ciclo de vida de un coordinador de modelos único por anfitrión
     - ``start``, ``status`` (responde su protocolo), ``stop`` (rehúsa con 4 si hay trabajos vivos), ``run``
     - Inspeccionado
     - Daemon de Thyrox, ``thyrox-bg``, socket
     - Infraestructura de ejecución propia
     - Alta, con el daemon
     - No cualificado
   * - ``resource_admission``
     - Carrera de comprobar y usar al admitir trabajo por RAM, VRAM o disco
     - Comprobar y reservar en un solo paso bajo el candado del registro; la reserva va por el pid del dueño y caduca cuando muere; métrica y cegueras declaradas
     - Inspeccionado; ``test_resource_admission.py`` no se recogió (falta ``.env.example`` en la extracción)
     - ``/proc``, cgroups, ``gpu_monitor``, ``cache``
     - Linux; anfitrión de desarrollo
     - Media: 667 líneas
     - No cualificado
   * - ``headless-pool``
     - N ítems independientes que exigen juicio, sin el contexto del orquestador ni su límite de subagentes
     - Una conversación ``thyrox -p`` por ítem repartida con GNU Parallel; salida en disco por ítem; aislamiento opcional por *worktree*; política de modelo del consumidor
     - Inspeccionado; 35 suites no ejecutadas
     - Cliente de Thyrox, GNU Parallel, credenciales, Podman opcional
     - Específico de un cliente y un runtime (§34, §35)
     - Muy alta: 1 703 líneas de shell
     - No cualificado

17.3 Criterios 8 a 12: cobertura, necesidad, aplicabilidad, disposición y condiciones
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La cobertura se comparó por responsabilidad con la :doc:`coordinación de agentes </project-management/agent-coordination>`, el :doc:`registro de ejecuciones </project-management/execution-register>`, el :doc:`plan de continuidad </project-management/continuity-plan>`, la :doc:`matriz de cumplimiento </project-management/compliance-matrix>`, ``tools/``, ``.githooks/`` y ``.agents/`` sobre ``b76c634``. Disposiciones del §49.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Mecanismo
     - Cobertura existente en ehangor
     - Necesidad real
     - Aplicabilidad
     - Disposición
     - Condiciones de reutilización
   * - workbench
     - ``.agents/workspace/`` por actividad (``.agents/README.md``; §23 a §32 de la instrucción); :ref:`política de evidencia <quality-verification-model-9-politica-de-evidencia>`; aislamiento por *worktree* (:ref:`coordinación, §6 <project-management-agent-coordination-6-aislamiento>`). **No hay** contrato de manifiesto ni validador, aunque ``.agents/README.md`` ya remite a «las autoridades de destino que declara cada ``manifest.json``»
     - Real: continuidad y recuperación (§23); la falta de un contrato de manifiesto es una insuficiencia concreta
     - Parcial: el contrato declarativo sí; la identidad temporal, el versionado de salidas, los gemelos y el gate prospectivo no
     - ``ADAPT_ARTIFACT``
     - Sin nombre ni código; se adapta el conjunto de claves (§17.5) con su procedencia
   * - ``agent_store``
     - Hallazgos en texto versionado (``findings/``, ``doc/``); Git como memoria (§36). La coordinación excluye «una base de datos de agentes» (:doc:`coordinación </project-management/agent-coordination>`, §7)
     - Ninguna demostrada
     - No
     - ``NOT_APPLICABLE``
     - Reconsiderar solo ante un caso medido en que la búsqueda en texto no baste
   * - ``execution-records``
     - Registro de ejecuciones (``RUN-<versión>``, campos del §2) y ``run_checks.py --record`` (``commit``, ``worktree_clean``); las actividades se identifican por rama ``ws/<actividad>`` y su espacio de trabajo
     - Cubierta a la granularidad de ehangor (ejecución de instrucción y actividad)
     - No: la granularidad de Thyrox es la ejecución de un ítem en contenedor
     - ``REUSE_EXISTING``
     - Si se necesitara identificar varias ejecuciones de una actividad, se registran en su manifiesto (§17.5), no en una base de datos
   * - ``task_source``
     - ehangor no tiene fichas de tarea
     - Ninguna
     - No
     - ``NOT_APPLICABLE``
     - La conducta declarada ante un registro ilegible (avisar, nunca descartar en silencio) se exige al futuro lector de manifiestos (§17.5)
   * - ``task_ids``
     - Identificadores persistentes propios (obligaciones de la matriz, ``RUN-…``, ADR, UC; contexto común, §3); reserva por la coordinación (:ref:`§5 <project-management-agent-coordination-5-propiedad-de-las-autoridades>`); identidad semántica de los espacios (§27)
     - Cubierta
     - La regla sí; el mecanismo no
     - ``REUSE_EXISTING``
     - Hacer explícito que el identificador efímero de la lista de tareas del entorno no se cita en un artefacto durable (propuesta del §17.7)
   * - ``local_plan``
     - La planificación es del coordinador (:doc:`coordinación </project-management/agent-coordination>`, §3)
     - Ninguna: ehangor no planifica con modelos locales
     - No
     - ``NOT_APPLICABLE``
     - —
   * - ``implementation_order``
     - Cada asignación declara precedentes y condiciones de inicio; el coordinador las ordena (§3)
     - No demostrada: ninguna ejecución registrada documenta un orden que el coordinador no pudiera fijar (no se midió el número de dependencias)
     - Solo su etapa 5 (verificar la premisa antes de despachar), que se recoge como práctica de asignación (§17.7)
     - ``DEFER``
     - Un caso medido de dependencias no ordenables a mano
   * - ``closure_graph``
     - ehangor no tiene la regla «un hallazgo abierto genera un sucesor» ni esa recursión
     - Ninguna
     - No; además, procedencia de terceros sin licencia verificada
     - ``NOT_APPLICABLE``
     - —
   * - ``continuation_frontier``
     - Una actividad está disponible cuando sus dependencias indispensables están satisfechas; la concurrencia la decide la contención de archivos (coordinación, §3 y §7). La «frontera de continuación» del plan de continuidad es **otro** concepto: el estado al cerrar una ejecución
     - Cubierta
     - No
     - ``REUSE_EXISTING``
     - —
   * - ``node_next_task``
     - Coordinador central por decisión (coordinación, §2 y §7)
     - Ninguna
     - No
     - ``NOT_APPLICABLE``
     - —
   * - ``task_continuation``
     - Operaciones del entorno de ejecución, sin desarrollar otras (coordinación, §7); no se construye un Agent Runtime (§35)
     - Ninguna
     - No
     - ``NOT_APPLICABLE``
     - —
   * - claims
     - ``write_scope`` por asignación, tabla de propietarios de autoridades (§5), *worktree* y rama propios (§6), integración con ``git merge --no-ff --no-commit`` por la coordinación. La coordinación excluye «un sistema de reclamaciones» (§7)
     - Cubierta: la lección de la 1.2.1 (§5) muestra que el solape nace de la asignación, y un ledger no lo corrige
     - Solo la comprobación de solape por prefijo, como práctica de la coordinación (§17.7)
     - ``REUSE_EXISTING``
     - —
   * - mailbox
     - Mensajes por las operaciones del entorno (§7). **No hay** regla escrita de que el mensaje de un agente no concede autoridad
     - La regla sí (§42: no confiar en que el modelo la recuerde); la infraestructura no
     - La regla ``authority="none"`` como contexto común
     - ``ADOPT_PRACTICE``
     - Texto propuesto para el contexto común (§17.7); sin buzones ni ledger
   * - ``pool_integrate``
     - Integración por la coordinación (§5) con verificación antes de integrar (§8)
     - Cubierta
     - No
     - ``REUSE_EXISTING``
     - —
   * - ``model_coordinator``
     - —
     - Ninguna
     - No
     - ``NOT_APPLICABLE``
     - —
   * - ``resource_admission``
     - En el desarrollo, ninguna necesaria. En el producto, la admisión de recursos está **expresamente diferida** (:ref:`plan de continuidad, §15.2 <project-management-continuity-plan-15-2-frontera-de-continuacion>`) y analizada en :ref:`inferencia en dispositivo, §19 <knowledge-base-research-on-device-inference-analysis-19-differential-coverage-matrix>`
     - No en el desarrollo; posible en la arquitectura posterior del producto
     - Como conocimiento para el producto, no como mecanismo de desarrollo
     - ``DEFER``
     - Cuando la arquitectura aborde la admisión: el contrato «comprobar y reservar en un paso; reserva atada a la vida del dueño; métrica y cegueras» es insumo; el código no (Linux y anfitrión de desarrollo)
   * - ``headless-pool``
     - Operaciones del entorno (§7); sin integraciones de proveedor (§34)
     - Ninguna
     - No
     - ``NOT_APPLICABLE``
     - —

17.4 Conteo de disposiciones
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Disposición
     - Número
     - Mecanismos
   * - ``REUSE_EXISTING``
     - 5
     - ``execution-records``, ``task_ids``, ``continuation_frontier``, claims, ``pool_integrate``
   * - ``ADOPT_PRACTICE``
     - 1
     - mailbox
   * - ``ADAPT_ARTIFACT``
     - 1
     - workbench
   * - ``REUSE_CODE``
     - 0
     - —
   * - ``OWN_IMPLEMENTATION``
     - 0
     - — (el validador de manifiestos del §17.5 es una propuesta condicionada, no una disposición de un mecanismo)
   * - ``DEFER``
     - 2
     - ``implementation_order``, ``resource_admission``
   * - ``NOT_APPLICABLE``
     - 8
     - ``agent_store``, ``task_source``, ``local_plan``, ``closure_graph``, ``node_next_task``, ``task_continuation``, ``model_coordinator``, ``headless-pool``
   * - Total
     - 17
     - —

Ninguna disposición se funda en la licencia: las ``NOT_APPLICABLE`` se fundan en la falta de población o de necesidad y en las exclusiones vigentes de la coordinación (§7) y de la instrucción (§35); la procedencia de terceros solo refuerza dos (``closure_graph``, mailbox en cuanto a código).

.. _knowledge-base-research-thyrox-analysis-17-5-evaluacion-del-workbench-y-adaptacion-a-agents-workspace:

17.5 Evaluación del workbench y adaptación a ``.agents/workspace/``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Población medida** (``git ls-tree -r -l <revisión> -- .claude/workbench``; la conformidad replica solo dos criterios de ``checkWorkbench``, las cinco claves no vacías tras fundir los registros, y es evaluación del investigador, no ejecución del gate):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Métrica
     - ``59dfd02`` (2026-10-03)
     - ``5bc5c6b`` (2026-11-25)
   * - Runs
     - 676
     - 933
   * - Archivos
     - 34 951
     - 59 793
   * - Bytes versionados
     - 926 495 820
     - 1 184 284 395
   * - Runs sin ``manifest.jsonl``
     - 395
     - 459 (49,2 %)
   * - Manifiestos con las cinco claves
     - 170 de 281
     - 342 de 474
   * - Manifiestos sin ningún registro
     - 64
     - 85
   * - Runs con ``README.md`` / ``RECORD.md`` / ``DIRECTIVE.md``
     - 490 / 0 / 0
     - 699 / 87 / 3
   * - Runs con ``probes/`` / ``outputs/``
     - 207 / 370
     - 300 / 538

En ``5bc5c6b``, ``outputs/`` ocupa el 41,1 % de los bytes y 107 archivos de más de 1 MB el 40,0 %; el run mayor (``tsc-zero-loop``, sin sufijo ISO) tiene 12 602 archivos y 388 MB. De los 85 runs citados desde ``src``, ``.claude/rules``, ``.githooks``, ``tests`` y ``bin``, 78 existen y 7 no (no se investigó si apuntan a otro repositorio). No se encontró un mecanismo de retiro de runs (búsqueda ``retir|archiv|prune|purg|caduc|dispos`` junto a ``workbench|run`` en ``src/workbench``, ``src/lib/workbench.sh``, ``src/session/job_runs.py`` y ``.claude/rules``); ``run_id_date`` declara que un directorio sin sufijo «no se renombra, porque un renombre rompe las citas».

**Por qué el contrato no se cumple** (Inspeccionado): ``.githooks/pre-commit``:263–270 ejecuta ``--workbench-check --strict`` solo para un ``manifest.jsonl`` con ``--diff-filter=A`` y declara el gate «prospectivo: un banco que ya existía no se mide al tocarlo». Un run sin manifiesto nunca lo dispara. Es el defecto que el §42 de la instrucción prohíbe: un verificador cuya población la define la presencia del archivo que debería exigir.

**Responsabilidades del §47:**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Responsabilidad
     - Thyrox (comportamiento comprobado)
     - Cobertura en ehangor
     - Adaptación a ``.agents/workspace/``
     - Fundamento
   * - Creación de espacios
     - ``scaffold_workbench`` crea ``<slug>-<ISO>`` con ``tests/``, ``outputs/``, ``probes/``, manifiesto vacío y plantilla de ``README.md``
     - La coordinación crea la carpeta de la actividad con identidad semántica (§27)
     - **Se adapta** la regla «recién creado no es conforme hasta declarar»; **no** el sufijo temporal ni los subdirectorios fijos
     - §27 (identidad por actividad) y §24 (sin directorios vacíos); pocos espacios: no hace falta una herramienta de andamiaje
   * - Contratos comunes
     - Cinco claves ``question``, ``instrument``, ``metric``, ``blind_to``, ``destination``; tres formas (``corpus``, ``measurement``, ``transformation``)
     - Campos del §29 de la instrucción, sin esquema fijado
     - **Se adaptan** las cinco claves como campos del manifiesto (tabla siguiente); **no** las formas
     - Las claves cubren la pregunta, los medios, la métrica, las cegueras y la autoridad de destino, que el §29 pide; las formas no tienen consumidor en ehangor
   * - Asignaciones
     - El ``README.md`` pide «el encargo, verbatim, sin parafrasear» y «la premisa, si se corrigió al primer comando»; el rol ``workbench-instrumenter`` rehúsa si falta un insumo obligatorio; ``DIRECTIVE.md`` solo en 3 runs
     - Contrato de asignación (coordinación, §4); ``assignment.md`` opcional (``.agents/README.md``)
     - **Se adoptan** como prácticas: pregunta literal, corrección de premisa registrada, rehusar ante un insumo obligatorio ausente
     - Refuerzan el §4 sin artefacto nuevo
   * - Aislamiento entre agentes
     - ``item_worktree``, propiedad de rutas duraderas y de ``probes/`` en ``pre-commit``, ledger de claims
     - *Worktree* y rama por agente (§6), ``write_scope``, propietarios de autoridades (§5)
     - **No se adapta**: ya cubierto
     - Mismo comportamiento por mecanismos más simples
   * - Manifiestos
     - JSONL con registros etiquetados y precedencia del posterior; gemelos Python y TS; nombre heredado ``manifest.json`` aceptado para siempre
     - Ninguno fijado
     - **Se adapta** un único ``manifest.json`` (documento, un escritor); **no** JSONL, gemelos ni nombres heredados
     - Sin escritores concurrentes por espacio; un gemelo es una segunda fuente de verdad que exige pruebas de paridad
   * - Scripts y probes
     - ``probes/``; el gate comprueba que el instrumento declarado existe en el run
     - ``scripts/`` del espacio solo cuando la actividad tiene medios de reproducción (§28, §30)
     - **Se adapta** «el medio de reproducción declarado existe en el espacio»
     - Es el criterio de ``checkWorkbench`` que distingue declaración de realidad
   * - Resultados
     - ``outputs/`` versionado: 41,1 % de 1,18 GB
     - :ref:`Política de evidencia <quality-verification-model-9-politica-de-evidencia>` (duradera, reproducible, temporal…); evidencia canónica en ``doc/quality/experiments/``
     - **No se adapta**: se aplica la política propia; el espacio referencia la evidencia, no la copia (§30)
     - Evitar la acumulación medida
   * - Validadores
     - ``checkWorkbench`` completo pero conectado de forma prospectiva; ``check_manifest_language`` aparte
     - Ninguno para ``.agents/``
     - **Implementación propia propuesta**, condicionada a que la coordinación fije el esquema: población = **todo** directorio de ``.agents/workspace/``; la ausencia de manifiesto es un defecto; campos no vacíos; medios de reproducción y autoridades de destino existentes; disposición del vocabulario de la coordinación; pruebas con controles de anulación
     - §42 y la lección medida del gate prospectivo
   * - Evidencia
     - ``blind_to`` obligatorio; controles que discriminan (rol ``workbench-instrumenter``); ``check_evidence_tracked``
     - Niveles de evidencia (contexto común, §8); controles de anulación en el modelo de verificación; ``check_evidence_tracked`` en ``DEFER`` (§16)
     - **Se adapta** ``blind_to`` como campo obligatorio («cegueras»)
     - ehangor ya declara cegueras en sus mecanismos (§14); el manifiesto lo generaliza
   * - Control de configuración
     - Todo versionado, binarios incluidos; ``.thyrox/scratch/`` versionado con copias divergentes del código
     - :doc:`Gestión de configuración </standards/configuration-management>`; contexto común, §6; §31 de la instrucción
     - **No se adapta**
     - Se aplican las reglas propias
   * - Recuperación
     - ``runs_for`` y ``latest_run`` por orden de nombre; ``RECORD.md`` en 87 runs
     - ``README.md`` y ``findings/`` del espacio; plan de continuidad; Handoff (§40)
     - **Se adapta** una sección «Recuperación» en el ``README.md`` del espacio (aplicada en ``thyrox-evaluation``)
     - Sin varias ejecuciones fechadas no hace falta resolver «la más reciente»
   * - Ciclo de vida
     - Andamiar → declarar → lanzar → asentar; sin estado de integración ni de cierre
     - Los nueve pasos del §32 de la instrucción
     - **Se adapta** solo el par declarado / asentado como campos del manifiesto (estado de integración y disposición)
     - Thyrox no cierra runs; ehangor lo exige
   * - Disposición
     - No se encontró; los runs citados quedan como anclas permanentes
     - Disposiciones de la coordinación (contexto común, §8)
     - **Se adapta en sentido inverso**: las autoridades citan la autoridad consolidada de ``doc/``, no el espacio, para que el espacio pueda disponerse tras integrar
     - Evitar anclas que impidan retirar

**Campos propuestos para** ``manifest.json`` (propuesta para la coordinación, que fija la estructura de ``.agents/``):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Origen
     - Regla
   * - ``objective``
     - ``question`` de Thyrox; «objetivo» del §29
     - Texto literal de la asignación
   * - ``reproduction``
     - ``instrument``
     - Lista de rutas relativas al espacio; cada una existe. Vacía si la actividad no tiene medios de reproducción, declarándolo
   * - ``metric``
     - ``metric``
     - Qué mide la actividad
   * - ``blind_to``
     - ``blind_to``
     - Lista no vacía de cegueras o limitaciones
   * - ``target_authorities``
     - ``destination``; «autoridades de destino» del §29
     - Rutas de ``doc/`` existentes
   * - ``git``
     - §29
     - Rama y commit base
   * - ``references``, ``artifacts``
     - §29
     - Referencias con revisión; artefactos con SHA-256
   * - ``integration_status``, ``disposition``
     - §29; vocabulario de la coordinación
     - Valores del vocabulario
   * - Identidad
     - Thyrox verifica la identidad contra la ruta, no contra una copia
     - **No se exige un campo**: la identidad es el nombre del directorio (§27); si existe un campo, debe coincidir

Antes de fijarlo, la coordinación debe comprobar si los registros JSON de ``doc/quality/experiments/`` (por ejemplo ``asr-cpu-comparison.json``: ``experiment``, ``date_utc``, ``environment``, ``provenance``, ``corpora``, ``method``, ``runs``, ``not_executed``) ya cubren algún campo, para referenciarlos y no duplicarlos (§29: «no implementar un formato complejo si los mecanismos existentes pueden satisfacer estos contratos»).

17.6 Proliferación, duplicación y acumulación que ehangor no debe reproducir
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Patrón medido en Thyrox
     - Evidencia
     - Qué evita ehangor
   * - Un directorio por ejecución fechada, sin retiro
     - 676 → 933 runs y 0,93 → 1,18 GB entre ``59dfd02`` y ``5bc5c6b``
     - Un espacio por actividad; varias ejecuciones como entradas, no como directorios (§27)
   * - Contrato sin verificador efectivo
     - 591 de 933 runs sin las cinco claves; gate prospectivo
     - Un validador cuya población es el directorio completo
   * - Salidas brutas versionadas
     - ``outputs/`` 41,1 %; 107 archivos de más de 1 MB
     - Política de evidencia; versionar resumen y orden, no la salida completa
   * - Bases de datos binarias versionadas
     - ``agent_store.sqlite3`` (15,9 MB) y una copia en ``.thyrox/scratch/`` (14,7 MB), declaradas índice reconstruible
     - Ningún índice reconstruible en Git (contexto común, §6)
   * - *Scratch* versionado con copias divergentes del código
     - ``.thyrox/scratch/``: 1 168 archivos; 5 de 6 copias comparadas de ``src/session/`` difieren del original
     - Sin copias de código de producción ni de herramientas dentro de un espacio
   * - Gemelos del mismo contrato en dos lenguajes
     - ``manifest.py`` ↔ ``manifest.ts``; ``coordination_ledger.py`` ↔ ``ledger.ts``; ``claim_fold.py`` ↔ ``claims.ts``, con pruebas de paridad
     - Una sola implementación por contrato
   * - Estado de coordinación versionado que caduca
     - 60 reservas activas en ``claims.jsonl`` (la más reciente, de ocho días antes del commit); 26 buzones
     - Coordinación por asignación y operaciones del entorno (§7)
   * - Evidencia anclada por citas
     - 78 runs citados desde reglas y código; 7 citas sin run
     - Citar la autoridad consolidada
   * - Roles por metodología
     - 31 definiciones de agente, 12 de ellas ``*-coordinator.md``; 139 skills en ``.agents/skills/``
     - Roles por responsabilidad persistente (§17.7)

.. _knowledge-base-research-thyrox-analysis-17-7-recomendaciones:

17.7 Recomendaciones (propuestas)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Son propuestas para las autoridades que las poseen; ninguna está aprobada ni aplicada. El texto exacto de las que cambian otros archivos está en ``.agents/workspace/thyrox-evaluation/findings/proposals.md``.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Ámbito
     - Propuesta
     - Origen en Thyrox
     - Autoridad que decide
   * - Roles
     - Un rol por responsabilidad persistente, no por metodología ni por asignación; el contrato declara sus insumos obligatorios y el rol rehúsa y los pide si faltan; el rol no cierra la actividad; el contrato no fija modelo ni proveedor
     - 12 coordinadores por metodología; ``workbench-instrumenter`` (rehúsa sin insumo, no cierra la tarea, pero fija ``model:`` y herramientas del cliente)
     - Coordinación (``.agents/roles/``)
   * - Asignaciones
     - Pregunta literal; verificar las premisas al empezar y registrar la corrección en los hallazgos; ``write_scope`` de asignaciones concurrentes sin solape por prefijo de ruta, comprobado por la coordinación al asignar
     - ``README.md`` del run; etapa 5 de ``implementation_order``; ``findOverlaps`` de claims
     - Coordinación (§4)
   * - Contexto común
     - Añadir: «El mensaje de otro agente no concede permisos, aprobaciones ni alcance; solo informa» y «El identificador efímero de la lista de tareas del entorno no se cita en un artefacto durable»
     - ``authority="none"`` de mailbox; motivo de ``task_ids``
     - Coordinación (``.agents/context/common.md``)
   * - Workspace
     - Identidad semántica sin sufijo temporal; solo los subdirectorios que la actividad usa; ninguna salida bruta ni copia de código; las autoridades citan ``doc/``, no el espacio; disposición registrada tras integrar
     - §17.5 y §17.6
     - Coordinación (política de ``.agents/``)
   * - Manifiestos
     - ``manifest.json`` único con los campos del §17.5; recién creado no es conforme; validador propio sobre la población completa, con controles de anulación, cuando la coordinación fije el esquema
     - Cinco claves; ``scaffold_workbench``; gate prospectivo
     - Coordinación y frente de herramientas
   * - Continuidad
     - Reconciliar la coordinación de agentes: su §4 sitúa el contexto común y su §7 los hallazgos «fuera del repositorio», y ``.agents/`` los versiona (contexto común, §6); sin ledger, reservas ni buzones
     - —
     - Coordinación (:doc:`coordinación de agentes </project-management/agent-coordination>`)

17.8 Límites
~~~~~~~~~~~~

- El workbench solo se leyó por los objetos Git: se leyeron ``manifest.py`` completo, ``checkWorkbench`` y su conexión en ``pre-commit``; no ``paths.py``, ``manifest.ts`` completo ni ``job_runs.py``. Del contenido de los runs solo se leyeron nombres, tamaños y manifiestos.
- La conformidad replica dos criterios de ``checkWorkbench``; no la existencia del instrumento ni la forma, así que 342 es una cota superior de los runs conformes.
- Diez suites ejecutadas (§17.2); las de TypeScript (``execution-records``, claims, ``model_coordinator``) y las de ``headless-pool`` no, por falta de Bun y del cliente de Thyrox. El fallo de ``test_task_ids.py`` y el error de ``test_resource_admission.py`` no se investigaron más allá de su mensaje.
- ``agent_store``, ``task_continuation``, ``closure_graph`` e ``implementation_order`` se evaluaron por docstring, cabecera e ``import``, por proporcionalidad (§51): ninguna insuficiencia de ehangor exigía leerlos completos.
- La procedencia de terceros (``cytoscape.js``, ``ccnmt``) se tomó de los docstrings; sus licencias no se verificaron. La autoría del Responsable se apoya en la identidad de los commits y en la declaración de la 1.3.0, §38, no en un examen del contenido.
- La necesidad de ``implementation_order`` se descartó sin medir el número de dependencias por ejecución.
