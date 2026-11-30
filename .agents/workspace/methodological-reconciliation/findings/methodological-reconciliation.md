# Hallazgos — reconciliación metodológica (instrucción 1.4.3)

Persistencia progresiva. Cada hito añade una sección; las anteriores no se
reescriben salvo para corregir un error, que se declara.

## Hito 1 — Recuperación (base `c882fdf`)

### Examinado

- `.agents/README.md`, `.agents/context/common.md`.
- Instrucción 1.4.3: Parte I (§1–§6), XIII (§92–§98), XIV (§99–§124), XV (§125–§132).
- `doc/architecture/decisions/adr-0022-hybrid-approach-and-task-decomposition.rst` y `doc/architecture/decisions/index.rst` (convención: «Una decisión aceptada no se edita para cambiarla: se crea un ADR nuevo que la reemplaza […]. Si el ADR nuevo solo ajusta una parte […], la anterior recibe una nota que remite a él», `index.rst`, sección «Convenciones de este registro»).
- `doc/standards/configuration-management.rst:380-390` (condición de cambio de un ADR: «Solo por un ADR nuevo que lo ajuste o sustituya»).
- `doc/knowledge-base/methodology/work-product-model.rst` §15.2 (contrato de la decisión de arquitectura: «Ajusta», «Reemplaza», estados Aceptada / Orientación aceptada / Propuesta / Reemplazada).
- Precedentes de forma: ADR-0023 (campo `:Ajusta:` sobre ADR-0022), ADR-0038 (`:Autoridad:` = instrucción del Responsable; `:Reemplaza:`, `:Ajusta:`, `:Nota:`).
- Las seis autoridades del `write_scope` completas o por secciones.
- `doc/project-management/agent-coordination.rst` (completo).

### ADR-0041 libre (comprobado)

`git ls-tree -r --name-only` en todas las ramas locales y remotas de
`/tmp/ehangor` y búsqueda de `ADR-0041|adr-0041` en los *worktrees*
`/tmp/w143-*` (`doc/`, `.agents/`): sin coincidencias. Evidencia: Ejecutado.

### Autoridades que dependen de la formulación de ADR-0022

Búsqueda: `grep -rn -iE "caro cambiar|antemano|predictiv|enfoque híbrido|ADR-0022|adr-0022"`
en `doc/`, `.agents/` y `README.md` (`.rst`, `.md`, `.csv`, `.puml`).

| Autoridad | Ubicación | Dependencia | En `write_scope` | Tratamiento |
|---|---|---|---|---|
| ADR-0022 | `adr-0022-…rst:29` | Decisión 1: «Se fija de antemano lo que es caro cambiar (alcance, arquitectura, contratos entre componentes, plataforma, licencias)» | Solo estado y nota | Nota de revisión que remite a ADR-0041; texto histórico intacto |
| Caso de desarrollo | `development-case.rst:19-38` | §0 «Enfoque del proyecto: híbrido»: tabla predictiva/ágil con «Arquitectura y decisiones registradas (ADR) antes de construir» y la regla de equilibrio literal | Sí | Reescribir §0 con el principio nuevo y conservar la regla histórica como antecedente |
| Caso de desarrollo | `development-case.rst:405` | §4: «Los dos primeros [niveles] son la parte predictiva; los dos últimos, la ágil» | Sí | Matizar: fase e iteración no son por sí mismas predictivas |
| Plan de E1 | `iteration-plan-e1.rst:11` | Estado: «cerrada […] (enfoque híbrido, ADR-0022)» | No | Configuración histórica cerrada: sin cambio (propuesta nula, justificada) |
| Plan de E2 | `iteration-plan-e2.rst:11`, `:86` | «en curso (enfoque híbrido, ADR-0022)»; slices y tareas «Igual que en E1 (ADR-0022)» | No | Depende de las decisiones 2–4 (descomposición), que ADR-0041 no cambia; propuesta opcional de nota |
| ADR-0023 | `adr-0023-…rst:10`, `:15` | Ajusta el tamaño de tarea de ADR-0022 | No (ADR aceptado) | Sin cambio: depende de la decisión 2, no de la 1 |
| Índice de ADR | `decisions/index.rst:79-81` | Fila 0022 | No | Propuesta de fila 0022 y fila 0041 |
| CSV de disposición y vista | `document-disposition.csv:67`, `:138-139`; `document-disposition.rst:1055-1064`, `2627`, `2641` | Filas de ADR-0022 y de los planes | No | Propuesta de fila nueva para ADR-0041; las de ADR-0022 y planes no cambian de disposición |
| Inventario del predecesor | `succession/predecessor-inventory.rst:412-417` | Ruta histórica | No | Sin cambio (registro histórico) |
| `quality/experiments/rst-label-map.csv:97` | Etiqueta | No | Sin cambio (evidencia histórica) |

