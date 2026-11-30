# Hallazgos — agente plantuml (ehangor 1.4.0, grupo U, §132–§140)

Worktree: /tmp/w140-plantuml, rama ws/plantuml desde
analysis/product-vision-and-domain (7f88cfd).

## Estado
- [x] Contexto común leído; worktree creado; hook commit-msg activado.
- [x] Población verificada: 22 bloques `.. mermaid::` (script de extracción
  /tmp/plantuml-work/dump.py; 2 menciones más de la cadena `mermaid::` son
  texto, no bloques: mechanism-inventory.rst:1893 y rst-representation.rst:193).
- [x] Mecanismo leído (plantuml.py, render_diagrams.py, check_diagrams.py,
  acquire_plantuml.py, pruebas). JAR presente en el caché del usuario
  (~/.cache/ehangor-tools/plantuml/1.2026.10/); java y dot en PATH.
- [ ] Inventario y conversión (en curso).

## Contrato del mecanismo (hecho verificado, leído en el código)
- Fuente `<nombre>.puml` con un solo `@startuml` sin nombre y sin `!include`;
  `<nombre>.svg` hermano generado por `render_diagrams` (sello
  `<?ehangor-diagram ...?>` con SHA-256 de la fuente, versión y SHA-256 del
  JAR, versión de Graphviz). `check_diagrams` (gate docs) recorre `doc/`.
- Inclusión en RST: `.. figure::` con el SVG (DN-08; prueba
  test_sphinx_build.py con `{figure}` MyST). Sin Java en la construcción.
- Límite observado: un `@startmindmap` anidado dentro de `@startuml` cumple
  la estructura pero PlantUML incrusta una fuente distinta (añade la versión)
  y el control de correspondencia la rechazaría: no se usa mindmap.

