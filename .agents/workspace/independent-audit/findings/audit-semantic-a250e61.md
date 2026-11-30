# Auditoría semántica y de gobierno — ehangor 1.4.2 (QA142-S)

Auditor independiente, solo lectura. Rama research/model-resources-and-native-integration,
HEAD a250e61, base 3a96c90. Árbol propio: /tmp/w142-audit-sem (detached a250e61).

## Hito 1 — alcance y coordinación (datos git)
- git diff --name-only 3a96c90..a250e61: 30 archivos, todos bajo doc/. Sin pyproject/uv.lock,
  sin código, sin binarios (numstat sin "-"), sin .md, sin Mermaid nuevo (8 apariciones = menciones
  de la prohibición en textos de estado).
- document-disposition.rst cambia en 3 commits (f797d18, 541c955, a250e61), todos de coordinación
  en first-parent, no merges; 0 commits de agentes. Con --full-history: 6 (incluye 3 merges que la
  heredan). Histórico 37c76d4..3a96c90: 25 (16 no-merge + 9 merges), 26 con csv.
- merge-log: forbidden-touched se imprime ANTES de la línea del agente → continuity-plan tocado por
  decisions (b89ecd6), reference-inventory+risk-list por inventory, compliance-matrix por obligations.

## Hito 2 — verificaciones hechas (sin hallazgo)
- Commits 3a96c90..a250e61: 50, asuntos ≤50, cuerpos ≤72, sin trailers ni nombres de asistentes,
  identidad autor/committer conforme. 15 merges sin resolución manual (git show --cc vacío).
- Recuentos históricos de la vista verificados: 18 (37c76d4..1f3500a, agent-coordination §5), 22
  (..a9ff759, I141-124b), 25 (..3a96c90); todos con merges; 11/13/16 sin merges.
- 24ef86f: 2 PENDING→SATISFIED (I141-144c, I141-145) con comprobación reproducible
  (develop=origin/develop=3a96c90, 37c76d4 antecesor: verificado); 4 PENDING→NOT_VERIFIED (no favorables);
  I141-124b sigue NONCOMPLIANT/Abierto. Asiento legítimo.
- on-device §19.2/§19.4: rutas de ehangor citadas verificadas (job_kind.py:6-10, failure_reason.py:6-17,
  run_queue.py:174-192 y 245-260, worker_loop.py:70-88 y 122, process_worker_pool.py:312-327,
  tests …:166, test_job_lifecycle.py:37/48, test_sqlite_job_store.py:315) y OGAM 25ed01f
  (modelResidency/index.ts:141-153, whisperService.ts:111-118). La reconsideración conserva disposición
  anterior, evidencia, fundamento, impacto y nueva disposición (§162). Sin cobertura por similitud.
- continuity §15.1: D141-01..09 con los 16 elementos del §143 cada una; todas «Preparada; pendiente».

## Hallazgos (borrador progresivo)
- S-A: capabilities §15.3 (l.1412-1442), domain-model (l.1121, 2483, 2561, 2717), traceability l.2389 citan
  "hallazgos O-04/O-06/O-07/O-08, X-01 del agente retrieval": IDs que solo existen en
  /tmp/ctx142/findings/retrieval.md; la autoridad integrada search-and-retrieval-analysis.rst usa SR-01..SR-17.
- S-B: multiplatform §16.3 «llama.cpp compila en las cinco» con evidencia SmolChat/llama.rn/VBP (Android, iOS;
  VBP iOS/macOS/Linux no mantenidos): Linux y macOS sin evidencia en referencias → afirmación multiplataforma
  sin sustento.
- S-C: reference-inventory l.3097-3099 «Componentes con licencia verificada (§144) = 33» incluye 13 Declaradas,
  1 sin declarar y 4 UNVERIFIED; solo 15 Inspeccionadas.
- S-D: evidencia «Ejecutado» sin persistencia: playback §14.6 (E1..E9, base de D141-02/03) y FTS X-01
  (search §… l.495) solo en /tmp/exp142 (desechable); asr/qwen3/model2vec sí tienen JSON.
