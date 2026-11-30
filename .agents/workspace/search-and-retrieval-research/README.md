# Búsqueda y recuperación: metadatos GGUF del modelo integrado y SmolVectorDB

Actividad `search-and-retrieval-research` del Persistent Agent Workspace. Contenido operativo recuperado
de directorios temporales; **no es una autoridad**. La evidencia canónica y el
conocimiento consolidado están en las autoridades de destino.

## Objetivo

Conservar el lector GGUF propio, el arnés de SmolVectorDB (desbordamiento detectado con ASan) y sus salidas.

## Autoridades de destino

- `doc/knowledge-base/research/search-and-retrieval-analysis.rst`

## Evidencia publicada

- (ninguno)

## Artefactos conservados

| Ruta | Papel | SHA-256 | Identidad |
|---|---|---|---|
| `scripts/gguf_meta.py` | script | `0d829931bfa5…` | sin hash registrado |
| `scripts/smolvectordb/harness.cpp` | script | `b1f8bf51c27d…` | sin hash registrado |
| `scripts/smolvectordb/harness_padded.cpp` | script | `e1565bd08703…` | sin hash registrado |
| `results/minilm-gguf-meta.json` | result | `5f827b0ea3c1…` | sin hash registrado |
| `results/smolvectordb-evidence.json` | result | `195b2102522c…` | sin hash registrado |
| `results/smolvectordb-run-asan.log` | result | `f0b5a1ccbb11…` | sin hash registrado |
| `results/smolvectordb-run-padded.log` | result | `bbb9292bde45…` | sin hash registrado |
| `findings/retrieval-agent.md` | finding | `9ade4d97b9df…` | sin hash registrado |

Los nombres de los guiones se conservan tal como los registra la evidencia
(identidad por nombre y SHA-256), aunque no sigan *kebab-case*.

## Cómo reproducir

- `python3 -I scripts/gguf_meta.py <gguf>` → results/minilm-gguf-meta.json.
- Compilar `scripts/smolvectordb/harness.cpp` con `g++ -fsanitize=address` incluyendo VectorDB.cpp del sujeto por ruta y comparar con results/smolvectordb-run-asan.log; `harness_padded.cpp` es la variante con búfer completo (results/smolvectordb-run-padded.log).

## Limitaciones

- Los binarios del arnés no se conservan (reconstruibles).
- Las copias de README de referencias visuales (CLIP, Depth-Anything, Segment-Anything) no se conservan: contenido de terceros.

## No conservado (con disposición)

- `/tmp/exp142/retrieval/readme-*.md` — DISCARDED: Copias de README de terceros
- `/tmp/exp142/retrieval/smolvectordb/harness_asan, harness_padded` — DISCARDED: Binarios reconstruibles
- `/tmp/exp142/retrieval/run_checks-worktree.log` — DISCARDED: Salida de gates de un árbol de trabajo

Procedencia completa, referencias, dependencias y condiciones: `manifest.json`.
