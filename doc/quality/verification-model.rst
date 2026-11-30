.. _quality-verification-model:

======================
Modelo de verificación
======================

:Responsabilidad: inventariar los verificadores de ehangor y los candidatos, fijar los criterios con que se cualifican, analizar el contrato de veredictos, separar los niveles de verificación y convertir las lecciones aprendidas en controles.
:Estado: instrucción ehangor 1.1.0 (§51 a §57), 2026-11-27; ampliado en la 1.1.1 (§76 a §80) con la política de evidencia (§9) y los controles de esta instrucción (§10). Los códigos de salida citados se **midieron** en este entorno con las versiones de ``uv.lock``, salvo donde se indica. Ampliado en la 1.2.0 (§51 a §54, §82, §91, §94 a §100, §104, §105) con la infraestructura de verificación (§11), y en la 1.2.1 (§62 a §76, §108 a §116) con la lectura RST, la equivalencia Markdown-RST, los controles nuevos y la clasificación de las pruebas que dependen de ffmpeg (§12). Ampliado en la 1.3.0 (§63 a §69, §83 a §87, §102, §123), 2026-11-28, con la conversión a RST (§13) y los controles de los diagramas (§12.4).
:Relación: el caso de desarrollo fija las verificaciones obligatorias (:doc:`caso de desarrollo </engineering/development-case>`); este documento explica qué garantiza cada una y qué no.

1. Inventario de verificadores
------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Verificador
     - Responsabilidad
     - Tipo
     - Estado
   * - ``ruff format --check``
     - Formato del código
     - Propio (configuración)
     - Vigente, gate ``format``
   * - ``ruff check``
     - Lint, incluidas reglas de nombres
     - Propio (configuración)
     - Vigente, gate ``lint``
   * - ``mypy`` (estricto)
     - Tipos
     - Propio (configuración)
     - Vigente, gate ``types``
   * - ``lint-imports``
     - Dependencias entre componentes
     - Propio (contratos de import-linter)
     - Vigente, gate ``architecture``
   * - ``tools/requirements/check_requirements_model.py``
     - Coherencia del modelo de requisitos (especificaciones, identificadores, matrices generadas, diseño, plan, decisiones y trazabilidad), en Markdown o RST
     - Propio
     - Vigente, gate ``requirements``; el cumplimiento salió en la 1.2.0 y los enlaces en la 1.2.1
   * - ``tools/requirements/requirements_sources.py``
     - Extracción de los artefactos del modelo desde la estructura común; comparación de dos raíces documentales
     - Propio (1.2.1)
     - Biblioteca de V2; orden de comparación bajo demanda (0, 1, 2)
   * - ``tools/documentation/check_links.py``
     - Enlaces, anclas, etiquetas y términos de la raíz RST (ningún ``.md`` en ella desde la 1.4.0) y de ``README.md``
     - Propio (1.2.1, separado de V2)
     - Vigente, gate ``docs``
   * - ``tools/documentation/check_report_identity.py``
     - Ningún informe narrativo identificado por versión o fecha
     - Propio (1.2.1, agente de registros)
     - Vigente, gate ``docs`` desde la 1.2.1; excluye ``_build/`` desde la 1.3.0
   * - ``tools/documentation/diagrams/check_diagrams.py``
     - Cada fuente PlantUML con su SVG válido, sellado y al día, sin Java
     - Propio (1.3.0, agente de diagramas)
     - Vigente, gate ``docs``
   * - ``tools/documentation/rst_standard.py`` (desde ``check_links.py``)
     - Parte automática de R1, R2, R3, R6 y R15 del estándar RST
     - Propio (1.3.0)
     - Vigente, gate ``docs``; hoy sin documentos RST propios
   * - ``tools/documentation/compare_conversion.py``
     - Equivalencia estructural de una raíz antes y después de convertir (lectores, bloques, modelo de requisitos)
     - Propio (1.3.0)
     - Retirado en la 1.4.0 con MyST (inventario de mecanismos, §15.8); recuperable con Git
   * - ``tools/governance/check_compliance.py``
     - Matriz de cumplimiento de las instrucciones operativas
     - Propio (1.2.0, separado del anterior)
     - Vigente, gate ``requirements``
   * - ``tools/governance/check_agent_workspace.py``
     - Manifiestos e identidad del espacio de trabajo de agentes; pruebas discriminantes en ``tests/tools/governance/test_check_agent_workspace.py``
     - Propio (1.4.3, actividad ``workspace-integrity``)
     - Vigente, gate ``requirements``
   * - ``sphinx-build -E -W --keep-going``
     - Construcción de la documentación, sin avisos propios
     - Propio (configuración)
     - Vigente, gate ``docs``
   * - ``pytest``
     - Pruebas del producto y de los verificadores
     - Propio
     - Vigente, gate ``tests``
   * - ``tools/verification/run_checks.py``
     - Las siete verificaciones en orden, con stop-on-error; un gate puede tener varios verificadores
     - Propio
     - Vigente
   * - ``tests/populations.py`` (con ``tests/conftest.py``)
     - Conteo de pruebas por población, sin doble conteo
     - Propio (1.2.0)
     - Vigente; informa en cada ejecución de pytest
   * - ``tools/repository/check_commit_message.py``
     - Mensajes de commit (Tim Pope; sin remolques desde la 1.2.1)
     - Propio
     - Vigente, hook ``commit-msg``; 2 ante un archivo ilegible (1.2.1)
   * - ``tools/repository/git_hooks.py`` y ``.githooks/``
     - Hooks ``commit-msg`` y ``pre-push``; activación con ``core.hooksPath`` (1.2.0)
     - Propio
     - Vigente
   * - ``tools/research/android_17_absence_searches.sh``
     - Búsquedas de ausencia reproducibles
     - Instrumento de investigación
     - Nuevo; no es un gate
   * - ``tools/research/reference_inventory.py``
     - Correspondencia uno a uno de un inventario de referencia con el árbol de su commit
     - Instrumento de investigación (1.1.1)
     - Salidas 0, 1, 2; no es un gate
   * - ``tools/documentation/document_disposition.py``
     - Una fila por documento en la matriz de disposición; referencias y dependencias medidas
     - Instrumento de preparación (1.1.1)
     - Salidas 0, 1, 2; no es un gate
   * - ``run_checks.py --record``
     - Registro JSON de una ejecución de las siete verificaciones
     - Evidencia de cierre (1.1.1)
     - Opcional; no cambia el código de salida
   * - Clon limpio
     - Reproducibilidad desde GitHub
     - Procedimiento manual de publicación
     - Ejecutado en cada cierre de instrucción
   * - ``tools/documentation/check_toctree.py``
     - Entradas de ``toctree`` rotas y documentos huérfanos en RST (MyST retirado en la 1.4.0), con la raíz documental por argumento
     - Propio (1.2.0), adaptado como concepto de una referencia
     - Vigente como instrumento, **no es gate**: con la raíz actual la construcción con ``-W`` ya detecta los huérfanos y añadirlo duplicaría la condición (§100 de la 1.2.0); pasa a gate al adoptar ``doc/`` y RST. Anulación: 4, 7 y 2 pruebas caen al quitar la detección de huérfanos, de entradas rotas y el rechazo de población vacía
   * - ``check_identifier_language.py``, ``commit_identity.py``, ``check_evidence_tracked.py`` (Thyrox)
     - Referencias de conocimiento, no candidatos a dependencia (1.2.0, §18)
     - Referencias
     - Clasificaciones vigentes en :ref:`Thyrox, §13 <knowledge-base-research-thyrox-analysis-13-evaluacion-de-los-mecanismos-prioritarios-120-25-y-26>`

.. _quality-verification-model-2-contrato-de-veredictos:

2. Contrato de veredictos
-------------------------

Contrato analizado (instrucción 1.1.0, §51): ``PASS`` = 0 (sin incumplimientos), ``FAIL`` = 1 (incumplimiento demostrado), ``REFUSED`` = 2 (no se puede emitir veredicto).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Verificador
     - 0
     - 1
     - 2
     - Otros
     - Medido
     - Compatibilidad
   * - ``ruff``
     - Sin hallazgos
     - Hallazgos (también con un archivo inexistente)
     - Terminación anormal; opción inválida
     - —
     - Opción inválida → 2; archivo inexistente → 1
     - Compatible, salvo el archivo inexistente, que se informa como fallo
   * - ``mypy``
     - Sin errores
     - Errores de tipos
     - Uso inválido o error fatal
     - —
     - Opción inválida → 2
     - Compatible
   * - ``lint-imports``
     - Contratos respetados
     - Contratos rotos **o configuración ausente**
     - —
     - —
     - Sin configuración → 1
     - **Incompatible**: un fallo del instrumento se ve como incumplimiento
   * - ``check_requirements_model.py``
     - Coherente
     - Incoherente
     - Falta una entrada canónica o la población está vacía
     - —
     - Raíz vacía → 2 (antes: traza y 1)
     - **Compatible desde esta instrucción**
   * - ``sphinx-build``
     - Construcción sin avisos
     - Avisos o errores con ``-W``
     - Fuente inexistente; ``conf.py`` inválido
     - —
     - Ambos → 2
     - Compatible
   * - ``pytest``
     - Todas pasan
     - Alguna falla
     - Interrumpida
     - 3 error interno, 4 uso inválido, **5 ninguna prueba recogida**, 6 demasiados avisos
     - Directorio sin pruebas → 5
     - Compatible en espíritu: una población vacía no da 0
   * - ``check_commit_message.py``
     - Válido
     - Inválido
     - —
     - —
     - Pruebas existentes
     - Compatible (no tiene casos de rechazo)
   * - ``run_checks.py``
     - Las siete pasan
     - Propaga el código de la primera que falla
     - Ídem
     - Ídem
     - Prueba ``test_run_checks_stops_at_the_first_failure_with_its_code``
     - Conserva el código real; su resumen dice «FAILED (exit code N)» para cualquier N ≠ 0

