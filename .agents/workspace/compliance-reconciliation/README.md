# Reconciliación de obligaciones (matriz de cumplimiento)

Actividad `compliance-reconciliation` del Persistent Agent Workspace. Contenido operativo recuperado
de directorios temporales; **no es una autoridad**. La evidencia canónica y el
conocimiento consolidado están en las autoridades de destino.

## Objetivo

Conservar los hallazgos operativos de los frentes obligations. Los generadores de filas no se conservan: sus 507 identificadores (I140, I141, I142) están en la matriz.

## Autoridades de destino

- `doc/project-management/compliance-matrix.rst`

## Evidencia publicada

- (ninguno)

## Artefactos conservados

| Ruta | Papel | SHA-256 | Identidad |
|---|---|---|---|
| `findings/obligations-agent-vision-run.md` | finding | `0aab0cd8c381…` | sin hash registrado |
| `findings/obligations-agent-multimedia-run.md` | finding | `f11b13486e9b…` | sin hash registrado |
| `findings/obligations-agent-differential-run.md` | finding | `19adc1d7bfd7…` | sin hash registrado |

Los nombres de los guiones se conservan tal como los registra la evidencia
(identidad por nombre y SHA-256), aunque no sigan *kebab-case*.

## Cómo reproducir

- (ninguno)

## Limitaciones

- (ninguno)

## No conservado (con disposición)

- `/tmp/obl142/gen_rows.py, apply.py, multi.py, rows.py` — INTEGRATED: 104/104 identificadores I142 presentes en la matriz; el texto de las filas es el de la autoridad
- `/tmp/obl142 (csv.bak, index.bak, view*.rst, m3a.rst, matrix-*.rst, html, gates*.log)` — SUPERSEDED: Copias de autoridades, construcciones y salidas de gates
- `/tmp/ctx141/obl141.py` — INTEGRATED: 150/150 identificadores I141 presentes
- `/tmp/ctx140/obl-gen/rows140.py, patch.py` — INTEGRATED: 241/241 identificadores I140 presentes
- `/tmp/obl130/rows130.py` — INTEGRATED: 162/162 identificadores I130 presentes
- `/tmp/ctx140/rows.tsv, i130rows.txt` — SUPERSEDED: Extractos de la matriz
- `/tmp/exp142/obligations/*.diff` — SUPERSEDED: Diferencias de la vista generada

Procedencia completa, referencias, dependencias y condiciones: `manifest.json`.
