.. _standards-templates-index:

========================
Plantillas metodológicas
========================

:Responsabilidad: estructura documental de los productos de trabajo de ehangor que la necesitan, derivada de sus contratos semánticos. Cada plantilla nombra su contrato, sus campos obligatorios, un ejemplo real y cómo se comprueba que los productos la siguen.
:Estado: elaboradas en la instrucción ehangor 1.2.0 (§73 a §75) el 2026-11-27; **no aprobadas**. Revisadas en la 1.2.1 (§57 a §61): verificación repetida de las siete con siete clases de caso (§5 de cada plantilla), verificación parcial de la de requisito funcional, vocabulario de hallazgos ampliado con «Bloqueo» y ninguna plantilla adicional (:ref:`modelo, §23.2 <knowledge-base-methodology-work-product-model-232-evaluacion-de-las-dieciseis-candidatas>`). Se derivan de los contratos del :ref:`modelo de productos de trabajo <knowledge-base-methodology-work-product-model-10-contratos-individuales-como-leerlos>`, no al revés: si una plantilla y su contrato difieren, gana el contrato.
:Fuentes: :ref:`modelo de productos de trabajo, §23 <knowledge-base-methodology-work-product-model-23-plantillas>` (evaluación de las dieciséis candidatas); :ref:`estrategia documental, §10 <engineering-documentation-strategy-10-plantillas-111-47>` (separación de plantillas de presentación y metodológicas).

.. _standards-templates-index-1-que-es-y-que-no-es-una-plantilla:

1. Qué es y qué no es una plantilla
-----------------------------------

Una plantilla fija **qué campos** debe tener un producto y en qué orden. No fija su significado (lo fija el contrato), no garantiza que el contenido cumpla los criterios de calidad (§22 del modelo) y no aprueba nada. Un producto que sigue su plantilla puede seguir siendo incorrecto; los veredictos de la :ref:`cualificación con ejemplos <knowledge-base-methodology-work-product-model-20-cualificacion-con-ejemplos-reales>` lo muestran.

Estas plantillas son **metodológicas**. Las plantillas de presentación de Sphinx (Jinja o HTML de ``_templates/``) son otra responsabilidad y no se guardan aquí.

Los marcadores entre ángulos (``UC-<nn>``, ``BR-<nn>``, ``<texto>``) se sustituyen al usar la plantilla; están escritos así para que el verificador de identificadores no los tome por citas de artefactos existentes.

2. Plantillas
-------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Plantilla
     - Contrato
     - Productos que la siguen
     - Verificación
   * - :doc:`Caso de uso </standards/templates/use-case>`
     - :ref:`§14.4 <knowledge-base-methodology-work-product-model-144-caso-de-uso>`
     - 41 especificaciones
     - Automática en parte y medición documentada
   * - :doc:`Requisito funcional </standards/templates/functional-requirement>`
     - :ref:`§14.5 <knowledge-base-methodology-work-product-model-145-requisito-funcional>`
     - Ninguno todavía (catálogo canónico futuro)
     - Parcial: estructura verificada con casos sintéticos aislados y FR existentes como contraejemplos (1.2.1); sin productos reales
   * - :doc:`Regla de negocio </standards/templates/business-rule>`
     - :ref:`§14.1 <knowledge-base-methodology-work-product-model-141-regla-de-negocio>` y :ref:`§14.2 <knowledge-base-methodology-work-product-model-142-parametro-de-regla>`
     - Reglas y parámetros del catálogo
     - Automática en parte y medición documentada
   * - :doc:`Requisito suplementario </standards/templates/supplementary-requirement>`
     - :ref:`§14.6 <knowledge-base-methodology-work-product-model-146-requisito-suplementario>` y :ref:`§14.7 <knowledge-base-methodology-work-product-model-147-requisito-no-funcional>`
     - 76 SUP
     - Automática en parte y medición documentada
   * - :doc:`Decisión </standards/templates/decision>`
     - :ref:`§15.1 <knowledge-base-methodology-work-product-model-151-decision-de-analisis>`
     - 28 decisiones de análisis
     - Automática en parte y medición documentada
   * - :doc:`Hallazgo </standards/templates/finding>`
     - :ref:`§15.5 <knowledge-base-methodology-work-product-model-155-hallazgo>`
     - Las filas ``H-NN`` del registro (42 en ``982765d``; recuento con la orden del §5 de la plantilla)
     - Medición documentada
   * - :doc:`Experimento </standards/templates/experiment>`
     - :ref:`§16.4 <knowledge-base-methodology-work-product-model-164-experimento>`
     - 5 experimentos
     - Medición documentada

Los tipos sin plantilla y el motivo están en el :ref:`§23.2 del modelo <knowledge-base-methodology-work-product-model-232-evaluacion-de-las-dieciseis-candidatas>`.

3. Cómo se usa y cómo se cambia
-------------------------------

1. Se lee primero el contrato del tipo; la plantilla solo ordena sus campos.
2. Se copia la estructura del §2 de la plantilla en el catálogo o el documento del producto y se rellenan todos los campos obligatorios; un campo sin valor conocido se escribe «pendiente» con su motivo, nunca se omite ni se inventa.
3. Una plantilla cambia cuando cambia su contrato, en el mismo cambio, y su medición de conformidad se repite.

.. toctree::
   :maxdepth: 1

   use-case
   functional-requirement
   business-rule
   supplementary-requirement
   decision
   finding
   experiment
