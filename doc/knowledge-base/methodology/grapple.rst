.. _knowledge-base-methodology-grapple:

==================
GRAPPLE en ehangor
==================

:Responsabilidad: resumir el proceso GRAPPLE y relacionar cada una de sus acciones con los artefactos de ehangor y su estado.
:Estado: vigente desde la instrucción ehangor 1.0.0 (§19); ampliado en la 1.4.3 (§114) con la superposición de los segmentos y el contrato de cada acción (§2.1).
:Fuente: *UML en 24 horas*, Hora 15, «Adaptación del UML en un proceso de desarrollo» (copia OCR entregada en esta instrucción). El resumen es una paráfrasis; no reproduce el texto ni las figuras.

1. Qué es
---------

GRAPPLE es el proceso que el libro propone para usar UML en el desarrollo: cinco **segmentos** formados por **acciones**, cada una con un producto de trabajo. El libro advierte contra la cascada: los segmentos no son fases estancas sino una guía que se recorre de forma iterativa, con información que fluye entre ellos y con el equipo trabajando a la vez en varios. También advierte contra el exceso de papeleo: cada organización adapta el proceso a su tamaño y su cultura. Esa advertencia es la que ehangor aplica al no crear documentos sin contenido propio.

2. Segmentos y acciones
-----------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Segmento
     - Acciones (paráfrasis)
     - Productos de trabajo UML
   * - Recopilación de necesidades
     - Descubrir los procesos de negocio; analizar el dominio (sustantivos como clases candidatas, verbos como operaciones); identificar los sistemas que cooperan; descubrir las necesidades del sistema en sesiones conjuntas; presentar los resultados al cliente
     - Diagramas de actividades; diagrama de clases de alto nivel; diagrama de despliegue de sistemas cooperantes; diagrama de paquetes con los casos de uso agrupados
   * - Análisis
     - Comprender el uso del sistema; desarrollar los casos de uso en pasos; refinar los diagramas de clases; analizar los cambios de estado; definir cómo se comunican los objetos; analizar la integración con los sistemas cooperantes
     - Diagramas de casos de uso; especificaciones; diagramas de clases refinados; diagramas de estados; diagramas de secuencias y de colaboraciones; despliegue y modelo de datos
   * - Diseño
     - Diseñar los objetos y las actividades; desarrollar los componentes; planificar el despliegue; prototipar la interfaz; diseñar las pruebas a partir de los casos de uso; empezar la documentación
     - Diagramas de objetos y actividades; diagramas de componentes; despliegue
   * - Desarrollo
     - Codificar; verificar con los probadores; construir la interfaz; completar la documentación
     - Código y pruebas
   * - Distribución
     - Planificar respaldo y recuperación; instalar; verificar el sistema instalado
     - Plan de recuperación; sistema instalado y verificado

.. _knowledge-base-methodology-grapple-overlapping-segments:

2.1 Segmentos superpuestos y contrato de cada acción (1.4.3, §114)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Lo que dice la fuente** (texto de la Hora 15, pasajes en la :ref:`integración de marcos, §17.1 <knowledge-base-methodology-framework-integration-reconciliation-sources>`): el autor llama **segmentos** y no fases a las cinco partes —recopilación de necesidades, análisis, diseño, desarrollo y distribución— para eliminar la idea de que una debe terminar antes de empezar la otra; parte del análisis empieza durante la recopilación de necesidades, y la primera acción de la distribución puede empezar antes que el desarrollo. Cada acción tiene un producto de trabajo y un responsable, y el gerente puede añadir, subdividir o reordenar acciones. GRAPPLE es un conjunto de directivas adaptables, no una metodología rígida.

**Aplicación en ehangor** (adaptación):

- Los cinco segmentos pueden estar activos a la vez para capacidades distintas: el alcance heredado tiene desarrollo hecho y distribución pendiente, mientras la visión ampliada está en recopilación de necesidades y análisis (:ref:`caso de desarrollo, §1.2 <engineering-development-case-maturity>`).
- La información fluye en los dos sentidos: un hallazgo del análisis o del diseño puede corregir una necesidad o un caso de uso (figuras 19.1 y 20.1 del libro; :ref:`integración de marcos, §17.4 <knowledge-base-methodology-framework-integration-figures>`).
- **Contrato de una acción:** propósito (qué pregunta responde), responsable (rol, no persona ni herramienta) y producto de trabajo (con su contrato en el :doc:`modelo de productos de trabajo </knowledge-base/methodology/work-product-model>`). Una acción sin pregunta no se ejecuta; un producto sin lector no se crea.
- **No es una secuencia de documentos:** la tabla del §3 dice qué artefacto atiende cada actividad, no el orden en que deben escribirse. Recorrer los segmentos no autoriza implementar: la autorización la da la iteración (gobierno, §5).
- Un segmento de GRAPPLE no es una instrucción operativa ni una fase de RUP (:ref:`caso de desarrollo, §1.3 <engineering-development-case-iterations-and-instructions>`); la aplicación del resto de *UML en 24 horas* por hora está en la :ref:`integración de marcos, §17.3 <knowledge-base-methodology-framework-integration-uml-by-hour>`.

