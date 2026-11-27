# Matriz canónica de aplicabilidad

- **Responsabilidad:** registrar, para cada fundamento, estándar, plantilla, técnica, procedimiento, producto de trabajo, verificador o mecanismo de las referencias, si ehangor lo reutiliza, lo integra, lo adapta, conserva el suyo, lo sustituye, lo difiere o no lo aplica, con su justificación y sus condiciones.
- **Estado:** establecida en la instrucción ehangor 1.1.0 (§58 a §60), 2026-11-27. **Todas las clasificaciones son preliminares** salvo las marcadas como cualificadas en la dimensión «Cualificación».
- **Fuentes:** [análisis de kaupamex-docs](kaupamex-analysis.md) (`8fa9ef9bf46bf72ac2ffdb6468123b1a3e86cc4f`), [análisis de Thyrox](thyrox-analysis.md) (`59dfd027bc8a3103f121054c9e2ee11496850be7`), [integración de marcos](../methodology/framework-integration.md).

## 1. Clasificaciones y dimensiones

| Clasificación | Significado |
|---|---|
| `REUSE` | Reutilización directa fundamentada |
| `INTEGRATE` | Consumo mediante una interfaz existente |
| `ADAPT` | Adaptación necesaria y justificada |
| `PRESERVE` | Se conserva el mecanismo propio de ehangor |
| `SUPERSEDE` | Sustitución justificada |
| `DEFER` | Aplicación pospuesta por una razón explícita |
| `NOT_APPLICABLE` | Inaplicabilidad demostrada |
| `NOT_EVALUATED` | Todavía no evaluado |

`DEFER` lleva siempre su condición; `NOT_EVALUATED` no la tiene porque no se ha analizado. `REUSE` y `ADAPT` no significan que el elemento ya esté integrado: eso lo dice la dimensión «Implementación».

**Dimensiones independientes** (no se mezclan en una sola clasificación):

| Dimensión | Valores |
|---|---|
| Aplicabilidad | Las ocho clasificaciones anteriores |
| Implementación | Implementado · Parcial · No implementado · No procede |
| Cualificación | Cualificado (con pruebas o uso verificado) · Preliminar · No cualificado |
| Aprobación | Aprobado · Pendiente · No requiere |
| Prioridad | Ahora · 1.2.0 · 1.3.0 · Posterior · — |
| Evidencia | Disponible · Parcial · Ausente |

**Reconciliación con la 1.0.0.** La matriz de reutilización de la 1.0.0 usaba ADAPTAR, DESCARTAR, REFERENCIA, DIFERIR y EXCLUIR. Correspondencia: ADAPTAR → `ADAPT`; DIFERIR → `DEFER`; DESCARTAR y EXCLUIR → `NOT_APPLICABLE` (con su motivo); REFERENCIA → `PRESERVE` cuando ehangor tiene su propio mecanismo para lo mismo, y `NOT_EVALUATED` cuando solo se consultó.

## 2. Identificación y contrato

