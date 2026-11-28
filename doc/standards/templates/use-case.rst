.. _standards-templates-use-case:

======================
Plantilla: caso de uso
======================

:Responsabilidad: estructura de una especificación de caso de uso de ehangor.
:Estado: elaborada en la instrucción ehangor 1.2.0 (§74) el 2026-11-27; no aprobada. Verificada por medición documentada (§5) y, en parte, por ``check_requirements_model.py``.
:Contrato: :ref:`caso de uso, §14.4 del modelo de productos de trabajo <knowledge-base-methodology-work-product-model-144-caso-de-uso>`; el criterio de aceptación es una sección con su propio contrato (:ref:`§16.1 <knowledge-base-methodology-work-product-model-161-criterio-de-aceptacion>`).
:Formato que concreta: :ref:`modelo de casos de uso, §2 <requirements-use-case-model-2-formato-de-los-casos-de-uso>` (BABOK v3, 10.47).

1. Campos obligatorios
----------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo o sección
     - Obligatorio
     - Regla
     - Campo del contrato
   * - Título ``# UC-<nn>: <objetivo en infinitivo>``
     - Sí
     - Identificador asignado, nunca reutilizado
     - 8
   * - **Objetivo**
     - Sí
     - Lo que logra el actor, sin solución
     - 1
   * - **Actor principal**; **Actor secundario** si lo hay
     - Sí; secundario si existe
     - Roles del :ref:`modelo de casos de uso, §1 <requirements-use-case-model-1-actores>`
     - 11
   * - **Disparador**
     - Sí
     - Suceso del actor, externo o temporal
     - 6
   * - **Prioridad**
     - No
     - Alta, media o baja. Práctica medida (31 de 41), no exigida por el formato ni por el contrato
     - —
   * - **Significativo para la arquitectura**
     - No
     - Sí o no, con motivo. Práctica medida (41 de 41), no exigida por el formato ni por el contrato
     - —
   * - **Estado**
     - Sí
     - ``aceptado`` o ``candidato`` como primera palabra, con quién y cuándo; después, implementación del flujo básico (``Implementación: …``) y condiciones técnicas
     - 9
   * - **Verificación**
     - Sí
     - «pruebas automáticas…» si los escenarios implementados las tienen; si no, «sin evidencia…»
     - 24
   * - **Origen**
     - Sí
     - Instrucción, análisis o decisión de donde sale (origen identificable, criterio de trazabilidad)
     - 6
   * - **Relación**, **Ampliaciones aceptadas**, **Historial**
     - Si existen
     - Relaciones con otros UC; flujos añadidos con la instrucción
     - 17
   * - Breve descripción
     - Sí
     - Un párrafo
     - 1
   * - Precondiciones
     - Sí
     - Estado previo comprobable
     - 6
   * - Flujo básico
     - Sí
     - Pasos numerados ``N. <sujeto> <verbo>…``; el sujeto es un actor o «El sistema» / «el worker»
     - 7
   * - Flujos alternativos
     - Sí (puede estar vacía)
     - ``- **A<n>. <nombre>:**`` [estado: <estado>] ``<texto>``; estado del vocabulario de implementación
     - 9 y 10
   * - Excepciones
     - Sí, salvo que los flujos sin objetivo estén entre los alternativos (modelo, §2)
     - ``- **E<n>. <nombre>:**`` [estado: <estado>] ``<texto>``
     - 9 y 10
   * - Postcondiciones (garantías de éxito y mínima)
     - Sí
     - Un solo nombre de sección: hoy conviven «Postcondiciones» y «Garantías» (§5)
     - 14
   * - Reglas, requisitos y restricciones asociados
     - Sí
     - **Reglas**, **Requisitos suplementarios**, **Restricciones**, **Dependencias**
     - 11 y 12
   * - Criterios de aceptación
     - Sí
     - Lista numerada; cada criterio observable y discriminante
     - 15 (del criterio)
   * - Escenarios de prueba
     - Sí
     - Escenarios que cubren los flujos y criterios
     - 16
   * - Requisitos especiales, transiciones, contratos
     - No
     - Solo si el caso de uso los necesita; un contrato de una interfaz concreta pertenece al diseño (§4)
     - 13

Vocabulario de ``[estado: …]``: ``implementado``, ``parcial``, ``defecto``, ``divergente``, ``ausente``, ``sin cualificar``; con ``; condicionado`` si hay una condición técnica pendiente y ``; propuesto`` si el flujo no está aceptado.

2. Estructura
-------------

