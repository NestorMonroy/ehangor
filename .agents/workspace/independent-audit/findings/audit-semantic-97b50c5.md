# Auditoría semántica independiente de la ejecución ehangor 1.4.3 (§197)

Prefijo de hallazgos: `AS`. Auditor independiente: no participó en el trabajo
auditado. Ninguna declaración de la coordinación, de un agente, de un mensaje
de commit ni de RUN-1.4.3 se acepta como prueba: cada afirmación se contrasta
con el contenido de `97b50c5`. Las inferencias se marcan como **[Inferencia]**.

## Alcance

Lo cambiado en `git diff 5d15513 97b50c5 -- doc` (105 archivos, +6107/−633) y
lo que esos cambios afirman, en las dimensiones del §197: independencia
tecnológica (§125–§132, §165–§174), visión, interesados, actores y roles
(§52–§56), dominio (§157–§164), requisitos (§165–§169), arquitectura y ADR
(§140–§152), autoridades (§192–§194), clasificaciones (§141) y trazabilidad.
Comprobación de la guía 5.2.3 de Apple citada en
`doc/knowledge-base/research/multiplatform-organization-analysis.rst`, §17.2.

## Configuración auditada

- Auditada: `97b50c5` (rama `process/agent-development-reconciliation`).
- Partida: `5d15513` (`develop`).
- Historia: `git log --first-parent 5d15513..97b50c5` (16 commits de primer
  nivel; fusiones `b59875f` … `4c7d65c`).
- Worktree del auditor: `/tmp/w143-audit-semantic`, rama `ws/audit-semantic`.

## Método

1. Lectura de la instrucción 1.4.3 (§2, §5, §6, §52–§56, §79, §93–§96,
   §110–§115, §125–§132, §140–§152, §157–§174, §192–§197) y de la 1.4.1, §33.
2. `git diff 5d15513 97b50c5 -- doc` guardado y recorrido por archivo; lectura
   completa de los cambios en visión, objetivos, análisis estratégico,
   interesados, actores, procesos, modelo conceptual (§12), diccionario,
   ADR (todos los archivos tocados y ADR-0041), índice de decisiones,
   clasificación de la arquitectura, arquitectura objetivo, caso de
   desarrollo, gobierno, riesgos, multiplataforma §17, trazabilidad §14,
   clasificación de requisitos §6 (inicio e inventario) y RUN-1.4.3.
3. Búsquedas con `git grep` en `97b50c5` de las expresiones del §173, de
   lenguaje de selección tecnológica (elegido, seleccionado, recomendado,
   adoptado, nombres de lenguajes y *frameworks*), de términos de elevación
   (aceptado, aprobado, validado, demostrado, cualificado) y de las
   declaraciones del Responsable.
4. Recuentos independientes: disposiciones de ADR, campos
   `:Revalidación (1.4.3):`, población de ADR, conceptos, relaciones,
   invariantes y preguntas del modelo conceptual, contratos de
   `import-linter`, *gates* de `tools/verification/run_checks.py`.
5. Ejecución de `uv run python -m tools.requirements.check_requirements_model`
   en `97b50c5`.
6. Contraste de citas con las fuentes del entorno: instrucciones 1.4.1, 1.4.2
   y 1.4.3, `/tmp/babok/babok.txt`, `/tmp/pmbok8/pmbok8.txt`,
   `git show fd20093:doc/requirements/vision.md`.
7. Consulta web de `https://developer.apple.com/app-store/review/guidelines/`
   el 2026-11-30 (dos tramos de la página).

## Hallazgos

### AS-01 — Media — La auditoría de ADR no identifica los 17 puntos en 8 de 41 ADR

**Evidencia.** `doc/architecture/decisions/index.rst:154` («Método») afirma:
«Los 17 puntos del §144 de cada ADR … están en los hallazgos de la actividad
(`.agents/workspace/architecture-revalidation/findings/adr-audit.md`)». En ese
archivo, ocho entradas agrupan los puntos 4 a 10 (problema, contexto,
supuestos, alcance, alternativas, decisión, consecuencias) en una frase y, en
siete, también los puntos 13 y 14:

- `adr-audit.md:96` ADR-0015 («4–10. Nombre de paquete y carpeta.»)
- `adr-audit.md:123` ADR-0024 («4–10. …»; «13–14. …»)
- `adr-audit.md:126` ADR-0025 («4–10. El material se distribuye con el proyecto.»)
- `adr-audit.md:132` ADR-0027 («4–9. …»)
- `adr-audit.md:135` ADR-0028 («4–9. …»)
- `adr-audit.md:159` ADR-0036, `:162` ADR-0037, `:171` ADR-0040 («4–10. …»; «13–14. …»)

Comprobación: `grep -E '^1\. (Identidad: )?ADR-00[0-9]{2}'` sobre
`adr-audit.md` (41 entradas, ADR-0001 con formato «Identidad:») y búsqueda de
los rangos «4–10», «4–9», «13–14». El §144 exige identificar cada punto y «no
limitar la auditoría a títulos o estados».

**Causa probable [Inferencia].** Condensación de los ADR de menor riesgo para
ahorrar extensión.

**Corrección propuesta.** Completar los puntos 4 a 10 y 13 a 14 de esas ocho
entradas en `adr-audit.md`, o calificar en el índice que en esos ocho ADR los
puntos 4 a 10 se resumen; mientras tanto, no declarar cobertura completa.

### AS-02 — Media — La alternativa «procesamiento mediante servidor» no se reconcilia con ADR-0032, decisión 7

**Evidencia.** ADR-0032 (Aceptada) dice: «No se construye un servidor»
(`adr-0032-reusable-engine-and-platform-capabilities.rst:69`) y rechaza
«por ahora» la opción 3 «Convertir el producto en cliente-servidor» (misma
ADR, opciones). Los textos de la 1.4.3 mantienen el servidor como alternativa
(§112, §173) sin mencionar esa decisión:
`multiplatform-organization-analysis.rst:1714` (§17.5),
`continuity-plan.rst:2370` (§16.1), `requirements-classification.rst` §6,
`traceability.rst:2514`. En la auditoría del ADR, el punto 15
(«Contradicciones») de ADR-0032 solo registra la cifra de 26 casos de uso
(`adr-audit.md:147`) y el motivo `REVALIDATE` del índice trata solo los niveles
de reutilización. La tabla del §148 (`adr-audit.md:213`) cita la decisión 7
como «Servicio común: rechazado por ahora», sin relacionarla con el §173.

**[Inferencia].** Probablemente no hay contradicción material: la opción 3 y
la decisión 7 tratan la arquitectura de la cola (2.3.0), no la inferencia
remota de D-28. Pero el texto no lo dice y una lectura literal de una ADR
aceptada excluye un servidor propio, que el §173 pide mantener «conforme a sus
autoridades».

**Corrección propuesta.** En `adr-audit.md` (punto 14 o 15 de ADR-0032) y en
el motivo del índice: delimitar el alcance de la decisión 7 (ejecución de la
cola en Windows) frente a las modalidades del §173, o registrar como decisión
reservada si la decisión 7 alcanza al procesamiento.

### AS-03 — Media — El vocabulario de diseño sigue declarado «diccionario canónico» (§140)

**Evidencia.**
- `doc/knowledge-base/methodology/grapple.rst:90`: fila «5. Diccionario del
  modelo» → «:doc:`Vocabulario </architecture/design-vocabulary>`, declarado
  diccionario canónico». La línea fue tocada en esta ejecución (solo cambió el
  destino del enlace: `git diff 5d15513 97b50c5 -- doc/knowledge-base/methodology/grapple.rst`).
- `doc/engineering/documentation-strategy.rst:703`: «**Autoridad actual:**
  ``architecture/00-vocabulary.md``, declarado diccionario canónico … El
  modelo conceptual remite a él y no define de nuevo». El archivo está en el
  diff de la ejecución (2 líneas) y conserva además la ruta antigua `.md`.

Ambas contradicen la delimitación añadida en
`doc/architecture/design-vocabulary.rst` («no sustituyen al diccionario del
dominio») y el §140 («No permitir que estas definiciones sustituyan al
diccionario del dominio»); el diccionario del dominio es autoridad desde la
1.4.0.

**Corrección propuesta.** En ambos documentos, remitir el significado de los
términos al diccionario del dominio y el vocabulario de diseño a la
realización actual, o anotar la reclasificación conservando el texto
anterior como antecedente.

### AS-04 — Baja — La población de preguntas del modelo conceptual declara 19, pero hay 21