- S-E: execution-register RUN-1.4.2 «Coordinación» afirma que los frentes no tocan inventario, matriz,
  continuidad, riesgos y solo lista ola 1; ola 2 delegó en exclusiva continuity→decisions,
  inventario+riesgos→inventory, matriz→obligations, sin registro.
- S-F: Q13 «resuelta en parte» por BR-55(1) (aprobada solo en orientación) y por «flujos básicos aceptados de
  UC-33..35, 37, 38» donde el User elige modelo/motor «incluido un proveedor configurado»: UC-37 y UC-38 paso 1
  no eligen modelo/motor; el proveedor está en precondiciones.

## HALLAZGOS QA142-S (definitivos, sobre a250e61)

QA142-S-01 · Media · trazabilidad/atribución
  Archivos: doc/analysis/capabilities.rst:1412,1422,1427,1442; doc/analysis/domain-model.rst:1121,2483,2561,2717;
  doc/requirements/traceability.rst:2389; doc/analysis/domain-dictionary.rst:806 («hallazgos del agente retrieval»).
  Evidencia: citan «hallazgos O-04, O-06, O-07, O-08 y X-01 del agente retrieval». Esos IDs solo existen en
  /tmp/ctx142/findings/retrieval.md (l.43-66, 165), fuera del repositorio. La autoridad integrada
  search-and-retrieval-analysis.rst usa SR-01..SR-17 (O-04≈SR-03, O-07≈SR-04, X-01≈SR-13; O-06 y O-08 sin fila SR).
  Corrección: sustituir por :doc:/ref a search-and-retrieval-analysis con su SR-NN o sección; para O-06/O-08
  citar la sección del documento integrado (o añadir filas SR) — nunca IDs de trabajo de un agente.

QA142-S-02 · Media · interpretación / decisiones (§166)
  Archivos: doc/analysis/domain-model.rst:2573 (Q11), 2651 (Q13), 2334; doc/project-management/continuity-plan.rst:1249-1251 (D141-08).
  Evidencia: (a) Q11 «resuelta en parte» por BR-53 (D-22), regla de reemplazo de ARCHIVOS existentes (UC-02 A18,
  UC-03 A7), extendida a revisiones de resultados derivados: extensión interpretativa presentada como decisión vigente.
  (b) Q11 y Q13 se apoyan en BR-55, «Aprobada en su orientación; condiciones por operación por cualificar»
  (business-rules.rst:313) sin decirlo. (c) Q13 atribuye a los «flujos básicos aceptados de UC-33 a UC-35, UC-37
  y UC-38» que el User elige modelo o motor «incluido un proveedor configurado»: el paso 1 de UC-37 (voz) y UC-38
  no eligen modelo/motor y el proveedor aparece solo en precondiciones; traceability §13.1 califica de inferencia
  considerar aceptada una precondición.
  Corrección: Q11 → la parte BR-53 como «inferencia (extensión de D-22 a revisiones), por decidir»; Q11/Q13 →
  añadir «BR-55 aprobada solo en su orientación»; Q13 → limitar a UC-33..UC-35 paso 1 y marcar el proveedor como
  inferencia desde precondiciones. Reflejar lo mismo en la fila D141-08.

QA142-S-03 · Media · falsa compatibilidad multiplataforma
  Archivo: doc/knowledge-base/research/multiplatform-organization-analysis.rst:1236.
  Evidencia: «Sí: llama.cpp compila en las cinco (cada referencia lo integra en su cadena)» con evidencia SmolChat
  (Android), llama.rn (Android/iOS), VoiceBlueprintPro (Windows/Android; iOS, macOS, Linux «no mantenidos»,
  voiceblueprintpro-analysis.rst:36,129; su Package.swift no declara llama, l.654). Linux y macOS sin evidencia
  en referencias; nada ejecutado.
  Corrección: «Sí en Android e iOS (Inspeccionado: SmolChat, llama.rn) y Windows por VBP (Inspeccionado);
  Linux y macOS: Declarado por llama.cpp, no comprobado en las referencias».