## Hito 1 (commits 426c4f1..710a983): 19 diagramas convertidos
Fuentes en doc/<área>/diagrams/<documento>-<tema>.puml con su SVG; RST con
`.. figure:: diagrams/<x>.svg` + `:alt:` + leyenda con la ruta de la fuente.
render_diagrams: 19 SVG; check_diagrams: 19 fuentes, 0 problemas;
sphinx -E -W: 0; los 19 SVG de _images/ son idénticos byte a byte a los
versionados; check_links 0 rotos; check_requirements_model OK.
Comparación mecánica (/tmp/plantuml-work/compare.py): todas las etiquetas,
mensajes y aristas de Mermaid están en el .puml (miembros de clase 62/62;
aristas #20 24/24; grafo de U = tabla §3, 28/28; grafos de U y D acíclicos).

## Hito 2: estándares (37af96b), matriz de disposición (055bd67), gates
- Siete verificaciones en verde sobre 055bd67 con árbol limpio
  (format, lint, types, architecture, requirements, docs, tests: 1185
  pasan, 2 omitidas). sphinx-build -E -W: 0. check_diagrams: 19 fuentes,
  0 problemas. check_links: 0 rotos. check_requirements_model: OK.
- Hallazgo: el gate docs exige una fila de disposición por archivo de doc/
  (document_disposition): se añadieron 38 filas (19 .puml + 19 .svg,
  PRESERVE/NONE) y se regeneró document-disposition.rst. Posible conflicto
  de fusión con otros agentes que añadan filas a ese CSV/RST: la tabla es
  generada; tras fusionar el CSV, regenerar con
  `uv run python -m tools.documentation.document_disposition --data
  doc/engineering/document-disposition.csv --output
  doc/engineering/document-disposition.rst`.

## Inventario de los 22 bloques (población 1.3.0) y disposición
Columnas: # | ubicación (línea en 7f88cfd) | propósito / autoridad |
tipo real | nivel | elementos / relaciones | consumidores | disposición.

1. analysis/domain-model.rst:13 | modelo del dominio | conceptual (clases
   del dominio, no de diseño) | análisis | 16 conceptos / 16 asociaciones,
   composiciones y dependencias con multiplicidad | lectores del análisis |
   FUERA DE ALCANCE: lo rehace el análisis del dominio (no editado).
2. analysis/processes.rst:71 | proceso de negocio de punta a punta (UC
   referenciados) | actividad | análisis | 10 nodos (inicio, 2 decisiones,
   fin) / 12 flujos | análisis, requisitos | FUERA DE ALCANCE (idem).
3. analysis/system-context.rst:17 | contexto del sistema | contexto (no
   UML) | sistema | 4 actores, 3 elementos internos, 7 externos / 13 flujos
   | análisis, arquitectura | FUERA DE ALCANCE (idem).
4. architecture/01-architecture.rst:173 (§3) | dependencias permitidas
   entre componentes (diseño Parte 1) | paquetes | arquitectura existente
   (diseño) | 9 paquetes + 2 externos / 14 | arquitectura, import-linter |
   SUSTITUIDO: 01-architecture-component-dependencies.puml.
5. 01-architecture.rst:285 (§4) | entidades y contratos | clases | diseño |
   9 clases/enum/interfaces en 5 paquetes, 62 miembros / 9 | diseño, código
   | SUSTITUIDO: 01-architecture-entities-and-contracts.puml.
6. 01-architecture.rst:496 (§6) | máquina de estados del job
   (jobs/job_lifecycle.py) | estados | diseño/código | 7 estados / 15
   transiciones | diseño, pruebas | SUSTITUIDO: 01-architecture-job-lifecycle.
7. 02-flows...rst:60 (§1.1) | encolar | secuencia | diseño | 4 / 7 mensajes
   | diseño | SUSTITUIDO: 02-flows-enqueue.
8. 02-flows...rst:104 (§1.2) | expansión | secuencia | diseño | 7 / 13 |
   SUSTITUIDO: 02-flows-expansion.
9. 02-flows...rst:167 (§1.3) | descarga | secuencia | diseño | 5 / 17 |
   SUSTITUIDO: 02-flows-download.
10. 02-flows...rst:235 (§1.4) | cancelación | secuencia | diseño | 7 / 15 |
    SUSTITUIDO: 02-flows-cancellation.
11. 02-flows...rst:298 (§1.5) | recuperación y reanudación | secuencia |
    diseño | 7 / 11 | SUSTITUIDO: 02-flows-recovery-and-resume.
12. 02-flows...rst:361 (§2.1) | esquema SQLite | entidad-relación (IE) |
    datos | 2 tablas, 27 columnas / 2 | diseño, migraciones | SUSTITUIDO:
    02-flows-sqlite-model.
13. 03-target...rst:242 (§2.2) | grafo de imports medido (grimp) | paquetes
    / dependencias | arquitectura existente (medida) | 10 / 19 | Parte 3,
    §10.1 | SUSTITUIDO: 03-target-verified-dependency-graph.
14. 03-target...rst:2049 (§10.1) | vista lógica objetivo (existente +
    propuesto) | componentes | arquitectura objetivo (ya documentada) | 15
    componentes en 3 grupos + 1 / 21 | SUSTITUIDO: 03-target-logical-view.
15. 03-target...rst:3602 (§16.2) | flujo vigente reconstruido del código |
    flujo informativo entre procesos (componentes con frames de proceso y
    base de datos) | ejecución existente | 8 componentes en 3 procesos +
    SQLite / 10 | SUSTITUIDO: 03-target-current-execution-flow.
16. 03-target...rst:4822 (§18.1) | capacidades (futuras incluidas) |
    componentes por capacidad | arquitectura objetivo (ya documentada) | 16
    en 5 grupos / 17 | SUSTITUIDO: 03-target-capabilities.
17. engineering/validation-use-case-model.rst:72 (§3) | casos de uso de la
    herramienta de validación | casos de uso | sistema auxiliar | 5
    actores, 8 VUC / 13 (2 include) | ingeniería de validación |
    SUSTITUIDO: validation-use-case-model-overview.
18. project-management/iteration-plan-e3.rst:109 (§3) | dependencias entre
    unidades de E3 | grafo de precedencia (no UML) | planificación | 12
    unidades / 19 (original) | plan, check_requirements_model (lee la
    tabla, no el diagrama) | SUSTITUIDO + CORREGIDO:
    iteration-plan-e3-unit-dependencies (16 / 28).
19. requirements/requirements-analysis.rst:121 (§3.1) | causa raíz |
    Ishikawa (no UML) | análisis de problema | 1 efecto, 4 categorías, 11
    causas | análisis | SUSTITUIDO: requirements-analysis-fishbone.
20. requirements-analysis.rst:2679 (§13.10) | relación entre decisiones |
    grafo de dependencias (no UML) | requisitos | 19 nodos / 24 |
    SUSTITUIDO: requirements-analysis-decision-relations.
21. requirements-analysis.rst:2879 (§13.13) | ciclo de vida con
    elegibilidad | estados | requisitos | 7 estados / 14 | SUSTITUIDO:
    requirements-analysis-job-lifecycle.
22. requirements/use-case-model.rst:78 (§3) | 38 casos de uso aceptados |
    casos de uso | requisitos | 3 actores, 38 UC / 45 asociaciones + 4
    extend | requisitos, arquitectura | SUSTITUIDO + CORREGIDO:
    use-case-model-overview.

## Correcciones semánticas aplicadas (hechos verificados en la misma fuente)
- #22: UC-19, UC-21, UC-22, UC-23, UC-24, UC-25 y UC-27 tienen
  «Arquitectura: Sí» en §4 del mismo documento y Mermaid no los resaltaba
  (la leyenda del §3 dice que se resaltan los significativos). Corregido.
  Convención aplicada: «parcial» = borde discontinuo (como ya hacía
  Mermaid con UC-20). Notación: <<extend>> UML.
- #18: la tabla de §3 (autoridad que lee check_requirements_model) tiene
  U13 a U16 y 9 dependencias más desde la 2.5.0/2.6.0; el diagrama solo
  tenía U1–U12. Añadidas; verificado 28/28 contra la tabla, acíclico.
  Etiquetas de U13 y U16 abreviadas del diccionario (§11): «U13 Orden,
  elegibilidad y modificación», «U16 Datos, privacidad y actualización»
  (abreviatura propia, no texto de la fuente); U14 y U15 literales.
- #12: la autorrelación JOBS «parent of» era `||--o{` (exactamente un
  padre) con parent_id «nullable» en el mismo diagrama y en el DDL; pasa a
  `|o--o{` (cero o un padre).
