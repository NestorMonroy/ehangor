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


## Cómo reproducir

- No aplica: la actividad conserva hallazgos operativos; su contenido canónico está en las autoridades de destino.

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

## Segunda pasada de recuperación

Medios de la reconciliación de obligaciones de la 1.2.0 a la 1.3.0 (recuento, comparación, identificadores, consultas y controles de anulación) y estados por obligación de dos commits.

Procedencia: `/tmp/obl`, `/tmp/obl130`, `/tmp/ev121-obl`, `/tmp/ev121-obl2`, `/tmp/ev111`.

| Ruta | Papel | SHA-256 | Origen |
|---|---|---|---|
| `configuration/instruction-headings-1-0-0-to-1-1-1.txt` | configuration | `97757043bf8f…` | `ev111/headings.txt` |
| `results/states-2a7e964.txt` | result | `e9c11e08702a…` | `ev121-obl/2a7e964.txt` |
| `scripts/annul-phase1.sh` | script | `00fa4dc33a54…` | `ev121-obl/annul.sh` |
| `results/states-dd9523d.txt` | result | `a33fc0435582…` | `ev121-obl/dd9523d.txt` |
| `scripts/annul-phase2.sh` | script | `b24858c776b3…` | `ev121-obl2/annul.sh` |
| `scripts/compare.py` | script | `136e29531bca…` | `obl/compare.py` |
| `scripts/identifiers.py` | script | `1d52fcb672a8…` | `obl/identifiers.py` |
| `scripts/build.py` | script | `4b2dc3b37711…` | `obl/build.py` |
| `scripts/count-obligations-command.txt` | script | `34277fbd2c81…` | `obl/cmd.txt` |
| `scripts/measure.py` | script | `49df5efd06fc…` | `obl/measure.py` |
| `scripts/dump.py` | script | `8b282f1bb6b0…` | `obl130/dump.py` |
| `scripts/kw2.py` | script | `387fd0269c23…` | `obl130/kw2.py` |
| `scripts/kw.py` | script | `abb4be6221f5…` | `obl130/kw.py` |
| `scripts/open.py` | script | `c66461d60bf1…` | `obl130/open.py` |
| `scripts/scopes.py` | script | `b3cb6aa8d249…` | `obl130/scopes.py` |
| `scripts/crit.py` | script | `9134cc10425c…` | `obl130/crit.py` |
| `scripts/run.py` | script | `1b62d0a92a92…` | `obl130/null/run.py` |

Disposición del resto de esos directorios: `recovery-inventory/inventory.tsv`.
