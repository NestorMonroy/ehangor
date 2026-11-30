# .agents — recursos propios para el desarrollo de ehangor mediante agentes

Este directorio contiene los recursos operativos que permiten desarrollar ehangor
con agentes de inteligencia artificial bajo la dirección del Responsable
(*human-directed, agent-executed software development*). No depende de ningún
proveedor ni entorno de ejecución concreto: cualquier agente que pueda leer
archivos del repositorio puede usarlo. No es documentación formal: las
autoridades del proyecto están en `doc/` (RST, Sphinx) y prevalecen.

| Ruta | Responsabilidad | Autoridad formal |
|---|---|---|
| `context/common.md` | Contexto común persistente: reglas que todo agente debe cargar antes de actuar | `doc/project-management/agent-coordination.rst`, `doc/project-management/governance.rst` |
| `roles/` | Contratos de los *Agent Roles* (responsabilidades persistentes, no asignaciones) | `doc/project-management/agent-coordination.rst` |
| `skills/` | Procedimientos reutilizables (`<skill>/SKILL.md`) | La autoridad que cita cada skill |
| `workspace/` | *Persistent Agent Workspace*: una carpeta por actividad o investigación, con su asignación, manifiesto, medios de reproducción y hallazgos operativos | Las autoridades de destino que declara cada `manifest.json` |

## Cómo se carga (carga progresiva)

Ningún entorno descubre estos archivos automáticamente; la coordinación los
indica en cada asignación. Orden de lectura:

1. `context/common.md` (obligatorio, siempre).
2. El rol asignado en `roles/<rol>.md`.
3. La asignación: `workspace/<actividad>/assignment.md` (o el texto de la
   asignación, que debe contener los campos del contrato de asignación).
4. Solo las autoridades de `doc/` y las skills que la asignación nombra.
5. Los hallazgos previos de la actividad en `workspace/<actividad>/`.

Nunca se copia una instrucción histórica completa como contexto.
