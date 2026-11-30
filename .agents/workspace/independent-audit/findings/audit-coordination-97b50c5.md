# Auditoría de coordinación de la ejecución 1.4.3 (`97b50c5`)

Prefijo de hallazgos: `AC`. Rol: `qa`, auditoría independiente (instrucción
1.4.3, §199, con §79–§91 y §26). El auditor no participó en el trabajo
auditado. Nada de lo que declaran el registro RUN-1.4.3, los README, los
hallazgos o los mensajes de commit se acepta como prueba: cada afirmación se
contrasta con Git, los archivos o la ejecución de verificadores.

## Alcance

- Configuración auditada: `97b50c5` (`process/agent-development-reconciliation`).
- Configuración de partida: `5d15513` (`develop`).
- Historia: `git log --first-parent 5d15513..97b50c5` (16 commits: 10 fusiones
  y 6 commits directos de la coordinación).
- Ramas integradas auditadas: `ws/thyrox-evaluation`, `ws/agent-roles-and-skills`,
  `ws/knowledge-recovery`, `ws/semantic-document-identity`,
  `ws/domain-and-requirements-independence`, `ws/stakeholder-reconciliation`,
  `ws/methodological-reconciliation`, `ws/architecture-revalidation`,
  `ws/cross-authority-reconciliation`, `ws/knowledge-recovery-second-pass`;
  actividad sin rama: `integration-consistency` (`8a9befc`).
- Fuera de la configuración auditada (no auditadas; solo se anotan
  observaciones de Git cuando afectan a la coordinación):
  `ws/obligations-reconciliation`, `ws/continuity-and-metrics` y las ramas de
  auditoría `ws/audit-*` y `ws/clean-configuration-recovery`.

## Método

- Contratos de roles: encabezados de `.agents/roles/*.md` frente a los 15
  campos del §60; búsqueda de la responsabilidad y la prohibición de cada rol
  del §61–§71.
- Asignaciones: campos del §76 y de `.agents/context/assignment-template.md`
  en `assignment.md` o en el README/hallazgos de cada actividad.
- Persistencia: `git log --format='%h %ad %s' --date=iso <base>..<punta>` por
  rama, con `<base>` = `git merge-base <fusión>^1 <fusión>^2`, y
  `git reflog show ws/<rama>` (hora de creación de cada rama).
- Escritura delimitada: `git diff --name-only <base> <punta>` frente al
  `write_scope` declarado y a la coordinación de agentes §5 vigente en `c882fdf`
  y en `97b50c5`.
- Integración: padres de cada commit *first-parent*;
  `git show --remerge-diff --format= --stat <fusión>` (lo que la coordinación
  añadió a cada fusión); `git reflog show process/agent-development-reconciliation`;
  `check_integration_line.sh` (SHA-256 `927e5543…`, el del manifiesto) con
  `PYTHON=/tmp/ehangor/.venv/bin/python` sobre `5d15513..97b50c5`.
- Duplicación: blobs idénticos entre actividades del workspace y entre el
  workspace y `doc/`, `tools/`, `tests/` (`git ls-tree -r 97b50c5`); líneas
  normalizadas de ≥60 caracteres de los hallazgos de las actividades de la
  ejecución presentes en `doc/**/*.rst`.
- Incidencias de RUN-1.4.3: cada una contra `git show`, `git cat-file`,
  `git reflog` y los guiones del coordinador en `/tmp/ctx143/`.

## Hallazgos

### AC-01 — Agentes con escritura en autoridades transversales que la coordinación de agentes §5 prohíbe delegar (Alta)

**Evidencia.**

- Regla vigente en `c882fdf` y en `97b50c5`
  (`doc/project-management/agent-coordination.rst:76`): las autoridades
  transversales (matriz de cumplimiento, plan de continuidad, índices
  compartidos, inventario de mecanismos, registro de ejecuciones…) solo las
  edita el responsable de integración; «**Tampoco** se autoriza en un contrato
  que otro agente edite líneas de una autoridad transversal, ni siquiera para
  reapuntar enlaces a un archivo que retira». El párrafo «Filas de disposición
  e índices…» de la misma §5 atribuye el CSV de disposición, su vista y los
  índices de la base de conocimiento al coordinador.
- `git diff --stat b76c634 20d3f14` (`ws/semantic-document-identity`):
  `doc/project-management/compliance-matrix.rst` (1 línea reapuntada),
  `doc/engineering/mechanism-inventory.rst` (4), `doc/knowledge-base/index.rst`
  (2), `doc/engineering/document-disposition.csv` (30 filas) y la vista
  `document-disposition.rst` regenerada en tres commits de la rama
  (`d3ba212`, `14f26c9`, `9571f86`; `git log b76c634..20d3f14 -- <vista> <csv>`).
- `git diff --stat c882fdf de903fc -- doc/project-management/continuity-plan.rst`
  (`ws/domain-and-requirements-independence`): +186 líneas en el plan de
  continuidad.
