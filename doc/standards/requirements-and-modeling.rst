.. _standards-requirements-and-modeling:

=========================================================
Requisitos, modelado, trazabilidad y productos de trabajo
=========================================================

:Responsabilidad: estándar que reúne las obligaciones de ehangor sobre requisitos, modelos de análisis, trazabilidad y cualificación de productos de trabajo, remitiendo a las autoridades que ya las definen y diciendo cómo se verifica cada una.
:Estado: estándar **revisado** (vocabulario de la :ref:`normativa, §7 <standards-index-7-estados-de-normativa-121-51>`); no aprobado. Revisión individual de la instrucción 1.2.1 (§50 a §56), 2026-11-28: fundamentos con localizador (§3) y atributos de las condiciones (§4). Reconciliado con la 1.3.0 (§52 a §56), 2026-11-28: dirección de los identificadores de FR, criterios de identidad de BR, requisito de stakeholder y cualificación de la plantilla de FR (§5), con las condiciones RQ12 y RQ13, cuya fuente es una disposición autorizada (:ref:`DN-04 <standards-index-dn-04-aprobacion-de-requisitos-modelado-trazabilidad-y-productos-de-trabajo>`). Establecido en la instrucción ehangor 1.2.0 (§57 y §58). El estándar entero rige desde su aprobación por el Responsable. **No define de nuevo ningún requisito, relación, modelo ni contrato**: cada uno sigue en su autoridad.
:Fuentes: BABOK v3 y PMBOK 8 tal como se integran en la :doc:`integración de marcos </knowledge-base/methodology/framework-integration>`; *UML en 24 horas* y GRAPPLE (:doc:`GRAPPLE en ehangor </knowledge-base/methodology/grapple>`). Los formatos, prefijos de identificador, marcas de estado y vocabularios citados aquí son **decisiones de ehangor**, no prescripciones de esas fuentes.

1. Necesidad
------------

Las reglas sobre requisitos y modelos están repartidas entre la base de conocimiento, los catálogos, ADR-0014, el modelo de productos de trabajo y el verificador. Cada documento las aplica, pero ningún lugar dice cuáles son obligatorias, cuáles comprueba un mecanismo y cuáles exigen revisión. Sin ese lugar, una regla comprobada por el verificador y una que solo se revisa parecen igual de garantizadas, y lo que el verificador no cubre se da por cumplido.

2. Autoridades a las que remite
-------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Ámbito
     - Autoridad
     - Qué fija
   * - Jerarquía de requisitos
     - :doc:`Jerarquía de requisitos </knowledge-base/foundations/requirements-hierarchy>`
     - Niveles y relaciones entre necesidades, requisitos de negocio, casos de uso y requisitos funcionales y suplementarios
   * - Reglas de negocio
     - :doc:`Fundamento de reglas </knowledge-base/foundations/business-rules>`, :doc:`catálogo de reglas </requirements/business-rules>`, :doc:`clasificación de requisitos </requirements/requirements-classification>`
     - Qué es una regla, sus tipos y modalidades, el catálogo y su clasificación
   * - Casos de uso
     - :doc:`Modelo de casos de uso </requirements/use-case-model>` (formato común, §2), :doc:`ADR-0014 </architecture/decisions/adr-0014-use-case-structure-and-vocabulary>`
     - Estructura de cada especificación y marcas de estado de sus flujos
   * - Requisitos funcionales y suplementarios
     - :doc:`Requisitos funcionales </requirements/functional-requirements>`, :doc:`especificación complementaria </requirements/supplementary-specification>`
     - Derivación de FR desde los flujos y criterios de calidad; RNF, restricciones y funciones transversales
   * - Modelos de análisis
     - :doc:`Análisis </analysis/index>`: contexto, actores, procesos, capacidades, dominio, comportamiento
     - Qué modela cada uno
   * - Vocabulario
     - :doc:`Vocabulario del proyecto </architecture/design-vocabulary>`
     - Una palabra por concepto
   * - Relaciones
     - :doc:`Relaciones semánticas </knowledge-base/traceability/semantic-relations>`
     - Dirección, cardinalidad y declaración de cada relación
   * - Trazabilidad
     - :doc:`Trazabilidad </requirements/traceability>`
     - Matriz generada, solicitudes y hallazgos
   * - Productos de trabajo
     - :doc:`Modelo de productos de trabajo </knowledge-base/methodology/work-product-model>`
     - Qué productos existen, su responsabilidad, su autoridad y su contrato
   * - Plantillas
     - :doc:`Plantillas metodológicas </standards/templates/index>`
     - Estructuras derivadas de los contratos
   * - Diagramas
     - :ref:`Representación RST, §10 <standards-rst-representation-10-diagramas>`, :ref:`estrategia documental, §6 <engineering-documentation-strategy-6-sphinx-plantuml-y-mermaid>`
     - PlantUML como única herramienta de diagramas (1.4.0)

