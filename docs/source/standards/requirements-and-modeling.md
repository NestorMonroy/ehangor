# Requisitos, modelado, trazabilidad y productos de trabajo

- **Responsabilidad:** estándar que reúne las obligaciones de ehangor sobre requisitos, modelos de análisis, trazabilidad y cualificación de productos de trabajo, remitiendo a las autoridades que ya las definen y diciendo cómo se verifica cada una.
- **Estado:** estándar propuesto, establecido en la instrucción ehangor 1.2.0 (§57 y §58). Rige desde su aprobación por el Responsable. **No define de nuevo ningún requisito, relación, modelo ni contrato**: cada uno sigue en su autoridad.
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
| Elementos sujetos | Identificadores, estados, flujos, reglas, requisitos, relaciones, modelos, términos y contratos de productos de trabajo |
| Excepciones | Los objetivos candidatos y los flujos propuestos llevan su marca y no cuentan como requisitos aceptados; las reglas retiradas conservan su versión anterior en su sección |
| Relaciones | §2; [gestión de configuración](configuration-management.md) (identificadores, estados, retirada); [verificación y evidencia](verification-and-evidence.md) |
| Procedimiento de aplicación | Los de cada autoridad del §2; para un producto de trabajo nuevo, primero su contrato en el modelo de productos de trabajo y después su documento o plantilla |
| Mecanismos de verificación | §4 |
| Evidencia | Salida de `tools/requirements/check_requirements_model.py`; secciones generadas; registro de decisiones |
| Condiciones de revisión | Al iniciar la reconciliación semántica del catálogo de FR (pospuesta en la 1.2.0); al añadir un tipo de producto de trabajo; al convertir `requirements/` a RST |

## 4. Condiciones y verificación

| Condición | Criterio de cumplimiento | Verificación | Mecanismo |
|---|---|---|---|
| RQ1. Todo identificador de UC, BR, SUP, D y R citado existe en su catálogo y se define una sola vez | El verificador no informa de identificadores indefinidos ni duplicados | Automática | `check_requirements_model.py` (identificadores) |
| RQ2. Las secciones generadas del modelo (completitud, catálogo de FR, trazabilidad, realización y aplicabilidad por plataforma) coinciden con su cálculo | Sin diferencias | Automática | `check_requirements_model.py`; `--write` regenera |
| RQ3. Cada caso de uso aceptado o candidato tiene requisito de negocio, proceso y capacidad | Sin casos sin relación | Automática | `check_requirements_model.py` (trazabilidad) |
| RQ4. Las propuestas no se mezclan con lo aprobado | Los flujos propuestos llevan su marca; el verificador rechaza la mezcla | Automática | `check_requirements_model.py` (propuestas) |
| RQ5. Un requisito expresa una necesidad y no una solución; un FR expresa una capacidad; una regla tiene tipo y modalidad | Los criterios de las autoridades del §2 | Revisión semántica | Criterios de los [requisitos funcionales](../requirements/functional-requirements.md) y de la clasificación |
| RQ6. Aceptar, retirar o cambiar el estado de un requisito o caso de uso es una decisión del Responsable | La decisión consta en el artefacto o en el registro | Aprobación | Registro de decisiones |
| RQ7. Cada concepto tiene una sola palabra, definida en el vocabulario antes de usarse | — | Revisión semántica | — |
| RQ8. Un diagrama que se presenta como UML usa la notación de UML para su tipo; un diagrama informal no se presenta como UML | — | Revisión semántica | — |
| RQ9. Cada relación declarada pertenece al catálogo de relaciones y respeta su dirección | Las relaciones de la matriz de trazabilidad ya las comprueba RQ3; el resto se revisa | Revisión semántica | — |
| RQ10. Un producto de trabajo nuevo tiene contrato en el modelo de productos de trabajo antes de crear su documento o su plantilla | — | Revisión semántica | — |
| RQ11. No se atribuyen a BABOK, PMBOK 8, UML ni GRAPPLE convenciones propias | Cada convención propia se declara como tal | Revisión semántica | — |

**Recuento:** 11 condiciones. Por clase (una condición mixta cuenta en cada clase que la verifica): automática 4 (RQ1, RQ2, RQ3, RQ4), automática candidata 0, revisión semántica 6 (RQ5, RQ7, RQ8, RQ9, RQ10, RQ11), evidencia experimental 0, aprobación 1 (RQ6), externa 0.
