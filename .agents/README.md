# .agents — recursos propios para el desarrollo de ehangor mediante agentes

Este directorio contiene los recursos operativos que permiten desarrollar ehangor
con agentes de inteligencia artificial bajo la dirección del Responsable
(*human-directed, agent-executed software development*: adaptación operativa
del proyecto, no una metodología estandarizada). No depende de ningún
proveedor ni entorno de ejecución concreto: cualquier agente que pueda leer
archivos del repositorio puede usarlo. No es documentación formal: las
autoridades del proyecto están en `doc/` (RST, Sphinx) y prevalecen. La
autoridad de este directorio es la
[coordinación de agentes](../doc/project-management/agent-coordination.rst).

| Ruta | Responsabilidad | Autoridad formal |
|---|---|---|
| `context/common.md` | Contexto común persistente: reglas que todo agente debe cargar antes de actuar | `doc/project-management/agent-coordination.rst`, `doc/project-management/governance.rst` |
| `context/assignment-template.md` | Forma del contrato de asignación e identidades que no se confunden | `doc/project-management/agent-coordination.rst` |
| `roles/` | Contratos de los *Agent Roles* (responsabilidades persistentes, no asignaciones) | `doc/project-management/agent-coordination.rst` |
| `skills/` | Procedimientos reutilizables (`<skill>/SKILL.md`) | La autoridad que cita cada skill |
| `workspace/` | *Persistent Agent Workspace*: una carpeta por actividad o investigación, con su asignación, manifiesto, medios de reproducción y hallazgos operativos | Las autoridades de destino que declara cada `manifest.json` |

## Cómo se carga (carga progresiva)

Ningún entorno descubre estos archivos automáticamente; la coordinación los
indica en cada asignación. Orden de lectura:

1. `context/common.md` (obligatorio, siempre).
2. El rol asignado en `roles/<rol>.md`.
3. La asignación: `workspace/<task_id>/assignment.md` (o el texto de la
   asignación, que debe contener los campos de `context/assignment-template.md`).
4. Solo las autoridades de `doc/` y las skills que la asignación nombra.
5. Los hallazgos previos de la actividad en `workspace/<task_id>/`.

Nunca se copia una instrucción histórica completa como contexto.

## Catálogo de roles

Activación (instrucción 1.4.3, §72): los prioritarios se asignan cuando hay
trabajo concreto; los demás, según necesidad. Una sesión puede asumir varios
roles compatibles; no hace falta una instancia por rol.

| Rol | Archivo | Activación |
|---|---|---|
| Coordinator | `roles/coordinator.md` | Prioritario (lo asume la sesión principal) |
| Business Analysis | `roles/business-analysis.md` | Prioritario |
| Domain Analysis | `roles/domain-analysis.md` | Prioritario |
| Requirements | `roles/requirements.md` | Prioritario |
| UI/UX | `roles/ui-ux.md` | Prioritario |
| Research | `roles/research.md` | Prioritario |
| QA | `roles/qa.md` | Prioritario |
| Knowledge Management | `roles/knowledge-management.md` | Prioritario |
| Architecture | `roles/architecture.md` | Prioritario |
| Core Engineering (candidato «Backend») | `roles/core-engineering.md` | Según necesidad (requiere implementación autorizada) |
| DevOps | `roles/devops.md` | Según necesidad |
| Security | `roles/security.md` | Según necesidad |
| AI/ML | `roles/ai-ml.md` | Según necesidad |
| Multimedia | `roles/multimedia.md` | Según necesidad |

## Catálogo de skills

| Skill | Para qué |
|---|---|
| `skills/configuration-recovery/` | Recuperar la configuración Git y el estado del proyecto antes de actuar |
| `skills/findings-preservation/` | Persistir hallazgos por hito en la carpeta de la actividad |
| `skills/differential-evaluation/` | Comparar una referencia con ehangor por responsabilidad y darle disposición |
| `skills/consistent-integration/` | Integrar con `merge --no-ff --no-commit`, disposición, índices y vista en el mismo commit |
| `skills/independent-review/` | Auditoría independiente y verificación manager–worker de entregas |
| `skills/experiment-reproduction/` | Ejecutar y preservar experimentos reproducibles |
| `skills/handoff/` | Transferir o recuperar una actividad interrumpida |
| `skills/publication/` | Cerrar y publicar una ejecución con su evidencia |
| `skills/systematic-debugging/` | Diagnosticar y corregir un fallo con evidencia discriminante |
