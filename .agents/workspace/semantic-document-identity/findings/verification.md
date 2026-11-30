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

Resultado en el informe de entrega de la actividad y en el commit que sigue
a este archivo.
