# Cualificación de inferencia (metodología, corpus de referencia, análisis pareado)

Actividad `inference-qualification-research` del Persistent Agent Workspace. Contenido operativo recuperado
de directorios temporales; **no es una autoridad**. La evidencia canónica y el
conocimiento consolidado están en las autoridades de destino.

## Objetivo

Conservar los medios propios de la investigación de cualificación que no están en la autoridad: el análisis pareado de WER y la identidad de las fichas de corpus consultadas.

## Autoridades de destino

- `doc/knowledge-base/research/inference-qualification-analysis.rst`

## Evidencia publicada

- `doc/quality/experiments/whisper-cpp-cpu-transcription.json`

## Artefactos conservados

| Ruta | Papel | SHA-256 | Identidad |
|---|---|---|---|
| `scripts/wer_paired.py` | script | `45b48b75a7c6…` | coincide con 1 registro(s) |
| `results/paired.json` | result | `6b394365af6d…` | sin hash registrado |
| `results/dataset-card-hashes.txt` | result | `38237da03c6f…` | sin hash registrado |
| `findings/qualification-agent-first-run.md` | finding | `bcdaa5172650…` | sin hash registrado |
| `findings/qualification-agent-extension.md` | finding | `66e9d4529f7e…` | sin hash registrado |

Los nombres de los guiones se conservan tal como los registra la evidencia
(identidad por nombre y SHA-256), aunque no sigan *kebab-case*.

## Cómo reproducir

- `wer_paired.py` (SHA-256 45b48b75…332a5e citado en el análisis de cualificación) produce paired.json a partir de las transcripciones y la referencia del manifiesto; contiene rutas absolutas de /tmp que deben adaptarse.

## Limitaciones

- Las copias de fichas (cards/, pages/) no se conservan: contenido de terceros; solo sus prefijos de hash.

## No conservado (con disposición)

- `/tmp/exp142/qualification/cards` — DISCARDED: Copias de fichas de terceros; licencias y revisiones integradas en la autoridad; prefijos SHA-256 en results/dataset-card-hashes.txt
- `/tmp/exp142/qualification/pages` — DISCARDED: Copias de páginas de terceros
- `/tmp/exp142/qualification/ext1.rst` — INTEGRATED: Borrador: 250/250 líneas presentes literalmente en la autoridad
- `/tmp/exp142/qualification/ext2.rst` — INTEGRATED: Borrador: 396/396 líneas presentes literalmente
- `/tmp/exp142/qualification/ext3.rst` — INTEGRATED: Borrador: 255/257 líneas presentes literalmente; 2 no encontradas literalmente
- `/tmp/exp142/qualification/sect.py` — DISCARDED: Utilidad de lectura de secciones de fichas; sin valor de reproducción
- `/tmp/exp142/qualification/speech_update.py` — DISCARDED: Edición puntual de la autoridad; su resultado está en ella

Procedencia completa, referencias, dependencias y condiciones: `manifest.json`.
