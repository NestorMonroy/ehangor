# Asignación — semantic-corrections

Forma: `.agents/context/assignment-template.md`. Encargo recibido de la
coordinación el 2026-11-30 (instrucción 1.4.3, §200; RUN-1.4.3).

| Campo | Contenido |
|---|---|
| role | `requirements` con `architecture` |
| task_id | `semantic-corrections` |
| objective | Literal: «corregir dentro de alcance los hallazgos AS-01 a AS-09 de la auditoría semántica independiente, `.agents/workspace/independent-audit/findings/audit-semantic-97b50c5.md` (léela completa y comprueba cada hallazgo antes de corregir; si no se sostiene, recházalo con evidencia)». |
| scope | 1.4.3, §200 (correcciones) aplicado a AS-01 a AS-09; secciones de referencia: §2, §52, §93–§96, §112, §140, §141, §144, §173. Excluye: decidir la dirección del producto (AS-08), aprobar o rechazar la modalidad de servidor (AS-02), cambiar el texto de los ADR salvo una nota (AS-02), cualquier hallazgo fuera de AS-01 a AS-09. |
| dependencies | Auditoría `audit-semantic-97b50c5.md` integrada en `8dd4824`; hallazgos de `architecture-revalidation` y `cross-authority-reconciliation` (lectura). Ninguna dependencia bloqueante. |
| authorities | Instrucción 1.4.3 (`/mnt/user-data/uploads/887baacb-…1.4.3`); los documentos que cita cada hallazgo; `doc/project-management/governance.rst` §2; ADR-0015, 0023, 0024, 0025, 0027, 0028, 0032, 0036, 0037, 0040, 0041 (lectura completa). |
| allowed_operations | Leer; ejecutar verificadores y gates; commits en `ws/semantic-corrections`. |
| write_scope | Ver «Correcciones a las premisas» (interpretación registrada). Delegaciones explícitas del encargo: `.agents/workspace/architecture-revalidation/findings/adr-audit.md` y su sha256 en `.agents/workspace/architecture-revalidation/manifest.json`; `doc/project-management/agent-coordination.rst` solo §15; nota en ADR-0032 si procede. Carpeta propia: `.agents/workspace/semantic-corrections/**`. |
| constraints | `/tmp/ctx143/agent-rules.md`: no editar `document-disposition.csv/.rst`, índices toctree, `compliance-matrix.rst`, `execution-register.rst`, `continuity-plan.rst`; sin push, tags, amend ni `--no-verify`; Tim Pope sin trailers. |
| acceptance_criteria | Tabla hallazgo → disposición → commit → verificación; `run_checks` y `sphinx-build -E -W` sobre el commit con árbol limpio (gate `docs` solo puede fallar por la vista de disposición). |
| evidence | Inspeccionado (ruta:línea) para cada comprobación; Ejecutado para búsquedas y gates. |
| reviewer | Coordinación (§84); reverificación independiente posible (frontera de la auditoría). |
| continuation | `findings/corrections.md` (tabla y «Frontera»); `manifest.json`, campo `recovery`. |

Rama `ws/semantic-corrections` desde `8dd4824`; *worktree*
`/tmp/w143-semfix`. Skills: `findings-preservation`.

## Correcciones a las premisas

- **write_scope no enumerado.** El encargo nombra, por hallazgo, los
  documentos afectados sin dar una lista cerrada. Se interpreta que el
  alcance de escritura son esos documentos y solo en los pasajes que cita
  cada hallazgo: `adr-audit.md` y su manifiesto (AS-01, AS-02);
  `adr-0032-…rst` (campo `:Revalidación (1.4.3):`, AS-02);
  `multiplatform-organization-analysis.rst` §17.5 (AS-02);
  `traceability.rst` §14.1 y §14.3 (AS-02, AS-04, AS-07);
  `grapple.rst` §3 y `documentation-strategy.rst` §12 (AS-03);
  `domain-model.rst` (AS-04); `framework-integration.rst` (AS-05);
  `actors.rst` §2 y §3.1, `agent-coordination.rst` §15,
  `stakeholders-and-needs.rst` §2.1 (AS-06); `stakeholders-and-needs.rst`
  §4.1 y `vision.rst` §8 (AS-08); `development-case.rst` §1.2 (AS-09).
- **`doc/architecture/decisions/index.rst`** contiene un `toctree`: las
  reglas comunes de la ejecución lo excluyen. No se edita; los cambios que
  necesitaría se entregan como propuesta textual
  (`findings/proposals.md`).
- **AS-01, recuento del auditor.** El auditor dice que, de las ocho
  entradas, «en siete» también se agrupan los puntos 13 y 14. Comprobado:
  13 y 14 están agrupados en seis de las ocho (0024, 0025, 0027, 0036,
  0037, 0040) y además en ADR-0041, que el auditor no lista. La corrección
  cubre las nueve entradas.
