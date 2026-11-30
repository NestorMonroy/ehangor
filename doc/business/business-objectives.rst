.. _business-business-objectives:

====================
Objetivos de negocio
====================

:Responsabilidad: registrar qué apuesta ehangor como negocio, qué necesidad justifica cada apuesta, qué resultado esperado persigue, para quién y cómo se sabrá si se logró. Los objetivos están por encima de la jerarquía de requisitos (:ref:`base de conocimiento <knowledge-base-foundations-requirements-hierarchy-4-objetivos-de-negocio-por-encima-de-la-jerarquia>`).
:Estado: todos los objetivos son **candidatos** y **requieren la aprobación del Responsable**. La instrucción ehangor 1.4.0 (§43–§47) los reconcilió con la :doc:`visión 2.0 </product/vision>` y con las :doc:`necesidades </business/stakeholders-and-needs>`: conserva sus identificadores, enunciados y estados; añade su clase (§2), el contrato de cada objetivo (§3), las relaciones con el valor (§4) y los criterios de evaluación (§5). No se inventaron metas ni cifras: donde no hay línea base, la medida figura como **pendiente de cualificación**.
:Fecha: 2026-11-27 (instrucción ehangor 1.0.0, §23); reconciliado el 2026-11-28 (instrucción ehangor 1.4.0); el 2026-11-30 (instrucción ehangor 1.4.3, §56) se corrige la lectura de las necesidades de OBJ-05 en §1 y §3: declaradas por el Responsable, no hipótesis; la demanda externa sigue sin demostrar. Ningún objetivo, medida ni estado cambia.

.. _business-business-objectives-1-catalogo:

1. Catálogo
-----------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Objetivo candidato
     - Medida
     - Fuente
     - Estado
   * - OBJ-01
     - Que los usuarios obtengan contenidos multimedia de forma fiable y desatendida: el trabajo encolado no se pierde por cierres, fallos de red o restricciones de los sitios
     - Criterios de éxito vigentes de la visión: tras cerrar a mitad de una descarga, ``run`` continúa desde lo descargado; cancelar nunca deja procesos auxiliares; una playlist grande no hace crecer la memoria con el número de entradas. Criterios propuestos (trabajo manual; trabajo perdido o repetido): sin línea base (§5)
     - :ref:`Visión, §12 <product-vision-7-criterios-de-exito>`; :ref:`análisis, §1 <requirements-requirements-analysis-1-necesidad-61>`; NEED-01, NEED-02
     - Candidato
   * - OBJ-02
     - Que un usuario sin experiencia técnica tenga el producto listo sin configurar herramientas a mano
     - Criterio de éxito vigente de la visión: sin el entorno de ejecución instalado, el producto queda listo y verificado siguiendo solo la guía de instalación; SUP-U03 (no más de cuatro comandos)
     - :ref:`Visión, §12 <product-vision-7-criterios-de-exito>`; NEED-03
     - Candidato. La obtención de la build multimedia con un comando adicional (ADR-0038) cuenta dentro de ese límite y debe comprobarse en Windows
   * - OBJ-03
     - Llegar a los usuarios de Windows primero y después a los de Android e iOS con un mismo producto
     - Pendiente de cualificación: capacidades esenciales disponibles por contexto (visión, §12); la fuente no fija una medida de alcance
     - :ref:`Modelo de negocio, §2 y §8 <business-business-model-and-case-2-modelo-de-negocio>`; :ref:`visión, §5 <product-vision-2-posicionamiento>`; NEED-08
     - Candidato; depende de D-27 (canales)
   * - OBJ-04
     - Sostener el producto con el modelo comercial aprobado (periodo inicial y modalidades en móviles)
     - Pendiente: el caso de negocio declara beneficios cualitativos y ningún importe
     - :ref:`Modelo de negocio, §3 y §8 <business-business-model-and-case-8-caso-de-negocio>`; NEED-09
     - Candidato; depende de D-25 y D-26
   * - OBJ-05
     - Extender el valor del producto del obtener al organizar y procesar audio, video y texto (transcripción, traducción, subtítulos, voz)
     - Pendiente de cualificación: localización y reutilización, procedencia de los resultados, control de recursos (visión, §12)
     - :doc:`Hoja de ruta </product/product-roadmap>`; :ref:`visión, §1 y §8 <product-vision-4-capacidades-del-producto>`; NEED-04 a NEED-07
     - Candidato; depende de D-28. Sus necesidades están declaradas por el Responsable como dirección (1.4.1, §33); la demanda de usuarios externos no está demostrada (U-01 a U-03)

