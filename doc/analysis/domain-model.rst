.. _analysis-domain-model:

=============================
Modelo conceptual del dominio
=============================

:Responsabilidad: los conceptos del dominio de ehangor —qué representan, qué responsabilidad tienen, cómo se relacionan, qué los restringe y qué necesidades explican—, sin atributos técnicos, tipos, tablas ni clases de implementación. El significado de cada término lo fija el :ref:`diccionario del dominio <analysis-domain-dictionary>`; los cambios de estado, los :ref:`modelos de comportamiento <analysis-behavior-models>`.
:Estado: nuevo en la instrucción ehangor 1.0.0 (§42); **reconstruido en la 1.4.0** (§75 a §87) con la técnica de modelado de conceptos (BABOK v3, 10.11) a partir de la visión 2.0, las necesidades, los procesos, las capacidades, las reglas, los casos de uso, el producto actual y las referencias. Cada concepto tiene contrato y estado de cualificación; los candidatos de la 1.4.0 (§77) se evalúan uno a uno; el diagrama Mermaid se sustituye por tres vistas en PlantUML. Nada de lo nuevo está aprobado: los conceptos cualificados lo están por la evidencia que citan, no por una decisión del Responsable sobre este modelo. **Revisado en la 1.4.1** (§111 a §116 y dimensión conceptual del §42) con los análisis de :doc:`VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, :doc:`reproducción multimedia </knowledge-base/research/multimedia-playback-analysis>`, :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>` y :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, los hallazgos aún no integrados de inferencia en dispositivo, multiplataforma y análisis funcional, y el código de ``ehangor/`` en ``c933494``: se evalúan los 33 candidatos del §112 y los 15 productos del §42 (§2.5 a §2.10), se añaden tres conceptos candidatos (DC-26 a DC-28), seis relaciones y tres invariantes candidatas, y las preguntas Q9 a Q17; ningún concepto existente se elimina y ninguna pregunta Q1 a Q8 se da por resuelta (§10). **Revisado en la 1.4.2** (§127 a §132 y faceta funcional del §85 y el §86): segmentaciones con y sin identidad, criterio entre revisión, versión de modelo y nueva ejecución, perspectiva del destino de ejecución, evidencia de la entidad ``Task`` de SmolChat-Android frente a *Workflow* y *Attempt* (§2.11 a §2.15), preparación de Q9 a Q17, nueva Q18 y síntesis para D141-08 (§9.1, §9.2); ningún concepto, relación ni invariante nuevos; Q11 y Q13 resueltas solo en parte por decisiones vigentes (§11). **Revisado en la 1.4.3** (Parte XIX, §101 a §104, §107, §116 a §119 y §123; §12): población verificada, perspectiva de siete valores de los conceptos del §158, contraste de conceptos con tecnologías (formulaciones T-01 a T-05), proyecto, colección y biblioteca como entidad o proyección, productos de información con importación, escenario de revisión de un segmento, estados por perspectiva y Q1 a Q18 con restricciones fundamentadas; nuevas Q19 (escenario del §164) y Q20 y Q21 (escenarios del usuario y propuestas de ``stakeholder-reconciliation``, §9); ningún concepto, relación ni invariante nuevos ni cambiados de estado.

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
   * - DC-26
     - Segmento
     - ``segment``
     - Candidato (1.4.1)
     - UC-33 (objetivo aceptado: «con segmentos»); UC-33 A5, A7; UC-34 A4; UC-37 A4; UC-38 A3 (propuestos)
     - Ausente
   * - DC-27
     - Revisión de un resultado
     - ``output revision``
     - Candidato (1.4.1)
     - UC-33 A6, A7; UC-34 A4, A7; UC-36 A2 a A4 (propuestos); candidato ``G-07``
     - Ausente
   * - DC-28
     - Destino de ejecución
     - ``execution target``
     - Candidato (1.4.1)
     - BR-55 (1) y (2) (dispositivo como condición de la ejecución); UC-34 A5 (propuesto); NEED-07, NEED-11
     - Ausente

**Pendientes** (sin contrato hasta que haya información): *historial* (UC-22 y UC-40 lo nombran; ninguna regla lo define; el análisis §12.1 dice que «la cola no es un historial»), *medio local* (UC-40 admite como elemento un medio local que no tiene media key ni procede de un job: no hay identidad definida) y *anotación del usuario* (etiquetas o favoritos, escenario E8: sin evidencia en ehangor).

**Población:** 28 conceptos con contrato (20 cualificados y 8 candidatos), 3 pendientes y 12 términos candidatos descartados como conceptos del dominio en la 1.4.0 (§2.2). En la 1.4.0 eran 25 con contrato (20 y 5); la 1.4.1 añade DC-26 a DC-28 (§2.5) y la disposición de los demás candidatos del §112 está en el §2.5: no se cuentan como conceptos los que quedan como atributo, especialización, representación o descartados.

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

.. _analysis-domain-model-25-candidatos-de-la-1-4-1:

2.5 Evaluación de los candidatos de la 1.4.1 (§112)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Cada candidato se contrasta con el modelo vigente y con la evidencia de ehangor; las referencias externas solo prueban que un concepto **puede** existir o cómo falla cuando falta, nunca que ehangor lo necesite (§111). Disposiciones: *cualificado* o *candidato* (concepto con contrato), *atributo* (valor que describe a otro concepto), *especialización* (subtipo de un concepto existente sin responsabilidad propia distinta de su operación), *representación* (forma o formato de algo que ya tiene concepto), *descartado* (no es del dominio del Usuario o no tiene evidencia), *pendiente* (falta una decisión). Cardinalidad con la clase del §5: conocida, inferida, candidata o pendiente. **Perspectiva:** *D* dominio del Usuario; *S* solución (diseño o técnica); *Q* calidad del producto (cualificación).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Candidato (§112)
     - Significado e identidad
     - Responsabilidad
     - Persp.
     - Necesidad y evidencia
     - Relaciones, cardinalidad, invariantes y estados
     - Preguntas
     - Disposición
   * - ``Media``
     - Contenido (DC-01); identidad: ``media key``
     - Identidad estable de la obra
     - D
     - Sin cambio; el escenario del §4 de la instrucción («obtener o incorporar») refuerza Q5
     - RC-01, RC-18, RC-19, RC-24 (sin cambio)
     - Q5, Q9
     - **Cualificado** (preservado)
   * - ``Audio Track``
     - Secuencia de audio de un medio con un idioma y un origen (original, generada, aportada); identidad: posición o idioma dentro de un resultado multimedia (inferido)
     - Ninguna propia: la elección de pista ya es un atributo de la petición («idioma de la pista de audio», vocabulario §1.2) y la pista producida es un resultado
     - D
     - UC-38 A2, A4, A7 (propuestos); C19 (candidata); reproducción PB-07 y PB-08
     - La pista **producida** es la especialización *pista de voz* o *pista doblada* (§4.23); la pista **contenida** en un archivo es parte de un resultado multimedia; ningún estado
     - Q17 (pista elegida al reproducir)
     - **Representación** (pista contenida) y **especialización** (pista producida)
   * - ``Subtitle Track``
     - Subtítulos de un idioma, generados (UC-36), obtenidos del sitio (UC-24) o incorporados como pista a un medio (UC-36 A6)
     - La de los subtítulos como resultado: texto sincronizado con límites de lectura
     - D
     - UC-36 (objetivo aceptado), UC-24
     - Subtítulos generados: especialización de Resultado derivado (RC-20); obtenidos: información complementaria (DC-10); incorporados: un resultado multimedia **nuevo** (UC-36 A6) en el que la pista es representación
     - Q2
     - **Especialización** (generados); **representación** (pista incorporada)
   * - ``Language``
     - Idioma hablado, de destino, de una pista o de unos subtítulos; valor de una clasificación abierta, sin ciclo de vida
     - Formar parte de la especificación cuando cambia el resultado (BR-55 (1): «idioma de destino»)
     - D
     - Vocabulario §1.2; UC-33 A3 (detectado), UC-34
     - Atributo de Petición, Transcripción, Traducción, Subtítulos y pistas; el idioma **detectado** frente al **declarado** es procedencia del atributo (UC-33 A3)
     - —
     - **Atributo**
   * - ``Transcript``
     - Texto hablado de un medio, con segmentos y, si se conocen, marcas de tiempo; identidad: la del resultado (DC-10)
     - Ser la base consultable, corregible y reutilizable de traducciones, subtítulos, resúmenes y voz, sin depender del doblaje (§39)
     - D
     - UC-33 (objetivo aceptado); VBP-01 (útil sin doblaje ni tiempos)
     - Especialización de Resultado derivado por la operación *transcribir* (§4.23); se compone de segmentos (RC-35); revisiones (RC-37); formas de procedencia: generada, obtenida del sitio (información complementaria, UC-24), importada (Q9) y revisada (DC-27); IN-16
     - Q9, Q11
     - **Especialización** de DC-11
   * - ``Translation``
     - Texto en otro idioma derivado de una transcripción, unos subtítulos o un texto, con un propósito (técnica, estudio, doblaje)
     - Conservar el significado según su propósito sin sustituir a otra traducción (§40, §41)
     - D
     - UC-34 (objetivo aceptado); VBP-03, VBP-05
     - Especialización de Resultado derivado por la operación *traducir*; deriva de una revisión de su entrada (RC-38); varias por (entrada, idioma, propósito) coexisten (IN-15); el **propósito** es atributo de la especificación (propuesta del análisis funcional; BR-55 (1))
     - Q10, Q16
     - **Especialización** de DC-11
   * - ``Summary``
     - Síntesis del contenido hablado, general o por secciones
     - La de todo resultado derivado
     - D
     - UC-35 (objetivo aceptado)
     - Especialización por la operación *resumir*; deriva de una transcripción o traducción (RC-19)
     - —
     - **Especialización** de DC-11
   * - ``Glossary``
     - Dos sentidos: (a) criterio terminológico del Usuario que condiciona una traducción; (b) lista de términos extraída del contenido (candidatos ``C-05``, ``F-03``)
     - (a) Fijar la terminología de una traducción; (b) la de un resultado derivado
     - D
     - (a) VBP-06 (glosario por proyecto, el manual prevalece); §40 de la instrucción. (b) Sin caso de uso
     - (a) Si cambia el resultado, es atributo de la especificación de traducción (BR-55 (1)); (b) sería especialización de DC-11
     - Q16
     - **Pendiente** (Q16)
   * - ``Segment``
     - Parte con identidad estable de un resultado textual o temporal (intervalo, texto, hablante)
     - Ser la unidad de corrección, regeneración y reanudación, y de correspondencia entre productos de un mismo contenido
     - D
     - UC-33 (objetivo aceptado: «con segmentos»); UC-33 A5, A7; UC-34 A4; UC-37 A4; UC-38 A3 (propuestos); VBP: ``id`` estable compartido (§17 del análisis)
     - RC-35, RC-36; IN-16; sin estados (la validez es de sus derivados, IN-14)
     - Q11
     - **Candidato** (DC-26)
   * - ``Timestamp``
     - Instante o intervalo en la línea de tiempo del medio
     - Ninguna propia
     - D
     - UC-33, UC-36; UC-34 A3 (texto sin tiempos)
     - Atributo del segmento; «temporizada» es atributo de la transcripción; cada operación declara si lo exige (IN-16)
     - —
     - **Atributo**
   * - ``Speaker``
     - Etiqueta de quién habla en un segmento, sin identidad entre contenidos
     - Ninguna propia
     - D
     - UC-33 A4 (propuesto); VBP-15
     - Atributo del segmento; **no** es una Voz (contraejemplo de DC-24)
     - —
     - **Atributo**
   * - ``Chapter``
     - Intervalo con nombre de un contenido: publicado por el sitio o identificado al procesar
     - Ninguna distinta de la del segmento o del resultado que lo contiene
     - D
     - UC-35 A2 (propuesto); candidato ``F-02``; reproducción (navegación)
     - Publicado: información complementaria (DC-10); identificado: parte de un resultado derivado. Requiere marca temporal para navegar
     - —
     - **Atributo** o parte de un resultado
   * - ``Voice``
     - Voz reutilizable, predefinida o diseñada por atributos, con su modelo (DC-24)
     - Generar voz coherente entre peticiones
     - D
     - UC-43 (candidato); UC-43 A2: no utilizable si su modelo no está disponible
     - RC-33; nueva RC-40 (Voz requiere Modelo de inferencia, candidata); sin estados (pendiente)
     - Q4 (si se acepta UC-42 la voz elegida es dato del proyecto)
     - **Candidato** (DC-24, preservado)
   * - ``Voice Reference``
     - Grabación que condiciona un modelo para imitar una voz
     - Solo tiene sentido en la clonación
     - D
     - La clonación está fuera del dominio (visión, exclusión ``7dc9842``; UC-37, UC-43); VBP-16
     - —
     - Si el Responsable reabriera la clonación, exigiría consentimiento y derechos (VBP §7.2)
     - **Descartado** (fuera del dominio por la visión)
   * - ``Generated Speech``
     - Audio hablado producido a partir de un texto con una voz
     - La de todo resultado derivado
     - D
     - UC-37 (objetivo aceptado)
     - Especialización por la operación *generar voz*; los fragmentos por segmento son resultados intermedios (DC-25) que se reutilizan si su especificación no cambió (UC-37 A3, A4)
     - —
     - **Especialización** de DC-11
   * - ``Project``
     - Contexto persistente de un procesamiento (DC-22); un proyecto general orientado a objetivos sigue sin evidencia
     - Continuar, revisar y volver a ejecutar (UC-42)
     - D
     - UC-42 (candidato); VBP-10 confirma un contexto que **referencia** y no contiene
     - RC-25 (cardinalidad pendiente); IN-07; §2.7
     - Q4, Q16
     - **Candidato** (DC-22, preservado); proyecto general **descartado** (preservado)
   * - ``Collection``
     - Agrupación con nombre y orden definida por el Usuario (DC-17)
     - Organizar por un criterio propio sin mover nada
     - D
     - UC-40; ninguna evidencia nueva en ehangor
     - RC-24; sin pertenencia exclusiva (§2.7)
     - Q1, Q2, Q5
     - **Cualificado** con alcance limitado (preservado)
   * - ``Library``
     - Vista de todo lo obtenido y producido
     - Ninguna que no tengan Resultado, Contenido y la consulta
     - S
     - Buscar entre conferencias (escenario del §4, paso 16; candidato ``F-06``) es consulta de resultados, no un concepto
     - —
     - —
     - **Descartado** (preservado)
   * - ``Job``
     - Trabajo persistido que realiza una petición (DC-08)
     - Estado del trabajo, procedencia, intentos, propiedad
     - D
     - BR-14, BR-15, BR-19, BR-47; código (§2.8)
     - Sin cambio; DV-03 abierta
     - —
     - **Cualificado** (preservado)
   * - ``Execution``
     - Realización concreta de la especificación de un job con sus condiciones (DC-21)
     - Registrar las condiciones de cada realización (BR-55 (2)); **no** el avance recuperable (§2.8)
     - D/S
     - BR-55 (1) y (2); VBP-11, VBP-13
     - RC-22; nueva RC-39 (ocurre en un destino); sin modelo de estados (la ejecución en curso es una dimensión ya separada)
     - Q6, Q13
     - **Candidato** (DC-21, reconsiderado su alcance)
   * - ``Attempt``
     - Reintento pedido por el Usuario (BR-15)
     - Ninguna propia
     - D
     - Código: ``attempt_count`` (``ehangor/jobs/job.py``, l. 50); VBP-11 (solo tablas heredadas)
     - Propiedad del job
     - —
     - **Descartado** como concepto; propiedad del job (preservado)
   * - ``Workflow``
     - Secuencia de operaciones definida por el Usuario
     - —
     - D (si existiera) / S (orquestación)
     - Ninguna necesidad registrada (§2.9)
     - —
     - Q12
     - **Descartado** (preservado); necesidad de repetir secuencias **pendiente** (Q12)
   * - ``Result``
     - Resultado (DC-10)
     - Lo producido con propiedad y procedencia
     - D
     - Sin cambio
     - Nuevas RC-37 y RC-38
     - Q9, Q15
     - **Cualificado** (preservado)
   * - ``Revision``
     - Versión conservada de un resultado editable o reprocesado; identidad: la del resultado y su posición en la sucesión (candidata)
     - Conservar la versión anterior al corregir o reprocesar y ser la entrada exacta de lo que deriva de ella
     - D
     - UC-33 A6 («conserva la anterior»), A7; UC-34 A4, A7; UC-36 A2 a A4 (propuestos); ``G-07``. Contraejemplo: VBP-08 (contador de concurrencia, no historial)
     - RC-37, RC-38; IN-14; sin estados propios (vigente o superada es relación, no estado)
     - Q11
     - **Candidato** (DC-27)
   * - ``Provenance``
     - De qué contenido, entradas, operación, especificación y origen procede un resultado (A-10)
     - —
     - D
     - IN-05; BR-29; BR-55; §2.10
     - Representada por relaciones (RC-11, RC-16, RC-19, RC-38) y por los atributos de origen; no tiene identidad propia
     - Q7
     - **Representación** por relaciones (sin concepto)
   * - ``Model``
     - Modelo de inferencia (DC-18)
     - Formar parte de la especificación cuando cambia el resultado
     - D
     - UC-39; identidad precisada en el §4.18
     - RC-23; nueva RC-40
     - —
     - **Cualificado** (preservado; identidad precisada)
   * - ``Model Revision``
     - Contenido inmutable de un modelo en un momento
     - Ninguna separada: forma parte de la identidad del modelo
     - D
     - UC-39 A5 («otra versión se obtiene como modelo distinto»); revisiones por *commit* en VBP-18 y en la unidad de cualificación (§6 de esa investigación)
     - Atributo de identidad de DC-18
     - —
     - **Atributo** (identidad de DC-18)
   * - ``Qualification``
     - Veredicto de que una combinación de modelo, runtime, hardware, configuración y actividad satisface criterios aprobados
     - Ninguna en el dominio: es resultado de una comprobación (:ref:`dimensiones de estado <analysis-behavior-models-1-modelos-de-estados>`, §1.2) sobre una unidad con componentes de la solución
     - Q/S
     - Investigación de cualificación §6 y §10 (QF-09, QF-14); SUP-P10 (propuesto). Lo que ve el Usuario (UC-39: «compatibilidad») es una observación sobre el modelo
     - —
     - A-16 (homonimia con «cualificado» de este modelo)
     - **Descartado** como concepto del dominio; término técnico (diccionario §1)
   * - ``Runtime``
     - Programa que ejecuta un modelo
     - —
     - S
     - DC-18: «distinto de su runtime y su backend»; diseño §18.5
     - —
     - —
     - **Descartado** (solución)
   * - ``Device``
     - Equipo físico con su hardware
     - —
     - S
     - BR-55 (1): el dispositivo solo afecta a la ejecución; su identidad es un componente de la unidad de cualificación
     - Lo que el Usuario distingue es **dónde** se procesa: Destino de ejecución
     - Q13
     - **Descartado** (solución); su sentido para el Usuario lo toma DC-28
   * - ``Execution Target``
     - Dónde ocurre una ejecución desde el punto de vista del Usuario: esta instalación, otro equipo propio vinculado o un proveedor externo
     - Hacer visible y controlable qué información sale del equipo y dónde se procesa (§110)
     - D
     - UC-34 A5 (propuesto: «el texto sale del equipo hacia el proveedor elegido»); NEED-07, NEED-11; BR-55 (1)
     - RC-39 (candidata)
     - Q13
     - **Candidato** (DC-28)
   * - ``Hardware Capability``
     - Lo que el equipo puede ejecutar (instrucciones, GPU, NPU, memoria total)
     - —
     - S
     - Contexto «recursos del equipo» (disposición de *Resource*, §2.2)
     - —
     - —
     - **Descartado** (solución; contexto)
   * - ``Resource Availability``
     - Memoria, almacenamiento, batería o temperatura disponibles ahora
     - —
     - S
     - Condición calculada de admisión, como la elegibilidad (BR-46): no se guarda como estado
     - Si falta, puede ser condición externa (DC-12) o incompatibilidad: Q14
     - Q14
     - **Descartado** como concepto; su efecto en el job, **pendiente** (Q14)

