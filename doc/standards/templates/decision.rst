.. _standards-templates-decision:

===================
Plantilla: decisión
===================

:Responsabilidad: estructura de una decisión de análisis (``D-n``): su definición en el análisis de requisitos y su fila en el registro de decisiones.
:Estado: elaborada en la instrucción ehangor 1.2.0 (§74) el 2026-11-27; no aprobada. Verificada en parte por ``check_requirements_model.py`` y por medición documentada (§5).
:Contrato: :ref:`decisión de análisis, §15.1 del modelo de productos de trabajo <knowledge-base-methodology-work-product-model-151-decision-de-analisis>`.
:Fuera de alcance: las decisiones de arquitectura (ADR) no usan esta plantilla: su formato lo fija el :doc:`registro de ADR </architecture/decisions/index>` («contexto, opciones consideradas, decisión y consecuencias»), y una segunda plantilla de ADR repetiría el defecto F-22 de la referencia (:ref:`contrato, §15.2 <knowledge-base-methodology-work-product-model-152-decision-de-arquitectura>`).

1. Campos obligatorios
----------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Lugar
     - Campo
     - Obligatorio
     - Regla
     - Campo del contrato
   * - :ref:`Análisis de requisitos <requirements-requirements-analysis-9-decisiones>`
     - Encabezado ``### D-<n>. <tema>``
     - Sí
     - Identificador asignado sin ceros a la izquierda; el verificador lo reconoce como definición
     - 8
   * - Ídem
     - Necesidad
     - Sí
     - La cuestión que admite varias respuestas, sin solución
     - 6
   * - Ídem
     - Resolución funcional
     - Sí, o «pendiente»
     - Qué debe hacer el producto; no elige tecnología
     - 1 y 13
   * - Ídem
     - Alternativas
     - Sí
     - Cada una con el motivo de su descarte o recomendación
     - 14
   * - Ídem
     - Evidencia
     - Sí
     - Experimento, inspección o referencia, con su fuente
     - 16
   * - Ídem
     - Estado técnico
     - Si hay cualificación técnica
     - Del vocabulario del análisis, §9: cualificada, recomendada con evidencia, condicionada, pendiente de medición, pendiente de Windows, pendiente por evidencia insuficiente, pendiente de decisión excepcional
     - 9
   * - Ídem
     - Flujos, reglas, requisitos y riesgos afectados
     - Sí
     - Por identificador
     - 7 y 12
   * - Ídem
     - Impacto, compatibilidad, criterios de aceptación, limitación
     - Sí
     - Lista del §9.2 del análisis
     - 14
   * - Ídem
     - Responsabilidad
     - Sí
     - Quién decide (Requisitos, Arquitectura, Gestión del producto…)
     - 3
   * - :ref:`Registro de decisiones <project-management-governance-8-registro-de-decisiones>`
     - Fila ``D-<n>``
     - Sí
     - Decisión resumida, responsabilidad y estado ``Aprobada``, ``Pendiente`` o ``Sustituida``; el mismo estado que la definición, con la misma palabra
     - 9 y 15

2. Estructura
-------------

.. code-block:: text

   Análisis de requisitos:
   ### D-<n>. <Tema>

   - **Necesidad:** <cuestión>
   - **Resolución funcional:** <qué debe hacer el producto | pendiente>
   - **Alternativas:**
     - (a) <alternativa>: <descartada | recomendada>, porque <motivo>;
   - **Evidencia:** <experimento, inspección o referencia>
   - **Estado técnico:** <valor del vocabulario>
   - **Flujos, reglas, requisitos y riesgos:** <UC-<nn> A<n>, BR-<nn>, SUP-<c><nn>, R-<nn>>
   - **Impacto:** <…>
   - **Compatibilidad:** <…>
   - **Criterios de aceptación:** <…>
   - **Limitación:** <…>
   - **Responsabilidad:** <quién decide>
   - **Estado:** <Aprobada | Pendiente | Sustituida> (<instrucción, fecha>)

   Registro de decisiones (sección generada y comprobada):
   | D-<n> | <decisión resumida> | <responsabilidad> | <Aprobada | Pendiente | Sustituida> |

