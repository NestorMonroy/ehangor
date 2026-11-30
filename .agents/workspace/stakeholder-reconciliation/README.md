# stakeholder-reconciliation

Actividad de RUN-1.4.3 (instrucción 1.4.3, Parte VIII y §106, §110, §115,
§120, §159, §160): reconcilia interesados, actores, roles de proyecto y de
agente, necesidades declaradas y procesos del usuario. Roles:
`business-analysis` con `ui-ux`.

Los productos de trabajo viven en sus autoridades de `doc/` (interesados y
necesidades, objetivos, actores, contexto del sistema, procesos); esta carpeta
conserva el encargo, los hallazgos, las propuestas para autoridades ajenas y
los prototipos de baja fidelidad, que **no** son interfaces aprobadas ni
validación con usuarios.

| Archivo | Contenido |
|---|---|
| `assignment.md` | Encargo recibido, en la forma del contrato de asignación |
| `manifest.json` | Identidad, Git, alcance, estado de integración |
| `findings/progress.md` | Estado por hito: examinado, comprobado, descartado, pendiente |
| `findings/stakeholder-catalogue.md` | Reconciliación de SH-01 a SH-08, categorías de §54 y de BABOK v3 |
| `findings/actor-distinctions.md` | Distinciones de §52 y límites de §106 |
| `findings/needs-reconciliation.md` | NEED-01 a NEED-13 frente a §56 |
| `findings/user-processes-and-scenarios.md` | Procesos del usuario, escenarios y análisis UI/UX (§55, §110, §115, §159, §160) |
| `findings/proposals.md` | Propuestas textuales exactas para autoridades fuera del alcance |
| `prototypes/*.puml`, `prototypes/*.svg` | Prototipos de baja fidelidad (PlantUML *salt*), etiquetados como escenario o hipótesis |

Renderizar los prototipos (desde la raíz del repositorio):
`uv run python -m tools.documentation.diagrams.render_diagrams --root .agents/workspace/stakeholder-reconciliation/prototypes`.