**Resumen:** de 33 candidatos, 8 corresponden a conceptos vigentes que se preservan (Media, Collection, Job, Result, Model cualificados; Project, Execution, Voice candidatos), 3 son conceptos candidatos nuevos (Segment, Revision, Execution Target), 6 son especializaciones o representaciones de Resultado derivado (Audio Track, Subtitle Track, Transcript, Translation, Summary, Generated Speech), 4 son atributos (Language, Timestamp, Speaker, Model Revision), 1 es atributo o parte (Chapter), 1 es representación por relaciones (Provenance), 1 queda pendiente (Glossary), y 9 se descartan o se mantienen descartados (Library, Attempt, Workflow, Voice Reference, Qualification, Runtime, Device, Hardware Capability, Resource Availability); dentro de Project se preserva además el descarte del proyecto general.

.. _analysis-domain-model-26-productos-de-informacion:

2.6 Productos de información (§42)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Naturaleza conceptual de cada producto, sin convertir la tabla en un esquema de almacenamiento: dos productos pueden ser el mismo concepto con distinta operación o distinto propósito, y un formato de exportación no es un producto (BR-52). La propuesta del análisis funcional de la 1.4.1 (hallazgos del agente ``functional``, destinados al :doc:`modelo de capacidades </analysis/capabilities>`, §14, aún no integrados en esta rama) coincide en lo esencial; las diferencias se indican.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Producto (§42)
     - Naturaleza
     - Concepto vigente
     - Fundamento
   * - Source Media
     - Concepto (contenido remoto) y resultado (archivo obtenido, multimedia principal)
     - DC-01; DC-10
     - BR-29 (tipos de resultado); el medio local sin job sigue pendiente (Q5)
   * - Source Audio
     - Resultado intermedio si se conserva con identidad para reutilizarse; si no, artefacto de ejecución (técnico)
     - DC-25 (candidato)
     - Preparar la entrada de una transcripción es decodificar (UC-33 paso 4; reproducción PB-12); VBP lo conserva y lo identifica por su resumen (§9.2 de ese análisis)
   * - Original Transcript
     - Especialización de resultado derivado (generada) o información complementaria (publicada por el sitio)
     - DC-11 (transcripción, §4.23); DC-10
     - UC-33; UC-24; UC-33 A2
   * - Reviewed Transcript
     - **Revisión** de una transcripción, no otro producto
     - DC-27 (candidato)
     - UC-33 A6: la corrección «crea una nueva revisión del resultado y conserva la anterior»
   * - Translation
     - Especialización de resultado derivado
     - DC-11 (traducción, §4.23)
     - UC-34
   * - Technical Translation
     - Valor del atributo *propósito* de una traducción
     - DC-11 (traducción)
     - §40 de la instrucción; propuesta funcional (propósito en BR-55 (1)); VBP: parámetros de la misma traducción
   * - Subtitle Track
     - Especialización (subtítulos generados) o representación (pista incorporada a un medio nuevo)
     - DC-11; DC-10
     - UC-36, UC-36 A6
   * - Dub Script
     - **Pendiente** (Q10): traducción con propósito *doblaje* que deriva de la transcripción, resultado derivado de otra traducción, o anotación de una traducción (VBP)
     - DC-11 o atributo
     - VBP-05 (anotación, no producto); propuesta funcional (deriva de una traducción)
   * - Generated Speech
     - Especialización de resultado derivado; fragmentos por segmento como resultados intermedios
     - DC-11; DC-25
     - UC-37; UC-37 A3, A4
   * - Dubbed Audio Track
     - Especialización de resultado derivado (pista de voz como resultado)
     - DC-11
     - UC-38 A7 (cada pista es un resultado del job)
   * - Multilingual Media
     - Resultado derivado compuesto (medio nuevo con pistas y subtítulos); el original no cambia
     - DC-11
     - UC-38 paso 6; UC-36 A6; el contenedor es formato (reproducción, §6)
   * - Summary
     - Especialización de resultado derivado
     - DC-11
     - UC-35
   * - Glossary
     - **Pendiente** (Q16): criterio de la especificación de traducción o resultado derivado sin caso de uso
     - —
     - VBP-06; candidatos ``C-05``, ``F-03``
   * - Study Notes
     - Especialización de resultado derivado sin caso de uso (candidato ``F-04``); puede ser un resumen con otro propósito
     - DC-11
     - El análisis funcional la propone como valor de atributo; aquí no se decide entre operación propia y propósito del resumen hasta que exista un caso de uso
   * - Semantic Index
     - No es producto del Usuario: mecanismo de búsqueda (técnico)
     - —
     - La necesidad es **buscar** entre resultados (``F-06``); el índice es una forma de satisfacerla

**Población del §42:** 1 concepto con resultado (Source Media), 9 especializaciones o variantes de Resultado derivado (Original Transcript, Translation, Technical Translation como valor de atributo, Subtitle Track, Generated Speech, Dubbed Audio Track, Multilingual Media, Summary, Study Notes), 1 intermedio o artefacto (Source Audio), 1 revisión (Reviewed Transcript), 2 pendientes (Dub Script, Glossary) y 1 técnico (Semantic Index).

.. _analysis-domain-model-27-project-y-collection:

2.7 Project y Collection (§113)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - ¿Project representa…? (§113)
     - Evidencia en ehangor
     - Lo atiende
   * - Agrupación de contenidos
     - UC-40 (aceptado)
     - Colección (DC-17), no el proyecto
   * - Contexto de trabajo
     - UC-42 (candidato): entradas, preferencias, borradores, voz elegida, jobs enlazados
     - Proyecto de procesamiento (DC-22, candidato)
   * - Propósito persistente
     - Ninguna regla ni caso de uso
     - Nada (proyecto general descartado, §2.2)
   * - Conjunto de productos derivados
     - BR-55; RC-19
     - La derivación y las revisiones (RC-19, RC-38); una colección puede referenciar resultados (RC-24)
   * - Organización de múltiples trabajos
     - UC-42 paso 5 («cada ejecución es un job enlazado al proyecto»)
     - RC-25 (candidata); la cola sigue siendo la única que contiene jobs (RC-12)
   * - Contexto de traducción
     - Ninguna en ehangor; VBP-06 (glosario por proyecto)
     - **Pendiente** (Q16): preferencia del proyecto o elemento reutilizable propio
   * - Contexto de estudio
     - Ejemplo de DC-17 («material del curso»); escenario del §4
     - Colección más resultados derivados; ningún concepto nuevo

**Collection** es agrupación bajo un criterio del Usuario (UC-40). **Ninguna pertenencia es exclusiva**: el modelo no impone que un contenido o un resultado esté en una sola colección ni en un solo proyecto; la cardinalidad del lado del elemento sigue **pendiente** en RC-24 (Q1) y en RC-25. No se modela relación directa entre proyecto y colección: ninguna regla ni caso de uso la pide. Un curso con varias conferencias se atiende con una colección (organizar) y, si UC-42 se acepta, con uno o varios proyectos (continuar el procesamiento); si un proyecto abarca varias entradas es parte de Q4.

.. _analysis-domain-model-28-job-ejecucion-e-intento:

2.8 Job, ejecución e intento (§114)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Las hipótesis del §114 se contrastan con el dominio vigente, con el código y con VoiceBlueprintPro.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Hipótesis (§114)
     - Dominio vigente
     - Código de ehangor (``c933494``)
     - VoiceBlueprintPro
     - Conclusión
   * - «Un trabajo representa una actividad solicitada»
     - Lo solicitado es la **Petición** (DC-06); el **Job** (DC-08) es el trabajo persistido que la realiza (RC-04)
     - ``Job`` lleva la petición como ``url`` y ``download_options`` fijadas al encolar (``ehangor/jobs/job.py``, l. 32 a 57; BR-33)
     - Pedido inmutable ``request.json`` del doblaje en el teléfono, con modelos fijados por SHA-256 (VBP-13)
     - El «pedido inmutable» de VBP ya existe en ehangor como Petición con opciones fijadas al encolar (IN-09) y especificación de BR-55 (1): **ningún concepto nuevo**
   * - «Una ejecución representa su realización concreta»
     - DC-21 candidato; BR-55 (2): ejecuciones distintas de la misma especificación
     - Ninguna clase; la realización es el periodo ``RUNNING``; la recuperación vuelve a ``PENDING`` sin gastar intento (``recover_from_interruption``, l. 230 a 245)
     - Sin concepto; cada render es una tarea nueva y nada registra dispositivo, motor ni versión (VBP-11)
     - La ejecución sigue **candidata** y su responsabilidad se reduce a registrar **condiciones** (destino, runtime, backend, versión) que BR-55 (1) excluye de la especificación
   * - «Un intento es una unidad de repetición o recuperación»
     - Propiedad del job; solo el reintento del Usuario cuenta (BR-15)
     - ``attempt_count`` (l. 50) solo crece en ``retry`` (l. 111 a 125)
     - Sin intentos en el código vivo; tablas heredadas sin uso (VBP-11)
     - **Descartado** como concepto (preservado)
   * - Avance recuperable (checkpoint)
     - Recuperación (BR-19); resultados intermedios (DC-25); reutilización (BR-55 (4))
     - ``retry`` conserva «el formato elegido y su carpeta de parciales, para reanudar» (docstring, l. 112 a 115): el avance de la obtención pertenece al **job**, no a una ejecución
     - ``checkpoint.json`` por etapa y segmento; un cambio de modelo o la retirada de la licencia bloquea incluso lo guardado (VBP-13, PT)
     - El avance recuperable **no** es un concepto: son los resultados intermedios y los segmentos con evidencia válida **para la especificación vigente** (UC-33 A5, UC-37 A3, UC-38 A6). Lo confirma VBP: la validez depende de la especificación y de la autorización (BR-55 (4))

**Efecto:** Q6 se acota (el avance de la obtención no necesita la ejecución; queda por decidir si se registran sus condiciones), DV-05 sigue abierta y B-04 (``CANCELLATION_REQUESTED``) no cambia. No se modifica ningún modelo de estados.

.. _analysis-domain-model-29-workflow:

2.9 Workflow (§115)
~~~~~~~~~~~~~~~~~~~

**Necesidad funcional.** Ninguna necesidad, regla ni caso de uso de ehangor pide **definir, conservar o repetir** una secuencia de operaciones elegida por el Usuario. Lo que existe: (1) operaciones con entradas que son resultados de otras (RC-19), por lo que encadenar es pedir sobre un resultado; (2) UC-38 como operación compuesta fija, que se declara «no un diseñador genérico de flujos de trabajo»; (3) UC-35 A1 crea la transcripción que le falta como resultado reutilizable; (4) los perfiles de descarga (DC-14) ya son una forma aprobada de **repetir preferencias** sin repetir una secuencia. El escenario del §4 de la instrucción (las mismas operaciones para cada conferencia de un curso) es un escenario de investigación, no una necesidad registrada; sí plantea la pregunta Q12.

**Workflow del usuario frente a orquestación interna.** El orden en que el producto realiza las etapas de una operación compuesta (extraer, transcribir, traducir, sintetizar, mezclar) es diseño (diseño §18.3) y no concepto del dominio. Un *workflow del usuario* solo existiría si el Usuario nombrara y reutilizara una secuencia (alternativa (d) de Q12). **Disposición:** descartado como concepto (preservado); Q12 registra las alternativas sin motor de flujos.

.. _analysis-domain-model-210-productos-revision-y-procedencia:

2.10 Productos, revisión y procedencia (§116)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Cada propiedad se justifica por la **calidad** (saber con qué se produjo un resultado), la **continuidad** (reanudar y reutilizar sin repetir) o la **confiabilidad** (no sustituir un producto por otro); no se añade registro administrativo que no sirva a una de las tres.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Propiedad (§116)
     - Representación en el modelo
     - Suficiencia
     - Justificación
   * - Dependencia entre resultados
     - RC-19; en el nivel de segmento, RC-36 (candidata)
     - Suficiente para el resultado; el segmento es candidato
     - Continuidad: regenerar solo lo afectado (UC-38 A1, A3)
   * - Revisión
     - DC-27, RC-37 (candidatos)
     - Candidata; falta decidir conservación (Q11)
     - Confiabilidad: corregir sin perder la versión de la que derivan otros
   * - Identidad
     - DC-10 (job más clave del resultado); revisión dentro del resultado
     - **Insuficiente** para lo importado sin job (Q9, Q5) y para otra instalación (Q15)
     - Continuidad
   * - Procedencia
     - RC-11, RC-16, RC-19, RC-38 y el origen (generado, obtenido, importado, revisado por el Usuario); condiciones en la ejecución (RC-22, RC-39)
     - Suficiente con los candidatos; contenido mínimo abajo
     - Calidad
   * - Validez
     - Condiciones de reutilización de BR-55 (4)
     - Suficiente (aprobada en su orientación)
     - Confiabilidad
   * - Obsolescencia
     - Un derivado de una revisión superada deja de ser reutilizable para la nueva sin borrarse (IN-14, candidata)
     - Candidata
     - Confiabilidad y continuidad
   * - Regeneración
     - Segmento (DC-26) y resultados intermedios (DC-25)
     - Candidata
     - Continuidad: «ejecutar solo las operaciones necesarias» (escenario, paso 20)
   * - Reutilización
     - BR-55 (4); UC-33 A1
     - Suficiente
     - Continuidad
   * - Exportación
     - Copia que no es resultado (BR-52)
     - Suficiente
     - —
   * - Independencia del formato
     - El formato es atributo de la especificación solo cuando lo pide la operación (BR-55 (1)); la exportación en otro formato es copia (UC-33 A8, UC-36 A5)
     - Suficiente (inferido)
     - Confiabilidad: la transcripción no cambia por exportarse como SRT o como texto
   * - Portabilidad entre dispositivos
     - La identidad de la petición tiene parte portable (BR-32); la del resultado depende del job y de la instalación; el intercambio (UC-22, UC-23) no trae resultados
     - **Insuficiente** (Q15)
     - Continuidad (escenario, paso 19)

**Contenido mínimo de la procedencia de un resultado derivado** (propuesta; amplía IN-05 sin regla nueva): las entradas con su identidad **y su revisión**; la operación; la especificación (incluidos modelo y revisión del modelo cuando cambian el resultado, BR-55 (1)); el origen (generado, obtenido del sitio, importado o corregido por el Usuario); y, si la ejecución se cualifica, el destino de ejecución. No forman parte: quién pulsó qué, tiempos de cada etapa, ni registros de actividad (que BR-49 permite suprimir en modo privado).

.. _analysis-domain-model-211-reconciliacion-de-la-1-4-2:

2.11 Reconciliación funcional y conceptual de la 1.4.2 (§127 a §131)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Revisión diferencial de la instrucción ehangor 1.4.2 (Parte XXIII y faceta funcional del §85 y el §86). No repite el §2.5: recupera los contratos de DC-26 a DC-28 y los descartes de *Workflow* y *Attempt*, y solo los precisa donde hay evidencia nueva o una tensión no registrada. **Ningún concepto cambia de estado, no se añade ningún concepto, relación ni invariante**; se añade la pregunta Q18 (§9). Evidencia nueva: la entidad ``Task`` de SmolChat-Android (``af1ad0a``, inspeccionada en esta asignación, §2.15), la búsqueda de OGAM (``25ed01f``; :doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §3 a §5 y §9) y la relectura de las precondiciones y flujos de UC-33 a UC-38.

.. _analysis-domain-model-212-segmento:

2.12 Segmento: qué segmentaciones tienen identidad (§128)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

