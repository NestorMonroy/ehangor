.. _knowledge-base-traceability-semantic-relations:

=====================
Relaciones semánticas
=====================

:Responsabilidad: definir las relaciones entre artefactos, su dirección, su cardinalidad y cómo se declaran y verifican en ehangor.
:Estado: vigente desde la instrucción ehangor 1.0.0 (§54); reconciliado con las relaciones de la instrucción 1.1.0 (§40) en el §4; cualificado relación por relación en la 1.1.1 (§67) en el §5, con su correspondencia con BABOK v3; revisado en la 1.2.0 (§70) con los contratos individuales del :ref:`modelo de productos de trabajo <knowledge-base-methodology-work-product-model-10-contratos-individuales-como-leerlos>` en el §6, que corrige tres extremos del §1 y del §5 sin añadir relaciones; revisado en la 1.2.1 (apoyo a la 1.2.0, §70) con los contratos nuevos del modelo en el §7, que corrige los orígenes de ``SUPERSEDES`` y registra los extremos de los tipos nuevos, sin añadir relaciones.
:Procedencia: FND_04 de ``kaupamex-docs`` (enlaces *influye*, *genera*, *deriva*, *implementa*, *verifica*, *satisface*), ampliado con las relaciones de la instrucción.

.. _knowledge-base-traceability-semantic-relations-1-catalogo:

1. Catálogo
-----------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Relación
     - Origen → destino
     - Significado
     - Cardinalidad
     - Dónde se declara en ehangor
   * - ``INFLUENCES``
     - BR → BReq (BR → objetivo: sin lugar de declaración, §6)
     - La regla condiciona lo que el negocio puede pretender, sin generarlo
     - N : N
     - :doc:`Requisitos de negocio </requirements/business-requirements>`, columna «Influido por»
   * - ``CONSTRAINS``
     - BR, SUP, ADR → UC, flujo, FR
     - La regla o la restricción limita un comportamiento
     - N : N
     - Especificación de cada UC, §«Reglas, requisitos y restricciones asociados»; columna «Usada en» del catálogo de BR
   * - ``JUSTIFIES``
     - Objetivo → BReq; BReq → UC
     - El artefacto superior explica por qué existe el inferior
     - N : N
     - :doc:`Requisitos de negocio </requirements/business-requirements>`
   * - ``GENERATES``
     - BReq → UC; BR (desencadenador) → UC o flujo
     - El artefacto origina un comportamiento completo
     - 1 : N
     - :doc:`Clasificación de requisitos </requirements/requirements-classification>` (BR desencadenadoras) y requisitos de negocio
   * - ``DERIVES_FROM``
     - FR → paso de UC; FR → BR (cálculo)
     - El FR explicita una capacidad contenida en su origen
     - N : N (corregido en la 1.1.1, §5)
     - :doc:`Requisitos funcionales </requirements/functional-requirements>`, generado
   * - ``SATISFIES``
     - UC → BReq; capacidad → BReq (corregido en la 1.2.0, §6)
     - El comportamiento contribuye a cumplir el requisito superior
     - N : N
     - :doc:`Requisitos de negocio </requirements/business-requirements>`; :doc:`modelo de capacidades </analysis/capabilities>`, columna «Requisito de negocio»
   * - ``REALIZES``
     - Componente, contrato, código → UC, FR
     - El diseño o el código hace posible el comportamiento
     - N : N
     - :ref:`Diseño, Parte 3, §12 <architecture-03-target-architecture-and-evolution-12-realizacion-de-los-26-casos-de-uso>` (tabla ``uc-realization``); estado ``[estado: …]`` de cada flujo
   * - ``VERIFIES``
     - Prueba → FR, flujo, criterio
     - La prueba comprueba el comportamiento
     - N : N
     - §«Escenarios de prueba» de cada UC; nombres de las pruebas
   * - ``EVIDENCES``
     - Experimento, resultado de campaña → decisión, flujo, riesgo
     - El registro aporta evidencia (con su fecha y su entorno)
     - N : N
     - :doc:`Experimentos </quality/index>`; :doc:`resultados de T42 </project-management/t42-results>`
   * - ``DEPENDS_ON``
     - UC → UC; unidad → unidad; decisión → decisión
     - Uno no puede completarse sin el otro
     - N : N
     - §«Dependencias» de cada UC; tabla ``e3-dependencies`` del :doc:`plan de E3 </project-management/iteration-plan-e3>`
   * - ``SUPERSEDES``
     - Artefacto con identificador persistente → otro del mismo tipo al que sustituye (corregido en la 1.2.1, §7); instancias en ADR
     - Sustituye a otro artefacto, que conserva su identificador
     - 1 : 1
     - «Reemplaza» en los ADR; §4 del catálogo de BR (reglas retiradas); estado «Sustituida» de las decisiones

