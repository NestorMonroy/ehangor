.. _business-stakeholders-and-needs:

==========================
Interesados y necesidades
==========================

:Responsabilidad: autoridad de los interesados (``SH-NN``), de sus perfiles de utilización, de las necesidades que justifican ehangor (``NEED-NN``) y de las oportunidades (``OPP-NN``). La :doc:`visión </product/vision>` las resume y orienta; los requisitos de stakeholder (:doc:`catálogo </requirements/stakeholder-requirements>`) y los requisitos de negocio las aterrizan.
:Estado: elaborado en la instrucción ehangor 1.4.0 (§39–§42, §53–§57) a partir de evidencia existente. **Ninguna necesidad está validada por usuarios**: no existen entrevistas, encuestas ni datos de uso de personas distintas del Responsable. Cada elemento declara su fuente y su estado de validación.
:Fecha: 2026-11-28; actualizado el 2026-11-29 (instrucción ehangor 1.4.1, §33 y §35: necesidades declaradas por el Responsable, NEED-05 ampliada y NEED-13 nueva).

.. _business-stakeholders-and-needs-1-fuentes-y-limites:

1. Fuentes y límites
--------------------

Las necesidades proceden de tres clases de fuente, que no tienen el mismo valor probatorio:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Qué es
     - Ejemplos
     - Qué permite afirmar
   * - Decisión del Responsable
     - Instrucción o decisión registrada, con fecha o commit
     - Visión 1.0 (``dfa449d``, 2026-11-23); aceptación de casos de uso (2.6.0, 2.7.0); modelo comercial (2.7.0); dirección conceptual (1.4.0, §26)
     - Que el Responsable declara la necesidad o la dirección; no su frecuencia entre usuarios
   * - Observación del producto
     - Comportamiento medido en una campaña o experimento
     - Campaña T42 del predecesor en Windows (2026-11-25, :ref:`análisis, §1 y §2 <requirements-requirements-analysis-1-necesidad-61>`); riesgos R-20, R-21, R-24, R-25
     - Que el problema ocurre; en un único equipo y con el Responsable como Evaluador
   * - Productos de referencia
     - Técnica de descubrimiento (BABOK v3, 10.4 y 10.18) sobre productos de terceros
     - :ref:`Análisis, §15 a §17 <requirements-requirements-analysis-15-descubrimiento-funcional-250>`; estructuras de organización leídas en código (§8)
     - Que otros productos decidieron atender una necesidad; no que los usuarios de ehangor la tengan

**Límite declarado:** la elicitación con interesados (BABOK v3, 4.2) no se ha realizado con usuarios. Toda necesidad atribuida al Usuario es **declarada** (por el Responsable) o **inferida** (de la observación o de referencias), y se identifica así. Validarla requiere la evidencia indicada en cada fila.

.. _business-stakeholders-and-needs-2-interesados:

2. Interesados
--------------

