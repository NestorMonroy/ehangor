.. _standards-templates-business-rule:

===========================
Plantilla: regla de negocio
===========================

:Responsabilidad: estructura de una regla de negocio nueva o modificada y de sus parámetros, repartida entre los tres lugares que la contienen.
:Estado: elaborada en la instrucción ehangor 1.2.0 (§74) el 2026-11-27; no aprobada. Verificada por medición documentada (§5) y, en parte, por ``check_requirements_model.py``.
:Contrato: :ref:`regla de negocio, §14.1 <knowledge-base-methodology-work-product-model-141-regla-de-negocio>`, y :ref:`parámetro de regla, §14.2 <knowledge-base-methodology-work-product-model-142-parametro-de-regla>`, del modelo de productos de trabajo. Fundamento: :doc:`reglas de negocio </knowledge-base/foundations/business-rules>` (BABOK 10.9).

1. Campos obligatorios
----------------------

Una regla vive en tres lugares, cada uno con su responsabilidad; la plantilla los mantiene separados y no copia nada de uno a otro.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Lugar
     - Campo
     - Obligatorio
     - Regla
     - Campo del contrato
   * - :doc:`Catálogo </requirements/business-rules>`, sección según su estado
     - Id
     - Sí
     - ``BR-<nn>``; un cambio de significado se declara (§3)
     - 8
   * - Ídem
     - Tipo
     - Sí
     - ``D`` (definicional) o ``C`` (de conducta), coherente con su forma
     - 1 y 14
   * - Ídem
     - Regla
     - Sí
     - Una directiva, declarativa, sin valores numéricos ni mecanismos de implementación; los términos, del vocabulario
     - 1, 13 y 14
   * - Ídem
     - Usada en
     - Sí
     - UC y flujos que la aplican (``CONSTRAINS``, ``GENERATES``)
     - 12
   * - Ídem, solo en «Reglas aprobadas sin implementar»
     - Estado
     - Sí en esa sección
     - Decisión de la que sale (``D-<n>``) y lo que falta cualificar
     - 9 y 11
   * - :ref:`Clasificación <requirements-requirements-classification-2-reglas-de-negocio>`
     - Tipo BABOK, modalidad, observación
     - Sí
     - Restricción, inferencia, desencadenador, hecho o cálculo; modalidad alética o deóntica; «compuesta» si lo es
     - 14
   * - :ref:`Parámetros <requirements-business-rules-3-parametros>`
     - Clave, regla, valor propuesto, evidencia, estado
     - Si la regla usa un valor
     - Valor sin evidencia: «Pendiente»; una referencia externa no es un valor aprobado
     - §14.2, campos 8, 9 y 16

La sección del catálogo es el estado: «Reglas vigentes» (implementada y probada en ``main``), «Reglas aprobadas sin implementar», «Reglas propuestas», «Reglas retiradas» (con motivo).

2. Estructura
-------------

.. code-block:: text

   Catálogo, sección «Reglas aprobadas sin implementar»:
   | BR-<nn> | <D | C> | <directiva declarativa, sin valores> | <UC-<nn> A<n>, …> | Aprobada (<decisión D-<n>, fecha>); <lo que falta cualificar> |

   Clasificación:
   | BR-<nn> | <D | C> | <restricción | inferencia | desencadenador | hecho | cálculo> | <alética | deóntica: obligación | deóntica: prohibición> | <resumen> | <compuesta: … | —> |

   Parámetros (si los usa):
   | `<clave_de_configuración>` | BR-<nn> | <valor | Pendiente> | <evidencia con fuente> | <Propuesta | Pendiente | Pendiente de medición (D-<n>)> |

3. Ejemplo real
---------------

BR-15 en el :doc:`catálogo </requirements/business-rules>`: tipo C, una directiva («solo un reintento pedido por el User incrementa ``attempt_count``») con sus exclusiones, usada en UC-06, UC-07, UC-11 y UC-17. Parámetro real: ``retries`` y ``fragment_retries`` → BR-07, valor 10 y 10, con la fuente del valor por defecto de yt-dlp y estado «Propuesta».