- `git diff --stat 698bae0 d845155 -- doc/engineering/mechanism-inventory.rst`
  (`ws/architecture-revalidation`): +160 líneas en el inventario de mecanismos.
- Las asignaciones lo declaran como «delegación exclusiva»
  (`.agents/workspace/semantic-document-identity/README.md`, fila «Alcance de
  escritura»; `.agents/workspace/architecture-revalidation/assignment.md:16`) o
  como autoridad de destino (`.agents/workspace/domain-and-requirements-independence/README.md`,
  fila «Autoridades de destino»).
- La plantilla de asignación contradice la §5: prevé «delegaciones exclusivas
  de autoridades transversales, si las hay, nombradas una a una»
  (`.agents/context/assignment-template.md`, fila `write_scope`).

**Comprobado:** las ediciones existen en las ramas de agentes y la regla que las
prohíbe estaba vigente al lanzarlas y sigue vigente. Las regeneraciones de la
vista en la rama de renombrado son exactamente la conducta que dio origen a
I141-124b. No se perdió contenido: `git show --remerge-diff` de `2d0082b`,
`065758e` y `3d1a272` solo muestra la vista regenerada por la coordinación.

**Causa probable (inferencia):** la coordinación prefirió delegar el renombrado
y las secciones nuevas para no aplicar a mano propuestas extensas, y la
plantilla nueva (`c3dedc7`, integrada en `387782a`) institucionalizó esa
excepción sin conciliarla con la §5.

**Corrección propuesta (coordinación):** o bien registrar las tres excepciones
como incumplimiento de la §5 con su causa, o bien que el Responsable decida
una regla de delegación explícita y se modifique la §5; en ambos casos,
conciliar la plantilla con la §5 (hoy dicen cosas opuestas).

### AC-02 — `write_scope` concurrentes que se contienen por prefijo y conflicto derivado (Media)

**Evidencia.**

- Regla de la plantilla: «Antes de lanzar asignaciones concurrentes, la
  coordinación comprueba que ningún `write_scope` contiene a otro por prefijo
  de ruta» (`.agents/context/assignment-template.md`, «Reglas de uso»).
- `ws/semantic-document-identity` (creada 05:37:45, `git reflog`) declaró
  «`doc/` (documentos, diagramas, referencias)». Concurrentes:
  `ws/thyrox-evaluation` (05:38:06, `write_scope`
  `doc/knowledge-base/research/thyrox-analysis.rst`) y, desde 05:56,
  `ws/methodological-reconciliation` (`development-case.rst`, `grapple.rst`,
  `work-product-model.rst`), `ws/stakeholder-reconciliation` y
  `ws/domain-and-requirements-independence`.
- La rama de renombrado editó `thyrox-analysis.rst`, `development-case.rst`,
  `grapple.rst` y `work-product-model.rst`
  (`git diff --name-only b76c634 20d3f14`).
- `ws/knowledge-recovery` declaró `.agents/workspace/**` salvo
  `thyrox-evaluation/` (`recovery-inventory/findings/knowledge-recovery.md:6`),
  que contiene por prefijo `.agents/workspace/agent-roles-and-skills/**` y las
  carpetas de las demás actividades de la primera ola.
- Efecto comprobado: `git show --remerge-diff --format= 7368367 --
  doc/analysis/system-context.rst` muestra el conflicto entre la ruta nueva
  `architecture/current-architecture` y la antigua `architecture/01-architecture`
  que la rama de interesados seguía usando; es el origen de la incidencia INC2.

**Causa probable (inferencia):** el renombrado transversal se lanzó en paralelo
con actividades que leían y escribían los documentos afectados; la regla de
prefijos se escribió después (`387782a`, 06:47) de la primera ola.

**Corrección propuesta:** registrar el solapamiento en RUN-1.4.3 como causa de
INC2; en adelante, secuenciar los renombrados transversales antes de las demás
actividades o entregar sus cambios en otros documentos como propuesta.

### AC-03 — Contratos de asignación incompletos o no persistidos en siete actividades (Media)

**Evidencia** (campos del §76 / plantilla; «—» = no consta en
`assignment.md`, README, manifiesto ni cabecera de hallazgos):