QA142-S-04 · Media · licencias generalizadas (métrica)
  Archivo: doc/knowledge-base/research/reference-inventory.rst:3096-3099.
  Evidencia: «Componentes con licencia verificada (§144): 33», cuya composición declara 15 Inspeccionadas,
  13 Declaradas/por SHA-256, 1 sin declarar y 4 UNVERIFIED. Solo 15 están verificadas en sentido propio.
  Corrección: renombrar a «Componentes con licencia registrada: 33» y desglosar «verificadas (Inspeccionado): 15».

QA142-S-05 · Baja · licencia generalizada por familia
  Archivos: doc/project-management/continuity-plan.rst:1482; reference-inventory.rst:2763.
  Evidencia: «toda la familia NLLB-200 publicada lo es [no comercial]» / «en la familia NLLB-200» con tres revisiones
  comprobadas (600M, distilled-1.3B, 3.3B; decisions.md:17-18). §139 y la propia recomendación de D141-06
  exigen evaluar por modelo exacto y revisión, no por familia.
  Corrección: «las tres revisiones comprobadas (…) declaran cc-by-nc-4.0; el resto de la familia no se comprobó».

QA142-S-06 · Media · evidencia «Ejecutado» no persistida
  Archivos: multimedia-playback-analysis.rst:1334-1381 (§14.6, E1-E9; base de D141-02 y D141-03, continuity
  §15.1); search-and-retrieval-analysis.rst:495 (X-01/SR-13, base de F-06 en capabilities §15.3).
  Evidencia: resultados solo en /tmp/exp142/playback y /tmp/exp142/retrieval («desechables»); no hay JSON en
  doc/quality/experiments, a diferencia de asr-cpu-comparison, qwen3 y model2vec.
  Corrección: incorporar JSON estructurado pequeño (órdenes, SHA-256 de entradas/salidas, versiones, resultados
  por ensayo) o rebajar la etiqueta a «Ejecutado (evidencia no versionada)».

QA142-S-07 · Media · coordinación: exclusividad y registro (§167)
  Archivos: doc/project-management/execution-register.rst:544 (RUN-1.4.2, Coordinación);
  agent-coordination.rst §5; /tmp/ctx142/research.md («PROHIBIDO en tus commits …»).
  Evidencia: la ola 2 delegó en exclusiva continuity-plan a decisions (b89ecd6), reference-inventory y risk-list a
  inventory (0712c41, c762eb5, 6a7934f, 75fde6a) y compliance-matrix a obligations (4467ed4) (merge-log;
  findings decisions.md:4, inventory.md:4, obligations.md:4). La coordinación editó esas mismas autoridades
  en la misma ejecución (continuity: 541c955, 91d0284, a250e61; matriz: 24ef86f, a250e61; inventario/riesgos:
  541c955, a250e61) → dos responsables por autoridad frente a «un único responsable … por ejecución». Fue
  secuencial y sin conflictos (15 merges con --cc vacío), pero RUN-1.4.2 sigue diciendo que los frentes no tocan
  esas autoridades, solo lista la ola 1 e «Incidencias: se completa durante la ejecución».
  Corrección: registrar en RUN-1.4.2 la ola 2, la tabla de propietarios con ventana temporal (agente, commits,
  intervalo) y la excepción a research.md; o bien aplicar las propuestas por la coordinación en lugar de delegar.

QA142-S-08 · Media · commits que mezclan regeneración con cambios semánticos
  Commits: 541c955 (vista + 2 «cross-front corrections» en linked-device y off-grid, cambios en inventario,
  riesgos, continuidad, qualification, smolchat); a250e61 (vista + continuity +90, matriz 80 líneas, R-45/R-42,
  D141-07, qualification).
  Evidencia: common.md «Commits por responsabilidad; no mezcles cambios semánticos con transformaciones físicas».
  Corrección (para lo siguiente; no reescribir historia): un commit para filas CSV + regeneración de la vista y
  commits separados para correcciones semánticas y asientos de la matriz.

