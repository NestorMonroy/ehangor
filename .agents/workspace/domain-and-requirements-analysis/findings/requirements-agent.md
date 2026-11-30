# Hallazgos — Analysis Agent `requirements` (ehangor 1.4.0; grupos P, Q, R, S: §99–§115, §226)

Estado: COMPLETADO (último commit `31723ca`; siete verificaciones en verde sobre árbol limpio).
Worktree: /tmp/w140-requirements, rama `ws/requirements` desde `analysis/product-vision-and-domain` (`0f844b6`).
Convención: **[H]** hecho verificado (ruta:línea o comando), **[I]** inferencia, **[Hip]** hipótesis, **[P]** propuesta.

## 0. Línea base medida (hito 0)

- `uv run python -m tools.requirements.check_requirements_model` → código 0 [H]:
  `43 UC, 41 specifications, 41 basic flows, 396 alternative and exception flows, 213 basic steps, 133 FR, 137 criteria, 55 BR, 76 SUP, 28 D, 42 R`.
- Restricciones del verificador que condicionan la edición [H]:
  - `requirements_sources.definitions`: toda fila de tabla de `doc/requirements/business-rules.rst` cuya
    primera celda empieza por `BR-NN`, fuera de «4. Reglas retiradas», es una **definición**; una segunda
    fila con el mismo `BR-NN` rompe el verificador (doble definición). → Las tablas nuevas de ese archivo
    no pueden empezar por `BR-NN`.
  - `relation_rows(..., BUSINESS_REQUIREMENTS, "BReq-")`: cada fila cuya primera celda es exactamente
    `BReq-N` aporta UC a la matriz; una fila posterior con el mismo `BReq-N` **sustituye** a la anterior
    (diccionario). → Las tablas nuevas de `business-requirements.rst` no pueden tener primera celda `BReq-N`.
  - La matriz `traceability-matrix` de `traceability.rst` es generada; no se edita.
- Fuentes leídas: instrucción §99–§115 y §226 (`/mnt/user-data/uploads/08916d6e-…`, líneas 2064–2372, 4625–4640);
  `doc/requirements/{business-rules,requirements-classification,business-requirements,traceability}.rst`;
  `doc/knowledge-base/methodology/work-product-model.rst` §11, §12, §14.1, §14.3, §27;
  `doc/business/{stakeholders-and-needs,business-objectives}.rst`; `doc/product/vision.rst` 2.0;
  `doc/analysis/{domain-model,processes,capabilities}.rst`; `doc/standards/requirements-and-modeling.rst` §5.2;
  registro de decisiones (`doc/project-management/governance.rst`, D-1..D-24 Aprobada, D-25..D-28 Pendiente).
- `/tmp/ctx140/findings/domain.md` **no existe** al empezar: se usan los nombres del modelo conceptual
  vigente (`doc/analysis/domain-model.rst` §2) y se marcan «por revisar con el agente domain».

## 1. Trabajo restante
- [x] BR `96327f5` · BReq `d0883fb` · StReq y contrato `e03fb43` · trazabilidad `713059e` · FR/UC `63463e1` ·
  vista de disposición regenerada `31723ca` (recuentos de enlaces entrantes).
- [x] `run_checks` sobre `31723ca`, árbol limpio: format, lint, types, architecture, requirements, docs, tests PASSED (código 0).
- Sin push (lo integra la coordinación).

## 2. Hito BR (commit `96327f5`)

Cambios: `doc/requirements/business-rules.rst` (cabecera + §6 nuevo: 6.1 población, 6.2 ficha de las 55,
6.3 hallazgos BRF-01..BRF-10, 6.4 reglas y modelo conceptual); `doc/requirements/requirements-classification.rst`
(cabecera + §5 nuevo: correspondencia de las 11 categorías de §100, naturaleza de cada regla, políticas).
Ninguna BR cambia de texto, tipo, sección, estado ni identificador; población 55 BR (verificador: código 0).

