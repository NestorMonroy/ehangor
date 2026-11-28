.. _knowledge-base-methodology-framework-integration:

=====================
Integración de marcos
=====================

:Responsabilidad: decir qué aporta cada marco a ehangor, dónde se aplica, con qué fuente y con qué límites.
:Estado: vigente desde la instrucción ehangor 1.0.0 (§18); ampliado en la 1.1.0 (§20 a §25) con la cualificación de las fuentes (§5), la clasificación de las prácticas (§6) y los aportes de cada marco a un producto existente (§7 a §11), y en la 1.1.1 (§25 a §29) con el ciclo de vida de requisitos de BABOK (§12), la gestión de configuración de PMBOK 8 (§13), la Parte II de *UML en 24 horas* con inspección visual (§14) y el contrato de cada práctica integrada (§15); en la 1.2.0 (§19, §20 y §101), con la naturaleza de referencia de los marcos y su incorporación (§16).
:Relación: reparte la autoridad metodológica igual que el :ref:`gobierno, §1 <project-management-governance-1-fuentes-y-division-de-responsabilidades-metodologicas>`; este documento añade la fuente concreta de cada marco y su aplicación.

1. Marcos y aplicación
----------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Marco
     - Aporta
     - Se aplica en
     - Fuente disponible en esta instrucción
   * - **BABOK v3**
     - Técnicas de análisis: reglas de negocio (10.9), casos de uso y escenarios (10.47), análisis de decisiones (10.16), modelado de decisiones (10.17), descomposición funcional (10.22), criterios de aceptación (10.1), priorización (10.33), análisis de procesos, del que el mapa de flujo de valor es uno de los métodos (10.34), causa raíz (10.40), verificación de requisitos (7.2)
     - Catálogo de reglas, especificaciones de UC, análisis de requisitos, :doc:`clasificación de requisitos </requirements/requirements-classification>`
     - Copia entregada por el Responsable (``BABOK_Guide_v3.pdf``). En esta instrucción se comprobó el texto de 10.9: una regla es una directiva específica y comprobable, declarativa y atómica, separada del proceso que restringe
   * - **PMBOK 8**
     - Sistema de entrega de valor (Estándar, sección 2), dominios de desempeño, adaptación (*tailoring*), consideraciones de gestión del producto (Guía, 2.3)
     - :doc:`Gobierno </project-management/governance>`, :doc:`riesgos </project-management/risk-list>`, :doc:`modelo de negocio </business/business-model-and-case>`, :doc:`plan de continuidad </project-management/continuity-plan>`
     - Copia entregada (``pmp-8th.pdf``, texto extraído). Se comprobó que contiene la sección «A System for Value Delivery», la 2.3 «Product Management Considerations» y una mención de los OKR como parámetro para comprobar la contribución a los objetivos de negocio
   * - **RUP**
     - Fases e iteraciones, disciplinas (requisitos, análisis y diseño, implementación, pruebas, despliegue), caso de desarrollo, casos de uso como hilo conductor
     - :doc:`Caso de desarrollo </engineering/development-case>`, planes de iteración, diseño
     - Sin texto fuente en el entorno. La adaptación es la del caso de desarrollo del predecesor, que ehangor conserva
   * - **UML**
     - Notación de los modelos: casos de uso, clases, estados, secuencias, actividades, componentes, despliegue
     - Diagramas de :doc:`arquitectura </architecture/index>` y del :doc:`análisis </analysis/index>`
     - Copia OCR de *UML en 24 horas* (383 páginas, entregada en esta instrucción). El nombre del autor no es legible en la copia; ``kaupamex-docs`` la atribuye a Schmuller (declaración de la referencia, no comprobada)
   * - **GRAPPLE**
     - Proceso de desarrollo guiado por UML en cinco segmentos
     - :doc:`GRAPPLE </knowledge-base/methodology/grapple>` y la organización de los modelos de análisis
     - La misma copia, Hora 15
   * - **Clean Code**
     - Principios, prácticas y nombres
     - Código (Ruff, mypy, import-linter), :ref:`diseño, Parte 3, §3 <architecture-03-target-architecture-and-evolution-3-cualificacion-de-clean-code-y-naming-principles>`
     - :doc:`Material de referencia </knowledge-base/references/index>`, obligatorio por ADR-0011 y distribuido por ADR-0025
   * - **Kruchten 4+1**
     - Vistas lógica, de proceso, de desarrollo y física, unidas por los escenarios
     - Organización de la :doc:`clasificación de la arquitectura </architecture/architecture-classification>`
     - Sin texto fuente. Se usa solo el nombre de las vistas, que es conocimiento general; ninguna afirmación depende de detalles del libro
   * - **Rozanski y Woods**
     - Perspectivas transversales a las vistas (seguridad, rendimiento, disponibilidad, evolución…)
     - Correspondencia de los SUP con perspectivas en la :ref:`clasificación de requisitos <requirements-requirements-classification-3-requisitos-suplementarios>`
     - Sin texto fuente; igual que Kruchten

2. Cómo se combinan
-------------------

