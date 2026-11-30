# Hallazgos — agente domain (ehangor 1.4.2)

Worktree /tmp/w142-domain, rama ws/domain desde research/model-resources-and-native-integration (3a96c90).
Autoridades propias en esta ola: doc/analysis/domain-model.rst, doc/analysis/domain-dictionary.rst,
doc/analysis/capabilities.rst, doc/requirements/traceability.rst (y PlantUML del modelo conceptual).
Alcance: Parte XXIII (§124–§132), faceta funcional de §85–§86; insumos D141-05 y D141-08.

## Estado
- [x] Contexto leído (common.md, research.md, instrucción §1–6, §85–86, §124–143, §145, §153, §158, §161–162)
- [x] Autoridades leídas: traceability §12 (56 candidatos), domain-model §2.5–§2.10, §4.21–§4.22, §5, §6, §9, §10;
      dictionary §1.1, §3, §4, §6; capabilities §11–§14; vision §8–§10, §13.3; governance D-xx; continuity-plan §14.2 (D141-01..09)
- [x] SmolChat Task (§85) inspeccionado
- [ ] Redacción en autoridades
- [ ] Gates y commit

## H-D01 SmolChat Task (§85) — Inspeccionado
Referencia: /tmp/ref141/SmolChat-Android af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3 (Apache-2.0).
- data/TasksDB.kt:28-37 entidad Room `Task(id autogen, name, systemPrompt, modelId=-1, shortcutId: String?, @Transient modelName)`;
  TaskDao:39-55 get/list/insert/update/delete. Sin entradas, salidas, pasos, estado, historial ni parámetros de muestreo.
- ui/screens/manage_tasks/TasksViewModel.kt:26-37 solo CRUD (addTask(name, systemPrompt, modelId), update, delete) sobre AppDB.
- Consumo: ChatScreenViewModel.kt:396-411 OnTaskSelected → appDB.addChat(chatName=task.name, chatTemplate=model.chatTemplate,
  systemPrompt=task.systemPrompt, llmModelId=task.modelId, isTask=true) y switchChat: INSTANCIA una conversación nueva copiando los valores.
  AppDB.kt:66-93 los demás parámetros (minP, temperature, nThreads, mmap, mlock, contextSize) vienen de la configuración global, no del Task.
- Copia sin vínculo: strings.xml:30 «Updates to the name and system prompt will only be reflected in the chat and not in the task»
  (mostrado en EditChatSettingsScreen.kt:273-277 si isTask). AppDB.kt:104 la propagación del prompt global no toca chats isTask.
- Sin estado entre usos: ChatsDB.kt:97-100 «Tasks … do not store conversation messages thus being 'stateless'»; ChatScreenViewModel.kt:739-743
  borra los mensajes antes de cada consulta; :240 InferenceParams.storeChats = !isTask; SmolLMManager.kt:97 no reinyecta historial;
  smollm/src/main/cpp/LLMInference.cpp:125-128 limpia mensajes formateados si !storeChats, :271 no añade la respuesta.
- shortcutId: TasksList.kt:124-148 crea un acceso directo dinámico de Android (ShortcutInfoCompat id="${task.id}", intent a ChatActivity
  con extra task_id) y guarda su id; :151-160 lo retira. ChatActivity.kt:139-147 al abrirse por el acceso directo dispara OnTaskSelected.
- Pruebas: ninguna sobre Task en app/src/test (no hay androidTest).
Conclusión (inspeccionado): Task = configuración reutilizable con nombre (preset de instrucción de sistema + modelo asociado), que se COPIA
en una conversación nueva sin estado; shortcutId = acceso directo de interfaz. NO es operación ejecutable, ni secuencia, ni trabajo:
no tiene entrada, resultado, estado, cola ni historial. Prompt template: solo en el sentido de instrucción de sistema fija; la plantilla
de chat (chatTemplate) viene del modelo, no del Task.
Equivalente en ehangor (inferencia del investigador sobre autoridades): perfil de descarga DC-14 (copiado en la petición, RC-14, BR-33,
IN-09) y UC-18 A10 (preferencias de procesamiento, propuesto). Task ≠ Job (DC-08): el Job es trabajo persistido con estado.
Disposición: ALREADY_COVERED (por DC-14/RC-14/IN-09 en su semántica de copia) + EXTENDS_EXISTING (perfil de procesamiento =
alternativa (b) de Q12, solo flujo propuesto UC-18 A10). NO reabre Workflow ni Attempt. NOT_APPLICABLE: acceso directo del lanzador
(interfaz de plataforma), conversación sin estado (ehangor no es chat, §4).