2. Reglas de uso
----------------

1. La trazabilidad se **declara**; no se deduce de la ubicación de un archivo.
2. Toda relación nombra los dos extremos por su identificador estable.
3. Una relación no convierte un artefacto en otro: una regla que restringe un FR sigue siendo una regla.
4. ``REALIZES`` y ``VERIFIES`` no se confunden con ``EVIDENCES``: un experimento aporta evidencia en una fecha y un entorno, pero no es la prueba automática que protege el comportamiento.
5. Una prueba en Linux verifica el comportamiento en Linux; no es evidencia de Windows, Android ni iOS.

3. Verificación automática
--------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Comprobación
     - Relación que protege
     - Mecanismo
   * - Identificadores citados que existen en su artefacto canónico
     - Todas (extremo inexistente)
     - ``tools/requirements/check_requirements_model.py``
   * - Cobertura de la realización y de la aplicabilidad por plataforma
     - ``REALIZES``
     - Idem (tablas ``uc-realization`` y ``platform-applicability``)
   * - Cada flujo pendiente con una sola unidad, grafo sin ciclos
     - ``DEPENDS_ON`` (unidades)
     - Idem (tablas ``e3-coverage`` y ``e3-dependencies``)
   * - FR generados que coinciden con los pasos de los UC
     - ``DERIVES_FROM``
     - Idem (catálogo de FR entre marcas)
   * - Enlaces y anclas
     - Navegación entre extremos
     - Idem y la construcción de Sphinx con ``-W``

Lo que no se comprueba automáticamente se revisa al cambiar el artefacto, y se registra como limitación en la :ref:`trazabilidad <requirements-traceability-7-limitaciones>`.

.. _knowledge-base-traceability-semantic-relations-4-reconciliacion-con-las-relaciones-de-la-instruccion-110:

4. Reconciliación con las relaciones de la instrucción 1.1.0
------------------------------------------------------------

La instrucción 1.1.0 (§40) enumera doce relaciones. Se reconcilian con el catálogo del §1 **sin crear sinónimos**: donde una relación ya existe con otro nombre, se conserva el nombre existente.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Relación de la instrucción
     - Equivalente en ehangor
     - Decisión
     - Fundamento
   * - ``influences``
     - ``INFLUENCES``
     - Se conserva
     - Misma semántica
   * - ``justifies``
     - ``JUSTIFIES``
     - Se conserva
     - Misma semántica
   * - ``constrains``
     - ``CONSTRAINS``
     - Se conserva
     - Misma semántica
   * - ``triggers``
     - ``GENERATES`` (de una BR desencadenadora)
     - Se conserva ``GENERATES``
     - Una BR desencadenadora origina un comportamiento completo; un evento del dominio que dispara un flujo se describe en el flujo, no como relación entre artefactos. Añadir ``TRIGGERS`` duplicaría ``GENERATES``
   * - ``derives_from``
     - ``DERIVES_FROM``
     - Se conserva
     - Misma semántica. **No** se usa para la transformación ni para la influencia (:ref:`jerarquía, §5 <knowledge-base-foundations-requirements-hierarchy-5-derivar-no-transformar>`)
   * - ``refines``
     - **No existe**
     - No se añade todavía
     - Ningún artefacto actual refina a otro del mismo nivel sin derivarlo: la atomización de FR (PR-05) es el primer caso posible. Se añadirá con su verificador cuando esa atomización produzca FR hijos de un FR de paso
   * - ``realizes``
     - ``REALIZES``
     - Se conserva
     - Misma semántica
   * - ``verifies``
     - ``VERIFIES``
     - Se conserva
     - Misma semántica; no se comprueba por prueba (H-07)
   * - ``supersedes``
     - ``SUPERSEDES``
     - Se conserva
     - Misma semántica
   * - ``depends_on``
     - ``DEPENDS_ON``
     - Se conserva
     - Misma semántica
   * - ``conflicts_with``
     - **No existe como relación**
     - Se registra como hallazgo, no como relación
     - Una contradicción entre artefactos (por ejemplo, BR-13 frente a D-16) es un defecto por resolver, no una relación estable. Se registra en el :ref:`registro de hallazgos <requirements-traceability-6-solicitudes-de-cambio-y-hallazgos>` y desaparece al resolverse
   * - ``supports``
     - ``SATISFIES`` (contribución a un requisito superior) y ``EVIDENCES`` (aporte de evidencia)
     - Se conservan los dos
     - ``supports`` mezcla dos sentidos que ehangor ya separa: contribuir a un objetivo y aportar evidencia a una decisión

