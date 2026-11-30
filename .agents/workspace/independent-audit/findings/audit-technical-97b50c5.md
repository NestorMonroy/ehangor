# Auditoría técnica independiente — ehangor 1.4.3 (`97b50c5`)

## Alcance

Auditoría técnica independiente de la ejecución 1.4.3 (§196, con §201 y
§202): estructura `.agents/` frente a los §22–§34 de la instrucción y a
`doc/project-management/agent-coordination.rst` §10–§20; artefactos y
manifiestos (campos obligatorios del §19.5); verificador de preservación
(`verify_preserved.py`); verificador de la línea de integración
(`check_integration_line.sh`); configuración (`pyproject.toml`, exclusión de
`ruff`, hooks); integración first-parent; independencia de Thyrox; ausencia
de regresiones (gates y población de pruebas); herramientas de `tools/`
cambiadas en la ejecución.

Fuera de la configuración auditada (no auditadas): `ws/obligations-reconciliation`
(matriz de cumplimiento I143) y `ws/continuity-and-metrics` (plan de
continuidad, 75 grupos, métricas), aún no integradas.

## Configuración auditada

- Auditada: `97b50c5` (`process/agent-development-reconciliation`).
- Partida: `5d15513` (`develop`).
- Línea de integración: `git log --first-parent 5d15513..97b50c5` (16 commits).
- Worktree de auditoría: rama `ws/audit-technical`, creada en `97b50c5`.

## Método

Toda afirmación se comprobó contra el contenido (archivos, `git show`,
`git log`, ejecución). Las declaraciones de READMEs, mensajes de commit y
hallazgos de otros agentes se trataron como afirmaciones a comprobar, no como
prueba. Lo inferido se marca «(inferencia)».

Instrumentos propios, fuera del repositorio
(`/tmp/w143-audit-technical-tmp/scripts/`, borrados al terminar):

- `check_manifests.py`: recorre las 39 carpetas de `.agents/workspace/` y
  comprueba, según el §19.5, los ocho campos obligatorios, `activity` igual
  a la carpeta, disposición del vocabulario §19.8, `limitations` lista no
  vacía, `integration` objeto con `state` del vocabulario y `commit`, rutas de
  `reproduction` existentes, autoridades de destino existentes y SHA-256 de
  `artifacts`.
- Copias desechables (`git worktree add --detach`) en `97b50c5` para las
  pruebas discriminantes de `verify_preserved.py` y en `5d15513` para los
  gates de partida.

## Hallazgos

### AT-01 (Media) — Contrato §19.5 incumplido en 36 de 39 manifiestos

**Evidencia** (comprobada con `check_manifests.py` sobre `97b50c5`; solo 3
carpetas pasan: `agent-roles-and-skills`, `architecture-revalidation`,
`cross-authority-reconciliation`):

- Campo obligatorio ausente: `recovery-inventory/manifest.json` no tiene
  `reproduction`; `stakeholder-reconciliation/manifest.json` no tiene
  `reproduction` ni `limitations`.
- `limitations` vacía (`[]`) en 13 manifiestos, contra «Lista no vacía»
  (`agent-coordination.rst` §19.5, fila «Limitaciones»):
  `agent-integration-coordination`, `compliance-reconciliation`,
  `continuity-decisions`, `documentation-format-migration`,
  `domain-and-requirements-analysis`, `ffmpeg-acquisition`,
  `independent-audit`, `linked-device-execution-research`,
  `model-artifact-acquisition-research`,
  `multimedia-and-multiplatform-research`, `off-grid-ai-research`,
  `on-device-inference-research`, `reference-inventory`.
- Tipos distintos del contrato: en 6 manifiestos `integration` es una cadena
  y no el objeto `{state, commit}` (`domain-and-requirements-independence`:
  `"INTEGRATED in 065758e"`; `methodological-reconciliation`,
  `semantic-document-identity`, `thyrox-evaluation`, `recovery-inventory`,
  `integration-consistency`: `"pending closing run"`); en 5 de ellos también
  `limitations` y `reproduction` son cadenas.
