# Asignación — continuity-and-metrics

Forma: `.agents/context/assignment-template.md`. Encargo recibido de la
coordinación el 2026-11-30 (instrucción 1.4.3, RUN-1.4.3).

| Campo | Contenido |
|---|---|
| role | `research` con `knowledge-management` (apoyo a la coordinación) |
| task_id | `continuity-and-metrics` |
| objective | Literal (resumen de los tres puntos del encargo): «1. Grupos de trabajo §191: tabla en el plan de continuidad […] con los 75 grupos A–BG: para cada uno, el estado en esta ejecución (cubierto / parcial / pendiente / fuera de alcance), la actividad de `.agents/workspace/` y la autoridad de `doc/` donde está el resultado, comprobado leyendo esa autoridad. 2. Métricas §207–§209: calcula las métricas iniciales (en `5d15513`) y finales (en `37adc62`, indicando que el valor de cierre se actualizará) con su denominador explícito y el comando o script reproducible que las obtiene. 3. Frontera y continuidad §226–§229 y §169: sección de frontera de la 1.4.3 y preparación para 1.5.0 […]. No apruebes ninguna decisión; solo regístralas como pendientes del Responsable.» |
| scope | Instrucción 1.4.3, §191 (grupos A–BG), §169, §207–§209, §226–§229; §192–§193 para localizar la autoridad. Excluye: aprobar decisiones, seleccionar tecnología, funcionalidad o arquitectura objetivo |
| dependencies | Actividades integradas hasta `37adc62` (thyrox-evaluation, agent-roles-and-skills, knowledge-recovery, semantic-document-identity, domain-and-requirements-independence, stakeholder-reconciliation, methodological-reconciliation, integration-consistency, architecture-revalidation, cross-authority-reconciliation). No bloqueantes: `knowledge-recovery-second-pass`, `obligations-reconciliation`, auditorías independientes, prueba desde configuración limpia, cierre y publicación (se registran como pendientes) |
| authorities | `doc/project-management/continuity-plan.rst` (autoridad principal; §16 y §16.1 existentes); las autoridades de destino de cada actividad integrada (solo lectura) |
| allowed_operations | Leer; extraer configuraciones con `git archive` fuera del repositorio; ejecutar verificadores; commits en `ws/continuity-and-metrics` |
| write_scope | `.agents/workspace/continuity-and-metrics/**`; delegación en `doc/project-management/continuity-plan.rst` (ampliar §16 sin duplicar §16.1) |
| constraints | No editar `document-disposition.csv`, su vista, índices `toctree`, `compliance-matrix.rst` ni `execution-register.rst`. Salida de Sphinx en `/tmp/w143-cont-html` (se borra). Disco ≈5 GB |
| acceptance_criteria | Tabla de los grupos de §191 comprobada (59; el encargo decía 75, ver «Comprobación de premisas»); métricas con denominador y medio de reproducción; frontera y preparación para la 1.5.0 sin decisiones aprobadas; `run_checks` (el gate `docs` solo puede fallar por «view out of date») y `sphinx-build -E -W` en verde |
| evidence | Inspeccionado (autoridad y sección) para la cobertura; Ejecutado para las métricas (script y resultados versionados) |
| reviewer | Coordinación (§84); auditoría independiente si se asigna |
| continuation | `findings/continuity-and-metrics.md`, sección «Frontera» |

Rama `ws/continuity-and-metrics` desde
`process/agent-development-reconciliation` en `37adc62`; *worktree*
`/tmp/w143-cont`. Skills: `findings-preservation`, `handoff`.

## Comprobación de premisas

- `37adc62` es la punta de `process/agent-development-reconciliation` y la
  base de esta rama (comprobado con `git log`).
- La lista de integradas del encargo incluye «knowledge-recovery»: su carpeta
  es `recovery-inventory/` (rama `ws/knowledge-recovery`). «integration-consistency»
  no entró por fusión: la añadió la coordinación en `8a9befc` (commit
  *first-parent*).
- El plan de continuidad es, según `common.md` §5, autoridad de la
  coordinación: este encargo lo delega de forma explícita para ampliar §16.
- §192–§193 no asignan otra autoridad a los grupos de §191 ni a las métricas:
  §191 manda «integrarla mediante los mecanismos existentes» y el
  antecedente es el plan de continuidad (§14.5, §15.5 y §15.6).
- El encargo dice «75 grupos A–BG»; el §191 de la instrucción tiene **59**
  (A–Z, AA–AZ, BA–BG). 75 es la población de grupos de la 1.4.2 (plan de
  continuidad, §15.5). Se usa la población de la instrucción.

## Fase 2 — cierre (`ws/continuity-closing`)

Encargo de la coordinación del 2026-11-30, aplicación de la propuesta P-5.

| Campo | Contenido |
|---|---|
| role | `research` con `knowledge-management` |
| task_id | `continuity-and-metrics` (misma actividad, segunda fase) |
| objective | Literal (resumen): «(1) actualiza en §16.2 las filas que dejaste parciales o pendientes (B, C, D, G, K, Z, BA, BB–BG, BF, BG) leyendo las autoridades en `3ccdddd`; deja como pendiente solo lo que dependa de la publicación (con «se completa en el commit de evidencia de cierre»). (2) §16.3: añade la columna de cierre medida en `3ccdddd` con tu mismo guion (y `--run-gates`), indicando que el commit publicado añadirá solo evidencia de cierre y la respuesta no versionada; guarda `results/metrics-3ccdddd.json`. […] incluye la métrica de manifiestos que pasan `check_agent_workspace --git`. (3) §16.4: añade R-A5, AP-10 (nombre de cuenta local en evidencia de Windows: decide el Responsable), P-4 de semantic-corrections (lectura de ADR-0023) y la reincidencia I143-88; §16.6 si cambia. Ninguna decisión se aprueba.» |
| scope | Instrucción 1.4.3, §191, §207–§209, §226–§229; plan de continuidad, §16.2 a §16.6 |
| dependencies | Actividades integradas hasta `3ccdddd` (`git log --first-parent 37adc62..3ccdddd`). La publicación no es dependencia: lo que depende de ella queda marcado |
| authorities | Plan de continuidad (escritura); matriz de cumplimiento, registro de ejecuciones, índice de decisiones, trazabilidad, modelo conceptual y carpetas de `.agents/workspace/` (lectura) |
| allowed_operations | Leer; *worktrees* desprendidos en `/tmp/w143-cont-tmp` (borrados al terminar); ejecutar verificadores; commits en `ws/continuity-closing` |
| write_scope | `.agents/workspace/continuity-and-metrics/**`; `doc/project-management/continuity-plan.rst` en exclusiva |
| constraints | `/tmp/ctx143/agent-rules.md` (salvo la delegación del plan); no `git archive` para medir; sin CSV, vista, índices, matriz ni registro |
| acceptance_criteria | Filas actualizadas con autoridad leída en `3ccdddd`; columna de cierre con `--run-gates`; métrica del verificador del workspace; §16.4 ampliado; ninguna decisión aprobada; `run_checks` (solo «view out of date») y `sphinx-build -E -W` en verde |
| evidence | Inspeccionado para la cobertura y la frontera; Ejecutado para las métricas |
| reviewer | Coordinación (§84) |
| continuation | `findings/continuity-and-metrics.md`, «Fase 2» y «Frontera» |

Premisas comprobadas: `3ccdddd` es la base de `ws/continuity-closing`; la
fusión `c11ca41` integró la fase 1; desde `7955ae3` el plan solo cambió en
§16.1 (`1c4c8b3`: R-A5 y relación de Q20 y Q21 con D141-08).
