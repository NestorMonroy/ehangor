# domain-and-requirements-independence

Persistent Agent Workspace de la actividad de la instrucción ehangor 1.4.3
que reconcilia el dominio con independencia tecnológica, inventaría los
requisitos condicionados por tecnología, verifica el aprovechamiento de los
resultados de la 1.4.2 y reconcilia las decisiones D141-01 a D141-09.

| Campo | Valor |
|---|---|
| Roles | Domain Analysis con Requirements |
| Rama | `ws/domain-and-requirements-independence` desde `process/agent-development-reconciliation` (`c882fdf`) |
| Instrucción | 1.4.3: Partes XIX (§157–§164), XX (§165–§169), XXII (§175–§185), XXIII (§186–§190); §173; §101–§104, §107, §116–§119, §123 |
| Autoridades de destino | `doc/analysis/domain-model.rst` (§12), `doc/analysis/domain-dictionary.rst` (DV-18, DV-19), `doc/requirements/requirements-classification.rst` (§6), `doc/requirements/traceability.rst` (§14), `doc/project-management/continuity-plan.rst` (§16.1) |
| Fuera de alcance | UC, FR, BR, SUP y sus identificadores (reconciliación semántica de la 1.5.0); índices, CSV de disposición y su vista; ADR (auditoría de arquitectura, Parte XVII) |

## Hallazgos

| Archivo | Hito |
|---|---|
| `findings/01-domain-reconciliation.md` | Dominio (§157–§164, §101–§104, §107) |
| `findings/02-technology-conditioned-requirements.md` | Requisitos condicionados por tecnología (§165–§169) |
| `findings/03-results-of-1-4-2.md` | Aprovechamiento de la 1.4.2 (§175–§185) |
| `findings/04-d141-and-local-server.md` | D141-01 a D141-09 y §173 |
| `findings/05-proposals-for-other-authorities.md` | Propuestas textuales para autoridades ajenas |

## Reproducción

- Poblaciones de requisitos: `uv run python -m tools.requirements.requirements_sources --json <salida>`.
- Recuentos del modelo conceptual: filas `RC-`, `IN-`, `DC-` y `Q` de las tablas de
  `doc/analysis/domain-model.rst` (§2.1, §5, §6, §9).
- Detección de tecnologías: búsqueda de los nombres de las tecnologías históricas
  (yt-dlp, FFmpeg/ffprobe, SQLite, Python, deno, `run`, worker, base de datos,
  cookies, proxy, servidor) en las filas de identificadores de cada autoridad y
  lectura de cada fila encontrada. La búsqueda localiza candidatos; la clase la
  asigna la lectura (inferencia del analista, marcada).

## Verificación

Sobre `c04135f` con árbol limpio, `uv run python -m tools.verification.run_checks`:
format, lint, types, architecture y requirements PASSED; docs FAILED solo porque la
vista generada de la matriz de disposición documental queda desactualizada (sus
columnas de referencias cuentan también las menciones de estos hallazgos y los
enlaces nuevos). Con la vista regenerada en el árbol de trabajo
(`tools.documentation.document_disposition --output`) los siete gates pasan
(docs PASSED, tests 1142 passed); la vista se restauró antes del commit porque es de
la coordinación, que la regenera al integrar.
