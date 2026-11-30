# Hallazgos — workspace-integrity (DevOps con QA)

- Rama `ws/workspace-integrity` desde `8dd4824`
  (`process/agent-development-reconciliation`), *worktree* `/tmp/w143-wsint`.
  Instrucción 1.4.3, §200–§201. Fecha: 2026-11-30.
- Encargo: `assignment.md`. Fuentes de los hallazgos corregidos:
  `independent-audit/findings/audit-technical-97b50c5.md` (AT) y
  `audit-coordination-97b50c5.md` (AC); propuesta P-08 de
  `agent-roles-and-skills/findings/proposals.md`.
- Lo inferido se marca «(inferencia)»; el resto se comprobó con la orden
  citada.

## Premisas comprobadas

- Las dos auditorías se leyeron completas. Cada hallazgo tratado se comprobó
  antes de actuar (secciones siguientes). Diferencias con lo declarado:
  - AT-01 dice que `recovery-inventory` registra «13 archivos» bajo
    `outputs`: son 12 (`git show 8dd4824:.agents/workspace/recovery-inventory/manifest.json`,
    `len(outputs)` = 12; la carpeta tiene 14 archivos = 12 + README +
    manifiesto).
  - Con los criterios del verificador nuevo, en `8dd4824` fallan 37 de 39
    carpetas (84 problemas, 25 archivos no declarados); AT-01 contó 36 de 39
    con su instrumento. La diferencia procede de criterios distintos (el nuevo
    exige además `disposition` por artefacto, que faltaba en las 13 entradas
    de `architecture-revalidation` y `stakeholder-reconciliation`).
- La rama de integración avanzó a `7d44959` durante la actividad (mensaje de
  la coordinación): no se rebasó. `continuity-and-metrics` y
  `clean-configuration-recovery` no están en esta rama; el verificador los
  examinará al fusionar.

## Hito 1 — Verificador (AT-03, P-08; `ba404e5`)

- `tools/governance/check_agent_workspace.py` (población `governance`, sin
  cambiar `tests/populations.py`: `tests/tools/governance/` ya está
  clasificado). Comprueba todas las carpetas: `README.md` y `manifest.json`;
  los ocho campos obligatorios no vacíos; `activity` = carpeta;
  `limitations` lista no vacía; `reproduction` lista de rutas existentes y
  vacía solo sin `scripts/` ni `configuration/`; `integration` objeto con
  `state` del vocabulario y `commit` si es `INTEGRATED`; disposiciones global,
  por artefacto y de `not_preserved` en el vocabulario de 8 estados (o
  remisión `{"see": ruta}` existente); cada artefacto con `sha256`
  coincidente (ruta relativa a la carpeta o al repositorio) o con
  `sha256_at_integration` + `integrated_in` (con `--git`, contra
  `git show`); sin `sha256` solo `NOT_RECOVERED`; clave `outputs` = error;
  rutas duplicadas = error; archivos no declarados (salvo README, manifiesto
  y `assignment.md`) se informan sin fallar. `--git` comprueba también que el
  commit de integración existe; `--baseline REV` detecta carpetas y entradas
  de `artifacts` presentes en `REV` y ausentes ahora. Salidas 0/1/2 (2: sin
  carpetas o Git no ejecutable).
- Pruebas: `tests/tools/governance/test_check_agent_workspace.py`, 38 casos.
  Configuración válida pasa; fallan, cada uno con su mensaje: cada campo
  obligatorio ausente (8), `limitations` vacía o cadena, `objective` vacío,
  `activity` distinta, disposición desconocida (global, artefacto,
  `not_preserved`), `integration` cadena, estado desconocido, `INTEGRATED`
  sin commit, remisión inexistente, `reproduction` en prosa, `reproduction`
  vacía con `scripts/`, `outputs`, artefacto sin hash, entrada duplicada,
  hash alterado, artefacto ausente, carpeta sin manifiesto, carpeta sin
  README, JSON inválido, hash en la integración distinto (`--git`), commit de
  integración inexistente (`--git`), carpeta borrada y entrada retirada
  (`--baseline`); `NOT_RECOVERED` sin hash pasa; archivo no declarado se
  informa y pasa; raíz sin carpetas = 2. Los SHA-256 esperados se calculan
  en la prueba desde los bytes que escribe.