**Decisión de esta instrucción:** el contrato no se impone sobre las herramientas de terceros, cuyos códigos no se controlan. Se adopta en los verificadores **propios** (ya lo cumple ``check_requirements_model.py``) y se conserva el código real de cada herramienta en ``run_checks.py``. Renombrar en el resumen el código 2 como ``REFUSED`` se evaluó y no se hizo: para ``pytest`` el 2 significa «interrumpida», y la etiqueta sería falsa. La regla que sí se adopta, tomada de Thyrox (``check_veredicto_de_gate.py``): **un rechazo nunca se convierte en 0**.

**Fallo del producto frente a fallo del instrumento:** un verificador que no puede leer su entrada, que encuentra una población vacía o que recibe una configuración inválida no ha medido el producto. Ese caso se distingue con el código 2 cuando el verificador es propio, y con la lectura de su salida cuando es de terceros (``lint-imports``).

.. _quality-verification-model-3-cobertura-de-cada-verificador:

3. Cobertura de cada verificador
--------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Verificador
     - Población esperada
     - Población encontrada (2026-11-27)
     - Exclusiones
     - Limitaciones
     - Evidencia
   * - ``check_requirements_model.py``
     - Documentos Markdown de ``doc/`` y ``README.md``; 41 especificaciones; catálogos
     - 41 UC, 55 BR, 76 SUP, 28 D, 42 R, 133 FR
     - Material de terceros (informado aparte, 11 enlaces)
     - Comprueba estructura y consistencia, no significado; no comprueba duplicados en la lista de riesgos ni en el modelo de UC (repiten identificadores por diseño)
     - Salida «requirements model: OK», 0 enlaces rotos
   * - ``sphinx-build``
     - Todo ``doc/`` con sufijo ``.md``
     - 207 documentos Markdown
     - ``**/*.json``
     - Los avisos del material de terceros se cuentan sin fallar
     - Código 0
   * - ``pytest``
     - ``tests/``
     - 680 pruebas recogidas
     - 15 deseleccionadas: 10 ``windows``, 5 ``network``
     - No hay Windows real ni red externa
     - 665 satisfactorias (código 0)
   * - ``lint-imports``
     - Contratos de ``pyproject.toml``
     - Los declarados
     - —
     - Configuración ausente da 1 (§2)
     - Código 0
   * - Hook ``pre-push``
     - Commits nuevos de la publicación
     - Los de cada push
     - —
     - Depende de que el hook esté instalado (``git_hooks.py check``)
     - Salida de cada push

4. Stop-on-error
----------------

- ``run_checks.py`` ejecuta cada herramienta con ``subprocess.run`` y lee su ``returncode``: no hay tuberías que oculten el código. Se detiene en la primera que falla y termina con ese código.
- Las salidas de presentación (``tail``, ``grep``) solo se usan después de conservar la salida completa y el código. Las búsquedas de esta instrucción guardan su código aparte (:doc:`búsquedas de ausencia </quality/experiments/android-17-absence-searches>`).
- Ante un fallo: identificar la causa, clasificarla (producto, instrumento o entorno), corregir dentro del alcance, repetir la comprobación pertinente y conservar la evidencia. Ejemplo de esta instrucción: las suites de Thyrox que fallaron por el clon superficial se clasificaron como fallo del entorno (:ref:`análisis de Thyrox, §4 <knowledge-base-research-thyrox-analysis-4-ejecucion-de-pruebas-y-limitaciones>`).

.. _quality-verification-model-5-verificacion-incremental-e-integral:

5. Verificación incremental e integral
--------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Nivel
     - Qué comprueba
     - Cómo se ejecuta
     - Cuándo basta
   * - Local
     - Un cambio de código
     - ``ruff``, ``mypy`` y las pruebas del módulo
     - Durante el desarrollo
   * - Incremental
     - Un cambio acotado
     - La suite del componente tocado (por ejemplo, ``pytest tests/tools/requirements/test_check_requirements_model.py``)
     - Entre commits intermedios
   * - Documental
     - Un cambio de documentación
     - ``check_requirements_model.py`` y ``sphinx-build -E -W``
     - Cambios solo de documentos
   * - Estructural
     - Forma de los artefactos: identificadores, secciones, tablas generadas, correspondencias
     - ``check_requirements_model.py``; los instrumentos de inventario y disposición
     - Cambios en catálogos o inventarios
   * - Semántica
     - Significado de requisitos y afirmaciones
     - Revisión con los criterios de :ref:`FR <requirements-functional-requirements-4-cualificacion-preliminar-110>` y el procedimiento de :ref:`ausencia <knowledge-base-methodology-external-research-5-afirmaciones-de-ausencia>`
     - No es automática
   * - Integral
     - El estado completo
     - ``run_checks.py`` (siete verificaciones)
     - Antes de cada publicación
   * - Publicación
     - Lo que se publica es lo verificado
     - Hook ``pre-push`` (mensajes, HEAD, árbol limpio, ``run_checks.py``) y clon limpio
     - Cada push; clon limpio al cerrar

La separación ya existe en la práctica; lo que faltaba era escribirla. Los niveles acotados no sustituyen al integral: el ``pre-push`` sigue ejecutando las siete verificaciones y no se debilita para ahorrar tiempo.

.. _quality-verification-model-6-lecciones-aprendidas-y-controles:

6. Lecciones aprendidas y controles
-----------------------------------

Relación: ``Finding → Root Cause → Lesson Learned → Preventive Control → Verification → Evidence``. Las lecciones de origen son títulos de ``kaupamex-docs`` (``gestion/pm/*/lecciones-aprendidas/``, 51 inventariadas, ninguna leída completa) y docstrings de Thyrox. Solo se incluyen las que tienen **evidencia de aplicabilidad en ehangor**.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Antecedente
     - Hallazgo en ehangor
     - Causa raíz
     - Lección
     - Control preventivo
     - Verificación
     - Evidencia
   * - L-026 (código de salida enmascarado por una tubería)
     - Las primeras búsquedas de ausencia de la investigación de Android 17 usaban ``head`` y no conservaban el código (H-13)
     - Presentación mezclada con medición
     - El código y la salida completa se conservan antes de presentar
     - Script reproducible que imprime población, patrón y código
     - Ejecución repetida con salida idéntica
     - :doc:`Búsquedas de ausencia </quality/experiments/android-17-absence-searches>`
   * - L-027 y L-006 (el cero de un instrumento no validado; un hueco afirmado sobre una búsqueda incompleta)
     - Dos afirmaciones de ausencia falsas corregidas (H-13)
     - Ausencia afirmada sin población ni instrumento validado
     - Toda ausencia declara población, patrón y alcance
     - :ref:`Procedimiento de ausencia <knowledge-base-methodology-external-research-5-afirmaciones-de-ausencia>`
     - Revisión semántica (no automatizable)
     - Las dos correcciones
   * - ``paths/reach.py`` de Thyrox (una raíz vacía publicó «0 incumplidores»)
     - El verificador del modelo terminaba con una traza ante una raíz vacía (H-14)
     - Población vacía no distinguida
     - Una población vacía rehúsa
     - Rechazo con código 2
     - 4 pruebas negativas; caen al anular la guarda
     - ``tests/tools/requirements/test_check_requirements_model.py``
   * - ``check-ids-duplicados.sh`` de Thyrox (un identificador repetido resuelve al equivocado)
     - Un BR o un SUP repetido pasaba la verificación
     - Las definiciones se recogían en conjuntos
     - Los identificadores se comprueban únicos en su catálogo
     - ``duplicate_definition_problems``
     - 3 pruebas caen al anular el control
     - Ídem
   * - L-030 (el instrumento ya existía)
     - Antes de escribir el instrumento de ausencia se inspeccionó ``check_absence_claim.py`` de Thyrox
     - —
     - Mirar el árbol antes de crear un mecanismo
     - Paso «¿existe ya?» del procedimiento de repositorios
     - Revisión
     - :ref:`Análisis de Thyrox, §3 <knowledge-base-research-thyrox-analysis-3-mecanismos-inspeccionados>`
   * - L-028 y L-034 (gate existente que nadie corre)
     - — (control preventivo ya presente)
     - —
     - Un gate que no corre no es un control
     - ``pre-push`` ejecuta las siete verificaciones; ``git_hooks.py check``
     - ``test_a_commit_that_skipped_the_hook_cannot_be_published``
     - ``tests/tools/repository/test_git_hooks.py``
   * - L-025 (trabajo sin commit borrado)
     - Al empezar esta instrucción, la investigación de Android 17 seguía sin commit en una rama local
     - Trabajo de una sesión anterior sin preservar
     - Preservar pronto en una rama publicada
     - Commit y push de la rama antes de cualquier otra tarea
     - Estado recuperado y publicado
     - Commit ``18a2de0``
   * - ``check_rst_sintaxis.py`` de Thyrox (filtro de mensajes que ocultaba defectos)
     - —
     - —
     - Un filtro escrito a mano confirma su propio encuadre
     - La construcción falla con cualquier aviso propio; solo el material de terceros se cuenta aparte, por ruta
     - ``test_a_broken_link_in_own_material_fails``
     - ``tests/documentation/test_documentation_build.py``
   * - ``check_rst_toctree.py`` (referencias rotas tras reorganizar)
     - Riesgo para la transición a RST
     - —
     - Una reorganización necesita un detector de entradas rotas y huérfanos
     - Sphinx con ``-W`` hoy; un detector propio antes de reorganizar (:ref:`estrategia documental, §5 <engineering-documentation-strategy-5-condiciones-para-migrar-y-para-retirar-originales>`)
     - ``test_a_document_outside_every_toctree_fails``
     - Ídem
   * - L-021 (la métrica elegida decide la conclusión)
     - La cobertura de la referencia podía leerse como completa por tener un clon completo
     - Denominador implícito
     - Toda métrica declara su denominador
     - Tablas de cobertura con denominador explícito
     - Revisión
     - :ref:`Análisis de kaupamex-docs, §7 <knowledge-base-research-kaupamex-analysis-7-referencia-y-cobertura-110>`
   * - F-17 de la referencia (decisión de diseño catalogada como regla)
     - FR de ehangor con decisiones técnicas (FR-01.6 cita ADR-0006)
     - Mezcla de análisis y diseño
     - Un requisito no incorpora decisiones no aprobadas
     - Criterio de FR «independencia de decisiones no aprobadas»
     - Revisión semántica
     - :ref:`Criterios de FR <requirements-functional-requirements-4-cualificacion-preliminar-110>`
   * - H-DOCS-92 citado en ``check_rst_referencias.py`` (un PASS cierto sobre otro dominio)
     - —
     - —
     - Un verificador debe medir la población del producto, no otra
     - Cada verificador declara su población (§3)
     - Tabla del §3
     - Este documento

