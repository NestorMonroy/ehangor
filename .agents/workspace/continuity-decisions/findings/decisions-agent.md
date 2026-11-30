# Hallazgos — agente decisions (ehangor 1.4.2, ola 2)

Worktree /tmp/w142-decisions, rama ws/decisions desde research/model-resources-and-native-integration (b5ca55a:
ola 1 completa salvo speech + dominio). Autoridad delegada en exclusiva: doc/project-management/continuity-plan.rst,
solo sección nueva «15. Continuidad tras la 1.4.2» → «15.1 Preparación de las decisiones del Responsable».
§14 no se reescribe (histórico). Frontera, preparación 1.5.0 y cobertura de grupos: coordinación al cierre.

## Hito 0 — contexto (hecho)
- Leídos common.md, research.md, instrucción §113–§119, §133–§143, §166, §177, §183, §188.
- continuity-plan §14.2 (D141-01..09) leído.
- Insumos: product-platform.md (§E D141-01/02/03/04/09), domain.md (P-3, P-4), qualification.md (PI-7),
  inventory.md (licencias: aún sin cuadro de NLLB/Sortformer/OmniVoice), speech.md (EN CURSO, sin resultados de campaña;
  speech-processing-analysis.rst NO integrado en la rama).

## Hito 1 — licencias D141-06 verificadas por mí (API HF, 2026-11-29; copias en /tmp/exp142/decisions, SHA-256 16 hex)
Nivel: Declarado (licencia declarada en ficha por el titular o publicador); revisión = commit HF.
- facebook/nllb-200-distilled-600M f8d333a0 (= revisión citada en 1.4.1) cc-by-nc-4.0 [fa2aeb55…]
- facebook/nllb-200-distilled-1.3B 7be3e246 cc-by-nc-4.0; facebook/nllb-200-3.3B 1a07f7d1 cc-by-nc-4.0 → familia NLLB-200
  entera NC en las revisiones publicadas consultadas.
- nvidia/diar_sortformer_4spk-v1 2617bffb (= 1.4.1) cc-by-nc-4.0 [bc862319…]
- NUEVO: nvidia/diar_streaming_sortformer_4spk-v2 84edd514 cc-by-4.0 (YAML y sección «Licence» del README) [4aaec967…]
  → la familia Sortformer NO es entera NC: corrobora §139 «no descartar familias completas por una revisión».
- k2-fsa/OmniVoice 3fc979d1 (= 1.4.1): sin etiqueta de licencia en la API; README §License: código Apache 2.0,
  modelo preentrenado CC-BY-NC «due to constraints from its training data (e.g., Emilia)»; descargo que prohíbe
  clonación no autorizada [b5d645a1…].
- Serveurperso/OmniVoice-GGUF: revisión 36160938 → license:apache-2.0; HEAD 01709416 → cc-by-nc-4.0 (corrobora CONFLICT 1.4.1).
- Contraste (alternativas de licencia permisiva): facebook/m2m100_418M 55c2e61b mit; google/madlad400-3b-mt fa184c67
  apache-2.0; Helsinki-NLP/opus-mt-en-es 5bc4493d apache-2.0; kyutai/pocket-tts db04f0e6 cc-by-4.0 (gated auto).
