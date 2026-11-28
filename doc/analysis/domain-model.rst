.. _analysis-domain-model:

=============================
Modelo conceptual del dominio
=============================

:Responsabilidad: los conceptos del dominio de ehangor —qué representan, qué responsabilidad tienen, cómo se relacionan, qué los restringe y qué necesidades explican—, sin atributos técnicos, tipos, tablas ni clases de implementación. El significado de cada término lo fija el :ref:`diccionario del dominio <analysis-domain-dictionary>`; los cambios de estado, los :ref:`modelos de comportamiento <analysis-behavior-models>`.
:Estado: nuevo en la instrucción ehangor 1.0.0 (§42); **reconstruido en la 1.4.0** (§75 a §87) con la técnica de modelado de conceptos (BABOK v3, 10.11) a partir de la visión 2.0, las necesidades, los procesos, las capacidades, las reglas, los casos de uso, el producto actual y las referencias. Cada concepto tiene contrato y estado de cualificación; los candidatos de la 1.4.0 (§77) se evalúan uno a uno; el diagrama Mermaid se sustituye por tres vistas en PlantUML. Nada de lo nuevo está aprobado: los conceptos cualificados lo están por la evidencia que citan, no por una decisión del Responsable sobre este modelo.

----

.. _analysis-domain-model-1-metodo-y-fuentes:

1. Método y fuentes
-------------------

**Técnica.** Modelado de conceptos (BABOK v3, 10.11, ``/tmp/babok/babok.txt`` l. 11775–11850): el modelo organiza el vocabulario del negocio con definiciones independientes del diseño y libres de sesgos de datos o de implementación, con conceptos sustantivos, conceptos verbales (relaciones con una redacción estándar que las reglas pueden usar) y otras conexiones (categorías, clasificaciones, todo–parte, roles). Se diferencia expresamente de un modelo de datos: no unifica ni simplifica datos.

**Adaptaciones.**

- **GRAPPLE, análisis del dominio** (*UML en 24 horas*, hora 15, ``/tmp/uml24-src/uml24.txt`` l. 7953–7970): se adopta que el análisis «trata de conceptos, no del sistema». **No** se adopta la regla de convertir cada sustantivo en clase y cada verbo en operación: la 1.4.0 (§76) lo prohíbe, y un concepto entra aquí solo si una necesidad, una regla o un caso de uso le da una responsabilidad propia. GRAPPLE supone entrevistas con el cliente; en ehangor la única fuente de decisiones es el Responsable y no hay elicitación con usuarios (límite declarado en el :ref:`análisis estratégico <business-strategy-analysis-7-supuestos-e-incertidumbres>`).
- **Modelado de negocios, U4** (referencia secundaria: ``kaupamex-docs`` ``8fa9ef9bf``, ``source/base-cognitiva/modelado-negocios/mn-u4-modelo-conceptual.rst``): se toma el glosario del negocio como punto de partida y la distinción entre atributo y relación. No se toma su orientación hacia la base de datos (l. 63–65 y 77–80 de esa fuente): aquí las relaciones son de significado, no de almacenamiento.

**Fuentes de conceptos** (1.4.0, §76): :doc:`visión 2.0 </product/vision>`; :ref:`necesidades <business-stakeholders-and-needs-4-necesidades>` NEED-01 a NEED-12 y :ref:`escenarios de organización en referencias <business-stakeholders-and-needs-8-organizacion-en-productos-de-referencia>`; :ref:`procesos <analysis-processes>` P1 a P6; :ref:`capacidades <analysis-capabilities>` C01 a C18; :ref:`reglas de negocio <requirements-business-rules>` (las de tipo hecho: BR-29, BR-32, BR-40, BR-46, BR-50, BR-52); los casos de uso, en especial :ref:`UC-40 <requirements-use-cases-uc-40-manage-media-collections>` y :ref:`UC-42 <requirements-use-cases-uc-42-manage-processing-projects>`; los contratos de :ref:`cardinalidad de resultados <requirements-requirements-analysis-131-resultados-de-un-job-y-su-cardinalidad>` y de :ref:`identidades <requirements-requirements-analysis-132-identidad-variantes-y-duplicados>`; el código de ``ehangor/`` en ``0f844b6`` (solo lectura); y la lectura de referencias de la 1.4.0 (escenarios E1 a E9, estructuras de organización de once productos), que es técnica de descubrimiento y no evidencia de usuarios de ehangor.

**Clasificación de afirmaciones.** *Conocido*: lo dice una regla, un caso de uso aceptado o el código. *Inferido*: se deduce de ellos, con la deducción explícita. *Candidato*: solo lo sostienen propuestas o casos de uso candidatos. *Pendiente*: falta información para decidir.

.. _analysis-domain-model-2-conceptos:

2. Conceptos
------------

2.1 Inventario
~~~~~~~~~~~~~~

Estados de cualificación: **cualificado** (definición, diferencias y evidencia aprobada o implementada suficientes); **candidato** (lo sostienen solo propuestas o casos de uso candidatos); **descartado** (no es concepto del dominio, aunque el término siga en otro vocabulario); **pendiente** (falta información). El contrato de cada concepto está en el §4.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Concepto
     - Identificador
     - Estado
     - Evidencia principal
     - Implementación
   * - DC-01
     - Contenido
     - ``media`` (identidad: ``media key``)
     - Cualificado
     - Vocabulario §1; BR-32; análisis §13.2
     - Solo la identidad (``MediaKey``)
   * - DC-02
     - Sitio
     - ``site`` (``site key``)
     - Cualificado
     - BR-01, BR-03, BR-41; UC-11
     - Ausente como concepto (``extractor_key`` dentro de la media key)
   * - DC-03
     - Fuente de contenido
     - ``content source``
     - Cualificado
     - UC-04, UC-30; BR-50
     - Parcial: solo la expansión de una URL
   * - DC-04
     - Playlist
     - ``playlist``
     - Cualificado
     - UC-04; ADR-0009
     - Como atributo del job (``PlaylistContext``)
   * - DC-05
     - Entrada de playlist
     - ``playlist entry``
     - Cualificado
     - UC-04
     - Implementada (``PlaylistEntry``)
   * - DC-06
     - Petición
     - ``request`` (identidad: ``request identity``)
     - Cualificado
     - BR-32, BR-33, BR-47, BR-55 (1)
     - Parcial: URL, opciones y media key; sin identidad propia (BR-13, D-16)
   * - DC-07
     - Operación
     - ``operation``
     - Cualificado
     - Vocabulario §1.3; BR-55; UC-24
     - Parcial: ``JobKind`` (``EXPANSION``, ``DOWNLOAD``)
   * - DC-08
     - Job
     - ``job`` (identidad: ``job identity``)
     - Cualificado
     - BR-14, BR-15, BR-19, BR-47
     - Implementado
   * - DC-09
     - Cola
     - ``queue``
     - Cualificado
     - BR-10, BR-42; UC-14
     - Implementada sin la intención de pausa
   * - DC-10
     - Resultado
     - ``job output`` (identidad: ``output identity``)
     - Cualificado
     - BR-29, BR-30, BR-31; análisis §13.1
     - Parcial: una ruta por job
   * - DC-11
     - Resultado derivado
     - ``derived result``
     - Cualificado
     - BR-55; UC-33 a UC-38
     - Ausente
   * - DC-12
     - Condición externa
     - ``external condition``
     - Cualificado
     - UC-11, UC-17; BR-01, BR-05, BR-08
     - Ausente (hoy se clasifica como fallo)
   * - DC-13
     - Ventana de ejecución
     - ``execution window``
     - Cualificado
     - UC-21; BR-37
     - Ausente
   * - DC-14
     - Perfil de descarga
     - ``download profile``
     - Cualificado
     - UC-18; BR-33
     - Ausente
   * - DC-15
     - Perfil de acceso
     - ``access profile``
     - Cualificado
     - UC-19; BR-32, BR-34
     - Ausente
   * - DC-16
     - Suscripción de contenido
     - ``content subscription``
     - Cualificado
     - UC-30, UC-31; BR-50
     - Ausente
   * - DC-17
     - Colección
     - ``media collection``
     - Cualificado, con alcance limitado a UC-40 (§2.3)
     - UC-40 (objetivo y flujo básico aceptados); BR-52
     - Ausente
   * - DC-18
     - Modelo de inferencia
     - ``inference model``
     - Cualificado
     - UC-39 (objetivo y flujo básico aceptados)
     - Ausente
   * - DC-19
     - Acceso comercial
     - ``access``
     - Cualificado en lo aprobado; mecanismos pendientes
     - Modelo comercial aprobado; BR-54; ADR-0036
     - Ausente
   * - DC-20
     - Instalación
     - ``installation``
     - Cualificado
     - Vocabulario §3; BR-32 (parte local); UC-22, UC-23
     - Implícita (carpeta de estado)
   * - DC-21
     - Ejecución
     - ``execution``
     - Candidato
     - BR-55 (2), aprobada solo en su orientación
     - Ausente
   * - DC-22
     - Proyecto de procesamiento
     - ``processing project``
     - Candidato
     - UC-42 (candidato)
     - Ausente
   * - DC-23
     - Borrador
     - ``draft``
     - Candidato
     - UC-33 y UC-34 (flujos alternativos propuestos); UC-42
     - Ausente
   * - DC-24
     - Voz
     - ``voice``
     - Candidato
     - UC-43 (candidato)
     - Ausente
   * - DC-25
     - Resultado intermedio
     - ``intermediate result``
     - Candidato
     - Diseño §18.3; BR-55 (4)
     - Ausente

