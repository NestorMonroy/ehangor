# Auditoría de los lotes A, B y C (agente `audit-abc`, 1.3.0 §27, §84–§87, §89, §128)

Rol: verificación, solo lectura. No se hizo ningún commit ni se cambió `/tmp/ehangor`. Leyenda: [H] hecho comprobado (orden, archivo, commit); [D] declaración de otro; [I] hipótesis.

## 1. Población y método

**Población [H].** Base `2430545` (worktree desprendido `/tmp/wt130-audit-abc`, ya retirado):
- Lote A, `627fee2`: 16 documentos de `doc/standards/**` (16 D + 16 A en el commit).
- Lote B, `0a68203`: 18 documentos propios de `doc/knowledge-base/**`. `knowledge-base/references/` está intacto: `git diff 0a68203^ 2430545 -- doc/knowledge-base/references` solo muestra `index.md` → `index.rst` (índice propio). `naming-principles/*.md` y `clean-code-guidelines/**` no cambian.
- Lote C, `708ccc5`: 19 documentos de `doc/project-management/**`. Queda sin convertir `succession/predecessor-inventory.md`, por disposición `NONE`: la escribe un generador solo Markdown.
- Commits revisados además: `a40412b` y `dec0081`. Ningún commit posterior a `708ccc5` toca estas carpetas (`git log 627fee2..2430545`).

**Método (comparación directa, no solo los mecanismos existentes).**
1. Construcción `sphinx-build -E -W -q -b html` en el padre de cada lote (`8b607bd`, `a40412b`, `0a68203`), en cada commit de lote y en `2430545`. Todas terminan con rc=0.
2. Comparación del HTML de `article[role=main]` antes (MyST) y después (RST) de cada documento, con `/tmp/audit-abc-scripts/html_compare.py`. Compara:
   - la secuencia completa de palabras (difflib);
   - cada tabla, fila y celda;
   - las listas (tipo, `start`, número de elementos);
   - los bloques `pre`, exactos;
   - Mermaid;
   - los encabezados (nivel y texto);
   - las marcas en línea (`code`, `strong`, `em`);
   - cada enlace, resuelto a página destino y título de la sección destino.

   Volumen: 200 736 palabras, 432 tablas, 1 809 enlaces, 49 bloques `pre` y 1 Mermaid.
3. Enlaces de los documentos que citan los convertidos (27, 31 y 44 documentos modificados en A, B y C): el mismo HTML se compara entre el padre y el commit de cada lote.
4. Lectores del repositorio (`source_documents.read_document`): regiones generadas y tablas, celda a celda, MD frente a RST (`structure_compare.py`).
5. Matriz de cumplimiento, de forma exhaustiva (`compliance_compare.py`) y con `check_compliance` antes y después.
6. Identificadores en el fuente: 6 657 apariciones (UC, BR, BReq, FR, SUP, RNF, D, R, H, I1xx, AC, DN, ADR, RUN, S, T, `[estado: …]`), MD frente a RST (`ids.py`).
7. Directivas `toctree`, marcas de secciones generadas y referencias históricas (`docs/source`, `git show <sha>:`), comparadas en el fuente.
8. Mecanismos existentes como control cruzado: `compare_conversion --paths` contra `2430545`, `check_links`, `check_requirements_model`, `check_toctree`, `check_report_identity`, y regeneración de `reference_inventory` sobre una copia temporal.
9. Revisión visual por muestreo con Chrome sin interfaz, en `/tmp/audit-abc-work/shots/`:
   - tabla de obligaciones de la matriz;
   - negrita con enlace (`framework-integration`);
   - lista anidada (`iteration-plan-e3`);
   - los párrafos de AUD-ABC-01.

## 2. Resultados verificados [H]

- **Texto.** En los 53 documentos, la única diferencia de palabras del HTML, aparte de los espacios junto a literales y del separador «Campo :» de la lista de campos, son:
  - las 3 frases de `a40412b`;
  - las 3 alteraciones de AUD-ABC-01.

  No hay texto perdido, duplicado ni reordenado.
