# Inventario de mecanismos

- **Responsabilidad:** autoridad persistente sobre los mecanismos ejecutables y las automatizaciones propias del repositorio: qué existe, qué contrato cumple cada uno, quién lo invoca, qué responsabilidades mezclaba, qué disposición recibió y dónde está. Incluye la matriz de responsabilidades internas del verificador del modelo de requisitos y la organización de `tools/`, `scripts/` y `.githooks/`.
- **Estado:** establecido en la instrucción ehangor 1.2.0 (§29 a §50, §82, §107), 2026-11-27, sobre la base `cf43cf5`; ampliado en la 1.2.1 (§62 a §83, §116), 2026-11-28, con la infraestructura de lectura RST (§12), la reconciliación de las responsabilidades mezcladas (§13) y la organización (§14). Se mantiene cuando un mecanismo se crea, se traslada, se divide o se retira; no se crea un inventario por instrucción.
- **Fuentes:** el árbol versionado (`git ls-files`), el código de cada mecanismo y sus pruebas. Las tablas están escritas a mano: ningún generador las mantiene. Las cifras citan la orden que las produjo.
- **Relación:** el [modelo de verificación](../quality/verification-model.md) explica qué garantiza cada verificador, sus gates, su cobertura y sus controles de anulación; el [caso de desarrollo](development-case.md) dice cómo se usan las herramientas.

## 1. Método y población

Población: todos los archivos versionados que se ejecutan o que configuran una ejecución, no solo `scripts/`. Se examinaron `git ls-files` completo (fuera de `docs/source/`), los puntos de entrada de `pyproject.toml` (`[project.scripts]`), las secciones de configuración de herramientas (`[tool.ruff]`, `[tool.mypy]`, `[tool.pytest.ini_options]`, `[tool.importlinter]`, `[tool.uv]`), los `conftest.py`, los hooks (`scripts/hooks/` en `cf43cf5`, la instalación en `.git/hooks`), los archivos `.ps1` y `.sh`, y `docs/source/conf.py`. No hay `Makefile`, CI (`.github/`) ni otros puntos de entrada.

**Regla de conteo.** Un **mecanismo** tiene un punto de entrada propio o lo ejecuta automáticamente otra herramienta (Git, pytest, Sphinx, `run_checks.py`). Un **módulo de apoyo** solo lo importan mecanismos. Con esa regla, en `cf43cf5` había **27 mecanismos** y 2 módulos de apoyo; tras la 1.2.0 había **29 mecanismos** (se añaden `check_compliance.py`, separado del verificador del modelo, y `check_toctree.py`) y **6 módulos de apoyo**. **Corrección (auditoría de la 1.2.1, C3):** la tabla del §3 omitía `tools/documentation/check_toctree.py`, por lo que el recuento publicado era 28; se añade como D2. Tras la 1.2.1 hay **32 mecanismos** (D3 `check_links.py`, V4 `requirements_sources.py` y D4 `check_report_identity.py`) y **16 módulos de apoyo** (se añaden `document_structure.py`, `markdown_reader.py`, `rst_reader.py`, `source_documents.py`, `decision_register.py`, `iteration_plan.py` y los cuatro módulos de la matriz de cumplimiento: `compliance_vocabulary.py`, `compliance_changes.py`, `compliance_criteria.py`, `compliance_metrics.py`).

## 2. Distinciones conceptuales (§31)

| Concepto | Responsabilidad | Ejemplo en ehangor |
|---|---|---|
| Script | Forma de implementación de una operación | `scripts/acquire_ffmpeg.py`, `.githooks/pre-push` |
| Tool | Instrumento que ofrece una capacidad | `tools/requirements/check_requirements_model.py` |
| Command | Interfaz con la que se usa una capacidad | `uv run python -m tools.verification.run_checks`, `uv run ehangor` |
| Gate | Condición de control | Los siete de `run_checks.py` (`format` … `tests`) |
| Verifier | Comprueba una condición y emite veredicto | `check_compliance.py`, `ruff`, `lint-imports` |
| Generator | Produce una representación derivada | `--write` del verificador del modelo (matriz de completitud, catálogo de FR, trazabilidad) |
| Experiment | Instrumento de investigación o cualificación | `tools/experiments/process_tree_termination.py` |
| Procedure | Secuencia documentada de actividades | Procedimiento de commit y publicación del caso de desarrollo |
| Evidence | Resultado que respalda una afirmación | Registro de `run_checks.py --record`; resultados de T33 |
| State | Situación de una entidad o ejecución | `core.hooksPath` local; `state/` del producto (excluido de Git) |

Un mismo mecanismo puede ser script, ofrecer un comando, actuar como verificador y participar en un gate: `check_compliance.py` es las cuatro cosas. Su ubicación responde a su responsabilidad principal (aquí, gobierno).

## 3. Inventario

`U` = lo invoca una persona; `M` = solo lo invocan otros mecanismos.

| Id | Mecanismo (ubicación vigente) | Tipo | Ámbito (§30) | Invocación |
|---|---|---|---|---|
| P1 | `ehangor` (`[project.scripts]` → `ehangor/__main__.py:main`; también `python -m ehangor`) | Command del producto | Producto | U |
| S1 | `scripts/acquire_ffmpeg.py` | Command operativo | Dependencias externas | U |
| S2 | `scripts/windows/validation_campaign.ps1` | Procedure ejecutable | Validación del producto | U (Windows) |
| V1 | `tools/verification/run_checks.py` | Orquestador de gates | Herramientas | U; M (`pre-push`, campaña S2) |
| V2 | `tools/requirements/check_requirements_model.py` (con `decision_register.py` e `iteration_plan.py`) | Verifier y generator | Herramientas (requisitos) | U; M (gate `requirements`) |
| V4 | `tools/requirements/requirements_sources.py` | Biblioteca de extracción y comparador de representaciones | Herramientas (requisitos) | U (comparación); M (V2) |
| V3 | `tools/governance/check_compliance.py` | Verifier y generator | Herramientas (gobierno) | U; M (gate `requirements`) |
| D1 | `tools/documentation/document_disposition.py` | Verifier y generator | Herramientas (documentación) | U; M (gate `docs`, solo verificación) |
| D2 | `tools/documentation/check_toctree.py` | Verifier | Herramientas (documentación) | U |
| D3 | `tools/documentation/check_links.py` | Verifier | Herramientas (documentación) | U; M (gate `docs`) |
| D4 | `tools/documentation/check_report_identity.py` | Verifier | Herramientas (documentación) | U; M (gate `docs`) |
| R1 | `tools/repository/check_commit_message.py` | Verifier | Herramientas (repositorio) | U; M (R2) |
| R2 | `tools/repository/git_hooks.py` | Dispatcher, activación y política de hooks | Herramientas (repositorio) | U (`install`, `check`); M (R3, R4) |
| R3 | `.githooks/commit-msg` | Punto de entrada de Git | Herramientas (repositorio) | M (Git) |
| R4 | `.githooks/pre-push` | Punto de entrada de Git | Herramientas (repositorio) | M (Git) |
| R5 | Activación de hooks (`core.hooksPath` local; antes copias en `.git/hooks`) | State | Gestión operativa | M (Git) |
| I1 | `tools/research/reference_inventory.py` | Verifier y generator de investigación | Investigación | U |
| I2 | `tools/research/predecessor_disposition.py` | Generator de investigación | Investigación | U |
| I3 | `tools/research/android_17_absence_searches.sh` | Experiment de investigación | Investigación | U |
| E1 | `tools/experiments/architecture_inventory.py` | Experiment | Investigación | U |
| E2 | `tools/experiments/requirements_qualification.py` | Experiment | Investigación | U |
| E3 | `tools/experiments/process_tree_termination.py` | Experiment | Investigación | U; M (S2) |
| E4 | `tools/experiments/execution_alternatives.py` | Experiment | Investigación | U |
| C1 | `[tool.ruff]` de `pyproject.toml` | Configuración de verifier | Herramientas | M (gates `format`, `lint`) |
| C2 | `[tool.mypy]` | Configuración de verifier | Herramientas | M (gate `types`) |
| C3 | `[tool.importlinter]` (14 contratos) | Configuración de verifier | Herramientas | M (gate `architecture`) |
| C4 | `[tool.pytest.ini_options]` (marcadores `windows`, `network`, que el gate deselecciona con `-m "not windows and not network"`, y `ffmpeg`, que solo clasifica las pruebas dependientes de la build gestionada y no deselecciona) | Configuración de verifier | Pruebas | M (gate `tests`) |
| C5 | Entorno: `[tool.uv]`, `[dependency-groups]`, `uv.lock` | Preparación del entorno | Dependencias | U (`uv sync`) |
| C6 | `docs/source/conf.py` (MyST, conversión de bloques Mermaid en `source-read`, filtro de avisos de terceros, anclas) | Configuración y ganchos de Sphinx | Documentación | M (gate `docs`) |
| C7 | `.gitignore` | Política de exclusión | Persistencia | M (Git) |
| T1 | `tests/conftest.py` (servidor local, aislamiento autouse, guarda de datos reales, conteo por población) | Ganchos de pytest | Pruebas | M (pytest) |
| T2 | `tests/command_line/conftest.py` (programas externos, omisión si faltan) | Ganchos de pytest | Pruebas | M (pytest) |

