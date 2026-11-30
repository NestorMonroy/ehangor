# Hallazgos — Execution Agent `markdown` (ehangor 1.4.0, §125–§131)

Worktree: /tmp/w140-markdown, rama ws/markdown, base 7f88cfd.

## Estado de partida (verificado 2026-11-28 sobre 7f88cfd)

- 59 `.md` en doc/: 58 en knowledge-base/references/{clean-code-guidelines (57),
  naming-principles (1)} y project-management/succession/predecessor-inventory.md.
- conf.py: `myst_parser`, `colon_fence`, `myst_heading_anchors = 6`,
  `myst_heading_slug_func = tools.documentation.anchors.github_anchor`,
  filtro de avisos de terceros (THIRD_PARTY_MATERIAL), gancho `source-read`
  de bloques ```mermaid (solo afecta a Markdown; ningún .rst tiene ```mermaid).
- pyproject: `myst-parser==4.0.1` (grupo docs).
- Procedencia del material de terceros (hecho verificado):
  - Añadido en el predecesor queued-media-downloader en `3af18d5`
    (2026-11-23, doc/reference/), idéntico en `d40f2d1`.
  - Importado sin cambios en ehangor `fd20093` (blobs idénticos a d40f2d1).
  - `b653aa9` (traslado a docs/source) MODIFICÓ 7 de los 58 archivos:
    6 con enlaces absolutos de VuePress reescritos a rutas relativas
    `../../../../../../../../…` (method/extraction, method/inversion,
    practise/class, practise/comment, practise/naming, practise/nesting) y
    naming-principles/clean-code-naming-principles.md con CRLF→LF.
    Es decir: el material "no modificado" ya no era el original entregado.
  - Origen anterior al predecesor (proyecto "Clean Code Guidelines", VuePress
    por el front matter): NO verificado; no consta URL ni licencia en el repo.

## Decisiones

- Ubicación del material de terceros: `reference-material/` en la raíz
  (kebab-case, fuera de doc/), conservando la estructura original
  (`clean-code-guidelines/`, `naming-principles/`).
- Se restauran los 7 blobs entregados (fd20093) en commit propio: es deshacer
  una edición previa, no editar el material.
- Enlace estable desde el corpus: rol `:download:` (Sphinx copia el archivo
  original al sitio y falla con -W si falta; check_links comprueba la
  existencia del archivo).

## Progreso

(se actualiza por hito)

### Hito 1 — material de terceros (commits ad28525, e196d0b, +2)
- ad28525 traslado (58 R, solo renombrados) a reference-material/.
- e196d0b restaura los 7 blobs entregados (58/58 idénticos a d40f2d1).
- ADR-0039 (ajusta ADR-0025; nota en 0025; índice de ADR). RIESGO: número
  0039 podría colisionar con otro agente (ws/ffmpeg no tenía 0039 al empezar).
- Página doc/knowledge-base/references/index.rst reescrita: identidad,
  procedencia verificada, limitaciones, inventario de 58 con :download:.
- Matriz: 265 → 208 filas (−58 terceros, +ADR-0039); vista regenerada.
- Enlaces: 11 :doc: propios → :download: (antes 11 enlaces a guías + 5 al
  índice; el "~187" de la instrucción no se reproduce: 176 menciones eran
  la vista generada y 58 el inventario del predecesor).
  Ahora 69 :download: (11 + 58 de la página); 58/58 copias publicadas
  idénticas al original (cmp). check_links 0 rotos; sphinx -W OK.

### Hito 2 — conversión del inventario del predecesor
- convert_markdown + compare_conversion (base 14c5642): EQUIVALENT,
  3677 bloques (4 campos, 4 encabezados, 3 tablas, 3666 celdas), 0 dif.
  Nota de disposición histórica añadida: 2 diferencias aceptadas.
