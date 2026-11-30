# QA130 — Auditoría integral independiente de la 1.3.0 (§129–§131)

Configuración examinada: `0e2f2e1` (rama `docs/documentation-reorganization`), worktree desprendido
`/tmp/wt130-qa`, venv `/tmp/venv130-qa`. Solo lectura: ningún commit; cada anulación se restauró con
`git checkout` y el árbol quedó limpio (`git status --short` vacío). [H] = hecho comprobado (orden y
resultado), [D] = declaración de un artefacto no reproducida, [I] = hipótesis.

## 1. Resumen

- [H] El objetivo de la 1.3.0 está cumplido en lo auditado: `doc/` es la única raíz; no hay `docs/`;
  178 documentos propios en RST; las 59 excepciones Markdown y los JSON/CSV/TXT/config tienen
  disposición válida (`document_disposition`: 263/263, 0 problemas); la construcción con `-E -W`
  termina con 0; 237/237 documentos alcanzables; las siete verificaciones terminan con 0; el producto
  conserva 561 pruebas y `git diff b257475 0e2f2e1 -- ehangor` está vacío.
- [H] **Lotes D y E: sin pérdidas.** El texto visible del sitio, los enlaces (mismo destino y, en las
  anclas, el mismo encabezado), Mermaid, tablas y listas coinciden con el Markdown de `006b9ac^` y
  `5c38f45^`. Las únicas diferencias son la forma de campos de la cabecera, el límite declarado de los
  literales dentro de negrita/cursiva/enlace (se pierde el formato de código, no el texto) y ediciones
  deliberadas posteriores identificadas por commit.
- [H] Poblaciones iguales en `1d129ac` y `0e2f2e1` (43 UC: 38 aceptados, 3 candidatos, 2 sin
  especificación; 41 básicos; 310 alternativos; 86 de excepción; 213 pasos; 55 BR; 76 SUP; 133 FR;
  28 D; 42 R; 137 criterios; 48 contratos de tipo). `requirements_sources` 1d129ac↔0e2f2e1:
  `EQUIVALENT` sobre el RST **versionado** (no solo sobre la reconversión de la evidencia).
- [H] La evidencia `rst-conversion-comparison.json` se reproduce (mismos bloques, modelo y 53 aceptadas,
  `EQUIVALENT`), salvo que la descripción no dice que se excluyó `predecessor-inventory.md` (QA130-05).
- No hay defectos que impidan el objetivo, regresiones ni pérdidas. Hallazgos: 2 inconsistencias de
  autoridad (QA130-01, QA130-02), 1 defecto estructural de un verificador nuevo (QA130-03), 4
  inconsistencias/evidencia menores y 1 mejora opcional; además, 5 obligaciones con estado desfasado.

## 2. Hallazgos

