# GRAPPLE en ehangor

- **Responsabilidad:** resumir el proceso GRAPPLE y relacionar cada una de sus acciones con los artefactos de ehangor y su estado.
- **Estado:** vigente desde la instrucción ehangor 1.0.0 (§19).
- **Fuente:** *UML en 24 horas*, Hora 15, «Adaptación del UML en un proceso de desarrollo» (copia OCR entregada en esta instrucción). El resumen es una paráfrasis; no reproduce el texto ni las figuras.

## 1. Qué es

GRAPPLE es el proceso que el libro propone para usar UML en el desarrollo: cinco **segmentos** formados por **acciones**, cada una con un producto de trabajo. El libro advierte contra la cascada: los segmentos no son fases estancas sino una guía que se recorre de forma iterativa, con información que fluye entre ellos y con el equipo trabajando a la vez en varios. También advierte contra el exceso de papeleo: cada organización adapta el proceso a su tamaño y su cultura. Esa advertencia es la que ehangor aplica al no crear documentos sin contenido propio.

## 2. Segmentos y acciones

| Segmento | Acciones (paráfrasis) | Productos de trabajo UML |
|---|---|---|
| Recopilación de necesidades | Descubrir los procesos de negocio; analizar el dominio (sustantivos como clases candidatas, verbos como operaciones); identificar los sistemas que cooperan; descubrir las necesidades del sistema en sesiones conjuntas; presentar los resultados al cliente | Diagramas de actividades; diagrama de clases de alto nivel; diagrama de despliegue de sistemas cooperantes; diagrama de paquetes con los casos de uso agrupados |
| Análisis | Comprender el uso del sistema; desarrollar los casos de uso en pasos; refinar los diagramas de clases; analizar los cambios de estado; definir cómo se comunican los objetos; analizar la integración con los sistemas cooperantes | Diagramas de casos de uso; especificaciones; diagramas de clases refinados; diagramas de estados; diagramas de secuencias y de colaboraciones; despliegue y modelo de datos |
| Diseño | Diseñar los objetos y las actividades; desarrollar los componentes; planificar el despliegue; prototipar la interfaz; diseñar las pruebas a partir de los casos de uso; empezar la documentación | Diagramas de objetos y actividades; diagramas de componentes; despliegue |
| Desarrollo | Codificar; verificar con los probadores; construir la interfaz; completar la documentación | Código y pruebas |
| Distribución | Planificar respaldo y recuperación; instalar; verificar el sistema instalado | Plan de recuperación; sistema instalado y verificado |

## 3. Las quince actividades de la instrucción frente a ehangor

La instrucción (§19) lista quince actividades que recorren los cinco segmentos. Su estado en ehangor:

| Actividad | Segmento | Artefacto de ehangor | Estado |
|---|---|---|---|
| 1. Comprensión inicial del negocio | Necesidades | [Visión](../../product/vision.md), [modelo de negocio](../../business/business-model-and-case.md) | Existente |
| 2. Procesos y responsabilidades | Necesidades | [Modelo de procesos](../../analysis/processes.md) | Elaborado en esta instrucción, a partir de los casos de uso y del análisis |
| 3. Análisis de dominio | Necesidades | [Modelo conceptual](../../analysis/domain-model.md) | Elaborado en esta instrucción, a partir del vocabulario y de las entidades |
| 4. Conceptos y relaciones | Necesidades | Idem; diagrama de clases de las entidades en el [diseño, Parte 1, §4](../../architecture/01-architecture.md#4-entidades-y-contratos) | Existente en el diseño; conceptual nuevo |
| 5. Diccionario del modelo | Necesidades | [Vocabulario](../../architecture/00-vocabulary.md), declarado diccionario canónico | Existente |
| 6. Necesidades del sistema | Necesidades | [Análisis de requisitos](../../requirements/requirements-analysis.md), §1 y §4 | Existente |
| 7. Agrupación funcional | Necesidades | [Modelo de capacidades](../../analysis/capabilities.md) | Elaborado en esta instrucción, a partir de la visión |
| 8. Actores | Análisis | [Modelo de actores](../../analysis/actors.md) | Consolidado en esta instrucción |
| 9. Casos de uso | Análisis | [Modelo de casos de uso](../../requirements/use-case-model.md) y especificaciones | Existente |
| 10. Interacciones | Análisis | Secuencias del [diseño, Parte 2, §1](../../architecture/02-flows-persistence-and-operations.md); [modelos de comportamiento](../../analysis/behavior-models.md) | Existente para 5 flujos; brechas registradas |
| 11. Cambios de estado | Análisis | Ciclo de vida del job ([diseño, Parte 1, §6](../../architecture/01-architecture.md#6-ciclo-de-vida-de-un-job)) y su ampliación ([análisis, §13.13](../../requirements/requirements-analysis.md#1313-ciclo-de-vida-estados-elegibilidad-y-condiciones)) | Existente; brechas registradas |
| 12. Restricciones | Análisis | [Reglas de negocio](../../requirements/business-rules.md) y su [clasificación](../../requirements/requirements-classification.md); SUP | Existente; clasificación nueva |
| 13. Diseño guiado por requisitos | Diseño | [Diseño, Parte 3](../../architecture/03-target-architecture-and-evolution.md) (realización de los UC) | Existente; diseño objetivo pendiente de E3 |
| 14. Verificación | Desarrollo | Pruebas automáticas, [equivalencia de pruebas](../../project-management/succession/test-equivalence.md) | Existente |
| 15. Distribución y recuperación | Distribución | UC-01, UC-23, [campaña de Windows](../../project-management/windows-validation-campaign.md) | UC-01 implementado; UC-23 aceptado sin implementar; campaña no iniciada |

## 4. Uso en ehangor

- Los segmentos guían qué modelo falta, no el orden de las carpetas. Las brechas están en el [inventario de modelos](../../analysis/index.md#2-matriz-de-brechas).
- El libro sitúa el modelo de datos y el despliegue también en el análisis; en ehangor el modelo de datos implementado está en el [diseño, Parte 2, §2](../../architecture/02-flows-persistence-and-operations.md) y el despliegue de los sistemas cooperantes en el [contexto](../../analysis/system-context.md).
