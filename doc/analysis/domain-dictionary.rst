.. _analysis-domain-dictionary:

=======================
Diccionario del dominio
=======================

:Responsabilidad: el significado de los términos del dominio de ehangor —qué designa cada uno, cómo se distingue de los vecinos, cuál es su identificador técnico en inglés y qué autoridad normativa lo fija—, y el registro de sinónimos, polisemias, ambigüedades y divergencias terminológicas. No define identificadores de código, términos de la solución ni términos del método: esos están en sus autoridades (§1).
:Estado: nuevo en la instrucción ehangor 1.4.0 (§88 a §91). Elaborado con el :ref:`modelo conceptual <analysis-domain-model>` de la misma instrucción y con el :ref:`vocabulario de diseño <architecture-00-vocabulary>`, del que no se borra ningún término. Las definiciones nuevas son **propuestas** hasta que el Responsable revise el diccionario; las que repiten una regla aprobada conservan su aprobación en la regla. **Ampliado en la 1.4.1** (§111 a §116, §42 y vocabulario del §69): términos del dominio de los productos de información, la revisión y el destino de ejecución (§3), separación de los términos técnicos de inferencia y ejecución (§1.1), cuatro clases de polisemia nuevas (§4), términos de las referencias de la 1.4.1 (§5) y divergencias DV-16 y DV-17 (§6). Como en la 1.4.0, lo nuevo es **propuesta**. **Ampliado en la 1.4.2** (§85, §125, §126 y §131): perfil de procesamiento (§3), términos técnicos de búsqueda (§1.1), *task* de SmolChat y base de conocimiento de Off Grid AI (§5); propuesta, como en las versiones anteriores. **Revisado en la 1.4.3** (§101, §164): divergencias DV-18 (definiciones que conservan términos de la realización histórica) y DV-19 (invalidar frente a vigencia); ninguna definición cambia.

----

.. _analysis-domain-dictionary-1-autoridad-y-separacion-de-responsabilidades:

1. Autoridad y separación de responsabilidades
----------------------------------------------

Hasta la 1.4.0, el :ref:`vocabulario <architecture-00-vocabulary>` (144 términos) era a la vez diccionario del dominio, glosario técnico, glosario del método y catálogo de identificadores. La 1.4.0 (§88) pide no combinarlos. **Decisión registrada** (propuesta para el Responsable): cada vocabulario tiene una sola autoridad y el vocabulario de diseño conserva todos sus términos.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Vocabulario
     - Qué fija
     - Autoridad
   * - Diccionario del dominio
     - El significado de los conceptos del dominio y de sus propiedades, estados y sucesos, en español técnico con el identificador en inglés
     - Este documento
   * - Glosario técnico (de la solución)
     - Términos de ejecución, estructura y forma: worker, contrato, implementación, reclamación, cadena de causas
     - :ref:`Vocabulario de diseño <architecture-00-vocabulary>`, §2, §3 (salvo los términos del dominio), §5 a §7
   * - Glosario metodológico
     - Términos del proceso del proyecto y de sus productos de trabajo: fase, iteración, *slice*, tarea, verificación, validación, regla de negocio
     - Vocabulario de diseño, §4; :doc:`modelo de productos de trabajo </knowledge-base/methodology/work-product-model>`; :doc:`relaciones semánticas </knowledge-base/traceability/semantic-relations>`
   * - Definiciones normativas
     - Lo que el producto debe reconocer o calcular (reglas definicionales y de tipo hecho)
     - :ref:`Reglas de negocio <requirements-business-rules>` y :doc:`condiciones de fallo </requirements/failure-conditions>`; el diccionario las cita y no las redefine
   * - Catálogo de clases
     - Entidades de diseño y contratos entre componentes
     - :ref:`Diseño, Parte 1, §4 <architecture-01-architecture-4-entidades-y-contratos>`
   * - Identificadores de implementación
     - Una palabra por concepto en el código, con las palabras que no se usan
     - Vocabulario de diseño (columna «No usar») y el código

**Precedencia.** Si una definición de este diccionario y una regla aprobada difieren, manda la regla y la diferencia se registra en el §6. Si difieren el diccionario y el vocabulario de diseño en el significado de un término del dominio, manda el diccionario y el vocabulario conserva el identificador; la diferencia se registra en el §6 y no se corrige en silencio.

**Clasificación de los 144 términos del vocabulario** (filas de §1, §1.0, §1.2, §1.3, §2, §3 y §4; la tabla de estados de §1.1, los verbos de §5 y los términos de terceros de §7 no se cuentan en esos 144). *D*: del dominio, con entrada aquí (§3); *T*: técnico; *M*: metodológico; *A*: actor (su autoridad es el :ref:`modelo de actores <analysis-actors>`); *C*: contexto del producto (:ref:`contexto del sistema <analysis-system-context>`).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Sección del vocabulario
     - Filas
     - D
     - T
     - M
     - A
     - C
     - Términos no del dominio
   * - §1 Conceptos del dominio
     - 47
     - 34
     - 9
     - 3
     - 1
     - 0
     - T: format selector, selected format, output claim, owner token, sharing violation, cause chain, ownership evidence, output, effective configuration. M: verification, validation, business rule. A: program client
   * - §1.0 Continuidad
     - 11
     - 6
     - 5
     - 0
     - 0
     - 0
     - T: retry (interno), backoff, rate limit, admission control, resume de una descarga
   * - §1.2 Descubrimiento funcional
     - 18
     - 17
     - 1
     - 0
     - 0
     - 0
     - T: interface language
   * - §1.3 Procesamiento, organización y acceso
     - 23
     - 19
     - 4
     - 0
     - 0
     - 0
     - T: temporary/recovery artifact e invalidated result, device qualification, métricas y telemetría, channel adapter
   * - §2 Ejecución
     - 11
     - 2
     - 9
     - 0
     - 0
     - 0
     - D solo: cancel, recover. T: worker, worker pool, job event, worker instruction, job request, terminate, process tree, publish, resume
   * - §3 Estructura
     - 27
     - 4
     - 19
     - 0
     - 0
     - 4
     - D solo: request, access context class, context revision, installation. C: product, application, interface, execution environment
   * - §4 Proceso
     - 7
     - 0
     - 0
     - 7
     - 0
     - 0
     - Todos metodológicos
   * - **Total**
     - **144**
     - **82**
     - **47**
     - **10**
     - **1**
     - **4**
     -

Ningún término se borra ni se mueve: el vocabulario de diseño los conserva con su identificador y sus palabras prohibidas, y una nota en cada sección remite aquí para el significado de los términos *D*. La propuesta de la estrategia documental de sustituir el vocabulario por un ``glossary.rst`` único (:ref:`estrategia documental, §12 <engineering-documentation-strategy-12-glosario-111-49>`) sigue sin aplicarse; este diccionario no es ese glosario y no usa la directiva ``glossary`` (regla R10 del :doc:`estándar RST </standards/rst-representation>`).

.. _analysis-domain-dictionary-11-terminos-tecnicos-de-inferencia:

