.. _knowledge-base-foundations-process-and-value:

=========================================
Proceso, procedimiento y entrega de valor
=========================================

:Responsabilidad: distinguir proceso de procedimiento y ubicar los objetivos de negocio respecto de la entrega de valor.
:Estado: vigente desde la instrucción ehangor 1.0.0.
:Procedencia: FND_09 y FND_10 de ``kaupamex-docs``, adaptados. La referencia atribuye la distinción proceso/procedimiento a ISO 9000 y a la 6.ª edición de PMBOK, y declara que PMBOK 7 no la define; esa atribución es de la referencia y no se verificó contra las normas en esta instrucción.

.. _knowledge-base-foundations-process-and-value-1-proceso-y-procedimiento:

1. Proceso y procedimiento
--------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Eje
     - Proceso
     - Procedimiento
   * - Pregunta
     - ¿Qué transforma entradas en un resultado con valor?
     - ¿Cómo se ejecuta, paso a paso?
   * - Salida
     - Un resultado con valor
     - La ejecución consistente del proceso
   * - Dueño
     - Responde por el resultado
     - Mantiene los pasos
   * - Estabilidad
     - Estable
     - Puede haber varios para un proceso y cambian más
   * - Medición
     - Por su resultado
     - Por su cumplimiento

Un procedimiento siempre sirve a un proceso; documentar pasos sin nombrar el proceso al que sirven (su propósito y su dueño) produce un procedimiento huérfano.

**En ehangor:**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Procedimiento (cómo)
     - Proceso al que sirve (qué)
     - Dueño
   * - :doc:`Caso de desarrollo, §Commit y publicación </engineering/development-case>`
     - Integrar un cambio verificado en ``main``
     - Arquitecto
   * - :doc:`Actualización de yt-dlp </engineering/yt-dlp-update-procedure>`
     - Mantener el producto compatible con los sitios
     - Arquitecto (mantenedor)
   * - :doc:`Campaña de validación en Windows </project-management/windows-validation-campaign>`
     - Aceptar el alcance implementado en la plataforma objetivo
     - Evaluador
   * - ``scripts/acquire_ffmpeg.py`` (:doc:`ADR-0038 </architecture/decisions/adr-0038-ffmpeg-outside-the-repository>`)
     - Preparar un entorno reproducible
     - Arquitecto

Los **procesos de negocio que el producto soporta** (obtener contenidos, administrar la cola, recuperar el trabajo, mantener el entorno) se modelan en el :doc:`modelo de procesos </analysis/processes>`; los casos de uso son la parte de esos procesos que el sistema automatiza.

.. _knowledge-base-foundations-process-and-value-2-objetivos-y-entrega-de-valor:

2. Objetivos y entrega de valor
-------------------------------

La cadena de entrega de valor que la referencia toma de PMBOK es: estrategia → caso de negocio → proyecto o programa → entregables → resultados → beneficios → valor. El **caso de negocio** justifica el trabajo; los **beneficios** se miden después para saber si el caso se cumplió. Verificación primaria (1.4.0): PMBOK 8, estándar, §2.1, afirma que los entregables se usan para producir resultados y que los resultados generan beneficios; el valor de negocio es un beneficio neto cuantificable. En ehangor, «resultado» designa también el archivo que produce un job (BR-29); para el *outcome* se usa «resultado esperado» (:doc:`análisis estratégico </business/strategy-analysis>`, §2).

En ehangor:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Eslabón
     - Dónde vive
   * - Estrategia y modelo de negocio
     - :doc:`Modelo de negocio y caso de negocio </business/business-model-and-case>`
   * - Objetivos de negocio
     - :doc:`Objetivos de negocio </business/business-objectives>` (candidatos)
   * - Caso de negocio
     - :ref:`Modelo de negocio, §8 <business-business-model-and-case-8-caso-de-negocio>`
   * - Vehículos de ejecución
     - :doc:`Hoja de ruta </product/product-roadmap>` (horizontes H1 a H9) e iteraciones (:doc:`plan de E3 </project-management/iteration-plan-e3>`)
   * - Entregables y resultados
     - Casos de uso implementados, con su evidencia

**Regla de ubicación:** si un documento se volvería obsoleto al cerrar una iteración, pertenece a gestión del proyecto; si sobrevive a ella, pertenece a negocio o a producto.

La referencia registró que, en su extracción de texto, ni PMBOK 7 ni su material de BPM mencionan OKR, y que contar términos sobre el binario de un PDF da cifras falsas. En la copia de PMBOK 8 entregada a ehangor, el texto extraído menciona los OKR una vez, entre los parámetros para comprobar que un proyecto contribuye a los objetivos de negocio (junto con ROI, VAN, TIR y KPI). ehangor no adopta OKR como metodología; si un objetivo se redacta como enunciado con medida, es solo un formato.