**Evidencia.** `doc/analysis/domain-model.rst` contiene filas Q1 a Q21
(`git show 97b50c5:doc/analysis/domain-model.rst | grep -oE '^   \* - Q[0-9]+$'`);
Q20 y Q21 las añadió `013f3fc` en esta ejecución. Sin embargo: `:Estado:`
(línea 8) dice «nueva Q19»; §12 (línea 3070) «Se añade una pregunta (Q19)»;
§12.1 (línea 3106) «La 1.4.3 añade Q19» y (línea 3116) «Q1 a Q19 … siguen
pendientes»; la tabla de balance (línea 3727) «19 … Q19 nueva». Solo el
párrafo de §9 (línea 2334) menciona Q20 y Q21.

**Corrección propuesta.** Actualizar `:Estado:`, §12, §12.1 y el balance a 21
preguntas (Q19 a Q21 nuevas, con su origen), o mover Q20 y Q21 a otro registro
y explicarlo.

### AS-05 — Baja — Afirmación obsoleta sobre el estado de la arquitectura objetivo

**Evidencia.** `doc/knowledge-base/methodology/framework-integration.rst:1132`
(añadido en esta ejecución) dice que el `:Estado:` de la Parte 3 «dice
"Analysis and Design cerrado"» y lo propone al responsable del documento. En
`97b50c5`, `doc/architecture/target-architecture-and-evolution.rst:8` ya dice
«análisis y diseño del alcance heredado … **No es el cierre del análisis y
diseño de ehangor.**» y el texto original está en `:Estado histórico:`.

**Corrección propuesta.** Actualizar la fila: el `:Estado:` está reclasificado
(§141) y el texto anterior se conserva como estado histórico.

### AS-06 — Baja — Las distinciones del §52 no coinciden entre actores y coordinación de agentes

**Evidencia.**
- `doc/analysis/actors.rst:94`: «Agente de implementación» es «Denominación
  del gobierno para quien ejecuta los roles de proyecto delegados»; §3.1 enumera
  como roles de proyecto solo los nueve roles del gobierno, §2.
- `doc/project-management/agent-coordination.rst:349` (§15, *Project Role*):
  «Los roles del gobierno, §2 **y los tres de ADR-0023** (Responsable del
  proyecto, Agente de implementación, Evaluador en Windows)».
- `doc/business/stakeholders-and-needs.rst:209`: el «Conteo por clase de
  evidencia (8 interesados)» incluye SH-03 y SH-04, que la misma reconciliación
  califica como roles de proyecto («no interesado del producto», fila SH-04).

La coordinación declara que, si difieren, prevalece la autoridad de actores,
lo que limita el efecto, pero la contradicción persiste en el texto.

**Corrección propuesta.** Alinear el §15 de la coordinación con actores, §2 y
§3.1 (o al revés, con la decisión del Responsable sobre la lectura de
ADR-0023), y contar SH-03 y SH-04 aparte de los interesados.

### AS-07 — Baja — «D-28 lo niega expresamente» eleva el alcance de D-28

**Evidencia.** `doc/requirements/traceability.rst:2514`: para «Servidor como
condición universal de doblaje», «**Ninguna autoridad lo establece**
(comprobado); D-28 lo niega expresamente». D-28 dice «No todas las funciones
necesitan servicios externos» (`requirements-analysis.rst:5948`) y el modelo
de negocio «no se deduce … que todas las funciones de IA necesiten servicios
externos». Eso niega la universalidad para *todas* las funciones; no dice nada
del doblaje en particular. El plan de continuidad, §16.1, lo formula
correctamente. La primera parte («ninguna autoridad lo establece») sí la
confirma este auditor (búsqueda sin coincidencias en `doc/`, salvo las
descripciones de referencias externas como VoiceBlueprintPro).

**Corrección propuesta.** «D-28 no lo establece: dice que no todas las
funciones necesitan servicios externos».

### AS-08 — Baja — La importación figura a la vez como dirección declarada y como cambio de dirección

**Evidencia.** `doc/business/stakeholders-and-needs.rst:530`: la importación
«figuraba como investigación pendiente "sin necesidad registrada" y **ahora es
dirección declarada**». `doc/product/vision.rst:155`: «Incorporar la
importación a la enumeración **cambia la dirección** y queda para el
Responsable». La 1.4.3, §2, enumera la importación entre las capacidades que
«representan la dirección del producto».

**[Inferencia].** La intención probable es que la visión no se modifique sin
aprobación; la redacción, sin embargo, contradice que la dirección ya esté
declarada.

