# Comparación de ASR en CPU (whisper.cpp, Moonshine, sherpa-onnx)

Actividad `asr-cpu-comparison` del Persistent Agent Workspace. Contenido operativo recuperado
de directorios temporales; **no es una autoridad**. La evidencia canónica y el
conocimiento consolidado están en las autoridades de destino.

## Objetivo

Medir error, memoria, CPU y carga de varias combinaciones ASR en CPU sobre habla leída corta en inglés y español y sobre un archivo largo con y sin VAD; reproducir el resultado de whisper.cpp anterior.

## Autoridades de destino

- `doc/knowledge-base/research/speech-processing-analysis.rst`
- `doc/knowledge-base/research/inference-qualification-analysis.rst`

## Evidencia publicada

- `doc/quality/experiments/asr-cpu-comparison.json`

## Artefactos conservados

| Ruta | Papel | SHA-256 | Identidad |
|---|---|---|---|
| `scripts/prepare_spanish_audio.py` | script | `f02fd89c2371…` | coincide con 1 registro(s) |
| `scripts/prepare_long_spanish.py` | script | `e93a1583046d…` | coincide con 1 registro(s) |
| `scripts/asr_worker.py` | script | `071f627ed085…` | coincide con 1 registro(s) |
| `scripts/run_asr_campaign.py` | script | `fcbe01403565…` | coincide con 2 registro(s) |
| `scripts/finalize_campaign.py` | script | `5dfe73ff9940…` | coincide con 1 registro(s) |
| `configuration/campaign.json` | configuration | `19e7d9a3f4f8…` | coincide con 1 registro(s) |
| `configuration/provenance.json` | configuration | `338cc264b762…` | sin hash registrado |
| `configuration/corpus-es-manifest.json` | configuration | `8536ebc075ff…` | sin hash registrado |
| `configuration/corpus-es-long-manifest.json` | configuration | `576075fbe2a9…` | sin hash registrado |
| `results/raw-merged.json` | result | `35e70a2c4971…` | sin hash registrado |
| `results/campaign.log` | result | `074136b6ee7b…` | sin hash registrado |
| `results/extra.log` | result | `9f9e1bea4070…` | sin hash registrado |
| `results/timing-aborted.log` | result | `96ab6c440d99…` | sin hash registrado |
| `findings/speech-agent.md` | finding | `7e72e4cb909e…` | sin hash registrado |

Los nombres de los guiones se conservan tal como los registra la evidencia
(identidad por nombre y SHA-256), aunque no sigan *kebab-case*.

## Cómo reproducir

- Regenerar la evidencia publicada sin modelos: `python3 -I scripts/finalize_campaign.py results/raw-merged.json configuration/campaign.json configuration/provenance.json <salida>.json` y comparar con `doc/quality/experiments/asr-cpu-comparison.json` (byte a byte idéntico en esta recuperación).
- Repetir la campaña: preparar los corpus con `prepare_spanish_audio.py` y `prepare_long_spanish.py` (manifiestos en `configuration/`), obtener pesos y ruedas por URL con revisión comprobando el SHA-256 del JSON publicado y ejecutar `run_asr_campaign.py` (driver) que lanza `asr_worker.py` por repetición. Los guiones contienen rutas absolutas de `/tmp/exp142/speech` que deben adaptarse.

## Verificación de la recuperación

- 6/6 medios registrados en provenance.scripts coinciden por SHA-256 (5 guiones y campaign.json).
- finalize_campaign.py sobre raw-merged.json, campaign.json y provenance.json regenera doc/quality/experiments/asr-cpu-comparison.json byte a byte (SHA-256 d70ec265…cbd, ambos).
- No se repitió la inferencia (§205: sin descargar modelos).

## Limitaciones

- raw-merged.json reúne raw-campaign.json (23 combinaciones) y raw-extra.json (1); las 24 combinaciones son idénticas a las de los originales y los campos de cabecera son los de raw-campaign.json (raw-extra.json difería solo en date_utc = 2026-11-29T22:29:27+00:00). El procedimiento de fusión no se conservó como guion.
- No se versionan audio, pesos, ruedas ni entorno virtual (recuperables por URL, revisión y SHA-256).

## No conservado (con disposición)

- `/tmp/exp142/speech/runs/raw-campaign.json` — SUPERSEDED: Contenido en raw-merged.json: 23/23 combinaciones idénticas y cabecera igual
- `/tmp/exp142/speech/runs/raw-extra.json` — SUPERSEDED: Contenido en raw-merged.json: 1/1 combinación idéntica; solo difiere date_utc (2026-11-29T22:29:27+00:00, registrado en el manifiesto)
- `/tmp/exp142/speech/out/asr-cpu-comparison.json` — INTEGRATED: Idéntico byte a byte a la evidencia publicada; no se duplica (§30)
- `/tmp/exp142/speech/audio` — DISCARDED: Audio de corpus de terceros (CC BY 4.0); se reconstruye con los guiones de preparación y el parquet por revisión; SHA-256 del flujo registrado y coincidente
- `/tmp/exp142/speech/models` — DISCARDED: Pesos de modelos de terceros; URL con revisión y SHA-256 por archivo en la evidencia publicada
- `/tmp/exp142/speech/wheels` — DISCARDED: Ruedas de terceros con SHA-256 registrado
- `/tmp/exp142/speech/venv` — DISCARDED: Entorno virtual reconstruible
- `/tmp/exp142/speech/rows.csv` — INTEGRATED: Filas propuestas idénticas en la autoridad
- `/tmp/obl142/speech-rows.csv` — INTEGRATED: Filas propuestas idénticas en la autoridad
- `/tmp/exp142/speech/proposed-disposition.csv` — SUPERSEDED: Copia de la CSV de disposición con las filas propuestas, ya integradas
- `/tmp/exp142/speech/proposed-index.diff` — SUPERSEDED: Propuesta de índice; el documento figura en el índice
- `/tmp/ref141/qual-exp/whisper-build/bin/whisper-cli` — DISCARDED: Compilación reconstruible; SHA-256 registrado coincide (e0b71515…)

Procedencia completa, referencias, dependencias y condiciones: `manifest.json`.