**Pendientes** (sin contrato hasta que haya información): *historial* (UC-22 y UC-40 lo nombran; ninguna regla lo define; el análisis §12.1 dice que «la cola no es un historial»), *medio local* (UC-40 admite como elemento un medio local que no tiene media key ni procede de un job: no hay identidad definida) y *anotación del usuario* (etiquetas o favoritos, escenario E8: sin evidencia en ehangor).

**Población:** 25 conceptos con contrato (20 cualificados y 5 candidatos), 3 pendientes y 12 términos candidatos descartados como conceptos del dominio (§2.2).

.. _analysis-domain-model-22-evaluacion-de-los-candidatos-de-la-1-4-0:

2.2 Evaluación de los candidatos de la 1.4.0 (§77)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La lista de la 1.4.0 no es un modelo obligatorio. Cada candidato se contrasta con la pregunta que la instrucción le asocia y con la evidencia; ninguno se conserva por aparecer en el código.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Candidato
     - Pregunta (§77)
     - Respuesta
     - Disposición
   * - ``Media``
     - ¿Qué representa el contenido multimedia?
     - La obra multimedia identificable de la que el Usuario quiere obtener o ya obtuvo representaciones (DC-01). Lo derivado (transcripciones, resúmenes, voz) no es contenido: son resultados (DC-10, DC-11)
     - Cualificado como **Contenido** (``media``)
   * - ``Content``
     - ¿Qué diferencia existe respecto de Media?
     - Ninguna en ehangor: «contenido» es el término español de ``media``. El vocabulario usa *content* solo dentro de términos compuestos (``content source``, ``content subscription``, ``known content``)
     - Descartado como concepto distinto (sinónimo)
   * - ``Source``
     - ¿Qué representa el origen del contenido?
     - Tres cosas distintas: el **sitio** que publica y controla el acceso (DC-02), la **fuente de contenido** que se lista (DC-03) y la **procedencia** de un job o de un resultado (relaciones RC-11, RC-16, RC-19). Además ``MediaSource`` es un contrato de diseño
     - Descartado sin calificar; se separa en Sitio, Fuente de contenido y procedencia (A-09)
   * - ``Resource``
     - ¿Qué recursos participan en las actividades?
     - Polisémico: recursos del equipo (cómputo, almacenamiento, red: NEED-07, BR-28, BR-46) y elementos multimedia. Los del equipo son contexto (:ref:`contexto del sistema <analysis-system-context>`), no conceptos con identidad del dominio; los multimedia ya son Contenido o Resultado
     - Descartado como concepto; «recursos del equipo» se conserva como contexto
   * - ``Asset``
     - ¿Qué elementos poseen valor y pueden administrarse?
     - Lo que se administra es el resultado propio (UC-25, BR-31, BR-52). Ninguna regla ni caso de uso usa una noción de valor de un elemento
     - Descartado (sin evidencia)
   * - ``Job``
     - ¿Qué representa una unidad de trabajo?
     - El trabajo persistido que realiza una petición en la cola, con identidad propia que sobrevive a modificaciones y reintentos (DC-08)
     - Cualificado; su definición se amplía a toda operación (divergencia DV-03 del :ref:`diccionario <analysis-domain-dictionary-6-coherencia-y-divergencias>`)
   * - ``Execution``
     - ¿Qué representa la realización de una actividad?
     - Cada realización concreta de la especificación de un job, con sus condiciones (dispositivo, backend, versión). BR-55 (2) la distingue para el procesamiento; para la obtención no está identificada
     - Candidato (DC-21)
   * - ``Attempt``
     - ¿Cómo se distingue un intento de una ejecución?
     - Un intento empieza al encolar o al reintentar a petición del User (BR-15); dentro de un intento puede haber varias realizaciones (recuperación BR-19, aplazamiento BR-04) que no cuentan. No tiene identidad ni responsabilidad propia: es una propiedad del job (número de intentos)
     - Descartado como concepto; propiedad *intentos* del Job
   * - ``Artifact``
     - ¿Qué elementos son producidos o utilizados?
     - Lo producido por la petición es un resultado (BR-29). El vocabulario reserva «artefacto» para recursos de una ejecución (artefacto temporal, de recuperación) y prohíbe usarlo por *output*
     - Descartado como concepto del dominio; término de ejecución (técnico)
   * - ``Result``
     - ¿Qué diferencia existe entre resultado y artefacto?
     - El resultado es lo que la petición pide y el job publica, con tipo, obligatoriedad, propiedad y procedencia; el artefacto es un medio de la ejecución que no se entrega. Para el *outcome* de PMBOK se usa «resultado esperado» (A-06)
     - Cualificado como **Resultado** (``job output``); *result* sin calificar, descartado
   * - ``Project``
     - ¿Existe una necesidad de agrupación orientada a objetivos?
     - No hay evidencia de una agrupación general orientada a objetivos (§2.3). Sí hay una propuesta de contexto de procesamiento editable entre sesiones (UC-42, candidato)
     - Descartado como agrupación general; **Proyecto de procesamiento** candidato (DC-22)
   * - ``Collection``
     - ¿Existe una necesidad de agrupación de contenido?
     - Declarada por el Responsable al aceptar UC-40; la necesidad del usuario (NEED-04) es hipótesis
     - Cualificado con alcance limitado (DC-17, §2.3)
   * - ``Library``
     - ¿Existe una responsabilidad de administración de recursos?
     - La administración de resultados (UC-25), de modelos (UC-39) y de dependencias (UC-27) ya tiene concepto y caso de uso; en VidBee, «Library» es una proyección de tareas, no una entidad
     - Descartado; posible vista de consulta (diseño)
   * - ``Workflow``
     - ¿Existe una necesidad de relacionar actividades?
     - La composición necesaria (doblaje, UC-38) se expresa con la derivación entre resultados (RC-19) y los resultados intermedios; UC-38 dice expresamente que no es un diseñador genérico de flujos de trabajo
     - Descartado; se reabre solo con una necesidad nueva
   * - ``Model``
     - ¿Qué representa un recurso de procesamiento?
     - Los pesos y la configuración con licencia propia que usa una operación, distintos de su runtime y su backend (UC-39)
     - Cualificado como **Modelo de inferencia** (DC-18); *model* sin calificar, descartado (A-12)
   * - ``Configuration``
     - ¿Qué condiciones configurables pertenecen al dominio?
     - Las que cambian lo que se pide: perfiles de descarga (DC-14) y de acceso (DC-15), y la especificación de la petición. La configuración efectiva (precedencia de argumentos, entorno y archivo) es técnica
     - Descartado sin calificar; se separa en perfiles, especificación y configuración efectiva (técnica)
   * - ``Access``
     - ¿Qué relaciones de acceso resultan pertinentes?
     - Tres: el acceso comercial (DC-19), el acceso autorizado a un sitio (perfil de acceso y clase de contexto de acceso, DC-15) y el modo de acceso a la red (BR-40, propiedad de la petición)
     - Descartado sin calificar; se separa (A-11)

.. _analysis-domain-model-23-organizacion-del-contenido-y-del-trabajo:

2.3 Organización del contenido y del trabajo (§78, §79)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Necesidad.** NEED-04: «organizar, relacionar, localizar y recuperar el contenido obtenido y los resultados producidos», con el resultado deseado «encontrar y reutilizar lo obtenido sin depender de la estructura de carpetas». Es una necesidad declarada como objetivo y, como necesidad de usuarios, una **hipótesis** (U-01). La visión 2.0 (§9) no impone ningún modelo de organización. El análisis separa cuatro verbos que la necesidad junta, porque no los atiende el mismo concepto:

- **relacionar** lo obtenido y lo producido con su origen: lo atienden relaciones (procedencia y derivación), no agrupaciones;
- **organizar** según un criterio del Usuario (tema, curso, proyecto: disparador de UC-40): lo atiende una agrupación definida por el Usuario;
- **localizar** y **recuperar**: lo atienden la identidad estable de contenidos y resultados y la consulta (UC-08, UC-09, UC-25), con o sin agrupación;
- **continuar** un trabajo de procesamiento en varias sesiones: no es organizar contenido; lo propone UC-42 (candidato).