Resultados [H = medido en el archivo; I = lectura analítica]:
- 55 examinadas: 18 coherentes, 34 con hallazgo, 1 divergente (BR-13), 2 solo dependientes de medición
  (BR-28, BR-43); 11 con alguna dependencia (D-25, D-27, D-28, diseño §18.4, política por defecto, mediciones).
- Naturaleza [I]: 36 reglas, 6 definen una condición (BR-01, 05, 06, 08, 26, 27), 8 candidatas a FR
  (BR-11, 19, 21, 24, 39, 43, 45, 48), 3 candidatas a requisito de diseño (BR-07, 25, 35), BR-51 regla con
  decisión comercial, BR-54 decisión comercial aplicada como regla. Ninguna reclasificada (propuesta para 1.5.0).
- Compuestas nuevas [I]: BR-12, BR-29, BR-48 (además de las 15 de H-04).
- BRF-02: 7 reglas redactadas respecto de `run` (CLI) frente al principio 2 de la visión → editorial, mismo id.
- BRF-03: 6 reglas con mecanismos de Windows → aclaración.
- BRF-05: solapamientos BR-03/41, BR-17/31, BR-07/26; BR-13→BR-32 (sustitución ya declarada, sin nueva BR).
- BRF-06: BR-46 (elegibilidad) no incluye el acceso comercial que BR-54 (2) admite.
- BRF-09: BR-19..21 sin decisión de origen citada; BR-12 con decisión sin `D-n`.
- BRF-10: BR-48 sin NEED (P-E es hipótesis sin NEED); «mover» de BR-52 sin flujo.
- Ninguna BR contradice la visión en su directiva; ninguna impone modelo de organización.
- 35 de 55 BR no figuran en ninguna columna «Influido por» de los BReq [H] (las 55 sí tienen «Usada en»).
- Catálogo de condiciones de fallo no cita BR-08 ni BR-27 [H: grep].

### Propuestas para el agente `domain` (nombres por revisar)
- Conceptos sin lugar en el modelo vigente: unidad de almacenamiento, credencial, conceptos del envío
  (procedencia, prioridad, orden, elegibilidad, disponibilidad: BR-46), modo privado, dependencia multimedia,
  acceso comercial; operaciones sobre un resultado (BR-52); especificación/ejecución de procesamiento (BR-55).
- **Ambigüedad «procedencia»**: quién pidió el job (BR-46, BR-48) frente a de qué contenido/actividad
  procede un resultado (visión principio 4, NEED-05).
- **Ambigüedad «perfil»**: perfil de utilización (P-A..P-E, stakeholders §3) frente a perfil de descarga/acceso (UC-18, UC-19, BR-33).
- Estados del resultado (BR-29) pertenecen al modelo de estados.

## 3. Hito BReq (commit `d0883fb`)

`doc/requirements/business-requirements.rst`: cabecera + §4 nuevo (contrato aplicado a los 7, resumen,
necesidades sin BReq, relación con estado futuro). §1 intacto (la matriz generada no cambia).
- Incidente evitado: una tabla de resumen con primera celda `BReq-0N` vació la matriz (42 problemas);
  corregido con primera celda `BReq-0N (§4.1)` antes del commit [H].
- Diagnóstico [I]: BReq-01, 03, 07 requisitos de negocio; BReq-02 mezcla necesidad y solución («cola
  persistente») y agrupa varios resultados; BReq-04 solución técnica (ADR-0032); BReq-05 repite BR-54 y
  ADR-0036; BReq-06 enumera funcionalidades, mezcla NEED-04 y NEED-05 y **contradice visión §9** al nombrar
  «colecciones». BReq-07 justificado por OBJ-01 (incoherente; stakeholders §6 asocia NEED-07 a OBJ-05).
- BReq-04 «todos los UC» no se refleja en la matriz (no cita identificadores) [H].
- Candidatos propuestos (sin id): NEED-07 (dónde se procesa, recursos), división de BReq-06 (NEED-04).

### Propuestas para el coordinador (stakeholders-and-needs, autoridad ajena)
- NEED-11 mezcla una necesidad (credenciales) con una restricción del Responsable (controles de los sitios);
  el contrato §12.2 campo 22 trata «no depender de PO Tokens» como restricción, no necesidad.