**Corrección propuesta.** En la visión: «Incorporar la importación al texto
de la visión queda para el Responsable; la 1.4.3, §2, la declara como
dirección, no como funcionalidad aprobada».

### AS-09 — Baja — Lectura de fases incoherente para el alcance heredado en el caso de desarrollo

**Evidencia.** `doc/engineering/development-case.rst:153` lee el alcance
heredado como «Elaboración (E2) con implementación hecha; el hito de
arquitectura del ciclo de vida depende de la campaña de Windows», pero las
filas «Diseño» (línea 181) e «Implementación» (línea 185) lo leen como
«Construcción para el alcance heredado». Si el hito de arquitectura no se ha
alcanzado, esa misma lectura no sitúa el diseño en Construcción. La columna se
declara interpretación, no aprobación, lo que reduce la severidad.

**Corrección propuesta.** Unificar la lectura del alcance heredado en las
tres filas, o explicar la diferencia (implementación hecha en Elaboración, sin
el hito de Construcción).

## Comprobaciones que pasaron

1. **§173.** Las dos expresiones aparecen solo para negar que estén aprobadas:
   `multiplatform-organization-analysis.rst:1714`, `continuity-plan.rst:2370`,
   `requirements-classification.rst` §6 («Lo que no aparece»), modelo
   conceptual (Q13). Ninguna autoridad de `doc/` hace del servidor una
   condición del doblaje ni contiene «servidor para tareas pesadas»
   (búsqueda propia de doblaje/voz/TTS cerca de servidor o remoto en `doc/`).
   Las cuatro modalidades se mantienen como alternativas.
2. **No se selecciona tecnología.** Ningún texto añadido elige lenguaje,
   *framework*, runtime ni arquitectura objetivo. Las coincidencias de
   «elegida» y «recomendada» son estados históricos (ADR-0034 «Propuesta
   recomendada»), la opción 3 de ADR-0041 o grados de evidencia de la
   cualificación. Multiplataforma §17 dice «viabilidad, no selección» y §17.5
   no adopta ningún patrón.
3. **Guías de Apple** (consulta del auditor, 2026-11-30): la página muestra
   «Last Updated: October 16, 2026». El texto de 5.2.3 (Audio/Video
   Downloading) y el de 5.2.2 coinciden literalmente con
   `multiplatform-organization-analysis.rst`, §17.2. La cita parcial de 2.5.2
   («[Apps] may not download, install, or execute code …») es fiel al
   original («nor may they download, install, or execute code which
   introduces or changes features or functionality of the app, including other
   apps»). La interpretación (restricción de canal y de ejecución, no nominal)
   se declara evaluación propia. MP-26 es correcto: la fila de fuentes de
   `requirements-analysis.rst:4835` dice «La página no muestra fecha de
   versión».
4. **Población de ADR:** 41 archivos `adr-*.rst` en `97b50c5`. Disposiciones
   de la tabla del índice: RETAIN 24, RESTRICT 9, REVALIDATE 4, DEFER 2,
   HISTORICAL 2 (total 41), igual que la línea «Resultado». 13 ADR tienen el
   campo `:Revalidación (1.4.3):`, exactamente los 9 RESTRICT y los 4
   REVALIDATE.
5. **Texto de los ADR.** Los únicos cambios en los ADR existentes son el campo
   de una línea `:Revalidación (1.4.3):`, la `:Nota:` de ADR-0022 y la
   redirección de enlaces por el renombrado de documentos (ADR-0011, 0013,
   0014, 0015, 0016, 0017, 0022, 0023, 0028, 0032). Ningún contexto, decisión
   ni estado cambió (diff de cada archivo revisado).
6. **ADR-0041 y nota de ADR-0022.** El principio y la tabla coinciden
   literalmente con la 1.4.3, §93; el estado «Orientación aceptada» se apoya
   en esa disposición y marca como propuestos los criterios 3 y 4. La nota de
   ADR-0022 conserva su texto como configuración histórica (§93: «No borrar el
   ADR histórico»).
7. **Afirmaciones de hecho del índice:** ADR-0029 dice «PENDIENTE» (líneas 22
   y 24) y ADR-0034 dice «validada en Windows por T33» (línea 28); ADR-0021,
   decisión 4 («al cerrar cada iteración», línea 38), frente al plan de E2,
   línea 15 (campaña única). 14 contratos `import-linter` en `pyproject.toml`.
