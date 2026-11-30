# Multiplexación multilingüe con FFmpeg (pistas de audio y subtítulos)

Actividad `multilingual-muxing` del Persistent Agent Workspace. Contenido operativo recuperado
de directorios temporales; **no es una autoridad**. La evidencia canónica y el
conocimiento consolidado están en las autoridades de destino.

## Objetivo

Observar con material sintético qué operaciones de contenedor (MKV, MP4) conservan pistas de audio y subtítulos sin recodificar, con estilos, bilingüe, desfase, remultiplexación y el postprocesador de yt-dlp.

## Autoridades de destino

- `doc/knowledge-base/research/multimedia-playback-analysis.rst`

## Evidencia publicada

- `doc/quality/experiments/multilingual-muxing-experiment.json`

## Artefactos conservados

| Ruta | Papel | SHA-256 | Identidad |
|---|---|---|---|
| `scripts/run.sh` | script | `c34d079b76bd…` | coincide con 1 registro(s) |
| `scripts/embed_subs_pp.py` | script | `087cf84a31e6…` | coincide con 1 registro(s) |
| `results/extended-run/experiment.log` | result | `92ed55fae5fc…` | coincide con 1 registro(s) |
| `results/baseline-run/experiment.log` | result | `1f5d2ad01d2a…` | sin hash registrado |
| `results/baseline-run/before.sha` | result | `be73087c7c61…` | sin hash registrado |
| `results/baseline-run/es.srt` | result | `cd1c08946bfa…` | sin hash registrado |
| `results/baseline-run/en.vtt` | result | `d2f8264dfea8…` | sin hash registrado |

Los nombres de los guiones se conservan tal como se usaron (identidad por nombre y
SHA-256), aunque no sigan *kebab-case*.

## Cómo reproducir

- `bash scripts/run.sh <carpeta-vacía> <python-con-yt_dlp> > experiment.log` y comparar con `results/extended-run/experiment.log` y con inputs_sha256, outputs_sha256 e input_packet_sha256 del JSON publicado.
- La ejecución base (1.4.1) no tiene guion: sus órdenes están en el §6 de multimedia-playback-analysis.rst y su registro en results/baseline-run/.

## Verificación de la recuperación

- run.sh y embed_subs_pp.py coinciden con provenance.script y provenance.helper; experiment.log coincide con provenance.log.
- Nueva ejecución de run.sh (ffmpeg 6.1.1-3ubuntu5, yt-dlp 2026.11.23): 11/19 SHA-256 de entradas y salidas iguales a los publicados (todas las entradas, MP4 y SRT); los 8 contenedores MKV difieren; todos los hashes de paquetes del registro son iguales.
- La diferencia de los MKV es la que anticipa stability_note del JSON publicado (metadatos del multiplexor); el registro solo difiere además en la ruta absoluta de E8.

## Limitaciones

- scripts/mux.py está atado al registro conservado: afirma los tiempos medidos de esa ejecución (mux.py:8, burn_seconds=0.149 y copy_seconds=0.043) y los SHA-256 de entradas, salidas y paquetes escritos en él (mux.py:94-99), así que solo regenera el JSON publicado desde ese registro y no analiza otra ejecución; sobre el registro de una ejecución nueva de run.sh falla con AssertionError en la línea 8 (/tmp/kr2-work/mux-baseline-run.err, segunda pasada). Añadido por preservation-corrections (P8 de clean-configuration-recovery).
- Los SHA-256 de contenedores MKV cambian entre ejecuciones (metadatos del multiplexor); los hashes de paquetes y de salidas MP4/SRT son estables (stability_note del JSON publicado; confirmado en esta recuperación).
- El registro de una ejecución anterior de la 1.4.2 (e2.mkv 43f19fc4…) no se conservó (stability_note).

## No conservado (con disposición)

- `/tmp/exp142/playback/data` — DISCARDED: Medios y subtítulos sintéticos generados por run.sh; SHA-256 registrados en el JSON publicado
- `/tmp/ctx142/findings/product-platform-experiment.log` — SUPERSEDED: Copia idéntica del registro conservado
- `/tmp/ctx141/findings/playback-experiment.log` — SUPERSEDED: Copia idéntica del registro conservado
- `/tmp/exp141-playback (medios)` — DISCARDED: Medios sintéticos (lavfi) regenerables con las órdenes del §6
- `registro de una ejecución anterior de la 1.4.2 (e2.mkv 43f19fc4…)` — NOT_RECOVERED: La evidencia publicada declara que su registro no se conservó; no se localizó en /tmp

Procedencia completa, referencias, dependencias y condiciones: `manifest.json`.

## Segunda pasada de recuperación

Generador del JSON de evidencia (mux.py): con results/extended-run/experiment.log, scripts/run.sh y scripts/embed_subs_pp.py regenera multilingual-muxing-experiment.json salvo la redacción posterior de stability_note.

Procedencia: `/tmp/corr-scripts/gen`.

| Ruta | Papel | SHA-256 | Origen |
|---|---|---|---|
| `scripts/mux.py` | script | `9e1ecb85803d…` | `corr-scripts/gen/mux.py` |

Reproducción:

- python3 -I scripts/mux.py results/extended-run/experiment.log scripts/run.sh scripts/embed_subs_pp.py > out.json; difiere de la evidencia publicada solo en experiment.stability_note (Ejecutado en la segunda pasada).

Disposición del resto de esos directorios: `recovery-inventory/inventory.tsv`.
