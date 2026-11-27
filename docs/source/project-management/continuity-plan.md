# Plan de continuidad

- **Responsabilidad:** preservar la planificación y el trabajo pendiente tras la transición a ehangor, y proponer la siguiente fase sin iniciarla.
- **Estado:** establecido en la instrucción ehangor 1.0.0 (§58, §59 y §97). **E3 no se ha iniciado; la campaña final de Windows y la implementación móvil tampoco.**

## 1. Planificación preservada (§59)

| Elemento | Autoridad | Estado tras la transición |
|---|---|---|
| Alcance del producto (38 UC aceptados, 3 candidatos) | [Modelo de casos de uso](../requirements/use-case-model.md), [hoja de ruta](../product/product-roadmap.md) | Sin cambios |
| Alcance de la versión (propuesta de la hoja de ruta) | [Hoja de ruta](../product/product-roadmap.md) | Sin cambios |
| Horizontes H1 a H9 | [Hoja de ruta](../product/product-roadmap.md) | Sin cambios; identificables |
| Alcance de la iteración E3, EDT y diccionario de la EDT | [Plan de E3](iteration-plan-e3.md) | Sin cambios |
| Unidades U1 a U16 | [Plan de E3](iteration-plan-e3.md), tablas `e3-coverage` y `e3-dependencies` | Sin cambios; ni renumeradas ni duplicadas; verificadas por `check_requirements_model.py` |
| Dependencias entre unidades | Idem | Sin ciclos (verificado) |
| Entregables y criterios de aceptación | Especificaciones de UC; plan de E3 | Sin cambios |
| Decisiones D-1 a D-28 | [Gobierno](governance.md) (registro) y [análisis, §9](../requirements/requirements-analysis.md#9-decisiones) | 24 aprobadas, 4 pendientes (D-25 a D-28) |
| Riesgos R-01 a R-42 | [Lista de riesgos](risk-list.md) | R-08 y R-09 cerrados en ehangor (ADR-0038); el resto sin cambios |

## 2. Propuestas de reconciliación de la planificación

Revelados por los modelos de análisis; **no aplicados**: se proponen al Responsable.

| Id | Propuesta | Origen | Unidad afectada |
|---|---|---|---|
| PR-01 | Modelar la cola como máquina de estados antes de implementar la admisión | Brecha G-01 | U7, U10 |
| PR-02 | Modelar el ciclo de vida del resultado antes de implementar identidades y evidencia | Brecha G-02 | U3, U5 |
| PR-03 | Elaborar las secuencias que faltan al diseñar cada unidad | Brecha G-04 | Todas las que implementen esos UC |
| PR-04 | Fijar una convención para que cada prueba declare el flujo que verifica | Hallazgo H-07 | U1 (primera unidad) |
| PR-05 | Decidir la atomización de los FR y la estabilidad de sus identificadores antes de citarlos desde el diseño | [Requisitos funcionales, §2](../requirements/functional-requirements.md#2-alcance-de-esta-derivación-y-trabajo-pendiente) | Transversal |
| PR-06 | Revisar y aprobar los objetivos de negocio y los BReq candidatos | H-05 | Gestión del producto |
| PR-07 | Revisar la clasificación de las reglas y decidir sobre las 15 compuestas y BR-22 | H-03, H-04 | Requisitos |

## 3. Gestión del proyecto con PMBOK 8 (§58)

| Dominio de desempeño | Producto de trabajo que lo atiende | Aprueba | Ejecuta | Verifica | Acepta |
|---|---|---|---|---|---|
| Gobierno | [Gobierno](governance.md) | Responsable | Agente | Verificaciones automáticas | Responsable |
| Alcance | Modelo de casos de uso, hoja de ruta, plan de E3 | Responsable | Agente | `check_requirements_model.py` | Responsable |
| Cronograma | Plan de E3 (iteración delimitada por alcance, ADR-0023) | Responsable | Agente | — | Responsable |
| Finanzas | [Modelo de negocio, §5 y §8](../business/business-model-and-case.md#5-variables-financieras) | Responsable | — | — | Responsable |
| Interesados | [Visión, §3](../product/vision.md#3-interesados); [actores](../analysis/actors.md) | Responsable | Agente | — | Responsable |
| Recursos | [Registro de dependencias](../engineering/dependency-register.md); gobierno | Responsable | Agente | Gates | Responsable |
| Riesgo | [Lista de riesgos](risk-list.md) | Responsable | Agente | — | Responsable |

No se creó ninguna estructura administrativa nueva: cada fila remite a un documento existente o creado en esta transición con un contenido propio.

## 4. Trabajo pendiente

| Categoría | Pendiente | Dónde |
|---|---|---|
| Implementación | E3: unidades U1 a U16 (flujo básico de 28 UC aceptados, 318 flujos ausentes) | Plan de E3; no autorizado |
| Validación | Campaña integral de Windows (incluye la build gestionada de ffmpeg y los Job Objects) | [Campaña](windows-validation-campaign.md); no iniciada |
| Análisis | Brechas G-01 a G-04; atomización de FR; ambigüedades A-04 y A-05 | [Análisis](../analysis/index.md) |
| Aprobaciones | OBJ-01 a OBJ-05, BReq-01 a BReq-07, clasificación de BR, UC-41 a UC-43, SUP-P10, D-25 a D-28 | Catálogos correspondientes |
| Dependencias | Adecuación comercial de la build de ffmpeg; firma de binarios; UC-27 | [Registro de dependencias, §3](../engineering/dependency-register.md#3-pendiente-de-cualificación) |
| Arquitectura | Decisiones del §4 de la [clasificación](../architecture/architecture-classification.md#4-decisiones-arquitectónicas-pendientes-76) | ADR propuestos |
| Plataformas | GUI de Windows, Android, iOS: sin tecnologías seleccionadas | H2 a H4 |

## 5. Propuesta para la siguiente fase (no iniciada)

**Propuesta:** antes de autorizar E3, una fase corta de **cualificación del análisis** que cierre lo que la implementación necesita y no tiene:

1. Aprobación (o corrección) de los objetivos, los BReq y la clasificación de reglas (PR-06, PR-07).
2. Modelos de estados de la cola y del resultado (PR-01, PR-02), porque las unidades U3, U5, U7 y U10 dependen de ellos.
3. Convención de trazabilidad de pruebas (PR-04) y decisión sobre la atomización de FR (PR-05).

Después, E3 empezaría por U1 (defectos y divergencia sin contratos nuevos: R-24, R-28), como ya establece su plan, y U2.

**Fundamento:** las brechas G-01 y G-02 afectan a unidades centrales del plan; resolverlas durante la implementación repetiría el problema que la instrucción pide evitar (diseño elegido antes de cualificar el conocimiento). La fase no requiere código nuevo del producto.

Esta propuesta no se ha iniciado y no autoriza ningún trabajo.