DC-26 no es una representación universal: cada operación fija su propia segmentación y la correspondencia entre segmentaciones depende de la operación. Solo tienen identidad persistente los segmentos de un **resultado publicado** que el Usuario corrige, regenera o referencia; las particiones que una ejecución hace para procesar son información interna de esa ejecución (A-17).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Segmentación (§128)
     - Qué es
     - Quién la produce
     - ¿Identidad persistente?
     - Representación en el modelo
     - Evidencia
   * - Fragmento físico
     - Trozo del audio preparado para el motor
     - La ejecución
     - No: artefacto de ejecución
     - Ninguna (técnico; diccionario, §1.1)
     - UC-33 paso 4 (aceptado)
   * - Ventana de procesamiento
     - Intervalo que el motor procesa de una vez, con o sin solapamiento
     - La ejecución
     - No
     - Ninguna; contraejemplo de DC-26 (A-17)
     - §4.22
   * - Segmento ASR
     - Texto con intervalo que devuelve el motor de transcripción
     - La ejecución; al publicarse, la transcripción
     - Sí desde que se publica como parte de la transcripción; antes es evidencia de recuperación (UC-33 paso 5)
     - DC-26 de la transcripción
     - UC-33 pasos 5 y 6 (aceptados); A5, A6, A7 (propuestos)
   * - Segmento semántico (oración, tema)
     - Agrupación por significado
     - Resumen o identificación de temas
     - No propia: el resumen referencia segmentos de su entrada y los temas son parte de un resultado
     - Parte de DC-11; RC-19
     - UC-35 paso 5 (aceptado); candidato ``F-02``
   * - Intervención de hablante
     - Sucesión de segmentos con el mismo hablante
     - Vista sobre la transcripción
     - No
     - Atributo *hablante* del segmento (§2.5)
     - UC-33 A4 (propuesto)
   * - Unidad de traducción
     - Segmento traducido que corresponde a uno de la entrada
     - La traducción
     - Sí (candidata): unidad de retraducción y de corrección
     - DC-26 de la traducción; RC-36 uno a uno (inferida)
     - UC-34 paso 4 (aceptado: «traduce por segmentos»); A4, A7 (propuestos)
   * - Segmento de subtítulo (línea)
     - Texto con intervalo y límites de lectura
     - Los subtítulos
     - Sí (candidata) dentro de su revisión: unidad de ajuste
     - DC-26 de los subtítulos; RC-36 de varios a varios (candidata)
     - UC-36 paso 3 (aceptado); A3 une o divide, A4 ajusta (propuestos)
   * - Segmento de doblaje
     - Intervalo del texto de destino que se sintetiza y se ajusta
     - El doblaje
     - Sí (candidata): unidad de regeneración; su audio es un resultado intermedio
     - DC-26 del texto de destino más DC-25 por segmento
     - UC-38 paso 4 (aceptado: «la voz de cada segmento»); UC-37 A3, A4; UC-38 A1, A3 (propuestos)
   * - Capítulo
     - Intervalo con nombre
     - El sitio o el procesamiento
     - No como segmento
     - Información complementaria (DC-10) o parte de un resultado (§2.5)
     - UC-02 A11, UC-15 A6, UC-35 A2

**Consecuencias.** (1) RC-36 conserva la cardinalidad **pendiente** en general, pero se conoce su forma por operación: uno a uno inferido en la traducción (UC-34 paso 4) y de varios a varios candidato en los subtítulos (UC-36 A3); el doblaje usa los segmentos de su texto de destino (inferido de UC-38 paso 4). (2) La búsqueda entre transcripciones (:doc:`modelo de capacidades </analysis/capabilities>`, §15.3) localiza un **segmento de una revisión**: necesita la identidad estable de DC-26 y, si la transcripción es temporizada, su intervalo (IN-16 impide inventarlo). (3) Ninguna partición de la ejecución define la identidad de un segmento publicado: cambiar el motor o su ventana no debe cambiar los segmentos ya publicados de una revisión (inferencia; preservación de IN-14). **Preguntas:** Q11 y Q18.

.. _analysis-domain-model-213-revision:

2.13 Revisión: revisión de un resultado, versión de modelo y nueva ejecución (§129)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Criterio de lectura de las autoridades vigentes: una **revisión** (DC-27) es otra versión del **mismo** resultado con la **misma** especificación; un cambio de la especificación produce un **resultado distinto** que coexiste (IN-15); un cambio que solo afecta a la ejecución produce una **ejecución** distinta (BR-55 (1) y (2)). El criterio es inferencia del análisis a partir de BR-55, IN-15 y UC-33 A6; no es una regla aprobada.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Cambio (§129)
     - Efecto en el modelo
     - Fundamento
     - Estado
   * - Corrección de una transcripción
     - Revisión del mismo resultado; origen «revisada»
     - UC-33 A6
     - Candidato (flujo propuesto)
   * - Corrección de una traducción
     - Revisión; los derivados de la revisión superada dejan de ser reutilizables para la nueva y no se borran
     - UC-34 A7, UC-38 A1; IN-14; BR-55 (4)
     - Candidato
   * - Reproceso de una selección con la misma especificación
     - Revisión que registra qué segmentos cambiaron
     - UC-33 A7 (parámetros que no cambian el resultado)
     - Candidato
   * - Reproceso de una selección con otro modelo, o regeneración de segmentos con otra voz
     - **Tensión**: BR-55 (1) incluye el modelo (cuando cambia el resultado) y los atributos que afectan al resultado en la especificación; una revisión con segmentos de dos especificaciones no tiene una especificación única
     - UC-33 A7, UC-37 A4, UC-38 A3 (propuestos) frente a BR-55 (1) (aprobada en su orientación)
     - **Pendiente** (Q18)
   * - Cambio de glosario o de criterios de una traducción
     - Si forman parte de la especificación: resultado distinto que coexiste, no revisión; si el Usuario los aplica corrigiendo segmentos: revisión
     - BR-55 (1); IN-15; propósito como atributo (propuesta del candidato ``C-04``)
     - Pendiente (Q16)
   * - Regeneración de voz sin cambio de especificación (reanudar, segmento fallido)
     - Ni revisión ni resultado nuevo: se completan los fragmentos que faltan (resultados intermedios)
     - UC-37 A3, UC-38 A6; DC-25
     - Candidato
   * - Cambio de configuración que solo afecta a la ejecución (hilos, backend, destino)
     - Nueva ejecución de la misma especificación; si el Usuario pide generar otra vez, un resultado nuevo de la misma especificación, no una revisión
     - BR-55 (1), (2); UC-33 A1 («generar otro»)
     - Inferido
   * - Otra versión del modelo de inferencia
     - Otro modelo (identidad de DC-18); nunca revisión de un resultado
     - UC-39 A5; §4.18; A-19
     - Atributo de identidad (preservado)
   * - Reconstrucción de un índice de búsqueda
     - Técnico: ni revisión ni resultado del Usuario; el índice sigue a la revisión vigente
     - §2.6 (Semantic Index); OGAM borra todos los vectores al cambiar el codificador y reindexa después (:doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §5 y SR-03)
     - Técnico
   * - Conservación de antecedentes
     - Qué revisiones anteriores se conservan
     - UC-33 A6 («conserva la anterior»); NEED-07 (almacenamiento)
     - Pendiente (Q11, parte no resuelta)
   * - Validez de dependientes
     - Un derivado de una revisión superada no es reutilizable para la nueva y no se sustituye sin petición explícita
     - IN-14; BR-55 (4), aprobada en su orientación; BR-53 (D-22) solo por extensión interpretativa (reemplazo de archivos)
     - Parte resuelta de Q11 (§9.1) en lo que sostiene BR-55 (4); la no sustitución sin petición explícita es inferencia por decidir (QA142-S-02)

**Cuatro sentidos que no se mezclan** (A-19): revisión de un resultado (DC-27), revisión de un modelo (atributo de DC-18), revisión de contexto de un perfil de acceso (vocabulario) y ejecución (DC-21). La relación de sucesión de RC-37 (0..1 — 0..1) se conserva candidata.

.. _analysis-domain-model-214-destino-de-ejecucion:

2.14 Destino de ejecución: dominio o perspectiva de soporte (§130)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Lo que ya fijan las autoridades.** (1) BR-55 (1), aprobada en su orientación: el dispositivo y el backend no forman parte de la especificación y «se registran en la ejecución». (2) Las precondiciones de UC-33, UC-34, UC-35, UC-37 y UC-38 admiten «un proveedor configurado por el User» y el paso 1 de los flujos básicos aceptados de UC-33 a UC-35 hace que el User elija el modelo o el motor (el de UC-37 y UC-38 elige voz, texto o medio, no modelo ni motor; QA142-S-02); que las precondiciones estén aceptadas es inferencia, porque la aceptación de la 2.7.0 nombra el objetivo y el flujo básico. (3) UC-34 A5 (propuesto) avisa antes de que el texto salga del equipo. (4) D-28 sigue **pendiente** en «local o remoto». (5) La visión, principio 5 (propuesta), prefiere el procesamiento local cuando resulte adecuado, y D-17 difiere el servidor de integración remota.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Valor (§130)
     - ¿Es un destino de ejecución?
     - Lo que el Usuario necesita saber o decidir
     - Lo que es técnico
     - Autoridad
   * - Dispositivo actual
     - Sí: «esta instalación», el valor por omisión
     - Que el procesamiento no sale del equipo; si la operación puede hacerse sin conexión
     - Runtime, backend, acelerador, hilos, residencia del modelo
     - BR-55 (1); visión, principio 5
   * - Dispositivo vinculado (computadora o teléfono propio)
     - Sí, candidato: «otro equipo propio vinculado»; computadora y teléfono son el mismo valor con distinto equipo
     - Qué equipo procesa y que la información sale de este equipo pero no del control del Usuario
     - Descubrimiento, emparejamiento, transporte, puerto, servicio del sistema operativo
     - DC-28; NEED-07; sin caso de uso (D-28)
   * - Servidor propio
     - Sí, si el Responsable lo admite: mismo lado de la frontera de control que un equipo vinculado
     - Igual que el equipo vinculado
     - Instalación y administración del servicio
     - Diccionario, §1.1 (*self-hosted*); D-17 (diferido); D-28
   * - Proveedor externo autorizado
     - Sí: la información sale del control del Usuario hacia un tercero
     - Que el contenido o el texto salen hacia ese proveedor antes de empezar; la credencial del proveedor; el coste si existe
     - Protocolo, API, modelo del proveedor
     - Precondiciones de UC-33 a UC-35, UC-37 y UC-38; UC-34 A5; SUP-SEC01; D-28
   * - Importación de un resultado existente
     - **No**: no hay ejecución, sino un origen de la procedencia (importado)
     - Que el resultado fue aportado y no generado
     - —
     - Q9; UC-34 A6, UC-38 A2 (propuestos)
   * - Actividad sin inferencia (multiplexar, exportar, convertir formato)
     - No tiene sentido elegirlo: ocurre en esta instalación
     - Nada propio
     - Componente multimedia
     - BR-52; inferencia del análisis

**Conclusión (inferencia del análisis).** Lo que pertenece al dominio del Usuario es la **frontera de control**: si la información queda en este equipo, pasa a otro equipo bajo su control o sale hacia un tercero, y qué equipo o proveedor procesa. Todo lo demás (cómo se elige, cómo se transporta, con qué recursos) es perspectiva de soporte al procesamiento. DC-28 **sigue candidato** y se precisa su perspectiva como *D* (frontera de control y elección) con resolución técnica *S*; su cardinalidad (RC-39, Ejecución \* — 1 Destino) se conserva candidata. **Ninguna invariante ni relación hace obligatorio un destino distinto de esta instalación**: DC-28 no introduce un servidor obligatorio. Las partes de Q13 resueltas y pendientes están en el §9.1.

.. _analysis-domain-model-215-workflow-y-attempt:

2.15 Workflow y Attempt: evidencia nueva (§131, §85, §86)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Fundamento vigente de los descartes.** *Workflow* (§2.9): ninguna necesidad, regla ni caso de uso pide definir, conservar o repetir una secuencia elegida por el Usuario; encadenar es pedir sobre un resultado (RC-19); UC-38 es una operación compuesta fija «no un diseñador genérico de flujos de trabajo»; los perfiles ya repiten preferencias. *Attempt* (§2.8): propiedad del job (``attempt_count``), que solo crece con el reintento del Usuario (BR-15); la recuperación no gasta intentos (BR-19).

**Evidencia nueva: la entidad Task de SmolChat-Android** (``af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3``, Apache-2.0; inspeccionada, sin ejecución):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - ¿Representa…? (§85)
     - Comportamiento efectivo (ruta y líneas)
     - Respuesta
   * - Definición reutilizable de actividad
     - ``Task`` solo tiene ``id``, ``name``, ``systemPrompt``, ``modelId`` y ``shortcutId`` (``data/TasksDB.kt``, l. 28 a 37); no tiene entradas, resultado, pasos ni estado
     - No: no define una actividad sobre entradas
   * - Configuración o preset
     - Al elegirla se crea una conversación nueva copiando nombre, instrucción de sistema y modelo (``ChatScreenViewModel.kt``, l. 396 a 411; ``AppDB.addChat``, l. 66 a 93, con los demás parámetros de la configuración global); editar la conversación no cambia la tarea (``strings.xml``, l. 30)
     - **Sí**: preset con nombre que se copia al usarse, sin vínculo posterior
   * - Prompt template
     - Instrucción de sistema fija; la plantilla de conversación viene del modelo (``model.chatTemplate``)
     - Solo como instrucción de sistema
   * - Modelo asociado
     - ``modelId`` copiado en ``llmModelId`` de la conversación
     - Sí, como valor del preset
   * - Acceso directo
     - ``shortcutId`` guarda el identificador de un acceso directo dinámico de Android que abre la conversación con ``task_id`` (``ui/components/TasksList.kt``, l. 124 a 160; ``ChatActivity.kt``, l. 139 a 147)
     - Sí, de la interfaz de la plataforma
   * - Operación ejecutable
     - La conversación de tarea no guarda historial: se borran los mensajes antes de cada consulta (``ChatScreenViewModel.kt``, l. 739 a 743) y se carga con ``storeChats = !isTask`` (l. 240; ``LLMInference.cpp``, l. 125 a 128 y 271)
     - No: es una conversación sin estado, sin cola, resultado ni reintento

**Disposición de la evidencia.** Task de SmolChat **no es un Job** (DC-08) ni un *workflow*: es una configuración reutilizable que se copia al pedir, la misma semántica que el perfil de descarga (DC-14, RC-14, BR-33, IN-09) y que el perfil de procesamiento de UC-18 A10 (propuesto). ``ALREADY_COVERED`` en su semántica de copia; ``EXTENDS_EXISTING`` para el perfil de procesamiento (alternativa (b) de Q12); ``NOT_APPLICABLE`` el acceso directo del lanzador (interfaz de plataforma) y la conversación sin estado (ehangor no es una aplicación de chat). Sin pruebas sobre Task en el repositorio (``app/src/test``).

**Escenarios repetibles del §86.**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Escenario
     - Conceptos existentes que lo atienden
     - Hueco
     - ¿Reabre Workflow?
   * - A. Traducir una transcripción con criterios técnicos ya establecidos
     - Petición de traducción (UC-34) con propósito y glosario como atributos de la especificación (BR-55 (1)); perfil de procesamiento que los guarda (UC-18 A10)
     - Propósito sin regla (``C-04``); naturaleza del glosario (Q16)
     - No
   * - B. Traducir 40 conferencias con el mismo glosario, idioma y criterios
     - Colección (DC-17) para reunir las entradas; una petición por entrada con la misma especificación fijada al encolar (IN-09, D-19); reutilización (BR-55 (4))
     - Ningún flujo pide una operación para todos los elementos de una colección (UC-40 A2 solo obtiene pendientes); glosario compartido (Q16)
     - No: es pedir lo mismo sobre una selección (alternativa (a) de Q12)
   * - C. Subtítulos de varios videos con preferencias comunes
     - UC-36 con perfil de procesamiento (UC-18 A10 nombra el formato de subtítulos)
     - Solo la aprobación de UC-18 A10
     - No
   * - D. Obtener, transcribir y traducir una colección con una secuencia reutilizable
     - UC-40 A2 (obtener pendientes, propuesto); UC-33 y UC-34; una operación crea las entradas que le faltan como resultados reutilizables (UC-35 A1; UC-38 pasos 2 y 3)
     - UC-34 exige una entrada textual existente (precondición): traducir un contenido sin transcripción no tiene flujo análogo a UC-35 A1
     - No, salvo que el Usuario quiera **nombrar** y reutilizar secuencias arbitrarias (alternativa (d)); ninguna evidencia nueva lo pide

**Recuperación, regeneración y reintento.** Diferencia entre trabajo y realización concreta: Job frente a Ejecución (§2.8, sin cambio). Reintento frente a nueva solicitud: el reintento es del mismo job y suma un intento (BR-15); una nueva solicitud es otra petición, clasificable como duplicado, variante o ampliación (BR-32, RC-32). Regeneración: revisión o resultado nuevo según el §2.13 (Q18). Ninguna de las tres necesita *Attempt* como concepto.

**Disposición.** *Workflow* y *Attempt* **siguen descartados** (preservado; ninguna evidencia nueva aporta una justificación semántica). Los escenarios B y D dejan dos huecos funcionales que no son conceptos: pedir una operación sobre los elementos de una colección y que la traducción obtenga la transcripción que le falta. Se entregan como propuestas en la :doc:`trazabilidad </requirements/traceability>`, §13.4.

.. _analysis-domain-model-3-ambiguedades:

3. Ambigüedades
---------------