| # | Elemento | Tipo | Fuente y ruta | Responsabilidad y contrato | Dependencias y autoridad | Evidencia inspeccionada y limitaciones |
|---|---|---|---|---|---|---|
| 1 | FND_01 Concepto de requisito | Fundamento | kaupamex `base-cognitiva/fundamentos/fnd-01-…` | Definir requisito verificable | IEEE 830 (declarado) | Leído completo; fuente no comprobada |
| 2 | FND_02 Reglas de negocio | Fundamento | `fnd-02-…` | Tipos y modalidades de BR | SBVR | Leído completo |
| 3 | FND_04 Trazabilidad | Fundamento | `fnd-04-…` | Enlaces y cobertura | IEEE 830, Wiegers | Leído completo |
| 4 | FND_05 Jerarquía | Fundamento | `fnd-05-…` | Niveles BR → BReq → UC → FR | FND_02, FND_07 | Leído completo; contradicciones F-03 a F-06, F-16 |
| 5 | FND_06 Derivación | Fundamento | `fnd-06-…` | Derivar frente a transformar | FND_07 | Leído completo; supone greenfield |
| 6 | FND_07 Requisitos funcionales | Fundamento | `fnd-07-…` | FR atómico | FND_06 | Leído completo; sus FR reales no lo cumplen |
| 7 | FND_08 Solicitud | Fundamento | `fnd-08-…` | Entrada al backlog | — | Leído completo |
| 8 | FND_09 Proceso y procedimiento | Fundamento | `fnd-09-…` | Distinguir qué y cómo | ISO 9000 | Leído completo |
| 9 | FND_10 Objetivos | Fundamento | `fnd-10-…` | Objetivo fuera de la jerarquía | PMBOK 7 | Leído completo |
| 10 | FND_00 Contexto | Fundamento histórico | `fnd-00-…` | Contexto pedagógico | — | Leído completo; F-15 |
| 11 | FND_03 Casos de uso | Fundamento | `fnd-03-…` | Estructura de UC | Cockburn, Jacobson, Larman, RUP | Leído completo |
| 12 | Estructura normativa | Estándar | kaupamex `normativa/index.rst` | Principios → estándares → procedimientos → restricciones; el principio prevalece | — | 10 de 54 archivos leídos o muestreados |
| 13 | Principio rector (análisis antes de ejecución) | Principio | `normativa/principios/principio-rector-rup-arquitectura.rst` | El análisis RUP-arquitectónico gobierna; el estado heredado incorrecto se corrige | — | Muestreado |
| 14 | Plantillas `tpl-br`, `tpl-fr`, `tpl-uc` | Plantilla | `normativa/estandares/plantillas/` | Moldes de artefactos | Sin verificador encontrado | 3 de 16; los productos reales se apartan |
| 15 | Procedimientos `proc-*` | Procedimiento | `normativa/procedimientos/` | 12 procedimientos | — | Solo nombres |
| 16 | Lecciones aprendidas | Hallazgo | `gestion/pm/*/lecciones-aprendidas/` | Prevención | Gates de Thyrox | 51 títulos; ninguna leída completa |
| 17 | `audit_ucs.py` | Verificador | kaupamex `scripts/` | Completitud estructural de UC | — | Leído en la 1.0.0 |
| 18 | Sphinx y Furo fijados | Mecanismo | kaupamex `conf.py`, `pyproject.toml` | Construir el sitio | uv | 1.0.0 y 1.1.0 |
| 19 | `plantuml_cached.py` | Mecanismo | kaupamex `source/` | SVG prerenderizados sin Java | `sphinxcontrib.plantuml` | Docstring |
| 20 | Corpus COSMIC | Técnica | kaupamex `base-cognitiva/cosmic/` | Dimensionamiento funcional | — | 2 de 13 archivos |
| 21 | OAIS | Referencia de dominio | `base-cognitiva/oais/` | Preservación | — | Inventariado |
| 22 | BPM y modelado de negocios | Metodología | `base-cognitiva/bpm/`, `modelado-negocios/` | Procesos y BPMN | — | Inventariado |
| 23 | Áreas de dominio ajeno y de herramientas de agentes | — | ERP, Odoo, OAuth, `*-claude-code/`, `harness-engineering/` | Ajenas al producto | — | Inventariadas |
| 24 | Técnicas de BABOK | Técnica | BABOK v3 (copia entregada) | Análisis de negocio | — | Encabezados comprobados |
| 25 | Prácticas de PMBOK 8 | Metodología | PMBOK 8 (copia entregada) | Gobierno y valor | — | Encabezados comprobados |
| 26 | GRAPPLE | Metodología | *UML en 24 horas*, Hora 15 | Actividades de análisis | UML | Copia OCR |
| 27 | Kruchten 4+1, Rozanski y Woods | Metodología | No disponibles | Vistas y perspectivas | — | Sin texto |
| 28 | `check_rst_toctree.py` | Verificador | Thyrox `src/verify/` | Entradas rotas y huérfanos en RST | `paths`, `THYROX_ROOT` | 19 / 19 pruebas |
| 29 | `check_rst_referencias.py`, `check_rst_sintaxis.py` | Verificador | Ídem | `:ref:`, `:doc:` y sintaxis con Sphinx real | `paths`; Sphinx | Docstrings |
| 30 | `check_rst_convenciones.py` | Verificador | Ídem | Autor canónico y tablas | `paths` | Docstring |
| 31 | `commit_identity.py` | Verificador | Ídem | Identidad de commit declarada | `paths`, git | 15 / 15 pruebas |
| 32 | `check_identifier_language.py` | Verificador | Ídem | Idioma de identificadores | `paths`; parámetros del consumidor | 25 / 25 pruebas |
| 33 | `check_evidence_tracked.py` | Verificador | Ídem | Evidencia citada y versionada | git | Docstring |
| 34 | `check-ids-duplicados.sh` | Verificador | Ídem | Identificadores únicos | Tablero | Docstring |
| 35 | `check_absence_claim.py` | Verificador | Ídem | Comentarios de ausencia en TypeScript | — | 16 / 19 (3 fallos del entorno) |
| 36 | `check_veredicto_de_gate.py` | Verificador | Ídem | Rechazo convertido en 0 en shell | — | Docstring |
| 37 | `check_githooks_activos.py`, `commit_message.py`, `check_test_home_isolation.py`, `check_generator_determinism.py` | Verificador | Ídem | Hooks activos; ancho del mensaje; aislamiento de pruebas; determinismo | Varios | 15 / 15 y 8 / 9 pruebas; resto por docstring |
| 38 | `check_premise_drift.py` | Verificador | Ídem | Deriva de premisas contra una línea base | Detector de premisas | Docstring |
| 39 | `paths/reach.py` e `install.sh` | Mecanismo | Thyrox `src/paths/`, raíz | Raíces declaradas una vez; `THYROX_ROOT` en el `.env` del consumidor | — | Docstrings |

