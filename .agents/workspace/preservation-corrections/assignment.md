# Asignación — `preservation-corrections`

Forma: `.agents/context/assignment-template.md`. Encargo recibido de la
coordinación en la ejecución RUN-1.4.3 (instrucción 1.4.3, §198 y §200).

| Campo | Contenido |
|---|---|
| role | `research` y `knowledge-management`, con `qa` como rol compatible en la misma sesión |
| task_id | `preservation-corrections` |
| objective | Literal (resumen): «Lee completos `.agents/workspace/independent-audit/findings/audit-preservation-97b50c5.md` y `.agents/workspace/clean-configuration-recovery/findings/proposals.md`, y comprueba cada hallazgo antes de corregir (rechaza con evidencia si no se sostiene). Corrige dentro de alcance: AP-01 […], AP-02 […], AP-03 […], AP-04 […], AP-05 […], AP-06 […], AP-07, AP-08, AP-09, AP-11 […], AP-10: NO cambies el registro conservado […]; propuestas de clean-configuration-recovery P4, P7, P8, P9, P10 […]. Hallazgos y tabla de disposiciones en `.agents/workspace/preservation-corrections/`.» |
| scope | Instrucción 1.4.3 §198 (preservación) y §200 (corrección); hallazgos AP-01 a AP-11 de `independent-audit/findings/audit-preservation-97b50c5.md`; propuestas P4, P7, P8, P9, P10 de `clean-configuration-recovery/findings/proposals.md`. Excluye: P1–P3, P5, P6, P11; autoridades del coordinador |
| dependencies | `workspace-integrity` integrada en `00f213b` (presente en la base `356cb9b`): relevante para AP-03 y AP-11 |
| authorities | `doc/project-management/agent-coordination.rst` §19 (manifiestos, conservación por contenido, §19.4 nombres originales); `doc/knowledge-base/research/*.rst` y `doc/quality/*.rst` que citan `/tmp` (AP-06, P4) |
| allowed_operations | Leer; órdenes simples en el *worktree* `/tmp/w143-prescor` y en `/tmp/w143-prescor-tmp`; en directorios de `/tmp` de ejecuciones anteriores solo lectura (`ls`, `find -maxdepth`, `cat`, `sha256sum`, `cp` hacia el *worktree*), nunca borrar; ejecutar verificadores y gates; commits en `ws/preservation-corrections` |
| write_scope | `.agents/workspace/preservation-corrections/**`; `.agents/workspace/recovery-inventory/**` (inventario, TSV, guiones, README, manifiesto); `.agents/workspace/smolchat-android-research/**` (AP-01); manifiestos de `stakeholder-reconciliation`, `agent-roles-and-skills`, `cross-authority-reconciliation` (AP-11); `.agents/workspace/transcript-full-text-search/{README.md,manifest.json}` (P7); `.agents/workspace/multilingual-muxing/manifest.json` (P8); `.agents/skills/experiment-reproduction/SKILL.md` (P9, P10); `doc/` salvo `compliance-matrix.rst`, `execution-register.rst`, `continuity-plan.rst`, `document-disposition.{csv,rst}` e índices *toctree* (AP-06, P4) |
| constraints | Reglas comunes de `/tmp/ctx143/agent-rules.md`; no modificar `windows-validation-campaign/runs/t42-candidate-1/evidence/step3-run-checks.log` (AP-10); copias conservadas sin reformatear; rutas de clones de referencia en `doc/` no se tocan |
| acceptance_criteria | Cada corrección con causa, evidencia preservada, cambio, verificación ejecutada, ausencia de regresión y disposición (§200); `check_agent_workspace --git` y `verify_preserved.py` sin problemas; `uv run python -m tools.verification.run_checks` y `uv run sphinx-build -E -W -q -b html doc /tmp/w143-prescor-tmp/html` |
| evidence | Inspeccionado (ruta:línea) y Ejecutado (salidas de verificadores, SHA-256) según `common.md` §8 |
| reviewer | Coordinador (verificación manager–worker, §84) |
| continuation | `findings/preservation-corrections.md`, sección «Frontera»; `git log ws/preservation-corrections` |

Rama `ws/preservation-corrections` desde `356cb9b`; *worktree*
`/tmp/w143-prescor`. Skills: `findings-preservation`,
`experiment-reproduction` (objeto de P9/P10).