- #8, #9, #10, #11: los «publish ...» de job events eran flechas de
  respuesta (-->>); son mensajes asíncronos (->>). En #9 los hooks y
  recorders de yt-dlp eran respuestas y son llamadas (->). RunJob y
  CancelJob del pool al worker, asíncronos (por cola). Las respuestas
  reales (job_id, resultados) siguen como respuestas.
- #6: la transición CANCELLATION_REQUESTED → CANCELLED añade el disparador
  «or recovered at startup» (Reglas del mismo §6 y
  recover_interrupted_jobs.py). El conjunto de transiciones ya coincidía
  con job_lifecycle.ALLOWED_TRANSITIONS.
- #4: yt_dlp y la build de ffmpeg eran cilindros (base de datos) en
  Mermaid; ahora paquete externo y artefacto. Dependencias como `..>` UML.
- #18 y #20: la dirección de la flecha se declara (A → B: B depende de A),
  sustentada por la tabla de §3 (E3) y por el texto de §13.10 (D-1 y D-7 →
  D-19: «los perfiles referencian el acceso»).
- #19: PlantUML no tiene Ishikawa; se dibuja con rectángulos (categoría →
  efecto) dentro de @startuml. Un mindmap anidado rompe el contrato.

## Divergencias registradas, NO corregidas (fuera de una conversión)
- #4 (diseño Parte 1) frente al código medido (y al #13): el diseño dibuja
  diagnostics → job_storage, que el código no tiene; el código tiene
  diagnostics → media_extraction, job_queue → media_extraction y
  command_line → todos los componentes. Propuesta para el dueño de la
  arquitectura: anotar que §3 de la Parte 1 es el diseño inicial y remitir
  al grafo verificado de la Parte 3, §2.2.
- #5 frente al código: JobStore tiene hoy delete(job_ids), get_all,
  get_with_status y has_active_download(media_key, *, audio_only);
  JobRequestInbox.create_many; terminate_worker_running devuelve bool;
  shut_down(*, immediately). Diagrama conservado como diseño de la Parte 1.
