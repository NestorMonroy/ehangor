# Transcripción con Qwen3-ASR 0.6B en llama.cpp (CPU)

Actividad `qwen3-asr-transcription` del Persistent Agent Workspace. Contenido operativo recuperado
de directorios temporales; **no es una autoridad**. La evidencia canónica y el
conocimiento consolidado están en las autoridades de destino.

## Objetivo

Comprobar si Qwen3-ASR 0.6B (GGUF + proyector de audio que usa Off Grid AI) transcribe los corpus de la campaña ASR en CPU con los límites de Off Grid AI y qué ocurre por encima de unos 236 s con y sin VAD.

## Autoridades de destino

- `doc/knowledge-base/research/speech-processing-analysis.rst`

## Evidencia publicada

- `doc/quality/experiments/qwen3-asr-cpu-transcription.json`

## Artefactos conservados

| Ruta | Papel | SHA-256 | Identidad |
|---|---|---|---|
| `scripts/run_qwen3_asr.py` | script | `28d50e225cc7…` | coincide con 1 registro(s) |
| `scripts/vad_segment.py` | script | `0ee7cbe534a1…` | coincide con 1 registro(s) |
| `scripts/finalize_qwen3_asr.py` | script | `bfdf67b3244c…` | coincide con 1 registro(s) |
| `configuration/qwen3-asr-config.json` | configuration | `0a0dd4b7e480…` | coincide con 1 registro(s) |
| `results/raw-qwen3-asr.json` | result | `d68e40bd44b2…` | sin hash registrado |
| `results/smoke.json` | result | `3a8d5a2031d8…` | sin hash registrado |
| `results/qwen3-asr.log` | result | `5057b35f4188…` | sin hash registrado |
| `results/uptime-start.txt` | result | `1700143ed60d…` | sin hash registrado |
| `findings/experiments-agent.md` | finding | `3ff37c56fe26…` | sin hash registrado |

Los nombres de los guiones se conservan tal como los registra la evidencia
(identidad por nombre y SHA-256), aunque no sigan *kebab-case*.

## Cómo reproducir

- Regenerar la evidencia publicada sin modelos: `python3 -I scripts/finalize_qwen3_asr.py results/raw-qwen3-asr.json <salida>.json` y comparar con el JSON publicado (byte a byte idéntico en esta recuperación).
- Repetir la ejecución: compilar llama.cpp, descargar los GGUF por revisión y comprobar SHA-256, ajustar las rutas de `configuration/qwen3-asr-config.json` y ejecutar `run_qwen3_asr.py`; `vad_segment.py` produce los segmentos del caso con VAD.

## Verificación de la recuperación

- 4/4 medios registrados en provenance.scripts coinciden por SHA-256 (3 guiones y qwen3-asr-config.json); el quinto registro es run_asr_campaign.py de asr-cpu-comparison, también coincidente.
- finalize_qwen3_asr.py sobre results/raw-qwen3-asr.json regenera el JSON publicado byte a byte.
- Los binarios llama-server y llama-mtmd-cli presentes en /tmp coincidían con los SHA-256 registrados (no se conservan).

## Limitaciones

- Los segmentos de audio VAD (derivados de MLS) y los pesos no se versionan; se regeneran con vad_segment.py y las URL.
- findings/experiments-agent.md cubre también model2vec-batch-order.

## No conservado (con disposición)

- `/tmp/exp142/experiments/out/qwen3-asr-cpu-transcription.json` — INTEGRATED: Idéntico byte a byte a la evidencia publicada
- `/tmp/exp142/experiments/src/llama.cpp` — DISCARDED: Clon de terceros y compilación reconstruible; SHA-256 de llama-server y llama-mtmd-cli coinciden con los registrados
- `/tmp/exp142/experiments/models` — DISCARDED: Pesos borrados tras la ejecución (solo quedan README.md y src_sha.txt); URL, revisión y SHA-256 registrados
- `/tmp/exp142/experiments/audio/es-long-vad` — DISCARDED: Segmentos derivados del corpus MLS; regenerables
- `/tmp/exp142/experiments/proposals/rows.csv` — INTEGRATED: Filas idénticas en la autoridad
- `/tmp/exp142/experiments/proposals/run-checks.log` — DISCARDED: Salida de gates de un árbol de trabajo; los cierres están en closure-1-4-2-checks.json

Procedencia completa, referencias, dependencias y condiciones: `manifest.json`.
