# Verificación

## Línea base (antes de cambiar nada)

`uv run python -m tools.verification.run_checks` sobre `b76c634`, árbol limpio:
format, lint, types, architecture, requirements, docs y tests PASSED
(1142 pruebas pasadas, 16 deseleccionadas). Evidencia: Ejecutado (2026-11-30).

## Comprobaciones acotadas durante la actividad (árbol de trabajo)

| Tras | Comprobación | Resultado |
|---|---|---|
| Renombrado | `tools.documentation.check_links` | 0 rotos |
| Renombrado | `tools.governance.check_compliance` | OK (1086 obligaciones) |
| Renombrado | `tools.requirements.check_requirements_model` | OK; 43 UC, 41 especificaciones |
| Renombrado | `tools.documentation.check_report_identity` | 0 informes por versión |
| Renombrado | `document_disposition` | 308 archivos, 308 filas, 0 problemas |
| Renombrado | `render_diagrams` / `check_diagrams` | Nada que regenerar; 34 fuentes, 0 problemas |
| Renombrado | `pytest tests/tools/requirements` | 104 pasadas |
| §140 y §141 | `sphinx-build -E -W -q -b html` | código 0 |
| §140 y §141 | `check_links`, `check_requirements_model` | 0 rotos; OK |
| N5 | `check_links`, `check_compliance` | 0 rotos; OK |

## Siete gates sobre el último commit

1. `d71010d` (persistencia), árbol limpio: docs FAILED, «view out of date» de
   la vista de disposición: los registros de este directorio citan rutas de la
   documentación y la vista los lista como dependencias. Corregido
   regenerando la vista en un commit propio.
2. `9571f86` (vista regenerada), árbol limpio: format, lint, types, architecture,
   requirements, docs y tests PASSED; 1142 pruebas pasadas, 16
   deseleccionadas. Evidencia: Ejecutado (2026-11-30).

Este archivo, añadido después, no cita rutas de la documentación; los gates se
repiten sobre el commit que lo contiene y su resultado consta en el informe de
entrega.