Una lección no se considera aplicada por estar escrita: las filas con control ejecutable tienen prueba; las que requieren interpretación tienen un procedimiento de revisión, no una expresión regular.

7. Pruebas negativas
--------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Defecto
     - ¿Se detecta?
     - Prueba
   * - Identificadores duplicados
     - Sí, desde esta instrucción (UC, BR vigentes, SUP, D)
     - ``test_a_business_rule_defined_twice_fails``, ``test_a_supplementary_requirement_defined_twice_fails``, ``test_two_specifications_with_the_same_number_fail``
   * - Referencias rotas
     - Sí
     - ``test_a_broken_link_fails``, ``test_a_broken_anchor_fails``, ``test_an_undefined_identifier_fails``, ``test_a_cited_fr_must_exist``
   * - Poblaciones vacías
     - Sí
     - ``test_an_empty_root_is_refused_without_a_verdict``, ``test_an_empty_use_case_population_is_refused``; pytest devuelve 5 sin pruebas
   * - Poblaciones incompletas
     - Sí
     - ``test_the_design_tables_cover_each_accepted_use_case_with_known_states``, ``test_the_e3_plan_covers_each_pending_flow_once_with_acyclic_units``
   * - Estados inconsistentes
     - Sí
     - ``test_a_flow_without_a_mark_fails``, ``test_each_planning_state_needs_its_justification``, ``test_the_decision_register_lists_each_decision_once_with_a_known_state``
   * - Relaciones inválidas
     - Parcial
     - ``test_the_traceability_matrix_relates_each_use_case``; ``VERIFIES`` no se comprueba (H-07)
   * - Errores de interpretación
     - No automatizable
     - Revisión semántica
   * - Autoridades duplicadas
     - Parcial
     - Las tablas generadas impiden copias divergentes (``test_an_outdated_matrix_fails_until_it_is_regenerated``, ``test_an_outdated_fr_catalog_fails_until_it_is_regenerated``)
   * - Fallo de un gate
     - Sí
     - ``test_run_checks_stops_at_the_first_failure_with_its_code``, ``test_a_failing_gate_stops_the_push_and_keeps_its_exit_code``
   * - Pérdida del código de salida
     - Sí
     - Las dos anteriores
   * - Afirmación de ausencia no respaldada
     - No automatizable
     - Procedimiento de ausencia
   * - Deriva entre estado declarado y real
     - Parcial
     - Secciones generadas comparadas con las versionadas; ``test_publishing_a_commit_other_than_head_is_refused``

.. _quality-verification-model-8-criterios-de-cualificacion-de-un-verificador:

8. Criterios de cualificación de un verificador
-----------------------------------------------

Un mecanismo nuevo o modificado se considera cualificado cuando:

1. Declara su responsabilidad, su población y sus cegueras.
2. Distingue «no hay incumplimientos» de «no pude medir».
3. Tiene pruebas positivas y negativas, y un **control de anulación**: al retirar el mecanismo caen exactamente las pruebas que dependen de él (aplicado a los dos cambios de esta instrucción).
4. No declara ``PASS`` sobre una población vacía.
5. Conserva su código de salida en la cadena que lo invoca.
6. Se ejecuta en el flujo (gate o hook): uno que nadie corre es documentación ejecutable, no un control.

.. _quality-verification-model-9-politica-de-evidencia:

9. Política de evidencia
------------------------

Instrucción ehangor 1.1.1, §76. **No se versionan todas las salidas**, y **no se depende solo de archivos temporales fuera del repositorio**.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Qué es
     - Dónde vive
     - Ejemplo
   * - Durable
     - Respalda un estado vigente o una decisión y no se puede regenerar igual
     - Versionada en ``quality/experiments/`` o junto a su documento
     - Resultados de T33 en Windows; resultados de T42
   * - Reproducible
     - Se regenera con una orden versionada sobre un commit fijado
     - Se versiona la orden y el resumen; la salida completa solo si respalda una ausencia o es pequeña
     - Búsquedas de ausencia de Android 17; inventario de kaupamex-docs; matriz de disposición
   * - Temporal
     - Útil durante el trabajo, sin valor después
     - Fuera del repositorio; no se cita
     - Salidas intermedias de una sesión
   * - Histórica
     - Registro cerrado de una ejecución
     - Versionada, con su naturaleza declarada (:ref:`gestión de configuración, §5 <standards-configuration-management-5-registros-historicos-55-y-56>`)
     - Informes de sucesión
   * - Generada
     - Calculada desde fuentes versionadas
     - Versionada **solo** como sección generada comprobada por un verificador
     - Tablas entre marcas
   * - Descartable
     - Sin valor probatorio
     - No se conserva
     - Salida truncada para presentar

**Una cita a evidencia temporal no vale como evidencia**: lo que respalda un estado se versiona o se puede regenerar con una orden versionada.

**Verificación de cierre.** Cada cierre de instrucción conserva un registro con los doce campos del §76:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Cómo se obtiene
   * - Commit examinado
     - ``run_checks.py --record`` (``commit``; desde la 1.2.0 también ``branch``)
   * - Mecanismo y orden
     - ``checks[].name`` y ``checks[].command`` (formato 1, 1.1.1); desde la 1.2.0 (formato 2): ``mechanism``, ``command`` y ``checks[].commands[].command``
   * - Entorno y versiones
     - ``platform``, ``python``, ``tools``, ``uv_lock_sha256``
   * - Población y exclusiones
     - Las de cada verificador (§3); desde la 1.2.0, el registro incluye la de pytest (``tests``: expresión de marcadores, conteos por población y deseleccionadas por condición)
   * - Fecha
     - ``date_utc``
   * - Código de salida y resultado
     - ``checks[].exit_code``, ``not_run``, ``exit_code``
   * - Referencia a la evidencia
     - Ruta del registro versionado
   * - Integridad
     - ``worktree_clean`` (el árbol coincidía con el commit) y el historial de Git del registro

El registro de cierre se versiona en ``quality/experiments/`` con la instrucción en su nombre: es evidencia histórica de una ejecución, no una autoridad. La comprobación desde un **clon limpio**, después de publicar, se registra igual.

**Registros de la 1.1.1:** :download:`closure-1-1-1-checks.json <experiments/closure-1-1-1-checks.json>`, sobre ``b8ee8f7`` con el árbol limpio: siete verificaciones con código 0; ``pytest`` informó 691 pruebas satisfactorias y 15 deseleccionadas (10 ``windows``, 5 ``network``) en la misma ejecución. :download:`closure-1-1-1-clean-clone.json <experiments/closure-1-1-1-clean-clone.json>`, desde un clon limpio de GitHub en ``da8f949`` (``main`` publicado), con un entorno virtual nuevo: siete verificaciones con código 0; ``pytest`` informó 689 satisfactorias, 2 omitidas y 15 deseleccionadas. Las 2 omitidas son las de la build gestionada de ffmpeg, que un clon no trae porque no se versiona (ADR-0038); en el repositorio de trabajo la build está obtenida y pasan.

