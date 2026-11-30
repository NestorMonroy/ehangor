# Hallazgos — obligations-reconciliation

## Hito 0 — contexto

- Leídos: `.agents/README.md`, `common.md`, roles `requirements` y `qa`,
  `assignment-template.md`, skills `findings-preservation` y `handoff`.
- Matriz sobre `37adc62`: `check_compliance` OK, 1086 obligaciones (I100 a
  I142); población declarada hasta la 1.4.2 (192 apartados).
- Método de la 1.4.2 (`../compliance-reconciliation/findings/obligations-agent-differential-run.md`):
  una fila por apartado con obligación; precisiones de otro apartado =
  «Reiterada con cambio de alcance»; criterios de aceptación = «Sin obligación
  propia: criterio que reitera obligaciones»; contexto = «Sin obligación
  propia: contexto»; sufijos a/b para lo comprobable, lo que no deja rastro y
  lo dependiente del cierre.
- Instrucción 1.4.3: 232 encabezados `## N.` (§1 a §232), 4512 líneas.

## Hito 1 — instrucción y evidencia integrada (sobre `37adc62`)

Comprobado (Ejecutado salvo indicación):

- Instrucción 1.4.3 leída completa (§1–§232, 4512 líneas).
- §11: `git rev-list --count 3a96c90..5d15513` = 71 (16 fusiones);
  `git diff --name-only 3a96c90 5d15513` = 35 archivos, 0 eliminados, 0 fuera
  de `doc/`; candidata `81ce94b`: 70 commits, 33 archivos. Coincide con
  RUN-1.4.2 del registro de ejecuciones.
- §13: estados I142 en `37adc62`: 93 `SATISFIED`, 11 `NOT_VERIFIED`, 0
  `PENDING` (la instrucción declara 91/7/6: la diferencia es `c882fdf`,
  que asentó la publicación de `5d15513`: I142-172c e I142-173 →
  `SATISFIED`; las de respuesta de cierre → `NOT_VERIFIED`). I141-07 e
  I141-46 `PARTIAL`; I141-124b `NONCOMPLIANT` (abierto).
- Producto: `git diff --name-status 5d15513 37adc62 -- ehangor scripts uv.lock .gitmodules .githooks doc/conf.py`
  vacío; ningún archivo eliminado; `pyproject.toml` solo añade
  `.agents/workspace` a `extend-exclude` de ruff; `tests/` y `tools/`: 5
  archivos, rutas renombradas.
- `.claude/` y `workbench/`: ningún archivo versionado; `.agents/` (fuera de
  `workspace/`) no nombra proveedores (`git grep -i`).
- §16: los 12 nombres de artefactos están versionados en
  `.agents/workspace/{asr-cpu-comparison,model2vec-batch-order,multilingual-muxing,transcript-full-text-search}/`.
- §91: `integration-consistency/results/integration-line-3a96c90-5d15513.tsv`:
  26 commits *first-parent*, 17 con algún FAIL; `synthetic-probe.tsv`:
  `9c56e93` (incompleto) FAIL en toctree y disposición, `6790fb2`
  (completo) PASS.
- Doc: sin archivos con prefijo ordinal `NN-` en `doc/`; 13 `.puml` y 13
  `.svg` en `doc/architecture/diagrams/`; 41 ADR; ADR-0041 ajusta la
  decisión 1 de ADR-0022.

### Incidencia I-1 (verificador de lo conservado)

`python3 -I .agents/workspace/recovery-inventory/scripts/verify_preserved.py`
sobre `37adc62` termina con traza (`KeyError: 'sha256'`, código 1):
`architecture-revalidation` y `cross-authority-reconciliation` tienen
artefactos sin `sha256` e `integration-consistency` usa `artifacts` como
objeto. Además el guion resuelve `path` solo relativo a la carpeta y la
coordinación de agentes, §19.5, admite rutas relativas al repositorio:
los 27 artefactos de `agent-roles-and-skills` dan «no existe». Ejecutado
el mismo `check_artifact` solo sobre artefactos con `sha256` (guion fuera
del repositorio, `/tmp/w143-oblig-scripts/vp_subset.py`): 169
comprobados, 15 omitidos, 27 problemas, todos de rutas relativas al
repositorio; los 142 de las actividades recuperadas coinciden.
Disposición: no corregido (fuera del `write_scope`); propuesta P-2.