- No hay NEED de automatización (P-E, SUP-I01, BR-48).
- Tabla §6: NEED-07 → BReq-07 cubre solo la privacidad.

### Propuestas para el agente `business` (capabilities, business-objectives)
- C09 (recursos) → BReq-02 en capabilities.rst frente a NEED-07 → C09 → BReq-07 en stakeholders §6.
- BReq-07 justificado por OBJ-01 en business-requirements §1 frente a NEED-07→OBJ-05 y NEED-11→OBJ-01.
- C12 (portabilidad, UC-22) → BReq-01: relación débil.

## 4. Hito StReq y contrato (commit `e03fb43`)

- Nuevo `doc/requirements/stakeholder-requirements.rst`: 7 candidatos (StReq-01..06, StReq-08), todos de SH-01.
  StReq-04, 05, 06 heredan necesidad **hipótesis**. StReq-06 solo cubre la privacidad de NEED-07; StReq-08 solo las
  credenciales de NEED-11.
- **StReq-07 (NEED-08) no se crea** [I]: orientación de negocio declarada por el Responsable (ADR-0032, OBJ-03), no
  expresada por el Usuario; duplicaría el enunciado propuesto para BReq-04; «capacidades esenciales» sin definir (D-27).
  El número queda sin asignar.
- Toctree de `doc/requirements/index.rst` y fila de disposición añadidas; vista regenerada (306 archivos, 0 problemas).
- WPM: §12.1, §12.2 reescritos con la autoridad nueva (SH-NN, NEED-NN, estados medidos); §12.3 campos 5, 8, 9, 11, 12,
  13, 20, 21, 22, 23, 24 + tabla de cualificación (§107) y nota de no circularidad; §27.3 «resuelta por 1.4.0 §106 (b)»;
  §11.1 nota del campo 11.

### Propuestas para el coordinador (autoridad ajena)
- `doc/business/stakeholders-and-needs.rst` §6: NEED-08 → «—» en StReq; NEED-07 → «StReq-06 (privacidad)»;
  NEED-11 → «StReq-08 (credenciales)». Párrafo final del §6: añadir NEED-08 a las necesidades sin StReq.
- WPM §2 (fila «Requisito de stakeholder: No existe», l.~132), §5 (l.~403), §21 métrica (l.~2880, «Cualificado: No»),
  §23 (l.~3593), §24 (l.~3695), §26 (l.~4028): describen la 1.2.1; fuera de mi autoridad (solo §11.x, §12.1–12.3, §27.3).
- `doc/knowledge-base/traceability/semantic-relations.rst`: extremos nuevos de `JUSTIFIES` (NEED → OBJ, NEED → BReq,
  BReq → StReq) y `SATISFIES` (UC/SUP → StReq).
- WPM §14.3 (contrato BReq) campo 11: añadir `JUSTIFIES` desde NEED; §14.1 campo 9/14: compuestas 18 tras BRF-04 (fuera
  de mi autoridad).
- Verificador: reconocer `StReq-NN`, `NEED-NN`, `SH-NN` como identificadores (control propuesto, no implementado).

## 5. Hito trazabilidad (commit `713059e`)

`doc/requirements/traceability.rst`: cabecera; §6 H-43..H-46; §7 una limitación; §8 13 relaciones por tipo (§112/§113);
§9 cobertura (§114); §10 información y condiciones para la 1.5.0 (§115). Enlaces de StReq/WPM a §8 pasan a `:ref:`.
Hallazgos de cobertura [H salvo indicación]:
- Capacidades sin necesidad: C02, C06, C12, C14 (columna «Capacidades» de stakeholders §6 frente a capabilities.rst).
- Capacidades ↔ procesos y procesos ↔ conceptos: **no declaradas** en ninguna autoridad.
- NEED-11 cita SH-07; la fila de SH-07 dice «— (su interés se expresa como restricción)».
- NEED-06 atribuida a SH-01 en §4, pero §6 dice que ningún interesado la expresó.
- OBJ-05 («procesar») no recoge «organizar», que NEED-04 le atribuye y que la visión 2.0 incluye.
- 17 pasos de flujo básico (FR) citan una BR; 14 FR tienen «el worker» como sujeto; 11 FR nombran yt-dlp/ffmpeg/ffprobe/deno.

