.. _knowledge-base-methodology-work-product-model:

==============================
Modelo de productos de trabajo
==============================

:Responsabilidad: decir qué productos de trabajo necesita ehangor, cuál es la responsabilidad de cada uno, dónde está su autoridad, cuál es su contrato semántico individual y cómo se relacionan.
:Estado: establecido en la instrucción ehangor 1.1.0 (§37 a §39) el 2026-11-27, reconciliando la población de la instrucción con los artefactos que ya existen. Completa también la distinción de productos metodológicos que pedía la instrucción 1.0.0, §20, y que no se había hecho (hallazgo H-18). Ampliado en la 1.1.1 (§64 a §66) en los §6 a §8. Ampliado en la 1.2.0 (§66 a §76) sobre el mismo modelo, sin crear otro: población verificada y organizada por familias (§2 y §9), un contrato individual de 24 campos por tipo (§10 a §18, que sustituyen a la tabla resumen que tenía el §3), diferencias semánticas (§19), cualificación con artefactos reales (§20), métrica de completitud (§21), criterios de calidad de los requisitos (§22) y plantillas derivadas de los contratos (§23). Ampliado en la 1.2.1 (§42 a §49 y §57 a §61): campos desconocidos completados (§11.1, §12.1, §12.4, §14.9) y defectos demostrados corregidos; contratos de requisito de stakeholder (§12.3), de los seis registros de gestión en que se descompone su categoría (§17.6) y de obligación (§17.7); población de 48 tipos; cualificación de cada contrato (§24), vocabularios de estado (§25), ejemplos y contraejemplos (§26), decisiones del Responsable (§27) y métrica de completitud revisada (§21). Ampliado en la 1.4.3 (§96 y §125 a §132) con los niveles de abstracción, la independencia entre problema y solución y la madurez por producto de trabajo (§28). **Ningún contrato está aprobado:** los propone el agente de implementación y los aprueba el Responsable.
:Regla: un producto de trabajo no es un archivo. Puede estar representado por un catálogo, una sección, una tabla generada, una prueba o un mecanismo. Ninguna fila de este modelo crea un documento; donde un producto no existe, se dice y se explica por qué no se crea.
:Decisión de organización (1.2.0): los contratos viven en este documento, una sección por familia y una subsección por tipo, y no en documentos hijos. El documento crece, pero sigue siendo una sola autoridad navegable por sus encabezados (el repositorio ya tiene documentos más largos, como el :doc:`análisis de requisitos </requirements/requirements-analysis>`); repartirlo por familias obligaría a repetir los campos comunes y las reglas de lectura en cada hijo.

.. _knowledge-base-methodology-work-product-model-1-productos-metodologicos:

1. Productos metodológicos
--------------------------

Responden a la pregunta «¿por qué trabajamos así?» y viven en la base de conocimiento. No son requisitos del producto.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Producto
     - Pregunta
     - Autoridad en ehangor
     - Ejemplo
   * - Fundamento conceptual
     - ¿Qué significa?
     - :doc:`knowledge-base/foundations/ </knowledge-base/foundations/requirements-hierarchy>`
     - Requisito, regla, derivación
   * - Metodología
     - ¿Qué enfoque seguimos y por qué?
     - :doc:`Integración de marcos </knowledge-base/methodology/framework-integration>`, :doc:`GRAPPLE </knowledge-base/methodology/grapple>`, esta carpeta
     - Investigación externa
   * - Técnica
     - ¿Con qué mecanismo analizamos?
     - Integración de marcos (técnicas de BABOK con su número)
     - Análisis de reglas (BABOK 10.9)
   * - Proceso
     - ¿Qué actividades producen valor?
     - :doc:`Modelo de procesos </analysis/processes>` (del producto); :doc:`caso de desarrollo </engineering/development-case>` (del proyecto)
     - P2 operar la cola
   * - Procedimiento
     - ¿Cómo se hace una actividad?
     - Procedimientos de ``engineering/``; secuencias de pasos de las metodologías
     - :doc:`Actualizar yt-dlp </engineering/yt-dlp-update-procedure>`
   * - Modelo
     - ¿Cómo representamos el conocimiento?
     - ``analysis/``, diseño
     - Modelo conceptual
   * - Plantilla
     - ¿Cómo estructuramos un artefacto?
     - :doc:`Plantillas metodológicas </standards/templates/index>`, derivadas de los contratos de este modelo (§23). Donde no hay plantilla, la estructura la fija el propio catálogo o su verificador
     - :doc:`Plantilla de caso de uso </standards/templates/use-case>`
   * - Matriz
     - ¿Qué relaciones existen?
     - Tablas generadas entre marcas ``<!-- …:start -->``
     - Matriz de trazabilidad
   * - Criterio
     - ¿Cómo evaluamos la calidad?
     - Criterios de cada contrato (campos 14 y 15, §10 a §18); criterios de los requisitos (§22); criterios de cualificación de :doc:`verificadores </quality/verification-model>` y de :ref:`FR <requirements-functional-requirements-4-cualificacion-preliminar-110>`
     - Atomicidad de un FR
   * - Evidencia
     - ¿Qué demuestra el resultado?
     - ``quality/experiments/``, resultados de campañas, salidas de pruebas
     - Búsquedas de ausencia

**Plantillas.** La referencia ``kaupamex-docs`` separa plantillas (``normativa/estandares/plantillas/``) de productos, y sus productos reales se apartan de ellas (:ref:`análisis, §9 <knowledge-base-research-kaupamex-analysis-9-plantillas-frente-a-productos-reales-110>`). ehangor no crea plantillas vacías: cada plantilla se deriva de un contrato de este modelo, nombra su contrato, sus campos obligatorios y un ejemplo real, y dice cómo se comprueba que los productos la siguen (§23). Las plantillas de presentación de Sphinx (``_templates/``) son otra responsabilidad y no se mezclan con estas (:ref:`estrategia documental, §10 <engineering-documentation-strategy-10-plantillas-111-47>`).

.. _knowledge-base-methodology-work-product-model-2-poblacion-reconciliada:

2. Población reconciliada
-------------------------

Población verificada en la 1.2.0 (§66 y §67) y organizada por las familias de la instrucción, con una familia más, **Conocimiento**, para la investigación externa, que no cabía en ninguna de las siete. El método, las diferencias con la población anterior de 29 tipos y lo que no se considera un tipo están en el §9. **En la 1.2.1 (§43) la población pasa de 43 a 48 tipos:** «Registros de gestión» agrupaba productos con autoridades, ciclos de vida y criterios distintos y se descompone en seis tipos (§17.6), sin que cambie ningún artefacto.

Estados de la columna «Situación»: **existe** (con autoridad e identificador), **parcial** (existe sin alguno de sus elementos), **clasificación** (no tiene catálogo propio: es una categoría de artefactos de otro tipo), **no existe** (y la razón por la que no se crea ahora). «Nuevo» marca los tipos que la población de 29 no tenía.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Familia
     - Producto
     - Situación
     - Representación en ehangor
     - Identidad
     - Contrato
   * - Negocio
     - Objetivo de negocio
     - Existe (5 candidatos)
     - :doc:`Objetivos de negocio </business/business-objectives>`
     - ``OBJ-NN``
     - §11.1
   * - Negocio
     - Propuesta de valor
     - Existe en dos formulaciones (§20)
     - :ref:`Modelo de negocio, §2 <business-business-model-and-case-2-modelo-de-negocio>` (aprobada); posicionamiento en la :ref:`visión, §2 <product-vision-2-posicionamiento>`
     - Sin identificador
     - §11.2
   * - Negocio
     - Modelo de negocio
     - Existe
     - :ref:`Modelo y caso de negocio, §2 <business-business-model-and-case-2-modelo-de-negocio>`
     - Sin identificador
     - §11.3
   * - Negocio
     - Modelo comercial
     - Existe
     - Mismo documento, §3; decisiones D-25 a D-28
     - ``D-n`` para lo pendiente
     - §11.4
   * - Negocio
     - Caso de negocio
     - Existe (nuevo)
     - Mismo documento, :ref:`§8 <business-business-model-and-case-8-caso-de-negocio>`
     - Sin identificador
     - §11.5
   * - Stakeholders
     - Interesado
     - Existe (1.4.0; antes, parcial)
     - :ref:`Interesados y necesidades, §2 <business-stakeholders-and-needs-2-interesados>`; la visión, §4, los resume
     - ``SH-NN``
     - §12.1
   * - Stakeholders
     - Necesidad de interesado
     - Existe (1.4.0; antes, parcial)
     - :ref:`Interesados y necesidades, §4 <business-stakeholders-and-needs-4-necesidades>`
     - ``NEED-NN``
     - §12.2
   * - Stakeholders
     - Requisito de stakeholder
     - Existe (1.4.0; no existía hasta la 1.3.0)
     - :doc:`Requisitos de stakeholder </requirements/stakeholder-requirements>`: 7 candidatos, creados por la instrucción 1.4.0, §106 (§27.3), sin elicitación con interesados
     - ``StReq-NN``
     - §12.3
   * - Stakeholders
     - Actor
     - Existe
     - :ref:`Modelo de casos de uso, §1 <requirements-use-case-model-1-actores>` (autoridad) y :doc:`modelo de actores </analysis/actors>`
     - Por nombre
     - §12.4
   * - Análisis
     - Contexto del sistema
     - Existe
     - :doc:`Contexto del sistema </analysis/system-context>`
     - —
     - §13.1
   * - Análisis
     - Proceso de negocio
     - Existe
     - :doc:`Procesos </analysis/processes>`
     - ``P1`` a ``P6``
     - §13.2
   * - Análisis
     - Capacidad
     - Existe
     - :doc:`Capacidades </analysis/capabilities>`
     - ``C01`` a ``C18``
     - §13.3
   * - Análisis
     - Modelo de dominio
     - Existe
     - :doc:`Modelo conceptual </analysis/domain-model>`
     - Conceptos por nombre; ambigüedades ``A-NN``
     - §13.4
   * - Análisis
     - Diccionario del modelo
     - Existe
     - :ref:`Diccionario del dominio <analysis-domain-dictionary>` (significado, desde la 1.4.0); el :doc:`vocabulario </architecture/design-vocabulary>` conserva los identificadores y los términos de diseño
     - Término
     - §13.5
   * - Análisis
     - Modelo de estado
     - Parcial
     - :ref:`Comportamiento, §1 <analysis-behavior-models-1-modelos-de-estados>`: 2 modelos y 3 brechas (G-01 a G-03)
     - Por nombre
     - §13.6
   * - Análisis
     - Modelo de interacción
     - Parcial
     - :ref:`Comportamiento, §2 <analysis-behavior-models-2-modelos-de-interaccion>`: 6 secuencias, 1 brecha (G-04)
     - Por nombre
     - §13.7
   * - Requisitos
     - BR
     - Existe
     - :doc:`Reglas de negocio </requirements/business-rules>`
     - ``BR-NN``
     - §14.1
   * - Requisitos
     - Parámetro de regla
     - Existe (nuevo)
     - :ref:`Reglas de negocio, §3 <requirements-business-rules-3-parametros>`
     - Clave de configuración
     - §14.2
   * - Requisitos
     - BReq
     - Existe (candidatos)
     - :doc:`Requisitos de negocio </requirements/business-requirements>`
     - ``BReq-NN``
     - §14.3
   * - Requisitos
     - UC
     - Existe
     - :doc:`Modelo </requirements/use-case-model>` y especificaciones
     - ``UC-NN``; flujos ``UC-NN A<n>``, ``E<n>``
     - §14.4
   * - Requisitos
     - FR
     - Existe (preliminar)
     - :doc:`Requisitos funcionales </requirements/functional-requirements>`, generado
     - ``FR-NN.S`` (histórico, posicional)
     - §14.5
   * - Requisitos
     - SUP
     - Existe
     - :doc:`Especificación suplementaria </requirements/supplementary-specification>`
     - ``SUP-<letra>NN``
     - §14.6
   * - Requisitos
     - RNF
     - Clasificación
     - SUP clasificados como RNF en la :ref:`clasificación <requirements-requirements-classification-3-requisitos-suplementarios>`
     - El del SUP
     - §14.7
   * - Requisitos
     - Restricción
     - Clasificación
     - SUP de restricción (``SUP-C…``), BR de restricción, ADR
     - El del artefacto
     - §14.8
   * - Requisitos
     - Condición de fallo
     - Existe (nuevo)
     - :doc:`Catálogo de condiciones de fallo </requirements/failure-conditions>`
     - Nombre de la condición y valor de ``FailureReason``
     - §14.9
   * - Gobernanza
     - Decisión de análisis
     - Existe
     - :ref:`Análisis, §9 <requirements-requirements-analysis-9-decisiones>` y :ref:`registro de decisiones <project-management-governance-8-registro-de-decisiones>`
     - ``D-n``
     - §15.1
   * - Gobernanza
     - Decisión de arquitectura
     - Existe (separada de la anterior)
     - :doc:`Registro de ADR </architecture/decisions/index>`
     - ``ADR-NNNN``
     - §15.2
   * - Gobernanza
     - Solicitud de cambio
     - Existe
     - :ref:`Registro de solicitudes y hallazgos <requirements-traceability-6-solicitudes-de-cambio-y-hallazgos>`
     - ``S-NN``
     - §15.3
   * - Gobernanza
     - Riesgo
     - Existe
     - :doc:`Lista de riesgos </project-management/risk-list>`
     - ``R-NN``
     - §15.4
   * - Gobernanza
     - Hallazgo
     - Existe
     - Mismo registro que las solicitudes; brechas y ambigüedades en sus modelos
     - ``H-NN``, ``G-NN``, ``A-NN``
     - §15.5
   * - Calidad
     - Criterio de aceptación
     - Existe
     - Sección de cada UC (137)
     - ``UC-NN`` + número
     - §16.1
   * - Calidad
     - Realización
     - Existe
     - :ref:`Diseño, Parte 3, §12 <architecture-03-target-architecture-and-evolution-12-realizacion-de-los-26-casos-de-uso>`, tabla generada
     - Por UC
     - §16.2
   * - Calidad
     - Prueba
     - Existe
     - ``tests/``
     - Nombre de la prueba
     - §16.3
   * - Calidad
     - Experimento
     - Existe (separado de la evidencia)
     - :doc:`quality/experiments/ </quality/index>` (documento y script)
     - Nombre del experimento (T33…)
     - §16.4
   * - Calidad
     - Evidencia
     - Existe
     - Salidas versionadas de experimentos y cierres; :doc:`resultados de T42 </project-management/t42-results>`
     - Ruta
     - §16.5
   * - Gestión
     - Plan de iteración
     - Existe (nuevo)
     - :doc:`Planes de E1, E2 y E3 </project-management/iteration-plan-e3>`
     - Iteración ``E<n>``; unidades ``U<n>``
     - §17.1
   * - Gestión
     - Hoja de ruta
     - Existe (nuevo)
     - :doc:`Hoja de ruta del producto </product/product-roadmap>`
     - Horizontes ``H<n>``
     - §17.2
   * - Gestión
     - Línea base
     - Existe (nuevo)
     - :ref:`Gobierno, §6 <project-management-governance-6-lineas-base>`; :ref:`hoja de ruta, §6 <product-product-roadmap-6-lineas-base-del-producto>`
     - Nombre de la línea base
     - §17.3
   * - Gestión
     - Plan de continuidad
     - Existe (nuevo)
     - :doc:`Plan de continuidad </project-management/continuity-plan>`
     - —
     - §17.4
   * - Gestión
     - Registro histórico
     - Existe (nuevo)
     - ``project-management/succession/``, registros de cierre en ``quality/experiments/``
     - Ruta con la ejecución en el nombre
     - §17.5
   * - Gestión
     - Supuesto
     - Existe (1.2.1, de «Registros de gestión»)
     - :ref:`Gobierno, §7.1 <project-management-governance-71-supuestos>`
     - Por fila, sin identificador
     - §17.6.1
   * - Gestión
     - Incidencia
     - Existe (1.2.1, ídem)
     - :ref:`Gobierno, §7.2 <project-management-governance-72-incidencias>`
     - Por fila, sin identificador
     - §17.6.2
   * - Gestión
     - Registro de cambios
     - Existe (1.2.1, ídem)
     - :ref:`Gobierno, §7.3 <project-management-governance-73-cambios>`
     - Por fila e instrucción, sin identificador
     - §17.6.3
   * - Gestión
     - Lección aprendida
     - Existe (1.2.1, ídem)
     - :ref:`Gobierno, §7.4 <project-management-governance-74-lecciones-aprendidas>`
     - Por fila, sin identificador
     - §17.6.4
   * - Gestión
     - Registro de ramas
     - Existe (1.2.1, nuevo)
     - :doc:`Registro de ramas </project-management/repository-branches>`
     - Nombre de la rama y SHA final
     - §17.6.5
   * - Gestión
     - Registro de ejecuciones
     - Existe (1.2.1, nuevo)
     - :doc:`project-management/execution-register.md </project-management/execution-register>`, establecido en la 1.2.1 por otra responsabilidad (en la rama de trabajo desde ``611bb27``)
     - ``RUN-<versión>``
     - §17.6.6
   * - Gestión
     - Obligación de una instrucción
     - Existe (nuevo)
     - :doc:`Matriz de cumplimiento </project-management/compliance-matrix>`
     - ``I<instrucción>-<sección>[letra]``
     - §17.7
   * - Conocimiento
     - Investigación externa
     - Existe (nuevo)
     - ``knowledge-base/research/``, gobernada por la :doc:`metodología de investigación externa </knowledge-base/methodology/external-research>`
     - Ruta del análisis
     - §18.1

.. _knowledge-base-methodology-work-product-model-3-contratos:

3. Contratos
------------

Campos comunes a todos los contratos. Cada contrato individual (§10 a §18) los cita cuando se aplican sin cambios y dice lo que añade o lo que se aparta:

- **Autoridad de aprobación:** el Responsable del proyecto aprueba BR, BReq, UC, SUP, decisiones y objetivos. El agente de implementación propone, deriva y verifica; nunca aprueba.
- **Actualización:** se edita el artefacto canónico con su identificador; los derivados (matrices, catálogo de FR) se regeneran con ``check_requirements_model.py --write``, nunca a mano.
- **Retirada:** el identificador no se reutiliza ni se borra; el artefacto pasa a «retirado» o «sustituido» y conserva su historia (``SUPERSEDES``).
- **Fecha de comprobación:** en el encabezado «Estado» del documento.

La tabla resumen que este apartado tenía desde la 1.1.0 (una fila por producto, con definición, nivel, entradas, estados, relaciones, criterios, evidencia y plantilla) se sustituyó en la 1.2.0 por los contratos individuales: cada celda se revisó al escribir el contrato del tipo y las correcciones están en el §19.3. La tabla anterior se conserva en la historia de Git del documento.

4. Relaciones
-------------

Las relaciones entre productos están en :doc:`relaciones semánticas </knowledge-base/traceability/semantic-relations>`. Solo son obligatorias las que ya comprueba un verificador (campos 11 y 12 de cada contrato, marcadas «verificada»). No se imponen otras relaciones obligatorias sin fundamento semántico: un SUP no tiene que citar un UC, y una fuente puede no originar requisitos.

.. _knowledge-base-methodology-work-product-model-5-limites:

5. Límites
----------

- Las relaciones obligatorias nuevas requieren un verificador con pruebas antes de declararse.
- El producto «Requisito de stakeholder» tiene catálogo desde la 1.4.0 (:doc:`requisitos de stakeholder </requirements/stakeholder-requirements>`), creado por la instrucción 1.4.0, §106, que resolvió la decisión del §27.3; se creó sin elicitación con interesados, lo que condiciona su validación. En la 1.2.1 tenía contrato (§12.3) y no catálogo.
- Los criterios de calidad de BR, BReq y SUP no tienen todavía un verificador semántico: se revisan al cambiar el artefacto (§22).
- Los contratos de los §10 a §18 están **elaborados y no aprobados**. Un contrato no cambia ningún artefacto: donde un artefacto real no lo cumple, se registra en el §20 y no se corrige el artefacto en esta instrucción.

.. _knowledge-base-methodology-work-product-model-6-contraste-con-las-fuentes-investigadas-111-64:

6. Contraste con las fuentes investigadas (1.1.1, §64)
------------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Fuente
     - Lo que confirma del modelo
     - Lo que cambia o añade
     - Lo que no se adopta
   * - Kaupamex (:doc:`análisis </knowledge-base/research/kaupamex-analysis>`)
     - Jerarquía principio → estándar → procedimiento; cadena fundamento → … → evidencia; plantillas separadas de productos
     - El discriminador «¿sobrevive a la ejecución que lo produjo?» para separar canónicos de registros (:ref:`gestión de configuración, §5 <standards-configuration-management-5-registros-historicos-55-y-56>`)
     - La «versión nueva al lado», que contradice la identidad persistente; el vocabulario de estados sin control
   * - BABOK v3 (:ref:`§12 <knowledge-base-methodology-framework-integration-12-babok-v3-ciclo-de-vida-de-los-requisitos-111-26>`)
     - Requisitos con atributos, trazabilidad con tipos de relación limitados
     - Mantenimiento, evaluación de cambios con impacto y aprobación registrada como condiciones de cambio y retirada (§7)
     - —
   * - PMBOK 8 (:ref:`§13 <knowledge-base-methodology-framework-integration-13-pmbok-8-configuracion-cambios-conocimiento-y-cierre-111-27>`)
     - Producto de trabajo y entregable como conceptos distintos
     - Línea base = versión **aprobada**; elemento de configuración
     - Reglas de nombres: PMBOK no las da
   * - GRAPPLE y UML (:ref:`§14 <knowledge-base-methodology-framework-integration-14-uml-en-24-horas-parte-ii-y-grapple-111-28>`)
     - Cada acción produce un producto de trabajo con un responsable
     - Multiplicidades en el modelo de dominio donde el dominio las fija
     - Mezclar dispositivo y pasos en los casos de uso (contraejemplo del libro)
   * - RUP
     - Caso de desarrollo e iteraciones (conocimiento documentado)
     - —
     - Nada nuevo: fuente no disponible
   * - Thyrox (:ref:`análisis, §9 <knowledge-base-research-thyrox-analysis-9-mecanismos-priorizados-111-33>`)
     - La evidencia citada debe existir y estar versionada
     - «Candidato, no veredicto» para estados declarados que pueden haber caducado
     - Sus mecanismos como dependencia: descartado por la 1.2.0, §18 (Thyrox es referencia, no proveedor; la 1.1.1 lo dejó como decisión pendiente)
   * - Sphinx (:doc:`análisis </knowledge-base/research/sphinx-analysis>`)
     - Autoridad única incluida, no copiada (``CHANGES.rst``, ``AUTHORS.rst``)
     - Registro vivo sin versión frente a registros cerrados con versión
     - Su tema y su lista de excepciones

7. Campos del contrato semántico (1.1.1, §65)
---------------------------------------------

La 1.1.1 fijó dónde vivía cada campo. Desde la 1.2.0 todos viven en el contrato individual de cada tipo (§10 a §18), con la numeración del §10; esta tabla conserva la regla común de cada campo.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Dónde se fija
     - Regla común
   * - Definición, propósito, responsabilidad
     - Campos 1 a 3
     - Un producto, una responsabilidad
   * - Nivel de abstracción
     - Campo 4
     - Nivel de abstracción, no de descomposición (§8)
   * - Entradas y salidas
     - Campos 6 y 7
     - —
   * - Relaciones
     - Campos 11 y 12 y :ref:`relaciones, §5 <knowledge-base-traceability-semantic-relations-5-cualificacion-de-las-relaciones-111>`
     - Solo las marcadas «verificada» se comprueban
   * - Identidad
     - Campo 8 y columna «Identidad» del §2
     - Identificador asignado y no reutilizado; la posición no forma parte de la identidad (:ref:`FR, §6 <requirements-functional-requirements-6-identidad-de-los-requisitos-111>`)
   * - Estados
     - Campos 9 y 10
     - Vocabulario fijo de su catálogo, **medido** en el catálogo real
   * - Autoridad
     - Campo 5
     - Una por producto; las vistas se generan
   * - Criterios de calidad
     - Campo 14
     - Propiedades del artefacto (atómico, medible)
   * - Criterios de aceptación
     - Campo 15
     - Condición para aprobarlo: **la decisión del Responsable** sobre un artefacto que cumple sus criterios de calidad
   * - Evidencia mínima
     - Campo 16
     - —
   * - Condiciones de cambio
     - Campo 17; común: solicitud ``S-n`` con impacto para un artefacto aprobado (BABOK 5.4)
     - Ver :ref:`gestión de configuración, §6 <standards-configuration-management-6-criterios-de-gestion-de-configuracion-57>`
   * - Condiciones de sustitución y de retirada
     - Campos 18 y 19; común (§3): el identificador se conserva con estado retirado o sustituido y su motivo
     - —

Un producto **no** se considera cualificado por tener una plantilla, ni por pasar un verificador estructural: lo está cuando cada campo de su contrato tiene valor, el contrato se aplicó a artefactos reales (§20) y su autoridad lo aprobó.

.. _knowledge-base-methodology-work-product-model-8-diferenciacion-de-conceptos-111-66:

8. Diferenciación de conceptos (1.1.1, §66)
-------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Concepto
     - Qué es en ehangor
     - Qué no es
     - Categoría o nivel
   * - Business Objective
     - Apuesta medible del negocio (``OBJ-NN``)
     - Un requisito: puede fallar sin que el producto incumpla nada
     - Fuera de la jerarquía
   * - Stakeholder Need
     - Necesidad de un interesado, en la visión
     - Un artefacto con identificador: no existe catálogo
     - Problema
   * - Business Requirement
     - Lo que el negocio necesita del producto (``BReq-NN``)
     - Una regla de negocio
     - Categoría y nivel 2
   * - Business Rule
     - Directiva del negocio, independiente del sistema (``BR-NN``)
     - Un requisito del sistema: existe sin él
     - **Categoría**; nivel 1 solo en el eje de abstracción
   * - Stakeholder Requirement
     - ``StReq-NN`` (:doc:`catálogo </requirements/stakeholder-requirements>`, 1.4.0); contrato en el §12.3. Hasta la 1.3.0 no existía como artefacto
     - Las necesidades de la visión ni un BReq
     - Requisito, entre BReq y solución
   * - Use Case
     - Objetivo de un actor con su interacción (``UC-NN``)
     - Un requisito funcional: es un modelo que contiene obligaciones
     - Modelo, nivel 3
   * - Functional Requirement
     - Obligación funcional del sistema
     - Un paso copiado (hoy lo es: :ref:`FR, §5.1 <requirements-functional-requirements-51-que-hace-hoy-el-generador-y-que-no-68>`)
     - **Categoría**; derivado de UC
   * - Non-functional Requirement
     - Atributo de calidad
     - Un catálogo propio: es una clasificación de SUP
     - Categoría
   * - Supplementary Requirement
     - Requisito transversal (``SUP-…``): RNF, restricciones, funciones transversales
     - Un sinónimo de RNF
     - Contenedor de varias categorías
   * - Constraint
     - Limita alternativas (``SUP-C``, BR de restricción, ADR)
     - Una obligación funcional
     - Categoría, en tres catálogos
   * - Capability
     - Aptitud del producto (``C01`` a ``C18``)
     - Un componente
     - Análisis
   * - Acceptance Criterion
     - Condición verificable de satisfacción de un UC
     - El criterio de aceptación de un **producto de trabajo** (§7)
     - Dentro del UC
   * - Realization
     - Correspondencia del requisito con la solución
     - Evidencia de que funciona
     - Diseño
   * - Verification
     - Comprobación de que se cumple
     - Evidencia en una fecha y un entorno
     - Verificación
   * - Evidence
     - Resultado fechado y reproducible
     - Una prueba que protege el comportamiento
     - Verificación

La 1.2.0 profundiza esta tabla en el §19 y añade la noción que faltaba (*Test*).

**Contradicciones y diferencias encontradas en las definiciones existentes:**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Contradicción
     - Dónde
     - Resolución propuesta
   * - C1. La tabla de «Niveles» de la :ref:`jerarquía <knowledge-base-foundations-requirements-hierarchy-2-niveles>` numera BR, BReq, UC y FR del 1 al 4, y el §3 de este modelo los llamaba «Requisito, nivel 1…4». BR y FR son **categorías**; UC es un modelo; solo el eje de abstracción les da un número. La propia jerarquía (§3) dice que nada se ubica por su nivel numérico
     - Jerarquía, §2; modelo, §3
     - Leer «nivel» como nivel de abstracción y no como nivel de descomposición; la descomposición la expresan las relaciones (``DERIVES_FROM``, ``refines``). **Corregida en la 1.2.0** en la jerarquía, §2, y en el campo 4 de cada contrato
   * - C2. ``DERIVES_FROM`` figuraba como N : 1
     - Relaciones, §1
     - Corregida a N : N (:ref:`relaciones, §5 <knowledge-base-traceability-semantic-relations-5-cualificacion-de-las-relaciones-111>`)
   * - C3. El §3 de FR se llama «Catálogo» y es una vista generada
     - FR, §3
     - Registrada en :ref:`FR, §7 <requirements-functional-requirements-7-autoridad-del-catalogo-111>`
   * - C4. El identificador de FR y el de criterio de aceptación («``UC-NN`` + número») dependen de la posición
     - §2
     - :ref:`FR, §6 <requirements-functional-requirements-6-identidad-de-los-requisitos-111>`
   * - C5. «Criterio de aceptación» nombra dos cosas: el de un UC (condición del comportamiento) y el de un producto de trabajo (condición para aprobarlo)
     - §3 y §7
     - Distinguidos en el §7 y en la tabla anterior
   * - C6. La guía de COSMIC sobre requisitos no funcionales (v1.0a, 2015, capítulo 2, en el corpus de la referencia) llama «no funcional» a **todo** requisito que no sea funcional del usuario, en tres clases: de calidad, del entorno y técnicos, y separa los requisitos y restricciones **del proyecto**. ehangor llama RNF solo a los atributos de calidad y «restricción» a lo técnico y lo del entorno
     - Jerarquía, §2; clasificación de SUP
     - Diferencia de vocabulario, no de contenido: los SUP ya separan las tres clases. Se conserva el vocabulario de ehangor y se registra la correspondencia. Según la misma guía, solo los requisitos de calidad pueden evolucionar total o parcialmente a requisitos funcionales; es el caso 9 del :ref:`procedimiento de FR <requirements-functional-requirements-54-casos-de-cualificacion-71>`

.. _knowledge-base-methodology-work-product-model-9-verificacion-de-la-poblacion:

9. Verificación de la población
-------------------------------

Instrucción ehangor 1.2.0, §66 y §67, 2026-11-27.

**Método.** Se partió de los 29 tipos del §2 de la 1.1.1 y se recorrió cada documento de ``docs/source/`` fuera del material de terceros buscando artefactos con identificador propio, estados propios o una responsabilidad que ningún tipo cubría. Los estados de los catálogos se midieron leyendo los catálogos con expresiones regulares sobre las tablas y los campos (``- **Estado:**``, marcas ``[estado: …]``, columnas «Estado»); las cifras de este modelo citan el catálogo del que salen y se pueden repetir contando las filas de esas tablas.

**Resultado: 43 tipos**, frente a 29. No se forzó la cifra:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Cambio
     - Tipos
     - Motivo
   * - Añadidos por existir con responsabilidad propia y sin tipo
     - Caso de negocio; Necesidad de interesado; Parámetro de regla; Condición de fallo; Plan de iteración; Hoja de ruta; Línea base; Plan de continuidad; Registro histórico; Registros de gestión; Obligación; Investigación externa
     - Cada uno tiene una representación real (columna «Representación» del §2) y una responsabilidad que no es la de ningún otro tipo. Ejemplos: un parámetro (``retries``) tiene clave, valor, evidencia y estado propios, distintos de la regla BR-07 que lo usa; una condición de fallo tiene causa, alcance, temporalidad y valor de ``FailureReason``
   * - Separados de un tipo existente
     - Decisión de arquitectura (de «Decisión»); Experimento (de «Evidencia»)
     - Distinta autoridad, identidad y vocabulario de estados: ``D-n`` se aprueba en el registro de decisiones con «Aprobada, Pendiente, Sustituida»; un ADR se acepta en su archivo con «Aceptada, Propuesta, Reemplazada». Un experimento es un procedimiento diseñado para una pregunta; la evidencia es su resultado fechado
   * - Sin cambios
     - Los otros 27
     - —

**Lo que no se considera un tipo** (y dónde queda su contrato):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Artefacto
     - Por qué no es un tipo
     - Dónde queda
   * - Flujo alternativo o de excepción (``UC-NN A<n>``, ``E<n>``)
     - Tiene identidad y estado propios, pero no existe sin su UC: es una parte del caso de uso
     - Contrato del UC (§14.4), campos 8 a 10
   * - Escenario de prueba
     - Sección obligatoria de cada especificación de UC
     - Contrato del UC
   * - Unidad de planificación ``U<n>`` y horizonte ``H<n>``
     - Partes del plan de iteración y de la hoja de ruta
     - §17.1 y §17.2
   * - Brecha ``G-NN`` y ambigüedad ``A-NN``
     - Hallazgos que viven en el modelo que los detecta
     - §15.5
   * - ``VUC-NN`` y ``VBR-NN``
     - Casos de uso y reglas del sistema de validación, no del producto: instancias de los tipos UC y BR con otro sujeto
     - §14.1 y §14.4
   * - Supuesto, incidencia, cambio, lección aprendida
     - Hasta la 1.2.0, clases de los registros de gestión; desde la 1.2.1, tipos propios (§17.6.1 a §17.6.4)
     - §17.6
   * - Registro de hallazgos, registro de decisiones
     - Representación física de los tipos Hallazgo y Decisión de análisis, no tipos propios (§17.6)
     - §15.5 y §15.1
   * - Verificador (``check_requirements_model.py``, ``run_checks.py``)
     - Es un mecanismo de ingeniería, no un producto del análisis
     - :doc:`Modelo de verificación </quality/verification-model>` y el contrato de mecanismos de la instrucción (§34)
   * - Matriz de trazabilidad, matriz de completitud
     - Vistas generadas (producto metodológico «Matriz», §1)
     - :ref:`FR, §7 <requirements-functional-requirements-7-autoridad-del-catalogo-111>`

**Estados medidos** (2026-11-27, catálogos de la rama):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Catálogo
     - Población
     - Estados encontrados
     - Observación
   * - Especificaciones de UC (campo «Estado»)
     - 41 especificaciones; 2 retirados más en el modelo (UC-12, UC-13)
     - aceptado 38, candidato 3; retirado 2
     - Vocabulario controlado y verificado
   * - Flujos (``[estado: …]``)
     - 310 alternativos, 86 de excepción
     - Alternativos: ausente 246, implementado 58, defecto 2, divergente 2, parcial 2. Excepción: ausente 72, implementado 14. 4 condicionados, 72 propuestos
     - Vocabulario controlado y verificado
   * - Criterios de aceptación
     - 137 elementos numerados en 41 especificaciones
     - Sin estado propio
     - —
   * - BR (``business-rules.md``)
     - 55 vigentes en tablas, 2 filas retiradas, 4 ``VBR``
     - Por sección: vigentes 10, aprobadas sin implementar 45, retiradas 2, propuestas 0. Columna «Estado» del §2: «Aprobada» 43, «Aprobada en su orientación» 1, un valor libre 1
     - El estado lo da la **sección**, y además una columna solo en el §2
   * - Parámetros de regla
     - Filas del §3 de reglas
     - «Pendiente», «Pendiente de medición», «Propuesta» y variantes con texto
     - Sin vocabulario declarado
   * - SUP
     - 76 filas
     - 30 sin marca (vigentes), 46 con una marca en negrita al empezar el texto, con **13 grafías distintas que corresponden a 11 valores** («Aceptado, sin implementar» 28, con y sin dos puntos; «Aceptado (2.6.0), sin implementar» 7; «Pendiente de medición» 3 con dos grafías; «Propuesto (2.7.0), pendiente de aprobación» 1; …)
     - Vocabulario no controlado; el verificador solo busca palabras como «sin implementar» o «propuesto»
   * - Decisiones (registro)
     - 28
     - Aprobada 24, Pendiente 4
     - Vocabulario controlado y verificado; en el análisis, D-22 a D-24 dicen «resuelta» (§20)
   * - ADR
     - 38
     - Aceptada 31, Orientación aceptada 2, Reemplazada 2, Propuesta 3 (con tres grafías)
     - Sin verificador de estados
   * - Riesgos (tabla principal)
     - 42
     - Empiezan por «Abierto» 25, «Mitigado» 8 (3 «Mitigado (Linux)»), «Cerrado» 5 (tres con calificación), «Defecto» 2, «Divergencia» 1, «Condicionado» 1
     - La lista declara cuatro estados; la columna mezcla el estado con la clasificación (defecto, divergencia)
   * - Solicitudes y hallazgos
     - 3 ``S``, 31 ``H``
     - Columna «Tipo» con 13 valores distintos, 12 en las filas ``H`` («Hallazgo» 14, «Defecto (documentación)» 5, «Solicitud de cambio» 3, …, «Requisito candidato» 1, «Trabajo pendiente» 1, «Riesgo» 1)
     - Vocabulario no controlado
   * - Objetivos y BReq
     - 5 y 7
     - Candidato
     - —
   * - Realización (tabla ``uc-realization``)
     - 41
     - Definido 24, Condicionado 10, Realizado 4, Candidato 3
     - Vocabulario controlado y verificado

