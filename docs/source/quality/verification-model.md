# Modelo de verificación

- **Responsabilidad:** inventariar los verificadores de ehangor y los candidatos, fijar los criterios con que se cualifican, analizar el contrato de veredictos, separar los niveles de verificación y convertir las lecciones aprendidas en controles.
- **Estado:** instrucción ehangor 1.1.0 (§51 a §57), 2026-11-27; ampliado en la 1.1.1 (§76 a §80) con la política de evidencia (§9) y los controles de esta instrucción (§10). Los códigos de salida citados se **midieron** en este entorno con las versiones de `uv.lock`, salvo donde se indica.
- **Relación:** el caso de desarrollo fija las verificaciones obligatorias ([caso de desarrollo](../engineering/development-case.md)); este documento explica qué garantiza cada una y qué no.

## 1. Inventario de verificadores

| Verificador | Responsabilidad | Tipo | Estado |
|---|---|---|---|
| `ruff format --check` | Formato del código | Propio (configuración) | Vigente, gate `format` |
| `ruff check` | Lint, incluidas reglas de nombres | Propio (configuración) | Vigente, gate `lint` |
| `mypy` (estricto) | Tipos | Propio (configuración) | Vigente, gate `types` |
| `lint-imports` | Dependencias entre componentes | Propio (contratos de import-linter) | Vigente, gate `architecture` |
| `tools/requirements/check_requirements_model.py` | Coherencia del modelo de requisitos, enlaces, identificadores, matrices generadas, plan y trazabilidad | Propio | Vigente, gate `requirements`; ampliado en esta instrucción (rechazo y duplicados) |
| `sphinx-build -E -W --keep-going` | Construcción de la documentación, sin avisos propios | Propio (configuración) | Vigente, gate `docs` |
| `pytest` | Pruebas del producto y de los verificadores | Propio | Vigente, gate `tests` |
| `tools/verification/run_checks.py` | Las siete verificaciones en orden, con stop-on-error | Propio | Vigente |
| `tools/repository/check_commit_message.py` | Mensajes de commit (Tim Pope) | Propio | Vigente, hook `commit-msg` |
| `tools/repository/git_hooks.py` | Hooks `commit-msg` y `pre-push` | Propio | Vigente |
| `tools/research/android_17_absence_searches.sh` | Búsquedas de ausencia reproducibles | Instrumento de investigación | Nuevo; no es un gate |
| `tools/research/reference_inventory.py` | Correspondencia uno a uno de un inventario de referencia con el árbol de su commit | Instrumento de investigación (1.1.1) | Salidas 0, 1, 2; no es un gate |
| `tools/documentation/document_disposition.py` | Una fila por documento en la matriz de disposición; referencias y dependencias medidas | Instrumento de preparación (1.1.1) | Salidas 0, 1, 2; no es un gate |
| `run_checks.py --record` | Registro JSON de una ejecución de las siete verificaciones | Evidencia de cierre (1.1.1) | Opcional; no cambia el código de salida |
| Clon limpio | Reproducibilidad desde GitHub | Procedimiento manual de publicación | Ejecutado en cada cierre de instrucción |
| `check_rst_toctree.py`, `check_identifier_language.py`, `commit_identity.py`, `check_evidence_tracked.py` (Thyrox) | Ver el [análisis de Thyrox](../knowledge-base/research/thyrox-analysis.md) | Candidatos externos | `DEFER`; pendientes de la decisión sobre Thyrox |

## 2. Contrato de veredictos

Contrato analizado (instrucción 1.1.0, §51): `PASS` = 0 (sin incumplimientos), `FAIL` = 1 (incumplimiento demostrado), `REFUSED` = 2 (no se puede emitir veredicto).