.. _knowledge-base-methodology-grapple-3-las-quince-actividades-de-la-instruccion-frente-a-ehangor:

3. Las quince actividades de la instrucción frente a ehangor
------------------------------------------------------------

La instrucción (§19) lista quince actividades que recorren los cinco segmentos. Su estado en ehangor:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Actividad
     - Segmento
     - Artefacto de ehangor
     - Estado
   * - \1. Comprensión inicial del negocio
     - Necesidades
     - :doc:`Visión </product/vision>`, :doc:`modelo de negocio </business/business-model-and-case>`
     - Existente
   * - \2. Procesos y responsabilidades
     - Necesidades
     - :doc:`Modelo de procesos </analysis/processes>`
     - Elaborado en esta instrucción, a partir de los casos de uso y del análisis
   * - \3. Análisis de dominio
     - Necesidades
     - :doc:`Modelo conceptual </analysis/domain-model>`
     - Elaborado en esta instrucción, a partir del vocabulario y de las entidades
   * - \4. Conceptos y relaciones
     - Necesidades
     - Idem; diagrama de clases de las entidades en el :ref:`diseño, Parte 1, §4 <architecture-01-architecture-4-entidades-y-contratos>`
     - Existente en el diseño; conceptual nuevo
   * - \5. Diccionario del modelo
     - Necesidades
     - :ref:`Diccionario del dominio <analysis-domain-dictionary>` (significado de los términos, desde la 1.4.0); el :doc:`vocabulario de diseño </architecture/design-vocabulary>` conserva los identificadores y los términos de la realización y no lo sustituye (1.4.3, §140)
     - Existente. Hasta la 1.4.3 esta fila declaraba el vocabulario «diccionario canónico»
   * - \6. Necesidades del sistema
     - Necesidades
     - :doc:`Análisis de requisitos </requirements/requirements-analysis>`, §1 y §4
     - Existente
   * - \7. Agrupación funcional
     - Necesidades
     - :doc:`Modelo de capacidades </analysis/capabilities>`
     - Elaborado en esta instrucción, a partir de la visión
   * - \8. Actores
     - Análisis
     - :doc:`Modelo de actores </analysis/actors>`
     - Consolidado en esta instrucción
   * - \9. Casos de uso
     - Análisis
     - :doc:`Modelo de casos de uso </requirements/use-case-model>` y especificaciones
     - Existente
   * - \10. Interacciones
     - Análisis
     - Secuencias del :doc:`diseño, Parte 2, §1 </architecture/current-flows-persistence-and-operations>`; :doc:`modelos de comportamiento </analysis/behavior-models>`
     - Existente para 5 flujos; brechas registradas
   * - \11. Cambios de estado
     - Análisis
     - Ciclo de vida del job (:ref:`diseño, Parte 1, §6 <architecture-01-architecture-6-ciclo-de-vida-de-un-job>`) y su ampliación (:ref:`análisis, §13.13 <requirements-requirements-analysis-1313-ciclo-de-vida-estados-elegibilidad-y-condiciones>`)
     - Existente; brechas registradas
   * - \12. Restricciones
     - Análisis
     - :doc:`Reglas de negocio </requirements/business-rules>` y su :doc:`clasificación </requirements/requirements-classification>`; SUP
     - Existente; clasificación nueva
   * - \13. Diseño guiado por requisitos
     - Diseño
     - :doc:`Diseño, Parte 3 </architecture/target-architecture-and-evolution>` (realización de los UC)
     - Existente; diseño objetivo pendiente de E3
   * - \14. Verificación
     - Desarrollo
     - Pruebas automáticas, :doc:`equivalencia de pruebas </project-management/succession/test-equivalence>`
     - Existente
   * - \15. Distribución y recuperación
     - Distribución
     - UC-01, UC-23, :doc:`campaña de Windows </project-management/windows-validation-campaign>`
     - UC-01 implementado; UC-23 aceptado sin implementar; campaña no iniciada

4. Uso en ehangor
-----------------

- Los segmentos guían qué modelo falta, no el orden de las carpetas. Las brechas están en el :ref:`inventario de modelos <analysis-index-2-matriz-de-brechas>`.
- El libro sitúa el modelo de datos y el despliegue también en el análisis; en ehangor el modelo de datos implementado está en el :doc:`diseño, Parte 2, §2 </architecture/current-flows-persistence-and-operations>` y el despliegue de los sistemas cooperantes en el :doc:`contexto </analysis/system-context>`.