8. **§141.** El `:Estado:` de la arquitectura objetivo se reclasifica y el
   texto original se conserva en `:Estado histórico:`. Las poblaciones
   declaradas (43 UC, 38 aceptados, 3 candidatos, 2 retirados, 41
   especificaciones) coinciden con `check_requirements_model` («population:
   43 UC, 41 specifications …; requirements model: OK»). La serie 26 → 30 → 38
   cuadra con la aceptación de UC-29 a UC-32 (2.6.0) y de UC-33 a UC-40
   (2.7.0).
9. **§142–§143.** Las perspectivas AS-IS, Reference, Candidate, TO-BE y
   Transition se distinguen sin crear otra taxonomía. Se declara que no hay
   arquitectura objetivo aprobada, salvo las orientaciones aceptadas.
10. **Requisitos (§165–§168).** En `supplementary-specification.rst`,
    `use-case-model.rst`, `uc-18-…rst` y `requirements-analysis.rst` solo
    cambian destinos de enlaces. No hay renumeración y las transiciones se
    presentan como propuestas no aplicadas.
11. **Interesados (§53–§56).** La 1.4.1, §33 reconoce las siete necesidades
    declaradas y prohíbe declararlas validadas. Los documentos las tratan como
    dirección declarada y no como demanda demostrada (U-01 a U-03 «fija la
    dirección y no valida el supuesto»). Citas comprobadas:
    `fd20093:doc/requirements/vision.md`, línea 46 («Autor y mantenedor»);
    T42-D5 en `t42-results.rst:232–236`; BABOK v3, 2.4 y 10.43.3
    (`babok.txt:964`, `:16593`). No se inventan interesados, entrevistas ni
    reguladores.
12. **Dominio (§157).** 28 DC, 39 RC (sin RC-31) y 16 IN, recontados.
13. **Gobierno.** «Siete comprobaciones» coincide con los *gates* de
    `run_checks.py` (format, lint, types, architecture, requirements, docs,
    tests). Las citas de PMBOK 8 existen en `pmbok8.txt`: 2.1.6.6 (línea 5484,
    alucinaciones en 5579), 2.5.3, X3.1.1 (17502) y 4.3.1.
14. **Autorización de agentes:** la 1.4.3, §79 existe y la respalda. El 1.2.0
    «mensaje de encargo» es texto anterior a la ejecución (`5d15513`,
    `agent-coordination.rst:25`), con evidencia citada en la matriz.
15. **§192.** No hay documentos permanentes con sufijo `-1-4-3`. El único
    documento nuevo en `doc/` es ADR-0041.
16. **Citas de la instrucción en procesos:** 1.4.3, §110 (perspectivas) y §115
    (preguntas) coinciden. 1.4.2, §115 es el escenario de reproducción
    multilingüe.

## Limitaciones

- No se auditaron por completo `thyrox-analysis.rst` (+608), `agent-coordination.rst`
  (+766), `document-disposition.rst/.csv`, `framework-integration.rst` (§17),
  `mechanism-inventory.rst` ni todo el inventario de
  `requirements-classification.rst` §6. Se revisaron por muestreo y por
  búsqueda de términos de elevación y de selección. Las cifras de Thyrox
  (41,1 %, 342 de 933, etc.) no se recalcularon.
- De `.agents/workspace/` solo se contrastó `architecture-revalidation/findings/adr-audit.md`.
- No se ejecutaron los *gates* completos (`run_checks`). Solo se ejecutó
  `check_requirements_model`.
- La consulta a Apple refleja la página el 2026-11-30. Puede cambiar.
- RUN-1.4.3 registra que dos agentes leyeron declaraciones del Responsable que
  solo constan fuera del repositorio (procesamiento en servidor, usuarios de
  ejemplo). No se encontró su uso como decisión en `doc/`. Su contenido no es
  verificable desde el repositorio.

## Frontera

- Configuración auditada: `97b50c5`. Quedan fuera las ramas aún no integradas
  `ws/obligations-reconciliation` (matriz I143) y `ws/continuity-and-metrics`
  (plan de continuidad, 75 grupos, métricas): no se auditaron.
- Correcciones: ninguna aplicada. Las propuestas de AS-01 a AS-09 son para la
  coordinación (§200).
- Siguiente paso posible: reverificar AS-01 a AS-09 sobre la configuración que
  integre las correcciones y las dos ramas pendientes.
