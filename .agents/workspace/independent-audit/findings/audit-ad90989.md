# audit — Verification Agent (ehangor 1.4.0, §188–§192)

Configuración examinada: `analysis/product-vision-and-domain` @ `ad90989`
(worktree `/tmp/w140-audit`, detached, árbol limpio). Solo lectura; sin commits.
Fecha: 2026-11-28. No se auditó la matriz de cumplimiento (fuera de alcance).
No se usaron los informes de otros agentes como evidencia.

## Estado
- [hecho] Bloque A (metodológico), Bloque B (documental y técnico), Bloque C (alcance).
- [hecho] Siete gates sobre ad90989: EXIT=0 (log `/tmp/audit140-gates2.log`).
- Limitación propia: la 1.ª ejecución (`/tmp/audit140-gates.log`) dio `tests FAILED` solo
  por la guarda "REAL USER DATA CHANGED: created state/queue.sqlite3", causada por el
  auditor (ejecutó `ehangor diagnose` en el worktree mientras corrían las pruebas). Se borró
  `state/` (artefacto propio) y se repitió: 7/7 PASSED. No es un defecto del producto.

## Veredicto por bloque
- A metodológico: CONFORME CON DEFECTOS. Contenido sólido (autoridad clasificada,
  hipótesis marcadas, §49 y D-25..D-28 intactos, §225 dispuesto, Project/Collection no
  impuestos). Defectos indispensables: inconsistencia cruzada entre documentos tras la
  integración (QA140-01..03) y una cardinalidad inventada en un diagrama (QA140-04).
- B documental y técnico: CONFORME. Residuo §130 (QA140-07) no bloqueante.
- C alcance: CONFORME.

## Hallazgos

### Indispensables (corregir antes de publicar en develop)
QA140-01 — Inconsistencia de referencia / defecto semántico (alta).
  Criterio: §91, §112–§114, §189 «trazabilidad semánticamente válida».
  Evidencia: doc/requirements/traceability.rst §8 y §9 (escritos en 713059e, 22:36,
  antes de 944ffd0, 22:48; no reconciliados después):
  - l.983/l.1092 «OBJ-05 no recoge la organización» ↔ business-objectives.rst l.46 ya dice
    «organizar y procesar».
  - l.997/l.1096 «la fila de SH-07 dice que no tiene necesidades» ↔ stakeholders-and-needs
    l.111 (SH-07 → «NEED-11, en su parte de respeto de los controles»).
  - l.1100 «Capacidades sin necesidad: C02, C06, C12, C14» ↔ tabla de relaciones l.353,
    l.358, l.383 ya asigna C02, C12, C14 (solo C06 queda).
  - l.1005–1011 «Capacidades y procesos: ninguno cita al otro — No declarada» ↔
    processes.rst l.192–195 y l.270–273 (fila «Capacidades» de cada proceso).
  - l.1012–1018 «Procesos y conceptos: ninguna» ↔ domain-model.rst §4 (campo
    «Contexto: P1…» de cada DC, p. ej. l.552, l.569).
  - l.1104 «Contenido y Sitio solo tienen la definición del vocabulario» ↔ domain-model
    DC-01 (BR-32) y DC-02 (BR-01, BR-03, BR-41; UC-11).
  - l.1116 «BReq-07 ← OBJ-01 frente a NEED-07 → OBJ-05» ↔ stakeholders-and-needs l.380
    (NEED-07 → OBJ-01, OBJ-05).
  - l.1197 condición 5 «Modelo conceptual reconciliado (agente domain)» presentada como futura.
  Impacto: la cobertura y las condiciones para 1.5.0 se apoyan en hechos ya falsos.
  Esperado: reconciliar §8, §9 y §10 con el estado integrado.

QA140-02 — Inconsistencia + propuesta aplicada sin distinguirla de una aprobación (media).
  Criterio: §31, §32.7, §108, §189. Evidencia: business-objectives.rst §8 l.349 propone
  «para el Responsable» relacionar NEED-07 con OBJ-01 *o* aprobar un objetivo propio;
  944ffd0 aplicó la primera alternativa en stakeholders-and-needs l.380 sin registrar
  decisión ni marcarla como propuesta; objetivos §8 y business-requirements.rst l.197
  (BReq-07) siguen afirmando NEED-07 → solo OBJ-05.
  Esperado: marcar la relación como propuesta, o registrar quién la decide y actualizar
  objetivos §8 y BReq §4.1.

