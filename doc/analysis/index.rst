.. _analysis-index:

========
Análisis
========

:Responsabilidad: los modelos de análisis de ehangor: qué existe, dónde está su autoridad, qué se completó en la instrucción ehangor 1.0.0 y qué falta.
:Estado: inventario verificado el 2026-11-27 contra los documentos del predecesor (``d40f2d1``) y los de esta línea base. **Actualizado en la 1.4.0** (§75 a §98) para el modelo conceptual, el diccionario del dominio y los modelos de comportamiento: filas del inventario y brechas G-01 a G-03, G-06 y G-09 a G-12.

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
     - Reconstruido en la 1.4.0 y reconciliado en la 1.4.1: 28 conceptos con contrato (20 cualificados, 8 candidatos), 3 pendientes, 39 relaciones, 16 invariantes, 4 vistas en PlantUML, preguntas Q1 a Q17
   * - Diccionario del dominio
     - Sí, mezclado: :doc:`vocabulario </architecture/design-vocabulary>`, 144 términos (dominio, técnicos, metodológicos e identificadores)
     - :doc:`Diccionario del dominio </analysis/domain-dictionary>` (significado); el vocabulario conserva los identificadores
     - Nuevo en la 1.4.0: 63 entradas, separación de los 144 términos, divergencias DV-01 a DV-15
   * - Modelos de estados
     - Sí: ciclo de vida del job (:ref:`Parte 1, §6 <architecture-01-architecture-6-ciclo-de-vida-de-un-job>`) y su ampliación (:ref:`análisis, §13.13 <requirements-requirements-analysis-1313-ciclo-de-vida-estados-elegibilidad-y-condiciones>`)
     - :doc:`Modelos de comportamiento </analysis/behavior-models>`
     - Ampliado en la 1.4.0: dimensiones de estado; job (16 transiciones, divergencias B-01 a B-05), resultado, pausa de la cola y acceso comercial
   * - Sucesos del dominio
     - No
     - :ref:`Modelos de comportamiento, §2.1 <analysis-behavior-models-2-modelos-de-interaccion>`
     - Nuevo en la 1.4.0: siete clases de sucesos
   * - Modelos de interacción
     - Sí: 5 diagramas de secuencia (:doc:`Parte 2, §1 </architecture/current-flows-persistence-and-operations>`)
     - :doc:`Modelos de comportamiento </analysis/behavior-models>`
     - Existente; 3 interacciones de análisis nuevas en la 1.4.0; brecha G-04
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
     - **Redefinida en la 1.4.0:** la cola solo tiene la pausa como estado (modelada, §1.5); esperar a un sitio o a la red y estar fuera de la ventana son elegibilidad de cada job. Queda para E3 la admisión (U7) y la programación (U10)
   * - G-02
     - Estados
     - Sin modelo de estados del **resultado** (pendiente, publicado, verificado, eliminado, movido) aunque BR-29 a BR-31, BR-38 y BR-52 lo usan
     - Idem
     - La propiedad y la verificación de un resultado no tienen un ciclo explícito
     - **Parcial en la 1.4.0:** ciclo de BR-29 modelado (§1.4); quedan la condición de «no verificable» y la reconciliación con el análisis §13.13 (DV-06). Para E3 (U3 identidades y outputs; U5 evidencia y administración de outputs)
   * - G-03
     - Estados
     - Sin estados del **acceso comercial** (periodo inicial, vencido, adquirido)
     - BR-54, D-25 a D-27
     - Depende de decisiones pendientes
     - **Parcial en la 1.4.0:** estados aprobados de Android e iOS modelados (§1.6); Windows, inicio del periodo y vencimiento de una adquisición, diferidos hasta D-25 a D-27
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
     - Completado: modelo conceptual sin atributos técnicos; en la 1.4.0, con contratos, cualificación y comparación con el código
   * - G-09
     - Dominio
     - Preguntas abiertas del modelo conceptual: pertenencia múltiple a colecciones, representaciones, anotación, UC-42, medio local, ejecución, procedencia, pertenencia del acceso comercial (Q1 a Q8)
     - :ref:`Modelo conceptual, §9 <analysis-domain-model-9-decisiones-pendientes>`
     - Colección, proyecto de procesamiento, ejecución y acceso comercial no pueden cerrar su identidad ni sus cardinalidades
     - Decisión del Responsable
   * - G-10
     - Diccionario
     - Términos del dominio sin identificador acordado (cola, procedencia del resultado, propiedad, modo de red, especificación de la obtención) y definiciones nuevas sin revisar
     - :ref:`Diccionario, §6 <analysis-domain-dictionary-6-coherencia-y-divergencias>` (DV-15)
     - El código futuro podría introducir nombres sin autoridad
     - Revisión del Responsable; identificadores al diseñar cada unidad
   * - G-11
     - Coherencia
     - Divergencias terminológicas y de ciclo de vida en autoridades ajenas (visión §12, análisis §13.13, BR-29, BR-46, UC-42, modelo de productos de trabajo §13.5)
     - :ref:`Diccionario, §6 <analysis-domain-dictionary-6-coherencia-y-divergencias>`; :ref:`comportamiento, §1.3 <analysis-behavior-models-13-ciclo-de-vida-del-job>`
     - Requisitos y modelos dicen cosas distintas sobre lo mismo
     - Propuestas para cada autoridad; no se corrigen en silencio
   * - G-12
     - Validación
     - El modelo conceptual se apoya en decisiones del Responsable y en referencias; ninguna necesidad de organización está validada con usuarios (NEED-04 a NEED-06 están declaradas por el Responsable y sin validar con usuarios)
     - :ref:`Modelo conceptual, §2.3 <analysis-domain-model-23-organizacion-del-contenido-y-del-trabajo>`
     - Una organización equivocada si las hipótesis no se confirman
     - Validación pendiente (interesados y necesidades, §7)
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
     - Dan los términos de BR, UC y FR; las reglas de tipo hecho estructuran el modelo conceptual. El diccionario fija el significado y el vocabulario de diseño, el identificador; las divergencias con los requisitos se registran sin cambiarlos
   * - Estados
     - Las transiciones del job son la base de BR-14, BR-15, BR-19 y de los flujos de UC-03 a UC-07; las del resultado, de BR-29, BR-30 y UC-25; la pausa de la cola, de BR-10, BR-42 y UC-14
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