.. _knowledge-base-methodology-work-product-model-10-contratos-individuales-como-leerlos:

10. Contratos individuales: cómo leerlos
----------------------------------------

Instrucción ehangor 1.2.0, §68. Cada tipo tiene una subsección con sus 24 campos, siempre en este orden y con este número:

1. Definición · 2. Propósito · 3. Responsabilidad (quién lo elabora y quién responde por él) · 4. Nivel de abstracción · 5. Autoridad · 6. Entradas válidas · 7. Salidas · 8. Identidad · 9. Estados (medidos) · 10. Transiciones · 11. Relaciones entrantes · 12. Relaciones salientes · 13. Restricciones · 14. Criterios de calidad · 15. Criterios de aceptación · 16. Evidencia mínima · 17. Condiciones de modificación · 18. Condiciones de sustitución · 19. Condiciones de retirada · 20. Plantilla aplicable · 21. Ejemplo real · 22. Contraejemplo · 23. Mecanismo de revisión · 24. Mecanismo de verificación.

Convenciones:

- **«Común (§3)»** remite a la regla común sin cambios; solo se usa cuando el tipo no añade nada. Lo que el tipo añade se escribe a continuación.
- **«No aplica»** dice que el campo no tiene sentido para el tipo, con el motivo. **«Desconocido»** dice que el campo tiene sentido y su valor no se ha establecido: un contrato con un campo desconocido está **incompleto** y el tipo no se declara cualificado (§21).
- Las relaciones van con su nombre del :doc:`catálogo de relaciones </knowledge-base/traceability/semantic-relations>`; «verificada» marca las que comprueba hoy ``check_requirements_model.py``.
- El ejemplo y el contraejemplo son artefactos reales con su ruta e identificador; el contraejemplo es un artefacto real que **no** pertenece al tipo o que lo incumple, con el motivo.

11. Familia Negocio
-------------------

11.1 Objetivo de negocio
~~~~~~~~~~~~~~~~~~~~~~~~

1. **Definición:** apuesta del negocio sobre un resultado de valor, con la medida que dirá si se logró.
2. **Propósito:** justificar los BReq y permitir juzgar el producto por resultados y no por casos de uso completados.
3. **Responsabilidad:** lo propone el agente a partir de la visión y del modelo de negocio; responde por él el Responsable (Gestión del producto).
4. **Nivel:** negocio, por encima de la jerarquía de requisitos (:ref:`jerarquía, §4 <knowledge-base-foundations-requirements-hierarchy-4-objetivos-de-negocio-por-encima-de-la-jerarquia>`).
5. **Autoridad:** :doc:`objetivos de negocio, §1 </business/business-objectives>`.
6. **Entradas válidas:** visión (problema y criterios de éxito), modelo de negocio, decisiones comerciales aprobadas. No lo es una necesidad técnica ni un caso de uso.
7. **Salidas:** BReq justificados (columna «Justificado por» de los BReq).
8. **Identidad:** ``OBJ-NN`` asignado, no reutilizable.
9. **Estados:** candidato (los 5). El catálogo no declara otros; la aprobación está prevista («Aprobación pendiente», §3 del catálogo).
10. **Transiciones:** candidato → aprobado por decisión del Responsable, que fija enunciado, medida y horizonte de revisión (§3 del catálogo). Aprobado → evaluado al vencer su horizonte, con el resultado de la medida («logrado» o «no logrado»), que se conserva: el fallo de un objetivo es información (:ref:`jerarquía, §4 <knowledge-base-foundations-requirements-hierarchy-4-objetivos-de-negocio-por-encima-de-la-jerarquia>`) y no se borra. Candidato o aprobado → retirado (común, §3) cuando el Responsable abandona la apuesta, con el motivo. «Evaluado» y «retirado» son propuesta de este contrato (1.2.1): el catálogo solo usa «Candidato».
11. **Relaciones entrantes:** ``INFLUENCES`` desde BR: relación posible sin lugar de declaración ni instancias (:ref:`relaciones, §6 <knowledge-base-traceability-semantic-relations-6-revision-con-los-contratos-individuales>`).
12. **Relaciones salientes:** ``JUSTIFIES`` → BReq (verificada como relación documental en la matriz descendente).
13. **Restricciones:** no contiene solución técnica; no inventa cifras: una medida que la fuente no da queda «pendiente».
14. **Criterios de calidad:** medible o declarado sin medida; independiente de un proyecto (sobrevive a varias iteraciones); distinto de una iniciativa.
15. **Criterios de aceptación:** decisión del Responsable con enunciado, medida y horizonte.
16. **Evidencia mínima:** la fuente de cada objetivo (columna «Fuente»).
17. **Modificación:** común (§3); mientras es candidato, se edita en el catálogo con la instrucción que lo cambia en el encabezado.
18. **Sustitución:** común (§3), con esta precisión: cambiar la medida o el horizonte de un objetivo aprobado es una modificación (decisión del Responsable, campo 17); cambiar el **resultado que se apuesta** es una sustitución: un ``OBJ-NN`` nuevo declara a cuál sustituye, el anterior queda «sustituido» con su sucesor y los BReq que justificaba se reasignan con ``JUSTIFIES``. Ningún objetivo se ha sustituido (5 candidatos).
19. **Retirada:** regla común (§3) con lo que precisa el tipo: candidato o aprobado → retirado por decisión del Responsable cuando abandona la apuesta sin evaluarla (campo 10); la fila se conserva con «retirado» y su motivo, ``OBJ-NN`` no se reutiliza y los BReq que justificaba (columna «Justificado por» de los BReq) se revisan: se reasignan a otro objetivo o quedan sin justificación declarada. Un objetivo «no logrado» no se retira: se conserva como evaluado, porque su fallo es información.
20. **Plantilla:** ninguna (§23).
21. **Ejemplo:** OBJ-01 en :doc:`objetivos de negocio </business/business-objectives>`: resultado (trabajo encolado que no se pierde) y medida tomada de los criterios de éxito de la visión.
22. **Contraejemplo:** BReq-02 «ehangor administra obtenciones … mediante una cola persistente» (:doc:`BReq </requirements/business-requirements>`): dice qué debe lograr el producto, no qué apuesta el negocio; si se guardara como objetivo, quedaría ligado a este vehículo.
23. **Revisión:** del Responsable al aprobar; el agente revisa la fuente al cambiar la visión o el modelo de negocio.
24. **Verificación:** enlaces verificados; ningún mecanismo comprueba la medida.

**Completado en la 1.2.1 (§44):** los campos 10 y 18, desconocidos en la 1.2.0, se fijan con la regla común del §3 y la jerarquía, §4.

**Revisión de la 1.4.0 (campo 11):** las necesidades declaran el objetivo al que contribuyen en la :ref:`tabla de relaciones <business-stakeholders-and-needs-6-relaciones>` de interesados y necesidades; es una relación entrante sin nombre en el catálogo de relaciones, propuesta como extremo de ``JUSTIFIES`` en la :ref:`trazabilidad, §8 <requirements-traceability-8-relaciones-prioritarias-1-4-0>`. Inconsistencia registrada en los :ref:`BReq, §4.1 <requirements-business-requirements-4-reconciliacion-1-4-0>`: BReq-07 se justifica con OBJ-01 mientras su necesidad NEED-07 contribuye a OBJ-05. Los demás campos no cambian.

11.2 Propuesta de valor
~~~~~~~~~~~~~~~~~~~~~~~

1. **Definición:** beneficio que el producto ofrece y a quién, frente a las alternativas.
2. **Propósito:** orientar los objetivos y separar lo que el producto da de cómo se cobra (modelo comercial).
3. **Responsabilidad:** Gestión del producto; la decide el Responsable.
4. **Nivel:** negocio.
5. **Autoridad:** :ref:`modelo de negocio, §2 <business-business-model-and-case-2-modelo-de-negocio>`, fila «Propuesta de valor», según el §2 de los :doc:`objetivos de negocio </business/business-objectives>`. La :ref:`visión, §2 <product-vision-2-posicionamiento>` contiene la declaración de posicionamiento («Para … ehangor es … a diferencia de …»), que es otra cosa: diferencia frente a competidores (§20).
6. **Entradas válidas:** problema de la visión, segmentos, alternativas existentes.
7. **Salidas:** objetivos de negocio; el posicionamiento de la visión.
8. **Identidad:** sin identificador; se cita por documento y sección.
9. **Estados:** el del documento («aprobado» para el modelo de §3; la fila de §2 está marcada como «aprobado o declarado» sin distinguir). No tiene estado propio.
10. **Transiciones:** no aplica: no tiene estado propio.
11. **Relaciones entrantes:** ninguna declarada.
12. **Relaciones salientes:** ``INFLUENCES`` → objetivos (tabla del §2 de los objetivos, sin verificador).
13. **Restricciones:** no incluye precio ni modalidad (son del modelo comercial).
14. **Criterios de calidad:** distinguible del modelo comercial y del posicionamiento; una sola formulación con autoridad.
15. **Criterios de aceptación:** aprobación del Responsable de la formulación con autoridad.
16. **Evidencia mínima:** la decisión del Responsable que la aprueba (instrucción 2.7.0 para el modelo de negocio).
17. **Modificación:** al cambiar el alcance del producto (visión) o el modelo de negocio; se revisan los objetivos que influye.
18. **Sustitución:** sin identificador, la regla común se aplica sin ``SUPERSEDES``: una formulación nueva aprobada por el Responsable reemplaza la fila «Propuesta de valor» del modelo de negocio, §2; la anterior queda en la historia de Git y la decisión en el registro de cambios (§17.6.3), y se revisan los objetivos que influye (campo 12).
19. **Retirada:** no aplica: el producto siempre tiene una propuesta de valor.
20. **Plantilla:** ninguna.
21. **Ejemplo:** fila «Propuesta de valor» del :ref:`modelo de negocio, §2 <business-business-model-and-case-2-modelo-de-negocio>`: «obtener, organizar y administrar resultados multimedia de forma persistente y recuperable».
22. **Contraejemplo:** la fila «Ingresos» del mismo §2 (modo con anuncios o sin anuncios): es modelo comercial, no beneficio para el usuario.
23. **Revisión:** del Responsable al cambiar el alcance.
24. **Verificación:** ninguna automática; enlaces.

11.3 Modelo de negocio
~~~~~~~~~~~~~~~~~~~~~~

1. **Definición:** descripción de cómo el producto crea, entrega y sostiene valor: segmentos, canales, ingresos, costes y relación.
2. **Propósito:** dar el marco del que salen el modelo comercial, los objetivos y las decisiones de negocio.
3. **Responsabilidad:** Gestión del producto (PMBOK 8, §2.3); decide el Responsable.
4. **Nivel:** negocio; sobrevive a los proyectos.
5. **Autoridad:** :ref:`modelo de negocio, §2 <business-business-model-and-case-2-modelo-de-negocio>`.
6. **Entradas válidas:** decisiones del Responsable (D-24), visión, investigación de canales.
7. **Salidas:** modelo comercial (§3 del mismo documento), objetivos OBJ-03 y OBJ-04, decisiones pendientes D-25 a D-28.
8. **Identidad:** sin identificador; elementos por nombre (Segmentos, Canales…).
9. **Estados:** por elemento: «aprobado o declarado» y «pendiente» (columna «Pendiente» con la decisión de la que depende).
10. **Transiciones:** pendiente → aprobado cuando se resuelve la decisión citada.
11. **Relaciones entrantes:** decisiones ``D-n`` que fijan cada elemento.
12. **Relaciones salientes:** ``INFLUENCES`` → objetivos y decisiones (sin verificador).
13. **Restricciones:** ningún importe inventado; los límites de autorización no se presentan como restricciones del producto (corrección de la 2.7.0).
14. **Criterios de calidad:** cada afirmación con su decisión o marcada pendiente.
15. **Criterios de aceptación:** ratificación del Responsable (2.7.0).
16. **Evidencia mínima:** decisiones ``D-n`` del registro.
17. **Modificación:** por decisión del Responsable registrada (``D-n``).
18. **Sustitución:** por elemento (Segmentos, Canales…), no por documento: un elemento se reemplaza al resolverse la ``D-n`` que lo condiciona (columna «Pendiente»); si la decisión nueva reemplaza a una aprobada, la anterior pasa a «Sustituida» en el registro de decisiones (§15.1). Sin identificador propio, la versión anterior queda en Git.
19. **Retirada:** no aplica mientras exista el producto.
20. **Plantilla:** ninguna.
21. **Ejemplo:** fila «Canales» del §2: distribución directa en Windows; tiendas pendientes de D-27.
22. **Contraejemplo:** la tabla de mecanismos de cada canal (§6 del mismo documento): documentación oficial de terceros, es conocimiento investigado, no modelo de negocio.
23. **Revisión:** del Responsable al resolver D-25 a D-28.
24. **Verificación:** las decisiones citadas existen (verificador de identificadores).

11.4 Modelo comercial
~~~~~~~~~~~~~~~~~~~~~

1. **Definición:** condiciones de acceso y comercialización del producto por plataforma.
2. **Propósito:** fijar qué puede hacer el usuario según el periodo y la modalidad, sin tocar el núcleo multimedia.
3. **Responsabilidad:** Gestión del producto; los mecanismos técnicos, Arquitectura.
4. **Nivel:** negocio, con efecto en requisitos (BR-49, BR-54, UC-41).
5. **Autoridad:** :ref:`modelo de negocio, §3 <business-business-model-and-case-3-modelo-comercial-aprobado>`.
6. **Entradas válidas:** decisiones del Responsable; modelo de negocio.
7. **Salidas:** BR-49 y BR-54, UC-41 (candidato), BReq-05, decisiones D-25 a D-28.
8. **Identidad:** sin identificador; condiciones numeradas en el §3; lo pendiente, por su ``D-n``.
9. **Estados:** aprobado en lo decidido (seis condiciones del §3); pendiente en D-25 a D-28 (registro: Pendiente).
10. **Transiciones:** una condición pendiente pasa a aprobada al resolverse su ``D-n`` en el registro.
11. **Relaciones entrantes:** decisiones ``D-n``.
12. **Relaciones salientes:** ``CONSTRAINS`` → UC-41; origina BR-54 (preservación).
13. **Restricciones:** no autoriza implementar anuncios, pagos, licencias ni cuentas; ningún precio inventado.
14. **Criterios de calidad:** cada condición con su decisión; lo pendiente no se completa por deducción.
15. **Criterios de aceptación:** ratificación del Responsable.
16. **Evidencia mínima:** registro de decisiones.
17. **Modificación:** por decisión registrada.
18. **Sustitución:** una condición del §3 solo se sustituye por otra decisión del Responsable que la declare; si venía de una ``D-n`` aprobada, esta pasa a «Sustituida» con su sucesora en el registro, y las reglas que la aplican (BR-49, BR-54) y UC-41 se revisan por :ref:`control de cambios <project-management-governance-5-control-de-cambios>`.
19. **Retirada:** una condición que deja de aplicarse se conserva en el §3 marcada «retirada» con su decisión, en lugar de borrarse, porque BR-49, BR-54 y UC-41 la citan; ninguna se ha retirado.
20. **Plantilla:** ninguna.
21. **Ejemplo:** condición 5 del §3 (preservación, BR-54): el vencimiento no borra ni altera el trabajo del usuario.
22. **Contraejemplo:** ADR-0036 (:doc:`decisiones </architecture/decisions/index>`): separa los componentes de los proveedores comerciales; es una decisión de arquitectura que **realiza** el modelo, no una condición comercial.
23. **Revisión:** del Responsable.
24. **Verificación:** el registro de decisiones exige una fila por decisión con estado conocido (verificada).

11.5 Caso de negocio
~~~~~~~~~~~~~~~~~~~~

1. **Definición:** justificación de la inversión: necesidad, opciones, beneficios, costes, riesgos, supuestos y recomendación.
2. **Propósito:** permitir decidir si y cómo invertir en el producto (PMBOK 8).
3. **Responsabilidad:** Gestión del producto; decide el Responsable.
4. **Nivel:** negocio.
5. **Autoridad:** :ref:`modelo de negocio, §8 <business-business-model-and-case-8-caso-de-negocio>`.
6. **Entradas válidas:** modelo de negocio, variables financieras (§5 del mismo documento), riesgos R-34 a R-41, supuestos del gobierno.
7. **Salidas:** recomendación al Responsable (hoy, ninguna).
8. **Identidad:** sin identificador.
9. **Estados:** el documento no tiene vocabulario; su fila «Recomendación» dice «ninguna todavía: depende de D-25 a D-28». Vocabulario propuesto por este contrato (1.2.1): sin recomendación, recomendación propuesta, decidido.
10. **Transiciones:** sin recomendación → recomendación propuesta (cuando D-25 a D-28 permitan comparar las opciones) → decidido (aceptada o rechazada por el Responsable, campo 15). Propuestas por este contrato: el documento no las declara.
11. **Relaciones entrantes:** riesgos, supuestos, modelo de negocio.
12. **Relaciones salientes:** ninguna declarada.
13. **Restricciones:** sin cifras inventadas: beneficios cualitativos donde no hay importe.
14. **Criterios de calidad:** opciones comparables; cada beneficio y coste con su fuente o marcado sin cifra.
15. **Criterios de aceptación:** recomendación aceptada o rechazada por el Responsable.
16. **Evidencia mínima:** riesgos y supuestos citados existentes.
17. **Modificación:** al resolver D-25 a D-28 o al cambiar los costes.
18. **Sustitución:** una recomendación decidida no se reescribe: un caso de negocio con opciones o costes nuevos sustituye al anterior en el §8 con la decisión que lo motiva, y el anterior queda en Git (sin identificador no hay ``SUPERSEDES``).
19. **Retirada:** no se retira mientras exista el producto: si el Responsable abandona la inversión, el caso se conserva con la decisión que la abandona, porque es su justificación.
20. **Plantilla:** ninguna.
21. **Ejemplo:** el :ref:`§8 <business-business-model-and-case-8-caso-de-negocio>` con tres opciones (a) a (c).
22. **Contraejemplo:** el modelo comercial del §3: es lo decidido, no la justificación de decidirlo.
23. **Revisión:** del Responsable.
24. **Verificación:** los riesgos citados existen (verificador de identificadores).

12. Familia Stakeholders
------------------------

12.1 Interesado
~~~~~~~~~~~~~~~

1. **Definición:** persona, grupo u organización con interés en el producto o afectada por él, con su responsabilidad.
2. **Propósito:** saber de quién vienen las necesidades y quién valida los requisitos.
3. **Responsabilidad:** el agente los identifica; el Responsable los confirma.
4. **Nivel:** negocio.
5. **Autoridad:** :ref:`interesados y necesidades, §2 <business-stakeholders-and-needs-2-interesados>` (desde la 1.4.0). La :ref:`visión, §4 <product-vision-3-interesados>` los resume y no es su autoridad. *Corrección de la 1.4.0:* hasta la 1.3.0 la autoridad era la visión.
6. **Entradas válidas:** visión, modelo de negocio, gobierno (§4.5), restricciones del Responsable y observación de campañas. No lo es un producto de referencia ni un actor técnico.
7. **Salidas:** actores (los interesados que interactúan con el sistema), necesidades (``NEED-NN``) y, a través de ellas, requisitos de stakeholder (``StReq-NN``).
8. **Identidad:** ``SH-NN`` asignado, no posicional y no reutilizable (desde la 1.4.0; antes, por nombre).
9. **Estados:** de validación, medidos en la columna «Validación» del §2 de su autoridad (1.4.0): confirmado (SH-02), declarado (SH-03), observado (SH-04), identificado (SH-01, SH-05, SH-06), hipótesis (SH-07) y candidato (SH-08).
10. **Transiciones:** propuestas por este contrato (1.4.0): candidato, hipótesis, identificado, declarado u observado → confirmado por el Responsable; cualquiera → retirado (campo 19). La autoridad no declara transiciones.
11. **Relaciones entrantes:** ninguna.
12. **Relaciones salientes:** necesidades (columna «Necesidades» del §2 y columna «Interesado» de las necesidades); requisitos de stakeholder atribuidos (columna «Interesado y perfil» del :doc:`catálogo de StReq </requirements/stakeholder-requirements>`). ``INFLUENCES`` → BReq sigue sin lugar de declaración ni verificador.
13. **Restricciones:** un interesado no es un actor: puede no interactuar con el sistema.
14. **Criterios de calidad:** interés y responsabilidad explícitos; todos los interesados que el gobierno trata como tales aparecen; fuente y estado de validación de cada uno.
15. **Criterios de aceptación:** confirmación del Responsable. Medido en la 1.4.0: solo SH-02 está confirmado.
16. **Evidencia mínima:** fuente de cada interesado (columna «Evidencia»).
17. **Modificación:** al cambiar el alcance, los canales o el modelo comercial.
18. **Sustitución:** no aplica: se añaden o retiran filas; un interesado que cambia de naturaleza recibe un ``SH-NN`` nuevo.
19. **Retirada:** por decisión del Responsable (que confirma los interesados, campo 15), registrada en el :ref:`registro de cambios del gobierno, §7.3 <project-management-governance-73-cambios>`; la fila se conserva en el §2 de su autoridad marcada «retirado» con su motivo y el ``SH-NN`` no se reutiliza. Antes se revisan las necesidades que se le atribuyen, los requisitos de stakeholder y los actores que salen de él (campo 7). Ningún interesado se ha retirado.
20. **Plantilla:** ninguna.
21. **Ejemplo:** SH-01 «Usuario» (:ref:`interesados y necesidades, §2 <business-stakeholders-and-needs-2-interesados>`): interés, influencia, restricciones, evidencia y validación («identificado por el Responsable»).
22. **Contraejemplo:** «Media site» (:doc:`actores </analysis/actors>`): es un actor secundario del sistema, no un interesado con interés propio en ehangor; el interesado relacionado es SH-07.
23. **Revisión:** al cambiar el alcance o el modelo comercial, y al obtener evidencia de usuarios.
24. **Verificación:** enlaces verificados (``check_links``); ningún verificador reconoce ``SH-NN``.

**Completado en la 1.2.1 (§44):** el campo 19, desconocido en la 1.2.0, se fija con el control de cambios del gobierno. **Revisión de la 1.4.0:** campos 5, 7, 8, 9, 10, 12, 15, 19, 21 y 24, con la autoridad nueva de los interesados.

.. _knowledge-base-methodology-work-product-model-122-necesidad-de-interesado:

12.2 Necesidad de interesado
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Definición:** problema u oportunidad de un interesado que el producto debe atender, expresado sin solución.
2. **Propósito:** ser el origen identificable de los requisitos de negocio, de los requisitos de stakeholder y de los casos de uso.
3. **Responsabilidad:** el agente la elicita y la redacta; el interesado (aquí, el Responsable) la confirma.
4. **Nivel:** problema (BABOK: *needs*), antes de cualquier requisito.
5. **Autoridad:** :ref:`interesados y necesidades, §4 <business-stakeholders-and-needs-4-necesidades>` (desde la 1.4.0). *Corrección de la 1.4.0:* hasta la 1.3.0 no tenía catálogo y se citaba por la visión y el análisis, §1.
6. **Entradas válidas:** declaraciones del interesado, observación del uso, evidencia de campañas (T42); productos de referencia solo como fuente de necesidades inferidas, nunca como evidencia de usuarios.
7. **Salidas:** objetivos, BReq, requisitos de stakeholder y capacidades que la atienden (tabla de relaciones, §6 de su autoridad).
8. **Identidad:** ``NEED-NN`` asignado, no posicional y no reutilizable (desde la 1.4.0).
9. **Estados:** de validación, medidos en la columna «Validación» (1.4.0): observada, declarada, inferida e hipótesis, a veces combinadas («declarada y observada»; «declarada como objetivo; necesidad de usuario: hipótesis»). Ninguna está validada por usuarios.
10. **Transiciones:** propuestas por este contrato (1.4.0): hipótesis o inferida → declarada (decisión del Responsable) u observada (evidencia del producto) → validada (confirmación del interesado con evidencia de usuarios); cualquiera → retirada (campo 19).
11. **Relaciones entrantes:** el interesado que la tiene (columna «Interesado»).
12. **Relaciones salientes:** objetivo, BReq, requisito de stakeholder y capacidades, declarados en la tabla de relaciones (§6 de su autoridad), sin verificador. El catálogo de relaciones no tiene nombre para necesidad → objetivo ni necesidad → BReq: propuesta como extremo de ``JUSTIFIES`` en la :ref:`trazabilidad, §8 <requirements-traceability-8-relaciones-prioritarias-1-4-0>`.
13. **Restricciones:** sin solución técnica; separa hecho, declaración e hipótesis.
14. **Criterios de calidad:** atribuida a un interesado; con impacto observable; con fuente y estado de validación.
15. **Criterios de aceptación:** confirmación del interesado.
16. **Evidencia mínima:** la fuente (declaración del Responsable, campaña, referencia).
17. **Modificación:** al recibir nueva evidencia del interesado; el cambio del estado de validación se registra con su fuente.
18. **Sustitución:** propuesta (1.4.0): una necesidad reformulada que cambia el problema recibe un ``NEED-NN`` nuevo que declara a cuál sustituye; la anterior queda «sustituida» y se revisan sus relaciones del §6.
19. **Retirada:** propuesta (1.4.0): la fila se conserva marcada «retirada» con su motivo, el ``NEED-NN`` no se reutiliza y se revisan los BReq y StReq que la citan.
20. **Plantilla:** ninguna.
21. **Ejemplo:** NEED-02 (:ref:`interesados y necesidades, §4 <business-stakeholders-and-needs-4-necesidades>`): no perder el trabajo ante cierres, fallos o condiciones externas; observada en T42.
22. **Contraejemplo:** «no depender de PO Tokens» (:ref:`análisis, §1 <requirements-requirements-analysis-1-necesidad-61>`): es una **restricción** del Responsable, no una necesidad. NEED-11 mezcla una necesidad (credenciales) con una restricción de ese tipo (controles de los sitios): hallazgo de la 1.4.0 (:ref:`StReq, §3 <requirements-stakeholder-requirements-3-necesidades-sin-requisito-de-stakeholder>`).
23. **Revisión:** al obtener evidencia de usuarios (:ref:`validación pendiente <business-stakeholders-and-needs-7-validacion-pendiente>`).
24. **Verificación:** enlaces verificados; ningún verificador reconoce ``NEED-NN``.

**Revisión de la 1.4.0:** campos 2, 5 a 12, 14, 16 a 19, 21 a 24, con la autoridad nueva; los campos 18 y 19 dejan de ser «no aplica» porque la necesidad ya tiene identidad propia.

.. _knowledge-base-methodology-work-product-model-123-requisito-de-stakeholder:

12.3 Requisito de stakeholder
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Contrato elaborado en la 1.2.1 (§43) sin ningún artefacto; la instrucción ehangor 1.4.0 (§106) decide crear el catálogo (alternativa (b) del §27.3) y su población real completa la cualificación (§107). Los campos 5 y 8, que dependían de esa decisión, quedan fijados.

1. **Definición:** necesidad de un interesado concreto que la solución debe atender para lograr un requisito de negocio, expresada como lo que ese interesado necesita poder hacer o tener, sin solución (BABOK v3, 2.3: *stakeholder requirements* «describe the needs of stakeholders that must be met in order to achieve the business requirements»; hacen de puente entre los requisitos de negocio y los de la solución).
2. **Propósito:** hacer explícito, por interesado, qué necesita de la solución, para que los UC y los SUP se puedan justificar por quien los necesita y no solo por el negocio, y para detectar interesados sin necesidades atendidas o requisitos sin interesado.
3. **Responsabilidad:** el agente lo elicita y lo redacta a partir de las necesidades del interesado (§12.2); el interesado lo confirma y el Responsable lo aprueba.
4. **Nivel:** requisito, entre el BReq (del negocio) y los requisitos de la solución (UC, FR, SUP). En el eje de abstracción de la :ref:`jerarquía, §2 <knowledge-base-foundations-requirements-hierarchy-2-niveles>` queda entre el nivel 2 y el 3; la jerarquía no le asigna número (autoridad ajena a este contrato).
5. **Autoridad:** :doc:`requisitos de stakeholder </requirements/stakeholder-requirements>` (``doc/requirements/stakeholder-requirements.rst``), creado por la instrucción 1.4.0, §106. Una sola autoridad (§3 del modelo); la visión y las necesidades no lo son.
6. **Entradas válidas:** necesidades atribuidas a un interesado identificado (§12.2); BReq que la necesidad ayuda a lograr; declaraciones del interesado y evidencia de uso (campañas). No lo es una necesidad sin interesado, una restricción del Responsable («no depender de PO Tokens», controles de los sitios) ni una función del sistema.
7. **Salidas:** UC y SUP que lo satisfacen; criterios de aceptación que miden su satisfacción.
8. **Identidad:** ``StReq-NN``: asignado, no posicional y nunca reutilizado (criterio de identidad persistente, §22), sin el nombre del interesado, porque el mismo requisito puede ser de varios interesados. Un número previsto y no creado no se asigna a otro requisito (``StReq-07``, catálogo §3).
9. **Estados:** candidato, aprobado, sustituido, retirado (vocabulario propuesto en la 1.2.1). Medido en la 1.4.0: 7 candidatos.
10. **Transiciones:** candidato → aprobado (confirmación del interesado y aprobación del Responsable); aprobado → sustituido (otro requisito lo reemplaza y lo declara) o retirado (el interesado deja de serlo o la necesidad desaparece, con motivo).
11. **Relaciones entrantes:** de la necesidad (columna «Necesidad» del catálogo); ``JUSTIFIES`` desde el BReq al que contribuye (columna «BReq»): extremo nuevo de la relación, declarado en el catálogo y propuesto al :ref:`catálogo de relaciones <knowledge-base-traceability-semantic-relations-1-catalogo>` en la :ref:`trazabilidad, §8 <requirements-traceability-8-relaciones-prioritarias-1-4-0>`; sin verificador.
12. **Relaciones salientes:** ``SATISFIES`` inversa: los UC y SUP que lo atienden lo citarían. Medido en la 1.4.0: ninguna especificación lo cita; el catálogo lo propone en su columna «Lo atenderían».
13. **Restricciones:** atribuido a un interesado identificado en :ref:`interesados y necesidades, §2 <business-stakeholders-and-needs-2-interesados>`; sin solución técnica; no duplica un BReq (si lo dice el negocio y no un interesado, es BReq) ni un UC (si tiene actor, objetivo e interacción, es UC).
14. **Criterios de calidad:** atribución a un interesado; verificable mediante un criterio de aceptación; trazable a una necesidad y a un BReq; distinto de un BReq y de un UC por la pregunta del §19.1; hereda el estado de validación de su necesidad.
15. **Criterios de aceptación:** confirmación del interesado y aprobación del Responsable.
16. **Evidencia mínima:** la fuente de la necesidad (declaración del interesado o campaña) y el BReq al que contribuye.
17. **Modificación:** común (§3), con la confirmación del interesado.
18. **Sustitución:** un requisito nuevo que reemplaza a otro del mismo interesado declara a cuál sustituye (``SUPERSEDES``, :ref:`relaciones, §7 <knowledge-base-traceability-semantic-relations-7-revision-con-los-contratos-de-la-121>`) en su fila; el anterior queda «sustituido» con su sucesor y se revisan los UC y SUP que lo satisfacían.
19. **Retirada:** común (§3); la fila se conserva «retirado» con su motivo; además, al retirarse su interesado (§12.1, campo 19), se revisa cada requisito atribuido solo a él.
20. **Plantilla:** ninguna (§23.2): una sola tabla cuyas columnas ya fijan los campos; se evaluará si la población crece o aparecen otros interesados.
21. **Ejemplo:** StReq-02 (:ref:`catálogo, §2 <requirements-stakeholder-requirements-2-catalogo>`): atribuido a SH-01 (P-A, P-B), trazable a NEED-02 y BReq-01, con criterio de aceptación comprobable y su distinción frente a BReq-01. El ejemplo sintético de la 1.2.1 («El usuario final necesita poder apagar el equipo…») se conserva en la historia como ejemplo controlado.
22. **Contraejemplo:** BReq-01 (:doc:`requisitos de negocio </requirements/business-requirements>`): lo que el negocio necesita del producto, no lo que necesita un interesado concreto. Y NEED-08, prevista como ``StReq-07``: una orientación de negocio declarada por el Responsable, que como requisito de stakeholder duplicaría un BReq (catálogo, §3).
23. **Revisión:** al obtener evidencia de usuarios o al cambiar las necesidades o los BReq.
24. **Verificación:** enlaces verificados (``check_links``). El verificador de identificadores no reconoce ``StReq-NN`` ni comprueba que la necesidad y el BReq citados existan: control propuesto, no implementado.

**Cualificación del contrato (1.4.0, §107).** Seis cosas distintas, sin dependencia circular:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Estado
     - Fuente
   * - Contrato estructural (24 campos)
     - Elaborado en la 1.2.1; campos 5 y 8 fijados en la 1.4.0
     - Este apartado
   * - Definición metodológica
     - Estable desde la 1.2.1
     - BABOK v3, 2.3 (campo 1)
   * - Ejemplo controlado
     - Sintético, aislado (1.2.1); conservado en la historia
     - Campo 21 de la versión 1.2.1
   * - Aplicación real
     - 7 requisitos candidatos y 1 previsto no creado
     - :doc:`Catálogo de StReq </requirements/stakeholder-requirements>`
   * - Validación
     - Pendiente: ningún interesado ha confirmado los requisitos; 3 heredan una necesidad hipotética
     - Catálogo, §5
   * - Aprobación
     - Ninguna
     - Responsable

**Sin dependencia circular:** el contrato se definió en la 1.2.1 sin el catálogo, y el catálogo se elaboró aplicando ese contrato a las necesidades; el catálogo sirve de evidencia de que el contrato es aplicable (etapa «Cualificado con ejemplos» del §21), no de que sus requisitos sean válidos, y la validez de los requisitos no depende de que el contrato esté cualificado sino de la confirmación del interesado. Con los campos 5 y 8 fijados y un ejemplo real, el contrato está completo y cualificado con ejemplos; ni el contrato ni los requisitos están aprobados.

Las afirmaciones de los §2, §5, §21, §23, §24 y §26 de este modelo según las cuales el tipo no tiene artefacto describen el estado de la 1.2.1; su actualización está fuera de la responsabilidad de esta revisión y se propone al coordinador.

12.4 Actor
~~~~~~~~~~

