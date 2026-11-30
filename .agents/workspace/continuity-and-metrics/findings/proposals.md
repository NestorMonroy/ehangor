# Propuestas para autoridades fuera del `write_scope`

Ninguna está aplicada. Cada una indica autoridad, texto y quién decide.

## Coordinación

- **P-1. Vista generada de disposición.** El plan de continuidad gana
  enlaces nuevos (`:doc:` y `:ref:`) y esta carpeta cita rutas de `doc/`:
  la vista queda «out of date». Regenerar una vez al integrar:
  `uv run python -m tools.documentation.document_disposition --data doc/engineering/document-disposition.csv --output doc/engineering/document-disposition.rst`.
  El CSV no cambia (ningún documento nuevo ni renombrado) y ningún índice
  `toctree` cambia.
- **P-2. Índice del workspace** (`.agents/workspace/README.md`): añadir la
  fila
  `| [`continuity-and-metrics/`](continuity-and-metrics/README.md) | Hallazgos de agentes | Cobertura de los grupos de §191, métricas de §207–§209 y frontera de la 1.4.3 | 3 | `PENDING_INTEGRATION` | `continuity-plan.rst` |`
  (artefactos: guion y dos resultados).
- **P-3. Trazabilidad, §14.3** (`doc/requirements/traceability.rst`; dueño:
  agente `requirements` o coordinación). Dos textos quedaron superados por
  integraciones posteriores (comprobado en `37adc62`):
  - Línea 2607. Actual: `28 conceptos, 39 relaciones, 16 invariantes, Q1 a Q19 (§12 del modelo)`.
    Propuesto: `28 conceptos, 39 relaciones, 16 invariantes, Q1 a Q21 (§9 y §12 del modelo; Q20 y Q21 de la 1.4.3)`.
  - Línea 2604. Actual: `La entrada de P5 dice «resultados descargados» y excluye lo importado (propuesta a la autoridad de procesos en los hallazgos de la actividad)`.
    Propuesto: `La entrada de P5 admite resultados importados solo en flujos propuestos y sin necesidad registrada (procesos, fila P5)`.
  Motivo: `cross-authority-reconciliation` añadió Q20 y Q21 (`013f3fc`) y
  aplicó DR-P-02 a la fila P5 de procesos (`6bf2a5c`). El plan, §16.5, ya
  registra la diferencia sin editar la trazabilidad.
- **P-4. Registro de ejecuciones, RUN-1.4.3** (campos «Examinada, publicada,
  resultado» y «Frontera», al cierre): citar el §16.3 del plan de
  continuidad para las métricas, con su guion
  (`.agents/workspace/continuity-and-metrics/scripts/measure-execution-metrics.py`)
  ejecutado sobre la configuración de cierre, y el §16.4 como frontera.
- **P-5. Cierre: actualizar el plan de continuidad, §16.2 y §16.3.** Al
  integrar actividades posteriores a `37adc62`: filas C, D y G (segunda
  pasada, `4c7d65c`; 84 filas `DEFERRED` resueltas según `c093e1a`), K
  (manifiestos completados según `adff5b0`), B (obligaciones I143), Z (línea
  de integración de la 1.4.3), BB a BE (auditorías), BF y BG (cierre y
  publicación). En el §16.3, añadir la columna de la configuración de cierre
  con
  `python3 -I .agents/workspace/continuity-and-metrics/scripts/measure-execution-metrics.py --repo . --base 5d15513 --rev <cierre> --python .venv/bin/python --output .agents/workspace/continuity-and-metrics/results/metrics-<cierre>.json --run-gates`
  y sustituir la palabra «provisionales» del título. Las mediciones de
  esta actividad no se modifican: son las de `5d15513` y `37adc62`.
- **P-6. Matriz de cumplimiento** (para `obligations-reconciliation`): como
  evidencia candidata de las obligaciones de §191, §207–§209 y §226–§229, el
  plan de continuidad, §16.2 a §16.6 y los resultados de esta carpeta; las
  de cierre (métricas definitivas, frontera definitiva) siguen pendientes de
  la instrucción actual hasta P-5.

## Observaciones (sin decisión)

- **O-1. Convención de nombres de guiones** (relacionada con C-4 de
  `cross-authority-reconciliation`): este guion usa *kebab-case*
  (`measure-execution-metrics.py`), como `origin-map.py`, porque `common.md`
  §3 lo pide para archivos propios; `recovery-inventory/scripts/` usa guion
  bajo. No se importa como módulo, así que el guion no lo impide.
- **O-2. Gate `docs` sobre árboles sin `.git`**: `document_disposition`
  requiere `git ls-files`. Una prueba desde configuración limpia que use
  `git archive` en lugar de `git clone` fallará en ese gate por esa causa,
  no por el contenido (comprobado: «REFUSED: cannot list the documentation
  (fatal: not a git repository …)»).

## Estado en la fase 2 (`3ccdddd`)

- P-1, P-2, P-4, P-6: no comprobadas una a una por esta actividad.
- P-3: la mitad Q1 a Q21 está aplicada (`9c5a6bf`); la línea de la fila P5
  de la trazabilidad, §14.3 (`traceability.rst:2604`), conserva el texto
  antiguo. Sigue propuesta.
- P-5: aplicada por esta actividad en la fase 2 (plan de continuidad,
  §16.2 y §16.3), salvo la columna de la configuración publicada, que
  depende del commit de evidencia de cierre.
- **P-7 (nueva). Vista generada de disposición**: regenerar al integrar
  `ws/continuity-closing` (el plan y esta carpeta cambian referencias).