A-01 a A-05 son las de la 1.0.0 y conservan su texto; A-06 a A-15 son de la 1.4.0; A-16 a A-19, de la 1.4.1. El tratamiento terminológico de cada término (sinónimos, polisémicos, heredados) está en el :ref:`diccionario, §4 <analysis-domain-dictionary-4-sinonimos-polisemia-y-ambiguedades>`.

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
   * - A-16
     - cualificación / cualificado
     - Estado de cualificación de un concepto de este modelo (§2.1); veredicto de cualificación de inferencia sobre una unidad modelo–runtime–hardware–configuración–actividad (investigación de cualificación, §10; ``QUALIFIED``); ``QUALIFIED`` de las referencias de ehangor («aplicabilidad evaluada»); *device qualification* del vocabulario §1.3 (técnico)
     - Resuelta en el diccionario: en el dominio «cualificado» solo califica conceptos; el veredicto se nombra siempre «veredicto de cualificación de inferencia» (QF-14)
   * - A-17
     - segmento
     - Segmento de un resultado (DC-26), ventana o fragmento de procesamiento (técnico, sin identidad para el Usuario), segmento de subtítulo (línea de presentación) y segmento de doblaje (unidad de producción)
     - Resuelta en el diccionario: sin calificar, «segmento» es el del resultado; los demás se califican
   * - A-18
     - pista
     - Pista contenida en un archivo multimedia (representación) frente a pista producida como resultado (pista de voz, pista doblada)
     - Resuelta en el diccionario (§2.5)
   * - A-19
     - revisión
     - Revisión de un resultado (DC-27), revisión de un modelo (identidad de DC-18), revisión de contexto de un perfil de acceso (DC-15) y «revisión del guion» como acción del Usuario; en VoiceBlueprintPro, contador de concurrencia (``segments_rev``)
     - Resuelta en el diccionario: siempre calificada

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
- **Identidad:** nombre y versión (inferido). **Precisión de la 1.4.1:** la versión es una revisión inmutable de su contenido (UC-39 A5: «otra versión se obtiene como modelo distinto»; revisiones por *commit* y resumen de los archivos en VoiceBlueprintPro, VBP-18, y en la unidad de cualificación); los archivos auxiliares que el modelo necesita (tokenizer, vocoder, datos de fonemización) forman parte de él y pueden tener licencias propias (hallazgos de inferencia INF-03, INF-07, propuesta). La revisión es atributo de identidad, no concepto (§2.5).
- **Relaciones:** RC-23, RC-40.
- **Restricciones:** distinto de su runtime y su backend.
- **Invariantes:** —
- **Ejemplos:** un modelo de reconocimiento del habla.
- **Contraejemplos:** el runtime que lo ejecuta; una dependencia del producto (UC-27).
- **Diferencias:** con la voz (candidato) y con las dependencias; con el veredicto de cualificación de inferencia, que no es un estado del modelo (A-16).
- **Evidencia:** UC-39; vocabulario §1.3.
- **Estado:** cualificado. Sin modelo de estados: de los once términos de estado del §84 de la 1.4.1 solo «instalado» es condición del dominio y no tiene condiciones intermedias que las reglas distingan (hallazgos de inferencia, §11.2); el modelo de comportamiento no cambia.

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
     - RC-22, RC-23, RC-39
     - RC-25
     - RC-25, RC-34
     - RC-33, RC-40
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
     - Aprobada solo la orientación; sin regla para la obtención; el vocabulario la define con «intentos» (DV-05). 1.4.1: su responsabilidad se limita a las condiciones de la realización; el avance recuperable no es suyo (§2.8)
     - UC-42 candidato; puede cubrirse con UC-38 y UC-40 (Q4)
     - Solo en flujos propuestos o candidatos
     - UC-43 candidato
     - Solo en el diseño

4.22 Candidatos de la 1.4.1 (DC-26 a DC-28)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - DC-26 Segmento (``segment``)
     - DC-27 Revisión de un resultado (``output revision``)
     - DC-28 Destino de ejecución (``execution target``)
   * - Definición
     - Parte con identidad estable de un resultado textual o temporal: texto, intervalo en el medio si se conoce y hablante si se distingue
     - Versión conservada de un resultado que el Usuario corrige o reprocesa; la más reciente es la vigente
     - Dónde ocurre una ejecución tal como lo distingue el Usuario: esta instalación, otro equipo propio vinculado o un proveedor externo
   * - Propósito
     - Corregir, regenerar y reanudar solo lo necesario, y hacer corresponder los productos de un mismo contenido
     - Corregir sin perder la versión de la que derivan otros resultados
     - Que el Usuario sepa y decida qué información sale del equipo y dónde se procesa (NEED-07, NEED-11)
   * - Responsabilidad
     - Unidad de corrección (UC-33 A6), de reproceso (A7, UC-34 A4), de regeneración (UC-37 A4, UC-38 A3) y de reanudación (UC-33 A5); clave de correspondencia entre productos
     - Ser la entrada exacta de los resultados derivados (RC-38) y conservar la anterior (UC-33 A6)
     - Ser una condición de la ejecución, nunca de la especificación (BR-55 (1))
   * - Perspectiva (1.4.2)
     - D (segmentos de resultados publicados); las particiones de la ejecución son S (§2.12)
     - D
     - D en la frontera de control (este equipo, otro equipo propio, un tercero) y la elección; S en su resolución técnica (§2.14)
   * - Identidad
     - Propia dentro de su resultado y estable entre revisiones (candidata)
     - Identidad del resultado más su posición en la sucesión (candidata)
     - Pendiente
   * - Relaciones
     - RC-35, RC-36
     - RC-37, RC-38
     - RC-39
   * - Cardinalidades (1.4.2)
     - RC-35 Resultado derivado 1 — \* Segmento (candidata); RC-36 pendiente, con forma conocida por operación: uno a uno en la traducción (inferida), de varios a varios en los subtítulos (candidata)
     - RC-37 Resultado 1 — 1..\* Revisión y sucesión 0..1 — 0..1 (candidatas); RC-38 una revisión por entrada (candidata)
     - RC-39 Ejecución \* — 1 Destino (candidata); una importación no tiene ejecución ni destino
   * - Invariantes
     - IN-16
     - IN-14
     - —
   * - Restricciones (1.4.2)
     - No hay representación universal; ninguna partición de la ejecución define un segmento publicado
     - Revisión, versión de modelo y nueva ejecución son cosas distintas (§2.13)
     - Nunca un servidor obligatorio; ninguna relación exige un destino distinto de esta instalación
   * - Contraejemplo
     - Una ventana de audio de 30 s del procesamiento (técnica, A-17)
     - Un contador de concurrencia (VBP-08); un borrador no publicado (DC-23)
     - El backend o el hardware (solución); la instalación como lugar de estado (DC-20)
   * - Diferencias
     - Con la marca temporal (atributo) y con el capítulo (intervalo con nombre)
     - Con el borrador (no publicado) y con una traducción de otro propósito (resultado distinto, IN-15)
     - Con el dispositivo (descartado) y con la instalación, que puede ser destino pero también guarda estado. 1.4.2: el equipo vinculado puede ser un teléfono o una computadora y el destino se elige por operación, no por equipo (ningún equipo es cliente o servidor fijo); el servidor HTTP de un teléfono es un mecanismo, no un destino que distinga el Usuario
   * - Evidencia
     - UC-33 (objetivo aceptado); flujos propuestos citados; VBP (``id`` estable de segmento, PT)
     - Flujos propuestos citados; ``G-07``; contraejemplo VBP-08
     - BR-55 (1), (2); UC-34 A5 (propuesto); hallazgos de inferencia §10.4 (equipos vinculados, NEW_CANDIDATE como necesidad); 1.4.2: :doc:`ejecución entre dispositivos </knowledge-base/research/linked-device-execution-analysis>`, §2 a §10 (OGAM y SmolChat-Android)
   * - Motivo del estado
     - Solo flujos alternativos propuestos le dan identidad estable
     - Solo flujos propuestos
     - Solo un flujo propuesto y una necesidad sin caso de uso; Q13
   * - Preguntas pendientes (1.4.2)
     - Q11, Q18
     - Q11 (parte no resuelta), Q18
     - Q13 (parte no resuelta), Q9 (la importación no es un destino), Q15
   * - Revisión de la 1.4.2
     - Sin cambio de estado; tabla de segmentaciones (§2.12)
     - Sin cambio de estado; criterio frente a nueva ejecución y versión de modelo, y tensión Q18 (§2.13)
     - Sin cambio de estado; perspectiva precisada y valores del §130 (§2.14); la elección del motor la fija el paso 1 de UC-33 a UC-35 (UC-37 y UC-38 solo mencionan modelos o proveedores en precondiciones) y el registro en la ejecución BR-55 (1), aprobada en su orientación

4.23 Especializaciones de Resultado derivado por operación
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

No son conceptos con contrato propio: su identidad, propiedad y procedencia son las de todo resultado derivado (DC-11) y la operación (DC-07) las clasifica. Se nombran porque el Usuario las reconoce como productos (§39) y porque cada operación declara qué exige de sus entradas.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Especialización
     - Operación
     - Entradas
     - Atributos propios
     - Exige de sus entradas
     - Caso de uso
   * - Transcripción
     - Transcribir
     - Contenido o resultado multimedia
     - Idioma (declarado o detectado), temporizada o no, hablantes
     - —
     - UC-33
   * - Traducción
     - Traducir
     - Transcripción, subtítulos o texto (una revisión)
     - Idioma de destino, propósito (propuesto)
     - Nada (conserva los tiempos si existen)
     - UC-34
   * - Subtítulos
     - Generar subtítulos
     - Transcripción o traducción
     - Idioma, formato
     - Marcas temporales
     - UC-36
   * - Resumen
     - Resumir
     - Transcripción o traducción
     - Idioma, alcance (general o por secciones)
     - Nada (referencias a segmentos si existen)
     - UC-35
   * - Voz generada
     - Generar voz
     - Texto o texto temporizado
     - Voz (DC-24), idioma
     - Marcas temporales solo para ajustar a duración (UC-37 A2)
     - UC-37
   * - Pista doblada y medio multilingüe
     - Doblar
     - Contenido, traducción, voz generada, pista de fondo
     - Idioma de la pista
     - Marcas temporales
     - UC-38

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
   * - RC-35
     - Resultado derivado *se compone de* Segmento
     - Composición conceptual
     - Resultado derivado 1 — \* Segmento
     - Candidata
     - UC-33 (objetivo: «con segmentos»); UC-36; un resumen puede no tener segmentos (de ahí \*)
   * - RC-36
     - Segmento *corresponde a* Segmento de una entrada
     - Derivación
     - Pendiente (los subtítulos pueden unir o dividir segmentos, UC-36 A3)
     - Candidata
     - UC-34 («conservando la segmentación»); UC-38 A1 (invalidar solo los segmentos afectados)
   * - RC-37
     - Revisión *es versión de* Resultado y *sucede a* la revisión anterior
     - Composición y sucesión
     - Resultado 1 — 1..\* Revisión; Revisión 0..1 — 0..1 anterior
     - Candidata
     - UC-33 A6 (nueva revisión, conserva la anterior); UC-34 A7
   * - RC-38
     - Resultado derivado *deriva de* una Revisión de cada entrada (precisa RC-19)
     - Derivación
     - Cada entrada resultado: 1 revisión; Revisión 1 — \* derivados
     - Candidata
     - BR-55 (4) («ninguna modificación lo invalidó»); UC-38 A1
   * - RC-39
     - Ejecución *ocurre en* Destino de ejecución
     - Asociación
     - Ejecución \* — 1 Destino
     - Candidata
     - BR-55 (1), (2); UC-34 A5
   * - RC-40
     - Voz *requiere* Modelo de inferencia
     - Dependencia
     - Voz \* — 1 Modelo
     - Candidata
     - UC-43 A2 (no utilizable sin su modelo); UC-43 (objetivo)

RC-31 no se asigna: la relación del acceso comercial con la instalación, la aplicación o una cuenta depende de D-27 (Q8) y no se dibuja.

**Población:** 39 relaciones: 18 conocidas (al menos en un extremo), 9 inferidas y 12 candidatas; 10 tienen una cardinalidad o un extremo pendiente (RC-09, RC-10, RC-24, RC-25, RC-28, RC-29, RC-30, RC-33, RC-34, RC-36). En la 1.4.0 eran 33 (18, 9 y 6; 9 pendientes); la 1.4.1 añade RC-35 a RC-40, todas candidatas, y no cambia la clase de ninguna existente. Los diagramas no dibujan multiplicidad en un extremo pendiente.

.. _analysis-domain-model-6-invariantes:

6. Invariantes
--------------

Condiciones que el dominio debe mantener, cada una con su necesidad conceptual (§84). Una restricción de la implementación actual no se convierte en invariante (ver restricciones heredadas en el §8). IN-14 a IN-16 (1.4.1) son **candidatas**: se apoyan en flujos propuestos o en conceptos candidatos.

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
   * - IN-14
     - Una nueva revisión no modifica la anterior ni los resultados derivados de ella; esos derivados dejan de ser reutilizables para la nueva revisión, pero no se borran (candidata)
     - Preservación de identidad
     - Corregir no destruye lo producido; reutilizar solo lo válido
     - UC-33 A6; UC-38 A1; BR-55 (4); IN-11 (análoga); VBP-04 (PT)
   * - IN-15
     - Dos resultados derivados de la misma entrada con especificación distinta (otro idioma, otro propósito) coexisten; ninguno sustituye al otro sin petición explícita del Usuario (candidata)
     - Condición de consistencia
     - Una traducción para doblaje no reemplaza a la técnica (§41)
     - BR-55 (1); BR-53 (reemplazar solo por petición explícita); propuesta funcional (propósito)
   * - IN-16
     - Una marca temporal o un hablante desconocidos no se inventan: un segmento sin ellos es válido, y la operación que los necesita lo declara como condición de su entrada (candidata)
     - Condición de validez
     - Una transcripción es útil sin tiempos (§39); un tiempo inventado falsearía subtítulos y doblaje
     - UC-34 A3; §4.23; VBP-01 (tiempos ``None`` en lugar de 0)

**Población:** 16 invariantes (13 de la 1.4.0 y 3 candidatas de la 1.4.1).

.. _analysis-domain-model-7-vistas:

7. Vistas del modelo
--------------------

La población (28 conceptos) no cabe en un diagrama legible. Hay cuatro vistas (la cuarta, de la 1.4.1) por necesidad de comprensión (§87), que comparten nombres, identidades y relaciones; no son contextos delimitados ni una decisión de arquitectura. Convenciones: línea continua, relación conocida o inferida; línea discontinua o concepto marcado «candidato», candidata; las cardinalidades solo aparecen donde son conocidas o inferidas. Los diagramas no tienen métodos, tipos técnicos, persistencia ni componentes.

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

7.4 Productos de información, revisiones y destino
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Pregunta:** ¿cómo se relacionan la transcripción, la traducción, los subtítulos y la voz con su contenido, sus segmentos y sus revisiones sin depender del doblaje, y dónde se registra con qué y dónde se produjeron? (§39, §42, §116).

.. figure:: diagrams/domain-model-information-products.svg
   :alt: Resultado derivado con sus especializaciones, segmentos, revisiones, modelo de inferencia, voz, ejecución y destino de ejecución

   Vista de productos de información, revisiones y destino (fuente: ``diagrams/domain-model-information-products.puml``).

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
   * - Correspondencia (1.4.1, ``c933494``)
     - Intento ↔ ``attempt_count``; recuperación ↔ ``recover_from_interruption``
     - ``retry`` suma un intento y conserva formato y parciales (``ehangor/jobs/job.py``, l. 111 a 125); ``recover_from_interruption`` devuelve ``RUNNING`` a ``PENDING`` sin sumar (l. 230 a 245): coincide con BR-15 y con el descarte de *Attempt* (§2.8)
   * - Ausente (1.4.1)
     - Segmento, Revisión, Destino de ejecución; especializaciones de resultado derivado
     - Candidatos sin implementar; ``JobKind`` sigue limitado a ``EXPANSION`` y ``DOWNLOAD``
   * - Posible divergencia
     - ``CANCELLATION_REQUESTED``
     - Mezcla la intención del Usuario (cancelar) con el estado de la ejecución (el worker aún no se detuvo); se analiza en los :ref:`modelos de comportamiento <analysis-behavior-models-1-modelos-de-estados>`

.. _analysis-domain-model-9-decisiones-pendientes:

9. Decisiones pendientes
------------------------