- No tautológico (Ejecutado, mutantes aplicados con `sed` sobre el commit y
  restaurados con `git checkout`): «siempre 0» → 34 de 38 fallan; «sin
  comprobación de hash» → 2 fallan; «sin campo ausente» → 8 fallan; «sin
  comprobación de manifiesto» → 1 falla; «siempre 1» → 8 fallan. Un mutante
  cuyo patrón no casó no alteró el archivo (38 pasan) y no cuenta.
- Casos de AT-03 repetidos en un clon desechable (`git clone --shared` en
  `/tmp/w143-wsint-tmp/clone`, `1ca8343`), nuevo verificador con
  `--git --baseline HEAD` frente a `verify_preserved.py`:

  | Caso | Nuevo | `verify_preserved.py` | Motivo del nuevo |
  |---|---|---|---|
  | Intacto | 0 | 0 | — |
  | A: byte añadido a `asr_worker.py` | 1 | 1 | `sha256 differs from manifest` |
  | B: `finalize_m2v.py` borrado | 1 | 1 | `declared artifact not found` |
  | C: archivo alterado y su `sha256` quitado | 1 | 0 | `no sha256 and not NOT_RECOVERED` |
  | D: carpeta `model2vec-batch-order/` borrada | 1 | 0 | `folder present at HEAD is missing` |
  | E: entrada y archivo borrados | 1 | 0 | `declared at HEAD is no longer declared` |
  | F: `.agents/roles/qa.md` alterado | 0 | 0 | por diseño: se compara el contenido en `integrated_in` |
  | H: `inventory.tsv` alterado | 1 | 1 | `sha256 differs from manifest` (antes en `outputs`, invisible) |

- **Decisión: complementa, no sustituye.** `verify_preserved.py` comprueba
  además que cada medio conservado sigue registrado en la evidencia que lo
  cita (p. ej. `provenance.scripts` de `doc/quality/experiments/*.json`),
  que el nuevo no examina; el nuevo cubre C, D, E, el contrato §19.5 y
  `sha256_at_integration`. No se borra el existente. D y E solo se detectan
  con `--baseline`: sin población de referencia, perder una carpeta con su
  manifiesto no es detectable por contenido.
- Coste: 0,15 s sin Git, 0,26 s con `--git`, 0,37 s con `--baseline`
  (Ejecutado, 40 carpetas, 675 artefactos).
- Límite: el verificador no decide si `integration.state` es verdadero (una
  actividad integrada que declare `PENDING_INTEGRATION` con `commit: null`
  pasa); eso exige la historia de la rama de integración. Ver propuesta 2.

## Hito 2 — Manifiestos (AT-01, AT-02, AC-07; `1dbabac`)

- Medio: `scripts/normalize_manifests.py` (idempotente: segunda ejecución sin
  cambios; conserva sangría de 2 espacios y `ensure_ascii=False`, que es el
  formato de los 39 manifiestos, comprobado antes de escribir).
- Commit de integración por carpeta: `git log --first-parent --format=%h --
  .agents/workspace/<carpeta> | tail -1`, comprobado con
  `git cat-file -e <c>^1:<carpeta>` (falla en las 39: la carpeta aparece en
  ese commit) y el segundo padre de cada fusión (`git log -1 --format=%P`,
  punta de la rama `ws/*` correspondiente en las 10 fusiones).
  Excepción comprobada: `integration-consistency` aparece en `b59875f` solo
  con `scripts/check_integration_line.sh` (INC1; `git cat-file -e
  b59875f:…/README.md` falla); README y manifiesto llegan en `8a9befc`, que se
  registra como commit de integración, con nota.
- Estado registrado (§19.5 ampliado en `agent-coordination.rst`):
  - Actividades de la 1.4.3, `INTEGRATED`: `thyrox-evaluation` `b59875f`,
    `agent-roles-and-skills` `387782a`, `recovery-inventory` `351a05d`
    (segunda pasada `4c7d65c`, en nota), `semantic-document-identity`
    `2d0082b`, `domain-and-requirements-independence` `065758e`,
    `stakeholder-reconciliation` `7368367`, `methodological-reconciliation`
    `698bae0`, `integration-consistency` `8a9befc`,
    `architecture-revalidation` `3d1a272`, `cross-authority-reconciliation`
    `37adc62`.
  - Copias de ejecuciones anteriores, `PRESERVED_AS_EVIDENCE` con el commit
    que introdujo la copia: 23 carpetas en `351a05d`
    (`ws/knowledge-recovery`) y 6 en `4c7d65c`
    (`ws/knowledge-recovery-second-pass`; antes declaraban
    `ws/knowledge-recovery`). Fundamento: sus README dicen «Contenido
    operativo recuperado …; **no es una autoridad**» y su `provenance`
    declara la instrucción de origen (p. ej. `asr-cpu-comparison`: 1.4.2);
    `INTEGRATED` exige «integrado en una autoridad» (§19.8), cosa que la
    copia no está.
  - `disposition` global de los cuatro con `PENDING_INTEGRATION`
    (`agent-roles-and-skills`, `architecture-revalidation`,
    `cross-authority-reconciliation`, `stakeholder-reconciliation`) pasa a
    `PRESERVED_AS_EVIDENCE`, la de las otras seis actividades integradas de
    la 1.4.3 (criterio de coherencia; la decisión de la disposición global
    es de la coordinación con Knowledge Management, §19.7 paso 8).
