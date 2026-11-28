# Análisis

- **Responsabilidad:** los modelos de análisis de ehangor: qué existe, dónde está su autoridad, qué se completó en la instrucción ehangor 1.0.0 y qué falta.
- **Estado:** inventario verificado el 2026-11-27 contra los documentos del predecesor (`d40f2d1`) y los de esta línea base.

Los modelos de análisis describen el problema, no la solución. Donde un modelo ya existía en otro documento (por ejemplo, el ciclo de vida del job en el diseño), no se copia: este índice declara su autoridad y sus brechas. Los modelos nuevos se elaboraron solo con información de los documentos existentes; donde no la hay, la brecha queda registrada.

(analysis-index-1-inventario-de-modelos)=

## 1. Inventario de modelos

| Modelo | Existía antes de la transición | Autoridad | Estado en esta línea base |
|---|---|---|---|
| Contexto del sistema | Parcial: diagrama del modelo de casos de uso, drivers del diseño | [Contexto del sistema](system-context.md) | Consolidado |
| Actores | Sí: [modelo de casos de uso, §1](../requirements/use-case-model.md#1-actores) y [análisis, §4.1](../requirements/requirements-analysis.md#41-lista-de-actores-y-objetivos) | [Modelo de actores](actors.md) | Consolidado, con relación actor–objetivo–UC |
| Procesos de negocio | Parcial: mapa de flujo de valor de la validación ([análisis, §2.2](../requirements/requirements-analysis.md#22-mapa-de-flujo-de-valor-de-la-sesión-de-validación-1034)) | [Modelo de procesos](processes.md) | Nuevo |
| Capacidades | Parcial: necesidades de la [visión, §4](../product/vision.md#4-capacidades-del-producto) y capacidades de procesamiento del [diseño, Parte 3, §18.1](../architecture/03-target-architecture-and-evolution.md#181-capacidades) | [Modelo de capacidades](capabilities.md) | Consolidado |
| Modelo conceptual del dominio | Parcial: entidades de diseño ([Parte 1, §4](../architecture/01-architecture.md#4-entidades-y-contratos)) y modelo de datos ([Parte 2, §2.1](../architecture/02-flows-persistence-and-operations.md#21-modelo)) | [Modelo conceptual](domain-model.md) | Nuevo, conceptual |
| Diccionario del modelo | Sí: [vocabulario](../architecture/00-vocabulary.md), 144 términos | El vocabulario (diccionario canónico) | Existente; no se duplica |
| Modelos de estados | Sí: ciclo de vida del job ([Parte 1, §6](../architecture/01-architecture.md#6-ciclo-de-vida-de-un-job)) y su ampliación ([análisis, §13.13](../requirements/requirements-analysis.md#1313-ciclo-de-vida-estados-elegibilidad-y-condiciones)) | [Modelos de comportamiento](behavior-models.md) | Existente; brechas registradas |
| Modelos de interacción | Sí: 5 diagramas de secuencia ([Parte 2, §1](../architecture/02-flows-persistence-and-operations.md)) | [Modelos de comportamiento](behavior-models.md) | Existente; brechas registradas |
| Reglas y decisiones | Sí: [reglas](../requirements/business-rules.md), [condiciones de fallo](../requirements/failure-conditions.md), relación entre decisiones ([análisis, §13.10](../requirements/requirements-analysis.md#1310-relación-entre-decisiones)), espina de pescado ([§3.1](../requirements/requirements-analysis.md#31-espina-de-pescado)) | Esos documentos y la [clasificación de reglas](../requirements/requirements-classification.md) | Existente; clasificación nueva |

(analysis-index-2-matriz-de-brechas)=

## 2. Matriz de brechas

| Id | Modelo | Brecha | Evidencia | Consecuencia | Tratamiento |
|---|---|---|---|---|---|
| G-01 | Estados | Sin modelo de estados de la **cola** (en ejecución, en pausa, en espera de un sitio o de la red, fuera de la ventana) aunque BR-10, BR-37, BR-41 y BR-42 la describen | [Modelos de comportamiento, §1](behavior-models.md#1-modelos-de-estados) | Las transiciones de la cola solo existen como texto en reglas y UC | Pendiente para el diseño de E3 (U7 admisión y control de ejecución; U10 programación) |
| G-02 | Estados | Sin modelo de estados del **resultado** (pendiente, publicado, verificado, eliminado, movido) aunque BR-29 a BR-31, BR-38 y BR-52 lo usan | Idem | La propiedad y la verificación de un resultado no tienen un ciclo explícito | Pendiente para E3 (U3 identidades y outputs; U5 evidencia y administración de outputs) |
| G-03 | Estados | Sin estados del **acceso comercial** (periodo inicial, vencido, adquirido) | BR-54, D-25 a D-27 | Depende de decisiones pendientes | Diferido hasta D-25 a D-27 |
| G-04 | Interacción | Secuencias solo para encolar, expandir, descargar, cancelar y recuperar; faltan reintentar, consultar, purgar, inspeccionar, diagnosticar y pausar | [Modelos de comportamiento, §2](behavior-models.md#2-modelos-de-interacción) | Los flujos sin secuencia se describen solo en su especificación | Elaborar al diseñar cada unidad de E3 |
| G-05 | Procesos | Sin diagrama de actividades de los procesos de negocio antes de esta instrucción | [Modelo de procesos](processes.md) | — | Completado en esta instrucción (texto y diagrama) |
| G-06 | Dominio | Las entidades del diseño mezclaban concepto e implementación | [Modelo conceptual](domain-model.md) | — | Completado: modelo conceptual sin atributos técnicos |
| G-07 | Requisitos de negocio | No había BReq: la justificación estaba repartida entre visión, necesidad y caso de negocio | [Requisitos de negocio](../requirements/business-requirements.md) | — | Completado como candidatos |
| G-08 | FR | No había FR: las capacidades estaban implícitas en los pasos | [Requisitos funcionales](../requirements/functional-requirements.md) | — | Derivados a nivel de paso; atomización pendiente |

## 3. Relación de los modelos con los requisitos

| Modelo | Relación con los requisitos |
|---|---|
| Contexto y actores | Delimitan el sistema; cada actor inicia o participa en casos de uso |
| Procesos | Cada actividad automatizada de un proceso es un caso de uso o un paso (los UC son la parte del proceso que el sistema realiza) |
| Capacidades | Agrupan casos de uso y SUP por objetivo funcional; cada capacidad SATISFIES un requisito de negocio |
| Dominio y diccionario | Dan los términos de BR, UC y FR; las reglas de tipo hecho estructuran el modelo conceptual |
| Estados | Las transiciones del job son la base de BR-14, BR-15, BR-19 y de los flujos de UC-03 a UC-07 |
| Interacciones | Realizan los pasos de los flujos básicos (de ellos derivan los FR) |

```{toctree}
:maxdepth: 1

system-context
actors
processes
capabilities
domain-model
behavior-models
```
