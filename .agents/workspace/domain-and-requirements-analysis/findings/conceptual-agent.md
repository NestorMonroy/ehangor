# Hallazgos conceptual — ehangor 1.4.1 (Parte XX §111–§116; §42 conceptual; §69 vocabulario)

Worktree /tmp/w141-conceptual, rama ws/conceptual desde research/multimedia-and-local-inference (c933494).
Autoridades propias: doc/analysis/domain-model.rst (+ diagrams/*.puml), doc/analysis/domain-dictionary.rst,
doc/analysis/behavior-models.rst (solo si cambia un estado del dominio: NO cambia ninguno).

## Estado
- [x] worktree, hooks (core.hooksPath = .githooks)
- [x] Lectura: instrucción §5, §6, §16–§22, §42, §69, §106–§116, §129–§136, §148; modelo vigente; diccionario;
      behavior-models §1.1–§1.2; VBP §4–§11, §14–§17; local-ai-apps §4.2–§4.3, §12; qualification §6, §10, §13;
      playback §13; findings inference.md, multiplatform.md, functional.md; ws/inference §2.1, §5, §10.4, §11.2, §13.2, §17;
      ws/functional capabilities §14.
- [x] Contraste con código ehangor (c933494): ehangor/jobs/job.py l.32-57 (Job; attempt_count l.50), l.111-125 retry
      (+1 intento, conserva formato y parciales), l.230-245 recover_from_interruption (RUNNING→PENDING sin intento);
      job_status.py (7 estados). No hay clase Execution ni Attempt.
- [x] Edición domain-model.rst (bd2ac76)
- [x] Edición domain-dictionary.rst (3c5b04e)
- [x] Diagrama nuevo + CSV + vista regenerada (bd2ac76, d2fbb85)
- [x] 7 gates PASSED sobre d2fbb85 (árbol limpio; 1142 passed, 16 deselected)

## Población vigente recuperada (§111) — HEAD c933494
25 DC (20 cualificados DC-01..20, 5 candidatos DC-21..25), 3 pendientes (historial, medio local, anotación),
12 términos descartados (§2.2), 33 RC (RC-01..34, sin RC-31; 18 conocidas, 9 inferidas, 6 candidatas; 9 con extremo
pendiente), 13 IN, 4 modelos de estados (job, resultado, pausa de la cola, acceso comercial), Q1–Q8 abiertas,
A-01..A-15 (A-04, A-05, A-13 abiertas). Diccionario: 63 entradas, DV-01..DV-15.

## Decisiones (en curso)
Ver domain-model §10 al terminar.

## Hito 1 — commit bd2ac76 «Reconcile the domain model with 1.4.1 research»
domain-model.rst: §2.1 (+DC-26..28), §2.5 (33 candidatos §112), §2.6 (15 productos §42), §2.7 (§113), §2.8 (§114),
§2.9 (§115), §2.10 (§116), §3 A-16..A-19, §4.18 DC-18 identidad (revisión inmutable; auxiliares), §4.21 DC-21/DC-24,
§4.22 contratos DC-26..28, §4.23 especializaciones por operación, §5 RC-35..RC-40, §6 IN-14..16 (candidatas),
§7.4 vista nueva (diagrams/domain-model-information-products.puml/.svg), §8 filas 1.4.1, §9 Q9..Q17 + revisión Q1..Q8,
§10 poblaciones. CSV +2 filas y vista regenerada (288/288). sphinx -W OK; check_diagrams 33/0.
Disposiciones §112 (33): 8 vigentes preservados; 3 candidatos nuevos (Segment DC-26, Revision DC-27, Execution Target DC-28);
6 especialización/representación (Audio Track, Subtitle Track, Transcript, Translation, Summary, Generated Speech);
4 atributos (Language, Timestamp, Speaker, Model Revision); Chapter atributo/parte; Provenance por relaciones;
Glossary pendiente (Q16); 9 descartados (Library, Attempt, Workflow preservados; Voice Reference, Qualification,
Runtime, Device, Hardware Capability, Resource Availability nuevos).
§42 (15): Source Media concepto+resultado; 9 especializaciones/variantes de DC-11; Source Audio intermedio o artefacto;
Reviewed Transcript = revisión; Dub Script pendiente (Q10); Glossary pendiente (Q16); Semantic Index técnico.
Diferencia con propuesta functional: Study Notes queda como especialización sin UC (functional: valor de atributo);
no decidido hasta que exista UC. Glossary: functional «sin concepto», aquí pendiente con Q16.
behavior-models: sin cambios (ningún estado del dominio cambia; DC-18 sigue sin modelo de estados).

## Hito 2 — commit 3c5b04e «Extend the domain dictionary for 1.4.1 concepts»
domain-dictionary.rst: §1.1 nueva (términos técnicos de inferencia/ejecución/cualificación con clase T/Q/P/D y tratamiento:
on-device, edge, local, local-first (P, principio candidato), offline, self-hosted, hybrid, distributed/offloading,
hardware/resource-aware, runtime/backend/binding/formato/cuantización/tokenizer, RESIDENT, identidad del codificador,
modalidad de ejecución (D solo como destino), equipo vinculado (D candidato), discovery/admission/routing/checkpoint,
unidad de cualificación y veredictos); §3 +13 entradas (63→76); §4 polisemia (cualificación, segmento, pista, revisión,
local) y pendientes; §5 +8 términos de referencias (VBP, inventario, apps IA); §6 DV-16 (UC-33/«Transcripción» exige
tiempos y «obtenido del audio») y DV-17 (homonimia «cualificado», QF-14).
## Hito 3 — d2fbb85 «Regenerate the document disposition view» (recuentos de enlaces entrantes). 7 gates verdes.

## Re-lectura de hallazgos antes de terminar (03:28): functional.md cambió a 03:18 (ya leído en esa versión):
coincide con IN-14/IN-15 (sus dos propuestas de regla sin id) y con propósito como atributo de BR-55(1);
diferencia: Dub Script como intermedio (functional) frente a pendiente Q10 (aquí). inference/multiplatform sin cambios relevantes.

## Propuestas para autoridades que no administro
- doc/analysis/index.rst l.44: actualizar la descripción (28 conceptos: 20+8; 39 relaciones; 16 invariantes; 4 vistas; Q1–Q17).
- compliance-matrix (l.1146, l.6740): poblaciones del modelo conceptual (coordinador).
- Casos de uso (1.5.0, agente requirements): objetivo UC-33 con «temporizada» como atributo (DV-16); flujo «importar
  transcripción» (Q9); UC-34 propósito de traducción; UC-39 A5 ya sostiene revisión de modelo como identidad.
- BR-55 (1): propósito de la traducción y revisión de cada entrada como atributos de la especificación (refinamiento, mismo id);
  BR-55 (4): «ninguna modificación lo invalidó» ↔ IN-14 (derivado de revisión superada deja de ser reutilizable sin borrarse);
  cuantización (INF-22) solo si cambia el resultado.
- Visión §10.4 / IN-05: contenido mínimo de la procedencia (modelo §2.10).
- SUP-P10: nombrar «veredicto de cualificación de inferencia» (DV-17, A-16).
- Vocabulario de diseño: DV-05 sigue abierta (ejecución definida con intentos).
- Necesidades: Q13 (destino de ejecución) y Q15 (portabilidad de resultados) requieren necesidad o decisión del Responsable;
  Q17 depende de la NEED/C19 propuesta por functional/playback.
- UC-22/UC-23: si Q15 = sí, el intercambio tendría que incluir resultados derivados con procedencia y revisiones.

## Limitaciones
- No se ejecutó nada de las referencias; evidencia de VBP, apps y cualificación tomada de los análisis integrados
  (salvo el código de ehangor, leído directamente). La investigación de inferencia (ws/inference) no está integrada:
  se cita por ruta literal, sin enlace Sphinx.
- Ninguna Q1–Q8 se resuelve (todas requieren decisión del Responsable).