- **Negocio y producto (PMBOK, gestión del producto):** objetivos, caso de negocio y hoja de ruta sobreviven a las iteraciones.
- **Requisitos (BABOK con la jerarquía de la** :doc:`base de conocimiento </knowledge-base/foundations/requirements-hierarchy>`\ **):** BR, BReq, UC, FR y SUP, con las :doc:`relaciones semánticas </knowledge-base/traceability/semantic-relations>`.
- **Análisis y diseño (RUP, UML, GRAPPLE):** los modelos de análisis (contexto, actores, procesos, dominio, estados, interacciones) alimentan el diseño. El diseño implementado y el objetivo se separan.
- **Construcción (Clean Code, caso de desarrollo):** TDD, verificaciones con stop-on-error, hooks.
- **Arquitectura (Kruchten, Rozanski y Woods):** los escenarios son los casos de uso; las perspectivas se expresan como SUP y se verifican como cualquier requisito.

.. _knowledge-base-methodology-framework-integration-3-decisiones-de-adaptacion:

3. Decisiones de adaptación
---------------------------

- **No se crea un metamodelo nuevo.** Los artefactos existentes (catálogos, especificaciones, ADR, matrices) ya tienen identificadores y verificadores; la integración añade relaciones y clasificaciones, no formatos paralelos.
- **Las vistas de Kruchten no se reorganizan en carpetas.** ``kaupamex-docs`` organiza su arquitectura en siete «vistas» bajo el título 4+1, mezclando niveles C4 (contexto, sistema) con las vistas de Kruchten. ehangor no copia esa organización: clasifica el conocimiento arquitectónico por estado (implementado, propuesto…) y declara a qué vista corresponde cada parte.
- **PMBOK 7 frente a PMBOK 8.** La síntesis de ``kaupamex-docs`` es de PMBOK 7; ehangor usa PMBOK 8, que es la copia entregada. Donde la referencia dice que PMBOK no define la distinción entre proceso y procedimiento, la afirmación es sobre PMBOK 7 y no se trasladó a PMBOK 8 sin comprobarla.

.. _knowledge-base-methodology-framework-integration-4-limites-de-las-fuentes:

4. Límites de las fuentes
-------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Fuente
     - Límite
     - Consecuencia
   * - RUP
     - Sin texto en el entorno
     - No se citan secciones de RUP; se usa la adaptación ya aprobada del caso de desarrollo
   * - Kruchten 4+1, Rozanski y Woods
     - Sin texto en el entorno
     - Solo se usan como vocabulario de organización
   * - *UML en 24 horas*
     - Copia OCR con autor ilegible
     - Se cita por título y por la copia entregada; las figuras no se reproducen
   * - BABOK v3 y PMBOK 8
     - Copias entregadas, en inglés
     - Se parafrasean; los conteos de términos se hacen sobre texto extraído, nunca sobre el binario del PDF

.. _knowledge-base-methodology-framework-integration-5-cualificacion-de-las-fuentes-110-20:

5. Cualificación de las fuentes (1.1.0, §20)
--------------------------------------------

Clases: **primaria consultada** (texto de la fuente leído en este entorno), **secundaria consultada** (síntesis de otro autor leída en este entorno), **referencia indirecta** (citada por otra fuente, sin leerla), **conocimiento documentado** (registrado antes en ehangor, sin volver a la fuente), **no disponible**.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Marco
     - Clase
     - Copia y comprobación en la 1.1.0
   * - BABOK v3
     - Primaria consultada
     - ``BABOK_Guide_v3.pdf`` entregado; texto extraído de 23 915 líneas. Se comprobaron en el texto los encabezados de las secciones citadas en el §7 y en el §1
   * - PMBOK 8
     - Primaria consultada
     - ``pmp-8th.pdf`` entregado; texto extraído de 20 814 líneas. Se comprobaron los encabezados citados en el §8
   * - *UML en 24 horas* (incluye GRAPPLE, Hora 15)
     - Primaria consultada, en copia OCR
     - ``UMLen24hs--.pdf`` entregado; texto OCR. GRAPPLE aparece desde la línea 7 678 del texto, dentro de la Hora 15. Autor ilegible en la copia
   * - GRAPPLE
     - Primaria consultada (capítulo del libro anterior)
     - Ídem
   * - UML (especificación)
     - No disponible
     - Se usa la notación según el libro anterior
   * - RUP
     - No disponible
     - Solo la adaptación del caso de desarrollo (conocimiento documentado)
   * - BPM CBOK
     - Secundaria consultada
     - Síntesis de ``kaupamex-docs``, ``source/base-cognitiva/bpm/`` (26 archivos), solo inventariada y muestreada
   * - Modelado de negocios (BPMN)
     - Secundaria consultada
     - ``kaupamex-docs``, ``source/base-cognitiva/modelado-negocios/`` (7 archivos), inventariada
   * - COSMIC
     - Primaria consultada, por medio de la referencia
     - Corpus de texto de publicaciones de COSMIC en ``kaupamex-docs``, ``source/base-cognitiva/cosmic/`` (13 ``.txt``). Se leyeron las definiciones del manual de medición en español (``cosmicv402.txt``, cuya versión impresa es ilegible en la extracción) y el encabezado de la guía de dimensionamiento temprano (2020)
   * - Clean Code
     - Secundaria consultada
     - Guías y principios de nombres en :doc:`referencias </knowledge-base/references/index>` (material entregado, ADR-0011)
   * - Kruchten 4+1
     - No disponible
     - Solo los nombres de las vistas (conocimiento general)
   * - Rozanski y Woods
     - No disponible
     - Solo la idea de perspectivas transversales (conocimiento general)

