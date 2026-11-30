# Propuestas para autoridades fuera del alcance de escritura

Entregadas a la coordinación (common.md §5). Cada una: archivo, texto actual,
texto nuevo, motivo. Ninguna está aplicada en `ws/agent-roles-and-skills`.

## P-01 Fila de disposición de la coordinación de agentes

- Archivo: `doc/engineering/document-disposition.csv`, fila
  `project-management/agent-coordination.rst`.
- Columna `responsibility`, texto actual:
  `Procedimiento de coordinación de agentes: autorización y su vigencia, responsabilidad del coordinador, contratos de asignación, propietario único por autoridad, aislamiento, entrega, QA independiente y cierre de ramas.`
- Texto nuevo:
  `Procedimiento de coordinación de agentes: autorización y su vigencia, responsabilidad del coordinador, contratos de asignación, propietario único por autoridad, aislamiento, entrega, QA independiente y cierre de ramas; enfoque de desarrollo, fundamentos de ingeniería de agentes, contexto, catálogo de Agent Roles y Skills, identidades, Persistent Agent Workspace y coordinación multiagente.`
- Columna `state`, texto actual:
  `Establecido en la instrucción ehangor 1.2.1 (§6, §26 a §33), 2026-11-28.`
- Texto nuevo:
  `Establecido en la instrucción ehangor 1.2.1 (§6, §26 a §33), 2026-11-28; ampliado en la 1.4.3 (§5, §19, §22 a §43, §52, §57 a §86), 2026-11-30.`
- Motivo: la responsabilidad del documento creció con los §10 a §20.
- **Vista**: regenerar una sola vez `doc/engineering/document-disposition.rst`
  al integrar (`document_disposition --output`). Cambia además por las
  referencias desde los Markdown de `.agents/` (columna de dependencias): 37
  líneas en esta rama. Comprobado: con la vista regenerada,
  `document_disposition --check-output` termina con 0.

## P-02 Gobierno, §2

- Archivo: `doc/project-management/governance.rst`, tras la tabla de roles y
  antes de «**Decisiones reservadas al Responsable:**».
- Texto nuevo (párrafo añadido):

  ```rst
  Los *Agent Roles* de ``.agents/roles/`` subdividen, para delegar trabajo entre agentes, lo que esta tabla atribuye al Agente de implementación y a la coordinación del ejecutor; no son roles de proyecto ni asumen decisiones reservadas (:ref:`coordinación de agentes, §16 <project-management-agent-coordination-16-catalogo-de-agent-roles>`).
  ```

- Motivo: relacionar los roles de proyecto con el catálogo sin crear
  redundancia (1.4.3, §58).

## P-03 Caso de desarrollo, §5

- Archivo: `doc/engineering/development-case.rst`, tras el párrafo
  «Correspondencia con los roles de RUP: …».
- Texto nuevo (párrafo añadido):

  ```rst
  Cuando el trabajo del Agente de implementación se reparte entre agentes, cada asignación nombra un *Agent Role* del catálogo (:ref:`coordinación de agentes, §16 <project-management-agent-coordination-16-catalogo-de-agent-roles>`); los tres roles de esta tabla no cambian.
  ```

- Motivo: el mismo de P-02.

## P-04 Actores, §3

- Archivo: `doc/analysis/actors.rst`, tras la tabla del §3.
- Texto nuevo (párrafo añadido):

  ```rst
  Para la ejecución mediante agentes, la :ref:`coordinación de agentes, §15 <project-management-agent-coordination-15-distinciones>` distingue además rol de proyecto, *Agent Role*, instancia de agente, herramienta, modelo y autoridad de aprobación (1.4.3, §52).
  ```

- Motivo: §52 sin duplicar la tabla de las seis nociones.

## P-05 Vocabulario

- Archivo: `doc/architecture/00-vocabulary.rst`, tabla de proceso (tras la
  fila **Windows evaluator**).
- Filas nuevas:

  ```rst
     * - **agent role** (*Agent Role*)
       - Responsabilidad operativa persistente delegable a un agente (``.agents/roles/``); no es un rol de proyecto ni una persona
       - «backend» como nombre de rol (usar *core engineering*); «experto en»
     * - **assignment** (asignación)
       - Actividad delegada a un agente, identificada por un ``task_id`` semántico igual a su rama ``ws/<task_id>`` y a su carpeta de ``.agents/workspace/``
       - número de tablero, nombre del agente, versión de la instrucción como identidad
     * - **skill**
       - Procedimiento reutilizable de ``.agents/skills/``
       - agente (un procedimiento no es un agente)
  ```

- Y tras el párrafo «*Task* es un concepto del proceso…», añadir:
  `El campo ``task_id`` de una asignación identifica una actividad delegada a un agente; no es una tarea ``Tnn`` de un slice.`
- Motivo: «task» ya significa `Tnn`; el `task_id` del §76 es otra cosa.

## P-06 Matriz de cumplimiento (obligaciones de la 1.4.3)

Evidencia que esta actividad aporta, para las filas que la coordinación cree:

| Secciones 1.4.3 | Evidencia |
|---|---|
| §5 | Coordinación de agentes §10; `.agents/README.md` |
| §19 | Coordinación de agentes §19.8; common.md §8 |
| §22–§24, §28, §33, §34 | Coordinación de agentes §10, §17, §19.1 |
| §25 | Coordinación de agentes §19.2 |
| §26, §27, §29, §31, §32 | Coordinación de agentes §19.3–§19.7 |
| §35–§43 | Coordinación de agentes §11–§14 |
| §52 | Coordinación de agentes §15 |
| §57–§72 | `.agents/roles/` (14); coordinación de agentes §16 |
| §73–§75 | `.agents/skills/` (9); coordinación de agentes §17 |
| §76–§78 | `.agents/context/assignment-template.md`; coordinación de agentes §18 |
| §79–§86 | Coordinación de agentes §20 |

Límites a reflejar: no hay verificador del manifiesto ni del `write_scope`
(coordinación de agentes §14 y §19.5); la utilización de roles, Skills y
plantilla está demostrada solo por esta actividad (`assignment.md`) hasta que
otras asignaciones los usen (1.4.3, §217: «evidencia de utilización y
revisión»).

## P-07 Registro de ejecuciones, RUN-1.4.3, campo «Coordinación»

Mención de la actividad: `ws/agent-roles-and-skills` (Coordinator con
Knowledge Management): catálogo de 14 Agent Roles, 9 Skills, plantilla de
asignación y §10 a §20 de la coordinación de agentes.

## P-08 Verificador del manifiesto (propuesta de mecanismo, no urgente)

Para `devops` cuando se asigne: `tools/agents/check_workspace.py` (nombre
indicativo) que examine **todas** las carpetas de `.agents/workspace/` y
termine con 1 si falta `manifest.json`, si falta un campo obligatorio
(`activity`, `objective`, `provenance`, `target_authorities`, `integration`,
`disposition`), si `activity` no coincide con el nombre de la carpeta, si una
disposición no está en el vocabulario del §19.8, si una ruta de `artifacts` no
existe o su SHA-256 no coincide; 2 sin población. Pruebas con un caso válido y
uno inválido por condición. Motivo: el gate de Thyrox solo mide manifiestos
añadidos y deja sin manifiesto el 49,2 % de sus runs.
