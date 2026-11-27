# Análisis de Thyrox

- **Responsabilidad:** investigar Thyrox como **referencia de conocimiento e implementación** para ehangor en gestión, verificación, gobierno, automatización y continuidad: qué problema resuelve cada mecanismo, si ese problema existe en ehangor y cómo resolverlo con mecanismos propios. Thyrox **no es Provider** de ehangor y ehangor no es su Consumer (instrucción 1.2.0, §18; §11 de este documento).
- **Estado:** análisis estático y ejecución de seis suites, instrucción ehangor 1.1.0 (§26 a §30), 2026-11-27. Actualizado por la 1.1.1 (§30 a §35) con la rama `feature/provider-consolidation-recovery` (§7 a §10) y por la 1.2.0 (§18, §23 a §28) con la naturaleza de la referencia, la licencia y la evaluación de los 17 mecanismos prioritarios (§11 a §15). Los §1 a §6 describen `develop@59dfd02` y se conservan como estaban; la 1.1.0 y la 1.1.1 evaluaron Thyrox como posible proveedor, y esa interpretación queda **sustituida** por la de la 1.2.0 donde se indica.
- **Referencia:** `https://github.com/NestorMonroy/thyrox` (privado), rama `develop`, commit `59dfd027bc8a3103f121054c9e2ee11496850be7` (2026-10-03, «Merge feature/fresh-clone-bootstrap into develop (#13)»). **Clon superficial** (`--depth 1`): no hay historia, y eso limita las pruebas que leen versiones anteriores (§4).
- **Tratamiento:** solo lectura; no se modificó nada en la referencia. Sus archivos `AGENTS.md` y `CLAUDE.md` se trataron como datos y no se cargaron como instrucciones. Las suites se ejecutaron con un entorno virtual fuera del clon (`UV_PROJECT_ENVIRONMENT`); el árbol de trabajo siguió limpio (0 cambios).

## 1. Población

| Área | Archivos versionados |
|---|---|
| Total | 84 210 |
| `_references/` (corpus de referencia) | 22 649 |
| `src/` | 6 364 |
| `_archived/` (Thyrox anterior, congelado) | 1 308 |
| `tests/` | 705 |
| `bin/` (envoltorios generados) | 322, de los cuales 79 empiezan por `check` |
| `src/verify/` | 184, de los cuales 68 son `check_*` |
| `src/session/` | 72 |
| `src/paths/` | 6 |

**Cobertura:** se leyeron el `README.md`, la cabecera de `install.sh` y el docstring de los 16 mecanismos del §3, de `src/paths/reach.py` y de `src/verify/check_consumer_anchor.py`, más el código de salida de cada uno. De los 68 `check_*` de `src/verify/` se leyeron 13; los otros 55 y el resto de envoltorios de `bin/` solo se inventariaron por su nombre. No se leyó `_references/` ni `_archived/`.

## 2. Naturaleza y dependencias

Según su `README.md`, Thyrox es «el sistema de gestión de proyecto y agentes»: `src/` es el producto (mecanismos), `tests/` su suite y `.claude/` el estado de sesión. Los consumidores declarados son los repositorios `kaupamex-*`.

| Tipo de dependencia | ¿Existe para ehangor? | Fundamento |
|---|---|---|
| De desarrollo | No | ehangor no usa ningún mecanismo de Thyrox |
| De verificación | **No, y no se introduce** (1.2.0, §5 y §18) | La 1.1.0 la registró como «la única candidata» porque algunos gates podrían ejecutarse sobre ehangor (§5); la 1.2.0 la descarta: la verificación de ehangor usa solo mecanismos propios (§11) |
| Documental | No | ehangor no cita Thyrox como autoridad |
| De distribución | No | — |
| De ejecución | **No, y no se introduce** | El producto final no depende de Thyrox (instrucción 1.1.0, §26) |

**Cómo lo consumen sus consumidores declarados** (los repositorios `kaupamex-*`; ehangor no se instala así). `install.sh` no copia ni descarga nada: escribe una línea `THYROX_ROOT=<ruta>` en el `.env` del consumidor y crea los directorios de estado que un clon no trae. Los envoltorios de `bin/` exportan `THYROX_ROOT` y `PYTHONPATH=src` y ejecutan el módulo de `src/verify/`. La resolución de rutas la centraliza `src/paths/reach.py` («las raíces del alcance, declaradas una vez»), porque una ruta copiada en cada gate apuntaba a una raíz vacía y publicaba «0 incumplidores».

## 3. Mecanismos inspeccionados

Contrato común observado en los docstrings y en el código: modo informe con salida 0; `--strict` con salida 1 si hay incumplimientos; salida 2 cuando el gate no puede medir (en los que lo implementan). Cada docstring declara su métrica y sus cegueras («*Ciega a:*»).

| Mecanismo | Responsabilidad (según su docstring) | Interfaz | Dependencias | Pruebas | Específico de Kaupamex | Equivalente en ehangor |
|---|---|---|---|---|---|---|
| `check_rst_sintaxis.py` (411 líneas) | Sintaxis RST con el motor real de Sphinx y las extensiones de `conf.py`; nace de un filtro de mensajes que dio OK con cuatro defectos sembrados | `--strict`, `--quiet`, `--nuevos`; salidas 0, 2 | Sphinx instalado, `paths`, `conf.py` | Por contenido en `tests/verify/test_rst_gate_*.py` y otros; no ejecutadas | Raíz `source/` con `.rst` | La construcción de Sphinx con `-W` (en Markdown) |
| `check_rst_referencias.py` (218) | `:ref:` y `:doc:` sin destino en `source/**.rst`, replicando `docname_join` de Sphinx | `--strict`, `--quiet`; salidas 0, 1, 2 | `paths` | `tests/verify/test_consumer_root_gates.py`; no ejecutada | Raíz `source/`; solo `.rst` | Enlaces y anclas de `check_requirements_model.py` |
| `check_rst_toctree.py` (180) | Entradas de `toctree` rotas y documentos huérfanos no alcanzables desde `index.rst`; expande `:glob:` | `--strict`; raíz por argumento | `paths` | `tests/verify/test_check_rst_toctree.py`: **19 correctas, 0 fallos** | No, salvo la raíz | Avisos de Sphinx con `-W` (documento fuera de toctree) |
| `check_rst_convenciones.py` (295) | `:autor:` con el nombre de un agente; tablas simples en lugar de `list-table` | `--strict`, `--nuevos` | `paths`, git | Por contenido; no ejecutadas | **Sí**: autor canónico y forma de tabla de la referencia | No aplica (Markdown) |
| `check_veredicto_de_gate.py` (107) | Idioma de shell que convierte el rechazo (salida 2) en 0 (`${VAR:-0}`) | `--strict` | Ninguna | Por contenido; no ejecutadas | Raíces `.claude/scripts` y `.claude/hooks` | `run_checks.py` lee `returncode` en Python, la forma que este gate declara no medir |
| `check_githooks_activos.py` (138) | `core.hooksPath` fijado y con hooks ejecutables, en el proveedor y en cada clon | `--provider`, `--strict` | `paths`, git | `tests/verify/test-githooks-activos.sh`; no ejecutada | Lista de clones de la referencia | `git_hooks.py check` (hooks instalados en `.git/hooks`) |
| `commit_message.py` (196) | Ancho del cuerpo en puntos de código, no en bytes | Función y CLI | Solo biblioteca estándar | `tests/verify/test_commit_message.py`: **15 correctas, 0 fallos** | No | `check_commit_message.py` mide con `len()` de `str` (puntos de código) |
| `commit_identity.py` (228) | Identidad que git usaría (`git var GIT_AUTHOR_IDENT`) contra la declarada; remolques prohibidos | `--repo`, `--parse` | `paths`, git | `tests/verify/test_commit_identity.py`: **15 correctas, 0 fallos** | Parámetros `THYROX_COMMIT_*` | **No existe**: la identidad se fija por variables de entorno en cada commit, sin verificación |
| `check-ids-duplicados.sh` | Etiquetas `.. _h-<capa>-NNN:` duplicadas y citas de tarea colgantes | `--strict`, `--solo-etiquetas` | Tablero de tareas | `tests/verify/test_pre_push.sh`; no ejecutada | **Sí**: etiquetas de hallazgos y tablero | Desde esta instrucción, `duplicate_definition_problems` de `check_requirements_model.py` |
| `check_evidence_tracked.py` (186) | La evidencia citada existe **y** está versionada | `--strict`, `--write-baseline` | git | `tests/verify/test-evidence-tracked.sh`; no ejecutada | Raíces de evidencia (`.claude/eventos/`…) | Parcial: los enlaces a evidencia se comprueban en disco; que estén versionados lo comprueba el clon limpio, no un gate |
| `check_generator_determinism.py` (177) | Un generador de eventos no toma el instante del reloj | `--strict` | `paths` | `tests/verify/test-generator-determinism.sh`; no ejecutada | Generadores de eventos de la referencia | Implícito: las tablas generadas se comparan con las versionadas, lo que fallaría si no fueran deterministas |
| `check_declared_state_drift` | — | — | — | — | — | **No existe en este commit**: 0 archivos con ese nombre; «declared state» aparece en 6 archivos de otros dominios |
| `check_absence_claim.py` (257) | Comentarios TypeScript que afirman la ausencia de un símbolo, contra los `export` del árbol; veredictos `UPHELD`, `FALSE`, `UNDECIDABLE` | `--strict`, `--root` | Ninguna | `tests/verify/test_check_absence_claim.py`: **16 correctas, 3 fallos** (§4) | No | Otro eje: el [procedimiento de ausencia](../methodology/external-research.md#5-afirmaciones-de-ausencia) cubre afirmaciones de investigación |
| `check_premise_drift.py` (162) | Cambios de veredicto de las premisas de las fichas de tarea contra una línea base escrita a propósito | `--write-baseline`, `--strict`; salida 2 | Detector de premisas | `tests/verify/test-premise-drift.sh`; no ejecutada | **Sí**: fichas de tarea | No existe |
| `check_test_home_isolation.py` (83) | Suites que exportan claves globales de directorios sin aislarlas | `--repo` | git | `tests/verify/test_check_test_home_isolation.py`: **8 correctas, 1 fallo** (§4) | Claves `THYROX_*` | `tests/real_environment_guard.py` y su prueba |
| `check_identifier_language.py` (785) | Identificadores en inglés y comentarios en español, por AST y léxico; línea base y raíces son parámetros del consumidor | `--write-baseline` | `paths`, módulos de `verify` | `tests/verify/test_identifier_language.py`: **25 correctas, 0 fallos** (más 4 suites relacionadas, no ejecutadas) | No; parametrizado por consumidor | No existe como gate: Ruff y la revisión |

## 4. Ejecución de pruebas y limitaciones

Seis suites se ejecutaron con el intérprete del entorno aislado, `THYROX_ROOT` y `PYTHONPATH=src`. Primero se intentó con `pytest`, que no está en las dependencias de Thyrox (sus suites son guiones que se ejecutan con `python3`, según su `README.md`).

| Suite | Resultado | Clasificación de los fallos |
|---|---|---|
| `test_commit_message.py` | 15 / 15 | — |
| `test_commit_identity.py` | 15 / 15 | — |
| `test_check_rst_toctree.py` | 19 / 19 | — |
| `test_identifier_language.py` | 25 / 25 | — |
| `test_check_absence_claim.py` | 16 / 19 | Los 3 fallos son el «control positivo real», que lee de git la cabecera anterior de un archivo; el clon superficial no tiene esa historia. **Fallo del entorno, no del mecanismo** |
| `test_check_test_home_isolation.py` | 8 / 9 | El fallo es otro control positivo real que lee una versión anterior de una suite. Misma causa |

## 5. Contratos Provider–Consumer y aplicabilidad

**Sustituido por la 1.2.0.** Este apartado conserva la evaluación de la 1.1.0, que planteó la relación como Provider–Consumer: las condiciones «Thyrox en disco», «decidir si Thyrox será dependencia de verificación» y la candidatura a `INTEGRATE` **no están vigentes**. La naturaleza vigente está en el §11 y las clasificaciones vigentes en el §13 y en la [matriz de aplicabilidad](applicability-matrix.md).

| Mecanismo | Condiciones que exige al consumidor | Generalizable | Clasificación preliminar | Justificación y condición de adopción |
|---|---|---|---|---|
| `check_rst_toctree.py` | Thyrox en disco (`THYROX_ROOT`); árbol RST con `index.rst` | La lógica (entradas rotas, huérfanos, `:glob:`) | `DEFER` | Útil solo cuando ehangor tenga documentos RST ([estrategia documental](../../engineering/documentation-strategy.md)). Hoy Sphinx con `-W` cubre los huérfanos en Markdown |
| `check_rst_referencias.py`, `check_rst_sintaxis.py` | Ídem; `source/` | La idea de replicar la resolución de Sphinx | `DEFER` | Ídem; dependen de una raíz `source/` que ehangor no tiene (`docs/source/`) |
| `check_rst_convenciones.py` | Canon de autor de la referencia | Poco | `NOT_APPLICABLE` | Convenciones propias de Kaupamex |
| `check_veredicto_de_gate.py` | Gates de shell | La regla «un rechazo no es un cero» | `NOT_APPLICABLE` como gate; la regla se adopta en el [modelo de verificación](../../quality/verification-model.md#2-contrato-de-veredictos) | ehangor no tiene consumidores de gates en shell |
| `check_githooks_activos.py` | `core.hooksPath` | — | `PRESERVE` (mecanismo propio) | ehangor instala los hooks en `.git/hooks` y los comprueba con `git_hooks.py check` |
| `commit_message.py` | Ninguna | Sí | `PRESERVE` | El validador propio ya mide en puntos de código |
| `commit_identity.py` | Declarar la identidad en parámetros del entorno; Thyrox en disco | Sí | `DEFER` | Cubriría una brecha real (la identidad no se verifica). Adoptarlo exige decidir si Thyrox será dependencia de verificación (decisión pendiente) |
| `check-ids-duplicados.sh` | Etiquetas `h-<capa>`, tablero | La idea | `ADAPT` (realizado) | ehangor implementó su propio control sobre sus catálogos, con pruebas y control de anulación |
| `check_evidence_tracked.py` | Raíces de evidencia | Sí | `DEFER` | El clon limpio ya lo detecta al publicar; un gate lo adelantaría |
| `check_generator_determinism.py` | Generadores con `RUN_ID` | Poco | `NOT_APPLICABLE` | ehangor no tiene generadores de eventos con instante |
| `check_declared_state_drift` | — | — | `NOT_EVALUATED` en `develop` | No existe en `develop@59dfd02`; existe en la rama de recuperación (§9) |
| `check_absence_claim.py` | Código TypeScript | La idea del veredicto «indecidible» | `NOT_APPLICABLE` como gate; la idea se recoge en el procedimiento de ausencia | ehangor es Python y sus afirmaciones de ausencia están en documentos |
| `check_premise_drift.py` | Fichas de tarea | La diferencia contra una línea base explícita | `DEFER` | Posible base de una comprobación de deriva entre estado declarado y real |
| `check_test_home_isolation.py` | Claves `THYROX_*` | La regla | `PRESERVE` (mecanismo propio) | `real_environment_guard.py` ya impide que las pruebas toquen el entorno real |
| `check_identifier_language.py` | Thyrox en disco; línea base y raíces del consumidor | Sí, por diseño | `DEFER` | Es el candidato más claro a `INTEGRATE`: el mecanismo es del proveedor y los parámetros del consumidor. Requiere la misma decisión que `commit_identity.py` |

**Incompatibilidades registradas**, sin modificar Thyrox:

| Incompatibilidad | Clasificación |
|---|---|
| Los gates RST suponen la raíz `source/`; ehangor usa `docs/source/` | Configuración del consumidor (se resolvería con `paths`) |
| Los gates que dependen de `paths` necesitan `THYROX_ROOT` y el árbol de Thyrox en disco | Condición de instalación del consumidor |
| Las suites con control positivo real necesitan la historia de git | Limitación del entorno (clon superficial) |

**Decisión pendiente (requiere aprobación humana):** si Thyrox será una dependencia de verificación de ehangor. Hasta que se decida, ningún mecanismo pasa a `INTEGRATE`, y no se copia ningún script.

**Resuelta por la instrucción 1.2.0 (§5 y §18):** Thyrox no será dependencia de ejecución, construcción, gestión ni verificación de ehangor, y `INTEGRATE` no se conserva con el significado de dependencia permanente (§11).

## 6. Límites

- Clon superficial: no se pudo comprobar la historia ni ejecutar los controles positivos reales.
- Solo se ejecutaron seis suites; el resto de las pruebas se identificaron por nombre o por contenido.
- Las clasificaciones del §5 son preliminares: ninguna se ha cualificado con una integración real.

## 7. Rama `feature/provider-consolidation-recovery` (1.1.1, §31)

**Ramas remotas** (`git ls-remote --heads`, 2026-11-27): 55. `develop` sigue en `59dfd027bc8a3103f121054c9e2ee11496850be7`: **no hubo cambios en `develop`** desde la 1.1.0.

| Dato | Valor |
|---|---|
| Rama | `feature/provider-consolidation-recovery` |
| Commit | `5bc5c6b295c8b698eb036af748a14dfc45044807` (2026-11-25, «Publish phase 3 recovery, security and contracts») |
| Base común con `develop` | `59dfd02`: la rama parte de `develop` |
| Adelanto y atraso | 9 891 commits por delante, 0 por detrás |
| Primer y último commit de primer padre | 2026-03-25 y 2026-11-25 |
| Diferencia con `develop` | 51 872 archivos, +6 768 910 / −17 530 líneas |
| Obtención | `git fetch` de esa sola rama sobre el clon existente; no se cambió de rama ni se modificó el árbol de trabajo |

**Relación con las demás ramas** (todas obtenidas con `git fetch` el 2026-11-27): de las 55 ramas, **52 son antecesoras** de la rama de recuperación (`git merge-base --is-ancestor`), entre ellas `develop` y `main`; las 3 restantes son `archive/worktree-agent-*` (2026-09-30, sin `src/verify/`). `main` (2026-03-28) no tiene `src/verify/`. Ninguna otra rama tiene más archivos en `src/verify/` que la de recuperación (203; las demás, 184 o menos). **Referencia seleccionada** para esta actualización: la rama de recuperación, porque contiene todas las ramas publicadas salvo las archivadas; para comparar con la 1.1.0, `develop@59dfd02`. Que la rama contenga a las demás no demuestra que sus mecanismos estén cualificados.

**Estado publicado:** la rama existe en el remoto y no está integrada en `develop`; no hay etiquetas que la marquen como publicación.

**Cobertura:** la diferencia es demasiado grande para leerla. Se compararon los árboles de `src/verify/` y `bin/`, se leyó `src/paths/reach.py` en sus puntos de resolución de raíces y los docstrings de los seis mecanismos del §9, y se ejecutaron tres suites. El resto de la diferencia **no se examinó**.

## 8. Poblaciones recalculadas (1.1.1, §32)

Medidas con `git ls-tree -r` sobre cada referencia; se cuenta por nombre de archivo, sin leer el contenido.

| Población | `develop@59dfd02` | Rama de recuperación | Diferencia |
|---|---|---|---|
| Archivos versionados | 84 210 | 133 964 | +49 754 |
| `src/verify/` | 184 | 203 | +19 |
| `check_*` en `src/verify/` | 68 (67 `.py` y 1 `.sh`) | 79 | +11 |
| `bin/check*` | 79 | 90 | +11 |
| Directorios de primer nivel | 10 | 12 (`.agents`, `.thyrox`) | +2 |

Las cifras de `develop` coinciden con las del §1. En `src/verify/` y `bin/` la rama **añade** 64 rutas y **elimina** 1 (`bin/podman_capabilities`). Los 11 `check_*` nuevos son: `check_baseline_paths`, `check_claimed_paths`, `check_cross_family_home_filter`, `check_declared_state_drift`, `check_env_declared_unread`, `check_execute_now`, `check_exported_function_params`, `check_integration_scope`, `check_job_runs_declared`, `check_python_bootstrap` y `check_same_stem_code`.

## 9. Mecanismos priorizados (1.1.1, §33)

Prioridad por cercanía a una necesidad registrada de ehangor (estados declarados, rutas, raíz documental), no por novedad.

| Mecanismo | Responsabilidad (docstring) | Interfaz | Dependencias | Pruebas (ejecutadas aquí) | Necesidad de ehangor |
|---|---|---|---|---|---|
| `check_declared_state_drift.py` (138 líneas) | Lista **candidatos**, no defectos: hallazgos `documentado` dentro de iniciativas terminales y casillas sin marcar en tareas de iniciativas cerradas | `--root`; salidas 0, 1 y 2 (sin `source/gestion/pm`) | `source/gestion/pm/*/iniciativas/*` | `test_check_declared_state_drift.py`: **7 correctas** | Deriva entre estado declarado y real: la matriz de cumplimiento la resuelve derivando el estado del ámbito |
| `check_baseline_paths.py` (129) | Las rutas congeladas en una línea base siguen resolviendo: `resolves`, `retargetable` o `inert`; solo informa | Raíz del consumidor | Líneas base del proveedor | `test_check_baseline_paths.py`: **4 correctas** | Dependencias de rutas al mover documentos ([gestión de configuración](../../engineering/configuration-management.md)) |
| `check_same_stem_code.py` (97) | Dos archivos de código con el mismo *stem* en un directorio | Árbol versionado | git | `test_same_stem_code.py` (guion propio, no pytest): **10 correctas, 0 fallos** | Baja: ehangor no mezcla extensiones de código en un directorio |
| `check_claimed_paths.py` (124) | Rutas reclamadas por otro dueño en el registro de coordinación | Registro `claims.jsonl` | Coordinación de varios trabajadores | No ejecutada | No aplica: un solo trabajador |
| `check_execute_now.py` (100) | Coherencia de dos campos de un banco de trabajo | Bancos | Convenciones de Thyrox | No ejecutada | No aplica |
| `check_integration_scope.py` (169) | El commit de una integración solo lleva lo declarado por sus ítems | Manifiestos en el directorio de git | `pool_integrate` | No ejecutada | La idea coincide con la separación de cambios por responsabilidad; el mecanismo no aplica |

Ejecución: `git archive` de `src/` y `tests/verify/` de la rama a un directorio temporal fuera del clon, entorno virtual nuevo con solo `pytest`, `PYTHONPATH=src`. El clon no se modificó.

**Mecanismos del §3 en la rama** (`git diff develop..rama`, por archivo):

| Estado | Mecanismos |
|---|---|
| Sin cambios | `check_rst_sintaxis`, `check_rst_referencias`, `check_rst_toctree`, `check_rst_convenciones`, `commit_message`, `check-ids-duplicados.sh`, `check_evidence_tracked`, `check_generator_determinism`, `check_absence_claim`, `check_premise_drift`, `check_test_home_isolation`, `runner` |
| Modificados | `commit_identity` (+168: revisa cada commit nuevo de un *push*, incluidas ramas nuevas, y sale 2 si el rango no se resuelve), `check_veredicto_de_gate` (+73 −17: mide también los guiones del proveedor), `check_githooks_activos` (+12 −9), `check_identifier_language` (+6 −1: vocabulario técnico), `registry` (+43), `src/paths/reach.py` (+171 −26) |

**Suites del §4 repetidas sobre la rama**, con la misma extracción (son guiones con su propio recuento, no pruebas de pytest):

| Suite | 1.1.0 sobre el clon de `develop` | 1.1.1 sobre la extracción de la rama |
|---|---|---|
| `test_check_rst_toctree.py` | 19 correctas | 19 correctas |
| `test_commit_message.py` | 15 correctas | 15 correctas |
| `test_commit_identity.py` | 15 correctas | 15 correctas |
| `test_check_absence_claim.py` | 16 correctas, 3 fallos | 16 correctas, 3 fallos |
| `test_check_test_home_isolation.py` | 8 correctas, 1 fallo | 8 correctas, 1 fallo |
| `test_identifier_language.py` | 25 correctas | **24 correctas, 1 fallo** («la familia no excusa a otro prefijo (lista_en)») |

La extracción de `develop` con el mismo método da también 24 y 1 en la última suite. La diferencia con la 1.1.0 aparece, por tanto, al cambiar de clon a extracción, no al cambiar de rama; **su causa no se investigó**.

**Mecanismos fuera de `src/verify/`** inventariados por nombre en la rama: `.githooks/` (`commit-msg`, `post-commit`, `pre-commit`, `pre-push`) y `src/hooks/` (detectores para un agente, como `detect_rst_validation.py`, `detect_irreversible_operation.py` o `detect_history_comment.py`). Son ganchos del flujo de trabajo de un agente sobre Thyrox, no verificadores de un consumidor; no se leyeron.

**Temas prioritarios del §33 sin mecanismo nuevo en la rama:** stop-on-error, nomenclatura, gestión de configuración y continuidad siguen cubiertos solo por lo inventariado en la 1.1.0; no se buscó más allá de los nombres de archivo.

## 10. Resolución de la raíz documental (1.1.1, §34)

**Hecho comprobado en el código de la rama:** ningún mecanismo elige entre `docs/source/`, `docs/` y `doc/`. `reach.consumer_root()` resuelve la raíz **del consumidor** (por `THYROX_CONSUMER`, por el archivo de entorno o ascendiendo hasta un marcador), y cada verificador documental le **añade un `source` fijo**. Buscando el literal `'source'` o `"source"` en `src/verify/check_*.py` aparecen los mismos 10 verificadores en `develop` y en la rama:

`check_cifra_de_artefacto_vivo`, `check_doc_citations`, `check_error_catalog`, `check_evidence_tracked`, `check_meta_timestamps`, `check_rst_convenciones`, `check_rst_referencias`, `check_rst_sintaxis`, `check_rst_toctree` y `check_vocabulario_prosa`.

| Raíz documental de ehangor | Comportamiento según el código leído |
|---|---|
| `docs/source/` (actual) | Funcionaría declarando como consumidor el directorio `docs/`: `docs/` + `source` = `docs/source/` |
| `docs/` sin `source/` | No hay configuración que lo exprese: la raíz siempre termina en `source` |
| `doc/` sin `source/` (dirección de la 1.1.1) | Ídem. Solo `check_rst_toctree` acepta la raíz como argumento posicional y la usaría sin `source`; `check_error_catalog` acepta `--root`, pero le añade `source/gestion/pm` |

**Corrección a la 1.1.0:** el §5 clasificó la raíz `source/` como «configuración del consumidor (se resolvería con `paths`)». Para `docs/source/` es cierto; para la raíz objetivo `doc/` no lo es: haría falta un cambio en el proveedor. Esa diferencia se registra como incompatibilidad, sin proponer un cambio a Thyrox. **Desde la 1.2.0** no es una incompatibilidad que resolver en Thyrox: la misma responsabilidad se resuelve dentro de ehangor con un mecanismo propio que recibe la raíz como argumento (§14). Los términos «consumidor» y «proveedor» de este apartado son los del código de Thyrox (`consumer_root()`), no una relación de ehangor.

**Aplicabilidad actualizada:** las clasificaciones del §5 no cambian, salvo `check_declared_state_drift` (`NOT_APPLICABLE` como gate, porque mide la estructura de iniciativas de la referencia; su idea de «candidato, no veredicto» queda registrada) y `check_baseline_paths` (`DEFER`, ligado a la migración documental). La decisión pendiente sobre Thyrox como dependencia de verificación sigue abierta. *(Nota de la 1.2.0: la decisión quedó resuelta en sentido negativo; las clasificaciones vigentes están en el §13.)*

## 11. Naturaleza de la referencia (1.2.0, §18 y §22)

**Thyrox es una referencia de conocimiento e implementación para ehangor. No es su Provider, y ehangor no es su Consumer.** Esta decisión de la instrucción 1.2.0 sustituye la interpretación de la 1.1.0 (§26 a §30, «contratos Provider–Consumer») y de la 1.1.1 (§30 y §95, «ehangor no se declara consumidor cualificado», con la decisión pendiente de si Thyrox sería dependencia de verificación).

| Queda sustituido | Vigente desde la 1.2.0 |
|---|---|
| Relación Provider–Consumer | Relación de investigación: Thyrox se lee para comprender problemas, contratos, pruebas y limitaciones |
| Instalación de Thyrox (`THYROX_ROOT`, `install.sh`) | Ningún mecanismo de ehangor necesita un clon, una ruta, un entorno ni la configuración de Thyrox |
| Ejecutar sus gates con un contrato externo permanente | Un problema demostrado en ehangor se resuelve con un mecanismo propio, versionado y probado en ehangor (§14) |
| Acceder a su repositorio para verificar ehangor | La verificación de ehangor usa su repositorio, sus dependencias declaradas, su configuración y sus pruebas |
| Cambiar Thyrox para necesidades de ehangor (la raíz `source/` del §10) | La responsabilidad se resuelve dentro de ehangor; Thyrox no se modifica |
| Depender de su coordinación, identidad o ejecución | Ni coordinación, ni sesiones, ni agentes: ehangor no construye una plataforma equivalente (§28 de la instrucción) |

**Autoridades que contenían la interpretación** (búsqueda `git grep -n -i -e provider -e consumer -e "dependencia de verificación" -e INTEGRATE -e thyrox -- docs/source` sobre `cf43cf5`, leída coincidencia por coincidencia; se descartaron las de otro significado, como el *consumer* del vocabulario del producto o `JsChallengeProvider` de yt-dlp):

| Autoridad | Qué decía | Corrección |
|---|---|---|
| Este análisis | Responsabilidad «posible proveedor»; §2 «De verificación: la única candidata»; §5 contratos y condiciones de adopción; §10 «cambio en el proveedor» | Responsabilidad sustituida; notas en §2, §5 y §10; §11 a §15 |
| [Matriz de aplicabilidad](applicability-matrix.md) | `INTEGRATE` = «consumo mediante una interfaz existente»; aprobaciones «Pendiente (decisión sobre Thyrox)» en 28, 31, 32, 39 y 41; condición «Thyrox como dependencia de verificación» en 28; «candidato más claro a `INTEGRATE`» en 32 | Vocabulario de la 1.2.0 y reclasificación con justificación |
| [Inventario de referencias](reference-inventory.md) | Uso «posible proveedor de mecanismos de verificación» | Uso como referencia de conocimiento e implementación |
| [Modelo de productos de trabajo, §6](../methodology/work-product-model.md#6-contraste-con-las-fuentes-investigadas-111-64) | «Sus mecanismos como dependencia (decisión pendiente)» | Fuera del alcance de este frente: cambio propuesto al integrador |
| [Plan de continuidad](../../project-management/continuity-plan.md) | Decisión 1 «¿Thyrox dependencia de verificación?» y condición de la recomendación | Ídem |
| [Estrategia documental](../../engineering/documentation-strategy.md) | «Posibles gates de Thyrox»; «`check_rst_toctree.py` de Thyrox es el candidato si se decide consumirlo» | Ídem; el detector ya es propio (§14) |
| [Trazabilidad, H-26](../../requirements/traceability.md#6-solicitudes-de-cambio-y-hallazgos) | «Configuración del consumidor», «sin cambiar el proveedor» | Ídem |

Los registros históricos (informes de `project-management/succession/` y las obligaciones de la 1.1.0 y la 1.1.1 de la matriz de cumplimiento) **no se reescriben**: conservan la interpretación como procedencia.

**Referencias que siguen siendo necesarias solo para investigar:** Thyrox (este análisis), `kaupamex-docs` ([inventario](kaupamex-inventory.md)) y el código fuente de Sphinx ([análisis](sphinx-analysis.md)). Sphinx como **herramienta** instalada (grupo `docs` de `pyproject.toml`) es otra cosa: es una dependencia de construcción declarada de ehangor, no una referencia ([investigación externa, §9](../methodology/external-research.md#9-naturaleza-común-de-las-referencias-120-19)).