Formulaciones parecidas que **no** dependen de ADR-0022 (descartadas):
`continuity-plan.rst:1293` y `:1457` usan «difícil de revertir» para valorar
reversibilidad de decisiones concretas, compatible con el principio nuevo;
`requirements-analysis.rst:5091` («presupuesto fijado de antemano») describe
una referencia externa.

### Declaraciones de fase RUP en metadatos (hallazgo para §96)

`grep ":Fase RUP:"`: visión e `supplementary-specification` = Inicio;
modelo de casos de uso, reglas, condiciones de fallo, análisis de requisitos,
planes E1 y E2 = Elaboración. `03-target-architecture-and-evolution.rst:7`
declara «Analysis and Design cerrado». Ningún documento declara una fase
global de Construcción. Interpretación (inferencia del investigador): el
campo describe la fase en que se produjo el producto, no la madurez global
del producto; «cerrado» en la Parte 3 contradice §118 si se lee como
inmutable → propuesta al agente de arquitectura.

### Estado documentado del alcance heredado

`iteration-plan-e2.rst:547`, `:553` y `pre-acceptance-audit.rst:11`:
`IMPLEMENTATION_COMPLETE`, `DEVELOPMENT_VERIFICATION_PASSED`,
`WINDOWS_VALIDATION_PENDING`, `FINAL_ACCEPTANCE_PENDING`. La visión
(`vision.rst`, §1) declara implementados solo los flujos básicos de UC-01 a
UC-10.

### Coordinación con el renombrado paralelo

El *worktree* `/tmp/w143-docidentity` (`d3ba212`, «Rename architecture
documents by responsibility») renombra `00-vocabulary` → `design-vocabulary`,
`01-architecture` → `current-architecture`, `02-flows-…` →
`current-flows-persistence-and-operations`, `03-target-…` →
`target-architecture-and-evolution`, y cambia líneas de enlaces en
`development-case.rst` (119, 139, 216), `grapple.rst` (75, 95, 107, 122),
`work-product-model.rst` (170, 1077, 1174) y ADR-0022 (31).
**Medida:** esta actividad no edita esas líneas y su contenido nuevo no
enlaza los cuatro documentos por ruta ni por etiqueta (usa
`/architecture/index` o `architecture-classification`, que no cambian), para
que la integración no tenga conflictos ni enlaces rotos.

### Fuentes

Ver `source-verification.md`. RUP: sin texto fuente.

### Frontera

Siguiente: ADR-0041 y nota en ADR-0022.

## Hito 2 — ADR-0022 y ADR-0041 (`5c690dd`)

- Mecanismo aplicado: el del registro de ADR (ajuste parcial → ADR nuevo con
  `:Ajusta:` y nota en el anterior). ADR-0022 conserva texto y estado
  («Aceptada») y recibe una `:Nota:` en la cabecera (no se tocó la línea 31,
  que edita el renombrado).
- ADR-0041 «Investigación temprana y aprobación proporcional a la evidencia»:
  estado «Orientación aceptada» (vocabulario existente del §15.2 del modelo
  de productos de trabajo). Lo aceptado es lo que dispone el Responsable en
  la 1.4.3, §93 (principio y tabla); los criterios de aprobación (punto 4) y
  las consecuencias son **propuesta**. No se inventó aprobación.
- Hechos del contexto tomados del índice de ADR (aclaraciones y revisiones de
  ADR-0001, ADR-0004, ADR-0005, ADR-0008). Fuentes: BABOK 3.1.4, PMBOK 8
  4.3.1 (la variable «facilidad de cambio» apoya la regla histórica; «riesgo»
  y «certeza de requisitos» apoyan la orientación nueva: se declaró la
  tensión en vez de citar solo lo favorable).

## Hito 3 — Caso de desarrollo (`4e12ee8`)

- §0 reescrito: enfoque *Human-directed, agent-executed*, principio y tabla
  de ADR-0041; la regla histórica y las filas sustituidas se conservan como
  «Antecedente».
- §1: las tablas de fases se declaran configuración histórica del alcance
  heredado; §1.1 fases frente a disciplinas e iteraciones y arquitectura en
  Elaboración (adaptación declarada: RUP sin fuente); §1.2 madurez por 11
  dimensiones con estado documentado y autoridad; §1.3 instrucciones frente a
  iteraciones.
- §2: la frase «No se usan: modelo de negocio, caso de negocio, modelo de
  análisis separado…» estaba desactualizada (existen
  `business/business-model-and-case.rst`, `analysis/` y
  `standards/configuration-management.rst`): se conserva y se anota.
- §4 y §5: lectura de la fase por capacidad; enlace a la coordinación de
  agentes y a `.agents/`.
- §6 nuevo: cinco criterios históricos con su validez y alcance; nueve temas
  de reconciliación (lo que el proceso ofrece y lo que falta).

## Hito 4 — Gobierno (`ec5f316`)

