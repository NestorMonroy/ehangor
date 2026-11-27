# Cumplimiento de la instrucción 1.0.0

- **Responsabilidad:** establecer el cumplimiento real de las obligaciones de la instrucción ehangor 1.0.0 y la reconciliación cuantitativa de sus poblaciones.
- **Estado:** elaborado en la instrucción ehangor 1.1.0 (§10 a §12), el 2026-11-27.
- **Procedencia de las obligaciones:** el texto de la instrucción 1.0.0 entregado por el Responsable (97 secciones). Las obligaciones se reconstruyen desde ese texto, los productos de trabajo, los commits y la evidencia del repositorio; no se usó ningún registro de conversaciones. Se agrupan en los ámbitos que pide la 1.1.0 (§10), con las secciones de origen de cada uno.

## 1. Criterios

| Estado | Significado |
|---|---|
| `SATISFIED` | Satisfecha con evidencia suficiente |
| `PARTIAL` | Satisfecha en parte |
| `PENDING` | Aplicable y pendiente |
| `DEFERRED` | Pospuesta por una decisión fundamentada |
| `NOT_VERIFIED` | Sin evidencia suficiente para un veredicto |
| `NONCOMPLIANT` | Hay evidencia de incumplimiento |
| `NOT_APPLICABLE` | No corresponde, con justificación |

La existencia de un documento no basta como evidencia de completitud semántica; una prueba satisfactoria solo es evidencia de lo que verifica; la publicación no demuestra el cumplimiento de la metodología. El estado se da dos veces: al iniciar la 1.1.0 (la línea base `050afa5`) y tras sus correcciones.

## 2. Matriz

