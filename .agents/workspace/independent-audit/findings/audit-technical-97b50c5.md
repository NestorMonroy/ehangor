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
