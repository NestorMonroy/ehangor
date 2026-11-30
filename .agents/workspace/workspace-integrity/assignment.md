# Asignación — `workspace-integrity`

Forma: `.agents/context/assignment-template.md`. Texto del encargo recibido de
la coordinación en la ejecución RUN-1.4.3 (instrucción 1.4.3, §200–§201).

| Campo | Contenido |
|---|---|
| role | `devops` con `qa` como rol compatible en la misma sesión |
| task_id | `workspace-integrity` |
| objective | Literal (resumen del encargo, puntos 1–5): «AT-01, AT-02, AC-07: normaliza todos los `manifest.json` de `.agents/workspace/*/` al contrato de `doc/project-management/agent-coordination.rst` §19.5 […]. AT-03 y propuesta P-08 de `agent-roles-and-skills`: verificador discriminante de manifiestos e identidad en `tools/` […]. AT-07, AT-08: los guiones de `recovery-inventory/scripts/` que no pasan `ruff check`/`ruff format --check` […]. AC-12: añade a `.agents/roles/ai-ml.md` la prohibición del §71 de la instrucción. AC-03: completa en las carpetas de esta ejecución que no tengan `assignment.md` o lo tengan incompleto un `assignment.md` con los campos de la plantilla […]» |
| scope | Instrucción 1.4.3 §200–§201; hallazgos AT-01, AT-02, AT-03, AT-07, AT-08 (`independent-audit/findings/audit-technical-97b50c5.md`) y AC-03, AC-07, AC-12 (`audit-coordination-97b50c5.md`); propuesta P-08 de `agent-roles-and-skills`. Excluye: contenido de hallazgos de otras actividades, gates de `tools.verification.run_checks` (salvo cambio trivial documentado), autoridades transversales de `doc/` listadas en las reglas comunes |
| dependencies | Auditorías técnica y de coordinación de `97b50c5` integradas en `8dd4824` (bloqueantes, presentes). La rama de integración avanzó a `7d44959` durante la actividad (añade `continuity-and-metrics` y `clean-configuration-recovery`); no se rebasa: la coordinación normaliza esas dos tras la fusión |
| authorities | `doc/project-management/agent-coordination.rst` §19.1, §19.5, §19.6, §19.8 (contrato del manifiesto, versionado y disposiciones); `tests/populations.py` (población de pruebas); `tools/verification/run_checks.py` (gates) |
| allowed_operations | Leer; ejecutar verificadores, `ruff`, `pytest`, `sphinx-build`; escribir en el *worktree* `/tmp/w143-wsint` y en `/tmp/w143-wsint-tmp`; commits en `ws/workspace-integrity`. Sin push, sin enmiendas, sin tocar otras ramas ni otros *worktrees* |
| write_scope | `.agents/workspace/*/manifest.json`; línea de estado de `README.md` de una actividad si contradice su manifiesto; `.agents/workspace/README.md`; `.agents/workspace/<actividad>/assignment.md` de actividades de la 1.4.3 sin él o incompleto; `.agents/workspace/recovery-inventory/scripts/` (guiones propios de la 1.4.3); `.agents/roles/ai-ml.md`; `tools/` y `tests/` (verificador nuevo); `pyproject.toml` (comentario); `doc/project-management/agent-coordination.rst` §19 (afirmaciones de §19.1 y §19.5); `.agents/workspace/workspace-integrity/**` |
| constraints | Reglas comunes de `/tmp/ctx143/agent-rules.md`: no editar `document-disposition.csv`, su vista, índices *toctree*, `compliance-matrix.rst`, `execution-register.rst` ni `continuity-plan.rst`; no alterar copias preservadas de ejecuciones anteriores; no borrar `verify_preserved.py`; disco ≈4–5 GB |
| acceptance_criteria | Cada corrección con causa, evidencia, cambio, verificación ejecutada, ausencia de regresión y disposición (§200); verificador con pruebas que demuestren discriminación (§201); `uv run python -m tools.verification.run_checks` y `uv run sphinx-build -E -W -q -b html doc …` antes de terminar |
| evidence | Ejecutado: salida del verificador nuevo sobre el árbol, pruebas de `pytest`, `ruff`, gates; nivel según `common.md` §8 |
| reviewer | Coordinador (verificación manager–worker, §84); revisión independiente si la coordinación la asigna |
| continuation | `findings/workspace-integrity.md`, sección «Frontera» |

Rama `ws/workspace-integrity` desde `8dd4824`; *worktree* `/tmp/w143-wsint`.
