# Asignación — architecture-revalidation

Forma: `.agents/context/assignment-template.md`. Redactada por el agente al
empezar, a partir del encargo de la coordinación (texto original resumido
abajo; los campos no inventan nada que el encargo no diga).

| Campo | Contenido |
|---|---|
| role | `architecture`, con `qa` como rol compatible en la misma sesión |
| task_id | `architecture-revalidation` |
| objective | Literal del encargo (resumen fiel): auditar las perspectivas (§142) y la clasificación existente (§143); auditar individualmente toda la población de ADR (hoy 41, con ADR-0041) con los 17 puntos del §144 y una disposición del §151, con atención especial a §145–§150 y §174; preparar las decisiones reservadas (§152); evaluar AS-IS la implementación heredada por mecanismo (§153–§155) y las pruebas (§156); documentar restricciones multiplataforma (§170–§172), incluida la cláusula vigente de las App Store Review Guidelines con fecha de consulta. Ampliación de la coordinación (mismo encargo, mensaje posterior): verificar y aplicar en `doc/architecture/**` (salvo ADR individuales) las propuestas P-01, P-02/P-03 de `semantic-document-identity` y P-04 de la reconciliación metodológica |
| scope | Instrucción 1.4.3: Partes XVII (§142–§152), XVIII (§153–§156), XXI (§170–§174) y §111, §112, §121, §122; criterio de aceptación §221. Excluye: requisitos, plan E3, CSV de disposición y su vista, índices generales, matriz de cumplimiento, registro de ejecuciones (solo propuestas) |
| dependencies | Rama `process/agent-development-reconciliation` en `698bae0` (integra el renombrado semántico y ADR-0041). Hallazgos de `semantic-document-identity` y `methodological-reconciliation` (presentes en la rama): insumo de la ampliación |
| authorities | `doc/architecture/` (vocabulario, arquitectura actual, flujos, objetivo y evolución, clasificación, índice de ADR y los 41 ADR); `doc/engineering/mechanism-inventory.rst`; `doc/knowledge-base/research/multiplatform-organization-analysis.rst` (§9, §16); código `ehangor/` y `tests/` para la evaluación AS-IS |
| allowed_operations | Leer el repositorio; ejecutar gates y verificadores; consultar con búsqueda web las App Store Review Guidelines; commits en `ws/architecture-revalidation` |
| write_scope | Delegación exclusiva: `doc/architecture/decisions/index.rst` (sección nueva de auditoría); ADR individuales solo con una nota de revalidación de una línea cuando la disposición sea REVALIDATE/RESTRICT/SUPERSEDE y el índice lo prevea; `doc/architecture/architecture-classification.rst`; `doc/architecture/target-architecture-and-evolution.rst` (solo perspectivas); `doc/engineering/mechanism-inventory.rst` (evaluación AS-IS); `doc/knowledge-base/research/multiplatform-organization-analysis.rst` (sección nueva §170–§172); `.agents/workspace/architecture-revalidation/**`. Ampliación de la coordinación: `doc/architecture/**` salvo ADR individuales, para P-01 a P-04 (incluye `doc/architecture/index.rst` para registrar la equivalencia de títulos) |
| constraints | `common.md`; nada de CSV, vista, índices generales, matriz ni registro (propuestas en `findings/proposals.md`); no reescribir contexto histórico de los ADR; no aceptar ni retirar ADR (reservado al Responsable); no seleccionar tecnología ni plataforma; no eliminar pruebas; no proponer elusión de restricciones de distribución |
| acceptance_criteria | §221; gates de `common.md` §7 (`docs`, `check_links`, `sphinx-build -E -W`) con código 0 sobre el commit con árbol limpio; la vista de disposición la regenera la coordinación |
| evidence | Inspeccionado (ruta:línea) para ADR, documentos y código; Ejecutado para gates; fuente web con fecha de consulta para la cláusula de Apple |
| reviewer | Coordinación (verificación manager–worker); revisión independiente `qa` si la coordinación la dispone |
| continuation | `README.md` (sección «Frontera») y `findings/` de esta carpeta; `git log ws/architecture-revalidation` |

Rama y SHA de partida: `ws/architecture-revalidation` desde
`process/agent-development-reconciliation` (`698bae0`). Worktree:
`/tmp/w143-arch`. Skills: `findings-preservation`, `differential-evaluation`.

## Corrección de premisas

- Población de ADR comprobada en el árbol: 41 archivos `adr-0001` … `adr-0041`
  en `doc/architecture/decisions/` (la instrucción §144 decía 40; el encargo,
  41). Se audita la población efectiva.