Un interesado tiene interés en ehangor o es afectado por él; no necesariamente interactúa con el producto (eso es un actor: :doc:`modelo de actores </analysis/actors>`).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Interesado
     - Responsabilidad e interés
     - Necesidades
     - Influencia
     - Restricciones y relación
     - Evidencia
     - Validación
   * - SH-01
     - Usuario
     - Persona que obtiene, organiza y aprovecha contenido multimedia con ehangor en sus equipos; interés: obtener y conservar el contenido y sus resultados sin vigilar cada actividad ni configurar herramientas
     - NEED-01 a NEED-08, NEED-11
     - Indirecta: a través del Responsable (no hay canal de elicitación)
     - Recursos propios (equipo, conexión, almacenamiento); responde de lo que obtiene y de las credenciales que aporta. Desempeña el actor User y, al automatizar, el canal Programa cliente
     - Visión 1.0 (``dfa449d``); casos de uso aceptados
     - Identificado por el Responsable; sus perfiles (§3) son hipótesis
   * - SH-02
     - Responsable del producto
     - Decide el alcance, las aprobaciones, el modelo comercial y la hoja de ruta (Gestión del producto); interés: un producto con valor que pueda sostenerse
     - NEED-09, NEED-10
     - Decisoria
     - Única autoridad de aprobación (:doc:`gobierno </project-management/governance>`)
     - Gobierno, §4.5; instrucciones numeradas
     - Confirmado (es la fuente de las instrucciones)
   * - SH-03
     - Mantenedor
     - Desarrolla, decide técnicamente (ADR) y publica; interés: un motor limpio y documentado, y actualizar las dependencias de forma controlada
     - NEED-10, NEED-03
     - Alta sobre la solución técnica
     - Rol; quién lo desempeña lo asigna el gobierno
     - Visión 1.7, §3 («Autor y mantenedor»)
     - Declarado
   * - SH-04
     - Evaluador
     - Valida el producto en la plataforma de destino; interés: validar sin esperas ni pasos manuales innecesarios
     - NEED-12
     - Media: sus resultados deciden la aceptación de una entrega
     - Interviene en campañas (ADR-0021: validación integral después de implementar)
     - :ref:`Análisis, §1 y §2.2 <requirements-requirements-analysis-1-necesidad-61>` (51 % del tiempo de la sesión T42 en esperas)
     - Observado en una campaña del predecesor
   * - SH-05
     - Canales de distribución
     - Tiendas (Google Play, App Store, Microsoft Store) y distribución directa; interés: que el producto cumpla sus políticas de contenido, compras y privacidad
     - — (imponen condiciones, no necesidades)
     - Alta: pueden impedir la publicación
     - Políticas de cada tienda (SUP-C12, SUP-C13; R-34 a R-36, R-40); el gobierno los trata como interesados con condiciones propias (§4.5)
     - :ref:`Modelo de negocio, §6 <business-business-model-and-case-6-mecanismos-de-cada-canal-documentacion-oficial>`
     - Identificado; canales sin decidir (D-27)
   * - SH-06
     - Proveedores de componentes y capacidades
     - Proyectos de los que depende la obtención y el procesamiento (extracción, conversión multimedia, modelos de procesamiento) y, si se eligen, proveedores de inferencia remota; interés propio fuera de ehangor
     - — (condicionan; ver NEED-10)
     - Alta: sus cambios pueden romper capacidades (T42-D3, R-07) y sus licencias condicionan la distribución (R-37)
     - Licencias y versiones fijadas (:doc:`registro de dependencias </engineering/dependency-register>`)
     - R-07, R-37; D-28
     - Identificado
   * - SH-07
     - Titulares de contenido y operadores de sitios
     - Afectados por la obtención; interés: que se respeten sus controles y condiciones
     - NEED-11, en su parte de respeto de los controles (su interés se expresa como restricción)
     - Alta: pueden restringir el acceso (R-20, R-21)
     - Restricción del Responsable (2026-11-26): no evadir controles, bloqueos ni restricciones geográficas. El actor Media site es el rol técnico del sitio, no este interesado
     - Visión, §6; :ref:`análisis, §1 <requirements-requirements-analysis-1-necesidad-61>`
     - Hipótesis de interesado: inferido de la restricción, no declarado como tal
   * - SH-08
     - Red de publicidad
     - Proveedora de anuncios en Android e iOS tras el periodo inicial; interés: mostrar anuncios con sus condiciones de privacidad
     - —
     - Media (privacidad de su SDK, R-41)
     - No elegida (D-26); nunca en Windows
     - Modelo comercial aprobado (:ref:`modelo de negocio, §3 <business-business-model-and-case-3-modelo-comercial-aprobado>`)
     - Candidato: existe solo si se elige una red

.. _business-stakeholders-and-needs-3-segmentos-perfiles-y-contextos:

3. Segmentos, perfiles y contextos
----------------------------------

