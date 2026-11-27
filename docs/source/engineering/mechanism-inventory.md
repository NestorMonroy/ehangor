# Inventario de mecanismos

- **Responsabilidad:** autoridad persistente sobre los mecanismos ejecutables y las automatizaciones propias del repositorio: qué existe, qué contrato cumple cada uno, quién lo invoca, qué responsabilidades mezclaba, qué disposición recibió y dónde está. Incluye la matriz de responsabilidades internas del verificador del modelo de requisitos y la organización de `tools/`, `scripts/` y `.githooks/`.
- **Estado:** establecido en la instrucción ehangor 1.2.0 (§29 a §50, §82, §107), 2026-11-27, sobre la base `cf43cf5`. Se mantiene cuando un mecanismo se crea, se traslada, se divide o se retira; no se crea un inventario por instrucción.
- **Fuentes:** el árbol versionado (`git ls-files`), el código de cada mecanismo y sus pruebas. Las tablas están escritas a mano: ningún generador las mantiene. Las cifras citan la orden que las produjo.
- **Relación:** el [modelo de verificación](../quality/verification-model.md) explica qué garantiza cada verificador, sus gates, su cobertura y sus controles de anulación; el [caso de desarrollo](development-case.md) dice cómo se usan las herramientas.

## 1. Método y población

Población: todos los archivos versionados que se ejecutan o que configuran una ejecución, no solo `scripts/`. Se examinaron `git ls-files` completo (fuera de `docs/source/`), los puntos de entrada de `pyproject.toml` (`[project.scripts]`), las secciones de configuración de herramientas (`[tool.ruff]`, `[tool.mypy]`, `[tool.pytest.ini_options]`, `[tool.importlinter]`, `[tool.uv]`), los `conftest.py`, los hooks (`scripts/hooks/` en `cf43cf5`, la instalación en `.git/hooks`), los archivos `.ps1` y `.sh`, y `docs/source/conf.py`. No hay `Makefile`, CI (`.github/`) ni otros puntos de entrada.

**Regla de conteo.** Un **mecanismo** tiene un punto de entrada propio o lo ejecuta automáticamente otra herramienta (Git, pytest, Sphinx, `run_checks.py`). Un **módulo de apoyo** solo lo importan mecanismos. Con esa regla, en `cf43cf5` había **27 mecanismos** y 2 módulos de apoyo; tras la 1.2.0 hay **28 mecanismos** (se añade `check_compliance.py`, separado del verificador del modelo) y **6 módulos de apoyo**.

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
| V2 | `tools/requirements/check_requirements_model.py` | Verifier y generator | Herramientas (requisitos) | U; M (gate `requirements`) |
| V3 | `tools/governance/check_compliance.py` | Verifier y generator | Herramientas (gobierno) | U; M (gate `requirements`) |
| D1 | `tools/documentation/document_disposition.py` | Verifier y generator | Herramientas (documentación) | U |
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
| C4 | `[tool.pytest.ini_options]` (marcadores `windows`, `network`; `-m "not windows and not network"`) | Configuración de verifier | Pruebas | M (gate `tests`) |
| C5 | Entorno: `[tool.uv]`, `[dependency-groups]`, `uv.lock` | Preparación del entorno | Dependencias | U (`uv sync`) |
| C6 | `docs/source/conf.py` (MyST, conversión de bloques Mermaid en `source-read`, filtro de avisos de terceros, anclas) | Configuración y ganchos de Sphinx | Documentación | M (gate `docs`) |
| C7 | `.gitignore` | Política de exclusión | Persistencia | M (Git) |
| T1 | `tests/conftest.py` (servidor local, aislamiento autouse, guarda de datos reales, conteo por población) | Ganchos de pytest | Pruebas | M (pytest) |
| T2 | `tests/command_line/conftest.py` (programas externos, omisión si faltan) | Ganchos de pytest | Pruebas | M (pytest) |

Módulos de apoyo: `tests/real_environment_guard.py` y `tests/doubles/` (en `cf43cf5`); `tools/documentation/layout.py`, `tools/documentation/anchors.py`, `tools/documentation/generated_sections.py` y `tests/populations.py` (nuevos en la 1.2.0).

## 4. Matriz de contratos (§34)

### 4.1 Interfaz y contexto

