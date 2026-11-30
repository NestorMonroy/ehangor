# Hallazgos: agent-roles-and-skills

Persistencia progresiva (common.md §6). Niveles de evidencia de common.md §8.
Rama `ws/agent-roles-and-skills` desde `process/agent-development-reconciliation`
en `b76c634`; *worktree* `/tmp/w143-roles`.

## Hito 1 — Recuperación de autoridades (examinado)

| Fuente | Qué se tomó | Evidencia |
|---|---|---|
| `doc/project-management/agent-coordination.rst` | §1–§9 vigentes; §4 «Roles (1.3.0 §15; 1.4.0 §154)»: investigación, análisis, modelado, ejecución, verificación, integración; contexto en tres niveles con reglas comunes «fuera del repositorio»; §7 hallazgos en «archivo propio fuera del repositorio» | Inspeccionado (l. 61–67, 103) |
| `doc/project-management/governance.rst` §2 | Nueve roles de proyecto (Gestión del producto … Calidad y aceptación) asumidos por Responsable, Agente de implementación y Evaluador; decisiones reservadas | Inspeccionado (l. 73–113) |
| ADR-0023 | Tres roles de proyecto: Responsable del proyecto, Agente de implementación, Evaluador en Windows; los documentos nombran roles, no productos | Inspeccionado |
| `doc/engineering/development-case.rst` §5 | Los mismos tres roles con correspondencia RUP | Inspeccionado (l. 424–457) |
| `doc/analysis/actors.rst` §2–§3 | Actores del proceso de desarrollo (Responsable, Evaluador, Agente de implementación); seis nociones interesado/actor/rol/sistema/servicio/entidad | Inspeccionado (l. 70–130) |
| `doc/architecture/00-vocabulary.rst` | «backend» ya significa backend de un runtime de inferencia (l. 374, 407); motor = `ehangor` independiente de la interfaz (l. 508, ADR-0032) | Inspeccionado |
| ADR-0032 | Cliente-servidor rechazado por ahora; no se construye servidor (alternativa 3; decisión 7) | Inspeccionado (l. 41, 68) |
| `execution-register.rst` RUN-1.4.1, RUN-1.4.2 | Frentes por responsabilidad (`ws/inference`, `ws/speech`, `ws/playback`, `ws/model-acquisition`, `ws/qualification`, `ws/inventory`, `ws/coverage`, `ws/corrections`, auditores técnico y semántico); incidencias (tabla rota por guion, falso positivo de claves CSV, asuntos de 51 caracteres, disco compartido, carga de CPU) | Inspeccionado (l. 493–560) |
| `doc/quality/verification-model.rst` §9 | Clases de evidencia: durable, reproducible, temporal, histórica, generada, descartable | Inspeccionado (l. 465–500) |
| `tools/documentation/document_disposition.py` | Disposiciones de documentos (`PRESERVE` … `REPLACE`); dependencias = archivos versionados que citan la ruta completa (por eso la vista cambia con Markdown de `.agents/`) | Inspeccionado (l. 1–83) |
| `doc/requirements/traceability.rst` | Vocabulario de cobertura `ALREADY_COVERED` … `UNVERIFIED` (1.4.1 §134) | Inspeccionado (l. 1679) |
| `doc/knowledge-base/methodology/external-research.rst`, `doc/standards/requirements-and-modeling.rst`, `doc/analysis/domain-model.rst` §1 | Procedimientos ya establecidos de investigación externa, requisitos y modelado conceptual | Inspeccionado (índices de secciones) |

## Hito 1 — Comprobaciones

- `ruff check --show-files .` incluye archivos Python bajo `.agents/` (sonda
  temporal `.agents/workspace/zz-probe/p.py`, retirada): los guiones que se
  preserven en `workspace/<actividad>/scripts/` pasan por los gates `format` y
  `lint` (reglas `D`, `N`, `C90`…). `mypy` no los examina (`files` de
  `pyproject.toml`). Ejecutado.
- `.gitignore` ignora `state/` y `config.toml` sin ancla: una carpeta `state/`
  o un archivo `config.toml` dentro de `workspace/<actividad>/` quedaría
  ignorado y su contenido no se recuperaría. Inspeccionado; consecuencia para
  la política de versionado.
- `.agents/` no está ignorado (`git check-ignore` código 1). Ejecutado.
- Hallazgos de `thyrox-evaluation`: `/tmp/w143-thyrox/.agents/workspace/thyrox-evaluation/findings/`
  no existe al comenzar (sin commits en `ws/thyrox-evaluation`). Se reconsulta
  antes de cerrar.

## Decisiones de reconciliación (en curso)

Ver secciones siguientes, que se completan por hito.
