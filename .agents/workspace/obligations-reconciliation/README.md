# obligations-reconciliation

Registro de las obligaciones de la instrucción 1.4.3 (I143-*) en la
[matriz de cumplimiento](../../../doc/project-management/compliance-matrix.rst),
con el método de la 1.4.2 (`../compliance-reconciliation/`) y la evidencia
integrada hasta `37adc62`.

| Ruta | Contenido |
|---|---|
| `assignment.md` | Contrato de asignación |
| `manifest.json` | Procedencia, reproducción, limitaciones, autoridades e integración |
| `findings/progress.md` | Hallazgos por hito y «Frontera» |
| `findings/proposals.md` | Propuestas P-1 a P-7 para la coordinación (I141-124b, verificador y manifiestos, índice del espacio de trabajo, registro de ejecuciones, cierre) |
| `findings/integration-line-5d15513-37adc62.tsv` | Salida de `../integration-consistency/scripts/check_integration_line.sh` sobre la línea de la 1.4.3 hasta `37adc62` |
| `scripts/check_preserved_subset.py` | Comprobación de los artefactos conservados con `sha256` usando `check_artifact` de `../recovery-inventory/scripts/verify_preserved.py` |

Resultado: 133 obligaciones I143 en la matriz (`e295697`): 87 `SATISFIED`,
18 `PARTIAL`, 19 `PENDING`, 8 `NOT_VERIFIED` y 1 `NONCOMPLIANT` (I143-88).

La autoridad canónica es la matriz; esta carpeta solo conserva el método, las
comprobaciones y las propuestas para la coordinación.