## 6. Hito FR/UC (commit `63463e1`) y cierre

`traceability.rst` §11: 43 UC leídos (16 alineados, 9 con necesidad inferida, 5 con necesidad hipotética, 4 de
justificación poco clara: UC-16, UC-22, UC-30, UC-31; 1 potencialmente insuficiente: UC-25; 6 requieren revisión:
UC-37, 38, 40, 41, 42, 43; 2 retirados). FR en 6 grupos (43 + 7 + 48 + 30 + 1 + 4 = 133). Conceptos ambiguos:
procedencia, perfil, medio/contenido, resultado/complementario/derivado, job/trabajo, colección/playlist/proyecto, sitio.
Insuficiencias registradas como escenarios (no UC). Catálogo funcional **no cualificado**.

Poblaciones verificadas tras el último commit [H]: 43 UC, 133 FR, 137 criterios, 55 BR, 76 SUP, 28 D, 42 R (sin cambio).

## 7. Limitaciones
- `/tmp/ctx140/findings/domain.md` no existía durante el trabajo: los conceptos usan el modelo conceptual vigente y
  quedan marcados para revisar con el agente `domain`.
- La relación UC → NEED es **inferida** (ninguna autoridad la declara); la naturaleza de cada BR (§5.2 de la
  clasificación) y el diagnóstico de los BReq son lecturas analíticas, no reclasificaciones aprobadas.
- No hay elicitación con usuarios: StReq-04..06 heredan necesidades hipotéticas.
- Las relaciones nuevas (NEED→OBJ/BReq, SH/BReq→StReq) no tienen verificador.
- Posibles conflictos de fusión: `document-disposition.rst` (vista generada) y `work-product-model.rst` si otros
  agentes los tocan; regenerar la vista tras integrar.

---

## 8. Segunda asignación (worktree /tmp/w140-requirements2, rama ws/requirements2 desde 261d966)

Commits: `2a49603` reglas (BRF-11, BRF-12, nombres de conceptos) · `af0acef` trazabilidad (H-47..H-49, §11.5,
fila «job y ejecución» en §11.3, §9) · `ecf5e02` modelo de productos §2, §13.4, §13.5, §26 (DV-13).

1. **DV-06 → BRF-12** (business-rules §6.3; BR-29 sin cambio de texto). BR-29 es la autoridad de los estados; el §13.13
   mezcla obligatoriedad y estado; «no pedido» contradice BR-29; «ausente al consultar» (§13.13) = «desaparecido
   después» (BR-29). Hueco: ninguna regla dice cuándo un resultado es «no verificable» (RT-08 inferida).
2. **DV-07** registrado en traceability §11.5 y H-47 (+ B-03). Los UC ya especifican las transiciones (UC-04 A2/A3,
   UC-05 A3, UC-10 A1): la divergencia es solo del análisis.
3. **DV-12** registrado en §11.5 y H-48; UC-42 no editado.
4. **«Procedencia» → BRF-11**: «procedencia del job» en BR-46, BR-47 y BR-48 (editorial, mismo id). BR-47 pasa de
   coherente a «con hallazgo» → recuento 17 coherentes / 35 con hallazgo.
5. **DV-13** aplicado en WPM §13.4/§13.5 (+ §2 fila «Diccionario del modelo» y §26 ejemplos). No tocado: §20 (fila
   «reintentable», cualificación histórica de la 1.2.x). DV-14 fuera de mi autoridad (estrategia documental §12,
   índice de la base de conocimiento).
6. **Nombres reconciliados** en business-rules §6.2 y §6.4 con domain-model §2 y domain-dictionary §3. Siguen sin
   entrada en el diccionario: unidad de almacenamiento, credencial (como entrada propia), dependencias multimedia →
   propuesta al agente domain.