| Id | Clase (§28) | Severidad | Archivo / línea | Evidencia | Corrección propuesta |
|---|---|---|---|---|---|
| QA130-01 | Inconsistencia de referencia (autoridad normativa desfasada) | Media | `doc/standards/rst-representation.rst` §16, líneas ~322–400 (columna «Estado»), ~405–490 (columna «Evidencia»), 365 | [H] La tabla «Definición» del §16 mantiene R1, R2, R3, R6, R15 como «Pendiente: el lector RST no impone su forma» y R8 como «Pendiente: DN-08»; la tabla «Verificación» da R1 «Automática (candidata)» y once filas «Sin documentos RST». Pero `tools/documentation/rst_standard.py` comprueba R1, R2, R3, R6 y R15 en el gate `docs`; el inventario de mecanismos §15.2 las da por «Automática integrada (gate docs)»; DN-08 está «Resuelta técnicamente» (`standards/index.rst` §11) y el propio estándar, línea 197, dice «Decidido». Hay 178 `.rst`. I130-64 e I130-108 citan este §16 como autoridad del significado. | Actualizar estados, método y evidencia de R1, R2, R3, R6, R8, R14, R15 en el §16 con lo ya medido (inventario §15.2; modelo de verificación §13.3, N12–N16), conservando el recuento histórico de `982765d` como antecedente. Corresponde al responsable de normativa. |
| QA130-02 | Inconsistencia de referencia (vista generada desfasada) | Baja | `doc/engineering/document-disposition.rst`, filas de `architecture/00-vocabulary.rst`, `compliance-matrix.rst`, `configuration-management.rst`, `rst-representation.rst` y dos más (líneas 291, 1018, 2266, 2516, 3637–3638, 3720) | [H] `document_disposition --data … --output doc/engineering/document-disposition.rst` reescribe 7 celdas medidas (entrantes, salientes, dependencias): p. ej. vocabulario 23→24 entrantes; `configuration-management` 14/10→15/11; dependencias «—»→`tools/documentation/document_disposition.py`, `scripts/windows/validation_campaign.ps1`, `tools/documentation/rst_reader.py`. El gate solo ejecuta el modo de comprobación (sin `--output`), así que no lo detecta. [I] Causa: commits posteriores (`0725493`, `44ae128`, `0e2f2e1`) no regeneraron la vista. | Regenerar la vista con la orden del docstring en un commit propio. Opcional: que el gate compare la vista con su regeneración, como hacen `check_requirements_model` y `check_compliance`. |
| QA130-03 | Defecto estructural (control evitable) | Media-baja | `tools/governance/compliance_noncompliance.py:96-97` | [H] `noncompliance_problems` devuelve `[]` si no hay tabla («la tabla es opcional»). Control: borrar el bloque entre `.. compliance-noncompliance:start` y `:end` de la matriz real → `check_compliance`: «compliance matrix: OK», rc=0, con I100-33, I111-89b e I121-30 en `NONCOMPLIANT` sin registro. Borrar solo el registro I121-30 → rc=1 (detectado). | Exigir la tabla cuando alguna obligación sea `NONCOMPLIANT` (problema «NONCOMPLIANT without a noncompliance record» también sin tabla) y añadir la prueba negativa. Afecta a I130-106. |
| QA130-04 | Inconsistencia de referencia | Baja | `doc/conf.py:1-13` (docstring) | [H] Dice «Los documentos son Markdown (MyST)… hoy la raíz no tiene ningún `.rst`»; hay 178 `.rst` y 59 `.md`. | Reescribir el docstring: RST canónico; MyST solo para los 58 Markdown de terceros y el inventario del predecesor (inventario de mecanismos §15.6). |
| QA130-05 | Evidencia insuficiente (reproducibilidad parcial) | Baja | `doc/quality/experiments/rst-conversion-comparison.json`, campo `description` | [H] Al reconvertir `1d129ac` con `convert_markdown` (sin `--paths`) y comparar según la orden de la descripción: `EQUIVALENT`, 70 694 bloques, mismo modelo, mismas 53 aceptadas, pero 179 conversiones frente a 178: la descripción no dice que `project-management/succession/predecessor-inventory.md` quedó sin convertir ni da la orden de conversión. Además, la evidencia compara una **reconversión**, no el RST versionado (lo cubre esta auditoría: reconversión ↔ `0e2f2e1` solo difiere en los documentos editados después, §4). | Añadir a la descripción la orden de conversión con sus `--paths` (o la exclusión del inventario del predecesor). |
| QA130-06 | Inconsistencia de referencia (texto de enlace) | Baja | 23 roles `:doc:`/`:ref:` cuyo texto visible nombra el antiguo `.md` (D/E: `engineering/development-case.rst` 9, p. ej. línea 91 «windows-validation-campaign.md»; `business/business-model-and-case.rst` 2; `engineering/yt-dlp-update-procedure.rst:8`; `architecture/decisions/adr-0014-…rst` 1; resto en otros lotes) | [H] `grep -rnoE ":(doc\|ref):\`[^\`<]*\.md[^\`<]*<[^>]+>\`" doc --include=*.rst` → 23. El destino es correcto; el texto se conservó del original. | Mejora conveniente, sin bloqueo: sustituir el nombre de archivo por el título o el `.rst` en un commit de corrección semántica separado. |
| QA130-07 | Mejora opcional | Informativa | Mecanismo de diagramas | [H] `doc/` tiene 0 fuentes `.puml`: el mecanismo está cualificado (render byte a byte igual a la fixture, controles) pero sin uso real; DN-08 lo prevé («los modelos UML formales candidatos se sustituyen uno a uno»). | Ninguna en la 1.3.0 (no ampliar alcance). |
| QA130-08 | Evidencia insuficiente (estado de obligaciones) | Baja | `doc/project-management/compliance-matrix.rst`: I130-66, I130-106, I130-107, I130-128 | Ver §7: evidencias redactadas sobre `d1e0363` que ya no describen `0e2f2e1`. | Actualizar estado y evidencia (§7). |

