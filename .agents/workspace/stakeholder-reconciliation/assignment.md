# Asignación: stakeholder-reconciliation

Encargo recibido de la coordinación de RUN-1.4.3, en la forma del contrato de
asignación ([coordinación de agentes, §4](../../../doc/project-management/agent-coordination.rst)).

| Campo | Contenido |
|---|---|
| Actividad | `stakeholder-reconciliation` |
| Agent Roles | `business-analysis` con `ui-ux` |
| Objetivo | Reconciliar interesados, actores, roles de proyecto y de agente, necesidades declaradas y procesos del usuario; preparar escenarios y prototipos de baja fidelidad sin validación fabricada |
| Obligaciones | Instrucción 1.4.3: Parte VIII (§52–§56), §106, §110, §115, §120, §159, §160 |
| Referencia Git inicial | `process/agent-development-reconciliation` en `c882fdf` |
| Rama y *worktree* | `ws/stakeholder-reconciliation` en `/tmp/w143-stakeholders` |
| `write_scope` (exclusivo) | `doc/business/stakeholders-and-needs.rst`; `doc/business/business-objectives.rst` (solo si una necesidad cambia de lectura); `doc/analysis/actors.rst`; `doc/analysis/system-context.rst`; `doc/analysis/processes.rst`; `.agents/workspace/stakeholder-reconciliation/` |
| Exclusiones | Visión, modelo conceptual, capacidades, trazabilidad, requisitos, índices, CSV de disposición y su vista: solo propuestas exactas en `findings/proposals.md` |
| Fuente externa autorizada | BABOK v3 (`/tmp/babok/babok.txt`, fuera del repositorio): se cita solo lo examinado |
| Contexto obligatorio | `.agents/README.md`; `.agents/context/common.md` |
| Restricciones | No inventar interesados, departamentos, entrevistas, encuestas ni validación; no elegir *framework* gráfico; prototipos etiquetados como escenario, hipótesis o evaluación heurística; diagramas solo PlantUML con su SVG; preservar identificadores |
| Verificación | Gates de `common.md` §7 sobre el commit con árbol limpio |
| Entrega | Commits por hito; interesados revisados con conteo por clase de evidencia; necesidades reconciliadas; escenarios y prototipos; propuestas para visión, dominio, capacidades y requisitos |

## Campos de la plantilla sin correspondencia (añadidos a posteriori)

Añadidos por `workspace-integrity` (RUN-1.4.3, hallazgo AC-03 de la auditoría
de coordinación de `97b50c5`) **solo** a partir de `README.md`,
`manifest.json` y `findings/` de esta carpeta. Los campos anteriores
corresponden a la plantilla así:

- `Actividad` → `task_id`
- `Agent Roles` → `role`
- `Objetivo` → `objective`
- `Obligaciones` y `Exclusiones` → `scope`
- `Fuente externa autorizada` y `Contexto obligatorio` → `authorities`
- `` `write_scope` (exclusivo) `` → `write_scope`
- `Restricciones` → `constraints`
- `Verificación` → `acceptance_criteria`
- `Entrega` → `evidence`

| Campo | Contenido |
|---|---|
| dependencies | No registrado en la asignación original |
| allowed_operations | No registrado en la asignación original |
| reviewer | No registrado en la asignación original |
| continuation | No registrado en la asignación original (`findings/progress.md` registra el estado por hito; la carpeta no tiene sección «Frontera») |
