# methodological-reconciliation

Actividad de la ejecución de la instrucción 1.4.3 (Partes I §3–§5, XIII
§92–§98, XIV §99–§124 y XV §125–§132): reconciliación metodológica de
ehangor. Rol: Business Analysis con QA.

## Asignación (campos del contrato)

| Campo | Contenido |
|---|---|
| Objetivo | Revalidar ADR-0022 y sus autoridades dependientes; distinguir fases y disciplinas de RUP y la madurez por capacidad; revalidar el caso de desarrollo; reconciliar los marcos por responsabilidad; aplicar *UML en 24 horas* y GRAPPLE como adaptación; establecer los niveles de abstracción y la independencia problema–solución |
| Rama y *worktree* | `ws/methodological-reconciliation` en `/tmp/w143-method`, creada desde `process/agent-development-reconciliation` (`c882fdf`) |
| `write_scope` | `doc/knowledge-base/methodology/{framework-integration,grapple,work-product-model,external-research}.rst`; `doc/engineering/development-case.rst`; `doc/project-management/governance.rst`; ADR-0022 (solo estado y nota); un ADR nuevo de revalidación (ADR-0041, comprobado libre); esta carpeta (`README.md`, `findings/`) |
| Fuera de alcance | `doc/architecture/` salvo esos ADR (otro agente renombra los documentos de arquitectura en paralelo); índices, CSV de disposición y su vista; visión; requisitos. Se entregan como propuestas |
| Fuentes | `/tmp/uml24-src/uml24.txt` y `UMLen24hs--.pdf`; `/tmp/babok/babok.txt`; `/tmp/pmbok8/pmbok8.txt`. RUP no tiene texto fuente en el entorno |
| Gates | Siete gates de `tools.verification.run_checks`, con las propuestas aplicadas solo en el árbol de trabajo y restauradas antes de cada commit |

## Contenido

| Archivo | Contenido |
|---|---|
| `findings/methodological-reconciliation.md` | Hallazgos progresivos por hito: qué se examinó, comprobó, descartó, qué falta y frontera recuperable |
| `findings/source-verification.md` | Pasajes de BABOK, PMBOK 8 y *UML en 24 horas* comprobados (archivo:línea o página del PDF) y figuras del §124 examinadas |
| `findings/proposals.md` | Propuestas textuales exactas para autoridades fuera del `write_scope` (índice de ADR, CSV de disposición, visión, requisitos, documentos de arquitectura, planes) |

Los productos de trabajo viven en sus destinos de `doc/`; esta carpeta no los
copia.