Observaciones sin hallazgo: [H] dos menciones de «un asistente de IA» (`adr-0023…rst:15`,
`development-case.rst:449`) existen desde antes de la 1.3.0 (`git grep … b257475`) y no nombran a
ningún asistente: contenido preservado, no infracción. [H] Dos pruebas del producto `skipped` en este
worktree (`test_managed_ffmpeg_build.py:135,140`: «the managed build was not obtained»): la build de
FFmpeg no está versionada y no existe en un worktree nuevo; las 561 se recogen.

## 3. Veredicto de los lotes D y E

**D (`006b9ac`, 15 documentos) y E (`5c38f45`, 58 documentos): APROBADOS, sin pérdidas.**

Método independiente del comparador del equipo (además de reejecutarlo):

1. [H] `compare_conversion` `lot^`→`lot`: D = las 6 diferencias aceptadas del lote + 80 celdas de la vista
   de disposición regenerada en el mismo commit (`CONVERT`→`CONVERTED`, `.md`→`.rst`, recuentos);
   E = exactamente las 17 aceptadas del lote (`/tmp/ev130/lots/E-compare.json`).
2. [H] Construcción Sphinx de `006b9ac^`, `006b9ac`, `5c38f45^` y `0e2f2e1`; comparación del texto
   visible del `<article>` (multiconjunto de palabras, sin insertar separadores) y de los enlaces
   normalizados, más resolución de cada `#ancla` al encabezado destino:
   - E (`5c38f45^` → `0e2f2e1`): 0 páginas con diferencias de texto, 0 de enlaces, 0 de anclas.
   - D (`006b9ac^` → `006b9ac`): solo la vista de disposición (datos de conversión esperados).
   - D (`006b9ac^` → `0e2f2e1`): además, `development-case`, `documentation-strategy`,
     `mechanism-inventory`, ediciones deliberadas de `2430545`, `1b17135`, `d1e0363`, `0e2f2e1`.
3. [H] Recuento de etiquetas HTML y fuentes Mermaid: Mermaid idéntico (14 diagramas en E); tablas,
   filas y celdas iguales; diferencias solo en `ul/li/strong`→`dl` (cabecera como campos) y en
   `code`/`em` (literales o cursivas dentro de negrita, enlace o cursiva: límite declarado; p. ej.
   `01-architecture` 153→127 `<code>`, `adr-0029` 240→225) sin cambio de texto.
4. [H] Reconversión fresca de `1d129ac` ↔ RST versionado: en D/E solo difieren `document-disposition`,
   `mechanism-inventory`, `documentation-strategy`, `development-case` (ediciones deliberadas); ningún
   ADR, documento de negocio, producto o análisis difiere.
5. [H] Rayas: ningún `<strong>` del sitio contiene raya seguida de letra salvo `E1–E3` (raya ya presente
   en el Markdown de `1d129ac`); las rayas sueltas «—solo», «—sin»… son incisos del original (el texto
   de D/E es idéntico al de la línea base).

## 4. Preservación global (§122, §148)

