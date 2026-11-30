# Medición del modelo de productos de trabajo

Actividad `work-product-model-measurement` del Persistent Agent Workspace. Contenido operativo recuperado
de directorios temporales en la segunda pasada de recuperación; **no es una
autoridad**. La evidencia canónica y el conocimiento consolidado están en las
autoridades de destino.

## Objetivo

Conservar los guiones de medición de estados reales y pasos de los catálogos de ehangor usados para el modelo de productos de trabajo (1.1.1/1.2.0).

## Autoridades de destino

- `doc/knowledge-base/methodology/work-product-model.rst`

## Evidencia publicada

- (ninguna)

## Procedencia

- /tmp/ev111-wp

## Artefactos conservados

| Ruta | Papel | SHA-256 | Origen |
|---|---|---|---|
| `scripts/steps.py` | script | `186daf295197…` | `ev111-wp/steps.py` |
| `scripts/measure.py` | script | `61dc1887035b…` | `ev111-wp/measure.py` |

Los nombres de origen se conservan (identidad por nombre y SHA-256), aunque no
sigan *kebab-case*.

## Cómo reproducir

- python3 -I scripts/measure.py <raíz-del-repositorio> sobre un árbol con docs/source (anterior a la migración a doc/).

## Limitaciones

- El resultado de la medición se integró en la autoridad (wpm-final.md es un blob de la historia); la salida de consola no se conservó.

## No conservado (con disposición)

- Disposición archivo por archivo, agregada por directorio de origen y regla:
  `recovery-inventory/inventory.tsv` (filas de los directorios de procedencia).

Procedencia completa, referencias, dependencias y condiciones: `manifest.json`.