| Verificador | 0 | 1 | 2 | Otros | Medido | Compatibilidad |
|---|---|---|---|---|---|---|
| `ruff` | Sin hallazgos | Hallazgos (también con un archivo inexistente) | Terminación anormal; opción inválida | — | Opción inválida → 2; archivo inexistente → 1 | Compatible, salvo el archivo inexistente, que se informa como fallo |
| `mypy` | Sin errores | Errores de tipos | Uso inválido o error fatal | — | Opción inválida → 2 | Compatible |
| `lint-imports` | Contratos respetados | Contratos rotos **o configuración ausente** | — | — | Sin configuración → 1 | **Incompatible**: un fallo del instrumento se ve como incumplimiento |
| `check_requirements_model.py` | Coherente | Incoherente | Falta una entrada canónica o la población está vacía | — | Raíz vacía → 2 (antes: traza y 1) | **Compatible desde esta instrucción** |
| `sphinx-build` | Construcción sin avisos | Avisos o errores con `-W` | Fuente inexistente; `conf.py` inválido | — | Ambos → 2 | Compatible |
| `pytest` | Todas pasan | Alguna falla | Interrumpida | 3 error interno, 4 uso inválido, **5 ninguna prueba recogida**, 6 demasiados avisos | Directorio sin pruebas → 5 | Compatible en espíritu: una población vacía no da 0 |
| `check_commit_message.py` | Válido | Inválido | — | — | Pruebas existentes | Compatible (no tiene casos de rechazo) |
| `run_checks.py` | Las siete pasan | Propaga el código de la primera que falla | Ídem | Ídem | Prueba `test_run_checks_stops_at_the_first_failure_with_its_code` | Conserva el código real; su resumen dice «FAILED (exit code N)» para cualquier N ≠ 0 |

**Decisión de esta instrucción:** el contrato no se impone sobre las herramientas de terceros, cuyos códigos no se controlan. Se adopta en los verificadores **propios** (ya lo cumple `check_requirements_model.py`) y se conserva el código real de cada herramienta en `run_checks.py`. Renombrar en el resumen el código 2 como `REFUSED` se evaluó y no se hizo: para `pytest` el 2 significa «interrumpida», y la etiqueta sería falsa. La regla que sí se adopta, tomada de Thyrox (`check_veredicto_de_gate.py`): **un rechazo nunca se convierte en 0**.

**Fallo del producto frente a fallo del instrumento:** un verificador que no puede leer su entrada, que encuentra una población vacía o que recibe una configuración inválida no ha medido el producto. Ese caso se distingue con el código 2 cuando el verificador es propio, y con la lectura de su salida cuando es de terceros (`lint-imports`).

## 3. Cobertura de cada verificador

| Verificador | Población esperada | Población encontrada (2026-11-27) | Exclusiones | Limitaciones | Evidencia |
|---|---|---|---|---|---|
| `check_requirements_model.py` | Documentos Markdown de `docs/source/` y `README.md`; 41 especificaciones; catálogos | 41 UC, 55 BR, 76 SUP, 28 D, 42 R, 133 FR | Material de terceros (informado aparte, 11 enlaces) | Comprueba estructura y consistencia, no significado; no comprueba duplicados en la lista de riesgos ni en el modelo de UC (repiten identificadores por diseño) | Salida «requirements model: OK», 0 enlaces rotos |
| `sphinx-build` | Todo `docs/source/` con sufijo `.md` | 207 documentos Markdown | `**/*.json` | Los avisos del material de terceros se cuentan sin fallar | Código 0 |
| `pytest` | `tests/` | 680 pruebas recogidas | 15 deseleccionadas: 10 `windows`, 5 `network` | No hay Windows real ni red externa | 665 satisfactorias (código 0) |
| `lint-imports` | Contratos de `pyproject.toml` | Los declarados | — | Configuración ausente da 1 (§2) | Código 0 |
| Hook `pre-push` | Commits nuevos de la publicación | Los de cada push | — | Depende de que el hook esté instalado (`git_hooks.py check`) | Salida de cada push |

## 4. Stop-on-error