No se elaboran perfiles demográficos: no hay datos. Se distinguen las dimensiones que ehangor ya usa:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dimensión
     - Valores
     - Estado
     - Fuente
   * - Segmento (por plataforma de uso)
     - Windows (CLI y GUI) primero; Android e iOS después
     - Aprobado como orientación del modelo de negocio
     - :ref:`Modelo de negocio, §2 <business-business-model-and-case-2-modelo-de-negocio>`; ADR-0032
   * - Perfil P-A: obtención desatendida
     - Obtiene muchos contenidos (playlists, canales) sin vigilar cada obtención
     - Declarado (visión 1.0) y observado en T42
     - ``dfa449d``; análisis, §2.1
   * - Perfil P-B: recursos modestos
     - Equipos y conexiones modestos
     - Declarado (visión 1.0); sin medición
     - ``dfa449d``
   * - Perfil P-C: organización y recuperación
     - Conserva, localiza y reutiliza lo obtenido y sus resultados
     - Hipótesis: el Responsable aceptó UC-25 y UC-40; no hay evidencia de uso
     - Instrucciones 2.6.0 y 2.7.0
   * - Perfil P-D: información derivada
     - Necesita texto, traducción, resumen, subtítulos o voz a partir del contenido
     - Hipótesis: objetivos UC-33 a UC-38 aceptados; sin evidencia de demanda
     - Instrucción 2.7.0; referencias VoiceStudio y VidBee
   * - Perfil P-E: automatización
     - Integra ehangor en otros programas o guiones
     - Hipótesis inferida de referencias (SUP-I01)
     - :ref:`Análisis, §15 <requirements-requirements-analysis-15-descubrimiento-funcional-250>`
   * - Contexto de uso
     - Línea de comandos, escritorio gráfico, móvil; con o sin conexión; recursos de procesamiento variables
     - Contextos previstos; solo la línea de comandos existe
     - ADR-0032; :doc:`contexto del sistema </analysis/system-context>`

Un mismo Usuario puede tener varios perfiles; los perfiles no son actores ni segmentos de mercado medidos.

.. _business-stakeholders-and-needs-4-necesidades:

4. Necesidades
--------------

