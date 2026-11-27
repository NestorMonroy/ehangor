# Modelo de productos de trabajo

- **Responsabilidad:** decir qué productos de trabajo necesita ehangor, cuál es la responsabilidad de cada uno, dónde está su autoridad y cómo se relacionan.
- **Estado:** establecido en la instrucción ehangor 1.1.0 (§37 a §39) el 2026-11-27, reconciliando la población de la instrucción con los artefactos que ya existen. Completa también la distinción de productos metodológicos que pedía la instrucción 1.0.0, §20, y que no se había hecho (hallazgo H-18). Ampliado en la 1.1.1 (§64 a §66) en los §6 a §8, sobre el mismo modelo: no hay otro.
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

## 6. Contraste con las fuentes investigadas (1.1.1, §64)

| Fuente | Lo que confirma del modelo | Lo que cambia o añade | Lo que no se adopta |
|---|---|---|---|
| Kaupamex ([análisis](../research/kaupamex-analysis.md)) | Jerarquía principio → estándar → procedimiento; cadena fundamento → … → evidencia; plantillas separadas de productos | El discriminador «¿sobrevive a la ejecución que lo produjo?» para separar canónicos de registros ([gestión de configuración, §5](../../engineering/configuration-management.md#5-registros-históricos-55-y-56)) | La «versión nueva al lado», que contradice la identidad persistente; el vocabulario de estados sin control |
| BABOK v3 ([§12](framework-integration.md#12-babok-v3-ciclo-de-vida-de-los-requisitos-111-26)) | Requisitos con atributos, trazabilidad con tipos de relación limitados | Mantenimiento, evaluación de cambios con impacto y aprobación registrada como condiciones de cambio y retirada (§7) | — |
| PMBOK 8 ([§13](framework-integration.md#13-pmbok-8-configuración-cambios-conocimiento-y-cierre-111-27)) | Producto de trabajo y entregable como conceptos distintos | Línea base = versión **aprobada**; elemento de configuración | Reglas de nombres: PMBOK no las da |
| GRAPPLE y UML ([§14](framework-integration.md#14-uml-en-24-horas-parte-ii-y-grapple-111-28)) | Cada acción produce un producto de trabajo con un responsable | Multiplicidades en el modelo de dominio donde el dominio las fija | Mezclar dispositivo y pasos en los casos de uso (contraejemplo del libro) |
| RUP | Caso de desarrollo e iteraciones (conocimiento documentado) | — | Nada nuevo: fuente no disponible |
| Thyrox ([análisis, §9](../research/thyrox-analysis.md#9-mecanismos-priorizados-111-33)) | La evidencia citada debe existir y estar versionada | «Candidato, no veredicto» para estados declarados que pueden haber caducado | Sus mecanismos como dependencia (decisión pendiente) |
| Sphinx ([análisis](../research/sphinx-analysis.md)) | Autoridad única incluida, no copiada (`CHANGES.rst`, `AUTHORS.rst`) | Registro vivo sin versión frente a registros cerrados con versión | Su tema y su lista de excepciones |

## 7. Campos del contrato semántico (1.1.1, §65)

El §3 ya fija definición, propósito, nivel, entradas y salidas, estados, relaciones, criterios y evidencia. La 1.1.1 exige además identidad, autoridad, criterios de aceptación separados de los de calidad, condiciones de cambio y de retirada. Dónde está cada campo:

| Campo | Dónde se fija | Regla común |
|---|---|---|
| Definición, propósito, responsabilidad | §3, primera columna | Un producto, una responsabilidad |
| Nivel de abstracción | §3 | Nivel de abstracción, no de descomposición (§8) |
| Entradas y salidas | §3 | — |
| Relaciones | §3 y [relaciones, §5](../traceability/semantic-relations.md#5-cualificación-de-las-relaciones-111) | Solo las obligatorias en negrita se verifican |
| Identidad | §2, columna «Identidad» | Identificador asignado y no reutilizado; la posición no forma parte de la identidad ([FR, §6](../../requirements/functional-requirements.md#6-identidad-de-los-requisitos-111)) |
| Estados | §3 | Vocabulario fijo de su catálogo |
| Autoridad | §2, «Representación» | Una por producto; las vistas se generan |
| Criterios de calidad | §3 | Propiedades del artefacto (atómico, medible) |
| Criterios de aceptación | §3 | Condición para aprobarlo: **la decisión del Responsable** sobre un artefacto que cumple sus criterios de calidad |
| Evidencia mínima | §3 | — |
| Condiciones de cambio | Común: solicitud `S-n` con impacto para un artefacto aprobado (BABOK 5.4) | Ver [gestión de configuración, §6](../../engineering/configuration-management.md#6-criterios-de-gestión-de-configuración-57) |
| Condiciones de retirada | Común (§3): el identificador se conserva con estado retirado o sustituido y su motivo | — |

Un producto **no** se considera cualificado por tener una plantilla, ni por pasar un verificador estructural: lo está cuando cada campo de esta tabla tiene valor y su autoridad lo aprobó.

## 8. Diferenciación de conceptos (1.1.1, §66)

| Concepto | Qué es en ehangor | Qué no es | Categoría o nivel |
|---|---|---|---|
| Business Objective | Apuesta medible del negocio (`OBJ-NN`) | Un requisito: puede fallar sin que el producto incumpla nada | Fuera de la jerarquía |
| Stakeholder Need | Necesidad de un interesado, en la visión | Un artefacto con identificador: no existe catálogo | Problema |
| Business Requirement | Lo que el negocio necesita del producto (`BReq-NN`) | Una regla de negocio | Categoría y nivel 2 |
| Business Rule | Directiva del negocio, independiente del sistema (`BR-NN`) | Un requisito del sistema: existe sin él | **Categoría**; nivel 1 solo en el eje de abstracción |
| Stakeholder Requirement | **No existe** | Las necesidades de la visión | — |
| Use Case | Objetivo de un actor con su interacción (`UC-NN`) | Un requisito funcional: es un modelo que contiene obligaciones | Modelo, nivel 3 |
| Functional Requirement | Obligación funcional del sistema | Un paso copiado (hoy lo es: [FR, §5.1](../../requirements/functional-requirements.md#51-qué-hace-hoy-el-generador-y-qué-no-68)) | **Categoría**; derivado de UC |
| Non-functional Requirement | Atributo de calidad | Un catálogo propio: es una clasificación de SUP | Categoría |
| Supplementary Requirement | Requisito transversal (`SUP-…`): RNF, restricciones, funciones transversales | Un sinónimo de RNF | Contenedor de varias categorías |
| Constraint | Limita alternativas (`SUP-C`, BR de restricción, ADR) | Una obligación funcional | Categoría, en tres catálogos |
| Capability | Aptitud del producto (`C01` a `C18`) | Un componente | Análisis |
| Acceptance Criterion | Condición verificable de satisfacción de un UC | El criterio de aceptación de un **producto de trabajo** (§7) | Dentro del UC |
| Realization | Correspondencia del requisito con la solución | Evidencia de que funciona | Diseño |
| Verification | Comprobación de que se cumple | Evidencia en una fecha y un entorno | Verificación |
| Evidence | Resultado fechado y reproducible | Una prueba que protege el comportamiento | Verificación |

**Contradicciones y diferencias encontradas en las definiciones existentes:**

| Contradicción | Dónde | Resolución propuesta |
|---|---|---|
| C1. La tabla de «Niveles» de la [jerarquía](../foundations/requirements-hierarchy.md#2-niveles) numera BR, BReq, UC y FR del 1 al 4, y el §3 de este modelo los llama «Requisito, nivel 1…4». BR y FR son **categorías**; UC es un modelo; solo el eje de abstracción les da un número. La propia jerarquía (§3) dice que nada se ubica por su nivel numérico | Jerarquía, §2; modelo, §3 | Leer «nivel» como nivel de abstracción y no como nivel de descomposición; la descomposición la expresan las relaciones (`DERIVES_FROM`, `refines`). Se corrige al migrar el documento |
| C2. `DERIVES_FROM` figuraba como N : 1 | Relaciones, §1 | Corregida a N : N ([relaciones, §5](../traceability/semantic-relations.md#5-cualificación-de-las-relaciones-111)) |
| C3. El §3 de FR se llama «Catálogo» y es una vista generada | FR, §3 | Registrada en [FR, §7](../../requirements/functional-requirements.md#7-autoridad-del-catálogo-111) |
| C4. El identificador de FR y el de criterio de aceptación («`UC-NN` + número») dependen de la posición | §2 | [FR, §6](../../requirements/functional-requirements.md#6-identidad-de-los-requisitos-111) |
| C5. «Criterio de aceptación» nombra dos cosas: el de un UC (condición del comportamiento) y el de un producto de trabajo (condición para aprobarlo) | §3 y §7 | Distinguidos en el §7 y en la tabla anterior |
| C6. La guía de COSMIC sobre requisitos no funcionales (v1.0a, 2015, capítulo 2, en el corpus de la referencia) llama «no funcional» a **todo** requisito que no sea funcional del usuario, en tres clases: de calidad, del entorno y técnicos, y separa los requisitos y restricciones **del proyecto**. ehangor llama RNF solo a los atributos de calidad y «restricción» a lo técnico y lo del entorno | Jerarquía, §2; clasificación de SUP | Diferencia de vocabulario, no de contenido: los SUP ya separan las tres clases. Se conserva el vocabulario de ehangor y se registra la correspondencia. Según la misma guía, solo los requisitos de calidad pueden evolucionar total o parcialmente a requisitos funcionales; es el caso 9 del [procedimiento de FR](../../requirements/functional-requirements.md#54-casos-de-cualificación-71) |
