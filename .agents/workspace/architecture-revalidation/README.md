# architecture-revalidation

| Campo | Valor |
|---|---|
| Actividad | `architecture-revalidation` |
| Rol | Architecture, con QA como rol compatible |
| Fuente | Instrucción operativa ehangor 1.4.3, Partes XVII (§142–§152), XVIII (§153–§156), XXI (§170–§174), §111, §112, §121, §122; criterio §221 |
| Rama | `ws/architecture-revalidation`, desde `process/agent-development-reconciliation` (`698bae0`) |
| Alcance de escritura | Ver [`assignment.md`](assignment.md) (incluye la ampliación de la coordinación para P-01 a P-04) |
| Autoridades de destino | `doc/architecture/decisions/index.rst` (y una nota de una línea en 13 ADR), `doc/architecture/architecture-classification.rst`, `doc/architecture/target-architecture-and-evolution.rst`, `doc/architecture/index.rst`, títulos de los cuatro documentos de diseño, `doc/engineering/mechanism-inventory.rst`, `doc/knowledge-base/research/multiplatform-organization-analysis.rst` |
| Estado | Entregada; pendiente de verificación e integración por la coordinación |

## Resultado

- **ADR:** población efectiva 41, auditada individualmente con los 17 puntos
  del §144. Disposiciones: RETAIN 24, RESTRICT 9, REVALIDATE 4 (0021, 0029,
  0032, 0034), DEFER 2 (0031, 0033), HISTORICAL 2 (0005, 0015); SUPERSEDE y
  RETIRE 0. Tabla en el índice de decisiones; fichas en
  [`findings/adr-audit.md`](findings/adr-audit.md). Los 13 ADR en RESTRICT o
  REVALIDATE reciben un campo `:Revalidación (1.4.3):` de una línea.
- **Decisiones reservadas (§152):** R-A1 (niveles de reutilización de
  ADR-0032), R-A2 (alcance de ADR-0034 antes de aceptarla), R-A3 (campaña
  única en ADR-0021), R-A4 (evidencia del predecesor en ADR-0029).
- **Clasificación (§142, §143):** sin taxonomía nueva; dos ejes (realización;
  decisión y vigencia), correspondencia con las cinco perspectivas y tabla de
  ámbito, nivel de evidencia y restricciones de los elementos realizados.
- **Implementación heredada (§153–§156):** 13 mecanismos evaluados desde el
  código: RETAIN 6, RESTRICT 4, ADAPT 2, DEFER 1; seis grupos de pruebas con
  el contrato que demuestran (1158 pruebas recogidas); ninguna eliminada.
- **Multiplataforma (§170–§174):** restricciones por dimensión y plataforma;
  cláusula 5.2.3 literal con fecha de consulta (2026-11-30; página «Last
  Updated: October 16, 2026»); capacidades viables; FFmpeg por papel.
- **Propuestas recibidas:** P-01 y P-03 aplicadas; P-04 verificada y
  completada; P-02 fuera de alcance; P-05 y P-06 cubiertas.

## Hallazgos

| Archivo | Contenido |
|---|---|
| [`findings/adr-audit.md`](findings/adr-audit.md) | Fichas de 17 puntos de los 41 ADR, §146 a §150 y decisiones reservadas |
| [`findings/apple-distribution-clause.md`](findings/apple-distribution-clause.md) | Cláusulas 5.2, 5.2.2, 5.2.3 y 2.5.2 con fecha de consulta e interpretación |
| [`findings/proposals.md`](findings/proposals.md) | Propuestas exactas para otras autoridades y estado de P-01 a P-06 |
| [`findings/verification.md`](findings/verification.md) | Gates ejecutados sobre el commit de entrega |

## Commits

| Commit | Responsabilidad |
|---|---|
| `1bd71de` | Carpeta de la actividad, asignación y cláusula de Apple |
| `2e60485` | Auditoría individual de los 41 ADR |
| `6ef6506` | Auditoría en el índice de decisiones y notas de una línea en 13 ADR |
| `6ac9099` | Títulos semánticos de los documentos de diseño (P-01) |
| `20911aa` | Contratos de los estados y perspectivas; revalidación de la arquitectura objetivo (P-04) |
| `6119136` | Evaluación AS-IS de los mecanismos del producto |
| `5f860ed` | Restricciones por plataforma y cláusula de Apple |

## Frontera

- Hecho: todo el contenido del encargo y de la ampliación.
- Pendiente (de otras autoridades): PR-01 a PR-07 de `findings/proposals.md`;
  decisiones R-A1 a R-A4 del Responsable; regeneración de la vista de
  disposición por la coordinación.
- Límites: ninguna ejecución en Windows; la evidencia de Windows citada es del
  predecesor; la interpretación de la guía 5.2.3 es evaluación, no
  aplicación real por Apple.
- Cómo continuar: leer `assignment.md`, esta frontera y `git log`.