## Hito 2 — comprobaciones complementarias y línea de integración de la 1.4.3

Comprobado (Ejecutado):

- Manifiestos (coordinación de agentes, §19.5, campos obligatorios): sin
  `manifest.json` `thyrox-evaluation`, `semantic-document-identity`,
  `domain-and-requirements-independence` y `methodological-reconciliation`;
  sin `reproduction` ni `limitations` `recovery-inventory` y
  `stakeholder-reconciliation`.
- Los 14 contratos de `.agents/roles/` tienen 15 secciones numeradas; los 9
  `SKILL.md`, las seis secciones exigidas.
- Commits sin fusión por carpeta de actividad en `5d15513..37adc62`:
  stakeholder 6; thyrox, agent-roles, domain, architecture 4;
  methodological 3; recovery-inventory, semantic, cross-authority 2;
  integration-consistency 1.
- Vista de disposición en `5d15513..37adc62`: 14 commits (9 fusiones,
  `b76c634`, `8a9befc`, y `d3ba212`, `14f26c9`, `9571f86` de
  `ws/semantic-document-identity`, con delegación exclusiva). CSV: `d3ba212`,
  `14f26c9`, `698bae0`.
- ADR-0041 entra en `698bae0` con fila de CSV y entrada de índice que la
  rama no tocó (`git log 7368367..3600196` vacío sobre esos archivos).
- I141-124b: fila del §4 y registro del §5.3 idénticos en `5d15513` y
  `37adc62` (md5 de los bloques).
- Poblaciones de §87: 25 commits cambian la vista en `37c76d4..3a96c90` (22
  hasta `a9ff759`); 6 en `3a96c90..5d15513`; 20 *first-parent* en
  `3a96c90..a250e61`.
- Autoría: los 112 commits de `5d15513..37adc62` tienen autor «Nestor
  Monroy» y *committer* «jcg-admin».

### Hallazgo H-1 (incumplimiento de §88 en la línea de la 1.4.3)

`scripts/check_integration_line.sh` de `integration-consistency`, copiado
fuera del repositorio y ejecutado sobre un clon local compartido
(`/tmp/w143-oblig-line`, para no tocar los metadatos de `/tmp/ehangor`),
rango `5d15513..37adc62`: `2d0082b` (fusión de
`ws/semantic-document-identity`) y `065758e` (fusión de
`ws/domain-and-requirements-independence`) fallan `check_links`. Causa,
comprobada sobre extracciones `git archive` de ambos commits: tres
`:doc:` de `doc/project-management/agent-coordination.rst` (integrado en
`387782a`) apuntan a `/architecture/00-vocabulary`, renombrado por la rama
integrada en `2d0082b`. Los corrige la fusión `7368367`
(`git diff 065758e 7368367 -- doc/project-management/agent-coordination.rst`),
cuyo mensaje no lo menciona. Inferencia: el paso 5 de
`consistent-integration` (verificar el árbol integrado antes del commit)
no se ejecutó sobre `2d0082b` o su fallo no impidió el commit; los
registros no permiten distinguirlo.

Disposición: I143-88 `NONCOMPLIANT`, registro «Abierto» en el §5.3 de la
matriz; I143-89 e I143-91 lo citan. La decisión final corresponde a la
coordinación.

## Hito 3 — filas I143 en la matriz (`e295697`)

- Generador fuera del repositorio (`/tmp/w143-oblig-scripts/rows143.py` y
  `apply143.py`, no conservados: su contenido es el de la matriz, como en
  la 1.4.2). Comprueba que cada apartado de 1 a 232 tiene fila o
  correspondencia y ninguno ambas.
- 232 apartados: 129 con fila (4 subdivididos: §6, §13, §14, §211), 15 sin
  obligación propia (4 de contexto: §1, §2, §3, §7; 11 criterios: §215 a
  §224 y §232), 88 reiterados con cambio de alcance; 133 obligaciones.
  Acumulado: 1550 apartados, 1219 obligaciones (57 subdivididos).
