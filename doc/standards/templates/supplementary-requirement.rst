.. _standards-templates-supplementary-requirement:

==================================
Plantilla: requisito suplementario
==================================

:Responsabilidad: estructura de un requisito suplementario (SUP) y de su clasificación, incluida la de requisito no funcional.
:Estado: elaborada en la instrucción ehangor 1.2.0 (§74) el 2026-11-27; no aprobada. Verificada por medición documentada (§5); el resultado es **no conforme en parte**.
:Contrato: :ref:`requisito suplementario, §14.6 <knowledge-base-methodology-work-product-model-146-requisito-suplementario>`, y :ref:`requisito no funcional, §14.7 <knowledge-base-methodology-work-product-model-147-requisito-no-funcional>`, del modelo de productos de trabajo. El RNF no tiene plantilla propia: es una clase de SUP y se registra en el campo de clasificación, sin perder su diferencia (solo atributos de calidad).

1. Campos obligatorios
----------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Obligatorio
     - Regla
     - Campo del contrato
   * - ID
     - Sí
     - ``SUP-<categoría><nn>`` con una categoría FURPS+ existente (F, U, R, P, S, M, SEC, O, V, I, D, C, L)
     - 8
   * - Estado
     - Sí
     - Uno de este vocabulario, en negrita al empezar el texto: **Vigente** (puede omitirse, como hoy), **Aceptado, sin implementar**, **Aceptado, parcial**, **Aceptado; divergente** (con el riesgo), **Pendiente de medición** (con la decisión), **Propuesto, pendiente de aprobación**. La instrucción que lo aceptó va en la versión del catálogo, no en la marca
     - 9
   * - Requisito
     - Sí
     - Una condición transversal; si es un valor externo cambiante, la obligación separada del valor
     - 1 y 13
   * - Criterio
     - Sí
     - «Criterio: <comprobación>» verificable; si solo se puede comprobar en una plataforma, se dice
     - 14 y 16
   * - Origen
     - Sí
     - ADR, decisión, regla o evidencia de donde sale
     - 11
   * - Fuente y fecha
     - Si el valor es externo y cambiante
     - Fuente oficial y fecha de comprobación (H-16)
     - 13
   * - Clasificación
     - Sí
     - En la :ref:`clasificación, §3 <requirements-requirements-classification-3-requisitos-suplementarios>`: RNF (atributo de calidad), restricción o función transversal
     - 4 y §14.7

2. Estructura
-------------

.. code-block:: text

   Especificación, sección de su categoría (tabla de tres columnas):
   | SUP-<c><nn> | **<estado del vocabulario>:** <requisito>. Criterio: <comprobación> | <origen: ADR-<nnnn>, D-<n>, BR-<nn> o evidencia> |

   Clasificación:
   | SUP-<c><nn> | <RNF: atributo | restricción | función transversal> | <observación> |

3. Ejemplo real
---------------

SUP-R06 en la :doc:`especificación </requirements/supplementary-specification>`: «**Aceptado, sin implementar:** un corte de conectividad no marca ningún job ``FAILED`` ni gasta intentos. Criterio: UC-11, criterio 1», con origen UC-11 A2 y ADR-0031. Sigue la plantilla: estado del vocabulario, requisito, criterio y origen.

4. Lo que esta plantilla no garantiza
-------------------------------------

Que el requisito sea una cualidad del producto y no una práctica del proyecto: SUP-V02 sigue la estructura y es una práctica del proceso de validación (:ref:`cualificación, §20 del modelo <knowledge-base-methodology-work-product-model-20-cualificacion-con-ejemplos-reales>`).

5. Verificación
---------------

**Automática** (``check_requirements_model.py``): cada ``SUP-…`` definido una sola vez y cada citado existente. No comprueba la marca de estado ni el criterio.

**Medición documentada** (2026-11-27), desde la raíz del repositorio, sobre ``docs/source`` en Markdown (antes del traslado y la conversión de la 1.3.0):

.. code-block:: text

   grep -c '^| SUP-' docs/source/requirements/supplementary-specification.md
   awk '/^\| SUP-/{n=gsub(/\|/,"|"); print n-1}' docs/source/requirements/supplementary-specification.md | sort | uniq -c
   grep -o '^| SUP-[A-Z]*[0-9]* | \*\*[^*]*\*\*' docs/source/requirements/supplementary-specification.md | sed 's/^| SUP-[A-Z]*[0-9]* | //' | sort | uniq -c

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Resultado
     - Conformidad
   * - Filas
     - 76
     - —
   * - Celdas por fila
     - 71 con tres; 5 con dos (SUP-U01 a SUP-U05, en una tabla sin columna de origen)
     - **No conforme** en 5
   * - Fila con más celdas que su tabla
     - SUP-U06 tiene tres celdas bajo una cabecera de dos
     - **No conforme** en 1
   * - Marca de estado
     - 30 sin marca; 46 con 13 grafías que corresponden a 11 valores, varios fuera del vocabulario (por ejemplo, «Aceptado (2.6.0), sin implementar», «Aceptado; recodificar a H.264 o HEVC condicionado…»)
     - **No conforme**: el vocabulario no está cerrado
   * - Criterio explícito
     - No medido por fila: muchos SUP vigentes no tienen la palabra «Criterio» y su criterio es el propio texto
     - Pendiente de revisión

**Verificación de la 1.2.1** (2026-11-28). Mediciones repetidas: 76 filas; 71 con tres celdas y 5 con dos; SUP-U06 con una de más; 30 sin marca y 46 con marca. Casos por clase:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase de caso
     - Caso
     - Resultado
     - Cómo se decide
   * - Conforme
     - SUP-R06
     - Conforme
     - Revisión
   * - Contraejemplo
     - SUP-V02: práctica del proceso de validación
     - Conforme en estructura, incorrecto en contenido (§4)
     - Revisión
   * - Campo ausente
     - SUP-U01 a SUP-U05 sin origen
     - **No conforme** en 5
     - Medición de celdas
   * - Estado incorrecto
     - «Aceptado (2.6.0), sin implementar»
     - **No conforme**: la instrucción va en la versión del catálogo, no en la marca
     - Medición de marcas (**control propuesto**, :ref:`modelo, §25 <knowledge-base-methodology-work-product-model-25-vocabularios-de-estado-121>`)
   * - Relación inválida
     - Un SUP cuyo origen cita un ADR inexistente
     - Rechazado
     - Automático (existencia)
   * - Identificador incorrecto
     - Un ``SUP-…`` definido dos veces
     - Rechazado
     - Automático: ``test_a_supplementary_requirement_defined_twice_fails``
   * - Condición incompleta
     - SUP-C13: valor externo cambiante sin fecha de comprobación
     - **No conforme** (campo «Fuente y fecha»; H-16)
     - Revisión