**Reglas que añade la reconciliación:**

1. Derivación, transformación, influencia y realización no se confunden: solo ``DERIVES_FROM`` hace explícito lo implícito de su origen; ``INFLUENCES`` condiciona sin originar; ``REALIZES`` va del diseño o el código al requisito.
2. Ninguna relación es exclusivamente 1 : 1 salvo ``SUPERSEDES``. Una obligación puede tener varios orígenes y un origen puede no producir ninguno.
3. Una referencia textual («ver UC-03») no es una relación verificada: lo es cuando aparece en el lugar de declaración del §1 y el verificador la comprueba.

.. _knowledge-base-traceability-semantic-relations-5-cualificacion-de-las-relaciones-111:

5. Cualificación de las relaciones (1.1.1)
------------------------------------------

Instrucción ehangor 1.1.1, §67. Cada una de las doce relaciones de la instrucción, con su equivalente del §1. Los ejemplos son relaciones reales del repositorio; los contraejemplos, usos que la relación **no** cubre. «Evidencia» dice cómo se comprueba hoy. Ninguna relación se fuerza a 1 : 1 y no se crean relaciones para completar una cobertura.

**Correspondencia con BABOK v3, 5.1** (:ref:`integración de marcos, §12 <knowledge-base-methodology-framework-integration-12-babok-v3-ciclo-de-vida-de-los-requisitos-111-26>`): *Derive* → ``DERIVES_FROM``; *Depends* (*Necessity* y *Effort*) → ``DEPENDS_ON``; *Satisfy* (elemento de implementación → requisito) → ``REALIZES``; *Validate* (requisito → caso de prueba) → ``VERIFIES``, en sentido inverso. BABOK no tiene equivalente de ``INFLUENCES``, ``CONSTRAINS``, ``JUSTIFIES``, ``GENERATES``, ``EVIDENCES`` ni ``SUPERSEDES``: son de FND_04 de la referencia o propias.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Relación (§67)
     - En ehangor
     - Origen permitido
     - Destino permitido
     - Significado y dirección
     - Cardinalidad
     - Condiciones
     - Ejemplo real
     - Contraejemplo
     - Evidencia
   * - ``influences``
     - ``INFLUENCES``
     - BR
     - BReq, objetivo
     - La regla condiciona lo que el negocio puede pretender; de la regla al requisito
     - N : N
     - La BR existe sin el sistema
     - BR-04, BR-09, BR-19, BR-23 y BR-41 → BReq-01 (columna «Influido por»)
     - BR-13 → UC-03 A1: ahí la regla **restringe** un comportamiento (``CONSTRAINS``)
     - Existencia de los extremos (verificador)
   * - ``justifies``
     - ``JUSTIFIES``
     - Objetivo, BReq
     - BReq, UC
     - El superior explica por qué existe el inferior
     - N : N
     - El origen está aprobado o es candidato declarado
     - OBJ-01 → BReq-01 y BReq-02
     - Un ADR que «justifica» un FR: una decisión restringe o realiza, no justifica la necesidad
     - Matriz descendente (verificador)
   * - ``constrains``
     - ``CONSTRAINS``
     - BR, SUP, ADR
     - UC, flujo, FR
     - Limita un comportamiento sin originarlo
     - N : N
     - La restricción no se copia en el texto del destino
     - BR-13 → UC-03 A1; SUP-F01 → toda salida
     - SUP-F01 repetido como texto en FR-01.9 (:ref:`FR, §5.4, caso 3 <requirements-functional-requirements-54-casos-de-cualificacion-71>`)
     - Columna «Usada en» y especificaciones; sin comprobación semántica
   * - ``triggers``
     - ``GENERATES`` (BR desencadenadora)
     - BR desencadenadora, BReq
     - UC, flujo
     - La fuente origina un comportamiento completo
     - 1 : N
     - Solo BR de tipo desencadenador
     - BR-24 → UC-03 E1 (transmisión programada)
     - Un evento del dominio dentro de un flujo («el job falla»): se describe en el flujo, no es relación
     - Clasificación de BR; sin verificador
   * - ``derives_from``
     - ``DERIVES_FROM``
     - FR
     - Paso o flujo de UC, BR de cálculo
     - El FR explicita una obligación contenida en su fuente
     - N : N cuando haya atomización; hoy 1 : 1 por construcción del generador
     - La fuente contiene la obligación; no se transforma
     - FR-01.8 → UC-01 paso 8
     - FR-01.6 contiene la ruta de diseño de ADR-0006: eso no se deriva del paso, se **realiza**
     - Catálogo generado (verificador)
   * - ``refines``
     - **Sin uso**
     - Requisito
     - Requisito del mismo tipo y nivel
     - Detalla sin cambiar de tipo
     - 1 : N
     - Se habilita con la atomización
     - — (ningún caso)
     - FR → UC: cambia de nivel, es ``DERIVES_FROM``
     - —
   * - ``realizes``
     - ``REALIZES``
     - Componente, contrato, código
     - UC, FR
     - El diseño hace posible el requisito; de la solución al requisito
     - N : N
     - El componente existe o está declarado como faltante
     - ``RunQueue``, ``WorkerPool``… → UC-03 (tabla ``uc-realization``)
     - Una prueba que pasa: eso es ``VERIFIES``
     - Tabla generada (verificador)
   * - ``verifies``
     - ``VERIFIES``
     - Prueba
     - FR, flujo, criterio
     - La prueba comprueba el comportamiento
     - N : N
     - La prueba falla sin el comportamiento
     - Escenarios de prueba de UC-05 → transiciones de A1, A3 y A7
     - El experimento T33 sobre Windows: aporta evidencia, no protege el comportamiento (``EVIDENCES``)
     - **No se comprueba** (H-07)
   * - ``supports``
     - ``SATISFIES`` y ``EVIDENCES``
     - UC, capacidad; evidencia de un experimento o de una campaña
     - BReq; decisión, flujo, riesgo
     - Contribuir a un requisito superior, o aportar evidencia
     - N : N
     - Separar los dos sentidos
     - UC-06 → BReq-01 (``SATISFIES``); T33 → ADR-0029 (``EVIDENCES``)
     - Usar una sola relación para los dos
     - Matriz descendente; enlaces
   * - ``supersedes``
     - ``SUPERSEDES``
     - ADR, BR, flujo, decisión
     - Su versión anterior
     - Sustituye a otro, que conserva su identificador
     - 1 : 1
     - El sustituido declara su sucesor
     - ADR-0038 → ADR-0005; ADR-0037 → ADR-0015
     - UC-17 frente a UC-13: el modelo de UC dice que UC-17 es una responsabilidad nueva, no la reactivación de UC-13
     - Estados de ADR y reglas retiradas; sin verificador
   * - ``depends_on``
     - ``DEPENDS_ON``
     - UC, unidad, decisión
     - UC, unidad, decisión
     - Uno no se completa sin el otro
     - N : N
     - Sin ciclos entre unidades
     - UC-07 → UC-06 (reanudación); dependencias entre unidades de E3
     - UC-07 «se ejecuta como en UC-03»: reutilizar un comportamiento no es depender de que el otro esté completo
     - Grafo de E3 sin ciclos (verificador)
   * - ``conflicts_with``
     - **Hallazgo, no relación**
     - —
     - —
     - Contradicción que se resuelve y desaparece
     - —
     - Se registra como ``H-n``
     - BR-13 frente a D-16 (identidad del duplicado), registrada como divergencia en UC-03 A1
     - Guardarla como relación estable
     - Registro de hallazgos