- §10 nuevo: definición del enfoque (adaptación, no metodología
  estandarizada), separación desarrollo/producto (§4 de la instrucción),
  autoridad del Responsable, adaptación de PMBOK 8 al desarrollo mediante
  agentes con los pasajes leídos (1.1, 2.1.6.6, 2.5.3, X3.1.1).
- Filas corregidas del §4.1 (con el texto anterior citado): «inicia una fase
  de trabajo» (contradecía §98), «Seis comprobaciones» (son siete),
  «``docs/source/`` (antes ``doc/``)» (la raíz es ``doc/``), «una rama por
  tarea, integración ``--ff-only``» (remite al estándar de ramas).

## Hito 5 — Marcos, UML y GRAPPLE (`d3e6ac8`, `13d6f9b`)

- `framework-integration.rst` §17: fuentes leídas (17.1), diez marcos por
  responsabilidad con «lo que no decide» (17.2), 24 horas con la pregunta de
  cada modelo (17.3), figuras del §124 contrastadas (17.4) y evaluación de los
  modelos existentes (17.5). Fila del §6 «Diagramas de componentes,
  distribución y patrones» pasa de «No aplicable ahora» a «Condicionada», con
  el texto anterior citado.
- `grapple.rst` §2.1: superposición de segmentos y contrato de acción.
  Primero se añadió como §5 al final del archivo; una fusión de prueba con
  `ws/semantic-document-identity` (`git merge-tree`) dio conflicto en la
  última línea, que edita el renombrado. Se movió a §2.1 (commit propio) y la
  fusión de prueba quedó limpia; `check_links` sobre el árbol fusionado: 0
  enlaces rotos (Ejecutado).

### Evaluación §100 (resumen)

`analysis/*` describe el producto requerido y aparta la solución de forma
explícita (diccionario sin tecnologías, modelo conceptual con términos
técnicos excluidos, actores que tratan las librerías como dependencias).
`architecture/*` describe la realización heredada (Partes 1 y 2) o una
solución propuesta (Parte 3). Observaciones: «Analysis and Design cerrado» en
la Parte 3 (propuesta P-04); los procesos se agruparon desde los casos de uso
existentes (conviene contrastarlos con procesos del usuario, hora 16);
no existen prototipos de baja fidelidad (hora 21). No se rehízo ningún
modelo.

## Hito 6 — Niveles de abstracción (`47906e3`)

- `work-product-model.rst` §28: siete niveles como perspectivas (fundamento:
  BABOK 2.5), regla de lectura (una tecnología solo como restricción aprobada
  o evidencia), ejemplos §128–§132 como guía (no requisitos) y madurez por
  producto de trabajo.
- `external-research.rst` §14: ingeniería inversa y directa aplicada al
  código propio heredado.

## Verificación

- Siete gates con P-01 y P-02 aplicadas solo en el árbol de trabajo
  (`run_checks`, 2026-11-30, sobre `47906e3` + propuestas): format, lint,
  types, architecture, requirements, docs y tests PASSED; pytest 1142
  passed, 16 deselected. Sin P-01 el gate `docs` falla por la fila ausente
  (esperado: el CSV es de la coordinación). Propuestas restauradas con
  `git checkout --` antes de cada commit.
- Reverificación sobre el commit final: ver el hito 7.

## Descartado

- Cambiar el estado de ADR-0022 a «Reemplazada»: solo se ajusta la
  decisión 1; las decisiones 2–4 siguen vigentes.
- Reescribir los planes E1/E2 o ADR-0023: dependen de las decisiones 2–4.
- Crear diagramas nuevos: la instrucción no impone un diagrama por concepto
  y ninguna pregunta de esta actividad lo requería.

## Restricciones y pendientes

- RUP sin fuente en el entorno: todo lo de fases y disciplinas es adaptación
  declarada.
- Los criterios de aprobación de ADR-0041 y las versiones 1.1 del caso de
  desarrollo y del gobierno son propuestas pendientes de revisión del
  Responsable.
- Fuera de alcance, entregado en `proposals.md`: P-01 a P-09.

## Hito 7 — Reverificación final (`ea53146`)

- `ea53146` corrige el contexto de ADR-0041: retira un número de casos de uso
  en la fecha de ADR-0022 que no se había contrastado con la historia y marca
  como evaluación (no como hecho) el juicio sobre la regla anterior.
- Siete gates sobre `ea53146`, con P-01 y P-02 aplicadas solo en el árbol de
  trabajo y la vista regenerada una vez: los siete PASSED (código 0). Después
  se restauraron con `git checkout --`.
- Fusión de prueba con `ws/semantic-document-identity` (`git merge-tree`):
  sin conflictos; `check_links` sobre el árbol fusionado: 0 rotos.

## Frontera

Actividad terminada a falta de lo que tiene otro responsable: integrar P-01 y
P-02 (necesarias) y decidir P-03 a P-09; revisión del Responsable de los
criterios de ADR-0041 y de las versiones 1.1 del caso de desarrollo y del
gobierno.