**Mecanismos existentes que lo permiten:** en ehangor, las secciones generadas, los instrumentos de ``tools/research/`` y ``tools/experiments/`` y el registro de ``run_checks.py``; en Thyrox, ``check_evidence_tracked.py`` (evidencia citada que existe y está versionada), como referencia de conocimiento, clasificado ``DEFER`` (:ref:`análisis de Thyrox, §13 <knowledge-base-research-thyrox-analysis-13-evaluacion-de-los-mecanismos-prioritarios-120-25-y-26>`).

**Medios de reproducción de la evidencia publicada (1.4.3).** Las evidencias de ``quality/experiments/`` no se editan y siguen nombrando el directorio temporal de origen (``/tmp/...``). Los guiones, entradas y resultados propios que las produjeron se conservan por contenido en la carpeta de su actividad del espacio de trabajo de agentes (``.agents/workspace/<actividad>/``, con ``manifest.json``: origen, SHA-256 y disposición de cada archivo); el inventario de lo recuperado y lo no recuperado está en ``.agents/workspace/recovery-inventory/``. Esa carpeta no es una autoridad: solo da el camino de la evidencia a sus medios.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Evidencia publicada
     - Medios conservados
     - Qué permite
   * - ``asr-cpu-comparison.json``
     - ``.agents/workspace/asr-cpu-comparison/`` (``scripts/``, ``configuration/``, ``results/``)
     - Regenerarla con ``finalize_campaign.py`` desde las entradas conservadas (sin repetir la inferencia)
   * - ``qwen3-asr-cpu-transcription.json``
     - ``.agents/workspace/qwen3-asr-transcription/``
     - Regenerarla con ``finalize_qwen3_asr.py``
   * - ``whisper-cpp-cpu-transcription.json``
     - ``.agents/workspace/whisper-cpp-cpu-transcription/``
     - Regenerarla con ``finalize_evidence.py``
   * - ``model2vec-batch-order.json``
     - ``.agents/workspace/model2vec-batch-order/`` (arnés Rust y ``finalize_m2v.py``)
     - Regenerarla con ``finalize_m2v.py``; recompilar el arnés
   * - ``multilingual-muxing-experiment.json``
     - ``.agents/workspace/multilingual-muxing/`` (``run.sh``, ``mux.py``)
     - Repetir el experimento sintético; ``mux.py`` analiza solo el registro conservado
   * - ``transcript-full-text-search.json``
     - ``.agents/workspace/transcript-full-text-search/`` (``fts_segments.py``, ``fts.py``)
     - Regenerarla byte a byte
   * - ``internal-links.json``, ``rst-label-map.csv``, ``rst-conversion-comparison.json``, ``rst-conversion-accepted-differences.json``, ``documentation-baseline.json``, ``documentation-move-checks.json``, ``path-dependencies.json``
     - ``.agents/workspace/documentation-root-migration/``
     - Regenerar ``rst-label-map.csv`` y ``path-dependencies.json`` (salvo ``date``) desde los commits que declara su manifiesto
   * - ``technical-literals.json``, ``predecessor-inventory-conversion.json``
     - ``.agents/workspace/documentation-format-migration/``
     - Guiones de la conversión; el sitio medido (``/tmp/site``) no se recuperó
   * - ``closure-*.json``, ``t33-linux-results.json``
     - No aplica
     - Sus rutas ``/tmp`` son del entorno de la ejecución (entornos virtuales, clones limpios, directorios de pytest), no medios propios

.. _quality-verification-model-10-controles-de-la-instruccion-111:

10. Controles de la instrucción 1.1.1
-------------------------------------

**Stop-on-error (§77):** los instrumentos nuevos se ejecutan sin tuberías y su código se lee directamente; las búsquedas de esta instrucción que usaron ``grep -c`` o ``tail`` lo hicieron para presentar, y las cifras que se citan se recontaron con la orden completa. ``grep`` y ``git grep`` devuelven 1 cuando no hay coincidencias: es un resultado esperado, no un fallo; un código mayor que 1 es un fallo del instrumento.

**Contrato de veredictos (§78):** los cuatro mecanismos nuevos o ampliados lo cumplen. La comprobación de cumplimiento del verificador falla con una tabla de obligaciones vacía; ``reference_inventory.py`` y ``document_disposition.py`` rehúsan con 2 ante una población vacía o ilegible.

**Controles de anulación (§79):**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Corrección
     - Prueba discriminante
     - Anulación
     - Consecuencia observada
   * - Estado del ámbito derivado de sus obligaciones
     - 5 pruebas de ``test_check_requirements_model.py``
     - Devolver siempre ``SATISFIED``
     - Fallaron exactamente esas 5; restaurado: 83 correctas
   * - Correspondencia del inventario de referencia
     - 6 pruebas de ``test_reference_inventory.py``
     - Anular la comprobación de correspondencia
     - Fallaron 2; restaurado
   * - Destino obligatorio en la matriz de disposición
     - ``test_a_move_without_target_fails``
     - Quitar la comprobación
     - Falló esa prueba; restaurado: 6 correctas
   * - Código de salida en el registro de ejecución
     - ``test_the_record_keeps_each_exit_code_and_what_did_not_run``
     - Escribir siempre 0
     - Falló esa prueba; restaurado

Ninguna expectativa de prueba se cambió para obtener un resultado satisfactorio.

**Eficiencia (§80):** durante el trabajo se ejecutaron verificaciones acotadas (formato, lint, tipos, la suite del componente y el verificador del modelo); las siete verificaciones completas se ejecutan antes de publicar y en el clon limpio.

.. _quality-verification-model-11-infraestructura-de-verificacion-120:

11. Infraestructura de verificación (1.2.0)
-------------------------------------------

Instrucción ehangor 1.2.0, §51 a §54, §82, §91 y §94 a §100. El contrato, los consumidores y la disposición de cada mecanismo están en el :doc:`inventario de mecanismos </engineering/mechanism-inventory>`; aquí, qué garantiza cada uno. Cifras medidas el 2026-11-27 en Linux con las versiones de ``uv.lock``.

.. _quality-verification-model-111-gates-100:

11.1 Gates (§100)
~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Gate
     - Condición
     - Verificadores
     - Pruebas de los verificadores
     - Evidencia
     - Cuándo
   * - ``format``
     - Código formateado
     - ``ruff format --check`` (configuración propia)
     - — (herramienta de terceros)
     - Salida y código
     - Cada ejecución del orquestador
   * - ``lint``
     - Sin hallazgos de lint ni de nombres
     - ``ruff check``
     - —
     - Ídem
     - Ídem
   * - ``types``
     - Tipos estrictos en ``ehangor``, ``tests``, ``scripts`` y ``tools``
     - ``mypy``
     - —
     - Ídem
     - Ídem
   * - ``architecture``
     - 14 contratos de dependencias
     - ``lint-imports``
     - 5 en ``tests/dependency_rules/``
     - Ídem
     - Ídem
   * - ``requirements``
     - Consistencia documental del modelo de requisitos **y** de la matriz de cumplimiento; desde la 1.4.3, también de los manifiestos del espacio de trabajo de agentes
     - ``check_requirements_model.py``, después ``check_compliance.py`` y ``check_agent_workspace.py --git`` (1.4.3)
     - 122 (``tests/tools/requirements/``) y 151 (``tests/tools/governance/``; 141 sobre ``0d62c5f``), medidas el 2026-11-28 sobre ``2d0815c``; en ``2a7e964`` eran 73 y 47 (corrección C5 de la auditoría: el texto decía «73 y 45»)
     - Ídem
     - Ídem
   * - ``docs``
     - Enlaces, disposición documental, ningún informe por versión y construcción sin avisos propios
     - ``check_links.py``, ``document_disposition.py`` (sin ``--output``), ``check_report_identity.py``, después ``sphinx-build -E -W --keep-going`` (1.2.1)
     - 14, 9 y 9 funciones de prueba en ``tests/tools/documentation/`` (``test_check_links.py``, ``test_document_disposition.py``, ``test_check_report_identity.py``; esta última con 23 casos parametrizados) y 20 en ``tests/documentation/``
     - Ídem
     - Ídem
   * - ``tests``
     - Pruebas satisfactorias
     - ``pytest``
     - 17 de poblaciones y 4 de la guarda de datos reales
     - Ídem y conteo por población
     - Ídem

**Orquestador:** ``tools/verification/run_checks.py``; un gate ejecuta sus verificadores en orden y se detiene en el primero que falla. **Política:** las siete antes de publicar (hook ``pre-push``) y en el clon limpio de cierre; durante el trabajo, verificaciones acotadas (§5). Siguen siendo siete: la separación del verificador de cumplimiento no añadió un gate, y una prueba comprueba que ``check_compliance`` aparece una sola vez entre todos los gates.