1. **Definición:** rol (persona, sistema o tiempo) que interactúa con ehangor en un caso de uso.
2. **Propósito:** delimitar quién inicia o participa en cada objetivo y fijar la frontera del sistema.
3. **Responsabilidad:** el agente lo propone en el modelo de casos de uso; el Responsable lo aprueba con el modelo.
4. **Nivel:** análisis.
5. **Autoridad:** :ref:`modelo de casos de uso, §1 <requirements-use-case-model-1-actores>`; el :doc:`modelo de actores </analysis/actors>` añade clase, objetivos y procesos sin redefinir la lista.
6. **Entradas válidas:** interesados, sucesos externos y temporales (:ref:`análisis, §4.2 <requirements-requirements-analysis-42-lista-de-sucesos-externos-y-temporales>`).
7. **Salidas:** campos «Actor principal» y «Actor secundario» de cada UC.
8. **Identidad:** por nombre canónico en inglés del vocabulario (``User``, ``Media site``).
9. **Estados:** ninguno propio; los de los UC en que participa.
10. **Transiciones:** no aplica.
11. **Relaciones entrantes:** ninguna.
12. **Relaciones salientes:** participa en UC (campo del UC; no es una relación del catálogo).
13. **Restricciones:** un rol, no una persona concreta ni un componente interno; los actores del proceso de desarrollo (Responsable, Evaluador) no son actores del producto.
14. **Criterios de calidad:** cada actor externo aparece en el contexto; cada UC tiene un actor principal.
15. **Criterios de aceptación:** aprobación del modelo de casos de uso.
16. **Evidencia mínima:** UC en los que participa.
17. **Modificación:** al aceptar un UC con un actor nuevo.
18. **Sustitución:** un actor que cambia de rol (se divide o pasa a ser otro) recibe un nombre nuevo; el anterior se marca «Retirado» en el modelo, §1, con remisión al nuevo (campo 19), y los UC que lo nombran se modifican por :ref:`control de cambios <project-management-governance-5-control-de-cambios>`. Cambiar solo su descripción es una modificación (campo 17). Ningún caso.
19. **Retirada:** por decisión del Responsable al revisar el modelo de casos de uso, y solo cuando ningún UC aceptado o candidato lo nombra como actor principal o secundario; si lo nombra, antes se modifica o se retira ese UC por :ref:`control de cambios <project-management-governance-5-control-de-cambios>`. La fila del :ref:`modelo, §1 <requirements-use-case-model-1-actores>` se conserva marcada «Retirado» con fecha y motivo, como las filas de UC-12 y UC-13 del mismo modelo, y el nombre no se reutiliza para otro rol (identidad persistente, §22). Ningún actor se ha retirado.
20. **Plantilla:** ninguna (§23).
21. **Ejemplo:** «Programa cliente» (:ref:`actores, §1 <analysis-actors-1-actores-del-producto>`): sistema, principal, usa las operaciones sin interpretar texto.
22. **Contraejemplo:** «Responsable» (:ref:`actores, §2 <analysis-actors-2-actores-del-proceso-de-desarrollo-y-validacion>`): actúa sobre el proyecto, no sobre el sistema.
23. **Revisión:** al revisar el modelo de casos de uso.
24. **Verificación:** el campo «Actor principal» existe en las 41 especificaciones (medido: 41 de 41); sin verificador.

**Completado en la 1.2.1 (§44):** el campo 19, desconocido en la 1.2.0, se fija con la práctica de retirada del propio modelo de casos de uso.

13. Familia Análisis
--------------------

13.1 Contexto del sistema
~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Definición:** delimitación de lo que está dentro de ehangor y de los elementos externos con los que se relaciona (actores, dependencias, plataformas).
2. **Propósito:** decidir qué es responsabilidad del sistema y qué de su entorno, antes de escribir casos de uso o diseño.
3. **Responsabilidad:** el agente lo consolida; el Responsable lo revisa con el alcance.
4. **Nivel:** análisis (sistema como caja negra).
5. **Autoridad:** :doc:`contexto del sistema </analysis/system-context>`.
6. **Entradas válidas:** modelo de casos de uso, visión, diseño implementado, registro de dependencias.
7. **Salidas:** frontera usada por los UC y por el diseño; lista de elementos externos.
8. **Identidad:** documento único; elementos por nombre.
9. **Estados:** por elemento externo: «Implementado», «Aceptado, sin implementar» (columna «Estado» del §2 del documento).
10. **Transiciones:** un elemento pasa a «Implementado» cuando lo está el UC o la dependencia que lo usa.
11. **Relaciones entrantes:** actores (§12.4), dependencias del registro.
12. **Relaciones salientes:** ninguna del catálogo; delimita los UC.
13. **Restricciones:** describe la línea base implementada; las plataformas futuras van aparte (§3 del documento).
14. **Criterios de calidad:** cada actor externo y cada dependencia aparecen una vez; dentro y fuera sin solapamiento.
15. **Criterios de aceptación:** revisión del Responsable al cambiar el alcance.
16. **Evidencia mínima:** fuente de cada elemento (columna «Fuente»).
17. **Modificación:** al aceptar un actor o una dependencia nuevos.
18. **Sustitución:** no aplica: documento único que se actualiza.
19. **Retirada:** no aplica mientras exista el producto.
20. **Plantilla:** ninguna.
21. **Ejemplo:** fila «yt-dlp» del §2: dependencia (librería) dentro de la frontera de extracción, versión fijada por ADR-0002.
22. **Contraejemplo:** el :doc:`diagrama de componentes del diseño </architecture/current-architecture>`: describe el interior del sistema, no su frontera.
23. **Revisión:** al cambiar el registro de dependencias o el modelo de casos de uso.
24. **Verificación:** la construcción de Sphinx con ``-W`` comprueba que el diagrama se procesa; nada comprueba la completitud de los elementos.

13.2 Proceso de negocio
~~~~~~~~~~~~~~~~~~~~~~~

1. **Definición:** conjunto de actividades que transforma una entrada en un resultado con valor para un dueño, y que el producto soporta con casos de uso.
2. **Propósito:** agrupar los UC por el resultado que persiguen y encontrar actividades sin soporte.
3. **Responsabilidad:** el agente lo modela; el dueño del resultado (User) y el Responsable lo validan.
4. **Nivel:** análisis (negocio que el producto automatiza).
5. **Autoridad:** :doc:`procesos </analysis/processes>`.
6. **Entradas válidas:** objetivos del actor (:ref:`análisis, §4.1 <requirements-requirements-analysis-41-lista-de-actores-y-objetivos>`), UC existentes.
7. **Salidas:** brechas de procesos (§4 del documento); agrupación de UC.
8. **Identidad:** ``P1`` a ``P6``, asignados.
9. **Estados:** columna «Estado» en texto libre que resume el estado de sus UC («Núcleo implementado…», «Horizonte H9…»).
10. **Transiciones:** derivadas de las de sus UC; no tiene transiciones propias.
11. **Relaciones entrantes:** objetivos (implícita: no hay columna de objetivo; §19.3).
12. **Relaciones salientes:** agrupa UC (columna «Casos de uso»; **verificada**: cada UC en un proceso).
13. **Restricciones:** no añade comportamiento: cada actividad remite a un UC existente.
14. **Criterios de calidad:** dueño, entrada y resultado explícitos; cada UC aceptado o candidato en al menos un proceso.
15. **Criterios de aceptación:** revisión del Responsable.
16. **Evidencia mínima:** UC citados existentes.
17. **Modificación:** al aceptar o retirar un UC.
18. **Sustitución:** una reorganización de procesos (fusión o división) da identificadores ``P<n>`` nuevos que declaran a cuál sustituyen; el anterior se conserva con su sucesor para que sus UC se reasignen y ninguno quede fuera de un proceso (criterio 14, verificado). Ningún caso.
19. **Retirada:** solo cuando ninguno de sus UC sigue aceptado o candidato; la fila queda con el motivo y ``P<n>`` no se reutiliza (identidad persistente, §22).
20. **Plantilla:** ninguna.
21. **Ejemplo:** P3 «Conservar y recuperar el trabajo»: transforma un cierre, un fallo o una condición externa en el trabajo intacto y retomado (UC-06, UC-11, UC-17, UC-22, UC-23).
22. **Contraejemplo:** la :doc:`campaña de validación en Windows </project-management/windows-validation-campaign>`: es un procedimiento del proyecto, no un proceso de negocio del producto.
23. **Revisión:** al revisar el modelo de casos de uso.
24. **Verificación:** ``check_requirements_model.py`` comprueba que cada UC esté en un proceso (trazabilidad).

13.3 Capacidad
~~~~~~~~~~~~~~

1. **Definición:** aptitud del producto para lograr un objetivo funcional, independiente de cómo se implemente.
2. **Propósito:** ordenar lo que el producto debe ser capaz de hacer y conectar los UC con los BReq y la hoja de ruta.
3. **Responsabilidad:** el agente la modela; el Responsable la revisa.
4. **Nivel:** análisis.
5. **Autoridad:** :doc:`capacidades </analysis/capabilities>`.
6. **Entradas válidas:** capacidades de la visión (§4), UC y SUP aceptados.
7. **Salidas:** agrupación de UC y SUP; horizonte de la hoja de ruta.
8. **Identidad:** ``C01`` a ``C18``, asignados.
9. **Estados:** no tiene estado propio; la columna «Implementación en la línea base» resume la de sus UC.
10. **Transiciones:** no aplica.
11. **Relaciones entrantes:** ninguna.
12. **Relaciones salientes:** ``SATISFIES`` → BReq (columna «Requisito de negocio»); agrupa UC (**verificada**: cada UC en una capacidad).
13. **Restricciones:** no es un componente ni un paquete; no se añade sin un UC o un SUP de origen.
14. **Criterios de calidad:** cada UC aceptado o candidato en al menos una capacidad; nombre de capacidad, no de módulo.
15. **Criterios de aceptación:** revisión del Responsable.
16. **Evidencia mínima:** UC y SUP citados existentes.
17. **Modificación:** al aceptar un UC sin capacidad.
18. **Sustitución:** una fusión o división de capacidades da identificadores ``C<nn>`` nuevos; la anterior conserva su fila con el sucesor y sus UC y SUP se reasignan, lo que el verificador obliga a hacer (cada UC en una capacidad). Ningún caso.
19. **Retirada:** cuando ya no agrupa ningún UC ni SUP; la fila queda con el motivo y ``C<nn>`` no se reutiliza.
20. **Plantilla:** ninguna.
21. **Ejemplo:** C02 «Información complementaria» → UC-24, UC-02 A7, UC-03 A16; BReq-02.
22. **Contraejemplo:** el paquete ``media_extraction`` del código: es un componente que **realiza** C01, no una capacidad.
23. **Revisión:** al revisar el modelo de casos de uso.
24. **Verificación:** ``check_requirements_model.py`` (trazabilidad).

13.4 Modelo de dominio
~~~~~~~~~~~~~~~~~~~~~~

1. **Definición:** conceptos del dominio de ehangor y sus relaciones, sin atributos técnicos, tipos ni tablas.
2. **Propósito:** dar un significado común a los términos que usan las reglas, los UC y el diseño.
3. **Responsabilidad:** el agente lo elabora con el diccionario del dominio; el Responsable lo revisa.
4. **Nivel:** análisis (conceptual).
5. **Autoridad:** :doc:`modelo conceptual </analysis/domain-model>`; el significado de cada término lo fija el :ref:`diccionario del dominio <analysis-domain-dictionary>` (§13.5).
6. **Entradas válidas:** diccionario del dominio, reglas de tipo hecho (BR-29, BR-32, BR-40, BR-46, BR-50, BR-52), casos de uso aceptados y productos de referencia como técnica de descubrimiento.
7. **Salidas:** conceptos para el diseño; ambigüedades ``A-NN``; relaciones e invariantes del dominio.
8. **Identidad:** conceptos ``DC-NN`` (1.4.0) con su nombre; ambigüedades ``A-01`` a ``A-15``; relaciones ``RC-NN``; invariantes ``IN-NN``.
9. **Estados:** por concepto, de cualificación (cualificado, candidato, descartado, pendiente; 1.4.0); por ambigüedad, «Resuelta» o «Abierta».
10. **Transiciones:** un concepto candidato o pendiente pasa a cualificado con evidencia aprobada o implementada suficiente; una ambigüedad abierta se resuelve en el diccionario o por una regla y queda con su resolución.
11. **Relaciones entrantes:** reglas de tipo hecho que definen conceptos.
12. **Relaciones salientes:** ninguna del catálogo; el diseño lo usa.
13. **Restricciones:** sin clases de diseño ni atributos técnicos; no impone un modelo de organización (visión 2.0, §9).
14. **Criterios de calidad:** cada concepto con su regla o artefacto que lo define; multiplicidades solo donde el dominio las fija.
15. **Criterios de aceptación:** revisión del Responsable.
16. **Evidencia mínima:** regla o artefacto de cada concepto.
17. **Modificación:** al aprobar una regla de tipo hecho o añadir un término al diccionario.
18. **Sustitución:** un concepto renombrado o reemplazado conserva una entrada que remite al nuevo en el diccionario (§13.5, campo 18), porque el modelo toma el significado de allí; una ambigüedad ``A-NN`` no se sustituye: se resuelve y conserva su resolución (campo 10).
19. **Retirada:** un concepto sin uso se retira con su motivo; las ambigüedades resueltas se conservan con su resolución.
20. **Plantilla:** ninguna.
21. **Ejemplo:** DC-06 «Petición» (:ref:`modelo conceptual, §2 <analysis-domain-model-2-conceptos>`): definida por BR-32, BR-47 y BR-55 (1). *Corrección de la 1.4.0:* el ejemplo anterior, «Reclamación», es para el diccionario un término técnico (mecanismo de la propiedad de un resultado).
22. **Contraejemplo:** la entidad de diseño ``Job`` con sus campos (``attempt_count``, ``selected_format_id``): es diseño, no dominio.
23. **Revisión:** al cambiar el diccionario del dominio o una regla de tipo hecho.
24. **Verificación:** la construcción de Sphinx procesa los diagramas; nada comprueba que cada concepto exista en el diccionario.

**Revisión de la 1.4.0 (DV-13):** campos 3, 5 a 10, 13, 17, 21, 23 y 24, con el diccionario del dominio como autoridad del significado y la identidad nueva de los conceptos.

13.5 Diccionario
~~~~~~~~~~~~~~~~

1. **Definición:** significado canónico de cada término del **dominio** de ehangor, con una palabra por concepto, cómo se distingue de los vecinos y su identificador técnico en inglés.
2. **Propósito:** que requisitos, diseño y código usen el mismo término para lo mismo.
3. **Responsabilidad:** el agente lo mantiene; el Responsable lo revisa.
4. **Nivel:** análisis, transversal a todos los documentos.
5. **Autoridad:** :ref:`diccionario del dominio <analysis-domain-dictionary>` para el **significado** de los términos del dominio (desde la 1.4.0). El :doc:`vocabulario </architecture/design-vocabulary>` sigue siendo la autoridad de los **identificadores** y de los términos de diseño, del método y de terceros, y conserva todos sus términos (:ref:`diccionario, §1 <analysis-domain-dictionary-1-autoridad-y-separacion-de-responsabilidades>`). *Corrección de la 1.4.0 (DV-13):* hasta la 1.3.0 el vocabulario era la autoridad única.
6. **Entradas válidas:** conceptos del modelo conceptual, reglas definicionales y de tipo hecho (que el diccionario cita y no redefine), principios de nombres, términos nuevos de cualquier artefacto (se añaden antes de usarse).
7. **Salidas:** términos usados por todos los productos; identificadores del código a través del vocabulario.
8. **Identidad:** el término; los sinónimos, polisemias y divergencias se registran en el diccionario, §4 y §6 (``DV-NN``).
9. **Estados:** el del documento (definiciones nuevas propuestas, 1.4.0); por divergencia, su propuesta y autoridad.
10. **Transiciones:** propuesto → aprobado por el Responsable; no ha ocurrido.
11. **Relaciones entrantes:** ninguna.
12. **Relaciones salientes:** usado por todos (no es una relación del catálogo).
13. **Restricciones:** un término, un significado; sin tecnología en las definiciones; el código usa la forma inglesa del vocabulario.
14. **Criterios de calidad:** sin sinónimos para un mismo concepto; sin homónimos sin desambiguar.
15. **Criterios de aceptación:** aprobación del Responsable.
16. **Evidencia mínima:** fuente o decisión de cada término nuevo.
17. **Modificación:** antes de usar un término nuevo del dominio en cualquier artefacto.
18. **Sustitución:** un término sustituido conserva una entrada que remite al nuevo (por ejemplo, el prefijo de variables de entorno cambiado por ADR-0037).
19. **Retirada:** un término sin uso se marca «retirado» con su motivo y no se reutiliza para otro concepto (un término, un significado); antes se comprueba con una búsqueda del término en ``doc/`` y en ``ehangor/`` que no lo usa ningún artefacto.
20. **Plantilla:** ninguna.
21. **Ejemplo:** «Propiedad de un resultado» (:ref:`diccionario, §3 <analysis-domain-dictionary-3-terminos-del-dominio>`): significado del dominio sin identificador propio, con la reclamación y la evidencia de propiedad como mecanismo, que el vocabulario conserva.
22. **Contraejemplo:** el :ref:`glosario de términos de terceros <architecture-00-vocabulary-7-terminos-de-terceros>` del vocabulario: registra términos de yt-dlp y ffmpeg que no son conceptos del dominio.
23. **Revisión:** al aprobar el documento o al cambiar el modelo conceptual.
24. **Verificación:** ninguna automática.

**Revisión de la 1.4.0 (DV-13, DV-14):** campos 1, 5 a 10, 13, 17, 21 y 23; el ejemplo anterior («reintentable» y «cancelable», vocabulario §1.1) se conserva como término del vocabulario de diseño. Las remisiones que fuera de este modelo presentan el vocabulario como ontología o diccionario del dominio (estrategia documental, §12; índice de la base de conocimiento) son autoridad del coordinador (DV-14).

13.6 Modelo de estado
~~~~~~~~~~~~~~~~~~~~~

1. **Definición:** ciclo de vida de una entidad del dominio: estados, transiciones permitidas y sucesos que las provocan.
2. **Propósito:** que cada transición que un UC provoca tenga un estado de origen y de destino definidos.
3. **Responsabilidad:** el agente lo modela; el Responsable lo revisa con el diseño.
4. **Nivel:** análisis (comportamiento).
5. **Autoridad:** :ref:`comportamiento, §1 <analysis-behavior-models-1-modelos-de-estados>`, que enlaza el diagrama de cada modelo.
6. **Entradas válidas:** UC, reglas, código implementado (``job_status.py``, ``job_lifecycle.py``).
7. **Salidas:** transiciones que los FR deben realizar (paso 5 del procedimiento de FR); brechas ``G-NN``.
8. **Identidad:** por nombre del modelo; brechas ``G-01`` a ``G-03``.
9. **Estados:** por modelo: implementado y probado (ciclo de vida del job), aceptado sin implementar (ciclo ampliado), sin modelo (cola, resultado, acceso comercial).
10. **Transiciones:** brecha → modelado cuando se diseña su unidad de E3 (G-01 en U7 y U10, G-02 en U3 y U5).
11. **Relaciones entrantes:** UC que provocan las transiciones.
12. **Relaciones salientes:** ninguna del catálogo.
13. **Restricciones:** no se dibuja un modelo que no exista en el análisis («no presentar como modelo algo que no lo es»).
14. **Criterios de calidad:** estados alcanzables y finales; cada transición con su suceso.
15. **Criterios de aceptación:** revisión del Responsable.
16. **Evidencia mínima:** para el modelo implementado, las pruebas de ``job_lifecycle``.
17. **Modificación:** al aceptar un UC que añade estados o transiciones.
18. **Sustitución:** un modelo rediseñado sustituye al implementado solo cuando la implementación lo reemplaza; hasta entonces conviven los dos con su estado (campo 9: el ciclo de vida del job implementado y el ciclo ampliado aceptado sin implementar), y el sustituido queda en Git.
19. **Retirada:** con la entidad del dominio que modela (§13.4, campo 19); las brechas ``G-NN`` que la nombraban se cierran con el motivo.
20. **Plantilla:** ninguna.
21. **Ejemplo:** ciclo de vida del job: siete estados (``PENDING`` … ``SKIPPED``) con transiciones en ``job_lifecycle.py``.
22. **Contraejemplo:** el estado de implementación de un flujo (``[estado: ausente]``): es un estado del **artefacto** de requisitos, no de una entidad del dominio.
23. **Revisión:** al diseñar la unidad de E3 correspondiente.
24. **Verificación:** las pruebas de ``tests/jobs`` protegen las transiciones implementadas; Sphinx procesa los diagramas.

13.7 Modelo de interacción
~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Definición:** secuencia de mensajes entre participantes que realiza un flujo de un caso de uso.
2. **Propósito:** mostrar qué participante hace qué y en qué orden en los flujos que lo necesitan.
3. **Responsabilidad:** el agente lo modela en el diseño; el Responsable lo revisa.
4. **Nivel:** análisis y diseño (comportamiento observable entre partes).
5. **Autoridad:** :ref:`comportamiento, §2 <analysis-behavior-models-2-modelos-de-interaccion>`, que enlaza las secuencias del diseño.
6. **Entradas válidas:** flujos de UC, componentes del diseño.
7. **Salidas:** comprobación de que la obligación aparece en la secuencia (procedimiento de FR, paso 17 del §5.5).
8. **Identidad:** por flujo («Encolar», «Descarga»…); brecha ``G-04``.
9. **Estados:** implementado (6 secuencias); brecha (G-04: reintentar, consultar, purgar, inspeccionar, diagnosticar, pausar).
10. **Transiciones:** brecha → modelado al diseñar la unidad de E3.
11. **Relaciones entrantes:** el flujo del UC que realiza.
12. **Relaciones salientes:** ninguna del catálogo.
13. **Restricciones:** un flujo por secuencia; no se dibuja lo no diseñado.
14. **Criterios de calidad:** los participantes coinciden con los componentes reales o declarados.
15. **Criterios de aceptación:** revisión del Responsable.
16. **Evidencia mínima:** el flujo y las pruebas del comportamiento.
17. **Modificación:** al cambiar el flujo o los componentes.
18. **Sustitución:** común (§3); la reconstrucción desde el código (Parte 3, §16.2) convive con las secuencias originales sin sustituirlas.
19. **Retirada:** cuando el flujo que realiza se retira o deja de pasar por los componentes dibujados; la secuencia sale del diseño y la brecha G-04 se actualiza; queda en Git.
20. **Plantilla:** ninguna.
21. **Ejemplo:** «Cancelación» (:ref:`diseño, Parte 2, §1.4 <architecture-02-flows-persistence-and-operations-14-cancelacion>`): User, inbox de solicitudes, ``run``, terminador del árbol.
22. **Contraejemplo:** el flujo básico de UC-05: es la interacción del actor con el sistema como caja negra, no la colaboración interna.
23. **Revisión:** al diseñar la unidad de E3.
24. **Verificación:** Sphinx procesa los diagramas; nada comprueba la correspondencia con el código.

.. _knowledge-base-methodology-work-product-model-14-familia-requisitos:

14. Familia Requisitos
----------------------

.. _knowledge-base-methodology-work-product-model-141-regla-de-negocio:

14.1 Regla de negocio
~~~~~~~~~~~~~~~~~~~~~

1. **Definición:** directiva declarativa del negocio que define algo (definicional, D) o lo obliga o prohíbe (de conducta, C), y que existiría sin el sistema.
2. **Propósito:** tener una sola autoridad para cada directiva que restringe, desencadena o define comportamientos, enlazada desde los pasos que la aplican.
3. **Responsabilidad:** el agente la propone y la clasifica; el Responsable la aprueba.
4. **Nivel:** categoría de requisito; en el eje de abstracción, la más estable (nivel 1, :ref:`jerarquía, §2 <knowledge-base-foundations-requirements-hierarchy-2-niveles>`). No es un nivel de descomposición: una BR no se descompone en BReq.
5. **Autoridad:** :doc:`reglas de negocio </requirements/business-rules>` (texto, tipo y estado); :ref:`clasificación <requirements-requirements-classification-2-reglas-de-negocio>` (tipo BABOK y modalidad); los valores, en los parámetros (§14.2).
6. **Entradas válidas:** política o hecho del dominio, regulación, decisión funcional aprobada (``D-n``), comportamiento vigente de ``main`` (reglas vigentes).
7. **Salidas:** relaciones con UC y flujos; parámetros; condiciones de FR.
8. **Identidad:** ``BR-NN``. **Práctica vigente que se aparta de la regla común:** al cambiar el significado se conserva el identificador y la versión anterior pasa a «Reglas retiradas» con su número de versión (BR-07 versión 1.0; BR-08 y BR-09 versión 2.0). Ver §19.3, C7.
9. **Estados:** por sección: vigente (10), aprobada sin implementar (45), propuesta (0), retirada (2 filas que agrupan 3 versiones). El §2 tiene además una columna «Estado» con «Aprobada» 43, «Aprobada en su orientación» 1 y un valor libre 1 («PO Tokens: decisión del Responsable»).
10. **Transiciones:** propuesta → aprobada sin implementar (decisión del Responsable) → vigente (implementada y probada en ``main``); cualquiera → retirada (con motivo). Una vigente puede quedar «divergente» de una resolución aprobada (BR-13 frente a D-16) sin cambiar de sección.
11. **Relaciones entrantes:** decisiones ``D-n`` de las que sale (columna «Estado» del §2).
12. **Relaciones salientes:** ``CONSTRAINS`` → UC, flujo, FR (columna «Usada en»; existencia de los extremos verificada); ``INFLUENCES`` → BReq (columna «Influido por» de los BReq); ``GENERATES`` → UC o flujo, solo las desencadenadoras (8 según la clasificación).
13. **Restricciones:** sin valores numéricos (van a parámetros); sin mecanismos de implementación; existe sin el sistema.
14. **Criterios de calidad:** atómica (15 compuestas registradas en H-04); tipo C o D coherente con su forma (H-03); clasificada por tipo BABOK y modalidad; sin solución técnica.
15. **Criterios de aceptación:** aprobación del Responsable de su redacción (registrada en la versión del catálogo).
16. **Evidencia mínima:** para una vigente, pruebas automáticas de ``main``; para una aprobada sin implementar, la decisión de origen.
17. **Modificación:** nueva versión del catálogo con la instrucción en el encabezado «Versión»; si cambia el significado, la versión anterior se conserva en «Reglas retiradas».
18. **Sustitución:** hoy, por versión con el mismo identificador (campo 8); una regla nueva que sustituye a otra con otro identificador declara a cuál sustituye (BR-13 «BR-32 lo sustituirá»).
19. **Retirada:** fila en «Reglas retiradas» con el motivo; el identificador se conserva.
20. **Plantilla:** :doc:`regla de negocio </standards/templates/business-rule>`.
21. **Ejemplo:** BR-15 (C): solo un reintento pedido por el User incrementa ``attempt_count``, con las exclusiones enumeradas; usada en UC-06, UC-07, UC-11 y UC-17.
22. **Contraejemplo:** BR-25 (D, cálculo): describe el recorrido de ``DownloadError.exc_info``, ``__cause__`` y ``__context__`` y la precedencia de ``winerror``; es un procedimiento de implementación dentro de una regla (§20), como BR-013 de la referencia (:ref:`análisis de kaupamex, §9 <knowledge-base-research-kaupamex-analysis-9-plantillas-frente-a-productos-reales-110>`).
23. **Revisión:** del Responsable al aprobar; revisión semántica del agente al cambiar la regla (atomicidad, tipo, ausencia de solución).
24. **Verificación:** ``check_requirements_model.py``: identificador definido una sola vez fuera de las retiradas y existencia de cada ``BR-NN`` citado. No se verifica el tipo, la atomicidad ni la ausencia de valores.

.. _knowledge-base-methodology-work-product-model-142-parametro-de-regla:

14.2 Parámetro de regla
~~~~~~~~~~~~~~~~~~~~~~~

1. **Definición:** valor configurable que una regla usa, con su clave, su valor propuesto, la evidencia que lo respalda y su estado.
2. **Propósito:** sacar los números de las reglas, para que una regla no cambie cuando cambia un valor y para que ningún valor sin evidencia se presente como regla.
3. **Responsabilidad:** el agente propone el valor con su evidencia; el Responsable lo aprueba al implementar la regla.
4. **Nivel:** requisito, por debajo de la regla que lo usa.
5. **Autoridad:** :ref:`reglas de negocio, §3 <requirements-business-rules-3-parametros>`.
6. **Entradas válidas:** medición, valor por defecto de una dependencia con su fuente, decisión del Responsable.
7. **Salidas:** clave de configuración del producto; condición de la regla.
8. **Identidad:** la clave de configuración (``retries``, ``site_block_wait_minutes``); varias claves pueden compartir fila.
9. **Estados:** medidos en las 19 filas del §3 del catálogo (1.2.1): «Pendiente» (con calificación: «sin evidencia», la decisión de la que depende), «Pendiente de medición» (con la decisión que la pide), «Propuesta» y «Vigente» (dos filas como «Vigente (sin cambio)»: valor ya efectivo en el producto). Sin vocabulario declarado en el catálogo; este contrato propone esos cuatro valores, con la calificación después de la palabra.
10. **Transiciones:** pendiente → pendiente de medición (cuando una decisión pide medirlo) → propuesta (con evidencia) → vigente (al implementar la regla con ese valor). Un valor ya efectivo por defecto de una dependencia entra como vigente con su fuente (``extractor_retries``, ``socket_timeout``). *Corrección de la 1.2.1:* el contrato de la 1.2.0 decía que el estado final no aparecía en el catálogo; aparece como «Vigente» en tres filas.
11. **Relaciones entrantes:** el artefacto cuyo comportamiento gobierna (columna «Regla»): una BR en la mayoría de las filas, pero también un SUP (``rate_limit``, ``global_rate_limit`` → SUP-P06; ``concurrent_fragments`` → SUP-P09) o una decisión (``when_blocked`` → D-2), y ninguno en ``file_access_retries`` («—»). *Corrección de la 1.2.1:* el contrato de la 1.2.0 solo admitía una regla.
12. **Relaciones salientes:** ninguna.
13. **Restricciones:** un valor sin evidencia queda pendiente; una referencia externa no es un valor aprobado.
14. **Criterios de calidad:** evidencia con fuente; artefacto gobernado existente y no retirado (regla, SUP o decisión); un parámetro sin artefacto que lo gobierne (``file_access_retries``) es un valor de configuración del diseño, no un parámetro de regla, y se registra como hallazgo.
15. **Criterios de aceptación:** valor aprobado al implementar la regla.
16. **Evidencia mínima:** la de la columna «Evidencia» (medición, fuente de la dependencia).
17. **Modificación:** al obtener una medición; no cambia la regla.
18. **Sustitución:** no aplica: el valor se actualiza en su fila.
19. **Retirada:** con la regla que lo usa.
20. **Plantilla:** sección de parámetros de la plantilla de :doc:`regla de negocio </standards/templates/business-rule>`.
21. **Ejemplo:** ``retries``, ``fragment_retries`` → BR-07; 10 y 10; evidencia: valores por defecto de la línea de comandos de yt-dlp (``options.py``); estado «Propuesta».
22. **Contraejemplo:** «1 GiB» dentro de la antigua BR-08 versión 2.0 (retirada): un valor dentro de la regla, que es lo que este tipo evita.
23. **Revisión:** al implementar la regla.
24. **Verificación:** la regla citada existe (verificador de identificadores); nada comprueba el estado ni la evidencia.

14.3 Requisito de negocio
~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Definición:** lo que el negocio necesita que el producto logre, de forma medible, y por qué existe.
2. **Propósito:** justificar los casos de uso y conectar los objetivos con el comportamiento.
3. **Responsabilidad:** el agente lo identifica; el Responsable lo aprueba.
4. **Nivel:** categoría de requisito; nivel 2 del eje de abstracción.
5. **Autoridad:** :doc:`requisitos de negocio </requirements/business-requirements>`.
6. **Entradas válidas:** objetivos de negocio, visión, necesidades, decisiones aceptadas.
7. **Salidas:** UC que lo satisfacen; medida para evaluar el producto.
8. **Identidad:** ``BReq-NN``.
9. **Estados:** candidato (los 7).
10. **Transiciones:** candidato → aprobado con su objetivo; no ha ocurrido.
11. **Relaciones entrantes:** ``JUSTIFIES`` desde un objetivo; ``INFLUENCES`` desde BR; ``SATISFIES`` desde UC y capacidades (matriz descendente verificada).
12. **Relaciones salientes:** ``GENERATES`` → UC (sin ninguna instancia: los BReq no generaron UC, §2 del catálogo).
13. **Restricciones:** sin solución técnica; no cambia el alcance aceptado.
14. **Criterios de calidad:** medible (BReq-06 sin medida); un solo resultado de negocio por BReq; distinto de una regla.
15. **Criterios de aceptación:** aprobación del Responsable junto con su objetivo.
16. **Evidencia mínima:** cobertura: cada UC aceptado o candidato con al menos un BReq (§3 del catálogo: 38 de 38 y 3 de 3).
17. **Modificación:** mientras es candidato, se edita en el catálogo con la instrucción en el encabezado; aprobado, solo por solicitud con impacto (BABOK 5.4; :ref:`control de cambios <project-management-governance-5-control-de-cambios>`), revisando su medida y los UC de «Satisfecho por».
18. **Sustitución:** un BReq nuevo declara a cuál sustituye; el anterior queda «sustituido» con su sucesor, y la matriz descendente (verificada) obliga a reasignar los UC que lo satisfacían. Ningún caso (7 candidatos).
19. **Retirada:** por decisión del Responsable; la fila queda «retirada» con su motivo y ``BReq-NN`` no se reutiliza; un UC que solo lo satisfacía queda sin BReq y el verificador (cada UC con un BReq) lo detecta, de modo que la retirada exige reasignarlo.
20. **Plantilla:** ninguna (§23).
21. **Ejemplo:** BReq-01: preservar el trabajo encolado; medido por los criterios de aceptación de UC-06, UC-11, UC-17 y por SUP-R01, SUP-R06, SUP-R07 y SUP-R09.
22. **Contraejemplo:** BR-54 (preservación ante el vencimiento comercial): es una directiva que el sistema debe cumplir, no una necesidad del negocio; por eso **influye** en BReq-05 y no lo es.
23. **Revisión:** del Responsable con los objetivos.
24. **Verificación:** ``check_requirements_model.py`` genera la matriz descendente y comprueba que cada UC tenga un BReq.

.. _knowledge-base-methodology-work-product-model-144-caso-de-uso:

14.4 Caso de uso
~~~~~~~~~~~~~~~~

1. **Definición:** objetivo de un actor con el sistema y la interacción observable que lo logra, con sus flujos alternativos y de excepción, garantías, reglas asociadas y criterios de aceptación.
2. **Propósito:** describir el comportamiento del producto desde el actor y contener, de forma implícita, las obligaciones funcionales que los FR hacen explícitas.
3. **Responsabilidad:** el agente lo especifica; el Responsable lo acepta (objetivo y flujo básico) y acepta o propone sus flujos.
4. **Nivel:** modelo de requisitos; nivel 3 del eje de abstracción. **No es un FR** ni una lista de FR.
5. **Autoridad:** su especificación en ``requirements/use-cases/``; el modelo de casos de uso es la lista, el formato (§2) y las vistas generadas.
6. **Entradas válidas:** objetivo del actor, BReq, BR desencadenadoras, decisiones aprobadas.
7. **Salidas:** FR (derivados), escenarios de prueba, criterios de aceptación, filas de realización y de cobertura de E3.
8. **Identidad:** ``UC-NN``, asignado y no reutilizado (UC-12 y UC-13 retirados conservan el suyo). Sus flujos, ``UC-NN A<n>`` y ``UC-NN E<n>``, con identidad propia dentro del UC.
9. **Estados:** tres dimensiones independientes (modelo, §5): definición (aceptado 38, candidato 3, retirado 2); implementación de cada flujo (ausente 318, implementado 72, defecto 2, divergente 2, parcial 2; 4 condicionados y 72 propuestos); verificación («prueba en desarrollo» o «sin evidencia»).
10. **Transiciones:** candidato → aceptado (Responsable); aceptado → retirado (Responsable, con motivo); un flujo: ausente → parcial → implementado, o implementado → defecto o divergente cuando la evidencia lo muestra; «propuesto» se quita al aceptar el flujo.
11. **Relaciones entrantes:** ``JUSTIFIES`` desde BReq; ``CONSTRAINS`` desde BR, SUP y ADR (sección «Reglas, requisitos y restricciones asociados»); ``GENERATES`` desde BR desencadenadoras; ``REALIZES`` desde componentes; ``VERIFIES`` desde pruebas (no verificada, H-07).
12. **Relaciones salientes:** ``SATISFIES`` → BReq; ``DEPENDS_ON`` → UC (sección «Dependencias»); pertenencia a proceso y a capacidad (**verificadas**).
13. **Restricciones:** el sujeto de cada paso es un actor o el sistema; las condiciones de fallo y las reglas transversales se enlazan, no se copian (modelo, §2).
14. **Criterios de calidad:** secciones obligatorias del modelo, §2; cada flujo con estado explícito; un objetivo por UC; sin diseño interno en los pasos.
15. **Criterios de aceptación:** aceptación del Responsable registrada en su campo «Estado».
16. **Evidencia mínima:** criterios de aceptación; verificación declarada; para flujos implementados, pruebas.
17. **Modificación:** solicitud con impacto para un UC aceptado; se registra en su campo de ampliaciones o historial y en el registro de cambios del gobierno.
18. **Sustitución:** un UC nuevo que asume una responsabilidad de otro lo declara; UC-17 asume y amplía lo que UC-13 retirado cubría sin ser su reactivación (:ref:`análisis, §13.9 <requirements-requirements-analysis-139-gobierno-de-los-identificadores>`).
19. **Retirada:** fila «Retirado» en el modelo con fecha y destino; la especificación desaparece y el identificador no se reutiliza.
20. **Plantilla:** :doc:`caso de uso </standards/templates/use-case>`; los criterios de aceptación (§16.1) son una sección suya.
21. **Ejemplo:** :doc:`UC-25 </requirements/use-cases/uc-25-manage-downloaded-media>`: objetivo, actores, disparador, estado con implementación y condiciones técnicas, flujos con marca, reglas asociadas y criterios.
22. **Contraejemplo:** FR-03.4 (catálogo de FR): una obligación del sistema dentro de un paso; no tiene actor ni objetivo propio, así que no es un caso de uso.
23. **Revisión:** del Responsable al aceptar; del agente contra el formato del modelo al cambiar.
24. **Verificación:** ``check_requirements_model.py``: título y campo «Estado», marca ``[estado: …]`` válida en cada flujo, matriz de completitud, trazabilidad, realización y cobertura de E3 generadas y al día.