QA140-03 — Inconsistencia de estado (media).
  Criterio: §91, §32. Evidencia: domain-dictionary.rst §6 DV-11 (l.681–685), DV-13
  (l.691–695), DV-14 (l.696–700), l.562–563 y l.709 figuran abiertas pero ya están
  aplicadas: vision §12 encabeza «Resultado esperado»; work-product-model l.1144, l.1165,
  l.1174, l.1195; knowledge-base/index.rst l.35; documentation-strategy l.726;
  strategy-analysis §2 ya usa :ref:. domain-model A-06 (l.501) cita DV-11 como vigente;
  A-10 «Abierta» aunque vision §10.4 ya califica la procedencia.
  Esperado: actualizar el estado de DV-11, DV-13, DV-14, A-06 y A-10.

QA140-04 — Defecto semántico (media).
  Criterio: §83, §86, §138. Evidencia: doc/analysis/diagrams/
  domain-model-results-and-organization.puml `Collection "1" o-- "*" Content` y
  `Collection "1" o-- "*" Output`: el «1» junto a Colección afirma que cada elemento está en
  exactamente una colección; RC-24 (domain-model) dice «colecciones por elemento:
  pendiente» (Q1), igual que la nota del propio diagrama. Revisar con el mismo criterio
  RC-10 `Subscription "1" --> "*" Content` (evidencia insuficiente para decidir).
  Esperado: sin multiplicidad (o «*») en el extremo de la colección; regenerar el SVG.

### No indispensables
QA140-05 — Defecto semántico (baja). vision.rst §1 l.24 «la única parte implementada es
  la obtención desatendida» ↔ capabilities C07 «Operación desatendida: Sin implementar» y
  vision §7. Esperado: «obtención con cola persistente».
QA140-06 — Inconsistencia de referencia (baja). strategy-analysis.rst l.226 remite a
  «visión, §12» para la reconciliación de la propuesta §27; está en §13.2.