**Redundancia justificada:** los enlaces y las anclas los comprueban ``check_requirements_model.py`` y Sphinx (``myst.xref_missing``). No es la misma condición: el primero examina también ``README.md``, aplica las reglas de GitHub (donde se leen los documentos en el repositorio) e informa aparte el material de terceros; Sphinx examina lo que publica el sitio. Ninguna otra condición se verifica dos veces.

.. _quality-verification-model-112-cobertura-95:

11.2 Cobertura (§95)
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Verificador
     - Responsabilidad
     - Población esperada
     - Encontrada y examinada
     - Exclusiones
     - Configuración
     - Limitaciones
     - Resultado
   * - ``check_requirements_model.py``
     - Consistencia del modelo de requisitos
     - Documentos Markdown o RST de la raíz documental; especificaciones; catálogos (1.2.1)
     - 41 especificaciones; definidos 43 UC (41 especificaciones y 2 retirados del modelo), 55 BR, 76 SUP, 28 D, 42 R, 133 FR de 213 pasos básicos
     - 11 enlaces rotos del material de terceros, informados sin fallar
     - ``--documentation-root`` (por defecto ``docs/source``)
     - Estructura, no significado; plan y decisiones en módulos propios; enlaces en ``check_links.py`` (1.2.1)
     - OK, código 0
   * - ``check_compliance.py``
     - Consistencia de la matriz de cumplimiento
     - Todas las obligaciones de las instrucciones entregadas
     - 406 obligaciones individuales de 4 instrucciones (1.0.0 a 1.2.0), todas aplicables, más 33 apartados sin obligación propia y 27 reiterados en la tabla de correspondencia
     - —
     - Ídem
     - No descubre obligaciones de una instrucción ni juzga si la evidencia citada basta; solo exige que exista
     - OK, código 0
   * - ``run_checks.py``
     - Orquestación
     - 7 gates, 8 verificadores
     - Los ejecutados hasta el primer fallo
     - Los no ejecutados se listan (``not_run``)
     - ``CHECKS``
     - —
     - Código del primer fallo
   * - ``pytest``
     - Pruebas
     - ``tests/`` con ``-m "not windows and not network"``
     - 1158 recogidas: 1142 satisfactorias, 0 omitidas, 16 deseleccionadas, igual en el clon de trabajo y en un clon limpio (la build de FFmpeg está en la carpeta de datos del usuario, ADR-0039) (candidata de la 1.4.0, ``0b8e06f``, 2026-11-29: ``quality/experiments/closure-1-4-0-checks.json`` y ``closure-1-4-0-clean-clone.json``, :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.0; 45 menos que en la 1.3.0: 58 retiradas con los instrumentos y lectores de Markdown (documentación −35, verificadores −18, gobierno −5) y 13 nuevas por la ubicación de FFmpeg (producto +8, herramientas +5); cierre de la 1.3.0: 1203 / 1187 / 0 / 16; cierre de la 1.2.1: 1033 / 1018 / 0 / 15; de la 1.2.0: 802 / 787 / 0 / 15; corrección C5: el texto decía 777 / 760)
     - ``windows`` y ``network`` (16 en la 1.3.0), todas del producto
     - ``pyproject.toml``
     - Sin Windows real ni red externa
     - Código 0

.. _quality-verification-model-113-contrato-de-veredictos-94:

11.3 Contrato de veredictos (§94)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``check_compliance.py`` adopta 0, 1 y 2. **Cambio deliberado:** una matriz ausente o una tabla de obligaciones vacía era un fallo (1) dentro del verificador del modelo; ahora es un rechazo (2), porque no se midió nada. El gate falla en ambos casos. ``git_hooks.py`` conserva 0, 1 (rechazo o activación rehusada) y 2 (uso). El orquestador sigue propagando el código real de cada verificador.

.. _quality-verification-model-114-generadores-97:

11.4 Generadores (§97)
~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Generador
     - Vista
     - Autoridad canónica
     - Garantías comprobadas
   * - ``check_requirements_model.py --write``
     - Matriz de completitud, catálogo de FR, matriz de trazabilidad
     - Especificaciones de casos de uso y catálogos
     - Escribe solo entre marcas; el catálogo de FR es **preliminar** y no aprueba ni renumera FR; no escribe estados
   * - ``check_compliance.py --write``
     - Vista por ámbitos
     - Obligaciones individuales
     - Derivada por la regla de consolidación; no cambia estados de obligaciones
   * - ``tools/documentation/generated_sections.py``
     - Mecánica común de las dos anteriores
     - —
     - Escribir dos veces da el mismo texto; no toca el texto fuera de las marcas; sin marcas, informa y no escribe (4 pruebas directas)
   * - ``document_disposition.py``, ``reference_inventory.py``, ``predecessor_disposition.py``
     - Matrices de disposición e inventarios
     - CSV de datos; árboles de commits fijados
     - Fallan o rehúsan si los datos no corresponden a la población

11.5 Stop-on-error (§98)
~~~~~~~~~~~~~~~~~~~~~~~~

Un gate con varios verificadores se detiene en el primero que falla y no ejecuta los siguientes (``test_a_gate_stops_at_its_first_failing_verifier``). Fallo encontrado durante esta instrucción: con ``--population-summary RUTA`` y una ``RUTA`` existente, pytest la tomó por una ruta de pruebas al elegir su directorio raíz y terminó con «unrecognized arguments». Clasificación: fallo del instrumento, no del producto. Corrección: la opción se pasa como ``--population-summary=RUTA`` (commit ``6a20209``); se repitió la ejecución completa.

.. _quality-verification-model-116-controles-de-anulacion-99:

11.6 Controles de anulación (§99)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Cada corrección se anuló temporalmente en el árbol de trabajo, se ejecutó la suite afectada y se restauró; ninguna expectativa se cambió para obtener un resultado satisfactorio.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Corrección
     - Anulación
     - Consecuencia observada
     - Restaurado
   * - Activación con ``core.hooksPath``
     - ``install`` no configura ``core.hooksPath``
     - 9 de 15 pruebas de hooks fallaron
     - 15 correctas
   * - Estado consolidado de un ámbito (repetido tras separar el verificador)
     - ``consolidated_state`` devuelve siempre ``SATISFIED``
     - 8 de 45 fallaron (4 casos de la regla y 2 pruebas en cada raíz documental)
     - 45 correctas
   * - Evidencia exigida a un veredicto
     - Regla desactivada
     - 6 fallaron
     - 45
   * - Secciones consecutivas
     - Sin secciones ausentes
     - 2 fallaron
     - 45
   * - Identificador coherente con la procedencia
     - Regla desactivada
     - 2 fallaron
     - 45
   * - Un apartado es ``NOT_APPLICABLE``
     - Regla desactivada
     - 2 fallaron
     - 45
   * - Rechazo de una tabla vacía
     - Rechazo desactivado
     - 2 fallaron
     - 45
   * - El gate ``requirements`` ejecuta los dos verificadores
     - Gate solo con el del modelo
     - 1 de 5 falló
     - 5
   * - Stop-on-error dentro de un gate
     - El gate sigue tras un fallo
     - 1 de 5 falló
     - 5
   * - Raíz documental configurable
     - ``main`` ignora ``--documentation-root``
     - 2 de 73 fallaron
     - 73
   * - Reescritura solo entre marcas
     - Se escribe el archivo entero con la sección
     - 31 fallaron (1 directa y 30 del verificador de cumplimiento); **ninguna** del verificador del modelo
     - 16 de documentación correctas
   * - Población por directorio
     - Todo es ``product``
     - 13 de 17 fallaron
     - 17
   * - Una prueba cuenta una vez
     - Se cuentan todos los informes
     - 1 de 17 falló
     - 17
   * - Población de pytest en el registro
     - No se pasa ``--population-summary``
     - 1 de 7 falló
     - 7
   * - Rama en el registro
     - ``branch`` siempre nulo
     - 1 de 7 falló
     - 7
   * - Tabla de correspondencia aceptada por ``check_compliance.py`` (cambio de comportamiento hecho dentro del merge ``2a8922c``)
     - ``correspondence()`` anulada
     - 2 de 2 parametrizaciones de la prueba nueva fallaron y la matriz real dio 60 problemas (33 + 27 apartados de la tabla)
     - Medido por la auditoría de la 1.2.1 fuera del árbol (corrección C6); no se había registrado
   * - ``check_report_identity.py`` (1.2.1, agente de registros)
     - Ignorar la versión; ignorar el término; sin filtro de extensión; sin rechazo con código 2; sin exclusión de terceros
     - 3, 1, 3, 2 y 1 de las 9 funciones de prueba fallaron (23 casos recogidos con la parametrización)
     - 9 funciones correctas, 23 casos (medido por su responsable; registrado aquí a petición de la coordinación)
   * - Reglas R1 a R18 del verificador de cumplimiento (1.2.1, §96; agente de obligaciones)
     - Cada regla anulada por separado
     - Fallo previo: 50 problemas con la matriz anterior; cada regla anulada hace fallar entre 2 y 8 pruebas; sobre la matriz real, I120-05a ``NONCOMPLIANT`` falla por AC-01 y sin la tabla de cambios hay 7 referencias ausentes
     - 141/141 (medido por su responsable)

