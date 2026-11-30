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

## Hito 2 — Reconciliación de roles

Tres capas distintas, ninguna sustituye a otra:

| Capa | Dónde | Naturaleza (§52) |
|---|---|---|
| Responsable del proyecto, Agente de implementación, Evaluador en Windows | ADR-0023; caso de desarrollo §5; actores §2 | Project Role / actor del proceso de desarrollo |
| Gestión del producto … Calidad y aceptación (9) | Gobierno §2 | Project Role (responsabilidades con autoridad) |
| investigación, análisis, modelado, ejecución, verificación, integración | Coordinación de agentes §4 (1.3.0 §15; 1.4.0 §154) | Modos operativos de una asignación: precursor del catálogo |
| 14 archivos de `.agents/roles/` | 1.4.3 §57–§72 | Agent Role: responsabilidad operativa delegable que subdivide al Agente de implementación y a la coordinación del ejecutor |

Decisiones (inferencia del investigador, fundada en las fuentes del hito 1):

| Candidato §58 | Decisión | Motivo |
|---|---|---|
| Coordinator | Creado `coordinator.md` | Coordinación de agentes §2 ya describe la responsabilidad; el archivo la hace contrato de rol sin duplicar el procedimiento |
| Business Analysis | Creado | Gobierno §2 «Análisis de negocio» |
| Domain Analysis | Creado | Parte conceptual de «Análisis y diseño»; método en modelo conceptual §1 |
| Requirements | Creado | Gobierno §2 «Requisitos» |
| Research | Creado | «investigación» de §4; frentes de RUN-1.4.1/1.4.2 |
| UI/UX | Creado | Sin rol de proyecto propio; prioritario en §72 |
| Backend | **Renombrado a `core-engineering.md`** | «backend» ya significa backend de runtime de inferencia (vocabulario l. 374, 407); ADR-0032 rechaza cliente-servidor y no construye servidor; tabla Core/Backend/Server en el archivo |
| Architecture | Creado | Gobierno §2 «Arquitectura» |
| DevOps | Creado (activación según necesidad) | Gobierno §2 «Publicación y distribución»; herramientas y hooks del repositorio |
| QA | Creado | «verificación» de §4 y §8; auditores de RUN-1.4.1/1.4.2 |
| Knowledge Management | Creado | §70; combinable con Research |
| Security | Creado (según necesidad) | Prohibición de credenciales (common.md §3); inventario de licencias de `ws/inventory` (RUN-1.4.2) |
| AI/ML | Creado (según necesidad) | Frentes `ws/inference`, `ws/qualification`, `ws/speech`, `ws/model-acquisition` |
| Multimedia | Creado (según necesidad) | Frente `ws/playback` (RUN-1.4.1) |

Descartados: ninguno del catálogo. No creados por redundancia: «Evaluador en
Windows» (persona, no Agent Role); «integración» (es del `coordinator`);
«modelado» y «ejecución» de §4 (quedan repartidos entre `domain-analysis`,
`requirements`, `architecture` y `core-engineering`). Sin rol de servidor: una
topología con servidor no está aprobada (core-engineering §14).

Comprobado: 14 archivos, 15 secciones numeradas cada uno, 0 apariciones de
«eres un experto»; enlaces relativos de `.agents/` resueltos (guion
`/tmp/w143-roles-tools/mdlinks.py`, fuera del repositorio: 0 rotos). Ejecutado.

## Hito 3 — Skills

Criterio (1.4.3 §74–§75): una Skill solo si existe un procedimiento practicado
en el repositorio o en las ejecuciones registradas que **no** tenga ya una
autoridad que lo describa como procedimiento operativo.

| Candidata §74 | Decisión | Fundamento |
|---|---|---|
| Recuperación de configuración | `configuration-recovery` | «Configuración inicial» de RUN-1.4.2 (registro de ejecuciones l. 540) |
| Investigación profunda | **No creada** | Procedimiento ya en la metodología de investigación externa §3–§5; el rol `research` la cita |
| Preservación de hallazgos | `findings-preservation` | Coordinación de agentes §7 (1.4.0 §160–§161); common.md §6 |
| Evaluación diferencial | `differential-evaluation` | Sin autoridad única de procedimiento; aplicada en la 1.4.2 (`ws/coverage`) y Thyrox; usa vocabularios existentes (aplicabilidad, cobertura) |
| Análisis del dominio | **No creada** | Método en modelo conceptual §1 |
| Análisis de requisitos / Trazabilidad | **No creadas** | Estándar de requisitos y modelado; `check_requirements_model` |
| Evaluación arquitectónica | **Diferida** | Sin práctica acumulada; la revalidación de la 1.4.3 está en curso. Condición: un procedimiento repetido en al menos una ejecución |
| Verificación contractual | **Fusionada** en `independent-review` (paso 2) y en `systematic-debugging` (control de anulación) | Evita una Skill que repita el modelo de verificación |
| Revisión independiente | `independent-review` | Coordinación §8; registro §7; auditorías 1.4.1/1.4.2 |
| Integración documental | `consistent-integration` | Coordinación §5 (I141-124b, QA142-S-09/S-17), §9 |
| Reproducción experimental | `experiment-reproduction` | Modelo de verificación §9; experimentos 1.4.1/1.4.2 con guiones fuera del repositorio |
| Handoff + Continuidad | `handoff` (una sola) | La continuidad del proyecto es el plan de continuidad (autoridad del coordinador); la de la actividad es la «Frontera» de sus hallazgos |
| Publicación | `publication` | Cierres de RUN-1.4.1/1.4.2; modelo de verificación §9 |
| Depuración sistemática | `systematic-debugging` | common.md §7; incidencias de RUN-1.4.2 |

Consulta de Skills (§34, §75): no hay descubrimiento automático; la asignación
nombra las Skills y el agente lee `.agents/skills/<skill>/SKILL.md`. El
catálogo está en `.agents/README.md`. No se construye integración específica de
proveedor.

Comprobado: 9 Skills, cada una con los seis apartados (`grep` de encabezados =
6); enlaces resueltos. Ejecutado.
