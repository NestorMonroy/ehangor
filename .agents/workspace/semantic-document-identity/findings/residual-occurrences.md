# Ocurrencias de los nombres antiguos que quedan, y por qué

Medición: `git grep -n -E '0[0-3]-(vocabulary|architecture|flows|target)'`
sobre el último commit de la rama, sin `doc/_build` (salida ignorada por Git).
Evidencia: Ejecutado (2026-11-30).

## 1. Etiquetas RST conservadas (53 declaraciones, 87 líneas `:ref:` en 37 archivos)

- Declaraciones: `design-vocabulary.rst` 4, `current-architecture.rst` 7,
  `current-flows-persistence-and-operations.rst` 13,
  `target-architecture-and-evolution.rst` 28, fixture de pruebas 1.
- Fundamento: estándar RST, §5 (`doc/standards/rst-representation.rst`,
  líneas 106 y 115; regla R3 en `tools/documentation/rst_standard.py`, líneas
  18-20): la etiqueta del documento se fija al crear o convertir y **no cambia
  si se mueve**; es la que conserva la identidad cuando cambia la ruta. Las
  etiquetas de sección derivan de la del documento.
- Decisión: ninguna etiqueta se renombra ni se añade un alias nuevo. Añadir
  `architecture-design-vocabulary` junto a `architecture-00-vocabulary` daría
  dos identidades al mismo documento, contra el estándar. Las 87 referencias
  `:ref:` siguen resolviendo (check_links: 0 rotos; Sphinx `-W`: 0).
- Consecuencia: el texto `architecture-0N-…` seguirá en etiquetas y `:ref:`.
  Es identidad persistente, no nombre de archivo (§135 y §139 de la 1.4.3).
- Si el Responsable prefiere etiquetas sin el ordinal, la propuesta exacta es:
  añadir antes de cada `.. _architecture-0N-…:` una etiqueta nueva con el
  prefijo del nombre nuevo, conservar la antigua como alias y cambiar el
  estándar RST §5. No se aplica porque contradice la autoridad vigente.

## 2. Registros históricos y evidencia (no se reescriben)

| Archivo | Líneas | Qué son |
|---|---|---|
| `doc/project-management/compliance-matrix.rst` | 1 (5749) | Cita de `architecture/00-vocabulary.rst` con commit `2430545`. Historia. **Sí se cambió** el destino de un `:doc:` (línea 1172): sin él la construcción con `-W` falla; texto sin cambios |
| `doc/project-management/succession/predecessor-inventory.rst` | 8 | Rutas del predecesor (`doc/design/…md`) y su destino en la 1.0.0 |
| `doc/engineering/documentation-strategy.rst` | 21 | §12 (texto de la 1.1.x y decisión de la 1.3.0, líneas 703, 724), tabla de conversión de la 1.3.0 (1152) e inventario de los 22 bloques Mermaid «ubicación en `7f88cfd`» (1306-1332) |
| `doc/standards/configuration-management.rst` | 1 (113) | Censo de denominaciones fechado (2026-11-28, `267451a`); su juicio lleva ahora la nota de retirada |
| `doc/quality/experiments/*.json`, `rst-label-map.csv` | 133 | Salidas de experimentos con su commit; ningún verificador las lee (grep en `tools/`, `tests/`) |
| `doc/engineering/document-disposition.csv` y `.rst` | 30 + 30 | La justificación de cada fila renombrada cita la ruta antigua (trazabilidad del renombrado) |

## 3. Texto de enlaces y datos de prueba

- `doc/architecture/decisions/adr-0014-…rst:29`: texto del enlace
  «`00-vocabulary.md`»; destino actualizado. El texto es contenido del ADR
  (no se cambia salvo rutas).
- `doc/engineering/development-case.rst:119`: texto del enlace
  «`design/00-vocabulary.md`»; destino actualizado. Toda la tabla usa como
  texto rutas del predecesor (`requirements/vision.md`, `process/…`), así que
  cambiar solo esta fila la haría incoherente. Propuesta para la coordinación:
  sustituir los textos de toda la tabla por los títulos vigentes.
- `tests/tools/documentation/test_check_report_identity.py:70`: el nombre
  `00-vocabulary.md` es un dato sintético que comprueba que un prefijo
  numérico no se clasifica como informe por versión. No nombra un archivo;
  cambiarlo debilitaría la prueba.

## 4. Lo que ya no queda

- 0 `:doc:` a los nombres antiguos (64 actualizados), 0 entradas de
  `toctree`, 0 rutas `figure`, 0 rutas en `tools/`, `tests/` (salvo §3),
  `pyproject.toml`, `.githooks/` y `doc/conf.py`.
- 0 nombres base que empiecen por dígitos y guion en `git ls-files doc tools tests`.
