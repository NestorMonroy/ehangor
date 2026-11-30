# semantic-document-identity

| Campo | Valor |
|---|---|
| Actividad | `semantic-document-identity` |
| Rol | Knowledge Management, con apoyo de Architecture |
| Fuente | Instrucción operativa ehangor 1.4.3, Parte XVI (§133 a §141) |
| Rama | `ws/semantic-document-identity`, desde `process/agent-development-reconciliation` (`b76c634`) |
| Alcance de escritura | `doc/` (documentos, diagramas, referencias), `tools/` y `tests/` con rutas afectadas; CSV de disposición y su vista, delegados en exclusiva por la renombración; este directorio |
| Autoridades de destino | `doc/architecture/`, `doc/standards/configuration-management.rst` (N5), `doc/engineering/document-disposition.csv` |
| Estado | Ejecutada; pendiente de integración por la coordinación |

## Resultado

- 4 documentos, 13 fuentes PlantUML, 13 SVG y 1 fixture de pruebas
  renombrados con `git mv` (31 renombrados en un commit físico, sin
  cambios semánticos). Tabla: [`findings/rename-table.tsv`](findings/rename-table.tsv).
- 102 referencias actualizadas en 44 archivos (64 `:doc:`, 26 rutas de
  `figure` y de fuente, 4 entradas de `toctree`, 8 rutas literales o de
  herramientas) más 30 filas del CSV y su vista regenerada:
  [`findings/updated-references.tsv`](findings/updated-references.tsv).
- Etiquetas: las 53 declaraciones `architecture-0N-…` se conservan (estándar
  RST, §5); sin alias nuevos. Ocurrencias restantes clasificadas en
  [`findings/residual-occurrences.md`](findings/residual-occurrences.md).
- Herramientas: `tools/requirements/requirements_sources.py` (`DESIGN`),
  docstring de `tools/requirements/check_requirements_model.py`,
  `tests/tools/requirements/test_check_requirements_model.py`
  (`DESIGN_PATH`) y el fixture `tests/tools/requirements/fixtures/rst/doc/`
  (índice y documento renombrado). Sin cambios en `pyproject.toml`,
  `.githooks/` ni `doc/conf.py` (no tenían las rutas).
- §140: nota y tabla de delimitación en §1 del vocabulario de diseño.
- §141: estado reclasificado, texto original conservado, nota de
  reclasificación con la población vigente (43 identificadores, 38
  aceptados) y estados de la clasificación existente.
- Regla N5 del estándar de configuración: sin ordinales de lectura.
- Decisiones y propuestas: [`findings/decisions-and-proposals.md`](findings/decisions-and-proposals.md).

## Commits

| Commit | Responsabilidad |
|---|---|
| `d3ba212` | Renombrado físico y rutas (`git mv`, toctree, `:doc:`, figure, herramientas, fixture, CSV y vista) |
| `130675e` | §140: delimitación de los términos de la realización |
| `14f26c9` | §141: reclasificación del cierre heredado (documento, fila del CSV, vista) |
| `47185e6` | Regla N5 sin ordinales de lectura |
| (este) | Persistencia de la actividad |

## Verificación

Ver [`findings/verification.md`](findings/verification.md).

## Reproducción

Los guiones de un solo uso (sustitución de rutas, filas del CSV) no se
versionan: el resultado está en el commit `d3ba212` y la regla de cada
sustitución en `rename-table.tsv`. Comprobación de que no quedan nombres
antiguos fuera de etiquetas y registros:

```sh
git grep -n -E '0[0-3]-(vocabulary|architecture|flows|target)' -- . ':!doc/_build' \
  | grep -v -E '<architecture-0[0-3][a-z0-9-]*>`|:\.\. _architecture-0'
```
