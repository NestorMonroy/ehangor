# Integración de marcos

- **Responsabilidad:** decir qué aporta cada marco a ehangor, dónde se aplica, con qué fuente y con qué límites.
- **Estado:** vigente desde la instrucción ehangor 1.0.0 (§18); ampliado en la 1.1.0 (§20 a §25) con la cualificación de las fuentes (§5), la clasificación de las prácticas (§6) y los aportes de cada marco a un producto existente (§7 a §11).
- **Relación:** reparte la autoridad metodológica igual que el [gobierno, §1](../../project-management/governance.md#1-fuentes-y-división-de-responsabilidades-metodológicas); este documento añade la fuente concreta de cada marco y su aplicación.

## 1. Marcos y aplicación

| Marco | Aporta | Se aplica en | Fuente disponible en esta instrucción |
|---|---|---|---|
| **BABOK v3** | Técnicas de análisis: reglas de negocio (10.9), casos de uso y escenarios (10.47), análisis de decisiones (10.16), modelado de decisiones (10.17), descomposición funcional (10.22), criterios de aceptación (10.1), priorización (10.33), análisis de procesos, del que el mapa de flujo de valor es uno de los métodos (10.34), causa raíz (10.40), verificación de requisitos (7.2) | Catálogo de reglas, especificaciones de UC, análisis de requisitos, [clasificación de requisitos](../../requirements/requirements-classification.md) | Copia entregada por el Responsable (`BABOK_Guide_v3.pdf`). En esta instrucción se comprobó el texto de 10.9: una regla es una directiva específica y comprobable, declarativa y atómica, separada del proceso que restringe |
| **PMBOK 8** | Sistema de entrega de valor (Estándar, sección 2), dominios de desempeño, adaptación (*tailoring*), consideraciones de gestión del producto (Guía, 2.3) | [Gobierno](../../project-management/governance.md), [riesgos](../../project-management/risk-list.md), [modelo de negocio](../../business/business-model-and-case.md), [plan de continuidad](../../project-management/continuity-plan.md) | Copia entregada (`pmp-8th.pdf`, texto extraído). Se comprobó que contiene la sección «A System for Value Delivery», la 2.3 «Product Management Considerations» y una mención de los OKR como parámetro para comprobar la contribución a los objetivos de negocio |
| **RUP** | Fases e iteraciones, disciplinas (requisitos, análisis y diseño, implementación, pruebas, despliegue), caso de desarrollo, casos de uso como hilo conductor | [Caso de desarrollo](../../engineering/development-case.md), planes de iteración, diseño | Sin texto fuente en el entorno. La adaptación es la del caso de desarrollo del predecesor, que ehangor conserva |
| **UML** | Notación de los modelos: casos de uso, clases, estados, secuencias, actividades, componentes, despliegue | Diagramas de [arquitectura](../../architecture/index.md) y del [análisis](../../analysis/index.md) | Copia OCR de *UML en 24 horas* (383 páginas, entregada en esta instrucción). El nombre del autor no es legible en la copia; `kaupamex-docs` la atribuye a Schmuller (declaración de la referencia, no comprobada) |
| **GRAPPLE** | Proceso de desarrollo guiado por UML en cinco segmentos | [GRAPPLE](grapple.md) y la organización de los modelos de análisis | La misma copia, Hora 15 |
| **Clean Code** | Principios, prácticas y nombres | Código (Ruff, mypy, import-linter), [diseño, Parte 3, §3](../../architecture/03-target-architecture-and-evolution.md#3-cualificación-de-clean-code-y-naming-principles) | [Material de referencia](../references/index.md), obligatorio por ADR-0011 y distribuido por ADR-0025 |
| **Kruchten 4+1** | Vistas lógica, de proceso, de desarrollo y física, unidas por los escenarios | Organización de la [clasificación de la arquitectura](../../architecture/architecture-classification.md) | Sin texto fuente. Se usa solo el nombre de las vistas, que es conocimiento general; ninguna afirmación depende de detalles del libro |
| **Rozanski y Woods** | Perspectivas transversales a las vistas (seguridad, rendimiento, disponibilidad, evolución…) | Correspondencia de los SUP con perspectivas en la [clasificación de requisitos](../../requirements/requirements-classification.md#3-requisitos-suplementarios) | Sin texto fuente; igual que Kruchten |

## 2. Cómo se combinan

- **Negocio y producto (PMBOK, gestión del producto):** objetivos, caso de negocio y hoja de ruta sobreviven a las iteraciones.
- **Requisitos (BABOK con la jerarquía de la [base de conocimiento](../foundations/requirements-hierarchy.md)):** BR, BReq, UC, FR y SUP, con las [relaciones semánticas](../traceability/semantic-relations.md).
- **Análisis y diseño (RUP, UML, GRAPPLE):** los modelos de análisis (contexto, actores, procesos, dominio, estados, interacciones) alimentan el diseño. El diseño implementado y el objetivo se separan.
- **Construcción (Clean Code, caso de desarrollo):** TDD, verificaciones con stop-on-error, hooks.
- **Arquitectura (Kruchten, Rozanski y Woods):** los escenarios son los casos de uso; las perspectivas se expresan como SUP y se verifican como cualquier requisito.

## 3. Decisiones de adaptación

- **No se crea un metamodelo nuevo.** Los artefactos existentes (catálogos, especificaciones, ADR, matrices) ya tienen identificadores y verificadores; la integración añade relaciones y clasificaciones, no formatos paralelos.
- **Las vistas de Kruchten no se reorganizan en carpetas.** `kaupamex-docs` organiza su arquitectura en siete «vistas» bajo el título 4+1, mezclando niveles C4 (contexto, sistema) con las vistas de Kruchten. ehangor no copia esa organización: clasifica el conocimiento arquitectónico por estado (implementado, propuesto…) y declara a qué vista corresponde cada parte.
- **PMBOK 7 frente a PMBOK 8.** La síntesis de `kaupamex-docs` es de PMBOK 7; ehangor usa PMBOK 8, que es la copia entregada. Donde la referencia dice que PMBOK no define la distinción entre proceso y procedimiento, la afirmación es sobre PMBOK 7 y no se trasladó a PMBOK 8 sin comprobarla.

## 4. Límites de las fuentes

| Fuente | Límite | Consecuencia |
|---|---|---|
| RUP | Sin texto en el entorno | No se citan secciones de RUP; se usa la adaptación ya aprobada del caso de desarrollo |
| Kruchten 4+1, Rozanski y Woods | Sin texto en el entorno | Solo se usan como vocabulario de organización |
| *UML en 24 horas* | Copia OCR con autor ilegible | Se cita por título y por la copia entregada; las figuras no se reproducen |
| BABOK v3 y PMBOK 8 | Copias entregadas, en inglés | Se parafrasean; los conteos de términos se hacen sobre texto extraído, nunca sobre el binario del PDF |

## 5. Cualificación de las fuentes (1.1.0, §20)

Clases: **primaria consultada** (texto de la fuente leído en este entorno), **secundaria consultada** (síntesis de otro autor leída en este entorno), **referencia indirecta** (citada por otra fuente, sin leerla), **conocimiento documentado** (registrado antes en ehangor, sin volver a la fuente), **no disponible**.

| Marco | Clase | Copia y comprobación en la 1.1.0 |
|---|---|---|
| BABOK v3 | Primaria consultada | `BABOK_Guide_v3.pdf` entregado; texto extraído de 23 915 líneas. Se comprobaron en el texto los encabezados de las secciones citadas en el §7 y en el §1 |
| PMBOK 8 | Primaria consultada | `pmp-8th.pdf` entregado; texto extraído de 20 814 líneas. Se comprobaron los encabezados citados en el §8 |
| *UML en 24 horas* (incluye GRAPPLE, Hora 15) | Primaria consultada, en copia OCR | `UMLen24hs--.pdf` entregado; texto OCR. GRAPPLE aparece desde la línea 7 678 del texto, dentro de la Hora 15. Autor ilegible en la copia |
| GRAPPLE | Primaria consultada (capítulo del libro anterior) | Ídem |
| UML (especificación) | No disponible | Se usa la notación según el libro anterior |
| RUP | No disponible | Solo la adaptación del caso de desarrollo (conocimiento documentado) |
| BPM CBOK | Secundaria consultada | Síntesis de `kaupamex-docs`, `source/base-cognitiva/bpm/` (26 archivos), solo inventariada y muestreada |
| Modelado de negocios (BPMN) | Secundaria consultada | `kaupamex-docs`, `source/base-cognitiva/modelado-negocios/` (7 archivos), inventariada |
| COSMIC | Primaria consultada, por medio de la referencia | Corpus de texto de publicaciones de COSMIC en `kaupamex-docs`, `source/base-cognitiva/cosmic/` (13 `.txt`). Se leyeron las definiciones del manual de medición en español (`cosmicv402.txt`, cuya versión impresa es ilegible en la extracción) y el encabezado de la guía de dimensionamiento temprano (2020) |
| Clean Code | Secundaria consultada | Guías y principios de nombres en [referencias](../references/index.md) (material entregado, ADR-0011) |
| Kruchten 4+1 | No disponible | Solo los nombres de las vistas (conocimiento general) |
| Rozanski y Woods | No disponible | Solo la idea de perspectivas transversales (conocimiento general) |

Ninguna cita, página, capítulo ni definición de este documento procede de una fuente no disponible.

## 6. Clasificación de las prácticas (1.0.0, §18)

La instrucción 1.0.0 pedía clasificar las prácticas en obligatorias, recomendadas, opcionales, condicionadas, no aplicables y pendientes de cualificación. No se había hecho (hallazgo H-17); se hace aquí para las prácticas que ehangor ya aplica o considera.

| Práctica | Marco | Clase | Condición o motivo |
|---|---|---|---|
| Análisis de reglas con tipo y modalidad | BABOK 10.9; FND_02 | Obligatoria | Toda BR nueva |
| Casos de uso con flujos y estado explícito por flujo | BABOK 10.47 | Obligatoria | Verificada por `check_requirements_model.py` |
| Criterios de aceptación por UC | BABOK 10.1 | Obligatoria | — |
| Trazabilidad declarada (BReq, proceso, capacidad por UC) | BABOK 5.1 | Obligatoria | Verificada |
| Verificación de requisitos | BABOK 7.2 | Obligatoria | Criterios de [FR](../../requirements/functional-requirements.md#4-cualificación-preliminar-110) |
| Análisis del estado actual antes del futuro | BABOK 6.1 y 6.2 | Obligatoria | ehangor tiene predecesor y código implementado |
| Priorización | BABOK 10.33 | Recomendada | Al planificar unidades |
| Análisis de decisiones y modelado de decisiones | BABOK 10.16 y 10.17 | Condicionada | Decisiones con varias alternativas (D-25 a D-28) |
| Análisis de procesos y mapa de flujo de valor | BABOK 10.34 | Opcional | Usado una vez (validación) |
| Causa raíz | BABOK 10.40 | Condicionada | Defectos y lecciones ([verificación, §6](../../quality/verification-model.md#6-lecciones-aprendidas-y-controles)) |
| Modelado de estados | BABOK 10.44; UML | Obligatoria donde hay ciclo de vida | Brechas G-01 a G-03 |
| Adaptación (*tailoring*) del proceso | PMBOK 8, Guía 2.1.7 | Obligatoria | Caso de desarrollo |
| Gestión del conocimiento del proyecto | PMBOK 8, Guía 2.1.6.6 | Obligatoria | Base de conocimiento y registro de hallazgos |
| Evaluación e implementación de cambios | PMBOK 8, Guía 2.1.6.8 | Obligatoria | Cambios de requisitos solo con aprobación |
| Validación del alcance | PMBOK 8, Guía 2.2 | Obligatoria al cerrar una iteración | Planes de iteración |
| Dimensionamiento funcional COSMIC | COSMIC | Pendiente de cualificación | Requiere FR atómicos (§10) |
| GRAPPLE como organización de actividades | *UML en 24 horas*, Hora 15 | Recomendada | Iterativa, sin cascada |
| Diagramas de componentes, distribución y patrones | UML | No aplicable ahora | La arquitectura objetivo está fuera de alcance (instrucción 1.1.0, §23) |
| BPMN | Modelado de negocios | Opcional | Los procesos se modelan con diagramas de actividades |
| PlantUML para modelos UML formales | — | Pendiente de cualificación | [Estrategia documental, §6](../../engineering/documentation-strategy.md#6-sphinx-plantuml-y-mermaid) |

## 7. BABOK v3 para un producto existente (§21)

ehangor no es *greenfield*: tiene predecesor, 41 UC especificados y código implementado para 10. BABOK aporta técnicas que parten de lo que existe:

| Área | Sección de BABOK (comprobada en el texto) | Aplicación en ehangor |
|---|---|---|
| Planificación del análisis | 3.1 Plan Business Analysis Approach; 3.4 Plan Business Analysis Information Management | El caso de desarrollo y la base de conocimiento; cómo se guardan y versionan los artefactos |
| Interesados | 3.2 Plan Stakeholder Engagement | Interesados de la visión; su cualificación está en la fase 1.4.0 |
| Necesidades y estrategia | 6.1 Analyze Current State; 6.2 Define Future State; 6.3 Assess Risks; 6.4 Define Change Strategy | Estado actual: predecesor, código y pruebas; estado futuro: horizontes H1 a H9; riesgos; estrategia de cambio por unidades |
| Elicitación | 4.1 Prepare for Elicitation; 4.3 Confirm Elicitation Results | Las instrucciones del Responsable son la fuente principal; la confirmación es su aprobación de lo propuesto |
| Requisitos y diseños | 7.1 Specify and Model Requirements; 7.2 Verify Requirements; 7.3 Validate Requirements; 7.5 Define Design Options | Especificaciones de UC; verificadores; aprobación; opciones de diseño solo en ADR |
| Ciclo de vida | 5 Requirements Life Cycle Management: 5.1 Trace, 5.2 Maintain, 5.3 Prioritize, 5.4 Assess Requirements Changes | Trazabilidad declarada y verificada; identificadores estables; plan de E3; evaluación de cambios antes de aprobar |
| Evaluación de soluciones | 8.1 Measure Solution Performance; 8.3 Assess Solution Limitations | Experimentos y campañas de validación |
| Técnicas para lo existente | 10.18 Document Analysis; 10.24 Interface Analysis; 10.34 Process Analysis; 10.15 Data Modelling; 10.44 State Modelling | Análisis del predecesor y de las referencias; contratos públicos; procesos; modelo de datos; estados |
| Perspectivas | 11.3 The Information Technology Perspective; 11.1 The Agile Perspective | ehangor es un producto de software con iteraciones delimitadas por alcance |
| Cualificación del conocimiento | 7.2 y 10.18 | Distinguir lo leído de lo inferido ([investigación externa](external-research.md)) |

## 8. PMBOK 8 (§22)

| Práctica | Sección (comprobada en el texto) | Aplicación |
|---|---|---|
| Entrega de valor | Estándar, «A System for Value Delivery»; 2.1.1 Value Delivery Components | Objetivos de negocio por encima de la jerarquía |
| Gobierno | Guía, 2.1 Governance Performance Domain; 2.1.2 Project Governance Models | [Gobierno](../../project-management/governance.md) |
| Alcance | 2.2 Scope Performance Domain (incluye la validación del alcance) | Modelo de casos de uso, hoja de ruta, plan de E3 |
| Planificación | 2.3 Schedule Performance Domain | Iteraciones delimitadas por alcance (ADR-0023) |
| Adaptación | 2.1.7 Tailoring Considerations | Caso de desarrollo |
| Interesados | 2.5 Stakeholders Performance Domain | Visión, actores |
| Riesgos | 2.7 Risk Performance Domain | Lista de riesgos |
| Calidad | 2.1.6.5 Manage Quality Assurance; principio 3.5 «Embed Quality Into Processes and Deliverables» | Gates, verificadores y pruebas negativas |
| Cambios | 2.1.6.8 Assess and Implement Changes | Solicitudes y aprobación |
| Conocimiento y continuidad | 2.1.6.6 Manage Project Knowledge; 2.1.6.9 Close Project or Phase | Base de conocimiento; informes de cierre de cada instrucción |
| Producto | 2.3 Product Management Considerations (del Estándar) | Hoja de ruta y horizontes |

**Niveles de autoridad**, que no se confunden:

| Nivel | Qué decide | Dónde |
|---|---|---|
| Negocio | Objetivos, modelo comercial | Responsable; `business/` |
| Producto | Alcance, horizontes, UC aceptados | Responsable; `product/`, modelo de casos de uso |
| Proyecto | Instrucciones, gobierno, riesgos | Responsable; `project-management/` |
| Versión | Qué entra en una publicación | Hoja de ruta |
| Iteración | Unidades de trabajo (E1, E2, E3) | Planes de iteración |
| Paquete de trabajo | Una unidad (U1…U16) | Plan de E3 |

Las actividades del proyecto (escribir un documento, ejecutar un gate) no se convierten en requisitos funcionales del producto.

## 9. UML, GRAPPLE y modelado de negocios (§23)

| Modelo | Responsabilidad | En ehangor |
|---|---|---|
| De negocio | Cómo opera y gana valor el negocio | `business/`, procesos P1 a P6 |
| De análisis | Qué debe hacer el sistema, sin decidir cómo | `analysis/`, UC |
| Conceptual | Conceptos y relaciones del dominio | Modelo conceptual, vocabulario |
| De comportamiento | Estados e interacciones observables | Modelos de comportamiento |
| De realización | Qué parte de la solución realiza cada UC | Tabla de realización |
| De diseño | Cómo se construye | Diseño, Partes 1 y 2 |
| De arquitectura | Estructura y vistas | Clasificación de la arquitectura |
| De distribución | Dónde se ejecuta | Plataformas por horizonte; sin modelo nuevo |

GRAPPLE se usa para ordenar actividades de análisis de forma iterativa ([GRAPPLE](grapple.md)). Las figuras del libro no se reproducen; los diagramas de componentes, distribución y patrones de diseño no se usan para comprometer la arquitectura futura.

## 10. COSMIC (§24)

Conceptos comprobados en el manual de medición en español del corpus: **proceso funcional** (341 apariciones en el texto), **usuario funcional** (con su «DEFINICIÓN», línea 1 144), **frontera** (con su «DEFINICIÓN», línea 1 234), **grupo de datos**, **movimiento de datos** (Entrada, Salida, Lectura y Escritura) y **alcance** de la medición.

| Concepto | Correspondencia candidata en ehangor | Condición |
|---|---|---|
| Usuario funcional | Actores (User, Programa cliente, Media site, Temporizador…) | Los actores del proyecto no cuentan |
| Frontera | Contexto del sistema | Ya existe |
| Proceso funcional | Un UC o un flujo, según el evento desencadenante | Requiere decidir la granularidad |
| Grupo de datos | Conceptos del modelo conceptual | Ya existe |
| Movimiento de datos | Pasos del sistema que leen, escriben o intercambian datos | Requiere FR atómicos |
| Alcance de medición | Por horizonte o por versión | Decisión de producto |

**Estado:** `DEFER`. No se mide ahora: los FR son de paso, no atómicos, y medir sobre ellos daría un tamaño sin significado. La cantidad de documentos no sustituye al tamaño funcional.

## 11. Clean Code y fundamentos arquitectónicos (§25)

Se preservan las aportaciones de Clean Code ya aplicadas: nombres que describen la responsabilidad, responsabilidad única, cohesión, separación conceptual por componentes (import-linter), contratos públicos y verificabilidad (TDD, mypy estricto). Kruchten 4+1 y Rozanski y Woods quedan como **conocimiento para la cualificación arquitectónica posterior**: solo se usan para clasificar la arquitectura implementada, nunca para diseñar la objetivo.
