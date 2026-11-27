# Análisis de Thyrox

- **Responsabilidad:** evaluar Thyrox como posible proveedor (*Provider*) de mecanismos reutilizables de ingeniería, gobierno, verificación y continuidad para ehangor, sin presuponer que ehangor ya sea un consumidor (*Consumer*) cualificado.
- **Estado:** análisis estático y ejecución de seis suites, instrucción ehangor 1.1.0 (§26 a §30), 2026-11-27.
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
| De verificación | No; es la única candidata | Algunos gates podrían ejecutarse sobre ehangor (§5) |
| Documental | No | ehangor no cita Thyrox como autoridad |
| De distribución | No | — |
| De ejecución | **No, y no se introduce** | El producto final no depende de Thyrox (instrucción 1.1.0, §26) |

**Cómo se consume.** `install.sh` no copia ni descarga nada: escribe una línea `THYROX_ROOT=<ruta>` en el `.env` del consumidor y crea los directorios de estado que un clon no trae. Los envoltorios de `bin/` exportan `THYROX_ROOT` y `PYTHONPATH=src` y ejecutan el módulo de `src/verify/`. La resolución de rutas la centraliza `src/paths/reach.py` («las raíces del alcance, declaradas una vez»), porque una ruta copiada en cada gate apuntaba a una raíz vacía y publicaba «0 incumplidores».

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
| `check_declared_state_drift` | — | — | `NOT_EVALUATED` | No existe en el commit analizado |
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

## 6. Límites

- Clon superficial: no se pudo comprobar la historia ni ejecutar los controles positivos reales.
- Solo se ejecutaron seis suites; el resto de las pruebas se identificaron por nombre o por contenido.
- Las clasificaciones del §5 son preliminares: ninguna se ha cualificado con una integración real.