**Regla (desde la 1.2.1):** un commit de integración (merge) no cambia comportamiento. Si al resolver un merge hace falta cambiar código, el cambio va en un commit propio, antes o después del merge, con su prueba y su control de anulación registrado aquí; el cuerpo del merge nombra los archivos en conflicto. El caso de ``2a8922c`` es el antecedente.

La anulación de la reescritura mostró una ceguera: las pruebas del verificador del modelo no detectaban que ``--write`` destruyera el texto fuera de las marcas. Las pruebas directas de ``generated_sections.py`` la cubren ahora.

.. _quality-verification-model-117-raiz-documental-configurable-91:

11.7 Raíz documental configurable (§91)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Una sola constante, ``DOCUMENTATION_ROOT`` en ``tools/documentation/layout.py``, que los verificadores usan como valor por defecto de ``--documentation-root`` y el orquestador como fuente de Sphinx; ``conf.py`` encuentra la raíz del repositorio por su ``pyproject.toml``. Pruebas en carpetas temporales con ``docs/source`` y con ``doc``: las 19 situaciones del verificador de cumplimiento en las dos raíces; el verificador del modelo verifica, falla con enlaces e identificadores rotos y regenera secciones bajo ``doc``, y rehúsa una raíz inexistente; la construcción de Sphinx y la matriz de disposición funcionan bajo ``doc``. No se creó ``doc/`` en el repositorio ni hay dos autoridades documentales.

.. _quality-verification-model-118-poblaciones-y-metricas-de-pruebas-51-a-53:

11.8 Poblaciones y métricas de pruebas (§51 a §53)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Regla: la población primaria de una prueba es la naturaleza del mecanismo que verifica y se toma del directorio de su archivo (``tests/populations.py``); cada archivo está en un solo directorio, así que no hay doble conteo, y una prueba con varios informes cuenta una vez, con su resultado más grave. La plataforma (``windows``) y los recursos externos (``network``) son condiciones de ejecución, contadas aparte. Una prueba exige que todo archivo de pruebas tenga población.

Orden reproducible: ``uv run pytest --population-summary=RUTA`` (o ``run_checks.py --record``, que la incluye en el registro). Resultado sobre ``cf07423`` (rama de trabajo de la 1.2.0 antes de su cierre; el cierre de la 1.2.0 dio 802 recogidas / 787 satisfactorias, ``quality/experiments/closure-1-2-0-checks.json``):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Población
     - Directorios
     - Total
     - Passed
     - Failed
     - Skipped
     - Deselected
   * - Producto
     - ``tests/<componente>/``
     - 561
     - 544
     - 0
     - 2
     - 15
   * - Verificadores
     - ``tests/tools/requirements/``, ``tests/tools/verification/``, ``tests/dependency_rules/``
     - 85
     - 85
     - 0
     - 0
     - 0
   * - Gobierno
     - ``tests/tools/governance/``, ``tests/tools/repository/``
     - 66
     - 66
     - 0
     - 0
     - 0
   * - Documentación
     - ``tests/documentation/``, ``tests/tools/documentation/``
     - 26
     - 26
     - 0
     - 0
     - 0
   * - Herramientas
     - ``tests/scripts/``, ``tests/tools/research/``
     - 18
     - 18
     - 0
     - 0
     - 0
   * - Infraestructura de pruebas
     - Raíz de ``tests/``
     - 21
     - 21
     - 0
     - 0
     - 0
   * - **Total**
     -
     - **777**
     - **760**
     - **0**
     - **2**
     - **15**

Condiciones: las 15 deseleccionadas son del producto (10 ``windows``, 5 ``network``); las 2 omitidas son las de la build gestionada de ffmpeg, que este árbol no ha obtenido. En ``cf43cf5`` se recogían 706 (689 satisfactorias, 2 omitidas, 15 deseleccionadas); las 561 del producto son las mismas. **Las 760 satisfactorias no son evidencia del comportamiento del producto: lo son 544.**

No se mide todavía: el nivel (unitaria, integración, aceptación), porque ninguna prueba lo declara y asignarlo exigiría clasificar cada una, no deducirlo; los experimentos, que por diseño no tienen pruebas (población 0); y la plataforma Windows, que se mide en la campaña. El número de pruebas no es cobertura ni porcentaje de requisitos satisfechos.

12. Lectura RST, equivalencia y controles (1.2.1)
-------------------------------------------------

Instrucción ehangor 1.2.1, §62 a §76 y §108 a §116. La separación de responsabilidades, qué lee cada mecanismo, la cualificación por mecanismo y los límites están en el :ref:`inventario de mecanismos, §12 <engineering-mechanism-inventory-12-infraestructura-de-lectura-rst-121-62-a-76>`. Cifras medidas el 2026-11-28 en Linux, rama ``ws/engineering``, con las versiones de ``uv.lock``.

12.1 Veredictos de la lectura (§70, §71)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Situación
     - Veredicto
     - Por qué
   * - Falta README, la raíz, el directorio de especificaciones, el modelo o un catálogo (BR, SUP, análisis, riesgos)
     - ``REFUSED`` (2)
     - No hay población que medir. Antes, la falta de un catálogo terminaba con una traza y código 1 (medido sobre ``267451a``)
   * - Un artefacto en dos formatos, o solo con un sufijo no reconocido
     - 2
     - No se sabe cuál es el canónico (§74)
   * - Aviso o error de docutils, directiva o rol desconocido, ``include`` ausente, marca de inicio repetida, tabla consumida no uniforme
     - 2
     - El documento no se entendió: no se da por leído
   * - Población esperada vacía: especificaciones, pasos básicos, BR, SUP, D o R
     - 2
     - Un lector que no reconoce las estructuras no puede devolver «0 problemas»
   * - Especificación sin título o Estado, con título distinto del archivo, flujo básico sin pasos, marca de estado inválida
     - ``FAIL`` (1)
     - Defecto demostrado del documento. Antes: traza y 1, defecto en cascada sin el motivo, o ningún aviso
   * - Fixture RST con el verificador de ``267451a``
     - 2 («no use case specification»)
     - El verificador anterior no leía RST: la brecha del §62

12.2 Equivalencia Markdown-RST (§69, §73)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Retirada en la 1.4.0 (§130):** el fixture ``markdown/`` y las comparaciones entre formatos se retiraron con la lectura de Markdown; las expectativas sobre el fixture ``rst/`` se conservan en ``tests/tools/requirements/test_rst_fixture_representation.py`` (antes ``test_markdown_rst_equivalence.py``; :ref:`inventario de mecanismos, §15.9 <engineering-mechanism-inventory-15-9-lectura-de-markdown-retirada-1-4-0-130>`). Lo que sigue describe los controles de la 1.2.1.

Fixtures en ``tests/tools/requirements/fixtures/``: ``markdown/`` (raíz ``doc``, 17 documentos y ``README.md``) y ``rst/`` (raíz ``doc``, 17 documentos, un archivo incluido y ``README.md``), con 3 UC (aceptado, candidato y retirado), 7 flujos alternativos y de excepción con los seis estados y los sufijos, 6 pasos, 3 criterios, BR en cuatro secciones, SUP con estado, 2 decisiones, un riesgo, relaciones con un rango de UC, tablas de diseño, plan de E3 con los cinco estados de planificación, registro de decisiones, hoja de ruta y las tres vistas generadas. Comparación de representaciones (``requirements_sources.snapshot``), no de texto ni de HTML:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Caso
     - Pruebas
   * - Cada fixture es un modelo coherente; mismas poblaciones
     - 3
   * - Representación Markdown igual a la esperada (identificadores, procedencia, estados, pasos, flujos, criterios, FR, reglas por sección, relaciones, registro, horizontes)
     - 1
   * - Representación RST equivalente a la Markdown (0 diferencias)
     - 1
   * - La orden de comparación da 0 con fixtures equivalentes y 1 ante cada diferencia (estado, texto de un paso, relación)
     - 4
   * - Vistas: escribir dos veces da lo mismo y reproduce el fixture, en cada formato; RST con ``list-table`` entre comentarios; mismas celdas en los dos formatos; vista RST generada desde fuentes Markdown
     - 5
   * - Documentación real: ningún flujo, paso ni criterio perdido frente a un conteo del texto; poblaciones esperadas no vacías
     - 1
   * - Lectores: misma estructura del mismo documento en los dos formatos
     - 2 (y 12 más de los lectores)

Población real: diferencial de toda la extracción entre ``267451a`` y ``f9c385b`` sobre ``docs/source``: idéntica (inventario, §12.3).

