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