Ninguna cita, página, capítulo ni definición de este documento procede de una fuente no disponible.

.. _knowledge-base-methodology-framework-integration-6-clasificacion-de-las-practicas-100-18:

6. Clasificación de las prácticas (1.0.0, §18)
----------------------------------------------

La instrucción 1.0.0 pedía clasificar las prácticas en obligatorias, recomendadas, opcionales, condicionadas, no aplicables y pendientes de cualificación. No se había hecho (hallazgo H-17); se hace aquí para las prácticas que ehangor ya aplica o considera.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Práctica
     - Marco
     - Clase
     - Condición o motivo
   * - Análisis de reglas con tipo y modalidad
     - BABOK 10.9; FND_02
     - Obligatoria
     - Toda BR nueva
   * - Casos de uso con flujos y estado explícito por flujo
     - BABOK 10.47
     - Obligatoria
     - Verificada por ``check_requirements_model.py``
   * - Criterios de aceptación por UC
     - BABOK 10.1
     - Obligatoria
     - —
   * - Trazabilidad declarada (BReq, proceso, capacidad por UC)
     - BABOK 5.1
     - Obligatoria
     - Verificada
   * - Verificación de requisitos
     - BABOK 7.2
     - Obligatoria
     - Criterios de :ref:`FR <requirements-functional-requirements-4-cualificacion-preliminar-110>`
   * - Análisis del estado actual antes del futuro
     - BABOK 6.1 y 6.2
     - Obligatoria
     - ehangor tiene predecesor y código implementado
   * - Priorización
     - BABOK 10.33
     - Recomendada
     - Al planificar unidades
   * - Análisis de decisiones y modelado de decisiones
     - BABOK 10.16 y 10.17
     - Condicionada
     - Decisiones con varias alternativas (D-25 a D-28)
   * - Análisis de procesos y mapa de flujo de valor
     - BABOK 10.34
     - Opcional
     - Usado una vez (validación)
   * - Causa raíz
     - BABOK 10.40
     - Condicionada
     - Defectos y lecciones (:ref:`verificación, §6 <quality-verification-model-6-lecciones-aprendidas-y-controles>`)
   * - Modelado de estados
     - BABOK 10.44; UML
     - Obligatoria donde hay ciclo de vida
     - Brechas G-01 a G-03
   * - Adaptación (*tailoring*) del proceso
     - PMBOK 8, Guía 2.1.7
     - Obligatoria
     - Caso de desarrollo
   * - Gestión del conocimiento del proyecto
     - PMBOK 8, Guía 2.1.6.6
     - Obligatoria
     - Base de conocimiento y registro de hallazgos
   * - Evaluación e implementación de cambios
     - PMBOK 8, Guía 2.1.6.8
     - Obligatoria
     - Cambios de requisitos solo con aprobación
   * - Validación del alcance
     - PMBOK 8, Guía 2.2
     - Obligatoria al cerrar una iteración
     - Planes de iteración
   * - Dimensionamiento funcional COSMIC
     - COSMIC
     - Pendiente de cualificación
     - Requiere FR atómicos (§10)
   * - GRAPPLE como organización de actividades
     - *UML en 24 horas*, Hora 15
     - Recomendada
     - Iterativa, sin cascada
   * - Diagramas de componentes, distribución y patrones
     - UML
     - No aplicable ahora
     - La arquitectura objetivo está fuera de alcance (instrucción 1.1.0, §23)
   * - BPMN
     - Modelado de negocios
     - Opcional
     - Los procesos se modelan con diagramas de actividades
   * - PlantUML para modelos UML formales
     - —
     - Pendiente de cualificación
     - :ref:`Estrategia documental, §6 <engineering-documentation-strategy-6-sphinx-plantuml-y-mermaid>`

.. _knowledge-base-methodology-framework-integration-7-babok-v3-para-un-producto-existente-21:

7. BABOK v3 para un producto existente (§21)
--------------------------------------------