**Hallazgo de esta cualificación:** ``DERIVES_FROM`` es hoy 1 : 1 solo porque el generador copia un paso por FR; la semántica es N : N (:ref:`FR, §5.3 <requirements-functional-requirements-53-procedimiento-70>`). La cardinalidad del §1 («N : 1») describe el generador, no la relación, y se corrige aquí: **N : N**.

.. _knowledge-base-traceability-semantic-relations-6-revision-con-los-contratos-individuales:

6. Revisión con los contratos individuales
------------------------------------------

Instrucción ehangor 1.2.0, §70, 2026-11-27. Las doce relaciones de la instrucción ya estaban cualificadas en el §5 con significado, extremos, dirección, cardinalidad, condiciones, ejemplo, contraejemplo y evidencia; aquí solo se corrige lo que los contratos individuales del :ref:`modelo de productos de trabajo <knowledge-base-methodology-work-product-model-19-diferencias-semanticas>` mostraron distinto en los artefactos. **No se añade ninguna relación** y no se crea ninguna para completar una cobertura.

**Correcciones de extremos** (los §1 y §5 ya las recogen):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Relación
     - Antes
     - Lo que muestra el artefacto
     - Ahora
   * - ``SATISFIES``
     - Capacidad → objetivo
     - El :doc:`modelo de capacidades </analysis/capabilities>` declara para cada capacidad un **requisito de negocio** (C02 → BReq-02) y ningún objetivo; la :ref:`trazabilidad <requirements-traceability-2-navegacion-bidireccional>` dice lo mismo
     - Capacidad → BReq. El objetivo se alcanza por ``JUSTIFIES`` objetivo → BReq
   * - ``INFLUENCES``
     - BR → BReq; BR → objetivo
     - Solo la columna «Influido por» de los BReq declara la relación; los objetivos no tienen columna equivalente
     - Solo BR → BReq tiene lugar de declaración; BR → objetivo queda como relación posible sin instancias
   * - ``supports`` → ``EVIDENCES``
     - Origen: experimento
     - El experimento es el procedimiento y la evidencia su resultado (tipos separados en el modelo, §16.4 y §16.5)
     - Origen: la evidencia que el experimento o la campaña producen; ejemplo: ``t33-windows-results-f3e041a.json`` → ADR-0029

