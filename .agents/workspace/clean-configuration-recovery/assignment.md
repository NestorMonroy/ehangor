# Asignación: clean-configuration-recovery

Forma de `.agents/context/assignment-template.md`. Texto del encargo resumido
por la coordinación; los campos conservan su contenido.

| Campo | Contenido |
|---|---|
| role | `qa` con apoyo de `devops` |
| task_id | `clean-configuration-recovery` |
| objective | Prueba de recuperación desde una configuración limpia (instrucción ehangor 1.4.3, §203–§206): una sesión nueva, partiendo solo de un clon del repositorio en `97b50c5`, identifica los once elementos del §204, recupera experimentos proporcionados (§205), comprueba la independencia de Thyrox, de repositorios de referencia y de `/tmp` (§206) y registra dependencias no declaradas (§203) |
| scope | 1.4.3 §203–§206. Excluye: modificar `doc/` u otras carpetas fuera de la de la actividad; descargar modelos; repetir campañas completas |
| dependencies | Ninguna bloqueante. No se usan la conversación, `/tmp/ctx143`, otros `/tmp/w143-*`, directorios temporales de ejecuciones anteriores, Thyrox ni proveedores de IA |
| authorities | Consultadas sin modificar: `doc/project-management/agent-coordination.rst`, `doc/project-management/continuity-plan.rst`, `doc/project-management/execution-register.rst`, `doc/product/vision.rst`, las autoridades de destino de los experimentos elegidos |
| allowed_operations | Leer; clonar con `git clone --no-hardlinks` en `/tmp/w143-cleanrec-tmp/clone` y desprender `97b50c5`; `uv sync`; ejecutar gates y guiones de reproducción dentro del clon; commits en `ws/clean-configuration-recovery` |
| write_scope | `.agents/workspace/clean-configuration-recovery/**` |
| constraints | ≈5 GB libres en `/tmp`; borrar `/tmp/w143-cleanrec-tmp` al terminar; sin push, tags, reescritura de historia, `--no-verify` ni trailers; autor Nestor Monroy, committer jcg-admin; prohibido deducir |
| acceptance_criteria | Tabla del §204 con ruta, saltos y defectos; gates ejecutados en el clon; 2–3 experimentos clasificados (recuperación de medios, reconstrucción, reproducción parcial, exacta o independiente); resultado de independencia con distinción entre referencia documental y dependencia de ejecución; propuestas en `findings/proposals.md` |
| evidence | Ejecutado: `results/*.json`, `results/*.tsv` generados por `scripts/` |
| reviewer | Coordinación (verificación manager–worker) |
| continuation | `findings/*.md`, sección «Frontera» de cada archivo |

Rama `ws/clean-configuration-recovery` desde `97b50c5`; worktree
`/tmp/w143-cleanrec`.