.. code-block:: text

   # UC-<nn>: <Objetivo en infinitivo>

   - **Objetivo:** <lo que logra el actor>
   - **Actor principal:** <rol>
   - **Actor secundario:** <rol, si lo hay>
   - **Disparador:** <suceso>
   - **Prioridad:** <alta | media | baja>
   - **Significativo para la arquitectura:** <sí | no>: <motivo>
   - **Estado:** <aceptado | candidato> (<quién>, <fecha>). Implementación: <estado del flujo básico>. Condiciones técnicas: <D-<n>, R-<nn> o ninguna>.
   - **Verificación:** <pruebas automáticas de … | sin evidencia de implementación; …>
   - **Origen:** <instrucción, análisis o decisión>

   ## Breve descripción

   <párrafo>

   ## Precondiciones

   - <estado previo>

   ## Flujo básico

   1. El <actor> <acción>.
   2. El sistema <obligación>.

   ## Flujos alternativos

   - **A1. <nombre>:** `[estado: <estado>]` <texto>

   ## Excepciones

   - **E1. <nombre>:** `[estado: <estado>]` <texto>

   ## Postcondiciones

   - **De éxito:** <garantía>
   - **Mínima:** <garantía>

   ## Reglas, requisitos y restricciones asociados

   - **Reglas:** <BR-<nn>, …>
   - **Requisitos suplementarios:** <SUP-<c><nn>, …>
   - **Restricciones:** <ADR-<nnnn>, …>
   - **Dependencias:** <UC-<nn>, D-<n>, …>

   ## Criterios de aceptación

   1. <condición observable y discriminante>

   ## Escenarios de prueba

   - <escenario>

3. Ejemplo real
---------------

:doc:`UC-25 </requirements/use-cases/uc-25-manage-downloaded-media>`: tiene todos los campos de encabezado salvo «Historial», con «Relación» y «Ampliaciones aceptadas»; flujos A1 a A10 y E1 a E4, cada uno con su marca; usa «Garantías» como nombre de la sección de postcondiciones.

4. Lo que esta plantilla no garantiza
-------------------------------------

- Que el objetivo sea de un actor y no una función interna, ni que un paso tenga una sola obligación: lo deciden el contrato y la revisión.
- Que el caso de uso sea independiente de la interfaz: UC-05, UC-07 y UC-10 tienen una sección «Contrato del comando» de la CLI, que el contrato asigna al diseño (:ref:`cualificación, §20 del modelo <knowledge-base-methodology-work-product-model-20-cualificacion-con-ejemplos-reales>`).

5. Verificación
---------------

**Automática** (``check_requirements_model.py``): título ``# UC-NN``, campo «Estado» con su primera palabra, marca ``[estado: …]`` válida en cada flujo, cuenta de criterios y de reglas para la matriz de completitud.

**Medición documentada** (2026-11-27), repetible desde la raíz del repositorio:

.. code-block:: text

   grep -h '^## ' docs/source/requirements/use-cases/uc-*.md | sort | uniq -c
   grep -ho '^- \*\*[^*]*:\*\*' docs/source/requirements/use-cases/uc-*.md | sort | uniq -c

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Especificaciones que lo tienen (de 41)
     - Conformidad
   * - Breve descripción, Precondiciones, Flujo básico, Flujos alternativos, Reglas…, Criterios de aceptación, Escenarios de prueba
     - 41
     - Conforme
   * - Excepciones
     - 38
     - Conforme: las 3 restantes (UC-01, UC-04, UC-06) ponen los flujos sin objetivo entre los alternativos, como permite el modelo, §2
   * - Postcondiciones o Garantías
     - 25 + 16 = 41
     - Conforme en contenido; **dos nombres** para la misma sección
   * - Objetivo, Actor principal, Disparador, Estado, Verificación
     - 41
     - Conforme
   * - Origen
     - 31
     - **No conforme** en 10 especificaciones: UC-01 a UC-10
   * - Prioridad, Significativo para la arquitectura (no obligatorios)
     - 31 y 41
     - —

**Verificación de la 1.2.1** (2026-11-28). Mediciones repetidas con las mismas órdenes: los resultados coinciden con la tabla anterior (41 especificaciones; «Postcondiciones» 25 y «Garantías» 16; «Origen» en 31, ausente en UC-01 a UC-10). Casos por clase:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase de caso
     - Caso
     - Resultado
     - Cómo se decide
   * - Conforme
     - UC-25
     - Conforme
     - Medición y verificador
   * - Contraejemplo
     - UC-05, sección «Contrato del comando» (también UC-07 y UC-10)
     - Conforme en estructura, incorrecto en contenido: contrato de interfaz dentro del caso de uso (§4)
     - Revisión; H-36
   * - Campo ausente
     - UC-01 a UC-10 sin «Origen»
     - **No conforme** en 10
     - Medición (orden del §5)
   * - Estado incorrecto
     - Flujo sin marca o con una marca fuera del vocabulario
     - Rechazado
     - Automático: ``test_a_flow_without_a_mark_fails`` y ``test_text_without_a_valid_mark_is_not_classified`` (``tests/tools/requirements/test_check_requirements_model.py``)
   * - Relación inválida
     - Una BR citada en «Reglas» que no existe
     - Rechazada
     - Automático: existencia de identificadores citados
   * - Identificador incorrecto
     - Un ``UC-NN`` retirado (UC-12, UC-13) reutilizado para una especificación nueva
     - Rechazado por la regla del campo «Título»
     - Revisión: el verificador comprueba la forma del título, no la reutilización de un retirado (**control propuesto**: un ``UC-NN`` retirado en el modelo no puede tener especificación)
   * - Condición incompleta
     - Precondición no comprobable
     - Rechazada por la regla del campo
     - Revisión

**Control ejecutable propuesto para ingeniería (no implementado):** nombre único de la sección de garantías (la elección entre «Postcondiciones» y «Garantías» es corrección documental previa); campo «Origen» presente; identificador retirado sin especificación.