- Estados I143: 87 `SATISFIED`, 18 `PARTIAL`, 19 `PENDING`, 8
  `NOT_VERIFIED`, 1 `NONCOMPLIANT` (I143-88, registro «Abierto» en el
  §5.3).
- I141-124b sin cambios (fila y registro); I143-91 `PARTIAL` con la
  evidencia de `integration-consistency` y la ejecución parcial de la línea
  de la 1.4.3 (`findings/integration-line-5d15513-37adc62.tsv`).
- Además: población 1.4.3 = 232 en `compliance-population`; fila 1.4.3 y
  total del recuento del §5.1 y su lectura; `:Estado:`; fila de historia
  del §6; procedencia de AC-02 (1.4.3, §79) y AC-04 (1.4.3, §44); vistas
  generadas con `check_compliance --write`.
- `uv run python -m tools.governance.check_compliance`: OK, 1219
  obligaciones (Ejecutado sobre el árbol del commit).

### Verificación previa (sobre `b5bf6d3`, antes de tocar la matriz)

`run_checks` con árbol limpio: format, lint, types, architecture y
requirements PASSED; docs FAILED solo por «view out of date» de la vista de
disposición (los Markdown de esta carpeta citan rutas de `doc/`). Con la
vista regenerada solo en el árbol de trabajo: siete gates PASSED, 1142
pruebas satisfactorias y 16 deseleccionadas (792 s de pruebas, con otros
frentes ejecutando pruebas en la misma VM); vista restaurada con
`git checkout`.

## Frontera

- Hecho: obligaciones I143 registradas en la matriz con evidencia
  comprobada sobre `37adc62`; propuestas P-1 a P-7 en `proposals.md`;
  guion `scripts/check_preserved_subset.py` (ruff limpio sobre su ruta).
- Pendiente (de otras actividades o de la coordinación): las filas
  `PENDING` y `PARTIAL` con «Pendiente de la instrucción actual» dependen
  de la segunda pasada de preservación, continuidad y métricas,
  auditorías, configuración limpia, cierre y publicación; I143-91 y la
  resolución de I141-124b las decide la coordinación; I143-88 queda
  «Abierto» hasta aplicar y comprobar la acción preventiva.
- Restricciones vigentes: no editar CSV, vista de disposición ni índices;
  la vista queda desactualizada por esta rama y la regenera la
  coordinación.
- Cómo continuar: leer `assignment.md`, esta frontera y `proposals.md`;
  `git log process/agent-development-reconciliation..ws/obligations-reconciliation`.
  Para actualizar filas, editar la matriz y ejecutar
  `uv run python -m tools.governance.check_compliance --write`.

## Verificación final (sobre `a2f8b5b`, árbol limpio)

- Sin regenerar la vista: `check_links` 0 rotos; `check_requirements_model`
  OK; `check_compliance` OK (1219); `document_disposition --check-output`:
  309 filas, 0 problemas y «view out of date» (esperado).
- Con la vista regenerada solo en el árbol de trabajo: `run_checks` código
  0, siete gates PASSED, 1142 pruebas satisfactorias y 16 deseleccionadas;
  `sphinx-build -E -W -q -b html doc /tmp/w143-oblig-html` código 0. Salida
  de Sphinx borrada y vista restaurada con `git checkout`; `git status`
  limpio.

# Segunda fase (cierre) — rama `ws/obligations-closing` desde `3ccdddd`

Encargo del coordinador: recomprobar sobre `3ccdddd` las filas I143
`PENDING`, `PARTIAL` y `NOT_VERIFIED`; I143-88 sigue `NONCOMPLIANT` con la
medida añadida; I143-91 `PARTIAL` con la sonda de tres defectos; nota de
verificación de la 1.4.3 en I141-124b sin cambiar su estado; delegación
exclusiva de la matriz. Reglas: `/tmp/ctx143/agent-rules.md`.

## Hito 4 — evidencia nueva leída (sobre `3ccdddd`)

