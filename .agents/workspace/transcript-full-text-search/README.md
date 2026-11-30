# Búsqueda de texto completo en segmentos de transcripción (SQLite FTS5)

Actividad `transcript-full-text-search` del Persistent Agent Workspace. Contenido operativo recuperado
de directorios temporales; **no es una autoridad**. La evidencia canónica y el
conocimiento consolidado están en las autoridades de destino.

## Objetivo

Comprobar si un segmento temporizado se localiza con su instante sin LLM, con tres tokenizadores FTS5 sobre un corpus sintético es/ru/zh/en.

## Autoridades de destino

- `doc/knowledge-base/research/search-and-retrieval-analysis.rst`

## Evidencia publicada

- `doc/quality/experiments/transcript-full-text-search.json`

## Artefactos conservados

| Ruta | Papel | SHA-256 | Identidad |
|---|---|---|---|
| `scripts/fts_segments.py` | script | `50347eddf23a…` | coincide con 2 registro(s) |
| `results/fts-result.json` | result | `f09a5c8c2d2c…` | coincide con 1 registro(s) |
| `results/fts-evidence.json` | result | `7232c4a8d228…` | coincide con 1 registro(s) |

Los nombres de los guiones se conservan tal como se usaron (identidad por nombre y
SHA-256), aunque no sigan *kebab-case*.

## Cómo reproducir

- `python3 -I scripts/fts_segments.py > fts-result.json` y comparar con `results/fts-result.json` (SHA-256 f09a5c8c… registrado en el JSON publicado; idéntico en esta recuperación) y con la matriz `results.matrix` del JSON publicado.

## Verificación de la recuperación

- fts_segments.py coincide con provenance.script (50347edd…); fts-result.json y fts-evidence.json coinciden con provenance.raw_result y provenance.summary.
- Nueva ejecución (Python 3.13.18, SQLite 3.53.1) produce fts-result.json idéntico (SHA-256 f09a5c8c…e3).
- La matriz derivada de la salida es igual a results.matrix del JSON publicado (3 tokenizadores, 36 celdas).

## Limitaciones

- fts-evidence.json (resumen intermedio) se conserva porque su SHA-256 está registrado y porque es entrada de scripts/fts.py, que regenera el JSON publicado byte a byte (comprobado por preservation-corrections el 2026-11-30, Python 3.13.18, SQLite 3.53.1). La limitación anterior («no se regenera con un guion conservado») quedó superada en la segunda pasada, al recuperarse fts.py.

## No conservado (con disposición)

- (ninguno)

Procedencia completa, referencias, dependencias y condiciones: `manifest.json`.

## Segunda pasada de recuperación

Generador del JSON de evidencia (fts.py): con scripts/fts_segments.py, results/fts-result.json y results/fts-evidence.json regenera transcript-full-text-search.json byte a byte.

Procedencia: `/tmp/corr-scripts/gen`.

| Ruta | Papel | SHA-256 | Origen |
|---|---|---|---|
| `scripts/fts.py` | script | `fe0e50ab4346…` | `corr-scripts/gen/fts.py` |

Reproducción:

- python3 -I scripts/fts.py scripts/fts_segments.py results/fts-result.json results/fts-evidence.json > out.json; igual byte a byte a doc/quality/experiments/transcript-full-text-search.json (Ejecutado en la segunda pasada).

Disposición del resto de esos directorios: `recovery-inventory/inventory.tsv`.
