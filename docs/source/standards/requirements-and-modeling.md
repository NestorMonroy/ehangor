# Requisitos, modelado, trazabilidad y productos de trabajo

- **Responsabilidad:** estándar que reúne las obligaciones de ehangor sobre requisitos, modelos de análisis, trazabilidad y cualificación de productos de trabajo, remitiendo a las autoridades que ya las definen y diciendo cómo se verifica cada una.
- **Estado:** estándar **revisado** (vocabulario de la [normativa, §7](index.md#7-estados-de-normativa-121-51)); no aprobado. Revisión individual de la instrucción 1.2.1 (§50 a §56), 2026-11-28: fundamentos con localizador (§3) y atributos de las condiciones (§4). Establecido en la instrucción ehangor 1.2.0 (§57 y §58). Rige desde su aprobación por el Responsable. **No define de nuevo ningún requisito, relación, modelo ni contrato**: cada uno sigue en su autoridad.
- **Fuentes:** BABOK v3 y PMBOK 8 tal como se integran en la [integración de marcos](../knowledge-base/methodology/framework-integration.md); *UML en 24 horas* y GRAPPLE ([GRAPPLE en ehangor](../knowledge-base/methodology/grapple.md)). Los formatos, prefijos de identificador, marcas de estado y vocabularios citados aquí son **decisiones de ehangor**, no prescripciones de esas fuentes.

## 1. Necesidad

Las reglas sobre requisitos y modelos están repartidas entre la base de conocimiento, los catálogos, ADR-0014, el modelo de productos de trabajo y el verificador. Cada documento las aplica, pero ningún lugar dice cuáles son obligatorias, cuáles comprueba un mecanismo y cuáles exigen revisión. Sin ese lugar, una regla comprobada por el verificador y una que solo se revisa parecen igual de garantizadas, y lo que el verificador no cubre se da por cumplido.

## 2. Autoridades a las que remite

| Ámbito | Autoridad | Qué fija |
|---|---|---|
| Jerarquía de requisitos | [Jerarquía de requisitos](../knowledge-base/foundations/requirements-hierarchy.md) | Niveles y relaciones entre necesidades, requisitos de negocio, casos de uso y requisitos funcionales y suplementarios |
| Reglas de negocio | [Fundamento de reglas](../knowledge-base/foundations/business-rules.md), [catálogo de reglas](../requirements/business-rules.md), [clasificación de requisitos](../requirements/requirements-classification.md) | Qué es una regla, sus tipos y modalidades, el catálogo y su clasificación |
| Casos de uso | [Modelo de casos de uso](../requirements/use-case-model.md) (formato común, §2), [ADR-0014](../architecture/decisions/adr-0014-use-case-structure-and-vocabulary.md) | Estructura de cada especificación y marcas de estado de sus flujos |
| Requisitos funcionales y suplementarios | [Requisitos funcionales](../requirements/functional-requirements.md), [especificación complementaria](../requirements/supplementary-specification.md) | Derivación de FR desde los flujos y criterios de calidad; RNF, restricciones y funciones transversales |
| Modelos de análisis | [Análisis](../analysis/index.md): contexto, actores, procesos, capacidades, dominio, comportamiento | Qué modela cada uno |
| Vocabulario | [Vocabulario del proyecto](../architecture/00-vocabulary.md) | Una palabra por concepto |
| Relaciones | [Relaciones semánticas](../knowledge-base/traceability/semantic-relations.md) | Dirección, cardinalidad y declaración de cada relación |
| Trazabilidad | [Trazabilidad](../requirements/traceability.md) | Matriz generada, solicitudes y hallazgos |
| Productos de trabajo | [Modelo de productos de trabajo](../knowledge-base/methodology/work-product-model.md) | Qué productos existen, su responsabilidad, su autoridad y su contrato |
| Plantillas | [Plantillas metodológicas](templates/index.md) | Estructuras derivadas de los contratos |
| Diagramas | [Representación RST, §10](rst-representation.md#10-diagramas), [estrategia documental, §6](../engineering/documentation-strategy.md#6-sphinx-plantuml-y-mermaid) | Mermaid frente a PlantUML |

## 3. Contrato del estándar

| Elemento | Contenido |
|---|---|
| Propósito | El del §1 |
| Alcance | Catálogos de requisitos, especificaciones de casos de uso, modelos de análisis, vocabulario, relaciones y productos de trabajo. No gobierna el contenido funcional (qué hace el producto), que decide el Responsable |
| Autoridad | Lo aprueba el Responsable. Redacta el rol de requisitos; acepta el Responsable ([gobierno, §2](../project-management/governance.md#2-roles-y-autoridades)) |
| Fundamentos | **Fuente primaria leída (BABOK v3, `babok.txt`):** 5.1 *Trace Requirements* (línea 3915) → RQ3 y RQ9; 5.2 *Maintain Requirements* (línea 4142) → RQ1 y RQ2; 5.4 *Assess Requirements Changes* (línea 4504) y 5.5 *Approve Requirements* (líneas 4700 a 4712) → RQ6; 3.4 *Plan Business Analysis Information Management*: organización, nivel de detalle y relaciones de la información (líneas 2213 a 2235) → RQ10. ***UML en 24 horas* y GRAPPLE:** conocimiento documentado en la [integración de marcos, §5](../knowledge-base/methodology/framework-integration.md#5-cualificación-de-las-fuentes-110-20) (primaria consultada en la 1.1.0, Hora 15); el 2026-11-28 el entorno solo tiene el PDF (`/tmp/uml24-src/UMLen24hs--.pdf`), sin texto extraído, y no se releyó → RQ8. **Convenciones propias de ehangor:** prefijos de identificador, marcas de estado de los flujos, vocabularios y la regla RQ10 (BABOK no prescribe un modelo de productos de trabajo). RUP: no disponible en el entorno ([integración de marcos, §4](../knowledge-base/methodology/framework-integration.md#4-límites-de-las-fuentes)) |
| Elementos sujetos | Identificadores, estados, flujos, reglas, requisitos, relaciones, modelos, términos y contratos de productos de trabajo |
| Excepciones | Los objetivos candidatos y los flujos propuestos llevan su marca y no cuentan como requisitos aceptados; las reglas retiradas conservan su versión anterior en su sección |
| Relaciones | §2; [gestión de configuración](configuration-management.md) (identificadores, estados, retirada); [verificación y evidencia](verification-and-evidence.md) |
| Procedimiento de aplicación | Los de cada autoridad del §2; para un producto de trabajo nuevo, primero su contrato en el modelo de productos de trabajo y después su documento o plantilla |
| Mecanismos de verificación | §4 |
| Evidencia | Salida de `tools/requirements/check_requirements_model.py`; secciones generadas; registro de decisiones |
| Condiciones de revisión | Al iniciar la reconciliación semántica del catálogo de FR (pospuesta en la 1.2.0); al añadir un tipo de producto de trabajo; al convertir `requirements/` a RST |

## 4. Condiciones y verificación

Atributos de la [normativa, §8](index.md#8-condiciones-normativas-121-53). Aplicabilidad por omisión: el alcance del §3; obligatoriedad: obligatoria salvo indicación.

**Definición:**

| Id | Condición | Fuente | Aplica a | Excepciones | Estado |
|---|---|---|---|---|---|
| RQ1 | Todo identificador de UC, BR, SUP, D y R citado existe en su catálogo y se define una sola vez | BABOK 5.2; convención propia de identificadores | Catálogos, análisis, riesgos, especificaciones | Identificadores en «Reglas retiradas» | Revisada (absorbe la parte de unicidad de CM7) |
| RQ2 | Las secciones generadas del modelo coinciden con su cálculo | Convención propia (1.1.1, §57) | Completitud, catálogo de FR, trazabilidad, realización, aplicabilidad | Ninguna | Revisada |
| RQ3 | Cada caso de uso aceptado o candidato tiene requisito de negocio, proceso y capacidad | BABOK 5.1 | Casos de uso aceptados o candidatos | Casos retirados | Revisada |
| RQ4 | Las propuestas no se mezclan con lo aprobado | Convención propia (ADR-0014) | Flujos y planificación | Ninguna | Revisada |
| RQ5 | Un requisito expresa una necesidad y no una solución; un FR, una capacidad; una regla tiene tipo y modalidad | [Jerarquía de requisitos](../knowledge-base/foundations/requirements-hierarchy.md); [fundamento de reglas](../knowledge-base/foundations/business-rules.md) | Requisitos y reglas | Ninguna | Revisada |
| RQ6 | Aceptar, retirar o cambiar el estado de un requisito o caso de uso es una decisión del Responsable | BABOK 5.4 y 5.5 | Estados de requisitos | Ninguna | Revisada |
| RQ7 | Cada concepto tiene una sola palabra, definida en el vocabulario antes de usarse | Convención propia | Documentos de requisitos y análisis | Ninguna | Revisada |
| RQ8 | Un diagrama presentado como UML usa la notación de UML para su tipo; uno informal no se presenta como UML | *UML en 24 horas* (conocimiento documentado) | Diagramas | Ninguna | Revisada |
| RQ9 | Cada relación declarada pertenece al catálogo de relaciones y respeta su dirección | BABOK 5.1; [relaciones semánticas](../knowledge-base/traceability/semantic-relations.md) | Relaciones | Ninguna | Revisada |
| RQ10 | Un producto de trabajo nuevo tiene contrato en el modelo de productos de trabajo antes de su documento o plantilla | Convención propia; BABOK 3.4 como fundamento de la organización de la información | Productos de trabajo nuevos | Ninguna | Revisada |
| RQ11 | No se atribuyen a BABOK, PMBOK 8, UML ni GRAPPLE convenciones propias | 1.2.0, §58 | Todo documento | Ninguna | Revisada |

**Verificación** (2026-11-28, `267451a`):

| Id | Criterio de cumplimiento | Método | Instrumento | Evidencia |
|---|---|---|---|---|
| RQ1 | El verificador no informa de identificadores indefinidos ni duplicados | Automática integrada | `check_requirements_model.py` (gate `requirements`) | 0 |
| RQ2 | Sin diferencias; `--write` regenera | Automática integrada | Ídem | 0 |
| RQ3 | Sin casos sin relación | Automática integrada | Ídem (trazabilidad) | 0 |
| RQ4 | Los flujos propuestos llevan su marca; el verificador rechaza la mezcla | Automática integrada | Ídem (propuestas) | 0 |
| RQ5 | Los criterios de las autoridades del §2 | Revisión semántica | Criterios de los [requisitos funcionales](../requirements/functional-requirements.md) y de la clasificación | No medida en esta revisión |
| RQ6 | La decisión consta en el artefacto o en el registro | Aprobación | Registro de decisiones | Sin cambios de estado en esta revisión |
| RQ7 | Ningún término se usa antes de definirse en el vocabulario | Revisión semántica | Revisión con el vocabulario | No medida |
| RQ8 | El tipo de diagrama Mermaid corresponde a la notación UML que declara | Revisión semántica | Revisión | 10 modelos UML formales en Mermaid ([estrategia documental, §11](../engineering/documentation-strategy.md#11-recursos-gráficos-111-48)) |
| RQ9 | Las relaciones de la matriz las comprueba RQ3; el resto pertenece al catálogo | Revisión semántica | Revisión | No medida |
| RQ10 | El contrato existe en el modelo de productos de trabajo antes que el documento | Revisión semántica | Revisión al crear | No medida |
| RQ11 | Cada convención propia se declara como tal | Revisión semántica | Fila «Fundamentos» del contrato de cada estándar | Los siete contratos declaran sus convenciones propias tras la revisión de la 1.2.1 |

**Recuento:** 11 condiciones. Por clase: automática integrada 4 (RQ1, RQ2, RQ3, RQ4), automática bajo demanda 0, automática candidata 0, revisión semántica 6 (RQ5, RQ7, RQ8, RQ9, RQ10, RQ11), evidencia experimental 0, aprobación 1 (RQ6), externa 0.