ehangor no es *greenfield*: tiene predecesor, 41 UC especificados y código implementado para 10. BABOK aporta técnicas que parten de lo que existe:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Área
     - Sección de BABOK (comprobada en el texto)
     - Aplicación en ehangor
   * - Planificación del análisis
     - 3.1 Plan Business Analysis Approach; 3.4 Plan Business Analysis Information Management
     - El caso de desarrollo y la base de conocimiento; cómo se guardan y versionan los artefactos
   * - Interesados
     - 3.2 Plan Stakeholder Engagement
     - Interesados de la visión; su cualificación está en la fase 1.4.0
   * - Necesidades y estrategia
     - 6.1 Analyze Current State; 6.2 Define Future State; 6.3 Assess Risks; 6.4 Define Change Strategy
     - Estado actual: predecesor, código y pruebas; estado futuro: horizontes H1 a H9; riesgos; estrategia de cambio por unidades
   * - Elicitación
     - 4.1 Prepare for Elicitation; 4.3 Confirm Elicitation Results
     - Las instrucciones del Responsable son la fuente principal; la confirmación es su aprobación de lo propuesto
   * - Requisitos y diseños
     - 7.1 Specify and Model Requirements; 7.2 Verify Requirements; 7.3 Validate Requirements; 7.5 Define Design Options
     - Especificaciones de UC; verificadores; aprobación; opciones de diseño solo en ADR
   * - Ciclo de vida
     - 5 Requirements Life Cycle Management: 5.1 Trace, 5.2 Maintain, 5.3 Prioritize, 5.4 Assess Requirements Changes
     - Trazabilidad declarada y verificada; identificadores estables; plan de E3; evaluación de cambios antes de aprobar
   * - Evaluación de soluciones
     - 8.1 Measure Solution Performance; 8.3 Assess Solution Limitations
     - Experimentos y campañas de validación
   * - Técnicas para lo existente
     - 10.18 Document Analysis; 10.24 Interface Analysis; 10.34 Process Analysis; 10.15 Data Modelling; 10.44 State Modelling
     - Análisis del predecesor y de las referencias; contratos públicos; procesos; modelo de datos; estados
   * - Perspectivas
     - 11.3 The Information Technology Perspective; 11.1 The Agile Perspective
     - ehangor es un producto de software con iteraciones delimitadas por alcance
   * - Cualificación del conocimiento
     - 7.2 y 10.18
     - Distinguir lo leído de lo inferido (:doc:`investigación externa </knowledge-base/methodology/external-research>`)

.. _knowledge-base-methodology-framework-integration-8-pmbok-8-22:

8. PMBOK 8 (§22)
----------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Práctica
     - Sección (comprobada en el texto)
     - Aplicación
   * - Entrega de valor
     - Estándar, «A System for Value Delivery»; 2.1.1 Value Delivery Components
     - Objetivos de negocio por encima de la jerarquía
   * - Gobierno
     - Guía, 2.1 Governance Performance Domain; 2.1.2 Project Governance Models
     - :doc:`Gobierno </project-management/governance>`
   * - Alcance
     - 2.2 Scope Performance Domain (incluye la validación del alcance)
     - Modelo de casos de uso, hoja de ruta, plan de E3
   * - Planificación
     - 2.3 Schedule Performance Domain
     - Iteraciones delimitadas por alcance (ADR-0023)
   * - Adaptación
     - 2.1.7 Tailoring Considerations
     - Caso de desarrollo
   * - Interesados
     - 2.5 Stakeholders Performance Domain
     - Visión, actores
   * - Riesgos
     - 2.7 Risk Performance Domain
     - Lista de riesgos
   * - Calidad
     - 2.1.6.5 Manage Quality Assurance; principio 3.5 «Embed Quality Into Processes and Deliverables»
     - Gates, verificadores y pruebas negativas
   * - Cambios
     - 2.1.6.8 Assess and Implement Changes
     - Solicitudes y aprobación
   * - Conocimiento y continuidad
     - 2.1.6.6 Manage Project Knowledge; 2.1.6.9 Close Project or Phase
     - Base de conocimiento; informes de cierre de cada instrucción
   * - Producto
     - 2.3 Product Management Considerations (del Estándar)
     - Hoja de ruta y horizontes

**Niveles de autoridad**, que no se confunden:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Nivel
     - Qué decide
     - Dónde
   * - Negocio
     - Objetivos, modelo comercial
     - Responsable; ``business/``
   * - Producto
     - Alcance, horizontes, UC aceptados
     - Responsable; ``product/``, modelo de casos de uso
   * - Proyecto
     - Instrucciones, gobierno, riesgos
     - Responsable; ``project-management/``
   * - Versión
     - Qué entra en una publicación
     - Hoja de ruta
   * - Iteración
     - Unidades de trabajo (E1, E2, E3)
     - Planes de iteración
   * - Paquete de trabajo
     - Una unidad (U1…U16)
     - Plan de E3

Las actividades del proyecto (escribir un documento, ejecutar un gate) no se convierten en requisitos funcionales del producto.

.. _knowledge-base-methodology-framework-integration-9-uml-grapple-y-modelado-de-negocios-23:

9. UML, GRAPPLE y modelado de negocios (§23)
--------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Modelo
     - Responsabilidad
     - En ehangor
   * - De negocio
     - Cómo opera y gana valor el negocio
     - ``business/``, procesos P1 a P6
   * - De análisis
     - Qué debe hacer el sistema, sin decidir cómo
     - ``analysis/``, UC
   * - Conceptual
     - Conceptos y relaciones del dominio
     - Modelo conceptual, vocabulario
   * - De comportamiento
     - Estados e interacciones observables
     - Modelos de comportamiento
   * - De realización
     - Qué parte de la solución realiza cada UC
     - Tabla de realización
   * - De diseño
     - Cómo se construye
     - Diseño, Partes 1 y 2
   * - De arquitectura
     - Estructura y vistas
     - Clasificación de la arquitectura
   * - De distribución
     - Dónde se ejecuta
     - Plataformas por horizonte; sin modelo nuevo