- Licencia de código NLLB (fairseq) y Sortformer (NeMo): NO verificadas en esta ejecución.
- De inventory.md (verificado por ese agente): Moonshine no-streaming no inglés (incl. Spanish Base) Community License
  no comercial + divergencia con redistribuidor HF que declara MIT; Qwen3-ASR-0.6B apache-2.0; LFM3-VL-2B lfm1.0 (umbral
  10 M USD); OGAM shared/* AGPL-3.0-only; modelos de assets OGAM sin procedencia (UNVERIFIED).

## Hito 2 — verificación de insumos contra autoridades integradas (b5ca55a)
- D141-01: multimedia §14.3 (niveles A/B/C) y §14.4 (12 pasos: externo satisface 1–4 y 6; 3 y 5 con condiciones; 9 en una
  dirección; NO 7, 8, 10, 11) → coincide con product-platform. Relación vigente: D-23 aprobada (consumo e IA objetivos
  distintos; no decide reproducción; requirements-analysis.rst:4534); R-48. NEED-13 redacción incluye «y de vuelta».
- D141-02: UC-36 A6 «propuesto» (uc-36:44) — flujo pendiente; §14.7 orientación; PB-31, PB-36. Sin decisión vigente sobre preferencia.
- D141-03: BR-53 (D-22, aprobada 2.6.0) ya prohíbe reemplazo sin petición explícita; BR-52 aprobada. → la alternativa 1.4.1
  «admitirlo con aviso» (por omisión) ya NO está abierta: §133, no se vuelve a pedir. Queda: vía explícita con --embed-subs
  (pierde pistas, E8/PB-34) y política de no duplicación (§14.8).
- D141-04: ADR-0032 decisiones 1–4, 6–8 leídas; decide identidad funcional, contratos, ensamblaje, capacidades; NO trata runtime
  ni inferencia (§16.2). OGAM móvil en proceso por bindings / escritorio procesos upstream fijados (off-grid-ai §4).
- D141-05: visión §9 exclusión 7dc9842 vigente; business-rules.rst:1434 «una voz por hablante elegida o diseñada no la contradice»;
  UC-43:15 excluye clonación; VBP §7.2 (verified_own_voice por consentimiento; sin control en generación/doblaje). H-D04 confirmado:
  la recomendación 1.4.1 era internamente incoherente.
- D141-06: D-24 aprobada + modelo de negocio §3 (publicidad, modalidad adquirible) → explotación comercial YA decidida
  (inferencia: «aplazar hasta D-25..D-28» pierde base para la distribución). UC-39 flujo básico aceptado pasos 3 y 6: aceptar
  y registrar licencia ya cubierto. R-37 tratamiento vigente ya incluye revisión de evidencia de licencia.
- D141-07: qualification §22–§24 leídos; SUP-P10 propuesto (no aprobado). Campaña speech: speech-processing-analysis.rst existe
  SIN COMMIT en /tmp/w142-speech (rama ws/speech en 3a96c90), no integrado; speech.md sin resultados → PENDIENTE de integración.
- D141-08: domain-model §9 (Q9–Q18), §9.1 (Q11 y Q13 «Resuelta en parte»), §9.2 síntesis → coincide con domain P-3.
- D141-09: multimedia §14.9 → coincide con product-platform (UNVERIFIED / NOT_APPLICABLE).

## Hito 3 — redacción y commit
- Commit ws/decisions: «Prepare the nine owner decisions again» (1 archivo: continuity-plan.rst, +485). §15 y §15.1 con
  etiquetas project-management-continuity-plan-15-continuidad-tras-la-1-4-2 y
  project-management-continuity-plan-15-1-preparacion-de-las-decisiones-del-responsable. §14 intacto.
- Formato: tabla resumen (relación con decisiones vigentes, lo que queda, cambio frente a 1.4.1, estado) + por decisión un
  párrafo en negrita y list-table de 16 filas (sin 4.º nivel de título, que el estándar RST desaconseja; patrón de domain-model §9.1).
  D141-06 con tabla de licencias por modelo exacto/revisión/pesos/código/divergencias.
- NO creados (los completa la coordinación): frontera, preparación 1.5.0, cobertura de grupos, actividades independientes.
- NO tocado :Estado: de la cabecera (no se actualiza desde la 1.2.0; propuesta abajo).
- sphinx -E -W rc 0; check_links 0 rotos. run_checks sobre el commit limpio: format, lint, types, architecture, requirements
  PASSED; docs FAILED solo por vista de disposición desactualizada.

## Cambios de disposición respecto de la 1.4.1 (§162)
- D141-03: anterior «admitirlo con aviso» como alternativa; nueva evidencia: BR-53 (D-22) aprobada lo prohíbe por omisión →
  alternativa retirada como comportamiento por omisión (§133); queda solo la vía explícita. Impacto: pregunta reducida.
- D141-05: anterior recomendación «mantener exclusión y admitir propias verificadas»; evidencia: VBP verified_own_voice = clonación
  propia (H-D04 de domain) → incoherente; nueva: mantener exclusión completa (a) y (b). Impacto: recomendación corregida.
- D141-06: anterior «aplazar exclusión hasta D-25..D-28»; evidencia: D-24 + modelo comercial §3 aprobados → carácter comercial
  ya decidido (inferencia); Sortformer v2 cc-by-4.0 (familia no entera NC). Nueva: (ii) por fase, sin pesos NC en catálogo/
  empaquetado/distribución; obtención por el Usuario tras revisión jurídica.
- D141-01: recomendación pasa de «A, B evaluable, C con necesidad demostrada» a alcance objetivo A+B+C con secuencia A→B→C
  (necesidad de C ya declarada; falta demanda).
- D141-08: prioridad Q9, Q11, Q13 → + Q18.

## Métricas de decisiones (§177)
- Decisiones recuperadas: 9 (D141-01..09).
- Cubiertas (en parte) por autoridades existentes: 6 — D141-01 (D-23, R-48: consumo sin IA), D141-03 (BR-53/D-22, BR-52),
  D141-04 (ADR-0032), D141-05 (visión §9; reglas §7), D141-06 (D-24 + modelo comercial §3; UC-39 flujo básico; R-37),
  D141-08 (Q11, Q13 en parte por BR-55 y flujos básicos). Totalmente cubiertas: 0 (ninguna se retira).
- Preparadas con los 16 elementos: 9.
- Pendientes de aprobación: 9 (aprobadas: 0; ninguna recomendación registrada como decisión).
- Q recuperadas: 10 (Q9–Q17 de la instrucción + Q18 nueva del modelo conceptual); Q1–Q8 fuera del alcance de D141-08.
- Q resueltas con fundamento: 0 por completo; 2 en parte (Q11, Q13) por decisiones vigentes (resolución del agente domain,
  verificada aquí).
- Q pendientes: 10 (8 abiertas + 2 con resto abierto); prioritarias 4 (Q9, Q11 resto, Q13 resto, Q18); condicionadas 2
  (Q15 por D-28, Q17 por D141-01).
- Actividades condicionadas registradas: 16 (C19 reqs/UC; Q17; evaluación reproductores; FR UC-36 A6; codificador para quemar;
  diseño de incrustación; perfiles --embed-subs; organización de repositorios; selección de runtimes; FR UC-37/38/43; motores
  de voz; catálogo UC-39; candidatos de cualificación; selección de modelos/veredictos; reconciliación UC-33..40; estado DC-26..28).
- Pendiente de integración: campaña ASR (speech) en D141-07.
- Hallazgos propios nuevos: 1 (Sortformer streaming v2 cc-by-4.0, Declarado) + 3 relaciones con decisiones vigentes no
  registradas en 1.4.1 (BR-53→D141-03; D-24→D141-06; UC-39 flujo básico→D141-06). Reutilizados: insumos de product-platform,
  domain, qualification, inventory. Corroborados: NLLB 600M, Sortformer v1, OmniVoice (3 licencias 1.4.1) y CONFLICT
  OmniVoice-GGUF. No verificados: licencia de código de NLLB y Sortformer.

## PROPUESTAS INTEGRABLES
### A. Vista de disposición (no commiteada; la coordinación regenera)
- Efecto propio (diff /tmp/exp142/decisions/disposition-view-mine.diff, contra la vista regenerada en b5ca55a):
  off-grid-ai-analysis.rst entrantes 1→2; smolchat-android-analysis.rst entrantes 1→2; continuity-plan.rst salientes 44→46.
- Además la base b5ca55a ya trae deriva de la ola 1 (capabilities 26→27 y 5→6; domain-dictionary 8→9; domain-model 7→8;
  local-ai-applications-analysis 12→13; traceability 12→13), ajena a este commit.
- Sin documentos nuevos → sin fila CSV ni entrada de índice.
### B. Cabecera de continuity-plan.rst (coordinación, al cierre)
- :Estado: no menciona las reconciliaciones desde la 1.2.1; añadir «… y en la 1.4.2 (§133 a §143) en el §15».
### C. Otras autoridades (no tocadas)
- Inventario (agente inventory): licencias de NLLB-200 (600M f8d333a0, 1.3B 7be3e246, 3.3B 1a07f7d1: cc-by-nc-4.0),
  Sortformer v1 2617bffb cc-by-nc-4.0 y v2 84edd514 cc-by-4.0, OmniVoice 3fc979d1 (código Apache 2.0, pesos CC-BY-NC, README),
  OmniVoice-GGUF 36160938 apache-2.0 / 01709416 cc-by-nc-4.0; consultadas 2026-11-29; copias y SHA en /tmp/exp142/decisions.
- R-37 (risk-list): añadir «la restricción es de la revisión, no de la familia (Sortformer v1 NC, v2 CC BY 4.0)».
- business-rules / UC: ninguna (BR-53 no cambia).

## Hito 4 — cierre
- Commit b89ecd6 (ws/decisions, sin push). Siete gates PASSED (rc 0) con la vista regenerada SOLO en el árbol de trabajo;
  vista restaurada con git checkout; árbol limpio. git show --stat: solo continuity-plan.rst.
- Ninguna autorización del entorno pendiente.