## 3. Decisión

| # | Equivalente en ehangor y brecha | Aplicabilidad | Implementación | Cualificación | Aprobación | Prioridad | Evidencia | Justificación, condiciones de adopción, pruebas e impacto |
|---|---|---|---|---|---|---|---|---|
| 1 | Jerarquía, §1 | `ADAPT` | Implementado | Preliminar | No requiere | — | Disponible | Sin las cifras de costo sin fuente |
| 2 | Reglas de negocio y clasificación | `ADAPT` | Implementado | Preliminar | Clasificación pendiente (PR-07) | 1.4.0 | Disponible | Convive con la clasificación de BABOK |
| 3 | Relaciones semánticas | `ADAPT` | Implementado | Preliminar | No requiere | — | Disponible | Reconciliado en la 1.1.0 |
| 4 | Jerarquía, §2 y §3 | `ADAPT` | Implementado | Preliminar | No requiere | — | Disponible | Influencia, no derivación |
| 5 | Jerarquía, §5 | `ADAPT` | Implementado | Preliminar | No requiere | — | Disponible | Reconciliación en dos sentidos |
| 6 | Catálogo de FR (de paso) | `ADAPT` | Parcial | No cualificado (FR de paso) | Pendiente (PR-05) | 1.5.0 | Disponible | Requiere la atomización con los criterios de la 1.1.0 |
| 7 | Registro de solicitudes y hallazgos | `ADAPT` | Implementado | Preliminar | No requiere | — | Disponible | «Solicitud de cambio» |
| 8 | Proceso y valor | `ADAPT` | Implementado | Preliminar | No requiere | — | Disponible | — |
| 9 | Objetivos de negocio | `ADAPT` | Implementado | Preliminar | Objetivos pendientes (PR-06) | 1.4.0 | Disponible | Contrastado con PMBOK 8 |
| 10 | — | `NOT_APPLICABLE` | No procede | — | No requiere | — | Disponible | Histórico y contradictorio |
| 11 | Especificaciones de UC | `PRESERVE` | Implementado | Cualificado (verificador y pruebas) | No requiere | — | Disponible | ehangor ya tiene estructura verificada |
| 12 | Gobierno y caso de desarrollo; no hay área normativa | `ADAPT` | No implementado | Preliminar | Pendiente | 1.2.0 | Parcial | Separar principios, estándares y procedimientos si su volumen lo justifica ([estrategia documental, §7](../../engineering/documentation-strategy.md#7-organización-documental-candidata-110)) |
| 13 | Instrucciones y gobierno | `NOT_EVALUATED` | — | — | — | 1.2.0 | Parcial | Requiere leerlo completo; su cláusula «el estado heredado incorrecto se corrige en el caso actual» coincide con la práctica de la 1.1.0 |
| 14 | Estructura fijada por el verificador | `NOT_APPLICABLE` como plantillas sueltas | No procede | — | No requiere | — | Disponible | Sin verificador, la plantilla y el producto divergen (F-18) |
| 15 | Procedimientos de `engineering/` | `NOT_EVALUATED` | — | — | — | 1.2.0 | Ausente | Solo se leyeron sus nombres |
| 16 | [Modelo de verificación, §6](../../quality/verification-model.md#6-lecciones-aprendidas-y-controles) | `ADAPT` | Parcial (4 controles ejecutables, el resto con procedimiento) | Preliminar | No requiere | Ahora | Parcial | Solo las lecciones con evidencia de aplicabilidad; ninguna leída completa |
| 17 | `check_requirements_model.py` | `PRESERVE` | Implementado | Cualificado | No requiere | — | Disponible | Más amplio que la referencia |
| 18 | Sistema documental de ehangor | `REUSE` | Implementado | Cualificado (construcción con `-W` y pruebas) | No requiere | — | Disponible | Ya adoptado en la 1.0.0 |
| 19 | No existe | `DEFER` | No implementado | No cualificado | Pendiente | 1.3.0 | Parcial | Solo si se adopta PlantUML; condición: renderizado reproducible sin Java en la construcción o con versión fijada |
| 20 | No existe | `DEFER` | No implementado | No cualificado | Pendiente | Posterior | Parcial | Requiere FR atómicos y una decisión de dimensionar |
| 21 | Retención (SUP-D01, SUP-D03) | `DEFER` | No implementado | No cualificado | Pendiente | Posterior | Ausente | Posible insumo para la preservación |
| 22 | Modelo de procesos (diagramas de actividades) | `NOT_EVALUATED` | — | — | — | Posterior | Ausente | Solo inventariado |
| 23 | — | `NOT_APPLICABLE` | No procede | — | No requiere | — | Disponible | Ajeno al producto |
| 24 | Integración de marcos, §7 | `REUSE` | Implementado | Preliminar | No requiere | — | Disponible | Técnicas con número comprobado |
| 25 | Integración de marcos, §8 | `REUSE` | Implementado | Preliminar | No requiere | — | Disponible | — |
| 26 | [GRAPPLE](../methodology/grapple.md) | `ADAPT` | Implementado | Preliminar | No requiere | — | Parcial (OCR) | Iterativo, sin cascada |
| 27 | Clasificación de la arquitectura | `DEFER` | Parcial (solo vocabulario) | No cualificado | No requiere | Posterior | Ausente | Para la cualificación arquitectónica posterior |
| 28 | Construcción con `-W` | `DEFER` | No implementado | Preliminar (19 / 19) | Pendiente (decisión sobre Thyrox) | 1.3.0 | Disponible | Útil al haber RST; condición: Thyrox como dependencia de verificación y raíz configurable |
| 29 | Verificador propio y Sphinx | `DEFER` | No implementado | No cualificado | Pendiente | 1.3.0 | Parcial | Ídem; suponen la raíz `source/` |
| 30 | — | `NOT_APPLICABLE` | No procede | — | No requiere | — | Disponible | Convenciones de Kaupamex |
| 31 | No existe: la identidad no se verifica | `DEFER` | No implementado | Preliminar (15 / 15) | Pendiente (decisión sobre Thyrox) | 1.2.0 | Disponible | Cubriría una brecha real; alternativa: comprobar la identidad en el `pre-push` propio |
| 32 | Ruff y revisión | `DEFER` | No implementado | Preliminar (25 / 25) | Pendiente (decisión sobre Thyrox) | 1.2.0 | Disponible | Candidato más claro a `INTEGRATE` |
| 33 | Clon limpio al publicar | `DEFER` | No implementado | No cualificado | Pendiente | 1.2.0 | Parcial | Adelantaría lo que hoy detecta el clon limpio |
| 34 | `duplicate_definition_problems` | `ADAPT` | Implementado | Cualificado (pruebas y control de anulación) | No requiere | — | Disponible | Idea adaptada sin copiar el script |
| 35 | Procedimiento de ausencia | `NOT_APPLICABLE` como gate; idea del veredicto «indecidible» adaptada | Parcial | Preliminar | No requiere | — | Disponible | Otro lenguaje y otro tipo de afirmación |
| 36 | Regla «un rechazo no es un 0» | `NOT_APPLICABLE` como gate | No procede | — | No requiere | — | Disponible | ehangor lee `returncode` en Python |
| 37 | `git_hooks.py check`, `check_commit_message.py`, `real_environment_guard.py`, comparación de tablas generadas | `PRESERVE` | Implementado | Cualificado | No requiere | — | Disponible | Mecanismos propios equivalentes |
| 38 | No existe | `DEFER` | No implementado | No cualificado | Pendiente | Posterior | Parcial | Base posible para la deriva entre estado declarado y real |
| 39 | Rutas fijas desde la raíz del repositorio | `NOT_EVALUATED` | — | — | — | 1.2.0 | Parcial | Solo relevante si se consume algún gate de Thyrox |

## 4. Resumen

| Clasificación | Elementos |
|---|---|
| `REUSE` | 3 (18, 24, 25) |
| `INTEGRATE` | 0 |
| `ADAPT` | 13 (1 a 9, 12, 16, 26, 34) |
| `PRESERVE` | 3 (11, 17, 37) |
| `SUPERSEDE` | 0 |
| `DEFER` | 10 (19, 20, 21, 27, 28, 29, 31, 32, 33, 38) |
| `NOT_APPLICABLE` | 6 (10, 14, 23, 30, 35, 36) |
| `NOT_EVALUATED` | 4 (13, 15, 22, 39) |

Cualificadas (con pruebas o uso verificado): 11, 17, 18, 34 y 37. Las demás son preliminares.