| Id | Propósito y responsabilidad | Punto de entrada | Consumidores | Dependencias e importaciones | Configuración | Plataforma | Frecuencia | Estado |
|---|---|---|---|---|---|---|---|---|
| P1 | Capacidades del producto (encolar, ejecutar, listar, cancelar, reintentar, purgar, diagnosticar) | `ehangor.__main__:main` | Usuario; pruebas de `tests/command_line/` | yt-dlp; biblioteca estándar | `config.toml`, variables `EHANGOR_*` | Windows x64 (objetivo), Linux | Uso del producto | Vigente; fuera del alcance de este inventario salvo su identificación |
| S1 | Obtener y verificar la build gestionada de ffmpeg (ADR-0038) | `python -m scripts.acquire_ffmpeg [--archive ZIP]` | Usuario (README, UC-01), mensajes del producto (`ffmpeg_discovery`), S2, `tests/ffmpeg_discovery/test_managed_ffmpeg_build.py` | `ehangor.command_line.composition_root`, `ehangor.ffmpeg_discovery.file_system_ffmpeg_locator`, `ehangor.ffmpeg_discovery.managed_build`; `urllib`, `zipfile`, `hashlib` | `third_party/ffmpeg/SOURCE.md` | Cualquiera; la build es de Windows | Una vez por clon | Vigente |
| S2 | Ejecutar la campaña de validación en Windows identificada por commit | Dot-sourcing de `scripts/windows/validation_campaign.ps1` | Evaluador en Windows | V1, E3, S1, `ehangor` | Variables de la sesión | Windows | Por campaña | Vigente; no se ejecuta en esta instrucción (§5) |
| V1 | Ejecutar los siete gates en orden con stop-on-error; registrar la ejecución | `python -m tools.verification.run_checks [--record RUTA] [-- ARGS]` | Usuario, R4, S2 | `tools.documentation.layout`; subprocesos ruff, mypy, lint-imports, V2, V3, sphinx-build, pytest | `CHECKS`, `DOCS_COMMAND` | Linux y Windows | Antes de cada publicación | Vigente; adaptado en la 1.2.0 |
| V2 | Consistencia estructural del modelo de requisitos y de sus vistas generadas (§8) | `python -m tools.requirements.check_requirements_model [--write] [--root] [--documentation-root]` | V1 (gate `requirements`), usuario | `tools.documentation.anchors`, `generated_sections`, `layout` | Rutas relativas a la raíz documental | Cualquiera | Cada ejecución de V1 | Vigente; dividido en la 1.2.0 |
| V3 | Consistencia estructural de la matriz de cumplimiento | `python -m tools.governance.check_compliance [--write] [--root] [--documentation-root]` | V1 (gate `requirements`), usuario | `tools.documentation.generated_sections`, `layout` | Ídem | Cualquiera | Cada ejecución de V1 | Nuevo (separado de V2) |
| D1 | Una fila de disposición por documento; mide referencias y dependencias | `python -m tools.documentation.document_disposition --data CSV [--output MD] [--root]` | Usuario (matriz de disposición documental) | `git ls-files`; `tools.documentation.layout` | `--root` (por defecto la raíz documental) | Cualquiera | Al cualificar la reorganización | Vigente |
| R1 | Convenciones de mensajes de commit | `python tools/repository/check_commit_message.py ARCHIVO`; función `commit_message_problems` | R2, usuario | — | Longitudes 50 y 72 | Cualquiera | Cada commit | Vigente |
| R2 | Despachar los hooks; activarlos y comprobar su activación; política de publicación | `python -m tools.repository.git_hooks commit-msg|pre-push|install|check` | R3, R4, usuario | R1; `git`; V1 | `core.hooksPath` | Cualquiera con `sh` | Cada commit y push | Vigente; activación rediseñada en la 1.2.0 |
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
| V2 | Markdown de la raíz documental y `README.md` | Solo con `--write`: secciones generadas de `use-case-model.md`, `functional-requirements.md`, `traceability.md` | — | 0, 1, 2 | Problemas y conteos en la salida | 73 en `tests/tools/requirements/` | Mezcla aún enlaces, decisiones y plan (§6) | Enlaces y anclas también los comprueba Sphinx con `-W` (justificación en el modelo de verificación, §11) |
| V3 | `project-management/compliance-matrix.md` | Solo con `--write`: la vista por ámbitos | — | 0, 1, 2 (sin matriz o sin obligaciones) | Población (obligaciones, aplicables) y problemas | 45 en `tests/tools/governance/` (con `docs/source` y `doc`) | Estructural: no descubre obligaciones ni juzga evidencia | — |
| D1 | `git ls-files` de la raíz documental, CSV | `--output` (entre marcas si existen) | — | 0, 1, 2 | Tabla de disposición | 7 en `tests/tools/documentation/` | — | Reescritura entre marcas propia (§6) |
| R1 | Archivo del mensaje | — | — | 0, 1, 2 (uso) | Asunto, longitud, incumplimientos | 6 en `tests/tools/repository/` | — | — |
| R2 | Mensaje, referencias publicadas, `git status` | `core.hooksPath`; borra copias propias y el stub de Git LFS de `.git/hooks` | Ejecuta V1 en `pre-push` | 0; 1 rechazo; 2 uso | Mensajes de rechazo | 15 en `tests/tools/repository/` (incluido un clon limpio) | Un hook ajeno impide activar (decisión deliberada) | — |
| R3, R4 | Argumentos y entrada estándar de Git | — | — | Los de R2; 2 si falta `uv` | — | Las de R2 | `pre-push` usa una tubería cuyo último comando es el que decide (documentado en el propio hook) | — |
| I1 | Clon de referencia, CSV | `--output` | — | 0, 1, 2 | Inventario de kaupamex-docs | 6 en `tests/tools/research/` | — | Reescritura entre marcas propia (§6) |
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
| `link_problems`, `LINK` | Enlaces y anclas rotos (calidad documental) | Todo Markdown + `README.md` | `anchors_of` | `main` | `test_a_broken_link_fails`, `test_a_broken_anchor_fails` | V2 | `DEFER` `SPLIT` | Candidata `tools/documentation/`, cuando la transición a RST cambie la forma de los enlaces |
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
| `has_cycle`, `dependency_problems`, `pending_identifiers`, `planning_context`, `planning_row_problems`, `flow_coverage_problems`, `candidate_flows`, `candidate_planning_problems`, `use_case_coverage_problems`, `plan_problems`, `proposal_problems` y estados de planificación | Cobertura del plan de E3 (gestión) y propuestas frente a aprobados | Plan de E3, hoja de ruta, registro de decisiones, BR, SUP | `use_case_rows`, `marked_rows` | `main` | `test_the_e3_plan_*`, `test_each_planning_state_*`, `test_a_proposal_is_not_mixed_*` y otras | V2 | `DEFER` `SPLIT` | Candidata `tools/governance/`, cuando el plan cambie; hoy depende del interior del modelo |
| `DECISION`, `DECISION_TABLE`, `DECISION_STATES`, `decision_problems` | Registro de decisiones completo (gobierno) | `governance.md`, análisis | `defined_identifiers`, `marked_rows` | `main` | `test_the_decision_register_*`, `test_a_missing_decision_register_fails` | V2 | `DEFER` `SPLIT` | Candidata `tools/governance/`, con una biblioteca del modelo |
| `REFUSED`, `REQUIRED_INPUTS`, `refusal_reasons` | Rehusar sin población | README, raíz, especificaciones, modelo | — | `main` | `test_an_empty_root_*`, `test_an_empty_use_case_population_*` y dos más | V2 | `ADAPT` (`REQUIRED_INPUTS` pasa a la función) | V2 |
| `main` | Interfaz, orden de comprobaciones y veredicto | — | Todas | V1, usuario | `test_a_coherent_model_passes` | V2 | `ADAPT` (`--documentation-root`) | V2 |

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

- Separar enlaces (hacia `tools/documentation/`), plan de E3 y registro de decisiones (hacia `tools/governance/`) cuando la transición a RST o un cambio del plan lo justifiquen; antes, extraer una biblioteca del modelo de requisitos para no duplicar su interpretación.
- Unificar la reescritura entre marcas de D1 e I1 con `generated_sections.py` cuando cambien.
- Trasladar S1 a `tools/dependencies/` solo si se decide cambiar los mensajes del producto que citan su orden.
- Probar en Windows las dos rutas cambiadas en S2 durante la próxima campaña autorizada.