Módulos de apoyo: `tests/real_environment_guard.py` y `tests/doubles/` (en `cf43cf5`); `tools/documentation/layout.py`, `tools/documentation/anchors.py`, `tools/documentation/generated_sections.py` y `tests/populations.py` (nuevos en la 1.2.0); `tools/documentation/document_structure.py`, `markdown_reader.py`, `rst_reader.py`, `source_documents.py`, `tools/requirements/decision_register.py`, `iteration_plan.py` (1.2.1, ingeniería) y `tools/governance/compliance_vocabulary.py`, `compliance_changes.py`, `compliance_criteria.py`, `compliance_metrics.py` (1.2.1, obligaciones; los importa V3).

## 4. Matriz de contratos (§34)

### 4.1 Interfaz y contexto

| Id | Propósito y responsabilidad | Punto de entrada | Consumidores | Dependencias e importaciones | Configuración | Plataforma | Frecuencia | Estado |
|---|---|---|---|---|---|---|---|---|
| P1 | Capacidades del producto (encolar, ejecutar, listar, cancelar, reintentar, purgar, diagnosticar) | `ehangor.__main__:main` | Usuario; pruebas de `tests/command_line/` | yt-dlp; biblioteca estándar | `config.toml`, variables `EHANGOR_*` | Windows x64 (objetivo), Linux | Uso del producto | Vigente; fuera del alcance de este inventario salvo su identificación |
| S1 | Obtener y verificar la build gestionada de ffmpeg (ADR-0038) | `python -m scripts.acquire_ffmpeg [--archive ZIP]` | Usuario (README, UC-01), mensajes del producto (`ffmpeg_discovery`), S2, `tests/ffmpeg_discovery/test_managed_ffmpeg_build.py` | `ehangor.command_line.composition_root`, `ehangor.ffmpeg_discovery.file_system_ffmpeg_locator`, `ehangor.ffmpeg_discovery.managed_build`; `urllib`, `zipfile`, `hashlib` | `third_party/ffmpeg/SOURCE.md` | Cualquiera; la build es de Windows | Una vez por clon | Vigente |
| S2 | Ejecutar la campaña de validación en Windows identificada por commit | Dot-sourcing de `scripts/windows/validation_campaign.ps1` | Evaluador en Windows | V1, E3, S1, `ehangor` | Variables de la sesión | Windows | Por campaña | Vigente; no se ejecuta en esta instrucción (§5) |
| V1 | Ejecutar los siete gates en orden con stop-on-error; registrar la ejecución | `python -m tools.verification.run_checks [--record RUTA] [-- ARGS]` | Usuario, R4, S2 | `tools.documentation.layout`; subprocesos ruff, mypy, lint-imports, V2, V3, D3, D1, D4, sphinx-build, pytest | `CHECKS`, `DOCS_COMMAND` | Linux y Windows | Antes de cada publicación | Vigente; adaptado en la 1.2.0 |
| V2 | Consistencia estructural del modelo de requisitos y de sus vistas generadas (§8), en Markdown o RST | `python -m tools.requirements.check_requirements_model [--write] [--root] [--documentation-root]` | V1 (gate `requirements`), usuario | V4; `tools.documentation.generated_sections`, `source_documents`, `layout` | Rutas sin sufijo, relativas a la raíz documental | Cualquiera | Cada ejecución de V1 | Vigente; dividido en la 1.2.0; lectura separada en la 1.2.1 (§12) |
| V4 | Extraer los artefactos del modelo de requisitos de la estructura común; comparar la representación de dos raíces | `python -m tools.requirements.requirements_sources [--root] [--documentation-root] [--compare-root] [--compare-documentation-root] [--json]` | V2, `decision_register`, `iteration_plan`; usuario al convertir documentos | `source_documents`, `document_structure`, `layout` | — | Cualquiera | Cada ejecución de V2; al convertir | Nuevo (1.2.1) |
| V3 | Consistencia estructural de la matriz de cumplimiento | `python -m tools.governance.check_compliance [--write] [--root] [--documentation-root]` | V1 (gate `requirements`), usuario | `tools.documentation.generated_sections`, `layout` | Ídem | Cualquiera | Cada ejecución de V1 | Nuevo (separado de V2) |
| D1 | Una fila de disposición por documento; mide formato, referencias (Markdown y RST) y dependencias | `python -m tools.documentation.document_disposition --data CSV [--output MD o RST] [--root]` | Usuario (matriz de disposición documental); V1 (gate `docs`, sin `--output`) | `git ls-files`; `layout`, `generated_sections`, `source_documents` | `--root` (por defecto la raíz documental) | Cualquiera | Cada ejecución de V1 | Vigente; en el gate desde la 1.2.1 |
| D2 | Entradas de `toctree` rotas y documentos huérfanos en MyST y RST | `python -m tools.documentation.check_toctree --root RAÍZ [--root-document] [--suffix] [--exclude]` | Usuario | — | — | Cualquiera | Bajo demanda; gate al adoptar `doc/` | Vigente (1.2.0); no es gate porque `-W` ya detecta los huérfanos |
| D3 | Enlaces, anclas, etiquetas y términos de los documentos y de `README.md` | `python -m tools.documentation.check_links [--root] [--documentation-root]` | V1 (gate `docs`), usuario | `source_documents`, `layout` | — | Cualquiera | Cada ejecución de V1 | Nuevo (1.2.1), separado de V2 |
| D4 | Ningún documento narrativo identificado por versión operativa o fecha | `python -m tools.documentation.check_report_identity --root RAÍZ [--allow RUTA]` | V1 (gate `docs`), usuario | `layout` | `--allow` | Cualquiera | Cada ejecución de V1 | Nuevo (1.2.1, agente de registros); en el gate desde la 1.2.1 |
| R1 | Convenciones de mensajes de commit, sin remolques (1.2.1) | `python tools/repository/check_commit_message.py ARCHIVO`; función `commit_message_problems` | R2, usuario | — | Longitudes 50 y 72 | Cualquiera | Cada commit | Vigente |
| R2 | Despachar los hooks; activarlos y comprobar su activación; política de publicación | `python -m tools.repository.git_hooks commit-msg\|pre-push\|install\|check` | R3, R4, usuario | R1; `git`; V1 | `core.hooksPath` | Cualquiera con `sh` | Cada commit y push | Vigente; activación rediseñada en la 1.2.0 |
| R3, R4 | Puntos de entrada que Git ejecuta | `.githooks/commit-msg`, `.githooks/pre-push` | Git | `uv`, R2 | — | `sh` (Git for Windows lo incluye) | Cada commit / push | Vigentes |
| R5 | Que Git ejecute los puntos de entrada | `install` de R2 | Git | — | `.git/config` local (no versionado) | — | Una vez por clon | Vigente |
| I1 | Correspondencia uno a uno de un inventario con el árbol de su commit | `python tools/research/reference_inventory.py ...` | Usuario | `git ls-tree` del clon de referencia | CSV de datos | Cualquiera | Por investigación | Vigente |
| I2 | Inventario y disposición del predecesor (instrucción 1.0.0) | `python -m tools.research.predecessor_disposition ...` | Usuario | `git ls-tree`, `git show` del predecesor | Tabla de correspondencia fija (histórica) | Cualquiera | Ejecutado una vez | Vigente como reproducción de un registro histórico |
| I3 | Búsquedas de ausencia con población, patrón y código | `sh tools/research/android_17_absence_searches.sh CLON CLON` | Usuario | `git grep` | — | `sh` | Por investigación | Vigente |
| E1–E4 | Experimentos de diseño y de requisitos (ver el caso de desarrollo) | `python tools/experiments/<nombre>.py` | Usuario; E3 también S2 | yt-dlp (E2, E4), `ehangor` (E2, E4), grimp (E1) | Opciones `--output`/`--json` | E4 solo Linux; E3 Linux y Windows | Por experimento | Vigentes |
| C1–C4 | Configuración de los verificadores de terceros de los gates | `pyproject.toml` | V1 | — | — | Cualquiera | Cada ejecución de V1 | Vigentes |
| C5 | Entorno reproducible (grupos `dev` y `docs`) | `uv sync` | Usuario, S2 | `uv.lock` | `environments` (Windows AMD64, Linux x86_64) | Ambas | Una vez por clon y tras cambios | Vigente |
| C6 | Construcción de la documentación con las mismas anclas que el verificador | `sphinx-build` (gate `docs`) | V1, `tests/documentation/` | `tools.documentation.anchors`, `tools.documentation.layout` | — | Cualquiera | Cada ejecución de V1 | Adaptado en la 1.2.0 |
| C7 | Excluir estado, cachés, builds y binarios | Git | — | — | — | — | Continua | Vigente |
| T1, T2 | Aislar las pruebas de los datos reales; servir contenido local; contar por población | pytest | Gate `tests` | `tests/real_environment_guard.py`, `tests/populations.py` | Opción `--population-summary` | Cualquiera | Cada ejecución | Vigentes; T1 ampliado en la 1.2.0 |

