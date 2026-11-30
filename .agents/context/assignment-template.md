# Plantilla del contrato de asignación

Forma escrita de una asignación (*Operational Assignment*). Autoridad:
[coordinación de agentes](../../doc/project-management/agent-coordination.rst),
§4 y sección «Contrato de asignación e identidades». Se usa de dos maneras
equivalentes:

- como texto del encargo que la coordinación entrega al agente, o
- como `.agents/workspace/<task_id>/assignment.md`, cuando la actividad debe
  poder recuperarse por otra sesión (recomendado si la actividad dura más de
  una sesión o produce artefactos de reproducción).

No se exige JSON. Ningún campo se omite: si no aplica, se escribe «no aplica» y
el motivo.

## Campos

| Campo | Contenido | Ejemplo de forma |
|---|---|---|
| role | Agent Role (archivo de `.agents/roles/`) y, si los hay, roles compatibles que asume la misma sesión | `research` con apoyo de `knowledge-management` |
| task_id | Identidad semántica de la actividad en *kebab-case* inglés: nombra la actividad o investigación, no la instrucción, no un número de tablero, no el nombre temporal del agente. Es también el nombre de la rama (`ws/<task_id>`) y de la carpeta de `workspace/` | `asr-cpu-comparison` |
| objective | Resultado esperado, verificable | «Recuperar los medios de reproducción de …» |
| scope | Secciones de la instrucción y obligaciones cubiertas; exclusiones | `1.4.3 §14–§21`; excluye … |
| dependencies | Condiciones previas y resultados de otras actividades; si una no es bloqueante, decirlo y fijar hasta cuándo se espera | «Hallazgos de `thyrox-evaluation`, opcionales» |
| authorities | Documentos de `doc/` que debe consultar (sin modificarlos salvo delegación) y por qué | `doc/quality/verification-model.rst` §9 (clases de evidencia) |
| allowed_operations | Operaciones permitidas (leer, ejecutar verificadores, descargar fuera del repositorio dentro de un presupuesto, commits en su rama) | — |
| write_scope | Rutas que puede modificar; delegaciones exclusivas de autoridades transversales, si las hay, nombradas una a una (exclusivas para toda la ejecución: un único responsable por autoridad, coordinación de agentes §5; ningún otro agente ni el coordinador las edita después); identificadores compartidos reservados | `.agents/workspace/<task_id>/**`; «ADR-NNNN reservado» con el número que fije la coordinación |
| constraints | Restricciones específicas además de `common.md` (presupuesto de disco o CPU, archivos prohibidos, vistas que no se commitean) | «No commitear `document-disposition.rst`» |
| acceptance_criteria | Condiciones de satisfacción comprobables, con su orden de verificación | `check_links` código 0 sobre el commit |
| evidence | Evidencia requerida y nivel (common.md §8) | «Ejecutado: registro JSON …» |
| reviewer | Quién comprueba la entrega (coordinador, §84) y si habrá revisión independiente (`qa`) | — |
| continuation | Dónde queda la frontera recuperable y cómo se reanuda | `findings/<tema>.md`, sección «Frontera» |

Además, la coordinación indica: rama y SHA de partida, ruta del *worktree* y
Skills que debe aplicar (`.agents/skills/<skill>/SKILL.md`). Ningún entorno las
descubre solo.

## Reglas de uso

- `objective` conserva el texto literal del encargo; si la coordinación lo
  resume, cita también el original.
- Al empezar, el agente comprueba las premisas de la asignación (rutas,
  ramas, autoridades, estado declarado) y registra en sus hallazgos cualquier
  corrección.
- Si falta un campo necesario para actuar (por ejemplo `write_scope` o
  `acceptance_criteria`), el agente no lo inventa: lo pide a la coordinación y
  continúa solo con lo que no dependa de él.
- Antes de lanzar asignaciones concurrentes, la coordinación comprueba que
  ningún `write_scope` contiene a otro por prefijo de ruta.

## Identidades que la asignación no confunde

| Identidad | Qué identifica | Dónde se registra | Persistente |
|---|---|---|---|
| Functional Role | La responsabilidad (`role`) | `.agents/roles/<role>.md` | Sí |
| Operational Assignment | La actividad delegada (`task_id`) | Encargo o `assignment.md`; rama `ws/<task_id>`; carpeta `workspace/<task_id>/` | Sí |
| Agent Identity | La instancia de agente que ejecuta (nombre que le da el entorno) | Solo como procedencia en hallazgos, si el entorno la ofrece | No |
| Session Identity | La sesión o conversación del entorno de ejecución | No se registra como autoridad | No |
| Execution Identity | La ejecución de la instrucción y sus configuraciones | `RUN-<versión>` del registro de ejecuciones; SHA de commits | Sí |
| Resource Claim | Lo que la asignación reserva: `write_scope`, rama, *worktree*, identificadores compartidos, presupuesto de recursos | Esta asignación; se libera al cerrar la rama (coordinación de agentes, §9) | Mientras dure la asignación |
| Approval Authority | Quién puede aprobar las decisiones que la actividad prepare | Gobierno, §2 (Responsable); el coordinador solo dentro de la delegación | Sí |

Una sesión puede terminar y otra asumir la misma asignación: la identidad de la
tarea es el `task_id`, no la de la sesión ni la del agente.