.. _knowledge-base-methodology-work-product-model-145-requisito-funcional:

14.5 Requisito funcional
~~~~~~~~~~~~~~~~~~~~~~~~

1. **Definición:** obligación funcional atómica del sistema, expresada como «qué», derivada de una o varias fuentes (pasos, flujos, reglas de cálculo).
2. **Propósito:** hacer explícita y verificable, una a una, cada obligación que los casos de uso contienen.
3. **Responsabilidad:** el agente lo deriva con el procedimiento de :ref:`FR, §5 <requirements-functional-requirements-5-procedimiento-de-derivacion-cualificado-111>`; su aprobación la hereda del UC aprobado o la da el Responsable si su fuente no está aprobada.
4. **Nivel:** categoría de requisito; nivel 4 del eje de abstracción. No es el nivel «por debajo» de toda BR ni de todo UC: una BR puede no originar ningún FR y un UC no es un FR.
5. **Autoridad:** **hoy no tiene catálogo canónico** (:ref:`FR, §7 <requirements-functional-requirements-7-autoridad-del-catalogo-111>`): su autoridad es el paso del UC y el §3 es una vista generada.
6. **Entradas válidas:** paso o flujo de un UC; BR de cálculo; condición de calidad que evoluciona a función (caso 9). No lo son un SUP transversal ni una restricción.
7. **Salidas:** realización y pruebas (``REALIZES``, ``VERIFIES``).
8. **Identidad:** hoy ``FR-NN.S``, posicional (C4). Propuesta: identificador asignado, con ``FR-NN.S`` como identificador histórico (:ref:`FR, §6 y §7 <requirements-functional-requirements-6-identidad-de-los-requisitos-111>`).
9. **Estados:** heredados: definición del UC (aceptado 129, candidato 4 de los 133) y estado del flujo básico (implementado 43, pendiente 90, medidos en la vista).
10. **Transiciones:** hoy, las de su UC. Con catálogo propio: propuesto → aprobado; pendiente → implementado; vigente → sustituido (atomizado) o retirado.
11. **Relaciones entrantes:** ``CONSTRAINS`` desde BR, SUP y ADR; ``REALIZES`` desde componentes; ``VERIFIES`` desde pruebas.
12. **Relaciones salientes:** ``DERIVES_FROM`` → paso, flujo o BR (**verificada** para los pasos del flujo básico); ``refines`` → FR (sin uso).
13. **Restricciones:** no copia restricciones ni condiciones transversales; no nombra soluciones no exigidas por una decisión aprobada.
14. **Criterios de calidad:** los doce de :ref:`FR, §4.3 <requirements-functional-requirements-43-criterios-de-cualificacion-de-un-fr-44>`, con los generales del §22.
15. **Criterios de aceptación:** cumple sus criterios de calidad y su fuente está aprobada.
16. **Evidencia mínima:** fuente citada; criterio de verificación (criterio del UC o prueba).
17. **Modificación:** hoy, cambiando el paso del UC y regenerando. Con catálogo propio: en el catálogo, con su procedencia.
18. **Sustitución:** atomización: los FR nuevos declaran el histórico que sustituyen (correspondencia 1 : N).
19. **Retirada:** el identificador histórico conserva su disposición (sustituido, retirado, sin obligación).
20. **Plantilla:** :doc:`requisito funcional </standards/templates/functional-requirement>`.
21. **Ejemplo:** FR-25.2 (UC-25 paso 2): «leer los resultados registrados del job»; una obligación, verificable, sin solución.
22. **Contraejemplo:** FR-15.5 (UC-15 paso 5): «termina con código 0. La cola no cambia.»: el código lo fija SUP-F02 y «la cola no cambia» es una garantía del UC; no contiene una obligación propia (§20).
23. **Revisión:** contra los criterios de :ref:`FR, §4.3 <requirements-functional-requirements-43-criterios-de-cualificacion-de-un-fr-44>`.
24. **Verificación:** hoy, coincidencia de la vista con las especificaciones y existencia de cada ``FR-NN.S`` citado; nada semántico.

.. _knowledge-base-methodology-work-product-model-146-requisito-suplementario:

14.6 Requisito suplementario
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Definición:** requisito que no pertenece a un caso de uso concreto: atributo de calidad, restricción de diseño o de licencia, o función transversal, organizado por FURPS+.
2. **Propósito:** tener una sola autoridad para lo que se aplica a muchos comportamientos, con un criterio verificable.
3. **Responsabilidad:** el agente lo propone; el Responsable lo acepta.
4. **Nivel:** transversal; contenedor de varias categorías (no es sinónimo de RNF).
5. **Autoridad:** :doc:`especificación suplementaria </requirements/supplementary-specification>`; su clase, en la :ref:`clasificación <requirements-requirements-classification-3-requisitos-suplementarios>`.
6. **Entradas válidas:** decisiones de arquitectura, regulación y licencias, evidencia de campañas, decisiones funcionales.
7. **Salidas:** condiciones sobre UC y FR; criterios de prueba.
8. **Identidad:** ``SUP-<categoría>NN`` (13 categorías medidas: C, R, P, SEC, U, S, I, F, O, V, D, L, M).
9. **Estados:** medidos: 30 sin marca (vigentes) y 46 con una marca libre: 13 grafías, 11 valores (§9). El catálogo no declara vocabulario; el que propone este contrato es el de la :doc:`plantilla </standards/templates/supplementary-requirement>`: vigente (sin marca), aceptado sin implementar, aceptado parcial, aceptado divergente (con su riesgo), pendiente de medición (con su decisión), propuesto pendiente de aprobación.
10. **Transiciones:** propuesto → aceptado sin implementar (Responsable) → aceptado parcial → vigente (implementado y probado); aceptado → divergente cuando la evidencia contradice el requisito; aceptado → pendiente de medición cuando una decisión condiciona su valor. Propuestas por este contrato: el catálogo no las declara.
11. **Relaciones entrantes:** ADR y decisiones (columna «Origen»).
12. **Relaciones salientes:** ``CONSTRAINS`` → UC, FR (en la sección de cada UC; no se verifica que cada SUP esté citado).
13. **Restricciones:** un valor externo cambiante lleva su fuente y su fecha de comprobación (H-16); la obligación se separa del valor.
14. **Criterios de calidad:** criterio verificable; una sola clase; sin repetir lo que dice otro SUP o una BR.
15. **Criterios de aceptación:** aceptación del Responsable (fecha en el encabezado «Versión»).
16. **Evidencia mínima:** criterio y origen de cada SUP.
17. **Modificación:** nueva versión del catálogo con la instrucción; H-08 muestra un cambio con los mismos identificadores (SUP-C03, SUP-L02, SUP-U01 por ADR-0038).
18. **Sustitución:** regla común: el SUP nuevo declara en su origen a cuál sustituye y el anterior queda con la marca «sustituido por SUP-…». La práctica observada se aparta: H-08 registra un cambio por ADR-0038 aplicado con los mismos identificadores (SUP-C03, SUP-L02, SUP-U01), la misma cuestión que la decisión de identidad de las BR (§27.2), cuya recomendación aplicaría también aquí.
19. **Retirada:** la fila se conserva con la marca «retirado» y su motivo y ``SUP-<c><nn>`` no se reutiliza; los UC que lo citan en «Requisitos suplementarios» se revisan antes, porque la existencia de lo citado se verifica. Ninguno retirado.
20. **Plantilla:** :doc:`requisito suplementario </standards/templates/supplementary-requirement>`.
21. **Ejemplo:** SUP-U02: «el progreso se muestra como máximo cada ``progress_interval_seconds``»: condición transversal de calidad que el FR-03.9 no debería repetir (caso 9 de FR).
22. **Contraejemplo:** SUP-V02 («quien ejecuta una prueba no emite su veredicto»): es una práctica del proceso de validación, no una cualidad del producto, como RNF-PROC-001 de la referencia (§20).
23. **Revisión:** del Responsable al aceptar.
24. **Verificación:** ``check_requirements_model.py``: identificador único y existencia de los citados; la columna de suplementarios de la matriz de completitud busca palabras de estado pendiente. No se verifica el vocabulario de la marca.

.. _knowledge-base-methodology-work-product-model-147-requisito-no-funcional:

14.7 Requisito no funcional
~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Definición:** atributo de calidad del producto (fiabilidad, rendimiento, usabilidad, seguridad, mantenibilidad).
2. **Propósito:** expresar con qué calidad debe comportarse el producto, con una medida.
3. **Responsabilidad:** la de su SUP.
4. **Nivel:** transversal; categoría de una clasificación, no un catálogo ni un nivel.
5. **Autoridad:** la del SUP clasificado como RNF en la :ref:`clasificación, §3 <requirements-requirements-classification-3-requisitos-suplementarios>`.
6. **Entradas válidas:** las del SUP.
7. **Salidas:** criterios de medición.
8. **Identidad:** la del SUP.
9. **Estados:** los del SUP.
10. **Transiciones:** las del SUP.
11. **Relaciones entrantes:** las del SUP.
12. **Relaciones salientes:** ``CONSTRAINS`` → UC, FR.
13. **Restricciones:** en ehangor «RNF» es solo calidad; lo técnico y lo del entorno son restricciones (C6).
14. **Criterios de calidad:** medible; según COSMIC, solo un requisito de calidad puede evolucionar a requisitos funcionales.
15. **Criterios de aceptación:** los del SUP.
16. **Evidencia mínima:** medición o prueba.
17. **Modificación:** la del SUP.
18. **Sustitución:** la del SUP.
19. **Retirada:** la del SUP.
20. **Plantilla:** la del SUP, con el campo de clasificación.
21. **Ejemplo:** SUP-R03 (fiabilidad): el fallo de un job no detiene el resto de la cola.
22. **Contraejemplo:** SUP-C13 (condiciones de Google Play): restricción externa, no atributo de calidad.
23. **Revisión:** la del SUP.
24. **Verificación:** la del SUP.

14.8 Restricción
~~~~~~~~~~~~~~~~

1. **Definición:** condición que limita las alternativas de solución o de comportamiento sin ser una obligación funcional.
2. **Propósito:** que el diseño y los FR respeten límites externos o decididos sin copiarlos.
3. **Responsabilidad:** la de su artefacto (Responsable para SUP y BR; Arquitectura para ADR).
4. **Nivel:** categoría transversal en tres catálogos.
5. **Autoridad:** SUP de restricción (``SUP-C…``, 13), BR de restricción (30 según la clasificación) y ADR (38).
6. **Entradas válidas:** plataforma, licencias, tiendas, decisiones de arquitectura, decisiones del Responsable.
7. **Salidas:** relaciones ``CONSTRAINS``.
8. **Identidad:** la del artefacto.
9. **Estados:** los del artefacto.
10. **Transiciones:** las del artefacto.
11. **Relaciones entrantes:** decisiones que la originan.
12. **Relaciones salientes:** ``CONSTRAINS`` → UC, flujo, FR.
13. **Restricciones:** una restricción externa cambiante lleva fuente y fecha (:ref:`investigación externa, §6 <knowledge-base-methodology-external-research-6-restricciones-externas-cambiantes>`); un límite de autorización del proyecto no es una restricción del producto (corrección de la 2.7.0).
14. **Criterios de calidad:** origen identificable; no se presenta como FR.
15. **Criterios de aceptación:** los del artefacto.
16. **Evidencia mínima:** fuente y fecha si cambia.
17. **Modificación:** la del artefacto; las externas, cuando cambia la fuente.
18. **Sustitución:** la del artefacto (``SUPERSEDES`` en ADR).
19. **Retirada:** la del artefacto.
20. **Plantilla:** la del artefacto que la contiene.
21. **Ejemplo:** ADR-0038 restringe UC-01 (ffmpeg fuera del repositorio, obtenido y verificado).
22. **Contraejemplo:** «no autorizado implementar cuentas obligatorias» (:ref:`modelo de negocio, §2 <business-business-model-and-case-2-modelo-de-negocio>`): límite de autorización del proyecto, no restricción del producto, como dice el propio documento.
23. **Revisión:** la del artefacto.
24. **Verificación:** existencia de los identificadores citados.

14.9 Condición de fallo
~~~~~~~~~~~~~~~~~~~~~~~

1. **Definición:** situación de fallo reconocible, con su causa y detección, alcance, temporalidad, tratamiento actual y garantía para el usuario.
2. **Propósito:** documentar una sola vez los flujos de fallo transversales que muchos UC enlazan.
3. **Responsabilidad:** el agente la cualifica con la evidencia de yt-dlp y del producto; el Responsable aprueba las garantías.
4. **Nivel:** requisito transversal de comportamiento ante fallos.
5. **Autoridad:** :doc:`catálogo de condiciones de fallo </requirements/failure-conditions>`.
6. **Entradas válidas:** excepciones de yt-dlp y del sistema, evidencia de campañas, reglas BR-22 y BR-25.
7. **Salidas:** valores de ``FailureReason``, mensajes al User (SUP-U05), flujos alternativos que la enlazan.
8. **Identidad:** nombre de la condición, único en el catálogo; el valor de ``FailureReason`` (``UNSUPPORTED_URL``) es un atributo y no la identidad, porque varias condiciones comparten valor (``FILESYSTEM`` en las de almacenamiento del §3 del catálogo). Sin identificador del catálogo.
9. **Estados:** columna «Hoy» (tratamiento implementado) frente a «Garantía» (aceptada); algunas «Sin regla» (transmisión en directo, R-26); propuestas de la 2.5.0 «pendientes de aprobación».
10. **Transiciones:** propuesta → garantía aceptada → implementada.
11. **Relaciones entrantes:** BR-22 y BR-25 (clasificación de la causa).
12. **Relaciones salientes:** enlazada desde flujos de UC (referencia, no relación del catálogo).
13. **Restricciones:** sin evasión de restricciones de los sitios.
14. **Criterios de calidad:** alcance y temporalidad explícitos; indica si reintentar sirve.
15. **Criterios de aceptación:** garantía aprobada con su UC.
16. **Evidencia mínima:** excepción o código que la detecta.
17. **Modificación:** al cambiar yt-dlp o el clasificador.
18. **Sustitución:** una condición que se divide o se agrupa conserva su nombre en la fila resultante y la versión del catálogo registra el cambio (precedente: la versión 1.2 «separa las condiciones de almacenamiento»). El valor de ``FailureReason`` no cambia de significado: se persiste en la base de datos de los jobs (``ehangor/job_storage/sqlite_job_store.py`` guarda ``failure_reason.value``), así que cambiarlo exige una migración y es diseño (ADR), no un cambio del catálogo.
19. **Retirada:** solo cuando la causa ya no puede ocurrir (yt-dlp deja de producirla o el clasificador la absorbe en otra condición), por :ref:`control de cambios <project-management-governance-5-control-de-cambios>`, porque altera una garantía aprobada; la fila se conserva marcada «retirada» con el motivo y la versión del catálogo, y el valor de ``FailureReason`` no se reutiliza para otra condición mientras haya jobs guardados con él. Ninguna condición se ha retirado.
20. **Plantilla:** ninguna.
21. **Ejemplo:** «URL no soportada»: ``UnsupportedError``, alcance job, definitiva, ``FAILED`` ``UNSUPPORTED_URL``, reintentar no sirve.
22. **Contraejemplo:** la transmisión programada como fallo: el propio catálogo remite a BR-24, que la trata como aplazamiento, no como fallo.
23. **Revisión:** al actualizar yt-dlp.
24. **Verificación:** SUP-U05 exige una prueba que recorra ``FailureReason`` (aceptado sin implementar); nada comprueba el catálogo.

**Completado en la 1.2.1 (§44):** los campos 18 y 19, desconocidos en la 1.2.0, se fijan con el nombre como identidad (campo 8), la historia de versiones del catálogo y la persistencia de ``FailureReason``. Asignar un identificador propio a las condiciones sería una mejora de la identidad, no una condición para completar el contrato.

15. Familia Gobernanza
----------------------

.. _knowledge-base-methodology-work-product-model-151-decision-de-analisis:

15.1 Decisión de análisis
~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Definición:** resolución de una cuestión funcional o de producto que el análisis no puede cerrar solo, con su resolución funcional aprobada separada de su cualificación técnica.
2. **Propósito:** que una necesidad con varias respuestas posibles quede resuelta por quien tiene la autoridad, con alternativas, evidencia e impacto.
3. **Responsabilidad:** el agente la plantea con alternativas y evidencia; decide el Responsable o la responsabilidad que el registro nombra (Requisitos, Arquitectura, Gestión del producto).
4. **Nivel:** gobierno del análisis.
5. **Autoridad:** definición y argumento en el :ref:`análisis de requisitos <requirements-requirements-analysis-9-decisiones>` (D-1 a D-21 en la tabla del §9.1 y su detalle en el §9.2; D-22 a D-28 como encabezados ``### D-n`` en los §15 y §16); estado en el :ref:`registro de decisiones <project-management-governance-8-registro-de-decisiones>`.
6. **Entradas válidas:** necesidad que admite varias respuestas; evidencia de experimentos e inspección; referencias.
7. **Salidas:** reglas (columna «Estado» del §2 de reglas), UC afectados, condiciones técnicas de flujos, ADR.
8. **Identidad:** ``D-n`` sin ceros a la izquierda, asignado y no reutilizado.
9. **Estados:** en el registro, Aprobada 24 y Pendiente 4 (vocabulario «Aprobada, Pendiente, Sustituida»). Además, un **estado técnico** en el análisis con siete valores declarados («Cualificada», «Recomendada con evidencia», «Condicionada», «Pendiente de medición», «Pendiente de Windows», …). En la prosa de D-22 a D-24 el estado se escribe «resuelta» (§20).
10. **Transiciones:** pendiente → aprobada (resolución funcional del Responsable); aprobada → sustituida por otra ``D-n``; el estado técnico evoluciona con la evidencia sin cambiar la resolución.
11. **Relaciones entrantes:** ``EVIDENCES`` desde experimentos; ``DEPENDS_ON`` desde otras decisiones (análisis, §13.10).
12. **Relaciones salientes:** origina BR y condiciones de flujos; ``SUPERSEDES`` → la decisión que sustituye.
13. **Restricciones:** no excede la autoridad que la originó (gobierno, §9); la resolución funcional no elige tecnología.
14. **Criterios de calidad:** necesidad, alternativas con motivo de descarte, evidencia, impacto, criterios de aceptación y limitación declarados (lista del §9.2 del análisis).
15. **Criterios de aceptación:** resolución del Responsable registrada con la instrucción.
16. **Evidencia mínima:** la evidencia citada en su fila o detalle.
17. **Modificación:** la resolución aprobada solo cambia por otra decisión; el estado técnico, con nueva evidencia.
18. **Sustitución:** estado «Sustituida» en el registro (ninguna hoy).
19. **Retirada:** no prevista: una decisión se sustituye, no se retira.
20. **Plantilla:** :doc:`decisión </standards/templates/decision>`.
21. **Ejemplo:** D-16 (identidad): resolución aprobada, alternativa recomendada, evidencia por inspección, UC afectados y la divergencia de BR-13 registrada.
22. **Contraejemplo:** ADR-0030 (reclamación de archivos finales): decisión **técnica** de arquitectura con su propio registro y estados (§15.2).
23. **Revisión:** del Responsable; control semántico de las significativas (:ref:`gobierno, §9 <project-management-governance-9-control-semantico-de-las-decisiones-significativas>`).
24. **Verificación:** ``check_requirements_model.py``: cada ``D-n`` definida tiene una fila en el registro con un estado del vocabulario, y cada ``D-n`` citada existe.

.. _knowledge-base-methodology-work-product-model-152-decision-de-arquitectura:

15.2 Decisión de arquitectura
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Definición:** registro de una decisión técnica significativa: contexto, opciones consideradas, decisión y consecuencias.
2. **Propósito:** conservar por qué la solución es como es y qué sustituye a qué.
3. **Responsabilidad:** Arquitectura (el agente la redacta); la acepta el Responsable.
4. **Nivel:** diseño.
5. **Autoridad:** su archivo ``architecture/decisions/adr-NNNN-…md``; índice en el :doc:`registro de ADR </architecture/decisions/index>`, que fija su formato.
6. **Entradas válidas:** requisitos y decisiones de análisis, experimentos, inspección del código.
7. **Salidas:** restricciones sobre UC, FR y SUP; realización.
8. **Identidad:** ``ADR-NNNN`` con cuatro cifras y el archivo ``adr-NNNN-<tema>.md``.
9. **Estados:** campo «Estado» de cada archivo: Aceptada 31, Orientación aceptada 2, Reemplazada 2, Propuesta 3 (en tres grafías: «Propuesta», «Propuesta **cualificada**», «Propuesta, recomendada con evidencia»).
10. **Transiciones:** propuesta → aceptada (u orientación aceptada) → reemplazada por otro ADR. El índice registra además «ajustada», «aclarada», «completada» por otros ADR sin cambiar el estado.
11. **Relaciones entrantes:** ``EVIDENCES`` desde experimentos (T33 → ADR-0029).
12. **Relaciones salientes:** ``SUPERSEDES`` («Reemplaza»: ADR-0038 → ADR-0005); ``CONSTRAINS`` → UC, FR.
13. **Restricciones:** no aprueba requisitos; una decisión técnica no se escribe como regla de negocio.
14. **Criterios de calidad:** contexto, opciones con motivo y consecuencias; la decisión sustituida declara a su sucesor.
15. **Criterios de aceptación:** aceptación del Responsable en su campo «Estado» y en el índice.
16. **Evidencia mínima:** la de su contexto (experimento, inspección).
17. **Modificación:** una aceptada no se reescribe: se ajusta con otro ADR que lo declara («Ajusta»).
18. **Sustitución:** «Reemplaza» en el nuevo y «Reemplazada por» en el anterior.
19. **Retirada:** por sustitución; no hay retirada sin sucesor.
20. **Plantilla:** ninguna nueva: el formato lo fija el :doc:`registro de ADR </architecture/decisions/index>`; una plantilla aquí lo duplicaría, como las dos plantillas de ADR de la referencia (F-22).
21. **Ejemplo:** ADR-0038: «Reemplaza» ADR-0005 y «Ajusta» ADR-0006, ADR-0007, ADR-0018 y ADR-0020.
22. **Contraejemplo:** D-19 (perfiles fijados al encolar): resolución funcional de análisis, no decisión de arquitectura.
23. **Revisión:** del Responsable al aceptar.
24. **Verificación:** enlaces del índice; nada comprueba el estado ni la reciprocidad de «Reemplaza».

.. _knowledge-base-methodology-work-product-model-153-solicitud-de-cambio:

15.3 Solicitud de cambio
~~~~~~~~~~~~~~~~~~~~~~~~

1. **Definición:** petición formal del Responsable que requiere tratamiento: cambiar productos de trabajo, la planificación o el alcance.
2. **Propósito:** dar origen trazable a los cambios y separarlos de las observaciones de la ejecución.
3. **Responsabilidad:** la emite el Responsable; el agente la registra y la ejecuta.
4. **Nivel:** gobierno del proyecto.
5. **Autoridad:** :ref:`registro de solicitudes y hallazgos <requirements-traceability-6-solicitudes-de-cambio-y-hallazgos>`.
6. **Entradas válidas:** instrucción operativa del Responsable. No lo es una tarea técnica ni una decisión de diseño (lección de la referencia, :ref:`kaupamex, §14 <knowledge-base-research-kaupamex-analysis-14-ejemplos-reales-ampliados-111-22>`).
7. **Salidas:** cambios en productos, hallazgos, obligaciones de la matriz de cumplimiento.
8. **Identidad:** ``S-NN``.
9. **Estados:** columna «Disposición» en texto, que empieza por «Ejecutada» en las cuatro (S-01 a S-04, medido en la 1.2.1). Vocabulario propuesto, el del ciclo 6 de la gestión de configuración: recibida, en ejecución, ejecutada; la solicitud de la instrucción en curso (1.2.1) no tiene fila todavía, y su registro corresponde al cierre de la ejecución.
10. **Transiciones:** recibida → en ejecución → ejecutada (ciclo 6 de la :ref:`gestión de configuración, §2 <standards-configuration-management-2-ciclos-de-vida-52>`).
11. **Relaciones entrantes:** ninguna.
12. **Relaciones salientes:** origina hallazgos y cambios (texto; no es una relación del catálogo).
13. **Restricciones:** «petición» y «solicitud externa» son conceptos del dominio; esta es «solicitud de cambio» (:ref:`jerarquía, §7 <knowledge-base-foundations-requirements-hierarchy-7-requisito-solicitud-y-requerimiento-de-subsanacion>`).
14. **Criterios de calidad:** origen y disposición explícitos.
15. **Criterios de aceptación:** no aplica: la solicitud la emite la autoridad.
16. **Evidencia mínima:** el texto de la instrucción y la matriz de cumplimiento.
17. **Modificación:** no aplica: una instrucción entregada no cambia.
18. **Sustitución:** no aplica.
19. **Retirada:** no aplica.
20. **Plantilla:** ninguna (§23).
21. **Ejemplo:** S-03: instrucción ehangor 1.1.1, ejecutada, con su cumplimiento en la matriz.
22. **Contraejemplo:** H-05 («5 objetivos de negocio y 7 BReq»): requisitos candidatos, no una petición del Responsable.
23. **Revisión:** cierre de la instrucción.
24. **Verificación:** la matriz de cumplimiento verifica las obligaciones de cada instrucción.

15.4 Riesgo
~~~~~~~~~~~

1. **Definición:** incertidumbre que, si ocurre, afecta al producto o al proyecto, con probabilidad, impacto, exposición, mitigación y estado.
2. **Propósito:** ordenar el trabajo para neutralizar primero lo de mayor exposición y no cerrar en falso lo que depende de Windows.
3. **Responsabilidad:** el agente lo identifica y propone su tratamiento; el Responsable decide la respuesta.
4. **Nivel:** gobierno (PMBOK, riesgo).
5. **Autoridad:** :doc:`lista de riesgos </project-management/risk-list>`.
6. **Entradas válidas:** análisis, campañas, investigación de plataformas y canales.
7. **Salidas:** mitigaciones asignadas a iteraciones y unidades; criterios de regresión o de cierre.
8. **Identidad:** ``R-NN``.
9. **Estados:** la lista declara cuatro («Abierto», «Mitigado (Linux)», «Mitigado», «Cerrado») y una clasificación aparte. La columna real tiene 25 que empiezan por «Abierto», 8 «Mitigado», 5 «Cerrado», 2 «Defecto», 1 «Divergencia», 1 «Condicionado» (§9).
10. **Transiciones:** abierto → mitigado (Linux) → mitigado (con evidencia en Windows) o cerrado (sin dependencia de Windows). Ninguno que dependa de Windows se cierra con evidencia de Linux.
11. **Relaciones entrantes:** ``EVIDENCES`` desde experimentos y campañas.
12. **Relaciones salientes:** asociado a flujos y unidades (columna «Escenario»).
13. **Restricciones:** un riesgo no se elimina porque exista una solución documentada; un defecto no se corrige con un cambio documental.
14. **Criterios de calidad:** causa, efecto, respuesta y criterio de cierre; estado y clasificación en columnas distintas.
15. **Criterios de aceptación:** respuesta decidida por el Responsable.
16. **Evidencia mínima:** criterio de regresión o de cierre comprobable.
17. **Modificación:** al cerrar cada iteración (campo «Revisión» de la lista).
18. **Sustitución:** un riesgo no se sustituye: si cambia su causa, es otro riesgo con otro ``R-NN`` y el anterior se cierra con referencia al nuevo; si solo cambia su exposición o su mitigación, se modifica (campo 17). Propuesta de este contrato (1.2.1); no hay ningún caso.
19. **Retirada:** «Cerrado» con su evidencia; en ehangor, cerrados por la transición (R-08 y R-09, H-09).
20. **Plantilla:** ninguna (§23).
21. **Ejemplo:** R-14: «Mitigado (Linux)», escenario UC-03 A7, UC-06 A7 y A8, criterio de cierre en las pruebas ``windows``.
22. **Contraejemplo:** R-24 con estado «Divergencia»: describe un comportamiento que ya contradice una resolución (BR-07, SUP-R11); es un defecto conocido, no una incertidumbre (§20).
23. **Revisión:** al cerrar cada iteración.
24. **Verificación:** existencia de los ``R-NN`` citados; nada comprueba el vocabulario de estados.

.. _knowledge-base-methodology-work-product-model-155-hallazgo:

15.5 Hallazgo
~~~~~~~~~~~~~

1. **Definición:** resultado significativo del análisis, la investigación o la verificación que exige una disposición: defecto, incumplimiento, brecha, ambigüedad o divergencia.
2. **Propósito:** que ninguna observación se pierda ni se convierta sola en tarea, regla o requisito: termina en un mecanismo existente.
3. **Responsabilidad:** el agente lo registra con su disposición propuesta; el Responsable decide las que le corresponden.
4. **Nivel:** gobierno.
5. **Autoridad:** :ref:`registro de solicitudes y hallazgos <requirements-traceability-6-solicitudes-de-cambio-y-hallazgos>` para ``H-NN``; las brechas ``G-NN`` y ambigüedades ``A-NN``, en el modelo que las detecta.
6. **Entradas válidas:** ejecución de una instrucción, investigación, verificador, revisión.
7. **Salidas:** corrección, riesgo, decisión pendiente, requisito propuesto o limitación registrada.
8. **Identidad:** ``H-NN`` en el registro; ``G-NN`` y ``A-NN`` en sus modelos.
9. **Estados:** no hay columna de estado: la «Disposición» dice «Corregido», «Pendiente…», «Registrado», «Resuelto». La columna «Tipo» tenía 12 valores en las 31 filas ``H`` de la 1.2.0 (§9); medida de nuevo en la 1.2.1: 13 valores en 37 filas al revisar el contrato y en 42 filas al cerrar la integración (``982765d``), con «Bloqueo» (H-37) como valor nuevo fuera del vocabulario de la :doc:`plantilla </standards/templates/finding>`.
10. **Transiciones:** abierto → dispuesto (corregido, trasladado a su mecanismo o pendiente del Responsable).
11. **Relaciones entrantes:** la solicitud o la verificación que lo produce.
12. **Relaciones salientes:** el mecanismo destino (riesgo, decisión, catálogo); ``conflicts_with`` se registra como hallazgo, no como relación (:ref:`relaciones, §4 <knowledge-base-traceability-semantic-relations-4-reconciliacion-con-las-relaciones-de-la-instruccion-110>`).
13. **Restricciones:** no es un segundo backlog; un hallazgo no es una obligación.
14. **Criterios de calidad:** un tipo de un vocabulario cerrado; disposición con destino; evidencia del hecho.
15. **Criterios de aceptación:** disposición registrada; las del Responsable, con su decisión.
16. **Evidencia mínima:** la comprobación que lo demuestra (orden, archivo).
17. **Modificación:** solo la disposición cambia.
18. **Sustitución:** no aplica.
19. **Retirada:** no: queda dispuesto con su identificador.
20. **Plantilla:** :doc:`hallazgo </standards/templates/finding>`.
21. **Ejemplo:** H-21: defecto del verificador (identificador definido dos veces no detectado), corregido con ``duplicate_definition_problems`` y 4 pruebas.
22. **Contraejemplo:** H-05 («Requisito candidato»: 5 objetivos y 7 BReq): no es un hallazgo sino el estado de unos requisitos; y H-11 («Trabajo pendiente»): es planificación (§20).
23. **Revisión:** al cerrar la instrucción.
24. **Verificación:** ninguna sobre el registro.

16. Familia Calidad
-------------------

.. _knowledge-base-methodology-work-product-model-161-criterio-de-aceptacion:

16.1 Criterio de aceptación
~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Definición:** condición observable y comprobable que el comportamiento de un caso de uso debe cumplir para considerarse satisfecho.
2. **Propósito:** dar a cada UC una medida de satisfacción de la que salgan las pruebas.
3. **Responsabilidad:** el agente lo escribe con el UC; se acepta con el UC.
4. **Nivel:** verificación del requisito; dentro del UC. Distinto del criterio de aceptación de un **producto de trabajo** (campo 15 de cada contrato; C5).
5. **Autoridad:** sección «Criterios de aceptación» de cada especificación.
6. **Entradas válidas:** objetivo, garantías y flujos del UC; reglas y SUP asociados.
7. **Salidas:** escenarios de prueba; criterios de medida de BReq y SUP que lo citan (SUP-R06 → «UC-11, criterio 1»).
8. **Identidad:** «``UC-NN``, criterio n», posicional (C4).
9. **Estados:** ninguno propio; el de su UC.
10. **Transiciones:** no aplica.
11. **Relaciones entrantes:** ``VERIFIES`` desde pruebas (no verificada, H-07).
12. **Relaciones salientes:** ninguna.
13. **Restricciones:** observable desde fuera del sistema; sin detalles de implementación.
14. **Criterios de calidad:** discriminante (falla si el comportamiento falta); uno por condición.
15. **Criterios de aceptación:** los del UC.
16. **Evidencia mínima:** una prueba o un escenario que lo cubre.
17. **Modificación:** con su UC; un cambio de numeración rompe las citas posicionales.
18. **Sustitución:** con su UC.
19. **Retirada:** con su UC.
20. **Plantilla:** sección de la plantilla de :doc:`caso de uso </standards/templates/use-case>`.
21. **Ejemplo:** UC-11, criterio 1: «una restricción del sitio o un corte de conectividad nunca dejan un job ``FAILED`` ni incrementan su ``attempt_count``».
22. **Contraejemplo:** «Criterio de aceptación» de un contrato de este modelo (campo 15): condición para aprobar un artefacto, no comportamiento.
23. **Revisión:** con el UC.
24. **Verificación:** el verificador los cuenta (137, columna «Criterios» de la matriz de completitud); nada comprueba su cobertura por pruebas.

16.2 Realización
~~~~~~~~~~~~~~~~

1. **Definición:** correspondencia entre un caso de uso y la solución: responsabilidades, componentes actuales, contratos que faltan, persistencia, pruebas que demostrarán la conformidad, unidades y estado de diseño.
2. **Propósito:** saber qué parte de la solución hace posible cada UC y qué falta.
3. **Responsabilidad:** Arquitectura.
4. **Nivel:** diseño.
5. **Autoridad:** tabla ``uc-realization`` del :ref:`diseño, Parte 3, §12 <architecture-03-target-architecture-and-evolution-12-realizacion-de-los-26-casos-de-uso>`, generada y comprobada.
6. **Entradas válidas:** UC aceptados y candidatos; componentes y contratos del diseño.
7. **Salidas:** unidades de E3; pruebas previstas.
8. **Identidad:** por UC (una fila).
9. **Estados:** «Definido» 24, «Condicionado» 10, «Realizado» 4, «Candidato» 3 (vocabulario controlado).
10. **Transiciones:** candidato → definido → realizado; definido → condicionado cuando depende de una decisión o de una medición.
11. **Relaciones entrantes:** ninguna.
12. **Relaciones salientes:** ``REALIZES`` → UC (**verificada**: una fila por UC aceptado o candidato).
13. **Restricciones:** no es evidencia de que el comportamiento funcione.
14. **Criterios de calidad:** una fila por UC; componentes que existen o declarados como faltantes.
15. **Criterios de aceptación:** revisión de Arquitectura.
16. **Evidencia mínima:** la tabla generada al día.
17. **Modificación:** al cambiar el diseño; se regenera.
18. **Sustitución:** no aplica.
19. **Retirada:** con su UC.
20. **Plantilla:** ninguna: la estructura la fija el verificador.
21. **Ejemplo:** fila UC-01: verificar dependencias y capacidades, ``diagnostics``, ``ffmpeg_discovery``, ``media_extraction``, U6, U8, U12, «Definido».
22. **Contraejemplo:** el resultado de T33 en Windows: evidencia de una decisión, no correspondencia de un UC con componentes.
23. **Revisión:** de Arquitectura.
24. **Verificación:** ``check_requirements_model.py`` (tablas ``uc-realization`` y ``platform-applicability``).

16.3 Prueba
~~~~~~~~~~~

1. **Definición:** mecanismo automático que comprueba un comportamiento y falla si el comportamiento falta.
2. **Propósito:** proteger el comportamiento frente a regresiones y verificar flujos y criterios.
3. **Responsabilidad:** el agente la escribe con TDD (ADR-0021, ADR-0024).
4. **Nivel:** verificación.
5. **Autoridad:** ``tests/``; su selección y ejecución, ``run_checks.py`` y pytest.
6. **Entradas válidas:** criterios de aceptación, flujos, reglas, contratos.
7. **Salidas:** resultado de pytest (código de salida, conteo).
8. **Identidad:** ruta y nombre de la prueba.
9. **Estados:** satisfactoria, fallida, deseleccionada (marcas ``windows`` y ``network``); en el cierre de la 1.1.1: 691 satisfactorias y 15 deseleccionadas (:ref:`política de evidencia <quality-verification-model-9-politica-de-evidencia>`).
10. **Transiciones:** roja → verde (TDD); verde → roja ante una regresión.
11. **Relaciones entrantes:** ninguna.
12. **Relaciones salientes:** ``VERIFIES`` → FR, flujo, criterio (no declarada por convención: H-07).
13. **Restricciones:** una prueba en Linux no es evidencia de Windows, Android ni iOS; no escribe en el estado real del usuario.
14. **Criterios de calidad:** discriminante; independiente del entorno real; nombre que dice el comportamiento.
15. **Criterios de aceptación:** pasa en ``run_checks.py``.
16. **Evidencia mínima:** código de salida de pytest en el registro de cierre.
17. **Modificación:** con el comportamiento que protege.
18. **Sustitución:** no aplica.
19. **Retirada:** con el comportamiento.
20. **Plantilla:** ninguna: la estructura la dictan pytest y las convenciones del código.
21. **Ejemplo:** ``test_keep_waiting_runs_jobs_enqueued_after_the_queue_emptied`` (``tests/job_queue/test_run_queue_job_requests.py``), con el comentario «UC-03 A5».
22. **Contraejemplo:** ``tools/experiments/process_tree_termination.py`` (T33): instrumento de un experimento que aporta evidencia en una fecha y un entorno; no protege el comportamiento en cada ejecución.
23. **Revisión:** revisión centrada en las pruebas (ADR-0024).
24. **Verificación:** ``run_checks.py`` (pytest).

.. _knowledge-base-methodology-work-product-model-164-experimento:

16.4 Experimento
~~~~~~~~~~~~~~~~

1. **Definición:** procedimiento diseñado para responder una pregunta concreta que una decisión, un riesgo o un requisito necesitan, con su instrumento, entorno y resultados.
2. **Propósito:** obtener evidencia antes de decidir o de cerrar un riesgo.
3. **Responsabilidad:** el agente lo diseña y lo ejecuta; en Windows lo ejecuta el Evaluador.
4. **Nivel:** verificación (cualificación de decisiones).
5. **Autoridad:** su documento en :doc:`quality/experiments/ </quality/index>` con su script en ``tools/experiments/``.
6. **Entradas válidas:** una pregunta o hipótesis ligada a una decisión, un riesgo o un requisito.
7. **Salidas:** evidencia (§16.5) y su interpretación.
8. **Identidad:** nombre del documento y, si lo tiene, de la tarea (T33).
9. **Estados:** los documentos no los declaran; en la práctica, diseñado, ejecutado por entorno (secciones de resultados por plataforma de T33) e interpretado (sección de interpretación o consumidor que lo cita). Vocabulario propuesto por este contrato (1.2.1): diseñado, ejecutado en ``<entorno>``, interpretado; un entorno no ejecutado se declara (plantilla, campo «Resultados por entorno»).
10. **Transiciones:** diseñado → ejecutado por entorno → interpretado por su consumidor.
11. **Relaciones entrantes:** la decisión o el riesgo que lo pide.
12. **Relaciones salientes:** ``EVIDENCES`` → decisión, flujo, riesgo.
13. **Restricciones:** solo actúa sobre lo que crea; el resultado crudo se versiona.
14. **Criterios de calidad:** pregunta, instrumento, entorno, aislamiento, consumidor y resultados declarados.
15. **Criterios de aceptación:** su consumidor acepta la interpretación.
16. **Evidencia mínima:** resultado en bruto versionado.
17. **Modificación:** un experimento ejecutado no se reescribe; se añade una ejecución.
18. **Sustitución:** no aplica.
19. **Retirada:** no aplica: queda como registro.
20. **Plantilla:** :doc:`experimento </standards/templates/experiment>`.
21. **Ejemplo:** :doc:`T33 </quality/experiments/t33-process-tree-termination>`: árbol de procesos, escenarios, resultados en Linux y en Windows, al servicio de ADR-0029.
22. **Contraejemplo:** :download:`closure-1-1-1-checks.json <../../quality/experiments/closure-1-1-1-checks.json>`: registro de cierre producido por un mecanismo, sin pregunta ni hipótesis: es evidencia (§16.5).
23. **Revisión:** de su consumidor.
24. **Verificación:** ninguna automática.

.. _knowledge-base-methodology-work-product-model-165-evidencia:

16.5 Evidencia
~~~~~~~~~~~~~~

1. **Definición:** resultado fechado y reproducible, con su entorno, que demuestra un hecho.
2. **Propósito:** respaldar estados, decisiones y cierres sin depender del contexto conversacional.
3. **Responsabilidad:** la produce el mecanismo o el experimento; la versiona el agente.
4. **Nivel:** verificación.
5. **Autoridad:** archivo versionado; su clase la fija la :ref:`política de evidencia <quality-verification-model-9-politica-de-evidencia>`.
6. **Entradas válidas:** ejecución de un experimento, de un verificador o de una campaña.
7. **Salidas:** respaldo citado por decisiones, riesgos y matrices.
8. **Identidad:** ruta del archivo, con el commit o la ejecución en su nombre (``t33-windows-results-f3e041a.json``).
9. **Estados:** clases de la política: durable, reproducible, temporal, histórica, generada, descartable (ciclo 7: producida → versionada → citada).
10. **Transiciones:** producida → versionada → citada; o temporal → descartada.
11. **Relaciones entrantes:** el experimento o el mecanismo que la produce.
12. **Relaciones salientes:** ``EVIDENCES`` → decisión, flujo, riesgo.
13. **Restricciones:** una cita a evidencia temporal no vale; una evidencia de Linux no lo es de Windows.
14. **Criterios de calidad:** commit, entorno, versiones, fecha y código de salida registrados (los doce campos de la política para los cierres).
15. **Criterios de aceptación:** no aplica: se acepta la interpretación, no la evidencia.
16. **Evidencia mínima:** no aplica (es la evidencia).
17. **Modificación:** no se modifica.
18. **Sustitución:** una ejecución nueva añade otro archivo.
19. **Retirada:** solo la descartable; la durable se conserva.
20. **Plantilla:** ninguna: la producen los mecanismos (``run_checks.py --record``) y los scripts de experimentos (§23).
21. **Ejemplo:** :download:`t33-windows-results-f3e041a.json <../../quality/experiments/t33-windows-results-f3e041a.json>`: resultado de T33 en Windows sobre un commit identificado.
22. **Contraejemplo:** :doc:`t33-process-tree-termination.md </quality/experiments/t33-process-tree-termination>`: el documento del experimento (pregunta, escenarios, orden e interpretación) no es evidencia; lo son los JSON que enlaza. *Sustituido en la 1.2.1:* el contraejemplo de la 1.2.0 («una salida truncada para presentarla») no era un artefacto real.
23. **Revisión:** del consumidor que la cita.
24. **Verificación:** la evidencia citada existe (enlaces del verificador); ``run_checks.py --record`` registra ``worktree_clean``.

17. Familia Gestión
-------------------

17.1 Plan de iteración
~~~~~~~~~~~~~~~~~~~~~~

1. **Definición:** alcance, unidades, dependencias, criterios de terminación y migración de una iteración.
2. **Propósito:** ordenar la ejecución de un alcance aceptado y decir cuándo termina.
3. **Responsabilidad:** el agente lo propone; el Responsable autoriza su ejecución.
4. **Nivel:** gestión del proyecto.
5. **Autoridad:** :doc:`plan de E1 </project-management/iteration-plan-e1>`, :doc:`plan de E2 </project-management/iteration-plan-e2>`, :doc:`plan de E3 </project-management/iteration-plan-e3>`.
6. **Entradas válidas:** UC aceptados, realización, riesgos, decisiones.
7. **Salidas:** unidades ``U<n>``, tablas ``e3-coverage`` y ``e3-dependencies``.
8. **Identidad:** iteración ``E<n>``; unidades ``U<n>`` dentro de la iteración.
9. **Estados:** de la iteración, en su encabezado (E3: «Planificada; ejecución no autorizada»); de cada flujo en la planificación: «Planificado», «Futuro», «Candidato», «Bloqueado», «No aplicable» (verificados).
10. **Transiciones:** planificada → autorizada → en ejecución → cerrada (cierre delimitado por alcance, ADR-0023).
11. **Relaciones entrantes:** realización (unidades por UC).
12. **Relaciones salientes:** ``DEPENDS_ON`` entre unidades (**verificada**: grafo sin ciclos).
13. **Restricciones:** aceptar un UC no autoriza implementarlo; iteraciones por alcance, no por duración.
14. **Criterios de calidad:** cada flujo pendiente en una sola unidad; dependencias sin ciclos.
15. **Criterios de aceptación:** autorización del Responsable.
16. **Evidencia mínima:** tablas generadas al día.
17. **Modificación:** por solicitud del Responsable; el registro de cambios del gobierno la anota.
18. **Sustitución:** no aplica.
19. **Retirada:** al cerrar la iteración, queda como registro.
20. **Plantilla:** ninguna.
21. **Ejemplo:** E3 con U1 a U16 y su grafo de dependencias.
22. **Contraejemplo:** la :doc:`hoja de ruta </product/product-roadmap>`: horizontes sin fechas ni unidades; la 2.7.0 la separó de la planificación.
23. **Revisión:** del Responsable al autorizar.
24. **Verificación:** ``check_requirements_model.py`` (cobertura y dependencias de E3).

17.2 Hoja de ruta
~~~~~~~~~~~~~~~~~

1. **Definición:** orden de los horizontes del producto por valor y dependencia, sin fechas.
2. **Propósito:** decir qué viene después de la iteración en curso sin comprometer calendario ni unidades.
3. **Responsabilidad:** Gestión del producto; decide el Responsable.
4. **Nivel:** gestión del producto.
5. **Autoridad:** :doc:`hoja de ruta </product/product-roadmap>`.
6. **Entradas válidas:** UC aceptados con horizonte, decisiones de negocio.
7. **Salidas:** horizontes ``H<n>`` citados por capacidades y por el plan de E3.
8. **Identidad:** ``H1`` a ``H9``.
9. **Estados:** por horizonte: «E3 planificada; ejecución no autorizada», «Futuro», «Futuro; viabilidad por cualificar», «Objetivo por cualificar».
10. **Transiciones:** futuro → planificado cuando un plan de iteración lo recoge.
11. **Relaciones entrantes:** decisiones (D-27, D-28).
12. **Relaciones salientes:** ``DEPENDS_ON`` entre horizontes (columna de dependencia).
13. **Restricciones:** no es una unidad de trabajo ni un compromiso de calendario.
14. **Criterios de calidad:** cada horizonte con sus UC y su dependencia.
15. **Criterios de aceptación:** orientación aprobada por el Responsable.
16. **Evidencia mínima:** UC y decisiones citados existentes.
17. **Modificación:** por decisión de Gestión del producto.
18. **Sustitución:** un horizonte que se divide o se reordena por decisión de Gestión del producto recibe un ``H<n>`` nuevo y el anterior se conserva con remisión, porque las capacidades y el plan de E3 citan los horizontes y el verificador los comprueba.
19. **Retirada:** no aplica.
20. **Plantilla:** ninguna.
21. **Ejemplo:** H5 «Procesamiento, primer grupo»: UC-33, UC-36, UC-39; depende de H1.
22. **Contraejemplo:** la unidad U9 de E3: unidad de trabajo de una iteración, no horizonte.
23. **Revisión:** del Responsable.
24. **Verificación:** el verificador comprueba los horizontes citados en la planificación.

17.3 Línea base
~~~~~~~~~~~~~~~

1. **Definición:** versión **aprobada** de un conjunto de productos de trabajo que solo cambia por control de cambios (PMBOK 8).
2. **Propósito:** saber contra qué se mide el cambio y qué está comprometido.
3. **Responsabilidad:** el Responsable la aprueba; el agente la registra.
4. **Nivel:** gestión de la configuración.
5. **Autoridad:** :ref:`gobierno, §6 <project-management-governance-6-lineas-base>` y :ref:`hoja de ruta, §6 <product-product-roadmap-6-lineas-base-del-producto>`.
6. **Entradas válidas:** productos aprobados (alcance aceptado, reglas aprobadas).
7. **Salidas:** referencia del control de cambios (:ref:`gobierno, §5 <project-management-governance-5-control-de-cambios>`).
8. **Identidad:** nombre de la línea base («Alcance del producto»).
9. **Estados:** el gobierno, §6, no los declara y sus filas mezclan contenido aprobado («38 casos aceptados»), propuesto («Propuesta, no aprobada») y planificado (§20). Por definición (campo 1) una línea base solo puede estar **aprobada** o **sustituida**; lo propuesto o planificado no es una línea base sino un candidato a serlo (vocabulario de este contrato, 1.2.1).
10. **Transiciones:** candidato (fuera de la tabla de líneas base) → aprobada (decisión del Responsable, :doc:`gestión de configuración, CM11 </standards/configuration-management>`) → sustituida por otra versión aprobada, que se conserva en Git.
11. **Relaciones entrantes:** los productos que la componen.
12. **Relaciones salientes:** ninguna.
13. **Restricciones:** solo contiene lo aprobado; un commit publicado no es una aprobación.
14. **Criterios de calidad:** cada línea base nombra la versión aprobada de sus productos.
15. **Criterios de aceptación:** aprobación del Responsable.
16. **Evidencia mínima:** la decisión de aprobación.
17. **Modificación:** solo por control de cambios.
18. **Sustitución:** nueva versión aprobada; la anterior se conserva en Git.
19. **Retirada:** no aplica.
20. **Plantilla:** ninguna.
21. **Ejemplo:** «Alcance del producto» (gobierno, §6): 38 casos aceptados, las reglas aprobadas y los requisitos aceptados.
22. **Contraejemplo:** «Alcance de publicación propuesto» (misma tabla): propuesta no aprobada; por la definición de PMBOK no es una línea base.
23. **Revisión:** del Responsable.
24. **Verificación:** ninguna.

17.4 Plan de continuidad
~~~~~~~~~~~~~~~~~~~~~~~~

1. **Definición:** registro vivo del trabajo pendiente, de la secuencia de fases propuesta y de la frontera desde la que se reanuda.
2. **Propósito:** reanudar sin reconstruir el contexto y sin iniciar fases no autorizadas.
3. **Responsabilidad:** el agente lo mantiene en cada instrucción; el Responsable autoriza cada fase.
4. **Nivel:** gestión del proyecto.
5. **Autoridad:** :doc:`plan de continuidad </project-management/continuity-plan>`.
6. **Entradas válidas:** instrucciones del Responsable, hallazgos pendientes, estado de la matriz de cumplimiento.
7. **Salidas:** propuesta de la siguiente fase (no iniciada).
8. **Identidad:** documento único; fases por versión de instrucción propuesta (1.3.0, 1.4.0…).
9. **Estados:** por fase: propuesta, no iniciada; E3 «no se ha iniciado».
10. **Transiciones:** propuesta → autorizada por una instrucción nueva.
11. **Relaciones entrantes:** hallazgos pendientes (H-20, H-27…).
12. **Relaciones salientes:** ninguna del catálogo.
13. **Restricciones:** no inicia la fase que propone.
14. **Criterios de calidad:** cada pendiente con su destino; frontera de reanudación explícita.
15. **Criterios de aceptación:** el Responsable decide la siguiente instrucción.
16. **Evidencia mínima:** la matriz de cumplimiento y el registro de hallazgos.
17. **Modificación:** al cierre de cada instrucción, con una sección por instrucción.
18. **Sustitución:** no aplica.
19. **Retirada:** no aplica.
20. **Plantilla:** ninguna.
21. **Ejemplo:** :ref:`§6 secuencia de continuidad <project-management-continuity-plan-6-secuencia-de-continuidad-110>`: la fase 1.4.0 para interesados y la 1.5.0 para la atomización de FR.
22. **Contraejemplo:** el plan de E3: planifica una iteración del producto, no la continuidad del análisis.
23. **Revisión:** al cierre de cada instrucción.
24. **Verificación:** enlaces; nada semántico.

17.5 Registro histórico
~~~~~~~~~~~~~~~~~~~~~~~

1. **Definición:** documento que registra un hecho cerrado (ejecución de una instrucción, cierre, resultado de una campaña) y que no sobrevive como autoridad a la ejecución que lo produjo.
2. **Propósito:** conservar lo que ocurrió sin competir con las autoridades vigentes.
3. **Responsabilidad:** el agente lo produce al cerrar; no se edita después.
4. **Nivel:** gestión de la configuración.
5. **Autoridad:** ninguna vigente; su naturaleza la fija la :ref:`gestión de configuración, §5 <standards-configuration-management-5-registros-historicos-55-y-56>`.
6. **Entradas válidas:** el cierre de una ejecución.
7. **Salidas:** referencias de continuidad.
8. **Identidad:** ruta con la ejecución en el nombre (``closure-1-1-1-checks.json``, ``closure-1-2-0-checks.json``); ``succession/final-report.md`` no la lleva (H-30).
9. **Estados:** cerrado (inmutable salvo enlaces rotos por movimientos).
10. **Transiciones:** no aplica tras el cierre.
11. **Relaciones entrantes:** ninguna.
12. **Relaciones salientes:** cita las autoridades de su fecha.
13. **Restricciones:** sus cifras valen para su fecha; no se crea uno por frente ni por instrucción si la matriz de cumplimiento basta.
14. **Criterios de calidad:** el nombre dice de qué ejecución es (H-30).
15. **Criterios de aceptación:** no aplica.
16. **Evidencia mínima:** commit y fecha.
17. **Modificación:** solo enlaces rotos por movimientos.
18. **Sustitución:** no aplica.
19. **Retirada:** no: se conserva.
20. **Plantilla:** ninguna.
21. **Ejemplo:** :doc:`succession/final-report.md </project-management/succession/final-report>`: registro histórico de la ejecución de la 1.0.0, que declara su naturaleza y remite a la matriz y al plan de continuidad; su nombre no dice la ejecución (H-30, veredicto parcial del §20). *Sustituido en la 1.2.1:* el ejemplo de la 1.2.0, ``succession/report-1-1-0.md``, se retiró en esta ejecución (sus partes vigentes están en la entrada RUN-1.1.0 del registro de ejecuciones, §17.6.6, y su texto en ``git show 2a7e964:docs/source/project-management/succession/report-1-1-0.md``).
22. **Contraejemplo:** la :doc:`matriz de cumplimiento </project-management/compliance-matrix>`: sobrevive a cada ejecución y no lleva la ejecución en el nombre: es canónica.
23. **Revisión:** no aplica tras el cierre.
24. **Verificación:** el registro de cierre conserva ``worktree_clean`` y el commit.

17.6 Registros de gestión
~~~~~~~~~~~~~~~~~~~~~~~~~

**Descompuesto en la 1.2.1 (§43).** La 1.2.0 trataba como un solo tipo los cuatro registros del :ref:`gobierno, §7 <project-management-governance-7-registros>` y no elaboró su contrato porque un contrato común confundiría clases con significado distinto. La 1.2.1 lo comprueba con los criterios de separación de obligaciones (autoridad, ciclo de vida, criterio, evidencia) aplicados a los tipos, y amplía la población con los dos registros de gestión que tienen autoridad propia:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Registro
     - Autoridad
     - Ciclo de vida
     - Criterio de cierre
     - Evidencia
     - Disposición
   * - Supuestos
     - Gobierno, §7.1
     - Abierto → validado o refutado
     - Su forma de validación
     - El experimento o la medición que lo valida
     - Tipo propio (§17.6.1)
   * - Incidencias
     - Gobierno, §7.2
     - Abierta → corregida, clasificada o limitación registrada
     - Su resolución
     - Commit, prueba o clasificación
     - Tipo propio (§17.6.2)
   * - Cambios
     - Gobierno, §7.3
     - Propuesto → aprobado o pendiente
     - La decisión del Responsable
     - La instrucción que lo decide
     - Tipo propio (§17.6.3)
   * - Lecciones aprendidas
     - Gobierno, §7.4
     - Registrada → práctica adoptada
     - La práctica que la aplica
     - La corrección que la originó
     - Tipo propio (§17.6.4)
   * - Ramas del repositorio
     - :doc:`Registro de ramas </project-management/repository-branches>`
     - Vigente → cerrada (local) → remota borrada o bloqueada
     - Ascendencia comprobada
     - ``git merge-base --is-ancestor``, ``git ls-remote``
     - Tipo propio (§17.6.5)
   * - Ejecuciones
     - Registro de ejecuciones (:doc:`project-management/execution-register.md </project-management/execution-register>`, establecido en la 1.2.1, §36 de la instrucción)
     - Recibida → en ejecución → publicada → cerrada
     - Configuración publicada y frontera de continuación
     - SHA, evidencia estructurada, matriz
     - Tipo propio (§17.6.6)
   * - Hallazgos
     - :ref:`Registro de solicitudes y hallazgos <requirements-traceability-6-solicitudes-de-cambio-y-hallazgos>`
     - —
     - —
     - —
     - **No es un tipo nuevo:** es la representación del tipo Hallazgo (§15.5) y de la Solicitud de cambio (§15.3)
   * - Decisiones
     - :ref:`Registro de decisiones <project-management-governance-8-registro-de-decisiones>`
     - —
     - —
     - —
     - **No es un tipo nuevo:** es el lugar del estado de la Decisión de análisis (§15.1)

Los seis tipos propios difieren en al menos dos criterios cada uno, y los cuatro del gobierno comparten documento pero no ciclo de vida ni criterio de cierre: un supuesto se valida, una incidencia se resuelve, un cambio se decide y una lección se adopta como práctica. Comparten una representación física (filas sin identificador en tablas del gobierno) y por eso comparten tres campos que no tienen valor propio: **identidad** por el texto de la fila (ninguna tiene identificador), **sustitución** no aplicable (una fila se actualiza o se cierra, no se sustituye) y **plantilla** ninguna (la cabecera de la tabla fija las columnas, §23.2). Esos tres campos se escriben igual en los cuatro sin ser genéricos: describen la misma representación física, no el mismo significado.

17.6.1 Supuesto
^^^^^^^^^^^^^^^

1. **Definición:** afirmación que el proyecto da por cierta sin haberla demostrado y de la que depende un plan, una decisión o un diseño.
2. **Propósito:** que lo no demostrado no se confunda con un hecho y que se sepa qué lo validaría.
3. **Responsabilidad:** el agente lo registra con su origen y su forma de validación; el Responsable decide si se acepta seguir con él.
4. **Nivel:** gestión del proyecto (PMBOK 8, registro de supuestos).
5. **Autoridad:** :ref:`gobierno, §7.1 <project-management-governance-71-supuestos>`.
6. **Entradas válidas:** una instrucción, una hipótesis declarada o una decisión de diseño que asume algo no medido. No lo es un hecho comprobado ni una restricción del Responsable.
7. **Salidas:** experimento o medición pendiente; riesgo si el supuesto falla.
8. **Identidad:** el texto de la fila (sin identificador).
9. **Estados:** el registro no tiene columna de estado: los cuatro supuestos están sin validar. Vocabulario propuesto: abierto, validado, refutado.
10. **Transiciones:** abierto → validado (la forma de validación da el resultado esperado) o refutado (no lo da: se registra un riesgo o una incidencia y se revisa la decisión que dependía de él).
11. **Relaciones entrantes:** la instrucción o el ADR de origen (columna «Origen»).
12. **Relaciones salientes:** el experimento o el caso de uso que lo validará (columna «Cómo se valida»); ninguna relación del catálogo.
13. **Restricciones:** no se presenta como hecho; una hipótesis no se convierte en restricción (lección de la 2.5.0, §7.4).
14. **Criterios de calidad:** origen y forma de validación concretos y ejecutables.
15. **Criterios de aceptación:** el Responsable acepta seguir con el supuesto mientras no se valide.
16. **Evidencia mínima:** el origen citado.
17. **Modificación:** al obtener evidencia; se actualiza su forma de validación o su estado.
18. **Sustitución:** no aplica (representación física común).
19. **Retirada:** al validarse o refutarse, la fila se conserva con el resultado.
20. **Plantilla:** ninguna (representación física común).
21. **Ejemplo:** «SQLite basta para las peticiones externas y el registro de jobs» (gobierno, §7.1): origen ADR-0034, se valida en E3.
22. **Contraejemplo:** la restricción del Responsable «no depender de PO Tokens» (:ref:`análisis, §1 <requirements-requirements-analysis-1-necesidad-61>`): no es un supuesto, porque no se valida ni se refuta: se cumple o se incumple.
23. **Revisión:** al cerrar cada iteración y al ejecutar el experimento que lo valida.
24. **Verificación:** ninguna automática.

17.6.2 Incidencia
^^^^^^^^^^^^^^^^^

1. **Definición:** hecho ocurrido durante el proyecto que afecta a su ejecución o a sus productos y requiere una resolución.
2. **Propósito:** que un problema real se resuelva o se clasifique y que su tratamiento quede registrado.
3. **Responsabilidad:** el agente la registra y propone su resolución; el Responsable decide las que exceden la ejecución.
4. **Nivel:** gestión del proyecto (PMBOK 8, registro de incidencias).
5. **Autoridad:** :ref:`gobierno, §7.2 <project-management-governance-72-incidencias>`.
6. **Entradas válidas:** un defecto observado en el proceso, una evidencia de procedencia dudosa o una contradicción encontrada. No lo es una incertidumbre (riesgo, §15.4) ni un resultado del análisis que no ha ocurrido como problema (hallazgo, §15.5).
7. **Salidas:** corrección (commit, prueba), clasificación o limitación registrada.
8. **Identidad:** el texto de la fila (sin identificador).
9. **Estados:** columna «Estado» en texto libre, medida en la 1.2.1 en sus cinco filas: «Abierta» (2, una «como limitación»), «Corregida» (2), «Clasificada» (1). Vocabulario propuesto: abierta, corregida, clasificada, limitación registrada.
10. **Transiciones:** abierta → corregida (con el commit) o clasificada (con su clasificación) o limitación registrada (con el mecanismo que la detecta).
11. **Relaciones entrantes:** la ejecución en la que ocurre.
12. **Relaciones salientes:** el commit, la prueba o el documento que la resuelve.
13. **Restricciones:** un defecto publicado no se corrige reescribiendo la historia (el commit ``46b897e`` se conserva).
14. **Criterios de calidad:** hecho comprobado con su evidencia; resolución con destino.
15. **Criterios de aceptación:** resolución registrada.
16. **Evidencia mínima:** el commit, la prueba o la clasificación citados.
17. **Modificación:** solo su estado y su resolución.
18. **Sustitución:** no aplica (representación física común).
19. **Retirada:** no se retira: queda con su estado final.
20. **Plantilla:** ninguna (representación física común).
21. **Ejemplo:** «El commit ``46b897e`` se publicó con dos líneas de cuerpo de 73 caracteres»: corregida la causa con hooks y pruebas negativas (``cc6660a``), el commit se conserva.
22. **Contraejemplo:** H-21 (:ref:`registro de hallazgos <requirements-traceability-6-solicitudes-de-cambio-y-hallazgos>`): defecto del verificador encontrado por el análisis; es un hallazgo con su identificador y su disposición, no una incidencia de la ejecución.
23. **Revisión:** al cerrar cada instrucción.
24. **Verificación:** ninguna automática.

17.6.3 Registro de cambios
^^^^^^^^^^^^^^^^^^^^^^^^^^

1. **Definición:** anotación de un cambio de una línea base o del alcance, con la instrucción que lo produjo y la decisión que lo aprobó.
2. **Propósito:** conservar qué cambió, cuándo y con qué decisión, separado de la solicitud que lo pidió y del artefacto cambiado.
3. **Responsabilidad:** el agente lo anota; el Responsable decide el cambio.
4. **Nivel:** gestión de la configuración (PMBOK 8, control de cambios; BABOK 5.4).
5. **Autoridad:** :ref:`gobierno, §7.3 <project-management-governance-73-cambios>`; lo que es un cambio lo define el :ref:`gobierno, §5 <project-management-governance-5-control-de-cambios>`.
6. **Entradas válidas:** un cambio de la lista del gobierno, §5.1 (línea base, aceptar o retirar un UC, una regla o un requisito, cambiar una dependencia fijada, aceptar un ADR, autorizar trabajo fuera de la iteración). No lo es una corrección editorial sin cambio de significado.
7. **Salidas:** referencia para la línea base siguiente (§17.3).
8. **Identidad:** el texto de la fila con su instrucción (sin identificador).
9. **Estados:** columna «Decisión», medida en la 1.2.1: «Aprobado» con calificaciones («como orientación de alcance», «(objetivos)», «(orientación)», «(disposiciones de la instrucción)») y «Pendiente de aprobación» (2). Vocabulario propuesto: aprobado, pendiente de aprobación, con la calificación del alcance después de la palabra.
10. **Transiciones:** pendiente de aprobación → aprobado (decisión del Responsable).
11. **Relaciones entrantes:** la solicitud de cambio que lo pide (§15.3), por la instrucción citada.
12. **Relaciones salientes:** los artefactos cambiados, por identificador en el texto.
13. **Restricciones:** aceptar no es autorizar la implementación (:ref:`gobierno, §5.5 <project-management-governance-5-control-de-cambios>`).
14. **Criterios de calidad:** cada cambio con su instrucción y su decisión; los artefactos por identificador.
15. **Criterios de aceptación:** decisión del Responsable registrada.
16. **Evidencia mínima:** la instrucción citada.
17. **Modificación:** solo la columna «Decisión», al decidirse.
18. **Sustitución:** no aplica (representación física común).
19. **Retirada:** no aplica: es un registro de lo ocurrido.
20. **Plantilla:** ninguna (representación física común).
21. **Ejemplo:** «2.6.0 \| UC-29 a UC-32 pasan de candidato a aceptado \| Aprobado por el Responsable».
22. **Contraejemplo:** S-04 (:ref:`registro de solicitudes <requirements-traceability-6-solicitudes-de-cambio-y-hallazgos>`): la solicitud que pide cambios, no el cambio decidido. **Observación:** la última fila del registro es de la instrucción 2.7.0; si las instrucciones 1.0.0 a 1.2.0 produjeron cambios de la lista del §5.1 sin anotar es una comprobación pendiente de revisión, no un hecho establecido aquí.
23. **Revisión:** al cerrar cada instrucción.
24. **Verificación:** ninguna automática.

17.6.4 Lección aprendida
^^^^^^^^^^^^^^^^^^^^^^^^

1. **Definición:** conocimiento obtenido de un error o de una corrección que se convierte en una práctica de trabajo.
2. **Propósito:** que la misma corrección no tenga que repetirse.
3. **Responsabilidad:** el agente la registra con su origen y la práctica adoptada; la corrección suele venir del Responsable.
4. **Nivel:** gestión del conocimiento del proyecto (PMBOK 8, registro de lecciones aprendidas).
5. **Autoridad:** :ref:`gobierno, §7.4 <project-management-governance-74-lecciones-aprendidas>`.
6. **Entradas válidas:** una corrección del Responsable o un defecto del proceso con causa identificada. No lo es una preferencia sin origen.
7. **Salidas:** la práctica adoptada (columna «Práctica adoptada»), que vive en el estándar o el procedimiento que la aplica.
8. **Identidad:** el texto de la fila (sin identificador).
9. **Estados:** sin columna de estado; las nueve filas tienen práctica adoptada. Vocabulario propuesto: registrada, práctica adoptada (con el lugar donde se aplica).
10. **Transiciones:** registrada → práctica adoptada.
11. **Relaciones entrantes:** la corrección o la instrucción de origen.
12. **Relaciones salientes:** la práctica en su autoridad (estándar, procedimiento, hook).
13. **Restricciones:** la práctica no se queda solo en el registro: vive en la autoridad que la aplica.
14. **Criterios de calidad:** origen identificable; práctica verificable.
15. **Criterios de aceptación:** la práctica está adoptada en su autoridad.
16. **Evidencia mínima:** el origen citado.
17. **Modificación:** cuando la práctica cambia de autoridad.
18. **Sustitución:** no aplica (representación física común).
19. **Retirada:** no aplica: el conocimiento se conserva aunque la práctica cambie.
20. **Plantilla:** ninguna (representación física común).
21. **Ejemplo:** «Un validador seguido de una tubería devolvió el código de ``tail``» → hooks que hacen obligatoria la validación.
22. **Contraejemplo:** la incidencia del commit ``46b897e`` (§17.6.2): el hecho y su corrección; la lección es la práctica que deja.
23. **Revisión:** al cerrar cada instrucción.
24. **Verificación:** ninguna sobre el registro; la práctica la verifica su mecanismo (los hooks tienen pruebas negativas).

17.6.5 Registro de ramas
^^^^^^^^^^^^^^^^^^^^^^^^

1. **Definición:** inventario de las ramas del repositorio con su responsabilidad, su ciclo de vida y su disposición, y registro de las ramas temporales cerradas con la evidencia de que su historia se preservó.
2. **Propósito:** que ninguna rama se cierre con trabajo exclusivo y que se sepa qué rama es línea base, cuál integración y cuál temporal.
3. **Responsabilidad:** el ejecutor lo actualiza al crear, integrar o cerrar una rama; un único responsable por ejecución (:ref:`coordinación de agentes, §5 <project-management-agent-coordination-5-propiedad-de-las-autoridades>`).
4. **Nivel:** gestión de la configuración.
5. **Autoridad:** :doc:`registro de ramas </project-management/repository-branches>`; las reglas, en el :doc:`estándar de ramas </standards/git-branches-commits-and-hooks>`, que no repite el inventario.
6. **Entradas válidas:** salidas de ``git fetch --prune``, ``git ls-remote --heads``, ``git merge-base --is-ancestor`` y ``git rev-list --left-right --count``.
7. **Salidas:** evidencia de cierre; bloqueos (H-37).
8. **Identidad:** nombre de la rama **y** su SHA final: un nombre se puede volver a usar después de cerrar la rama (los ``ws/<responsabilidad>`` de la 1.2.0 y de la 1.2.1), así que el nombre solo no identifica una rama cerrada.
9. **Estados:** permanente (``main``, ``develop``), temporal activa, cerrada (local), con borrado remoto pendiente o bloqueado.
10. **Transiciones:** temporal activa → integrada y comprobada como antecesora → cerrada local (``git branch -d``) → remota borrada; el borrado remoto puede quedar bloqueado (H-37) sin que la rama vuelva a estar activa.
11. **Relaciones entrantes:** la ejecución que la crea.
12. **Relaciones salientes:** la rama en la que se integra.
13. **Restricciones:** no se cierra una rama con commits exclusivos; no se reescribe historia publicada.
14. **Criterios de calidad:** cada fila con SHA, ascendencia comprobada y fecha.
15. **Criterios de aceptación:** ascendencia comprobada antes del cierre.
16. **Evidencia mínima:** la salida de ``git merge-base --is-ancestor``.
17. **Modificación:** al cambiar el estado de una rama.
18. **Sustitución:** no aplica: el registro es único y vivo.
19. **Retirada:** no aplica: las filas cerradas se conservan.
20. **Plantilla:** ninguna: la cabecera de sus tablas fija las columnas.
21. **Ejemplo:** fila ``instruction-1-1-0`` del §3: SHA ``5e1af48…``, integrada en ``main``, ``git merge-base --is-ancestor 5e1af48 main`` = 0.
22. **Contraejemplo:** la fila ``ws/standards, ws/work-products…`` del mismo §3: agrupa cinco ramas locales sin SHA final propio; registra los frentes de la 1.2.0, pero no permite comprobar la ascendencia de cada una por separado.
23. **Revisión:** al cerrar cada ejecución.
24. **Verificación:** ninguna automática sobre el registro; la ascendencia se comprueba con Git cuando se registra.

17.6.6 Registro de ejecuciones
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

1. **Definición:** registro persistente de las ejecuciones de las instrucciones del Responsable: identidad, procedencia, alcance, configuraciones inicial, examinada y publicada, resultado, obligaciones, decisiones, limitaciones, evidencia y frontera de continuación (instrucción 1.2.1, §36).
2. **Propósito:** identificar qué se hizo en cada ejecución sin crear un informe versionado por instrucción (§34) y sin duplicar la matriz de cumplimiento ni el plan de continuidad.
3. **Responsabilidad:** el ejecutor lo actualiza al empezar y al cerrar cada ejecución; un único responsable por ejecución.
4. **Nivel:** gestión de la configuración (ciclo 6, ejecución operativa, de la :ref:`gestión de configuración, §2 <standards-configuration-management-2-ciclos-de-vida-52>`).
5. **Autoridad:** el registro de ejecuciones, :doc:`project-management/execution-register.md </project-management/execution-register>`, establecido en la 1.2.1 por la responsabilidad de registros (integrado en la rama de trabajo de la ejecución en ``611bb27``). La forma concreta de sus campos la fija él (§2 del registro).
6. **Entradas válidas:** la instrucción recibida; los SHA de partida y de publicación; la evidencia estructurada de la ejecución (registros JSON de gates, §37).
7. **Salidas:** referencias estables a la matriz de cumplimiento, al plan de continuidad y a la evidencia.
8. **Identidad:** ``RUN-<versión de la instrucción>`` (encabezado de la entrada, ``RUN-1.2.0``), con el sufijo ``-b`` para una segunda ejecución de la misma instrucción (§2 del registro). La versión da el nombre de la entrada, no el de un archivo: no infringe la prohibición de informes por versión (§34; :ref:`gestión de configuración, §5 <standards-configuration-management-5-registros-historicos-55-y-56>`).
9. **Estados:** los del ciclo 6: recibida, en ejecución, publicada, cerrada.
10. **Transiciones:** recibida → en ejecución → publicada (configuración publicada en ``develop``) → cerrada (frontera de continuación registrada). Publicar no aprueba ningún producto (ciclo 6 frente a ciclo 4).
11. **Relaciones entrantes:** la solicitud de cambio que la ordena (§15.3).
12. **Relaciones salientes:** obligaciones de la matriz (§17.7), decisiones, evidencia (§16.5), frontera del plan de continuidad (§17.4); por referencia, sin copiar su contenido.
13. **Restricciones:** no duplica estados de obligaciones ni pendientes que viven en otra autoridad; no es un registro histórico por ejecución (§17.5) ni un informe narrativo.
14. **Criterios de calidad:** cada ejecución con sus SHA comprobables y sus referencias resolubles; ninguna cifra que pueda derivarse de otra autoridad copiada a mano (§40 de la instrucción).
15. **Criterios de aceptación:** la ejecución está cerrada cuando su frontera de continuación está registrada.
16. **Evidencia mínima:** SHA de partida y de publicación; registro de gates.
17. **Modificación:** la fila de una ejecución cerrada solo cambia para corregir una referencia rota.
18. **Sustitución:** no aplica.
19. **Retirada:** no aplica: las ejecuciones cerradas se conservan.
20. **Plantilla:** ninguna en este modelo: la estructura la fija el propio registro.
21. **Ejemplo:** la entrada ``RUN-1.2.0`` del registro: instrucción con S-04, fechas por commit, configuraciones inicial (``2409ffe``), examinada (``dd9523d``) y publicada (``develop`` = ``2a7e964``), resultado por referencia a ``closure-1-2-0-checks.json``, obligaciones por prefijo en la matriz, limitaciones (H-37) y frontera en el plan de continuidad, §10.
22. **Contraejemplo:** ``succession/report-1-2-0.md`` (retirado en la 1.2.1; texto en ``git show 2a7e964:docs/source/project-management/succession/report-1-2-0.md``): informe narrativo versionado por instrucción, que la 1.2.1, §34, prohíbe continuar y cuyas cifras divergían de la matriz (§5.2 del registro de ejecuciones).
23. **Revisión:** auditoría independiente de cierre de cada ejecución.
24. **Verificación:** propuesta para ingeniería (§25): comprobar que cada SHA citado existe en la historia y que cada referencia resuelve; no implementada.

**Contratos elaborados en la 1.2.1** para los seis tipos. El 17.6.6 se cualificó contra el registro integrado (``git show 611bb27:docs/source/project-management/execution-register.md``, leído el 2026-11-28): la entrada ``RUN-1.2.0`` cumple los campos 8, 12, 13 y 16.

.. _knowledge-base-methodology-work-product-model-177-obligacion-de-una-instruccion:

17.7 Obligación de una instrucción
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Contrato elaborado en la 1.2.1 (§43). La 1.2.0 no lo elaboraba para no crear una segunda autoridad del §1 de la matriz. El contrato no la duplica: **dice qué es el tipo y cómo se reconoce**; las reglas de instancia (unidad, separación, identificadores, estados y consolidación) siguen en el :ref:`§1 de la matriz <project-management-compliance-matrix-1-unidades-y-criterios>`, que es la autoridad, y se citan.

1. **Definición:** condición que una instrucción del Responsable impone y que se puede evaluar con un criterio y un veredicto propios; es la unidad de la matriz, distinta del apartado (sección numerada), que puede contener cero, una o varias obligaciones.

2. **Propósito:** saber qué exige cada instrucción, qué evidencia lo demuestra y qué queda pendiente, sin contar apartados ni confundir publicación con cumplimiento.

3. **Responsabilidad:** el agente la extrae del texto de la instrucción y propone su estado con evidencia; un único responsable de integración de la matriz por ejecución; el Responsable decide lo que le está reservado.

4. **Nivel:** gobierno de la ejecución; no es un requisito del producto.

5. **Autoridad:** :doc:`matriz de cumplimiento </project-management/compliance-matrix>`, §4 (instancias) y §1 (reglas).

6. **Entradas válidas:** el texto de la instrucción entregado por el Responsable. No lo es un registro de conversaciones ni una inferencia sobre lo que la instrucción «querría».

7. **Salidas:** estado de cada ámbito (vista generada del §3 de la matriz); pendientes del plan de continuidad; respuestas del informe al Responsable.

8. **Identidad:** ``I<instrucción>-<apartado>[letra]`` (``I120-68``); un apartado con varias obligaciones se subdivide con sufijos de una letra sin renumerar; una obligación reiterada tiene una sola fila con todas sus procedencias.

9. **Estados:** dos dimensiones que **no se mezclan** (instrucción 1.2.1, §10), representadas en la matriz desde la 1.2.1 (:ref:`§1, «Dimensiones independientes» <project-management-compliance-matrix-1-unidades-y-criterios>`):

   - **Cumplimiento** (veredicto, columna «Estado»): ``SATISFIED``, ``PARTIAL``, ``PENDING``, ``DEFERRED``, ``NOT_VERIFIED``, ``NONCOMPLIANT``, ``NOT_APPLICABLE``, con sus significados en el §1 de la matriz. ``NOT_VERIFIED`` es la ausencia de evidencia suficiente, no un incumplimiento; ``DEFERRED`` exige la decisión que la pospone.
   - **Vigencia** (si la obligación sigue exigiéndose y en qué alcance): no se declara en la fila; el verificador la **deriva** de los cambios autorizados del :ref:`§4.2 de la matriz <project-management-compliance-matrix-42-cambios-autorizados>` (``AC-NN``: excepción, modificación o sustitución, con autoridad, alcance y vigencia ``Desde``–``Hasta``), que cada fila afectada cita. Valores derivados: vigente sin cambios; exceptuada, modificada o sustituida en su ejecución; cambiada después de su ejecución (métricas del §3.1). Una obligación cubierta por una sustitución no es ``NONCOMPLIANT`` ni ``PENDING``, una cubierta por una excepción no es ``NONCOMPLIANT``, y ninguna cubierta es ``NOT_APPLICABLE``; un cambio posterior a la ejecución no cambia el veredicto histórico.
     *Actualizado al integrar la 1.2.1:* este campo decía que la matriz solo representaba el cumplimiento; la representación elegida (registro por cambio y vigencia derivada, no una columna ni un estado) la fija la matriz, y el contrato la cita.

10. **Transiciones:** de cumplimiento: cualquier estado → otro con nueva evidencia, registrada en la historia de la matriz (§6 de la matriz); ``PENDING`` → ``SATISFIED`` o ``PARTIAL`` al cerrar la ejecución que la satisface. De vigencia: solo al registrarse un cambio ``AC-NN`` con un texto del Responsable (instrucción u orden expresa) como procedencia, nunca por decisión del agente; la vigencia de cada fila cambia entonces por derivación.

11. **Relaciones entrantes:** la solicitud de cambio (§15.3) que entrega la instrucción; la obligación que reitera (columna «Procedencia»).

12. **Relaciones salientes:** evidencia (§16.5) y productos que la satisfacen, por referencia en la columna «Evidencia»; dependencias en el plan de continuidad.

13. **Restricciones:** no se divide por viñetas, verbos ni signos de puntuación; una conducta sin rastro en el repositorio es ``NOT_VERIFIED``; un estado que afirma algo (``SATISFIED``, ``PARTIAL``, ``NONCOMPLIANT``) cita su evidencia; un mismo estado no representa a la vez vigencia y cumplimiento.

14. **Criterios de calidad:** individual (los seis criterios de separación del §1 de la matriz); evidencia que demuestra el contenido exigido campo por campo, no la existencia de un documento; pendiente con acción y criterio de resolución.

15. **Criterios de aceptación:** veredicto con evidencia revisado por la auditoría independiente de la ejecución (:ref:`coordinación de agentes, §8 <project-management-agent-coordination-8-verificacion-independiente>`); el agente no aprueba su propio veredicto.

16. **Evidencia mínima:** la de su columna «Evidencia», comprobable (SHA, cifras, órdenes) o, para una conducta, ninguna (``NOT_VERIFIED``).

17. **Modificación:** su estado y su evidencia cambian con nueva evidencia; su texto, solo si se demuestra que no recoge la instrucción (con la corrección en la historia de la matriz).

18. **Sustitución:** una obligación subdividida conserva su procedencia en las filas con sufijo (ninguna fila conserva el identificador sin sufijo); una sustitución de vigencia es un cambio ``AC-NN`` de tipo «Sustitución» que la fila cita, sin reescribir su texto ni borrarla (AC-02 sustituye desde la 1.2.1 las restricciones de subagentes de cuatro instrucciones).

19. **Retirada:** no se retira: una obligación que deja de exigirse queda cubierta por un cambio ``AC-NN`` y conserva su fila, su texto y su veredicto histórico.

20. **Plantilla:** ninguna: la fila de ocho columnas la fija la matriz y la comprueba su verificador.

21. **Ejemplo:** ``I120-05a`` («No utilizar subagentes») tal como queda en la 1.2.1: restricción original conservada, cubierta por la excepción AC-01 (orden del Responsable en la 1.2.0) y por la sustitución AC-02 (1.2.1, §6), con un veredicto que evalúa la aplicación dentro de la excepción; las dos dimensiones, cada una en su lugar.

22. **Contraejemplo:** la misma ``I120-05a`` en ``2a7e964`` (cierre de la 1.2.0): ``NONCOMPLIANT`` con «desviación autorizada» en el pendiente, un estado que mezclaba vigencia y cumplimiento, lo que la 1.2.1, §9 y §10, corrigió. Contraejemplo de tipo: ``I120-120`` en el §4.1 de la matriz, un apartado sin obligación propia (criterio que reitera otras).

23. **Revisión:** auditoría semántica de la ejecución: el verificador no juzga si una fila es individual ni si su evidencia basta (§2 de la matriz).

24. **Verificación:** ``tools/governance/check_compliance.py``: identificador único y coherente con su procedencia, ocho columnas, tipo y estado de su vocabulario, evidencia no vacía en los estados que la exigen, población de apartados consecutiva y vista por ámbitos al día. Desde la 1.2.1 comprueba además los cambios autorizados (existencia del ``AC-NN`` citado, cita desde cada fila afectada y las reglas de cobertura del campo 9) y deriva la vigencia. No comprueba la suficiencia de la evidencia.

18. Familia Conocimiento
------------------------

18.1 Investigación externa
~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Definición:** análisis de un producto, repositorio, biblioteca, plataforma o fuente metodológica externa, con su procedencia, su método y su aplicabilidad a ehangor.
2. **Propósito:** producir conocimiento cualificado que pueda alimentar después otros productos, sin cambiar por sí solo el alcance.
3. **Responsabilidad:** el agente la ejecuta según la metodología; el Responsable decide su aplicación.
4. **Nivel:** conocimiento, fuera de los requisitos.
5. **Autoridad:** su análisis en ``knowledge-base/research/``, gobernado por la :doc:`metodología de investigación externa </knowledge-base/methodology/external-research>`.
6. **Entradas válidas:** una necesidad concreta de ehangor y una referencia identificada con su commit o versión.
7. **Salidas:** hallazgos, entradas de la matriz de aplicabilidad, candidatos de adaptación.
8. **Identidad:** ruta del análisis; la referencia, por su commit.
9. **Estados:** el del documento; la metodología se declara «propuesta y aplicada a dos casos reales». Por cada referencia, el estado de investigación de la :ref:`matriz de aplicabilidad <knowledge-base-research-applicability-matrix-1-clasificaciones-y-dimensiones>`: ``NOT_EXAMINED``, ``PARTIALLY_EXAMINED``, ``EXAMINED``, ``RECONCILED``, ``QUALIFIED``, ``EXCLUDED``, ``BLOCKED``.
10. **Transiciones:** las de la secuencia de la :ref:`metodología, §3 <knowledge-base-methodology-external-research-3-secuencia>`: no examinada → examinada en parte → examinada (con su commit) → reconciliada con ehangor → cualificada; cualquiera → excluida (con motivo) o bloqueada (con su causa). Reexaminar en otro commit añade una sección al mismo análisis (campo 17), no un documento nuevo.
11. **Relaciones entrantes:** la necesidad que la motiva.
12. **Relaciones salientes:** alimenta hallazgos y la matriz de aplicabilidad (referencias, no relaciones del catálogo).
13. **Restricciones:** la referencia no se modifica ni se convierte en dependencia; una afirmación de ausencia necesita población, patrón y alcance.
14. **Criterios de calidad:** procedencia con commit; hecho, declaración e hipótesis separados; aplicabilidad explícita.
15. **Criterios de aceptación:** revisión del Responsable de las aplicaciones propuestas.
16. **Evidencia mínima:** commit de la referencia y órdenes reproducibles.
17. **Modificación:** al reexaminar la referencia en otro commit.
18. **Sustitución:** reexaminar la referencia en otro commit no sustituye el análisis: añade una sección (campo 17). Un análisis nuevo solo sustituye a otro si cambia el objeto investigado, y entonces el anterior declara su sucesor en su estado.
19. **Retirada:** un análisis no se borra mientras la matriz de aplicabilidad o un hallazgo lo citen; si la referencia deja de ser pertinente, su estado de investigación pasa a ``EXCLUDED`` con el motivo y el documento se conserva.
20. **Plantilla:** ninguna (§23).
21. **Ejemplo:** :doc:`análisis de kaupamex-docs </knowledge-base/research/kaupamex-analysis>`: commit fijado, inventario medido por elemento y aplicabilidad por práctica.
22. **Contraejemplo:** el :ref:`análisis de requisitos, §15 <requirements-requirements-analysis-15-descubrimiento-funcional-250>`: usa evidencia de productos externos para proponer flujos; es análisis del producto, no investigación externa.
23. **Revisión:** del Responsable.
24. **Verificación:** inventario de referencias y búsquedas de ausencia reproducibles.

.. _knowledge-base-methodology-work-product-model-19-diferencias-semanticas:

19. Diferencias semánticas
--------------------------

Instrucción ehangor 1.2.0, §69. Profundiza la tabla del §8 con la pregunta que separa cada noción de la más próxima y con un ejemplo y un contraejemplo reales.

19.1 Las dieciséis nociones
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Noción
     - Pregunta que responde
     - Se distingue de la más próxima porque…
     - Ejemplo real
     - Contraejemplo real
   * - Business Objective
     - ¿Qué apuesta el negocio y cómo sabrá si la ganó?
     - Frente a BReq: puede fallar sin que el producto incumpla nada, y sobrevive al vehículo
     - OBJ-01
     - BReq-02 (lo que el producto debe lograr)
   * - Business Requirement
     - ¿Qué debe lograr este producto para el negocio?
     - Frente a BR: existe porque existe el producto; la BR existiría sin él
     - BReq-01
     - BR-54, que **influye** en BReq-05
   * - Business Rule
     - ¿Qué directiva rige, con sistema o sin él?
     - Frente a FR: no es una obligación del sistema hasta que un paso la aplica, y puede no originar ningún FR (§19.2)
     - BR-15
     - BR-25 (procedimiento técnico dentro de una regla)
   * - Stakeholder Need
     - ¿Qué problema tiene quién?
     - Frente a Constraint: pide un resultado; la restricción limita cómo se obtiene
     - :ref:`Análisis, §1 <requirements-requirements-analysis-1-necesidad-61>`
     - «No depender de PO Tokens» (misma sección)
   * - Stakeholder Requirement
     - ¿Qué necesita un interesado concreto de la solución?
     - Frente a BReq: es por interesado; el BReq es del negocio. Catálogo desde la 1.4.0 (contrato en el §12.3)
     - StReq-02 (§12.3, campo 21); en la 1.2.1, sintético: «El usuario final necesita poder apagar el equipo con descargas en curso y retomarlas…»
     - BReq-01 (del negocio, no de un interesado)
   * - Use Case
     - ¿Qué logra un actor y cómo interactúa para lograrlo?
     - Frente a FR: tiene actor, objetivo y flujos; contiene varias obligaciones o pasos sin obligación propia
     - UC-25
     - FR-03.4 (obligación sin actor ni objetivo)
   * - Functional Requirement
     - ¿Qué obligación atómica debe cumplir el sistema?
     - Frente al paso del UC: un paso contiene cero, una o varias obligaciones
     - FR-25.2
     - FR-15.5 (paso sin obligación propia)
   * - Non-functional Requirement
     - ¿Con qué calidad?
     - Frente a Constraint: se mide en el comportamiento; no limita alternativas de diseño
     - SUP-R03
     - SUP-C13 (restricción de canal)
   * - Supplementary Requirement
     - ¿Qué se aplica a muchos comportamientos?
     - Frente a RNF: es el contenedor; incluye funciones transversales y restricciones
     - SUP-F01 (idioma de la salida: función transversal)
     - «En inglés» repetido en FR-01.9
   * - Capability
     - ¿Qué debe ser capaz de hacer el producto?
     - Frente a UC: agrupa por objetivo funcional, sin interacción; frente a componente: no dice cómo
     - C02
     - El paquete ``media_extraction``
   * - Constraint
     - ¿Qué límite debe respetar la solución?
     - Frente a FR: no se implementa como función, se respeta; frente a un límite de autorización: lo es del producto, no del proyecto
     - ADR-0038 sobre UC-01
     - «No autorizado implementar cuentas» (modelo de negocio, §2)
   * - Acceptance Criterion
     - ¿Cuándo está satisfecho este UC?
     - Frente al criterio de aceptación de un producto de trabajo (C5): condiciona un comportamiento, no una aprobación
     - UC-11, criterio 1
     - Campo 15 de cualquier contrato
   * - Realization
     - ¿Qué parte de la solución lo hace posible?
     - Frente a Verification: decir qué componente realiza no prueba que funcione
     - Fila UC-01 de ``uc-realization``
     - Resultados de T33
   * - Test
     - ¿Qué mecanismo lo comprueba en cada ejecución?
     - Frente a Experiment: protege el comportamiento siempre; el experimento responde una pregunta una vez por entorno
     - ``test_keep_waiting_runs_jobs_enqueued_after_the_queue_emptied``
     - ``tools/experiments/process_tree_termination.py``
   * - Verification
     - ¿Se cumple?
     - Frente a Test: es la actividad (prueba, verificador o revisión); la prueba es uno de sus mecanismos. Frente a Validation: comprueba la especificación, no la necesidad
     - «requirements model: OK»: verifica consistencia estructural, **no** corrección semántica
     - La aprobación del Responsable (es validación y autoridad, no verificación)
   * - Evidence
     - ¿Qué demuestra un hecho en una fecha y un entorno?
     - Frente a Test: no protege nada después; frente a una salida cualquiera: está versionada y es reproducible
     - ``t33-windows-results-f3e041a.json``
     - ``t33-process-tree-termination.md``: el documento del experimento, que interpreta la evidencia sin serlo

.. _knowledge-base-methodology-work-product-model-192-clasificacion-no-es-jerarquia:

19.2 Clasificación no es jerarquía
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **«Nivel» es solo el eje de abstracción.** BR, BReq, UC y FR llevan un número (1 a 4) en el eje de abstracción de la :ref:`jerarquía, §2 <knowledge-base-foundations-requirements-hierarchy-2-niveles>`; RNF, SUP, restricción y regla de restricción son **clases** de una clasificación (BABOK, FURPS+, tipos de BR) que no tienen posición en ese eje. La descomposición la expresan las relaciones, no los números.
2. **No toda BR genera un FR.** Por su tipo (:ref:`clasificación <requirements-requirements-classification-2-reglas-de-negocio>`), las 55 reglas vigentes se reparten así: 30 restricciones (condición ``CONSTRAINS`` de comportamientos, nunca un FR), 9 inferencias (condiciones o clasificación: BR-22 da el motivo de un fallo), 8 desencadenadores (originan flujos: ``GENERATES``), 6 hechos (vocabulario y modelo de dominio) y 2 cálculos. Solo las de cálculo pueden originar un FR propio, y solo si ningún FR existente las aplica: hoy BR-25 y BR-43 se aplican en pasos ya derivados (:ref:`FR, §2 <requirements-functional-requirements-2-alcance-de-esta-derivacion-y-trabajo-pendiente>`), así que ninguna de las 55 origina hoy un FR propio.
3. **No todo UC es un FR, ni todo paso del sistema es un FR.** 41 especificaciones dan 213 pasos de flujo básico y 133 FR preliminares; los 80 pasos restantes son de actores, de otro sujeto o de control (medidos en :ref:`FR, §5.6 <requirements-functional-requirements-56-pasos-que-no-derivan-fr>`). Dentro de los 133 hay pasos sin obligación propia (FR-15.5) y textos truncados (FR-15.4 «El sistema muestra:»). Los 396 flujos alternativos y de excepción contienen obligaciones (caso 5 de FR) y hoy no originan ninguna.
4. **Las relaciones entre clases son N : N.** Un UC contribuye a varios BReq (UC-23 a BReq-01 y a la portabilidad) y una capacidad agrupa varios UC; nada se ubica por su número de nivel.

.. _knowledge-base-methodology-work-product-model-193-contradicciones-nuevas-y-correcciones-al-resumen-anterior:

19.3 Contradicciones nuevas y correcciones al resumen anterior
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Al escribir los contratos se revisó cada celda de la tabla resumen que tenía el §3. Las celdas que no coincidían con los artefactos reales:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Celda o definición anterior
     - Lo que muestra el artefacto
     - Corrección
   * - C7
     - Retirada: «el identificador no se reutiliza»
     - BR-07, BR-08 y BR-09 conservan su identificador con un significado nuevo y la versión anterior figura en «Reglas retiradas» con su número de versión
     - Registrado en el contrato de BR (campo 8). Propuesta, sin aplicar: un cambio de significado recibe identificador nuevo y declara ``SUPERSEDES``; una corrección de redacción conserva el identificador. Decide el Responsable
   * - C8
     - Propuesta de valor: representación «Visión»
     - Los :doc:`objetivos, §2 </business/business-objectives>` la sitúan en el modelo de negocio, §2; la visión, §2, contiene el posicionamiento
     - Autoridad: modelo de negocio, §2; el posicionamiento es otra cosa (§11.2)
   * - C9
     - Jerarquía, §5, regla 1: «cada paso en el que el sistema actúa contiene al menos una capacidad»
     - FR-15.5 es un paso del sistema sin obligación propia (código de salida de SUP-F02 y garantía del UC)
     - Corregida en la jerarquía: cero, una o varias
   * - C10
     - Proceso: «``SATISFIES`` objetivo» y capacidad: «``SATISFIES`` objetivo»
     - El catálogo de procesos no tiene columna de objetivo; el de capacidades declara el **BReq** («Requisito de negocio»)
     - Corregido en las :ref:`relaciones, §6 <knowledge-base-traceability-semantic-relations-6-revision-con-los-contratos-individuales>`: capacidad → BReq; proceso → objetivo sin lugar de declaración
   * - C11
     - BR: «``INFLUENCES`` BReq; objetivo»
     - Ningún documento declara una BR que influya en un objetivo
     - Ídem: ``INFLUENCES`` solo se declara hacia BReq
   * - C12
     - BReq: «``GENERATES`` UC»
     - El catálogo dice que los BReq no generaron ningún UC
     - Relación sin instancias; se conserva como posible
   * - —
     - Decisión: «Aprobada, pendiente, sustituida» para decisiones y ADR
     - Los ADR usan otro vocabulario
     - Tipos separados (§15.1 y §15.2)
   * - —
     - Evidencia: «Experimento → decisión»
     - El experimento y su resultado son productos distintos
     - Tipos separados (§16.4 y §16.5)
   * - —
     - Riesgo «Abierto, cerrado»; hallazgo «Abierto, dispuesto»; SUP «Aceptado, propuesto, sin implementar, parcial…»
     - Vocabularios medidos en el §9, más amplios y no controlados
     - Campo 9 de cada contrato con lo medido
   * - C13
     - Catálogo de FR: «el texto del paso»
     - El generador toma solo la primera línea de un paso con lista: FR-15.4 «El sistema muestra:» y FR-16.3 «El sistema recoge:» quedan sin su contenido
     - Registrado en :ref:`FR, §5.7 <requirements-functional-requirements-57-casos-de-cualificacion-anadidos>`; corregir el generador es trabajo de la atomización

.. _knowledge-base-methodology-work-product-model-20-cualificacion-con-ejemplos-reales:

20. Cualificación con ejemplos reales
-------------------------------------

Instrucción ehangor 1.2.0, §71. Se aplicaron los contratos a una muestra de artefactos reales, elegida para cubrir los tipos y para que aparecieran todos los veredictos; **no** es una reconciliación de todos los artefactos y no se corrigió ninguno. Veredictos: **conforme**; **parcial** (cumple con alguna falta declarada); **incorrecto** (contradice su contrato); **ambiguo** (admite dos lecturas que el contrato no resuelve en el artefacto); **mezcla** (mezcla responsabilidades de dos tipos); **pendiente** (falta una decisión o un dato para juzgarlo). El veredicto es una evaluación del agente con el contrato; no cambia el estado del artefacto.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Artefacto
     - Tipo
     - Veredicto
     - Campos que deciden
     - Contraste con la referencia
   * - OBJ-01 (:doc:`objetivos </business/business-objectives>`)
     - Objetivo
     - Parcial
     - 14: medida tomada de criterios de éxito cualitativos
     - ``objetivo-cobro-operativo-l0.rst``: resultados clave binarios (:ref:`kaupamex, §14 <knowledge-base-research-kaupamex-analysis-14-ejemplos-reales-ampliados-111-22>`)
   * - OBJ-03
     - Objetivo
     - Pendiente
     - 14: medida pendiente; depende de D-27
     - —
   * - Propuesta de valor (modelo de negocio, §2, y visión, §2)
     - Propuesta de valor
     - Ambiguo
     - 5 y 14: dos formulaciones; el §2 de este modelo y los objetivos daban autoridades distintas (C8)
     - —
   * - Fila «Canales» (modelo de negocio, §2)
     - Modelo de negocio
     - Conforme
     - 14: afirmación con su decisión pendiente (D-27)
     - —
   * - Condición 5 del modelo comercial
     - Modelo comercial
     - Conforme
     - 14: con su regla (BR-54)
     - —
   * - Caso de negocio, §8
     - Caso de negocio
     - Pendiente
     - 15: sin recomendación hasta D-25 a D-28
     - —
   * - «Usuario final» (visión, §3)
     - Interesado
     - Parcial
     - 14: el :ref:`gobierno, §4.5 <project-management-governance-45-interesados>` trata los canales como interesados y la visión no los lista
     - —
   * - :ref:`Análisis, §1 <requirements-requirements-analysis-1-necesidad-61>`
     - Necesidad
     - Parcial
     - 8 y 12: sin identificador ni relación con los BReq que la atienden; la restricción del Responsable está separada en negrita (correcto)
     - —
   * - «Programa cliente» (:doc:`actores </analysis/actors>`)
     - Actor
     - Conforme
     - 13: rol, no persona ni componente
     - —
   * - Fila «yt-dlp» del contexto
     - Contexto
     - Conforme
     - 14: dependencia dentro de la frontera, con su ADR
     - —
   * - P5 (:doc:`procesos </analysis/processes>`)
     - Proceso
     - Parcial
     - 14: sin actividades; la brecha está declarada
     - Kaupamex: solo plantilla de proceso, sin modelo propio (:ref:`§14 <knowledge-base-research-kaupamex-analysis-14-ejemplos-reales-ampliados-111-22>`)
   * - C02 (:doc:`capacidades </analysis/capabilities>`)
     - Capacidad
     - Conforme
     - 12 y 14
     - —
   * - A-04 «sitio» (:doc:`modelo conceptual </analysis/domain-model>`)
     - Modelo de dominio
     - Ambiguo
     - 9: ambigüedad abierta y declarada
     - —
   * - «reintentable» (:ref:`vocabulario, §1.1 <architecture-00-vocabulary-11-estados-terminados-reintentables-y-cancelables>`)
     - Diccionario
     - Conforme
     - 14: un término, un significado, usado por BR-14
     - —
   * - «Cola» (:ref:`comportamiento, §1 <analysis-behavior-models-1-modelos-de-estados>`)
     - Modelo de estado
     - Pendiente
     - 9: brecha G-01
     - Kaupamex: sin modelo de estados independiente de los UC
   * - «Cancelación» (:ref:`comportamiento, §2 <analysis-behavior-models-2-modelos-de-interaccion>`)
     - Modelo de interacción
     - Conforme
     - 14
     - —
   * - BR-15
     - BR
     - Conforme
     - 13 y 14: una directiva con sus exclusiones
     - —
   * - BR-24
     - BR
     - Parcial
     - 14: compuesta (dos desencadenadores, ya registrada); nombra campos de yt-dlp (``live_status``, ``release_timestamp``)
     - —
   * - BR-22
     - BR
     - Incorrecto
     - 14: tipo C con forma definicional (H-03)
     - Kaupamex: la plantilla de BR no tiene tipo (:ref:`§9 <knowledge-base-research-kaupamex-analysis-9-plantillas-frente-a-productos-reales-110>`)
   * - BR-25
     - BR
     - Mezcla
     - 13: procedimiento de implementación (``DownloadError.exc_info``, ``__cause__``, ``winerror``) dentro de una regla de cálculo
     - BR-013 de la referencia: decisión técnica dentro de una regla
   * - BR-07 y su versión 1.0 retirada
     - BR (identidad)
     - Ambiguo
     - 8: el mismo identificador con dos significados (C7)
     - Convención de desactivación de la referencia («versión nueva al lado», F-24)
   * - ``retries`` (:ref:`parámetros <requirements-business-rules-3-parametros>`)
     - Parámetro
     - Conforme
     - 14: evidencia con fuente; regla vigente BR-07
     - —
   * - BReq-06
     - BReq
     - Pendiente
     - 14: medida pendiente (D-28)
     - —
   * - BReq-04
     - BReq
     - Mezcla
     - 13: su medida incluye reglas de import-linter, un mecanismo de diseño
     - BReq-002 de la referencia: criterios con un endpoint
   * - :doc:`UC-25 </requirements/use-cases/uc-25-manage-downloaded-media>`
     - UC
     - Conforme
     - 14: secciones del formato, cada flujo con marca; A6 declara su cualificación pendiente
     - UC-CART-04: estructura distinta de su plantilla (F-18)
   * - :doc:`UC-05 </requirements/use-cases/uc-05-cancel-job>`
     - UC
     - Mezcla
     - 13: sección «Contrato del comando» de la interfaz CLI dentro del caso de uso, en un modelo que se declara independiente de la interfaz (BReq-04, SUP-S05). Igual en UC-07 y UC-10
     - UC-CART-04: contrato HTTP dentro del caso de uso
   * - FR-25.2
     - FR
     - Conforme
     - Criterios de FR, §4.3
     - —
   * - FR-01.8
     - FR
     - Parcial
     - 14: tres obligaciones
     - FR-CART-04.01: seis validaciones en un FR
   * - FR-31.5
     - FR
     - Mezcla
     - 6 y 13: «El User selecciona qué encolar; el sistema crea los jobs…»: interacción del actor y obligación del sistema en un FR
     - —
   * - FR-15.5
     - FR
     - Incorrecto
     - 1 y 6: sin obligación propia (C9)
     - —
   * - SUP-U02
     - SUP
     - Conforme
     - 14
     - —
   * - SUP-V02
     - SUP
     - Mezcla
     - 1: práctica del proceso de validación como requisito del producto
     - RNF-PROC-001: práctica de desarrollo como RNF
   * - SUP-C13
     - SUP / restricción
     - Parcial
     - 13: valor externo sin fecha de comprobación (H-16)
     - —
   * - SUP-U06
     - SUP
     - Incorrecto (estructura)
     - 14: tres celdas bajo una tabla de dos columnas (§23)
     - —
   * - SUP-R03
     - RNF
     - Conforme
     - 14: atributo de calidad medible
     - —
   * - ADR-0038 sobre UC-01
     - Restricción
     - Conforme
     - 12
     - —
   * - «URL no soportada» (:doc:`condiciones de fallo </requirements/failure-conditions>`)
     - Condición de fallo
     - Conforme
     - 14: alcance, temporalidad y si reintentar sirve
     - —
   * - D-16
     - Decisión de análisis
     - Conforme
     - 14
     - —
   * - D-22
     - Decisión de análisis
     - Parcial
     - 9: la prosa dice «resuelta» y el registro «Aprobada»; estructura distinta de D-1 a D-21
     - —
   * - ADR-0005
     - Decisión de arquitectura
     - Conforme
     - 18: «Reemplazada por 0038»
     - Dos plantillas de ADR en la referencia (F-22)
   * - S-03
     - Solicitud
     - Conforme
     - 9 y 16
     - ``sol-*`` usadas para tareas técnicas
   * - R-14
     - Riesgo
     - Conforme
     - 9 y 14
     - —
   * - R-24
     - Riesgo
     - Mezcla
     - 9: «Divergencia» en la columna de estado: es un defecto conocido
     - Registro que mezcla riesgos y deuda técnica
   * - H-21
     - Hallazgo
     - Conforme
     - 14 y 16
     - —
   * - H-05
     - Hallazgo
     - Incorrecto
     - 1: estado de unos requisitos registrado como hallazgo
     - —
   * - H-11
     - Hallazgo
     - Mezcla
     - 1: trabajo pendiente (planificación) en el registro de hallazgos
     - ``sol-*`` como tareas
   * - UC-11, criterio 1
     - Criterio de aceptación
     - Conforme
     - 14: observable y discriminante
     - Criterios Given/When/Then sin pruebas (RSK-001 de la referencia)
   * - Fila UC-01 de ``uc-realization``
     - Realización
     - Conforme
     - 14
     - —
   * - ``test_keep_waiting_runs_jobs_enqueued_after_the_queue_emptied``
     - Prueba
     - Parcial
     - 12: el flujo (UC-03 A5) solo en un comentario (H-07)
     - Pruebas ``TST-FR-*`` pendientes en la referencia
   * - :doc:`T33 </quality/experiments/t33-process-tree-termination>`
     - Experimento
     - Conforme
     - 14: pregunta (decisión a la que sirve), instrumento, escenarios y resultados por entorno
     - —
   * - ``t33-windows-results-f3e041a.json``
     - Evidencia
     - Conforme
     - 8 y 14: commit en el nombre
     - —
   * - Plan de E3
     - Plan de iteración
     - Conforme
     - 9 y 13
     - —
   * - H5 (:doc:`hoja de ruta </product/product-roadmap>`)
     - Hoja de ruta
     - Conforme
     - 14
     - —
   * - «Alcance de publicación propuesto» (:ref:`gobierno, §6 <project-management-governance-6-lineas-base>`)
     - Línea base
     - Incorrecto
     - 1 y 13: una propuesta no aprobada figura como línea base
     - —
   * - :ref:`§6 del plan de continuidad <project-management-continuity-plan-6-secuencia-de-continuidad-110>`
     - Plan de continuidad
     - Conforme
     - 13: propone sin iniciar
     - —
   * - ``succession/report-1-1-0.md`` (retirado en la 1.2.1; veredicto de su fecha)
     - Registro histórico
     - Conforme
     - 8
     - —
   * - ``succession/final-report.md``
     - Registro histórico
     - Parcial
     - 14: el nombre no dice la ejecución (H-30)
     - —
   * - :doc:`Análisis de kaupamex-docs </knowledge-base/research/kaupamex-analysis>`
     - Investigación
     - Conforme
     - 14: commit fijado; distingue lo comprobado de lo nombrado sin comprobar (§10 del análisis)
     - —

**Recuento de la muestra (58 filas; cada uno de los 40 tipos con contrato de la 1.2.0 tiene al menos una):** conforme 29, parcial 10, mezcla 7, incorrecto 5 (uno «incorrecto (estructura)»), pendiente 4, ambiguo 3 (la identidad de BR-07, C7, cuenta como ambigua). *Corrección de la 1.2.1:* la 1.2.0 declaraba 57 artefactos y 9 parciales; contadas las filas de la tabla (orden reproducible: filas que empiezan por ``|``  entre el encabezado de este apartado y este párrafo, sin la cabecera) son 58 y 10. La suma 57 no corresponde a ninguna fila identificable como sobrante: todas citan un artefacto distinto, así que se corrige el recuento y no la tabla. Los tipos nuevos de la 1.2.1 se cualifican en el §26. Los veredictos distintos de «conforme» se trasladan como hallazgos propuestos en el informe de esta ejecución; no se registran en el catálogo de hallazgos desde aquí, porque ese registro no pertenece a este modelo.

**Lo que demuestra la muestra:** los contratos discriminan: un mismo tipo da veredictos distintos (BR: conforme, parcial, incorrecto, mezcla, ambiguo) y los defectos de la referencia reaparecen en ehangor en forma atenuada (solución dentro de una regla, contrato de interfaz dentro del caso de uso, práctica del proceso como requisito), lo que confirma que la estructura verificada no garantiza el significado.

.. _knowledge-base-methodology-work-product-model-21-metrica-de-completitud:

21. Métrica de completitud
--------------------------

Instrucción ehangor 1.2.0, §72; revisada en la 1.2.1, §49. Ocho etapas independientes (la 1.2.1 separa el contraejemplo del ejemplo):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Etapa
     - Significado
     - Regla
   * - Identificado
     - El tipo está en la población del §2
     - —
   * - Examinado
     - Se leyó su representación real y, si tiene estados, se midieron (§9; 1.2.1 en los campos 9 corregidos)
     - —
   * - Contrato elaborado
     - Tiene sus 24 campos en los §11 a §18
     - —
   * - Contrato revisado
     - Cada campo se contrastó con la representación real y ningún campo es genérico (un valor que valdría igual para otro tipo)
     - Revisión documental del agente; **no** es la aprobación del Responsable, que no ha ocurrido para ningún contrato
   * - Cualificado con ejemplos
     - El contrato está completo (ningún campo «desconocido» y ningún campo dependiente de una decisión sin delimitar) y se aplicó al menos a un artefacto real (§20 y §26)
     - Un contrato incompleto, o uno cuyo único ejemplo es sintético, no se declara cualificado
   * - Contraejemplo
     - El campo 22 es un artefacto real con ruta e identificador (o, si es sintético, está marcado y aislado)
     - 1.2.1, §47
   * - Plantilla elaborada
     - Tiene plantilla propia en :doc:`standards/templates/ </standards/templates/index>`
     - Solo las pertinentes (§23.2)
   * - Plantilla verificada
     - Existe un mecanismo o una revisión documentada que compara los productos con la plantilla, con su resultado
     - El resultado puede ser «no conforme»: verificar la plantilla no es aprobar los productos

**Comprobación de las cifras de la 1.2.0 (1.2.1, §42).** La fila «Total» de la 1.2.0 declaraba 43 identificados, 40 contratos, 35 cualificados, 7 plantillas y 6 verificadas, y el informe de esa ejecución, 3 tipos sin contrato y 5 con contrato sin cualificación completa. Contadas las filas de su propia tabla (columna «Cualificado con ejemplos», orden ``awk`` sobre la versión ``267451a`` de este documento): 36 «Sí», 4 «No» (objetivo, interesado, actor, condición de fallo) y 3 sin contrato. **La fila «Total» decía 35 y la tabla 36**; los contratos con campos «desconocido» eran 4, no 5 (búsqueda de «desconocid» por contrato). Las demás cifras coinciden (43, 40, 3 sin contrato, 7 y 6). Ninguna de las tres explicaciones posibles de la diferencia (un quinto tipo omitido en la tabla, un error de suma, un recuento hecho antes de completar un contrato) se puede comprobar con lo publicado; se registra la diferencia y se corrige con el recuento de esta revisión.

**Contrato completo no es tipo cualificado ni aprobado.** Los 40 contratos de la 1.2.0 se revisaron uno a uno en la 1.2.1 con la clasificación del §24; los defectos demostrados se corrigieron en su campo, con la nota «Corrección de la 1.2.1» o «Completado en la 1.2.1».

**Recálculo tras el ciclo de QA (QA-03).** La primera métrica de la 1.2.1 contaba como «Contrato revisado» 17 contratos con campos 17 a 19 genéricos («común (§3).» sin precisión del tipo), lo que la definición de la etapa excluye: en ese momento eran 31 revisados de 48 y, como un contrato no revisado no se declara cualificado, 31 cualificados (los 47 declarados menos los 16 con campos genéricos que lo estaban). Corregidos los 25 campos, las cifras son las de la tabla.

Métrica a la fecha de la 1.2.1 (48 tipos, §2), tras el ciclo de QA:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Familia
     - Tipo
     - Contrato
     - Identificado
     - Examinado
     - Contrato elaborado
     - Contrato revisado
     - Cualificado con ejemplos
     - Contraejemplo
     - Plantilla elaborada
     - Plantilla verificada
     - Razón de lo pendiente
   * - Negocio
     - Objetivo de negocio
     - §11.1
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No (§23.2)
     - —
     - —
   * - Negocio
     - Propuesta de valor
     - §11.2
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No
     - —
     - —
   * - Negocio
     - Modelo de negocio
     - §11.3
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No
     - —
     - —
   * - Negocio
     - Modelo comercial
     - §11.4
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No
     - —
     - —
   * - Negocio
     - Caso de negocio
     - §11.5
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No
     - —
     - —
   * - Stakeholders
     - Interesado
     - §12.1
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No
     - —
     - —
   * - Stakeholders
     - Necesidad de interesado
     - §12.2
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No
     - —
     - —
   * - Stakeholders
     - Requisito de stakeholder
     - §12.3
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí (1.4.0)
     - Real
     - No (§23.2)
     - —
     - 1.2.1: «No» (ejemplo sintético; campos 5 y 8 dependientes de la decisión del §27.3). 1.4.0: catálogo creado, campos 5 y 8 fijados y ejemplo real (StReq-02)
   * - Stakeholders
     - Actor
     - §12.4
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No (§23.2)
     - —
     - —
   * - Análisis
     - Contexto del sistema
     - §13.1
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No
     - —
     - —
   * - Análisis
     - Proceso de negocio
     - §13.2
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No
     - —
     - —
   * - Análisis
     - Capacidad
     - §13.3
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No
     - —
     - —
   * - Análisis
     - Modelo de dominio
     - §13.4
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No
     - —
     - —
   * - Análisis
     - Diccionario
     - §13.5
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No
     - —
     - —
   * - Análisis
     - Modelo de estado
     - §13.6
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No
     - —
     - —
   * - Análisis
     - Modelo de interacción
     - §13.7
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No
     - —
     - —
   * - Requisitos
     - BR
     - §14.1
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - Sí
     - Sí (no conforme en parte)
     - Identidad al cambiar el significado: decisión §27.2 (no impide la cualificación: el campo 8 describe la práctica vigente)
   * - Requisitos
     - Parámetro de regla
     - §14.2
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No (sección de la de BR)
     - —
     - —
   * - Requisitos
     - BReq
     - §14.3
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No (§23.2)
     - —
     - —
   * - Requisitos
     - UC
     - §14.4
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - Sí
     - Sí (no conforme en parte)
     - —
   * - Requisitos
     - FR
     - §14.5
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - Sí
     - **Parcial** (estructura verificada con ejemplos sintéticos y FR existentes como contraejemplos; sin productos reales)
     - Productos reales: dependen de la atomización autorizada y del formato de identificador (§97, en :ref:`FR, §6.2 <requirements-functional-requirements-62-decision-pendiente-formato-del-identificador-canonico>`)
   * - Requisitos
     - SUP
     - §14.6
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - Sí
     - Sí (no conforme en parte)
     - —
   * - Requisitos
     - RNF
     - §14.7
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No (campo de la de SUP)
     - —
     - —
   * - Requisitos
     - Restricción
     - §14.8
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No
     - —
     - —
   * - Requisitos
     - Condición de fallo
     - §14.9
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No (§23.2)
     - —
     - —
   * - Gobernanza
     - Decisión de análisis
     - §15.1
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - Sí
     - Sí (no conforme en parte)
     - —
   * - Gobernanza
     - Decisión de arquitectura
     - §15.2
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No (formato en su registro)
     - —
     - —
   * - Gobernanza
     - Solicitud de cambio
     - §15.3
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No
     - —
     - —
   * - Gobernanza
     - Riesgo
     - §15.4
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No (§23.2)
     - —
     - —
   * - Gobernanza
     - Hallazgo
     - §15.5
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - Sí
     - Sí (no conforme en parte)
     - —
   * - Calidad
     - Criterio de aceptación
     - §16.1
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No (sección de la de UC)
     - —
     - —
   * - Calidad
     - Realización
     - §16.2
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No
     - —
     - —
   * - Calidad
     - Prueba
     - §16.3
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No
     - —
     - —
   * - Calidad
     - Experimento
     - §16.4
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - Sí
     - Sí (no conforme en parte)
     - —
   * - Calidad
     - Evidencia
     - §16.5
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real (desde la 1.2.1)
     - No
     - —
     - —
   * - Gestión
     - Plan de iteración
     - §17.1
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No
     - —
     - —
   * - Gestión
     - Hoja de ruta
     - §17.2
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No
     - —
     - —
   * - Gestión
     - Línea base
     - §17.3
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No
     - —
     - —
   * - Gestión
     - Plan de continuidad
     - §17.4
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No
     - —
     - —
   * - Gestión
     - Registro histórico
     - §17.5
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No
     - —
     - —
   * - Gestión
     - Supuesto
     - §17.6.1
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No (§23.2)
     - —
     - —
   * - Gestión
     - Incidencia
     - §17.6.2
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No (§23.2)
     - —
     - —
   * - Gestión
     - Registro de cambios
     - §17.6.3
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No (§23.2)
     - —
     - —
   * - Gestión
     - Lección aprendida
     - §17.6.4
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No (§23.2)
     - —
     - —
   * - Gestión
     - Registro de ramas
     - §17.6.5
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No (§23.2)
     - —
     - —
   * - Gestión
     - Registro de ejecuciones
     - §17.6.6
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No (§23.2)
     - —
     - —
   * - Gestión
     - Obligación
     - §17.7
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No (§23.2)
     - —
     - —
   * - Conocimiento
     - Investigación externa
     - §18.1
     - Sí
     - Sí
     - Sí
     - Sí
     - Sí
     - Real
     - No (§23.2)
     - —
     - —
   * - **Total**
     - **48**
     -
     - **48**
     - **48**
     - **48**
     - **48**
     - **48** (47 en la 1.2.1)
     - **48** reales
     - **7**
     - **6** y 1 parcial
     -

**Actualización de la 1.4.0:** el requisito de stakeholder pasa a «Cualificado con ejemplos» (§12.3); las demás filas conservan los valores de la 1.2.1. Ningún tipo está **aprobado**: esa etapa no forma parte de la métrica y requiere la decisión del Responsable sobre los contratos. La tabla de la 1.2.0, con 43 filas, se conserva en la historia de Git del documento.

.. _knowledge-base-methodology-work-product-model-22-criterios-de-calidad-de-los-requisitos:

22. Criterios de calidad de los requisitos
------------------------------------------

Instrucción ehangor 1.2.0, §76. Se aplican a BR, BReq, UC, FR y SUP (y a sus clasificaciones). Amplían, sin duplicarlos, los doce criterios de cualificación de un FR de :ref:`FR, §4.3 <requirements-functional-requirements-43-criterios-de-cualificacion-de-un-fr-44>`, que son su aplicación a los FR: la columna «§4.3» da la correspondencia. **Ninguna plantilla garantiza por sí sola que un requisito los cumpla**: una plantilla asegura que existan los campos, no que su contenido sea correcto.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Criterio
     - Definición
     - Pregunta
     - Cómo se comprueba
     - Ejemplo real
     - §4.3
   * - Necesidad
     - El requisito protege un comportamiento o una condición que se perdería sin él, y tiene un origen
     - ¿Qué se pierde si se quita?
     - Revisión; la trazabilidad a un BReq es automática para los UC
     - Incumple: FR-15.5 (nada se pierde: SUP-F02 fija el código). Cumple: FR-25.2
     - Necesidad
   * - Atomicidad
     - Expresa una sola obligación o directiva verificable
     - ¿Cuántos verbos verificables tiene?
     - Revisión
     - Incumple: FR-01.8 (tres) y las 15 BR compuestas (H-04). Cumple: BR-15
     - Atomicidad
   * - Corrección
     - Dice lo que su fuente aprobada dice, con su clasificación correcta
     - ¿Coincide con la fuente y con su tipo?
     - Automático solo la coincidencia estructural de la vista de FR; el resto, revisión
     - Incumple: BR-22, marcada C con forma definicional (H-03)
     - Corrección
   * - Claridad
     - Una sola interpretación, sin términos vagos y con sus parámetros definidos
     - ¿Lo leerían igual dos lectores?
     - Revisión
     - Incumple: FR-19.2 («tamaño razonable»), FR-28.3 («si hace falta»)
     - Claridad y ausencia de ambigüedad
   * - Consistencia
     - No contradice otro requisito, regla o decisión
     - ¿Choca con algo vigente?
     - Automático: identificadores existentes y definidos una vez; contradicciones: revisión cruzada
     - Divergencia registrada: BR-13 frente a D-16. Corregida: UC-29 A1 frente a BR-32 (:ref:`gobierno, §7.2 <project-management-governance-72-incidencias>`)
     - Consistencia
   * - Trazabilidad
     - Nombra su origen y sus relaciones en su lugar de declaración
     - ¿De dónde viene y qué lo verifica?
     - Automático: ``DERIVES_FROM`` de los FR, UC en proceso, capacidad y BReq, realización; ``VERIFIES`` no (H-07)
     - Incumple: las pruebas no declaran su flujo (H-07)
     - Trazabilidad
   * - Verificabilidad
     - Existe un criterio o una prueba que fallaría si no se cumpliera
     - ¿Qué prueba fallaría sin él?
     - Revisión del criterio; automático solo que la sección de criterios exista y se cuente
     - Cumple: SUP-U04 («en una prueba con un reloj falso…»). Incumple: BReq-06 (sin medida)
     - Verificabilidad
   * - Factibilidad
     - Puede realizarse con las plataformas, dependencias y decisiones conocidas; si depende de algo no cualificado, lo declara como condición
     - ¿Qué lo haría imposible y está declarado?
     - Automático: marca ``condicionado`` de los flujos y estado «Condicionado» de la realización; el resto, revisión con riesgos y decisiones
     - Declarado: UC-02 A14, condicionado por R-29. Referencia: BReq-002 de Kaupamex fija un plazo («desde Sprint 0») dentro del requisito
     - **Nuevo**; incluye «independencia de decisiones no aprobadas» del §4.3
   * - Ausencia de duplicaciones
     - Ninguna otra autoridad dice lo mismo
     - ¿Lo dice ya otro requisito, regla o SUP?
     - Automático: definición única por identificador; semántica: revisión
     - Incumple: FR-03.9 repite la frecuencia de SUP-U02; FR-01.9 repite el idioma de SUP-F01
     - Ausencia de duplicación
   * - Separación de necesidad y solución
     - Dice qué y no cómo; una solución aprobada va a la realización, no al requisito
     - ¿Nombra componentes, rutas, bibliotecas o algoritmos?
     - Revisión
     - Incumple: FR-01.6 (ruta de ADR-0006), BR-25 (cadena de excepciones)
     - Necesidad frente a solución
   * - Separación de funcionalidad y calidad
     - Una condición de calidad (frecuencia, idioma, rendimiento) va a un SUP o a la condición del FR
     - ¿Mezcla una capacidad con una medida de calidad?
     - Revisión
     - Incumple: FR-03.9. Cumple: FR-25.2
     - Funcionalidad frente a calidad
   * - Identidad persistente
     - Identificador asignado, no reutilizado, independiente de la posición, la ubicación y el formato
     - ¿Cambia el identificador si se inserta un paso o se mueve el documento?
     - Automático: unicidad de definición y existencia de lo citado; posicionalidad: revisión
     - Cumple: UC-12 y UC-13 retirados conservan su identificador. Incumple: ``FR-NN.S`` y «``UC-NN``, criterio n» (C4); BR-07 con dos significados (C7)
     - **Nuevo**

.. _knowledge-base-methodology-work-product-model-23-plantillas:

23. Plantillas
--------------

Instrucción ehangor 1.2.0, §73 a §75.

23.1 Qué es cada cosa
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Qué es
     - Dónde está en ehangor
     - Ejemplo
   * - Contrato semántico
     - Significado de un tipo: sus 24 campos
     - Este modelo, §11 a §18
     - §14.4 Caso de uso
   * - Plantilla documental
     - Estructura física que deben tener los productos de un tipo, derivada del contrato
     - :doc:`standards/templates/ </standards/templates/index>`
     - :doc:`Plantilla de caso de uso </standards/templates/use-case>`
   * - Ejemplo
     - Producto real que sigue la plantilla
     - Los catálogos
     - UC-25
   * - Criterio
     - Propiedad que el contenido debe cumplir
     - Campo 14 de cada contrato; §22
     - Atomicidad
   * - Verificador
     - Mecanismo que comprueba lo que se puede comprobar automáticamente
     - ``tools/requirements/check_requirements_model.py``, Sphinx
     - Marca ``[estado: …]`` de cada flujo
   * - Evidencia
     - Resultado de aplicar el verificador o la revisión
     - Salidas registradas, mediciones de cada plantilla
     - 41 de 41 especificaciones con las siete secciones comunes

Las plantillas de presentación de Sphinx (``_templates/`` de la raíz documental) no son plantillas metodológicas y no se mezclan con estas.

.. _knowledge-base-methodology-work-product-model-232-evaluacion-de-las-dieciseis-candidatas:

23.2 Evaluación de las dieciséis candidatas
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Criterio de pertinencia: una plantilla se crea si el tipo tiene productos que se siguen creando o que se crearán en un catálogo canónico próximo, si su estructura no está ya fijada por otra autoridad y si se puede decir cómo se comprobará (:ref:`estrategia documental, §10 <engineering-documentation-strategy-10-plantillas-111-47>`).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Candidata
     - Decisión
     - Motivo
   * - Objetivo de negocio
     - No se crea
     - Cinco candidatos pendientes de aprobación; el Responsable decide al aprobar su enunciado, medida y horizonte, y una plantilla lo prejuzgaría
   * - Regla de negocio
     - **Creada**
     - Se siguen añadiendo reglas (BR-46 a BR-55 en dos instrucciones) y su contrato reparte el contenido entre tres lugares (regla, clasificación y parámetros); la plantilla de la referencia no tenía tipo ni modalidad
   * - Requisito de negocio
     - No se crea
     - Siete candidatos en una tabla cuya cabecera ya fija los campos del contrato; no se crean nuevos
   * - Actor
     - No se crea
     - Siete actores; la cabecera del modelo de actores basta
   * - Caso de uso
     - **Creada**
     - El producto más complejo; su formato vive en el modelo de casos de uso, §2, sin los campos de encabezado, que se miden (41 especificaciones)
   * - Requisito funcional
     - **Creada**
     - Materializa la identidad y la autoridad propuestas en FR, §6 y §7, para el catálogo canónico de la atomización; sin productos todavía
   * - Requisito no funcional
     - No se crea
     - Es una clasificación de SUP: va como campo de la plantilla de SUP, conservando su diferencia semántica
   * - Requisito suplementario
     - **Creada**
     - 76 productos con 13 grafías de estado (11 valores); la plantilla fija campos y un vocabulario
   * - Criterio de aceptación
     - No se crea por separado
     - Vive dentro del UC; es una sección de la plantilla de UC con sus reglas propias
   * - Decisión
     - **Creada** (decisión de análisis)
     - Dos estructuras reales distintas (D-1 a D-21 y D-22 a D-28) y un registro verificado; el ADR no recibe plantilla porque su formato ya lo fija su registro
   * - Riesgo
     - No se crea
     - La lista declara su vocabulario; el defecto medido (estado mezclado con clasificación) se corrige con un control del vocabulario, no con una plantilla
   * - Hallazgo
     - **Creada**
     - Se añaden en cada instrucción; 12 tipos distintos en 31 filas
   * - Solicitud
     - No se crea
     - Tres solicitudes, todas instrucciones del Responsable; la fila del registro basta. Comparte registro con los hallazgos y la plantilla de hallazgo conserva su diferencia
   * - Investigación
     - No se crea
     - La metodología fija secuencia y procedimiento; los análisis existentes tienen objetos distintos (repositorio, producto, plataforma) y una plantilla común forzaría secciones que no aplican, como la plantilla de UC de la referencia (F-18)
   * - Experimento
     - **Creada**
     - Cinco experimentos con encabezados que nombran lo mismo de tres formas
   * - Evidencia
     - No se crea
     - La producen los mecanismos y los scripts; sus campos los fija la política de evidencia

**Evaluación de la 1.2.1 (§60)** para los tipos que la 1.2.0 no evaluó o que cambiaron, con el mismo criterio de pertinencia:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Candidata
     - Decisión
     - Motivo
   * - Requisito de stakeholder
     - No se crea
     - 1.2.1: sin instancias, y su autoridad y su identidad dependían de una decisión (§27.3). 1.4.0: decisión tomada y 7 instancias; sigue sin plantilla porque una sola tabla fija ya sus columnas (§12.3, campo 20)
   * - Supuesto, incidencia, registro de cambios, lección aprendida
     - No se crean
     - Cuatro tablas del gobierno con cabeceras que ya fijan las columnas; comparten representación física y sus diferencias semánticas las conservan sus contratos (§17.6), no una plantilla
   * - Registro de ramas
     - No se crea
     - Registro único y vivo; la cabecera de sus tablas fija las columnas y el estándar de ramas fija las reglas
   * - Registro de ejecuciones
     - No se crea
     - Su estructura la fija su propia autoridad, que se establece en esta ejecución; una plantilla aquí sería una segunda autoridad
   * - Obligación
     - No se crea
     - La fila de ocho columnas la fija la matriz y la comprueba ``check_compliance.py``
   * - Riesgo
     - No se crea (confirmado)
     - El defecto medido es de vocabulario (§25), no de estructura
   * - Condición de fallo
     - No se crea
     - Catálogo único con estructura estable; sus casos de uso lo enlazan sin copiarlo
   * - Parámetro de regla
     - Sigue como sección de la plantilla de BR
     - Corrección de la 1.2.1: su relación entrante admite SUP y decisiones (§14.2); la plantilla de BR lo recoge

Resultado: **ninguna plantilla adicional**. Las siete existentes siguen siendo las pertinentes.

23.3 Plantillas creadas y su verificación
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La 1.2.1 (§57 a §61) repitió la verificación de las siete con siete clases de caso (conforme, contraejemplo, campo ausente, estado incorrecto, relación inválida, identificador incorrecto, condición incompleta), documentada en el §5 de cada plantilla.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Plantilla
     - Contrato
     - Verificación
     - Resultado a 2026-11-27
   * - :doc:`Caso de uso </standards/templates/use-case>`
     - §14.4
     - Parcial automática (``check_requirements_model.py``: título, «Estado», marcas de flujo, secciones usadas en los conteos) y medición documentada de secciones y campos
     - Conforme en las secciones comunes; dos nombres para las garantías («Postcondiciones» 25, «Garantías» 16)
   * - :doc:`Requisito funcional </standards/templates/functional-requirement>`
     - §14.5
     - 1.2.0: ninguna (no hay productos). 1.2.1: revisión documentada con ejemplos sintéticos aislados y FR existentes como contraejemplos (§5 de la plantilla)
     - **Parcial**: estructura verificada; cuatro defectos de la plantilla corregidos (relación ``VERIFIES``, vocabulario de implementación, disposiciones del histórico, estados de requisito); la comparación con productos reales espera al catálogo canónico
   * - :doc:`Regla de negocio </standards/templates/business-rule>`
     - §14.1 y §14.2
     - Automática: definición única y existencia de lo citado; medición documentada de columnas
     - Columnas distintas por sección; estado en la sección y, solo en el §2, en una columna
   * - :doc:`Requisito suplementario </standards/templates/supplementary-requirement>`
     - §14.6 y §14.7
     - Automática: definición única; medición documentada de celdas y marcas
     - 13 grafías de estado (11 valores); 5 filas sin origen; 1 fila con una celda de más
   * - :doc:`Decisión </standards/templates/decision>`
     - §15.1
     - Automática: registro con una fila por decisión y estado del vocabulario; medición documentada de las definiciones
     - Registro conforme; dos estructuras de definición
   * - :doc:`Hallazgo </standards/templates/finding>`
     - §15.5
     - Medición documentada de la columna «Tipo»
     - 1.2.0: 12 tipos para 31 filas ``H``. 1.2.1: 13 tipos para 37 filas (42 en ``982765d``, las cinco nuevas de tipo «Hallazgo»); «Bloqueo» añadido al vocabulario (H-37 era legítimo y la plantilla lo rechazaba)
   * - :doc:`Experimento </standards/templates/experiment>`
     - §16.4
     - Medición documentada de los encabezados de los cinco experimentos
     - Campos con nombres distintos para lo mismo

24. Cualificación de los contratos existentes (1.2.1)
-----------------------------------------------------

Instrucción ehangor 1.2.1, §42, §44 y §46, 2026-11-28. Cada contrato se leyó campo por campo contra su representación real (no se reescribieron indiscriminadamente) y se buscaron, en todos, «desconocido», «no declarado», «implícito», «no prevista» y equivalentes (§44). Clases: **completo** (cada campo con valor propio y contrastado), **incompleto** (algún campo sin valor o con un valor que no establece nada), **incorrecto** (contradice su artefacto), **contradictorio** (contradice otra regla del modelo), **excesivamente restrictivo** (rechaza instancias legítimas), **sin evidencia** (ejemplo o autoridad no comprobables), **dependiente de decisión** (algún campo depende de una decisión del Responsable, delimitada). «→» indica la clase en la 1.2.0 y la que queda tras la corrección de esta revisión.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Contrato
     - Clase
     - Motivo
   * - §11.1 Objetivo de negocio
     - Incompleto (1.2.0) → completo; además campos genéricos → corregidos
     - Campos 10 y 18 «desconocido»; completados con la regla común (§3) y la jerarquía, §4. Ciclo de QA (QA-03): campo 19 con el valor genérico «común (§3).», sin lo que precisa el tipo; especificados
   * - §11.2 Propuesta de valor
     - Incompleto (campos genéricos) → completo
     - Autoridad ambigua corregida en la 1.2.0 (C8); sin defecto nuevo. Ciclo de QA (QA-03): campo 18 con el valor genérico «común (§3).», sin lo que precisa el tipo; especificados
   * - §11.3 Modelo de negocio
     - Incompleto (campos genéricos) → completo
     - Ciclo de QA (QA-03): campo 18 con el valor genérico «común (§3).», sin lo que precisa el tipo; especificados
   * - §11.4 Modelo comercial
     - Incompleto (campos genéricos) → completo
     - Sus estados dependen de D-25 a D-28, pero cada campo tiene valor: la dependencia es del artefacto, no del contrato. Ciclo de QA (QA-03): campos 18 y 19 con el valor genérico «común (§3).», sin lo que precisa el tipo; especificados
   * - §11.5 Caso de negocio
     - Incompleto (1.2.0) → completo; además campos genéricos → corregidos
     - Estados y transiciones implícitas sin declarar como propuesta; ahora vocabulario propuesto. Ciclo de QA (QA-03): campos 18 y 19 con el valor genérico «común (§3).», sin lo que precisa el tipo; especificados
   * - §12.1 Interesado
     - Incompleto (1.2.0) → completo
     - Campo 19 «desconocido»
   * - §12.2 Necesidad de interesado
     - Completo
     - Campos 9, 10 y 19 «no aplica» con motivo (sin catálogo)
   * - §12.3 Requisito de stakeholder
     - Dependiente de decisión; campo genérico → corregido
     - Nuevo (1.2.1); campos 5 y 8 delimitados (§27.3); ejemplo sintético. Ciclo de QA (QA-03): campo 18 con el valor genérico «común (§3).», sin lo que precisa el tipo; especificados. 1.4.0: campos 5 y 8 fijados con el catálogo y ejemplo real (StReq-02); deja de ser dependiente de decisión
   * - §12.4 Actor
     - Incompleto (1.2.0) → completo; además campos genéricos → corregidos
     - Campo 19 «desconocido». Ciclo de QA (QA-03): campo 18 con el valor genérico «común (§3).», sin lo que precisa el tipo; especificados
   * - §13.1 Contexto del sistema
     - Completo
     - —
   * - §13.2 Proceso de negocio
     - Incompleto (campos genéricos) → completo
     - Campo 11 declara una relación sin lugar de declaración (brecha del propio modelo de procesos, §4): valor correcto, no defecto. Ciclo de QA (QA-03): campos 18 y 19 con el valor genérico «común (§3).», sin lo que precisa el tipo; especificados
   * - §13.3 Capacidad
     - Incompleto (campos genéricos) → completo
     - Ciclo de QA (QA-03): campos 18 y 19 con el valor genérico «común (§3).», sin lo que precisa el tipo; especificados
   * - §13.4 Modelo de dominio
     - Incompleto (campos genéricos) → completo
     - Ciclo de QA (QA-03): campo 18 con el valor genérico «común (§3).», sin lo que precisa el tipo; especificados
   * - §13.5 Diccionario
     - Incompleto (campos genéricos) → completo
     - Ciclo de QA (QA-03): campo 19 con el valor genérico «común (§3).», sin lo que precisa el tipo; especificados
   * - §13.6 Modelo de estado
     - Incompleto (campos genéricos) → completo
     - Ciclo de QA (QA-03): campos 18 y 19 con el valor genérico «común (§3).», sin lo que precisa el tipo; especificados
   * - §13.7 Modelo de interacción
     - Incompleto (campos genéricos) → completo
     - Ciclo de QA (QA-03): campo 19 con el valor genérico «común (§3).», sin lo que precisa el tipo; especificados
   * - §14.1 Regla de negocio
     - Dependiente de decisión
     - Campos 8, 17 y 18 describen la práctica vigente (identificador conservado con significado nuevo), contradictoria con la regla común de retirada (C7, H-32); decisión §27.2. El contrato es utilizable con la práctica vigente
   * - §14.2 Parámetro de regla
     - Incorrecto y excesivamente restrictivo (1.2.0) → corregido
     - Campo 9 omitía «Vigente» (3 filas); campo 10 decía que el estado final no existía; campos 11 y 14 solo admitían una regla, y 4 filas dependen de un SUP o de una decisión y 1 de nada
   * - §14.3 Requisito de negocio
     - Incompleto (campos genéricos) → completo
     - Ciclo de QA (QA-03): campos 17, 18 y 19 con el valor genérico «común (§3).», sin lo que precisa el tipo; especificados
   * - §14.4 Caso de uso
     - Completo
     - —
   * - §14.5 Requisito funcional
     - Dependiente de decisión
     - Campos 5 y 8: sin catálogo canónico e identidad posicional; formato del identificador, §97 (:ref:`FR, §6.2 <requirements-functional-requirements-62-decision-pendiente-formato-del-identificador-canonico>`). Utilizable para la vista actual
   * - §14.6 Requisito suplementario
     - Incompleto (1.2.0) → completo; además campos genéricos → corregidos
     - Campos 9 y 10 sin vocabulario ni transiciones propuestas, aunque la plantilla sí proponía uno; ahora remiten a él. Ciclo de QA (QA-03): campos 18 y 19 con el valor genérico «común (§3).», sin lo que precisa el tipo; especificados
   * - §14.7 Requisito no funcional
     - Completo
     - Delega en el SUP la mayoría de los campos: es una clasificación, no un catálogo; los campos propios (1, 4, 13, 14, 21, 22) lo distinguen
   * - §14.8 Restricción
     - Completo
     - —
   * - §14.9 Condición de fallo
     - Incompleto (1.2.0) → completo
     - Campos 18 y 19 «desconocido»; campo 8 corregido: ``FailureReason`` no identifica (valor compartido)
   * - §15.1 Decisión de análisis
     - Completo
     - —
   * - §15.2 Decisión de arquitectura
     - Completo
     - Sin verificador del estado ni de la reciprocidad de «Reemplaza» (campo 24): carencia del mecanismo, no del contrato
   * - §15.3 Solicitud de cambio
     - Completo (cifra corregida)
     - Campo 9 contaba S-01 a S-03; existe S-04
   * - §15.4 Riesgo
     - Incompleto (1.2.0) → completo
     - Campo 18 «no prevista» sin regla
   * - §15.5 Hallazgo
     - Completo (cifra corregida); plantilla excesivamente restrictiva → corregida
     - Campo 9 actualizado (37 filas, 42 al integrar; 13 tipos); el vocabulario cerrado de la plantilla rechazaba «Bloqueo» (H-37), una categoría que la 1.2.1, §101, exige identificar
   * - §16.1 Criterio de aceptación
     - Completo
     - Identidad posicional registrada (C4) sin decisión asignada en esta ejecución
   * - §16.2 Realización
     - Completo
     - —
   * - §16.3 Prueba
     - Completo
     - ``VERIFIES`` no declarada (H-07): carencia de los artefactos
   * - §16.4 Experimento
     - Incompleto (1.2.0) → completo
     - Campo 9 sin vocabulario propuesto
   * - §16.5 Evidencia
     - Sin evidencia (1.2.0) → completo
     - Contraejemplo no real («una salida truncada»); sustituido por un artefacto real
   * - §17.1 Plan de iteración
     - Completo
     - —
   * - §17.2 Hoja de ruta
     - Incompleto (campos genéricos) → completo
     - Ciclo de QA (QA-03): campo 18 con el valor genérico «común (§3).», sin lo que precisa el tipo; especificados
   * - §17.3 Línea base
     - Incompleto (1.2.0) → completo
     - Estados y transiciones implícitas; ahora fijados por la definición del campo 1
   * - §17.4 Plan de continuidad
     - Completo
     - —
   * - §17.5 Registro histórico
     - Completo (ejemplo sustituido)
     - Su ejemplo de la 1.2.0 (``succession/report-1-1-0.md``) se retiró en la 1.2.1 (§38 y §39 de la instrucción); ahora ``succession/final-report.md``
   * - §17.6.1 Supuesto
     - Completo
     - Nuevo (1.2.1)
   * - §17.6.2 Incidencia
     - Completo
     - Nuevo (1.2.1)
   * - §17.6.3 Registro de cambios
     - Completo
     - Nuevo (1.2.1); observación sobre filas posteriores a la 2.7.0 pendiente de revisión
   * - §17.6.4 Lección aprendida
     - Completo
     - Nuevo (1.2.1)
   * - §17.6.5 Registro de ramas
     - Completo
     - Nuevo (1.2.1)
   * - §17.6.6 Registro de ejecuciones
     - Completo
     - Nuevo (1.2.1); cualificado contra el registro integrado en ``611bb27``
   * - §17.7 Obligación
     - Completo
     - Nuevo (1.2.1); la vigencia la representa la matriz (§1 y §4.2, cambios ``AC-NN``) y el campo 9 la cita
   * - §18.1 Investigación externa
     - Incompleto (1.2.0) → completo; además campos genéricos → corregidos
     - Campo 10 «no declaradas»; ahora con la secuencia de la metodología y el estado de investigación de la matriz de aplicabilidad. Ciclo de QA (QA-03): campos 18 y 19 con el valor genérico «común (§3).», sin lo que precisa el tipo; especificados

**Resultado.** De los 40 contratos de la 1.2.0: 13 completos sin cambios; 24 con defectos, ya corregidos en su campo: 10 incompletos por estados, transiciones o campos «desconocido», 11 por campos 17 a 19 con el valor genérico «común (§3).» sin lo que precisa el tipo (cinco de los incompletos tenían además alguno genérico; QA-03), 1 incorrecto y excesivamente restrictivo (parámetro), 1 sin evidencia (evidencia) y 2 con cifras desactualizadas (solicitud, hallazgo); y 2 dependientes de decisión (BR, además **contradictorio** con la regla común de retirada, y FR). De los 8 nuevos de la 1.2.1: 7 completos y 1 dependiente de decisión (requisito de stakeholder), que tenía además un campo genérico (18), corregido. **Ningún contrato queda con un campo obligatorio desconocido ni con un campo cuyo único valor sea la remisión a la regla común.** *Actualización de la 1.4.0:* el contrato del requisito de stakeholder deja de depender de una decisión (campos 5 y 8 fijados con el catálogo, §12.3).

*Corrección del ciclo de QA de la 1.2.1 (QA-03):* la primera revisión de esta ejecución clasificó como completos contratos con 25 campos cuyo valor completo era «común (§3).», contra la regla «ningún campo es genérico» de la etapa «Contrato revisado» (§21). Se especificaron los 25 con lo que la regla común aplica al tipo y lo que el tipo precisa (identificador, representación, artefactos que lo citan y verificación que lo detecta). Orden que lo comprueba: ``grep -nE '^(17|18|19)\. \*\*[A-Za-zó]+:\*\* común \(§3\)\.?$'`` sobre este documento, que da 0 líneas (25 antes de la corrección).

.. _knowledge-base-methodology-work-product-model-25-vocabularios-de-estado-121:

25. Vocabularios de estado (1.2.1)
----------------------------------

Instrucción ehangor 1.2.1, §48. **No se impone un vocabulario común**: cada dimensión tiene su autoridad y sus valores, y un mismo artefacto puede tener varias dimensiones independientes (un UC tiene definición, implementación de cada flujo y verificación). La columna «Control» distingue lo que un mecanismo puede decidir (valor dentro de un conjunto cerrado, coherencia entre dos lugares) de lo que exige revisión semántica (si el valor corresponde a la realidad). Los controles **se proponen a ingeniería y no se implementan aquí**.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dimensión
     - Productos
     - Autoridad del vocabulario
     - Valores
     - ¿Declarado y verificado hoy?
     - Control
   * - Requisitos: definición
     - UC
     - :doc:`Modelo de casos de uso, §5 </requirements/use-case-model>`
     - aceptado, candidato, retirado
     - Sí (``check_requirements_model``)
     - Ejecutable (existe)
   * - Requisitos: definición
     - BR
     - Sección del catálogo; columna «Estado» del §2
     - vigente, aprobada sin implementar, propuesta, retirada
     - En parte: la sección no se verifica como estado
     - **Ejecutable propuesto:** coherencia entre la sección y la columna «Estado» (toda fila del §2 empieza por «Aprobada»); una fila con texto libre (PO Tokens) exige revisión
   * - Requisitos: definición
     - SUP
     - :doc:`Plantilla de SUP </standards/templates/supplementary-requirement>` (propuesta)
     - vigente, aceptado sin implementar, aceptado parcial, aceptado divergente, pendiente de medición, propuesto
     - No (13 grafías, 11 valores)
     - **Ejecutable propuesto:** marca en negrita al empezar el texto dentro del vocabulario; la normalización de las 46 marcas es corrección documental previa (H-35)
   * - Requisitos: definición
     - OBJ, BReq, parámetro
     - Su catálogo; §11.1, §14.2
     - candidato (OBJ, BReq); pendiente, pendiente de medición, propuesta, vigente (parámetro)
     - No
     - **Ejecutable propuesto:** primera palabra de la columna «Estado» en el conjunto; la calificación posterior, revisión
   * - Requisitos: definición
     - FR
     - Heredado del UC
     - el del UC
     - Sí, por herencia
     - Ninguno propio mientras no haya catálogo canónico (§14.5)
   * - Modelos
     - Modelo de estado, de interacción, de dominio
     - :doc:`Comportamiento </analysis/behavior-models>`; :doc:`modelo conceptual </analysis/domain-model>`
     - implementado, aceptado sin implementar, brecha ``G-NN``; ambigüedad resuelta o abierta
     - No
     - Revisión: el estado de un modelo depende de su correspondencia con el código, que ningún mecanismo comprueba
   * - Decisiones
     - ``D-n`` (resolución)
     - :ref:`Registro de decisiones <project-management-governance-8-registro-de-decisiones>`
     - Aprobada, Pendiente, Sustituida
     - Sí
     - Ejecutable (existe)
   * - Decisiones
     - ``D-n`` (estado técnico)
     - :ref:`Análisis, §9 <requirements-requirements-analysis-9-decisiones>`
     - siete valores declarados
     - No
     - **Ejecutable propuesto:** valor dentro de los siete; además, la prosa de D-22 a D-24 («resuelta») frente al registro («Aprobada»), revisión
   * - Decisiones
     - ADR
     - :doc:`Registro de ADR </architecture/decisions/index>`
     - Aceptada, Orientación aceptada, Propuesta, Reemplazada
     - No (tres grafías de «Propuesta»)
     - **Ejecutable propuesto:** campo «Estado» en el conjunto, y reciprocidad «Reemplaza» / «Reemplazada por»
   * - Hallazgos
     - ``H-NN`` (tipo)
     - :doc:`Plantilla de hallazgo </standards/templates/finding>`
     - Defecto (…), Incumplimiento, Brecha, Ambigüedad, Divergencia, Bloqueo, Hallazgo
     - No (13 valores, 5 fuera)
     - **Ejecutable propuesto:** tipo en el vocabulario; la disposición (texto) exige revisión salvo su primera palabra
   * - Riesgos
     - ``R-NN``
     - :doc:`Lista de riesgos </project-management/risk-list>`
     - Estado: Abierto, Mitigado (Linux), Mitigado, Cerrado; clasificación aparte (siete valores)
     - No (4 filas con la clasificación en el estado)
     - **Ejecutable propuesto:** primera palabra del estado en los cuatro; mover las cuatro filas es revisión, porque decide si un defecto es un riesgo
   * - Obligaciones: cumplimiento
     - ``I…``
     - :ref:`Matriz, §1 <project-management-compliance-matrix-1-unidades-y-criterios>`
     - siete estados
     - Sí (``check_compliance``)
     - Ejecutable (existe); la suficiencia de la evidencia, revisión
   * - Obligaciones: vigencia
     - ``I…``
     - :ref:`Matriz, §1 y §4.2 <project-management-compliance-matrix-42-cambios-autorizados>`
     - Derivada de los cambios ``AC-NN``: vigente sin cambios; exceptuada, modificada o sustituida en su ejecución; cambiada después de su ejecución
     - Sí (``check_compliance``, desde la 1.2.1)
     - Ejecutable (existe): reglas de cobertura y vigencia derivada; que el texto del Responsable autorice realmente el cambio, revisión
   * - Registros
     - Ramas
     - :doc:`Registro de ramas </project-management/repository-branches>`
     - permanente, temporal activa, cerrada, remota pendiente o bloqueada
     - No
     - **Ejecutable propuesto:** cada rama cerrada cita un SHA y es antecesora de su destino (``git merge-base --is-ancestor``)
   * - Registros
     - Ejecuciones
     - Registro de ejecuciones (1.2.1)
     - recibida, en ejecución, publicada, cerrada
     - No
     - **Ejecutable propuesto:** cada SHA citado existe y cada referencia resuelve; el resultado, revisión
   * - Registros
     - Supuestos, incidencias, cambios, lecciones
     - :ref:`Gobierno, §7 <project-management-governance-7-registros>`
     - §17.6.1 a §17.6.4
     - No
     - Revisión: cuatro tablas pequeñas sin identificador; un control no compensa su coste
   * - Registros
     - Registro histórico
     - :ref:`Gestión de configuración, §5 <standards-configuration-management-5-registros-historicos-55-y-56>`
     - cerrado
     - En parte (CM1 candidata)
     - Ejecutable candidato ya registrado (CM1, N3); no se duplica
   * - Evidencia
     - Archivos de evidencia
     - :ref:`Política de evidencia <quality-verification-model-9-politica-de-evidencia>`
     - durable, reproducible, temporal, histórica, generada, descartable
     - No
     - **Ejecutable propuesto:** toda evidencia citada existe y no está en un directorio temporal; la clase, revisión
   * - Investigación
     - Análisis de referencias
     - :ref:`Matriz de aplicabilidad, §1 <knowledge-base-research-applicability-matrix-1-clasificaciones-y-dimensiones>`
     - ``NOT_EXAMINED`` … ``BLOCKED``
     - No
     - **Ejecutable propuesto:** valor en el conjunto; si está examinado, revisión
   * - Aplicabilidad
     - Elementos de referencias
     - Matriz de aplicabilidad, §1
     - nueve clasificaciones; ``DEFER`` con condición
     - No
     - **Ejecutable propuesto:** valor en el conjunto y ``DEFER`` con condición no vacía
   * - Aplicabilidad
     - Plataforma por UC
     - Tabla ``platform-applicability``
     - Disponible, Parcial, Futura, Restringida, No demostrada, No aplicable
     - Sí
     - Ejecutable (existe)
   * - Implementación
     - Flujos de UC
     - :doc:`Plantilla de UC </standards/templates/use-case>`
     - implementado, parcial, defecto, divergente, ausente, sin cualificar; condicionado; propuesto
     - Sí
     - Ejecutable (existe)
   * - Implementación
     - Realización; contexto; capacidad
     - Tabla ``uc-realization``; contexto, §2
     - Definido, Condicionado, Realizado, Candidato; Implementado, Aceptado sin implementar
     - Realización sí; contexto no
     - Realización: existe; contexto: revisión
   * - Aprobación
     - Todos los productos aprobables
     - Artefacto o registro de decisiones (:doc:`gestión de configuración, CM5 </standards/configuration-management>`)
     - depende del catálogo: aceptado (UC), Aprobada (BR, ``D-n``), Aceptada (ADR), candidato
     - En parte
     - Revisión siempre: un mecanismo puede comprobar que la aprobación cita quién y cuándo, nunca que se haya decidido

**Lo que se deduce de la tabla y lo que no.** Hecho: de las 24 filas, 7 tienen vocabulario cerrado y verificado (la vigencia de las obligaciones desde la 1.2.1), 4 lo tienen verificado en parte y 13 lo tienen declarado o propuesto sin verificación. Propuesta: los controles marcados como ejecutables comparan un valor con un conjunto o dos lugares entre sí y tienen un caso negativo obvio (un valor fuera del conjunto). Lo que ningún control decide: si el valor es verdadero.

26. Ejemplos y contraejemplos (1.2.1)
-------------------------------------

Instrucción ehangor 1.2.1, §47. Cada contrato tiene un ejemplo (campo 21) y un contraejemplo (campo 22). Desde la 1.2.1 todos son artefactos reales de ehangor con su lugar, salvo el ejemplo del requisito de stakeholder, que en la 1.2.1 era **sintético, marcado como tal y aislado** en su contrato; desde la 1.4.0 es real (StReq-02) y el sintético se conserva en la historia como ejemplo controlado. Las rutas están en cada contrato.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Contrato
     - Ejemplo
     - Contraejemplo
     - Clase
   * - §11.1 Objetivo de negocio
     - OBJ-01 en objetivos de negocio
     - BReq-02 «ehangor administra obtenciones … mediante una cola persistente» (BReq)
     - Real / real
   * - §11.2 Propuesta de valor
     - fila «Propuesta de valor» del modelo de negocio, §2
     - la fila «Ingresos» del mismo §2 (modo con anuncios o sin anuncios)
     - Real / real
   * - §11.3 Modelo de negocio
     - fila «Canales» del §2
     - la tabla de mecanismos de cada canal (§6 del mismo documento)
     - Real / real
   * - §11.4 Modelo comercial
     - condición 5 del §3 (preservación, BR-54)
     - ADR-0036 (decisiones)
     - Real / real
   * - §11.5 Caso de negocio
     - el §8 con tres opciones (a) a (c)
     - el modelo comercial del §3
     - Real / real
   * - §12.1 Interesado
     - «Usuario final» de la visión, §3
     - «Media site» (actores)
     - Real / real
   * - §12.2 Necesidad de interesado
     - análisis, §1
     - «no depender de PO Tokens» (misma sección)
     - Real / real
   * - §12.3 Requisito de stakeholder
     - StReq-02 (requisitos de stakeholder); en la 1.2.1, sintético: «El usuario final necesita poder apagar el equipo…»
     - BReq-01 (requisitos de negocio); NEED-08, prevista como StReq-07 y no creada
     - Real / real (sintético en la 1.2.1)
   * - §12.4 Actor
     - «Programa cliente» (actores, §1)
     - «Responsable» (actores, §2)
     - Real / real
   * - §13.1 Contexto del sistema
     - fila «yt-dlp» del §2
     - el diagrama de componentes del diseño
     - Real / real
   * - §13.2 Proceso de negocio
     - P3 «Conservar y recuperar el trabajo»
     - la campaña de validación en Windows
     - Real / real
   * - §13.3 Capacidad
     - C02 «Información complementaria» → UC-24, UC-02 A7, UC-03 A16
     - el paquete ``media_extraction`` del código
     - Real / real
   * - §13.4 Modelo de dominio
     - DC-06 «Petición» (modelo conceptual); hasta la 1.4.0, concepto «Reclamación»
     - la entidad de diseño ``Job`` con sus campos (``attempt_count``, ``selected_format_id``)
     - Real / real
   * - §13.5 Diccionario
     - «Propiedad de un resultado» (diccionario del dominio, §3); hasta la 1.4.0, «reintentable» y «cancelable» (vocabulario, §1.1)
     - el glosario de términos de terceros del vocabulario
     - Real / real
   * - §13.6 Modelo de estado
     - ciclo de vida del job
     - el estado de implementación de un flujo (marca ``[estado: ausente]``)
     - Real / real
   * - §13.7 Modelo de interacción
     - «Cancelación» (diseño, Parte 2, §1.4)
     - el flujo básico de UC-05
     - Real / real
   * - §14.1 Regla de negocio
     - BR-15 (C)
     - BR-25 (D, cálculo)
     - Real / real
   * - §14.2 Parámetro de regla
     - ``retries``, ``fragment_retries`` → BR-07
     - «1 GiB» dentro de la antigua BR-08 versión 2.0 (retirada)
     - Real / real
   * - §14.3 Requisito de negocio
     - BReq-01
     - BR-54 (preservación ante el vencimiento comercial)
     - Real / real
   * - §14.4 Caso de uso
     - UC-25
     - FR-03.4 (catálogo de FR)
     - Real / real
   * - §14.5 Requisito funcional
     - FR-25.2 (UC-25 paso 2)
     - FR-15.5 (UC-15 paso 5)
     - Real / real
   * - §14.6 Requisito suplementario
     - SUP-U02
     - SUP-V02 («quien ejecuta una prueba no emite su veredicto»)
     - Real / real
   * - §14.7 Requisito no funcional
     - SUP-R03 (fiabilidad)
     - SUP-C13 (condiciones de Google Play)
     - Real / real
   * - §14.8 Restricción
     - ADR-0038 restringe UC-01 (ffmpeg fuera del repositorio, obtenido y verificado)
     - «no autorizado implementar cuentas obligatorias» (modelo de negocio, §2)
     - Real / real
   * - §14.9 Condición de fallo
     - «URL no soportada»
     - la transmisión programada como fallo
     - Real / real
   * - §15.1 Decisión de análisis
     - D-16 (identidad)
     - ADR-0030 (reclamación de archivos finales)
     - Real / real
   * - §15.2 Decisión de arquitectura
     - ADR-0038
     - D-19 (perfiles fijados al encolar)
     - Real / real
   * - §15.3 Solicitud de cambio
     - S-03
     - H-05 («5 objetivos de negocio y 7 BReq»)
     - Real / real
   * - §15.4 Riesgo
     - R-14
     - R-24 con estado «Divergencia»
     - Real / real
   * - §15.5 Hallazgo
     - H-21
     - H-05 («Requisito candidato») y H-11 («Trabajo pendiente»)
     - Real / real
   * - §16.1 Criterio de aceptación
     - UC-11, criterio 1
     - «Criterio de aceptación» de un contrato de este modelo (campo 15)
     - Real / real
   * - §16.2 Realización
     - fila UC-01
     - el resultado de T33 en Windows
     - Real / real
   * - §16.3 Prueba
     - ``test_keep_waiting_runs_jobs_enqueued_after_the_queue_emptied`` (``tests/job_queue/test_run_queue_job_requests.py``)
     - ``tools/experiments/process_tree_termination.py`` (T33)
     - Real / real
   * - §16.4 Experimento
     - T33
     - ``closure-1-1-1-checks.json``
     - Real / real
   * - §16.5 Evidencia
     - ``t33-windows-results-f3e041a.json``
     - ``t33-process-tree-termination.md``
     - Real / real
   * - §17.1 Plan de iteración
     - E3 con U1 a U16 y su grafo de dependencias
     - la hoja de ruta
     - Real / real
   * - §17.2 Hoja de ruta
     - H5 «Procesamiento, primer grupo»
     - la unidad U9 de E3
     - Real / real
   * - §17.3 Línea base
     - «Alcance del producto» (gobierno, §6)
     - «Alcance de publicación propuesto» (misma tabla)
     - Real / real
   * - §17.4 Plan de continuidad
     - §6 secuencia de continuidad
     - el plan de E3
     - Real / real
   * - §17.5 Registro histórico
     - ``succession/final-report.md`` (ejecución de la 1.0.0)
     - la matriz de cumplimiento
     - Real / real
   * - §17.6.1 Supuesto
     - «SQLite basta para las peticiones externas y el registro de jobs» (gobierno, §7.1)
     - la restricción del Responsable «no depender de PO Tokens» (análisis, §1)
     - Real / real
   * - §17.6.2 Incidencia
     - «El commit ``46b897e`` se publicó con dos líneas de cuerpo de 73 caracteres»
     - H-21 (registro de hallazgos)
     - Real / real
   * - §17.6.3 Registro de cambios
     - «2.6.0 / UC-29 a UC-32 pasan de candidato a aceptado / Aprobado por el Responsable»
     - S-04 (registro de solicitudes)
     - Real / real
   * - §17.6.4 Lección aprendida
     - «Un validador seguido de una tubería devolvió el código de ``tail``» → hooks que hacen obligatoria la validación
     - la incidencia del commit ``46b897e`` (§17.6.2)
     - Real / real
   * - §17.6.5 Registro de ramas
     - fila ``instruction-1-1-0`` del §3
     - la fila ``ws/standards, ws/work-products…`` del mismo §3
     - Real / real
   * - §17.6.6 Registro de ejecuciones
     - la ejecución de la 1.2.0 (S-04, obligaciones ``I120-…``, ``closure-1-2-0-checks.json``)
     - ``succession/report-1-2-0.md``
     - Real / real
   * - §17.7 Obligación de una instrucción
     - ``I120-68`` (1.2.0, §68)
     - ``I120-05a`` («No utilizar subagentes», ``NONCOMPLIANT`` con «desviación autorizada» en el pendiente)
     - Real / real
   * - §18.1 Investigación externa
     - análisis de kaupamex-docs
     - el análisis de requisitos, §15
     - Real / real

**Veredictos de los tipos nuevos de la 1.2.1** (misma escala que el §20):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Artefacto
     - Tipo
     - Veredicto
     - Campos que deciden
   * - «SQLite basta…» (gobierno, §7.1)
     - Supuesto
     - Conforme
     - 11 y 12: origen y forma de validación
   * - Incidencia del commit ``46b897e`` (gobierno, §7.2)
     - Incidencia
     - Conforme
     - 13 y 16: corregida sin reescribir la historia, con el commit de la corrección
   * - Fila «2.6.0, UC-29 a UC-32» (gobierno, §7.3)
     - Registro de cambios
     - Conforme
     - 9 y 16
   * - «Un validador seguido de una tubería…» (gobierno, §7.4)
     - Lección aprendida
     - Conforme
     - 12: práctica en su autoridad (hooks)
   * - Fila ``instruction-1-1-0`` (registro de ramas, §3)
     - Registro de ramas
     - Conforme
     - 8 y 16: SHA y ascendencia
   * - Fila ``ws/standards, ws/work-products…`` (registro de ramas, §3)
     - Registro de ramas
     - Parcial
     - 8: cinco ramas sin SHA final propio
   * - ``I120-68`` (matriz)
     - Obligación
     - Conforme
     - 9 y 16: estado con evidencia y pendiente nombrado
   * - ``I120-05a`` (matriz)
     - Obligación
     - Incorrecto
     - 9: mezcla vigencia y cumplimiento (1.2.1, §9)
   * - ``RUN-1.2.0`` (registro de ejecuciones, ``611bb27``)
     - Registro de ejecuciones
     - Conforme
     - 8, 12 y 16: identidad, referencias a la matriz, el plan y la evidencia, y SHA comprobables

27. Decisiones reservadas al Responsable (1.2.1)
------------------------------------------------

Instrucción ehangor 1.2.1, §15, §97, §98 y §101. Cada decisión delimita solo lo que depende de ella; lo demás continúa. **Ninguna se toma aquí**: se presentan alternativas y una recomendación. No se les asigna un identificador ``D-n`` desde este modelo, porque el registro de decisiones no pertenece a este documento; la propuesta de registrarlas está en el informe de la ejecución.

.. _knowledge-base-methodology-work-product-model-271-formato-del-identificador-canonico-de-los-fr:

27.1 Formato del identificador canónico de los FR
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**1.3.0, §52:** dirección ``FR-0001`` confirmada; sin renumerar los FR preliminares.

Pregunta, alternativas, recomendación e impacto en :ref:`FR, §6.2 <requirements-functional-requirements-62-decision-pendiente-formato-del-identificador-canonico>`, la autoridad de la identidad de los FR; aquí solo se registra que afecta a los campos 5 y 8 del contrato del FR (§14.5) y a la verificación de su plantilla.

.. _knowledge-base-methodology-work-product-model-272-identidad-de-una-regla-de-negocio-cuando-cambia-su-significado:

27.2 Identidad de una regla de negocio cuando cambia su significado
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**1.3.0, §53:** fija los tratamientos de las ocho clases (:ref:`estándar de requisitos, §5.2 <standards-requirements-and-modeling-52-criterios-de-identidad-de-una-br-53>`); queda abierta la elección para cambios sustanciales.

- **Identidad:** decisión sobre el hallazgo H-32 y la contradicción C7 (§19.3).
- **Pregunta:** cuando el significado de una BR cambia, ¿conserva su identificador o recibe uno nuevo que declara a cuál sustituye?
- **Contexto:** la regla común de retirada (§3) dice que un identificador no se reutiliza y que lo sustituido conserva su historia con ``SUPERSEDES``. El catálogo de reglas hace otra cosa: BR-07 conserva el identificador con un significado distinto (la versión 1.0 proponía un reintento propio de la cola; la vigente delega en yt-dlp) y BR-08 y BR-09 también (la versión 2.0 agrupaba el disco lleno con un espacio mínimo fijo; la vigente separa la definición, BR-08, la conducta, BR-09, y crea BR-26 a BR-28). Las versiones anteriores están en «Reglas retiradas» con su número de versión. Hecho comprobado en el :ref:`catálogo, §4 <requirements-business-rules-4-reglas-retiradas>`.
- **Clases de cambio** (criterio: ¿cambia el conjunto de situaciones que la regla define, obliga o prohíbe?):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Qué cambia
     - ¿Cambia el significado?
     - Tratamiento en todas las alternativas salvo donde se indica
   * - Corrección editorial
     - Redacción, ortografía, enlaces
     - No
     - Mismo identificador; nueva versión del catálogo
   * - Aclaración
     - Se precisa lo que ya decía, sin admitir ni excluir casos
     - No
     - Mismo identificador
   * - Refinamiento
     - Se detalla un caso ya incluido (una exclusión enumerada, un parámetro extraído) sin cambiar la directiva
     - No, si los casos admitidos son los mismos
     - Mismo identificador; si extrae un valor, el valor pasa a un parámetro (§14.2)
   * - Cambio semántico
     - La directiva admite, obliga o prohíbe casos distintos
     - **Sí**
     - **Lo que decide esta decisión**
   * - Sustitución
     - Otra regla asume la responsabilidad
     - Sí
     - **Ídem** (hoy ocurre como cambio con el mismo identificador: BR-07)
   * - División
     - Una regla compuesta se separa en varias
     - Sí para la regla original
     - **Ídem** (BR-08 y BR-09 versión 2.0)
   * - Consolidación
     - Varias reglas pasan a una
     - Sí
     - **Ídem** (ningún caso en BR; precedente en UC: UC-12 y UC-13 consolidados en UC-11 retiraron sus identificadores)
   * - Retirada
     - La regla deja de aplicarse
     - Sí
     - Fila en «Reglas retiradas» con motivo; identificador no reutilizado

- **Alternativas:**

  - \(a) **Práctica vigente:** cambio semántico, sustitución, división y consolidación conservan el identificador; la versión anterior va a «Reglas retiradas» con su número de versión. Ventaja: las citas desde UC y FR no cambian. Inconveniente: una cita antigua a BR-07 es ambigua sin la fecha (identidad persistente, §22), y el verificador no distingue las dos BR-07 (solo comprueba que esté definida una vez fuera de las retiradas).
  - \(b) **Identificador nuevo para todo cambio de significado** (propuesta C7): la regla anterior pasa a «retirada» con su sucesor y la nueva declara ``SUPERSEDES``. Ventaja: un identificador, un significado; coherente con UC (UC-12, UC-13) y ADR («Reemplaza»). Inconveniente: cada cambio exige actualizar las citas en UC, FR, SUP y parámetros.
  - \(c) **Sufijo de versión en el identificador** (``BR-07.2``): explícito, pero incrusta un componente que cambia, contrario al criterio de identidad del §22 y al de :ref:`FR, §6.1 <requirements-functional-requirements-61-criterios-para-el-identificador>`, criterio 2.
  - \(d) **(b) solo hacia delante:** se adopta (b) para los cambios futuros y los tres casos existentes se conservan como están, con su versión en «Reglas retiradas» y una nota que declara la excepción histórica.

- **Recomendación:** (d).

- **Justificación:** cumple la identidad persistente en lo nuevo sin renumerar ni alterar las 55 BR vigentes (1.2.1, §98); la ambigüedad de los tres casos ya está acotada por la fila retirada con su versión; evita el coste de (b) aplicada retroactivamente (actualizar citas históricas en documentos cerrados) y no introduce el defecto de (c).

- **Impacto:** si se aprueba, el catálogo de reglas añade una columna o una mención «Sustituye a» en la fila de la regla nueva; la plantilla de BR cambia su §3 y deja de describir la práctica vigente como regla; el contrato de BR (§14.1) cambia los campos 8, 17 y 18; el verificador podría comprobar que cada sustitución declarada apunta a una regla retirada (control propuesto, no implementado). Ninguna BR vigente cambia.

- **Dependencias:** ninguna decisión previa. Autoridad: el Responsable (aprueba las BR, §3).

- **Evidencia:** catálogo de reglas, §4; H-32; C7 (§19.3); precedente de UC en el :doc:`modelo de casos de uso </requirements/use-case-model>`; ``SUPERSEDES`` en las :ref:`relaciones <knowledge-base-traceability-semantic-relations-1-catalogo>`.

- **Actividades bloqueadas:** cambiar los campos 8, 17 y 18 del contrato de BR y el §3 de la plantilla de BR de «práctica vigente» a regla; cualquier cambio de significado de una BR mientras tanto se trata con la práctica vigente (plantilla, §3).

- **Actividades no bloqueadas:** cualificar el contrato de BR (hecho, §24), verificar la plantilla (hecho), clasificar los cambios con la tabla anterior, preparar el control propuesto y la lectura de las reglas en RST (la identidad de las 55 vigentes no depende de esta decisión).

.. _knowledge-base-methodology-work-product-model-273-catalogo-de-requisitos-de-stakeholder:

27.3 Catálogo de requisitos de stakeholder
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Resuelta por la instrucción 1.4.0, §106 (alternativa (b)):** el catálogo se crea en :doc:`requisitos de stakeholder </requirements/stakeholder-requirements>` con la identidad ``StReq-NN``, a partir de las necesidades atribuidas a interesados; siete candidatos cumplen el contrato y ``StReq-07``, previsto para NEED-08, no se crea. Los campos 5 y 8 del contrato (§12.3) quedan fijados y la actividad bloqueada «cualificarlo con un artefacto real» queda hecha. **Premisa no cumplida:** la alternativa (b) suponía necesidades elicitadas por interesado y no hubo elicitación; la población procede de necesidades declaradas por el Responsable o hipotéticas, lo que condiciona su validación (:ref:`StReq, §1 <requirements-stakeholder-requirements-1-fuentes-y-limites>`; QA140-11). Lo que sigue conserva el razonamiento de la 1.2.1 y la 1.3.0.

**1.3.0, §54:** el contrato se conserva; la población real surgirá del análisis del negocio y de los interesados, y la ausencia del catálogo no bloquea la transición documental.

- **Identidad:** campos 5 y 8 del contrato del requisito de stakeholder (§12.3).
- **Pregunta:** ¿se crea un catálogo de requisitos de stakeholder entre los BReq y los requisitos de la solución, dónde y con qué formato de identificador?
- **Contexto:** BABOK v3, 2.3, define el tipo; ehangor no tiene ninguna instancia y hoy los BReq y los UC cubren su papel (§12.3); la cualificación de interesados es la fase 1.4.0, propuesta y no iniciada, del :ref:`plan de continuidad <project-management-continuity-plan-6-secuencia-de-continuidad-110>`.
- **Alternativas:** (a) no crearlo y declarar el tipo no aplicable, con los BReq y los UC como puente; (b) crearlo en la fase 1.4.0, con las necesidades elicitadas por interesado; (c) crearlo ahora a partir de los BReq: produciría requisitos sin elicitación, artificiales.
- **Recomendación:** (b), y entretanto mantener el contrato elaborado sin catálogo.
- **Justificación:** (c) contradice el contrato (campo 6: una necesidad sin interesado no es entrada válida); (a) se puede decidir mejor después de elicitar, porque solo entonces se sabrá si hay requisitos de un interesado que no sean del negocio.
- **Impacto:** con (b), un catálogo nuevo con su plantilla (evaluada entonces) y relaciones ``JUSTIFIES`` desde BReq; con (a), el tipo sale de la población con motivo.
- **Dependencias:** autorización de la fase 1.4.0.
- **Evidencia:** §12.3; visión, §3; gobierno, §4.5.
- **Actividades bloqueadas:** fijar la autoridad y la identidad del tipo; cualificarlo con un artefacto real.
- **Actividades no bloqueadas:** los otros 22 campos de su contrato (hechos); la elicitación preparatoria de necesidades por interesado.

.. _knowledge-base-methodology-work-product-model-abstraction-levels:

28. Niveles de abstracción e independencia entre problema y solución (1.4.3, §125 a §132)
------------------------------------------------------------------------------------------

**Fundamento.** BABOK v3, 2.5, separa requisitos (centrados en la necesidad) de diseños (centrados en la solución), advierte que la frontera no siempre es clara y describe el trabajo como recursivo: un requisito lleva a un diseño que puede descubrir más requisitos (pasaje en la :ref:`integración de marcos, §17.1 <knowledge-base-methodology-framework-integration-reconciliation-sources>`). Los siete niveles siguientes son la adaptación de la instrucción 1.4.3, §125.

28.1 Niveles como perspectivas
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Los niveles son **perspectivas de conocimiento**, no fases secuenciales: un mismo producto de trabajo se ubica en un nivel por la pregunta que responde, y el trabajo puede pasar de uno a otro en cualquier sentido.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Nivel
     - Pregunta principal
     - Lado
     - Productos de trabajo de este modelo
   * - Negocio
     - ¿Qué necesita conseguir el usuario?
     - Problema
     - Objetivo de negocio, propuesta de valor, interesado, necesidad, proceso de negocio (§11, §12, §13.2)
   * - Dominio
     - ¿Qué conceptos y relaciones intervienen?
     - Problema
     - Modelo de dominio, diccionario (§13.4, §13.5)
   * - Requisitos
     - ¿Qué debe proporcionar el sistema?
     - Problema
     - Regla de negocio, requisito de negocio y de stakeholder, caso de uso, requisito funcional y suplementario, restricción, condición de fallo (§14)
   * - Análisis de solución
     - ¿Qué responsabilidades deben satisfacerse?
     - Frontera
     - Contexto del sistema, capacidad, modelos de estado e interacción (§13.1, §13.3, §13.6, §13.7); realización conceptual
   * - Diseño
     - ¿Cómo se organiza una solución?
     - Solución
     - Decisión de arquitectura, realización (§15.2, §16.2); documentos de arquitectura
   * - Implementación
     - ¿Con qué mecanismos se construye?
     - Solución
     - Código, prueba, experimento (§16.3, §16.4)
   * - Distribución
     - ¿Cómo se entrega y opera?
     - Solución
     - Procedimientos de instalación y actualización; campañas de validación por plataforma

**Regla de lectura.** Un producto del lado del problema no nombra una tecnología como definición de un concepto o de un comportamiento. Puede nombrarla como **restricción** cuando una decisión aprobada la impone, con su autoridad (por ejemplo, ADR-0002 para la versión fijada de la realización actual de la adquisición), o como **evidencia** de una solución examinada.

28.2 Guía metodológica por ejemplos
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Ejemplos de la instrucción 1.4.3 (§128 a §132) como guía de separación. **No son requisitos:** la reconciliación de los requisitos concretos es otra actividad de la instrucción.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Tema
     - Necesidad o responsabilidad (problema)
     - Realizaciones posibles o históricas (solución)
     - Lo que no se hace
   * - Adquisición (§128)
     - Incorporar contenido multimedia autorizado
     - Importación; acceso autorizado; integración con una fuente; uso de un mecanismo existente (hoy, yt-dlp en el alcance heredado)
     - Establecer yt-dlp como identidad conceptual de la adquisición
   * - Transcripción (§129)
     - Disponer de una representación textual del habla de un contenido
     - Obtenida a mano, importada, generada con distintos modelos, revisada, sustituida o reutilizada
     - Usar Whisper, Moonshine o Qwen3-ASR como definición del concepto
   * - Traducción (§130)
     - Comprender un contenido en otro idioma
     - Representación textual, traducción escrita, adaptación oral, traducción técnica, subtítulos, doblaje; con distintos modelos y modalidades de ejecución
     - Definir la traducción solo como una llamada a un LLM
   * - Persistencia (§131)
     - Conservar información con integridad, identidad, recuperación, procedencia y relaciones
     - Un mecanismo físico (hoy, SQLite para la cola del alcance heredado, ADR-0010)
     - Hacer de SQLite un requisito de persistencia del producto futuro solo porque existe
   * - Concurrencia (§132)
     - Evitar pérdida o corrupción de información ante actividades concurrentes
     - Histórica: escritura centralizada mediante un proceso y una base de datos concreta (ADR-0034, propuesta; ADR-0010)
     - Convertir la realización histórica, que puede ser adecuada para su alcance, en una regla universal del negocio

28.3 Madurez por producto de trabajo (1.4.3, §96)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La madurez se declara por capacidad y por producto de trabajo, no para todo ehangor. La tabla del :ref:`caso de desarrollo, §1.2 <engineering-development-case-maturity>` la registra por dimensión; en este modelo, el estado de cada producto sigue en su contrato (campo 9) y en su autoridad. El metadato ``:Fase RUP:`` de un documento dice en qué fase se produjo o reconcilió, no la fase del producto.