**Relaciones sin instancias reales** (se conservan porque su semántica es válida, sin contarlas como cobertura):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Relación
     - Extremos sin instancias
     - Evidencia
   * - ``GENERATES``
     - BReq → UC
     - El catálogo de BReq dice que no generaron ningún UC (§2 del catálogo); las 8 BR desencadenadoras sí generan flujos
   * - ``JUSTIFIES``
     - BReq → UC como declaración propia
     - El catálogo de BReq solo tiene la columna «Satisfecho por» (``SATISFIES`` UC → BReq); la justificación BReq → UC es la lectura inversa del mismo par, no otra declaración, y la matriz descendente la comprueba una sola vez
   * - ``refines``
     - Todos
     - Ya registrado en el §5
   * - Proceso → objetivo
     - Cualquier relación
     - El modelo de procesos no tiene columna de objetivo; su §4 lo registra como brecha (sin medidas de desempeño)

**Tipos nuevos de la población 1.2.0 y relaciones:** el parámetro de regla pertenece a su regla (contención en la tabla de parámetros, no relación entre artefactos); la condición de fallo se **enlaza** desde los flujos, y un enlace no es una relación verificada (§4, regla 3); la hoja de ruta declara ``DEPENDS_ON`` entre horizontes en su columna de dependencia; el plan de iteración, entre unidades (verificada). Ninguno necesita una relación nueva.