### 4.2 Efectos, resultados y calidad

| Id | Lee | Modifica | Efectos secundarios | Códigos de salida | Resultados y evidencia | Pruebas | Riesgos | Duplicaciones |
|---|---|---|---|---|---|---|---|---|
| S1 | Manifiesto; zip descargado o `--archive` | `third_party/ffmpeg/<build>/` (excluido de Git) | Red (URL fechada) | 0 lista; 1 no coincide; 2 ilegible o sin descarga | Build verificada por SHA-256 | 12 en `tests/scripts/`; 10 en `tests/ffmpeg_discovery/test_managed_ffmpeg_build.py` (4 deseleccionadas, 2 omitidas sin build) | Importa módulos internos del producto, no su API pública (import-linter no examina `scripts/`) | El manifiesto también lo lee el producto (`recorded_checksums`): se reutiliza, no se duplica |
| S2 | Estado de Windows | Carpetas de la campaña | Procesos, colas aisladas | Los de cada paso | Registros de la campaña | Ninguna automática | Cambios de ruta solo revisados por lectura (no hay Windows aquí) | — |
| V1 | Salida de cada verificador | Archivo de `--record`; `docs/build/html` (vía Sphinx) | Subprocesos | Código del primer verificador que falla; 0 si todos pasan | Resumen; registro JSON (formato 2) con rama y población de pytest | 7 en `tests/tools/verification/` | — | Ninguna: es el único orquestador |
| V2 | Documentos Markdown o RST de la raíz documental | Solo con `--write`: secciones generadas de `use-case-model`, `functional-requirements`, `traceability`, en el formato de cada documento | — | 0, 1, 2 | Problemas y la línea `population:` | 71 en `test_check_requirements_model.py`, 15 de equivalencia y 36 negativos en `tests/tools/requirements/` | Lee el subconjunto de Markdown de su contrato, no CommonMark (§12.4) | Ninguna: los enlaces salieron a D3 |
| V4 | Estructura común de los documentos | `--json`, si se pide | — | 0 equivalentes, 1 diferencias, 2 rehúsa | Representación y diferencias | En las 15 de equivalencia | Compara lo que extrae, no el texto fuera de los artefactos | — |
| V3 | `project-management/compliance-matrix.md` | Solo con `--write`: la vista por ámbitos | — | 0, 1, 2 (sin matriz o sin obligaciones) | Población (obligaciones, aplicables) y problemas | 151 en `tests/tools/governance/` (1.2.1) (con `docs/source` y `doc`) | Estructural: no descubre obligaciones ni juzga evidencia | — |
| D1 | `git ls-files` de la raíz documental, CSV | `--output` (entre marcas si existen, Markdown o RST) | — | 0, 1, 2 | Tabla de disposición | 9 en `tests/tools/documentation/` | — | Ninguna: la reescritura entre marcas es la de `generated_sections.py` (1.2.1) |
| D2 | Documentos de la raíz | — | — | 0, 1, 2 | Entradas rotas, huérfanos, alcanzables | `tests/tools/documentation/test_check_toctree.py` | Detección por texto de `toctree`, no por Sphinx | La construcción con `-W` detecta los huérfanos (por eso no es gate) |
| D3 | Documentos de la raíz y `README.md` | — | — | 0, 1, 2 | Problemas propios y de terceros | 14 en `test_check_links.py` | `:ref:` y `:doc:` se comprueban contra la población, no se resuelven como Sphinx | Sphinx comprueba lo publicado; D3 además `README.md` con reglas de GitHub |
| D4 | Nombres de los documentos | — | — | 0, 1, 2 | Rutas que combinan término de informe y versión | 9 funciones de prueba (23 casos parametrizados) en `test_check_report_identity.py` | Un identificador de sesión sin versión ni fecha no se detecta | — |
| R1 | Archivo del mensaje | — | — | 0, 1, 2 (uso o archivo ilegible, 1.2.1) | Asunto, longitud, incumplimientos, remolques | 13 en `tests/tools/repository/` | — | — |
| R2 | Mensaje, referencias publicadas, `git status` | `core.hooksPath`; borra copias propias y el stub de Git LFS de `.git/hooks` | Ejecuta V1 en `pre-push` | 0; 1 rechazo; 2 uso | Mensajes de rechazo | 15 en `tests/tools/repository/` (incluido un clon limpio) | Un hook ajeno impide activar (decisión deliberada) | — |
| R3, R4 | Argumentos y entrada estándar de Git | — | — | Los de R2; 2 si falta `uv` | — | Las de R2 | `pre-push` usa una tubería cuyo último comando es el que decide (documentado en el propio hook) | — |
| I1 | Clon de referencia, CSV | `--output` (Markdown o RST) | — | 0, 1, 2 | Inventario de kaupamex-docs | 7 en `tests/tools/research/` | — | Ninguna desde la 1.2.1 (`generated_sections.py`) |
| I2 | Clon del predecesor | `--output` | — | 0, 1 | Inventario del predecesor (registro histórico) | Ninguna | Sin pruebas; reproducción de un registro cerrado | — |
| I3 | Clones | — | — | Código de cada búsqueda | Salida completa conservada en su documento | Ninguna | — | — |
| E1–E4 | Código fuente, servidores locales, temporales | `--output`/`--json` | Procesos y servidores locales en 127.0.0.1 | 0 (E1, E2, E4); E3 escribe tabla | Resultados en `quality/experiments/` | Ninguna (no son código de producción ni los ejecuta pytest, por diseño) | — | — |
| C6 | Raíz documental | `docs/build/html` | — | Los de Sphinx | Sitio | 10 en `tests/documentation/` | — | Ver V2 |
| T1, T2 | Ubicaciones reales del usuario (solo huella) | Temporales | Servidor HTTP local | Sesión fallida si cambian datos reales | Tabla y JSON por población | 4 (`test_real_environment_guard.py`) y 17 (`test_populations.py`) | — | — |