- `run_checks.py` ejecuta cada herramienta con `subprocess.run` y lee su `returncode`: no hay tuberías que oculten el código. Se detiene en la primera que falla y termina con ese código.
- Las salidas de presentación (`tail`, `grep`) solo se usan después de conservar la salida completa y el código. Las búsquedas de esta instrucción guardan su código aparte ([búsquedas de ausencia](experiments/android-17-absence-searches.md)).
- Ante un fallo: identificar la causa, clasificarla (producto, instrumento o entorno), corregir dentro del alcance, repetir la comprobación pertinente y conservar la evidencia. Ejemplo de esta instrucción: las suites de Thyrox que fallaron por el clon superficial se clasificaron como fallo del entorno ([análisis de Thyrox, §4](../knowledge-base/research/thyrox-analysis.md#4-ejecución-de-pruebas-y-limitaciones)).

## 5. Verificación incremental e integral

| Nivel | Qué comprueba | Cómo se ejecuta | Cuándo basta |
|---|---|---|---|
| Local | Un cambio de código | `ruff`, `mypy` y las pruebas del módulo | Durante el desarrollo |
| Incremental | Un cambio acotado | La suite del componente tocado (por ejemplo, `pytest tests/tools/requirements/test_check_requirements_model.py`) | Entre commits intermedios |
| Documental | Un cambio de documentación | `check_requirements_model.py` y `sphinx-build -E -W` | Cambios solo de documentos |
| Estructural | Forma de los artefactos: identificadores, secciones, tablas generadas, correspondencias | `check_requirements_model.py`; los instrumentos de inventario y disposición | Cambios en catálogos o inventarios |
| Semántica | Significado de requisitos y afirmaciones | Revisión con los criterios de [FR](../requirements/functional-requirements.md#4-cualificación-preliminar-110) y el procedimiento de [ausencia](../knowledge-base/methodology/external-research.md#5-afirmaciones-de-ausencia) | No es automática |
| Integral | El estado completo | `run_checks.py` (siete verificaciones) | Antes de cada publicación |
| Publicación | Lo que se publica es lo verificado | Hook `pre-push` (mensajes, HEAD, árbol limpio, `run_checks.py`) y clon limpio | Cada push; clon limpio al cerrar |

La separación ya existe en la práctica; lo que faltaba era escribirla. Los niveles acotados no sustituyen al integral: el `pre-push` sigue ejecutando las siete verificaciones y no se debilita para ahorrar tiempo.

## 6. Lecciones aprendidas y controles

Relación: `Finding → Root Cause → Lesson Learned → Preventive Control → Verification → Evidence`. Las lecciones de origen son títulos de `kaupamex-docs` (`gestion/pm/*/lecciones-aprendidas/`, 51 inventariadas, ninguna leída completa) y docstrings de Thyrox. Solo se incluyen las que tienen **evidencia de aplicabilidad en ehangor**.

| Antecedente | Hallazgo en ehangor | Causa raíz | Lección | Control preventivo | Verificación | Evidencia |
|---|---|---|---|---|---|---|
| L-026 (código de salida enmascarado por una tubería) | Las primeras búsquedas de ausencia de la investigación de Android 17 usaban `head` y no conservaban el código (H-13) | Presentación mezclada con medición | El código y la salida completa se conservan antes de presentar | Script reproducible que imprime población, patrón y código | Ejecución repetida con salida idéntica | [Búsquedas de ausencia](experiments/android-17-absence-searches.md) |
| L-027 y L-006 (el cero de un instrumento no validado; un hueco afirmado sobre una búsqueda incompleta) | Dos afirmaciones de ausencia falsas corregidas (H-13) | Ausencia afirmada sin población ni instrumento validado | Toda ausencia declara población, patrón y alcance | [Procedimiento de ausencia](../knowledge-base/methodology/external-research.md#5-afirmaciones-de-ausencia) | Revisión semántica (no automatizable) | Las dos correcciones |
| `paths/reach.py` de Thyrox (una raíz vacía publicó «0 incumplidores») | El verificador del modelo terminaba con una traza ante una raíz vacía (H-14) | Población vacía no distinguida | Una población vacía rehúsa | Rechazo con código 2 | 4 pruebas negativas; caen al anular la guarda | `tests/tools/requirements/test_check_requirements_model.py` |
| `check-ids-duplicados.sh` de Thyrox (un identificador repetido resuelve al equivocado) | Un BR o un SUP repetido pasaba la verificación | Las definiciones se recogían en conjuntos | Los identificadores se comprueban únicos en su catálogo | `duplicate_definition_problems` | 3 pruebas caen al anular el control | Ídem |
| L-030 (el instrumento ya existía) | Antes de escribir el instrumento de ausencia se inspeccionó `check_absence_claim.py` de Thyrox | — | Mirar el árbol antes de crear un mecanismo | Paso «¿existe ya?» del procedimiento de repositorios | Revisión | [Análisis de Thyrox, §3](../knowledge-base/research/thyrox-analysis.md#3-mecanismos-inspeccionados) |
| L-028 y L-034 (gate existente que nadie corre) | — (control preventivo ya presente) | — | Un gate que no corre no es un control | `pre-push` ejecuta las siete verificaciones; `git_hooks.py check` | `test_a_commit_that_skipped_the_hook_cannot_be_published` | `tests/tools/repository/test_git_hooks.py` |
| L-025 (trabajo sin commit borrado) | Al empezar esta instrucción, la investigación de Android 17 seguía sin commit en una rama local | Trabajo de una sesión anterior sin preservar | Preservar pronto en una rama publicada | Commit y push de la rama antes de cualquier otra tarea | Estado recuperado y publicado | Commit `18a2de0` |
| `check_rst_sintaxis.py` de Thyrox (filtro de mensajes que ocultaba defectos) | — | — | Un filtro escrito a mano confirma su propio encuadre | La construcción falla con cualquier aviso propio; solo el material de terceros se cuenta aparte, por ruta | `test_a_broken_link_in_own_material_fails` | `tests/documentation/test_documentation_build.py` |
| `check_rst_toctree.py` (referencias rotas tras reorganizar) | Riesgo para la transición a RST | — | Una reorganización necesita un detector de entradas rotas y huérfanos | Sphinx con `-W` hoy; un detector propio antes de reorganizar ([estrategia documental, §5](../engineering/documentation-strategy.md#5-condiciones-para-migrar-y-para-retirar-originales)) | `test_a_document_outside_every_toctree_fails` | Ídem |
| L-021 (la métrica elegida decide la conclusión) | La cobertura de la referencia podía leerse como completa por tener un clon completo | Denominador implícito | Toda métrica declara su denominador | Tablas de cobertura con denominador explícito | Revisión | [Análisis de kaupamex-docs, §7](../knowledge-base/research/kaupamex-analysis.md#7-referencia-y-cobertura-110) |
| F-17 de la referencia (decisión de diseño catalogada como regla) | FR de ehangor con decisiones técnicas (FR-01.6 cita ADR-0006) | Mezcla de análisis y diseño | Un requisito no incorpora decisiones no aprobadas | Criterio de FR «independencia de decisiones no aprobadas» | Revisión semántica | [Criterios de FR](../requirements/functional-requirements.md#4-cualificación-preliminar-110) |
| H-DOCS-92 citado en `check_rst_referencias.py` (un PASS cierto sobre otro dominio) | — | — | Un verificador debe medir la población del producto, no otra | Cada verificador declara su población (§3) | Tabla del §3 | Este documento |

Una lección no se considera aplicada por estar escrita: las filas con control ejecutable tienen prueba; las que requieren interpretación tienen un procedimiento de revisión, no una expresión regular.

## 7. Pruebas negativas

| Defecto | ¿Se detecta? | Prueba |
|---|---|---|
| Identificadores duplicados | Sí, desde esta instrucción (UC, BR vigentes, SUP, D) | `test_a_business_rule_defined_twice_fails`, `test_a_supplementary_requirement_defined_twice_fails`, `test_two_specifications_with_the_same_number_fail` |
| Referencias rotas | Sí | `test_a_broken_link_fails`, `test_a_broken_anchor_fails`, `test_an_undefined_identifier_fails`, `test_a_cited_fr_must_exist` |
| Poblaciones vacías | Sí | `test_an_empty_root_is_refused_without_a_verdict`, `test_an_empty_use_case_population_is_refused`; pytest devuelve 5 sin pruebas |
| Poblaciones incompletas | Sí | `test_the_design_tables_cover_each_accepted_use_case_with_known_states`, `test_the_e3_plan_covers_each_pending_flow_once_with_acyclic_units` |
| Estados inconsistentes | Sí | `test_a_flow_without_a_mark_fails`, `test_each_planning_state_needs_its_justification`, `test_the_decision_register_lists_each_decision_once_with_a_known_state` |
| Relaciones inválidas | Parcial | `test_the_traceability_matrix_relates_each_use_case`; `VERIFIES` no se comprueba (H-07) |
| Errores de interpretación | No automatizable | Revisión semántica |
| Autoridades duplicadas | Parcial | Las tablas generadas impiden copias divergentes (`test_an_outdated_matrix_fails_until_it_is_regenerated`, `test_an_outdated_fr_catalog_fails_until_it_is_regenerated`) |
| Fallo de un gate | Sí | `test_run_checks_stops_at_the_first_failure_with_its_code`, `test_a_failing_gate_stops_the_push_and_keeps_its_exit_code` |
| Pérdida del código de salida | Sí | Las dos anteriores |
| Afirmación de ausencia no respaldada | No automatizable | Procedimiento de ausencia |
| Deriva entre estado declarado y real | Parcial | Secciones generadas comparadas con las versionadas; `test_publishing_a_commit_other_than_head_is_refused` |

## 8. Criterios de cualificación de un verificador

Un mecanismo nuevo o modificado se considera cualificado cuando:

1. Declara su responsabilidad, su población y sus cegueras.
2. Distingue «no hay incumplimientos» de «no pude medir».
3. Tiene pruebas positivas y negativas, y un **control de anulación**: al retirar el mecanismo caen exactamente las pruebas que dependen de él (aplicado a los dos cambios de esta instrucción).
4. No declara `PASS` sobre una población vacía.
5. Conserva su código de salida en la cadena que lo invoca.
6. Se ejecuta en el flujo (gate o hook): uno que nadie corre es documentación ejecutable, no un control.

## 9. Política de evidencia

Instrucción ehangor 1.1.1, §76. **No se versionan todas las salidas**, y **no se depende solo de archivos temporales fuera del repositorio**.

| Clase | Qué es | Dónde vive | Ejemplo |
|---|---|---|---|
| Durable | Respalda un estado vigente o una decisión y no se puede regenerar igual | Versionada en `quality/experiments/` o junto a su documento | Resultados de T33 en Windows; resultados de T42 |
| Reproducible | Se regenera con una orden versionada sobre un commit fijado | Se versiona la orden y el resumen; la salida completa solo si respalda una ausencia o es pequeña | Búsquedas de ausencia de Android 17; inventario de kaupamex-docs; matriz de disposición |
| Temporal | Útil durante el trabajo, sin valor después | Fuera del repositorio; no se cita | Salidas intermedias de una sesión |
| Histórica | Registro cerrado de una ejecución | Versionada, con su naturaleza declarada ([gestión de configuración, §5](../engineering/configuration-management.md#5-registros-históricos-55-y-56)) | Informes de sucesión |
| Generada | Calculada desde fuentes versionadas | Versionada **solo** como sección generada comprobada por un verificador | Tablas entre marcas |
| Descartable | Sin valor probatorio | No se conserva | Salida truncada para presentar |

**Una cita a evidencia temporal no vale como evidencia**: lo que respalda un estado se versiona o se puede regenerar con una orden versionada.

**Verificación de cierre.** Cada cierre de instrucción conserva un registro con los doce campos del §76:

| Campo | Cómo se obtiene |
|---|---|
| Commit examinado | `run_checks.py --record` (`commit`) |
| Mecanismo y orden | `checks[].name` y `checks[].command` |
| Entorno y versiones | `platform`, `python`, `tools`, `uv_lock_sha256` |
| Población y exclusiones | Las de cada verificador (§3); el registro **no** las repite |
| Fecha | `date_utc` |
| Código de salida y resultado | `checks[].exit_code`, `not_run`, `exit_code` |
| Referencia a la evidencia | Ruta del registro versionado |
| Integridad | `worktree_clean` (el árbol coincidía con el commit) y el historial de Git del registro |

El registro de cierre se versiona en `quality/experiments/` con la instrucción en su nombre: es evidencia histórica de una ejecución, no una autoridad. La comprobación desde un **clon limpio**, después de publicar, se registra igual.

**Registros de la 1.1.1:** [`closure-1-1-1-checks.json`](experiments/closure-1-1-1-checks.json), sobre `b8ee8f7` con el árbol limpio: siete verificaciones con código 0; `pytest` informó 691 pruebas satisfactorias y 15 deseleccionadas (10 `windows`, 5 `network`) en la misma ejecución. [`closure-1-1-1-clean-clone.json`](experiments/closure-1-1-1-clean-clone.json), desde un clon limpio de GitHub en `da8f949` (`main` publicado), con un entorno virtual nuevo: siete verificaciones con código 0; `pytest` informó 689 satisfactorias, 2 omitidas y 15 deseleccionadas. Las 2 omitidas son las de la build gestionada de ffmpeg, que un clon no trae porque no se versiona (ADR-0038); en el repositorio de trabajo la build está obtenida y pasan.

**Mecanismos existentes que lo permiten:** en ehangor, las secciones generadas, los instrumentos de `scripts/experiments/` y el registro de `run_checks.py`; en Thyrox, `check_evidence_tracked.py` (evidencia citada que existe y está versionada), clasificado `DEFER` ([análisis de Thyrox, §5](../knowledge-base/research/thyrox-analysis.md#5-contratos-providerconsumer-y-aplicabilidad)).

## 10. Controles de la instrucción 1.1.1

**Stop-on-error (§77):** los instrumentos nuevos se ejecutan sin tuberías y su código se lee directamente; las búsquedas de esta instrucción que usaron `grep -c` o `tail` lo hicieron para presentar, y las cifras que se citan se recontaron con la orden completa. `grep` y `git grep` devuelven 1 cuando no hay coincidencias: es un resultado esperado, no un fallo; un código mayor que 1 es un fallo del instrumento.

**Contrato de veredictos (§78):** los cuatro mecanismos nuevos o ampliados lo cumplen. La comprobación de cumplimiento del verificador falla con una tabla de obligaciones vacía; `reference_inventory.py` y `document_disposition.py` rehúsan con 2 ante una población vacía o ilegible.

**Controles de anulación (§79):**

| Corrección | Prueba discriminante | Anulación | Consecuencia observada |
|---|---|---|---|
| Estado del ámbito derivado de sus obligaciones | 5 pruebas de `test_check_requirements_model.py` | Devolver siempre `SATISFIED` | Fallaron exactamente esas 5; restaurado: 83 correctas |
| Correspondencia del inventario de referencia | 6 pruebas de `test_reference_inventory.py` | Anular la comprobación de correspondencia | Fallaron 2; restaurado |
| Destino obligatorio en la matriz de disposición | `test_a_move_without_target_fails` | Quitar la comprobación | Falló esa prueba; restaurado: 6 correctas |
| Código de salida en el registro de ejecución | `test_the_record_keeps_each_exit_code_and_what_did_not_run` | Escribir siempre 0 | Falló esa prueba; restaurado |

Ninguna expectativa de prueba se cambió para obtener un resultado satisfactorio.

**Eficiencia (§80):** durante el trabajo se ejecutaron verificaciones acotadas (formato, lint, tipos, la suite del componente y el verificador del modelo); las siete verificaciones completas se ejecutan antes de publicar y en el clon limpio.
