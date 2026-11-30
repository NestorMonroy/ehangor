# Orden de lotes en StaticModel::encode (Model2Vec, Sentence-Embeddings-Android)

Actividad `model2vec-batch-order` del Persistent Agent Workspace. Contenido operativo recuperado
de directorios temporales; **no es una autoridad**. La evidencia canónica y el
conocimiento consolidado están en las autoridades de destino.

## Objetivo

Comprobar si StaticModel::encode devuelve los embeddings de un lote en el orden de entrada (hallazgo SR-12 del análisis de búsqueda y recuperación).

## Autoridades de destino

- `doc/knowledge-base/research/search-and-retrieval-analysis.rst`

## Evidencia publicada

- `doc/quality/experiments/model2vec-batch-order.json`

## Artefactos conservados

| Ruta | Papel | SHA-256 | Identidad |
|---|---|---|---|
| `scripts/harness/src/main.rs` | script | `d18e741e08ce…` | coincide con 1 registro(s) |
| `scripts/harness/Cargo.toml` | script | `f384368649e3…` | coincide con 1 registro(s) |
| `scripts/harness/Cargo.lock` | script | `874f137470e1…` | coincide con 1 registro(s) |
| `scripts/finalize_m2v.py` | script | `f4f47b568955…` | sin hash registrado |
| `results/threads-1.json` | result | `51cbe6433711…` | sin hash registrado |
| `results/threads-1.time` | result | `8316a64b8e87…` | sin hash registrado |
| `results/threads-2.json` | result | `1ad951208596…` | sin hash registrado |
| `results/threads-2.time` | result | `8316a64b8e87…` | sin hash registrado |
| `results/threads-4.json` | result | `45b2c17eff01…` | sin hash registrado |
| `results/threads-4.time` | result | `8316a64b8e87…` | sin hash registrado |
| `results/potion-base-8m-commits.txt` | result | `3e105a71b4e0…` | sin hash registrado |

Los nombres de los guiones se conservan tal como los registra la evidencia
(identidad por nombre y SHA-256), aunque no sigan *kebab-case*.

## Cómo reproducir

- Regenerar la evidencia publicada: copiar `results/threads-*.json` a `/tmp/exp142/experiments/runs/m2v/` (ruta fija en el guion) y ejecutar `python3 -I scripts/finalize_m2v.py <salida>.json` (byte a byte idéntico en esta recuperación).
- Repetir: clonar el sujeto en la revisión, ajustar la ruta #[path] de `scripts/harness/src/main.rs`, `cargo build --release` con el Cargo.lock conservado y ejecutar el binario con 1, 2 y 4 hilos sobre el modelo descargado por revisión.

## Verificación de la recuperación

- main.rs, Cargo.toml y Cargo.lock coinciden con harness.*_sha256 del JSON publicado; el binario de /tmp coincidía con binary_sha256 (no se conserva).
- finalize_m2v.py con results/threads-*.json regenera el JSON publicado byte a byte.

## Limitaciones

- finalize_m2v.py no tiene SHA-256 registrado en el JSON publicado: su identidad se demuestra solo porque regenera exactamente ese JSON.
- results/potion-base-8m-commits.txt es la lista de revisiones consultada para la observación lateral sobre los pesos incluidos en el sujeto.

## No conservado (con disposición)

- `/tmp/exp142/experiments/out/model2vec-batch-order.json` — INTEGRATED: Idéntico byte a byte a la evidencia publicada
- `/tmp/exp142/experiments/m2v-harness/target/release/m2v-batch-order-harness` — DISCARDED: Compilación reconstruible; SHA-256 registrado coincide (f49ee433…)
- `/tmp/exp142/experiments/m2v-model` — DISCARDED: Archivos del modelo de terceros (pesos ya borrados); tokenizer.json coincide con e67e803f…

Procedencia completa, referencias, dependencias y condiciones: `manifest.json`.
