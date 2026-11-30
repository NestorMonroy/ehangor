# Recuperación experimental desde una configuración limpia (§205)

Rol `qa` con apoyo de `devops`. Instrucción 1.4.3, §205. Clon de `97b50c5`
(ver `documentary-recovery.md`, «Configuración examinada»). Sin descargas: los
tres experimentos usan material sintético y herramientas ya presentes
(Python 3.13.18 con SQLite 3.53.1; ffmpeg y ffprobe 6.1.1-3ubuntu5 del sistema;
yt-dlp 2026.11.23 del entorno de `uv sync`).

## Selección

| Experimento | Motivo de la selección | Coste |
|---|---|---|
| `transcript-full-text-search` | Guion y resultado bruto con SHA-256 registrado en la evidencia publicada; sin dependencias externas | < 1 s |
| `multilingual-muxing` | ffmpeg 6.1.1-3ubuntu5 disponible, la misma versión registrada | 19 s |
| `integration-consistency` (sonda sintética y línea de integración de la 1.4.2) | Sonda de un verificador del proceso; los commits de la línea están en la historia | 5–7 min la sonda; 30 min la línea (26 commits) |

Descartados por proporcionalidad: los de ASR e inferencia (`asr-cpu-comparison`,
`qwen3-asr-transcription`, `whisper-cpp-cpu-transcription`,
`model2vec-batch-order`) necesitan modelos o binarios que no están en el
repositorio (§205: no descargar modelos).

## Clasificación usada

- **Recuperación de medios:** los artefactos conservados existen y su SHA-256
  coincide con el manifiesto y, si lo hay, con el registro publicado.
- **Reconstrucción:** se rehace un medio no conservado a partir de su
  descripción o su contenido registrado.
- **Reproducción parcial:** se ejecuta el procedimiento y parte de los
  resultados coincide byte a byte; el resto difiere por una causa declarada.
- **Reproducción exacta:** mismo procedimiento y resultados byte a byte
  iguales a los registrados.
- **Reproducción independiente:** otro procedimiento, implementación o
  entorno distinto llega al mismo resultado.

## 1. `transcript-full-text-search`

| Aspecto | Comprobación | Resultado |
|---|---|---|
| Identidad de guiones | `sha256sum`: `fts_segments.py` = `50347edd…e161`, `fts.py` = `fe0e50ab…1448` | Iguales al manifiesto; `fts_segments.py` también igual al registrado en `provenance.script` del JSON publicado. `fts.py` no tiene hash registrado en la evidencia (`NO_REGISTERED_HASH`, declarado en el manifiesto) |
| Configuración | Corpus y consultas escritos en el propio guion | Sin archivos de configuración |
| Procedencia | Manifiesto: origen `/tmp/exp142/retrieval/…` y `/tmp/corr-scripts/gen/fts.py`; commit de evidencia `20c4fe5` | Las rutas `/tmp` solo identifican el origen (declarado en `recovery`) |
| Dependencias | Python 3.13.18, SQLite 3.53.1 (FTS5, `trigram`) | Las mismas versiones en este entorno (comprobado) |
| Procedimiento | `python3 -I scripts/fts_segments.py > fts-result.json`; `python3 -I scripts/fts.py scripts/fts_segments.py fts-result.json results/fts-evidence.json > evidence.json` | Ambos con código 0 |
| Correspondencia | `fts-result.json` nuevo: SHA-256 `f09a5c8c…f8e3`, igual al conservado y al registrado. `evidence.json` regenerado: SHA-256 `4b306fa6…23cc`, **idéntico byte a byte** a `doc/quality/experiments/transcript-full-text-search.json` (`scripts/diff-json-paths.py`: sin diferencias) | Coincide |

**Clasificación:** recuperación de medios completa; **reproducción exacta**
del resultado bruto y de la evidencia publicada. No es independiente: mismo
guion y mismas versiones de Python y SQLite que la ejecución original.

**Defecto (comprobado):** `README.md` de la actividad, «Limitaciones», dice que
el JSON publicado «no se regenera con un guion conservado»; la «Segunda
pasada» del mismo archivo y el manifiesto (`reproduction`) dicen que `fts.py`
lo regenera byte a byte, y aquí se ha regenerado. La limitación quedó
desactualizada tras la segunda pasada. La regeneración usa como entrada
`results/fts-evidence.json`, que es un resumen escrito a mano (observaciones),
no producido por un guion: la evidencia depende de ese medio conservado.

**Observación (comprobado):** `manifest.json` → `integration.state` =
`PENDING_INTEGRATION`, `commit` = `null`, mientras que `disposition` y el
índice del workspace dicen `PRESERVED_AS_EVIDENCE` y el índice declara
integradas las carpetas en `process/agent-development-reconciliation`.

## 2. `multilingual-muxing`