Cada necesidad se expresa sin solución. **Estado de validación:** *observada* (evidencia del producto), *declarada* (decisión del Responsable), *inferida* (de referencias o de otra necesidad) o *hipótesis* (propuesta sin fuente primaria).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Necesidad
     - Interesado
     - Situación actual
     - Resultado deseado
     - Impacto si no se atiende
     - Evidencia
     - Validación
   * - NEED-01
     - Obtener contenido multimedia de forma fiable, también en lotes grandes, sin vigilar cada obtención
     - SH-01 (P-A)
     - El motor obtiene y expande playlists con cola persistente; probado en Linux, validación parcial en Windows
     - El contenido pedido termina obtenido o con una causa comprensible, sin vigilancia
     - Trabajo manual de seguimiento; obtenciones perdidas
     - Visión 1.0; T42; UC-02 a UC-04 implementados (flujos básicos)
     - Declarada y observada
   * - NEED-02
     - No perder el trabajo pedido ni el ya realizado ante cierres, fallos o condiciones externas, y poder retomarlo
     - SH-01 (P-A, P-B)
     - Se recupera tras cierres (UC-06); ante cortes de red o bloqueos del sitio los jobs fallan en segundos (sin estado de espera)
     - El trabajo se conserva y continúa cuando la condición desaparece
     - Reintentos manuales; intentos gastados contra un sitio que restringe
     - T42 (8 jobs ``FAILED`` por red; bloqueo del sitio); R-20, R-21, R-25
     - Observada
   * - NEED-03
     - Disponer del producto listo sin preparar ni configurar herramientas a mano
     - SH-01, SH-03
     - Instalación reproducible con cuatro comandos, uno de ellos para obtener la build multimedia
     - Entorno listo y verificado siguiendo solo la guía de instalación
     - Abandono antes de usar el producto; errores de configuración
     - Visión 1.0; ADR-0038; OBJ-02
     - Declarada; no comprobada en Windows para ehangor
   * - NEED-04
     - Organizar, relacionar, localizar y recuperar el contenido obtenido y los resultados producidos
     - SH-01 (P-C)
     - Los jobs y sus archivos de salida se listan y consultan; no hay organización del contenido
     - Encontrar y reutilizar lo obtenido sin depender de la estructura de carpetas
     - Contenido disperso; duplicados; pérdida de contexto de cómo se obtuvo
     - UC-25 y UC-40 aceptados; referencias (§8)
     - Declarada por el Responsable (1.4.1, §33, n.º 1); validación con interesados externos: pendiente
   * - NEED-05
     - Obtener y conservar información derivada del contenido (texto, traducción, resumen, subtítulos, voz) conforme a sus objetivos; la transcripción completa es un producto en sí, consultable, traducible y aprovechable sin generar traducción ni doblaje (ampliación de la 1.4.1)
     - SH-01 (P-D)
     - No existe ninguna capacidad de procesamiento
     - Productos de información derivados del contenido, con su procedencia
     - Dependencia de otras herramientas para cada transformación
     - UC-33 a UC-38 aceptados (2.7.0); referencias VoiceBlueprintPro (principal desde la 1.4.1), VoiceStudio, VidBee
     - Declarada por el Responsable (1.4.1, §33, n.º 2 y n.º 5); demanda de usuarios externos: pendiente
   * - NEED-06
     - Realizar las actividades de obtención, organización y transformación sin repartirlas entre aplicaciones y procedimientos distintos
     - SH-01
     - Hoy la obtención usa ehangor; las demás actividades requieren otras herramientas
     - Un recorrido continuo desde el contenido hasta su aprovechamiento
     - Fragmentación, pasos manuales entre herramientas, pérdida de procedencia
     - Propuesta de visión (1.4.0, §27); visión 1.0 (CLI de cientos de opciones, herramientas externas)
     - Declarada por el Responsable (1.4.1, §33, n.º 3); evidencia de usuarios externos: pendiente (U-03)
   * - NEED-07
     - Controlar los recursos propios, la privacidad y la permanencia de los datos, y poder trabajar sin depender de servicios innecesarios
     - SH-01 (P-B, P-D)
     - Todo el procesamiento actual es local; no hay procesamiento de contenido
     - Elegir dónde se procesa, cuánto recurso se usa y qué sale del equipo
     - Costes o exposición de datos no elegidos; imposibilidad de trabajar sin conexión
     - Propuesta de visión (1.4.0, §27); BR-49; D-28 (alternativas local, remota, híbrida)
     - Declarada por el Responsable (1.4.1, §33, n.º 4 y n.º 7); preferencias de usuarios externos: pendiente
   * - NEED-08
     - Usar el producto en el contexto y la plataforma que tenga (línea de comandos, escritorio, móvil)
     - SH-01
     - Solo existe la línea de comandos en Windows y Linux
     - Las mismas capacidades esenciales en cada contexto, respetando sus límites
     - Alcance limitado a quien use la línea de comandos
     - ADR-0032; OBJ-03
     - Declarada (orientación multiplataforma)
   * - NEED-09
     - Sostener el producto económicamente sin comprometer los datos ni el trabajo del Usuario
     - SH-02
     - Modelo comercial aprobado; mecanismos y precios pendientes
     - Ingresos en los segmentos previstos, con preservación de los datos
     - Producto no sostenible
     - :ref:`Modelo de negocio, §3 <business-business-model-and-case-3-modelo-comercial-aprobado>`; BR-54
     - Declarada
   * - NEED-10
     - Evolucionar el producto sin duplicar sus reglas por interfaz y absorber los cambios de las dependencias de forma controlada
     - SH-02, SH-03
     - Motor único con contratos independientes de la interfaz; dependencias fijadas
     - Cada interfaz reutiliza el motor; actualizar una dependencia es un cambio controlado
     - Divergencia entre interfaces; roturas por cambios externos
     - ADR-0032; R-07; visión 1.7, §3
     - Declarada
   * - NEED-11
     - Que el producto respete los controles de los sitios y proteja las credenciales y la privacidad del Usuario
     - SH-01, SH-07
     - Restricción vigente; credenciales sin capacidad implementada
     - Obtención dentro de los controles del sitio; credenciales protegidas
     - Bloqueos, exposición de credenciales, conflicto con titulares
     - Restricción del Responsable (2026-11-26); BR-12, BR-34, BR-35, BR-49
     - Declarada
   * - NEED-12
     - Validar cada entrega en la plataforma de destino sin depender de esperas ni pasos manuales innecesarios
     - SH-04
     - La sesión T42 dedicó el 51 % del tiempo a esperas
     - Validaciones que se ejecutan y comprueban por bloques
     - Validación lenta y propensa a errores
     - :ref:`Análisis, §2.2 <requirements-requirements-analysis-22-mapa-de-flujo-de-valor-de-la-sesion-de-validacion-1034>`
     - Observada (necesidad del proyecto, no del producto)
   * - NEED-13
     - Consumir y comprender el contenido multimedia en su idioma original o en otros idiomas disponibles, eligiendo la pista de audio y los subtítulos y pasando del medio a su transcripción, traducción o subtítulos y de vuelta
     - SH-01 (P-C, P-D)
     - No existe consumo en ehangor; las referencias reproducen pistas internas y externas y cambian de idioma, pero ninguna ofrece una vista de transcripción sincronizada (análisis de reproducción multimedia)
     - Consultar el contenido y sus productos de información en el idioma elegido sin perder la posición y sin obligar a generar un doblaje para leer una traducción
     - Fragmentación entre reproductor, editor de subtítulos y documentos; pérdida de contexto al consultar
     - 1.4.1, §4 (escenario de referencia) y §33, n.º 6; reconciliación de C19 (:ref:`capacidades, §12 <analysis-capabilities-12-reproduccion-multilingue>`)
     - Declarada por el Responsable (1.4.1, §33, n.º 6); demanda de usuarios externos: pendiente