**Cambio de significado.** Si el significado cambia, la propuesta del modelo (C7) es un identificador nuevo que declare a cuál sustituye; la práctica vigente conserva el identificador y lleva la versión anterior a «Reglas retiradas» (BR-07 versión 1.0). Hasta que el Responsable decida, se sigue la práctica vigente y el cambio se declara en la fila retirada.

4. Lo que esta plantilla no garantiza
-------------------------------------

Que la regla exista sin el sistema y no lleve solución: BR-25 sigue la plantilla y describe un procedimiento de implementación (:ref:`cualificación, §20 del modelo <knowledge-base-methodology-work-product-model-20-cualificacion-con-ejemplos-reales>`).

5. Verificación
---------------

**Automática** (``check_requirements_model.py``): cada ``BR-NN`` definido una sola vez fuera de «Reglas retiradas» y cada ``BR-NN`` citado existente. No comprueba el tipo, la clasificación ni la ausencia de valores.

**Medición documentada** (2026-11-27), desde la raíz del repositorio, sobre ``docs/source`` en Markdown (antes del traslado y la conversión de la 1.3.0):

.. code-block:: text

   grep -n '^| Id\|^| Clave' docs/source/requirements/business-rules.md
   awk '/^## /{s=$0} /^\| BR-[0-9][0-9] /{n=gsub(/\|/,"|"); print s" cols="n-1}' docs/source/requirements/business-rules.md | sort | uniq -c

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Resultado
     - Conformidad
   * - Reglas vigentes
     - 10 filas de 4 columnas (Id, Tipo, Regla, Usada en)
     - Conforme
   * - Reglas aprobadas sin implementar
     - 45 filas de 5 columnas (con Estado); valores de Estado: «Aprobada» 43, «Aprobada en su orientación» 1, un texto libre 1
     - Conforme en estructura; **vocabulario no cerrado** en 1 fila
   * - Reglas retiradas
     - 2 filas de 2 columnas (Id, Motivo) que agrupan 3 versiones con identificadores reutilizados
     - Conforme con la práctica; ambiguo frente a la identidad persistente (C7)
   * - Clasificación
     - Una fila por regla vigente (55)
     - Conforme

**Verificación de la 1.2.1** (2026-11-28). Medición repetida: 10, 45 y 2 filas con 4, 5 y 2 columnas, como en la tabla anterior. Casos por clase:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase de caso
     - Caso
     - Resultado
     - Cómo se decide
   * - Conforme
     - BR-15
     - Conforme
     - Revisión y verificador
   * - Contraejemplo
     - BR-25: procedimiento de implementación dentro de una regla
     - Conforme en estructura, incorrecto en contenido (§4)
     - Revisión
   * - Campo ausente
     - Fila de «Reglas aprobadas sin implementar» sin «Estado»
     - Rechazada (obligatorio en esa sección); ninguna fila real
     - Medición de columnas
   * - Estado incorrecto
     - BR-55 «Aprobada en su orientación» y la fila «PO Tokens: decisión del Responsable» del §2
     - La primera es una calificación de «Aprobada»; la segunda **no conforme**: no empieza por un estado
     - Revisión (**control propuesto** en el :ref:`modelo, §25 <knowledge-base-methodology-work-product-model-25-vocabularios-de-estado-121>`)
   * - Relación inválida
     - Parámetro cuya «Regla» no existe
     - Rechazado: existencia del citado. Corrección de la 1.2.1: la columna admite también un SUP o una decisión (:ref:`contrato, §14.2 <knowledge-base-methodology-work-product-model-142-parametro-de-regla>`)
     - Automático (existencia)
   * - Identificador incorrecto
     - Un ``BR-NN`` definido dos veces fuera de «Reglas retiradas»
     - Rechazado
     - Automático: ``test_a_business_rule_defined_twice_fails``; la versión retirada no cuenta (``test_a_retired_version_of_a_rule_is_not_a_duplicate``)
   * - Condición incompleta
     - «1 GiB» dentro de la antigua BR-08 versión 2.0
     - Rechazada: valor dentro de la regla (va a un parámetro)
     - Revisión

El tratamiento del cambio de significado (§3) depende de la decisión del :ref:`modelo, §27.2 <knowledge-base-methodology-work-product-model-272-identidad-de-una-regla-de-negocio-cuando-cambia-su-significado>`.