## 5. Separación de naturalezas, gestión operativa y persistencia (§48 a §50)

| Naturaleza | Contenido en ehangor | Ubicación |
|---|---|---|
| Producto | Paquete y su punto de entrada | `ehangor/`, `[project.scripts]` |
| Documentación | Conocimiento, normativa, modelos, requisitos, procedimientos | `docs/source/` (raíz configurable: `tools/documentation/layout.py`) |
| Herramientas | Verificadores, orquestador, generadores, instrumentos y experimentos | `tools/<área>/`; órdenes operativas en `scripts/`; puntos de entrada de Git en `.githooks/` |
| Pruebas | Del producto y de las herramientas, por población | `tests/<componente>/`, `tests/tools/<área>/`, `tests/scripts/`, `tests/documentation/` |
| Estado operativo | Activación de hooks; estado de la aplicación del usuario | `.git/config` local; `state/` y `config.toml` excluidos |
| Evidencia | Registros de cierre, resultados de experimentos | `docs/source/quality/experiments/` |
| Artefactos generados | Secciones entre marcadores, sitio, builds | Secciones comprobadas por V2 y V3; `docs/build/` y `third_party/ffmpeg/<build>/` excluidos |

**Gestión operativa (§49).** Necesidades reales comprobadas: frontera de continuación y pendientes (cubiertas por el [plan de continuidad](../project-management/continuity-plan.md)), coordinación de trabajo paralelo (ramas de [repositorio](../project-management/repository-branches.md)), registro de ejecuciones (registro de V1 y evidencia versionada). No se encontró una necesidad de sesiones, identidad de ejecutores, asignación o recuperación que los mecanismos existentes no cubran; no se crea infraestructura ni `.ehangor/`.

| Política (§50) | Qué |
|---|---|
| Versionar | Código, pruebas, documentación, `pyproject.toml`, `uv.lock`, `.githooks/`, manifiesto de ffmpeg, CSV de datos de tablas generadas, secciones generadas comprobadas |
| Preservar históricamente | Registros de cierre, informes de sucesión, inventario del predecesor, resultados de experimentos; no se reescriben al trasladar herramientas |
| Generar bajo demanda | Sitio Sphinx, resumen de poblaciones (`--population-summary`), registros de V1 que no son de cierre, salidas de E1–E4 |
| Mantener temporalmente | Carpetas de fixtures, salidas intermedias de una sesión (fuera del repositorio; no se citan como evidencia) |
| Excluir de Git | `.venv/`, cachés, `state/`, `config.toml`, `third_party/ffmpeg/*/`, `docs/build/` (`.gitignore`) |
| Eliminar tras cualificar | Copias de hooks en `.git/hooks` sustituidas por `core.hooksPath` (las retira `install`) |

Los datos reales del usuario nunca se guardan en el repositorio; la guarda de T1 hace fallar la sesión si una prueba los cambia.

## 6. Responsabilidades mezcladas (§35)

Criterio: cohesión (una razón de cambio), acoplamiento (qué depende de qué), contrato (veredicto y efectos) y razón de cambio. No se dividió nada por número de líneas.

| Hallazgo | Criterio | Decisión |
|---|---|---|
| V2 (antes `scripts/check_requirements_model.py`) verificaba requisitos y además cumplimiento de instrucciones operativas | Responsabilidades distintas (§37): la matriz cambia con cada instrucción, los requisitos con el producto; ninguna comparte código salvo los marcadores | `SPLIT` → V3 (§7) |
| `docs/source/conf.py` importaba el verificador de requisitos para calcular anclas | La construcción documental dependía de una herramienta de requisitos | `SPLIT` de la convención de anclas → `tools/documentation/anchors.py` |
| V2 contenía la mecánica genérica de secciones generadas, necesaria también para V3 | Duplicación inevitable si se separaba sin extraerla | `SPLIT` → `tools/documentation/generated_sections.py` |
| V2 tenía 18 rutas fijas `docs/source/…`; D1, V1 y C6 su propia copia o suposición de profundidad | Rutas fijas innecesarias (§91) | `ADAPT`: una constante (`layout.py`) y `--documentation-root` |
| V2 mezcla aún enlaces (calidad documental), registro de decisiones (gobierno) y plan de E3 (gestión) | Siguen ligados a la interpretación del modelo (`defined_identifiers`, `UseCaseCounts`); separarlos exige una biblioteca del modelo de requisitos | `DEFER` con condiciones (§8) |
| V2 genera vistas y verifica | Solo modifica documentos con `--write`, dentro de marcas, sin alterar estados | Cohesionado: se conserva |
| R2 combina despacho, activación y política de publicación | Una sola razón de cambio (gobierno del repositorio); la validación semántica está en R1 | Se conserva; las cinco distinciones del §45 están en §9 |
| La prueba de stop-on-error de V1 estaba entre las de R2 | Población mal atribuida | Trasladada a `tests/tools/verification/` |
| S1 importa módulos internos del producto y el producto cita su orden en mensajes | Acoplamiento en ambos sentidos con una interfaz pública | `PRESERVE`; su traslado exige cambiar mensajes del producto (§9) |
| D1, I1 y `generated_sections.py` reescriben texto entre marcas, cada uno a su manera | Duplicación de mecánica (semánticas de salida distintas) | `DEFER` `MERGE` cuando D1 o I1 cambien |
| V1 orquesta y además registra evidencia | El registro describe esa misma ejecución | Cohesionado: se conserva |

Estado de cada hallazgo tras la instrucción 1.2.1, con sus criterios de cohesión: §13.

## 7. Matriz de disposición (§46)

| Id | Ubicación en `cf43cf5` | Disposición | Ubicación vigente | Justificación |
|---|---|---|---|---|
| P1 | `ehangor/__main__.py` | `PRESERVE` | Igual | Producto, no herramienta |
| S1 | `scripts/acquire_ffmpeg.py` | `PRESERVE` (traslado `DEFER`) | Igual | Su interfaz `python -m scripts.acquire_ffmpeg` está en mensajes del producto (`ehangor/ffmpeg_discovery/`, SUP-U01) y en README, LICENSE, `SOURCE.md`, ADR-0038 y UC-01; trasladarlo cambiaría el producto (§107) |
| S2 | `scripts/windows/validation_campaign.ps1` | `PRESERVE` + `ADAPT` | Igual | Procedimiento operativo del evaluador; solo cambian las dos rutas que invoca |
| V1 | `scripts/run_checks.py` | `MOVE` + `REFACTOR` + `ADAPT` | `tools/verification/run_checks.py` | Orquestación; gates con varios verificadores; registro ampliado (§104, §105) |
| V2 | `scripts/check_requirements_model.py` | `MOVE` + `SPLIT` + `ADAPT` | `tools/requirements/check_requirements_model.py` | Consistencia de requisitos; sale el cumplimiento, las anclas y las secciones generadas |
| V3 | (dentro de V2) | `SPLIT` | `tools/governance/check_compliance.py` | Control de gestión (§37, §82) |
| D1 | `scripts/experiments/document_disposition.py` | `MOVE` + `ADAPT` | `tools/documentation/document_disposition.py` | Herramienta documental, no experimento |
| R1 | `scripts/check_commit_message.py` | `MOVE` | `tools/repository/check_commit_message.py` | Convención Git |
| R2 | `scripts/git_hooks.py` | `MOVE` + `REFACTOR` | `tools/repository/git_hooks.py` | Activación con `core.hooksPath` (§9) |
| R3, R4 | `scripts/hooks/` | `MOVE` + `ADAPT` | `.githooks/` | Puntos de entrada que Git ejecuta directamente |
| R5 | Copias en `.git/hooks` | `SUPERSEDE` | `core.hooksPath = .githooks` | Las copias quedaban desactualizadas |
| I1 | `scripts/experiments/reference_inventory.py` | `MOVE` | `tools/research/` | Instrumento de investigación |
| I2 | `scripts/experiments/predecessor_disposition.py` | `MOVE` | `tools/research/` | Inventario de un repositorio externo; su tabla de correspondencia no cambia (registro histórico) |
| I3 | `scripts/experiments/android_17_absence_searches.sh` | `MOVE` | `tools/research/` | Instrumento de investigación |
| E1–E4 | `scripts/experiments/` | `MOVE` | `tools/experiments/` | Experimentos reproducibles |
| C1–C5, C7 | `pyproject.toml`, `.gitignore` | `PRESERVE` (+ `ADAPT` de rutas: `mypy files`, comentarios) | Igual | Configuración vigente |
| C6 | `docs/source/conf.py` | `ADAPT` | Igual | Anclas desde `tools/documentation/`; raíz del repositorio por `pyproject.toml` |
| T1 | `tests/conftest.py` | `ADAPT` | Igual | Conteo por población (§53) |
| T2 | `tests/command_line/conftest.py` | `PRESERVE` | Igual | — |