QA142-S-09 · Media · puntos intermedios con gate docs en rojo
  Evidencia (git, por first-parent): 13 de 20 commits de la línea de integración contienen documentos nuevos sin
  fila de disposición (4a50bf7..fc91f2a: 1→8 filas; 4889794..2f4ea29: 2; 57e6ed1: 2). La matriz solo lo asienta para
  dd03102 (I142-151b). Es el coste del agrupamiento «una regeneración por punto de integración».
  Corrección: integrar cada ola en una rama local de integración y avanzar la rama de investigación solo tras la
  regeneración (o `git merge --no-commit` + filas en el mismo commit); registrar el coste en I142-151b.

QA142-S-10 · Baja · enunciados obsoletos tras la integración
  inference-qualification-analysis.rst:2017 («el documento no existe aún en la rama de integración … se cita por
  ruta»; ya enlazado con :doc:); local-ai-applications-analysis.rst:1537 («Corrección pendiente en otra autoridad
  (no aplicada aquí)»; ya aplicada en linked-device-execution-analysis.rst:197); linked-device-execution-analysis.rst:777
  («no se modifica aquí; … propuesta»; ya aplicada en local-ai-applications-analysis.rst:342); compliance-matrix.rst
  I142-165 (l.9295) e I142-151b (l.9223) con evidencia de dd03102 ya superada.
  Corrección: añadir «Aplicada en <commit>» a cada uno y actualizar la evidencia de las filas al cierre.

QA142-S-11 · Baja · mensaje de commit inexacto
  f797d18: «regenerates the disposition view once for the five merged fronts that add documents»; los frentes con
  documentos nuevos fueron seis (ogam-platform, retrieval, model-acquisition, ogam-resources, linked-devices,
  smolchat-native; 8 filas). Corrección: registrarlo en I142-151b (no reescribir historia).

QA142-S-12 · Baja · recuento de veredictos
  inference-qualification-analysis.rst:2032: «24 combinaciones … todas EXECUTABLE_NOT_QUALIFIED»; el JSON da 23
  EXECUTABLE_NOT_QUALIFIED + 1 «NOT_APPLICABLE (measurement baseline)». Corrección: «23 … y la línea base de
  medición, no aplicable».

QA142-S-13 · Baja · cita imprecisa en riesgo nuevo
  risk-list.rst:629 (R-54): «OpenAIServerManager.kt, líneas 161 a 174, 0.0.0.0 por omisión»; 161-174 es la
  configuración del servidor y CORS anyHost(); el valor por omisión 0.0.0.0 está en OpenAIServerManager.kt:68 y
  OpenAIServerService.kt:63 (af1ad0a, verificado). Corrección: añadir :68 y Service:63.

QA142-S-14 · Baja · arquitectura anticipada (riesgo)
  on-device-inference-analysis.rst §19.4 (columna «Consolidación») y §19.6: sitúan Model Residency, Native Context
  Lifecycle y Native Operation Serialization en el «adaptador del runtime», elemento que el diseño no define
  (solo adaptadores de canal/plataforma). Está parcialmente marcado como II/PC. Corrección: etiquetar cada
  ubicación como «Propuesto (PC)» y remitir a una decisión de diseño posterior.

QA142-S-15 · Informativa
  asr-cpu-comparison.json 166 KB (6396 líneas con transcripciones) frente a «JSON pequeño» de research.md;
  aceptable si la coordinación lo autorizó; registrarlo.

## Verificaciones sin hallazgo (resumen)
- §168: diff 3a96c90..a250e61 = 30 archivos solo en doc/; sin pyproject/uv.lock, sin código, sin binarios ni pesos
  (model2vec «deleted_after_run»), sin .md, sin Mermaid nuevo, sin credenciales; nombres sin versión; 50 commits con
  asunto ≤50, cuerpo ≤72, sin trailers ni asistentes, identidad conforme. Experimentos en /tmp/exp142.
- Sin identificadores nuevos salvo R-54..R-58 (sin NEED/C/UC/BR/FR/DC/RC/IN/D/ADR nuevos); capacidades §15 y
  trazabilidad §13 declaran y respetan «ninguna capacidad nueva / ninguna disposición cambia».
