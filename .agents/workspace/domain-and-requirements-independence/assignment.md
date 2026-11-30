# Asignación — `domain-and-requirements-independence` (reconstruida)

Reconstruida a posteriori por `workspace-integrity` (RUN-1.4.3, hallazgo AC-03
de la auditoría de coordinación de `97b50c5`) **solo** a partir de
`README.md`, `manifest.json` y `findings/` de esta carpeta. El texto original
del encargo no está en el repositorio. Un campo sin fuente se marca «No
registrado en la asignación original».

| Campo | Contenido | Fuente |
|---|---|---|
| role | `domain-analysis` con `requirements` | README, «Roles» |
| task_id | `domain-and-requirements-independence` | Nombre de la carpeta y de la rama |
| objective | Reconciliar el dominio con independencia tecnológica, inventariar los requisitos condicionados por tecnología, verificar el aprovechamiento de los resultados de la 1.4.2 y reconciliar las decisiones D141-01 a D141-09 | README, párrafo inicial; manifiesto, `objective` |
| scope | Instrucción 1.4.3: Partes XIX (§157–§164), XX (§165–§169), XXII (§175–§185), XXIII (§186–§190); §173; §101–§104, §107, §116–§119, §123. Fuera de alcance: UC, FR, BR, SUP y sus identificadores (reconciliación semántica de la 1.5.0); índices, CSV de disposición y su vista; ADR (auditoría de arquitectura, Parte XVII) | README, «Instrucción» y «Fuera de alcance» |
| dependencies | No registrado en la asignación original | — |
| authorities | No registrado en la asignación original (el README nombra autoridades de destino; ver `write_scope`) | — |
| allowed_operations | No registrado en la asignación original | — |
| write_scope | No registrado explícitamente. Autoridades de destino según el README: `doc/analysis/domain-model.rst` (§12), `doc/analysis/domain-dictionary.rst` (DV-18, DV-19), `doc/requirements/requirements-classification.rst` (§6), `doc/requirements/traceability.rst` (§14), `doc/project-management/continuity-plan.rst` (§16.1) | README, «Autoridades de destino» |
| constraints | No registrado en la asignación original | — |
| acceptance_criteria | No registrado en la asignación original | — |
| evidence | No registrado en la asignación original (el README registra gates ejecutados sobre `c04135f`) | README, «Verificación» |
| reviewer | No registrado en la asignación original | — |
| continuation | No registrado en la asignación original (la carpeta no tiene sección «Frontera») | — |

Rama `ws/domain-and-requirements-independence` desde
`process/agent-development-reconciliation` (`c882fdf`) (README). La escritura
en `continuity-plan.rst` contradice la coordinación de agentes, §5 (auditoría
de coordinación, AC-01); se transcribe tal como consta.