## H-D02 Tensión nueva: reproceso parcial con otra especificación (§129) — Inspeccionado en autoridades
UC-33 A7 (prop.) «transcribir de nuevo solo algunos segmentos, con otro modelo o parámetros … la nueva revisión registra qué
segmentos cambiaron»; UC-37 A4 y UC-38 A3 (prop.) cambian «el texto, la voz o las indicaciones» de algunos fragmentos/segmentos.
BR-55 (1) (aprobada en su orientación, 2.7.0): el modelo y la versión (cuando cambian el resultado) y los atributos que afectan al
resultado forman parte de la especificación. Una «revisión» con segmentos producidos bajo dos especificaciones no tiene una
especificación única → o la especificación se registra por segmento, o el reproceso con otra especificación crea otro resultado
(IN-15). No registrado en 1.4.1 (grep en domain-model y traceability). Propuesta: nueva pregunta Q18 en el modelo conceptual
(autoridad propia) y fila de tensión en traceability §13. Disposición: CONFLICT (entre flujos propuestos y BR-55 (1) en su orientación);
autoridad de resolución: Responsable / agente requirements en 1.5.0.

## H-D03 Proveedor externo ya en especificaciones aceptadas (Q13) — Inspeccionado
Precondiciones de UC-33 (l. 25), UC-34, UC-35 (l. 26), UC-37 (l. 25) y UC-38 (l. 25): «modelo … en el equipo (UC-39) o un proveedor
configurado por el User»; paso 1 de los flujos básicos aceptados: «el User elige … el modelo / el motor». BR-55 (1): dispositivo y
backend «no forman parte de [la especificación] y se registran en la ejecución». → Q13 parcialmente sustentada por decisiones vigentes
(identidad y registro: BR-55 (1); elección del motor, incluido proveedor configurado: UC aceptados 2.7.0). Pendiente: equipo vinculado y
servidor propio (sin UC; D-28 pendiente «local o remoto»), aviso previo de salida de datos (UC-34 A5 propuesto).
Nota de alcance: la aceptación 2.7.0 cubre «objetivo y flujo básico»; que las precondiciones estén aceptadas es inferencia del investigador.

## H-D04 Recomendación 1.4.1 de D141-05 internamente inconsistente — Inspeccionado
continuity-plan.rst:790-794 recomienda «Mantener la exclusión y admitir voces diseñadas o propias verificadas». Una voz «propia
verificada» se obtiene clonando la voz del Usuario a partir de su grabación (VBP voice_profiles kind=clone, consent_basis own_voice:
voiceblueprintpro-analysis §7.2); visión §9 excluye «clonación de voz» sin distinguir de quién. Admitirla MODIFICA la exclusión.
Propuesta: separar en D141-05 dos cuestiones (exclusión de voces de terceros; admisión o no de la voz propia del Usuario).

## Hito: domain-model.rst redactado (sin commit aún)
§2.11–§2.15 (segmentaciones §128, revisión §129, destino §130, Workflow/Attempt + Task §131/§85/§86), §4.22 ampliado (perspectiva,
cardinalidades, restricciones, preguntas, revisión 1.4.2), Q18 nueva en §9, §9.1 preparación Q9–Q18 (15 campos c/u), §9.2 síntesis D141-08,
§11 poblaciones. Q11 y Q13 resueltas EN PARTE: Q11 por BR-55 (4) + BR-53 (D-22); Q13 por BR-55 (1) + paso 1 de flujos básicos aceptados
de UC-33/34/35/37/38 (precondición «proveedor configurado por el User»).

## Hito: capabilities §15, traceability §13, dictionary redactados (sin commit aún)
- capabilities §15.1 (Task/escenarios A–D), §15.2 (glosario §125), §15.3 (búsqueda §126).
- traceability §13: 7 clases de cobertura de los 56 (16 aceptada / 1 mixta G-05 / 12 propuestas / 6 parcial / 13 ampliación /
  0 contradicción / 5 diferido / 3 nuevo = 56); evidencia nueva §162 (F-06, C-05/F-03, B-08/E-07, G-01, E-03, G-08, G-05) SIN cambio
  de disposición; propuestas 1.5.0 (§13.4).
- dictionary: +1 entrada (perfil de procesamiento) → 77; §1.1 fila búsqueda/RAG; §5 filas SmolChat Task y OGAM KB; §4 task.
- sphinx -W limpio. Gates: docs falla solo por vista de disposición desactualizada (recuentos de enlaces) → propuesta abajo.