3. Ejemplo real
---------------

D-16 (identidad): fila del :ref:`análisis, §9.1 <requirements-requirements-analysis-91-resolucion>` con resolución funcional aprobada, alternativa recomendada, evidencia por inspección, estado técnico «recomendada con evidencia», UC afectados y condición pendiente; detalle en el §9.2 con necesidad, reglas (BR-13 divergente y BR-32), flujos, alternativas (a) a (c) y mecanismos existentes; fila «Aprobada» en el registro.

4. Lo que esta plantilla no garantiza
-------------------------------------

Que la decisión no exceda la autoridad que la originó: lo controla el :ref:`gobierno, §9 <project-management-governance-9-control-semantico-de-las-decisiones-significativas>`.

5. Verificación
---------------

**Automática** (``check_requirements_model.py``): cada ``D-n`` definida (encabezado ``### D-n`` o fila de tabla) tiene una fila en el registro con un estado del vocabulario, y cada ``D-n`` citada existe.

**Medición documentada** (2026-11-27), desde la raíz del repositorio, sobre ``docs/source`` en Markdown (antes del traslado y la conversión de la 1.3.0):

.. code-block:: text

   grep -c '^| D-[0-9]* ' docs/source/requirements/requirements-analysis.md
   grep -c '^\*\*D-[0-9]*\. ' docs/source/requirements/requirements-analysis.md
   grep -c '^### D-' docs/source/requirements/requirements-analysis.md

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Resultado
     - Conformidad
   * - Registro
     - 28 filas: Aprobada 24, Pendiente 4
     - Conforme (verificado)
   * - D-1 a D-21
     - Fila en la tabla del §9.1 (21) y detalle en negrita en el §9.2 (21), sin encabezado ``### D-n``
     - Estructura distinta de la plantilla: la información existe repartida entre tabla y detalle
   * - D-22 a D-28
     - Encabezado ``### D-n`` (7) con un párrafo y el estado en la prosa; D-22 a D-24 dicen «resuelta» y el registro «Aprobada»
     - **No conforme** en el vocabulario del estado; sin alternativas en lista

**Verificación de la 1.2.1** (2026-11-28). Mediciones repetidas: registro con 28 filas (Aprobada 24, Pendiente 4); 7 encabezados ``### D-n``. Casos por clase:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase de caso
     - Caso
     - Resultado
     - Cómo se decide
   * - Conforme
     - D-16
     - Conforme (repartida entre tabla y detalle)
     - Revisión y verificador
   * - Contraejemplo
     - ADR-0030: decisión técnica
     - Fuera de alcance de la plantilla (formato de su registro)
     - Revisión
   * - Campo ausente
     - D-22 a D-28 sin alternativas en lista
     - **No conforme**
     - Revisión
   * - Estado incorrecto
     - D-22 a D-24 «resuelta» en la prosa frente a «Aprobada» en el registro
     - **No conforme** en la definición; el registro es conforme
     - Automático para el registro (``test_the_decision_register_lists_each_decision_once_with_a_known_state``); la prosa, revisión
   * - Relación inválida
     - Una ``D-n`` citada que no existe
     - Rechazada
     - Automático (existencia)
   * - Identificador incorrecto
     - ``D-07`` con cero a la izquierda, o una ``D-n`` ya usada
     - Rechazado por la regla del campo (sin ceros, no reutilizada)
     - Revisión: el verificador comprueba que cada ``D-n`` definida tenga fila y cada citada exista, no la forma del número (**control propuesto**)
   * - Condición incompleta
     - Resolución que elige tecnología
     - Rechazada (campo «Resolución funcional»)
     - Revisión; :ref:`gobierno, §9 <project-management-governance-9-control-semantico-de-las-decisiones-significativas>`
