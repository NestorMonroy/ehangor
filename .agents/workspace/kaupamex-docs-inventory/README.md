# Inspección por archivo de kaupamex-docs

Actividad `kaupamex-docs-inventory` del Persistent Agent Workspace. Contenido operativo recuperado
de directorios temporales en la segunda pasada de recuperación; **no es una
autoridad**. La evidencia canónica y el conocimiento consolidado están en las
autoridades de destino.

## Objetivo

Conservar el medio de inspección por archivo (digest.py) y sus resúmenes, base del inventario de kaupamex-docs.

## Autoridades de destino

- `doc/knowledge-base/research/kaupamex-inventory.rst`
- `doc/knowledge-base/research/kaupamex-inventory.csv`

## Evidencia publicada

- (ninguna)

## Procedencia

- /tmp/ev111

## Artefactos conservados

| Ruta | Papel | SHA-256 | Origen |
|---|---|---|---|
| `results/base-summary.tsv` | result | `223942ff3516…` | `ev111/base-summary.tsv` |
| `scripts/digest.py` | script | `f0f6b4c00ba8…` | `ev111/digest.py` |
| `results/norm-summary.tsv` | result | `359a26af23d6…` | `ev111/norm-summary.tsv` |

Los nombres de origen se conservan (identidad por nombre y SHA-256), aunque no
sigan *kebab-case*.

## Cómo reproducir

- python3 -I scripts/digest.py <clon-de-kaupamex-docs> 8fa9ef9bf46bf72ac2ffdb6468123b1a3e86cc4f <pathspec> <salida> imprime el TSV de resumen (results/*.tsv).

## Limitaciones

- Los extractos por archivo (digests/) no se conservan: son contenido de terceros regenerable con digest.py.
- El pathspec exacto de cada resumen no se registró.

## No conservado (con disposición)

- Disposición archivo por archivo, agregada por directorio de origen y regla:
  `recovery-inventory/inventory.tsv` (filas de los directorios de procedencia).

Procedencia completa, referencias, dependencias y condiciones: `manifest.json`.