Ningún mecanismo se eliminó (`REMOVE`/`ARCHIVE`: ninguno). Mecanismos trasladados: **14** (V1, V2, D1, R1, R2, R3, R4, I1, I2, I3, E1–E4); además, 8 módulos de pruebas de herramientas. Separados: **1 verificador** (V3) y **2 módulos de apoyo** (anclas, secciones generadas).

## 8. Responsabilidades internas de `check_requirements_model.py` (§36 a §40)

Población: 113 símbolos de nivel superior en `cf43cf5` (`ast` del archivo: funciones, clases y constantes). Las constantes se agrupan con la función que las usa. «Pruebas» nombra las pruebas por su prefijo en `tests/tools/requirements/test_check_requirements_model.py` (salvo indicación). Ninguna función tiene efectos secundarios salvo las marcadas con `--write`.

| Símbolo | Responsabilidad | Artefactos examinados | Dependencias | Consumidores | Pruebas | Ubicación en `cf43cf5` | Disposición | Ubicación vigente o candidata |
|---|---|---|---|---|---|---|---|---|
| `DOCUMENTATION` y 15 rutas de artefactos (`USE_CASE_DIRECTORY` … `PLAN`) | Localizar artefactos canónicos | — | `layout.DOCUMENTATION_ROOT` | Todas | `test_the_model_is_verified_under_the_configured_documentation_root`, `test_a_documentation_root_that_does_not_exist_is_refused` | V2 | `ADAPT` (relativas a la raíz) | V2 + `document_path` |
| `THIRD_PARTY_DIRECTORY` | Apartar material de terceros | `knowledge-base/references/` | — | `link_problems`, `identifier_problems`, `conf.py` | `test_a_broken_link_in_third_party_material_*` | V2 | `MOVE` | `layout.THIRD_PARTY_MATERIAL` |
| `github_anchor`, `anchors_of`, `HEADING`, `CODE_BLOCK` | Convención de anclas | Encabezados | `unicodedata` | `link_problems`, `conf.py` | `tests/tools/documentation/test_anchors.py` (3) | V2 | `SPLIT` | `tools/documentation/anchors.py` |
| `link_problems`, `LINK` | Enlaces y anclas rotos (calidad documental) | Todo Markdown + `README.md` | `anchors_of` | `main` | `test_a_broken_link_fails`, `test_a_broken_anchor_fails` | V2 | `SPLIT` (1.2.1) | D3 `tools/documentation/check_links.py`, verificador propio del gate `docs`, con Markdown y RST; las tres pruebas se trasladaron a `test_check_links.py` |
| `REFERENCES`, `defined_identifiers`, `identifier_problems` | Identificadores citados definidos (UC, BR, SUP, D, R, FR) | Catálogos, análisis, riesgos, especificaciones | `functional_requirements` | `main`, `decision_problems` | `test_an_undefined_identifier_fails`, `test_audit_findings_*`, `test_a_cited_fr_must_exist` | V2 | `PRESERVE` | V2 |
| `RETIRED_RULES`, `without_section`, `duplicate_definition_problems` | Identificadores únicos en su catálogo | Especificaciones, BR, SUP, análisis | — | `main` | `test_a_business_rule_defined_twice_fails` y tres más | V2 | `PRESERVE` | V2 |
| `section` | Extraer una sección `##` | Markdown | — | Varias | Indirectas | V2 | `PRESERVE` | V2 |
| `FLOW_STATES`, `FLOW_STATE`, `FLOW`, `flow_state` | Estado explícito de flujos | Especificaciones | — | `use_case_counts` | `test_flow_state_comes_only_*`, `test_a_flow_without_a_mark_fails` | V2 | `PRESERVE` | V2 |
| `UseCaseCounts`, `use_case_counts`, `use_case_rows` | Interpretar una especificación de UC | Especificaciones | `flow_state`, `section` | Matrices, diseño, plan | Indirectas en casi todas | V2 | `PRESERVE` | V2 (núcleo del modelo) |
| `MATRIX_START/END`, `completeness_matrix`, `matrix_problems` | Generar y comprobar la matriz de completitud | `use-case-model.md` | `generated_section_problems` | `main` | `test_the_generated_matrix_*`, `test_an_outdated_matrix_*` | V2 | `PRESERVE` | V2 |
| `generated_section_problems` | Comparar o reescribir una sección entre marcas (`--write`) | Documento indicado | — | V2, V3 | `tests/tools/documentation/test_generated_sections.py` (4) | V2 | `SPLIT` | `tools/documentation/generated_sections.py` |
| `marked_rows` | Filas de una tabla entre marcas | Documento indicado | — | Plan, decisiones, V3 | Ídem | V2 | `SPLIT` | Ídem |
| `FunctionalRequirement`, `STEP`, `SYSTEM_STEP`, `INLINE_LINK`, `functional_requirements`, `functional_requirements_catalog`, `functional_problems` | Derivar el catálogo **preliminar** de FR (§40) | Flujos básicos | `use_case_counts` | `main`, `defined_identifiers`, trazabilidad | `test_fr_are_derived_only_*`, `test_an_outdated_fr_catalog_*`, `test_a_fr_catalog_without_markers_fails` | V2 | `PRESERVE` | V2 (no produce FR aprobados ni renumera) |
| `UC_RANGE`, `use_cases_in`, `relation_rows`, `related`, `TraceabilityRow`, `traceability_rows`, `traceability_matrix`, `traceability_problems` | Trazabilidad descendente y su matriz | BReq, procesos, capacidades | `use_case_rows`, `generated_section_problems` | `main` | `test_the_traceability_matrix_*`, `test_ranges_*`, `test_a_use_case_without_capability_fails` | V2 | `PRESERVE` | V2 |
| `marked_table_rows`, `coverage_problems`, `design_problems` y estados de diseño y plataforma | Realización y aplicabilidad por plataforma de cada UC | `03-target-architecture-and-evolution.md` | `use_case_rows` | `main` | `test_the_design_tables_*`, `test_available_on_windows_requires_*` | V2 | `PRESERVE` | V2 (consistencia requisitos→diseño) |
| `COMPLIANCE`, `OBLIGATION_TABLE`, `SCOPES_*`, `OBLIGATION_ID`, `COMPLIANCE_STATES`, `NOT_APPLICABLE_STATE`, `consolidated_state`, `compliance_scopes`, `obligation_row_problems`, `compliance_problems` | Cumplimiento de instrucciones operativas | `compliance-matrix.md` | `generated_section_problems`, `marked_rows` | `main` | 12 pruebas, trasladadas y ampliadas a 45 en `tests/tools/governance/` | V2 | `SPLIT` | V3 |
| `has_cycle`, `dependency_problems`, `pending_identifiers`, `planning_context`, `planning_row_problems`, `flow_coverage_problems`, `candidate_flows`, `candidate_planning_problems`, `use_case_coverage_problems`, `plan_problems`, `proposal_problems` y estados de planificación | Cobertura del plan de E3 (gestión) y propuestas frente a aprobados | Plan de E3, hoja de ruta, registro de decisiones, BR, SUP | `use_case_rows`, `marked_rows` | `main` | `test_the_e3_plan_*`, `test_each_planning_state_*`, `test_a_proposal_is_not_mixed_*` y otras | V2 | `SPLIT` (1.2.1) + `MOVE` `DEFER` | `tools/requirements/iteration_plan.py` (módulo); traslado a `tools/governance/` propuesto a su responsable (§13) |
| `DECISION`, `DECISION_TABLE`, `DECISION_STATES`, `decision_problems` | Registro de decisiones completo (gobierno) | `governance.md`, análisis | `defined_identifiers`, `marked_rows` | `main` | `test_the_decision_register_*`, `test_a_missing_decision_register_fails` | V2 | `SPLIT` (1.2.1) + `MOVE` `DEFER` | `tools/requirements/decision_register.py` (módulo); traslado a `tools/governance/` propuesto (§13) |
| `REFUSED`, `REQUIRED_INPUTS`, `refusal_reasons` | Rehusar sin población | README, raíz, especificaciones, modelo | — | `main` | `test_an_empty_root_*`, `test_an_empty_use_case_population_*` y dos más | V2 | `ADAPT` (`REQUIRED_INPUTS` pasa a la función) | V2 |
| `main` | Interfaz, orden de comprobaciones y veredicto | — | Todas | V1, usuario | `test_a_coherent_model_passes` | V2 | `ADAPT` (`--documentation-root`) | V2 |