Preguntas para el Responsable; hasta la 1.4.1 ninguna se resolvía aquí. En la 1.4.2 se resuelven **en parte** Q11 y Q13, solo en lo que ya sostienen decisiones vigentes (§9.1) —BR-55, aprobada en su orientación, y el paso 1 de UC-33 a UC-35—; la extensión de BR-53 a revisiones y la inclusión de un proveedor configurado son inferencias por decidir. Se añade Q18. La 1.4.3 añade Q19 y restringe Q9, Q11 y Q13 sin responderlas (§12.10); Q20 y Q21 proceden de los escenarios del usuario (:ref:`procesos, §5.3 <analysis-processes-53-organizacion-desde-la-perspectiva-del-usuario>`) y de las propuestas de ``stakeholder-reconciliation``.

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
   * - Q9
     - ¿Una transcripción, una traducción o una pista que aporta el Usuario es el resultado de una operación de importación (con job) o un elemento sin job, como el medio local (Q5)?
     - Resultado, Transcripción, Traducción; UC-34 A6, UC-38 A2; importar transcripción (propuesta funcional)
     - Con job: identidad y procedencia de DC-10 sin concepto nuevo. Sin job: hace falta la identidad que Q5 tampoco tiene
   * - Q10
     - ¿El guion de doblaje es una traducción con propósito *doblaje* que deriva de la transcripción, un resultado derivado de otra traducción, o una anotación de una traducción (como en VoiceBlueprintPro)?
     - Traducción, Dub Script (§2.6)
     - Las dos primeras dan un resultado con revisiones propias (IN-15); la tercera lo deja sin identidad ni reutilización
   * - Q11
     - ¿Se conservan todas las revisiones anteriores de un resultado o solo algunas, y los derivados de una revisión superada se conservan, se marcan o se regeneran a petición?
     - Revisión (DC-27), IN-14
     - Decide si DC-27 pasa a cualificado y el alcance de IN-14; conservar todo cuesta almacenamiento (NEED-07)
   * - Q12
     - ¿Necesita el Usuario definir y repetir una secuencia de operaciones (por ejemplo, transcribir, traducir y subtitular cada conferencia de un curso)? Alternativas: (a) no, peticiones independientes o por selección con las mismas opciones; (b) un perfil de procesamiento con nombre, análogo al de descarga (DC-14); (c) operaciones compuestas fijas como UC-38; (d) una secuencia definida y nombrada por el Usuario
     - Workflow (descartado), Perfil de descarga, Operación
     - (a) a (c) no reabren Workflow; solo (d) lo haría, como concepto del Usuario y nunca como motor de orquestación
   * - Q13
     - ¿Debe el Usuario conocer y elegir dónde se procesa cada operación (esta instalación, un equipo propio vinculado, un proveedor externo) y debe quedar registrado con el resultado?
     - Destino de ejecución (DC-28), Ejecución (DC-21)
     - Sí: DC-28 y RC-39 pasan a cualificarse con un caso de uso. No: el proveedor externo queda solo como aviso de UC-34 A5
   * - Q14
     - ¿La falta de memoria u otros recursos para una operación es una condición externa que aplaza (DC-12, BR-04) o una incompatibilidad que exige una acción del Usuario (otro modelo, otro destino)?
     - Condición externa, Job
     - Aplazar: amplía el alcance de DC-12 más allá de sitio, red y unidad. Incompatibilidad: es un fallo con motivo propio o un rechazo antes de encolar
   * - Q15
     - ¿Deben los resultados derivados poder reutilizarse en otra instalación del Usuario (escenario del §4, paso 19) conservando su procedencia y sus revisiones?
     - Resultado (identidad), Instalación
     - Sí: la identidad del resultado necesita una parte portable, como la de la petición (BR-32), y el intercambio (UC-22, UC-23) tendría que incluir resultados. No: la reutilización se limita a una instalación
   * - Q16
     - ¿El glosario terminológico es un elemento reutilizable del Usuario (global, por colección o por proyecto) que forma parte de la especificación de una traducción, un resultado derivado del contenido, o ambos?
     - Glossary (§2.6), Proyecto de procesamiento, Traducción
     - Elemento del Usuario: concepto candidato nuevo, análogo a los perfiles. Resultado: especialización de DC-11 (candidatos ``C-05``, ``F-03``). Ambos: dos términos distintos
   * - Q17
     - ¿Debe conservarse por contenido un estado de consumo (posición, pista de audio y subtítulos elegidos), como proponen los hallazgos de reproducción (PB-07)?
     - Contenido, Resultado; C19 (candidata)
     - Sí: concepto candidato o atributo del contenido local. No: es preferencia de la interfaz (diseño)
   * - Q18
     - ¿Un reproceso o una regeneración parcial que cambia un atributo de la especificación (otro modelo en UC-33 A7, otra voz en UC-37 A4 o UC-38 A3) crea una revisión del mismo resultado, con la especificación registrada por segmento, o un resultado distinto que coexiste con el anterior (IN-15)?
     - Revisión (DC-27), Segmento (DC-26), Resultado derivado; BR-55 (1)
     - Revisión: procedencia por segmento y precisión de BR-55 (1). Resultado distinto: esos flujos crean otro resultado reutilizando lo válido (1.4.2, §2.13)
   * - Q19
     - ¿Una corrección de una transcripción que une o divide segmentos, o que mueve sus límites, conserva la identidad de los segmentos afectados (y su correspondencia con los de las traducciones y subtítulos derivados) o crea segmentos nuevos que sustituyen a los anteriores en la nueva revisión? (1.4.3, §12.8)
     - Segmento (DC-26), Revisión (DC-27); RC-35, RC-36
     - Conservar: la correspondencia con los derivados se mantiene para la parte que conserva la identidad. Crear nuevos: la correspondencia con la revisión anterior se registra aparte. No admitir: la transcripción solo corrige texto y tiempos (UC-33 A6)
   * - Q20
     - ¿Puede el Usuario eliminar un contenido obtenido y conservar sus resultados derivados (transcripción, traducción)? ¿Qué queda de la procedencia de esos resultados? (escenario ES-15)
     - Contenido (DC-01), Resultado derivado, Procedencia
     - Ninguna regla examinada lo resuelve: BR-18 trata la purga de registros, BR-52 la eliminación de un resultado propio sin efecto declarado sobre sus derivados e IN-07 la organización. Conservar: la procedencia debe sobrevivir a la eliminación de su origen. No conservar: eliminar un contenido arrastra o bloquea sus derivados
   * - Q21
     - ¿El progreso de estudio (qué conferencias o pasajes ha estudiado el Usuario) forma parte del estado de consumo (Q17, PB-07), es un concepto del dominio o no responde a ninguna necesidad? (escenarios ES-11 y ES-18; la anotación es Q3)
     - Contenido, Colección; C19 (candidata)
     - Hipótesis sin fuente declarada. Estado de consumo: se resuelve con Q17. Concepto: candidato nuevo con necesidad por registrar. Ninguna necesidad: queda fuera del modelo

**Revisión de Q1 a Q8 en la 1.4.1.** Ninguna se resuelve: todas piden una decisión del Responsable y la evidencia nueva solo las informa.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Pregunta
     - Evidencia nueva
     - Estado
   * - Q1
     - Ninguna en ehangor; VoiceBlueprintPro no tiene colecciones
     - Abierta
   * - Q2
     - La pista de subtítulos incorporada crea un resultado nuevo (UC-36 A6), lo que separa la variante del complementario incorporado
     - Abierta (informada)
   * - Q3
     - Ninguna
     - Abierta
   * - Q4
     - VBP-10 confirma un proyecto que referencia y no contiene; se añaden los sentidos del §2.7
     - Abierta (informada)
   * - Q5
     - El escenario del §4 («incorporar») y las importaciones (Q9) amplían su alcance
     - Abierta; relacionada con Q9
   * - Q6
     - El avance de la obtención pertenece al job (``retry`` conserva parciales, §2.8)
     - Abierta, acotada a registrar las condiciones de la ejecución
   * - Q7
     - Ninguna
     - Abierta (DV-10, BR-46)
   * - Q8
     - Ninguna
     - Abierta

.. _analysis-domain-model-91-preparacion-de-q9-a-q18:

9.1 Preparación de Q9 a Q18 (1.4.2, §132)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

El texto exacto de Q9 a Q17 se copia de la tabla anterior, que no cambia; Q18 es nueva. Prioridad del §132: Q9, Q11 y Q13. **Solo se resuelven las partes que ya sostiene una decisión vigente**, citada en cada caso; el resto se prepara para el Responsable. Ninguna recomendación es una decisión. La síntesis para la decisión D141-08 está en el §9.2.

**Q9**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Contenido
   * - Texto exacto
     - ¿Una transcripción, una traducción o una pista que aporta el Usuario es el resultado de una operación de importación (con job) o un elemento sin job, como el medio local (Q5)?
   * - Contexto
     - El Usuario aporta texto o pistas que ya tiene; UC-34 A6 y UC-38 A2 los registran «con esa procedencia» y el candidato ``B-02`` pide importar una transcripción
   * - Conceptos afectados
     - Resultado (DC-10), especializaciones de DC-11, Contenido y medio local (Q5); no Destino de ejecución (una importación no tiene ejecución, §2.14)
   * - Necesidades
     - NEED-05; NEED-04 (localizar lo aportado con su procedencia)
   * - Capacidades
     - C16.1, C16.2, C16.6; C04
   * - Casos de uso
     - UC-33 (A2, flujo de importación propuesto), UC-34 A3 y A6, UC-38 A2, UC-40 (medio local)
   * - Alternativas
     - (a) operación de importación con job: el resultado tiene la identidad y la procedencia de DC-10, con origen «importado»; (b) elemento sin job con identidad propia, como el medio local (Q5); (c) borrador de un proyecto de procesamiento (DC-23; UC-42 candidato)
   * - Evidencia existente
     - DC-10 (identidad: job más clave del resultado); BR-29 (resultado de un job); IN-03, IN-04 (la propiedad exige que el job registre el archivo); VoiceBlueprintPro: historial de transcripciones independientes sin referencia al medio, contraejemplo de procedencia (:doc:`capacidades </analysis/capabilities>`, §14.1)
   * - Evidencia nueva (1.4.2)
     - OGAM identifica cada documento importado por el SHA-256 del archivo copiado y rechaza duplicados, sin job (:doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §3 filas «Importación» e «Identidad de documentos»): prueba que (b) es realizable, no que ehangor lo necesite
   * - Restricciones
     - IN-05 (procedencia); IN-04 y BR-31: importar no da la propiedad del archivo original del Usuario (inferencia: haría falta una copia, BR-52)
   * - Consecuencias
     - (a) no necesita concepto nuevo; (b) exige la identidad que Q5 tampoco tiene y abre dos sistemas de identidad; (c) depende de UC-42
   * - Recomendación
     - (a), y decidir Q5 con el mismo criterio (incorporar como operación), para tener un solo sistema de identidad
   * - Actividades condicionadas
     - Flujo «Importar una transcripción» (``B-02``), UC-34 A6, UC-38 A2, incorporar archivo local (``A-01``); FR de UC-33 y UC-34 en la 1.5.0
   * - Autoridad de aprobación
     - Responsable (D141-08); redacción de flujos: agente ``requirements`` en la 1.5.0
   * - Estado tras la 1.4.2
     - Abierta: BR-29 define el resultado de un job, pero ninguna decisión excluye resultados sin job

**Q10**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Contenido
   * - Texto exacto
     - ¿El guion de doblaje es una traducción con propósito *doblaje* que deriva de la transcripción, un resultado derivado de otra traducción, o una anotación de una traducción (como en VoiceBlueprintPro)?
   * - Contexto
     - UC-38 paso 3 obtiene el texto de destino; la traducción para doblaje cambia naturalidad y duración; la propuesta funcional (:doc:`capacidades </analysis/capabilities>`, §14.2) dice que el guion deriva de una traducción
   * - Conceptos afectados
     - Traducción (DC-11), Dub Script (§2.6), Borrador (DC-23), Segmento (DC-26)
   * - Necesidades
     - NEED-05, NEED-13
   * - Capacidades
     - C16.2, C16.6
   * - Casos de uso
     - UC-34; UC-38 paso 3 y A1
   * - Alternativas
     - (a) traducción con propósito *doblaje* derivada de la transcripción; (b) resultado derivado de otra traducción (adaptación); (c) anotación de una traducción (VoiceBlueprintPro)
   * - Evidencia existente
     - VBP-05 (anotación, sin identidad); IN-15; propuesta del §14.2 de capacidades
   * - Evidencia nueva (1.4.2)
     - Ninguna localizada en esta asignación (OGAM y SmolChat no tienen doblaje)
   * - Restricciones
     - IN-15: no sustituye a la traducción técnica; BR-55 (1)
   * - Consecuencias
     - (a) y (b) dan un resultado con revisiones propias; (c) no permite reutilizarlo ni corregirlo sin tocar la traducción; con (b), UC-38 A1 corrige el guion y no la traducción técnica
   * - Recomendación
     - (b), coherente con la propuesta funcional; (a) equivale a (b) cuando no existe traducción técnica previa
   * - Actividades condicionadas
     - FR de UC-38 paso 3 y A1; candidatos ``E-04`` y ``E-07``
   * - Autoridad de aprobación
     - Responsable
   * - Estado tras la 1.4.2
     - Abierta

**Q11**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Contenido
   * - Texto exacto
     - ¿Se conservan todas las revisiones anteriores de un resultado o solo algunas, y los derivados de una revisión superada se conservan, se marcan o se regeneran a petición?
   * - Contexto
     - UC-33 A6 conserva la revisión anterior; IN-14 dice que los derivados de una revisión superada dejan de ser reutilizables pero no se borran; conservar todo cuesta almacenamiento
   * - Conceptos afectados
     - Revisión (DC-27), Segmento (DC-26), IN-14, RC-37, RC-38
   * - Necesidades
     - NEED-05 (corregir sin perder), NEED-07 (almacenamiento), NEED-02 (continuidad)
   * - Capacidades
     - C16.1, C16.2, C16.4, C16.6
   * - Casos de uso
     - UC-33 A6, A7; UC-34 A7; UC-36 A2 a A4; UC-38 A1
   * - Alternativas
     - Retención: (a) todas; (b) la vigente y las que tienen derivados conservados; (c) las N últimas o configurable. Derivados: (x) conservar y marcar; (y) regenerar a petición; (z) regenerar automáticamente
   * - Evidencia existente
     - BR-55 (4) («ninguna modificación lo invalidó»); BR-53 (D-22: reemplazo solo por petición explícita); IN-14 (candidata); VBP-08 (contador, no historial)
   * - Evidencia nueva (1.4.2)
     - OGAM no tiene revisiones de documentos: un archivo cambiado es otro documento, y al cambiar el codificador borra todos los vectores (:doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §3 fila «Actualización», §5 y SR-03): el índice sigue a lo vigente y no guarda historial
   * - Restricciones
     - IN-05: sin la revisión de la que deriva un resultado conservado se pierde su procedencia exacta (RC-38)
   * - Consecuencias
     - Decide si DC-27 pasa a cualificado, el alcance de IN-14 y la consulta del historial (``G-07``)
   * - Recomendación
     - Retención (b) como mínimo, con más retención configurable; derivados (x) y regeneración solo a petición (y)
   * - Actividades condicionadas
     - FR de UC-33 A6 y A7, UC-34 A7, UC-38 A1; candidatos ``B-08`` y ``G-07``
   * - Autoridad de aprobación
     - Responsable
   * - Estado tras la 1.4.2
     - **Resuelta en parte** (§9.1), solo en la orientación aprobada de BR-55: por BR-55 (4), un derivado de una revisión superada no es reutilizable para la nueva; BR-55 está «aprobada en su orientación; las condiciones por tipo de operación están por cualificar» (:doc:`reglas de negocio </requirements/business-rules>`), de modo que esta parte hereda esa condición. **Inferencia, por decidir:** que el derivado no sustituya ni sea sustituido por el de la nueva revisión sin petición explícita extiende BR-53 (D-22), que regula el reemplazo de **archivos** existentes (UC-02 A18, UC-03 A7), a revisiones de resultados derivados; esa extensión es interpretación propuesta, no decisión vigente. Abiertas: retención, conservación o regeneración de los derivados y la extensión de BR-53. *Precisión QA142-S-02:* la redacción anterior atribuía a BR-53 (D-22) la no sustitución como decisión vigente y no indicaba el estado de BR-55

**Q12**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Contenido
   * - Texto exacto
     - ¿Necesita el Usuario definir y repetir una secuencia de operaciones (por ejemplo, transcribir, traducir y subtitular cada conferencia de un curso)? Alternativas: (a) no, peticiones independientes o por selección con las mismas opciones; (b) un perfil de procesamiento con nombre, análogo al de descarga (DC-14); (c) operaciones compuestas fijas como UC-38; (d) una secuencia definida y nombrada por el Usuario
   * - Contexto
     - Escenarios del §86 de la instrucción 1.4.2 (A a D) y entidad ``Task`` de SmolChat (§2.15)
   * - Conceptos afectados
     - Workflow (descartado), Perfil de descarga (DC-14), Operación (DC-07), Colección (DC-17)
   * - Necesidades
     - NEED-02, NEED-04, NEED-05
   * - Capacidades
     - C06, C16, C17
   * - Casos de uso
     - UC-18 A10 (propuesto), UC-33 a UC-36, UC-38, UC-40 A2
   * - Alternativas
     - (a) a (d) del §9, sin cambio
   * - Evidencia existente
     - §2.9; D-19 (perfiles fijados al encolar, aprobada); UC-38 (operación compuesta fija); UC-35 A1
   * - Evidencia nueva (1.4.2)
     - Task de SmolChat es un preset copiado al usarse, no una secuencia (``data/TasksDB.kt``, l. 28 a 37; ``ChatScreenViewModel.kt``, l. 396 a 411): respalda (b) y no (d). Los cuatro escenarios se atienden con (a) y (b) más dos flujos que faltan (§2.15)
   * - Restricciones
     - Instrucción 1.4.2, §5: sin motor de flujos; visión, §9: ninguna forma de organizar es obligatoria
   * - Consecuencias
     - (a) a (c) no reabren Workflow; (d) lo reabriría como concepto del Usuario
   * - Recomendación
     - (a) y (b): aprobar UC-18 A10 y añadir los flujos «procesar los elementos de una colección» y «traducir un contenido sin transcripción previa» (análogo a UC-35 A1); no (d)
   * - Actividades condicionadas
     - UC-18 A10; flujos propuestos en la :doc:`trazabilidad </requirements/traceability>`, §13.4; candidato ``G-01``
   * - Autoridad de aprobación
     - Responsable
   * - Estado tras la 1.4.2
     - Abierta; la evidencia nueva no justifica (d)

**Q13**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Contenido
   * - Texto exacto
     - ¿Debe el Usuario conocer y elegir dónde se procesa cada operación (esta instalación, un equipo propio vinculado, un proveedor externo) y debe quedar registrado con el resultado?
   * - Contexto
     - Precondiciones de UC-33, UC-34, UC-35, UC-37 y UC-38: modelo local o «proveedor configurado por el User»; UC-34 A5 avisa antes de que el texto salga del equipo; D-28 pendiente en «local o remoto»
   * - Conceptos afectados
     - Destino de ejecución (DC-28), Ejecución (DC-21), RC-39
   * - Necesidades
     - NEED-07, NEED-11, NEED-08
   * - Capacidades
     - C09, C16 (dimensión «control», §6); CAP-AI-05
   * - Casos de uso
     - UC-33 a UC-35, UC-37, UC-38 (paso 1 y precondiciones); UC-34 A5; UC-39
   * - Alternativas
     - Conocer: (a) solo cuando la información sale del equipo; (b) siempre. Elegir: (c) el motor, como ya hacen los flujos aceptados; (d) también un equipo vinculado o un servidor propio. Registrar: (e) en la ejecución; (f) también visible en la procedencia del resultado; (g) visible solo cuando no es esta instalación (alternativa intermedia propuesta por el agente ``linked-devices``)
   * - Evidencia existente
     - BR-55 (1): el dispositivo y el backend no forman parte de la especificación y se registran en la ejecución; paso 1 de los flujos básicos aceptados; hallazgos de inferencia de la 1.4.1 (§10.4, equipos vinculados)
   * - Evidencia nueva (1.4.2)
     - Valores del §130 contrastados (§2.14): la importación y las actividades sin inferencia no son destinos. Según :doc:`ejecución entre dispositivos </knowledge-base/research/linked-device-execution-analysis>`, §2: OGAM registra el equipo que ejecuta y el solicitante en la ejecución sincronizada de una tarea (pruebas del submódulo privado, no ejecutables); SmolChat-Android no registra destino ni cliente y sustituye en silencio el modelo pedido en su servidor (contraejemplo)
   * - Restricciones
     - Ningún destino obligatorio distinto de esta instalación; SUP-SEC01 (credenciales del proveedor); BR-49 no decide por sí misma local o remoto
   * - Consecuencias
     - Sí a (d): DC-28 y RC-39 se cualifican con un caso de uso; no: el proveedor externo queda como opción del motor y aviso de UC-34 A5
   * - Recomendación
     - (a) para toda salida de información hacia un tercero, generalizando UC-34 A5; (c) ya vigente; (d) solo tras D-28 y un caso de uso; (e) ya vigente; (g) antes que (f), que solo procede si se cualifica DC-21 (Q6); nunca sustituir el destino o el modelo en silencio
   * - Actividades condicionadas
     - Regla de aviso previo de salida de información (propuesta a requisitos, 1.5.0); CAP-AI-05; equipos vinculados
   * - Autoridad de aprobación
     - Responsable (D-28 para local o remoto); regla: agente ``requirements``
   * - Estado tras la 1.4.2
     - **Resuelta en parte** (§9.1), solo en la orientación aprobada de BR-55: por BR-55 (1), el destino nunca forma parte de la especificación ni de la identidad y se registra en la ejecución (BR-55 está aprobada en su orientación, con las condiciones por operación por cualificar); por el paso 1 de los flujos básicos aceptados de UC-33, UC-34 y UC-35, el User elige el modelo o motor. UC-37 y UC-38 no eligen modelo ni motor en su paso 1 (eligen voz, texto o medio). **Inferencia:** que esa elección incluya «un proveedor configurado por el User» se apoya solo en las precondiciones de UC-33 a UC-35, UC-37 y UC-38, que la aceptación de la 2.7.0 no nombra (cubre objetivo y flujo básico; :doc:`trazabilidad </requirements/traceability>`, §13). Abiertas: aviso general, equipos vinculados, servidor propio y si las precondiciones forman parte de lo aceptado. *Precisión QA142-S-02:* la redacción anterior atribuía a los flujos básicos de UC-33 a UC-35, UC-37 y UC-38 la elección de modelo o motor «incluido un proveedor configurado»