## PROPUESTAS INTEGRABLES
### P-1 Vista de disposición (NO commiteada; la coordinación regenera)
`document_disposition --output` cambia solo recuentos (columnas de enlaces) de 5 filas: capabilities 23→24 y 5→6; domain-dictionary
8→9; domain-model 7→8; local-ai-applications-analysis 7→8 (enlace entrante nuevo desde capabilities §15.3); traceability 10→11.
Diff exacto guardado en /tmp/w142work/disposition-view.diff. No hay documentos nuevos → ninguna fila CSV nueva.

### P-2 Cifras para doc/analysis/index.rst (si lo resume)
Conceptos 28 (20/8) sin cambio; relaciones 39; cardinalidades pendientes 10; invariantes 16; preguntas 17→18 (Q18 nueva; Q11 y Q13
resueltas en parte); diccionario 76→77 entradas; capacidades 19 sin cambio; candidatos 56: 29/19/3/5 sin cambio.

### P-3 Para el agente de decisiones — D141-08 (insumo; texto en domain-model §9.1 y §9.2)
Resueltas en parte por decisiones vigentes: Q11 (BR-55 (4): derivado de revisión superada no reutilizable para la nueva; BR-53/D-22:
sin sustitución sin petición explícita) y Q13 (BR-55 (1): destino fuera de la especificación y registrado en la ejecución; paso 1
de flujos básicos aceptados de UC-33/34/35/37/38: el User elige motor, incluido proveedor configurado). Pendientes: Q9 (rec.: importación
como operación con job; decidir Q5 igual), Q10 (rec.: derivado de una traducción), Q11 resto (rec.: retener al menos revisiones con
derivados; marcar y regenerar a petición), Q12 (rec.: (a)+(b) UC-18 A10 + 2 flujos; no (d)), Q13 resto (rec.: aviso previo de toda
salida a tercero; equipos vinculados tras D-28), Q14 (rec.: (c) disponibilidad de recursos BR-46 transitoria / (b) incompatibilidad
permanente), Q15 (aplazar hasta D-28), Q16 (rec.: dos términos: glosario terminológico = configuración; términos extraídos = resultado),
Q17 (tras D141-01), Q18 NUEVA (rec.: resultado distinto que reutiliza lo válido). Cardinalidades afectadas: RC-36 (pendiente; forma por
operación), RC-37/38/39 candidatas. Invariantes: IN-14 (soporte parcial), IN-15, IN-16. Consecuencia: decidir Q9, Q11, Q13 y Q18 antes
de reconciliar UC-33 a UC-40. Autoridad: Responsable. No es aprobación en bloque.
Texto propuesto para continuity-plan §14.2 fila D141-08 (columna Recomendación): «Decidir al menos Q9, Q11, Q13 y Q18 antes de
reconciliar UC-33 a UC-40; Q11 y Q13 ya están acotadas por BR-55 (1), BR-55 (4) y BR-53 (modelo conceptual, §9.1 y §9.2)».

### P-4 Para el agente de decisiones — D141-05 Clonación de voz (formato §143)
1 Pregunta exacta: ¿Se mantiene la exclusión de la clonación de voz (visión §9, 7dc9842) y con qué voces se atiende el doblaje?
  Propuesta de separación: (D141-05a) ¿se mantiene la exclusión para voces de terceros? (D141-05b) ¿se admite clonar la voz propia del
  Usuario con verificación? — porque la recomendación 1.4.1 («admitir voces … propias verificadas», continuity-plan.rst:794) ya
  implica clonación (H-D04).
2 Contexto: UC-37 y UC-38 aceptados (objetivo y flujo básico); UC-43 candidato «sin clonación»; candidato E-03 (voz por hablante)
  EXTENDS_EXISTING «con exclusión de la clonación»; VBP basa su doblaje en extraer la voz del hablante (speaker_clone.py) sin
  consentimiento exigido salvo telefonía (voiceblueprintpro-analysis §7.2).
3 Necesidad: NEED-05 (voz como producto), NEED-13 (escuchar en su idioma). Ninguna necesidad pide reproducir la identidad vocal.
4 Alternativas: (i) voz sintética genérica (predefinida del motor); (ii) voz asignada por hablante, elegida o diseñada (E-03, UC-38
  flujo propuesto); (iii) voice design por atributos (UC-43, DC-24); (iv) clonación de la voz propia del Usuario con verificación;
  (v) clonación de un tercero con referencia autorizada y consentimiento registrado (base declarada); (vi) clonación del hablante
  original sin consentimiento (patrón VBP).
5 Evidencia: VBP voice_profiles consent_text/audio/recorded_at, consent_basis own_voice|speaker_permission (profiles.py:1242-1330), gate
  solo en telephony/calls.py:488; Android PhoneDub exige consent=true (hallazgos vbp 1.4.1); OGAM: OuteTTS declara voiceCloning true en
  pruebas del submódulo privado (hallazgos speech 1.4.2, no ejecutables); licencias: OmniVoice cc-by-nc-4.0 en la revisión vigente
  (D141-06, R-37).