GRAPPLE se usa para ordenar actividades de análisis de forma iterativa (:doc:`GRAPPLE </knowledge-base/methodology/grapple>`). Las figuras del libro no se reproducen; los diagramas de componentes, distribución y patrones de diseño no se usan para comprometer la arquitectura futura.

.. _knowledge-base-methodology-framework-integration-10-cosmic-24:

10. COSMIC (§24)
----------------

Conceptos comprobados en el manual de medición en español del corpus: **proceso funcional** (341 apariciones en el texto), **usuario funcional** (con su «DEFINICIÓN», línea 1 144), **frontera** (con su «DEFINICIÓN», línea 1 234), **grupo de datos**, **movimiento de datos** (Entrada, Salida, Lectura y Escritura) y **alcance** de la medición.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Concepto
     - Correspondencia candidata en ehangor
     - Condición
   * - Usuario funcional
     - Actores (User, Programa cliente, Media site, Temporizador…)
     - Los actores del proyecto no cuentan
   * - Frontera
     - Contexto del sistema
     - Ya existe
   * - Proceso funcional
     - Un UC o un flujo, según el evento desencadenante
     - Requiere decidir la granularidad
   * - Grupo de datos
     - Conceptos del modelo conceptual
     - Ya existe
   * - Movimiento de datos
     - Pasos del sistema que leen, escriben o intercambian datos
     - Requiere FR atómicos
   * - Alcance de medición
     - Por horizonte o por versión
     - Decisión de producto

**Estado:** ``DEFER``. No se mide ahora: los FR son de paso, no atómicos, y medir sobre ellos daría un tamaño sin significado. La cantidad de documentos no sustituye al tamaño funcional.

.. _knowledge-base-methodology-framework-integration-11-clean-code-y-fundamentos-arquitectonicos-25:

11. Clean Code y fundamentos arquitectónicos (§25)
--------------------------------------------------

Se preservan las aportaciones de Clean Code ya aplicadas: nombres que describen la responsabilidad, responsabilidad única, cohesión, separación conceptual por componentes (import-linter), contratos públicos y verificabilidad (TDD, mypy estricto). Kruchten 4+1 y Rozanski y Woods quedan como **conocimiento para la cualificación arquitectónica posterior**: solo se usan para clasificar la arquitectura implementada, nunca para diseñar la objetivo.

.. _knowledge-base-methodology-framework-integration-12-babok-v3-ciclo-de-vida-de-los-requisitos-111-26:

12. BABOK v3: ciclo de vida de los requisitos (1.1.1, §26)
----------------------------------------------------------

**Disponibilidad comprobada el 2026-11-27:** la copia entregada y su texto extraído siguen en el entorno. Se leyeron el propósito, la descripción y los elementos de las cinco tareas del capítulo 5; de los capítulos 3, 4, 6, 7 y 8, los encabezados de sus tareas (§7). **No se leyó la obra completa.**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Tarea (sección)
     - Lo que establece (paráfrasis)
     - Aplicación al mantenimiento en ehangor
   * - 5.1 Trace Requirements
     - Alinear requisitos y diseños de distintos niveles y gestionar el efecto de un cambio en los relacionados. Relaciones: *Derive*, *Depends* (con *Necessity* y *Effort*), *Satisfy* (elemento de implementación → requisito) y *Validate* (requisito → caso de prueba). Advierte equilibrar el número de tipos de relación con su beneficio
     - Correspondencia con ``DERIVES_FROM``, ``DEPENDS_ON``, ``REALIZES`` y ``VERIFIES`` (:ref:`relaciones, §5 <knowledge-base-traceability-semantic-relations-5-cualificacion-de-las-relaciones-111>`); un repositorio de trazabilidad: las tablas generadas
   * - 5.2 Maintain Requirements
     - Mantener requisitos y diseños exactos a lo largo de su ciclo; mantener sus atributos; reutilizarlos
     - Identificadores estables, atributos (estado, origen) en el artefacto canónico, sin copias
   * - 5.3 Prioritize Requirements
     - Priorizar según criterios
     - Plan de E3 (prioridad por unidad)
   * - 5.4 Assess Requirements Changes
     - Formalidad de la evaluación; análisis de impacto por beneficio, coste, impacto, plazo y urgencia; resolución del impacto
     - Toda solicitud de cambio ``S-n`` que toque requisitos lleva su análisis de impacto antes de aprobarse; una revisión de una instrucción operativa **no** es una revisión de cada requisito
   * - 5.5 Approve Requirements
     - Obtener acuerdo y aprobación para continuar: roles, gestión de conflictos, consenso, registrar y comunicar la aprobación
     - La aprobación es del Responsable y se registra en el catálogo del artefacto; un commit publicado no es una aprobación (:doc:`gestión de configuración </standards/configuration-management>`)

