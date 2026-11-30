# Asignación: agent-roles-and-skills

Contrato de asignación en la forma de `.agents/context/assignment-template.md`.
Transcribe el encargo recibido de la coordinación; no lo amplía.

| Campo | Contenido |
|---|---|
| role | `coordinator` con apoyo de `knowledge-management` |
| task_id | `agent-roles-and-skills` |
| objective | Establecer el catálogo persistente de Agent Roles, las Skills necesarias, el contrato de asignación, la política de contexto, de persistencia y de ciclo de vida del Persistent Agent Workspace, y reconciliarlos con las autoridades existentes |
| scope | Instrucción 1.4.3: §5, §19, Parte V (§22–§34), Parte VI (§35–§43), §52, Parte IX (§57–§72), Parte X (§73–§78), Parte XI (§79–§86) |
| dependencies | Ninguna bloqueante. Lectura opcional de los hallazgos de `thyrox-evaluation` (sin espera indefinida). Coherencia con la estructura de carpetas de actividad que puebla `knowledge-recovery` |
| authorities | `doc/project-management/agent-coordination.rst` (se modifica por delegación), `governance.rst`, `execution-register.rst` (RUN-1.4.1, RUN-1.4.2), `continuity-plan.rst`, `doc/engineering/development-case.rst`, ADR-0023, ADR-0032, `doc/analysis/actors.rst`, `doc/architecture/00-vocabulary.rst`, `doc/quality/verification-model.rst` §9, `doc/knowledge-base/methodology/external-research.rst`, `doc/standards/requirements-and-modeling.rst` |
| allowed_operations | Leer el repositorio y la instrucción; escribir en `write_scope`; ejecutar verificadores y gates; commits en `ws/agent-roles-and-skills` |
| write_scope | `.agents/roles/**`, `.agents/skills/**`, `.agents/context/**`, `.agents/README.md`, `doc/project-management/agent-coordination.rst` (delegación exclusiva para esta actividad), `.agents/workspace/agent-roles-and-skills/**` |
| constraints | No `.agents/workspace/**` ajeno; ningún otro documento de `doc/` (se entregan propuestas); no commitear la vista `document-disposition.rst`; reglas de `common.md` (Git, identidad, sin push) |
| acceptance_criteria | Roles con los 15 elementos del §60 y sin redundancia con los roles documentados; Skills con aplicación demostrable y los seis apartados del §75; plantilla de asignación con los 13 campos del §76 y las identidades del §77; secciones nuevas en la coordinación de agentes que conserven las existentes; decisión fundada sobre cada candidata del §25 |
| evidence | Commits por hito; hallazgos en `findings/`; salida de `check_links`, `rst_standard` (vía `check_links`) y construcción Sphinx con `-W` |
| reviewer | La coordinación de la ejecución (verificación manager–worker, §84) y la verificación independiente posterior |
| continuation | Estado en `findings/roles-and-skills-reconciliation.md` (sección «Frontera»); propuestas para otras autoridades en `findings/proposals.md` |