- Forma: `integration` = `{state, commit, branch, note}`; el texto anterior
  (cadena) se conserva en `note`. `reproduction` = archivos de `scripts/` y
  `configuration/` más los guiones citados bajo otra carpeta `scripts/`
  (`predecessor-analysis-space/snapshot/scripts/measure_footprint.py`); la
  prosa anterior pasa literal a `recovery` (lista). `limitations` = lista; en
  14 manifiestos estaba vacía o ausente y sus README dicen «(ninguno)» o no
  tienen la sección: se registra «[workspace-integrity] La actividad no
  declaró limitaciones …; no se reconstruyen». Con `reproduction` vacía se
  añade la limitación correspondiente (§19.5), salvo si ya hablaba de
  reproducción.
- `artifacts`: `outputs` de `recovery-inventory` migrado (12 entradas);
  añadidos con SHA-256 los archivos no declarados (2 de
  `agent-roles-and-skills`, 2 de `cross-authority-reconciliation`, 6 de
  `stakeholder-reconciliation`, 3 auditorías de `97b50c5` en
  `independent-audit`, estas con `PENDING_INTEGRATION`, autoridad
  `execution-register.rst`, porque su disposición está pendiente, §200);
  `disposition` añadida a las 13 entradas que no la tenían.
- **Defecto encontrado al migrar `outputs`:** los hashes de
  `inventory.tsv` y `findings/knowledge-recovery-second-pass.md` no
  coincidían con el contenido. Causa (Ejecutado, `git log` y `sha256sum` de
  cada versión): `c250cf2` («Apply the second preservation pass proposals»,
  coordinación) cambió ambos archivos y no actualizó sus entradas; el hash
  registrado es el de `c093e1a` y `216553d`. `verify_preserved.py` no lo
  veía porque solo lee `artifacts` (AT-03, H). Corrección: hash actualizado
  solo si el contenido actual es exactamente el blob de `c250cf2`, con el
  hash anterior en `note`.
- Línea de estado de `architecture-revalidation/README.md` («pendiente de
  verificación e integración») contradecía el manifiesto: pasa a «integrada en
  `3d1a272`». Las de `thyrox-evaluation` y `semantic-document-identity` ya
  eran coherentes. Ningún hallazgo de otra actividad se modificó.
- Índice `.agents/workspace/README.md` (`423e8ca`): columna «Integración»
  tomada de cada manifiesto, recuentos y disposiciones regenerados desde los
  manifiestos, órdenes de los dos verificadores.
- Verificación (Ejecutado): `check_agent_workspace --git --baseline 8dd4824`
  → 40 carpetas, 675 artefactos, 0 problemas, 0 no declarados, salida 0.
  `verify_preserved.py` → `manifests=40 artifacts=646 unverifiable=27
  problems=0` (antes 621: ahora ve también los 12 de `recovery-inventory`).

## Hito 3 — `ruff` en `recovery-inventory/scripts/` (AT-07, AT-08; `c90b2c3`, `423e8ca`)

- Comprobado en `8dd4824` (`ruff` 0.16.9 sobre cada ruta): `build_corpus.py`
  13 errores, `classify_deferred.py` 169, `contained_lines.py` 19,
  `replace_deferred_rows.py` 15, `scan_deferred.py` 6; los cinco fallan
  `format --check`; `compare_fts.py` y `verify_preserved.py` pasan. Igual que
  AT-07. Los cinco se añadieron en `c093e1a` (1.4.3), sin `origin`: no son
  copias conservadas (§19.4); su SHA-256 solo figura en el manifiesto de la
  carpeta (`git grep` del prefijo de cada hash fuera del manifiesto: vacío).