| Aspecto | Comprobación | Resultado |
|---|---|---|
| Identidad de guiones | `run.sh` `c34d079b…`, `embed_subs_pp.py` `087cf84a…`: `MATCHES_REGISTERED`; `mux.py` `9e1ecb85…`: sin hash registrado (declarado) | `verify_preserved.py`: 0 problemas |
| Configuración | Material sintético generado por `run.sh` (lavfi y subtítulos en el guion); sin red | — |
| Procedencia | Orígenes `/tmp/exp142/playback-scripts/…`, `/tmp/exp141-playback/…`; medios regenerables `DISCARDED`; registro de una ejecución anterior `NOT_RECOVERED` (declarado) | Coherente con el JSON publicado (`stability_note`) |
| Dependencias | ffmpeg/ffprobe 6.1.1 con libx264 y libass; Python con yt_dlp | ffmpeg 6.1.1-3ubuntu5 (misma compilación registrada); yt-dlp 2026.11.23 (la registrada) |
| Procedimiento | `bash scripts/run.sh <vacía> <clon>/.venv/bin/python > experiment.log` | Código 0, 150 líneas (iguales en número a las del registro conservado) |
| Correspondencia | `scripts/compare-muxing-run.py` → `results/multilingual-muxing-comparison.json` | Entradas 7/7 iguales; hashes de paquetes 3/3 iguales; salidas publicadas 4/12 iguales (las MP4); las 8 MKV difieren. Líneas distintas del registro: 8 hashes de MKV, 2 tiempos medidos, 2 líneas de inodo y prefijo del hash de la MKV, 1 ruta absoluta |

Generador de la evidencia (`mux.py`):

- Con el registro conservado: el JSON regenerado difiere del publicado solo
  en `stability_note` (`diff-json-paths.py`), como declara el manifiesto.
- Con el registro nuevo: termina con `AssertionError` en la línea 8
  (`assert "burn_seconds=0.149" in log and "copy_seconds=0.043" in log`).
  `mux.py` transcribe la ejecución conservada; no sirve para analizar otra
  ejecución. El manifiesto lo describe como generador desde
  `results/extended-run/experiment.log`, sin decir que está atado a ella.

**Clasificación:** recuperación de medios completa; **reproducción parcial**
del experimento (entradas, paquetes y salidas MP4 byte a byte; MKV distintas
por la causa que declara `stability_note`, no comprobada aquí más allá de la
igualdad de los hashes de paquetes); reconstrucción exacta de la evidencia
publicada salvo un campo redactado después. Mismas versiones de ffmpeg y
yt-dlp que la ejecución original: no es independiente.

## 3. `integration-consistency`

| Aspecto | Comprobación | Resultado |
|---|---|---|
| Identidad de guiones | `check_integration_line.sh` SHA-256 `927e5543…` | Igual al manifiesto |
| Configuración | Ninguna; `PYTHON` fija el intérprete | Se usó el `.venv` del clon |
| Procedencia | Manifiesto: coordinador, 1.4.3 §87–§91, base `5d15513` | — |
| Dependencias | Verificadores `tools.documentation.*` de cada commit examinado; Git | Presentes en cada commit |
| Procedimiento (sonda) | **No conservado.** El README describe la sonda («documento nuevo sin fila ni índice; después fila, índice y vista en el mismo commit»); los commits `9c56e93` y `6790fb2` del resultado existen en el almacén de objetos del clon pero **ninguna referencia los contiene** (`git for-each-ref --contains 9c56e93`: 0, también en el repositorio de origen). Un clon por red no los traería (inferencia del funcionamiento de Git; no comprobado con un clon remoto) | Defecto: medio de reproducción no durable |
| Correspondencia (commits registrados) | `check_integration_line.sh <clon> 698bae0..6790fb2` | `results/synthetic-probe-recorded-commits.tsv` **idéntico byte a byte** a `results/synthetic-probe.tsv` conservado |
| Correspondencia (sonda reconstruida) | `scripts/reconstruct-synthetic-probe.sh` sobre `97b50c5` (rama desechable en el clon) | `results/synthetic-probe-reconstructed.tsv`: incompleto FAIL/PASS/FAIL, completo PASS/PASS/PASS, mismos veredictos. Los blobs del documento, la fila CSV y el índice son idénticos a los de `6790fb2`; la vista generada difiere (otra base) |
| Línea de integración de la 1.4.2 | `check_integration_line.sh <clon> 3a96c90..5d15513` | Ver «Línea de integración» |

**Clasificación:** recuperación de medios del instrumento; **reproducción
exacta** de la línea de integración de la 1.4.2 y del resultado de la sonda sobre los commits registrados (que solo
existen como objetos no referenciados); **reconstrucción** de la sonda desde
su contenido con los mismos veredictos sobre otra base.

### Línea de integración

`PYTHON=<clon>/.venv/bin/python bash
.agents/workspace/integration-consistency/scripts/check_integration_line.sh
<clon> 3a96c90..5d15513 out.tsv`: 26 commits *first-parent*, código 1
(esperado: hay commits que fallan), 30 min 29 s de pared y 16 min de CPU de
usuario en 2 vCPU compartidas con otras actividades.
`results/integration-line-3a96c90-5d15513.tsv` es **idéntico byte a byte** al
conservado en `integration-consistency/results/` (17 commits con al menos un
FAIL). **Reproducción exacta** con el mismo instrumento y la misma historia;
no independiente.

## Frontera

Hecho: FTS (exacta), muxing (parcial), sonda (exacta sobre commits registrados
y reconstrucción), línea de integración de la 1.4.2 (exacta). No queda nada
pendiente en este archivo. Reanudación: `scripts/` y los comandos de este archivo sobre un clon de
`97b50c5`.
