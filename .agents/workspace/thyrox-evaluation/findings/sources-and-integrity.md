# Hito 1 — Fuentes, integridad y conocimiento previo

Actividad: `thyrox-evaluation`. Rama `ws/thyrox-evaluation` desde
`process/agent-development-reconciliation@b76c634`. Fecha: 2026-11-30 (UTC).

## Conocimiento previo recuperado (no se repite)

- `doc/knowledge-base/research/thyrox-analysis.rst` §1–§16: 17 gates de
  `src/verify/` evaluados (1.1.0–1.3.0); naturaleza vigente (§11: referencia,
  no Provider); licencia y disposición vigente (§12, §16).
- `doc/knowledge-base/research/reference-inventory.rst`: ficha de Thyrox
  (líneas 400–407) y disposición general (líneas 215–245).
- Ninguna sección previa evaluó workbench, agent_store, execution-records,
  task_*, local_plan, closure_graph, continuation_*, claims, mailbox,
  pool_integrate, model_coordinator, resource_admission ni headless-pool.
  Solo `check_claimed_paths.py`, `check_execute_now.py` y
  `check_integration_scope.py` (§9) rozan claims, workbench y pool_integrate.

## Referencias locales (comprobado, solo lectura)

| Ubicación | Hecho comprobado |
|---|---|
| `/tmp/thyrox` | Git; `origin` = `https://github.com/NestorMonroy/thyrox`; rama `develop` en `59dfd027bc8a3103f121054c9e2ee11496850be7`; superficial (`is-shallow-repository` = true); `git status --porcelain` = 0 líneas; `git fsck --connectivity-only` código 0; 57 refs, entre ellas `origin/feature/provider-consolidation-recovery` = `5bc5c6b295c8b698eb036af748a14dfc45044807` (2026-11-25, autor Nestor Monroy, committer jcg-admin), con historia hasta el injerto (`git rev-list --count` = 9 892) |
| Remoto | `git ls-remote --heads origin` (2026-11-30): 55 ramas; `develop` = `59dfd02`, `feature/provider-consolidation-recovery` = `5bc5c6b`, `main` = `9dbaba5`. Sin deriva desde la 1.4.1 |
| `/tmp/thyrox-dev` | Sin Git. `src/` y `tests/`: 7 069 blobs de `59dfd02:{src,tests}` presentes con hash idéntico (`git hash-object`), 0 ausentes, 0 distintos; 7 archivos extra, todos `__pycache__/*.pyc` |
| `/tmp/thyrox-pcr` | Sin Git. 7 781 blobs de `5bc5c6b:{src,tests}` idénticos, 0 ausentes, 0 distintos; 22 extra, todos `__pycache__` |

Método de integridad: `verify_copy.sh` (fuera del repositorio, en
`/tmp/thyrox-eval-scratch/`): `git ls-tree -r` frente a `git hash-object
--stdin-paths --no-filters` de cada archivo de la copia.

**Correcciones al inventario (propuestas a la coordinación, no aplicadas):**

1. La procedencia de `thyrox-dev` y `thyrox-pcr` figura como «procedencia por
   fechas, inferencia». Pasa a **comprobada por contenido**: son extracciones
   exactas de `src/` y `tests/` de `59dfd02` y `5bc5c6b` respectivamente.
2. El inventario registra «la revisión `5bc5c6b` de Thyrox (sin clon)». El
   commit y su historia están en el almacén de objetos de `/tmp/thyrox` como
   rama remota de seguimiento (obtenida con `git fetch` en la 1.1.1/1.2.0);
   no hay árbol de trabajo en esa rama, pero se lee con `git show` y
   `git archive`. Ni `.claude/` ni `.thyrox/` están en las copias sin Git:
   **el workbench solo es accesible por los objetos de `/tmp/thyrox`**.

## Autorización (§50) — qué se verificó

- Autoría: el commit `5bc5c6b` tiene autor «Nestor Monroy
  <46802445+NestorMonroy@users.noreply.github.com>», la misma identidad de
  autor que el contexto común de ehangor fija para el Responsable; el remoto
  está bajo la cuenta `NestorMonroy`. **Esto es evidencia de autoría de
  commits y de titularidad de la cuenta, no de titularidad de todo el
  contenido**: Thyrox contiene material de terceros (véase abajo).
- Autorización: la declaración de que Thyrox es del Responsable y que se
  autoriza copiar está en la instrucción 1.3.0, §38 (nivel: **Declarado** por
  el Responsable en una instrucción; registrado en el inventario). No hay
  `LICENSE` en la raíz; `package.json` dice `UNLICENSED` (comprobado en 1.2.0).
- Procedencia de terceros dentro de los mecanismos priorizados (comprobado en
  sus docstrings):
  - `src/task/closure_graph.py`: `page_rank` es «adaptación nativa de
    `cytoscape.js`, leído en el bundle» de un ejecutable de terceros dentro de
    `_references/`. Licencia de ese fragmento no verificada aquí.
  - `src/peer_mailbox/inbox.py`: «Adaptación de `ccnmt:
    packages/swarm/src/mailbox/index.ts`». Titular y licencia de `ccnmt` no
    identificados.
  - `src/packages/workbench/manifest.ts`: «Porte de `kaupamex-docs:
    .claude/packages/harness/...`» (material declarado del Responsable).
  - `src/packages/coordination/claims.ts`, `ledger.ts`: derivados del harness
    de `kaupamex-docs`.

## Población de los mecanismos (localizados por contenido, `5bc5c6b`)

Ver `mechanism-population.md`.