QA140-07 — Incumplimiento parcial de §130 (media-baja, optimización). Lector Markdown
  permanente: tools/documentation/markdown_reader.py, ramas Markdown en
  check_requirements_model / requirements_sources / check_compliance y 17 fixtures
  tests/tools/requirements/fixtures/markdown/doc/** + test_markdown_rst_equivalence, para
  documentos que ya no existen. Justificación parcial declarada (README.md, third_party).
  Esperado: retirar la rama Markdown de los verificadores o justificarla expresamente.
QA140-08 — Brecha de justificación (baja). vision §12 «Criterios vigentes (visión 1.0,
  conservados)» reescritos (sin Python → entorno de ejecución; README → guía; ffmpeg o
  deno → procesos auxiliares) sin registrarlo en §13.1 (cf. 7f88cfd:vision.rst l.183 y ss.).
QA140-09 — Mejora opcional. vision §5 (texto nuevo de la 2.0) «con un motor único y una
  cola persistente»: un mecanismo en la visión (§30); atenuado por ADR-0032.
QA140-10 — Mejora opcional. El comentario del .puml dice «borde discontinuo» para los
  candidatos; el SVG no tiene bordes discontinuos de clase (los 7 stroke-dasharray son
  relaciones). La leyenda RST usa la etiqueta «candidato», que sí aparece.
QA140-11 — Brecha de justificación (baja). stakeholder-requirements y work-product-model
  §27.3 aplican la alternativa (b), cuya premisa eran «necesidades elicitadas por
  interesado»; no hubo elicitación. Mitigado (hipótesis marcadas). Esperado: registrarlo.
QA140-12 — Bloqueo externo (informativo). La build gestionada no se ejercita de forma
  nativa (Linux; build win64): `diagnose` usa ffmpeg 6.1.1 del PATH; 4 pruebas de ffmpeg
  deseleccionadas (windows/network). Declarado en ADR-0039 l.75–76. No es defecto.

## Respuestas al §189 (evidencia)
- ¿Visión sin decisiones prematuras? Sí, salvo QA140-09: vision §9 «Modelo de organización»
  no impone nada; §11 remite las restricciones técnicas a ADR; §14 clasifica las afirmaciones.
- ¿Necesidades con fundamento? Sí: stakeholders-and-needs §1 (tres clases de fuente), §4
  (Evidencia/Validación); NEED-04..07 hipótesis; §7 validación pendiente.
- ¿Interesados reales o hipótesis? Sí: §2 SH-02 confirmado, SH-07 hipótesis, SH-08
  candidato; P-C..P-E hipótesis; sin perfiles demográficos (§3).
- ¿Objetivos como resultados? Sí: business-objectives §2 excluye RST/verificadores/
  PlantUML; §3 contrato; §5 sin cifras inventadas.
- ¿Capacidades justificadas? Mayormente: capabilities §2–§3; C06 sin necesidad (la
  trazabilidad dice 4: QA140-01); C19 candidata con decisión pendiente (vision §13.3).
- ¿Conceptos del dominio y no del código? Sí: domain-model §1, §2.2 (12 candidatos
  descartados), §8 comparación con el código.
- ¿Relaciones con significado? Sí (RC con tipo, clase y evidencia, §5); excepción QA140-04.
- ¿Nivel de abstracción? Adecuado: secuencia obtain-with-external-condition a nivel de
  análisis; el ciclo del job coincide con ehangor/jobs/job_lifecycle.py y
  PURGEABLE_STATUSES (FAILED no purgable).
- ¿Requisitos con procedencia? Sí para BReq §4.1 y StReq §2; la trazabilidad §9 reconoce
  UC-01..10 sin «Origen» (H-36).
- ¿Decisiones vigentes preservadas? Sí: business-model §3 sin líneas eliminadas respecto
  de 7f88cfd (15 días sin publicidad en todas; Android/iOS con publicidad o modalidad
  adquirida; Windows GUI y CLI sin publicidad, también 15 días; BR-49; BR-54); D-25..D-28
  con su descomposición intacta (§4) y solo análisis añadido (§4.1–§4.3, «no se elige
  ninguna alternativa»). BR §2, FR (salvo la ruta de ffmpeg autorizada por §142), UC y E3
  sin cambios de identidad.
- ¿Propuestas diferenciadas de aprobaciones? Sí en general (todos los OBJ/BReq/StReq son
  candidatos; «Nada de lo nuevo está aprobado»). Excepción: QA140-02. Las «Aprobada» de
  capabilities §2 se derivan de UC/SUP aceptados (verificado en SUP-I01..06).
- ¿Trazabilidad semánticamente válida? Los ids citados existen (NEED-01..12, SH-01..08,
  OBJ-01..05, BReq-01..07, StReq-01..08 con 07 declarado sin asignar, C01..C19, P1..P6,
  UC-01..43, BR-01..55, RC-01..34 con RC-31 declarado sin asignar, IN-01..13, H1..H9), pero
  las afirmaciones de §8/§9 están desfasadas (QA140-01).
- ¿Sin diseño técnico futuro? Sí: ADR-0039 es la resolución autorizada por §142; ningún
  mecanismo comercial nuevo (business-model §4.2 «Implementación: ninguna»).
- §225: domain-model §2.4 da disposición a los nueve conceptos (Project descartado como
  agrupación general / DC-22 candidato; Collection cualificado con alcance UC-40; Library,
  Workflow y Artifact descartados; Job cualificado; Execution candidato; Attempt propiedad;
  Media → Contenido).

## Bloque B — resultados
- RST: 0 .md en doc/ (git y disco). Markdown fuera de doc/: README.md, reference-material/
  (58), third_party/ffmpeg/SOURCE.md, fixtures de pruebas.
- Material de referencia: 58 blobs idénticos a queued-media-downloader d40f2d1 doc/reference/.
- predecessor-inventory: los 634 literales del .md (7f88cfd) están en el .rst (0 perdidos).
- MyST/Mermaid: fuera de pyproject (docs = furo, sphinx) y de conf.py (`extensions = []`);
  uv.lock sin myst ni sphinxcontrib-mermaid (markdown-it-py solo por rich); 0 `.. mermaid::`.
- PlantUML: 32 .puml / 32 SVG, 0 huérfanos, check_diagrams 0 problemas; 4 diagramas de
  doc/analysis rasterizados y revisados (resultados y organización, ciclo del job, contexto,
  procesos). Corrección E3 U13–U16 documentada en 5a6d850.
- Navegación/enlaces: check_links 0 rotos; check_toctree 185/185, 0 huérfanos; sphinx -W OK.
- Literales en el HTML: `--no-overwrites`, `--cookies-from-browser`, `retry --all-failed`,
  `--json` y `KILL_ON_JOB_CLOSE` intactos; sin «–» tipográfico.
- FFmpeg: git ls-files sin binarios; ningún .exe/.dll en el árbol (incluidos los ignorados)
  de /tmp/ehangor ni de los worktrees (third_party = 16K, solo SOURCE.md). Build en
  /root/.local/share/ehangor/ffmpeg/n9.0.2-…-win64-lgpl-shared (ruta real, sin enlaces).
  acquire_ffmpeg idempotente («already present and verified», EXIT 0). Precedencia
  ffmpeg_path → gestionada → PATH sin cambios (en el localizador solo cambió un comentario);
  composition_root solo cambia la carpeta (user_data_directory) y separa el manifiesto.
- Git: 63 commits 7f88cfd..ad90989, todos con autor Nestor Monroy y committer jcg-admin;
  0 trailers; asuntos ≤50, cuerpos ≤72, línea 2 en blanco; develop=7f88cfd=origin/develop,
  main=2409ffe=origin/main; 0 tags. El hook commit-msg rechaza Co-Authored-By (EXIT 1) y
  acepta un mensaje limpio (EXIT 0).

## Siete verificaciones (ad90989, árbol limpio) — EXIT=0
format, lint, types, architecture, requirements, docs, tests: PASSED.
requirements: 43 UC, 41 especificaciones, 133 FR, 137 criterios, 55 BR, 76 SUP, 28 D, 42 R;
compliance 689/689. docs: links 0 rotos; disposición 279/279, 0 problemas; 186 narrativos,
0 informes por versión; 32 PlantUML, 0 problemas; sphinx -E -W OK.
| Población | Total | Passed | Failed | Error | Skipped | Deselected |
| product | 569 | 554 | 0 | 0 | 0 | 15 |
| verifiers | 135 | 135 | 0 | 0 | 0 | 0 |
| governance | 206 | 206 | 0 | 0 | 0 | 0 |
| documentation | 222 | 221 | 0 | 0 | 0 | 1 |
| tools | 24 | 24 | 0 | 0 | 0 | 0 |
| test-infrastructure | 24 | 24 | 0 | 0 | 0 | 0 |
| TOTAL | 1180 | 1164 | 0 | 0 | 0 | 16 |
| (ffmpeg) | 12 | 8 | 0 | 0 | 0 | 4 |

## Bloque C — alcance (§216)
E3 sin iniciar (iteration-plan-e3: solo diagrama y literales; «ejecución no autorizada»);
código del producto: solo composition_root y comentarios de ffmpeg_discovery; sin GUI,
móvil ni campaña de Windows; FR/UC/BR sin renumerar; §49 intacto; las referencias de /tmp
no se modificaron (comparación por blobs). Roadmap §7: «ninguna replanifica E3».

## Trabajo restante
Corregir QA140-01..04 (asignar a requirements/business/domain/coordinador) y volver a verificar.

# Reverificación dirigida (§166, §191) — 1aa5cc4 (2026-11-29)
Worktree /tmp/w140-reaudit (detached). Gates lanzados: /tmp/reaudit140-gates.log.
18 commits ad90989..1aa5cc4: identidad correcta, 0 trailers, asuntos <=50, cuerpos <=72;
develop=7f88cfd, main=2409ffe (= origin), 0 tags.

## Estado de los hallazgos
| QA | Estado | Evidencia |
| QA140-01 | Resuelto | 055a07a: traceability §8 (cap↔proc y proc↔conceptos declaradas), §9 (C06 + C19; SH-07↔NEED-11; DC-01/DC-02), §10.5, §11.1 recuento 43 coherente (16+12+5+1+1+6+2) |
| QA140-02 | Resuelto | stakeholders-and-needs l.380 vuelve a OBJ-05 y remite la alternativa al Responsable (objetivos §8); objetivos §8, BReq-07 y traceability l.1116 ya coinciden |
| QA140-03 | Resuelto | dictionary DV-11/13/14 cerradas, DV-10 aplicada en visión/abierta en BR-46; domain-model A-06 y A-10 actualizadas |
| QA140-04 | Resuelto | .puml sin multiplicidad en el extremo de la colección (RC-24) ni de la suscripción (RC-10); RC-10 pasa a pendiente; población de RC pendientes 8->9; PNG revisado |
| QA140-05 | Resuelto | vision §1 «obtención con una cola persistente … reacción a condiciones externas aceptada y sin implementar» |
| QA140-06 | Resuelto | strategy-analysis l.226 -> :ref: visión §13.2 |
| QA140-07 | Resuelto | 88c328e: markdown_reader retirado; readme_reader solo enlaces/anclas de README.md; 17 fixtures .md eliminados; tools solo leen RST |
| QA140-08 | Resuelto | vision §12 y §13.1 registran la redacción sin nombres de herramientas |
| QA140-09 | Resuelto | vision §5 «conserva el trabajo pedido y lo retoma sin vigilancia» |
| QA140-10 | Resuelto | #F5F5F5;line.dashed por clase candidata; 12 dasharray en el SVG; bordes discontinuos visibles |
| QA140-11 | Resuelto (con RQA140-05) | stakeholder-requirements §Estado y §1 «Premisa no cumplida»; work-product-model actualizado (cbfb554) |

## Hallazgos nuevos
RQA140-01 — Inconsistencia de estado (media). Matriz: filas PARTIAL cuyo pendiente ya se hizo:
  I140-112 (traceability §8 corregida en 055a07a), I140-133 (inventario de 22 diagramas en
  documentation-strategy §24, 8a42e76), I140-173 (work-product-model §2/§5/§21/§23/§24/§26 en
  cbfb554). I140-180 sigue diciendo «sin sección de la 1.4.0 en 261d966» y continuity §13 ya
  existe (dbe3cf9). Esperado: veredicto y evidencia actualizados.
RQA140-02 — Inconsistencia (baja). Cabecera de la matriz «Última comprobación … sobre 261d966»
  mientras I140-130 cita 88c328e; la línea de cierre (l.9542) dice que I140-158 queda «abierto
  hasta su acción preventiva», pero §5.3 y agent-coordination §5 l.76 la dan aplicada («Resuelto»).
RQA140-03 — Inconsistencia (baja). continuity-plan §13.1 «Pendiente» incluye «la lectura de
  Markdown que aún aceptan dos verificadores en sus pruebas», retirada en 88c328e.
RQA140-04 — Brecha de justificación (media-baja). continuity-plan §13.2 «Determinación»: la parte
  «que no depende de hipótesis ni de decisiones pendientes» se identifica con UC-01 a UC-32, pero
  traceability §11.2 registra UC-32 dependiente de D-27 (pendiente) y reglas de UC-01..UC-10 con
  BRF-01/BRF-03 pendientes; el propio párrafo recomienda decidir antes la identidad de una BR que
  cambia de significado (§27.2), que afecta a todo el catálogo. Etiqueta «obtención desatendida»
  para UC-01..32 inexacta (incluye perfiles, configuración, actualización). La conclusión «no se
  inicia la 1.5.0» y «resultado condicionado» sí está justificada. Esperado: excluir UC-32 y
  los FR afectados por BRF pendientes, o declarar esa condición.
RQA140-05 — Defecto semántico (baja). stakeholder-requirements §1 «Premisa no cumplida» clasifica
  NEED-01 a NEED-03 como «declaradas», pero NEED-02 es «Observada» y NEED-01 «Declarada y
  observada» (stakeholders-and-needs §4; StReq-01/02 dicen «observada»).
RQA140-06 — Brecha de verificación (baja). third_party/ffmpeg/SOURCE.md tenía enlaces .md rotos
  en ad90989 que ningún verificador detectó (check_links solo examina README.md); 1aa5cc4 los
  corrige a mano, pero siguen sin verificador. Opcional: incluirlo o declararlo.

## Matriz (I140, AC-07, AC-08, I140-158, I140-130)
I140: 157 obligaciones + fila de §5.3; 128 SATISFIED, 14 PENDING, 10 PARTIAL, 4 NOT_VERIFIED,
1 NONCOMPLIANT. Ningún SATISFIED sin evidencia; ninguno con pendiente. Todos los PENDING y
PARTIAL tienen condición («Pendiente de la instrucción actual: …» o «Bloqueo real», I140-147b).
NOT_VERIFIED (08a, 149b, 163, 168) con indicio y causa. AC-07, AC-08: fuente, cita textual y
commits verificados (426c4f1..710a983, ad28525, d4e61aa, 0eed0f5). I140-130: SATISFIED
confirmado (myst/mdit fuera de pyproject y uv.lock; 88c328e). I140-158: hechos verificados
(b85271c, 4ebff10 ancestro de ebd01d4, índice 0039/0040 coherente, regla preventiva en
agent-coordination l.76); NONCOMPLIANT correcto como hecho consumado. Defectos: RQA140-01/02.

## Regresiones de ids cruzados
NEED->OBJ, NEED->BReq, NEED->StReq, StReq->NEED/BReq, BReq §4.1, objetivos §3, strategy §2,
processes §2 y visión §12: coherentes tras las correcciones. Sin regresiones.

## Siete verificaciones sobre 1aa5cc4 (árbol limpio) — EXIT=0
7/7 PASSED. requirements: 43 UC, 133 FR, 137 criterios, 55 BR, 76 SUP, 28 D, 42 R;
compliance 846/846; links 0; disposición 279/0; 186 narrativos; 32 PlantUML/0.
| product 569/554/15 desel | verifiers 117/117 | governance 201/201 | documentation 223/222/1 |
| tools 24/24 | test-infra 24/24 | TOTAL 1158/1142/16 desel | (ffmpeg) 12/8/4 |
0 failed, 0 error, 0 skipped. Diferencias respecto de ad90989: verifiers -18 y governance -5
(pruebas de lectura Markdown retiradas con 88c328e), documentation +1.