- `reproduction` contiene prosa y no rutas: en 20 manifiestos las entradas
  son frases con órdenes (p. ej. `asr-cpu-comparison`: «Regenerar la
  evidencia publicada sin modelos: `python3 -I scripts/finalize_campaign.py
  …`»), contra «Rutas, relativas a la carpeta, …; cada una existe» (§19.5).
  Ninguna de esas entradas es una ruta existente.
- `recovery-inventory/manifest.json` registra sus 13 archivos bajo una clave
  `outputs` ajena al §19.5 y deja `artifacts: []` (ver AT-03).

**Causa probable (inferencia):** los manifiestos de la primera pasada
(`351a05d`) y los cuatro añadidos por el coordinador en `adff5b0` se
escribieron antes o al margen de fijar la forma del §19.5, y no existe
verificador del manifiesto (§19.5, «Límite»), de modo que nada lo detectó.

**Corrección propuesta:** completar los campos ausentes, convertir
`integration`, `limitations` y `reproduction` a la forma del §19.5 (las
órdenes en prosa pasan a `recovery`; `reproduction` lista rutas existentes)
y renombrar `outputs` a `artifacts` en `recovery-inventory`. Dentro del
alcance de la coordinación.

### AT-02 (Media) — `integration.state` contradice la integración comprobada

**Evidencia:** 33 manifiestos declaran `integration.state =
PENDING_INTEGRATION` con `commit: null`, aunque su contenido está en la
línea first-parent: p. ej. `agent-roles-and-skills` (fusionado en
`387782a`), `architecture-revalidation` (`3d1a272`),
`cross-authority-reconciliation` (`37adc62`), `stakeholder-reconciliation`
(`7368367`), las 23 carpetas de la primera pasada (`351a05d`; su
`integration.branch` sigue siendo `ws/knowledge-recovery`) y las 6 nuevas de
la segunda (`4c7d65c`). Comprobado con
`git diff --name-only <c>^1 <c> -- .agents/workspace` por cada commit
first-parent. El índice `.agents/workspace/README.md:9-11` afirma lo
contrario («integradas en `process/agent-development-reconciliation`
mediante fusiones con `--no-ff --no-commit`»). El paso 8 del ciclo de vida
(`agent-coordination.rst` §19.7) exige fijar `integration.state` y `commit`
al disponer.

**Corrección propuesta:** fijar `state` y `commit` de integración de cada
carpeta (commit first-parent que la introdujo).

### AT-03 (Media) — `verify_preserved.py` discrimina hash alterado y ausencia, pero tiene puntos ciegos que lo hacen pasar con pérdida real

**Evidencia** (copia desechable en `97b50c5`; código en
`.agents/workspace/recovery-inventory/scripts/verify_preserved.py`):

| Caso | Resultado | Esperado |
|---|---|---|
| Configuración intacta | `manifests=39 artifacts=621 unverifiable=27 problems=0`, salida 0 | 0 |
| A: un byte añadido a `asr-cpu-comparison/scripts/asr_worker.py` | 2 problemas (SHA distinto y ya no registrado en `doc/quality/experiments/asr-cpu-comparison.json`), salida 1 | 1 |
| B: borrado `model2vec-batch-order/scripts/finalize_m2v.py` | «no existe», salida 1 | 1 |
| C: archivo alterado y su clave `sha256` quitada del manifiesto | salida 0 (pasa a «no verificable», `verify_preserved.py:80-82`) | 1 |
| D: carpeta `model2vec-batch-order/` borrada entera | `manifests=38`, salida 0 | 1 |
| E: entrada de `artifacts` y archivo borrados | salida 0 | 1 |
| F: `.agents/roles/qa.md` alterado (entrada con `sha256_at_integration`) | salida 0 | (no verificado por diseño) |
| H: `recovery-inventory/inventory.tsv` alterado | salida 0 | 1 |
| G: ejecutado desde otro directorio | `manifests=0`, salida 1 | 1 (falla cerrado) |

Es discriminante para lo que cubre (A, B) y falla cerrado sin manifiestos
(G, `verify_preserved.py:93`), pero no detecta: la pérdida de una carpeta
entera ni de una entrada (D, E; no compara contra una población esperada ni
contra la historia), la degradación de una entrada a «no verificable» (C) ni
los 13 archivos de su propia carpeta, que están bajo `outputs` y no bajo
`artifacts` (H; `verify_preserved.py:79` solo lee `artifacts`). Las 27
entradas con `sha256_at_integration` se comprobaron aparte: las 27
coinciden con `git show <integrated_in>:<path>`, pero el verificador no lo
hace.