- **Tablas.** Mismo número de tablas, filas y celdas en los 53 documentos (432). Ningún desplazamiento de celdas. Los lectores tampoco dan diferencias, salvo la celda de `a40412b`.
- **Listas.** Idénticas en tipo, número inicial y número de elementos. La única diferencia es la cabecera (lista de viñetas → lista de campos/`docinfo`), cuyo texto se conserva.
- **Código y Mermaid.** Los 49 bloques `pre` son idénticos byte a byte, y el bloque Mermaid es igual.
- **Encabezados.** Mismos niveles y textos en todos los documentos.
- **Enlaces.** Los 1 809 enlaces de la población llevan al mismo destino (página y sección) y en el mismo orden: 902 a página, 882 a sección, 24 a archivo (todos existen en la construcción) y 1 externo. Los documentos que los citan en los tres lotes tampoco cambian de destino. Las referencias `docs/source` y `git show <sha>:` no se reescriben (solo `a40412b` añade una a `standards/index`).
- **Identificadores y estados.** El multiconjunto del fuente es igual en las 6 657 apariciones; solo difiere el escape `\<estado>` → `<estado>` en `templates/use-case`, que se representa igual.
- **Directivas y marcas.** Los 6 `toctree` tienen las mismas entradas, orden y opciones, incluido `:glob:` en `references/index`. Las marcas generadas se conservan:
  - `reference-inventory`;
  - las 6 `compliance-*`;
  - `decision-register`;
  - `e3-dependencies` y `e3-coverage`.
- **Matriz de cumplimiento.**
  - Las 6 regiones son idénticas celda a celda (MD de `0a68203` frente a RST de `2430545`): obligaciones 545 filas/4 360 celdas, criterios 75, cambios 4, métricas 14, población 5, ámbitos 43.
  - Los 545 identificadores son únicos y están en el mismo orden.
  - Estados: 477 SATISFIED, 34 NOT_VERIFIED, 28 PARTIAL, 3 NONCOMPLIANT, 2 PENDING, 1 DEFERRED, iguales antes y después.
  - Las 98 filas de correspondencia son iguales. Las métricas y los ámbitos derivados son iguales, con 0 problemas estructurales en los dos.
  - Las 19 tablas HTML (incluidas las de evidencia) y sus 483 enlaces son iguales.
  - `check_compliance` da «obligations: 545; applicable: 545; compliance matrix: OK», rc=0, en `0a68203` (MD), en `2430545` y con las herramientas de HEAD sobre el árbol de `0a68203`.
  - El RST de HEAD es idéntico al de `708ccc5`.
- **Mecanismos.**
  - `check_requirements_model`: misma población (43 UC … 28 D, 42 R) y OK en `8b607bd`, `a40412b`, `0a68203`, `708ccc5` y HEAD.
  - `check_toctree`: 237/237 alcanzables, 0 rotos.
  - `check_report_identity`: 0 informes.
  - `check_links` en HEAD: 0 rotos.
  - `reference_inventory` regenerado sobre una copia: idéntico (278 elementos, 0 problemas; el clon `/tmp/kaupamex-docs` no cambia).
  - `compare_conversion` contra HEAD: B y C dan EQUIVALENT; A da 6 diferencias, todas de `a40412b`.

## 3. Hallazgos

