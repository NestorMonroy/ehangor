.. _architecture-index:

============
Arquitectura
============

El diseño implementado (vocabulario de diseño, arquitectura vigente y flujos, persistencia y operación vigentes) y la arquitectura objetivo se mantienen separados: la arquitectura objetivo distingue lo realizado de lo propuesto. Las decisiones se registran en ADR; la :doc:`clasificación de la arquitectura </architecture/architecture-classification>` da el estado de cada elemento y la perspectiva (AS-IS, referencia, candidata, objetivo aprobado, transición) a la que pertenece.

**Designaciones anteriores.** Hasta la instrucción 1.4.3 los cuatro documentos de diseño se titulaban «Diseño — Parte N». El ordinal solo fijaba el orden de lectura, que da el ``toctree``; los títulos expresan ahora su responsabilidad. Las citas «Parte N, §M» que conservan otros documentos, los ADR y las anotaciones de las fuentes PlantUML siguen siendo válidas: la numeración de las secciones no cambió y las etiquetas ``architecture-0N-…`` se conservan.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Designación anterior
     - Documento
     - Etiqueta conservada
   * - Parte 0
     - :doc:`design-vocabulary`
     - ``architecture-00-vocabulary``
   * - Parte 1
     - :doc:`current-architecture`
     - ``architecture-01-architecture``
   * - Parte 2
     - :doc:`current-flows-persistence-and-operations`
     - ``architecture-02-flows-persistence-and-operations``
   * - Parte 3
     - :doc:`target-architecture-and-evolution`
     - ``architecture-03-target-architecture-and-evolution``

.. toctree::
   :maxdepth: 1

   design-vocabulary
   current-architecture
   current-flows-persistence-and-operations
   target-architecture-and-evolution
   architecture-classification
   decisions/index