**Corrección propuesta:** que el verificador (o el verificador de manifiestos
que el §19.5 prevé) falle ante entradas sin `sha256` salvo `NOT_RECOVERED`
o clase declarada, lea también `outputs` (o se unifique la clave), compruebe
`sha256_at_integration` contra `git show` y compare el número de carpetas y
entradas con el de un commit de referencia.

### AT-04 (Media) — Cuatro carpetas se integraron sin `manifest.json`

**Evidencia:** `git cat-file -e <c>:.agents/workspace/<d>/manifest.json`
falla en `b59875f` (`thyrox-evaluation`), `2d0082b`
(`semantic-document-identity`), `065758e`
(`domain-and-requirements-independence`) y `698bae0`
(`methodological-reconciliation`). Los añadió el coordinador después, en
`adff5b0`, cuyo mensaje lo reconoce. El §19.1 exige `manifest.json` «desde la
creación de la carpeta» y el §19.7, paso 3, en el primer commit;
`thyrox-evaluation/manifest.json` lo registra
(`"manifest_added_by": "coordinator, after integration"`).
`check_integration_line.sh` marca esas cuatro fusiones como PASS en las tres
comprobaciones (ver AT-05): ningún verificador de la integración examina los
manifiestos.

**Corrección propuesta:** registrar el incumplimiento como incidencia de la
ejecución y añadir la comprobación de manifiesto a la integración (Skill
`consistent-integration`) o al verificador de manifiestos.

### AT-05 (Media) — Dos commits first-parent de la 1.4.3 con enlaces rotos, no registrados como incidencia

**Evidencia:** `check_integration_line.sh /tmp/w143-audit-technical
5d15513..97b50c5` (ejecutado en esta auditoría, ver «Comprobaciones que
pasaron» para el resto de la línea) da `links=FAIL` en `2d0082b` (Merge
ws/semantic-document-identity) y `065758e` (Merge
ws/domain-and-requirements-independence). Diagnóstico en un *worktree*
desprendido en `2d0082b`: `python -m tools.documentation.check_links` →
`doc/project-management/agent-coordination.rst: missing document
/architecture/00-vocabulary` (×3), `links: 3 broken`. Causa comprobada:
`387782a` introdujo tres `:doc:` a `/architecture/00-vocabulary`
(`git grep -c 00-vocabulary <c> -- doc/project-management/agent-coordination.rst`
= 3 en `387782a`, `351a05d`, `2d0082b`, `065758e`); `2d0082b` fusionó el
renombrado `d3ba212` (`00-vocabulary` → `design-vocabulary`) sin actualizar
esas referencias; las corrigió la fusión `7368367` (Merge
ws/stakeholder-reconciliation), cuyo mensaje no lo menciona
(`git diff 065758e 7368367 -- doc/project-management/agent-coordination.rst`).

El registro (`doc/project-management/execution-register.rst:577`, INC2)
solo describe la fusión enmendada `e3d9b90`→`7368367` y afirma que las rutas
antiguas de arquitectura en `:doc:` son algo «que `check_links` no detecta»;
la ejecución anterior muestra que `check_links` sí las detecta («missing
document»). `2d0082b` y `065758e` no figuran en el registro
(`grep` sin resultados). La Skill `consistent-integration` exige
disposición, índices y vista coherentes en el mismo commit de fusión.

**Causa probable (inferencia):** el guion de fusión no ejecutaba
`check_links` ni `sphinx-build -W` antes de cada commit hasta después de INC2.

**Corrección propuesta:** añadir a las incidencias de RUN-1.4.3 los dos
commits con enlaces rotos y la fusión que los corrigió, y corregir en INC2
la afirmación sobre `check_links`.

### AT-06 (Baja) — `check_integration_line.sh`: discrimina, no es tautológico, pero su cobertura es parcial y sus fallos no se diagnostican

**Evidencia:**