3. Contrato del estándar
------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Contenido
   * - Propósito
     - El del §1
   * - Alcance
     - Catálogos de requisitos, especificaciones de casos de uso, modelos de análisis, vocabulario, relaciones y productos de trabajo. No gobierna el contenido funcional (qué hace el producto), que decide el Responsable
   * - Autoridad
     - Lo aprueba el Responsable. Redacta el rol de requisitos; acepta el Responsable (:ref:`gobierno, §2 <project-management-governance-2-roles-y-autoridades>`)
   * - Fundamentos
     - **Fuente primaria leída (BABOK v3,** ``babok.txt``): 5.1 *Trace Requirements* (línea 3915) → RQ3 y RQ9; 5.2 *Maintain Requirements* (línea 4142) → RQ1 y RQ2; 5.4 *Assess Requirements Changes* (línea 4504) y 5.5 *Approve Requirements* (líneas 4700 a 4712) → RQ6; 3.4 *Plan Business Analysis Information Management*: organización, nivel de detalle y relaciones de la información (líneas 2213 a 2235) → RQ10. **UML en 24 horas y GRAPPLE:** conocimiento documentado en la :ref:`integración de marcos, §5 <knowledge-base-methodology-framework-integration-5-cualificacion-de-las-fuentes-110-20>` (primaria consultada en la 1.1.0, Hora 15); el 2026-11-28 el entorno solo tiene el PDF (``/tmp/uml24-src/UMLen24hs--.pdf``), sin texto extraído, y no se releyó → RQ8. **Convenciones propias de ehangor:** prefijos de identificador, marcas de estado de los flujos, vocabularios y la regla RQ10 (BABOK no prescribe un modelo de productos de trabajo). RUP: no disponible en el entorno (:ref:`integración de marcos, §4 <knowledge-base-methodology-framework-integration-4-limites-de-las-fuentes>`)
   * - Elementos sujetos
     - Identificadores, estados, flujos, reglas, requisitos, relaciones, modelos, términos y contratos de productos de trabajo
   * - Excepciones
     - Los objetivos candidatos y los flujos propuestos llevan su marca y no cuentan como requisitos aceptados; las reglas retiradas conservan su versión anterior en su sección
   * - Relaciones
     - §2; :doc:`gestión de configuración </standards/configuration-management>` (identificadores, estados, retirada); :doc:`verificación y evidencia </standards/verification-and-evidence>`
   * - Procedimiento de aplicación
     - Los de cada autoridad del §2; para un producto de trabajo nuevo, primero su contrato en el modelo de productos de trabajo y después su documento o plantilla
   * - Mecanismos de verificación
     - §4
   * - Evidencia
     - Salida de ``tools/requirements/check_requirements_model.py``; secciones generadas; registro de decisiones
   * - Condiciones de revisión
     - Al iniciar la reconciliación semántica del catálogo de FR (pospuesta en la 1.2.0); al asignar el primer identificador persistente de FR (RQ12); al primer cambio sustancial, sustitución, división o consolidación de una BR (RQ13); al añadir un tipo de producto de trabajo; al convertir ``requirements/`` a RST

.. _standards-requirements-and-modeling-4-condiciones-y-verificacion:

4. Condiciones y verificación
-----------------------------

Atributos de la :ref:`normativa, §8 <standards-index-8-condiciones-normativas-121-53>`. Aplicabilidad por omisión: el alcance del §3; obligatoriedad: obligatoria salvo indicación.