| Población | `1d129ac` | `0e2f2e1` | Orden |
|---|---:|---:|---|
| UC / especificaciones | 43 / 41 | 43 / 41 | `check_requirements_model` |
| Aceptados / candidatos | 38 / 3 | 38 / 3 | `Sources.use_cases()` (script propio) |
| Básicos / alternativos / excepción | 41 / 310 / 86 | 41 / 310 / 86 | ídem |
| Pasos / FR / criterios | 213 / 133 / 137 | 213 / 133 / 137 | `check_requirements_model` |
| BR / SUP / D / R | 55 / 76 / 28 / 42 | 55 / 76 / 28 / 42 | ídem |
| Tipos con contrato (campo 21) | 48 | 48 | `grep -c "^21\. \*\*Ejemplo"` en el modelo de productos de trabajo |
| Representación de requisitos | — | `EQUIVALENT` | `requirements_sources --root t-1d129ac --compare-root wt` |
| Obligaciones | — | 689 | `check_compliance` |

Reproducción de la evidencia: §2, QA130-05.

## 5. Verificaciones

| Orden | Resultado |
|---|---|
| `run_checks --record /tmp/ev130/qa130-checks.json` | rc=0; format, lint, types, architecture, requirements, docs, tests = 0; `commit` 0e2f2e1, `worktree_clean` true |
| Poblaciones de pruebas | producto 561 (544 ok, 2 skipped por FFmpeg no obtenido, 15 deseleccionadas); verificadores 135; gobernanza 204; documentación 257 (1 deseleccionada); herramientas 19; infraestructura 24; total 1200 (1182 ok) |
| `check_requirements_model --write`, `check_compliance --write` | sin cambios (`git status` vacío) |
| `document_disposition --data …` / `--output` | 263/263, 0 problemas / reescribe 7 celdas (QA130-02) |
| `check_toctree --root doc` | 0 rotas, 0 huérfanos, 237/237 |
| `check_links`, `check_report_identity` | 0 rotos (11 de terceros) / 0 informes por versión |
| `sphinx-build -E -W --keep-going` | rc=0 |
| `git diff b257475 0e2f2e1 -- ehangor` | vacío |
| Mensajes `b257475..0e2f2e1` con `check_commit_message.py` | 60/60 válidos |
| Identidad | 60/60 autor Nestor Monroy, committer jcg-admin (direcciones de las reglas); 0 tags; `main`=`origin/main`=`2409ffe`, `develop`=`origin/develop`=`b257475` |
| Merges (5) | todos sin conflicto (`git merge-tree` limpio) y su árbol es igual al de la fusión automática; G19 no aplica |
| Restricciones | sin `docs/`, `.ehangor/`, `report-1-3-0.*` ni matrices por instrucción; sin directorios vacíos versionados; `scripts/` solo cambia un comentario; requisitos y estados iguales (E3, móvil, Windows sin iniciar) |
| Reutilización | `grep -rniE "unlicensed\|no se cop\|sin copiar" doc tools`: cada coincidencia es contextual, de terceros o antecedente marcado (p. ej. `thyrox-analysis.rst:345`, `check_toctree.py:41`); procedencia kaupamex comprobada línea a línea (`prerender_plantuml.py` 56–75 y 237–251, `plantuml_cached.py` 78–86; las 3 SVG de error versionadas en `8fa9ef9` existen); `doc/Makefile` = plantilla `Makefile.new.jinja` de Sphinx 8.2.3; ningún código cita `/tmp/{thyrox,kaupamex-docs,sphinx,queued-media-downloader}` (las 8 menciones en `doc/` son evidencia); los cuatro clones limpios en sus commits |
| Diagramas | JAR en caché con SHA-256 `71972b58…463e` = fijado; `render_diagrams` de la fixture → SVG idéntico byte a byte a `fixtures/valid/job-queue.svg`; `check_diagrams`: imagen de error → rc=1; texto «An error has occured» inyectado con sello intacto → rc=1; fuente cambiada → rc=1 (sello) |

## 6. Controles de anulación (§123)

