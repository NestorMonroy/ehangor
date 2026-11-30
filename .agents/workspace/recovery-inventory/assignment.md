# Asignación — `knowledge-recovery` y su segunda pasada (reconstruida)

Carpeta `recovery-inventory` (actividad `knowledge-recovery`, ramas
`ws/knowledge-recovery` y `ws/knowledge-recovery-second-pass`). Reconstruida a
posteriori por `workspace-integrity` (RUN-1.4.3, hallazgo AC-03 de la auditoría
de coordinación de `97b50c5`) **solo** a partir de `README.md`,
`manifest.json` y las cabeceras de `findings/knowledge-recovery.md` y
`findings/knowledge-recovery-second-pass.md`. El texto original del encargo no
está en el repositorio. Un campo sin fuente se marca «No registrado en la
asignación original».

| Campo | Contenido | Fuente |
|---|---|---|
| role | `knowledge-management` | Manifiesto, `provenance.role`; títulos de los hallazgos |
| task_id | `knowledge-recovery` (carpeta `recovery-inventory`) | Manifiesto, `provenance.activity` |
| objective | «Inventariar con disposición los artefactos propios que vivían solo en /tmp, verificar su identidad contra los hashes registrados y evaluar la ausencia de pérdida de información (§15, §18-§20).» Segunda pasada: los 77 directorios de `/tmp` que la primera dejó `DEFERRED` y las 7 filas diferidas de `/tmp/ev130` | Manifiesto, `objective`; cabecera de la segunda pasada, «Objeto» |
| scope | Primera pasada: instrucción 1.4.3, Parte IV (§14–§21), §27–§32 y §205. Segunda: §14–§21 y §31 | Cabeceras de los hallazgos |
| dependencies | Segunda pasada: desde `698bae0`, «que ya integra la primera pasada». Otras: no registrado en la asignación original | Cabecera de la segunda pasada |
| authorities | No registrado en la asignación original (autoridades de destino del manifiesto: `agent-coordination.rst`, `execution-register.rst`, `continuity-plan.rst`) | Manifiesto, `target_authorities` |
| allowed_operations | No registrado en la asignación original | — |
| write_scope | Primera pasada: `.agents/workspace/**` salvo `thyrox-evaluation/`. Segunda: `.agents/workspace/**` salvo las carpetas de otras actividades en curso o integradas de otros roles | Cabeceras de los hallazgos |
| constraints | No registrado en la asignación original | — |
| acceptance_criteria | No registrado en la asignación original | — |
| evidence | No registrado en la asignación original | — |
| reviewer | No registrado en la asignación original | — |
| continuation | `findings/knowledge-recovery-second-pass.md`, sección «Frontera»; `recovery` del manifiesto | Hallazgos; manifiesto |

Ramas: `ws/knowledge-recovery` desde `b76c634` (`/tmp/w143-recovery`) y
`ws/knowledge-recovery-second-pass` desde `698bae0` (`/tmp/w143-recovery2`)
(cabeceras de los hallazgos). El `write_scope` de la primera pasada contiene
por prefijo las carpetas de otras actividades concurrentes (auditoría de
coordinación, AC-02); se transcribe tal como consta.