| Ámbito (secciones de la 1.0.0) | Alcance y producto esperado | Producto encontrado y evidencia | Al iniciar la 1.1.0 | Tras la 1.1.0 | Limitación y brecha | Acción de continuidad, dependencias y criterio de aceptación |
|---|---|---|---|---|---|---|
| Consolidación del predecesor (§4, §7, §60, §61) | Repositorio sucesor con el contenido del predecesor y sin modificarlo | [Inventario y disposición](predecessor-inventory.md) generado por script; predecesor en `d40f2d1` sin cambios ([informe, §2](final-report.md#2-respuestas-95)) | `SATISFIED` | `SATISFIED` | La disposición se verifica por archivo, no por contenido | — |
| Inventario y disposición (§9, §10) | Matriz con disposición de cada archivo | 359 archivos, 0 sin disposición (generada por `scripts/experiments/predecessor_disposition.py`) | `SATISFIED` | `SATISFIED` | — | — |
| Procedencia (§62) | Procedencia registrada | [Línea base de procedencia](provenance-baseline.md) | `SATISFIED` | `SATISFIED` | — | — |
| Identidad (§3, §63) | `ehangor` en minúsculas; identificadores técnicos según su lenguaje | ADR-0037; búsqueda de `Ehangor` y `EHANGOR` en el árbol el 2026-11-27: solo el identificador de un nodo Mermaid (técnico) y el prefijo de variables `EHANGOR_` | `SATISFIED` | `SATISFIED` | Búsqueda léxica | — |
| Preservación funcional (§65, §72, §77) | Mismo comportamiento que el predecesor | 657 pruebas satisfactorias en Linux en la línea base; [equivalencia de pruebas](test-equivalence.md) | `PARTIAL` | `PARTIAL` | Windows sin verificar (no hay entorno real) | Campaña de Windows, asociada a la implementación (§83 de la 1.0.0); criterio: pruebas `windows` en un Windows real |
| Base cognitiva (§17, §20, §21) | Base que distingue fundamentos, metodología, técnica, proceso, procedimiento, modelo, plantilla, matriz, criterio y evidencia | `knowledge-base/`; la distinción del §20 no existía (H-18) | `PARTIAL` | `SATISFIED` | — | Resuelto con el [modelo de productos, §1](../../knowledge-base/methodology/work-product-model.md#1-productos-metodológicos) |
| Fundamentos de Kaupamex (§11 a §16) | Árbol completo de la base cognitiva inventariado y clasificado por responsabilidad; FND revisados; matriz de reutilización | [Análisis](../../knowledge-base/research/kaupamex-analysis.md): 224 archivos clasificados por subdirectorio; FND completos; matriz | `PARTIAL` | `PARTIAL` | La clasificación de la 1.0.0 fue por subdirectorio, no con las 17 categorías del §12; las áreas excluidas no se leyeron (cobertura completa: 12 de 224) | Lectura de las áreas `NOT_EVALUATED` de la [matriz de aplicabilidad](../../knowledge-base/research/applicability-matrix.md) en la 1.2.0 |
| Metodologías (§18, §19) | Marcos integrados; prácticas clasificadas; fuentes distinguidas | [Integración de marcos](../../knowledge-base/methodology/framework-integration.md); la clasificación de prácticas no existía (H-17) | `PARTIAL` | `SATISFIED` | RUP, Kruchten, Rozanski y Woods sin texto fuente (no es incumplimiento: el §18 prohíbe inventar) | — |
| Negocio (§22, §23) | Objetivos de negocio identificados | 5 objetivos candidatos | `SATISFIED` | `SATISFIED` | Aprobación pendiente (no es del agente) | PR-06 |
| Producto (§22) | Visión y hoja de ruta separadas del negocio | Visión, hoja de ruta | `SATISFIED` | `SATISFIED` | — | — |
| Propuesta de valor (§24) | Propuesta de valor explícita | Visión; objetivos, §2 | `SATISFIED` | `SATISFIED` | — | — |
| Modelo comercial (§25) | Modelo comercial con lo decidido y lo pendiente | [Modelo de negocio, §4](../../business/business-model-and-case.md) | `SATISFIED` | `SATISFIED` | D-25 a D-28 pendientes del Responsable | — |
| Jerarquía de requisitos (§26 a §29, §34) | Niveles, BR revisadas, BReq, SUP clasificados | Jerarquía, clasificación de requisitos, catálogo de BReq | `SATISFIED` | `SATISFIED` | Clasificación de BR pendiente de aprobación (PR-07) | — |
| Casos de uso y flujos (§30 a §32) | UC existentes y candidatos; análisis de flujos | 41 especificaciones, 437 flujos con estado explícito, verificados | `SATISFIED` | `SATISFIED` | — | — |
| Derivación de FR (§33) | FR derivados semánticamente, con fuente, UC y flujo, BR, condiciones, resultado, criterio de verificación, estados y evidencia; **«no conviertas automáticamente cada paso narrativo en un FR»** | [Catálogo](../../requirements/functional-requirements.md) generado: un FR por paso del sistema en el flujo básico; columnas: identificador, origen, texto, estado del UC, estado del flujo | `NONCOMPLIANT` | `NONCOMPLIANT` | El generador convierte cada paso del sistema en un FR; faltan BR, condiciones, criterio de verificación y evidencia por FR. El catálogo lo declaraba como «nivel de paso, no atómico» | Atomización con los [criterios de la 1.1.0](../../requirements/functional-requirements.md#4-cualificación-preliminar-110) (1.5.0); depende de PR-05 y de los BReq aprobados; criterio: cada FR cumple los 12 criterios y tiene los campos del §33 |
| Reconciliación descendente y ascendente (§35) | Matriz descendente y análisis ascendente | Matriz generada y verificada; §4 de la trazabilidad | `SATISFIED` | `SATISFIED` | Relaciones candidatas | — |
| Modelos de análisis (§36 a §46) | Contexto, actores, procesos, capacidades, dominio, diccionario, estados, interacciones, reglas | Todos existen; brechas G-01 a G-04 | `PARTIAL` | `PARTIAL` | Estados de la cola, del resultado y del acceso comercial; 6 secuencias | PR-01 a PR-03 (1.5.0); criterio: modelos elaborados |
| Arquitectura documental (§47 a §53) | Estructura por responsabilidad, construcción, metadatos, verificación | `docs/source/`; Sphinx con `-W`; verificador | `SATISFIED` | `SATISFIED` | Dirección hacia RST nueva en la 1.1.0 | [Estrategia documental](../../engineering/documentation-strategy.md) |
| Trazabilidad (§54 a §56) | Relaciones semánticas, trazabilidad bidireccional, matriz de completitud | Catálogo de relaciones y matrices | `PARTIAL` | `PARTIAL` | `VERIFIES` no se comprueba (H-07) | PR-04; criterio: cada prueba declara su flujo |
| Gobernanza (§57 a §59) | Solicitudes y hallazgos, PMBOK 8, planificación preservada | Registro S-n y H-n; gobierno; plan de continuidad | `SATISFIED` | `SATISFIED` | — | — |
| FFmpeg (§66 a §73) | Binarios fuera del repositorio, resolución reproducible, equivalencia, sin Git LFS | ADR-0038; [registro, §4](../../engineering/dependency-register.md#4-estado-de-ffmpeg-110) | `PARTIAL` | `PARTIAL` | Equivalencia en Windows sin verificar | Campaña de Windows |
| Dependencias externas (§67) | Registro de dependencias | [Registro](../../engineering/dependency-register.md) | `SATISFIED` | `SATISFIED` | Elementos por cualificar en su §3 | — |
| Arquitectura existente (§74 a §76) | Clasificación, mecanismos preservados, decisiones pendientes | Clasificación de la arquitectura | `SATISFIED` | `SATISFIED` | — | — |
| Pruebas y pruebas negativas (§77, §80) | Pruebas preservadas; negativas de los mecanismos | 657 satisfactorias; negativas de hooks, gates y verificador | `PARTIAL` | `SATISFIED` | Faltaban población vacía y duplicados (H-14, H-21) | Corregido con 8 pruebas y controles de anulación |
| Gates (§78) | Gates con stop-on-error | Siete, en `run_checks.py` | `SATISFIED` | `SATISFIED` | — | — |
| Hooks (§79) | Hooks de mensaje y publicación | `commit-msg`, `pre-push`, con pruebas | `SATISFIED` | `SATISFIED` | — | — |
| Aislamiento (§82) | Ninguna prueba contra datos reales | `tests/real_environment_guard.py` y su prueba | `SATISFIED` | `SATISFIED` | — | — |
| Validación multiplataforma (§83) | No presentar Linux como Windows; no hacer la campaña | 15 pruebas deseleccionadas y declaradas; campaña no iniciada | `SATISFIED` | `SATISFIED` | — | — |
| Clon limpio (§81) | Verificación desde un clon nuevo | [Informe, §4](final-report.md#4-publicación-y-clon-limpio) | `SATISFIED` | `SATISFIED` | Se repite al cerrar la 1.1.0 | — |
| Publicación (§91, §92) | Línea base publicada | `050afa5` en `origin/main` | `SATISFIED` | `SATISFIED` | — | — |
| Planificación (§59, §90) | Horizontes, unidades, decisiones y riesgos preservados | Plan de continuidad, §1 | `SATISFIED` | `SATISFIED` | — | — |
| Condiciones de cierre (§96) | Estados reales del cierre | [Informe, §3](final-report.md#3-estado-de-cierre-96) | `PARTIAL` | `PARTIAL` | `functional_equivalence` sin Windows | Campaña de Windows |

## 3. Resumen

| Estado | Al iniciar la 1.1.0 | Tras la 1.1.0 |
|---|---|---|
| `SATISFIED` | 22 | 25 |
| `PARTIAL` | 9 | 6 |
| `NONCOMPLIANT` | 1 | 1 |
| `PENDING`, `DEFERRED`, `NOT_VERIFIED`, `NOT_APPLICABLE` | 0 | 0 |
| **Total de ámbitos** | **32** | **32** |

**Continuidad prioritaria:** la derivación de FR (`NONCOMPLIANT`), los modelos de estados (`PARTIAL`) y la trazabilidad de pruebas (`PARTIAL`), porque las unidades centrales de E3 dependen de ellos. La equivalencia en Windows sigue asociada a la campaña, como fija la 1.0.0.

## 4. Reconciliación cuantitativa

Recalculado el 2026-11-27 con las funciones de `scripts/check_requirements_model.py` (`use_case_rows`, `functional_requirements`, `defined_identifiers`) y con `pytest`. Las referencias históricas no se imponen: se comparan.

| Elemento | Unidad | Referencia histórica | Recalculado | Diferencia y causa |
|---|---|---|---|---|
| Identificadores UC | Identificador | 43 | 43 | — |
| UC aceptados | Especificación | 38 | 38 | — |
| UC candidatos | Especificación | 3 | 3 | — |
| UC retirados | Identificador sin especificación (UC-12, UC-13) | 2 | 2 | — |
| Flujos básicos | Flujo | 41 | 41 | — |
| Flujos alternativos | Flujo | 310 | 310 | — |
| Flujos de excepción | Flujo | 86 | 86 | — |
| Total de flujos | Flujo | 437 | 437 | — |
| Pasos de flujos básicos | Paso | 213 | 213 | — |
| BR | Regla | 55 | 55 | — |
| SUP | Requisito | 76 | 76 | — |
| Decisiones | `D-n` | 28 | 28 | (más 38 ADR, otra unidad) |
| Riesgos | Riesgo | 42 | 42 | — |
| Criterios de aceptación | Criterio | 137 | 137 | — |
| FR preliminares | Requisito generado | 133 | 133 | — |
| Pruebas satisfactorias del predecesor | Prueba | 623 | No recalculado | No se volvió a ejecutar el predecesor en la 1.1.0; dato de la 1.0.0 |
| Pruebas satisfactorias de la línea base inicial | Prueba | 657 | 657 en `050afa5` (pre-push de la publicación de la investigación) | — |
| Pruebas satisfactorias tras la 1.1.0 | Prueba | — | 665 | +8 pruebas negativas del verificador (4 de rechazo, 4 de duplicados) |
| Gates | Verificación | 7 | 7 | — |

**Unidades que no se mezclan:** flujos (437) no son pasos (213); pasos no son FR (133 de 213 pasos); escenarios de prueba no son pruebas (las pruebas son funciones de pytest); obligaciones de la 1.0.0 (32 ámbitos de 97 secciones) no son requisitos del producto; criterios de aceptación (137) no son pruebas (665); evidencias son archivos fechados, no conteos.