**Definición:**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Condición
     - Fuente
     - Aplica a
     - Excepciones
     - Estado
   * - RQ1
     - Todo identificador de UC, BR, SUP, D y R citado existe en su catálogo y se define una sola vez
     - BABOK 5.2; convención propia de identificadores
     - Catálogos, análisis, riesgos, especificaciones
     - Identificadores en «Reglas retiradas»
     - Revisada (absorbe la parte de unicidad de CM7)
   * - RQ2
     - Las secciones generadas del modelo coinciden con su cálculo
     - Convención propia (1.1.1, §57)
     - Completitud, catálogo de FR, trazabilidad, realización, aplicabilidad
     - Ninguna
     - Revisada
   * - RQ3
     - Cada caso de uso aceptado o candidato tiene requisito de negocio, proceso y capacidad
     - BABOK 5.1
     - Casos de uso aceptados o candidatos
     - Casos retirados
     - Revisada
   * - RQ4
     - Las propuestas no se mezclan con lo aprobado
     - Convención propia (ADR-0014)
     - Flujos y planificación
     - Ninguna
     - Revisada
   * - RQ5
     - Un requisito expresa una necesidad y no una solución; un FR, una capacidad; una regla tiene tipo y modalidad
     - :doc:`Jerarquía de requisitos </knowledge-base/foundations/requirements-hierarchy>`; :doc:`fundamento de reglas </knowledge-base/foundations/business-rules>`
     - Requisitos y reglas
     - Ninguna
     - Revisada
   * - RQ6
     - Aceptar, retirar o cambiar el estado de un requisito o caso de uso es una decisión del Responsable
     - BABOK 5.4 y 5.5
     - Estados de requisitos
     - Ninguna
     - Revisada
   * - RQ7
     - Cada concepto tiene una sola palabra, definida en el vocabulario antes de usarse
     - Convención propia
     - Documentos de requisitos y análisis
     - Ninguna
     - Revisada
   * - RQ8
     - Un diagrama presentado como UML usa la notación de UML para su tipo; uno informal no se presenta como UML
     - *UML en 24 horas* (conocimiento documentado)
     - Diagramas
     - Ninguna
     - Revisada
   * - RQ9
     - Cada relación declarada pertenece al catálogo de relaciones y respeta su dirección
     - BABOK 5.1; :doc:`relaciones semánticas </knowledge-base/traceability/semantic-relations>`
     - Relaciones
     - Ninguna
     - Revisada
   * - RQ10
     - Un producto de trabajo nuevo tiene contrato en el modelo de productos de trabajo antes de su documento o plantilla
     - Convención propia; BABOK 3.4 como fundamento de la organización de la información
     - Productos de trabajo nuevos
     - Ninguna
     - Revisada
   * - RQ11
     - No se atribuyen a BABOK, PMBOK 8, UML ni GRAPPLE convenciones propias
     - 1.2.0, §58
     - Todo documento
     - Ninguna
     - Revisada
   * - RQ12
     - Un FR cualificado recibe un identificador persistente asignado (dirección: la forma ``FR-0001``) que no representa caso de uso de origen, prioridad, nivel, posición, iteración ni orden de implementación; la relación con sus fuentes se conserva en la trazabilidad. Los 133 ``FR-NN.S`` preliminares conservan su identidad histórica y su condición preliminar y no se renumeran (§5.1)
     - 1.3.0, §52; :ref:`FR, §6.1 <requirements-functional-requirements-61-criterios-para-el-identificador>`
     - Catálogo de FR
     - Ninguna
     - Revisada (nueva en la 1.3.0)
   * - RQ13
     - Un cambio en una BR se clasifica con los criterios de identidad del §5.2 antes de decidir si conserva su identificador; la reorganización documental no cambia ninguna de las 55 BR
     - 1.3.0, §53
     - Catálogo de reglas de negocio
     - Ninguna
     - Revisada (nueva en la 1.3.0)

