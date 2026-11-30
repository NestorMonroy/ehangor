# Independencia de ejecución (§206) y dependencias no declaradas (§203)

Rol `qa` con apoyo de `devops`. Clon de `97b50c5` (ver
`documentary-recovery.md`). Medición: `scripts/check-runtime-independence.py`
→ `results/runtime-independence.json`.

## §206: funcionamiento ordinario

| Operación | Orden | Resultado |
|---|---|---|
| Instalación | `uv sync --offline` | Código 0; 53 paquetes de la caché de uv; `uv.lock`: 59 fuentes `registry` (PyPI) y 1 `editable` (el propio proyecto); ninguna fuente Git ni de ruta |
| Pruebas y verificaciones | `uv run python -m tools.verification.run_checks` | Código 0; siete verificaciones PASSED; 1142 pruebas pasadas, 16 deseleccionadas (`results/gates.json`) |
| Documentación | `uv run sphinx-build -E -W -q -b html doc <tmp>/html` | Código 0, sin avisos |
| CLI | `ehangor --help` | Código 0. Módulos cargados: 83 del paquete del clon, 260 del entorno virtual, 216 de la biblioteca estándar, 0 de otro origen; ningún módulo con `thyrox` en el nombre |
| Diagnóstico (UC-01) | `ehangor diagnose` | Código 0, «Environment ready»; ffmpeg y ffprobe del `PATH` con aviso «version not validated» (comportamiento documentado en `README.md` para sistemas no Windows) |

### Búsqueda de referencias en código, pruebas y configuración

`git grep -n -i "thyrox\|/tmp/" -- ehangor tools tests pyproject.toml`: 8
coincidencias.

| Ubicación | Clase | Fundamento (comprobado leyendo la línea) |
|---|---|---|
| `tests/media_extraction/test_progress_event_translator.py:21,22,32,33,42` | Dato de prueba | Valores de cadena (`filename`, `tmpfilename`) de un evento de progreso grabado; la prueba no accede a esa ruta |
| `tools/documentation/check_toctree.py:39` | Referencia documental | Nota de procedencia en el *docstring* (Thyrox, commit `5bc5c6b`); el mismo *docstring* dice «No usa la red ni un clon de otro repositorio» |
| `tools/experiments/technical_literals.py:21,22` | Referencia documental | Ejemplo de uso en el *docstring*; la ruta es un argumento (`--html`) |

Búsqueda ampliada (`kaupamex`, `smolchat`, `voiceblueprint`, `ogam`,
`off-grid`, `yt-dlp-gui-clone`, `queued-media-downloader`,
`reference-material`, `/home/`, `/root/`, `/mnt/`) en `ehangor tools tests
scripts .githooks pyproject.toml`: 20 coincidencias, ninguna en `ehangor/`.

| Grupo | Clase |
|---|---|
| `reference-material` en `pyproject.toml:51`, `tools/documentation/layout.py:18`, `check_links.py:18`, `check_report_identity.py:24` y pruebas de enlaces | Carpeta versionada del propio repositorio (ADR-0040), no un repositorio externo |
| `kaupamex-docs` en `tools/documentation/diagrams/plantuml.py:30`, `render_diagrams.py:17`, `tests/tools/documentation/diagrams/test_plantuml.py:89` | Referencia documental (procedencia con commit `8fa9ef9`) |
| `tools/research/reference_inventory.py:14,15` | Argumentos de ejemplo hacia archivos versionados de `doc/` |
| `queued-media-downloader` en `tests/real_environment_guard.py:38` y `tests/job_storage/test_predecessor_queue_database.py:1` | Protección de datos reales (ubicación que las pruebas no deben tocar) y compatibilidad con la cola del predecesor (ADR-0037); no lee un repositorio del predecesor |
| `/home/someone` en `tests/command_line/test_ffmpeg_locations.py:16` | Dato de prueba |

**Resultado:** ninguna dependencia de ejecución de Thyrox, de repositorios de
referencia ni de `/tmp` en el funcionamiento ordinario (comprobado por
búsqueda, ejecución de gates y carga de módulos). Las dependencias externas
de ejecución son las declaradas: PyPI (o la caché de uv) para `uv sync`, y
ffmpeg/ffprobe, declarados en `README.md` y `third_party/ffmpeg/SOURCE.md`.

Limitación: la carga de módulos se midió solo para `--help`; las rutas de
código de `run` y `enqueue` no se ejecutaron (requieren red y URL reales).

## §203: dependencias de la sesión, del agente y del entorno

| Dependencia examinada | Resultado | Evidencia |
|---|---|---|
| Conversación anterior | No necesaria para identificar los once elementos ni para ejecutar los gates y los tres experimentos | Esta actividad se hizo solo con el clon |
| Identidad de un agente | No necesaria. Los manifiestos registran `agent`/`created_by` solo como procedencia | `transcript-full-text-search/manifest.json` (`provenance.agent`), `integration-consistency/manifest.json` (`created_by`) |
| Temporales no preservados | Tres casos: (1) commits de la sonda `9c56e93` y `6790fb2` sin ninguna referencia que los contenga; (2) citas por número de línea de `/tmp/babok/babok.txt` y `/tmp/uml24-src/uml24.txt` en `doc/analysis/domain-model.rst:17,21`; (3) JSON de evidencia que nombran guiones por su ruta `/tmp` sin nombrar su copia del workspace (p. ej. `asr-cpu-comparison.json`) | `experimental-recovery.md` §3; `documentary-recovery.md` |
| Proveedor de IA | Ninguna dependencia encontrada: `.agents/README.md` declara independencia de proveedor; el código no importa ningún cliente de IA (`ehangor --help` sin módulos de otro origen) | `results/runtime-independence.json` |
| Thyrox como servicio | Ninguna (§206) | — |
| Configuraciones privadas no declaradas | `uv sync` funcionó sin red gracias a la caché de uv de la máquina (`~/.cache/uv`, 1,3 GB); con un clon en otra máquina haría falta acceso a PyPI (declarado en `uv.lock`, no comprobado aquí). La variable de entorno `UV_NATIVE_TLS` de la máquina provoca un aviso de uv en cada orden; no afecta al resultado. Los hooks dependen de `uv` en el `PATH` (declarado en `.githooks/*` y `README.md`) | Salida de `uv` |

## Frontera

Hecho: §206 y §203 con la evidencia citada. No queda trabajo pendiente en
este archivo.
