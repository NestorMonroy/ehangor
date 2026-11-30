# Transcripción con whisper.cpp en CPU (tiny.en, base.en)

Actividad `whisper-cpp-cpu-transcription` del Persistent Agent Workspace. Contenido operativo recuperado
de directorios temporales; **no es una autoridad**. La evidencia canónica y el
conocimiento consolidado están en las autoridades de destino.

## Objetivo

Comprobar si una compilación fijada de whisper.cpp transcribe un flujo inglés corto de uso permitido en CPU Linux y con qué carga, RTF, RSS, error y cancelación.

## Autoridades de destino

- `doc/knowledge-base/research/inference-qualification-analysis.rst`

## Evidencia publicada

- `doc/quality/experiments/whisper-cpp-cpu-transcription.json`

## Artefactos conservados

| Ruta | Papel | SHA-256 | Identidad |
|---|---|---|---|
| `scripts/prepare_audio.py` | script | `54e24139d581…` | coincide con 1 registro(s) |
| `scripts/run_whisper_experiment.py` | script | `af850574a4e6…` | coincide con 1 registro(s) |
| `scripts/finalize_evidence.py` | script | `cd8d029cc34c…` | coincide con 1 registro(s) |
| `results/raw-run.json` | result | `355e39a793e6…` | sin hash registrado |
| `results/cmake-config.log` | result | `d06698b3913d…` | sin hash registrado |
| `results/cmake-build.log` | result | `4044e1f232b3…` | sin hash registrado |

Los nombres de los guiones se conservan tal como los registra la evidencia
(identidad por nombre y SHA-256), aunque no sigan *kebab-case*.

## Cómo reproducir

- Regenerar la evidencia publicada: `python3 -I scripts/finalize_evidence.py results/raw-run.json <salida>.json scripts/prepare_audio.py scripts/run_whisper_experiment.py scripts/finalize_evidence.py` con el manifiesto de edge-llm-bench, el clon de whisper.cpp y el binario en las rutas fijas del guion (byte a byte idéntico en esta recuperación, con los guiones en sus rutas originales).
- Repetir: `prepare_audio.py` concatena los diez WAV del manifiesto; `run_whisper_experiment.py` ejecuta whisper-cli tres veces por modelo y escribe el JSON bruto.

## Verificación de la recuperación

- prepare_audio.py, run_whisper_experiment.py y finalize_evidence.py coinciden con provenance.scripts; los 10 WAV, el flujo concatenado y el binario whisper-cli presentes en /tmp coincidían con los SHA-256 registrados.
- finalize_evidence.py sobre results/raw-run.json (con los guiones en sus rutas originales) regenera el JSON publicado byte a byte.

## Limitaciones

- results/raw-run.json es la salida bruta de run_whisper_experiment.py (antes de finalize_evidence.py); en /tmp se llamaba whisper-cpp-cpu-transcription.json y se renombra para no confundirlo con la evidencia publicada.
- finalize_evidence.py escribe en el JSON la ruta de los guiones que recibe; regenerar con otras rutas cambia esos campos.

## No conservado (con disposición)

- `/tmp/ref141/qual-exp/audio` — DISCARDED: Audio de terceros (CC BY 4.0); los 10 WAV y el flujo concatenado coinciden con los SHA-256 registrados
- `/tmp/ref141/qual-exp/models` — DISCARDED: Pesos de terceros con URL, revisión y SHA-256
- `/tmp/ref141/qual-exp/whisper-src` — DISCARDED: Clon de terceros en la revisión registrada
- `/tmp/ref141/qual-exp/whisper-build` — DISCARDED: Compilación reconstruible; binario coincide con e0b71515…
- `/tmp/ref141/qual-exp/final.csv` — SUPERSEDED: Copia de la CSV de disposición de ese momento
- `/tmp/ref141/qual-exp/run_checks.log` — DISCARDED: Salida de gates de un árbol de trabajo

Procedencia completa, referencias, dependencias y condiciones: `manifest.json`.
