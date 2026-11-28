.. _standards-templates-experiment:

======================
Plantilla: experimento
======================

:Responsabilidad: estructura del documento de un experimento de ``quality/experiments/``.
:Estado: elaborada en la instrucción ehangor 1.2.0 (§74) el 2026-11-27; no aprobada. Verificada por medición documentada (§5); el resultado es **no conforme en parte**.
:Contrato: :ref:`experimento, §16.4 del modelo de productos de trabajo <knowledge-base-methodology-work-product-model-164-experimento>`. El resultado en bruto es otro producto, la :ref:`evidencia <knowledge-base-methodology-work-product-model-165-evidencia>`, que no tiene plantilla: lo producen el script y los mecanismos con los campos de la :ref:`política de evidencia <quality-verification-model-9-politica-de-evidencia>`.

1. Campos obligatorios
----------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Obligatorio
     - Regla
     - Campo del contrato
   * - Título
     - Sí
     - Qué se comprueba (y la tarea, si la hay)
     - 8
   * - **Pregunta**
     - Sí
     - La pregunta que el experimento responde
     - 1 y 6
   * - **Hipótesis**
     - Si la hay
     - Lo que se espera y por qué
     - 14
   * - **Consumidor**
     - Sí
     - Decisión, riesgo o requisito que usa el resultado (``D-<n>``, ``ADR-<nnnn>``, ``R-<nn>``)
     - 11 y 12
   * - **Script**
     - Sí
     - Enlace al instrumento versionado en ``tools/experiments/``
     - 5
   * - **Entorno**
     - Sí
     - Sistema, versiones y commit
     - 14
   * - **Aislamiento**
     - Sí
     - Qué crea y qué no toca; solo actúa sobre lo que crea
     - 13
   * - **Fecha**
     - Sí
     - De cada ejecución
     - 9
   * - **Resultados en bruto**
     - Sí
     - Enlace a la evidencia versionada
     - 16
   * - Escenarios
     - Sí
     - Qué hace cada escenario y qué resultado esperaría una solución válida
     - 14
   * - Cómo ejecutarlo
     - Sí
     - Orden reproducible
     - 16
   * - Resultados por entorno
     - Sí
     - Una sección por entorno ejecutado; un entorno no ejecutado se declara
     - 9 y 10
   * - Interpretación
     - Sí
     - Lo que el resultado permite y no permite concluir
     - 15

2. Estructura
-------------

.. code-block:: text

   # Experimento <tarea>: <qué se comprueba>

   - **Pregunta:** <…>
   - **Hipótesis:** <…>
   - **Consumidor:** <D-<n>, ADR-<nnnn>, R-<nn>>
   - **Script:** <enlace a tools/experiments/…>
   - **Entorno:** <sistema, versiones, commit>
   - **Aislamiento:** <qué crea y qué no toca>
   - **Fecha:** <AAAA-MM-DD>
   - **Resultados en bruto:** <enlace al JSON versionado>

   ## Escenarios

   | Escenario | Qué hace | Resultado esperado de una solución válida |
   |---|---|---|

   ## Cómo ejecutarlo

   <orden>

   ## Resultados en <entorno> (<fecha>)

   <resultados>

   ## Interpretación

   <lo que se puede y no se puede concluir>

3. Ejemplo real
---------------

:doc:`Cualificación de requisitos </quality/experiments/requirements-qualification>`: tiene fecha, script, resultados en bruto, entorno, aislamiento, consumidor, pregunta e hipótesis, y una sección por pregunta. :doc:`T33 </quality/experiments/t33-process-tree-termination>` tiene escenarios, orden de ejecución y resultados separados para Linux y Windows, pero nombra al consumidor «Decisión a la que sirve» y no declara pregunta ni hipótesis.

4. Lo que esta plantilla no garantiza
-------------------------------------

Que el escenario discrimine (que una solución inválida falle): eso lo decide el diseño del experimento.

5. Verificación
---------------

**Automática:** ninguna.

**Medición documentada** (2026-11-27), desde la raíz del repositorio, sobre ``docs/source`` en Markdown (antes del traslado y la conversión de la 1.3.0):

.. code-block:: text

   grep -o '^- \*\*[^*]*:\*\*' docs/source/quality/experiments/*.md | sort | uniq -c

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Experimentos que lo tienen (de 5)
     - Conformidad
   * - Script
     - 5
     - Conforme
   * - Resultados en bruto
     - 4 (falta en T33, que enlaza sus JSON en las secciones de resultados)
     - Parcial
   * - Fecha
     - 3
     - **No conforme** en 2
   * - Entorno
     - 3, con dos nombres («Ambiente» 2, «Entorno» 1)
     - **No conforme**: nombre distinto o ausente
   * - Consumidor
     - 4, con tres nombres («Consumidor», «Consumidores», «Decisión a la que sirve»)
     - **No conforme** en el nombre
   * - Pregunta e hipótesis
     - 1
     - **No conforme** en 4

**Verificación de la 1.2.1** (2026-11-28). Medición repetida con la misma orden: los cinco documentos de ``quality/experiments/`` dan los mismos resultados de la tabla anterior. Casos por clase:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase de caso
     - Caso
     - Resultado
     - Cómo se decide
   * - Conforme
     - :doc:`Cualificación de requisitos </quality/experiments/requirements-qualification>`
     - Conforme en los campos de cabecera
     - Medición
   * - Contraejemplo
     - ``closure-1-1-1-checks.json``: evidencia sin pregunta
     - Rechazado: es otro tipo (evidencia)
     - Revisión
   * - Campo ausente
     - T33 sin «Pregunta» ni «Hipótesis»
     - **No conforme**
     - Medición
   * - Estado incorrecto
     - Un entorno no ejecutado presentado como ejecutado
     - Rechazado: cada entorno se declara (campo «Resultados por entorno»)
     - Revisión
   * - Relación inválida
     - «Consumidor» que cita un ``ADR-NNNN`` inexistente
     - Rechazado
     - Automático (existencia de los citados)
   * - Identificador incorrecto
     - Nombre de documento que no dice qué se comprueba
     - Rechazado por la regla del título
     - Revisión
   * - Condición incompleta
     - «Aislamiento» sin decir qué no toca
     - Rechazado
     - Revisión

**Control ejecutable propuesto para ingeniería (no implementado):** los ocho campos de cabecera presentes con sus nombres canónicos (hoy fallarían 4 de 5 documentos; la normalización de nombres es corrección documental previa).
