# Asignación — cross-authority-reconciliation

Forma: `.agents/context/assignment-template.md`. Encargo recibido de la
coordinación el 2026-11-30 (instrucción 1.4.3, RUN-1.4.3).

| Campo | Contenido |
|---|---|
| role | `knowledge-management` con `business-analysis` |
| task_id | `cross-authority-reconciliation` |
| objective | Literal: «integrar las PROPUESTAS que los frentes ya integrados dejaron para autoridades fuera de su alcance, verificando cada una contra la autoridad y la evidencia antes de aplicarla (no apliques nada a ciegas; rechaza con motivo lo que no proceda)». |
| scope | Propuestas de: `agent-roles-and-skills` (P-02, P-03, P-04; P-05 no), `thyrox-evaluation` (P5, P6, P10 y las relativas a coordinación, `common.md` y continuidad), `stakeholder-reconciliation` (visión A-1 y A-2 solo en lo factual; análisis estratégico C-1; modelo conceptual D; capacidades E), `domain-and-requirements-independence` (P-01, P-02, P-03; P-04 y P-05 no), `methodological-reconciliation` (P-05, P-06, verificar P-07), `knowledge-recovery` (propuestas 3 y 4). Excluye todo lo demás de esos archivos. |
| dependencies | Ramas de esos frentes ya integradas en `process/agent-development-reconciliation` (comprobado con `git merge-base --is-ancestor`, todas integradas en `698bae0`). Ninguna dependencia bloqueante. |
| authorities | Las del `write_scope` (se leen antes de cambiar); `doc/business/stakeholders-and-needs.rst` §2.1 y §4.1 (estado de interesados); `doc/requirements/**` solo lectura (comprobar referencias); `doc/architecture/decisions/adr-0041-…` solo lectura; `pyproject.toml` solo lectura. |
| allowed_operations | Leer; ejecutar verificadores y gates; comprobar evidencia en `/tmp` en solo lectura; commits en `ws/cross-authority-reconciliation`. |
| write_scope | `.agents/workspace/cross-authority-reconciliation/**`. Delegación exclusiva para esta actividad: `doc/product/vision.rst` (solo correcciones de estado documentado o factuales), `doc/business/*`, `doc/analysis/{actors,processes,capabilities,behavior-models,domain-model}.rst`, `doc/project-management/{governance,agent-coordination,risk-list,iteration-plan-e2}.rst`, `doc/engineering/development-case.rst`, `doc/knowledge-base/research/{reference-inventory,thyrox-analysis}.rst` y los documentos de `doc/knowledge-base/research/` que citen rutas `/tmp`, `.agents/context/common.md`. Identificadores: los siguientes libres de la lista de riesgos (R-59 en adelante, comprobado libre en todas las ramas locales) y de las preguntas del modelo conceptual (Q20 en adelante). |
| constraints | No tocar: `doc/architecture/**`, `doc/engineering/mechanism-inventory.rst`, `doc/knowledge-base/research/multiplatform-organization-analysis.rst` (otro agente en curso), requisitos (UC, FR, BR, SUP), `continuity-plan`, `compliance-matrix`, `execution-register`, CSV de disposición, vista generada e índices (solo propuestas). Los JSON de evidencia no se tocan. En la visión, lo que cambie dirección queda como propuesta. |
| acceptance_criteria | Tabla propuesta → verificada → aplicada o rechazada → commit; commits por autoridad; gates de `common.md` §7 sobre el commit con árbol limpio (salvo la vista generada, que no se commitea). |
| evidence | Inspeccionado (ruta:línea) para cada verificación; Ejecutado para las comprobaciones de integridad (copias de Thyrox, SHA-256 de artefactos conservados) y para los gates. |
| reviewer | Coordinación (verificación de la entrega, §84); revisión independiente si la coordinación la asigna. |
| continuation | `findings/reconciliation.md` (tabla y «Frontera»); `manifest.json`, campo `recovery`. |

Rama `ws/cross-authority-reconciliation` desde
`process/agent-development-reconciliation` en `698bae0`; *worktree*
`/tmp/w143-xauth`. Skills: `consistent-integration` (en apoyo; la
integración la hace la coordinación) y `differential-evaluation`.

## Correcciones a las premisas

- «thyrox-evaluation P5, P6, P10»: P10 de `thyrox-evaluation/findings/proposals.md`
  es la regeneración de la vista generada de disposición, que está fuera de
  este `write_scope` (vista: solo propuesta). Se interpreta que la parte de
  coordinación, `common.md` y continuidad corresponde a P1 a P4 (fila
  «Continuidad» y «Contexto común» del análisis de Thyrox, §17.7); se
  comprueba su estado y no se rehace lo ya aplicado.
- La propuesta D de `stakeholder-reconciliation` indicaba «siguiente libre:
  Q19»; Q19 ya existe (la añadió `domain-and-requirements-independence`). Se
  usan Q20 y Q21.
- La propuesta P-01 de `domain-and-requirements-independence` declaraba
  `behavior-models.rst` fuera de su delegación; esta asignación la delega.