.. _business-stakeholders-and-needs-5-oportunidades:

5. Oportunidades
----------------

Una oportunidad no es una necesidad: describe una posibilidad cuyo valor debe demostrarse. La disponibilidad de una tecnología no es por sí misma una oportunidad de negocio.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Oportunidad
     - Clase
     - Necesidad que atendería
     - Valor que la justificaría
     - Estado
   * - OPP-01
     - Integrar en un mismo producto la obtención, la organización y la transformación del contenido
     - Mejora del producto
     - NEED-04, NEED-05, NEED-06
     - Menos pasos entre herramientas y conservación de la procedencia
     - Hipótesis: requiere evidencia de que los usuarios encadenan esas actividades
   * - OPP-02
     - Procesar localmente cuando los recursos lo permitan
     - Tecnológica
     - NEED-05, NEED-07
     - Privacidad, trabajo sin conexión y coste de inferencia no trasladado
     - Evidencia de ejecución local en referencias (VoiceStudio, Edge0); viabilidad en los equipos del Usuario sin cualificar (R-39)
   * - OPP-03
     - Llegar a los usuarios de Android e iOS con el mismo motor
     - Comercial
     - NEED-08, NEED-09
     - Alcance y ingresos en los segmentos móviles
     - Viabilidad técnica por cualificar (R-31, R-33); canales pendientes (D-27)
   * - OPP-04
     - Ofrecer información derivada como valor diferencial frente a herramientas que solo obtienen
     - Comercial
     - NEED-05, NEED-09
     - Diferenciación y, si se decide, capacidades incluidas por modalidad
     - Hipótesis; depende de D-28
   * - OPP-05
     - Reaccionar a las condiciones externas sin intervención
     - Mejora del producto
     - NEED-01, NEED-02
     - Menos trabajo manual y menos intentos gastados
     - Problema observado (T42); capacidad aceptada (UC-11, UC-17), sin implementar

.. _business-stakeholders-and-needs-6-relaciones:

6. Relaciones
-------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Necesidad
     - Objetivo de negocio
     - Requisito de negocio
     - Requisitos de stakeholder
     - Capacidades
   * - NEED-01
     - OBJ-01
     - BReq-02
     - StReq-01
     - C01, C02, C03, C07, C14
   * - NEED-02
     - OBJ-01
     - BReq-01
     - StReq-02
     - C05, C07, C12
   * - NEED-03
     - OBJ-02
     - BReq-03
     - StReq-03
     - C11, C13
   * - NEED-04
     - OBJ-05
     - BReq-06
     - StReq-04
     - C04, C17
   * - NEED-05
     - OBJ-05
     - BReq-06
     - StReq-05
     - C16
   * - NEED-06
     - OBJ-05
     - BReq-06
     - —
     - C16, C17 (hipótesis)
   * - NEED-07
     - OBJ-05 (relacionarla también con OBJ-01 o aprobar un objetivo propio es una decisión del Responsable: :doc:`objetivos de negocio </business/business-objectives>`, §8)
     - BReq-07
     - StReq-06
     - C09, C12, C16
   * - NEED-08
     - OBJ-03
     - BReq-04
     - — (no se creó StReq-07: duplicaría BReq-04 y no es verificable como requisito de un interesado)
     - C10 y todas las capacidades por contexto
   * - NEED-09
     - OBJ-04
     - BReq-05
     - —
     - C18
   * - NEED-10
     - OBJ-03
     - BReq-04
     - —
     - C13, C15
   * - NEED-11
     - OBJ-01
     - BReq-07
     - StReq-08
     - C08
   * - NEED-12
     - —
     - —
     - —
     - — (necesidad del proyecto: la atiende la planificación de las campañas)
   * - NEED-13
     - OBJ-05 (propuesta; aprobación del Responsable)
     - BReq-06 o uno propio (decisión del Responsable)
     - —
     - C19 (contribuyen C02, C16.1, C16.2, C16.4 y C16.6)