**Reconciliación con la visión 2.0.** Los cinco objetivos conservan su identidad, su resultado y su estado. El enunciado de OBJ-05 nombraba solo el procesamiento, aunque sus necesidades (NEED-04), la visión (§1, §12) y su requisito de negocio (BReq-06, que incluye las colecciones) cubren también organizar: se añade «organizar» sin cambiar la apuesta. Las fuentes citan ahora la necesidad que justifica cada objetivo, según la :ref:`tabla de relaciones <business-stakeholders-and-needs-6-relaciones>`.

.. _business-business-objectives-2-clases-de-objetivos:

2. Clases de objetivos
----------------------

Un objetivo de negocio apuesta por un resultado de valor; no es una actividad del proyecto ni una decisión de ingeniería (1.4.0, §44).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Qué apuesta
     - Dónde está
     - Ejemplos en ehangor
   * - Resultado del negocio
     - Sostenibilidad y alcance del producto
     - Este catálogo
     - OBJ-04; OBJ-03 (alcance en segmentos)
   * - Resultado del usuario
     - Lo que el Usuario consigue
     - Este catálogo
     - OBJ-01, OBJ-02; OBJ-05 (hipótesis)
   * - Evolución del producto
     - Hacia dónde crece el producto
     - Este catálogo y la :doc:`hoja de ruta </product/product-roadmap>`
     - OBJ-03 (contextos), OBJ-05 (organizar y procesar)
   * - Calidad
     - Cómo de bien debe comportarse el producto
     - :doc:`Especificación suplementaria </requirements/supplementary-specification>`
     - Cancelar sin procesos auxiliares; memoria acotada con playlists grandes. Sirven como criterios de OBJ-01; no son objetivos propios
   * - Gestión del proyecto
     - Cómo se organiza el trabajo
     - :doc:`Gobierno </project-management/governance>` y planes de iteración
     - Validar en la plataforma de destino sin esperas (NEED-12, ADR-0021)
   * - Ingeniería
     - Decisiones que hacen posible la evolución
     - :doc:`Decisiones de arquitectura </architecture/decisions/index>`
     - Un motor y varias interfaces sin duplicar reglas (NEED-10, ADR-0032): apoya OBJ-03, no es un objetivo del negocio
   * - Implementación y documentación
     - Medios del proyecto
     - Normas, herramientas e instrucciones
     - Convertir la documentación a RST, crear verificadores, usar PlantUML: **no son objetivos del negocio del producto**

.. _business-business-objectives-3-contrato-de-cada-objetivo:

3. Contrato de cada objetivo
----------------------------