**Verificación** (2026-11-28, ``267451a``):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Criterio de cumplimiento
     - Método
     - Instrumento
     - Evidencia
   * - RQ1
     - El verificador no informa de identificadores indefinidos ni duplicados
     - Automática integrada
     - ``check_requirements_model.py`` (gate ``requirements``)
     - 0
   * - RQ2
     - Sin diferencias; ``--write`` regenera
     - Automática integrada
     - Ídem
     - 0
   * - RQ3
     - Sin casos sin relación
     - Automática integrada
     - Ídem (trazabilidad)
     - 0
   * - RQ4
     - Los flujos propuestos llevan su marca; el verificador rechaza la mezcla
     - Automática integrada
     - Ídem (propuestas)
     - 0
   * - RQ5
     - Los criterios de las autoridades del §2
     - Revisión semántica
     - Criterios de los :doc:`requisitos funcionales </requirements/functional-requirements>` y de la clasificación
     - No medida en esta revisión
   * - RQ6
     - La decisión consta en el artefacto o en el registro
     - Aprobación
     - Registro de decisiones
     - Sin cambios de estado en esta revisión
   * - RQ7
     - Ningún término se usa antes de definirse en el vocabulario
     - Revisión semántica
     - Revisión con el vocabulario
     - No medida
   * - RQ8
     - El tipo de diagrama PlantUML corresponde al conocimiento que representa y, si se presenta como UML, a su notación UML
     - Revisión semántica
     - Revisión, diagrama por diagrama, al sustituir un bloque Mermaid o al crear un diagrama
     - 1.3.0: 10 modelos UML formales en Mermaid (:ref:`estrategia documental, §11 <engineering-documentation-strategy-11-recursos-graficos-111-48>`). 1.4.0: 19 diagramas sustituidos por PlantUML y revisados uno a uno fuera de ``doc/analysis/``; los 3 de ``doc/analysis/``, con el análisis del dominio
   * - RQ9
     - Las relaciones de la matriz las comprueba RQ3; el resto pertenece al catálogo
     - Revisión semántica
     - Revisión
     - No medida
   * - RQ10
     - El contrato existe en el modelo de productos de trabajo antes que el documento
     - Revisión semántica
     - Revisión al crear
     - No medida
   * - RQ11
     - Cada convención propia se declara como tal
     - Revisión semántica
     - Fila «Fundamentos» del contrato de cada estándar
     - Los siete contratos declaran sus convenciones propias tras la revisión de la 1.2.1
   * - RQ12
     - Ningún FR cualificado tiene un identificador con significado; ningún ``FR-NN.S`` cambia ni desaparece sin disposición
     - Revisión semántica mientras no haya FR cualificados; control candidato al asignar el primero (segunda expresión del verificador, :ref:`FR, §6.2 <requirements-functional-requirements-62-decision-pendiente-formato-del-identificador-canonico>`), sin gate nuevo hasta entonces (1.3.0, §56)
     - Revisión; población de FR del verificador
     - 2026-11-28: 133 FR preliminares (``check_requirements_model``: «133 FR»), 0 identificadores persistentes asignados
   * - RQ13
     - El cambio tiene su clase del §5.2 y el tratamiento correspondiente; un identificador retirado no se reutiliza (RQ1 detecta la doble definición)
     - Revisión semántica (las clases «evaluar» exigen juicio sobre la obligación; no se convierten en expresión regular, 1.3.0, §56)
     - Revisión al cambiar una BR; RQ1
     - 2026-11-28: 55 BR (``check_requirements_model``: «55 BR»), sin cambios por esta reconciliación

**Recuento:** 13 condiciones (11 de la 1.2.1 más RQ12 y RQ13). Por clase: automática integrada 4 (RQ1, RQ2, RQ3, RQ4), automática bajo demanda 0, automática candidata 0, revisión semántica 8 (RQ5, RQ7, RQ8, RQ9, RQ10, RQ11, RQ12, RQ13), evidencia experimental 0, aprobación 1 (RQ6), externa 0.

5. Identidad de FR y BR, requisito de stakeholder y plantilla de FR (1.3.0, §52 a §55)
--------------------------------------------------------------------------------------

Disposiciones de la instrucción 1.3.0. Este apartado asienta lo que obliga; los catálogos, el modelo de productos de trabajo y la plantilla siguen siendo las autoridades de su contenido (§2).

.. _standards-requirements-and-modeling-51-identificadores-de-fr-52:

5.1 Identificadores de FR (§52)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Dirección confirmada:** los FR cualificados tendrán identificadores persistentes asignados, independientes de la posición física de un paso, con la forma del ejemplo ``FR-0001``. La numeración **no** representa:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - No representa
     - Dónde se conserva esa información
   * - Caso de uso de origen
     - Relación ``DERIVES_FROM`` («UC-NN paso S», «UC-NN A<n>») en la trazabilidad
   * - Prioridad
     - Atributo del FR o de su caso de uso
   * - Nivel
     - Jerarquía de requisitos
   * - Posición del paso
     - Atributo de la fuente
   * - Iteración
     - Plan de iteración
   * - Orden de implementación
     - Plan de iteración