| Actividad | Registro | Campos que faltan |
|---|---|---|
| `agent-roles-and-skills` | `assignment.md` | ninguno |
| `architecture-revalidation` | `assignment.md` | ninguno |
| `cross-authority-reconciliation` | `assignment.md` | ninguno |
| `stakeholder-reconciliation` | `assignment.md` (campos en español) | dependencies, allowed_operations, reviewer, continuation |
| `methodological-reconciliation` | README, «Asignación» | dependencies, allowed_operations, evidence, reviewer (continuación solo como «Frontera» en hallazgos) |
| `thyrox-evaluation` | README | dependencies, allowed_operations, constraints, acceptance_criteria, evidence, reviewer |
| `semantic-document-identity` | README | objective explícito, dependencies, allowed_operations, constraints, acceptance_criteria, evidence, reviewer, continuation |
| `domain-and-requirements-independence` | README | write_scope explícito (solo «Autoridades de destino» y exclusiones), dependencies, allowed_operations, acceptance_criteria, evidence, reviewer, continuation |
| `knowledge-recovery` (y segunda pasada) | cabecera de `recovery-inventory/findings/*.md` | objective, dependencies, authorities, allowed_operations, constraints, acceptance_criteria, evidence, reviewer, continuation |
| `integration-consistency` | README y manifiesto | scope, dependencies, allowed_operations, write_scope, constraints, acceptance_criteria, reviewer, continuation |

Comprobación: lectura de cada archivo y `grep -w` de los nombres de campo.

**Comprobado:** las tres asignaciones completas son de la segunda ola (creada
la plantilla). La primera ola se lanzó (05:37–05:56) antes de la plantilla
(`387782a`, 06:47), pero el §76 de la instrucción rige desde el inicio. El
texto del encargo de esas actividades no está en el repositorio, de modo que
`acceptance_criteria` y `reviewer` no son recuperables por otra sesión.

**Corrección propuesta:** completar en cada carpeta un `assignment.md` con los
campos que faltan, marcando «reconstruido a posteriori» y la fuente; o
declarar en RUN-1.4.3 que esos campos no son recuperables.

### AC-04 — Persistencia progresiva parcial: periodos largos sin commit y commits en ráfaga al final (Media)

**Evidencia** (`git reflog show ws/<rama>`, hora UTC de creación; `git log
--format='%h %ad'` de la rama):

| Rama | Creada | Primer commit | Sin commit | Patrón |
|---|---|---|---|---|
| `thyrox-evaluation` | 05:38:06 | 05:45:00 | 6 min 54 s | 5 commits repartidos hasta 06:21 |
| `agent-roles-and-skills` | 05:38:07 | 05:42:50 | 4 min 43 s | 9 commits repartidos hasta 06:35 |
| `knowledge-recovery` | 05:37:22 | 06:04:32 | 27 min 10 s | 23 commits entre 06:04:32 y 06:05:17; 4 más hasta 06:44 |
| `semantic-document-identity` | 05:37:45 | 05:53:52 | 16 min 7 s | 7 commits hasta 06:31 |
| `domain-and-requirements-independence` | 05:56:28 | 06:15:19 | 18 min 51 s | 4 commits hasta 06:50 |
| `stakeholder-reconciliation` | 05:56:09 | 06:14:33 | 18 min 24 s | 7 commits hasta 06:51 |
| `methodological-reconciliation` | 05:56:09 | 06:01:24 | 5 min 15 s | 10 commits hasta 06:54 |
| `architecture-revalidation` | 07:00:18 | 07:04:42 | 4 min 24 s | 9 commits hasta 07:32 |
| `cross-authority-reconciliation` | 07:00:48 | 07:19:53 | 19 min 5 s | 21 commits entre 07:19:53 y 07:20:21; 1 a las 07:29 |
| `knowledge-recovery-second-pass` | 07:00:22 | 07:27:36 | 27 min 14 s | 5 commits entre 07:27:36 y 07:28:08; 2 más hasta 07:41 |

**Comprobado:** todas las ramas tienen commits intermedios (ninguna es un único
commit final). En tres ramas (`knowledge-recovery`, `cross-authority-reconciliation`,
`knowledge-recovery-second-pass`) el trabajo se versionó tras 19–27 minutos y
en ráfagas de 21–23 commits en menos de un minuto: si la sesión se hubiera
interrumpido antes, nada habría quedado en Git. La Skill
`findings-preservation` exige «un commit por hito»
(`.agents/skills/findings-preservation/SKILL.md`, «Evidencia»).

**Inferencia:** las ráfagas indican commits preparados al final y partidos por
responsabilidad, no persistencia por hito durante el trabajo; no puede
descartarse que hubiera archivos escritos y no versionados en los *worktrees*
(no verificable desde Git).

**Observación fuera de la configuración auditada:** `ws/continuity-and-metrics`
fue creada a las 07:41:10 y a las 08:08 seguía sin ningún commit
(`git reflog show ws/continuity-and-metrics`).

**Corrección propuesta:** que la coordinación compruebe en cada entrega el
intervalo creación→primer commit y exija un commit de apertura con la
asignación y la frontera inicial (como hicieron `agent-roles-and-skills` y
`architecture-revalidation`).

### AC-05 — Reescritura de historia en la línea de integración, una de ellas no declarada (Media)

**Evidencia** (`git reflog show process/agent-development-reconciliation`):

