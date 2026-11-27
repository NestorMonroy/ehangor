# Matriz canónica de aplicabilidad

- **Responsabilidad:** registrar, para cada fundamento, estándar, plantilla, técnica, procedimiento, producto de trabajo, verificador o mecanismo de las referencias, si ehangor lo reutiliza, lo integra, lo adapta, conserva el suyo, lo sustituye, lo difiere o no lo aplica, con su justificación y sus condiciones.
- **Estado:** establecida en la instrucción ehangor 1.1.0 (§58 a §60), 2026-11-27; actualizada en la 1.1.1 (§81 a §83) con los elementos 40 a 60, las dimensiones «Estado de investigación» y «Cobertura» (§5) y la reclasificación del 39. Es la única matriz de aplicabilidad: no hay una por instrucción. **Todas las clasificaciones son preliminares** salvo las marcadas como cualificadas en la dimensión «Cualificación».
- **Fuentes:** [análisis de kaupamex-docs](kaupamex-analysis.md) (`8fa9ef9bf46bf72ac2ffdb6468123b1a3e86cc4f`), [análisis de Thyrox](thyrox-analysis.md) (`59dfd027bc8a3103f121054c9e2ee11496850be7` y, desde la 1.1.1, `5bc5c6b295c8b698eb036af748a14dfc45044807`), [análisis de Sphinx](sphinx-analysis.md) (`035a07c32c3241fd3356f4d827800c1f88525272`), [integración de marcos](../methodology/framework-integration.md).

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
| Estado de investigación (1.1.1) | `NOT_EXAMINED` · `PARTIALLY_EXAMINED` · `EXAMINED` · `RECONCILED` · `QUALIFIED` · `EXCLUDED` · `BLOCKED` (§5) |
| Cobertura (1.1.1) | Examinado / población, con su denominador (§5) |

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
| 40 | `check_declared_state_drift.py` | Verificador | Thyrox, rama de recuperación, `src/verify/` | Candidatos de estado declarado caducado | `source/gestion/pm` | 7 / 7 pruebas |
| 41 | `check_baseline_paths.py` | Verificador | Ídem | Rutas de una línea base que ya no resuelven | Líneas base | 4 / 4 pruebas |
| 42 | `check_same_stem_code.py` | Verificador | Ídem | Dos archivos de código con el mismo *stem* | git | 10 / 10 aserciones |
| 43 | `check_claimed_paths.py`, `check_execute_now.py`, `check_integration_scope.py` | Verificador | Ídem | Coordinación de varios trabajadores | Registros de Thyrox | Docstrings |
| 44 | Raíz `doc/` con `conf.py` y `SOURCEDIR = .` | Práctica | Sphinx, `doc/Makefile`, `doc/conf.py` | Fuente y configuración en una raíz | Sphinx | Leído completo |
| 45 | Un directorio de salida `doc/_build/` | Práctica | Sphinx, `Makefile`, `.gitignore`; CI usa otro | Salida única ignorada | — | Leído completo |
| 46 | `nitpicky` con excepciones individuales | Práctica | Sphinx, `doc/conf.py` | Referencias estrictas; 82 excepciones con su motivo | Sphinx | Leído completo |
| 47 | Etiquetas explícitas estables | Práctica | Sphinx, `doc/` (155 etiquetas) | Identidad para `:ref:` | Sphinx | Recuento |
| 48 | Redirecciones de páginas movidas | Práctica | Sphinx, `build_redirects` de `conf.py` | Conservar direcciones publicadas | Sitio publicado | Leído completo |
| 49 | Registro vivo sin versión y registros cerrados con versión | Práctica | Sphinx, `CHANGES.rst` y `doc/changes/` | Separar lo vigente de lo histórico | — | Leído |
| 50 | Inclusión de autoridades de la raíz | Práctica | Sphinx, `include::` de `AUTHORS.rst`, `CHANGES.rst`… | Una autoridad, sin copias | — | Leído |
| 51 | Glosario con `glossary` y `:term:` | Práctica | Sphinx, `doc/glossary.rst` (15 términos) | Navegación del vocabulario | Sphinx | Leído completo |
| 52 | PlantUML con salida versionada y su receta | Práctica | Sphinx, `doc/_static/translation.puml` y `Makefile` | Diagrama editable y salida comprobable | PlantUML | Leído |
| 53 | Evaluar cambios con análisis de impacto | Técnica | BABOK v3, 5.4 | Impacto antes de aprobar un cambio | Trazabilidad | Propósito y elementos leídos |
| 54 | Aprobación registrada | Técnica | BABOK v3, 5.5 | Saber qué está aprobado | Roles | Propósito y elementos leídos |
| 55 | Línea base como versión aprobada | Concepto | PMBOK 8, glosario | Base de comparación que cambia por control formal | Control de cambios | Definición leída |
| 56 | Plan y actividades de gestión de configuración | Práctica | PMBOK 8 (plan de gestión de configuración; actividades) | Identificar, registrar, verificar y auditar elementos | — | Definiciones leídas |
| 57 | Multiplicidades en el modelo de dominio | Técnica | *UML en 24 horas*, Hora 17 (figura 17.6) | Reglas estructurales del dominio | UML | Inspección visual |
| 58 | Identidad por evento desencadenante | Criterio | COSMIC 5.0, guía de formato de requisitos, §2.2 | Identidad independiente de la posición | Atomización | Leído en la referencia |
| 59 | «¿Sobrevive a la iniciativa que lo produjo?» | Criterio | kaupamex, `clasificacion-documental-por-tipo.rst` | Separar canónico de histórico | — | Leído |
| 60 | RUP | Metodología | No disponible | Proceso iterativo | — | Sin texto |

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
| 39 | Rutas fijas desde la raíz del repositorio | `DEFER` (antes `NOT_EVALUATED`) | No implementado | No cualificado | Pendiente (decisión sobre Thyrox) | Posterior | Disponible | Evaluado en la 1.1.1: `consumer_root()` resuelve la raíz del consumidor y los verificadores documentales le añaden `source` fijo; funciona con `docs/source/` y **no** con la raíz objetivo `doc/` sin cambiar el proveedor ([Thyrox, §10](thyrox-analysis.md#10-resolución-de-la-raíz-documental-111-34)) |
| 40 | Matriz de cumplimiento con estado derivado | `NOT_APPLICABLE` como gate; la idea «candidato, no veredicto» se registra | No procede | — | No requiere | — | Disponible | Mide la estructura de iniciativas de la referencia |
| 41 | Dependencias de rutas inventariadas a mano y matriz de disposición | `DEFER` | No implementado | Preliminar (4 / 4) | Pendiente (decisión sobre Thyrox) | Migración | Disponible | Útil al mover documentos con líneas base de rutas |
| 42 | — | `NOT_APPLICABLE` | No procede | — | No requiere | — | Disponible | ehangor no mezcla extensiones de código en un directorio |
| 43 | — | `NOT_APPLICABLE` | No procede | — | No requiere | — | Parcial | Un solo trabajador |
| 44 | `docs/source/` | `ADAPT` | No implementado | Preliminar | Aprobado (dirección de la 1.1.1) | Migración | Disponible | Condiciones de la [estrategia documental](../../engineering/documentation-strategy.md#8-dirección-documental-aprobada-111-43) |
| 45 | `docs/build/` | `ADAPT` | No implementado | Preliminar | Aprobado | Migración | Disponible | Mejor que las dos salidas de la referencia |
| 46 | Construcción con `-W` | `DEFER` | No implementado | No cualificado | No requiere | Migración | Disponible | Se evalúa al adoptar RST |
| 47 | Anclas comprobadas por el verificador | `ADAPT` | Parcial | Preliminar | Aprobado | Migración | Disponible | Regla N9 del [estándar de nombres](../../engineering/configuration-management.md#8-estándar-de-nombres-59) |
| 48 | — | `NOT_APPLICABLE` | No procede | — | No requiere | — | Disponible | ehangor no publica un sitio |
| 49 | Matriz de cumplimiento canónica e informes históricos | `ADAPT` | Implementado | Preliminar | Pendiente (gestión de configuración) | Ahora | Disponible | [Gestión de configuración, §5](../../engineering/configuration-management.md#5-registros-históricos-55-y-56) |
| 50 | `README.md` y `LICENSE` fuera de la documentación | `ADAPT` | No implementado | No cualificado | No requiere | Migración | Disponible | Evita copias al migrar |
| 51 | Vocabulario en Markdown | `ADAPT` | No implementado | No cualificado | Pendiente | Migración | Disponible | [Estrategia documental, §12](../../engineering/documentation-strategy.md#12-glosario-111-49) |
| 52 | Mermaid; ningún PlantUML | `DEFER` | No implementado | No cualificado | Pendiente | Migración | Parcial | Decidir generación en la construcción o salida versionada con control |
| 53 | Solicitudes `S-n` | `ADAPT` | Parcial | Preliminar | Pendiente | Ahora | Disponible | [Gestión de configuración, §6](../../engineering/configuration-management.md#6-criterios-de-gestión-de-configuración-57) |
| 54 | Registro de decisiones | `ADAPT` | Parcial | Preliminar | Pendiente | Ahora | Disponible | Ídem |
| 55 | Commits publicados | `ADAPT` | No implementado (un commit no es una línea base) | Preliminar | Pendiente | Ahora | Disponible | Ídem |
| 56 | [Gestión de configuración](../../engineering/configuration-management.md) | `ADAPT` | Parcial (propuesta escrita) | Preliminar | Pendiente | Ahora | Disponible | Las reglas de nombres son de ehangor, no de PMBOK |
| 57 | Modelo conceptual sin multiplicidades | `ADAPT` | No implementado | No cualificado | No requiere | 1.3.0 | Disponible | Solo donde el dominio las fija |
| 58 | `FR-NN.S` posicional | `ADAPT` | No implementado | No cualificado | Pendiente | 1.5.0 | Parcial | [FR, §6](../../requirements/functional-requirements.md#6-identidad-de-los-requisitos-111) |
| 59 | Matriz renombrada; informes marcados como históricos | `ADAPT` | Implementado | Preliminar | Pendiente | Ahora | Disponible | Sin la «versión nueva al lado» de la referencia |
| 60 | Caso de desarrollo | `NOT_EVALUATED` | — | — | — | — | Ausente | Fuente no disponible |

## 4. Resumen

| Clasificación | Elementos |
|---|---|
| `REUSE` | 3 (18, 24, 25) |
| `INTEGRATE` | 0 |
| `ADAPT` | 26 (1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 16, 26, 34, 44, 45, 47, 49, 50, 51, 53, 54, 55, 56, 57, 58, 59) |
| `PRESERVE` | 3 (11, 17, 37) |
| `SUPERSEDE` | 0 |
| `DEFER` | 14 (19, 20, 21, 27, 28, 29, 31, 32, 33, 38, 39, 41, 46, 52) |
| `NOT_APPLICABLE` | 10 (10, 14, 23, 30, 35, 36, 40, 42, 43, 48) |
| `NOT_EVALUATED` | 4 (13, 15, 22, 60) |

Cualificadas (con pruebas o uso verificado): 11, 17, 18, 34 y 37. Las demás son preliminares.

## 5. Estado de investigación y cobertura por fuente (1.1.1, §82)

Dimensiones independientes de la aplicabilidad: una fuente puede estar examinada y no aplicarse, o aplicarse sin estar cualificada. La cobertura declara su denominador.

| Fuente | Estado de investigación | Cobertura | Frontera de continuación |
|---|---|---|---|
| kaupamex-docs | `EXAMINED` y `QUALIFIED` por elemento | 278 / 278 elementos inventariados: 69 `QUALIFIED`, 46 `EXAMINED`, 162 `EXCLUDED`, 1 `PARTIALLY_EXAMINED` ([inventario](kaupamex-inventory.md)) | `cosmic/cosmicnfr.txt` |
| Thyrox `develop` | `PARTIALLY_EXAMINED` | 16 mecanismos de 184 archivos de `src/verify/`; 6 suites ejecutadas | Los `check_*` no leídos |
| Thyrox, rama de recuperación | `PARTIALLY_EXAMINED` | 6 mecanismos nuevos de 19 rutas nuevas en `src/verify/`; 8 suites ejecutadas; el resto de la diferencia (51 872 archivos) no se examinó | `src/hooks/`, `.githooks/` |
| Sphinx | `EXAMINED` en lo obligatorio | 12 / 12 archivos obligatorios leídos completos; 209 archivos de `doc/` inventariados por ruta y tipo | El resto de `doc/` |
| BABOK v3 | `PARTIALLY_EXAMINED` | Capítulo 5: propósito, descripción y elementos de 5 / 5 tareas; capítulos 3, 4, 6, 7 y 8: encabezados | Elementos de los capítulos 3, 4, 6, 7 y 8 |
| PMBOK 8 | `PARTIALLY_EXAMINED` | Búsqueda en las 20 814 líneas del texto; definiciones y contextos de 13 términos leídos | Lectura completa de los dominios de desempeño |
| *UML en 24 horas* y GRAPPLE | `EXAMINED` en la Parte II | Horas 15 a 21 por texto OCR; 11 páginas inspeccionadas visualmente | Figuras no inspeccionadas |
| COSMIC | `PARTIALLY_EXAMINED` | Corpus de 13 textos en la referencia; la guía de requisitos no funcionales (`cosmicnfr.txt`) leída en sus capítulos 1 y 2 en la 1.1.1 | Capítulos 3 a 7 de `cosmicnfr.txt` |
| RUP, UML (especificación), Kruchten, Rozanski y Woods | `BLOCKED` | 0: fuentes no disponibles | Que el Responsable entregue las fuentes |
