# Asignación — `semantic-document-identity` (reconstruida)

Reconstruida a posteriori por `workspace-integrity` (RUN-1.4.3, hallazgo AC-03
de la auditoría de coordinación de `97b50c5`) **solo** a partir de
`README.md`, `manifest.json` y `findings/` de esta carpeta. El texto original
del encargo no está en el repositorio. Un campo sin fuente se marca «No
registrado en la asignación original».

| Campo | Contenido | Fuente |
|---|---|---|
| role | `knowledge-management` con apoyo de `architecture` | README, «Rol» |
| task_id | `semantic-document-identity` | README, «Actividad» |
| objective | «Identidad semántica de documentos y diagramas de doc/ sin ordinales (§133–§141)». Texto literal del encargo: no registrado en la asignación original | Manifiesto, `objective` |
| scope | Instrucción operativa ehangor 1.4.3, Parte XVI (§133 a §141) | README, «Fuente» |
| dependencies | No registrado en la asignación original | — |
| authorities | Autoridades de destino: `doc/architecture/`, `doc/standards/configuration-management.rst` (N5), `doc/engineering/document-disposition.csv`. Documentos de consulta: no registrado en la asignación original | README, «Autoridades de destino» |
| allowed_operations | No registrado en la asignación original | — |
| write_scope | `doc/` (documentos, diagramas, referencias), `tools/` y `tests/` con rutas afectadas; CSV de disposición y su vista, «delegados en exclusiva por la renombración»; esta carpeta | README, «Alcance de escritura» |
| constraints | No registrado en la asignación original | — |
| acceptance_criteria | No registrado en la asignación original | — |
| evidence | No registrado en la asignación original | — |
| reviewer | No registrado en la asignación original | — |
| continuation | No registrado en la asignación original (la carpeta no tiene sección «Frontera»; el README lista resultado y commits) | README |

Rama `ws/semantic-document-identity` desde
`process/agent-development-reconciliation` (`b76c634`) (README). La delegación
del CSV de disposición y su vista contradice la coordinación de agentes, §5
(auditoría de coordinación, AC-01); se transcribe tal como consta.
