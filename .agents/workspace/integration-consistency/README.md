# integration-consistency

**Objetivo:** cualificar con evidencia discriminante la medida preventiva del
incumplimiento I141-124b (regeneraciones repetidas de vistas canónicas y
configuraciones integradas inconsistentes): que una integración incompleta se
detecta, que una integración consistente pasa y que cada commit de la línea de
integración (*first-parent*) de una ejecución satisface los contratos
documentales.

**Autoridad de destino:** `doc/project-management/compliance-matrix.rst`
(I141-124b, obligación de eficacia de la ejecución vigente) y
`doc/project-management/execution-register.rst` (RUN de la ejecución).

**Instrumentos:**

- `scripts/check-integration-line.sh <repo> <rango> [salida.tsv] [registros]`:
  para cada commit *first-parent* del rango crea un *worktree* desprendido y
  ejecuta `check_toctree`, `check_links`, `document_disposition
  --check-output` y, si el commit ya lo tiene, `check_agent_workspace --git`
  (N/A antes). Guarda la salida de cada verificador si se da un directorio de
  registros y limpia al interrumpirse. Sucede a `check_integration_line.sh`,
  conservado tal como se ejecutó (`SUPERSEDED`), que descartaba la salida y no
  comprobaba manifiestos (auditoría técnica AT-06).
- `scripts/run-synthetic-probe.sh <clon-desechable> <base> <python> <salida>`:
  sonda con tres pares defecto/integración completa (documento sin fila ni
  índice; enlace `:doc:` a un documento renombrado; carpeta de workspace sin
  manifiesto). Sustituye a la primera sonda, cuyos commits `9c56e93` y
  `6790fb2` no conserva ninguna referencia (AC-10, propuesta P6 de
  `clean-configuration-recovery`).
- `scripts/merge-prepared.sh` y `scripts/finish-integration.sh`: los guiones
  con que el coordinador integró cada rama (`git merge --no-ff --no-commit`;
  vista regenerada, comprobaciones con parada ante el primer fallo y commit).
  Hasta `065758e` la versión en uso no se detenía ante un fallo; la conservada
  es la corregida tras INC2 (AC-11).

**Resultados:**

| Archivo | Población | Resultado |
|---|---|---|
| `results/synthetic-probe-three-defects.tsv` | 6 commits sintéticos sobre `356cb9b` en un clon desechable con los hooks instalados | Cada commit con defecto falla solo en su columna (toctree y disposición; enlaces; workspace) y cada integración completa pasa las cuatro. Discrimina tres tipos de defecto |
| `results/synthetic-probe.tsv` (`SUPERSEDED`) | 2 commits sintéticos | El incompleto falla; el completo pasa |
| `results/integration-line-3a96c90-5d15513.tsv` | Los 26 commits *first-parent* de la 1.4.2 | 17 fallan al menos una comprobación |
| `results/integration-line-5d15513-ff35a4a.tsv` | Los 30 commits *first-parent* de la 1.4.3 hasta la última fusión antes de la candidata de cierre | 27 pasan y 3 fallan: `2d0082b` y `065758e` (enlaces; fusiones creadas con un guion de cierre que no se detenía ante el fallo, INC2 e I143-88) y `00f213b` (workspace: la fusión que introdujo `check_agent_workspace` se creó antes de que ese verificador estuviera en el guion de cierre y en el gate; las 18 faltas de seis carpetas se corrigieron en `356cb9b`). Desde el endurecimiento del guion (`7368367`), 22 de 23 pasan; desde que el verificador entró en el gate (`356cb9b`), todos. El guion de cierre conservado ejecuta desde entonces también `check_agent_workspace --git`. Registros de cada verificador por commit: no se versionan (368 KB en `/tmp`) |

**Poblaciones del §87 comprobadas** (commits que cambian
`doc/engineering/document-disposition.rst`, `git rev-list --count <rango> --
<vista>`): 1.4.1 (`37c76d4..3a96c90`) 25 en total, 15 en la línea
*first-parent*; 1.4.2 (`3a96c90..5d15513`) 6 y 6. Las cifras 25 y 6 del §87
coinciden con el recuento total. Las «13 de 20» de la auditoría de la 1.4.2 se
midieron con el gate `docs` sobre `3a96c90..a250e61`; las 17 de 26 de esta
actividad, con este instrumento sobre `3a96c90..5d15513`: criterio y rango
distintos, no comparables. En la 1.4.3 (`5d15513..356cb9b`) la vista cambia en
25 commits, 22 de ellos en la línea *first-parent*: casi todos son commits de
fusión del coordinador, porque la vista cuenta referencias desde `.agents/` y
cada rama de agente las añade (auditoría de coordinación, AC-08; coordinación
de agentes, §19.3); 3 son de una rama con la delegación de la vista
(`semantic-document-identity`). Es regeneración en el commit de integración, no
corrección posterior, pero no es proporcionada al cambio de disposición: 11 de
13 regeneraciones auditadas no correspondían a ningún cambio de disposición.

**Limitaciones:** el instrumento no ejecuta Sphinx por commit; un PASS suyo no
es un PASS del gate `docs`.