**Mantenimiento por tipo de elemento:**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Práctica BABOK
     - En ehangor
   * - Requisitos
     - 5.2, 5.4, 5.5
     - Catálogos con identificador y estado; cambios por solicitud
   * - Modelos
     - 5.2 (diseños)
     - Documentos de ``analysis/``, revisados al cambiar su origen
   * - Identificadores
     - 5.2
     - Nunca se reutilizan ni se renumeran en masa
   * - Relaciones
     - 5.1
     - Declaradas y verificadas donde hay mecanismo
   * - Estados
     - 5.5
     - Vocabularios fijos; el cambio de estado lo decide su autoridad
   * - Autoridades
     - 5.2
     - Una por producto; los derivados se generan
   * - Solicitudes de cambio
     - 5.4
     - Registro ``S-n`` con impacto
   * - Evidencias
     - 5.5 (registro de la aprobación)
     - Evidencia versionada (:ref:`política de evidencia <quality-verification-model-9-politica-de-evidencia>`)

.. _knowledge-base-methodology-framework-integration-13-pmbok-8-configuracion-cambios-conocimiento-y-cierre-111-27:

13. PMBOK 8: configuración, cambios, conocimiento y cierre (1.1.1, §27)
-----------------------------------------------------------------------

**Disponibilidad comprobada el 2026-11-27.** Se buscaron los términos en las 20 814 líneas del texto extraído y se leyeron sus contextos. Conteos (sin distinguir mayúsculas): *configuration management* 14, *change control* 40, *change request* 55, *knowledge repositor* 12, *organizational process assets* 16, *baseline* 153, *artifact* 45, *risk register* 61, *issue log* 30, *lessons learned register* 43, *final report* 3, *Close Project or Phase* 14, *tailoring* 151.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Concepto
     - Lo que establece PMBOK 8 (paráfrasis del texto leído)
     - Convención que adopta ehangor
   * - Línea base
     - Versión **aprobada** de un producto de trabajo que solo cambia mediante control de cambios formal y sirve de base de comparación (glosario)
     - Una línea base es un commit **más** una aprobación registrada; un commit solo no lo es
   * - Plan de gestión de configuración
     - Procedimientos para seguir los artefactos del proyecto y controlar sus cambios: qué elementos están bajo control de configuración y cómo se registran y comunican sus cambios
     - :doc:`Gestión de configuración </standards/configuration-management>`
   * - Actividades de configuración
     - Identificar los elementos de configuración, registrar e informar su estado, verificarlos y auditarlos
     - Identificación estable, estados, verificadores, auditoría por Git
   * - Gestión de configuración en el plan de requisitos
     - Cómo se inician los cambios, cómo se analiza su impacto, cómo se trazan y comunican, y qué niveles de autorización los aprueban
     - Solicitud ``S-n``, impacto, aprobación del Responsable
   * - Repositorios de conocimiento organizacional
     - Activos de procesos de la organización que se actualizan durante el proyecto; incluyen repositorios de gestión de configuración con las versiones (Estándar, 2.2.4)
     - La base de conocimiento y el repositorio Git
   * - Gestión del conocimiento del proyecto
     - Proceso de gobierno (Guía, 2.1.6.6)
     - Base de conocimiento; lecciones convertidas en controles
   * - Registros
     - Registro de riesgos, registro de incidencias, registro de lecciones aprendidas, registro de cambios
     - Lista de riesgos; registro de hallazgos ``H-n`` (incidencias y lecciones); matriz de cumplimiento
   * - Cierre
     - Cerrar el proyecto o fase (2.1.6.9); el **informe final** resume el desempeño: objetivos de alcance con la evidencia de que se cumplieron los criterios, calidad, validación
     - El cierre de cada instrucción se registra como evidencia de ejecución, no como autoridad del estado vigente
   * - Adaptación
     - Consideraciones de adaptación (2.1.7)
     - Caso de desarrollo

**Lo que PMBOK 8 no establece:** reglas de nombres de archivos. En el texto, ``naming convention`` aparece una sola vez, para no confundir áreas de enfoque con fases, y ``file name``, ``versioning`` y ``numbering`` aparecen cero veces. El estándar de nomenclatura de ehangor es una **convención propia**, no del marco.

**Responsabilidades que no se confunden:**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Concepto
     - Qué es
     - En ehangor
   * - Producto
     - El resultado que se mantiene en el tiempo
     - ehangor, con su hoja de ruta
   * - Proyecto
     - El esfuerzo temporal que produce o cambia el producto
     - El trabajo gobernado por las instrucciones
   * - Fase
     - Agrupación de actividades del ciclo de vida del proyecto
     - Etapa de análisis; E1 a E3
   * - Iteración
     - Ciclo acotado de trabajo
     - E1, E2, E3
   * - Release
     - Publicación de una versión del producto
     - Ninguna todavía (versión 0.1.0, sin etiquetas)
   * - Entregable
     - Resultado verificable que se entrega
     - Los de cada instrucción y unidad
   * - Producto de trabajo
     - Artefacto producido por una actividad
     - :doc:`Modelo de productos de trabajo </knowledge-base/methodology/work-product-model>`
   * - Elemento de configuración
     - Elemento bajo control de cambios
     - Documentos canónicos, código, pruebas, manifiestos

