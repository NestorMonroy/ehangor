# Traslado de la documentación a doc/ y conversión de Markdown a RST

Actividad `documentation-root-migration` del Persistent Agent Workspace. Contenido operativo recuperado
de directorios temporales; **no es una autoridad**. La evidencia canónica y el
conocimiento consolidado están en las autoridades de destino.

## Objetivo

Conservar los guiones propios de inventario, conversión por lotes y controles de anulación, el esquema de etiquetas, el encargo común y los informes de auditoría de la reorganización documental.

## Autoridades de destino

- `doc/engineering/documentation-strategy.rst`
- `doc/engineering/document-disposition.rst`
- `doc/standards/rst-representation.rst`

## Evidencia publicada

- `doc/quality/experiments/path-dependencies.json`
- `doc/quality/experiments/internal-links.json`
- `doc/quality/experiments/rst-label-map.csv`
- `doc/quality/experiments/documentation-baseline.json`
- `doc/quality/experiments/documentation-move-checks.json`

## Artefactos conservados

| Ruta | Papel | SHA-256 | Identidad |
|---|---|---|---|
| `scripts/path_dependencies.py` | script | `c26d7b5f7d14…` | sin hash registrado |
| `scripts/anchor_labels.py` | script | `f8ab288abd39…` | sin hash registrado |
| `scripts/documentation_baseline.py` | script | `2aefd4530159…` | sin hash registrado |
| `scripts/convert_lot.sh` | script | `b78b2ec8dac6…` | sin hash registrado |
| `scripts/lot_commit.sh` | script | `9ac8d140ac9a…` | sin hash registrado |
| `scripts/sync_disposition.py` | script | `124bec625601…` | sin hash registrado |
| `scripts/precorrect2.py` | script | `c465a31bcdb4…` | sin hash registrado |
| `scripts/nullify.py` | script | `b511b0d43e5d…` | sin hash registrado |
| `scripts/nullify2.py` | script | `f67750f91485…` | sin hash registrado |
| `configuration/label-scheme.md` | configuration | `765cd38e4a9a…` | sin hash registrado |
| `assignments/common-context.md` | assignment | `8ffd53069b84…` | sin hash registrado |
| `assignments/audit-brief.md` | assignment | `e631f842108f…` | sin hash registrado |
| `findings/audit-lots-a-b-c.md` | finding | `7da08a6c505a…` | sin hash registrado |
| `findings/audit-lot-f.md` | finding | `4f4c3083adb1…` | sin hash registrado |
| `findings/integral-audit.md` | finding | `7324457ec42b…` | sin hash registrado |
| `findings/integral-audit-reverification.md` | finding | `753a0fec05a1…` | sin hash registrado |

Los nombres de los guiones se conservan tal como los registra la evidencia
(identidad por nombre y SHA-256), aunque no sigan *kebab-case*.

## Cómo reproducir

- `python3 -I scripts/path_dependencies.py <salida>.json` desde un árbol en 9f2b0e9 regenera path-dependencies.json igual salvo el campo date (comprobado en esta recuperación).
- `python scripts/anchor_labels.py --root docs/source --json <j> --csv <c>` desde un árbol en 355e60d con el entorno del proyecto regenera rst-label-map.csv byte a byte y el summary y collisions de internal-links.json (comprobado).
- documentation_baseline.py ejecuta los gates y una construcción: no se reprodujo.

## Verificación de la recuperación

- Ningún medio de la 1.3.0 tiene SHA-256 registrado en la evidencia publicada; la identidad se apoya en la regeneración.
- path_dependencies.py en un árbol de 9f2b0e9 regenera path-dependencies.json igual salvo date.
- anchor_labels.py en un árbol de 355e60d regenera rst-label-map.csv byte a byte (481e1d73…) y el summary y collisions de internal-links.json; la salida completa no es igual a internal-links-full.json (diferido).
- documentation_baseline.py no se reprodujo (ejecuta gates y una construcción).

## Limitaciones

- Los guiones contienen rutas de /tmp/ev130 y /tmp/ehangor.
- Los resultados brutos de comparación por lotes y el inventario completo de enlaces (1,1 MB) quedan diferidos con su SHA-256 en el inventario de recuperación.

## No conservado (con disposición)

- `/tmp/ev130/rst-label-map.csv` — INTEGRATED: Idéntico byte a byte a la evidencia publicada
- `/tmp/ev130/move-checks.json` — INTEGRATED: Igual a la evidencia publicada salvo el campo description añadido
- `/tmp/ev130/internal-links-full.json` — DEFERRED: Inventario completo (1,1 MB); summary y collisions iguales a la evidencia publicada; tamaño y relación exacta pendientes de decisión
- `/tmp/ev130/accepted.json` — DEFERRED: Misma estructura y 53 entradas, pero no igual a la evidencia publicada; relación no examinada
- `/tmp/ev130/full-compare.json` — DEFERRED: Estructura distinta de la evidencia publicada; relación no examinada
- `/tmp/ev130/lots` — DEFERRED: Comparaciones y registros por lote A-F; relación con la evidencia publicada no examinada
- `/tmp/ev130/rsttools-pilot-accepted.json, rsttools-pilot-evidence.json` — DEFERRED: Resultados del piloto de rsttools; relación con autoridades no examinada
- `/tmp/ev130/fix` — DEFERRED: 17 MB (before, new, old, fix.diff); naturaleza no examinada
- `/tmp/ev130 (*-checks.json, *-checks.log, make.log, *.out, README.*.md, diagrams-gate-proposal.diff, rsttools/nullify.log)` — DEFERRED: Salidas de gates, copias de README y una propuesta; no examinados uno a uno

Procedencia completa, referencias, dependencias y condiciones: `manifest.json`.