Campos de la instrucción 1.4.0, §43. «Autoridad» es quien aprueba; «Estado», el estado de aprobación. Las capacidades remiten al :doc:`modelo de capacidades </analysis/capabilities>`.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - OBJ-01 Obtención fiable y desatendida
     - OBJ-02 Producto listo sin configurar
   * - Necesidad
     - NEED-01 (declarada y observada), NEED-02 (observada); restricción de NEED-11
     - NEED-03 (declarada; no comprobada en Windows para ehangor)
   * - Resultado esperado
     - El trabajo pedido termina obtenido o queda conservado con una causa comprensible, sin vigilancia
     - Entorno verificado siguiendo solo la guía de instalación
   * - Interesados beneficiados
     - SH-01 (perfiles P-A, P-B)
     - SH-01; SH-03 (menos soporte de configuración: inferencia)
   * - Valor
     - Tiempo del Usuario y confianza en el producto
     - Acceso al producto sin conocimientos técnicos
   * - Criterios de éxito
     - Los tres criterios vigentes de la visión (§12) y los propuestos «menos trabajo manual» y «continuidad y recuperabilidad», sin línea base (§5). Ninguno verificado para ehangor en Windows
     - Criterio vigente de la visión; SUP-U03. Sin verificar en Windows
   * - Dependencias
     - C01, C03, C05, C07; preservación ante condiciones externas sin implementar; campaña integral en Windows (ADR-0021)
     - C11, C13; obtención reproducible de la build multimedia (ADR-0038)
   * - Riesgos
     - R-06, R-07, R-20, R-21, R-24, R-25
     - R-13 (ejecutables no firmados)
   * - Restricciones
     - No evadir controles, bloqueos ni restricciones geográficas de los sitios (Responsable, 2026-11-26); protección de credenciales (BR-49, NEED-11)
     - Licencia y ubicación de la build multimedia (ADR-0038); plataforma inicial (ADR-0004)
   * - Autoridad
     - Responsable (Gestión del producto)
     - Responsable (Gestión del producto)
   * - Estado
     - Candidato
     - Candidato

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - OBJ-03 Varios contextos con un producto
     - OBJ-04 Sostenibilidad comercial
     - OBJ-05 Organizar y procesar
   * - Necesidad
     - NEED-08 (declarada); se apoya en NEED-10 (ingeniería)
     - NEED-09 (declarada)
     - NEED-04, NEED-05, NEED-06 y NEED-07, declaradas por el Responsable como dirección (1.4.1, §33; reiteradas en la 1.4.3, §2); demanda de usuarios externos: no demostrada (:ref:`interesados y necesidades, §4.1 <business-stakeholders-and-needs-41-direcciones-declaradas-y-validacion-externa>`)
   * - Resultado esperado
     - Las capacidades esenciales disponibles en cada contexto, respetando sus límites
     - Ingresos según el modelo comercial aprobado, sin alterar los datos del Usuario
     - Productos de información derivados, localizables y con procedencia
   * - Interesados beneficiados
     - SH-01 de otros contextos; SH-02
     - SH-02; SH-01 (continuidad del producto: inferencia)
     - SH-01 (perfiles P-C, P-D)
   * - Valor
     - Alcance en nuevos segmentos sin duplicar reglas
     - Sostenibilidad del producto
     - Aprovechamiento del contenido (hipótesis)
   * - Criterios de éxito
     - Capacidades esenciales por contexto: pendiente de cualificación y de D-27
     - Pendiente: ningún importe ni tasa (variables del :ref:`modelo de negocio, §5 <business-business-model-and-case-5-variables-financieras>`)
     - Facilidad de organización, preservación de la información, control de recursos: pendientes (§5)
   * - Dependencias
     - H2 a H4; C10 y las capacidades esenciales por contexto; viabilidad móvil
     - D-25, D-26, D-27; C18; canales (SH-05)
     - D-28; C04, C09, C16, C17; validación de la demanda (U-01 a U-03); procesamiento local viable (U-04)
   * - Riesgos
     - R-31, R-33, R-34 a R-36
     - R-34 a R-36, R-40, R-41; U-05
     - R-37 a R-39, R-42
   * - Restricciones
     - Interfaces no idénticas por contexto; iOS sin procesos; Android con segundo plano limitado
     - Decisiones comerciales aprobadas (:ref:`modelo de negocio, §3 <business-business-model-and-case-3-modelo-comercial-aprobado>`); preservación (BR-54)
     - Clonación de voz fuera del dominio; licencias de modelos; privacidad (BR-49)
   * - Autoridad
     - Responsable (Gestión del producto; Publicación para los canales)
     - Responsable (Estrategia de negocio y Gestión del producto)
     - Responsable (Gestión del producto; alcance de la IA en D-28)
   * - Estado
     - Candidato
     - Candidato
     - Candidato

