# Propuestas fuera del alcance de `semantic-corrections`

Ninguna está aplicada. Texto exacto para quien decide.

## Coordinación

- **P-1. `doc/architecture/decisions/index.rst`** (AS-02; contiene `toctree`,
  excluido por las reglas de la ejecución).
  - Fila `0032`, columna «Motivo». Actual: «Fija modelo conceptual y
    contratos comunes; no fija código, componentes, runtime ni binario
    comunes en móvil. El alcance de «sin reescribir el motor» es decisión
    reservada». Propuesto: añadir al final «. El alcance de la decisión 7
    («No se construye un servidor», formulada para la ejecución del motor)
    frente al procesamiento mediante servidor del §112 y el §173 y a D-28 es
    la decisión reservada R-A5».
  - Lista «Decisiones reservadas (§152)», tras R-A4, añadir: «- **R-A5.**
    Si la decisión 7 de ADR-0032 («No se construye un servidor») alcanza al
    procesamiento (UC-33 a UC-40) o solo a la ejecución del motor de la cola;
    D-28 y la instrucción 1.4.3 (§112, §173) mantienen el servidor como
    alternativa.»
  - `:Método:` (línea 154): sin cambio; tras `6c96540` la afirmación de los
    17 puntos es exacta.
- **P-2. `doc/project-management/continuity-plan.rst` §16.1** (AS-02), tras
  el punto de D-28, Q13 y decisiones relacionadas (línea 2373), añadir: «-
  ADR-0032 (aceptada), decisión 7, dice «No se construye un servidor»; se
  formuló para la ejecución del motor (2.3.0) y su texto no delimita si
  alcanza al procesamiento. La tensión con la alternativa (3) queda
  registrada como decisión reservada R-A5 (auditoría de ADR), sin aprobar
  ni excluir ninguna modalidad.»
- **P-3. `doc/project-management/continuity-plan.rst`** (AS-04).
  - Fila D141-08 (línea 2251): «La población pasa de Q9 a Q18 a **Q9 a
    Q19** (Q19 nueva, …)» → «La población pasa de Q9 a Q18 a **Q9 a Q21**
    (Q19 nueva, …; Q20 y Q21 nuevas, :ref:`modelo conceptual, §9
    <analysis-domain-model-9-decisiones-pendientes>`)». Comprobar antes si
    D141-08 debe incluir Q20 y Q21 (preguntas del modelo conceptual,
    registradas por `cross-authority-reconciliation`): no lo decide esta
    actividad.
  - Línea 2375: «ahora con Q19 dentro de D141-08» → «ahora con Q19 a Q21
    dentro de D141-08», con la misma condición.
- **P-5. Vista de disposición.** Regenerar
  `doc/engineering/document-disposition.rst` al integrar: la carpeta nueva
  `.agents/workspace/semantic-corrections/` cambia la vista (comprobado).
  Ningún documento nuevo en `doc/`: no se propone fila CSV ni entrada de
  índice.

## Responsable

- **R-A5** (AS-02): alcance de ADR-0032, decisión 7, frente al
  procesamiento mediante servidor; alternativas y consecuencias en
  `architecture-revalidation/findings/adr-audit.md`, §152.
- **P-4** (AS-06): lectura de ADR-0023, decisión 1 («Tres roles»): si
  Responsable del proyecto, Agente de implementación y Evaluador en Windows
  son *Project Roles* del §52 (lectura literal del ADR) o denominaciones de
  quien asume los nueve roles del gobierno, §2 (lectura del gobierno y de
  actores). Hasta la decisión, actores §3.1 y coordinación §15 los cuentan
  aparte de los nueve.
- **Importación en la visión** (AS-08): ya registrada como R-1 en
  `cross-authority-reconciliation/findings/proposals.md`; no se duplica.