- Discrimina: en esta auditoría separa commits con enlaces rotos (AT-05) del
  resto; la sonda sintética conservada
  (`results/synthetic-probe.tsv`) y la línea de la 1.4.2 (17 de 26 commits
  con algún FAIL, recontado sobre
  `results/integration-line-3a96c90-5d15513.tsv`) también.
- No es tautológico: cada comprobación deriva la expectativa del árbol del
  commit (población de archivos de `doc/`, destinos de enlaces, vista
  generada desde el CSV) y no de un resultado anterior del mismo guion.
- Falla cerrado: con `PYTHON=/nonexistent/python` sobre `b76c634..c882fdf`
  da `FAIL FAIL FAIL` y salida 1. Pero la salida de los verificadores se
  descarta (`check_integration_line.sh:17-19`, `>/dev/null 2>&1`), de modo
  que el TSV no distingue una inconsistencia de un fallo de entorno; el
  diagnóstico de AT-05 exigió reejecutar a mano.
- No comprueba manifiestos (las cuatro fusiones de AT-04 dan PASS), ni el
  índice `.agents/workspace/README.md`, ni Sphinx (declarado en su README).
- Los commits de la sonda (`9c56e93`, `6790fb2`) existen como objetos pero
  ninguna referencia los contiene (`git for-each-ref --contains 9c56e93`
  vacío): un `git gc` puede eliminarlos y la sonda no tiene guion que la
  regenere.
- La evidencia de la 1.4.3 no está en la configuración auditada:
  `integration-consistency/README.md` («Se añade al cerrar») y su manifiesto
  (`"integration": "pending closing run"`).
- Sin `trap`: si se interrumpe, deja un *worktree* registrado en el
  repositorio común (observado durante esta auditoría mientras corría).

**Corrección propuesta:** conservar la salida de cada verificador por commit
(p. ej. un archivo por commit y comprobación), añadir la comprobación de
manifiestos, anclar la sonda en una referencia o en un guion que la
regenere, y añadir `trap` de limpieza.

### AT-07 (Media) — Los guiones nuevos de la segunda pasada incumplen `ruff` y la afirmación comprobada del §19.1 ya no es cierta

**Evidencia:** `agent-coordination.rst` §19.1 afirma: «sobre
`recovery-inventory/scripts/`, ninguno» [error de `ruff`], y el §19.6 exige
que «los `.py` nuevos cumplen `ruff` comprobado sobre su ruta». En
`97b50c5`, `ruff check --output-format concise` y `ruff format --check`
sobre cada guion de `.agents/workspace/recovery-inventory/scripts/`:

| Guion | Errores `ruff check` | `format --check` | Añadido en |
|---|---:|---|---|
| `build_corpus.py` | 13 | falla | `c093e1a` |
| `classify_deferred.py` | 169 | falla | `c093e1a` |
| `contained_lines.py` | 19 | falla | `c093e1a` |
| `replace_deferred_rows.py` | 15 | falla | `c093e1a` |
| `scan_deferred.py` | 6 | falla | `c093e1a` |
| `compare_fts.py` | 0 | pasa | `478bb1d` |
| `verify_preserved.py` | 0 | pasa | `478bb1d` |

`c093e1a` («Resolve the deferred recovery inventory rows», 2026-11-30,
posterior a `5d15513`) los crea en la ejecución; no tienen `origin` en el
manifiesto, es decir, no son copias conservadas exentas por el §19.4. Los
gates `format` y `lint` no los ven por `extend-exclude`
(`pyproject.toml:51`).

**Corrección propuesta:** formatear y corregir los cinco guiones (o, si se
decide conservarlos tal como se ejecutaron, declararlo en su manifiesto y
matizar el §19.1); actualizar la afirmación del §19.1 con el commit en que se
comprobó.

### AT-08 (Baja) — Comentario de `pyproject.toml` desactualizado respecto de la exclusión

**Evidencia:** `pyproject.toml:49-50` justifica `extend-exclude` solo por
«material de terceros» y «la build de ffmpeg»; la línea 51 añade
`.agents/workspace` (introducido en `351a05d`, `git log -S`), sin
justificación junto a la configuración. La justificación sí está en
`agent-coordination.rst` §19.1.

**Corrección propuesta:** ampliar el comentario y citar §19.1.

## Comprobaciones que pasaron

