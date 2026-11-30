# Verificación ejecutada (2026-11-30)

| Orden | Configuración | Resultado |
|---|---|---|
| `python -I scripts/check-adr-audit-points.py <adr-audit.md>` | `8dd4824` | 41 fichas, 18 problemas, código 1 |
| ídem | `6c96540` y posteriores | 41 fichas, 0 problemas, código 0 |
| `uv run python -m tools.verification.run_checks` con la vista de disposición regenerada en el árbol y restaurada después (`git checkout --`) | `90ac1ae` más los archivos de esta carpeta sin commitear (mismo contenido que `12bee54`) | 7 gates `PASSED`; `tests`: 1142 passed, 16 deselected; `check_requirements_model`: 43 UC, OK; `check_compliance`: OK; `check_links`: 0 broken |
| `uv run sphinx-build -E -W -q -b html doc /tmp/w143-semfix-tmp/html` | `12bee54`, árbol limpio | código 0, sin avisos |
| `uv run python -m tools.verification.run_checks` | `12bee54`, árbol limpio | format, lint, types, architecture, requirements `PASSED`; `docs` `FAILED` solo por «view out of date: doc/engineering/document-disposition.rst»; `tests` no ejecutado (stop-on-error) |

La vista desactualizada la causa la carpeta nueva
`.agents/workspace/semantic-corrections/` (la diferencia de la vista
regenerada solo añade sus archivos y ajusta tres recuentos). La regenera la
coordinación al integrar; no se commitea aquí.

Ausencia de regresión: ningún cambio toca código, pruebas, identificadores,
estados de requisitos ni el texto de un ADR (salvo la línea
`:Revalidación (1.4.3):` de ADR-0032); los gates de requisitos, enlaces y
pruebas pasan.