- Evidencia: doc/quality/experiments/predecessor-inventory-conversion.json
  (+ fila en la matriz). Población doc/*.md: 59 → 0.

### Renumeración (orden del coordinador)
- ADR-0039 → ADR-0040 (ws/ffmpeg registró 0039). Commit propio sin
  reescribir historia. La evidencia predecessor-inventory-conversion.json
  conserva el texto "ADR-0039" que midió (registro, no se edita).
  CONFLICTO PREVISIBLE al integrar: doc/architecture/decisions/index.rst
  (fila 0040 tras 0038; ffmpeg añade 0039) y document-disposition.csv/.rst.

### Hito 3 — MyST retirado (commit "Retire MyST from the documentation build")
- conf.py solo .rst; filtro de terceros fuera; gancho mermaid intacto
  (inerte: ya no recibe Markdown) → PROPUESTA a responsabilidad Mermaid:
  retirar MERMAID_FENCE/_mermaid_fences_as_directives y su comentario MyST.
  Se eliminó test_a_mermaid_fence_with_its_configuration_header_builds
  (exigía MyST).
- uv.lock: −myst-parser 4.0.1, −mdit-py-plugins 0.7.0 (markdown-it-py se
  queda por rich/import-linter).
- D8/D9 retirados con 36 pruebas (recuperables en d4e61aa).
- check_links: R16 (ningún .md en doc/); sin categoría de terceros.
- LIMITACIÓN/PROPUESTA: requirements_sources/check_requirements_model/
  check_compliance siguen admitiendo Markdown en sus pruebas (fixtures
  markdown/, test_markdown_rst_equivalence, ~38 pruebas con Markdown en
  línea). No se ejerce sobre doc/ (R16). Retirada = decisión de su dueño.
- Siete gates verdes en árbol de trabajo antes del commit (1147 passed).

### Hito 4 — literales técnicos (§131) y cierre
- 82a62e2: check_links excluía mal doc/_build (copias .md de :download:
  hacían fallar una segunda ejecución del gate). Corregido + prueba.
- 1e79134: recuperación de literales anidados; E5
  tools/experiments/technical_literals.py; estándar RST §6.1 + R17.
- 514685a: 39 títulos de flujo de UC revertidos: requirements_sources.
  flow_state exige negrita AN./EN. seguida del literal [estado]. Límite.
- Población (Markdown previo a cada lote, myst parser): 231 contenedores
  con literal anidado = 188 negrita/cursiva + 43 textos de enlace.
  Recuperados 148 (146 entradas, 148 ocurrencias incl. 1 manual);
  quedan 39 flujos UC + 1 execution-register (PROPUESTA) + 43 enlaces
  (texto entero literal, sin caracteres tipográficos).
- E5 final: 180 docs, 21440 literales, 0 faltan, 0 alteraciones
  significativas (antes 2: apóstrofos de 2 títulos de terceros), 73
  tokens tipográficos de cita/elipsis en prosa (no datos), 8 restos
  escapados (títulos de flujo). smartquotes NO se desactivó.
- Evidencia: doc/quality/experiments/technical-literals.json.
- Siete gates verdes sobre 514685a, árbol limpio (registro:
  /tmp/ctx140/findings/markdown-final-checks.json): 1148 passed.

### Propuestas (documentos fuera de autoridad)
- execution-register.rst: `**No se crea otro commit para documentar la
  verificación de E.**` → partir la negrita alrededor del literal `E`
  (forma: `**No se crea otro commit para documentar la verificación de**
  ``E``\ **.**`), y registrar RUN-1.4.0 de esta responsabilidad.
- execution-register.rst §155: menciona `index.md` y `docs/source/`;
  actualizar a doc/ e index.rst.
- compliance-matrix.rst ~5650/5730: "quedan 59 .md ... NONE" → 0 .md en
  doc/; material en reference-material/ (ADR-0040).
- continuity-plan.rst: revisar menciones de D8/D9/MyST si las hay.
- Responsable de requisitos/cumplimiento: retirar lectura Markdown
  (fixtures markdown/, test_markdown_rst_equivalence, pruebas con
  Markdown en línea en test_check_requirements_model/test_check_compliance)
  o declararla capacidad vigente.
- Mermaid: retirar MERMAID_FENCE y el gancho source-read (inertes).
- Opcional: manifiesto de procedencia junto a reference-material/
  (como third_party/ffmpeg/SOURCE.md); hoy la procedencia vive en la
  página RST y en ADR-0040.
- Integración: conflictos previsibles con ws/ffmpeg en
  decisions/index.rst y document-disposition.csv/.rst (regenerar vista).

## Segunda ronda (ws/markdown2, base eb93219) — QA140-07 / §130, propuestas 5 y 6
- 88c328e Retire the Markdown document reader; f91ce48 Record the Markdown
  reader retirement. Siete gates verdes sobre f91ce48, árbol limpio
  (registro /tmp/ctx140/findings/markdown2-final-checks.json): 1142 passed.
- Retirado: markdown_reader.py; sufijo .md en source_documents (artefacto
  solo en .md → "unrecognized format", código 2); vistas Markdown en
  generated_sections (marked_rows, tablas con barras, marcas HTML);
  render_markdown, capability_markdown; display .md→.rst; salidas .md de
  document_disposition / reference_inventory → REFUSED (2).
- Conservado (responsabilidad vigente): readme_reader.py (enlaces+anclas de
  README.md para check_links), anchors.py, conteo de enlaces de README y
  third_party/*.md en document_disposition, markdown_inline (notación de
  valores calculados y campos del CSV de disposición).
- Pruebas (casos antes→después): requirements_model 71→72 (38 pruebas
  reescritas en RST), equivalencia→test_rst_fixture_representation 15→12,
  rst_negative_cases 36→20, compliance 177→172, document_readers 19→19,
  generated_sections 7→6, document_disposition 19→21. Fixture markdown/
  (18 archivos) eliminado.
- Expectativas cambiadas solo por el retiro: sufijo de artefacto faltante
  .md→.rst (governance, business-rules, use-case-model).
- E5: búsqueda de equivalentes registrada en mechanism-inventory §15.9
  (propios, Sphinx 035a07c, kaupamex 8fa9ef9, Thyrox 59dfd027b).
- PROPUESTAS fuera de autoridad: execution-register.rst §151/§155 citan
  test_markdown_rst_equivalence.py e index.md → actualizar;
  compliance-matrix.rst ~7005 ("pendiente ... markdown_reader") → resuelto
  en 88c328e; third_party/ffmpeg/SOURCE.md enlaza ADR .md inexistentes
  (adr-0018/0038 ...md) → corregir a .rst (responsable ffmpeg).