| Id | Clase (§28) | Archivo y línea (HEAD `2430545`) | Evidencia | Impacto | Resultado esperado |
|---|---|---|---|---|---|
| AUD-ABC-01 | Defecto semántico (texto alterado al representar) | `doc/standards/git-branches-commits-and-hooks.rst:208`; `doc/project-management/windows-validation-campaign.rst:199` y `:209` | [H] MD `**No se usa `--reset-author`**`, `**5.3 … (`--playlist`, ADR-0027)**`, `**5.4 `--keep-waiting` …**`. En RST el literal pasa a texto de la negrita y SmartQuotes de Sphinx convierte `--` en raya «–»: el HTML muestra «No se usa –reset-author», «(–playlist, ADR-0027)», «5.4 –keep-waiting» (capturas `git-*.png` y `wvc-*.png`). `compare_conversion` no lo ve porque compara el texto del fuente, no el representado. | Opciones de línea de órdenes mal escritas en el sitio; al copiarlas fallan. Contradice el límite declarado de `convert_markdown.py` («el texto se conserva»). Lotes A y C. | Conservar el literal, por ejemplo `**No se usa** ``--reset-author`` …`, partiendo la negrita alrededor del literal como ya se hace con los enlaces, o escapando. Corregir en commit propio y volver a comparar con el texto representado. Fuera de la población, [H] el HTML de HEAD tiene 13 `strong` más con «–» + letra (p. ej. `uc-03…html`: «A5. –keep-waiting», identificador de flujo), en los lotes D–F: se informa a la coordinación. |
| AUD-ABC-02 | Defecto estructural (pérdida de presentación; límite declarado sin inventario) | 42 literales dentro de negrita o cursiva en 22 documentos (A 13, B 18, C 11) y 12 literales dentro de texto de enlace (A 2, B 10). Ejemplos: `thyrox-analysis.rst:1000` «**No está conectado a run_checks.py**»; `applicability-matrix.rst` «**Reconciliación de REUSE e INTEGRATE**»; `libvlcsharp-android-17.rst:289` | [H] Cuenta de `code` dentro de `strong/em/a` en el HTML: antes 54, después 0. Lista completa en `/tmp/audit-abc-work/nested-{A,B,C}.json`. El texto se conserva (salvo AUD-ABC-01). `accepted.json` solo acepta para estos lotes las negritas partidas por enlaces y artefactos del lector, no estas pérdidas. | Identificadores y códigos de vocabulario (`develop`, `PORT`, `REUSE`, `MessageQueue`…) pierden la marca de código. No bloquea. | Aceptarlo explícitamente con su inventario (registro del lote) o aplicar la misma partición que con los enlaces. |
| AUD-ABC-03 | Defecto semántico (corrección incompleta de `a40412b`; origen `1d129ac`) | `doc/standards/configuration-management.rst:446` «documentos propios de ``doc/`` (en la estructura objetivo, ``doc/``)»; `doc/knowledge-base/research/applicability-matrix.rst:826` «(``doc/`` hoy, ``doc/`` después)»; `doc/project-management/continuity-plan.rst:481` «con pruebas bajo ``doc`` y ``doc``» | [H] En `1d129ac^` decían `docs/source/` (y `docs/source`). `1d129ac` las volvió circulares. `a40412b` corrigió tres frases de la misma clase y no estas. | Afirmaciones circulares. En la fila de condiciones del plan de continuidad, un dato registrado se altera (las pruebas eran bajo `docs/source` y `doc`). | Corregirlas en un commit de corrección como `a40412b`. En los registros (continuidad, matriz de aplicabilidad), restaurar el texto original con `docs/source`. |
| AUD-ABC-04 | Inconsistencia de referencia (origen `1d129ac`, no del lote) | `doc/standards/templates/business-rule.rst:98-99`, `decision.rst:119-121`, `experiment.rst:127`, `finding.rst:68`, `supplementary-requirement.rst:81-83`, `use-case.rst:184-185` | [H] Las órdenes de la «Medición documentada (2026-11-27)» se reescribieron de `docs/source/…md` a `doc/…md` en `1d129ac`. Esos `.md` ya no existen (convertidos), y patrones como `^| BR-` son sintaxis de tabla Markdown. El lote A conservó los bloques idénticos. | Una medición histórica que ya no es fiel a lo ejecutado ni reproducible. | Restaurar las órdenes tal como se ejecutaron (`docs/source/…`), o citarlas como `git show <sha>:docs/source/…`. |
| AUD-ABC-05 | Inconsistencia de referencia (introducida por `a40412b`) | `doc/standards/index.rst:802` | [H] La fila cita el alcance «objetivo ``doc/``» de gestión de configuración §9, representación RST §2 y la normativa. `a40412b` eliminó esa expresión de los tres. | Cita sin texto que la respalde. | Ajustar la celda (p. ej. «alcance de la raíz ``doc/``…») o marcarla como estado anterior. |
| AUD-ABC-06 | Defecto semántico menor (`a40412b`) | `doc/standards/index.rst:9` (`:Ubicación:`) | [H] «``doc/standards/``, dentro de la raíz documental ``doc/`` (trasladada desde ``docs/source/standards/`` …)». El participio concuerda con «raíz», pero la raíz se trasladó desde `docs/source/`; desde `docs/source/standards/` vino el directorio de normativa. | Procedencia imprecisa. | «``doc/standards/`` (trasladado desde ``docs/source/standards/`` en la 1.3.0, §76), dentro de la raíz documental ``doc/``». |
| AUD-ABC-07 | Incumplimiento de verificación por commit / evidencia insuficiente | `README.md` en `0a68203` y `708ccc5` | [H] `check_links` en el commit aislado: `627fee2` 0 rotos; `0a68203` rc=1, 1 roto (`doc/knowledge-base/index.md`); `708ccc5` rc=1, 3 rotos. `dec0081` corrige exactamente esos 3 (en `dec0081`, 0 rotos; en HEAD, los 13 enlaces del README resuelven). [D] El encargo afirma que cada lote pasó `check_links`; solo es cierto del árbol de trabajo, porque el README adaptado no entró en los commits B y C (lo declara el propio `dec0081`). | Dos commits intermedios no superan su verificación de forma aislada (bisección, reproducibilidad). | Sin reescribir la historia: registrarlo en el registro de ejecuciones y verificar en adelante sobre el contenido del commit o un clon limpio (§125), no sobre el árbol de trabajo. `dec0081` es correcto: 3 enlaces, mismos destinos convertidos. |
| AUD-ABC-08 | Mejora opcional | Textos de enlace que nombran `.md` convertidos: `work-product-model.rst:362, 1782, 1924, 1975, 2142`; `iteration-plan-e2.rst:440`; `t42-results.rst:7`; `iteration-plan-e1.rst:300`; `windows-validation-campaign.rst:391` | [H] Texto conservado literalmente; el destino es correcto. | Se muestran nombres de archivo que ya no existen. | Lo decide la coordinación; no es obligatorio. |
| AUD-ABC-09 | Mejora opcional (fuera de la población) | `README.md:46` «(Markdown con MyST)»; `tools/research/reference_inventory.py:15` (uso con `--output …kaupamex-inventory.md`) | [H] Texto desactualizado tras la conversión. | Orientación errónea. | Actualizarlos en su autoridad. |