Concuerda con los seis criterios de :ref:`FR, §6.1 <requirements-functional-requirements-61-criterios-para-el-identificador>` y con la alternativa (a) de :ref:`FR, §6.2 <requirements-functional-requirements-62-decision-pendiente-formato-del-identificador-canonico>`, que es la autoridad de la identidad de los FR. **Lo que no cambia en la 1.3.0:** los 133 ``FR-NN.S`` preliminares conservan su identidad histórica y su condición preliminar; no se renumeran ni se reconcilian masivamente. Asignar el primer ``FR-0001`` corresponde a la reconciliación semántica del catálogo, fuera de esta instrucción.

.. _standards-requirements-and-modeling-52-criterios-de-identidad-de-una-br-53:

5.2 Criterios de identidad de una BR (§53)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Criterio: ¿cambia el conjunto de situaciones que la regla define, obliga o prohíbe? Las clases coinciden con las del :ref:`modelo de productos, §27.2 <knowledge-base-methodology-work-product-model-272-identidad-de-una-regla-de-negocio-cuando-cambia-su-significado>`:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Cambio
     - Tratamiento
   * - Corrección editorial
     - Conservar la identidad
   * - Aclaración
     - Conservar la identidad
   * - Refinamiento de la misma regla
     - Evaluar la continuidad de la identidad: se conserva si los casos admitidos son los mismos
   * - Cambio sustancial de obligación
     - Evaluar la necesidad de una identidad nueva
   * - Sustitución efectiva
     - Identidad nueva y relación de sustitución (``SUPERSEDES``) con la anterior
   * - División
     - Preservar la correspondencia entre la identidad original y las nuevas
   * - Consolidación
     - Preservar la trazabilidad desde las identidades consolidadas
   * - Retirada
     - Preservar la historia y la autoridad; el identificador no se reutiliza (CM7)

Las 55 BR existentes no cambian como consecuencia de la reorganización documental: trasladarlas o convertirlas a RST es un cambio de ubicación o de formato, no de identidad. Los tres casos históricos que conservaron el identificador con otro significado (BR-07, BR-08 y BR-09, con su versión anterior en «Reglas retiradas») se conservan como están; la elección para los cambios sustanciales futuros entre las alternativas del modelo de productos, §27.2, sigue abierta (:ref:`DN-04 <standards-index-dn-04-aprobacion-de-requisitos-modelado-trazabilidad-y-productos-de-trabajo>`).

5.3 Requisito de stakeholder (§54)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

El contrato metodológico del requisito de stakeholder (:ref:`modelo de productos, §12.3 <knowledge-base-methodology-work-product-model-123-requisito-de-stakeholder>`) se conserva y queda preparado para su aplicación. Su población real surgirá del análisis del negocio y de los interesados; no se inventan instancias para completar una métrica (lo impide ya el campo 6 del contrato y RQ5). La ausencia del catálogo **no bloquea** la transición documental.

5.4 Cualificación de la plantilla de FR (§55)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Cuatro cualificaciones distintas, que no se confunden:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Cualificación
     - Qué demuestra
     - Cómo
     - Estado (2026-11-28)
   * - Metodológica
     - Cada campo de la plantilla corresponde a un campo del contrato del FR y sus vocabularios coinciden con los de sus autoridades
     - Correspondencia campo a campo con el :ref:`modelo de productos, §14.5 <knowledge-base-methodology-work-product-model-145-requisito-funcional>`
     - Hecha en la 1.2.1 (:ref:`plantilla, §1 <standards-templates-functional-requirement-1-campos-obligatorios>`)
   * - Estructural
     - Las reglas de la plantilla deciden cada caso como el contrato
     - Ejemplos, contraejemplos y casos controlados
     - Hecha en la 1.2.1: 14 de 14 casos (:ref:`plantilla, §5 <standards-templates-functional-requirement-5-verificacion>`)
   * - Validación con aplicación real
     - Productos reales conformes a la plantilla
     - Comparación con FR canónicos cuando existan
     - Pendiente: se hará en la reconciliación semántica
   * - Aprobación de instancias
     - Que cada FR concreto rige
     - Decisión del Responsable por FR (RQ6)
     - No aplica todavía: no hay instancias

Con las dos primeras, la plantilla está **suficientemente cualificada para usarse**. La tercera llega después y no es requisito para usarla: exigirla antes crearía una dependencia circular (la plantilla esperaría a los requisitos que sirve para elaborar). El cambio de redacción correspondiente en la plantilla y en el modelo de productos se propone a sus responsables.
