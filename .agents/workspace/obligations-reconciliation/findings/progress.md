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

## Frontera

- Hecho: contexto y esqueleto de la carpeta.
- Pendiente: lectura de la instrucción por partes, comprobación de evidencia
  en las carpetas de las actividades integradas, filas en la matriz.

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
