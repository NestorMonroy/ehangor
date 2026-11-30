# Hito 2 — Localización por contenido, censo y pruebas

Revisión examinada: `5bc5c6b` (rama remota de `/tmp/thyrox`); comparación con
`59dfd02` donde se indica. Todos los órdenes se ejecutaron fuera del clon; el
clon no se modificó (`git status --porcelain` = 0 antes y después).

## Localización (búsqueda por nombre de ruta y lectura del docstring o cabecera)

Población: `git ls-tree -r --name-only 5bc5c6b`, excluidos `_references/` y
`_archived/`. Un nombre no basta: cada mecanismo se confirmó leyendo su
docstring o cabecera (nivel **Inspeccionado**).

| Mecanismo | Realización localizada | Líneas | Dependencias (no estándar) | Pruebas localizadas |
|---|---|---|---|---|
| workbench | `src/workbench/{manifest,paths}.py`; gemelo `src/packages/workbench/manifest.ts`; gate `checkWorkbench` (TS), invocado por `src/packages/cli/src/commands/workbench.ts`; `src/lib/workbench.sh`; rol `src/agents/definitions/workbench-instrumenter.md`; datos `.claude/workbench/` | 431 + 336 (Python) | `paths` (gobernador de rutas, `.env`) | `tests/workbench/` (5), `src/packages/workbench/__tests__/` (2), `tests/lib/test-workbench-sh.sh` |
| agent_store | `src/agents/agent_store.py`; datos `agent-results/agent_store.sqlite3` (15 892 480 B, versionado) | 4 751 | `agents`, `corpus`, `measurement`, `paths`, `task`; SQLite | 3 |
| execution-records | `src/packages/execution-records/executionRecordStore.ts` (+ `executionRecordSql.ts`, `executionRecordStoreHome.ts`) | 162 | Bun, `@thyrox/store` (SQLite/Postgres) | 3 (`__tests__`) |
| task_source | `src/task/task_source.py` | 334 | `paths` | 2 |
| task_ids | `src/task/task_ids.py` | 1 400 | `paths`, `task`, store SQLite | 3 |
| local_plan | `src/session/local_plan.py` + `local_plan_prompt.md` | 658 | `paths`, `session`; modelo local vía headless-pool | 3 |
| implementation_order | `src/task/implementation_order.py` | 544 | `board`, `task` (KNN `vecinos_de_tarea.py`, `verificar_premisa.py`) | `tests/task/test-implementation-order.sh` |
| closure_graph | `src/task/closure_graph.py` | 674 | `paths` | `tests/task/` + 16 *fixtures* |
| continuation_frontier | `src/session/continuation_frontier.py` | 135 | ninguna (funciones puras) | 1 |
| node_next_task | `src/session/node_next_task.py` | 232 | `session`, `task`; ledger de claims | 1 |
| task_continuation | `src/session/task_continuation.py` | 1 849 | `learning`, `paths`, `roster`, `session`, `verify`; Podman, GNU Parallel | 2 |
| claims | `src/packages/coordination/{claims,ledger}.ts`; paridad Python `src/session/{claim_fold,coordination_ledger}.py`; datos `.claude/coordination/claims.jsonl` (426 líneas) | 350 + 120 (TS) | git | 11 |
| mailbox | `src/peer_mailbox/{inbox,envelope}.py`; datos `.claude/coordination/mailbox/` (26 archivos `vm-*.jsonl`) | 656 + 133 | `paths` | `tests/peer_mailbox/` |
| pool_integrate | `src/session/pool_integrate.sh` | 101 | git, salida de headless-pool | por contenido en 6 suites de `tests/session/` y `tests/verify/test_integration_scope.py` |
| model_coordinator | `src/session/model_coordinator.sh`; `src/packages/daemon/src/modelCoordinatorSupervision.ts` | 181 | daemon de Thyrox, `thyrox-bg` | 1 (TS) |
| resource_admission | `src/session/resource_admission.py` | 667 | `cache`, `session`; `/proc`, cgroups | 1 |
| headless-pool | `src/session/headless-pool.sh` | 1 703 | GNU Parallel, cliente `thyrox -p`, Podman opcional | 35 |

Los 17 existen en `5bc5c6b`. En `59dfd02` no existen `local_plan`,
`node_next_task` ni la mayoría de las pruebas de `task_continuation` (conteo
por nombre: `local_plan` 0, `node_next_task` 0, `task_continuation` 3 rutas).

## Pruebas ejecutadas (nivel **Ejecutado**)

Extracción: `git archive 5bc5c6b src tests/{session,task,workbench,peer_mailbox}
pyproject.toml` a `/tmp/thyrox-eval-scratch/pcr`; Python 3.13.18, pytest 9.1.1;
`THYROX_ROOT=<extracción> PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1`.

| Suite | Forma | Resultado |
|---|---|---|
| `tests/workbench/test_manifest.py` | guion | 37 ok, 0 fallos, código 0 |
| `tests/workbench/test_manifest_jsonl.py` | guion | 37 ok, 0 fallos, código 0 |
| `tests/session/test_continuation_frontier.py` | guion | 26 OK, 0 fallan, código 0 |
| `tests/session/test_node_next_task.py` | guion | 31 ok, 0 fallos, código 0 |
| `tests/session/test_claim_fold.py` | guion | 20 ok, 0 fallos, código 0 |
| `tests/task/test_task_source_store.py` | guion | 14 ok, 0 fallos, código 0 |
| `tests/task/test_task_ids.py` | guion | 92 aserciones, 1 falla («store: sin constante, el directorio se crea»), código 1; causa **no investigada** (la extracción no incluye `agent-results/`) |
| `tests/session/test_local_plan.py` | pytest | 26 passed |
| `tests/peer_mailbox/` | pytest | 55 passed, 5 subtests passed |
| `tests/session/test_resource_admission.py` | pytest | error de recogida: falta `.env.example` en la extracción (entorno); 0 ejecutadas |