Una **instrucción operativa** no es ninguno de estos ocho: es una solicitud de cambio (``S-n``) que se ejecuta.

.. _knowledge-base-methodology-framework-integration-14-uml-en-24-horas-parte-ii-y-grapple-111-28:

14. *UML en 24 horas*, Parte II, y GRAPPLE (1.1.1, §28)
-------------------------------------------------------

**Fuente:** el PDF entregado (383 páginas). La Parte II empieza en la Hora 16 (página 203 del PDF) con el estudio de caso de un restaurante. **Inspección visual** de las páginas 189–190 (presentación de GRAPPLE), 203–204 (aplicación al caso), 216 (figura 16.6), 232 (figura 17.6), 248 (figura 18.1), 273–274 (casos de uso de la Hora 19) y 287–288 (figuras 20.2 y 20.3): 11 páginas. El resto de la Parte II se leyó por su texto OCR. Las figuras no se reproducen.

**Lo que el libro establece:** GRAPPLE (Guías para la Ingeniería de Aplicaciones Rápidas) es un conjunto de directivas adaptables, no una metodología rígida. Se compone de cinco **segmentos**: recopilación de necesidades, análisis, diseño, desarrollo y distribución. El libro los llama segmentos y no fases precisamente para evitar la idea de que uno debe terminar antes de empezar otro. Cada segmento consta de **acciones**; cada acción produce un **producto de trabajo** y es responsabilidad de un **jugador**.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Actividad (hora)
     - Producto de trabajo
     - Figura inspeccionada
     - Uso en ehangor
   * - Descubrir los procesos del negocio (16)
     - Diagramas de actividades con marcos de responsabilidad por rol
     - 16.6 «Preparación de alimentos»
     - :doc:`Modelo de procesos </analysis/processes>`
   * - Análisis del dominio (17)
     - Diagrama de clases del dominio: clases, asociaciones, **multiplicidades**, clases de asociación, composiciones
     - 17.6 asociaciones de Cliente con multiplicidades
     - :doc:`Modelo conceptual </analysis/domain-model>`; las multiplicidades se declaran donde el dominio las fija
   * - Descubrir los requerimientos del sistema (18)
     - Diagrama de procesos anotado con las responsabilidades del sistema; paquetes de casos de uso por actor
     - 18.1 «Servir a un cliente»
     - Capacidades y UC
   * - Desarrollar los casos de uso (19)
     - Especificación: descripción, conjeturas, condiciones previas y resultantes, pasos, actor beneficiado
     - Casos de la Hora 19
     - Especificaciones de UC (ADR-0014)
   * - Interacciones y estados (20)
     - Diagramas de secuencias por caso de uso; el análisis **refina** los pasos del caso
     - 20.2 y 20.3
     - Modelos de comportamiento
   * - Diseño de interfaz y distribución (21)
     - Pantallas derivadas de los casos; diagrama de distribución
     - No inspeccionadas
     - Fuera de la etapa

**Transición entre análisis y diseño:** en las figuras 20.2 y 20.3 aparecen objetos de la solución (``:GUI``, ``RICO``, ``:BDOrdenes``), y los pasos de los casos de uso de la Hora 19 ya nombran el dispositivo («presiona un botón en la palmtop»). El libro mezcla necesidad y solución en sus casos; ehangor lo toma como **contraejemplo** para la derivación de FR (:ref:`FR, §5 <requirements-functional-requirements-5-procedimiento-de-derivacion-cualificado-111>`).

**Segmentos de GRAPPLE frente a instrucciones operativas:** un segmento agrupa acciones del desarrollo del producto; una instrucción operativa es una solicitud de cambio del Responsable. No hay correspondencia entre la 1.0.0, la 1.1.0 o la 1.1.1 y los segmentos.

.. _knowledge-base-methodology-framework-integration-15-contrato-de-las-practicas-integradas-111-29:

15. Contrato de las prácticas integradas (1.1.1, §29)
-----------------------------------------------------

