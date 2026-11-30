# Inventario de referencias

Actividad `reference-inventory` del Persistent Agent Workspace. Contenido operativo recuperado
de directorios temporales; **no es una autoridad**. La evidencia canónica y el
conocimiento consolidado están en las autoridades de destino.

## Objetivo

Conservar hallazgos, guiones de inspección de /tmp y datos de disponibilidad del inventario de referencias.

## Autoridades de destino

- `doc/knowledge-base/research/reference-inventory.rst`

## Evidencia publicada

- (ninguno)

## Artefactos conservados

| Ruta | Papel | SHA-256 | Identidad |
|---|---|---|---|
| `findings/references-agent.md` | finding | `3f1f7e877313…` | sin hash registrado |
| `findings/inventory-agent-multimedia-run.md` | finding | `3521413b804c…` | sin hash registrado |
| `findings/inventory-agent-differential-run.md` | finding | `9ae7ef949fd2…` | sin hash registrado |
| `scripts/scan.sh` | script | `25ab0d8cc2b7…` | sin hash registrado |
| `scripts/avail.sh` | script | `27f26c2532c6…` | sin hash registrado |
| `results/scan.tsv` | result | `198ce59026f5…` | sin hash registrado |
| `results/avail.tsv` | result | `017ae3f8f0a1…` | sin hash registrado |
| `results/existing.tsv` | result | `fa2eb9f0d19c…` | sin hash registrado |
| `results/metrics.json` | result | `598ff4f3fce8…` | sin hash registrado |
| `results/hf-datasets.tsv` | result | `ab5352565f5e…` | sin hash registrado |
| `results/clone-playback.log` | result | `74bf21f88fa3…` | sin hash registrado (añadido por `preservation-corrections`, AP-09: órdenes de clonado de vlc, vlc-ios, mpv, FFmpeg, xbmc y jellyfin; tres `sparse-checkout set` fallaron con «is not a directory») |

Los nombres de los guiones se conservan tal como se usaron (identidad por nombre y
SHA-256), aunque no sigan *kebab-case*.

## Cómo reproducir

- `scripts/scan.sh` (solo lectura) enumeró repositorios .git de /tmp → results/scan.tsv; `scripts/avail.sh` comprobó disponibilidad → results/avail.tsv. results/hf-datasets.tsv: revisión, licencia y acceso de 26 conjuntos de Hugging Face consultados en la 1.4.2.

## Limitaciones

- (ninguno)

## No conservado (con disposición)

- `/tmp/exp142/inventory/corpora-id.rst, corpora-kn.rst, modalities.rst` — INTEGRATED: 208/208, 208/208 y 86/86 líneas presentes literalmente
- `/tmp/exp142/inventory/licenses.rst` — INTEGRATED: 149/156 líneas presentes literalmente en `reference-inventory.rst` (destino corregido por `preservation-corrections`, AP-08; antes `inference-qualification-analysis.rst`, que contiene 25/156); 7 no encontradas literalmente
- `/tmp/exp142/inventory/scripts` — INTEGRATED: Generadores (corpora.py, count.py, pend.py) de secciones ya integradas
- `/tmp/exp142/inventory (html, gates*.log, inv-before.rst, disposition-view.diff, p0.txt, p1.txt)` — DISCARDED: Construcciones, salidas de gates y copias de autoridades
- `/tmp/ctx141/inv-scripts (gen.py, assemble.py, data_refs.py, data_common.py, idmap.py, part-*.rst, out-classes.rst, dd.rst)` — INTEGRATED: Generadores y salidas; out-classes.rst 1542/1560 y part-intro.rst 56/57 líneas presentes literalmente
- `/tmp/ref141, /tmp/ref142 (clones .git)` — DISCARDED: Repositorios de terceros; URL y revisión en el inventario de referencias

Procedencia completa, referencias, dependencias y condiciones: `manifest.json`.