- `614e13c` (05:34:12) → `b76c634` (05:35:51) «commit (amend)»;
  `git diff --stat 614e13c b76c634`: solo
  `doc/engineering/document-disposition.rst` (vista regenerada). El commit
  original dejaba la vista desactualizada y la enmienda lo ocultó. No figura en
  las incidencias de RUN-1.4.3.
- `e3d9b90` (06:53:45) → `7368367` (06:57:02) «commit (amend)»: declarada como
  INC2.
- Regla: «Prohibido: … reescribir historia» (`.agents/context/common.md:75-76`;
  ya en `b76c634`, línea 65). La regla no exceptúa commits no publicados.

**Comprobado:** ambos objetos originales existen solo como objetos inalcanzables
(`git cat-file -t` = `commit`; ninguna rama los contiene), expuestos a
`git gc`.

**Corrección propuesta:** registrar la enmienda de `614e13c` como incidencia;
preservar la evidencia de ambos objetos (diferencia y contenido relevante) en
`.agents/workspace/integration-consistency/` antes de que se poden; decidir si
la regla admite enmiendas locales no publicadas y escribirlo.

### AC-06 — RUN-1.4.3, INC2: la explicación atribuye a `check_links` una limitación que no tiene (Media)

**Evidencia.**

- RUN-1.4.3, «Incidencias»
  (`doc/project-management/execution-register.rst`, entrada RUN-1.4.3): «rutas
  antiguas de arquitectura de ramas paralelas, que ``check_links`` no detecta
  en ``:doc:``». Igual en `/tmp/ctx143/incidents.txt` («not caught by
  check_links (only sphinx -W catches :doc: targets)»).
- Prueba discriminante del auditor: *worktree* desprendido de `7368367` con
  las líneas de `e3d9b90` que tenían rutas antiguas aplicadas sin commit
  (`git diff 7368367 e3d9b90 -- doc/analysis/processes.rst
  doc/project-management/agent-coordination.rst | git apply`): `check_links`
  termina con código 1 y nombra las cuatro rutas
  (`missing document /architecture/02-flows-persistence-and-operations`, tres
  veces `/architecture/00-vocabulary`).
- Sobre `e3d9b90` tal cual: `check_links` código 2 (rechaza
  `system-context.rst:8` por los marcadores de conflicto) y
  `document_disposition --check-output` termina con excepción
  (`InterpretationError`). El instrumento `check_integration_line.sh` habría
  marcado ese commit como FAIL.

**Comprobado:** el defecto de INC2 sí era detectable por los verificadores
existentes; la causa comprobable es la que el mismo registro da en segundo
lugar (el bucle siguió tras el conflicto y `finish.sh` no se detenía ante un
fallo). La explicación sobre `check_links` es incorrecta y podría llevar a
introducir un control redundante.

**Corrección propuesta:** corregir el texto de INC2 en RUN-1.4.3 con esta
prueba como evidencia.

### AC-07 — Manifiestos con estado de integración desactualizado en cuatro actividades integradas (Media)

**Evidencia.**

- `git merge-base --is-ancestor ws/<rama> 97b50c5` = 0 para
  `agent-roles-and-skills`, `stakeholder-reconciliation`,
  `architecture-revalidation` y `cross-authority-reconciliation`.
- En `97b50c5` sus `manifest.json` dicen `"integration": {"state":
  "PENDING_INTEGRATION", "commit": null}` y `"disposition": "PENDING_INTEGRATION"`;
  el índice `.agents/workspace/README.md` repite `PENDING_INTEGRATION` en sus
  filas. `adff5b0` («Complete the workspace manifests and index») editó esos
  cuatro manifiestos sin actualizar el estado.
- El campo `integration` tiene dos formas distintas (cadena en
  `thyrox-evaluation`, `semantic-document-identity`,
  `domain-and-requirements-independence`, `methodological-reconciliation`,
  `recovery-inventory`; objeto en los otros cuatro).
- Skill `consistent-integration`, paso 7: actualizar `integration.state` e
  `integration.commit` al integrar.

**Efecto:** una sesión que reanude desde el workspace (§85) leería como
pendientes cuatro actividades ya integradas.

**Corrección propuesta:** fijar `state` = `INTEGRATED` y `commit` = la fusión
(`387782a`, `7368367`, `3d1a272`, `37adc62`), corregir el índice y unificar la
forma del campo.

### AC-08 — Regeneraciones de la vista de disposición sin cambio de disposición (Baja)

**Evidencia** (`git diff --name-only <c>^1 <c>` por commit *first-parent* de
`5d15513..97b50c5`):

- La vista `doc/engineering/document-disposition.rst` cambia en 13 de los 16
  commits de la línea; el CSV solo en 2 (`2d0082b`, `698bae0`) y solo
  `698bae0` añade un documento RST. `8a9befc` cambia solo archivos de
  `.agents/workspace/integration-consistency/` y la vista.