- Ningún veredicto favorable QUALIFIED; ASR y Qwen3-ASR EXECUTABLE_NOT_QUALIFIED; JSON coherente (72 procesos, código 0).
- Licencias comprobadas en fuente: OGAM MIT + paquetes AGPL-3.0-only (package-lock.json:130+), desktop AGPL-3.0,
  Moonshine MIT con excepción comunitaria; libVLC 3.7.8 por omisión (vlc-android build.gradle.kts:13,26).
- Q9..Q18: todas «Abierta» salvo Q11/Q13 «en parte»; D141-01..09 «Preparada; pendiente».
- check_compliance en a250e61: 1086 obligaciones, OK (coincide con continuity §15.6).
- Inventario: 15+15+44+13=87 → 19+18+68+16=121; clases suman 121.

## JUICIOS

§181 recursos — SE CUMPLE CON OBSERVACIONES. on-device §19 evalúa responsabilidad por responsabilidad las 9
exigidas (y 10 más) con contrato, evidencia en código verificada y disposición; la reconsideración del §12.5
conserva disposición anterior/evidencia/fundamento/impacto/nueva. La frase «no se demuestra necesidad» se retira;
no queda cobertura por similitud de nombres. Observación: S-14.

§183 producto — SE CUMPLE CON CORRECCIONES. Hay evidencia para NEED-13, C19, reproducción integrada/externa,
consumo, subtítulos, preservación, búsqueda, configuraciones reutilizables, motor único, Q9–Q18 y D141-01..09
(16 elementos cada una, ninguna resuelta por recomendación). Corregir antes de publicar: S-02 (bases de
Q11/Q13), S-01 (fuentes no persistentes), S-06 (evidencia Ejecutado de D141-02/03 y F-06), S-03, S-04, S-05.

§184 coordinación — MEJORA DEMOSTRADA, RESIDUOS ABIERTOS. Histórico (se conserva): I141-124b, 25 commits de
vista en 37c76d4..3a96c90 (16 sin merges), muchos de frentes, NONCOMPLIANT/Abierto. Evidencia actual: 3 commits
cambian la vista en 3a96c90..a250e61 (f797d18, 541c955, a250e61), todos de la coordinación en first-parent, uno
por punto de integración, 0 de agentes, 0 conflictos, merge.sh detecta archivos prohibidos. Residuos: S-07, S-08,
S-09, S-11. I141-124b no debe cerrarse retrospectivamente; I142-151b puede pasar a SATISFIED solo con el recuento
final y estos residuos registrados.

§185 alcance — SE CUMPLE. Nada implementado, sin dependencias ni pesos, alternativas preservadas como
alternativas (Recomendación ≠ decisión), experimentos fuera del repositorio. Riesgo menor: S-14.

Árbol de auditoría /tmp/w142-audit-sem eliminado al terminar.

## REVERIFICACIÓN sobre 3979a6c (diff a250e61..3979a6c; 2026-11-30, solo lectura)

Árbol: /tmp/w142-audit-sem detached 3979a6c (eliminado al terminar). 19 commits (4 first-parent: d07711e,
5cd8d50 merge ws/corrections, e316eab, 3979a6c). Comprobaciones sobre 3979a6c: check_compliance OK (1086);
check_links 0 rotos; document_disposition --check-output: 306/306, 0 problemas; check_requirements_model OK;
sphinx-build -E -W -q: rc 0.

