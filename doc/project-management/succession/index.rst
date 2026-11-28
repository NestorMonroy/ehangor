.. _project-management-succession-index:

======================================
Sucesión desde queued-media-downloader
======================================

:Responsabilidad: registrar cómo ehangor sucede al producto ``queued-media-downloader``: procedencia, inventario, disposición de cada elemento, equivalencia y resultado de la transición.
:Estado: transición de la instrucción ehangor 1.0.0 (2026-11-26 y 2026-11-27); reconciliada en la 1.1.0 (2026-11-27). Desde la 1.2.1 contiene solo la transición: las ejecuciones posteriores se identifican en el :doc:`registro de ejecuciones </project-management/execution-register>`, y sus informes (1.1.0 y 1.2.0) se retiraron de aquí y se leen en Git con la orden que da ese registro (§5).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Documento
     - Responsabilidad
   * - :doc:`Línea base de procedencia </project-management/succession/provenance-baseline>`
     - Estado heredado verificado, exclusiones, licencias y diferencias funcionales
   * - :doc:`Inventario y matriz de disposición </project-management/succession/predecessor-inventory>`
     - Censo de los 359 archivos del predecesor y la disposición de cada uno (generado)
   * - :doc:`Equivalencia de pruebas </project-management/succession/test-equivalence>`
     - Correspondencia entre cada prueba de procedencia y su resultado en ehangor
   * - :doc:`Informe final </project-management/succession/final-report>`
     - Cierre de la transición (ejecución 1.0.0): informe cuantitativo y respuestas a las preguntas de la instrucción (§94 y §95). Registro histórico

El trabajo pendiente y la propuesta de la siguiente fase están en el :doc:`plan de continuidad </project-management/continuity-plan>`. El cumplimiento de las instrucciones, incluida la 1.0.0, está en la :doc:`matriz de cumplimiento </project-management/compliance-matrix>`, autoridad persistente desde la 1.1.1.

.. toctree::
   :maxdepth: 1

   provenance-baseline
   predecessor-inventory
   test-equivalence
   final-report