- En el total del rango la vista cambia en 16 commits (`git log
  5d15513..97b50c5 -- <vista>`): los 13 de la coordinación y 3 de
  `ws/semantic-document-identity` (AC-01). En la 1.4.2 cambió en 6
  (`3a96c90..5d15513`).
- Causa documentada: la vista cuenta también referencias desde Markdown de
  `.agents/` (`.agents/workspace/integration-consistency/README.md`,
  «Limitaciones»).

**Comprobado:** la responsabilidad de regenerar está concentrada en la
coordinación (salvo AC-01) y cada punto de integración regenera una vez; pero
11 de las 13 regeneraciones no responden a un cambio de disposición, sino al
acoplamiento de la vista con el workspace operativo. Esto obliga a regenerar
una autoridad compartida por cambios que no la afectan (§90, «regenerar
únicamente las vistas afectadas») y hace que toda punta de rama de agente que
añada una referencia quede con la vista desactualizada (lo declara
`domain-and-requirements-independence/README.md`, «Verificación»).

**Corrección propuesta:** propuesta al responsable de ingeniería: evaluar si las
columnas de referencias de la vista deben excluir `.agents/`; mientras tanto,
no contar estas regeneraciones como reincidencia de I141-124b, sino
registrarlas aparte.

### AC-09 — I141-124b: dos configuraciones integradas de la 1.4.3 no pasan `check_links`; la medida no es eficaz todavía (Alta)

**Evidencia.**

- Ejecución del auditor de
  `.agents/workspace/integration-consistency/scripts/check_integration_line.sh`
  (SHA-256 `927e5543bc53…`, igual al del manifiesto) con
  `PYTHON=/tmp/ehangor/.venv/bin/python` sobre `5d15513..97b50c5`; resultado
  por commit en la sección «Resultado de la línea de integración» (abajo).
  `2d0082b` (fusión de `ws/semantic-document-identity`) y `065758e` (fusión de
  `ws/domain-and-requirements-independence`) dan `links` = FAIL.
- Reproducción aislada en *worktrees* desprendidos: `check_links` sobre
  `2d0082b` y sobre `065758e` termina con código 1: «links: 3 broken»,
  `doc/project-management/agent-coordination.rst: missing document
  /architecture/00-vocabulary` (tres veces).
- Origen: `git log -S'/architecture/00-vocabulary' b76c634..07655c1 --
  doc/project-management/agent-coordination.rst` = `eac9fc9`
  (`ws/agent-roles-and-skills`); en `387782a` el destino aún existía; la fusión
  del renombrado (`2d0082b`) lo retiró sin reapuntar las referencias que otra
  rama paralela había añadido (AC-02). Se corrigió dentro de la enmienda de
  `7368367` (`git diff e3d9b90 7368367 --name-only` incluye
  `agent-coordination.rst`).
- RUN-1.4.3, «Coordinación», afirma que cada fusión se comprobó «con enlaces,
  navegación, cumplimiento y ``sphinx-build -W`` antes del commit». Es falso
  para `2d0082b` y `065758e`. `/tmp/ctx143/incidents.txt` reconoce que
  `finish.sh` «did not stop on checker failures» hasta su corrección (archivo
  con hora 06:54; ambas fusiones son de 06:52 y 06:53).
- Las incidencias de RUN-1.4.3 no mencionan estas dos configuraciones.

**Comprobado:** la medida preventiva (fusión preparada con filas, índices y
vista en el mismo commit) funcionó para la disposición y la navegación en
todos los commits examinados, pero no evitó configuraciones integradas con
referencias rotas: es la causa del §88 («sus referencias») y el criterio del
§91 («las configuraciones que se presentan como integradas satisfacen los
contratos») no se cumple en la línea de la 1.4.3. No es un commit provisional:
son fusiones de la rama de integración.

**Corrección propuesta:** registrar la reincidencia en I141-124b (sin cerrarlo)
y en RUN-1.4.3 con los dos SHA; corregir la afirmación de verificación previa
para las fusiones anteriores a la corrección de `finish.sh`; mantener
I141-124b abierto hasta que una línea completa pase.

### AC-10 — La evidencia de `integration-consistency` es discriminante pero insuficiente y autoevaluada (Media)

**Evidencia.**

- Sonda sintética: reproducida por el auditor sobre los objetos `9c56e93`
  (toctree 1, links 0, disposition 1) y `6790fb2` (0, 0, 0); coincide con
  `results/synthetic-probe.tsv`. Discrimina, pero solo un tipo de defecto
  (documento nuevo sin fila ni índice). No prueba referencias rotas por
  renombrado, que es justo lo que ocurrió en AC-09, ni autoridades.
- Los dos commits de la sonda son objetos inalcanzables (`git branch -a
  --contains` vacío) a los que el manifiesto no se refiere; se perderán con
  `git gc`; la sonda no es reproducible desde el repositorio salvo
  reconstruyéndola.
