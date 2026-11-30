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

**Instrumento:** `scripts/check_integration_line.sh <repo> <rango> [salida.tsv]`.
Para cada commit *first-parent* del rango crea un *worktree* desprendido y
ejecuta tres verificadores del repositorio: `check_toctree` (documentos
huérfanos o entradas rotas), `check_links` y `document_disposition
--check-output` (fila por archivo y vista generada al día). Es más estricto que
el gate `docs` en un punto (exige la vista al día en cada commit) y menos en
otro (no ejecuta Sphinx). Variable `PYTHON` para fijar el intérprete.

**Resultados:**

| Archivo | Población | Resultado |
|---|---|---|
| `results/synthetic-probe.tsv` | 2 commits sintéticos en un *worktree* desechable: documento nuevo sin fila ni índice; después fila, índice y vista en el mismo commit | El incompleto falla (toctree y disposición); el completo pasa. Discrimina |
| `results/integration-line-3a96c90-5d15513.tsv` | Los 26 commits *first-parent* de la 1.4.2 | 17 fallan al menos una comprobación (antes de adoptar la integración en el mismo commit de fusión); la auditoría de la 1.4.2 contó 13 de 20 con el gate `docs` sobre ``3a96c90..a250e61``: criterio y rango distintos |
| `results/integration-line-<rango>.tsv` (al cierre) | Línea de integración de la 1.4.3 | Se añade al cerrar |

**Reproducción:** `PYTHON=/ruta/.venv/bin/python scripts/check_integration_line.sh /ruta/repo 3a96c90..5d15513 salida.tsv` (≈1 min por commit en la VM de 2 vCPU).

**Limitaciones:** no ejecuta Sphinx por commit (coste); la vista de
disposición cuenta también referencias desde Markdown de `.agents/`, de modo que
un cambio solo operativo puede dejarla desactualizada.