**Evaluación con los escenarios** (§79; E1 a E9 son los escenarios leídos en referencias, :ref:`interesados y necesidades, §8 <business-stakeholders-and-needs-8-organizacion-en-productos-de-referencia>`). Los escenarios evalúan conceptos; no son requisitos.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Escenario (§79)
     - Referencias
     - Qué lo atiende en este modelo
     - Suficiencia y límites
   * - Un recurso forma parte de varias agrupaciones
     - E1
     - Colección (RC-24), si un elemento puede estar en varias colecciones
     - **Pendiente:** UC-40 no dice si un elemento puede estar en varias colecciones ni repetirse en una (Q1). Las etiquetas (E8) lo resolverían sin orden ni nombre de lista; no hay evidencia de esa necesidad en ehangor (Q3)
   * - Una actividad utiliza múltiples recursos
     - E2
     - Resultado derivado con 1..* entradas (RC-19)
     - Suficiente con la relación: no hace falta agrupar las entradas. El contexto editable de varias entradas (borradores, voz elegida) es lo que añadiría el proyecto de procesamiento (candidato)
   * - Un resultado deriva de un recurso anterior
     - E2
     - Derivación (RC-19) e identidad del resultado
     - Suficiente; ningún concepto de flujo de trabajo es necesario
   * - Un mismo contenido tiene varias representaciones
     - E3
     - Contenido con varios resultados (RC-18) y peticiones variantes (RC-32)
     - Suficiente para la obtención (BR-29, BR-32). **Pendiente:** si una variante y un complementario son «el mismo contenido» dentro de una colección (Q2). No se crea un concepto «representación»
   * - Un usuario realiza actividades independientes
     - E4
     - Jobs independientes en la cola (RC-12)
     - Suficiente: ninguna agrupación es necesaria
   * - Una secuencia de actividades produce un resultado compuesto
     - E2
     - Cadena de derivaciones con resultados intermedios (RC-19, RC-21; UC-38)
     - Suficiente para UC-38; el resultado intermedio es candidato. Un flujo de trabajo genérico queda fuera (UC-38, independencia)
   * - Una agrupación no representa un trabajo
     - E5
     - Colección, suscripción de contenido; proyecto de procesamiento (candidato)
     - Suficiente: ninguno de ellos se ejecuta. La cola sí agrupa trabajo
   * - Una agrupación sí representa un trabajo (contraejemplo)
     - E5'
     - Job de expansión de una playlist (RC-07)
     - El caso es siempre la expansión de una URL, no una organización del Usuario: no justifica que una colección se ejecute
   * - Un trabajo no requiere una agrupación
     - E4
     - Job sin colección ni proyecto
     - Es el caso base en ehangor y en todas las referencias leídas: **un proyecto o una colección obligatorios contradirían este escenario**
   * - Relaciones sin duplicar contenido
     - E7
     - Colección por referencias (UC-40: no mueve, copia ni borra); derivación por identidad de las entradas (BR-55)
     - Suficiente; la copia (BR-52) no es un resultado ni una referencia
   * - Procedencia de un trabajo o un resultado
     - E6
     - Procedencia del job (RC-11; BR-46) y del resultado (RC-16, RC-19)
     - Suficiente para lo aprobado; la procedencia del resultado como principio general es propuesta de la visión 2.0 (§10.4)
   * - El historial no es la propiedad de los archivos
     - E7
     - Propiedad (RC-17, IN-04) y purga sin archivos (BR-18)
     - Suficiente para la propiedad; el *historial* es pendiente
   * - Duplicado como estado que decide el usuario
     - E9
     - Clasificación duplicado/variante/ampliación (RC-32)
     - En ehangor un duplicado deja el job ``SKIPPED`` (estado del job), no un estado para que decida el Usuario; cambiarlo sería una decisión nueva

**Disposición de las alternativas** (§78):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Alternativa
     - Necesidad que satisface
     - Suficiente para
     - Insuficiente para
     - Disposición
   * - Relaciones entre recursos (procedencia, derivación)
     - Relacionar y recuperar con su origen
     - E2, E3, E6; varias entradas de una actividad
     - Agrupar por un criterio del Usuario
     - **Adoptada** como relaciones (RC-16, RC-18, RC-19)
   * - Agrupación de contenido definida por el Usuario (colección)
     - Organizar por tema, curso o proyecto (UC-40)
     - E5; organizar sin obtener (UC-40, criterio 2)
     - Contexto de trabajo editable; clasificación múltiple si Q1 se responde «no»
     - **Cualificada** con el alcance de UC-40 (DC-17)
   * - Actividades orientadas a resultados
     - Obtener o producir lo pedido
     - E4; todo el trabajo actual
     - Organizar
     - **Adoptada**: es el job con su petición (DC-06, DC-08)
   * - Agrupación temporal (selección, lote)
     - Aplicar una operación a varios elementos a la vez
     - Operaciones por lotes (vocabulario §1.2: selección)
     - Organizar de forma duradera
     - No es concepto del modelo: es una interacción (término del diccionario)
   * - Clasificaciones o etiquetas
     - Clasificación múltiple, anotación (E1, E8)
     - Clasificar sin orden ni lista
     - —
     - **Pendiente** (Q3): sin evidencia en ehangor
   * - Biblioteca
     - Ver todo lo obtenido y producido
     - Consultar
     - No añade responsabilidad a Resultado y Contenido
     - **Descartada** como concepto; posible vista (diseño)
   * - Proyecto orientado a objetivos (general)
     - —
     - —
     - E4: el trabajo no requiere agrupación
     - **Descartado**
   * - Proyecto de procesamiento
     - Continuar, revisar y volver a ejecutar un procesamiento en varias sesiones (UC-42)
     - Borradores y decisiones entre ejecuciones
     - Organizar contenido (eso es la colección)
     - **Candidato** (DC-22); UC-42 pide decidir si se cubre con UC-38 y UC-40
   * - Flujo de trabajo
     - Encadenar actividades
     - —
     - UC-38 lo excluye; la derivación ya encadena
     - **Descartado**

**Duplicaciones detectadas.** Colección frente a playlist: ambas son listas ordenadas de contenidos, pero la playlist la publica un sitio y se expande o se sigue, y la colección la define el Usuario y solo referencia (UC-40, independencia). Colección frente a proyecto de procesamiento: UC-42 se presenta como alternativa a «UC-38 más UC-40»; si se aceptara, un proyecto referenciaría entradas como una colección, pero su responsabilidad propia son los borradores y las decisiones. Colección frente a selección: la selección es transitoria y existe solo para una operación.

**Impacto en el modelo.** Ningún concepto de organización es obligatorio para obtener ni para procesar: la colección y el proyecto se relacionan con contenidos, resultados y jobs **por referencia** y nunca son su contexto necesario (IN-07). Si el Responsable respondiera a Q1 que un elemento no puede estar en varias colecciones, la clasificación múltiple quedaría sin concepto y las etiquetas volverían a evaluarse.

.. _analysis-domain-model-24-disposicion-de-los-conceptos-senalados:

2.4 Disposición de los conceptos señalados (§225)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Concepto
     - Disposición
     - Motivo
   * - ``Project``
     - Descartado como agrupación general; *proyecto de procesamiento* candidato
     - Sin necesidad de agrupación orientada a objetivos; E4 es el caso base. UC-42 propone otra necesidad (continuidad de un procesamiento editable)
   * - ``Collection``
     - Cualificado con alcance limitado
     - UC-40 aceptado (objetivo y flujo básico); no es el modelo general de organización; multiplicidad pendiente (Q1)
   * - ``Library``
     - Descartado
     - Su responsabilidad ya la tienen Resultado, Modelo de inferencia y las dependencias; sin caso de uso
   * - ``Job``
     - Cualificado
     - Unidad de trabajo persistida; definición ampliada a toda operación (DV-03)
   * - ``Execution``
     - Candidato
     - BR-55 (2) la distingue del job en el procesamiento; para la obtención no hay regla
   * - ``Attempt``
     - Descartado como concepto; propiedad del job
     - BR-15: solo cuenta reintentos pedidos por el User; no tiene identidad propia
   * - ``Workflow``
     - Descartado
     - UC-38 lo excluye; la derivación basta para la composición aceptada
   * - ``Media``
     - Cualificado como Contenido
     - Identidad del contenido remoto (media key); lo derivado son resultados
   * - ``Artifact``
     - Descartado como concepto del dominio
     - Término de la ejecución; el vocabulario prohíbe usarlo por resultado

.. _analysis-domain-model-3-ambiguedades:

3. Ambigüedades
---------------