| Hallazgo | Estado | Evidencia |
|---|---|---|
| S-01 | RESUELTO (residuo → S-16) | 1525cd7: los O-0x/X-01 sustituidos por search-and-retrieval-analysis §3 (filas «Búsqueda», «Generación de respuestas», «Importación», «Identidad de documentos», «Actualización», «Organización por proyectos», «Privacidad»: existen, l.61-94, y su contenido sostiene cada cita), §5, §9.2, SR-03, SR-04, SR-13. 0 apariciones de O-0x/X-01 fuera de la matriz. |
| S-02 | RESUELTO | aeba8f8: domain-model l.2334, 2573, 2651, conclusión y fila IN-14; continuity D141-08: BR-55 «aprobada en su orientación», BR-53 como «extensión interpretativa, por decidir», Q13 limitada al paso 1 de UC-33..UC-35 y proveedor como inferencia desde precondiciones. Coherente con UC-37/38 paso 1 (verificado). |
| S-03 | RESUELTO | 8f83a26: Android/iOS/Windows Inspeccionado; Linux/macOS «no verificado», Declarado por llama.cpp docs/build.md:108 y :156 en 0ec4027 (verificado: «Using CMake on Linux», «On MacOS, Metal…»); pins b12810 linux-*/win-* en ogam-desktop resources/engine-pins.json (verificado); compilación propia 918fe46 en Linux (qwen3 JSON). |
| S-04 | RESUELTO | 65bee27: «Componentes con licencia registrada», desglose 15/13/1/4. |
| S-05 | RESUELTO | 1be2ad7: continuity l.1482 e inventario l.2763 limitados a las tres revisiones comprobadas. |
| S-06 | RESUELTO | 4e1e386, 20c4fe5: multilingual-muxing-experiment.json (8 KB, E1..E9) y transcript-full-text-search.json (7 KB); filas CSV en e316eab. Fidelidad: FTS, matriz 3 tokenizadores × consultas idéntica a /tmp/exp142/retrieval/fts/fts-result.json (0 discrepancias); muxing, 24/27 SHA-256 presentes en experiment.log y los 3 restantes son el SHA del propio log, run.sh y embed_subs_pp.py (verificados con sha256sum). El documento declara que 0,239/0,052 s procede de una ejecución no conservada (conservada: 0,149/0,043). |
| S-07 | REGISTRADO SIN REESCRIBIR (parcial) | d07711e: RUN-1.4.2 lista olas 2 y 3 y las delegaciones secuenciales, y reconoce el desvío de §5. El patrón se repitió con ws/corrections (reference-inventory, continuity, risk-list en 5cd8d50), registrado. agent-coordination §5 no se ha enmendado ni se ha dejado de delegar. |
| S-08 | REGISTRADO + CORREGIDO EN ADELANTE | Incidencia (7) de RUN-1.4.2; e316eab solo trae CSV y vista; 3979a6c solo matriz y registro. |
| S-09 | REGISTRADO, MECANISMO SIN CORREGIR → S-17 | Incidencia (8). Repetido: 5cd8d50 integra 2 JSON nuevos sin fila hasta e316eab. |
| S-10 | RESUELTO | a6b3e87: inference-qualification l.2017, local-ai l.1537 («aplicada después … 541c955»: verificado), linked-device l.777 («aplicó después … 5fc69de»: verificado, local-ai §4.1 l.342); I142-165 e I142-151b reescritas. |
| S-11 | REGISTRADO SIN REESCRIBIR | Incidencia (9). |
| S-12 | RESUELTO | 5d21483: «23 … y la línea base de medición, no aplicable»; no quedan otras «todas EXECUTABLE_NOT_QUALIFIED». |
| S-13 | RESUELTO | 8edd178: R-54 cita OpenAIServerManager.kt:68 y OpenAIServerService.kt:63. |
| S-14 | RESUELTO | 7e0a1b6: «Ubicación Propuesta (PC)» en §19.4 (3 filas), §19.5 y §19.6, con remisión a diseño §17.3/§18.7 (existen). |
| S-15 | REGISTRADO | Incidencia (10) e I142-151b. |

RUN-1.4.2 (execution-register.rst): Coordinación (olas 1–3, delegaciones, desvío de §5), Incidencias (10) y
Auditoría independiente (T y S, recuentos y severidades correctos; reverificación «se registra al cierre»):
conformes con lo auditado.

Matriz: I142-22 SATISFIED (correcciones técnicas T-05) — sin objeción semántica. I142-163, 165, 166 y 167
SATISFIED con «corregidos»; I142-164 «Reiterada con cambio de alcance → I142-163». Los marcaron SATISFIED antes
de esta reverificación; esta sección les da la evidencia. Siguen condicionados a S-17 y S-18.