### Propuesta de texto para `doc/requirements/requirements-analysis.rst` §13.13 (autoridad ajena; coordinador)
- Fila «Estado de un resultado (D-15)» → «Los de BR-29: en proceso, publicado, fallido, ausente (opcional no
  disponible), desaparecido después, no verificable. La obligatoriedad (obligatorio u opcional) es un atributo del
  resultado pedido, no un estado; lo no pedido no es un resultado (BR-29). Modelo: comportamiento §1.4».
- Diagrama `doc/requirements/diagrams/requirements-analysis-job-lifecycle.puml` (+ SVG regenerado):
  - añadir `[*] --> SKIPPED : playlist entry unavailable or duplicate (UC-04 A2, A3)`;
  - añadir `CANCELLATION_REQUESTED --> COMPLETED : finished before seeing the cancellation (UC-05 A3)`;
  - cambiar la etiqueta de `CANCELLATION_REQUESTED --> CANCELLED` a `worker stopped, or recovered at start`;
  - añadir `SKIPPED --> [*] : purged with its playlist (UC-10 A1)`;
  - sustituir `PENDING --> PENDING : not eligible (...)` por `note right of PENDING : eligibility is calculated
    at admission (condition, pause, window, upcoming live); not a state`.

### Decisión propuesta (7): SUP-P10 amplía C09; C16.7 lo consume
- Hecho [H]: SUP-P10 está en la categoría P (Rendimiento y recursos, clasificación §3 → RNF); su objeto es la
  cualificación del **dispositivo** (detectar hardware y backends, comprobar corrección, medir rendimiento, conservar la
  configuración cualificada por equipo, invalidarla al cambiar las condiciones); capabilities §5 ya lo pone en la
  dimensión «Disponibilidad de recursos» → C09; C16.7 se define como «modelos disponibles, íntegros, compatibles y con
  licencia» (UC-39).
- Propuesta [P]: SUP-P10 **amplía C09** (recursos del equipo, ahora también para el procesamiento, H5). Su paso
  «identificar la compatibilidad de un modelo con el hardware» es la frontera: C16.7 lo **usa** para ofrecer modelos
  compatibles (relación «habilita» C09 → C16.7), sin que el SUP pase a C16.7. Motivo: un SUP de recursos asignado a una
  capacidad de modelos dejaría C09 sin las dimensiones de dispositivo y ataría la cualificación del equipo a una
  tecnología (modelos de inferencia), contra el principio 1 de la visión. No edito capacidades (agente business).

---

## 9. Correcciones de la auditoría (worktree /tmp/w140-requirements3, rama ws/requirements3 desde eb93219)

Commits: `055a07a` trazabilidad (QA140-01) · `57de198` premisa no cumplida de StReq (QA140-11) · `cbfb554` modelo de
productos §2, §5, §8, §19.1, §21, §23, §24, §26 (propuesta 4 de obligations.md; §8 y §19.1 añadidos porque repetían la
misma afirmación falsa). Siete verificaciones en verde sobre `cbfb554`; poblaciones sin cambio.

QA140-01, reconciliado con las autoridades integradas [H]: OBJ-05 recoge la organización (objetivos §1); SH-07 cita
NEED-11 (stakeholders §2); capacidades sin necesidad: solo C06 (y la candidata C19); procesos → capacidades (processes §2,
fila «Capacidades») y conceptos → procesos (domain-model §4, campo «Contexto») declaradas; DC-01/DC-02 con
«Responsabilidad»; NEED-07 → OBJ-05, con OBJ-01 solo como propuesta al Responsable (objetivos §8); condición 5 de §10 =
decisiones Q1–Q8 y ambigüedades abiertas. UC-22, UC-30, UC-31 pasan a «necesidad inferida» (vía C12/C14); UC-16 sigue
«poco clara» (C11 → NEED-03 justifica UC-01). Recuento §11.1: 16 / 12 / 5 / 1 / 1 / 6 / 2.
- Nota: en HEAD `eb93219` la tabla §6 de stakeholders-and-needs aún dice NEED-07 → «OBJ-01, OBJ-05»; el texto de la
  trazabilidad ya refleja la reversión anunciada por la coordinación.
