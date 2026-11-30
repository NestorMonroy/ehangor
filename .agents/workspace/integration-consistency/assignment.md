# Asignación — `integration-consistency` (reconstruida)

Reconstruida a posteriori por `workspace-integrity` (RUN-1.4.3, hallazgo AC-03
de la auditoría de coordinación de `97b50c5`) **solo** a partir de
`README.md` y `manifest.json` de esta carpeta. Actividad propia del
coordinador, sin rama: no hubo encargo escrito en el repositorio. Un campo sin
fuente se marca «No registrado en la asignación original».

| Campo | Contenido | Fuente |
|---|---|---|
| role | `coordinator` | Manifiesto, `role` y `provenance.created_by` |
| task_id | `integration-consistency` | Nombre de la carpeta |
| objective | Cualificar con evidencia discriminante la medida preventiva del incumplimiento I141-124b: que una integración incompleta se detecta, que una integración consistente pasa y que cada commit *first-parent* de la línea de integración de una ejecución satisface los contratos documentales | README, «Objetivo» |
| scope | Instrucción 1.4.3, §87–§91 | Manifiesto, `provenance.instruction` |
| dependencies | No registrado en la asignación original | — |
| authorities | No registrado en la asignación original (autoridades de destino: `compliance-matrix.rst`, I141-124b; `execution-register.rst`, RUN de la ejecución) | README, «Autoridad de destino» |
| allowed_operations | No registrado en la asignación original | — |
| write_scope | No registrado en la asignación original | — |
| constraints | No registrado en la asignación original | — |
| acceptance_criteria | No registrado en la asignación original | — |
| evidence | `results/synthetic-probe.tsv`, `results/integration-line-3a96c90-5d15513.tsv` y, al cierre, el TSV de la línea de la 1.4.3 | README, «Resultados» |
| reviewer | No registrado en la asignación original | — |
| continuation | No registrado en la asignación original (el README indica que el TSV de la 1.4.3 «se añade al cerrar») | README |

Base `5d155136a326e6920aa25f46049591af0326cd15`, rama
`process/agent-development-reconciliation` (manifiesto, `git`).