**1.2.1:** la interpretación (`section`, `flow_state`, `use_case_counts`, `defined_identifiers`, `functional_requirements`, `relation_rows`, `marked_table_rows`, `pending_identifiers`) pasó a V4 `requirements_sources.py`, que lee la estructura común en vez del texto Markdown; la generación de vistas, a `View` de `generated_sections.py`. Preservación medida en §12.3.

Preservación demostrada: la salida del verificador sobre el repositorio es idéntica antes y después (salvo la línea de enlaces durante el traslado), las 83 pruebas de `cf43cf5` siguen existiendo (69 en V2, 12 trasladadas a V3 y 2 de anclas trasladadas a `tests/tools/documentation/`) y el gate `requirements` sigue fallando ante los mismos defectos porque ejecuta V2 y V3.

## 9. Organización de herramientas (§41 a §45)

**`tools/`.** Se crearon solo los subdirectorios con un mecanismo cuya responsabilidad principal les corresponde: `documentation`, `requirements`, `governance`, `verification`, `research`, `experiments` y `repository`. **No se creó `tools/dependencies/`**: su único candidato (S1) permanece en `scripts/`. Ningún directorio está vacío. `tools/` no tiene `__init__.py`: son paquetes de espacio de nombres que se ejecutan con `python -m` desde la raíz.

**`scripts/` (§44).** Se conserva con una responsabilidad diferenciada: **órdenes operativas que ejecuta quien instala o valida el producto** (S1 y S2), no herramientas de ingeniería. No hay puntos de entrada duplicados.

**`.githooks/` (§45).**

| Distinción | En ehangor |
|---|---|
| Punto de entrada | `.githooks/commit-msg` y `.githooks/pre-push` (versionados, modo 755) |
| Mecanismo de verificación | R1 (mensaje) y V1 (gates), invocados por R2 |
| Configuración de activación | `core.hooksPath = .githooks` en `.git/config` local, puesto por `install`; relativo, vale para cada worktree |
| Política | Condiciones de publicación de `push_problems` en R2 y el procedimiento del caso de desarrollo |
| Evidencia de ejecución | Mensajes de rechazo y salida de V1; códigos reales |

Activación demostrada tras un clon limpio (2026-11-27, clon local de la rama en `20a0732`, entorno nuevo): antes de `install`, `check` terminó con 1 y un commit con el mensaje inválido «bad subject.» se creó (código 0); `install` terminó con 0; después, `check` terminó con 0, el mismo mensaje fue rechazado (código 1) y un mensaje válido se aceptó (código 0). La prueba `test_a_clean_clone_validates_nothing_until_it_activates_the_hooks` repite esa demostración en cada ejecución de la suite. **Un clon con hooks copiados antes de la 1.2.0 debe ejecutar `install` una vez**: hasta entonces sus copias llaman a `scripts.git_hooks`, que ya no existe.

## 10. Traslados ejecutados (§47)