- Decisión con §19.6 («los `.py` nuevos cumplen `ruff`»): se corrigen, con
  una salvaguarda porque no pueden reejecutarse (sus entradas de `/tmp` ya no
  existen; limitación del manifiesto de `recovery-inventory`):
  - `ruff format` (AST idéntico).
  - Supresión por archivo (`# ruff: noqa: …`), con comentario que la
    justifica, de las reglas cuya corrección cambiaría el AST: 184 E501 de
    cadenas y docstrings, 19 SIM115, 4 E741, 2 E401, 2 I001, B007, D103, D415.
  - Prueba: `scripts/check_ast_equivalence.py c093e1a <los cinco>` → «AST
    equal» en los cinco, salida 0; control negativo (un `sys.argv` cambiado
    en `scan_deferred.py`) → «AST DIFFERS», salida 1.
  - Manifiesto: `sha256` nuevo y el ejecutado en `sha256_as_executed`.
- `ruff check` y `ruff format --check` sobre `recovery-inventory/scripts/` y
  `workspace-integrity/scripts/`: sin errores (Ejecutado). §19.1 corregido con
  fecha, versión y la excepción. Observación fuera de alcance: los guiones
  trasladados a `thyrox-evaluation/scripts/` (`conform.py` 22 errores,
  `census.py` 14, ambos fallan `format --check`) tampoco cumplen; se
  conservan como se ejecutaron (procedencia `/tmp/thyrox-eval-scratch`), y el
  §19.1 lo registra.
- AT-08: comentario de `pyproject.toml` ampliado con la razón de excluir
  `.agents/workspace` y la cita del §19.1, §19.4 y §19.6;
  `tomllib.load` correcto (Ejecutado).

## Hito 4 — Rol `ai-ml` (AC-12; `7d709b9`)

- Comprobado: el §71 de la instrucción dice «No utilizar su especialización
  como fundamento para introducir automáticamente mecanismos técnicos»;
  `security.md:48-49` y `multimedia.md:45` lo recogen; `ai-ml.md` no
  (`grep -i especializaci` vacío). Añadido al §8 con las palabras de la
  instrucción.
- Observación fuera de alcance: `ai-ml.md:27`, `core-engineering.md:12` y
  `domain-analysis.md:38` citan `doc/architecture/00-vocabulary.rst`, que no
  existe desde el renombrado a `design-vocabulary.rst` (`ls
  doc/architecture/`). `check_links` no examina el Markdown de `.agents/`.

## Hito 5 — Asignaciones (AC-03; `e4f5849`)

- Creado `assignment.md` en `thyrox-evaluation`,
  `semantic-document-identity`, `domain-and-requirements-independence`,
  `methodological-reconciliation`, `recovery-inventory` (actividad
  `knowledge-recovery` y su segunda pasada) e `integration-consistency`;
  completado el de `stakeholder-reconciliation` con los cuatro campos
  ausentes y la correspondencia de sus campos en español. Cada campo cita su
  fuente (README, manifiesto o hallazgos); sin fuente: «No registrado en la
  asignación original». Comprobado con `grep` que los 13 campos de la
  plantilla figuran en los ocho archivos.
- Donde lo transcrito contradice la §5 de la coordinación (delegación del CSV
  en `semantic-document-identity`, `continuity-plan.rst` en
  `domain-and-requirements-independence`, `write_scope` por prefijo de la
  primera pasada) se anota la referencia a AC-01/AC-02 sin juzgarlo.

## Verificación final y ausencia de regresión

- `uv run python -m tools.verification.run_checks` en `1ca8343`: `docs` falla
  solo por «view out of date: doc/engineering/document-disposition.rst».
  Con la vista regenerada en el árbol (`document_disposition --output`,
  309 filas, 0 problemas): los siete gates PASSED; pruebas TOTAL 1196,
  1180 passed, 0 failed, 16 deselected; `governance` 239 (201 + 38
  nuevas). Partida según AT (`5d15513` y `97b50c5`): 1158 / 1142 / 16. La
  vista se restauró con `git checkout` y no se commitea.
- `uv run sphinx-build -E -W -q -b html doc /tmp/w143-wsint-tmp/html`:
  salida 0.
- Ningún archivo de `tests/` ni `tools/` borrado (`git diff --diff-filter=D
  --stat 8dd4824` sin entradas en esas rutas).

## Tabla de disposiciones