A-01 a A-05 son las de la 1.0.0 y conservan su texto; A-06 a A-15 son de la 1.4.0. El tratamiento terminológico de cada término (sinónimos, polisémicos, heredados) está en el :ref:`diccionario, §4 <analysis-domain-dictionary-4-sinonimos-polisemia-y-ambiguedades>`.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Término
     - Ambigüedad
     - Estado
   * - A-01
     - resultado / output
     - «Resultado» en requisitos y «output» en el código nombran lo mismo
     - Resuelta en el vocabulario (``output`` solo en el código)
   * - A-02
     - suscripción
     - Suscripción de contenido frente a suscripción comercial
     - Resuelta por BR-50
   * - A-03
     - petición / solicitud
     - En el dominio, «petición» de un job y «solicitud externa» (BR-48); en el proceso del proyecto, «solicitud de cambio»
     - Resuelta en la :ref:`jerarquía, §7 <knowledge-base-foundations-requirements-hierarchy-7-requisito-solicitud-y-requerimiento-de-subsanacion>`
   * - A-04
     - sitio
     - El vocabulario lo define por extractor o host, pero no hay regla sobre cómo se agrupan varios extractores de un mismo servicio
     - Abierta: depende del diseño de la admisión (U7)
   * - A-05
     - identidad de la petición
     - Su forma completa (BR-32) difiere de la implementada (BR-13), con la divergencia de D-16 registrada
     - Abierta: se resuelve en U3
   * - A-06
     - resultado / resultado esperado
     - «Resultado» es el *output* de un job (BR-29); el *outcome* de PMBOK (entregables → resultados → beneficios) también se traduce «resultado»
     - Resuelta: para el *outcome* se usa **resultado esperado**, como hacen el :ref:`análisis estratégico, §2 <business-strategy-analysis-2-cadena-de-valor>` y la visión 2.0, §12 (divergencia DV-11 cerrada en la integración de la 1.4.0)
   * - A-07
     - job / task / execution / attempt / process / workflow
     - Se usan como sinónimos en referencias (Seal y VidBee llaman *Task* al trabajo; NewPipe, *Mission*)
     - Resuelta: job (trabajo persistido), ejecución (realización, candidato), intento (propiedad del job), *task* solo del proceso del proyecto, proceso de negocio frente a proceso del sistema operativo (A-15), *workflow* descartado
   * - A-08
     - media / content / asset / resource / artifact / result
     - Se usan como equivalentes en referencias y en lenguaje corriente
     - Resuelta: contenido (``media``), resultado (``job output``), artefacto solo de ejecución; *asset* y *resource* descartados (§2.2)
   * - A-09
     - fuente / origen / procedencia (*source*)
     - Sitio, fuente de contenido, procedencia del job, procedencia del resultado y el contrato ``MediaSource``
     - Resuelta en el diccionario; ``source`` sin calificar no se usa en el dominio
   * - A-10
     - procedencia
     - El vocabulario la define como quién creó el job (``job origin``); la visión 2.0 (§10.4) la usa para de qué contenido y actividad procede un resultado
     - Resuelta en la visión y el diccionario: «procedencia del job» y «procedencia del resultado», siempre calificados (la visión, §10.4, dice «procedencia de los resultados»). Abierta en BR-46, que usa «procedencia» sin calificar para la del job (DV-10, Q7)
   * - A-11
     - acceso
     - Acceso comercial (ADR-0036), perfil de acceso a un sitio, clase de contexto de acceso y modo de acceso a la red (BR-40)
     - Resuelta en el diccionario: «acceso» sin calificar solo para el comercial (como en el vocabulario §1.3)
   * - A-12
     - modelo
     - Modelo de inferencia, modelo conceptual, modelo comercial, modelo de casos de uso
     - Resuelta: en el dominio solo «modelo de inferencia»
   * - A-13
     - playlist / colección / fuente
     - El vocabulario define la playlist como «colección de contenidos», y la colección (UC-40) es otra cosa
     - Abierta como redacción del vocabulario (DV-01); los conceptos están separados (DC-04, DC-17)
   * - A-14
     - perfil
     - Perfil de descarga o de acceso (configuración con nombre) frente a perfil de utilización P-A a P-E (interesados)
     - Resuelta: en el dominio, «perfil» siempre calificado
   * - A-15
     - proceso
     - Proceso de negocio (P1 a P6), proceso del sistema operativo (árbol de procesos) y procesamiento (operaciones de transformación)
     - Resuelta en el diccionario

.. _analysis-domain-model-4-contratos-de-concepto:

4. Contratos de concepto
------------------------

Campos del §80 de la 1.4.0. Las relaciones (RC) e invariantes (IN) se detallan en el §5 y el §6.