La columna de requisitos de stakeholder y la de capacidades las mantienen sus autoridades (:doc:`requisitos de stakeholder </requirements/stakeholder-requirements>`, :doc:`modelo de capacidades </analysis/capabilities>`); esta tabla es su entrada, no su sustituto. NEED-06, NEED-08, NEED-09 y NEED-10 no tienen requisito de stakeholder: la primera la declaró el Responsable como dirección (1.4.1, §33) sin interesado externo que la haya expresado y las otras tres son orientaciones o necesidades del negocio, que expresan los BReq. El identificador StReq-07 quedó sin asignar.

.. _business-stakeholders-and-needs-7-validacion-pendiente:

7. Validación pendiente
-----------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Información que lo validaría
     - Impacto de una interpretación incorrecta
   * - Perfiles P-C, P-D, P-E, NEED-04 a NEED-07 y NEED-13
     - El Responsable las declaró como dirección del producto (1.4.1, §33), lo que autoriza investigarlas y reconciliarlas; no las valida con interesados externos ni aprueba los requisitos derivados. Falta la declaración de usuarios reales (entrevistas, encuestas, uso observado)
     - Capacidades construidas sin demanda; organización del contenido equivocada
   * - NEED-06 (fragmentación)
     - Evidencia de que los usuarios encadenan obtención, organización y transformación
     - La integración no aportaría valor frente a herramientas separadas
   * - SH-07 como interesado
     - Confirmación del Responsable
     - Restricciones mal atribuidas
   * - SH-08
     - Elección de una red (D-26)
     - Ninguna mientras no se elija

.. _business-stakeholders-and-needs-8-organizacion-en-productos-de-referencia:

8. Organización en productos de referencia
------------------------------------------

Estructuras leídas en el código de las referencias (técnica de descubrimiento, nivel L2; no son evidencia de usuarios de ehangor). Alimentan la evaluación de conceptos del :doc:`modelo conceptual </analysis/domain-model>`.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Escenario
     - Productos donde aparece
     - Productos que no lo representan
   * - Un recurso en varias agrupaciones
     - NewPipe (``PlaylistStreamEntity``, ``FeedGroupSubscriptionEntity``), vlc-android (playlists y agrupaciones derivadas), Electrum (etiquetas por identificador)
     - Seal, YTDLnis, VidBee, YTDownload-2026, Parabolic (playlist como atributo); Ghost-Downloader-3 (categoría exclusiva)
   * - Resultado derivado de otro
     - VidBee (tarea hija de transcripción o conversión), VoiceStudio (historiales de doblaje, generación y exportación), yt-dlp (``--split-chapters``, ``--keep-video``)
     - Seal, NewPipe, Parabolic, YTDownload-2026
   * - Varias representaciones del mismo contenido
     - YTDownload-2026 (resultados tipados), YTDLnis (varias rutas), NewPipe (misiones de audio, video y subtítulo), VoiceStudio (pistas)
     - Seal, Parabolic
   * - Trabajo sin agrupación
     - Todos; explícito en VoiceStudio (``jobs.project_id`` anulable) y VidBee (``parentId`` nulo)
     - —
   * - Agrupación que no es trabajo
     - NewPipe, vlc-android, VoiceStudio (proyectos), YTDLnis (fuentes observadas), Ghost-Downloader-3 (categoría)
     - —
   * - Agrupación que sí es trabajo
     - Open Video Downloader (grupo cancelable), VidBee (tarea de playlist), ehangor (job de expansión)
     - —
   * - Historial frente a propiedad de archivos
     - Problema conocido: YTDLnis (``CHANGELOG.md``: borrar del historial borró la carpeta)
     - —
   * - Anotación del usuario
     - Electrum (etiquetas), VoiceStudio (``starred``), vlc-android (favoritos)
     - Resto

Commits y rutas de cada lectura: Seal ``5a4f5fb9``, YTDLnis ``0c2fd4eb``, NewPipe ``62c87aa6b``, VidBee ``587f0d0``, Ghost-Downloader-3 ``b824a78f``, YTDownload-2026 ``0abda8e`` (sin licencia: solo ideas), Parabolic ``1118e6a3``, Open Video Downloader ``c402ee3``, VoiceStudio ``d9061408c``, vlc-android ``17fbcc953``, Electrum ``fa102a250``.