| Hallazgo | Disposición | Commit | Verificación |
|---|---|---|---|
| AT-01 | CORRECTED (forma y campos). Contenido de `limitations` en 14 manifiestos: no reconstruible, registrado como no declarado | `1dbabac` | Verificador: 0 problemas en 40 carpetas |
| AT-02 | CORRECTED | `1dbabac`, `423e8ca` | Commit por carpeta comprobado con `git cat-file -e <c>^1:` y segundo padre; índice regenerado desde manifiestos |
| AT-03 | CORRECTED (complementa `verify_preserved.py`; D y E requieren `--baseline`) | `ba404e5` | 38 pruebas, 5 mutantes, casos A–H |
| AT-07 | CORRECTED (formato con AST idéntico y supresión justificada de reglas que cambiarían el AST) | `c90b2c3`, `423e8ca` | `ruff check`/`format --check` sobre la ruta; `check_ast_equivalence.py` con control negativo |
| AT-08 | CORRECTED | `c90b2c3` | Comentario presente; `tomllib.load` |
| AC-03 | PARTIALLY_CORRECTED: forma completa en 8 actividades; los campos sin fuente (p. ej. `acceptance_criteria`, `reviewer`) no son recuperables | `e4f5849` | `grep` de los 13 campos |
| AC-07 | CORRECTED | `1dbabac`, `423e8ca` | Igual que AT-02 |
| AC-12 | CORRECTED | `7d709b9` | `grep -n especializaci .agents/roles/ai-ml.md` |
| P-08 (`agent-roles-and-skills`) | CORRECTED (con P-08 ampliada: README, `reproduction`, `integration`, `outputs`, `--baseline`, `--git`) | `ba404e5` | Ídem AT-03 |
| Hashes desactualizados por `c250cf2` (nuevo) | CORRECTED | `1dbabac` | Blob de `c250cf2` = contenido actual; verificador 0 |

## Incidencias

- La sesión se reinició con una orden pendiente de aprobación (lectura de una
  salida guardada fuera del *worktree*); no había commits. Se reanudó
  trabajando solo en `/tmp/w143-wsint` y `/tmp/w143-wsint-tmp`.
- Dos ediciones de `normalize_manifests.py` no se aplicaron por modificación
  previa del archivo; se detectó al revisar el resultado
  (`limitations` = «(ninguno)») y se rehízo desde los manifiestos restaurados
  con `git checkout`. Nada de ello llegó a un commit.

## Propuestas para la coordinación

1. Incorporar el verificador al gate `requirements` de
   `tools.verification.run_checks` (sin cambiar el número de gates):
   `[sys.executable, "-m", "tools.governance.check_agent_workspace", "--git"]`.
   Coste medido ≈0,3 s. No se hizo: cambia la composición de un gate que
   seis documentos describen («siete gates») y una rama de agente con una
   carpeta nueva incompleta fallaría el gate en su punta (efecto deseado,
   pero es decisión de la coordinación). Si se incorpora, añadir una prueba en
   `tests/tools/verification/` que fije su presencia en `CHECKS`.
2. Ejecutar `check_agent_workspace --git --baseline <punta anterior>` en cada
   fusión (Skill `consistent-integration`, paso de verificación), y fijar
   `integration` al integrar (paso 7): el verificador no puede saber si
   `PENDING_INTEGRATION` es cierto (límite del Hito 1).
3. Normalizar con el verificador `continuity-and-metrics` y
   `clean-configuration-recovery` tras esta fusión.
4. Reapuntar `00-vocabulary.rst` → `design-vocabulary.rst` en
   `ai-ml.md`, `core-engineering.md` y `domain-analysis.md`.
5. Decidir si `thyrox-evaluation/scripts/` se formatea con el mismo método
   (AST idéntico) o queda como copia conservada; hoy el §19.1 lo registra.
6. Las 14 carpetas sin limitaciones declaradas son copias de ejecuciones
   anteriores: si Knowledge Management conoce sus limitaciones, sustituir la
   entrada `[workspace-integrity]` por las reales.
7. Sin documento nuevo en `doc/`: no hay fila CSV ni entrada de índice que
   proponer. La vista de disposición debe regenerarse al integrar.

## Frontera

- Hecho: puntos 1–5 del encargo; verificador y pruebas; gates y Sphinx en
  `1ca8343` (con la vista regenerada solo en el árbol).
- Pendiente para la coordinación: fusionar `ws/workspace-integrity`,
  regenerar la vista de disposición, decidir las propuestas 1–7.
- Reanudar: leer este archivo y `assignment.md`; `git log
  8dd4824..ws/workspace-integrity`; ejecutar
  `uv run python -m tools.governance.check_agent_workspace --git`.
