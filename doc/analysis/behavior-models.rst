.. _analysis-behavior-models:

=========================
Modelos de comportamiento
=========================

:Responsabilidad: inventario de los modelos de estados e interacción de ehangor, con su autoridad y sus brechas.
:Estado: inventario de la instrucción ehangor 1.0.0 (§44 y §45). Los diagramas existentes no se copian aquí: se enlazan.

.. _analysis-behavior-models-1-modelos-de-estados:

1. Modelos de estados
---------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Modelo
     - Autoridad
     - Estados
     - Implementación
     - Brechas
   * - Ciclo de vida del job
     - :ref:`Diseño, Parte 1, §6 <architecture-01-architecture-6-ciclo-de-vida-de-un-job>` (diagrama de estados)
     - ``PENDING``, ``RUNNING``, ``CANCELLATION_REQUESTED``, ``COMPLETED``, ``FAILED``, ``CANCELLED``, ``SKIPPED`` (``ehangor/jobs/job_status.py``), con las transiciones permitidas en ``job_lifecycle.py``
     - Implementado y probado
     - —
   * - Ciclo de vida ampliado (elegibilidad, aplazamiento, condiciones)
     - :ref:`Análisis, §13.13 <requirements-requirements-analysis-1313-ciclo-de-vida-estados-elegibilidad-y-condiciones>`
     - Añade aplazado, pausado y no elegible como condiciones sobre ``PENDING``
     - Aceptado sin implementar
     - Su relación con el modelo implementado se decidirá en U7
   * - Cola
     - —
     - En ejecución, en pausa, esperando un sitio o la red, fuera de la ventana
     - Sin implementar
     - **G-01:** sin modelo; las reglas BR-10, BR-37, BR-41 y BR-42 lo describen en texto
   * - Resultado
     - —
     - Pendiente, publicado, verificado, movido, eliminado
     - Parcial
     - **G-02:** sin modelo; BR-29 a BR-31, BR-38 y BR-52 lo usan
   * - Acceso comercial
     - —
     - Periodo inicial, vencido, adquirido
     - Sin implementar
     - **G-03:** depende de D-25 a D-27

.. _analysis-behavior-models-2-modelos-de-interaccion:

2. Modelos de interacción
-------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Flujo
     - Autoridad
     - Participantes
     - Estado
   * - Encolar
     - :ref:`Diseño, Parte 2, §1.1 <architecture-02-flows-persistence-and-operations-11-encolar>`
     - User, línea de comandos, job store
     - Implementado
   * - Expansión
     - :ref:`§1.2 <architecture-02-flows-persistence-and-operations-12-expansion>`
     - ``run``, pool, worker, yt-dlp, job store
     - Implementado
   * - Descarga
     - :ref:`§1.3 <architecture-02-flows-persistence-and-operations-13-descarga>`
     - ``run``, pool, worker, yt-dlp, ffmpeg
     - Implementado
   * - Cancelación
     - :ref:`§1.4 <architecture-02-flows-persistence-and-operations-14-cancelacion>`
     - User, inbox de solicitudes, ``run``, terminador del árbol
     - Implementado
   * - Recuperación y reanudación
     - :ref:`§1.5 <architecture-02-flows-persistence-and-operations-15-recuperacion-y-reanudacion>`
     - ``run``, job store, worker
     - Implementado
   * - Flujo vigente de la ejecución, reconstruido desde el código
     - :ref:`Diseño, Parte 3, §16.2 <architecture-03-target-architecture-and-evolution-162-flujo-vigente-reconstruido-desde-el-codigo>`
     - Coordinación, pool, workers
     - Implementado (reconstrucción)

**Brecha G-04:** no hay secuencias de reintentar (UC-07), consultar (UC-08, UC-09), purgar (UC-10), inspeccionar (UC-15), diagnosticar (UC-01, UC-16) ni pausar (UC-14). Los implementados se describen en su especificación y en sus pruebas; los demás se modelarán al diseñar su unidad de E3. No se dibujan ahora para no presentar como modelo algo que no se ha analizado.

.. _analysis-behavior-models-3-estados-e-interacciones-que-necesitan-analisis-adicional:

3. Estados e interacciones que necesitan análisis adicional
-----------------------------------------------------------

1. La cola como máquina de estados (G-01), antes de implementar la admisión (U7) y la programación (U10).
2. El ciclo de vida del resultado (G-02), antes de U3 y U5.
3. La interacción con el programa cliente y el canal de observación (SUP-I05), antes de U2 y U4.
4. Los estados del acceso comercial (G-03), cuando se resuelvan D-25 a D-27.