12.3 Casos negativos (§70)
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Defecto
     - Markdown
     - RST
     - Veredicto
   * - Documento ausente
     - Sí
     - Sí
     - 2
   * - Población vacía (especificaciones; catálogo de riesgos)
     - Sí
     - Sí
     - 2
   * - Identificador duplicado
     - Sí
     - Sí
     - 1
   * - Identificador modificado (título distinto del archivo)
     - Sí
     - Sí
     - 1
   * - Estado desconocido (flujo; decisión)
     - Sí
     - Sí
     - 1
   * - Referencia rota (identificador; ``:ref:``, ``:doc:``, ``:term:``; enlace Markdown a un documento convertido)
     - Sí
     - Sí
     - 1
   * - Campo obligatorio ausente (Estado)
     - Sí
     - Sí
     - 1
   * - Flujo incompleto (flujo básico sin pasos; flujo básico en viñetas en RST; marca con comillas simples en RST)
     - Sí
     - Sí
     - 1
   * - Relación incorrecta (UC sin capacidad; flujo planificado inexistente)
     - Sí
     - Sí
     - 1
   * - Tabla inválida (separador incompleto; ``list-table`` no uniforme)
     - Sí
     - Sí
     - 2
   * - Etiqueta duplicada (en un documento; en dos documentos)
     - —
     - Sí
     - 2; 1
   * - Formato no reconocido; artefacto en dos formatos; UC en dos formatos
     - Sí
     - Sí
     - 2; 2; 1
   * - Error de interpretación (marca repetida; directiva desconocida; ``include`` ausente)
     - Sí
     - Sí
     - 2

Pruebas: 36 en ``test_rst_negative_cases.py``, 9 negativas en ``test_check_links.py``, 4 en ``test_document_readers.py`` y 7 de construcción RST (referencia, etiqueta, navegación, huérfano, inclusión, término, recurso) en ``test_documentation_build.py``.

12.4 Controles de anulación (§111)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Cada pieza nueva se anuló en el árbol de trabajo con un guion fuera del repositorio, se ejecutó la suite afectada y se restauró; ninguna expectativa se cambió.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Pieza
     - Anulación
     - Falló
     - Restaurado
   * - El lector RST rehúsa ante avisos de docutils
     - Avisos ignorados
     - 9 de 62
     - 62
   * - ``include`` resuelto
     - ``file_insertion_enabled`` desactivado
     - 9 de 29
     - 29
   * - Regiones entre comentarios RST
     - Comentarios ignorados
     - 8 de 36
     - 36
   * - La marca de estado RST es un literal
     - Cualquier segmento vale
     - 1 de 107
     - 107
   * - Población esperada vacía rehúsa
     - Comprobación desactivada
     - 2 de 36
     - 36
   * - Título igual al archivo
     - Desactivada
     - 2 de 36
     - 36
   * - Flujo básico con pasos
     - Desactivada
     - 3 de 36
     - 36
   * - Tablas consumidas uniformes
     - Desactivada
     - 1 de 36
     - 36
   * - Un formato por artefacto
     - Desactivada
     - 2 de 50
     - 50
   * - Formato no reconocido
     - Desactivada
     - 3 de 50
     - 50
   * - Comparación estructural
     - Toda hoja se da por igual
     - 2 de 15
     - 15
   * - Marcas RST de las vistas
     - Marcas Markdown en RST
     - 6 de 37
     - 37
   * - Formato de la vista por el sufijo
     - Siempre Markdown
     - 6 de 37
     - 37
   * - Etiqueta única entre documentos
     - Desactivada
     - 1 de 12
     - 12
   * - ``:ref:`` comprobado
     - Desactivado
     - 1 de 12
     - 12
   * - El gate ``docs`` ejecuta ``check_links``
     - Gate solo con Sphinx
     - 1 de 8
     - 8
   * - El gate ``docs`` ejecuta disposición e informes
     - Gate sin ellos
     - 1 de 8
     - 8
   * - ``conf.py`` lee ``.rst``
     - Solo ``.md``
     - 10 de 20
     - 20
   * - D1 mide referencias RST
     - Desactivado
     - 1 de 9
     - 9
   * - Clasificación de ffmpeg
     - Ninguna prueba depende
     - 2 de 20
     - 20
   * - Mensaje de commit ilegible da 2
     - Excepción no capturada
     - 2 de 13
     - 13
   * - Remolques rechazados
     - Desactivado
     - 4 de 13
     - 13
   * - Remolque de sesión fuera del último párrafo rechazado por su nombre genérico (coordinación, reauditoría de la 1.2.1)
     - Patrón ``[a-z]+-session`` retirado
     - 1 de 14
     - 14
   * - El registro de docutils se restaura también si el analizador falla (coordinación, 1.2.1)
     - Restauración solo en la salida normal
     - 1 de 15
     - 15
   * - Literal en negrita conserva su forma tipográfica en el sitio (coordinación, 1.3.0, F-01)
     - Escape tipográfico retirado de ``escaped_plain``
     - 1 de 19
     - 19
   * - Documento convertido registrado como ``CONVERTED`` (coordinación, 1.3.0)
     - Valor ``CONVERTED`` retirado de ``CONVERSIONS``
     - 2 de 19
     - 19
   * - Vista de la matriz de disposición fresca en el gate ``docs`` (coordinación, 1.3.0, QA130-02)
     - Comparación con la regeneración omitida
     - 1 de 20
     - 20
   * - Sección cruda de un caso de uso leída en RST por la prueba de la documentación real (coordinación, 1.3.0)
     - ``raw_section`` devuelve vacío
     - 1 de 15
     - 15
   * - Fuente vacía entre marcas (1.3.0, agente de diagramas: A1)
     - Marcas vacías aceptadas
     - 5
     - —
   * - Imagen sin textos visibles (A1bis)
     - Comprobación retirada
     - 13
     - —
   * - SVG que no corresponde a su fuente (A2)
     - Correspondencia retirada
     - 3
     - —
   * - Código de salida de Java (A3)
     - Código ignorado
     - 1
     - —
   * - Graphviz presente (A4)
     - Sin comprobarlo
     - 3
     - —
   * - Sello del renderizador (A5)
     - Sin comprobarlo
     - 9
     - —

Las seis anulaciones de los diagramas las midió el agente de diagramas (fallos de su suite de 72 pruebas, restaurada después); se registran aquí por indicación de la coordinación, sin repetirlas.

Fallo previo: el verificador de ``267451a`` rehúsa el fixture RST (2, población vacía), termina con traza y 1 ante un Estado ausente o un catálogo ausente, y no informa del motivo de un identificador modificado.

Controles de anulación del verificador de cumplimiento (R1 a R22, incluida la lectura RST de la matriz, R19 a R22): registrados en la :doc:`matriz de cumplimiento, §5.4 </project-management/compliance-matrix>`; no se repiten aquí.

12.5 Poblaciones de pruebas (§108, §143)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Orden: ``uv run pytest -q -p no:cacheprovider --population-summary=RUTA`` sobre ``f9c385b`` (código 0, 171 s). Las cifras de la configuración examinada para publicar quedan en el registro de cierre de la 1.2.1, que introduce el commit de evidencia (I121-117.2).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Población
     - Collected
     - Passed
     - Failed
     - Skipped
     - Deselected
     - Errors
   * - Producto
     - 561
     - 544
     - 0
     - 2
     - 15
     - 0
   * - Verificadores
     - 135
     - 135
     - 0
     - 0
     - 0
     - 0
   * - Gobernanza
     - 169
     - 169
     - 0
     - 0
     - 0
     - 0
   * - Documentación
     - 113
     - 113
     - 0
     - 0
     - 0
     - 0
   * - Herramientas
     - 19
     - 19
     - 0
     - 0
     - 0
     - 0
   * - Infraestructura de pruebas
     - 24
     - 24
     - 0
     - 0
     - 0
     - 0
   * - **Total sin duplicación**
     - **1021**
     - **1004**
     - **0**
     - **2**
     - **15**
     - **0**

Las 561 del producto son las mismas que en ``cf43cf5`` y en el cierre de la 1.2.0 (544, 2 y 15). El crecimiento es de infraestructura (lectores, equivalencia, negativos, gobernanza), no cobertura del producto.

.. _quality-verification-model-126-ffmpeg-116:

12.6 FFmpeg (§116)
~~~~~~~~~~~~~~~~~~

Una prueba depende de ffmpeg si usa un accesorio que ejecuta ffmpeg o ffprobe (``dash_manifest_url``, ``webm_dash_manifest_url``, ``stream_types``) o comprueba la build gestionada (cinco pruebas de ``test_managed_ffmpeg_build.py``). ``tests/conftest.py`` les pone el marcador ``ffmpeg`` (registrado en ``pyproject.toml``), que clasifica y permite ``-m ffmpeg``, sin deseleccionar; el resumen de poblaciones las cuenta aparte con todos sus resultados.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Situación
     - Dependientes
     - Passed
     - Skipped
     - Deselected
   * - Sin la build gestionada (árbol limpio)
     - 12
     - 6
     - 2
     - 4
   * - Con la build obtenida por ``scripts/acquire_ffmpeg.py``
     - 12
     - 8
     - 0
     - 4

Las 2 omitidas sin build son ``test_obtained_build_has_exactly_the_files_of_the_manifest`` y ``test_obtained_license_is_the_lgpl_of_the_build`` (causa: la build no está en ``third_party/ffmpeg/<build>/``). Las 4 deseleccionadas son 3 ``windows`` (ejecutar los binarios de Windows) y 1 ``network``. Las 6 que pasan usan el ffmpeg del ``PATH`` de Linux.

