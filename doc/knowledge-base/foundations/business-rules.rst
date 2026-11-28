.. _knowledge-base-foundations-business-rules:

=================
Reglas de negocio
=================

:Responsabilidad: definir qué es una regla de negocio, cómo se clasifica y qué produce en los demás artefactos.
:Estado: vigente desde la instrucción ehangor 1.0.0.
:Procedencia: BABOK v3, 10.9 (Business Rules Analysis), ya aplicada por el predecesor; FND_02 de ``kaupamex-docs`` (taxonomía de cinco tipos y modalidades SBVR), adaptada; OMG SBVR, según la cita la referencia.

1. Qué es
---------

Una regla de negocio es una directiva declarativa sobre cómo opera el dominio, que existe con independencia del sistema y que el sistema debe cumplir. En ehangor tiene **una sola autoridad**, el :doc:`catálogo </requirements/business-rules>`; los casos de uso la enlazan desde el paso que la aplica y el código la implementa en un solo lugar. Las reglas no contienen valores numéricos: los valores son parámetros con su evidencia.

2. Dos clasificaciones complementarias
--------------------------------------

**BABOK (la del catálogo, vigente desde el predecesor):**

- **Definicional (D):** define cómo se reconoce o se calcula algo. No puede violarse: si no se cumple, el concepto no aplica.
- **De conducta (C):** obliga o prohíbe. Puede violarse, y la violación es un defecto.

**Cinco tipos (adaptados de la referencia):** precisan qué produce cada regla en los demás artefactos.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Tipo
     - Patrón
     - Qué produce
     - Relación con BABOK
   * - Hecho
     - X es / tiene Y
     - Estructura del modelo conceptual y validaciones de integridad
     - Definicional
   * - Inferencia
     - Si condición, entonces se sabe un hecho nuevo **interno**
     - Lógica de clasificación; no genera un caso de uso por sí sola
     - Definicional
   * - Cálculo
     - Resultado = procedimiento o fórmula
     - Un paso de un flujo y un FR de cálculo
     - Definicional
   * - Restricción
     - X debe / no debe Y
     - Precondiciones, postcondiciones, validaciones y garantías de casos de uso
     - De conducta
   * - Desencadenador
     - Si condición, entonces una acción **observable**
     - Un caso de uso o un flujo completos
     - De conducta

**Prueba entre desencadenador e inferencia:** si la regla se aplica, ¿un actor puede observar que algo ocurrió sin consultar el estado interno? Si sí, es un desencadenador; si no, una inferencia.

3. Modalidad
------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Modalidad
     - Describe
     - Formas
     - ¿Puede violarse?
   * - Alética (estructural)
     - Lo que **es**
     - es, tiene, pertenece a, existe
     - No: es una verdad del modelo
   * - Deóntica
     - Lo que **debe ser**
     - Obligación (debe), prohibición (no debe, nunca), permiso (puede)
     - Sí

Las reglas definicionales son aléticas; las de conducta, deónticas.

4. Reglas compuestas
--------------------

Una regla debe ser atómica. Una regla que enumera varios apartados con efectos distintos (por ejemplo, «(1) preservación… (2) elegibilidad…») contiene varias reglas de tipos posiblemente distintos. En ehangor no se dividen durante la transición, porque sus identificadores y su aprobación pertenecen al Responsable: se registran como compuestas en la :doc:`clasificación </requirements/requirements-classification>`, con el tipo de cada parte, como hallazgo para su revisión.

5. Preguntas para descubrir reglas
----------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Pregunta
     - Tipo que suele revelar
   * - ¿Quién puede hacer qué?
     - Restricción (permiso o prohibición)
   * - ¿Qué debe pasar cuando…?
     - Desencadenador
   * - ¿Cómo se calcula…?
     - Cálculo
   * - ¿En qué casos se considera que…?
     - Inferencia
   * - ¿Qué es exactamente un…?
     - Hecho

6. Diferencias con la referencia
--------------------------------

- La referencia proponía un formato por regla con fuente, vigencia, prioridad y carácter estático o dinámico. ehangor conserva su catálogo en tablas con tipo, texto, uso y estado: añadir campos sin una utilidad definida contradice la instrucción (§51). La **fuente** de cada regla ya está en el análisis o en la decisión que la originó.
- La referencia describía BR que «se convierten» en restricciones técnicas (CNST). En ehangor, las restricciones de diseño son SUP de la categoría C y las decisiones de arquitectura son ADR; una regla no se convierte en otro artefacto: lo restringe.