**Q14**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Contenido
   * - Texto exacto
     - ¿La falta de memoria u otros recursos para una operación es una condición externa que aplaza (DC-12, BR-04) o una incompatibilidad que exige una acción del Usuario (otro modelo, otro destino)?
   * - Contexto
     - El procesamiento local añade memoria y modelos a los recursos que BR-46 enumera (workers, espacio, red)
   * - Conceptos afectados
     - Condición externa (DC-12), Job (DC-08), elegibilidad
   * - Necesidades
     - NEED-07, NEED-02
   * - Capacidades
     - C09 (con SUP-P10 propuesto), C16.7
   * - Casos de uso
     - UC-11, UC-17, UC-33 paso 3 («admitido según los recursos»), UC-39 A2
   * - Alternativas
     - (a) condición externa que aplaza (BR-04); (b) incompatibilidad que exige una acción del Usuario; (c) disponibilidad de recursos para el envío (BR-46), sin estado guardado: el job sigue pendiente y no se envía
   * - Evidencia existente
     - BR-46 distingue «disponibilidad de recursos» de la condición que aplaza; BR-15: una admisión denegada no gasta intentos; BR-09 (unidad sin espacio)
   * - Evidencia nueva (1.4.2)
     - OGAM resuelve la falta de memoria liberando otros modelos o deteniendo la generación en curso, antes de cargar (:doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`, §2 y §7): es admisión técnica; no dice qué estado ve el trabajo
   * - Restricciones
     - IN-10: una condición externa nunca deja un job ``FAILED``; Resource Availability descartado como concepto (§2.5)
   * - Consecuencias
     - (a) amplía DC-12; (b) es un fallo con motivo o un rechazo antes de encolar; (c) amplía la lista de recursos de BR-46 sin concepto nuevo
   * - Recomendación
     - (c) para la falta transitoria (memoria ocupada) y (b) para la permanente (el equipo no puede ejecutar ese modelo), que UC-39 A2 ya muestra como compatibilidad
   * - Actividades condicionadas
     - SUP-P10; BR-46 (lista de recursos); FR de admisión de UC-33 a UC-38
   * - Autoridad de aprobación
     - Responsable; reglas: agente ``requirements``
   * - Estado tras la 1.4.2
     - Abierta

**Q15**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Contenido
   * - Texto exacto
     - ¿Deben los resultados derivados poder reutilizarse en otra instalación del Usuario (escenario del §4, paso 19) conservando su procedencia y sus revisiones?
   * - Contexto
     - Escenario de referencia, paso 19; UC-22 y UC-23 no trasladan resultados
   * - Conceptos afectados
     - Resultado (identidad), Instalación (DC-20), Revisión
   * - Necesidades
     - NEED-07 (permanencia), NEED-08
   * - Capacidades
     - C12; CAP-AI-10
   * - Casos de uso
     - UC-22, UC-23, UC-42 A2
   * - Alternativas
     - (a) no; (b) sí, con identidad portable del resultado (como BR-32) e intercambio de resultados
   * - Evidencia existente
     - BR-32 (parte portable de la identidad de la petición); §2.10 (portabilidad insuficiente)
   * - Evidencia nueva (1.4.2)
     - OGAM sincroniza documentos entre equipos emparejados con un identificador de sincronización distinto del local (:doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §3 filas «Organización por proyectos» y «Privacidad»): una identidad portable es realizable. Según el agente ``linked-devices``, 5 de los 7 escenarios del §54 de la instrucción 1.4.2 (consultar después, reproducir audio de otro equipo, recuperar lo sincronizado o importado, traducir sin repetir la inferencia fuera de la instalación, conservar transcripciones sin el modelo) dependen de esa identidad
   * - Restricciones
     - IN-04: la propiedad local no viaja con la identidad
   * - Consecuencias
     - (b) cambia la identidad de DC-10 y el alcance de C12
   * - Recomendación
     - Aplazar hasta D-28 y la decisión sobre equipos vinculados; no condiciona la reconciliación de UC-33 a UC-40 (inferencia)
   * - Actividades condicionadas
     - CAP-AI-10; ampliación de UC-22 y UC-23
   * - Autoridad de aprobación
     - Responsable
   * - Estado tras la 1.4.2
     - Abierta

**Q16**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Contenido
   * - Texto exacto
     - ¿El glosario terminológico es un elemento reutilizable del Usuario (global, por colección o por proyecto) que forma parte de la especificación de una traducción, un resultado derivado del contenido, o ambos?
   * - Contexto
     - Candidatos ``C-05`` (glosario) y ``F-03`` (extracción de términos), ligados a ``C-04``; clasificación funcional en el :doc:`modelo de capacidades </analysis/capabilities>`, §15.2
   * - Conceptos afectados
     - Glossary (§2.6), Proyecto de procesamiento (DC-22), Traducción, Perfil de procesamiento (propuesto)
   * - Necesidades
     - NEED-05
   * - Capacidades
     - C16.2, C16.3, C16.8
   * - Casos de uso
     - UC-34; UC-42 (origen); UC-18 A10
   * - Alternativas
     - (a) elemento reutilizable del Usuario que entra en la especificación de una traducción; (b) resultado derivado del contenido; (c) ambos, como dos términos distintos
   * - Evidencia existente
     - VBP-06 (glosario por proyecto, manual y automático; el manual prevalece); UC-42, origen (VoiceStudio)
   * - Evidencia nueva (1.4.2)
     - Ninguna en OGAM ni en SmolChat: ``Task`` fija una instrucción de sistema, no una lista de términos
   * - Restricciones
     - BR-55 (1): solo entra en la especificación si cambia el resultado; IN-15
   * - Consecuencias
     - (a) concepto candidato nuevo, análogo a los perfiles; (b) especialización de DC-11; (c) los dos
   * - Recomendación
     - (c): el **glosario terminológico** como configuración reutilizable del Usuario, global o referida por un perfil o proyecto, y la **lista de términos extraídos** como resultado derivado que el Usuario puede adoptar en un glosario
   * - Actividades condicionadas
     - Candidatos ``C-04``, ``C-05``, ``F-03``; FR de UC-34
   * - Autoridad de aprobación
     - Responsable
   * - Estado tras la 1.4.2
     - Abierta

**Q17**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Contenido
   * - Texto exacto
     - ¿Debe conservarse por contenido un estado de consumo (posición, pista de audio y subtítulos elegidos), como proponen los hallazgos de reproducción (PB-07)?
   * - Contexto
     - Depende de la modalidad de consumo de NEED-13 (D141-01)
   * - Conceptos afectados
     - Contenido, Resultado; C19 (candidata)
   * - Necesidades
     - NEED-13
   * - Capacidades
     - C19
   * - Casos de uso
     - Ninguno (UC-25 A7 abre con otra aplicación)
   * - Alternativas
     - (a) concepto candidato o atributo del contenido local; (b) preferencia de la interfaz (diseño)
   * - Evidencia existente
     - PB-07; vlc-android y vlc-ios guardan la pista por medio (:doc:`capacidades </analysis/capabilities>`, §12.4)
   * - Evidencia nueva (1.4.2)
     - Ninguna localizada en esta asignación
   * - Restricciones
     - No forma parte de la identidad del contenido ni de la petición (IN-02)
   * - Consecuencias
     - Con la modalidad A de D141-01 (reproductor externo) el estado es del reproductor externo y la pregunta no aplica
   * - Recomendación
     - Decidir después de D141-01; si se elige reproducción integrada, atributo por instalación (b), no concepto
   * - Actividades condicionadas
     - Contrato de C19
   * - Autoridad de aprobación
     - Responsable
   * - Estado tras la 1.4.2
     - Abierta, condicionada por D141-01

**Q18**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Contenido
   * - Texto exacto
     - ¿Un reproceso o una regeneración parcial que cambia un atributo de la especificación (otro modelo en UC-33 A7, otra voz en UC-37 A4 o UC-38 A3) crea una revisión del mismo resultado, con la especificación registrada por segmento, o un resultado distinto que coexiste con el anterior (IN-15)?
   * - Contexto
     - Tensión no registrada en la 1.4.1 (§2.13)
   * - Conceptos afectados
     - Revisión (DC-27), Segmento (DC-26), Resultado derivado (DC-11), IN-14, IN-15
   * - Necesidades
     - NEED-05, NEED-02
   * - Capacidades
     - C16.1, C16.5, C16.6
   * - Casos de uso
     - UC-33 A7, UC-37 A4, UC-38 A3 (propuestos)
   * - Alternativas
     - (a) revisión con la especificación registrada por segmento; (b) resultado distinto que reutiliza los segmentos no afectados (BR-55 (4))
   * - Evidencia existente
     - BR-55 (1) (aprobada en su orientación); IN-15 (candidata)
   * - Evidencia nueva (1.4.2)
     - Relectura de las autoridades en esta asignación
   * - Restricciones
     - BR-55 (1) fija qué atributos identifican una especificación
   * - Consecuencias
     - (a) exige procedencia por segmento y precisar BR-55 (1); (b) mantiene una especificación por resultado y convierte esos flujos en «crear otro resultado reutilizando lo válido»
   * - Recomendación
     - (b), porque conserva la especificación única por resultado de BR-55 (1); la experiencia del Usuario puede ser la misma
   * - Actividades condicionadas
     - FR de UC-33 A7, UC-37 A4, UC-38 A3
   * - Autoridad de aprobación
     - Responsable; redacción: agente ``requirements``
   * - Estado tras la 1.4.2
     - Abierta (nueva)


.. _analysis-domain-model-92-sintesis-para-d141-08:

9.2 Síntesis para la decisión D141-08
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Insumo para la decisión D141-08 del :ref:`plan de continuidad, §14.2 <project-management-continuity-plan-14-2-decisiones-del-responsable>` (que no se modifica aquí). No es una aprobación en bloque: cada fila se decide por separado.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Pregunta
     - Estado
     - Conceptos
     - Recomendación
     - Cardinalidades e invariantes afectadas
     - Consecuencia de decidirla
   * - Q9
     - Abierta (prioritaria)
     - DC-10, DC-11, Q5
     - Importación como operación con job
     - RC-16, RC-19; IN-03 a IN-05
     - Fija la identidad de lo aportado y la de UC-34 A6 y UC-38 A2
   * - Q10
     - Abierta
     - DC-11, Dub Script
     - Resultado derivado de una traducción
     - RC-19, RC-38; IN-15
     - Fija qué corrige UC-38 A1
   * - Q11
     - Resuelta en parte (prioritaria)
     - DC-27, DC-26
     - Conservar al menos las revisiones con derivados; marcar derivados y regenerar a petición
     - RC-37, RC-38; IN-14
     - DC-27 cualificable; alcance de IN-14 y de ``G-07``
   * - Q12
     - Abierta
     - Workflow (descartado), DC-14, DC-17
     - Peticiones por selección y perfil de procesamiento; sin secuencias nombradas
     - — (sin relación nueva)
     - UC-18 A10 y dos flujos (trazabilidad, §13.4); Workflow sigue descartado
   * - Q13
     - Resuelta en parte (prioritaria)
     - DC-28, DC-21
     - Aviso previo de toda salida a un tercero; equipos vinculados tras D-28
     - RC-39 (candidata)
     - DC-28 cualificable solo con un caso de uso
   * - Q14
     - Abierta
     - DC-12, DC-08
     - Disponibilidad de recursos para el envío (transitoria) e incompatibilidad (permanente)
     - — ; IN-10
     - Lista de recursos de BR-46; SUP-P10
   * - Q15
     - Abierta
     - DC-10, DC-20
     - Aplazar hasta D-28
     - —
     - Alcance de C12
   * - Q16
     - Abierta
     - Glossary, DC-22
     - Dos términos: glosario terminológico (configuración) y lista de términos extraídos (resultado)
     - —
     - Un concepto candidato posible; ``C-05``, ``F-03``
   * - Q17
     - Abierta, condicionada por D141-01
     - DC-01; C19
     - Después de D141-01
     - —
     - Contrato de C19
   * - Q18
     - Abierta (nueva)
     - DC-27, DC-26, DC-11
     - Resultado distinto que reutiliza lo válido
     - RC-37; IN-14, IN-15
     - Redacción de UC-33 A7, UC-37 A4, UC-38 A3 y de BR-55 (1)

**Conclusión.** Q9, Q11 y Q13 siguen siendo las que condicionan la reconciliación de UC-33 a UC-40 (plan de continuidad, §14.2); Q11 y Q13 quedan acotadas por BR-55 (1) y BR-55 (4), aprobadas en su orientación; la extensión de BR-53 a revisiones es interpretación por decidir (§9.1). Q18 se suma a ellas porque afecta a los mismos flujos de UC-33, UC-37 y UC-38.

.. _analysis-domain-model-10-reconciliacion-de-la-1-4-1:

10. Reconciliación de la 1.4.1: poblaciones
-------------------------------------------

Métricas del §148 de la instrucción. El crecimiento del modelo no es un indicador de progreso: lo nuevo son tres candidatos con evidencia propia de ehangor y el resto de la población del §112 queda absorbido por conceptos existentes.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Población
     - 1.4.0
     - 1.4.1
     - Detalle
   * - Conceptos con contrato
     - 25 (20 cualificados, 5 candidatos)
     - 28 (20 cualificados, 8 candidatos)
     - DC-26 a DC-28 nuevos (candidatos)
   * - Conceptos revisados
     - —
     - 10
     - DC-01, DC-08, DC-10, DC-11, DC-17, DC-18, DC-21, DC-22, DC-24 y DC-25; se revisaron además los descartes de *Attempt*, *Library* y *Workflow*
   * - Conceptos preservados sin cambio de estado
     - —
     - 25
     - Todos los DC-01 a DC-25
   * - Conceptos reconsiderados
     - —
     - 2
     - DC-21 (alcance: condiciones, no avance) y DC-18 (identidad con revisión inmutable)
   * - Candidatos del §112 evaluados
     - —
     - 33
     - §2.5: 8 vigentes, 3 nuevos, 6 especializaciones o representaciones, 5 atributos o partes, 1 por relaciones, 1 pendiente, 9 descartados
   * - Descartados justificadamente
     - 12 términos
     - 12 términos + 6 de la 1.4.1
     - Nuevos descartes: Voice Reference, Qualification, Runtime, Device, Hardware Capability, Resource Availability; se preservan Library, Attempt y Workflow
   * - Pendientes
     - 3
     - 3
     - Historial, medio local, anotación; Glossary y Dub Script quedan como preguntas (Q16, Q10)
   * - Relaciones
     - 33
     - 39
     - RC-35 a RC-40, candidatas; ninguna existente cambia de clase
   * - Cardinalidades pendientes
     - 9
     - 10
     - + RC-36
   * - Invariantes
     - 13
     - 16
     - IN-14 a IN-16 candidatas
   * - Modelos de estados
     - 4
     - 4
     - Ningún estado del dominio cambia; el :doc:`modelo de comportamiento </analysis/behavior-models>` no se modifica
   * - Preguntas abiertas
     - 8
     - 17
     - Q1 a Q8 abiertas (Q2, Q4, Q5 y Q6 informadas); Q9 a Q17 nuevas
   * - Ambigüedades
     - 15 (3 abiertas)
     - 19 (3 abiertas)
     - A-16 a A-19 resueltas en el diccionario
   * - Vistas
     - 3
     - 4
     - §7.4

.. _analysis-domain-model-11-reconciliacion-de-la-1-4-2:

11. Reconciliación de la 1.4.2: poblaciones
-------------------------------------------

La 1.4.2 (§127 a §132) precisa contratos y prepara decisiones; no hace crecer el modelo. Las cifras «antes» son las de la 1.4.1 (§10).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Población
     - Antes (1.4.1)
     - Después (1.4.2)
     - Detalle
   * - Conceptos con contrato
     - 28 (20 cualificados, 8 candidatos)
     - 28 (20 cualificados, 8 candidatos)
     - Ninguno nuevo ni cambiado de estado; DC-26 a DC-28 precisados (§2.12 a §2.14; §4.22)
   * - Descartes revisados con evidencia nueva
     - —
     - 2 (*Workflow*, *Attempt*)
     - Preservados (§2.15): ``Task`` de SmolChat es un preset copiado al usarse
   * - Relaciones
     - 39 (18 conocidas, 9 inferidas, 12 candidatas)
     - 39 (sin cambio de clase)
     - RC-36 conserva el extremo pendiente con su forma por operación (§2.12)
   * - Cardinalidades pendientes
     - 10
     - 10
     - Sin cambio
   * - Invariantes
     - 16 (13 y 3 candidatas)
     - 16
     - Sin cambio; IN-14 recibe soporte parcial de BR-55 (4), aprobada en su orientación (la extensión de BR-53 a revisiones es interpretación por decidir; Q11)
   * - Modelos de estados
     - 4
     - 4
     - Sin cambio
   * - Preguntas del modelo
     - 17 abiertas (Q1 a Q17)
     - 18 abiertas (Q1 a Q18), de ellas 2 resueltas en parte (Q11, Q13)
     - Q18 nueva (§2.13); ninguna se cierra
   * - Ambigüedades
     - 19 (3 abiertas)
     - 19 (3 abiertas)
     - Sin cambio
   * - Vistas
     - 4
     - 4
     - Sin cambio: la precisión de DC-26 a DC-28 no altera ningún diagrama

.. _analysis-domain-model-12-reconciliacion-de-la-1-4-3:

12. Reconciliación de la 1.4.3: dominio con independencia tecnológica
---------------------------------------------------------------------

Instrucción ehangor 1.4.3, Parte XIX (§157 a §164), §101 a §104, §107, §116 a §119 y §123. La 1.4.3 no hace crecer el modelo por cuota (§157, §116): verifica la población, precisa la perspectiva de los conceptos del §158, contrasta conceptos con tecnologías, reexamina organización, trabajo y productos de información, recorre el escenario de revisión de un segmento y las perspectivas de estado, y revisa Q1 a Q18. **Ningún concepto cambia de estado, no se añade ningún concepto, relación ni invariante, y ninguna pregunta se da por resuelta.** Se añaden tres preguntas: Q19, que nace del escenario del §164, y Q20 y Q21, que proceden de los escenarios del usuario (:ref:`procesos, §5.3 <analysis-processes-53-organizacion-desde-la-perspectiva-del-usuario>`) y de las propuestas de ``stakeholder-reconciliation`` (§9). Etiquetas de evidencia de la :doc:`coordinación de agentes </project-management/agent-coordination>`: *Inspeccionado* (autoridad y apartado citados), *inferencia del análisis* (marcada).

.. _analysis-domain-model-121-poblacion-verificada:

12.1 Población verificada (§157)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Recuento sobre el texto de este documento en la rama de la 1.4.3 (filas de las tablas del §2.1, §5, §6 y §9; Inspeccionado).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Población (§157)
     - Valor reportado
     - Valor verificado
     - Observación
   * - Conceptos con contrato
     - 28
     - 28 (DC-01 a DC-28: 20 cualificados, 8 candidatos)
     - Coincide; además 3 pendientes sin contrato (historial, medio local, anotación)
   * - Relaciones
     - 39
     - 39 (RC-01 a RC-40 sin RC-31: 18 conocidas, 9 inferidas, 12 candidatas)
     - Coincide; RC-31 no se asigna por depender de D-27 y Q8 (§5)
   * - Cardinalidades pendientes
     - 10
     - 10 relaciones con un extremo o un aspecto pendiente
     - Coincide con la definición del §5 («tienen una cardinalidad o un extremo pendiente»): nueve tienen pendiente una multiplicidad (RC-09, RC-10, RC-24, RC-25, RC-28, RC-29, RC-33, RC-34, RC-36) y RC-30 tiene pendiente **cómo** condiciona (su cardinalidad es «—»). Quien cuente solo multiplicidades obtendrá 9
   * - Invariantes
     - 16
     - 16 (IN-01 a IN-16; IN-14 a IN-16 candidatas)
     - Coincide
   * - Preguntas
     - Q1 a Q18
     - 18 al empezar la 1.4.3 (Q11 y Q13 resueltas en parte)
     - Coincide; el texto efectivo de cada una se comprueba en el §12.10. La 1.4.3 añade Q19 (§12.8), Q20 y Q21 (§9)
   * - Ambigüedades
     - —
     - 19 (A-01 a A-19; 3 abiertas: A-04, A-05, A-13)
     - Sin cambio
   * - Modelos de estados
     - —
     - 4 con diagrama (job, resultado, pausa de la cola, acceso comercial); el inventario del :ref:`comportamiento, §1.8 <analysis-behavior-models-1-modelos-de-estados>` lista además el ciclo ampliado y la suscripción sin diagrama
     - Sin cambio (§12.9)

**La población no se considera cerrada** (§157): Q1 a Q21 y los candidatos DC-21 a DC-28 siguen pendientes de decisión.

.. _analysis-domain-model-122-perspectiva-de-los-conceptos:

12.2 Perspectiva de los conceptos prioritarios (§158, §161)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

El §2.5 clasificó la perspectiva con tres valores (*D*, *S*, *Q*). El §158 pide siete: **negocio** (lo que condiciona el modelo de negocio o comercial), **dominio** (lo que el Usuario nombra al pedir, consultar o reutilizar), **operativo** (lo que el Usuario observa o decide al operar el trabajo, sin ser entidad del dominio), **análisis** (forma de representar el dominio sin concepto propio), **diseño**, **implementación** e **infraestructura**. La tabla no cambia ninguna disposición: añade la perspectiva principal y la pertinencia en otra perspectiva, porque un concepto descartado como entidad del dominio puede seguir siendo pertinente en otra (§161). La asignación es inferencia del análisis a partir de las evidencias del §2.5.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Concepto (§158)
     - Disposición vigente (§2.5)
     - Perspectiva principal
     - Pertinente también en
     - Precisión de la 1.4.3
   * - Media
     - Cualificado (DC-01)
     - Dominio
     - —
     - Definición ligada a la obtención (§12.3, T-01)
   * - Audio Track
     - Representación y especialización
     - Dominio (pista producida)
     - Implementación (flujo de un contenedor)
     - —
   * - Subtitle Track
     - Especialización y representación
     - Dominio
     - Implementación (formato y contenedor)
     - —
   * - Language, Timestamp, Speaker, Model Revision
     - Atributos
     - Dominio
     - —
     - —
   * - Chapter
     - Atributo o parte
     - Dominio
     - —
     - —
   * - Transcript, Translation, Generated Speech
     - Especializaciones de DC-11
     - Dominio
     - —
     - Ninguna definición nombra el motor que las produce (§12.3)
   * - Segment
     - Candidato (DC-26)
     - Dominio (segmentos de resultados publicados)
     - Operativo e implementación (fragmentos y ventanas de una ejecución, A-17)
     - Escenario del §164 en el §12.8
   * - Voice
     - Candidato (DC-24)
     - Dominio
     - —
     - —
   * - Voice Reference
     - Descartado
     - Dominio, **excluido del alcance** por la visión (§9)
     - Negocio y legal (consentimiento, derechos, restricciones de uso), si el Responsable revisara la exclusión (D141-05)
     - El motivo del descarte no es que no sea del dominio, sino la exclusión aprobada de la clonación (§2.5: «fuera del dominio por la visión»). Se precisa el motivo; el estado no cambia
   * - Project
     - Proyecto general descartado; DC-22 candidato
     - Dominio (DC-22)
     - Diseño de interfaz (agrupación visual), si un producto la muestra
     - §12.4
   * - Collection
     - Cualificado con alcance limitado (DC-17)
     - Dominio
     - —
     - §12.4
   * - Library
     - Descartado
     - Diseño (proyección o vista de consulta)
     - Operativo (consultar todo lo obtenido y producido)
     - El fundamento del descarte es que no añade responsabilidad a Resultado, Contenido y la consulta (§2.4), no que VidBee use otro mecanismo (§160); §12.4
   * - Job
     - Cualificado (DC-08)
     - Dominio
     - Operativo (estado, intentos)
     - §12.5
   * - Execution
     - Candidato (DC-21)
     - Dominio y diseño (D/S)
     - Operativo (condiciones de cada realización)
     - §12.5
   * - Attempt
     - Descartado; propiedad del job
     - Operativo (contador de reintentos pedidos por el Usuario, BR-15)
     - —
     - Pertinente como dato operativo visible, no como entidad (§161)
   * - Workflow
     - Descartado
     - Diseño (orquestación interna de una operación compuesta, §2.9)
     - Dominio solo con la alternativa (d) de Q12
     - §12.5
   * - Result, Revision
     - Cualificado (DC-10); candidato (DC-27)
     - Dominio
     - —
     - §12.8
   * - Provenance
     - Representación por relaciones
     - Análisis
     - —
     - —
   * - Model
     - Cualificado (DC-18)
     - Dominio
     - Infraestructura (archivos, residencia)
     - La identidad no depende del formato de pesos (§12.3)
   * - Qualification
     - Descartado
     - Análisis de la solución (calidad del producto)
     - Operativo (lo que el Usuario ve como compatibilidad, UC-39)
     - Los grados de evidencia (compatible, instalado, ejecutable, verificado, cualificado, recomendado) son de una unidad de cualificación, no estados de DC-18 (§12.9; D141-07)
   * - Runtime
     - Descartado
     - Implementación
     - Infraestructura
     - —
   * - Device
     - Descartado
     - Infraestructura
     - Operativo (a través de DC-28: dónde se procesa)
     - —
   * - Execution Target
     - Candidato (DC-28)
     - Dominio (frontera de control)
     - Operativo (elección por operación)
     - Ninguna modalidad obligatoria (§173 de la instrucción; plan de continuidad, §16.1)
   * - Hardware Capability
     - Descartado
     - Infraestructura
     - Operativo (admisión, Q14)
     - —
   * - Resource Availability
     - Descartado como concepto
     - Operativo (condición calculada de admisión, BR-46)
     - Infraestructura
     - Su efecto en el job sigue en Q14

**Resultado:** ningún concepto pasa a cualificado ni a descartado; se precisa el motivo del descarte de *Voice Reference* (exclusión de alcance, no ajenidad al dominio) y se registra la pertinencia operativa de *Attempt*, *Library*, *Resource Availability* y *Qualification*.

.. _analysis-domain-model-123-conceptos-frente-a-tecnologias:

12.3 Conceptos frente a tecnologías (§101)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Contraste de los siete pares del §101** con el modelo y el :ref:`diccionario <analysis-domain-dictionary>` (búsqueda de los nombres de las tecnologías y lectura de las definiciones; Inspeccionado).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Concepto
     - Tecnología que no lo define
     - Resultado en el modelo y el diccionario
   * - Transcripción
     - Whisper
     - Conforme: ningún contrato ni definición nombra un motor. La definición del diccionario exige «marcas de tiempo» y «obtenido del audio» (DV-16, abierta), que no es tecnología sino un límite de alcance
   * - Traducción
     - Qwen
     - Conforme
   * - Contenido multimedia
     - FFmpeg
     - Conforme en cuanto a FFmpeg. **Hallazgo T-01:** la identidad del contenido se define con el término «extractor», que es vocabulario de yt-dlp (fila siguiente)
   * - Adquisición
     - yt-dlp
     - **No conforme en la identidad:** DC-01 («``media key``: extractor + identificador del sitio»), DC-02 («el extractor que acepta la URL o, sin él, el host») y la entrada «Identidad del contenido» del diccionario usan «extractor», la unidad con que yt-dlp reconoce un sitio (DC-02, columna de implementación: ``extractor_key``). A-04 ya registra la consecuencia (agrupación de extractores de un mismo servicio)
   * - Proyecto
     - SQLite
     - Conforme: DC-22 no menciona persistencia. DC-20 Instalación usa «su carpeta de estado» como identidad (inferida) y «sus reclamaciones», que son mecanismos (T-03)
   * - Reproducción
     - VLC
     - Conforme: vlc-android y vlc-ios solo aparecen como evidencia (Q17)
   * - Modelo
     - GGUF
     - Conforme: DC-18 define pesos y configuración con licencia; los formatos de pesos son técnicos (diccionario, §1.1)

**Formulaciones que atan un concepto a su realización histórica** (detección; no se corrigen aquí porque cambiarían definiciones aprobadas o contratos cualificados).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Formulación y ubicación
     - Realización a la que ata
     - Efecto
     - Transición propuesta (para el Responsable; §168 de la instrucción)
   * - T-01
     - Identidad del contenido y del sitio por «extractor» (DC-01, DC-02; diccionario, §3)
     - yt-dlp
     - Una fuente que no se obtenga con ese componente, o un medio local (Q5), no tiene identidad definible
     - Clarificación: «servicio que publica el contenido y el identificador que ese servicio le asigna», con el extractor como realización. Cambio semántico si se extiende a contenidos sin sitio (depende de Q5 y Q9)
   * - T-02
     - Contenido como obra «publicada por un sitio» (DC-01; diccionario, §3); Resultado como lo que «un job produce» (DC-10; BR-29)
     - Obtención desde un sitio y trabajo en cola
     - Lo importado o local queda fuera de la definición (Q5, Q9; §12.6)
     - Ninguna mientras Q5 y Q9 no se decidan; ya registrado como DV-04 y Q9. Se cita aquí porque el §101 separa Contenido de Adquisición
   * - T-03
     - Propiedad de un resultado por «reclamación» y «sigue en su ruta» (IN-04; diccionario, «Propiedad de un resultado»); Instalación «con sus reclamaciones» e identidad por «carpeta de estado» (DC-20)
     - Mecanismo de reclamación de archivos (ADR-0030) y almacenamiento en carpetas
     - La invariante y la definición nombran el mecanismo que el §8 declara «no concepto del dominio»
     - Clarificación: «el job registró el resultado y conserva la evidencia de haberlo escrito en esa ubicación»; el mecanismo, en el diseño
   * - T-04
     - Restricciones de DC-09 y del diccionario con el comando ``run`` y ``Ctrl+C`` («``run`` nunca cambia la pausa»; «cancelar / detener / interrumpir»)
     - Interfaz de línea de comandos
     - La regla del dominio queda redactada para una sola interfaz (ADR-0032: una lógica, varias interfaces)
     - Corrección editorial: «la sesión de ejecución de la cola»; ya agrupado en BRF-02 para las reglas
   * - T-05
     - Ejemplos y contraejemplos de DC-10 (``info.json``, ``.part``)
     - Artefactos de yt-dlp
     - Solo ejemplos; no definen
     - Corrección editorial opcional (metadatos; archivo parcial)

DV-09 del diccionario afirma que «el diccionario define sin la tecnología»; T-01, T-03 y T-04 muestran que tres entradas del §3 del diccionario aún no lo cumplen. Se registran como DV-18 en el :ref:`diccionario, §6 <analysis-domain-dictionary-6-coherencia-y-divergencias>`.

.. _analysis-domain-model-124-proyecto-coleccion-y-biblioteca:

12.4 Proyecto, colección y biblioteca (§160, §104)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Entidad del dominio frente a proyección de interfaz.** Una entidad tiene identidad propia, la crea o la cambia una acción del Usuario y sobrevive a la vista que la muestra; una proyección se calcula a partir de otras entidades y desaparece sin pérdida si se deja de mostrar (criterio del análisis, inferencia a partir de BABOK v3, 10.11, y del §104 de la instrucción).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dimensión (§160)
     - Colección (DC-17)
     - Proyecto de procesamiento (DC-22, candidato)
     - Biblioteca
   * - Naturaleza
     - Entidad: la crea el Usuario con nombre y orden (UC-40, pasos 1 a 3, aceptados)
     - Entidad candidata: contexto persistente que se continúa (UC-42, candidato)
     - Proyección: «ver todo lo obtenido y producido» se calcula desde Resultado y Contenido (§2.3)
   * - Organización y agrupación
     - Por un criterio del Usuario (tema, curso)
     - Por un procesamiento que se continúa, no por tema
     - Ninguna propia
   * - Referencia y pertenencia
     - Referencia, no contiene (UC-40, postcondición; IN-07); pertenencia múltiple pendiente (Q1)
     - Referencia entradas y resultados (RC-25, pendiente)
     - —
   * - Identidad
     - Nombre único (UC-40 E1, propuesto); identidad propia pendiente
     - Propia; nueva al importar (UC-42 A2, candidato)
     - Ninguna (no hay nada que identificar)
   * - Propiedad
     - No da propiedad sobre lo referenciado (IN-04: solo el job es propietario)
     - Igual (inferencia)
     - —
   * - Reutilización
     - Un elemento puede estar en varias colecciones si Q1 se responde «sí»
     - Un proyecto puede referenciar resultados que otros reutilizan (BR-55 (4))
     - —
   * - Eliminación
     - **Eliminar la colección elimina sus referencias y nada más** (UC-40 A6, propuesto; criterio de aceptación 1: «no toca ningún archivo»; IN-07). Coincide con el ejemplo del §104
     - Igual (UC-42, criterio 1, candidato; IN-07)
     - No aplica
   * - Navegación
     - Consulta con el estado de cada elemento (UC-40, paso 4)
     - Continuar el procesamiento (UC-42)
     - Toda la navegación es suya: es una vista
   * - Relaciones múltiples
     - Sin relación directa con el proyecto (§2.7)
     - Sin relación directa con la colección (§2.7)
     - —

**Disposición.** *Project* no se descarta por lo que haga una referencia (§160): el proyecto general sigue descartado porque ninguna necesidad, regla ni caso de uso pide una agrupación orientada a objetivos (§2.2, E4), y DC-22 sigue candidato por UC-42. *Library* sigue descartada como entidad porque no añade responsabilidad (§2.4); la cita de VidBee del §2.2 es contraste, no fundamento. Que una interfaz futura presente una «biblioteca» o una agrupación visual llamada «proyecto» es diseño de interfaz y no exige una entidad (inferencia del análisis; §123: no convertir la interfaz en dominio).

.. _analysis-domain-model-125-trabajo-ejecucion-intento-y-workflow:

12.5 Actividad, trabajo, ejecución, intento y workflow (§161)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Noción (§161)
     - En el modelo
     - Autoridad que lo sostiene (no la cola)
     - Perspectiva
   * - Actividad solicitada
     - Petición (DC-06)
     - BR-32, BR-55 (1)
     - Dominio
   * - Trabajo
     - Job (DC-08)
     - BR-14, BR-15, BR-19, BR-47; UC-33 («job de transcripción»)
     - Dominio
   * - Ejecución
     - DC-21 (candidato): condiciones de cada realización
     - BR-55 (2)
     - Dominio y diseño
   * - Intento
     - Propiedad *intentos* del job
     - BR-15
     - Operativo
   * - Operación interna
     - Etapas de una operación compuesta (extraer, transcribir, traducir, sintetizar, mezclar): diseño (§2.9)
     - Diseño, §18.3
     - Diseño
   * - Perfil reutilizable
     - Perfil de descarga (DC-14); perfil de procesamiento (propuesto, UC-18 A10)
     - BR-33, D-19
     - Dominio
   * - Workflow
     - Descartado; solo la alternativa (d) de Q12 lo reabriría
     - Ninguna necesidad registrada (§2.9, §2.15)
     - Diseño (orquestación) o dominio (si Q12 (d))
   * - Resultado
     - DC-10, DC-11
     - BR-29, BR-55
     - Dominio

**La cola no es la autoridad única** (§161): cada noción se apoya en reglas y casos de uso; el código (``ehangor/jobs/job.py``) se usó en el §2.8 solo como corroboración. La única que depende en parte de la lectura del código es la ejecución en la obtención (Q6), y por eso Q6 sigue abierta. La definición de Job como «trabajo persistido **en la cola**» nombra un concepto del dominio (DC-09, BR-10), no una tecnología.

.. _analysis-domain-model-126-productos-de-informacion-e-importacion:

12.6 Productos de información e importación (§162)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dimensión (§162)
     - Representación vigente
     - Suficiencia
   * - Independencia
     - Cada producto es un resultado con identidad propia; la transcripción no depende del doblaje (§4.23; VBP-01)
     - Suficiente
   * - Identidad
     - Job más clave del resultado (DC-10); revisión dentro del resultado (DC-27)
     - **Insuficiente** para lo importado sin job (Q9, Q5) y entre instalaciones (Q15)
   * - Revisiones
     - DC-27, RC-37 (candidatos)
     - Candidata; retención pendiente (Q11)
   * - Procedencia
     - RC-11, RC-16, RC-19, RC-38 y el origen (generado, obtenido, importado, revisado)
     - Suficiente con los candidatos; el modelo efectivo de un resultado forma parte de ella (§2.10)
   * - Relaciones
     - Derivación (RC-19, RC-38); correspondencia de segmentos (RC-36, pendiente)
     - Candidata
   * - Integridad
     - BR-55 (3) para el contenido de un resultado; IN-05 para la correspondencia con su procedencia
     - Suficiente en el nivel del resultado; en el nivel del segmento depende de RC-36 (§12.8). La correspondencia entre cada entrada y su resultado en un procesamiento por lotes (hallazgo SR-12) es responsabilidad de IN-05 cualquiera que sea el componente (inferencia del análisis)
   * - Exportación
     - Copia que no es resultado (BR-52)
     - Suficiente
   * - Reutilización
     - BR-55 (4)
     - Suficiente (aprobada en su orientación)
   * - Validez
     - IN-14: un derivado de una revisión superada deja de ser reutilizable para la nueva sin borrarse
     - Candidata; distingue vigencia de existencia (§12.8)
   * - Dependencias
     - RC-19, RC-38
     - Candidata

**Importación de resultados existentes.** El modelo no exige que todo producto lo genere ehangor: el origen «importado» ya es valor de procedencia (§2.10) y UC-33 (importar transcripción, propuesto), UC-34 A3 y A6, UC-36 A1 y UC-38 A2 (propuestos) aportan entradas que el Usuario ya tiene. Lo que falta es la **identidad** de lo aportado (Q9, ligada a Q5). Tensión registrada: el :ref:`modelo de capacidades, §10 <analysis-capabilities-10-hallazgos>` dice que la importación de resultados no tiene necesidad registrada como capacidad; los flujos propuestos citados y R-48 (modalidades sin inferencia y resultado importado) muestran que sí hay escenarios, aunque ninguna necesidad la nombre. Propuesta para la autoridad de capacidades en los hallazgos de la actividad.

.. _analysis-domain-model-127-procesos-del-usuario:

12.7 Escenarios de procesos del usuario (§159)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Correspondencia de los escenarios del §159 con los conceptos vigentes. Son escenarios de análisis: **no tienen validación externa** y no se fabrica ninguna (U-01 a U-03).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Escenario (§159)
     - Conceptos que lo atienden
     - Hueco o pregunta
   * - Estudiar conferencias; organizar material educativo
     - Colección (DC-17), resultados derivados, segmento con intervalo
     - Q1 (pertenencia múltiple); procesar los elementos de una colección (trazabilidad, §13.4)
   * - Consultar información técnica
     - Búsqueda de un segmento de una revisión (capacidades, §15.3); traducción con propósito técnico
     - Sin caso de uso de búsqueda (``F-06``); criterios de traducción técnica sin evidencia (D141-07, §190)
   * - Consumir contenido en diferentes idiomas
     - Pistas, subtítulos, medio multilingüe (§4.23)
     - Modalidad de NEED-13 (D141-01); Q17
   * - Recuperar una traducción; reutilizar resultados
     - Reutilización (BR-55 (4)), procedencia
     - Q15 entre instalaciones
   * - Revisar una transcripción
     - Revisión (DC-27), segmento (DC-26)
     - Q11, Q18, Q19 (§12.8)
   * - Continuar trabajos
     - Job, recuperación (BR-19), resultados intermedios (DC-25), proyecto de procesamiento (DC-22, candidato)
     - Q4
   * - Acceder desde dispositivos limitados
     - Destino de ejecución (DC-28), resultados existentes o importados
     - Q9, Q13, Q15; ninguna modalidad de procesamiento es obligatoria (plan de continuidad, §16.1)

.. _analysis-domain-model-128-revision-de-un-segmento:

12.8 Revisión de un segmento: corrección de un término (§164)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Escenario.** El Usuario corrige un término mal reconocido en el texto de un segmento de una transcripción publicada, de la que ya derivan una traducción, unos subtítulos, un audio generado por segmentos y un índice de búsqueda. **Vigencia no es existencia** (§164): un resultado puede seguir existiendo sin ser vigente para la nueva revisión. No se diseña ningún mecanismo de invalidación ni de regeneración.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Consecuencia
     - Fundamento
     - ¿Existe? / ¿Vigente para la nueva revisión?
     - Abierto
   * - Identidad del segmento
     - Se conserva: cambia el texto, no el segmento
     - DC-26: identidad «estable entre revisiones» (candidata); UC-33 A6 (propuesto): se editan texto o marcas de tiempo
     - Existe; es el mismo segmento en la nueva revisión
     - Unir o dividir segmentos de una transcripción no tiene flujo ni regla (solo UC-36 A3 para subtítulos): **Q19**
   * - Revisión anterior de la transcripción
     - Se conserva sin modificar; la nueva pasa a ser la vigente
     - UC-33 A6 («conserva la anterior»); IN-14; RC-37
     - Existe; no vigente
     - Retención (Q11)
   * - Traducción
     - Deriva de la revisión anterior (RC-38): no se modifica ni se borra; deja de ser reutilizable para la nueva revisión
     - BR-55 (4) («ninguna modificación lo invalidó»); IN-14
     - Existe; no vigente como derivada de la nueva revisión
     - Si basta retraducir la unidad correspondiente (RC-36 uno a uno inferida; UC-38 A1 regenera «solo los segmentos afectados») y si eso es revisión o resultado nuevo (Q18); marcar o regenerar a petición (Q11)
   * - Subtítulos
     - Igual que la traducción; una línea puede cubrir varios segmentos (RC-36 de varios a varios, candidata)
     - UC-36 A3; RC-36
     - Existen; no vigentes para la nueva revisión
     - Cardinalidad de RC-36 (pendiente)
   * - Audio generado
     - Sus fragmentos por segmento son resultados intermedios (DC-25); los de segmentos no afectados siguen siendo reutilizables si su especificación no cambió; el del segmento afectado solo cambia si cambia su texto de destino
     - UC-37 A3 y A4; UC-38 A3 (propuestos); BR-55 (4)
     - Existe; vigente solo lo no afectado (inferencia)
     - Depende de la cadena transcripción → traducción → voz; Q18
   * - Índices de búsqueda
     - Técnicos: siguen a la revisión vigente; entre la corrección y la reindexación un índice puede devolver el segmento de la revisión superada
     - §2.13 (fila «Reconstrucción de un índice»); SR-15: ninguna referencia liga el vector a la revisión de su entrada
     - El índice no es un resultado del Usuario
     - Que el resultado de una búsqueda sea «un segmento de una revisión» (capacidades, §15.3) está propuesto, no decidido
   * - Referencias temporales
     - No cambian si solo cambia el texto; si el Usuario corrige también el intervalo, cambian las de ese segmento y las de sus derivados temporizados
     - IN-16; UC-33 A6
     - Las marcas anteriores existen en la revisión anterior
     - Q19 si la corrección cambia los límites
   * - Resultados reutilizables
     - Solo los que cumplen BR-55 (4) frente a la nueva revisión; nada se sustituye sin petición explícita (extensión de BR-53, interpretación por decidir)
     - BR-55 (4); IN-14, IN-15; §9.1 (Q11)
     - Lo no vigente sigue existiendo
     - Q11

**Divergencia terminológica.** UC-38 A1 (propuesto) dice que la corrección «invalida» los resultados posteriores de los segmentos afectados, y el vocabulario de diseño tiene *invalidated result* (técnico, diccionario §1). «Invalidar» no distingue si el resultado deja de existir o deja de ser vigente; IN-14 y el §164 de la instrucción exigen lo segundo. Registrada como DV-19 en el diccionario.

**Q19 (nueva, 1.4.3).** ¿Una corrección de una transcripción que **une o divide** segmentos, o que mueve sus límites, conserva la identidad de los segmentos afectados (con su correspondencia con los segmentos de las traducciones y subtítulos derivados), o crea segmentos nuevos que sustituyen a los anteriores en la nueva revisión? *Conceptos:* DC-26, DC-27, RC-35, RC-36. *Evidencia:* UC-33 A6 solo edita texto o marcas de tiempo; UC-36 A3 une o divide líneas de subtítulos; DC-26 promete identidad estable entre revisiones sin decir qué ocurre al unir o dividir. *Alternativas:* (a) el segmento que se divide conserva su identidad en una de las partes y la otra es nueva; (b) unir o dividir crea segmentos nuevos y la correspondencia con la revisión anterior se registra; (c) no se admite unir ni dividir en la transcripción. *Sin recomendación:* no hay evidencia que discrimine; se deja al Responsable. *Relación:* condiciona RC-36 y la regeneración parcial de UC-38 A1.

.. _analysis-domain-model-129-estados-por-perspectiva:

12.9 Estados por perspectiva (§107)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Contraste de las siete perspectivas del §107 con las :ref:`dimensiones de estado <analysis-behavior-models-1-modelos-de-estados>` del modelo de comportamiento. Ni una sola máquina para todas ni una por perspectiva sin justificación: una perspectiva tiene modelo de estados solo si una regla o un caso de uso distingue condiciones que cambian lo que se puede hacer (comportamiento, §1.1).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Perspectiva (§107)
     - Representación vigente
     - ¿Modelo de estados propio?
     - Motivo
   * - Actividad (proceso de negocio)
     - «No se usa» (comportamiento, §1.2)
     - No
     - Una actividad de P1 a P6 no tiene estado fuera del job que la realiza
   * - Trabajo
     - Ciclo de vida del job (comportamiento, §1.3) y ciclo ampliado (análisis §13.13)
     - Sí (vigente)
     - BR-14
   * - Resultado
     - Ciclo de vida de un resultado (comportamiento, §1.4; BR-29)
     - Sí (vigente, parcial)
     - BR-29, BR-30
   * - Revisión
     - Vigente o superada es una **relación** (RC-37), no un estado (§2.5)
     - No
     - Ninguna regla distingue condiciones de una revisión además de ser o no la vigente; la vigencia de los derivados es relación con la revisión (IN-14)
   * - Modelo de inferencia
     - Solo «instalado» es condición del dominio (§4.18)
     - No
     - Compatible, ejecutable, verificado, cualificado y recomendado son grados de evidencia de una unidad de cualificación (modelo, runtime, hardware, configuración, actividad), no estados de DC-18 (D141-07; R-53: INSTALLED no equivale a VERIFIED ni a QUALIFIED)
   * - Recurso de ejecución
     - Residencia (``RESIDENT``) y disponibilidad: estado técnico interno (diccionario, §1.1; comportamiento, §1.2)
     - No (en el dominio)
     - Diseño de la admisión; su efecto en el job es Q14
   * - Índice
     - Técnico; sigue a la revisión vigente (§2.13)
     - No (en el dominio)
     - El índice no es un resultado del Usuario (§2.6)

**Resultado:** ningún estado se reconcilia ni se añade; el modelo de comportamiento no cambia. Las filas de revisión, modelo, recurso e índice que faltan en la tabla de dimensiones del comportamiento (§1.2) se entregan como propuesta en los hallazgos de la actividad.

.. _analysis-domain-model-1210-preguntas-q1-a-q19:

12.10 Preguntas Q1 a Q21 (§163)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Formulación efectiva.** El texto de Q1 a Q18 de la tabla del §9 se comparó con el del §9.1 y con la síntesis del §9.2: coincide literalmente para Q9 a Q18 (Inspeccionado). D141-08 en el :ref:`plan de continuidad, §14.2 <project-management-continuity-plan-14-2-decisiones-del-responsable>` aún dice «Q9 a Q17»; el §15.1 ya incluye Q18. Ninguna pregunta se responde aquí: la columna «Estado tras la 1.4.3» indica si la 1.4.3 aporta una restricción fundamentada, nunca una respuesta.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Pregunta
     - Estado tras la 1.4.2
     - Estado tras la 1.4.3
     - Restricción o evidencia de la 1.4.3
   * - Q1 a Q8
     - Abiertas (Q2, Q4, Q5, Q6 informadas)
     - Abiertas
     - Q5: T-01 y T-02 (§12.3) muestran que la identidad del contenido está atada al sitio y al componente de obtención; Q6: la cola no es autoridad única (§12.5)
   * - Q9
     - Abierta (prioritaria)
     - Abierta (prioritaria), **restringida**
     - El §162 de la instrucción pide no exigir que todos los productos se generen en ehangor: la importación es un escenario que el modelo debe admitir (§12.6). Restricción: la respuesta no puede excluir lo importado; puede elegir entre importación con job o elemento sin job. No se elige
   * - Q10
     - Abierta
     - Abierta
     - Sin evidencia nueva
   * - Q11
     - Resuelta en parte (prioritaria)
     - Resuelta en parte, **restringida**
     - El §164 de la instrucción fija que vigencia no es existencia: la respuesta sobre los derivados de una revisión superada no puede implicar su borrado automático. La retención sigue abierta
   * - Q12
     - Abierta
     - Abierta
     - Sin evidencia nueva
   * - Q13
     - Resuelta en parte (prioritaria)
     - Resuelta en parte, **restringida**
     - El §173 de la instrucción: «doblaje solo en servidor» y «local donde sea viable, servidor para tareas pesadas» no son decisiones aprobadas; se mantienen como alternativas el mismo dispositivo, otro dispositivo autorizado, un servidor y los resultados existentes (plan de continuidad, §16.1). Restricción: la respuesta no puede fijar una modalidad obligatoria a partir de las limitaciones actuales de modelos y dispositivos. D-28 sigue pendiente
   * - Q14
     - Abierta
     - Abierta
     - Sin evidencia nueva; la residencia (RES-02 a RES-05) y R-55 informan la admisión, no el estado del job
   * - Q15
     - Abierta
     - Abierta, condicionada por D-28
     - Sin cambio
   * - Q16
     - Abierta
     - Abierta
     - Sin evidencia nueva
   * - Q17
     - Abierta, condicionada por D141-01
     - Abierta, condicionada por D141-01
     - El §184 de la instrucción: no concluir que ehangor deba construir su propio reproductor; la pregunta solo tiene objeto si D141-01 elige reproducción integrada o un canal de control
   * - Q18
     - Abierta (nueva)
     - Abierta (prioritaria)
     - El escenario del §12.8 la hace aparecer en la corrección de un solo término cuando se regenera la traducción por unidad
   * - Q19
     - —
     - Abierta (nueva)
     - §12.8
   * - Q20
     - —
     - Abierta (nueva)
     - §9; escenario ES-15 (:ref:`procesos, §5.3 <analysis-processes-53-organizacion-desde-la-perspectiva-del-usuario>`)
   * - Q21
     - —
     - Abierta (nueva)
     - §9; escenarios ES-11 y ES-18; hipótesis sin fuente declarada

.. _analysis-domain-model-1211-poblaciones:

12.11 Poblaciones antes y después de la 1.4.3
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Población
     - Antes (1.4.2)
     - Después (1.4.3)
     - Detalle
   * - Conceptos con contrato
     - 28 (20 cualificados, 8 candidatos)
     - 28 (20 cualificados, 8 candidatos)
     - Ninguno nuevo ni cambiado de estado; perspectiva de siete valores para los 31 términos del §158 (§12.2); motivo del descarte de *Voice Reference* precisado
   * - Relaciones
     - 39
     - 39
     - Sin cambio
   * - Cardinalidades pendientes
     - 10
     - 10
     - Sin cambio (9 de multiplicidad más RC-30, §12.1)
   * - Invariantes
     - 16
     - 16
     - Sin cambio; T-03 propone redactar IN-04 sin el mecanismo
   * - Modelos de estados
     - 4
     - 4
     - Sin cambio (§12.9)
   * - Preguntas del modelo
     - 18 (Q11 y Q13 resueltas en parte)
     - 21 (Q11 y Q13 resueltas en parte; Q9, Q11 y Q13 restringidas)
     - Q19 nueva (§12.8); Q20 y Q21 nuevas (§9); ninguna se cierra
   * - Formulaciones atadas a una realización
     - — (no inventariadas)
     - 5 (T-01 a T-05)
     - Detección; transiciones propuestas, no aplicadas
   * - Ambigüedades
     - 19 (3 abiertas)
     - 19 (3 abiertas)
     - Sin cambio
   * - Vistas
     - 4
     - 4
     - Sin cambio