- #21 (análisis de requisitos §13.13) frente a job_lifecycle.py y a
  purge_finished_jobs.py: faltan [*] → SKIPPED (jobs creados como
  duplicados), CANCELLATION_REQUESTED → COMPLETED y SKIPPED → [*] por
  purga (purge borra SKIPPED además de COMPLETED y CANCELLED). Es
  reconciliación semántica de requisitos: propuesta para su dueño.
- #17: el resaltado de VUC-04 y VUC-05 no tiene leyenda en la fuente;
  coincide con «Prioridad: Alta» de la tabla de §4 (inferencia). Se
  conserva sin leyenda.
- documentation-strategy.rst (§6, §11, filas 131-132, 151, 657-696, 979)
  sigue describiendo 22 bloques Mermaid y PlantUML pendiente: no estaba en
  el alcance de edición (tarea 5 nombra solo estándares); se actualiza en la
  retirada final (lista abajo).

## Lista exacta de cambios para retirar Mermaid (cuando doc/analysis/ no
## tenga ningún bloque)
1. doc/conf.py: quitar "sphinxcontrib.mermaid" de `extensions` (l. 53),
   `mermaid_version` y su comentario (l. 58-59), `MERMAID_FENCE` y su
   comentario (l. 40-43), `_mermaid_fences_as_directives` (l. 111-115) y
   `app.connect("source-read", ...)` en setup (l. 123) más su docstring
   («y la conversión de Mermaid», l. 119); `re` si queda sin uso.
2. pyproject.toml l. 27: quitar "sphinxcontrib-mermaid==1.0.0" del grupo
   docs; `uv lock` (uv.lock l. 261, 279, 839-848 desaparecen).
3. tests/documentation/test_documentation_build.py: retirar
   test_a_mermaid_fence_with_its_configuration_header_builds (l. 125) y el
   caso RST con `.. mermaid::` (l. 174); opcional: una prueba que rechace
   bloques Mermaid nuevos.
4. Herramientas: tools/documentation/rst_reader.py (sustituto `mermaid`,
   l. 24, 135, 176), tools/documentation/rst_standard.py (l. 26, 37),
   tools/documentation/convert_markdown.py (l. 33, 116, 726-729) y
   tests/tools/documentation/test_convert_markdown.py (l. 70, 133),
   tools/documentation/compare_conversion.py (l. 17, 371-372, 431-437,
   595-596). Decisión: sin Mermaid, el lector debería rehusar `mermaid`
   (directiva desconocida) en lugar de aceptarla; el convertidor de
   Markdown debería rehusar un bloque ```mermaid.
5. doc/engineering/mechanism-inventory.rst l. 246 (conf.py: conversión de
   bloques Mermaid), l. 1472 (sustitutos del lector), l. 1891-1893 (gancho
   source-read).
6. doc/engineering/documentation-strategy.rst: l. 131-132, 151, 157, 185,
   263-264, §6 (l. 320-371), l. 487-488, §11 (l. 657-696), l. 979-981.
7. doc/engineering/dependency-register.rst l. 152 (lista de herramientas).
8. doc/standards/rst-representation.rst §10: quitar la fila «Transición
   (1.4.0)» y la excepción de R8; actualizar la medición de R8.
9. Menciones históricas (no cambian; son registro): standards/index.rst
   DN-08, knowledge-base/*, compliance-matrix, execution-register,
   continuity-plan, succession/*.

## Limitaciones
- Igualdad de bytes de los SVG entre entornos no garantizada (fuentes de
  Java, Graphviz del sistema; el sello anota la versión de Graphviz).
- Inspección visual: SVG rasterizados con rsvg-convert y revisados uno a
  uno; #22 es alto (639×3390 px) por los 38 casos de uso; #14 y #16 se
  dibujan de izquierda a derecha para que no superen ~1900 px de ancho.
- Las 3 fuentes de doc/analysis/ siguen en Mermaid: la extensión no puede
  retirarse todavía.

## Commits (ws/plantuml, sin push)
426c4f1 use-case-model · 7530409 requirements-analysis · 1bea730 validation
use cases · 5a6d850 E3 unit dependencies · 6e07dff Parte 1 · 4b04100
Parte 2 · 710a983 Parte 3 · 37af96b estándares · 055bd67 matriz de
disposición. Estado: TERMINADO.