- Estado inicial: I143 87 / 18 / 19 / 8 / 1 (`SATISFIED` / `PARTIAL` /
  `PENDING` / `NOT_VERIFIED` / `NONCOMPLIANT`); `check_compliance` OK.
- RUN-1.4.3 (`97b50c5`, `600505e`): «Coordinación» (olas, fusiones, guion
  que se detiene ante fallos desde `7368367`, guiones conservados en
  `integration-consistency/scripts/`) e «Incidencias» INC1 a INC5 (INC2:
  `2d0082b` y `065758e` creadas con `check_links` fallando; enmiendas de
  `e3d9b90` → `7368367` e INC4 `614e13c` → `b76c634`; INC3 hooks omitidos
  en la sonda; INC5 autoridades transversales con más de un responsable).
- Auditorías sobre `97b50c5` (`independent-audit/findings/`): técnica AT-01
  a AT-08; semántica AS-01 a AS-09; coordinación AC-01 a AC-13;
  preservación AP-01 a AP-11. Ninguna auditó la rama de obligaciones ni la
  de continuidad (sus «Alcance»).
- Disposiciones localizadas: AS en `semantic-corrections/findings/corrections.md`
  (8 CORRECTED, AS-02 PARTIALLY_CORRECTED → R-A5); AP en
  `preservation-corrections/findings/dispositions.md` (AP-10 NOT_CORRECTED,
  decisión del Responsable; AP-06 PARTIALLY_CORRECTED); AT-01–03, AT-07,
  AT-08, AC-03 (parcial), AC-07, AC-12 en `workspace-integrity`; AC-01 y
  AC-05 en RUN-1.4.3 (INC5, INC4); AC-06, AC-09 en INC2; AC-10 y AC-11 en
  `integration-consistency` (`f9362da`, `600505e`). **No localizadas**:
  AC-02, AC-04, AC-08 y AC-13.
- Ejecutado: `verify_preserved.py` 45 manifiestos, 730 artefactos, 0
  problemas (27 sin SHA-256 declarados no verificables);
  `check_agent_workspace --git` 45 carpetas, 757 artefactos, 0 problemas.
- Inventario: 1230 filas, 0 `DEFERRED` (620 / 429 / 89 / 88 / 4).
- Continuidad §16.2 a §16.6 (`c11ca41`); prueba desde configuración limpia
  sobre `97b50c5` (`7d44959`) y propuestas P1, P3, P5, P11 aplicadas
  (`5cf87e2`), P2 (`356cb9b`), P4 parcial (`750a173`).

Veredictos propuestos con evidencia de incumplimiento (nuevos): I143-82
(AC-01, AC-02, INC5), I143-202 (INC2 y AC-09: el bucle siguió tras
conflicto y fallos) e I143-211b (AC-05, INC4: dos enmiendas de commits no
publicados, contra `common.md` §4). Los decide la coordinación.

## Hito 5 — filas recomprobadas (`1620a52`)

- Generador fuera del repositorio (`/tmp/w143-oblig-tmp/close143.py`, no
  conservado: su resultado es la matriz). Los identificadores `AC-NN` de la
  auditoría de coordinación coinciden con el patrón de los cambios
  autorizados (`AC-NN`) que valida `compliance_changes`: en el texto nuevo
  se escriben «hallazgo de coordinación n.º N».
- I143: antes 87 / 18 / 19 / 8 / 1; después 105 `SATISFIED`, 13 `PARTIAL`,
  6 `PENDING`, 5 `NOT_VERIFIED`, 4 `NONCOMPLIANT`.
- Pasan a `SATISFIED`: 14a, 15, 29, 84, 85, 86, 191, 194, 196, 197, 198,
  199, 201, 203, 204, 205, 206, 226, 229.
- Nuevos `NONCOMPLIANT` (registro «Abierto»): 82, 202, 211b. I143-88 añade
  su acción preventiva y la reincidencia confirmada por AT-05 y AC-09.
- Siguen o pasan a `PARTIAL`: 12, 19, 76 (antes `SATISFIED`: AC-03), 80,
  81, 89, 90, 91, 165, 193, 200, 207, 227.