### Hallazgos nuevos

QA142-S-16 · Baja · residuo de S-01: siguen citándose agentes como fuente
  Introducidos en la 1.4.2: traceability.rst:2413 («hallazgos del agente speech», clonación declarada por un motor
  de OGAM); domain-model.rst:996 («hallazgos del agente retrieval … destinados a la investigación…, en integración»,
  ya integrada), 1804, 2639 (linked-devices), 2678 (ogam-resources); domain-dictionary.rst:815 (retrieval);
  continuity-plan.rst:1502 («agente inventory», umbral LFM). Heredados de la 1.4.1 (antes de 3a96c90:
  27cc1e5, 6e2361e): capabilities.rst:1052 (playback), 1207 (vbp); traceability.rst:1865, 1931, 1949.
  No usan IDs inexistentes y su contenido existe en autoridades integradas, pero la cita no es recuperable.
  Corrección: sustituir «agente X» por :doc: de la autoridad integrada (speech-processing-analysis,
  search-and-retrieval-analysis, linked-device-execution-analysis, model-residency-and-memory-analysis,
  reference-inventory, multimedia-playback-analysis, voiceblueprintpro-analysis) con sección o ID. Para las
  heredadas basta un registro en la matriz si no se corrigen ahora.

QA142-S-17 · Media · I141-124b pasa a «Resuelto» y «eficaz» sin reservas mientras S-09 se repite
  Archivo: compliance-matrix.rst:11962-11975 (registro I141-124b, §5.3) e I142-151b (l.9217).
  Evidencia: la resolución pasa de «Abierto» a «Resuelto» y el estado a «acción preventiva aplicada y eficaz en la
  1.4.2» (3979a6c). El cierre no es retroactivo: se apoya en evidencia de la 1.4.2 y conserva el veredicto histórico
  NONCOMPLIANT. Para las regeneraciones es legítimo: 4 regeneraciones (f797d18, 541c955, a250e61, e316eab), todas de
  coordinación, una por punto de integración, 0 de frentes, 0 conflictos. Pero la consecuencia que el propio
  registro enumera (commit intermedio que no pasa el gate docs, 3d15d17) aumentó: 13/20 en 3a96c90..a250e61 y
  de nuevo en 5cd8d50 tras la auditoría. §184 pide, si hay reincidencia, corregir el mecanismo y volver a
  verificar; aquí solo se registró.
  Además la evidencia cita «el commit de evidencia de cierre», que todavía no existe.
  Corrección: (a) resolución «Resuelto en cuanto a regeneraciones y conflictos; la consecuencia de commits
  intermedios sin gate docs persiste (S-09)» con acción (filas CSV en el mismo commit de fusión, o rama local de
  integración y avance tras regenerar), o mantener «Abierto» hasta aplicarla; (b) quitar la referencia al commit
  futuro o asentarla cuando exista; (c) «Eficacia demostrada en la ejecución siguiente» → «en la 1.4.2».

QA142-S-18 · Baja · incoherencias de estado en la matriz
  compliance-matrix.rst:8679 (I142-11: «I141-124b conserva … «Abierto» con la eficacia por comprobar») y l.9199
  (I142-151a: «sigue «Abierto»») contradicen el registro §5.3, ahora «Resuelto». Ambas evaluadas sobre dd03102.
  En el registro I141-124b conviven el texto de dd03102 («hasta dd03102, una regeneración…») y el final.
  Corrección: actualizar ambas filas al estado final o marcarlas «en dd03102 (histórico)».

### Juicios actualizados
§181 se cumple. §183 se cumple: S-01..S-06 corregidos y queda solo S-16, baja. §185 se cumple: siguen solo
documentos y JSON pequeños, sin dependencias ni pesos. §184: mejora demostrada y I141-124b cerrado sin
retroactividad para las regeneraciones; el cierre sin reservas no está justificado mientras S-09 siga
reproduciéndose (S-17).
