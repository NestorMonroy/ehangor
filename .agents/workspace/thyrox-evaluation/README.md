# thyrox-evaluation

Evaluación diferencial, por responsabilidad y comportamiento, de los
mecanismos de desarrollo y gestión de Thyrox, para decidir qué adoptar en
ehangor sin dependencia ni reconstrucción de Thyrox.

| Campo | Valor |
|---|---|
| Rol | Research |
| Procedencia | Instrucción ehangor 1.4.3, Parte VII (§44–§51), con §35–§42 como marco |
| Rama y base | `ws/thyrox-evaluation` desde `process/agent-development-reconciliation@b76c634` |
| Worktree | `/tmp/w143-thyrox` |
| `write_scope` | `doc/knowledge-base/research/thyrox-analysis.rst`; `.agents/workspace/thyrox-evaluation/` (este README y `findings/`) |
| Autoridad de destino | `doc/knowledge-base/research/thyrox-analysis.rst`, §17 (la evaluación consolidada vive allí; este espacio no la duplica) |
| Referencias | `/tmp/thyrox` (Git, `develop@59dfd02`; rama remota `feature/provider-consolidation-recovery@5bc5c6b`); `/tmp/thyrox-dev` y `/tmp/thyrox-pcr` (copias sin Git de `src/` y `tests/`, verificadas por contenido) |
| Material temporal (no versionado) | `/tmp/thyrox-eval-scratch/`: extracción `git archive` de `5bc5c6b` y guiones de censo; se reconstruye con los órdenes de `findings/` |
| Estado de integración | Pendiente de integración por la coordinación |
| Disposición prevista | Hallazgos: conservados como evidencia hasta que la coordinación integre las propuestas; después, sustituibles por el §17 del análisis |

## Hallazgos

| Archivo | Hito |
|---|---|
| `findings/sources-and-integrity.md` | Fuentes, integridad, autorización, conocimiento previo |
| `findings/mechanism-population.md` | Localización por contenido, censo del workbench, pruebas ejecutadas |
| `findings/proposals.md` | Propuestas para otras autoridades (coordinación, roles, inventario) |

## Recuperación

Para continuar: leer `findings/` en el orden de la tabla y el §17 del
análisis. Los conteos se reproducen con `git -C /tmp/thyrox ls-tree -r -l
5bc5c6b -- .claude/workbench` y los órdenes registrados en cada hallazgo.