1.1 Términos técnicos de inferencia y ejecución (1.4.1)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La investigación de la 1.4.1 introduce vocabulario de inferencia en dispositivo, de ejecución y de cualificación (§69 a §105 de la instrucción). **No son términos del dominio** del Usuario salvo los dos que se indican: describen dónde y cómo se ejecuta una operación, con qué componentes de la solución o con qué evidencia de calidad, y el Usuario no los necesita para pedir, consultar o reutilizar un resultado. Sus definiciones de trabajo están en la :doc:`investigación de inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>` (§2.1 y §5) y en la :doc:`investigación de cualificación </knowledge-base/research/inference-qualification-analysis>` (§6 y §10); aquí solo se fija su clase y dónde no deben usarse. *T*: técnico (solución); *Q*: calidad (cualificación); *P*: principio candidato del producto (visión); *D*: del dominio, con entrada en el §3.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Término
     - Clase
     - Qué designa
     - Tratamiento en el dominio
   * - On-device AI
     - T
     - Inferencia en el mismo equipo en que el Usuario usa el producto
     - Es un valor posible del **destino de ejecución** («esta instalación»); no se usa como término del dominio
   * - Edge AI
     - T
     - Procesamiento cerca del origen o del consumo de los datos
     - No se usa: no distingue nada que el Usuario decida
   * - Local AI
     - T
     - Inferencia en infraestructura del Usuario (su equipo u otro equipo suyo)
     - Abarca dos destinos de ejecución (esta instalación, equipo vinculado); no es sinónimo de *on-device*
   * - Local-first AI
     - P
     - Preferir el procesamiento y el control locales cuando satisfacen calidad y recursos
     - Principio candidato (visión; NEED-07); no es un concepto ni un lugar de ejecución
   * - Offline AI
     - T
     - Completar la operación sin conectividad externa una vez obtenidos los modelos
     - Condición de una operación en un destino; relacionada con el modo de acceso a la red (BR-40), sin confundirse con él
   * - Self-hosted AI
     - T
     - Servicio que el Usuario instala y administra
     - Sin término del dominio; un servidor propio sería un destino de ejecución si el Responsable lo admite (Q13 del modelo)
   * - Hybrid AI
     - T
     - Combinación de modalidades de ejecución en una actividad
     - Se expresa con ejecuciones en destinos distintos (RC-39); sin término propio
   * - Distributed inference; inference offloading
     - T
     - Repartir una misma inferencia entre recursos / delegar parte o toda la inferencia a otro recurso (GPU del mismo equipo u otro equipo)
     - Mecanismos de la solución; no se usan en el dominio
   * - Hardware-aware inference; resource-aware inference
     - T
     - Adaptar la ejecución a las capacidades del hardware / a los recursos disponibles ahora
     - Diseño de la admisión; su efecto en un job está pendiente (Q14 del modelo)
   * - Runtime; backend; binding; formato de pesos; cuantización; tokenizer
     - T
     - Programa que ejecuta un modelo; acelerador (CPU, GPU, NPU); enlace con el lenguaje; formato de archivo (GGUF, ONNX…); reducción de precisión; segmentador del texto o del audio
     - Distintos del modelo de inferencia (DC-18). La cuantización solo entra en la especificación si cambia el resultado (BR-55 (1); decisión pendiente, hallazgo INF-22)
   * - Residencia de modelo (``RESIDENT``)
     - T
     - Modelo cargado en memoria de un proceso en un momento
     - Estado técnico interno; no se persiste como estado del dominio
   * - Búsqueda textual (índice de texto completo); búsqueda semántica (índice vectorial, embeddings); recuperación aumentada con generación (RAG)
     - T
     - Localizar segmentos por sus términos / por su significado / redactar una respuesta con un modelo generativo a partir de los fragmentos recuperados
     - Técnicos (1.4.2). Lo que el Usuario hace es **buscar** (localizar un segmento, NEED-04); generar una respuesta es otra actividad sin caso de uso (:doc:`capacidades </analysis/capabilities>`, §15.3)
   * - Identidad del codificador (embeddings)
     - T
     - Modelo y revisión que produjeron un vector de búsqueda
     - Técnico mientras no exista un caso de uso de búsqueda semántica
   * - Modalidad de ejecución
     - D (como destino)
     - Biblioteca integrada, proceso independiente, equipo vinculado, servicio propio o proveedor externo
     - Las variantes de integración (biblioteca, proceso) son técnicas; las que cambian **dónde** se procesa son valores del **destino de ejecución** (§3)
   * - Equipo vinculado
     - D (candidato)
     - Otro equipo del Usuario autorizado como destino de ejecución
     - Entrada en el §3
   * - Hardware discovery; resource admission; model routing; checkpoint; ventana de procesamiento
     - T
     - Detección del hardware; admisión según recursos; selección de modelo y destino; punto de reanudación; fragmento físico del audio
     - Diseño. El avance recuperable que ve el Usuario son los segmentos y resultados intermedios válidos (modelo, §2.8)
   * - Unidad de cualificación; compatibilidad; ejecución demostrada; cualificación; recomendación
     - Q
     - ``Q = (Model, Runtime, Hardware, Configuration, Use Case)`` y los cuatro grados de evidencia sobre ella
     - No son términos del dominio (modelo, §2.5). Lo que el Usuario ve es una observación sobre el modelo de inferencia para una operación (UC-39: «compatibilidad»)
   * - Veredicto de cualificación de inferencia (``QUALIFIED``, ``QUALIFIED_WITH_LIMITATIONS``, ``EXECUTABLE_NOT_QUALIFIED``, ``INCOMPATIBLE``, ``UNVERIFIED``, ``FAILED``)
     - Q
     - Conclusión recalculable sobre una unidad de cualificación
     - Siempre con el nombre completo: «cualificado» sin calificar es el estado de un concepto de este modelo (A-16, DV-17)

.. _analysis-domain-dictionary-2-reglas-de-redaccion:

2. Reglas de redacción y de correspondencia
-------------------------------------------

**Definiciones** (§89). Cada definición distingue el término de sus vecinos con un género próximo y una diferencia; no repite el término definido, no depende solo de ejemplos, no nombra tecnologías (yt-dlp, SQLite, ffmpeg) salvo para citar una restricción heredada, y no contradice el modelo conceptual. Una definición tomada de una regla se resume y cita la regla.

**Correspondencia inglés–español** (§90). El identificador técnico se conserva en inglés y entre literales (``job output``); el término canónico del dominio es el español («resultado»). Se conserva el término inglés como canónico cuando la traducción alteraría el significado o colisionaría (*job*, *playlist*). Las traducciones ambiguas se registran en el §4.

**Estados de un término.** *Aprobado*: lo fija una regla o un caso de uso aceptado. *Propuesto*: definición nueva de la 1.4.0. *Candidato*: concepto candidato del modelo. *Descartado*: no es término del dominio (se indica su autoridad).

.. _analysis-domain-dictionary-3-terminos-del-dominio:

