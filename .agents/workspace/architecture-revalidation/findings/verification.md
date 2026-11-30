# Verificación (common.md §7)

Commit verificado: `0cd76fa` (árbol limpio antes y después). Fecha:
2026-11-30. Entorno: Linux x86_64 del agente; nada en Windows.

| Orden | Resultado | Evidencia |
|---|---|---|
| `uv run python -m tools.verification.run_checks` sobre el commit | `docs` FALLA solo por `view out of date: doc/engineering/document-disposition.rst`; `tests` no se ejecuta (stop-on-error) | Ejecutado. Causa: la vista cuenta como referencias entrantes los nuevos `README.md`, `assignment.md` y `proposals.md` de esta actividad. La vista la regenera la coordinación (common.md §5; encargo) |
| Misma orden con la vista regenerada solo en el árbol de trabajo y restaurada después (`git checkout --`) | Los siete gates `PASSED`; pruebas: 1142 pasadas, 16 deseleccionadas (`windows`, `network`) | Ejecutado |
| `uv run sphinx-build -E -W -q -b html doc /tmp/w143-arch-html` | Código 0 | Ejecutado (también tras cada hito documental) |
| `uv run python -m tools.documentation.check_links` | `links: 0 broken` | Ejecutado |
| `uv run python -m tools.requirements.check_requirements_model` | `requirements model: OK` (43 UC) | Ejecutado (dentro de `run_checks`) |
| `lint-imports` | 14 contratos cumplidos | Ejecutado (gate `architecture`) |

Para la coordinación: al integrar, regenerar la vista con
`uv run python -m tools.documentation.document_disposition --data doc/engineering/document-disposition.csv --output doc/engineering/document-disposition.rst`
(22 líneas cambian, todas por referencias entrantes desde esta carpeta) y
aplicar PR-01 si se acepta.