.. _business-business-objectives-4-del-objetivo-al-valor:

4. Del objetivo al valor
------------------------

Una capacidad no genera valor por existir (1.4.0, §45): el valor se materializa solo si se cumplen las condiciones de la última columna. «Resultado esperado» designa el *outcome* de PMBOK, distinto del resultado (archivo o información) que produce un job (BR-29).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Objetivo
     - Capacidades
     - Resultado esperado
     - Beneficio
     - Interesado
     - Valor
     - Condiciones de materialización
   * - OBJ-01
     - C01, C03, C05, C07
     - El trabajo termina o queda conservado sin vigilancia
     - Menos seguimiento y reintentos manuales
     - SH-01
     - Tiempo y confianza
     - Preservación ante condiciones externas y de almacenamiento implementada; defectos R-24 y R-25 resueltos; validación en Windows superada; sitios que no cierren el acceso de forma general (R-07, R-20)
   * - OBJ-02
     - C11, C13
     - Entorno verificado siguiendo solo la guía
     - Acceso sin conocimientos técnicos
     - SH-01
     - Más usuarios capaces de usarlo
     - Guía comprobada en Windows; ejecutables no bloqueados por el sistema (R-13)
   * - OBJ-03
     - C10 y las capacidades esenciales por contexto
     - Capacidades esenciales en cada contexto
     - Alcance sin duplicar reglas
     - SH-01, SH-02
     - Mercado y coste de evolución
     - Viabilidad móvil cualificada (R-31, R-33); canales decididos (D-27) y aceptados por sus políticas (SH-05)
   * - OBJ-04
     - C18
     - Ingresos según el modelo aprobado
     - Continuidad del producto
     - SH-02
     - Sostenibilidad
     - D-25 a D-27 resueltas; usuarios en los segmentos móviles (depende de OBJ-03); políticas de canal cumplidas (R-40, R-41); preservación de datos (BR-54)
   * - OBJ-05
     - C04, C09, C16, C17
     - Información derivada, localizable y con procedencia
     - Menos herramientas y pasos manuales (hipótesis)
     - SH-01
     - Aprovechamiento del contenido (hipótesis)
     - Demanda validada o asumida expresamente por el Responsable (U-01 a U-03); recursos suficientes en los equipos del Usuario o alternativa elegida (U-04, D-28); licencias de modelos compatibles (R-37); contratos de identidad y procedencia definidos antes (:doc:`hoja de ruta, §5 </product/product-roadmap>`)

.. _business-business-objectives-5-criterios-de-evaluacion:

5. Criterios de evaluación
--------------------------

Posibles criterios (1.4.0, §46). **Ninguno tiene línea base ni valor objetivo**: no se inventan porcentajes ni métricas comerciales. Cada medida se cualifica cuando exista la evidencia indicada.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dimensión
     - Qué se observaría
     - Objetivo
     - Línea base
     - Evidencia que la permitiría
   * - Reducción del trabajo manual
     - Intervenciones necesarias para completar un lote con condiciones externas
     - OBJ-01
     - Pendiente; la campaña T42 da un caso (8 jobs fallidos por red), no una medida
     - Campaña integral en Windows con un procedimiento repetible
   * - Continuidad
     - Trabajo que continúa tras un cierre sin repetir lo obtenido
     - OBJ-01
     - Criterio vigente de la visión; probado en Linux, no en Windows
     - Campaña integral en Windows
   * - Recuperabilidad
     - Trabajo perdido o repetido tras cortes, restricciones y fallos de almacenamiento
     - OBJ-01
     - Pendiente; no existe estado de espera ante condiciones externas
     - Implementación de la preservación ante condiciones externas y su validación
   * - Facilidad de organización
     - Posibilidad de localizar y reutilizar un contenido y sus resultados
     - OBJ-05
     - Pendiente del modelo de organización (NEED-04)
     - Modelo conceptual cualificado; evidencia de usuarios (U-01)
   * - Preservación de la información
     - Resultados que conservan su procedencia; datos intactos tras transiciones comerciales y de versión
     - OBJ-05, OBJ-04
     - Pendiente; BR-54 y BR-55 sin implementar
     - Pruebas de las reglas al implementarlas
   * - Aprovechamiento del contenido
     - Productos de información obtenidos a partir de lo descargado
     - OBJ-05
     - No existe ninguna capacidad de procesamiento
     - Uso observado tras H5 (U-02)
   * - Control de recursos
     - Posibilidad de elegir dónde se procesa y cuánto recurso se usa
     - OBJ-05; OBJ-01 para la obtención (C09)
     - Pendiente (D-28; SUP-P04, SUP-P07 y SUP-P08 pendientes de medición; SUP-P10 propuesto)
     - Cualificación en los equipos de destino (R-39)
   * - Interoperabilidad
     - Uso de las operaciones desde otros programas sin interpretar texto
     - OBJ-03
     - Sin implementar (SUP-I01)
     - Implementación del contrato estructurado
   * - Resultados obtenidos
     - Parte de lo pedido que termina obtenida o con una causa comprensible
     - OBJ-01
     - Pendiente
     - Registro de jobs de una campaña real; no hay datos de usuarios