3. Términos del dominio
-----------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Término
     - Identificador
     - Definición
     - No confundir con
     - Autoridad
     - Estado
   * - Contenido
     - ``media``
     - Obra multimedia (video o audio) que publica un sitio y que puede identificarse con independencia de cómo se obtenga
     - Resultado (una representación producida); URL; fuente de contenido
     - DC-01; vocabulario §1
     - Aprobado (vocabulario); ampliación propuesta (DV-04)
   * - Identidad del contenido
     - ``media identity``, ``media key``
     - Extractor e identificador con que el sitio designa un contenido
     - Identidad de la petición
     - Análisis §13.2
     - Aprobado
   * - Sitio
     - ``site``, ``site key``
     - Servicio externo que publica contenidos y controla el acceso a ellos; alcance de restricciones, esperas y ritmo
     - Fuente de contenido; host
     - DC-02; BR-01, BR-03
     - Aprobado (ADR-0031 propuesta para la clave)
   * - Fuente de contenido
     - ``content source``
     - Agrupación de contenidos que un sitio publica y que puede listarse: canal, playlist o feed
     - Suscripción (registro local de seguirla); colección
     - DC-03; vocabulario §1.2
     - Propuesto (DV-01)
   * - Playlist
     - ``playlist``
     - Fuente de contenido ordenada que el sitio publica como lista
     - Colección (la define el Usuario); lote de URL
     - DC-04; UC-04
     - Aprobado; redacción del vocabulario en DV-01
   * - Entrada de playlist
     - ``playlist entry``
     - Contenido descubierto al listar una fuente, antes de decidir si se convierte en job
     - Job hijo
     - DC-05; UC-04
     - Aprobado
   * - Contenido conocido / contenido nuevo
     - ``known content``, ``new content``
     - Lo ya presentado de una fuente seguida, encolado o descartado / lo que aún no lo está
     - Historial
     - BR-50
     - Aprobado
   * - Petición
     - ``request``
     - Lo que el Usuario pide obtener o producir: contenido, fuente o entradas, operación y especificación del resultado, con la clase de contexto de acceso
     - *Job request* (intención sobre un job existente); solicitud externa (canal por el que llega); job
     - DC-06; BR-32, BR-55
     - Aprobado (BR-32) y propuesto (generalización a procesamiento)
   * - Especificación (del resultado o de procesamiento)
     - ``processing specification`` (procesamiento); sin identificador para la obtención
     - Parte de la petición que determina el resultado pedido: selector o preajuste, contenedor, conversión, pistas, idiomas, complementarios, destino; en procesamiento, operación y atributos que cambian el resultado
     - Condiciones de ejecución (workers, ritmo, nivel de log)
     - BR-32; BR-55 (1); análisis §13.2
     - Aprobado; identificador de la obtención pendiente
   * - Identidad de la petición
     - ``request identity`` (parte ``portable identity`` y ``local identity``)
     - Identidad del contenido más la especificación normalizada y la versión del algoritmo; la parte local es el destino normalizado
     - Identidad del job; propiedad
     - BR-32; D-16
     - Aprobado; implementación parcial (BR-13)
   * - Opciones de obtención
     - ``download options``
     - Valores de la especificación con que se fijó una petición de obtención al encolar
     - Configuración efectiva; perfil de descarga
     - BR-33
     - Aprobado
   * - Duplicado, variante, ampliación, colisión de nombres
     - ``duplicate``, ``variant``
     - Relación entre dos peticiones del mismo contenido: misma identidad / otra especificación / solo complementarios nuevos / mismo nombre final
     - Copia (BR-52)
     - BR-32; análisis §13.2
     - Aprobado
   * - Operación
     - ``operation``
     - Clase de transformación que pide una petición: obtener, expandir, obtener solo información, transcribir, traducir, resumir, generar subtítulos, generar voz, doblar
     - *Job kind* (hoy solo expansión y descarga); acciones sobre jobs (cancelar, purgar)
     - DC-07; vocabulario §1.3
     - Aprobado
   * - Expansión
     - ``expansion``
     - Operación que lista una fuente para descubrir sus entradas
     - Obtener (descargar)
     - Vocabulario §1; UC-04
     - Aprobado
   * - Job
     - ``job``
     - Trabajo persistido en la cola que realiza una petición y conserva su identidad a través de modificaciones, aplazamientos, recuperaciones y reintentos
     - Tarea del proyecto (*task*); ejecución; intento; petición
     - DC-08; BR-14, BR-47
     - Aprobado; definición ampliada propuesta (DV-03)
   * - Identidad del job
     - ``job identity``
     - Identificador del job más el instante en que se guardó
     - Identidad de la petición
     - Análisis §13.2
     - Aprobado
   * - Estado del job
     - ``job status``
     - Condición del ciclo de vida de un job: pendiente, en ejecución, cancelación solicitada, completado, fallido, cancelado, omitido
     - Elegibilidad; estado de un resultado; estado de la cola
     - :ref:`comportamiento, §1.3 <analysis-behavior-models-13-ciclo-de-vida-del-job>`; BR-14
     - Aprobado
   * - Intentos
     - ``attempt_count`` (propiedad)
     - Número de veces que el Usuario pidió reintentar un job
     - Reintento interno; recuperación; aplazamiento
     - BR-15
     - Aprobado; *attempt* descartado como concepto
   * - Ejecución
     - ``execution``
     - Cada realización concreta de la especificación de un job, con las condiciones en que ocurrió (dispositivo, backend, versión)
     - Job; intento; comando ``run``
     - DC-21; BR-55 (2)
     - Candidato (DV-05)
   * - Procedencia del job
     - ``job origin``
     - Quién creó el job: el Usuario, una suscripción u otra aplicación
     - Procedencia del resultado; fuente de contenido
     - BR-46
     - Aprobado (A-10)
   * - Procedencia del resultado
     - Sin identificador
     - De qué contenido o resultados y de qué job procede un resultado
     - Procedencia del job
     - Visión §10.4; BR-29, BR-55
     - Propuesto (A-10)
   * - Prioridad, orden de la cola, elegibilidad
     - ``priority``, ``queue order``, ``eligibility``
     - Valor que decide el envío entre jobs elegibles / posición explícita que da el Usuario / condición calculada de un job pendiente que puede enviarse ahora
     - Estado del job (la elegibilidad no se guarda como estado)
     - BR-46; análisis §13.13
     - Aprobado
   * - Cola
     - ``queue``
     - Conjunto persistente y ordenado de los jobs de una instalación, con la intención de pausa del Usuario
     - Historial; colección; sesión de ejecución
     - DC-09; BR-10, BR-42
     - Propuesto (identificador nuevo; en el código, componente ``job_queue``)
   * - Pausa de la cola / pausa de un job
     - ``pause``, ``job pause``
     - Intención del Usuario de que no se envíen jobs de la cola / de un job concreto, conservada hasta que la retire
     - Detener, interrumpir, cancelar, ventana
     - BR-10, BR-42; UC-14
     - Aprobado
   * - Cancelar / detener / interrumpir
     - ``cancel``, ``stop``, ``interruption``
     - El Usuario ya no quiere el job / ``run`` termina de forma ordenada sin cancelar / ``Ctrl+C`` sin intención persistida
     - Terminar procesos (técnico)
     - Vocabulario §1; D-6
     - Aprobado
   * - Reintento del job
     - ``job retry``
     - Volver a poner en la cola un job fallido o cancelado a petición del Usuario
     - Reintento interno (técnico); recuperación
     - UC-07; BR-14, BR-15
     - Aprobado
   * - Recuperación
     - ``recovery``, ``recover``
     - Devolver a la cola, al arrancar, los jobs que quedaron en ejecución por un cierre inesperado, sin gastar intentos
     - Reanudar una descarga (técnico)
     - BR-19; UC-06
     - Aprobado
   * - Aplazar
     - ``defer``
     - Devolver un job a pendiente sin gastar un intento, por una condición externa
     - Reintento; pausa
     - BR-04
     - Aprobado
   * - Condición externa
     - ``external condition``
     - Situación ajena al contenido que impide avanzar: restricción del sitio, corte de conectividad, almacenamiento insuficiente o destino no disponible
     - Motivo de fallo; destino inválido (acción del Usuario)
     - DC-12; BR-01, BR-05, BR-08, BR-27
     - Aprobado
   * - Restricción del sitio / corte de conectividad / almacenamiento insuficiente
     - ``site block``, ``network outage``, ``insufficient storage``
     - Rechazo de la sesión o la IP por el sitio / falta de conexión del equipo / falta de espacio o cuota en una unidad
     - Contenido que pide cuenta; fallo aislado de red; acceso denegado
     - BR-01, BR-05, BR-08
     - Aprobado
   * - Espera del sitio / ritmo de peticiones
     - ``site wait``, ``request pacing``
     - Plazo en que no se envían jobs a un sitio restringido / pausa entre jobs del mismo sitio para no llegar a su límite
     - Pausa de la cola; límite de ancho de banda
     - BR-02, BR-03, BR-41
     - Aprobado (definición del vocabulario dependiente de implementación: DV-09)
   * - Motivo de fallo
     - ``failure reason``
     - Clasificación de por qué un job falló, comprensible para el Usuario
     - Condición externa (no es fallo)
     - Vocabulario §1; :doc:`condiciones de fallo </requirements/failure-conditions>`
     - Aprobado; divergencia con el código (modelo conceptual §8)
   * - Ventana de ejecución
     - ``execution window``
     - Intervalo programado fuera del cual no se envían jobs
     - Pausa; hora de inicio de un job
     - DC-13; BR-37
     - Aprobado
   * - Resultado
     - ``job output`` (en el código, ``output``)
     - Cada archivo o elemento de información que un job produce por su petición, con tipo y obligatoriedad
     - Contenido; artefacto temporal; copia; **resultado esperado** (*outcome*)
     - DC-10; BR-29
     - Aprobado
   * - Tipo de resultado; resultado obligatorio u opcional
     - ``required output``, ``optional output``
     - Multimedia principal, multimedia adicional o complementario; si su ausencia impide completar el job o solo deja un aviso
     - —
     - BR-29, BR-30
     - Aprobado
   * - Información complementaria
     - ``supplementary information``
     - Resultado complementario que publica el sitio (subtítulos, descripción, metadatos, miniatura, capítulos); nunca generado
     - Resultado derivado (generado)
     - UC-24
     - Aprobado
   * - Identidad del resultado
     - ``output identity``, ``output key``
     - Identidad del job más el tipo y el discriminante del resultado; la ubicación no forma parte de ella
     - Ruta o referencia de almacenamiento
     - ADR-0033 (propuesta)
     - Propuesto
   * - Propiedad de un resultado
     - Sin identificador (mecanismo: ``output claim``, ``ownership evidence``)
     - Autoridad de un job sobre un archivo que registró, que conserva su reclamación y que sigue en su ruta
     - Estar en la carpeta de descargas; identidad
     - BR-17, BR-31
     - Aprobado
   * - Resultado verificado
     - ``verification`` (de un resultado)
     - Resultado que existe, es propio y supera la comprobación de su tipo
     - Validación del producto (método)
     - BR-38
     - Aprobado
   * - Resultado derivado
     - ``derived result``
     - Resultado producido por una operación de procesamiento a partir de uno o varios contenidos o resultados
     - Información complementaria; borrador
     - DC-11; BR-55
     - Aprobado
   * - Resultado intermedio
     - ``intermediate result``
     - Resultado derivado producido dentro de otra operación, con identidad propia
     - Artefacto temporal (sin identidad)
     - DC-25; diseño §18.3
     - Candidato
   * - Equivalente, idéntico, compatible, reutilizable
     - ``equivalent``, ``identical``, ``compatible``, ``reusable``
     - Petición con la misma especificación / resultado con el mismo resumen de contenido / resultado que cumple el contrato aunque difiera / compatible que cumple las condiciones de reutilización
     - «Igual» sin calificar
     - BR-55 (3), (4)
     - Aprobado
   * - Transcripción / subtítulos
     - ``transcript``, ``subtitles``
     - Texto con segmentos y marcas de tiempo obtenido del audio / líneas sincronizadas con límites de lectura, en un formato
     - Subtítulos que publica el sitio
     - UC-33, UC-36
     - Aprobado
   * - Borrador
     - ``draft``
     - Información editable aún no publicada como resultado
     - Resultado derivado
     - DC-23
     - Candidato
   * - Perfil de descarga
     - ``download profile``
     - Conjunto con nombre de opciones de obtención validadas que se copia en la petición al encolar
     - Configuración efectiva; perfil de utilización (P-A a P-E)
     - DC-14; BR-33
     - Aprobado
   * - Perfil de procesamiento
     - ``processing profile``
     - Conjunto con nombre de preferencias de procesamiento (idioma de destino, propósito, modelo por operación, voz, formato de subtítulos, nivel de detalle) que se copia en la petición al crear el job, como el perfil de descarga
     - Secuencia de operaciones (*workflow*, descartado); proyecto de procesamiento (contexto que se continúa); *task* de SmolChat (equivalente ajeno, §5)
     - UC-18 A10 (propuesto); D-19; modelo, §2.15 y Q12 (b)
     - Propuesto (depende de UC-18 A10)
   * - Perfil de acceso; clase de contexto de acceso; revisión de contexto
     - ``access profile``, ``access context class``, ``context revision``
     - Referencia con nombre a credenciales legítimas del Usuario, sin el secreto / su id opaco con la revisión, o anónimo, que entra en la identidad de la petición / número que cambia al declarar otra cuenta
     - Acceso comercial; modo de red
     - DC-15; BR-32, BR-34
     - Aprobado
   * - Modo de acceso a la red
     - Sin identificador (modos ``system``, ``direct``, ``explicit``)
     - Cómo sale a la red una petición: según el sistema, directa o por un intermediario explícito
     - Perfil de acceso
     - BR-40
     - Aprobado
   * - Suscripción de contenido
     - ``content subscription``
     - Registro local de una fuente que el Usuario sigue, con preferencias, política y contenido conocido
     - Suscripción comercial; cuenta en el servicio
     - DC-16; BR-50
     - Aprobado
   * - Colección
     - ``media collection``
     - Lista con nombre y orden, definida por el Usuario, de referencias a contenidos y resultados
     - Playlist; selección; cola; historial; proyecto de procesamiento
     - DC-17; UC-40
     - Aprobado (objetivo y flujo básico de UC-40)
   * - Selección
     - ``selection``
     - Conjunto de jobs o resultados elegidos para una misma operación, con resultado por elemento; no perdura
     - Colección
     - Vocabulario §1.2
     - Aprobado
   * - Solicitud externa
     - ``external request``
     - Petición que llega de otra aplicación y se trata como encolar
     - Petición; *job request*
     - BR-48
     - Aprobado
   * - Proyecto de procesamiento
     - ``processing project``
     - Contexto persistente de un procesamiento: entradas, borradores, preferencias y jobs realizados
     - Colección; job
     - DC-22; UC-42
     - Candidato
   * - Voz
     - ``voice``
     - Voz reutilizable con su modelo y sus atributos
     - Hablante de una transcripción
     - DC-24; UC-43
     - Candidato
   * - Modelo de inferencia
     - ``inference model``
     - Pesos y configuración, con licencia propia, que una operación de procesamiento usa para producir un resultado
     - Runtime; backend; dependencia del producto
     - DC-18; UC-39
     - Aprobado
   * - Acceso comercial; periodo inicial; modalidad sin publicidad; derecho de uso; suscripción comercial
     - ``access``, ``trial period``, ``ad-free mode``, ``entitlement``, ``commercial subscription``
     - Periodo inicial y modalidad vigentes / 15 días iniciales sin publicidad / modalidad adquirida sin publicidad en Android e iOS / constancia de una adquisición / pago recurrente
     - Perfil de acceso; modo privado; licencia de software
     - DC-19; BR-54; modelo comercial
     - Aprobado (mecanismos pendientes: D-25 a D-27)
   * - Modo privado
     - ``private mode``
     - Modalidad en la que los jobs terminados no dejan historial ni registros de actividad, sin perder la recuperación
     - Modalidad sin publicidad
     - BR-49
     - Aprobado
   * - Instalación
     - ``installation``
     - Lugar de estado del producto en un ambiente, con su cola, sus reclamaciones y su configuración
     - Aplicación; ambiente de ejecución
     - DC-20
     - Aprobado
   * - Datos de la aplicación
     - ``application data``
     - Todo lo que el producto guarda localmente salvo los resultados
     - Resultados; datos del Usuario sin calificar
     - Vocabulario §1.2
     - Aprobado
   * - Respaldo y restauración / exportar e importar
     - ``backup``, ``restore``, ``export``, ``import``
     - Copia coherente del estado de una instalación y su recuperación en ella / traslado versionado de jobs, historial y preferencias a otra instalación, sin propiedad ni secretos
     - Exportar un resultado (BR-52)
     - UC-22, UC-23
     - Aprobado
   * - Compartir, copiar, exportar, mover, reemplazar, eliminar un resultado
     - ``share``, ``copy``, ``export``, ``move``, ``replace``, ``delete``
     - Seis operaciones distintas sobre un resultado (BR-52); solo mover cambia la ubicación conservando la propiedad
     - Exportar la cola (UC-22)
     - BR-52, BR-53
     - Aprobado
   * - Actualización de la aplicación
     - ``application update``
     - Paso a otra versión del producto por su canal de distribución
     - Actualización de dependencias (UC-27)
     - UC-32
     - Aprobado
   * - Idioma y país de consulta; idioma de la pista de audio; idioma de subtítulos
     - ``query language``, ``query country``, ``audio track language``, ``subtitle language``
     - Con qué idioma y país se pide información a un sitio / pista de audio elegida para el resultado / idiomas de subtítulos pedidos
     - Idioma de la interfaz (técnico; nunca cambia la identidad de una petición)
     - Vocabulario §1.2
     - Aprobado
   * - Segmento
     - ``segment``
     - Parte con identidad estable de un resultado textual o temporal: su texto y, cuando se conocen, su intervalo en el medio y su hablante
     - Ventana o fragmento de procesamiento (técnico); segmento de subtítulo; capítulo
     - DC-26
     - Candidato
   * - Revisión de un resultado
     - ``output revision``
     - Versión conservada de un resultado que el Usuario corrige o reprocesa; la más reciente es la vigente y las anteriores no se modifican
     - Borrador (no publicado); revisión de un modelo; revisión de contexto; contador de concurrencia
     - DC-27; UC-33 A6
     - Candidato
   * - Destino de ejecución
     - ``execution target``
     - Lugar donde ocurre una ejecución tal como lo distingue el Usuario: esta instalación, otro equipo propio vinculado o un proveedor externo
     - Dispositivo, backend (técnicos); instalación (lugar de estado)
     - DC-28; BR-55 (1); UC-34 A5
     - Candidato
   * - Equipo vinculado
     - ``linked device``
     - Equipo del Usuario, distinto del que usa, que este autoriza como destino de ejecución
     - Proveedor externo; servidor autoadministrado
     - DC-28 (valor del destino)
     - Candidato
   * - Revisión de un modelo
     - ``model revision``
     - Contenido inmutable de un modelo de inferencia en un momento; otra revisión se trata como otro modelo
     - Versión del runtime; revisión de un resultado
     - DC-18; UC-39 A5
     - Propuesto
   * - Transcripción temporizada; transcripción generada, obtenida, importada o revisada
     - ``timed transcript``; ``generated``, ``obtained``, ``imported``, ``revised``
     - Transcripción cuyos segmentos tienen marcas de tiempo / origen de una transcripción: producida por el producto, publicada por el sitio, aportada por el Usuario o corregida por él
     - Subtítulos (siempre temporizados)
     - Modelo, §4.23; UC-33, UC-24, UC-33 A6
     - Propuesto (la importada depende de Q9)
   * - Propósito de la traducción
     - ``translation purpose``
     - Finalidad que fija qué debe conservar una traducción (técnica, estudio, bilingüe, doblaje, ajuste a duración); distinto propósito, distinto resultado
     - Idioma de destino; refinamiento lingüístico (técnica de ejecución)
     - Modelo, §2.5 e IN-15; BR-55 (1) (propuesta)
     - Propuesto
   * - Marca temporal; hablante
     - ``timestamp``; ``speaker``
     - Instante o intervalo de un segmento en la línea de tiempo del medio / etiqueta de quién habla en un segmento, sin identidad entre contenidos
     - Duración de un resultado / voz (DC-24)
     - Modelo, §2.5; UC-33 A4
     - Propuesto
   * - Capítulo
     - ``chapter``
     - Intervalo con nombre de un contenido, publicado por el sitio o identificado al procesar
     - Segmento; colección
     - Modelo, §2.5; UC-35 A2
     - Propuesto
   * - Pista de audio; pista de voz; pista doblada
     - ``audio track``, ``voice track``, ``dubbed track``
     - Secuencia de audio de un medio con su idioma y su origen / pista producida al generar voz o doblar, que es un resultado
     - Idioma de la pista de audio (atributo de la petición)
     - Modelo, §2.5 y A-18; UC-38 A7
     - Propuesto
   * - Medio multilingüe
     - ``multilingual media``
     - Resultado derivado que reúne el contenido con pistas de audio o subtítulos en otros idiomas sin modificar el original
     - Exportación (copia, BR-52)
     - Modelo, §2.6; UC-38 paso 6; UC-36 A6
     - Propuesto
   * - Guion de doblaje
     - ``dub script``
     - Texto adaptado para decirse dentro de la duración de cada segmento
     - Traducción técnica; sugerencia de condensación
     - Modelo, §2.6; Q10
     - Propuesto (naturaleza pendiente: Q10)
   * - Glosario terminológico
     - ``glossary``
     - Lista de términos con la traducción o el tratamiento que se les fija
     - Diccionario de pronunciación de la voz; lista de términos extraídos del contenido, que sería un resultado derivado (1.4.2: :doc:`capacidades </analysis/capabilities>`, §15.2; Q16)
     - Modelo, §2.6; Q16
     - Propuesto (naturaleza pendiente: Q16)
   * - Resultado esperado
     - Sin identificador (término del método)
     - Efecto que se espera obtener en la situación del Usuario o del negocio al usar los entregables (*outcome* de PMBOK)
     - Resultado de un job
     - :ref:`Análisis estratégico, §2 <business-strategy-analysis-2-cadena-de-valor>`
     - Propuesto (A-06)