No ejecutadas: execution-records, claims (TS), model_coordinator (TS) y
headless-pool (requieren Bun, daemon o el cliente de Thyrox); closure_graph,
implementation_order, task_continuation y agent_store (fuera de la necesidad
según §51).

## Censo del workbench (nivel **Ejecutado**: órdenes sobre los objetos Git)

Orden: `git ls-tree -r -l <rev> -- .claude/workbench`; agregación con
`census.py` y `conform.py` (en `/tmp/thyrox-eval-scratch/`). La conformidad
replica solo dos criterios de `checkWorkbench` (presencia de las cinco claves
no vacías tras fundir los registros JSONL); no replica la existencia del
instrumento ni la forma. Es una evaluación del investigador, no la ejecución
del gate.

| Métrica | `59dfd02` (2026-10-03) | `5bc5c6b` (2026-11-25) |
|---|---|---|
| Runs (directorios de primer nivel) | 676 | 933 |
| Archivos | 34 951 | 59 793 |
| Bytes versionados | 926 495 820 | 1 184 284 395 |
| Runs con sufijo ISO | 669 | 924 |
| Runs sin `manifest.jsonl` | 395 | 459 (49,2 %) |
| Manifiestos con las cinco claves | 170 de 281 | 342 de 474 |
| Manifiestos vacíos (0 registros) | 64 | 85 |
| Runs con `README.md` / `RECORD.md` / `DIRECTIVE.md` | 490 / 0 / 0 | 699 / 87 / 3 |
| Runs con `probes/` / `outputs/` | 207 / 370 | 300 / 538 |
| Mediana / máximo de archivos por run | 8 / 12 602 | 8 / 12 602 |
| Slugs con más de un run | 1 | 4 (8 runs) |

En `5bc5c6b`: `outputs/` = 41,1 % de los bytes; 107 archivos de más de 1 MB
= 40,0 % de los bytes; el run mayor (`tsc-zero-loop`, sin sufijo ISO) tiene
12 602 archivos y 388 290 766 B.

Conforme con el contrato propio (cinco claves): 342 de 933 runs (36,7 %).

**Por qué el contrato no se cumple (Inspeccionado, `.githooks/pre-commit`
líneas 263–270 en `5bc5c6b`):** el gate se ejecuta solo para un
`manifest.jsonl` **añadido** en el commit (`--diff-filter=A`), y el comentario
lo declara «prospectivo: un banco que ya existía no se mide al tocarlo». Un
run sin manifiesto nunca dispara el gate. En `59dfd02` no hay esa conexión
(`grep workbench` en su `pre-commit` solo encuentra otros usos).

**Citas a runs (Ejecutado):** `git grep -o -E
'workbench/[A-Za-z0-9._-]+-[0-9]{8}T[0-9]{6}'` sobre `src`, `.claude/rules`,
`.githooks`, `tests`, `bin`: 85 runs citados, 78 existen en el árbol, 7 no
(no se investigó si apuntan a otro repositorio).

**Disposición:** la búsqueda de `retir|archiv|prune|purg|caduc|dispos` cerca
de `workbench|run` en `src/workbench`, `src/lib/workbench.sh`,
`src/session/job_runs.py` y `.claude/rules` no encontró un mecanismo de
retiro ni archivo de runs. `run_id_date` declara que los directorios sin
sufijo «no se renombran, porque un renombre rompe las citas». Ausencia
limitada a ese patrón y esas rutas.

## Otras acumulaciones y duplicaciones (Ejecutado o Inspeccionado)

- `.thyrox/scratch/` versionado: 1 168 archivos; contiene copias de
  `src/session/*` de las que 5 de 6 comparadas **difieren** del original
  (`continuation_frontier.py`, `local_plan.py`, `node_next_task.py`,
  `pool_integrate.sh`, `model_coordinator.sh`; `resource_admission.py` es
  idéntico) y copias de runs del workbench.
- SQLite versionado: `agent-results/agent_store.sqlite3` (15,9 MB) y
  `.thyrox/scratch/main-sync-20261011T010456/agent_store.sqlite3.local`
  (14,7 MB), aunque el docstring declara el store «índice reconstruible, NO la
  fuente de verdad» (DEC-07).
- Gemelos Python/TS del mismo contrato atados por pruebas de paridad:
  `workbench/manifest.py` ↔ `manifest.ts`; `coordination_ledger.py` ↔
  `ledger.ts`; `claim_fold.py` ↔ `claims.ts`.
- Ledger de claims: 222 `claim`, 154 `release`, 49 `transfer`, 1
  `succession`; plegado con `claim_fold.active_claims`: 60 reservas activas
  al 2026-11-25 (50 de `vm-pc`), la más reciente del 2026-11-17. Dos
  liberaciones las hizo un tercero (`releasedBy` ≠ `owner`), una con motivo
  «reserva sin release».
- Buzones: 26 archivos `vm-*.jsonl` (el mayor, `vm-a`, 166 líneas).
- 31 definiciones de agente en `src/agents/definitions/`, 12 de ellas
  `*-coordinator.md`; 139 skills en `.agents/skills/` de Thyrox.
