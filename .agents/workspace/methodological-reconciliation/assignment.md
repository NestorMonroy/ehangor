# Asignación — `methodological-reconciliation` (reconstruida)

Reconstruida a posteriori por `workspace-integrity` (RUN-1.4.3, hallazgo AC-03
de la auditoría de coordinación de `97b50c5`) **solo** a partir de
`README.md` (sección «Asignación (campos del contrato)»), `manifest.json` y
`findings/` de esta carpeta. El texto original del encargo no está en el
repositorio. Un campo sin fuente se marca «No registrado en la asignación
original».

| Campo | Contenido | Fuente |
|---|---|---|
| role | `business-analysis` con `qa` | README, párrafo inicial |
| task_id | `methodological-reconciliation` | Nombre de la carpeta y de la rama |
| objective | Revalidar ADR-0022 y sus autoridades dependientes; distinguir fases y disciplinas de RUP y la madurez por capacidad; revalidar el caso de desarrollo; reconciliar los marcos por responsabilidad; aplicar *UML en 24 horas* y GRAPPLE como adaptación; establecer los niveles de abstracción y la independencia problema–solución | README, «Objetivo» |
| scope | Instrucción 1.4.3, Partes I §3–§5, XIII §92–§98, XIV §99–§124 y XV §125–§132. Fuera de alcance: `doc/architecture/` salvo los ADR del `write_scope`; índices, CSV de disposición y su vista; visión; requisitos (se entregan como propuestas) | README, párrafo inicial y «Fuera de alcance» |
| dependencies | No registrado en la asignación original | — |
| authorities | Fuentes: `/tmp/uml24-src/uml24.txt` y `UMLen24hs--.pdf`; `/tmp/babok/babok.txt`; `/tmp/pmbok8/pmbok8.txt` (RUP sin texto fuente en el entorno). Documentos de `doc/` de consulta: no registrado en la asignación original | README, «Fuentes» |
| allowed_operations | No registrado en la asignación original | — |
| write_scope | `doc/knowledge-base/methodology/{framework-integration,grapple,work-product-model,external-research}.rst`; `doc/engineering/development-case.rst`; `doc/project-management/governance.rst`; ADR-0022 (solo estado y nota); un ADR nuevo de revalidación (ADR-0041, comprobado libre); esta carpeta (`README.md`, `findings/`) | README, «`write_scope`» |
| constraints | Propuestas aplicadas solo en el árbol de trabajo y restauradas antes de cada commit (para los gates). Otras: no registrado en la asignación original | README, «Gates» |
| acceptance_criteria | Siete gates de `tools.verification.run_checks` | README, «Gates» |
| evidence | No registrado en la asignación original | — |
| reviewer | No registrado en la asignación original | — |
| continuation | `findings/methodological-reconciliation.md`, sección «Frontera» | Hallazgos |

Rama `ws/methodological-reconciliation` en `/tmp/w143-method`, desde
`process/agent-development-reconciliation` (`c882fdf`) (README).