## 4. Veredicto por lote

- **Lote A (`627fee2`): con pérdidas.** Hay 1 alteración de texto (AUD-ABC-01, `--reset-author`) y 13 literales que pierden la marca (AUD-ABC-02). El resto (tablas, enlaces, identificadores, `toctree`, código) se preserva.
- **Lote B (`0a68203`): sin pérdida de información.** Solo hay pérdida de presentación por límite declarado: 28 literales anidados (AUD-ABC-02). Las referencias de terceros siguen intactas. El commit aislado tiene 1 enlace roto en el README (AUD-ABC-07, corregido por `dec0081`).
- **Lote C (`708ccc5`): con pérdidas.** Hay 2 alteraciones de texto (AUD-ABC-01, `--playlist` y `--keep-waiting`) y 11 literales anidados (AUD-ABC-02). La matriz de cumplimiento se preserva por completo: filas, estados, evidencias, enlaces, población y métricas. El commit aislado tiene 3 enlaces rotos en el README (AUD-ABC-07).
- **`a40412b`:** las tres frases quedan correctas en el fondo. Es incompleto (AUD-ABC-03), deja una cita colgante (AUD-ABC-05) y tiene una imprecisión (AUD-ABC-06).
- **`dec0081`:** correcto; HEAD tiene 0 enlaces rotos en el README.

Por §89, A y C no deberían cerrarse sin corregir AUD-ABC-01 (3 líneas), o sin aceptarlo como decisión explícita. AUD-ABC-02 requiere aceptación explícita o corrección. AUD-ABC-03 y AUD-ABC-04 no proceden de la conversión, pero están en la población.

## 5. Limitaciones

- La comparación compara el HTML de Sphinx (MyST frente a RST) y el fuente; no cubre la representación de GitHub.
- La revisión visual es por muestreo (5 pares de capturas).
- Los metadatos ocultos (`docinfo` que Sphinx retira) no aparecen en el HTML. El texto de las cabeceras coincide palabra a palabra, así que no se ocultó ningún campo.
- AUD-ABC-01 en D–F solo se ha comprobado por búsqueda en el HTML de HEAD, sin comparar con su Markdown.

## 6. Cambios posteriores a la base auditada

- [H] Durante la auditoría, `/tmp/ehangor` avanzó de `2430545` a `d4ab588` (5 commits que no hice yo).
- [H] `0b96773` hace que el convertidor escape guiones, puntos suspensivos y comillas rectas de los literales dentro de una negrita. Su mensaje cita F-01 de la auditoría del lote F.
- [H] `d4ab588` cambia `--` por `-\-` en las 3 líneas de AUD-ABC-01 y en las de D–F.
- [I] Esto resolvería la alteración del texto de AUD-ABC-01, pero no la pérdida de la marca de literal (AUD-ABC-02). No he construido ni verificado `d4ab588`: el veredicto de arriba se refiere a `2430545`.

## 7. Evidencia durable

- Guiones: `/tmp/audit-abc-scripts/` (`html_compare.py`, `nested_code.py`, `structure_compare.py`, `compliance_compare.py`, `ids.py`, `excerpt.py`).
- Resultados: `/tmp/audit-abc-work/` (`html-{A,B,C}.json`, `ref-{A,B,C}.json`, `nested-{A,B,C}.json`, `cc-{A,B,C}.log`, `build-*.log`, `shots/*.png`).
- Construcciones: `/tmp/build130-audit-abc-{8b607bd,a40412b,0a68203,627fee2,708ccc5,abc}`.
- Worktrees retirados.