**Población:** 77 entradas. Las 76 de la 1.4.1 cubren 82 términos *D* del vocabulario y 6 términos que el vocabulario no tenía (cola, procedencia del resultado, propiedad de un resultado, modo de acceso a la red, especificación de la obtención, resultado esperado), más 13 entradas de la 1.4.1 (segmento, revisión de un resultado, destino de ejecución, equipo vinculado, revisión de un modelo, formas de la transcripción, propósito de la traducción, marca temporal y hablante, capítulo, pistas, medio multilingüe, guion de doblaje y glosario terminológico); la 1.4.2 añade 1 (perfil de procesamiento). En la 1.4.0 eran 63. Los términos *D* del vocabulario que no tienen entrada propia están cubiertos por la entrada que los agrupa (por ejemplo, ``required output`` en «Tipo de resultado»).

.. _analysis-domain-dictionary-4-sinonimos-polisemia-y-ambiguedades:

4. Sinónimos, polisemia y ambigüedades
--------------------------------------

Las ambigüedades con identificador ``A-NN`` y su estado están en el :ref:`modelo conceptual, §3 <analysis-domain-model-3-ambiguedades>`; aquí se clasifican los términos (§81).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Términos
     - Tratamiento
   * - Sinónimos
     - *media* / *content* / contenido; *job output* / *output* / resultado; *recover* / *recovery*
     - Un término canónico por concepto: contenido (``media``), resultado (``job output``; ``output`` solo en el código), recuperación (A-01, A-08)
   * - Polisémicos
     - resultado (*output* frente a *outcome*); procedencia; acceso; modelo; perfil; proceso; suscripción; exportar; fuente; cualificación; segmento; pista; revisión; local
     - Siempre calificados: resultado esperado (A-06), procedencia del job o del resultado (A-10), acceso comercial o perfil de acceso (A-11), modelo de inferencia (A-12), perfil de descarga o de acceso (A-14), proceso de negocio o procesamiento (A-15), suscripción de contenido o comercial (A-02), exportar la cola o un resultado, fuente de contenido (A-09); 1.4.1: veredicto de cualificación de inferencia frente a concepto cualificado (A-16), segmento de un resultado frente a ventana de procesamiento (A-17), pista contenida frente a pista producida (A-18), revisión de un resultado, de un modelo o de contexto (A-19), y «local» (esta instalación o equipo vinculado, §1.1)
   * - Ambiguos
     - sitio (agrupación de extractores); identidad de la petición; medio local; historial
     - A-04 y A-05 abiertas; medio local e historial pendientes (modelo conceptual, §2.1)
   * - Duplicados en el vocabulario
     - *media collection* (§1.2 «reservado, sin requisito aprobado» y §1.3 «lista ordenada»); *request pacing* (§1 y §1.0); *recover* (§1.0 y §2); *pause*/*resume* (§1 y §1.0)
     - Se conservan; la nota de §1.2 remite a §1.3 (DV-02). Los demás repiten la misma definición
   * - Usados incorrectamente
     - «colección de contenidos» para la playlist (vocabulario §1); «un job es una ejecución» (UC-42, independencia); «Resultado» como encabezado de *outcomes* (visión 2.0, §12, antes de la integración)
     - Registrados como DV-01, DV-12 y DV-11; no se corrigen en autoridades ajenas. DV-11 quedó cerrada por su autoridad (la visión usa «Resultado esperado»)
   * - Heredados del predecesor
     - *job*, *job kind* (``EXPANSION``, ``DOWNLOAD``), *playlist entry*, *media key*, ``SKIPPED`` con dos significados
     - Se conservan; *job kind* es la parte implementada de «operación»; ``SKIPPED`` se analiza en el modelo de comportamiento
   * - Dependientes de implementación
     - *site wait* («se guarda en la base de datos»), *output claim* («archivo exclusivo en ``state/output-claims/``»), *owner token* (``<id>@<created_at>``), *execution window* («``run`` puede enviar»), *format selector* (expresión de yt-dlp)
     - En el diccionario se definen sin la tecnología; el vocabulario conserva la forma técnica (DV-09)
   * - Pendientes de cualificación
     - ejecución, proyecto de procesamiento, borrador, voz, resultado intermedio, segmento, revisión de un resultado, destino de ejecución; historial, medio local, anotación; guion de doblaje, glosario terminológico, estado de consumo
     - Candidatos o pendientes del modelo conceptual (Q9 a Q17 para los de la 1.4.1)
   * - No intercambiables (§81)
     - *Job*, *Task*, *Execution*, *Attempt*, *Process*, *Workflow*
     - Job (dominio); *task* (método, vocabulario §4; en SmolChat, un preset copiado al usarse: perfil, §5); ejecución (candidato); intentos (propiedad); proceso (negocio o sistema operativo, A-15); *workflow* (descartado)
   * - No intercambiables (§81)
     - *Media*, *Content*, *Asset*, *Resource*, *Artifact*, *Result*
     - Contenido; *content* = contenido; *asset* y *resource* descartados; artefacto (técnico, de ejecución); resultado

.. _analysis-domain-dictionary-5-terminos-de-referencias:

5. Términos de las referencias
------------------------------

Terminología observada en productos de referencia (lectura de la 1.4.0; no se adopta ninguna). Sirve para reconocer un término ajeno y no trasladarlo a ehangor sin análisis.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Término ajeno
     - Productos
     - Equivalente en ehangor
   * - *Task*, *DownloadItem*, *Mission*, *Download*, *DownloadTask*
     - Seal, VidBee, Ghost-Downloader-3; YTDLnis; NewPipe; Parabolic; YTDownload-2026
     - Job
   * - *VideoInfo*, *Stream*, *Media*, *MediaItem*, *ResultItem*
     - Seal, YTDownload-2026; NewPipe; Parabolic; Open Video Downloader; YTDLnis (resultado de búsqueda)
     - Contenido o entrada de playlist; *ResultItem* **no** es un resultado
   * - *History*, *HistoryItem*, *HistoricDownload*, *FinishedMission*
     - Seal, YTDLnis, Parabolic, NewPipe
     - Sin equivalente: el historial es pendiente
   * - *Playlist* local, *FeedGroup*, *Category*, *VideoGroup*, *Library*, *group*
     - NewPipe, vlc-android; Ghost-Downloader-3; VidBee; Open Video Downloader
     - Colección (lista del Usuario) o ninguno; *Library* y *Category* exclusiva descartadas; *group* de OVD es un job de expansión
   * - *Subscription*, *Source* (*ObserveSourcesItem*)
     - NewPipe, VidBee, vlc-android; YTDLnis
     - Suscripción de contenido
   * - *project*
     - VoiceStudio, VoiceBlueprintPro
     - Proyecto de procesamiento (candidato)
   * - *dub job* (``job_id`` del doblaje), tarea de ``TaskManager``, *batch job*
     - VoiceBlueprintPro
     - Tres sentidos de *job* (VBP-09): espacio de trabajo de un medio, tarea de ejecución y lote. En ehangor solo el segundo se parece a una ejecución (candidato) y ninguno es el job
   * - *studio project*
     - VoiceBlueprintPro
     - Instantánea del editor que referencia un job: proyecto de procesamiento (candidato), no colección
   * - *voice profile* (``clone``, ``design``)
     - VoiceBlueprintPro
     - Voz (candidato) solo en su variante diseñada o predefinida; la clonación está fuera del dominio
   * - ``segments_rev``, ``segments_write_rev``
     - VoiceBlueprintPro
     - Contadores de concurrencia; **no** son revisiones de un resultado (A-19)
   * - ``request.json`` y ``checkpoint.json`` (doblaje en el teléfono)
     - VoiceBlueprintPro (Android)
     - Petición con especificación fijada / avance recuperable, que en ehangor son los segmentos y resultados intermedios válidos (modelo, §2.8)
   * - *Run on: This phone / My computer*
     - VoiceBlueprintPro (SPEC móvil)
     - Destino de ejecución (candidato)
   * - *Task* (``name``, ``systemPrompt``, ``modelId``, ``shortcutId``)
     - SmolChat-Android (``af1ad0a``, ``data/TasksDB.kt``)
     - Perfil (configuración reutilizable que se copia al pedir: DC-14; perfil de procesamiento, propuesto). **No** es un job ni una secuencia; ``shortcutId`` es un acceso directo del lanzador, sin equivalente en el dominio (modelo, §2.15)
   * - *Knowledge base* de proyecto; búsqueda de documentos para el modelo
     - Off Grid AI (``25ed01f``; :doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §3 y SR-04)
     - Sin equivalente: en ehangor la necesidad es localizar segmentos de resultados propios (``F-06``, C17); los documentos importados con identidad por resumen informan Q9
   * - ``QUALIFIED``, ``PARTIALLY_QUALIFIED``
     - Referencias de ehangor (inventario) y veredictos candidatos de cualificación
     - En el inventario: aplicabilidad evaluada; en la cualificación: veredicto de inferencia. Ninguno es el estado «cualificado» de un concepto (A-16)
   * - ``DISCOVERED``, ``DOWNLOADABLE``, ``INSTALLED``, ``RESIDENT``…
     - Aplicaciones de IA local; §84 de la instrucción 1.4.1
     - Solo «instalado» es condición del dominio del modelo de inferencia; los demás son hechos de catálogo, condiciones calculadas, resultados de comprobación o estado técnico

Fuente: lectura de referencias de la 1.4.0 (commits Seal ``5a4f5fb9``, YTDLnis ``0c2fd4eb``, NewPipe ``62c87aa6b``, VidBee ``587f0d0``, Ghost-Downloader-3 ``b824a78f``, YTDownload-2026 ``0abda8e``, Parabolic ``1118e6a3``, Open Video Downloader ``c402ee3``, VoiceStudio ``d9061408c``, vlc-android ``17fbcc953``), resumida en :ref:`interesados y necesidades, §8 <business-stakeholders-and-needs-8-organizacion-en-productos-de-referencia>`. Filas de la 1.4.2: SmolChat-Android ``af1ad0a`` (inspeccionado en la asignación del modelo conceptual) y Off Grid AI ``25ed01f`` (:doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`). Filas de la 1.4.1: :doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>` (``e9a2a63``), :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>` y :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`.

.. _analysis-domain-dictionary-6-coherencia-y-divergencias:

6. Coherencia y divergencias
----------------------------

Comprobación de la terminología del modelo conceptual y del diccionario con la visión, los objetivos, los procesos, las capacidades, los estados, los casos de uso, las reglas y los requisitos (§91). **Ningún requisito ni autoridad ajena se modifica aquí**: cada divergencia queda con su impacto y una propuesta para quien tiene la autoridad.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Divergencia
     - Dónde
     - Impacto
     - Propuesta y autoridad
   * - DV-01
     - La playlist se define como «colección de contenidos» y la fuente de contenido como lo que «se consulta repetidamente»
     - Vocabulario §1 y §1.2
     - Confunde la playlist remota con la colección del Usuario (A-13) y la fuente con la suscripción
     - Mantener los identificadores y remitir aquí para el significado (aplicado como nota en el vocabulario); redacción nueva a decidir por el Responsable
   * - DV-02
     - *media collection* figura en §1.2 como «reservado, sin requisito aprobado» y en §1.3 como lista ordenada; UC-40 está aceptado desde la 2.7.0
     - Vocabulario §1.2
     - Estado desactualizado del término
     - Nota de remisión a §1.3 en el vocabulario (aplicada; la fila no se borra)
   * - DV-03
     - El job se define como «expandir una URL o descargar un contenido»; el vocabulario §1.3 y UC-33 lo usan para toda operación
     - Vocabulario §1; UC-33 paso 3
     - Las operaciones de procesamiento quedan fuera de la definición literal
     - Definición ampliada en este diccionario; el vocabulario la conserva hasta que el Responsable apruebe el cambio
   * - DV-04
     - *Media* se define como «contenido descargable (video o audio)»; la visión 2.0 habla de «contenido multimedia e información derivada» y UC-40 de «medio local»
     - Vocabulario §1; visión §1; UC-40
     - La información derivada podría leerse como contenido; el medio local no tiene identidad
     - Lo derivado es resultado (DC-11); medio local pendiente (Q5)
   * - DV-05
     - La ejecución se define con «intentos» entre sus elementos; BR-15 define el intento como reintento pedido por el Usuario, que puede abarcar varias realizaciones
     - Vocabulario §1.3
     - Invierte la relación entre intento y ejecución
     - Ejecución candidata (DC-21); el vocabulario se revisa al cualificarla
   * - DV-06
     - Los estados de un resultado difieren: BR-29 (en proceso, publicado, fallido, ausente, desaparecido después, no verificable) frente al análisis §13.13 (no pedido, pedido obligatorio u opcional, en proceso, publicado, fallido, ausente al consultar, no verificable)
     - BR-29; análisis §13.13
     - §13.13 mezcla obligatoriedad con estado; «ausente» designa dos situaciones (opcional no ofrecido y archivo que desaparece)
     - Modelo de estados del resultado con las dos fuentes separadas (:ref:`comportamiento <analysis-behavior-models-1-modelos-de-estados>`); reconciliación de la regla: agente ``requirements``
   * - DV-07
     - El diagrama del ciclo de vida del análisis §13.13 no tiene la entrada directa a ``SKIPPED``, ``CANCELLATION_REQUESTED → COMPLETED`` ni la purga de ``SKIPPED``, que el código y el diseño sí tienen
     - Análisis §13.13
     - El análisis no describe el comportamiento implementado
     - Registrado por la conversión de diagramas (1.4.0); tabla completa en el modelo de comportamiento; corrección del análisis: agente ``requirements``
   * - DV-08
     - «Estados» de la cola (en espera de un sitio o de la red, fuera de la ventana) que son condiciones de la elegibilidad, no estados guardados
     - Brecha G-01 (1.0.0)
     - Un modelo de estados de la cola con esos estados contradiría el análisis §13.13 («la elegibilidad no se guarda como estado»)
     - G-01 se redefine en el modelo de comportamiento: la cola solo tiene la pausa como estado
   * - DV-09
     - Definiciones del vocabulario que dependen de la implementación (espera del sitio, reclamación, *owner token*, ventana)
     - Vocabulario §1
     - Atan el significado a un mecanismo
     - El diccionario define sin tecnología; el vocabulario conserva la forma técnica
   * - DV-10
     - «Procedencia» designa quién creó el job (vocabulario, BR-46) y de qué procede un resultado (visión §10.4)
     - Vocabulario §1.2; visión §10.4
     - Dos conceptos con un término
     - Calificar siempre (A-10, Q7). **Aplicada en la visión** (§10.4 califica «procedencia de los resultados» y remite a este diccionario); **abierta en BR-46**, que sigue usando «procedencia» sin calificar: agente ``requirements``
   * - DV-11
     - La visión 2.0, §12, encabeza con «Resultado» una columna de *outcomes* («Menos trabajo manual»…)
     - Visión §12
     - Contradice A-06 y el análisis estratégico, §2
     - **Cerrada** (1.4.0, integración): la visión, §12, encabeza la columna con «Resultado esperado»
   * - DV-12
     - UC-42 (independencia) dice «un job es una ejecución»
     - UC-42 (candidato)
     - Contradice BR-55 (2) y DC-21
     - Revisar al decidir UC-42 (Q4): agente ``requirements``
   * - DV-13
     - El modelo de productos de trabajo (§13.4 y §13.5) declara el vocabulario como autoridad del diccionario
     - :doc:`Modelo de productos de trabajo </knowledge-base/methodology/work-product-model>`
     - Dos autoridades para el significado de los términos del dominio
     - **Cerrada** (1.4.0, integración): el modelo de productos de trabajo, §13.4 y §13.5, declara este diccionario autoridad del significado y el vocabulario, del identificador
   * - DV-14
     - La estrategia documental (§12) y el índice de la base de conocimiento dicen que el vocabulario de dominio es el §1 del vocabulario y que es la «ontología del dominio»
     - Estrategia documental §12; base de conocimiento, índice
     - Remiten a una autoridad que ya no es la del significado
     - **Cerrada** (1.4.0, integración): la estrategia documental (§12 y §24) añade la nota de la 1.4.0 y el índice de la base de conocimiento remite al modelo conceptual y a este diccionario
   * - DV-15
     - El vocabulario se presenta como «una palabra por concepto» y fuente de todo identificador; hay términos del dominio sin identificador (cola, procedencia del resultado, propiedad, modo de red, especificación de la obtención)
     - Vocabulario, introducción
     - Términos del dominio sin forma técnica acordada
     - Identificadores pendientes; ``queue`` se propone (componente ``job_queue`` en el código)
   * - DV-16
     - El objetivo aceptado de UC-33 y la entrada «Transcripción» (§3) exigen marcas de tiempo; UC-34 A3 acepta texto sin tiempos, la investigación (§39 de la 1.4.1) pide reconocer la transcripción útil sin ellos, y la definición dice «obtenido del audio», lo que excluye la obtenida del sitio y la importada
     - UC-33 (objetivo); §3 de este diccionario; UC-34 A3
     - Una transcripción sin tiempos o aportada por el Usuario no cabría en la definición
     - «Temporizada» como atributo y formas de la transcripción como entradas propuestas (§3; modelo, IN-16); la definición aprobada no se cambia aquí. Redacción del objetivo de UC-33: agente ``requirements`` (1.5.0)
   * - DV-17
     - «Cualificado» designa el estado de un concepto de este modelo, el veredicto ``QUALIFIED`` de la cualificación de inferencia, la aplicabilidad evaluada del inventario de referencias y *device qualification* del vocabulario §1.3
     - Modelo conceptual §2.1; investigación de cualificación §10 (QF-14); inventario de referencias; vocabulario §1.3
     - Una afirmación «modelo cualificado» es ambigua entre «concepto con evidencia» y «modelo de inferencia que satisface criterios»
     - Calificar siempre (A-16; §1.1). Nombre del veredicto en la especificación suplementaria (SUP-P10): quien la administre
   * - DV-18
     - El §2 prohíbe nombrar tecnologías en las definiciones y DV-09 dice que el diccionario ya define sin ellas, pero tres entradas del §3 conservan términos de la realización histórica: «Identidad del contenido» («extractor», unidad con que yt-dlp reconoce un sitio), «Propiedad de un resultado» e «Instalación» («reclamación», «ruta», mecanismo de ADR-0030) y «Cancelar / detener / interrumpir» (``run``, ``Ctrl+C``, interfaz de línea de comandos). La entrada «Especificación» enumera «selector o preajuste», vocabulario de la selección de formatos de la realización actual
     - §3 de este diccionario; modelo conceptual, DC-01, DC-02, DC-20, IN-04 (§12.3, T-01, T-03, T-04)
     - El significado queda atado al componente de obtención, al mecanismo de propiedad y a una sola interfaz (instrucción 1.4.3, §101; ADR-0032)
     - Propuesta (1.4.3, no aplicada porque son definiciones aprobadas): «identificador que el servicio que publica asigna al contenido»; «el job registró el resultado y conserva la evidencia de haberlo escrito en esa ubicación»; «la sesión de ejecución de la cola»; atributos de la especificación sin sintaxis concreta. Clase de cambio: clarificación, salvo la identidad del contenido si se extiende a contenidos sin sitio (cambio semántico ligado a Q5 y Q9). Autoridad: Responsable; redacción de reglas: agente ``requirements`` (BRF-01, BRF-02)
   * - DV-19
     - UC-38 A1 (propuesto) dice que una corrección «invalida» los resultados posteriores de los segmentos afectados, y el vocabulario de diseño tiene *invalidated result* (técnico, §1); IN-14 y la instrucción 1.4.3 (§164) distinguen que un resultado deje de ser **vigente** (reutilizable) para una revisión nueva de que deje de **existir**
     - UC-38 A1; vocabulario §1.3; modelo conceptual, IN-14 y §12.8
     - «Invalidar» puede leerse como borrar o sustituir, contra IN-14 y BR-53
     - Usar «deja de ser vigente (no reutilizable) para la nueva revisión» en los flujos de UC-33 a UC-38 al reconciliarlos (1.5.0): agente ``requirements``

**Coherencia comprobada sin divergencia:** la visión 2.0 no impone organización (§9) y el modelo no hace obligatoria ninguna agrupación (IN-07); los objetivos OBJ-01 y OBJ-05 usan «resultado» como *output* o como resultado esperado de forma distinguible; los procesos P1 a P6 y las capacidades C01 a C18 usan «resultado», «colección», «suscripción» y «acceso comercial» con el significado de este diccionario; las reglas de tipo hecho (BR-29, BR-32, BR-40, BR-46, BR-50, BR-52) coinciden con sus entradas.

**Enlace desde el análisis estratégico.** El :ref:`análisis estratégico, §2 <business-strategy-analysis-2-cadena-de-valor>` y la visión, §10.4, remiten ya a este diccionario (§4) por la ambigüedad del término «resultado» y de «procedencia»; el detalle de A-06 y A-10 está en el :ref:`modelo conceptual, §3 <analysis-domain-model-3-ambiguedades>`.

**Estado de las divergencias tras la integración de la 1.4.0:** cerradas DV-11, DV-13 y DV-14 por sus autoridades; DV-10 aplicada en la visión y abierta en BR-46; las demás, abiertas con la propuesta indicada. **1.4.1:** DV-16 y DV-17 nuevas y abiertas; ninguna anterior cambia de estado. **1.4.3:** DV-18 y DV-19 nuevas y abiertas; DV-09 conserva su texto, pero su afirmación de que el diccionario define sin tecnología solo se cumple tras resolver DV-18.