- El instrumento no ejecuta Sphinx ni `check_compliance`
  (`scripts/check_integration_line.sh`; README «Limitaciones»): un PASS del
  instrumento no equivale al gate `docs` que exige el §91.
- `results/integration-line-<rango>.tsv` de la 1.4.3 no existe en `97b50c5`
  («Se añade al cerrar»); `manifest.json` dice `"integration": "pending
  closing run"`.
- Poblaciones del §87: el README compara 17 de 26 (criterio del instrumento,
  `3a96c90..5d15513`; contados por el auditor en el TSV: 17 FAIL y
  `git rev-list --first-parent --count 3a96c90..5d15513` = 26) con 13 de 20
  (gate `docs`, `3a96c90..a250e61`; `git rev-list --first-parent --count` = 20)
  y dice que criterio y rango difieren, pero no reconcilia las cifras de
  regeneraciones del §87: «25 anteriores» frente a 22 commits que cambian la
  vista en `37c76d4..a9ff759` (`git log -- <vista> | wc -l`, la cifra de la
  matriz, I141-124b) y «6 posteriores» = 6 en `3a96c90..5d15513`.
- Autoría: `manifest.json` (`"role": "coordinator"`, `"created_by":
  "coordinator"`) y RUN-1.4.3 («Actividad propia del coordinador»): quien
  integra es quien cualifica la eficacia de su propia integración, y la
  actividad se escribió directamente en la línea de integración (`8a9befc`),
  sin rama.

**Corrección propuesta:** ampliar la sonda con un caso de referencia rota por
renombrado y con una regeneración por agente; versionar la sonda como guion que
la reconstruya; añadir el TSV de la línea de la 1.4.3 (puede usarse el de esta
auditoría); reconciliar 25 frente a 22 o explicar la población de la
instrucción; dejar la cualificación final a la revisión independiente.

### AC-11 — El control preventivo de INC2 y los guiones de integración solo existen fuera del repositorio (Media)

**Evidencia.**

- `/tmp/ctx143/merge.sh` y `/tmp/ctx143/finish.sh` (no versionados;
  `git ls-files | grep -c finish.sh` = 0) contienen la integración real:
  `merge --no-ff --no-commit`, rechazo de conflictos y marcadores,
  `check_compliance --write`, regeneración de la vista, `check_links`,
  `check_toctree`, `sphinx-build -E -W` y `git add -u`.
- La Skill `consistent-integration` no incluye rechazar marcadores de
  conflicto ni detenerse en el primer fallo de verificación
  (`.agents/skills/consistent-integration/SKILL.md`, «Procedimiento»).
- `/tmp/ctx143/incidents.txt` es la única fuente de las causas de INC1–INC3
  más allá del resumen de RUN-1.4.3.

**Efecto:** una sesión que retome la coordinación (§85) no recupera el control
que corrigió INC2 ni la corrección de INC1 (`git add -u` en lugar de `-A`).

**Corrección propuesta:** versionar los guiones en
`.agents/workspace/integration-consistency/scripts/` o incorporar sus pasos a la
Skill.

### AC-12 — Rol `ai-ml` sin la prohibición del §71 (Baja)

**Evidencia.** `.agents/roles/security.md:48-49` y `.agents/roles/multimedia.md:45`
recogen «no introducir mecanismos técnicos por su especialización (§71)»;
`.agents/roles/ai-ml.md`, §8 (líneas 46–53), no la recoge (`grep -n -i
'especializaci\|automáticamente' .agents/roles/ai-ml.md` sin resultados).
«No selecciona modelo ni runtime» cubre solo una parte.

**Corrección propuesta:** añadir la prohibición al §8 de `ai-ml.md`.

### AC-13 — Independencia no verificable desde Git (Baja)

**Evidencia.** Los 122 commits de `5d15513..97b50c5` tienen el mismo autor y
el mismo *committer* (`git log --format='%an <%ae>|%cn <%ce>' | sort | uniq
-c`), como exige `common.md`. Ninguna marca en Git distingue al coordinador de
los agentes ni a un agente de otro; la independencia solo consta por
declaración (README, asignaciones, RUN-1.4.3). Las ramas y los *worktrees*
(`/tmp/w143-<actividad>`) son la única separación comprobable.

**Comprobado:** en `97b50c5` no hay ninguna auditoría independiente de trabajo
de la 1.4.3; las actividades con QA «como rol compatible en la misma sesión»
(`architecture-revalidation/assignment.md:9`, `methodological-reconciliation/README.md:5`)
no presentan su comprobación como auditoría independiente.

**Corrección propuesta:** registrar en cada hallazgo de auditoría la
procedencia (Agent Identity como procedencia, lo que la plantilla ya permite)
y la rama, para que la independencia sea comprobable por rama y *worktree*.

## Resultado de la línea de integración (`5d15513..97b50c5`)