.. _business-business-objectives-6-relacion-con-la-propuesta-de-valor:

6. Relación con la propuesta de valor y el modelo comercial
-----------------------------------------------------------

La **propuesta de valor** y el **modelo comercial** aprobados están en el :doc:`modelo de negocio </business/business-model-and-case>` (§2, §2.1 y §3). No se duplican aquí: los objetivos son las apuestas que esa propuesta y ese modelo persiguen.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Objetivo
     - Elemento del modelo de negocio
     - Requisitos de negocio que lo aterrizan
   * - OBJ-01
     - Propuesta de valor: obtener y conservar de forma persistente y recuperable
     - BReq-01, BReq-02, BReq-07
   * - OBJ-02
     - Segmento: usuarios de Windows, incluidos equipos modestos
     - BReq-03
   * - OBJ-03
     - Segmentos y canales
     - BReq-04
   * - OBJ-04
     - Ingresos y costes
     - BReq-05
   * - OBJ-05
     - Propuesta de valor: organizar y aprovechar (horizonte futuro)
     - BReq-06

La columna de requisitos de negocio refleja la columna «Justificado por» del :doc:`catálogo de BReq </requirements/business-requirements>`, que es su autoridad; BReq-07 figuraba ya justificado por OBJ-01 y faltaba en esta tabla.

7. Aprobación pendiente
-----------------------

Ningún objetivo cambia el alcance aceptado ni autoriza trabajo. Al aprobarlos, el Responsable decide para cada uno: su enunciado, su medida y su horizonte de revisión. Hasta entonces, los requisitos de negocio que los aterrizan son también candidatos.

.. _business-business-objectives-8-hallazgos:

8. Hallazgos de la reconciliación
---------------------------------

- **NEED-07 sin objetivo propio.** La :ref:`tabla de relaciones <business-stakeholders-and-needs-6-relaciones>` la asigna solo a OBJ-05, pero la administración de recursos de la obtención (C09: SUP-P01 a SUP-P09) pertenece al horizonte H1 y sirve a OBJ-01. *Propuesta* para el Responsable: relacionar NEED-07 también con OBJ-01, o aprobar un objetivo de calidad propio para el control de recursos, privacidad y permanencia de los datos. No se crea aquí ningún ``OBJ`` nuevo: la necesidad está «declarada como dirección» y la preferencia de los usuarios es hipótesis.
- **BReq-07 justificado por OBJ-01.** Proteger credenciales y privacidad restringe a todos los objetivos más que ser una apuesta de OBJ-01; la relación se conserva (su autoridad es el catálogo de BReq) y se registra la observación.
- **NEED-12** es una necesidad del proyecto: no justifica un objetivo del negocio (§2).
- **Ningún criterio de éxito está verificado para ehangor en Windows** (visión, §12); el tercer criterio vigente depende de R-06 (abierto).