1. **Línea de integración (16 commits first-parent).**
   `PYTHON=/tmp/ehangor/.venv/bin/python check_integration_line.sh
   /tmp/w143-audit-technical 5d15513..97b50c5 …` (salida 1 por AT-05):

   | Commit | Asunto | toctree | links | disposition |
   |---|---|---|---|---|
   | `b76c634` | Establish the .agents common context | PASS | PASS | PASS |
   | `c882fdf` | Settle the 1.4.2 publication and open RUN-1.4.3 | PASS | PASS | PASS |
   | `b59875f` | Merge ws/thyrox-evaluation into process | PASS | PASS | PASS |
   | `387782a` | Merge ws/agent-roles-and-skills into process | PASS | PASS | PASS |
   | `351a05d` | Merge ws/knowledge-recovery into process | PASS | PASS | PASS |
   | `2d0082b` | Merge ws/semantic-document-identity into process | PASS | **FAIL** | PASS |
   | `065758e` | Merge ws/domain-and-requirements-independence | PASS | **FAIL** | PASS |
   | `7368367` | Merge ws/stakeholder-reconciliation into process | PASS | PASS | PASS |
   | `698bae0` | Merge ws/methodological-reconciliation | PASS | PASS | PASS |
   | `8a9befc` | Add discriminating integration-line evidence | PASS | PASS | PASS |
   | `3d1a272` | Merge architecture revalidation | PASS | PASS | PASS |
   | `37adc62` | Merge cross-authority reconciliation | PASS | PASS | PASS |
   | `4c7d65c` | Merge second knowledge preservation pass | PASS | PASS | PASS |
   | `adff5b0` | Complete the workspace manifests and index | PASS | PASS | PASS |
   | `c250cf2` | Apply the second preservation pass proposals | PASS | PASS | PASS |
   | `97b50c5` | Record coordination and incidents of 1.4.3 | PASS | PASS | PASS |

   14 de 16 pasan las tres comprobaciones; disposición y vista coherentes en
   los 16 (frente a 17 de 26 con algún FAIL en la 1.4.2).

2. **Sin regresiones de gates.** `run_checks --record` en `5d15513`
   (*worktree* desprendido, limpio) y en la configuración auditada: los siete
   gates PASSED en ambas. Pruebas: TOTAL 1158, 1142 passed, 0 failed,
   16 deselected en las dos; mismas cifras por población (product 569,
   verifiers 117, governance 201, documentation 223, tools 24,
   test-infrastructure 24). `pytest --collect-only -q` en ambas: 1142 IDs,
   `comm -3` vacío (ninguna prueba borrada ni renombrada). Diferencias de
   población documentales: disposición 308→309 filas, 199→200 documentos
   narrativos, contador `R` del modelo de requisitos 58→62 (su significado
   no se comprobó); obligaciones 1086 en ambas.
3. **Ninguna prueba ni herramienta borrada.**
   `git diff --stat --diff-filter=D 5d15513 97b50c5 -- tests tools ehangor`
   vacío. Con `--no-renames` aparece un borrado: el *fixture*
   `tests/tools/requirements/fixtures/rst/doc/architecture/03-target-architecture-and-evolution.rst`,
   que es un renombrado al 100 % (`R100`) a `target-architecture-and-evolution.rst`.
4. **Herramientas cambiadas.** Solo `d3ba212` toca `tools/` y `tests/`:
   ruta `DESIGN` en `tools/requirements/requirements_sources.py:84`, docstring
   de `tools/requirements/check_requirements_model.py:27`, `DESIGN_PATH` de
   `tests/tools/requirements/test_check_requirements_model.py:171`, índice y
   nombre del *fixture*. Sin referencias residuales a `03-target` en
   `tools/`, `tests/`, `ehangor/` ni `scripts/` (la etiqueta RST del *fixture*
   conserva su valor, como declara el commit). Sus pruebas pasan dentro del
   gate `tests`. `ehangor/` sin cambios.
