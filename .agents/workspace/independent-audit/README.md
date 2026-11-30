# Auditorías independientes y sus correcciones

Actividad `independent-audit` del Persistent Agent Workspace. Contenido operativo recuperado
de directorios temporales; **no es una autoridad**. La evidencia canónica y el
conocimiento consolidado están en las autoridades de destino.

## Objetivo

Conservar los informes de auditoría independiente (visión y dominio, multimedia e inferencia local, técnica y semántica de la investigación diferencial), las correcciones y las propuestas de corrección de la matriz.

## Autoridades de destino

- `doc/project-management/execution-register.rst`
- `doc/project-management/compliance-matrix.rst`

## Evidencia publicada

- (ninguno)

## Artefactos conservados

| Ruta | Papel | SHA-256 | Identidad |
|---|---|---|---|
| `findings/audit-ad90989.md` | finding | `8cd9d25fe7c5…` | sin hash registrado |
| `findings/audit-a9ff759.md` | finding | `a270e871f35c…` | sin hash registrado |
| `findings/audit-semantic-a250e61.md` | finding | `6a61a6945d26…` | sin hash registrado |
| `findings/audit-technical-a250e61.md` | finding | `08bbec05f652…` | sin hash registrado |
| `findings/corrections-agent.md` | finding | `e20aac4f8e65…` | sin hash registrado |
| `findings/compliance-matrix-correction-proposals.txt` | finding | `944f9b8ce88f…` | sin hash registrado |
| `scripts/matrix_rows.py` | script | `8faea04b0fa4…` | sin hash registrado |

Los nombres de los guiones se conservan tal como se usaron (identidad por nombre y
SHA-256), aunque no sigan *kebab-case*.

## Cómo reproducir

- `scripts/matrix_rows.py` extrae las filas I141 de la matriz de un árbol de auditoría (ruta fija /tmp/w141-audit) para contarlas y comprobarlas.

## Limitaciones

- (ninguno)

## No conservado (con disposición)

- `/tmp/audit141-scripts (rows.json, m.diff, m3.rst, gates*.log)` — SUPERSEDED: Salida del guion conservado, diferencias y copia de la matriz

Procedencia completa, referencias, dependencias y condiciones: `manifest.json`.

## Segunda pasada de recuperación

Auditorías de la 1.2.1 (auditoría inicial, QA final y dos reauditorías), sus registros de run_checks citados y las entradas del control de anulación de remolques.

Procedencia: `/tmp/ev121`, `/tmp/reqa2-tools`.

| Ruta | Papel | SHA-256 | Origen |
|---|---|---|---|
| `findings/audit-initial-267451a.md` | finding | `fdc64b8f1e55…` | `ev121/audit-findings.md` |
| `findings/reaudit-second-0b4fdbf.md` | finding | `dd3e8177a8b1…` | `ev121/reqa2-findings.md` |
| `results/qa-checks.json` | result | `3cc4237eabf0…` | `ev121/qa-checks.json` |
| `findings/reaudit-fd96e7e.md` | finding | `213435cfc009…` | `ev121/reqa-findings.md` |
| `results/qa-checks-formatfix.json` | result | `bca2e6da9ec2…` | `ev121/qa-checks-formatfix.json` |
| `results/reqa2-checks.json` | result | `bae6087086ab…` | `ev121/reqa2-checks.json` |
| `findings/qa-final-982765d.md` | finding | `19a0445fe06f…` | `ev121/qa-findings.md` |
| `results/reqa-checks.json` | result | `198f5c135884…` | `ev121/reqa-checks.json` |
| `configuration/probe` | configuration | `975313869f61…` | `reqa2-tools/probe` |
| `configuration/probe2` | configuration | `032e50828fe9…` | `reqa2-tools/probe2` |

Disposición del resto de esos directorios: `recovery-inventory/inventory.tsv`.