6 Restricciones: exclusión vigente (visión §9); licencias por revisión (D141-06); privacidad (BR-49 no decide); NEED-11.
7 Ventajas (i)-(iii): doblaje completo sin identidad de terceros, sin consentimiento ni referencia vocal; (iv)-(v): naturalidad.
8 Desventajas (i)-(iii): menos parecido al original; (iv)-(v): exigen consentimiento, verificación de identidad, revocación, licencias.
9 Riesgos (iv)-(vi): suplantación, uso no consentido, licencias no comerciales; sin riesgo registrado específico (continuity-plan).
10 Consecuencias funcionales: (i)-(iii) satisfacen UC-37/UC-38 y E-03 sin cambiar la visión; (iv)-(v) requieren modificar visión §9,
   UC-43 («sin clonación») y nuevos flujos de consentimiento.
11 Consecuencias conceptuales: con (i)-(iii) Voice Reference sigue descartado y DC-24 tiene origen predefinida|diseñada; con (iv)-(v)
   reaparece Voice Reference (concepto con consentimiento, base y revocación) y RC-40 se amplía.
12 Técnicas conocidas: motores con clonación (OmniVoice, OuteTTS) frente a voces predefinidas (Kokoro, sherpa-onnx); licencias por revisión.
13 Reversibilidad: mantener la exclusión es reversible; admitir clonación y distribuir voces clonadas es difícil de revertir.
14 Actividades condicionadas: FR de UC-37, UC-38 (E-03, flujo una voz por hablante), UC-43; selección de motores de voz.
15 Recomendación: mantener la exclusión completa (05a sí; 05b no por ahora); atender el doblaje con (i)-(iii); si en el futuro se admite
   (iv), registrar consentimiento con base declarada y licencia por revisión como condición de generación.
16 Autoridad: Responsable.

### P-5 Para requisitos (1.5.0) — sin modificar UC/BR (detalle en traceability §13.4)
- Flujo «procesar los elementos de una colección» (UC-40 / UC-33–36).
- Flujo de UC-34 «traducir un contenido sin transcripción previa» (análogo a UC-35 A1).
- Q18: UC-33 A7, UC-37 A4, UC-38 A3 frente a BR-55 (1).
- Regla candidata: aviso previo de toda salida de información a un tercero (generaliza UC-34 A5).
- Declarar si las precondiciones de UC aceptados (2.7.0) forman parte de lo aceptado.
- UC-18 A10 (perfil de procesamiento) como respuesta a Task de SmolChat y a los escenarios A–D.

### P-6 Continuidad
- Ninguna disposición de los 56 cambia; Workflow y Attempt siguen descartados; Execution Target no implica servidor obligatorio.
- Pendiente de otros agentes (no esperado): retrieval §126 (tecnología), linked-devices (servidor SmolChat, Personal Mesh) para Q13/Q15,
  product-platform (D141-01) para Q17 y candidatos de C19.

## Cierre (commits en ws/domain, sin push)
- 2eaee1d Refine segment, revision and execution target (domain-model, domain-dictionary)
- c1512b4 Classify reusable settings, glossary and search (capabilities)
- 5d735bb Distinguish coverage classes of the 56 candidates (traceability)
- (4.º) Integrate device and search findings (domain-model, capabilities): propuestas P6 de linked-devices (DC-28, Q13 alt. (g), Q15)
  y §5 de retrieval (X-01, condición por idioma, revisión buscada abierta) integradas.
Verificación: siete gates PASSED sobre 5d735bb con la vista de disposición aplicada solo en el árbol (restaurada); 4.º commit: sphinx -W,
check_links y check_requirements_model OK; la vista sigue necesitando solo los recuentos de P-1 (diff en /tmp/w142work/disposition-view.diff).
Ningún commit toca archivos prohibidos (git show --stat). Diagramas PlantUML no modificados.
Métricas: hallazgos nuevos 4 (H-D01 Task, H-D02 tensión Q18, H-D03 proveedor en precondiciones, H-D04 D141-05 inconsistente);
reutilizados/corroborados: 56 candidatos (sin reevaluar), 9 preguntas, descartes Workflow/Attempt; evidencia de otros agentes usada:
retrieval (O-04, O-06, O-07, O-08, X-01), linked-devices (P6), ogam-resources (Q14), speech (OuteTTS voiceCloning); no verificados: ninguno propio.
Limitación: product-platform (D141-01) no consolidado aún → Q17 y candidatos de C19 sin evidencia nueva.