`check_integration_line.sh` del repositorio (SHA-256 `927e5543…`), intérprete
`/tmp/ehangor/.venv/bin/python`, ejecutado en dos tramos porque el primero
agotó el tiempo del entorno tras `3d1a272` (`5d15513..3d1a272` y
`3d1a272..97b50c5`); árbol de cada commit en un *worktree* desprendido bajo
`/tmp/w143-audit-coordination-tmp/`. No ejecuta Sphinx ni `check_compliance`.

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

Resultado: 14 de 16 pasan; 2 fallan (AC-09). Frente a la 1.4.2 (17 de 26 con
el mismo criterio, TSV de la actividad, no reejecutado), mejora clara, pero la
línea no pasa completa. Commits fuera de la línea examinados con los mismos
tres verificadores: `614e13c` (enmendado en `b76c634`): disposition FAIL;
`e3d9b90` (enmendado en `7368367`): links código 2 y disposition con
excepción; sonda `9c56e93`: toctree y disposition FAIL; sonda `6790fb2`: PASS.

## Incidencias de RUN-1.4.3 contrastadas con Git

| Incidencia declarada | Comprobación | Resultado |
|---|---|---|
| INC1: `git add -A` metió en `b59875f` el verificador de `integration-consistency` | `git diff --stat c882fdf b59875f` y `git show --remerge-diff --stat b59875f`: incluye `scripts/check_integration_line.sh` (+27); `8a9befc` lo modifica (2 líneas) y añade README, manifiesto y resultados | Confirmada |
| INC2: fusión con marcadores en `system-context.rst`, enmendada en `7368367` | `git cat-file -t e3d9b90` = commit; `git grep -l '^<<<<<<< ' e3d9b90 -- doc` = `doc/analysis/system-context.rst`; reflog: «commit (amend)» a las 06:57:02; ninguna rama contiene `e3d9b90` | Confirmada; la explicación sobre `check_links` es incorrecta (AC-06); la enmienda es reescritura de historia (AC-05) |
| INC3: sonda con `core.hooksPath=/dev/null`, repetida con hooks | Los objetos de la sonda válida (`9c56e93`, `6790fb2`) existen y sus mensajes cumplen la forma del hook; el intento descartado no es identificable en Git | No verificable |
| `knowledge-recovery` dejó archivos del inventario de referencias en `709f605` | `git show --name-only 709f605`: 12 archivos de `reference-inventory/` en un commit con asunto «Preserve the independent audit reports»; ningún otro commit de la rama los añade | Confirmada |
| `cross-authority-reconciliation` incluyó `thyrox-analysis.rst` en `75fad01` sin nombrarlo | `git show --name-only 75fad01`: `thyrox-analysis.rst` y `governance.rst`; asunto solo sobre gobierno. El archivo está en su `write_scope` | Confirmada |
| `knowledge-recovery-second-pass` reescribió la sangría de siete manifiestos y la restauró en `8a1a921` | `git show --stat 8a1a921`: 7 manifiestos, 3586 inserciones y 3586 supresiones | Confirmada |
| «Contexto común creado antes de que ningún agente ramificara» | `b76c634` a las 05:35:51 (reflog de la rama de trabajo); primera rama `ws/knowledge-recovery` a las 05:37:22 | Confirmada |
| «Cada rama se integró con `--no-ff --no-commit`, filas, índices y vista en el mismo commit, comprobado con enlaces, navegación, cumplimiento y Sphinx antes del commit» | Las 10 fusiones tienen dos padres; `--remerge-diff` muestra en la propia fusión la vista (las 10), el CSV y el índice de ADR (`698bae0`), `pyproject.toml` (`351a05d`, declarado en el mensaje) y las resoluciones de `7368367`. `--no-commit` no es observable en Git | Forma confirmada; verificación previa falsa para `2d0082b` y `065758e` (AC-09) |
| No declaradas | Enmienda `614e13c` → `b76c634` (AC-05); escritura de agentes en autoridades transversales (AC-01); referencias rotas en dos fusiones (AC-09) | Omitidas en RUN-1.4.3 |

## Comprobaciones que pasaron

- **Contratos de roles (§60).** Los 14 archivos de `.agents/roles/` tienen los
  15 apartados del §60 en orden (encabezados `## 1. Identidad` a `## 15.
  Límites de autoridad`, `grep -n '^#'`). Ninguno se define como «eres un
  experto» (`grep -i 'eres un experto'` vacío). Las prohibiciones del §62–§71
  constan con cita: `business-analysis.md:51`, `domain-analysis.md:48`,
  `requirements.md:47`, `ui-ux.md:48-49`, `architecture.md:46`, `devops.md:47`,
  `research.md:54`, `knowledge-management.md:50`, `security.md:48-49`,
  `multimedia.md:45`; `core-engineering.md` §1 separa Core, Backend y Server
  (§66); `coordinator.md` §3 recoge las once responsabilidades del §61 y §8
  la reserva de decisiones; `qa.md` §8 la independencia (§68). Excepción:
  AC-12.