**Adquisición reproducible:** ``uv run python -m scripts.acquire_ffmpeg`` (2026-11-28, sobre ``f9c385b``): descargó la build de la URL fechada del manifiesto, comprobó el SHA-256 del zip y de cada archivo, código 0; una segunda ejecución informó «already present and verified», código 0; ``git status --ignored`` la mostró ignorada. Después se borró (149 MB) para medir el árbol limpio. Es adquisición reproducible, no ejecución nativa en Windows: las 3 pruebas ``windows`` siguen sin ejecutarse.

**Ubicación externa (1.4.0, grupo V;** :doc:`ADR-0039 </architecture/decisions/adr-0039-ffmpeg-build-in-user-data-directory>`\ **).** La build se instala en ``<datos del usuario>/ehangor/ffmpeg/<build>/`` y las pruebas que la leen la buscan allí; la tabla anterior sigue valiendo con «build obtenida» en esa carpeta. Medición del 2026-11-28 en Linux, con la build trasladada a ``/root/.local/share/ehangor/ffmpeg/`` y la carpeta interna ya retirada: ``uv run pytest -m "ffmpeg and not windows and not network"``, 12 dependientes, 8 satisfactorias, 0 omitidas, 4 deseleccionadas, código 0. Con ``-m ffmpeg`` sin exclusiones se seleccionan también las 3 ``windows``, que fallan en Linux porque no se pueden ejecutar binarios de Windows (no cuentan como evidencia), y la ``network``, que pasó (descarga y verificación de la URL fechada). La población del producto pasa de 561 a 569 pruebas: las 561 anteriores y 8 de ubicación (``tests/command_line/test_ffmpeg_locations.py``). Entre las 561, solo una cambia de expectativa: ``test_obtained_build_is_ignored_and_the_manifest_is_versioned`` pasa a ``test_build_is_outside_the_repository_and_the_manifest_is_versioned`` porque el contrato cambió (ADR-0039: la build ya no está en el árbol y ``git check-ignore`` no aplica a una ruta fuera del repositorio); en otras dos (``test_yt_dlp_parameters.py``, ``test_diagnose_environment.py``) solo cambia el valor de ejemplo de ``ffmpeg_location``, no la expectativa. Sigue sin haber ejecución nativa en Windows.

12.7 Configuración examinada y publicación (§112, §113)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La política de identidad de configuraciones (commit examinado, commit de evidencia, commit de publicación) está en el :ref:`registro de ejecuciones, §3 <project-management-execution-register-3-identidad-de-configuraciones-y-evidencia-posterior>`; aquí no se repite. Cuando el commit publicado difiere del examinado, la verificación de la diferencia sigue la tabla de su §3.2: se identifica el diff, se clasifica (código, documentación, evidencia) y se repiten las verificaciones que ese tipo de cambio afecta; un cambio documental o solo de evidencia exige los verificadores documentales (gates ``requirements`` y ``docs``), y cualquier cambio de código o de herramientas, las siete. **Desde la 1.2.1 una prueba lee el contenido real de** ``docs/source/requirements/`` (``test_the_real_documentation_is_read_without_losing_any_item``), así que un cambio documental en esa carpeta repite también ``pytest tests/tools/requirements/test_rst_fixture_representation.py`` (``test_markdown_rst_equivalence.py`` hasta la 1.4.0); la corrección de la fila documental del registro se propone a su responsable. El hook ``pre-push`` sigue ejecutando las siete sobre el HEAD que se publica.

.. _quality-verification-model-13-conversion-a-rst-130:

13. Conversión a RST (1.3.0)
----------------------------

Mecanismos: convertidor D8 (``convert_markdown.py``), comparador D9 (``compare_conversion.py``), los dos retirados en la 1.4.0, y la parte automática del estándar RST en D3 (``rst_standard.py``); contratos y límites en el :ref:`inventario de mecanismos, §15 <engineering-mechanism-inventory-15-conversion-a-rst-mecanismos-y-condiciones-130-63-a-69-83-a-87-91-100>`.

13.1 Veredictos
~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Mecanismo
     - 0
     - 1
     - 2
   * - D8
     - Convertido o nada que convertir (idempotente)
     - —
     - Defecto de origen, enlace o ancla inexistente, etiqueta repetida, construcción no admitida, material de terceros o raíz ausente; no escribe nada
   * - D9
     - Equivalentes (con las diferencias aceptadas, cada una con su motivo)
     - Diferencia no aceptada o aceptación obsoleta
     - Documento ilegible, nodo o bloque que no sabe comparar, referencia sin destino, artefacto en dos formatos
   * - D3 con ``rst_standard.py``
     - Sin problemas
     - Enlace roto o incumplimiento de R1, R2, R3, R6 o R15
     - Raíz ausente, sin documentos o documento ilegible

13.2 Casos negativos
~~~~~~~~~~~~~~~~~~~~

D8: filas con celdas de más, líneas de tabla sin separador, texto pegado a una tabla, HTML en línea, imagen, bloque HTML, ancla inexistente, destino inexistente, etiquetas repetidas por el esquema, material de terceros (18 pruebas en total, con determinismo, idempotencia, ``--dry-run``, lote mixto y el fixture del modelo convertido a un modelo equivalente; más 1 de construcción con ``-W`` del fixture convertido). D9: cada dimensión alterada (paso, número, campo, celda, código, entrada de ``toctree``, referencia, encabezado), documento ausente, nodo desconocido, aviso de docutils, etiqueta sin destino, lista de definiciones accidental, aceptación aplicada y obsoleta, estado de un flujo cambiado (18). ``rst_standard.py``: un caso por condición más bloques literales y Markdown (12). D3: ``:download:`` sin archivo, ancla sola que nombra una etiqueta, etiquetas ``(x)=``, ancla en un RST, clase de referencia desconocida (5 nuevas).

13.3 Controles de anulación (§123)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Defecto previo: antes de esta ejecución, una referencia de clase desconocida pasaba en D3 sin comprobarse, ``:download:`` no se leía (el lector rehusaba el documento), una tabla de rejilla o un título sin línea encima no se rechazaban, D4 contaba 420 copias de ``doc/_build`` como documentos y la matriz de disposición no validaba su columna ``conversion``. Cada control se anuló con un guion fuera del repositorio (``/tmp/ev130/rsttools/nullify.py`` y ``nullify2.py``; conservados en ``.agents/workspace/documentation-root-migration/scripts/``), se ejecutó la suite del mecanismo, se restauró con ``git checkout`` y se volvió a ejecutar; ninguna expectativa se cambió.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Control
     - Anulación
     - Fallaron
     - Restaurado
   * - N1 D8 rehúsa filas con celdas de más
     - Comprobación retirada
     - 2 de 18
     - 18
   * - N2 D8 etiqueta los encabezados citados
     - Nunca etiqueta
     - 4 de 18
     - 18
   * - N3 D8 reescribe los enlaces de los Markdown que quedan
     - Sin reescritura
     - 2 de 18
     - 18
   * - N4 D8 protege los comienzos de bloque
     - Sin protección
     - 2 de 18
     - 18
   * - N5 D9 compara bloques
     - Bloques ignorados
     - 3 de 18
     - 18
   * - N6 D9 compara lo que leen los lectores
     - Lectores ignorados
     - 7 de 18
     - 18
   * - N7 D9 rehúsa nodos desconocidos
     - Se omiten
     - 2 de 18
     - 18
   * - N8 D9 falla con una aceptación obsoleta
     - Nunca obsoleta
     - 1 de 18
     - 18
   * - N9 D3 exige el archivo de ``:download:``
     - Siempre existe
     - 1 de 17
     - 17
   * - N10 D3 informa una clase de referencia desconocida
     - Pasa
     - 1 de 17
     - 17
   * - N11 Lector Markdown: etiquetas ``(x)=``
     - No se leen
     - 2 de 36
     - 36
   * - N12 a N16 R1, R2, R3, R6, R15
     - Cada condición retirada
     - 3, 2, 2, 1 y 1 de 12
     - 12
   * - N17 Lector RST: primer párrafo del campo
     - Todos los párrafos
     - 1 de 19
     - 19
   * - N18 D1: conversión frente al destino
     - Sin validar
     - 3 de 17
     - 17
   * - N19 D4: exclusión de ``_build/``
     - Sin excluir
     - 1 de 24
     - 24

13.4 Evidencia del piloto
~~~~~~~~~~~~~~~~~~~~~~~~~

Resultados en el :ref:`inventario de mecanismos, §15.5 <engineering-mechanism-inventory-155-piloto-sin-tocar-el-repositorio-89>`; registro estructurado conservado en ``.agents/workspace/documentation-root-migration/results/rsttools-pilot/rsttools-pilot-evidence.json`` (originalmente ``/tmp/ev130/rsttools-pilot-evidence.json``; SHA-256 en el manifiesto de la actividad). La preservación de los lectores se midió también sobre el repositorio: la representación del modelo de requisitos de ``docs/source`` es idéntica antes y después de los cambios de los lectores (``requirements_sources --json``, comparación de los dos JSON).
