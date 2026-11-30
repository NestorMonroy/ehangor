# Asignación — obligations-reconciliation

| Campo | Contenido |
|---|---|
| role | `requirements` con `qa` (gestión de obligaciones) |
| task_id | `obligations-reconciliation` |
| objective | Texto literal del encargo, resumido por la coordinación: «Registrar en `doc/project-management/compliance-matrix.rst` las obligaciones I143-* de la instrucción 1.4.3, con la misma estructura, vocabulario de estados y clases de pendiente/no verificado que ya usa la matriz […]. Para cada obligación, la evidencia debe ser una ruta del repositorio, un commit o una sección concreta que hayas comprobado leyéndola. Si no localizas evidencia, NO la inventes». |
| scope | Instrucción 1.4.3, §1–§232 (claves: §6, §13, §87–§91, §192–§195, §207–§232). Lo integrado hasta `37adc62` (`git log --first-parent 5d15513..37adc62`). Excluye: cerrar I141-124b; decidir el veredicto de §91 (lo decide el coordinador). |
| dependencies | Actividades integradas hasta `37adc62`. En curso y no integradas (quedan pendientes de la instrucción actual): segunda pasada de preservación de /tmp, continuidad y métricas (§191, §207–§209, §226–§229), auditorías independientes (§196–§202), prueba desde configuración limpia (§203–§206), cierre y publicación (§210–§214). |
| authorities | `doc/project-management/compliance-matrix.rst` (§1, §4, §4.1, §5.1, §5.3, §6); `tools/governance/` (vocabulario y verificador). |
| allowed_operations | Leer; ejecutar verificadores; commits en `ws/obligations-reconciliation`. |
| write_scope | `.agents/workspace/obligations-reconciliation/**`; delegación exclusiva: `doc/project-management/compliance-matrix.rst` y sus vistas generadas por `check_compliance --write`. |
| constraints | No editar `doc/engineering/document-disposition.csv`, su vista ni los índices; no crear documentos en `doc/` salvo imprescindible; Sphinx en `/tmp/w143-oblig-html` y borrarlo; sin push ni reescritura; commits sin *trailers*. |
| acceptance_criteria | `check_compliance` código 0; `run_checks` (el gate `docs` solo puede fallar por la vista de disposición desactualizada); `sphinx-build -E -W` sin avisos. |
| evidence | Inspeccionado (ruta, commit o sección leída) por cada fila; Ejecutado para los verificadores. |
| reviewer | Coordinador; I141-124b y §91 los decide el coordinador. |
| continuation | `findings/progress.md`, sección «Frontera». |

Rama y SHA de partida: `ws/obligations-reconciliation` desde `37adc62`;
*worktree* `/tmp/w143-oblig`. Skills: `findings-preservation`, `handoff`.

## Segunda fase (cierre)

| Campo | Contenido |
|---|---|
| role | `requirements` con `qa` |
| task_id | `obligations-reconciliation` (rama `ws/obligations-closing`) |
| objective | Encargo literal resumido: «recomprueba sobre `3ccdddd` cada fila I143 que dejaste PENDING, PARTIAL o NOT_VERIFIED y actualízala con evidencia leída […]; las que dependan del cierre […] déjalas PENDING con «Pendiente de la instrucción actual» y la frase «se completa en el commit de evidencia de cierre»»; I143-88 sigue `NONCOMPLIANT` con la medida añadida; I143-91 `PARTIAL`; nota de la 1.4.3 en I141-124b sin cambiar su estado. |
| scope | Filas I143 no satisfechas; registros del §5.3 de I143-88 e I141-124b; vistas generadas. |
| dependencies | Lo integrado hasta `3ccdddd` (`git log --first-parent 37adc62..3ccdddd`). |
| authorities | `doc/project-management/compliance-matrix.rst`; RUN-1.4.3; hallazgos de `independent-audit`, `semantic-corrections`, `preservation-corrections`, `workspace-integrity`, `continuity-and-metrics`, `clean-configuration-recovery`, `integration-consistency`. |
| allowed_operations | Leer; ejecutar verificadores; commits en `ws/obligations-closing`. |
| write_scope | Esta carpeta; delegación exclusiva de `doc/project-management/compliance-matrix.rst` hasta el cierre. |
| constraints | `/tmp/ctx143/agent-rules.md`; temporales en `/tmp/w143-oblig-tmp`; no cerrar I141-124b. |
| acceptance_criteria | `check_compliance` OK; `run_checks` (docs solo «view out of date»); `sphinx-build -E -W` 0; `check_agent_workspace --git` 0. |
| evidence | Inspeccionado (rutas, commits, hallazgos) y Ejecutado (verificadores). |
| reviewer | Coordinador. |
| continuation | `findings/progress.md`, «Frontera (segunda fase)». |