4.1 DC-01 Contenido (``media``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Definición:** obra multimedia (video o audio) publicada por un sitio e identificable con independencia de cómo se obtenga; de ella el Usuario pide representaciones.
- **Propósito:** separar *qué* se quiere de *cómo* y *cuántas veces* se pide u obtiene.
- **Responsabilidad:** dar la identidad estable sobre la que se comparan peticiones (duplicado, variante, ampliación) y se agrupan los resultados de una misma obra.
- **Contexto:** obtención (P1), organización (P5).
- **Identidad:** identidad del contenido (``media key``: extractor + identificador del sitio).
- **Relaciones:** RC-01, RC-10, RC-18, RC-19, RC-24.
- **Restricciones:** la identidad se conoce al extraer o expandir, no al encolar (BR-13).
- **Invariantes:** IN-02.
- **Ejemplos:** un video concreto de un canal; un episodio de audio.
- **Contraejemplos:** el archivo descargado (es un resultado); la URL (puede designar una playlist o varias formas del mismo contenido); una transcripción (resultado derivado).
- **Diferencias:** con el resultado, que es una representación producida; con la petición, que añade la especificación; con la fuente, que agrupa contenidos.
- **Evidencia:** vocabulario §1 (``media``, ``media key``, ``media identity``); BR-32; análisis §13.2.
- **Estado:** cualificado. La visión amplía el producto a «información derivada», que aquí es resultado, no contenido (DV-04). Un medio local sin media key (UC-40) queda pendiente (Q5).

4.2 DC-02 Sitio (``site``)
~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Definición:** servicio externo que publica contenidos y controla el acceso a ellos.
- **Propósito:** localizar dónde actúan las restricciones y el ritmo de peticiones.
- **Responsabilidad:** ser el alcance de las restricciones del sitio, de las esperas y del ritmo (BR-01, BR-02, BR-03, BR-41).
- **Contexto:** operación desatendida (P2, P3).
- **Identidad:** clave del sitio (``site key``): el extractor que acepta la URL o, sin él, el host (ADR-0031, propuesta).
- **Relaciones:** RC-26, RC-27.
- **Restricciones:** el producto nunca evade sus controles (restricción del Responsable, 2026-11-26).
- **Invariantes:** —
- **Ejemplos:** la plataforma de video de la que procede un contenido.
- **Contraejemplos:** un contenido privado que pide una cuenta no es una restricción del sitio (BR-01).
- **Diferencias:** con la fuente de contenido (un canal o una lista dentro de un sitio).
- **Evidencia:** BR-01, BR-03, BR-41; UC-11; vocabulario §1.
- **Estado:** cualificado; A-04 abierta (agrupación de extractores de un servicio).

4.3 DC-03 Fuente de contenido (``content source``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Definición:** agrupación de contenidos que un sitio publica y que puede listarse: un canal, una playlist o un feed.
- **Propósito:** representar «lo que hay en un lugar del sitio», que cambia con el tiempo.
- **Responsabilidad:** ser lo que se expande una vez (UC-04) o lo que se sigue repetidamente (UC-30).
- **Contexto:** obtención (P1), suscripciones (P2).
- **Identidad:** su URL normalizada (inferido; ninguna regla la fija).
- **Relaciones:** RC-02, RC-05, RC-08, RC-09.
- **Restricciones:** consultar una fuente nunca borra jobs ni resultados (BR-50).
- **Invariantes:** IN-11.
- **Ejemplos:** un canal; una playlist pública.
- **Contraejemplos:** una colección del Usuario (no la publica el sitio).
- **Diferencias:** con la suscripción, que es el registro local de seguirla; con la colección.
- **Evidencia:** vocabulario §1.2; UC-04, UC-30, UC-31; BR-50.
- **Estado:** cualificado. El vocabulario la define como lo «que se consulta repetidamente»; aquí esa condición es de la suscripción, no de la fuente (DV-01).

4.4 DC-04 Playlist (``playlist``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Definición:** fuente de contenido ordenada que el sitio publica como lista.
- **Propósito:** obtener muchos contenidos con una sola petición.
- **Responsabilidad:** dar entradas al expandirse (RC-05).
- **Contexto:** obtención (P1).
- **Identidad:** la del sitio (``playlist_id`` en el código; inferido).
- **Relaciones:** RC-05, RC-08.
- **Restricciones:** —
- **Invariantes:** —
- **Ejemplos:** una lista de reproducción pública de un canal.
- **Contraejemplos:** una lista local del Usuario (colección); un lote de URL (petición múltiple).
- **Diferencias:** con la colección (UC-40, independencia).
- **Evidencia:** UC-04; ADR-0009; ``PlaylistContext``.
- **Estado:** cualificado. En el código es un atributo del job hijo (como en Seal o YTDLnis), no una entidad.

4.5 DC-05 Entrada de playlist (``playlist entry``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Definición:** contenido descubierto al listar una fuente, antes de decidir si se convierte en job.
- **Propósito:** separar descubrir de pedir.
- **Responsabilidad:** llevar lo que se sabe del contenido descubierto (posición, disponibilidad, identidad si se conoce).
- **Contexto:** expansión (UC-04), contenido nuevo (UC-31).
- **Identidad:** posición en la fuente; media key si se conoce.
- **Relaciones:** RC-05, RC-06.
- **Restricciones:** una entrada no disponible no se obtiene (UC-04 A3).
- **Invariantes:** —
- **Ejemplos:** el tercer video de una playlist.
- **Contraejemplos:** el job hijo ya creado.
- **Diferencias:** con el job (trabajo) y con el contenido conocido de una suscripción (registro de lo ya presentado).
- **Evidencia:** vocabulario §1; UC-04; ``PlaylistEntry``.
- **Estado:** cualificado.

4.6 DC-06 Petición (``request``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Definición:** lo que el Usuario pide obtener o producir: el contenido, la fuente o las entradas, la operación y la especificación del resultado, con la clase de contexto de acceso.
- **Propósito:** separar lo pedido del trabajo que lo realiza y de lo producido.
- **Responsabilidad:** determinar qué resultados corresponden al job (BR-29) y cuándo dos peticiones son la misma (BR-32, BR-55 (1)).
- **Contexto:** obtención (P1), procesamiento (P5).
- **Identidad:** identidad de la petición: media key (o identidades de las entradas) más la especificación normalizada, con parte portable y parte local, y la versión del algoritmo.
- **Relaciones:** RC-01, RC-02, RC-03, RC-04, RC-14, RC-15, RC-23, RC-32.
- **Restricciones:** no incluye opciones operativas ni credenciales (BR-32; análisis §13.2); las opciones se fijan al encolar (BR-33).
- **Invariantes:** IN-01, IN-02, IN-09.
- **Ejemplos:** «este video, solo audio, en esta carpeta»; «transcribir este resultado al español con este modelo».
- **Contraejemplos:** el número de workers o el nivel de log (condiciones de ejecución); una *job request* (cancelar o reintentar: intención sobre un job existente).
- **Diferencias:** con el job (que la realiza), con la *job request* y con la solicitud externa (canal por el que llega).
- **Evidencia:** BR-32, BR-33, BR-47, BR-55; vocabulario §3 (``request``).
- **Estado:** cualificado; implementación parcial (BR-13 diverge de D-16, A-05).

4.7 DC-07 Operación (``operation``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Definición:** clase de transformación que pide una petición: obtener, expandir, obtener solo información, transcribir, traducir, resumir, generar subtítulos, generar voz, doblar.
- **Propósito:** clasificar peticiones y jobs por lo que hacen.
- **Responsabilidad:** fijar qué atributos de la especificación afectan al resultado (BR-55 (1)).
- **Contexto:** todos los procesos que producen resultados.
- **Identidad:** su nombre (clasificación cerrada; no es una entidad con ciclo de vida).
- **Relaciones:** RC-03.
- **Restricciones:** —
- **Invariantes:** —
- **Ejemplos:** expandir; transcribir.
- **Contraejemplos:** cancelar o purgar (acciones sobre jobs, no transformaciones).
- **Diferencias:** con el *job kind* actual, que solo distingue ``EXPANSION`` y ``DOWNLOAD``.
- **Evidencia:** vocabulario §1.3; BR-55; UC-24; UC-33 a UC-38.
- **Estado:** cualificado (clasificación).

4.8 DC-08 Job (``job``)
~~~~~~~~~~~~~~~~~~~~~~~

- **Definición:** trabajo persistido en la cola que realiza una petición y conserva su identidad a lo largo de modificaciones, aplazamientos, recuperaciones y reintentos.
- **Propósito:** que el trabajo pedido no se pierda y pueda seguirse, cancelarse y retomarse (NEED-01, NEED-02).
- **Responsabilidad:** llevar el estado del trabajo, su procedencia, sus intentos y la propiedad de sus resultados.
- **Contexto:** operación de la cola (P2), conservación (P3).
- **Identidad:** identidad del job (id más instante de creación: *owner token*).
- **Relaciones:** RC-04, RC-07, RC-11, RC-12, RC-16, RC-17, RC-22, RC-26, RC-28, RC-30.
- **Restricciones:** reintentable si ``FAILED`` o ``CANCELLED``; cancelable si ``PENDING`` o ``RUNNING`` (BR-14); solo un reintento del User cuenta un intento (BR-15).
- **Invariantes:** IN-01, IN-03, IN-04, IN-10, IN-12.
- **Ejemplos:** el job que descarga un video; el job de expansión de una playlist.
- **Contraejemplos:** una *task* del proyecto (vocabulario §4); una realización concreta tras una recuperación (ejecución, candidato).
- **Diferencias:** con la petición (lo pedido), la ejecución (cada realización) y el intento (contador).
- **Evidencia:** BR-14, BR-15, BR-19, BR-47; vocabulario §1; ``Job``.
- **Estado:** cualificado. El vocabulario lo limita a «expandir una URL o descargar un contenido»; UC-33 ya habla de «job de transcripción» (DV-03).

4.9 DC-09 Cola (``queue``)
~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Definición:** conjunto persistente y ordenado de los jobs de una instalación, con la intención de pausa del Usuario.
- **Propósito:** obtener sin vigilar (NEED-01) y conservar lo pedido entre ejecuciones (NEED-02).
- **Responsabilidad:** contener los jobs y conservar la intención de pausa; decidir qué se envía es política (BR-46), no estado de la cola.
- **Contexto:** P2, P3.
- **Identidad:** la de su instalación.
- **Relaciones:** RC-12, RC-13, RC-29.
- **Restricciones:** con la cola en pausa no se envían jobs (BR-10); ``run`` nunca cambia la pausa por su cuenta (BR-42).
- **Invariantes:** IN-13.
- **Ejemplos:** la cola de una instalación con jobs pendientes y terminados.
- **Contraejemplos:** el historial (pendiente); una colección.
- **Diferencias:** con la colección (no se ejecuta) y con la sesión de ejecución (técnica).
- **Evidencia:** BR-10, BR-42; UC-14; visión §1.
- **Estado:** cualificado; la pausa está sin implementar.

4.10 DC-10 Resultado (``job output``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Definición:** cada archivo o elemento de información que un job produce por su petición, con un tipo (multimedia principal, multimedia adicional, complementario) y una obligatoriedad.
- **Propósito:** saber qué se obtuvo, dónde está y si el trabajo está completo (UC-25, NEED-04).
- **Responsabilidad:** representar lo producido con su propiedad y su procedencia.
- **Contexto:** P1, P3, P5.
- **Identidad:** identidad del job más la clave del resultado (tipo y discriminante); la ruta no es identidad (ADR-0033, propuesta).
- **Relaciones:** RC-16, RC-17, RC-18, RC-19, RC-20, RC-24.
- **Restricciones:** lo que no se pidió no es resultado (BR-29); propiedad y verificación por resultado (BR-31, BR-38).
- **Invariantes:** IN-03, IN-04, IN-05, IN-12.
- **Ejemplos:** el video; sus subtítulos en español; su ``info.json``.
- **Contraejemplos:** un ``.part`` (parcial); una copia exportada (BR-52); un archivo de la carpeta de descargas que el job no registró.
- **Diferencias:** con el contenido (la obra) y con el artefacto temporal (medio de la ejecución).
- **Evidencia:** BR-29 a BR-31, BR-38; análisis §13.1.
- **Estado:** cualificado; implementado con un solo resultado por job (restricción heredada, §8).

4.11 DC-11 Resultado derivado (``derived result``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Definición:** resultado producido por una operación de procesamiento a partir de uno o varios contenidos o resultados.
- **Propósito:** obtener información derivada conservando de qué procede (NEED-05).
- **Responsabilidad:** identificar sus entradas y la operación, y permitir reutilizarlo en lugar de regenerarlo (BR-55 (4)).
- **Contexto:** procesamiento (P5).
- **Identidad:** propia, como todo resultado.
- **Relaciones:** RC-19, RC-20, RC-21, RC-34.
- **Restricciones:** igualdad de petición no implica igualdad binaria (BR-55 (2)).
- **Invariantes:** IN-05, IN-06.
- **Ejemplos:** una transcripción; un resumen; un doblaje.
- **Contraejemplos:** los subtítulos que publica el sitio (información complementaria obtenida, UC-24).
- **Diferencias:** con la información complementaria (obtenida, no generada); con el borrador (editable, no publicado).
- **Evidencia:** BR-55; UC-33 a UC-38; diseño §18.2.
- **Estado:** cualificado.

4.12 DC-12 Condición externa (``external condition``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Definición:** situación ajena al contenido que impide avanzar: restricción del sitio, corte de conectividad o almacenamiento insuficiente o no disponible.
- **Propósito:** que un impedimento pasajero no se trate como fallo del trabajo (NEED-02, OPP-05).
- **Responsabilidad:** determinar el alcance (sitio, red, unidad) y la duración de un aplazamiento.
- **Contexto:** P2, P3.
- **Identidad:** tipo y alcance, desde cuándo (análisis §13.13; inferido).
- **Relaciones:** RC-27, RC-28.
- **Restricciones:** nunca deja un job ``FAILED`` (BR-04).
- **Invariantes:** IN-10.
- **Ejemplos:** el sitio pide confirmar que no es un bot; no hay conexión; el disco de destino está lleno.
- **Contraejemplos:** un contenido privado; una carpeta inválida (requiere acción del Usuario, BR-27).
- **Diferencias:** con el motivo de fallo (``failure reason``), que clasifica fallos del job.
- **Evidencia:** UC-11, UC-17; BR-01, BR-05, BR-08, BR-09.
- **Estado:** cualificado; hoy el código la clasifica como fallo (§8).

4.13 DC-13 Ventana de ejecución (``execution window``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Definición:** intervalo programado fuera del cual no se envían jobs.
- **Propósito:** obtener cuando el Usuario decide (P2).
- **Responsabilidad:** condicionar el envío, nunca el estado de los jobs (BR-37).
- **Contexto:** P2.
- **Identidad:** pendiente.
- **Relaciones:** RC-29.
- **Restricciones:** cerrar la ventana no cancela ni aplaza (BR-37).
- **Invariantes:** —
- **Ejemplos:** «solo de noche».
- **Contraejemplos:** la pausa (intención, no horario).
- **Diferencias:** con la pausa y con la hora de inicio de un job (BR-46).
- **Evidencia:** UC-21; BR-37, BR-45.
- **Estado:** cualificado.

4.14 DC-14 Perfil de descarga (``download profile``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Definición:** conjunto con nombre de opciones de obtención validadas que el Usuario reutiliza al pedir.
- **Propósito:** no repetir preferencias.
- **Responsabilidad:** proveer la especificación inicial de una petición.
- **Contexto:** P4.
- **Identidad:** su nombre (UC-18; inferido).
- **Relaciones:** RC-14.
- **Restricciones:** se copia en el job; cambiarlo no cambia jobs encolados (BR-33).
- **Invariantes:** IN-09.
- **Ejemplos:** «audio para podcasts».
- **Contraejemplos:** la configuración efectiva.
- **Diferencias:** con el perfil de acceso (credenciales) y con la configuración.
- **Evidencia:** UC-18; BR-33.
- **Estado:** cualificado.

4.15 DC-15 Perfil de acceso (``access profile``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Definición:** referencia con nombre a credenciales legítimas del Usuario para ciertos sitios; nunca contiene el secreto.
- **Propósito:** obtener contenido autorizado sin exponer credenciales (NEED-11).
- **Responsabilidad:** dar la clase de contexto de acceso que forma parte de la identidad de la petición.
- **Contexto:** P4, P1.
- **Identidad:** id opaco más revisión de contexto.
- **Relaciones:** RC-15.
- **Restricciones:** se resuelve al enviar el job, no al encolar (BR-33, BR-34).
- **Invariantes:** IN-02.
- **Ejemplos:** el perfil de la cuenta de un servicio.
- **Contraejemplos:** el modo de red (BR-40).
- **Diferencias:** con el acceso comercial (A-11).
- **Evidencia:** UC-19; BR-32, BR-34, BR-35.
- **Estado:** cualificado.

4.16 DC-16 Suscripción de contenido (``content subscription``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Definición:** registro local de una fuente de contenido que el Usuario sigue, con sus preferencias, su política y el contenido ya conocido.
- **Propósito:** saber qué se publicó desde la última consulta (UC-31).
- **Responsabilidad:** distinguir contenido nuevo de conocido y originar jobs.
- **Contexto:** P2.
- **Identidad:** pendiente (UC-30 no la fija).
- **Relaciones:** RC-09, RC-10, RC-11.
- **Restricciones:** no descarga por sí sola; no tiene relación con la suscripción comercial (BR-50).
- **Invariantes:** IN-11.
- **Ejemplos:** seguir un canal y encolar lo nuevo automáticamente.
- **Contraejemplos:** una cuenta en el servicio; una suscripción comercial.
- **Diferencias:** con la fuente (lo seguido) y con la colección (lista del Usuario).
- **Evidencia:** UC-30, UC-31; BR-50.
- **Estado:** cualificado.

4.17 DC-17 Colección (``media collection``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Definición:** lista con nombre y orden, definida por el Usuario, de referencias a contenidos remotos, contenidos pendientes de obtener y resultados.
- **Propósito:** organizar por un criterio propio sin obtener ni mover nada (UC-40).
- **Responsabilidad:** conservar las referencias y su orden, y mostrar el estado de cada elemento.
- **Contexto:** organización (P5, C17).
- **Identidad:** su nombre es único (UC-40 E1, propuesto); identidad propia pendiente.
- **Relaciones:** RC-24.
- **Restricciones:** administrarla no mueve, copia ni borra archivos (UC-40, postcondición).
- **Invariantes:** IN-07.
- **Ejemplos:** «material del curso» con videos aún no obtenidos y transcripciones.
- **Contraejemplos:** una playlist remota; una selección; la cola.
- **Diferencias:** UC-40, independencia; §2.3.
- **Evidencia:** UC-40; BR-52; referencias E1, E5.
- **Estado:** cualificado con alcance limitado a UC-40; no es el modelo general de organización. Pendientes: pertenencia múltiple y repetición (Q1), identidad del medio local (Q5).

4.18 DC-18 Modelo de inferencia (``inference model``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Definición:** pesos y configuración, con licencia propia, que una operación de procesamiento usa para producir un resultado.
- **Propósito:** elegir con qué se procesa conociendo compatibilidad, tamaño y licencia (UC-39, NEED-07).
- **Responsabilidad:** formar parte de la especificación cuando cambia el resultado (BR-55 (1)).
- **Contexto:** P5.
- **Identidad:** nombre y versión (inferido).
- **Relaciones:** RC-23.
- **Restricciones:** distinto de su runtime y su backend.
- **Invariantes:** —
- **Ejemplos:** un modelo de reconocimiento del habla.
- **Contraejemplos:** el runtime que lo ejecuta; una dependencia del producto (UC-27).
- **Diferencias:** con la voz (candidato) y con las dependencias.
- **Evidencia:** UC-39; vocabulario §1.3.
- **Estado:** cualificado.

4.19 DC-19 Acceso comercial (``access``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Definición:** el periodo inicial y la modalidad vigentes del Usuario según el modelo comercial aprobado.
- **Propósito:** sostener el producto sin comprometer los datos (NEED-09).
- **Responsabilidad:** ser una entrada de la elegibilidad de jobs nuevos o pendientes; nunca una transición de su estado (BR-54 (3)).
- **Contexto:** P6.
- **Identidad:** pendiente (por instalación, por aplicación o por cuenta: Q8).
- **Relaciones:** RC-30.
- **Restricciones:** el vencimiento no borra ni altera datos (BR-54 (1)).
- **Invariantes:** IN-08.
- **Ejemplos:** periodo inicial de 15 días; modalidad sin publicidad adquirida en Android.
- **Contraejemplos:** el modo privado (BR-49); una licencia de software.
- **Diferencias:** con el perfil de acceso (A-11) y con el derecho de uso (constancia de una adquisición).
- **Evidencia:** modelo comercial aprobado; BR-54; ADR-0036.
- **Estado:** cualificado en lo aprobado; identidad y mecanismos pendientes.

4.20 DC-20 Instalación (``installation``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Definición:** un lugar de estado del producto en un ambiente, con su cola, sus reclamaciones y su configuración.
- **Propósito:** delimitar a qué ámbito pertenecen la cola y las identidades locales.
- **Responsabilidad:** ser el ámbito de la parte local de la identidad de la petición, del respaldo y del intercambio.
- **Contexto:** P3, P4.
- **Identidad:** su carpeta de estado (inferido).
- **Relaciones:** RC-13.
- **Restricciones:** la parte local de la identidad se recalcula al importar o restaurar en otra (BR-32).
- **Invariantes:** —
- **Ejemplos:** la instalación del Usuario en su equipo.
- **Contraejemplos:** la aplicación (programa distribuible).
- **Diferencias:** con la aplicación y con el ambiente de ejecución.
- **Evidencia:** vocabulario §3; BR-32; UC-22, UC-23.
- **Estado:** cualificado.

4.21 Candidatos (DC-21 a DC-25)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - DC-21 Ejecución (``execution``)
     - DC-22 Proyecto de procesamiento (``processing project``)
     - DC-23 Borrador (``draft``)
     - DC-24 Voz (``voice``)
     - DC-25 Resultado intermedio (``intermediate result``)
   * - Definición
     - Cada realización concreta de la especificación de un job, con las condiciones en que ocurrió
     - Contexto persistente de un procesamiento: entradas, borradores, preferencias y jobs realizados
     - Información editable aún no publicada como resultado
     - Voz reutilizable con su modelo y sus atributos
     - Resultado de una operación dentro de otra, con identidad
   * - Propósito
     - Explicar por qué dos realizaciones de lo mismo difieren y registrar sus condiciones
     - Continuar, revisar y volver a ejecutar en varias sesiones
     - Corregir antes de publicar o derivar
     - Generar voz coherente entre peticiones
     - Reanudar y reutilizar por etapas
   * - Identidad
     - Pendiente
     - Propia; nueva al importar (UC-42 A2)
     - Pendiente
     - Pendiente
     - Propia (vocabulario §1.3)
   * - Relaciones
     - RC-22, RC-23
     - RC-25
     - RC-25, RC-34
     - RC-33
     - RC-21
   * - Contraejemplo
     - Un intento (contador de reintentos del User)
     - Una colección (solo referencias)
     - Una transcripción publicada
     - El hablante de una transcripción
     - Un artefacto temporal (sin identidad)
   * - Evidencia
     - BR-55 (2); vocabulario §1.3
     - UC-42; análisis §17.4
     - UC-33, UC-34 (flujos propuestos); UC-42
     - UC-43
     - Diseño §18.3; BR-55 (4)
   * - Motivo del estado
     - Aprobada solo la orientación; sin regla para la obtención; el vocabulario la define con «intentos» (DV-05)
     - UC-42 candidato; puede cubrirse con UC-38 y UC-40 (Q4)
     - Solo en flujos propuestos o candidatos
     - UC-43 candidato
     - Solo en el diseño

.. _analysis-domain-model-5-relaciones:

5. Relaciones
-------------

Cada relación tiene un significado (§82). Cardinalidad (§83): **conocida** (regla, caso de uso aceptado o código), **inferida** (deducción explícita), **candidata** (propuesta) o **pendiente**. Las cardinalidades son conceptuales, no de almacenamiento. «—» indica que la relación no tiene cardinalidad con sentido (dependencia o clasificación).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Relación
     - Tipo
     - Cardinalidad
     - Clase
     - Evidencia o deducción
   * - RC-01
     - Petición *se refiere a* Contenido
     - Asociación
     - Petición \* — 0..1 Contenido
     - Conocida
     - BR-32; la media key se conoce al extraer o expandir (BR-13)
   * - RC-02
     - Petición *se refiere a* Fuente de contenido
     - Asociación
     - Petición \* — 0..1 Fuente
     - Conocida
     - UC-02 (la URL encolada puede ser una playlist), UC-04
   * - RC-03
     - Operación *clasifica* Petición
     - Clasificación
     - Petición \* — 1 Operación
     - Conocida
     - Vocabulario §1.3; BR-55 (1)
   * - RC-04
     - Job *realiza* Petición
     - Asociación
     - Job 1 — 1 Petición vigente
     - Conocida (lado del job); inferida (lado de la petición)
     - BR-33, BR-47: la modificación conserva el job y recalcula la petición. Que toda petición tenga un job se deduce de que solo se pide al encolar
   * - RC-05
     - Fuente de contenido *descubre* Entrada
     - Composición conceptual
     - Fuente 1 — \* Entrada
     - Conocida
     - UC-04; ``PlaylistEntry``
   * - RC-06
     - Entrada *se convierte en* Job
     - Derivación
     - Entrada 1 — 0..1 Job
     - Conocida
     - UC-04; UC-31 (se decide si se crea)
   * - RC-07
     - Job de expansión *origina* jobs hijos
     - Derivación
     - Job 0..1 — \* Job
     - Conocida
     - ADR-0009; ``parent_id``
   * - RC-08
     - Playlist *es una* Fuente de contenido
     - Generalización
     - —
     - Inferida
     - Vocabulario §1.2: «canal, playlist o feed»
   * - RC-09
     - Suscripción *sigue* Fuente de contenido
     - Asociación
     - Suscripción \* — 1 Fuente; suscripciones por fuente: pendiente
     - Inferida / pendiente
     - UC-30 («registra fuentes»); no se dice si una fuente puede seguirse dos veces
   * - RC-10
     - Suscripción *conoce* Contenido
     - Asociación
     - Suscripción — \* Contenido conocido; suscripciones por contenido: pendiente
     - Conocida (lado del contenido conocido); pendiente (lado de la suscripción)
     - BR-50 (cada suscripción tiene su conjunto conocido; no dice si un contenido puede ser conocido por varias)
   * - RC-11
     - Suscripción *origina* Job (procedencia del job)
     - Procedencia
     - Suscripción 0..1 — \* Job
     - Conocida
     - BR-46 (procedencia: User, solicitud externa, suscripción); UC-31
   * - RC-12
     - Cola *contiene* Job
     - Agregación
     - Cola 1 — \* Job
     - Conocida
     - Visión §1; código
   * - RC-13
     - Instalación *tiene* Cola
     - Composición conceptual
     - Instalación 1 — 1 Cola
     - Inferida
     - Vocabulario §3 («una carpeta de estado con su cola»)
   * - RC-14
     - Perfil de descarga *se copia en* Petición
     - Dependencia (copia)
     - — (no queda vínculo)
     - Conocida
     - BR-33
   * - RC-15
     - Petición *usa el contexto de* Perfil de acceso
     - Asociación
     - Petición \* — 0..1 Perfil de acceso
     - Conocida
     - BR-32 (id del perfil o anónimo)
   * - RC-16
     - Job *produce* Resultado (procedencia del resultado)
     - Procedencia
     - Job 1 — 0..\* Resultado
     - Conocida
     - BR-29; análisis §13.1 (0 multimedia y N complementarios; la expansión no produce)
   * - RC-17
     - Job *posee* Resultado
     - Pertenencia
     - Job 1 — \* Resultado; Resultado \* — 0..1 propietario
     - Conocida
     - BR-31: deja de ser propio si pierde la reclamación o sale de su ruta
   * - RC-18
     - Resultado *representa* Contenido
     - Asociación
     - Resultado \* — 0..1 Contenido
     - Inferida
     - Los resultados de una obtención representan su contenido; los derivados lo hacen a través de sus entradas
   * - RC-19
     - Resultado derivado *deriva de* entradas (contenido o resultado)
     - Derivación
     - Resultado derivado \* — 1..\* entradas
     - Conocida
     - BR-55 (1) («sus entradas, por su identidad de contenido o de resultado»)
   * - RC-20
     - Resultado derivado *es un* Resultado
     - Generalización
     - —
     - Inferida
     - UC-33, paso 6: se publica «como resultado del job»
   * - RC-21
     - Resultado intermedio *es un* Resultado derivado
     - Generalización
     - —
     - Candidata
     - Diseño §18.3
   * - RC-22
     - Job *se realiza en* Ejecución
     - Asociación
     - Job 1 — \* Ejecución
     - Candidata
     - BR-55 (2); BR-19 (una recuperación vuelve a realizar el job)
   * - RC-23
     - Petición *especifica* Modelo de inferencia
     - Asociación
     - Petición \* — 0..1 Modelo
     - Inferida
     - BR-55 (1) (modelo y versión, cuando cambian el resultado); UC-33, paso 1
   * - RC-24
     - Colección *referencia* elemento (contenido o resultado), en orden
     - Agregación por referencia
     - Colección 1 — \* referencias; colecciones por elemento: pendiente
     - Conocida (lado de la colección); pendiente (lado del elemento)
     - UC-40; Q1
   * - RC-25
     - Proyecto de procesamiento *referencia* entradas y resultados, *contiene* borradores y *enlaza* jobs
     - Agregación y composición
     - Pendiente
     - Candidata
     - UC-42 (paso 5: «cada ejecución es un job enlazado al proyecto»)
   * - RC-26
     - Job *pertenece a* Sitio
     - Asociación
     - Job \* — 1 Sitio
     - Inferida
     - Vocabulario §1 (``site key``, fijado al encolar; ADR-0031 propuesta)
   * - RC-27
     - Condición externa *afecta a* un alcance (sitio, red del equipo, unidad de destino)
     - Asociación
     - Condición \* — 1 alcance
     - Inferida
     - BR-03, BR-05, BR-09
   * - RC-28
     - Condición externa *aplaza* Job
     - Asociación
     - Pendiente
     - Inferida
     - UC-11, pasos 2 y 3 («los jobs afectados»)
   * - RC-29
     - Ventana de ejecución *gobierna el envío de* la Cola
     - Dependencia
     - Ventanas por cola: pendiente
     - Candidata
     - UC-21; BR-37
   * - RC-30
     - Acceso comercial *condiciona la elegibilidad de* Job
     - Dependencia
     - —
     - Conocida (que condiciona); pendiente (cómo)
     - BR-54 (2) y (3); D-25, D-27
   * - RC-32
     - Petición *es duplicado, variante o ampliación de* otra Petición del mismo Contenido
     - Clasificación de una asociación
     - —
     - Conocida
     - BR-32
   * - RC-33
     - Voz *se usa en* Petición de generar voz
     - Asociación
     - Pendiente
     - Candidata
     - UC-37, UC-43
   * - RC-34
     - Borrador *se publica como* Resultado derivado
     - Derivación
     - Pendiente
     - Candidata
     - UC-33, UC-34 (corregir); UC-42

RC-31 no se asigna: la relación del acceso comercial con la instalación, la aplicación o una cuenta depende de D-27 (Q8) y no se dibuja.

**Población:** 33 relaciones: 18 conocidas (al menos en un extremo), 9 inferidas y 6 candidatas; 9 tienen una cardinalidad o un extremo pendiente (RC-09, RC-10, RC-24, RC-25, RC-28, RC-29, RC-30, RC-33, RC-34). Los diagramas no dibujan multiplicidad en un extremo pendiente.

.. _analysis-domain-model-6-invariantes:

6. Invariantes
--------------

Condiciones que el dominio debe mantener, cada una con su necesidad conceptual (§84). Una restricción de la implementación actual no se convierte en invariante (ver restricciones heredadas en el §8).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Invariante
     - Clase (§84)
     - Necesidad conceptual
     - Evidencia
   * - IN-01
     - Modificar la petición conserva la identidad del job y recalcula la de la petición
     - Preservación de identidad
     - El historial y el orden pertenecen al trabajo, no a lo pedido
     - BR-47
   * - IN-02
     - La identidad de la petición no incluye condiciones de ejecución, observabilidad ni credenciales
     - Condición de validez
     - Dos peticiones son la misma si piden el mismo resultado, no si se ejecutan igual
     - BR-32; análisis §13.2
   * - IN-03
     - Un resultado corresponde a la petición de su job; lo no pedido no es resultado
     - Correspondencia con la procedencia
     - Saber qué produjo cada trabajo y si está completo
     - BR-29, BR-30
   * - IN-04
     - Un archivo es propio de un job solo si el job lo registró, conserva su reclamación y sigue en su ruta; la identidad nunca da la propiedad
     - Relación indispensable
     - No tocar nunca lo que el producto no escribió
     - BR-17, BR-31; análisis §13.2
   * - IN-05
     - Todo resultado conserva de qué contenido y de qué actividad procede
     - Correspondencia con la procedencia
     - Localizar y reutilizar con su contexto (NEED-04, NEED-05)
     - Visión 2.0, §10.4 (**propuesta**); BR-29 y BR-55 lo exigen para jobs y derivados
   * - IN-06
     - Un resultado derivado identifica sus entradas y su operación; dos ejecuciones de la misma especificación pueden diferir
     - Condición de validez
     - Reutilizar sin confundir petición, ejecución y resultado
     - BR-55 (1), (2)
   * - IN-07
     - Organizar (colecciones; proyectos, si existen) no mueve, copia ni borra contenidos ni resultados; ningún trabajo necesita una agrupación
     - Condición de consistencia
     - Organizar es referenciar; el trabajo sin agrupación es el caso base (E4)
     - UC-40 (postcondición y criterio 1); UC-42 (criterio 1, candidato); BR-18
   * - IN-08
     - El estado comercial no borra ni altera datos ni cambia el estado de un job
     - Restricción de estado
     - El trabajo del Usuario no depende del estado comercial
     - BR-54 (1), (3)
   * - IN-09
     - Las opciones de una petición se fijan al encolar; cambiar un perfil o la configuración no cambia jobs encolados
     - Condición de consistencia
     - Lo pedido no cambia sin que el Usuario lo pida
     - BR-33
   * - IN-10
     - Una condición externa nunca deja un job ``FAILED`` ni gasta un intento
     - Restricción de estado
     - Un impedimento ajeno no es un fallo del trabajo
     - BR-04, BR-15
   * - IN-11
     - Consultar o sincronizar una fuente nunca borra jobs ni resultados
     - Condición de consistencia
     - Solo el Usuario decide borrar, y solo lo propio
     - BR-50
   * - IN-12
     - Un job está ``COMPLETED`` solo si todos sus resultados obligatorios están publicados, son propios y están verificados
     - Restricción de estado
     - «Completo» significa que existe lo pedido
     - BR-30
   * - IN-13
     - La intención de pausa solo la cambia el Usuario
     - Restricción de estado
     - La operación desatendida respeta las decisiones del Usuario
     - BR-42

.. _analysis-domain-model-7-vistas:

7. Vistas del modelo
--------------------

La población (25 conceptos) no cabe en un diagrama legible. Hay tres vistas por necesidad de comprensión (§87), que comparten nombres, identidades y relaciones; no son contextos delimitados ni una decisión de arquitectura. Convenciones: línea continua, relación conocida o inferida; línea discontinua o concepto marcado «candidato», candidata; las cardinalidades solo aparecen donde son conocidas o inferidas. Los diagramas no tienen métodos, tipos técnicos, persistencia ni componentes.

7.1 Petición y trabajo
~~~~~~~~~~~~~~~~~~~~~~

**Pregunta:** ¿qué se pide, de dónde procede y qué trabajo lo realiza?

.. figure:: diagrams/domain-model-request-and-work.svg
   :alt: Contenido, sitio, fuente de contenido, playlist, entrada, suscripción, petición, operación, perfiles, job, cola e instalación con sus relaciones

   Vista de petición y trabajo (fuente: ``diagrams/domain-model-request-and-work.puml``).

7.2 Resultados, procedencia y organización
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Pregunta:** ¿qué se produce, de qué procede, quién lo posee y cómo se organiza sin duplicarlo?

.. figure:: diagrams/domain-model-results-and-organization.svg
   :alt: Job, resultado, resultado derivado, contenido, colección y conceptos candidatos de procesamiento con sus relaciones

   Vista de resultados, procedencia y organización (fuente: ``diagrams/domain-model-results-and-organization.puml``).

7.3 Condiciones del trabajo
~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Pregunta:** ¿qué condiciona que un job pueda avanzar, sin cambiar lo pedido?

.. figure:: diagrams/domain-model-work-conditions.svg
   :alt: Cola, job, sitio, condición externa, ventana de ejecución, acceso comercial e instalación con sus relaciones

   Vista de las condiciones del trabajo (fuente: ``diagrams/domain-model-work-conditions.puml``).

.. _analysis-domain-model-8-comparacion-con-el-codigo:

8. Comparación con el código
----------------------------

Código de ``ehangor/`` en ``0f844b6``, leído sin modificarlo (§85). Las diferencias son conocimiento para las unidades de E3; no son defectos ni cambios autorizados.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase de hallazgo
     - Concepto o abstracción
     - Hallazgo
   * - Correspondencia
     - Job ↔ ``Job`` (``jobs/job.py``); Entrada ↔ ``PlaylistEntry``; identidad del contenido ↔ ``MediaKey``; identidad del job ↔ ``owner_token``; intentos ↔ ``attempt_count``; estado del job ↔ ``JobStatus`` y ``job_lifecycle.py``
     - Correspondencia directa
   * - Diferencia
     - Operación ↔ ``JobKind``
     - Solo ``EXPANSION`` y ``DOWNLOAD``; no hay «solo información» ni operaciones de procesamiento
   * - Diferencia
     - Playlist ↔ ``PlaylistContext``
     - La playlist es un atributo del job hijo (id, título, posición, tamaño), no un concepto con identidad: la familia «trabajo con atributos de agrupación» de las referencias
   * - Diferencia
     - Petición ↔ ``url`` + ``DownloadOptions`` + ``media_key``
     - No hay identidad de la petición; la comparación de duplicados usa media key más «solo audio» (BR-13, divergente de D-16)
   * - Diferencia
     - Resultado ↔ ``output_path``
     - Un solo resultado por job, sin tipo ni obligatoriedad
   * - Diferencia
     - Condición externa ↔ ``FailureReason`` (``NETWORK``, ``GEO_RESTRICTED``…)
     - El código clasifica como **fallo** lo que el dominio trata como condición que aplaza (BR-04; UC-11 sin implementar)
   * - Ausente
     - Sitio, Fuente de contenido, Suscripción, Colección, Perfiles, Ventana, Modelo de inferencia, Acceso comercial, Resultado derivado, Ejecución, pausa de la cola
     - Aceptados o candidatos sin implementar
   * - Técnico sin equivalente conceptual
     - ``worker``, ``WorkerPool``, ``job event``, ``worker instruction``, ``JobRequestInbox``, árbol de procesos, ``composition_root``, migraciones, ``BusyQueueWaiting``, ``selected_format_id``
     - Pertenecen a la solución; no se modelan aquí
   * - Técnico que realiza un concepto
     - Reclamación (``output_claims.py``) y *owner token*
     - Mecanismo de la **propiedad** de un resultado (RC-17, IN-04); la reclamación no es un concepto del dominio
   * - Ambigüedad
     - ``SKIPPED``
     - Agrupa dos situaciones de dominio distintas: duplicado (BR-13) y entrada no disponible (UC-04 A3) (``Job`` al crearse desde una entrada)
   * - Restricción heredada
     - Índice único ``unique_output_path``; identidad por media key más «solo audio»; ``Job.complete`` exige una ruta
     - Restricciones de la implementación que **no** son invariantes: el análisis §13.1 y BR-29 a BR-32 las sustituyen
   * - Posible divergencia
     - ``CANCELLATION_REQUESTED``
     - Mezcla la intención del Usuario (cancelar) con el estado de la ejecución (el worker aún no se detuvo); se analiza en los :ref:`modelos de comportamiento <analysis-behavior-models-1-modelos-de-estados>`

.. _analysis-domain-model-9-decisiones-pendientes:

9. Decisiones pendientes
------------------------

Preguntas para el Responsable; ninguna se resuelve aquí.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Pregunta
     - Concepto afectado
     - Impacto de cada respuesta
   * - Q1
     - ¿Puede un elemento estar en varias colecciones y repetirse en una?
     - Colección (RC-24)
     - Sí: la colección cubre la clasificación múltiple (E1). No: las etiquetas vuelven a evaluarse
   * - Q2
     - ¿Una variante (otra calidad) y un complementario (subtítulo) son el mismo contenido con varias representaciones, o elementos distintos en una colección?
     - Contenido, Resultado, Colección
     - Decide qué referencia una colección y qué muestra como «estado de cada elemento» (UC-40, paso 4)
   * - Q3
     - ¿La anotación del usuario (etiquetas, favoritos) es una necesidad del producto?
     - Pendiente «anotación»
     - Sin evidencia en ehangor; solo en referencias (E8)
   * - Q4
     - ¿Se acepta UC-42 o se cubre con UC-38 y UC-40?
     - Proyecto de procesamiento, Borrador
     - Aceptado: DC-22 y DC-23 pasan a cualificados. Cubierto: el borrador se reevalúa dentro de UC-33 y UC-34
   * - Q5
     - ¿Cuál es la identidad de un medio local que no procede de un job (UC-40)?
     - Contenido, Colección
     - Sin respuesta no puede referenciarse de forma estable (UC-40 A4: «no disponible»)
   * - Q6
     - ¿Se distingue la ejecución del job también para la obtención?
     - Ejecución, Job
     - Afecta a la recuperación por etapas y a la evidencia de cada realización
   * - Q7
     - ¿«Procedencia» designa la del job, la del resultado o ambas, calificadas (A-10)?
     - Procedencia
     - Terminológico; afecta a BR-46 y a la visión §10.4
   * - Q8
     - ¿El acceso comercial pertenece a la instalación, a la aplicación o a una cuenta (D-25 a D-27)?
     - Acceso comercial
     - Sin respuesta no se dibuja RC-31 ni se modela su identidad
