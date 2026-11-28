.. _analysis-index:

========
Análisis
========

:Responsabilidad: los modelos de análisis de ehangor: qué existe, dónde está su autoridad, qué se completó en la instrucción ehangor 1.0.0 y qué falta.
:Estado: inventario verificado el 2026-11-27 contra los documentos del predecesor (``d40f2d1``) y los de esta línea base.

Los modelos de análisis describen el problema, no la solución. Donde un modelo ya existía en otro documento (por ejemplo, el ciclo de vida del job en el diseño), no se copia: este índice declara su autoridad y sus brechas. Los modelos nuevos se elaboraron solo con información de los documentos existentes; donde no la hay, la brecha queda registrada.

.. _analysis-index-1-inventario-de-modelos:

1. Inventario de modelos
------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Modelo
     - Existía antes de la transición
     - Autoridad
     - Estado en esta línea base
   * - Contexto del sistema
     - Parcial: diagrama del modelo de casos de uso, drivers del diseño
     - :doc:`Contexto del sistema </analysis/system-context>`
     - Consolidado
   * - Actores
     - Sí: :ref:`modelo de casos de uso, §1 <requirements-use-case-model-1-actores>` y :ref:`análisis, §4.1 <requirements-requirements-analysis-41-lista-de-actores-y-objetivos>`
     - :doc:`Modelo de actores </analysis/actors>`
     - Consolidado, con relación actor–objetivo–UC
   * - Procesos de negocio
     - Parcial: mapa de flujo de valor de la validación (:ref:`análisis, §2.2 <requirements-requirements-analysis-22-mapa-de-flujo-de-valor-de-la-sesion-de-validacion-1034>`)
     - :doc:`Modelo de procesos </analysis/processes>`
     - Nuevo
   * - Capacidades
     - Parcial: necesidades de la :ref:`visión, §4 <product-vision-4-capacidades-del-producto>` y capacidades de procesamiento del :ref:`diseño, Parte 3, §18.1 <architecture-03-target-architecture-and-evolution-181-capacidades>`
     - :doc:`Modelo de capacidades </analysis/capabilities>`
     - Consolidado
   * - Modelo conceptual del dominio
     - Parcial: entidades de diseño (:ref:`Parte 1, §4 <architecture-01-architecture-4-entidades-y-contratos>`) y modelo de datos (:ref:`Parte 2, §2.1 <architecture-02-flows-persistence-and-operations-21-modelo>`)
     - :doc:`Modelo conceptual </analysis/domain-model>`
     - Nuevo, conceptual
   * - Diccionario del modelo
     - Sí: :doc:`vocabulario </architecture/00-vocabulary>`, 144 términos
     - El vocabulario (diccionario canónico)
     - Existente; no se duplica
   * - Modelos de estados
     - Sí: ciclo de vida del job (:ref:`Parte 1, §6 <architecture-01-architecture-6-ciclo-de-vida-de-un-job>`) y su ampliación (:ref:`análisis, §13.13 <requirements-requirements-analysis-1313-ciclo-de-vida-estados-elegibilidad-y-condiciones>`)
     - :doc:`Modelos de comportamiento </analysis/behavior-models>`
     - Existente; brechas registradas
   * - Modelos de interacción
     - Sí: 5 diagramas de secuencia (:doc:`Parte 2, §1 </architecture/02-flows-persistence-and-operations>`)
     - :doc:`Modelos de comportamiento </analysis/behavior-models>`
     - Existente; brechas registradas
   * - Reglas y decisiones
     - Sí: :doc:`reglas </requirements/business-rules>`, :doc:`condiciones de fallo </requirements/failure-conditions>`, relación entre decisiones (:ref:`análisis, §13.10 <requirements-requirements-analysis-1310-relacion-entre-decisiones>`), espina de pescado (:ref:`§3.1 <requirements-requirements-analysis-31-espina-de-pescado>`)
     - Esos documentos y la :doc:`clasificación de reglas </requirements/requirements-classification>`
     - Existente; clasificación nueva

.. _analysis-index-2-matriz-de-brechas:

2. Matriz de brechas
--------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Modelo
     - Brecha
     - Evidencia
     - Consecuencia
     - Tratamiento
   * - G-01
     - Estados
     - Sin modelo de estados de la **cola** (en ejecución, en pausa, en espera de un sitio o de la red, fuera de la ventana) aunque BR-10, BR-37, BR-41 y BR-42 la describen
     - :ref:`Modelos de comportamiento, §1 <analysis-behavior-models-1-modelos-de-estados>`
     - Las transiciones de la cola solo existen como texto en reglas y UC
     - Pendiente para el diseño de E3 (U7 admisión y control de ejecución; U10 programación)
   * - G-02
     - Estados
     - Sin modelo de estados del **resultado** (pendiente, publicado, verificado, eliminado, movido) aunque BR-29 a BR-31, BR-38 y BR-52 lo usan
     - Idem
     - La propiedad y la verificación de un resultado no tienen un ciclo explícito
     - Pendiente para E3 (U3 identidades y outputs; U5 evidencia y administración de outputs)
   * - G-03
     - Estados
     - Sin estados del **acceso comercial** (periodo inicial, vencido, adquirido)
     - BR-54, D-25 a D-27
     - Depende de decisiones pendientes
     - Diferido hasta D-25 a D-27
   * - G-04
     - Interacción
     - Secuencias solo para encolar, expandir, descargar, cancelar y recuperar; faltan reintentar, consultar, purgar, inspeccionar, diagnosticar y pausar
     - :ref:`Modelos de comportamiento, §2 <analysis-behavior-models-2-modelos-de-interaccion>`
     - Los flujos sin secuencia se describen solo en su especificación
     - Elaborar al diseñar cada unidad de E3
   * - G-05
     - Procesos
     - Sin diagrama de actividades de los procesos de negocio antes de esta instrucción
     - :doc:`Modelo de procesos </analysis/processes>`
     - —
     - Completado en esta instrucción (texto y diagrama)
   * - G-06
     - Dominio
     - Las entidades del diseño mezclaban concepto e implementación
     - :doc:`Modelo conceptual </analysis/domain-model>`
     - —
     - Completado: modelo conceptual sin atributos técnicos
   * - G-07
     - Requisitos de negocio
     - No había BReq: la justificación estaba repartida entre visión, necesidad y caso de negocio
     - :doc:`Requisitos de negocio </requirements/business-requirements>`
     - —
     - Completado como candidatos
   * - G-08
     - FR
     - No había FR: las capacidades estaban implícitas en los pasos
     - :doc:`Requisitos funcionales </requirements/functional-requirements>`
     - —
     - Derivados a nivel de paso; atomización pendiente

3. Relación de los modelos con los requisitos
---------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Modelo
     - Relación con los requisitos
   * - Contexto y actores
     - Delimitan el sistema; cada actor inicia o participa en casos de uso
   * - Procesos
     - Cada actividad automatizada de un proceso es un caso de uso o un paso (los UC son la parte del proceso que el sistema realiza)
   * - Capacidades
     - Agrupan casos de uso y SUP por objetivo funcional; cada capacidad SATISFIES un requisito de negocio
   * - Dominio y diccionario
     - Dan los términos de BR, UC y FR; las reglas de tipo hecho estructuran el modelo conceptual
   * - Estados
     - Las transiciones del job son la base de BR-14, BR-15, BR-19 y de los flujos de UC-03 a UC-07
   * - Interacciones
     - Realizan los pasos de los flujos básicos (de ellos derivan los FR)

.. toctree::
   :maxdepth: 1

   system-context
   actors
   processes
   capabilities
   domain-model
   domain-dictionary
   behavior-models