Cada práctica conserva su fuente y su contrato en un solo lugar. No hay una metodología por marco.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Práctica
     - Fuente
     - Propósito y significado
     - Aplicabilidad y adaptación
     - Producto beneficiado
     - Dependencias
     - Criterio
     - Evidencia
   * - Trazabilidad con tipos de relación limitados
     - BABOK 5.1; FND_04
     - Seguir el efecto de un cambio
     - Obligatoria; solo las relaciones con mecanismo o uso real
     - Matrices, relaciones
     - Identificadores estables
     - Cada UC con BReq, proceso y capacidad
     - Verificador del modelo
   * - Evaluación de cambios con impacto
     - BABOK 5.4; PMBOK 8 (control de cambios)
     - Decidir con el impacto conocido
     - Obligatoria para requisitos aprobados
     - Solicitudes ``S-n``
     - Trazabilidad
     - Impacto escrito antes de aprobar
     - Registro de hallazgos y solicitudes
   * - Aprobación registrada
     - BABOK 5.5; PMBOK 8 (línea base)
     - Saber qué está aprobado
     - Obligatoria
     - Catálogos
     - Autoridad del Responsable
     - Estado de aprobación en el artefacto
     - Catálogos y registro de decisiones
   * - Gestión de configuración
     - PMBOK 8
     - Identidad y control de cambios de los artefactos
     - Obligatoria
     - Todos los documentos canónicos
     - Git
     - Criterios de la :doc:`gestión de configuración </standards/configuration-management>`
     - Historial de Git y verificadores
   * - Lecciones convertidas en controles
     - PMBOK 8 (registro de lecciones); «Formas probadas» de la referencia
     - Prevenir la reincidencia
     - Recomendada
     - Verificadores
     - Hallazgos
     - Control ejecutable o procedimiento
     - Modelo de verificación, §6
   * - Segmentos y acciones de GRAPPLE
     - *UML en 24 horas*, Horas 15–20
     - Ordenar el análisis sin cascada
     - Recomendada
     - Modelos de análisis
     - UML
     - Cada acción con su producto
     - :doc:`GRAPPLE </knowledge-base/methodology/grapple>`
   * - Modelo de dominio con multiplicidades
     - *UML en 24 horas*, Hora 17
     - Fijar las reglas estructurales del dominio
     - Recomendada
     - Modelo conceptual
     - Vocabulario
     - Multiplicidad solo donde el dominio la fija
     - Figura 17.6
   * - Identidad por evento desencadenante
     - COSMIC 5.0, guía de formato de requisitos, §2.2
     - Identificar procesos funcionales sin depender de la posición de un paso
     - Adoptada como criterio para identificadores futuros
     - FR
     - Atomización
     - El identificador no cambia al reordenar pasos
     - :ref:`FR, §6 <requirements-functional-requirements-6-identidad-de-los-requisitos-111>`
   * - Clasificación vigente frente a histórico
     - Referencia, ``clasificacion-documental-por-tipo.rst``
     - Saber qué documento es autoridad
     - Adoptada
     - Documentos
     - Gestión de configuración
     - «¿Sobrevive a la ejecución que lo produjo?»
     - Censo de denominaciones

.. _knowledge-base-methodology-framework-integration-16-naturaleza-de-referencia-de-los-marcos-120-19-20-y-101:

16. Naturaleza de referencia de los marcos (1.2.0, §19, §20 y §101)
-------------------------------------------------------------------

Los marcos de este documento son **referencias**: fuentes de conocimiento, no dependencias instaladas (:ref:`investigación externa, §9 <knowledge-base-methodology-external-research-9-naturaleza-comun-de-las-referencias-120-19>`). Su incorporación sigue el proceso ``Reference → … → Own Work Product`` y sus distinciones (adoptar, adaptar, trasladar, reutilizar, sustituir, conservar, posponer) del :ref:`§10 de la investigación externa <knowledge-base-methodology-external-research-10-proceso-de-incorporacion-de-conocimiento-120-20>`. La clasificación de las prácticas del §6 (obligatoria, recomendada, condicionada…) dice **cuándo** se aplica una práctica ya incorporada; la :doc:`matriz de aplicabilidad </knowledge-base/research/applicability-matrix>` dice **cómo** se incorporó. Son dimensiones distintas.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Marco
     - Incorporación (matriz)
     - Fundamento
   * - BABOK v3, técnicas (§7)
     - ``ADOPT`` (elemento 24)
     - Las técnicas se aplican como las define la guía; las secciones se comprobaron en el texto
   * - PMBOK 8, prácticas (§8)
     - ``ADAPT`` (elemento 25)
     - Se aplican mediante la adaptación del caso de desarrollo; por ejemplo, el dominio de cronograma se aplica como iteraciones delimitadas por alcance (ADR-0023)
   * - GRAPPLE (§14)
     - ``ADAPT`` (elemento 26)
     - Iterativo, sin cascada
   * - COSMIC (§10)
     - ``DEFER`` (elemento 20)
     - Requiere FR atómicos y la decisión de dimensionar
   * - BPM CBOK
     - Corpus como ``REFERENCE``
     - Las síntesis se examinaron; el corpus se consulta para verificar una cita (:doc:`inventario de kaupamex-docs </knowledge-base/research/kaupamex-inventory>`)
   * - PMBOK 7 (``PMBOK7_AC.pdf`` de la referencia)
     - ``REFERENCE``
     - ehangor usa PMBOK 8; la copia de PMBOK 7 solo sirve para comprobar las citas de la síntesis de la referencia (§3). La 1.1.1 la había clasificado ``SUPERSEDE``, que en el vocabulario de la 1.2.0 significa sustituir un mecanismo **propio**
   * - RUP, Kruchten, Rozanski y Woods
     - Sin cambio
     - Fuentes no disponibles (§4 y §5): no se citan capítulos ni contenidos

**Investigación por necesidad (§101):** no se repite una lectura general de los marcos. Cada lectura nueva se vincula a la norma o al producto de trabajo que la necesita; las fronteras de continuación siguen en la :ref:`matriz, §5 <knowledge-base-research-applicability-matrix-5-estado-de-investigacion-y-cobertura-por-fuente-111-82>`.