5. **Independencia de Thyrox.** Ningún `import`, ruta ni orden a Thyrox en
   `ehangor/`, `tools/`, `tests/`, `scripts/`, `pyproject.toml`,
   `.githooks/`, `.agents/README.md`, `.agents/context/`, `.agents/roles/` ni
   `.agents/skills/` (grep de `thyrox` y `/tmp/thyrox`). Las apariciones son
   documentales (`tools/documentation/check_toctree.py:39`, comentario;
   `doc/knowledge-base/research/thyrox-analysis.rst`,
   `reference-inventory.rst`, `compliance-matrix.rst`) o medios de la
   evaluación de Thyrox, que por naturaleza leen un clon de Thyrox
   (`.agents/workspace/thyrox-evaluation/scripts/conform.py:3,9`, ruta fija
   `/tmp/thyrox`; su manifiesto lo declara en `limitations`). Ningún gate
   depende de ellos (`.agents/workspace` excluido de `ruff`; `mypy` y
   `pytest` no lo recorren).
6. **Estructura `.agents/`.** Existen `README.md`, `context/`
   (`common.md`, `assignment-template.md`), `roles/` (14 contratos, los 14 con
   las 15 secciones), `skills/` (9, cada `SKILL.md` con Propósito,
   Condiciones de uso, Procedimiento, Restricciones, Evidencia y Resultado
   esperado) y `workspace/` (39 carpetas, todas con `manifest.json` y
   `activity` igual al nombre de la carpeta). Sin `.claude/` ni `workbench/`
   versionados, sin nombres de proveedor en `README.md`, `context/`, `roles/`
   ni `skills/`, sin directorios vacíos, sin `agents/`, `state/` ni
   `config.toml` en `.agents/`. El índice `.agents/workspace/README.md`
   lista las 39 carpetas y su número de artefactos y disposición coinciden con
   cada manifiesto.
7. **Integridad de artefactos declarados.** Los 621 artefactos con
   `sha256` coinciden (`verify_preserved.py`, salida 0; y
   `check_manifests.py`); las 27 entradas con `sha256_at_integration`
   coinciden con `git show <integrated_in>:<path>`; todas las autoridades de
   destino declaradas existen.
8. **Commits y hooks.** Los 122 commits de `5d15513..97b50c5` pasan
   `tools.repository.git_hooks commit-msg` (control negativo: «fix:
   something» rechazado, salida 1); autor y *committer* son los mismos en los
   122; ningún *trailer* ni asistente en los mensajes.
   `core.hooksPath=.githooks` en la configuración del repositorio común
   (`/tmp/ehangor/.git/config`). Que los hooks estuvieran activos en cada
   commit no es comprobable a posteriori (inferencia: la INC3 del registro
   declara una omisión de hooks solo en la sonda, repetida con hooks).

## Limitaciones

- Los gates de la configuración auditada se ejecutaron en este *worktree*;
  durante la ejecución se creó el commit `5391e89` (solo este archivo,
  `git diff --stat 97b50c5 5391e89`), y el registro de `run_checks` anota
  ese commit. Los gates anteriores a `docs`/Sphinx terminaron antes del
  commit; el efecto del archivo de hallazgos sobre Sphinx y `pytest` no se
  aisló (inferencia: nulo, porque ni Sphinx ni las pruebas leen
  `.agents/workspace/independent-audit/findings/`).
- No se ejecutó Sphinx por commit de la línea (solo en `5d15513` y en la
  configuración auditada).
- No se comprobó que las órdenes en prosa de `reproduction`/`recovery`
  reproduzcan sus resultados (requieren modelos, red o rutas de `/tmp` de
  ejecuciones anteriores).
- No se auditaron `ws/obligations-reconciliation` ni
  `ws/continuity-and-metrics`.
- VM compartida con otras auditorías: los tiempos no son representativos.

## Frontera

Completado: todos los puntos del encargo (estructura, manifiestos,
`verify_preserved.py` con pruebas discriminantes, `check_integration_line.sh`
sobre `5d15513..97b50c5`, configuración, integración, independencia de
Thyrox, regresiones y herramientas cambiadas). Hallazgos AT-01 a AT-08.
Pendiente para la coordinación (§200): aplicar las correcciones propuestas;
añadir la línea de la 1.4.3 a `integration-consistency/results/` (la tabla
anterior es su contenido a `97b50c5`); decidir si el verificador de
manifiestos previsto en el §19.5 se crea en esta ejecución. Temporales en
`/tmp/w143-audit-technical-tmp/` borrados al terminar.
