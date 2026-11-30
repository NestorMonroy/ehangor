# Esquema de etiquetas RST para la conversión (agente `inventory`)

Base: rama `ws/inventory` (documentos de `9f2b0e9` más la estrategia y la matriz actualizadas), raíz `docs/source`. Mide y propone; no
convierte. Datos completos: `docs/source/quality/experiments/rst-label-map.csv` (una fila
por etiqueta; copia en `/tmp/ev130/rst-label-map.csv`) e `internal-links.json` (resumen) en `ws/inventory`;
lista completa de enlaces en `/tmp/ev130/internal-links-full.json`. Autoridad: `engineering/documentation-strategy.md` §19;
generador: `/tmp/ev130/inventory-tools/anchor_labels.py` (usa `tools/documentation/
anchors.py`, `source_documents.py` y `markdown_reader.py` del repositorio).

## 1. Reglas (deterministas, sin traducción ni criterio humano)

Se apoyan en el estándar vigente `standards/rst-representation.md` §5 (etiqueta de documento
= ruta sin extensión con `/` → `-`, fijada al convertir y no cambiada si se mueve; "solo se
etiqueta lo que se cita").

1. `slug(t)`: NFKD, quitar marcas diacríticas (combinantes), minúsculas, todo carácter que no
   sea `[a-z0-9]` ASCII → `-`, colapsar guiones repetidos, quitar guiones de los extremos.
2. **Etiqueta de documento** = `slug(ruta relativa a la raíz documental, sin extensión, con
   "/" → "-")`. Ejemplos: `analysis/actors.md` → `analysis-actors`; `index.md` → `index`;
   `architecture/decisions/adr-0010-sqlite-persistent-queue.md` →
   `architecture-decisions-adr-0010-sqlite-persistent-queue`. Se calcula con la ruta **de
   `docs/source/` (idéntica bajo `doc/`, porque el traslado conserva las rutas relativas)**;
   no cambia con el traslado ni con la conversión. Se pone en todos los documentos
   convertidos (237 hoy, de los cuales 178 propios; los 59 de terceros no se convierten).
3. **Etiqueta de sección** = `<etiqueta de documento>-<slug(ancla Markdown actual)>`, solo para
   las anclas que algún enlace cita (429 hoy). El ancla Markdown actual es la de
   `tools.documentation.anchors.github_anchor` (la de `conf.py` `myst_heading_slug_func`),
   **con el sufijo `-N` de GitHub para encabezados repetidos** (`anchors_of`). Ejemplo:
   `knowledge-base/methodology/work-product-model.md`, encabezado `1. Productos
   metodológicos`, ancla `1-productos-metodológicos` → etiqueta
   `knowledge-base-methodology-work-product-model-1-productos-metodologicos`.
   Se fija al convertir: si después cambia el título, la etiqueta **no** cambia.
4. Se escribe `.. _<etiqueta>:` en la línea anterior al título (documento) o al encabezado
   (sección), con una línea en blanco después.
5. Todas las etiquetas resultantes son `[a-z0-9]+(-[a-z0-9]+)*`, de modo que el `id` HTML que
   docutils genera (`make_id`) coincide con la etiqueta.
6. Etiquetas de artefactos de catálogo (`.. _uc-03:`, `.. _adr-0020:` del estándar §5) son
   aparte y opcionales; ninguna etiqueta de este esquema tiene la forma `<prefijo>-<cifras>`
   (comprobado: 0), así que no colisionan.

## 2. Reescritura de enlaces (población de la rama `ws/inventory`)

| Clase de enlace Markdown (origen propio) | Nº | Forma RST |
|---|---|---|
| A documento sin ancla `[t](ruta.md)` | 1 520 | `` :doc:`t <ruta-sin-extensión>` `` (relativa) o `` :ref:`t <etiqueta-documento>` `` |
| A documento con ancla `[t](ruta.md#ancla)` | 1 102 | `` :ref:`t <etiqueta-sección>` `` (buscar `documento`+`markdown_anchor` en el CSV) |
| Al mismo documento `[t](#ancla)` | 9 | `` :ref:`t <etiqueta-sección>` `` |
| A archivo no documental de la raíz (JSON, CSV, TXT) | 43 | `` :download:`t <ruta>` `` (MyST ya los publica como descarga: 17 archivos en `_downloads/` de la construcción de `9f2b0e9`) |
| A archivo fuera de la raíz (`../../../../tools/experiments/process_tree_termination.py` en `quality/experiments/t33-process-tree-termination.md`, línea 3) | 1 | `:download:` con la ruta relativa recalculada desde `doc/` (un nivel menos: `../../../tools/...`) |

Fuera de los documentos propios: `README.md` (15 enlaces a documentos, 2 a `LICENSE` y
`third_party/ffmpeg/SOURCE.md`) y `third_party/ffmpeg/SOURCE.md` siguen en Markdown; **ninguno cita un
ancla**, así que solo cambia el sufijo del destino (`.md` → `.rst`) tras convertir. El material de
terceros (`knowledge-base/references/`, salvo su `index.md`, que es propio y se convierte) no se
convierte; ningún documento propio cita un ancla dentro de él (0), solo documentos enteros.

Documentos que se convierten: 178 (columna `conversion` = `CONVERT` de
`engineering/document-disposition.csv`, = columna `converted` = `yes` del CSV de etiquetas). Las 59
etiquetas de documento de terceros e `succession/predecessor-inventory.md` están en la tabla
(`converted` = `no`) solo para comprobar colisiones; no se aplican.

## 3. Lo que no se reescribe

- Rutas históricas en texto (`git show <sha>:docs/source/...`, `git ls-tree ... docs/source`,
  rutas en registros de ejecución, cierres y evidencia JSON): describen configuraciones
  anteriores y se dejan literales. La lista está en `path-dependencies.json` (clase
  `historical-text`).
- Literales de código y bloques de código: no son enlaces (el lector los excluye).

## 4. Comprobaciones hechas

- Colisiones de etiqueta en todo el árbol (documentos + secciones citadas, tras `slug`): **0**.
- Enlaces propios con ancla inexistente: 0; destinos inexistentes en documentos propios: 0
  (los 11 rotos son de material de terceros, como informa `check_links`).
- Longitud máxima de etiqueta: 123 caracteres (Sphinx no limita).

El convertidor debe volver a comprobar las colisiones al convertir (las detectan
`check_links`, "label defined in more than one document", y la construcción con `-W`).