| Mecanismo | Anulación | Fallo observado | Restauración |
|---|---|---|---|
| Escape tipográfico del convertidor (`0b96773`) | `TYPOGRAPHIC = re.compile(r"(?!x)x")` | `test_inline_code_inside_bold_keeps_its_dashes_on_the_site` falla (1 failed, 18 passed) | `git checkout`; 19 passed |
| `CONVERTED` en la disposición (`8b607bd`/`17e7cc3`) | validación de `CONVERTED` sustituida por `pass` | `test_the_conversion_must_agree_with_the_target[…CONVERTED…]` falla; los datos reales siguen sin problemas (correcto: todas las filas son válidas) | `git checkout`; 19 passed |
| Detección de imágenes de error PlantUML (`3283e54`/`9a2e5e7`) | `ERROR_MARKERS = ()` | 6 pruebas fallan (`check_diagrams`, `plantuml`, `render_diagrams`) | `git checkout`; 72 passed |
| Registros de incumplimiento (`e81fd15`) | condición «without a noncompliance record» anulada | `test_a_noncompliance_without_its_record_fails[docs/source]` y `[doc]` fallan | `git checkout`; 175 passed. Control adicional: QA130-03 |

## 7. Obligaciones cuyo estado propongo cambiar

Muestreo (§104–§109): verificadas contra artefactos 40 filas I130 `SATISFIED` (03, 06, 07a, 33, 34,
37, 39, 50, 52, 53, 57, 58, 65, 70, 73, 74, 75, 76, 77, 79, 80, 84, 85, 88, 90, 91, 92, 93,
94, 95, 96, 98, 109, 110, 114, 115, 116, 121, 124, 157b): su evidencia se sostiene en `0e2f2e1`
(con QA130-04 para I130-73 y QA130-01 para I130-64). AC-05 y AC-06 (§4.2) son coherentes con la
disposición vigente y conservan los veredictos anteriores. Tabla §5.3: I100-33, I111-89b, I121-30 con
las doce columnas; la afirmación de I121-30 sobre ramas disjuntas es cierta (`git diff --name-only`
por rama: ninguna rama de agente toca la matriz, el plan, el registro de ejecuciones ni el de ramas).

| Obligación | Actual | Propuesto | Motivo |
|---|---|---|---|
| I130-66 | `PARTIAL` | `SATISFIED` | `0e2f2e1` añadió el inventario de mecanismos §12.6 con los 17 tipos documentales, su clase y lote (17 filas). |
| I130-106 | `PARTIAL` | `PARTIAL` (evidencia nueva) → `SATISFIED` tras QA130-03 | La evidencia dice que «I121-30 no figura» y faltan columnas: en `0e2f2e1` figuran los tres con acción preventiva, resolución y aplicabilidad, y `check_compliance` los comprueba; queda la evasión por borrado de la tabla. |
| I130-107 | `PENDING` (sin evidencia) | `SATISFIED` (o `PARTIAL` si el coordinador lo prefiere) | La matriz ya registra la decisión (fila de I111-90, línea ~4634: agregado conocido, no afecta al trabajo actual) y la 1.3.0 se registró dividida (07a/07b, 08a/08b, 09a/09b, 26a/26b, 157a/157b). |
| I130-128 | `PARTIAL` | `SATISFIED` cuando se registre esta auditoría | Faltaban D y E; esta auditoría los cubre (§3) sin pérdidas. |
| I130-129 | `PENDING` | `PARTIAL` | Auditoría integral hecha (este documento); §130 exige corregir QA130-01/02/03 y reverificar antes de `SATISFIED`. |
| I130-64 | `SATISFIED` | sin cambio, condicionado a QA130-01 | Los atributos están en el inventario §15.2; la autoridad de significado (§16 del estándar) contradice sus estados. Si no se corrige QA130-01, `PARTIAL`. |

Las demás `PARTIAL`/`PENDING` de la I130 (125–127, 130–131, 136–138, 146–155, 157a, 08b) dependen
de la publicación, del clon limpio o de la respuesta final: son coherentes con el estado de `0e2f2e1`.

## 8. Límites

- La comparación HTML es por multiconjunto de palabras por página: detecta pérdida o adición de texto
  y no el orden dentro de una página; el orden lo cubren `compare_conversion` (secuencia de bloques)
  y la comparación reconversión↔versionado.
- `execution-register.rst` no se pudo comparar con `compare_conversion` («cell with blocks»; está en el
  lote C, fuera del muestreo D/E).
- No se hizo un clon limpio (§125: pendiente del coordinador, I130-125).