| Paso | Cómo se cumplió |
|---|---|
| 1. Contrato | §4 |
| 2. Consumidores | `git grep` de cada ruta y módulo antiguo en todo el árbol: en `cf43cf5`, 251 líneas en 100 archivos citaban `scripts/` o `scripts.` seguidos del nombre de uno de los mecanismos de `scripts/` (incluidos S1 y S2, que no se trasladaron) |
| 3. Rutas dependientes | Ídem; más `HOOK_SOURCES`, `SCRIPTS` de las pruebas y `myst_heading_slug_func` |
| 4. Importaciones | `scripts.check_commit_message` (R2), `scripts.run_checks` (pruebas de documentación), `scripts.check_requirements_model.github_anchor` (C6) |
| 5. Pruebas | Las 8 pruebas de herramientas, trasladadas a `tests/tools/<área>/`, `tests/scripts/` y `tests/documentation/` |
| 6. Documentación | 58 documentos con líneas que citaban rutas trasladadas; los registros históricos se conservan |
| 7. Efectos secundarios | §4.2 |
| 8. Disposición | §7 |
| 9. Línea base | `pytest` en `cf43cf5`: 689 satisfactorias, 2 omitidas, 15 deseleccionadas (706 recogidas); verificador del modelo: OK |
| 10. Cambio | Commits de solo `git mv` separados de los de contenido |
| 11. Referencias | Commits de rutas en código y en documentos |
| 12. Comprobaciones | Suites acotadas en cada paso; las siete al final |
| 13. Evidencia | Este documento y los controles de anulación del [modelo de verificación](../quality/verification-model.md#11-infraestructura-de-verificación-120) |

Las pruebas del producto no cambiaron: la población `product` tiene 561 pruebas recogidas, las mismas que en `cf43cf5` (706 − 145 de herramientas y reglas de dependencias).

## 11. Pendientes

- Trasladar `iteration_plan.py` y `decision_register.py` a `tools/governance/` (responsable: agente de obligaciones; §13, fila 5). No se movieron porque `tools/governance/` tiene otro responsable en la 1.2.1.
- Adaptar a RST el verificador de cumplimiento V3: hecho en la 1.2.1 (`2a19894`; lee la matriz con los lectores comunes y escribe sus vistas en el formato del documento, §12.2 y §12.3); la matriz no se convierte en esta instrucción.
- Trasladar S1 a `tools/dependencies/` solo si se decide cambiar los mensajes del producto que citan su orden.
- Probar en Windows las dos rutas cambiadas en S2 durante la próxima campaña autorizada.
- Condiciones del estándar RST que el lector todavía no impone (§12.4).

## 12. Infraestructura de lectura RST (1.2.1, §62 a §76)

### 12.1 Responsabilidades separadas (§64)

| Responsabilidad | Mecanismo | Contrato |
|---|---|---|
| Resolución de raíz documental | `layout.py` (`DOCUMENTATION_ROOT`) y `--documentation-root` | Una constante; las rutas canónicas son relativas a ella |
| Resolución de artefacto y lectura | `source_documents.py` | Un artefacto se nombra sin sufijo y se resuelve a un solo documento `.md` o `.rst`; en los dos formatos, o solo con un sufijo no reconocido, rehúsa (`UnresolvedSourceError`) |
| Interpretación de formato | `markdown_reader.py`, `rst_reader.py` | Producen `DocumentStructure`; un documento que no se puede interpretar lanza `InterpretationError` (veredicto 2) |
| Representación estructurada | `document_structure.py` | Título, campos, encabezados, listas de primer nivel, tablas, regiones entre marcas, referencias, anclas, etiquetas, términos, negritas; texto en línea con `source` y segmentos neutrales |
| Extracción de artefactos | V4 `requirements_sources.py` | `UseCaseCounts`, `FunctionalRequirement`, identificadores definidos, filas de relaciones y de tablas; rehúsa si una tabla consumida no es uniforme |
| Validación estructural y semántica | V2, `iteration_plan.py`, `decision_register.py`, D3 | Mismas reglas y mensajes que antes, más las cuatro nuevas de §12.3 |
| Generación de vistas | `generated_sections.py` (`View`, `render_view`, `replace_between_markers`) | Tabla con barras o `list-table` según el documento de destino; determinista; solo entre marcas |
| Construcción Sphinx | `conf.py` (sufijos `.md` y `.rst`), gate `docs` | La raíz actual no tiene `.rst`; los fixtures RST se construyen con la misma configuración |

No hay un lector único ni una plataforma documental: cada consumidor usa la estructura común y solo lo que necesita.

### 12.2 Qué lee cada mecanismo (§63, §65)

| Mecanismo | Entradas (rutas sin sufijo, relativas a la raíz) | Estructura Markdown que lee | Equivalente RST | Salidas y efectos |
|---|---|---|---|---|
| V2 + V4 (UC) | `requirements/use-cases/uc-NN-*` | Título `# UC-NN`; campos `- **Estado:**`, `- **Verificación:**` de la lista de cabecera; lista numerada de «Flujo básico»; viñetas `- **AN.** `[estado: …]`` de «Flujos alternativos» y «Excepciones»; lista numerada de «Criterios de aceptación»; negrita «Windows» | Título con `=`; lista de campos tras el título; `1.` explícito; viñeta con negrita y literal ``` ``[estado: …]`` ```; `include` resuelto | Conteos, problemas (sin título o Estado, título distinto del archivo, flujo básico sin pasos, marca inválida) |
| V4 (catálogos) | `requirements/use-case-model`, `business-rules` (por sección), `supplementary-specification`, `requirements-analysis`, `project-management/risk-list` | Filas de tabla con barras cuya primera celda es `UC-NN`, `BR-NN`, `SUP-XNN`, `D-N`, `R-NN`; encabezados `### D-N.`; secciones `## N. Reglas …` | `list-table` (cualquier tabla de docutils); subsección `~` para `D-N.` | Identificadores definidos y duplicados |
| V4 (relaciones) | `requirements/business-requirements`, `analysis/processes`, `analysis/capabilities` | Filas `BReq-N`, `PN`, `CN`; UC citados (y rangos «UC-NN a UC-MM») en el resto de la fila | Ídem en `list-table` | Matriz de trazabilidad |
| V2 (diseño), `iteration_plan.py`, `decision_register.py` | `architecture/03-target-architecture-and-evolution`, `project-management/iteration-plan-e3`, `project-management/governance`, `product/product-roadmap` | Tablas entre `<!-- nombre:start -->` y `<!-- nombre:end -->`; filas `HN.` | Tablas entre comentarios `.. nombre:start` / `.. nombre:end` | Problemas de cobertura y estados |
| V2 (vistas) | `use-case-model`, `functional-requirements`, `traceability` | Contenido entre marcas comparado con el calculado | Ídem con `list-table` | Con `--write`, reescribe entre marcas en el formato del documento |
| V2 (referencias) | Todos los documentos propios `.md` y `.rst` | Identificadores en el texto (expresiones de `REFERENCES`) | Las mismas: son símbolos, no marcas de formato | `undefined …` |
| D3 | Todos los documentos y `README.md` | Enlaces Markdown con ruta y ancla, fuera de bloques de código; anclas de GitHub | `:doc:`, `:ref:` (etiquetas globales), `:term:` (glosario), enlaces con URI relativa | Problemas propios y de terceros |
| D1 | `git ls-files` de la raíz, CSV | Enlaces Markdown | `:doc:` y enlaces relativos de RST (1.2.1) | Tabla de disposición (Markdown o RST) |
| I1 | Árbol del commit de referencia, CSV | — | — | Inventario (Markdown o RST) |
| D2 | Documentos de la raíz | Bloques `{toctree}` de MyST | `.. toctree::` | Entradas rotas, huérfanos |
| V3 | `project-management/compliance-matrix.md` (ruta con sufijo) | `marked_rows` sobre texto: tablas entre `compliance-obligations`, `compliance-changes`, `compliance-criteria`, vista `compliance-scopes` (escrita con `generated_section_problems` en Markdown) | Lectores comunes (`source_documents`): tablas de las regiones `compliance-*` y tabla de correspondencia por su encabezado; vistas con `view_problems` en el formato del documento (`2a19894`) | Problemas; vista por ámbitos con `--write` |

Necesitan soporte RST para migrar sin pérdida: todos los de la tabla salvo I1 (sus entradas no son documentos) y D2 (ya lee RST). V3 lee RST desde `2a19894`.

### 12.3 Cualificación por mecanismo (§76)

| Mecanismo | Soporte equivalente | Pruebas discriminantes | Límites | Correspondencia con artefactos reales | Preservación | Contrato | Estado |
|---|---|---|---|---|---|---|---|
| V2 + V4 | UC, flujos, estados, criterios, BR, SUP, D, R, BReq, procesos, capacidades, horizontes, tablas entre marcas, vistas | 15 de equivalencia, 36 negativos, 71 del verificador | §12.4 | Diferencial completo sobre `docs/source` (abajo) y prueba de lectura sin pérdida contra conteos del texto | Salida y vistas idénticas; 0 diferencias semánticas | Docstrings de V2 y V4; 0/1/2 | Cualificado |
| D3 | Enlaces, anclas, `:ref:`, `:doc:`, `:term:`, etiquetas duplicadas | 14 | `:ref:` y `:doc:` contra la población, sin resolución de Sphinx | `docs/source`: 0 rotos, 11 de terceros, igual que antes | Mismos mensajes y conteos | 0/1/2 | Cualificado |
| Generación de vistas (V2, D1, I1) | Tabla con barras y `list-table`; marcas de los dos formatos; conversión de código, negrita y cursiva | 7 de `test_generated_sections.py`, 3 de equivalencia de vistas, 1 de D1, 1 de I1 | Las referencias se reducen a texto en las celdas | D1 e I1 byte a byte iguales sobre sus datos reales; las tres vistas del modelo, iguales a las publicadas | Determinismo comprobado (dos escrituras iguales) | §11.4 del modelo de verificación | Cualificado |
| D1 (medición) | Formato y referencias de RST | 1 | `:ref:` no cuenta como referencia entre documentos | Salida idéntica sobre `docs/source` | — | 0/1/2 | Cualificado |
| Construcción | `.rst` en `conf.py`; raíz `doc` temporal con referencias, navegación, directivas, inclusión, etiquetas, términos, recursos | 10 de construcción RST | No se construye una raíz real en RST | Fixture del modelo | La construcción vigente no cambia (gate `docs`) | Gate `docs` | Cualificado |
| V3 | Matriz en Markdown o RST por los lectores comunes; vistas en el formato del documento (`2a19894`) | Equivalencia, negativos y controles R19 a R22 en `tests/tools/governance/` ([matriz, §5.4](../project-management/compliance-matrix.md)) | Rehúsa una matriz en dos formatos, en formato no reconocido o con tabla no uniforme; no existe matriz real en RST | Matriz real en Markdown: 543 obligaciones, OK | Misma población y mismos problemas sobre la matriz Markdown | 0/1/2 | Cualificado |

Diferencial sobre `docs/source` (2026-11-28, `267451a` frente al árbol de esta rama, script fuera del repositorio): casos de uso con todos sus conteos, flujos pendientes y propuestos, 133 FR con su capacidad, identificadores definidos, duplicados, referencias no definidas, enlaces, trazabilidad, identificadores pendientes, horizontes, filas del plan y del registro, y el texto de las tres vistas: **idénticos**. Única diferencia: las celdas de las tablas de diseño se comparan sin las comillas invertidas del código (texto neutral), sin efecto en ninguna regla. Poblaciones: 43 UC (41 especificaciones), 437 flujos (41 básicos y 396 alternativos o de excepción), 213 pasos, 133 FR, 137 criterios, 55 BR, 76 SUP, 28 D, 42 R.

### 12.4 Límites declarados

- El lector Markdown interpreta el subconjunto que fija el contrato del verificador (encabezados ATX, lista de cabecera, listas en la columna 0, tablas con barras, marcas HTML), no CommonMark ni MyST; la construcción interpreta lo publicado. Una tabla Markdown es inválida solo si su separador no tiene tantas celdas como el encabezado (regla de GitHub): `SUP-U06` de `requirements/supplementary-specification.md` tiene una celda de más, que GitHub descarta y el verificador conserva.
- El lector RST usa docutils con sustitutos de `toctree`, `glossary`, `code-block`, `literalinclude`, `mermaid`, `only` y de los roles `ref`, `doc`, `term`: conserva el destino, no lo resuelve. Cualquier otra directiva o rol, y todo aviso de docutils, rehúsa.
- La marca de estado de un flujo en RST es un literal (``` ``[estado: …]`` ```); con comillas simples es una referencia de título y no cuenta (prueba negativa). Es una decisión de representación que el estándar RST (§7, R14) aún no fija con esa precisión: dependencia anotada para la revisión normativa.
- Condiciones del estándar RST que el lector no impone todavía: R1 (forma de los subrayados), R2 (campos obligatorios por familia), R3 (etiqueta de documento), R6 (exigir `list-table` en vez de otra tabla), R15 (tablas de rejilla). El lector las acepta sin error.

### 12.5 Compatibilidad durante la transición (§74)

El soporte de los dos formatos es transitorio: un artefacto existe en un solo formato (la resolución rehúsa los duplicados), no hay catálogos paralelos, y `.md` dejará de ser un sufijo reconocido para documentos propios cuando la raíz esté en RST y se cumplan las condiciones de la [estrategia documental, §5](documentation-strategy.md#5-condiciones-para-migrar-y-para-retirar-originales). La orden de comparación de V4 es el instrumento para demostrar, documento a documento, que una conversión conserva la representación.

## 13. Responsabilidades mezcladas: reconciliación (1.2.1, §77 a §81)

Población: las 11 filas del §6 más una encontrada en esta instrucción (fila 12). Criterios del §79 por fila.

| # | Hallazgo (§6) | Responsabilidad y razón de cambio | Consumidores | Dependencias | Entradas → salidas; efectos | Pruebas | Contrato y relación | Disposición 1.2.1 |
|---|---|---|---|---|---|---|---|---|
| 1 | V2 verificaba cumplimiento | Matriz de cumplimiento: cambia con cada instrucción | V1 | `generated_sections`, módulos `compliance_*` | Matriz → problemas; `--write` en la vista | 141 de gobierno | 0/1/2; V3 | `PRESERVE` (resuelto en la 1.2.0) |
| 2 | `conf.py` importaba el verificador para anclas | Convención de anclas: cambia con la de GitHub | `conf.py`, D3 | `unicodedata` | Encabezado → ancla | 3 | `anchors.py` | `PRESERVE` (resuelto) |
| 3 | Mecánica de secciones generadas dentro de V2 | Escribir y comparar vistas entre marcas | V2, V3, D1, I1 | `document_structure` | Vista → texto; reescritura solo entre marcas | 7 | `generated_sections.py` | `ADAPT` (1.2.1): vistas en Markdown o RST |
| 4 | Rutas fijas | Localizar artefactos | V2, V4, D1, D3, V1, `conf.py` | `layout.py` | Raíz + nombre sin sufijo → documento | 2 de raíz configurable, 5 de resolución | `source_documents.resolve` | `ADAPT` (1.2.1): sin sufijo |
| 5 | V2 mezclaba enlaces, decisiones y plan | Enlaces: calidad documental; registro: gobierno; plan: gestión | V1 | V4 (biblioteca del modelo, condición del §8 cumplida) | Documentos → problemas | 14 (D3); las del plan y el registro siguen en `test_check_requirements_model.py` | D3 en el gate `docs`; módulos `iteration_plan.py`, `decision_register.py` | `SPLIT` ejecutado; `MOVE` a `tools/governance/` `DEFER` (otro responsable) |
| 6 | V2 genera vistas y verifica | Ambas derivan del mismo cálculo; `--write` solo entre marcas | V1, usuario | V4, `generated_sections` | — | Vistas de equivalencia | — | `PRESERVE`: cohesión demostrada (una razón de cambio: el modelo) |
| 7 | R2: despacho, activación y política | Gobierno del repositorio | Git, usuario | R1, V1 | — | 15 | §9 | `PRESERVE` |
| 8 | Prueba de stop-on-error mal atribuida | — | — | — | — | — | — | `PRESERVE` (trasladada en la 1.2.0) |
| 9 | S1 importa módulos internos del producto | Obtener la build: cambia con el manifiesto | Usuario, producto (mensajes) | Producto | Manifiesto → build verificada | 12 + 12 dependientes de ffmpeg | §4 | `DEFER`: moverla exige cambiar mensajes del producto |
| 10 | D1, I1 y `generated_sections.py` reescribían entre marcas cada uno a su manera | Escritura entre marcas | D1, I1, V2, V3 | — | — | 7 + 1 + 1 | `replace_between_markers` | `MERGE` ejecutado (salidas byte a byte iguales) |
| 11 | V1 orquesta y registra | El registro describe la misma ejecución | Usuario, R4 | — | — | 8 | — | `PRESERVE` |
| 12 | V2 mezclaba lectura de archivos, interpretación de Markdown, extracción, validación y escritura de tablas | Cada una cambia por un motivo distinto (formato, artefacto, regla, vista) | V2, D3, D1 | docutils (lector RST) | §12.1 | Lectores 14, equivalencia 15, negativos 36 | §12.1 | `SPLIT` ejecutado (1.2.1) |

**Resultado:** 12 hallazgos; resueltos o con cohesión demostrada 10 (1, 2, 3, 4, 6, 7, 8, 10, 11, 12); con traslado diferido 2 (5, por responsable ajeno; 9, porque cambiaría el producto). Ninguna responsabilidad tiene dos implementaciones.

## 14. Organización e independencia (1.2.1, §82, §83, §116)

- `scripts/` conserva S1 y S2: son órdenes que opera quien instala o valida el producto, citadas por el producto (S1) o por el evaluador (S2). No se trasladó nada más a `tools/`.
- Ningún mecanismo propio necesita los clones de Thyrox, Kaupamex o Sphinx: las pruebas usan fixtures en `tests/` y carpetas temporales; I1 solo lee un clon cuando se le pasa con `--repository`. El lector RST usa docutils y la construcción Sphinx, dependencias declaradas en `uv.lock`; `types-docutils` (0.21) se añadió al grupo `dev` para el gate `types`.
- FFmpeg: las 12 pruebas que dependen de ffmpeg llevan el marcador `ffmpeg` (regla en `tests/populations.py`) y se cuentan aparte; la adquisición reproducible con S1 está en el [modelo de verificación, §12.6](../quality/verification-model.md#126-ffmpeg-116).
