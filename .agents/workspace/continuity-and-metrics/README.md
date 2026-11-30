# continuity-and-metrics

Actividad de RUN-1.4.3 (instrucción 1.4.3, §191, §169, §207–§209 y
§226–§229). Roles: `research` con `knowledge-management`, en apoyo de la
coordinación.

Los productos de trabajo viven en el
[plan de continuidad](../../../doc/project-management/continuity-plan.rst),
§16.2 a §16.6 (cobertura de los 59 grupos, métricas, frontera y preparación
para la 1.5.0). Esta carpeta conserva el encargo, el medio de reproducción de
las métricas, sus resultados y los hallazgos.

| Archivo | Contenido |
|---|---|
| `assignment.md` | Encargo, en la forma del contrato de asignación, y comprobación de premisas |
| `manifest.json` | Identidad, Git, alcance, artefactos, evidencia, limitaciones e integración |
| `scripts/measure-execution-metrics.py` | Medición de las poblaciones de §207 en un commit, con denominador y orden por métrica |
| `results/metrics-<sha>.json` | Resultado de la medición en la configuración inicial (`5d15513`) y en la provisional (`37adc62`) |
| `findings/continuity-and-metrics.md` | Hallazgos por hito, incidencias y «Frontera» |
| `findings/proposals.md` | Propuestas para autoridades fuera del `write_scope` |

## Reproducción

Desde la raíz del repositorio, con el entorno de `uv sync`:

```sh
python3 -I .agents/workspace/continuity-and-metrics/scripts/measure-execution-metrics.py \
  --repo . --base 5d15513 --rev <sha> --python .venv/bin/python \
  --output <salida.json> [--run-gates]
```

Extrae el commit con `git archive` en un directorio temporal (se borra al
terminar), lo indexa en un repositorio temporal sin commits y ejecuta los
verificadores **de ese commit** con el intérprete indicado. Con
`--run-gates` ejecuta además las siete verificaciones (≈10 min por commit en
la VM de 2 vCPU, más con otros agentes en paralelo).