.. _knowledge-base-traceability-semantic-relations-7-revision-con-los-contratos-de-la-121:

7. Revisión con los contratos de la 1.2.1
-----------------------------------------

Instrucción ehangor 1.2.1, §42 a §49 (apoyo a la 1.2.0, §70), 2026-11-28. **No se añade ninguna relación.**

**Corrección de extremos:**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Relación
     - Antes
     - Lo que muestra el modelo
     - Ahora
   * - ``SUPERSEDES``
     - Origen: ADR, regla, flujo, decisión
     - La regla común de retirada del :ref:`modelo de productos, §3 <knowledge-base-methodology-work-product-model-3-contratos>` aplica la sustitución con ``SUPERSEDES`` a todo artefacto con identificador, y los contratos la usan para objetivos (§11.1, campo 18), requisitos de stakeholder, SUP y FR (atomización). El catálogo la limitaba a cuatro tipos: contradicción entre dos autoridades del mismo análisis
     - Origen y destino: artefactos del mismo tipo con identificador persistente. Instancias reales: solo ADR («Reemplaza»); BR conserva hoy su identificador al cambiar de significado y no declara la relación (decisión del :ref:`modelo, §27.2 <knowledge-base-methodology-work-product-model-272-identidad-de-una-regla-de-negocio-cuando-cambia-su-significado>`); UC-17 frente a UC-13 sigue siendo el contraejemplo del §5
   * - ``VERIFIES``
     - — (el catálogo era correcto)
     - La plantilla de FR de la 1.2.0 declaraba como ``VERIFIES`` un criterio de aceptación del UC; el criterio es **destino** de ``VERIFIES``, no origen
     - Corregida la plantilla (:ref:`plantilla de FR, §1 <standards-templates-functional-requirement-1-campos-obligatorios>`); el catálogo no cambia

**Tipos nuevos de la 1.2.1 y relaciones:**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Tipo
     - Relaciones
     - Observación
   * - Requisito de stakeholder
     - ``JUSTIFIES`` desde BReq (extremo nuevo de una relación existente); los UC y SUP que lo atienden lo citarían
     - Sin instancias: no se declara hasta que exista su catálogo con un verificador (regla 1 del §2 y :ref:`modelo, §5 <knowledge-base-methodology-work-product-model-5-limites>`)
   * - Supuesto, incidencia, registro de cambios, lección aprendida
     - Ninguna del catálogo: sus filas citan su origen y su destino por texto
     - Una referencia textual no es una relación verificada (§4, regla 3)
   * - Registro de ramas, registro de ejecuciones
     - Ninguna del catálogo: citan SHA, obligaciones y evidencia por referencia
     - Ídem
   * - Obligación
     - Ninguna del catálogo: su evidencia se cita en la columna «Evidencia» de la matriz
     - ``EVIDENCES`` tiene como destino decisiones, flujos y riesgos; extenderla a obligaciones duplicaría la columna que la matriz ya verifica (evidencia no vacía)

**La sustitución de una restricción por una excepción autorizada no es una relación entre artefactos.** Que la restricción «no utilizar subagentes» (1.2.0, §5) quede sustituida por la autorización del Responsable es un cambio de la **vigencia** de una obligación, que se registra en la propia fila de la matriz (:ref:`modelo, §17.7 <knowledge-base-methodology-work-product-model-177-obligacion-de-una-instruccion>`, campo 9), no un ``SUPERSEDES`` entre dos filas: la autorización no es una obligación del mismo tipo con su propio identificador, sino un texto del Responsable.