- **Fusiones `--no-ff`.** Los 10 commits de fusión de la línea tienen dos
  padres (`git log --first-parent --format='%h %p'`) y cada segundo padre es la
  punta de su rama `ws/*`; ningún commit de rama de agente está en la línea
  *first-parent*.
- **Documento nuevo integrado con fila e índice en la misma fusión.** El único
  RST nuevo de la línea (ADR-0041) entra en `698bae0` junto con su fila del CSV,
  su entrada en `doc/architecture/decisions/index.rst` y la vista
  (`git show --remerge-diff --stat 698bae0`).
- **Escritura dentro del `write_scope` declarado** en `thyrox-evaluation`,
  `agent-roles-and-skills`, `stakeholder-reconciliation`,
  `methodological-reconciliation`, `cross-authority-reconciliation`,
  `knowledge-recovery` y su segunda pasada (`git diff --name-only
  <base> <punta>` frente a la asignación). Las excepciones a la regla de la §5
  están en AC-01.
- **Regeneración delimitada.** Ninguna rama de agente salvo
  `ws/semantic-document-identity` toca la vista o el CSV (`git log
  <base>..<punta> -- <vista> <csv>` vacío en las otras nueve).
- **Duplicación (§26).** Ningún blob de `.agents/workspace/` en `97b50c5`
  aparece en dos actividades distintas (725 blobs; los duplicados están dentro
  de una misma actividad preservada) ni coincide con un blob de `doc/`,
  `tools/` o `tests/`. Las líneas de ≥60 caracteres de los hallazgos de las
  actividades de la ejecución presentes literalmente en `doc/` son 0 salvo en
  archivos de propuestas ya aplicadas (máximo 8 en
  `methodological-reconciliation/findings/proposals.md`).
- **Recuperación (§85).** La segunda pasada de recuperación reanudó la primera
  desde lo persistido: `inventory.tsv` tenía 84 filas `DEFERRED` en `5ef1741` y
  0 en `216553d` (recuento de la columna `disposition`). Ocho de las diez
  carpetas de actividad de la ejecución tienen sección «Frontera» (siete) o
  «Recuperación» (`thyrox-evaluation`) en sus hallazgos, README o asignación
  (`grep -rl -i frontera`); no la tienen `semantic-document-identity` ni
  `integration-consistency`.
- **Ejecución no bloqueante (§83), en lo observable.** La tercera ola se creó
  a las 07:41:10 desde `37adc62` mientras `ws/knowledge-recovery-second-pass`
  seguía abierta (integrada a las 07:45:17); las dependencias de la segunda ola
  constan en sus asignaciones (`dependencies`) y son reales (renombrado,
  ADR-0041, primera pasada); las fusiones de la primera ola siguieron el orden
  de terminación de las ramas.
- **Sonda sintética reproducida** (AC-10).

## Limitaciones

- La línea se comprobó con el instrumento de la actividad (sin Sphinx ni
  `check_compliance`); no se ejecutaron los siete gates por commit. El TSV de
  la 1.4.2 se recontó, no se reejecutó.
- Lo que no deja rastro en Git no es verificable: archivos sin commit en los
  *worktrees* de los agentes, el texto de los encargos de la primera ola, el
  uso de `--no-commit`, la actividad del coordinador entre fusiones (05:40–06:32
  y 07:06–07:38 sin commits en la línea) y el intento descartado de INC3.
- `/tmp/ctx143/` se leyó como fuente del coordinador, no como prueba.
- Observación remitida a la auditoría de preservación: el README de
  `recovery-inventory` dice «1191 tras la segunda» filas; `inventory.tsv` en
  `216553d` y en `97b50c5` tiene 1190 filas de datos (1191 líneas con la
  cabecera).
- Observación fuera de la configuración: en el momento de esta auditoría otra
  auditoría ejecutaba el mismo instrumento sobre la misma línea (*worktree*
  `/tmp/w143-audit-technical-tmp/…/tree` en `387782a`, `git worktree list`);
  posible duplicación de coste entre auditorías (inferencia).

## Frontera

- Hecho: todos los puntos del §199 examinados; hallazgos AC-01 a AC-13;
  línea de integración completa (16 commits) y cinco commits fuera de la línea.
- Pendiente para la coordinación (§200): disposición de cada AC; añadir el TSV
  de la línea de la 1.4.3 a `integration-consistency`; corregir RUN-1.4.3
  (AC-05, AC-06, AC-09) e I141-124b (AC-09). El registro de ramas
  (`doc/project-management/repository-branches.rst`) aún no nombra las ramas
  `ws/*` de la 1.4.3 (`grep` = 0); se espera al cierre.
- Reanudación: los resultados en bruto estuvieron en
  `/tmp/w143-audit-coordination-tmp/` (borrado al terminar); se reproducen con
  las órdenes de «Método».