- `PENDING` del cierre: 06a, 212, 213, 214, 230, 231.
- `NOT_VERIFIED`: 06b, 14b, 78, 79, 83 (evidencia nueva de las auditorías
  como indicio).
- Evidencia ampliada en filas `SATISFIED` con hallazgos de auditoría y su
  corrección: 16, 52, 56, 60, 87, 96, 140, 141, 144, 152, 163, 173.
- I141-124b: nota de verificación de la 1.4.3 en el §5.3 (columna
  «Verificación»); veredicto y resolución sin cambios.

## Frontera (segunda fase)

- Hecho: matriz reconciliada sobre `3ccdddd`; `check_compliance` OK (1219).
- Pendiente del cierre (coordinación): filas con «se completa en el commit
  de evidencia de cierre» (06a, 89, 90, 91, 193, 207, 212, 213, 214, 227,
  230, 231); disposición de los hallazgos de coordinación n.º 2, 4, 8 y 13
  (filas 80, 81, 200); decisión sobre la regla de enmiendas (211b);
  propuesta R-4 (165); registro de autoridades efectivas (12); disposición
  individual de hallazgos (19); declaración de campos no recuperables (76).
- Cómo continuar: editar la matriz y ejecutar
  `uv run python -m tools.governance.check_compliance --write`.

## Verificación de la segunda fase (sobre `cab8fd6`, árbol limpio)

- `run_checks` sin regenerar la vista: siete gates PASSED (1180 pruebas
  satisfactorias, 16 deseleccionadas); con la vista regenerada solo en el
  árbol: igual. `sphinx-build -E -W -q -b html doc /tmp/w143-oblig-tmp/html`:
  código 0. Salida de Sphinx borrada, vista restaurada, `git status` limpio.
- `check_compliance` OK (1219); `check_agent_workspace --git`: 45 carpetas,
  757 artefactos, 0 problemas.

# Fase final — rama `ws/obligations-final` desde `6e052e0`

Encargo: actualizar 06a, 89, 90, 91, 193, 207, 212, 213, 214, 227, 230 y
231 con los hechos de cierre; la coordinación acepta los veredictos de
I143-82, I143-202 e I143-211b.

## Hito 6 — filas de cierre

- Leído: `/tmp/w143-oblig-facts/closure-1-4-3-checks.json` y
  `closure-1-4-3-clean-clone.json` (ambos `run_checks --record` sobre
  `6e052e0`, árbol limpio, siete gates 0, 1196 / 1180 / 0 / 16); los
  directorios ocultos del clon, los 1488 archivos, `uv sync`,
  `ehangor --version`, hooks y `acquire_ffmpeg` constan solo en el mensaje
  del coordinador (no en el JSON) y la matriz lo dice.
- `integration-consistency/results/integration-line-5d15513-ff35a4a.tsv`:
  30 commits, 27 pasan (Ejecutado: recuento); fallan `2d0082b`, `065758e`
  (enlaces) y `00f213b` (workspace, INC6).
- Vista de disposición en `5d15513..6e052e0`: 28 commits, 25
  *first-parent* y 3 de `ws/semantic-document-identity` (Ejecutado).
- `main` = `origin/main` = `2409ffe`; `develop` = `origin/develop` =
  `5d15513` (Ejecutado).
- I143-91 `PARTIAL` («Diferida deliberadamente»): cumple detectar
  integraciones incompletas y delimitar la regeneración, pero 3 de 30
  configuraciones integradas no cumplieron su contrato y dependieron de una
  corrección posterior (§91, criterios 4 y 5). I143-89, igual.
- Resultado: 112 `SATISFIED`, 9 `PARTIAL`, 3 `PENDING`, 5
  `NOT_VERIFIED`, 4 `NONCOMPLIANT`; `check_compliance` OK (1219).

## Frontera (fase final)

- Pendiente de la coordinación: I143-214, I143-230 e I143-231 se
  verifican al reanudar en la ejecución siguiente. Las filas 12, 19, 76,
  80, 81, 165 y 200 siguen con «Pendiente de la instrucción actual»; si no
  se resuelven antes de publicar, la coordinación debe decidir su clase
  (por ejemplo, diferirlas con fundamento en la frontera, §16.4).
