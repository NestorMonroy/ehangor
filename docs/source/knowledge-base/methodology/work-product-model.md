# Modelo de productos de trabajo

- **Responsabilidad:** decir qué productos de trabajo necesita ehangor, cuál es la responsabilidad de cada uno, dónde está su autoridad y cómo se relacionan.
- **Estado:** establecido en la instrucción ehangor 1.1.0 (§37 a §39) el 2026-11-27, reconciliando la población de la instrucción con los artefactos que ya existen. Completa también la distinción de productos metodológicos que pedía la instrucción 1.0.0, §20, y que no se había hecho (hallazgo H-18).
- **Regla:** un producto de trabajo no es un archivo. Puede estar representado por un catálogo, una sección, una tabla generada, una prueba o un mecanismo. Ninguna fila de este modelo crea un documento; donde un producto no existe, se dice y se explica por qué no se crea.

## 1. Productos metodológicos

Responden a la pregunta «¿por qué trabajamos así?» y viven en la base de conocimiento. No son requisitos del producto.

| Producto | Pregunta | Autoridad en ehangor | Ejemplo |
|---|---|---|---|
| Fundamento conceptual | ¿Qué significa? | [`knowledge-base/foundations/`](../foundations/requirements-hierarchy.md) | Requisito, regla, derivación |
| Metodología | ¿Qué enfoque seguimos y por qué? | [Integración de marcos](framework-integration.md), [GRAPPLE](grapple.md), esta carpeta | Investigación externa |
| Técnica | ¿Con qué mecanismo analizamos? | Integración de marcos (técnicas de BABOK con su número) | Análisis de reglas (BABOK 10.9) |
| Proceso | ¿Qué actividades producen valor? | [Modelo de procesos](../../analysis/processes.md) (del producto); [caso de desarrollo](../../engineering/development-case.md) (del proyecto) | P2 operar la cola |
| Procedimiento | ¿Cómo se hace una actividad? | Procedimientos de `engineering/`; secuencias de pasos de las metodologías | [Actualizar yt-dlp](../../engineering/yt-dlp-update-procedure.md) |
| Modelo | ¿Cómo representamos el conocimiento? | `analysis/`, diseño | Modelo conceptual |
| Plantilla | ¿Cómo estructuramos un artefacto? | **No hay plantillas separadas.** La estructura de cada artefacto la fija su verificador (por ejemplo, las secciones obligatorias de un UC en `check_requirements_model.py`) y los ejemplos existentes | — |
| Matriz | ¿Qué relaciones existen? | Tablas generadas entre marcas `<!-- …:start -->` | Matriz de trazabilidad |
| Criterio | ¿Cómo evaluamos la calidad? | Criterios de cada producto (§3); criterios de cualificación de [verificadores](../../quality/verification-model.md) y de [FR](../../requirements/functional-requirements.md#4-cualificación-preliminar-110) | Atomicidad de un FR |
| Evidencia | ¿Qué demuestra el resultado? | `quality/experiments/`, resultados de campañas, salidas de pruebas | Búsquedas de ausencia |

**Plantillas.** La referencia `kaupamex-docs` separa plantillas (`normativa/estandares/plantillas/`) de productos, y sus productos reales se apartan de ellas ([análisis, §8](../research/kaupamex-analysis.md#9-plantillas-frente-a-productos-reales-110)). ehangor no crea plantillas vacías; si una se necesita, se deriva del verificador y de un ejemplo real, y se publica junto a la prueba que comprueba que los productos la siguen ([estrategia documental, §4](../../engineering/documentation-strategy.md#4-dirección-hacia-restructuredtext)).

## 2. Población reconciliada

Estados de la columna «Situación»: **existe** (con autoridad e identificador), **parcial** (existe sin alguno de sus elementos), **no existe** (y la razón por la que no se crea ahora).

| Producto | Situación | Representación en ehangor | Identidad |
|---|---|---|---|
| Objetivo de negocio | Existe (candidatos) | [Objetivos de negocio](../../business/business-objectives.md) | `OBJ-NN` |
| Propuesta de valor | Existe | [Visión](../../product/vision.md); relación con los objetivos | Sin identificador |
| Modelo de negocio | Existe | [Modelo y caso de negocio](../../business/business-model-and-case.md) | Sin identificador |
| Modelo comercial | Existe | Mismo documento, §4; decisiones D-25 a D-28 | `D-n` para lo pendiente |
| Stakeholder (interesado) | Parcial | [Visión, §3](../../product/vision.md#3-interesados): interés y responsabilidad, sin necesidades enunciadas por interesado | Por nombre |
| Actor | Existe | [Modelo de actores](../../analysis/actors.md) | Por nombre |
| Contexto del sistema | Existe | [Contexto del sistema](../../analysis/system-context.md) | — |
| Proceso de negocio | Existe | [Procesos](../../analysis/processes.md) | `P1` a `P6` |
| Capacidad | Existe | [Capacidades](../../analysis/capabilities.md) | `C01` a `C18` |
| Modelo de dominio | Existe | [Modelo conceptual](../../analysis/domain-model.md) | Conceptos por nombre; ambigüedades `A-NN` |
| Diccionario del modelo | Existe | [Vocabulario](../../architecture/00-vocabulary.md) | Término |
| BR | Existe | [Reglas de negocio](../../requirements/business-rules.md) | `BR-NN` |
| BReq | Existe (candidatos) | [Requisitos de negocio](../../requirements/business-requirements.md) | `BReq-NN` |
| Requisito de stakeholder | **No existe** | Las necesidades están en la visión y en los BReq. Crear un catálogo intermedio sin necesidades elicitadas por interesado sería artificial; la cualificación de interesados está prevista para la fase 1.4.0 del [plan de continuidad](../../project-management/continuity-plan.md#6-secuencia-de-continuidad-110) | — |
| UC | Existe | [Modelo](../../requirements/use-case-model.md) y especificaciones | `UC-NN`; flujos `UC-NN A<n>`, `E<n>` |
| FR | Existe (preliminar) | [Requisitos funcionales](../../requirements/functional-requirements.md), generado | `FR-NN.S` |
| RNF | Existe como clasificación | SUP clasificados como RNF en la [clasificación](../../requirements/requirements-classification.md#3-requisitos-suplementarios) | El del SUP |
| SUP | Existe | [Especificación suplementaria](../../requirements/supplementary-specification.md) | `SUP-<letra>NN` |
| Restricción | Existe como clasificación | SUP de restricción (`SUP-C…`), BR de restricción, ADR | El del artefacto |
| Modelo de estado | Parcial | [Comportamiento, §1](../../analysis/behavior-models.md#1-modelos-de-estados): 2 modelos y 3 brechas (G-01 a G-03) | Por nombre |
| Modelo de interacción | Parcial | [Comportamiento, §2](../../analysis/behavior-models.md#2-modelos-de-interacción): 5 secuencias, 1 brecha (G-04) | Por nombre |
| Criterio de aceptación | Existe | Sección de cada UC (137) | `UC-NN` + número |
| Realización | Existe | [Diseño, Parte 3, §12](../../architecture/03-target-architecture-and-evolution.md#12-realización-de-los-26-casos-de-uso), tabla generada | Por UC |
| Prueba | Existe | `tests/` | Nombre de la prueba |
| Evidencia | Existe | `quality/experiments/`, [resultados de T42](../../project-management/t42-results.md) | Ruta |
| Decisión | Existe | Registro de decisiones y ADR | `D-n`, `ADR-NNNN` |
| Riesgo | Existe | [Lista de riesgos](../../project-management/risk-list.md) | `R-NN` |
| Hallazgo | Existe | [Registro](../../requirements/traceability.md#6-solicitudes-de-cambio-y-hallazgos); brechas y ambigüedades en sus modelos | `H-NN`, `G-NN`, `A-NN` |
| Solicitud | Existe | Mismo registro | `S-NN` |

## 3. Contratos

Campos comunes que no se repiten por fila:

- **Autoridad de aprobación:** el Responsable del proyecto aprueba BR, BReq, UC, SUP, decisiones y objetivos. El agente de implementación propone, deriva y verifica; nunca aprueba.
- **Actualización:** se edita el artefacto canónico con su identificador; los derivados (matrices, catálogo de FR) se regeneran con `check_requirements_model.py --write`, nunca a mano.
- **Retirada:** el identificador no se reutiliza ni se borra; el artefacto pasa a «retirado» o «sustituido» y conserva su historia (`SUPERSEDES`).
- **Fecha de comprobación:** en el encabezado «Estado» del documento.

| Producto | Definición y propósito | Nivel | Fuente y entradas → salidas | Estados | Relaciones permitidas (obligatorias en negrita) | Criterios de calidad y aceptación | Evidencia mínima y revisión | Plantilla y verificador |
|---|---|---|---|---|---|---|---|---|
| Objetivo de negocio | Resultado y valor que se apuesta lograr, con cómo se sabrá | Negocio, por encima de la jerarquía de requisitos | Visión, modelo de negocio → BReq | Candidato, aprobado | `JUSTIFIES` BReq; **indicador** | Medible, sin solución técnica | Aprobación del Responsable | Sin plantilla; enlaces verificados |
| Propuesta de valor | Beneficio que el producto ofrece a quién | Negocio | Necesidades → objetivos | Vigente | `INFLUENCES` objetivos | Distinguible del modelo comercial | Revisión al cambiar el alcance | — |
| Modelo de negocio | Cómo se crea y sostiene valor | Negocio | Estrategia → modelo comercial | Vigente; partes pendientes como `D-n` | `INFLUENCES` objetivos, decisiones | Cada afirmación con su decisión o marcada pendiente | Decisiones `D-n` | — |
| Modelo comercial | Condiciones de acceso y comercialización | Negocio | Modelo de negocio → BR, UC-41 | Aprobado en lo decidido; D-25 a D-28 pendientes | `CONSTRAINS` UC; **decisión** de cada condición | Sin precios ni condiciones inventadas | Registro de decisiones | Verificador de decisiones |
| Interesado | Interés, necesidad y responsabilidad | Negocio | Visión → actores, BReq | Vigente | `INFLUENCES` BReq | Interés y responsabilidad explícitos | Revisión en 1.4.0 | — |
| Actor | Rol que interactúa con el sistema | Análisis | Interesados → UC | Vigente | Participa en UC | Rol, no persona ni componente | — | — |
| Contexto del sistema | Fronteras y relaciones externas | Análisis | Actores, dependencias → UC | Vigente | — | Cada actor externo aparece | — | Construcción `-W` (diagrama) |
| Proceso de negocio | Actividades que producen valor | Análisis | Objetivos → capacidades, UC | Vigente | `SATISFIES` objetivo; **cada UC en un proceso** | Dueño, entrada, salida | Matriz descendente | `check_requirements_model.py` (trazabilidad) |
| Capacidad | Aptitud del producto | Análisis | Procesos → UC | Vigente | **cada UC en una capacidad** | No es un componente | Ídem | Ídem |
| Modelo de dominio | Conceptos y relaciones | Análisis | Vocabulario, BR → diseño | Vigente; ambigüedades abiertas | — | Sin clases de diseño | — | — |
| Diccionario | Significado canónico de los términos | Análisis | — → todos | Borrador para revisión | Usado por todos | Un término, un significado | — | — |
| BR | Directiva del negocio, atómica y comprobable, independiente del sistema | Requisito, nivel 1 | Negocio, regulación → UC, FR | Aprobada, propuesta, retirada | `CONSTRAINS` UC, FR; `INFLUENCES` BReq; `GENERATES` UC (desencadenadoras) | Atómica; tipo y modalidad clasificados | Catálogo; existencia de las citadas verificada | Verificador de identificadores |
| BReq | Lo que el negocio necesita del producto | Requisito, nivel 2 | Objetivos → UC | Candidato, aprobado | **`JUSTIFIES` UC**, `SATISFIES` | Sin solución técnica | Matriz descendente | Verificador de trazabilidad |
| UC | Objetivo de un actor e interacción observable | Requisito, nivel 3 | BReq, BR → FR, pruebas | Aceptado, candidato, retirado; flujos con `[estado: …]` | **BReq, proceso y capacidad**; `DEPENDS_ON`; `CONSTRAINS` recibidas | Secciones obligatorias; cada flujo con estado explícito | Criterios de aceptación; verificación declarada | `check_requirements_model.py` (completitud) |
| FR | Obligación funcional | Requisito, nivel 4 | Paso del flujo básico → diseño, pruebas | Hereda el del UC | **`DERIVES_FROM` paso** | Atómico, verificable, sin solución no aprobada ([§4 de FR](../../requirements/functional-requirements.md#4-cualificación-preliminar-110)) | Catálogo generado y coincidente | Ídem (catálogo FR) |
| RNF | Condición de calidad | Transversal | SUP → criterios | La del SUP | `CONSTRAINS` UC | Medible | Medición o prueba | Clasificación |
| SUP | Requisito suplementario | Transversal | Negocio, plataforma, ley → UC | Aceptado, propuesto, sin implementar, parcial… | `CONSTRAINS` UC, FR | Obligación separada del valor cambiante ([investigación externa, §6](external-research.md#6-restricciones-externas-cambiantes)) | Criterio de cada SUP | Verificador (identificadores y plan) |
| Restricción | Condición que limita las alternativas | Transversal | Externa o de diseño → diseño | La de su artefacto | `CONSTRAINS` | Fuente y fecha si cambia | — | — |
| Modelo de estado | Ciclo de vida y transiciones | Análisis | UC, dominio → diseño | Vigente; brechas | Refiere UC | Estados alcanzables y finales | — | Construcción `-W` |
| Modelo de interacción | Colaboración y comportamiento observable | Análisis | UC → diseño | Vigente; brechas | Refiere UC y flujo | Un flujo por secuencia | — | Construcción `-W` |
| Criterio de aceptación | Condición verificable de satisfacción | Requisito | UC → pruebas | El del UC | `VERIFIES` recibida | Observable y comprobable | Prueba que lo cubre | Conteo del verificador |
| Realización | Correspondencia con la solución | Diseño | UC → código | Realizado, definido, condicionado, candidato | **`REALIZES` UC** | Una fila por UC aceptado o candidato | Tabla generada | Verificador (diseño) |
| Prueba | Mecanismo de comprobación | Verificación | Criterio → evidencia | Satisfactoria, fallida, deseleccionada | `VERIFIES` | Discrimina (falla sin el comportamiento) | Código de salida de pytest | `run_checks.py` |
| Evidencia | Resultado verificable con fecha y entorno | Verificación | Experimento → decisión | Fechada | `EVIDENCES` | Reproducible, versionada | Archivo en el repositorio | — |
| Decisión | Resolución autorizada | Gobierno | Análisis → todo | Aprobada, pendiente, sustituida | `SUPERSEDES`; `CONSTRAINS` | Quién decide | Registro | Verificador (registro) |
| Riesgo | Incertidumbre y efecto potencial | Gobierno | Análisis → plan | Abierto, cerrado | Asociado a unidades | Causa, efecto, respuesta | Lista | Verificador (identificadores) |
| Hallazgo | Resultado significativo del análisis | Gobierno | Análisis, investigación → catálogo destino | Abierto, dispuesto | Termina en un mecanismo existente | Tipo y disposición | Registro | — |
| Solicitud | Petición que requiere tratamiento | Gobierno | Responsable → plan | Pendiente, ejecutada | Origina hallazgos o cambios | Origen | Registro | — |

## 4. Relaciones

Las relaciones entre productos están en [relaciones semánticas](../traceability/semantic-relations.md). Solo son obligatorias las marcadas en negrita en el §3, que son las que ya comprueba un verificador. No se imponen otras relaciones obligatorias sin fundamento semántico: un SUP no tiene que citar un UC, y una fuente puede no originar requisitos.

## 5. Límites

- Los contratos del §3 describen el estado actual; las relaciones obligatorias nuevas requieren un verificador con pruebas antes de declararse.
- El producto «Requisito de stakeholder» no existe y no se crea en esta instrucción.
- Los criterios de calidad de BR, BReq y SUP no tienen todavía un verificador semántico: se revisan al cambiar el artefacto.
