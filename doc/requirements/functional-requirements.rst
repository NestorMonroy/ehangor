.. _requirements-functional-requirements:

======================
Requisitos funcionales
======================

:Responsabilidad: catálogo de los requisitos funcionales (FR) derivados de los casos de uso.
:Estado: primera derivación, instrucción ehangor 1.0.0 (2026-11-27); cualificación preliminar del procedimiento en la 1.1.0 (§4); procedimiento de derivación, identidad y autoridad del catálogo cualificados en la 1.1.1 (§5 a §7); procedimiento ampliado con las dimensiones de la 1.2.0 (§84), pasos que no derivan FR medidos, casos evaluados contra los contratos individuales y evolución del catálogo hacia una autoridad propia (§5.5 a §5.7, §6.1 y §7.1); decisión pendiente sobre el formato del identificador canónico con alternativas en la 1.2.1 (§6.2). Los 133 FR del §3 se conservan sin cambios como conocimiento existente sujeto a reconciliación (§83 de la 1.2.0). **El catálogo del §3 sigue siendo preliminar**: que la verificación ``requirements`` pase prueba que coincide con las especificaciones, no que cada FR esté cualificado. Los FR heredan el estado de su caso de uso (aceptado o candidato); derivarlos no aprueba nada nuevo.
:Fundamento: :ref:`jerarquía de requisitos, §5 <knowledge-base-foundations-requirements-hierarchy-5-derivar-no-transformar>`.

1. Cómo se derivan
------------------

1. **Origen:** cada paso del **flujo básico** de una especificación de caso de uso cuyo sujeto es el sistema o uno de sus workers («El sistema…», «Durante la descarga, el worker…»). Los pasos de un actor (User, Media site, uv) no derivan FR: son interacciones, no capacidades del sistema.
2. **Identificador:** ``FR-NN.S``, donde ``NN`` es el caso de uso y ``S`` el número del paso. Un FR nombra así su origen sin una tabla de correspondencias.
3. **Texto:** el del paso, sin enlaces. El catálogo **se genera** con ``uv run python -m tools.requirements.check_requirements_model --write`` y la verificación ``requirements`` falla si no coincide con las especificaciones: no hay copias divergentes.
4. **Estado de implementación:** el del flujo básico del caso de uso (implementado o pendiente), según su campo «Estado».

.. _requirements-functional-requirements-2-alcance-de-esta-derivacion-y-trabajo-pendiente:

2. Alcance de esta derivación y trabajo pendiente
-------------------------------------------------

- **Nivel de paso, no atómico.** Un paso puede contener varias capacidades («El sistema valida…, y guarda…»). La atomización (FND_07: un FR, una capacidad) requiere análisis por paso y queda pendiente: dividir ahora, sin ese análisis, produciría FR artificiales.
- **Flujos alternativos y de excepción.** Sus 310 flujos alternativos y 86 de excepción ya tienen identificador (``UC-NN A<n>``, ``UC-NN E<n>``) y estado propios y son la autoridad de esos comportamientos; no se derivan FR de ellos en esta línea base.
- **Pasos con otro sujeto.** Algunos pasos describen al sistema con otro sujeto (``run``, el proceso, un adaptador) o con una construcción impersonal. No se derivan automáticamente; la revisión de esos pasos es parte de la atomización pendiente.
- **Estabilidad.** Si una especificación inserta un paso, los identificadores siguientes cambian. Mientras los FR no tengan referencias externas, la regeneración lo refleja; cuando se citen desde pruebas o diseño, la atomización deberá fijar identificadores estables.
- **Reglas de cálculo.** BR-25 y BR-43 (cálculos) se aplican en pasos ya derivados; no generan FR propios. *Corrección de la 1.2.0:* ninguna especificación cita BR-25 ni BR-43 en un paso, solo en su sección de reglas (UC-03, UC-11 y UC-17); la afirmación no se puede comprobar en las fuentes y el caso 11 del §5.7 la trata.

.. _requirements-functional-requirements-3-catalogo:

3. Catálogo
-----------

.. functional-requirements:start

Pasos de flujos básicos: **213**. FR derivados (pasos con el sistema como sujeto): **133**, de **41** casos de uso.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - FR
     - Origen
     - Capacidad (paso del sistema)
     - Definición del UC
     - Flujo básico
   * - FR-01.5
     - UC-01 paso 5
     - El sistema carga y valida la configuración.
     - aceptado
     - implementado
   * - FR-01.6
     - UC-01 paso 6
     - El sistema localiza ffmpeg siguiendo el orden de ADR-0006 (ruta configurada, build gestionada en ``<datos del usuario>/ehangor/ffmpeg/<build>/``, ``PATH``).
     - aceptado
     - implementado
   * - FR-01.7
     - UC-01 paso 7
     - El sistema verifica que ``ffmpeg.exe`` y ``ffprobe.exe`` existen y responden a ``-version``, y calcula su SHA-256 si no lo tiene en caché o si el archivo cambió.
     - aceptado
     - implementado
   * - FR-01.8
     - UC-01 paso 8
     - El sistema verifica que deno está disponible y que la base de datos se abre y tiene las migraciones aplicadas (las aplica si faltan).
     - aceptado
     - implementado
   * - FR-01.9
     - UC-01 paso 9
     - El sistema muestra, en inglés, la versión y la ruta de cada componente y el resultado de cada comprobación, y termina con código de salida ``0``.
     - aceptado
     - implementado
   * - FR-02.2
     - UC-02 paso 2
     - El sistema construye las download options combinando los argumentos con la configuración (argumentos > variables de entorno > ``config.toml`` > valores por defecto).
     - aceptado
     - implementado
   * - FR-02.3
     - UC-02 paso 3
     - El sistema valida cada URL (forma de URL) y las download options.
     - aceptado
     - implementado
   * - FR-02.4
     - UC-02 paso 4
     - Para cada URL, el sistema crea un job ``EXPANSION`` en estado ``PENDING`` con sus download options fijadas.
     - aceptado
     - implementado
   * - FR-02.5
     - UC-02 paso 5
     - El sistema muestra el id de cada job creado (por ejemplo, ``Queued job 42``) y termina con código ``0``.
     - aceptado
     - implementado
   * - FR-03.2
     - UC-03 paso 2
     - El sistema recupera los jobs interrumpidos (UC-06) y verifica ffmpeg con el estado guardado.
     - aceptado
     - implementado
   * - FR-03.3
     - UC-03 paso 3
     - El sistema arranca el pool con ``worker_count`` workers.
     - aceptado
     - implementado
   * - FR-03.4
     - UC-03 paso 4
     - El sistema toma un job ``EXPANSION`` pendiente y lo envía a un worker libre; el job pasa a ``RUNNING``.
     - aceptado
     - implementado
   * - FR-03.5
     - UC-03 paso 5
     - El worker extrae la URL con el Media site y descubre que es un solo contenido; publica ``SingleMediaFound``. El job pasa a ``DOWNLOAD`` y vuelve a ``PENDING``.
     - aceptado
     - implementado
   * - FR-03.6
     - UC-03 paso 6
     - El sistema vuelve a enviar el job a un worker; pasa a ``RUNNING``.
     - aceptado
     - implementado
   * - FR-03.7
     - UC-03 paso 7
     - El worker construye los parámetros de yt-dlp y la plantilla de salida, y empieza la descarga.
     - aceptado
     - implementado
   * - FR-03.8
     - UC-03 paso 8
     - Antes de descargar, el worker publica ``FormatSelected``; el sistema guarda ``selected_format_id``.
     - aceptado
     - implementado
   * - FR-03.9
     - UC-03 paso 9
     - Durante la descarga, el worker publica ``DownloadProgressed`` como máximo cada ``progress_interval_seconds``; el sistema muestra el progreso en inglés.
     - aceptado
     - implementado
   * - FR-03.10
     - UC-03 paso 10
     - Si el formato requiere unir audio y video, ffmpeg los une; el worker publica ``PostprocessingProgressed``.
     - aceptado
     - implementado
   * - FR-03.11
     - UC-03 paso 11
     - El worker publica ``JobCompleted`` con la ruta final; el job pasa a ``COMPLETED``.
     - aceptado
     - implementado
   * - FR-03.12
     - UC-03 paso 12
     - Cuando no quedan jobs pendientes, el sistema detiene el pool y termina con código ``0``.
     - aceptado
     - implementado
   * - FR-04.1
     - UC-04 paso 1
     - El worker extrae la URL sin resolver sus entradas (``process=False``).
     - aceptado
     - implementado
   * - FR-04.2
     - UC-04 paso 2
     - El worker recorre las playlist entries de forma perezosa, calculando ``playlist_index`` al enumerar.
     - aceptado
     - implementado
   * - FR-04.3
     - UC-04 paso 3
     - Por cada lote (por ejemplo, de 50 entradas), el worker publica ``PlaylistEntriesFound``.
     - aceptado
     - implementado
   * - FR-04.4
     - UC-04 paso 4
     - El sistema crea un job hijo ``DOWNLOAD`` ``PENDING`` por entrada, con su ``PlaylistContext`` (id, título, índice y número de entradas de la playlist).
     - aceptado
     - implementado
   * - FR-04.6
     - UC-04 paso 6
     - El worker publica ``JobCompleted``; la expansión pasa a ``COMPLETED``.
     - aceptado
     - implementado
   * - FR-05.2
     - UC-05 paso 2
     - El sistema registra una job request ``CANCEL`` por cada job y termina con código ``0``.
     - aceptado
     - implementado
   * - FR-05.6
     - UC-05 paso 6
     - El worker publica ``JobCancelled``; el job pasa a ``CANCELLED``.
     - aceptado
     - implementado
   * - FR-05.7
     - UC-05 paso 7
     - El sistema marca la job request como procesada.
     - aceptado
     - implementado
   * - FR-06.2
     - UC-06 paso 2
     - El sistema pasa los jobs ``RUNNING`` a ``PENDING`` y los ``CANCELLATION_REQUESTED`` a ``CANCELLED``.
     - aceptado
     - implementado
   * - FR-06.3
     - UC-06 paso 3
     - El sistema procesa las job requests pendientes (por ejemplo, cancelaciones registradas mientras ``run`` no estaba activo).
     - aceptado
     - implementado
   * - FR-06.4
     - UC-06 paso 4
     - El sistema envía un job de descarga interrumpido a un worker.
     - aceptado
     - implementado
   * - FR-06.5
     - UC-06 paso 5
     - El worker pide a yt-dlp el formato ``selected_format_id`` guardado, con la misma plantilla de salida y ``continuedl`` activo.
     - aceptado
     - implementado
   * - FR-07.2
     - UC-07 paso 2
     - El sistema registra, en una sola transacción, una job request ``RETRY`` por cada job ``FAILED`` o ``CANCELLED`` (una sola por job aunque se repita el id), informa de cada una y termina con código ``0``.
     - aceptado
     - implementado
   * - FR-07.5
     - UC-07 paso 5
     - El sistema marca la job request como procesada; el job se ejecuta como en UC-03 o UC-04.
     - aceptado
     - implementado
   * - FR-08.2
     - UC-08 paso 2
     - El sistema lee los jobs en orden de creación, con los filtros indicados.
     - aceptado
     - implementado
   * - FR-08.3
     - UC-08 paso 3
     - El sistema escribe una línea por job: id, tipo, estado, título (o la URL, si aún no tiene título) y, si falló, su failure reason. Termina con código ``0``.
     - aceptado
     - implementado
   * - FR-09.2
     - UC-09 paso 2
     - El sistema lee el job.
     - aceptado
     - implementado
   * - FR-09.3
     - UC-09 paso 3
     - El sistema escribe: id, tipo, estado, URL, título, intento (``attempt_count + 1``), formato elegido (o el format selector), solo audio, carpeta de descargas y archivo final. Termina con código ``0``.
     - aceptado
     - implementado
   * - FR-10.2
     - UC-10 paso 2
     - El sistema elige los estados: los indicados o, **sin opciones,** ``COMPLETED`` **y** ``CANCELLED`` (decisión del Responsable).
     - aceptado
     - implementado
   * - FR-10.3
     - UC-10 paso 3
     - Por cada job en esos estados, el sistema reúne sus descendientes (si es una playlist).
     - aceptado
     - implementado
   * - FR-10.4
     - UC-10 paso 4
     - El sistema borra los jobs en una sola transacción (con sus job requests, por ``ON DELETE CASCADE``).
     - aceptado
     - implementado
   * - FR-10.5
     - UC-10 paso 5
     - El sistema borra la carpeta de parciales de cada job borrado y las reclamaciones de nombres finales cuyo job ya no está en la cola.
     - aceptado
     - implementado
   * - FR-10.6
     - UC-10 paso 6
     - El sistema informa cuántos jobs borró (``downloaded files are kept``) y termina con código ``0``.
     - aceptado
     - implementado
   * - FR-11.2
     - UC-11 paso 2
     - El sistema aplaza el job (BR-04): vuelve a la cola sin gastar un intento y conserva sus parciales y la reclamación de su nombre.
     - aceptado
     - pendiente
   * - FR-11.3
     - UC-11 paso 3
     - El sistema deja de enviar los jobs afectados por la condición (BR-03); los demás continúan (continuidad selectiva).
     - aceptado
     - pendiente
   * - FR-11.4
     - UC-11 paso 4
     - El sistema informa al User de la condición, su alcance, los jobs aplazados y lo que hará la cola (BR-11).
     - aceptado
     - pendiente
   * - FR-11.5
     - UC-11 paso 5
     - El sistema aplica la política de continuidad (decisión D-2): esperar y comprobar, o terminar de forma ordenada cuando solo queden jobs aplazados.
     - aceptado
     - pendiente
   * - FR-14.2
     - UC-14 paso 2
     - El sistema registra la pausa, informa (``Queue paused; running jobs will finish``) y termina con código ``0``.
     - aceptado
     - pendiente
   * - FR-14.5
     - UC-14 paso 5
     - El sistema registra la continuación, informa (``Queue resumed``) y termina con código ``0``.
     - aceptado
     - pendiente
   * - FR-15.2
     - UC-15 paso 2
     - El sistema valida la URL, como en UC-02.
     - aceptado
     - pendiente
   * - FR-15.3
     - UC-15 paso 3
     - El sistema extrae la información del contenido con yt-dlp, sin descargar.
     - aceptado
     - pendiente
   * - FR-15.4
     - UC-15 paso 4
     - El sistema muestra:
     - aceptado
     - pendiente
   * - FR-15.5
     - UC-15 paso 5
     - El sistema termina con código ``0``. La cola no cambia.
     - aceptado
     - pendiente
   * - FR-16.2
     - UC-16 paso 2
     - El sistema ejecuta las comprobaciones de ``diagnose`` (UC-01).
     - aceptado
     - pendiente
   * - FR-16.3
     - UC-16 paso 3
     - El sistema recoge:
     - aceptado
     - pendiente
   * - FR-16.4
     - UC-16 paso 4
     - El sistema limpia los datos sensibles de todo el contenido (SUP-SEC01).
     - aceptado
     - pendiente
   * - FR-16.5
     - UC-16 paso 5
     - El sistema escribe el ``.zip`` y muestra su ruta.
     - aceptado
     - pendiente
   * - FR-17.2
     - UC-17 paso 2
     - El sistema comprueba el destino del job (BR-28): la carpeta de descargas y la de parciales existen o se pueden crear, admiten escritura, y sus unidades tienen espacio libre por encima del tamaño estimado del job, si se conoce, más el margen configurado.
     - aceptado
     - pendiente
   * - FR-18.2
     - UC-18 paso 2
     - El sistema valida cada opción y su combinación (BR-33).
     - aceptado
     - pendiente
   * - FR-18.3
     - UC-18 paso 3
     - El sistema guarda el perfil en la configuración y muestra su contenido efectivo.
     - aceptado
     - pendiente
   * - FR-19.2
     - UC-19 paso 2
     - El sistema valida el archivo: formato Netscape, tamaño razonable y cookies del sitio indicado. Nunca muestra su contenido.
     - aceptado
     - pendiente
   * - FR-19.3
     - UC-19 paso 3
     - El sistema guarda el perfil con la referencia al archivo y los sitios. No copia las cookies a la configuración ni a la base de datos (BR-34).
     - aceptado
     - pendiente
   * - FR-19.4
     - UC-19 paso 4
     - Al enviar un job de ese sitio, el sistema hace una copia temporal de las cookies para ese job (BR-35) y se la pasa a yt-dlp.
     - aceptado
     - pendiente
   * - FR-19.5
     - UC-19 paso 5
     - Al terminar el job, con cualquier resultado, el sistema borra la copia. El archivo original no cambia.
     - aceptado
     - pendiente
   * - FR-20.2
     - UC-20 paso 2
     - El sistema resuelve la configuración con la precedencia vigente (SUP-F03).
     - aceptado
     - pendiente
   * - FR-20.3
     - UC-20 paso 3
     - El sistema muestra cada clave con su valor efectivo y su origen (argumento, variable de entorno, ``config.toml`` o valor por defecto) y oculta los valores sensibles (SUP-SEC01).
     - aceptado
     - pendiente
   * - FR-21.2
     - UC-21 paso 2
     - El sistema valida la ventana y la guarda con la zona horaria local.
     - aceptado
     - pendiente
   * - FR-22.2
     - UC-22 paso 2
     - El sistema lee los jobs en una transacción de solo lectura.
     - aceptado
     - pendiente
   * - FR-22.3
     - UC-22 paso 3
     - El sistema escribe el documento con la versión del formato, la versión del programa y la fecha, sin credenciales ni rutas de reclamaciones (BR-34).
     - aceptado
     - pendiente
   * - FR-22.5
     - UC-22 paso 5
     - El sistema valida el documento completo: versión, campos y URLs.
     - aceptado
     - pendiente
   * - FR-22.6
     - UC-22 paso 6
     - El sistema crea un job ``PENDING`` por cada entrada que requiere trabajo, con sus download options, en una sola transacción. Las playlists se reconstruyen con su relación con las entradas.
     - aceptado
     - pendiente
   * - FR-22.7
     - UC-22 paso 7
     - El sistema muestra cuántos jobs creó, cuántos omitió por duplicados y por qué.
     - aceptado
     - pendiente
   * - FR-23.2
     - UC-23 paso 2
     - El sistema copia la base de datos con la API de copia de seguridad de SQLite, también si ``run`` está activo, y copia las reclamaciones.
     - aceptado
     - pendiente
   * - FR-23.3
     - UC-23 paso 3
     - El sistema verifica la copia (integridad de SQLite) y muestra su ruta y su tamaño.
     - aceptado
     - pendiente
   * - FR-24.2
     - UC-24 paso 2
     - El sistema crea el job con esas opciones (UC-02).
     - aceptado
     - pendiente
   * - FR-24.3
     - UC-24 paso 3
     - ``run`` envía el job; el worker extrae la información sin descargar el contenido.
     - aceptado
     - pendiente
   * - FR-24.4
     - UC-24 paso 4
     - El worker escribe cada resultado pedido junto al nombre del contenido, con la reclamación de ese nombre (BR-31).
     - aceptado
     - pendiente
   * - FR-25.2
     - UC-25 paso 2
     - El sistema lee los resultados registrados del job.
     - aceptado
     - pendiente
   * - FR-25.3
     - UC-25 paso 3
     - El sistema comprueba cada ruta en el disco y muestra el tipo, la ruta, el tamaño y su estado (presente, ausente o cambiado de tamaño).
     - aceptado
     - pendiente
   * - FR-26.2
     - UC-26 paso 2
     - El sistema obtiene los resultados registrados del job y lo que se pidió.
     - aceptado
     - pendiente
   * - FR-26.4
     - UC-26 paso 4
     - El sistema informa por resultado: correcto, ausente, ajeno, ilegible o distinto de lo pedido, con el motivo.
     - aceptado
     - pendiente
   * - FR-27.2
     - UC-27 paso 2
     - El sistema muestra cada dependencia con su versión en uso, la cualificada y su origen (incluida, del sistema o configurada).
     - aceptado
     - pendiente
   * - FR-28.2
     - UC-28 paso 2
     - El sistema comprueba si ya avisó de ese mismo suceso en el intervalo de agrupación (BR-39).
     - aceptado
     - pendiente
   * - FR-28.3
     - UC-28 paso 3
     - El sistema emite un aviso con el suceso, su alcance (job, sitio, unidad o cola) y, si hace falta, la acción esperada.
     - aceptado
     - pendiente
   * - FR-29.2
     - UC-29 paso 2
     - El sistema comprueba el estado de cada job: un job terminado no se modifica (A3) y uno activo exige detenerlo antes (A6).
     - aceptado
     - pendiente
   * - FR-29.3
     - UC-29 paso 3
     - El sistema valida el resultado de aplicar los cambios con las mismas reglas que UC-02 y UC-18 (combinaciones incompatibles, perfil de acceso existente).
     - aceptado
     - pendiente
   * - FR-29.4
     - UC-29 paso 4
     - El sistema clasifica cada cambio con la matriz de modificaciones: recalcula la identidad **portable** si cambia la especificación del resultado o la clase de contexto de acceso, recalcula la identidad **local** si cambia la portable o el destino, y comprueba duplicados con la identidad local (BR-32, BR-47).
     - aceptado
     - pendiente
   * - FR-29.5
     - UC-29 paso 5
     - El sistema registra los cambios con un suceso por job, conserva el identificador, el orden y la procedencia, e informa del resultado por job.
     - aceptado
     - pendiente
   * - FR-30.2
     - UC-30 paso 2
     - El sistema comprueba que la URL corresponde a una fuente que yt-dlp puede listar (canal, playlist o feed), sin descargar contenido.
     - aceptado
     - pendiente
   * - FR-30.3
     - UC-30 paso 3
     - El sistema registra la suscripción y, si el User lo pidió, marca como conocido el contenido actual de la fuente sin encolarlo (solo lo nuevo a partir de ahora).
     - aceptado
     - pendiente
   * - FR-30.4
     - UC-30 paso 4
     - El sistema informa de la suscripción creada.
     - aceptado
     - pendiente
   * - FR-31.2
     - UC-31 paso 2
     - El sistema lista cada fuente con yt-dlp sin descargar contenido.
     - aceptado
     - pendiente
   * - FR-31.3
     - UC-31 paso 3
     - El sistema calcula el contenido nuevo: lo que no está en el conjunto conocido y supera los filtros.
     - aceptado
     - pendiente
   * - FR-31.4
     - UC-31 paso 4
     - El sistema presenta el contenido nuevo por suscripción.
     - aceptado
     - pendiente
   * - FR-31.5
     - UC-31 paso 5
     - El User selecciona qué encolar; el sistema crea los jobs como en UC-02, con el perfil y el destino de la suscripción y la procedencia «suscripción».
     - aceptado
     - pendiente
   * - FR-31.6
     - UC-31 paso 6
     - El sistema añade al conjunto conocido lo presentado (encolado o descartado) y registra la consulta.
     - aceptado
     - pendiente
   * - FR-32.2
     - UC-32 paso 2
     - El sistema identifica el canal de la instalación y consulta la versión publicada en él.
     - aceptado
     - pendiente
   * - FR-32.3
     - UC-32 paso 3
     - El sistema informa de la versión instalada, de la publicada y de sus notas.
     - aceptado
     - pendiente
   * - FR-33.2
     - UC-33 paso 2
     - El sistema calcula la especificación de procesamiento y busca un resultado reutilizable que cumpla las condiciones de BR-55.
     - aceptado
     - pendiente
   * - FR-33.3
     - UC-33 paso 3
     - Si no lo hay, el sistema crea un job de transcripción admitido según los recursos de la operación (diseño, §18.4).
     - aceptado
     - pendiente
   * - FR-33.4
     - UC-33 paso 4
     - El sistema prepara la entrada de audio: la extrae del archivo local o del resultado, o la obtiene del contenido remoto sin exigir el video completo.
     - aceptado
     - pendiente
   * - FR-33.5
     - UC-33 paso 5
     - El sistema transcribe por segmentos y conserva cada segmento terminado como evidencia de recuperación.
     - aceptado
     - pendiente
   * - FR-33.6
     - UC-33 paso 6
     - El sistema publica la transcripción (texto, segmentos, marcas de tiempo e idioma) como resultado del job, con su procedencia.
     - aceptado
     - pendiente
   * - FR-34.2
     - UC-34 paso 2
     - El sistema busca un resultado reutilizable según BR-55.
     - aceptado
     - pendiente
   * - FR-34.3
     - UC-34 paso 3
     - Si no lo hay, el sistema crea un job de traducción.
     - aceptado
     - pendiente
   * - FR-34.4
     - UC-34 paso 4
     - El sistema traduce por segmentos, conservando sus marcas de tiempo cuando existen.
     - aceptado
     - pendiente
   * - FR-34.5
     - UC-34 paso 5
     - El sistema publica la traducción como resultado del job, con su procedencia.
     - aceptado
     - pendiente
   * - FR-35.2
     - UC-35 paso 2
     - El sistema obtiene la transcripción de la entrada.
     - aceptado
     - pendiente
   * - FR-35.3
     - UC-35 paso 3
     - El sistema busca un resultado reutilizable según BR-55.
     - aceptado
     - pendiente
   * - FR-35.4
     - UC-35 paso 4
     - Si no lo hay, el sistema crea un job y genera el resumen.
     - aceptado
     - pendiente
   * - FR-35.5
     - UC-35 paso 5
     - El sistema publica el resumen como resultado del job, con su procedencia y las referencias a segmentos cuando existen.
     - aceptado
     - pendiente
   * - FR-36.2
     - UC-36 paso 2
     - El sistema busca un resultado reutilizable según BR-55.
     - aceptado
     - pendiente
   * - FR-36.3
     - UC-36 paso 3
     - El sistema segmenta el texto en líneas con límites de longitud y duración.
     - aceptado
     - pendiente
   * - FR-36.4
     - UC-36 paso 4
     - El sistema escribe el archivo con escritura atómica y lo registra como output reclamado (ADR-0033).
     - aceptado
     - pendiente
   * - FR-36.5
     - UC-36 paso 5
     - El sistema informa de la ruta del archivo.
     - aceptado
     - pendiente
   * - FR-37.2
     - UC-37 paso 2
     - El sistema busca un resultado reutilizable según BR-55.
     - aceptado
     - pendiente
   * - FR-37.3
     - UC-37 paso 3
     - El sistema crea un job y divide el texto en fragmentos.
     - aceptado
     - pendiente
   * - FR-37.4
     - UC-37 paso 4
     - El sistema sintetiza cada fragmento y conserva cada uno terminado como evidencia de recuperación.
     - aceptado
     - pendiente
   * - FR-37.5
     - UC-37 paso 5
     - El sistema compone el audio, lo escribe con escritura atómica y lo registra como output.
     - aceptado
     - pendiente
   * - FR-38.2
     - UC-38 paso 2
     - El sistema determina qué operaciones hacen falta y busca resultados reutilizables según BR-55.
     - aceptado
     - pendiente
   * - FR-38.3
     - UC-38 paso 3
     - El sistema obtiene el texto de destino: reutiliza la traducción, traduce una transcripción o subtítulos existentes, o transcribe y traduce.
     - aceptado
     - pendiente
   * - FR-38.4
     - UC-38 paso 4
     - El sistema genera la voz de cada segmento (UC-37), o usa la voz o las pistas aportadas.
     - aceptado
     - pendiente
   * - FR-38.5
     - UC-38 paso 5
     - El sistema sincroniza, mezcla la voz con el fondo si se pidió y compone el medio doblado.
     - aceptado
     - pendiente
   * - FR-38.6
     - UC-38 paso 6
     - El sistema publica el medio doblado como output nuevo, con reclamación, y conserva el original.
     - aceptado
     - pendiente
   * - FR-39.2
     - UC-39 paso 2
     - El sistema muestra, para cada modelo conocido o instalado, sus operaciones, formato, tamaño, requisitos, compatibilidad con el equipo, licencia y estado.
     - aceptado
     - pendiente
   * - FR-39.4
     - UC-39 paso 4
     - El sistema comprueba el espacio y descarga con reanudación.
     - aceptado
     - pendiente
   * - FR-39.5
     - UC-39 paso 5
     - El sistema verifica la integridad y publica el modelo con escritura atómica.
     - aceptado
     - pendiente
   * - FR-39.6
     - UC-39 paso 6
     - El sistema registra el modelo con su procedencia y su licencia.
     - aceptado
     - pendiente
   * - FR-40.3
     - UC-40 paso 3
     - El sistema guarda las referencias en orden.
     - aceptado
     - pendiente
   * - FR-41.2
     - UC-41 paso 2
     - El sistema muestra el estado del periodo inicial y la modalidad vigente.
     - candidato
     - pendiente
   * - FR-41.5
     - UC-41 paso 5
     - El sistema registra el resultado de la adquisición y la interfaz deja de mostrar publicidad; los jobs, outputs y datos no cambian.
     - candidato
     - pendiente
   * - FR-42.3
     - UC-42 paso 3
     - El sistema guarda el proyecto.
     - candidato
     - pendiente
   * - FR-43.2
     - UC-43 paso 2
     - El sistema genera una muestra con la voz.
     - candidato
     - pendiente

.. functional-requirements:end

.. _requirements-functional-requirements-4-cualificacion-preliminar-110:

4. Cualificación preliminar (1.1.0)
-----------------------------------

Instrucción ehangor 1.1.0, §42 a §44, 2026-11-27. Esta sección no cambia ningún FR ni su estado: cualifica el procedimiento y registra sus límites. No se inicia la reconciliación masiva.

.. _requirements-functional-requirements-41-como-se-obtuvieron-42:

4.1 Cómo se obtuvieron (§42)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Situación
   * - Generador
     - ``functional_requirements()`` de ``tools/requirements/check_requirements_model.py``
   * - Parser
     - La sección «Flujo básico» de cada especificación (``section()``), pasos con la forma ``N. texto`` (expresión ``STEP``)
   * - Regla de derivación
     - Un paso deriva un FR si su sujeto es «El sistema» o «el worker» (expresión ``SYSTEM_STEP``, que también acepta el sujeto tras una coma o un punto y coma)
   * - Población
     - 41 especificaciones, 213 pasos de flujo básico
   * - Resultado
     - 133 FR de 41 casos de uso
   * - Exclusiones
     - 80 pasos no derivan FR: los de un actor (User, Media site, uv…) y los del sistema con otro sujeto o con construcción impersonal. **El reparto entre los dos grupos no se ha medido** (``NOT_AVAILABLE``); medido en la 1.2.0 en el §5.6. Tampoco derivan FR los 310 flujos alternativos ni los 86 de excepción
   * - Referencias
     - Se quitan los enlaces del texto del paso
   * - Agrupación
     - Por caso de uso y número de paso (``FR-NN.S``)
   * - Pruebas
     - ``test_fr_are_derived_only_from_steps_of_the_system``, ``test_a_cited_fr_must_exist``, ``test_an_outdated_fr_catalog_fails_until_it_is_regenerated``, ``test_a_fr_catalog_without_markers_fails``

**Generación documental frente a derivación semántica.** El catálogo es una **generación documental**: copia el texto de los pasos que cumplen una regla léxica. Una **derivación semántica** (FND_06) haría explícitas las capacidades que el paso contiene, una por FR. Que un FR se haya generado desde un paso no lo cualifica: lo hace cumplir los criterios del §4.3.

.. _requirements-functional-requirements-42-procedimiento-de-cobertura-semantica-43:

4.2 Procedimiento de cobertura semántica (§43)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Para cada caso de uso, en este orden:

1. **Flujo básico:** cada paso del sistema se descompone en las capacidades que contiene; cada capacidad es un FR candidato.
2. **Flujos alternativos y de excepción:** cada flujo se lee para decidir si añade una capacidad nueva (un FR), si solo restringe una existente (una condición del FR) o si no añade nada.
3. **Reglas de negocio:** cada BR que el UC cita se clasifica según actúe como restricción (condición de un FR), cálculo (FR propio, si no existe ya), desencadenador (origen de un flujo) o hecho (vocabulario).
4. **Necesidades y BReq:** se comprueba que cada BReq que justifica el UC tenga al menos un FR que contribuya a satisfacerlo.
5. **Estados:** cada transición del modelo de estados que el UC provoca tiene un FR que la realiza.
6. **Restricciones y SUP:** se registran como condiciones de calidad del FR (``CONSTRAINS``), no como FR.
7. **Capacidades e interacciones:** se comprueba la correspondencia con la capacidad y la secuencia del UC.
8. **Condiciones transversales:** idioma de la salida, códigos de salida o privacidad se tratan como SUP, no se repiten en cada FR.

No hay relación fija entre pasos y FR: una obligación puede aparecer en varias fuentes, una fuente puede contener varias obligaciones y otra puede no originar ninguna.

.. _requirements-functional-requirements-43-criterios-de-cualificacion-de-un-fr-44:

4.3 Criterios de cualificación de un FR (§44)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Criterio
     - Pregunta
     - Cómo se comprueba
   * - Atomicidad
     - ¿Expresa una sola capacidad?
     - Revisión: una sola acción verificable del sistema
   * - Claridad
     - ¿Tiene una sola interpretación?
     - Revisión: sin términos vagos («razonable», «si hace falta»)
   * - Necesidad
     - ¿Desaparecería un comportamiento necesario si se quitara?
     - Trazabilidad a su paso y a su BReq
   * - Corrección
     - ¿Dice lo que el UC aprobado dice?
     - Comparación con la especificación
   * - Ausencia de ambigüedad
     - ¿Sus condiciones están definidas?
     - Revisión de parámetros y umbrales
   * - Consistencia
     - ¿Contradice otro FR, una BR o un SUP?
     - Revisión cruzada
   * - Verificabilidad
     - ¿Se puede escribir una prueba que falle sin él?
     - Criterio de aceptación del UC o prueba existente
   * - Trazabilidad
     - ¿Nombra su origen?
     - ``DERIVES_FROM`` (automático)
   * - Ausencia de duplicación
     - ¿Lo dice ya otro FR?
     - Revisión del catálogo del UC y de los UC relacionados
   * - Necesidad frente a solución
     - ¿Dice qué, no cómo?
     - Revisión: sin componentes, rutas ni bibliotecas no exigidas por una decisión aprobada
   * - Funcionalidad frente a calidad
     - ¿Mezcla una capacidad con una condición de calidad?
     - La condición pasa a un SUP o a la condición del FR
   * - Independencia de decisiones no aprobadas
     - ¿Depende de una decisión técnica pendiente?
     - Revisión contra el registro de decisiones y los ADR

No se fija una cantidad objetivo de FR.

Estos criterios son la aplicación a los FR de los criterios generales de calidad de los requisitos del :ref:`modelo de productos de trabajo, §22 <knowledge-base-methodology-work-product-model-22-criterios-de-calidad-de-los-requisitos>` (1.2.0), que añade dos: **factibilidad** (incluye aquí la «independencia de decisiones no aprobadas») e **identidad persistente** (§6). «Claridad» y «ausencia de ambigüedad» son allí un solo criterio.

4.4 Aplicación a una muestra representativa
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Muestra de 12 FR de 6 casos de uso, con FR implementados y pendientes. **No se modifica ninguno**: el resultado alimenta la atomización pendiente (PR-05).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - FR
     - Resultado
     - Criterios incumplidos
   * - FR-01.6
     - Localiza ffmpeg «siguiendo el orden de ADR-0006» y nombra la ruta ``third_party/ffmpeg/<build>/``
     - Necesidad frente a solución (la ruta es de diseño; la decisión está aprobada, así que no incumple la independencia)
   * - FR-01.7
     - Verifica la existencia y la respuesta de dos programas y calcula un hash con caché
     - Atomicidad (tres capacidades); necesidad frente a solución (caché)
   * - FR-01.8
     - Verifica deno, abre la base de datos y aplica migraciones
     - Atomicidad (tres capacidades)
   * - FR-01.9
     - Muestra versiones y resultados, «en inglés», y termina con código 0
     - Atomicidad; funcionalidad frente a calidad (el idioma es transversal)
   * - FR-03.4
     - Toma un job pendiente, lo envía y cambia su estado
     - Atomicidad (selección y transición); cumple los demás
   * - FR-03.5
     - El worker extrae, publica un evento y el job cambia de tipo y de estado
     - Atomicidad; interacción con el Media site dentro del FR
   * - FR-03.9
     - Publica el progreso «como máximo cada ``progress_interval_seconds``» y lo muestra «en inglés»
     - Funcionalidad frente a calidad (frecuencia e idioma)
   * - FR-03.12
     - Detiene el pool y termina con código 0
     - Atomicidad (dos obligaciones)
   * - FR-19.2
     - Valida el archivo de cookies: formato, «tamaño razonable» y sitio
     - Claridad y ausencia de ambigüedad («tamaño razonable»); atomicidad
   * - FR-19.5
     - Borra la copia temporal al terminar el job
     - Cumple
   * - FR-25.2
     - Lee los resultados registrados del job
     - Cumple
   * - FR-28.3
     - Emite un aviso con su alcance y, «si hace falta», la acción esperada
     - Claridad («si hace falta» no está definido)

**Resultado de la muestra:** 2 de 12 cumplen todos los criterios. Los incumplimientos más frecuentes son la atomicidad (7) y la mezcla de funcionalidad y calidad (2). Ningún FR de la muestra depende de una decisión técnica no aprobada.

4.5 Limitaciones de los FR actuales
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Son de paso, no atómicos (ya declarado en el §2); la muestra lo confirma en 7 de 12.
2. Incluyen condiciones de calidad (idioma, frecuencia) que corresponden a SUP.
3. Contienen términos vagos en pasos pendientes de implementación.
4. Sus identificadores cambian si se inserta un paso.
5. La regla léxica del sujeto deja fuera pasos del sistema con otro sujeto, en una cantidad no medida.
6. No cubren los flujos alternativos ni los de excepción, que son la mayor parte del comportamiento (396 de 437 flujos).

Estas limitaciones se registran en el hallazgo H-20 del :ref:`registro <requirements-traceability-6-solicitudes-de-cambio-y-hallazgos>` y se tratan en la fase 1.5.0 del :ref:`plan de continuidad <project-management-continuity-plan-6-secuencia-de-continuidad-110>`.

.. _requirements-functional-requirements-5-procedimiento-de-derivacion-cualificado-111:

5. Procedimiento de derivación cualificado (1.1.1)
--------------------------------------------------

Instrucción ehangor 1.1.1, §68 a §71, 2026-11-27. **Ningún FR cambia** y no se inicia la reconciliación masiva de los 133.

.. _requirements-functional-requirements-51-que-hace-hoy-el-generador-y-que-no-68:

5.1 Qué hace hoy el generador y qué no (§68)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Operación
     - Definición en ehangor
     - ¿La hace el generador del §3?
   * - Extracción
     - Tomar un fragmento tal como está en la fuente
     - **Sí**: el texto del paso, sin enlaces
   * - Generación
     - Producir un documento o una vista a partir de fuentes con una regla mecánica
     - **Sí**: la tabla entre marcas, con la regla léxica del sujeto
   * - Transformación
     - Convertir algo en otra cosa de distinta naturaleza
     - No, y no debe (:ref:`jerarquía, §5 <knowledge-base-foundations-requirements-hierarchy-5-derivar-no-transformar>`)
   * - Derivación
     - Hacer explícitas, una a una, las obligaciones que una o varias fuentes contienen
     - **No**: un paso con tres capacidades da un solo FR
   * - Refinamiento
     - Detallar un requisito en otros del mismo tipo y nivel, más precisos (relación ``refines``, aún sin uso)
     - No
   * - Realización
     - Hacer posible la obligación en el diseño o el código (``REALIZES``)
     - No; el estado de implementación se copia del UC
   * - Verificación
     - Comprobar que la obligación se cumple (``VERIFIES``)
     - No; el generador verifica la **coincidencia** del catálogo con las especificaciones, que es consistencia estructural

Conclusión: el §3 es una **extracción generada** a nivel de paso. Sus FR son conocimiento existente pendiente de reconciliación, con estado de requisito heredado del UC.

.. _requirements-functional-requirements-52-poblaciones-de-analisis-69:

5.2 Poblaciones de análisis (§69)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Recuentos del 2026-11-27 sobre las especificaciones y catálogos (``check_requirements_model.py`` y búsqueda en los documentos).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Población
     - Valor
     - Observación
   * - Casos de uso
     - 43 identificadores: 38 aceptados, 3 candidatos, 2 retirados; 41 especificaciones
     - Los retirados no tienen especificación
   * - Flujos básicos
     - 41
     - Uno por especificación
   * - Flujos alternativos
     - 310
     - Con estado propio
   * - Flujos de excepción
     - 86
     - Con estado propio
   * - Pasos de flujo básico
     - 213
     - **No es la cantidad objetivo de FR**
   * - Reglas de negocio
     - 55 vigentes (30 restricciones, 9 inferencias, 8 desencadenadores, 6 hechos, 2 cálculos; 15 compuestas) y 2 versiones retiradas
     - :doc:`Clasificación </requirements/requirements-classification>`
   * - Restricciones
     - 13 SUP de restricción (``SUP-C``), 30 BR de restricción, 38 ADR
     - Una restricción limita alternativas; no es una obligación funcional
   * - Requisitos existentes
     - 5 objetivos, 7 BReq, 76 SUP, 133 FR preliminares
     - —
   * - Estados
     - 5 modelos de estado (2 modelados, 3 brechas G-01 a G-03); 7 estados del job
     - :ref:`Comportamiento, §1 <analysis-behavior-models-1-modelos-de-estados>`
   * - Interacciones
     - 6 secuencias modeladas; brecha G-04
     - :ref:`Comportamiento, §2 <analysis-behavior-models-2-modelos-de-interaccion>`
   * - Criterios de aceptación
     - 137
     - Dentro de cada especificación

.. _requirements-functional-requirements-53-procedimiento-70:

5.3 Procedimiento (§70)
~~~~~~~~~~~~~~~~~~~~~~~

Amplía el procedimiento del §4.2 a catorce pasos con su salida. Se aplica por caso de uso; **una fuente puede justificar varios FR, un FR puede tener varias fuentes y una fuente puede no justificar ninguno**.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Paso
     - Qué se hace
     - Salida
     - Criterio de que se hizo bien
   * - \1. Comprender la fuente
     - Leer el paso o flujo con su UC, sus BR, SUP y decisiones citadas
     - Fuente con su contexto
     - Se nombran los artefactos leídos
   * - \2. Identificar la obligación
     - ¿Qué debe hacer el sistema que, si no lo hiciera, rompería el objetivo del actor?
     - Obligación candidata
     - Es del sistema, no de un actor
   * - \3. Separar necesidad y solución
     - Quitar componentes, rutas, bibliotecas y algoritmos no exigidos por una decisión aprobada
     - Obligación sin solución
     - Criterio «necesidad frente a solución» del §4.3
   * - \4. Obligaciones compuestas
     - Dividir por verbo verificable
     - Una obligación por candidato
     - Atomicidad
   * - \5. Duplicaciones
     - Buscar la misma obligación en otros pasos, flujos, BR y SUP
     - Candidato único con todas sus fuentes
     - Ningún candidato repetido
   * - \6. Condiciones
     - Separar el «cuándo» (estado previo, disparador)
     - Condición del FR
     - La condición es comprobable
   * - \7. Excepciones
     - Leer los flujos de excepción y alternativos que tocan el paso
     - Nuevo FR, condición de uno existente o nada
     - Cada flujo tiene una disposición
   * - \8. Restricciones
     - BR de restricción, SUP-C y ADR que limitan la obligación
     - Relaciones ``CONSTRAINS``
     - La restricción no se copia en el texto del FR
   * - \9. Funcionalidad frente a calidad
     - Frecuencias, idioma, rendimiento, privacidad
     - Condición de calidad → SUP existente o nuevo hallazgo
     - El FR no contiene condiciones de calidad
   * - \10. Relaciones
     - ``DERIVES_FROM`` cada fuente; ``CONSTRAINS`` recibidas; BReq que contribuye a satisfacer
     - Relaciones declaradas
     - Ninguna relación artificial
   * - \11. Formular
     - «El sistema [verbo] [objeto] [condición]», con el vocabulario canónico
     - Texto del FR
     - Una sola interpretación
   * - \12. Criterio de verificación
     - Criterio de aceptación del UC o prueba que falle sin el FR
     - ``VERIFIES``
     - Discriminante
   * - \13. Procedencia
     - Fuentes, instrucción y fecha; identificador histórico (``FR-NN.S``) si lo había
     - Trazabilidad ascendente
     - Correspondencia con los identificadores anteriores
   * - \14. Estado
     - Estado de requisito (hereda la aprobación del UC; un FR nuevo **sin** fuente aprobada queda propuesto) y estado de implementación
     - Estados declarados
     - La derivación no aprueba nada

.. _requirements-functional-requirements-54-casos-de-cualificacion-71:

5.4 Casos de cualificación (§71)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Diez casos reales que deben dar resultados distintos si el procedimiento discrimina bien. **Ninguno se aplica todavía al catálogo**.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Caso
     - Fuente real
     - Resultado esperado del procedimiento
     - Contraejemplo (resultado incorrecto)
   * - \1. Obligación funcional simple
     - FR-25.2 (UC-25 paso 2): leer los resultados registrados del job
     - Un FR igual al actual
     - Dividirlo en «abrir» y «leer» sin que sean verificables por separado
   * - \2. Obligación compuesta
     - FR-01.8 (UC-01 paso 8): verificar deno, abrir la base de datos, aplicar migraciones
     - Tres FR, cada uno con ``DERIVES_FROM`` al mismo paso (pasos 4 y 13 del procedimiento)
     - Conservar un FR con tres verbos porque el paso es uno
   * - \3. Obligación transversal
     - «En inglés» en FR-01.9 y FR-03.9; SUP-F01 ya lo exige para toda la salida
     - Ningún FR nuevo: el idioma es una condición transversal ya cubierta por SUP-F01 (pasos 5 y 9 del procedimiento)
     - Un FR «mostrar en inglés» por cada paso que muestra algo
   * - \4. BR que influye sobre varios UC
     - BR-41 (plazos de espera de un sitio), usada en UC-03, UC-11 A1 y UC-19 A6
     - Una obligación con varias fuentes, o una condición ``CONSTRAINS`` sobre los FR de envío de jobs; nunca tres FR con el mismo texto
     - Un FR por UC que repite la regla
   * - \5. Flujo alternativo
     - UC-03 A1: contenido duplicado → ``SKIPPED`` (con BR-13)
     - Una obligación nueva que hoy no tiene FR (porque el generador no lee flujos alternativos), con dos fuentes: A1 y BR-13
     - Ignorarla porque no está en el flujo básico
   * - \6. Flujo de excepción
     - UC-03 E1: transmisión en directo o programada, ``[estado: ausente]``, con BR-24 (desencadenador)
     - Un FR propuesto con estado de implementación ausente; BR-24 como fuente
     - Darlo por implementado por heredar el estado del flujo básico
   * - \7. Restricción externa
     - SUP-C13: condiciones técnicas vigentes de Google Play si se usa ese canal
     - Ningún FR: es una restricción ``CONSTRAINS`` con fuente y fecha, cuyo valor cambia (:ref:`investigación externa, §6 <knowledge-base-methodology-external-research-6-restricciones-externas-cambiantes>`)
     - Un FR con el nivel de API copiado de la documentación de una fecha
   * - \8. Necesidad mezclada con solución
     - FR-01.6 (orden de ADR-0006 y ruta ``third_party/ffmpeg/<build>/``); FR-01.7 (caché del hash)
     - FR sin la ruta ni la caché; la ruta queda en la realización (ADR-0006, aprobada)
     - Conservar la ruta porque la decisión está aprobada: aprobada la decisión, sigue siendo solución
   * - \9. Condición de calidad
     - FR-03.9: progreso «como máximo cada ``progress_interval_seconds``»
     - FR «publicar el progreso» y la frecuencia como condición de calidad (SUP o condición del FR)
     - Un FR cuyo criterio es la frecuencia
   * - \10. Obligación duplicada entre fuentes
     - «Termina con código 0» en FR-01.9 y FR-03.12; SUP-F02 fija los códigos de salida
     - Ningún FR para el código: lo fija SUP-F02; los FR conservan solo su capacidad
     - Tres autoridades del mismo código de salida

**Comprobación de discriminación:** los diez casos dan cinco resultados distintos (FR igual, división, ningún FR por transversal o restricción, FR nuevo con varias fuentes, condición de calidad). Un procedimiento que diera el mismo resultado para el 3, el 7 y el 10 que para el 1 no discriminaría.

.. _requirements-functional-requirements-55-dimensiones-del-procedimiento:

5.5 Dimensiones del procedimiento
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Instrucción ehangor 1.2.0, §84, 2026-11-27. Las diecisiete dimensiones de la instrucción, con el paso del §5.3 que las cubre. Cuatro no tenían paso propio en el §5.3 (aunque el §4.2 las nombraba) y se añaden como pasos 15 a 18, sin renumerar los catorce anteriores. **La cantidad de pasos narrativos no es la cantidad objetivo de FR.**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dimensión (§84)
     - Paso
     - Situación
   * - Comprensión de la fuente
     - 1
     - Cubierta
   * - Identificación de necesidades
     - 10 (BReq que contribuye a satisfacer)
     - Cubierta; la necesidad sin catálogo se lee en la visión (:ref:`modelo de productos, §12.2 <knowledge-base-methodology-work-product-model-122-necesidad-de-interesado>`)
   * - Identificación de obligaciones
     - 2
     - Cubierta
   * - Separación de responsabilidades
     - 2, 3, 8, 9 y **18**
     - Ampliada: el paso 18 separa lo que es del FR de lo que es de otro tipo
   * - Reglas de negocio
     - 8 y **15**
     - Ampliada: el paso 8 solo trataba las reglas de restricción
   * - Flujos básicos
     - 1 y 2
     - Cubierta
   * - Flujos alternativos
     - 7
     - Cubierta
   * - Flujos de excepción
     - 7
     - Cubierta
   * - Condiciones
     - 6
     - Cubierta
   * - Estados
     - **16**
     - Nueva (era el paso 5 del §4.2)
   * - Restricciones
     - 8
     - Cubierta
   * - Interacciones
     - **17**
     - Nueva (era el paso 7 del §4.2)
   * - Capacidades
     - **17**
     - Nueva (ídem)
   * - Duplicaciones
     - 5
     - Cubierta
   * - Verificabilidad
     - 12
     - Cubierta
   * - Trazabilidad
     - 10 y 13
     - Cubierta
   * - Identidad
     - 13 y **18**
     - Ampliada: el paso 13 conserva el histórico; asignar el nuevo no estaba

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Paso
     - Qué se hace
     - Salida
     - Criterio de que se hizo bien
   * - \15. Reglas por tipo
     - Cada BR que el UC cita se trata según su tipo (:ref:`clasificación <requirements-requirements-classification-2-reglas-de-negocio>`): restricción → ``CONSTRAINS``; inferencia → condición del FR o clasificación; desencadenador → flujo y sus FR; hecho → vocabulario; cálculo → FR propio si ningún FR la aplica, o condición del que la aplica
     - Disposición de cada regla citada
     - Ninguna regla citada sin disposición; ninguna restricción convertida en FR
   * - \16. Estados
     - Cada transición del :ref:`modelo de estados <analysis-behavior-models-1-modelos-de-estados>` que el paso provoca se identifica con su estado de origen y de destino; si el modelo es una brecha (G-01 a G-03), la obligación queda condicionada
     - Transiciones que el FR realiza
     - Una transición por obligación; ninguna transición inexistente en el modelo
   * - \17. Interacciones y capacidades
     - La obligación aparece en la secuencia del flujo (si existe) y pertenece a la capacidad del UC
     - Correspondencia o hallazgo
     - Una obligación fuera de su capacidad o sin participante en la secuencia se registra, no se fuerza
   * - \18. Responsabilidad e identidad
     - Se decide a qué tipo pertenece lo que el paso contiene: FR, SUP, BR, parámetro, garantía del UC, interacción del actor o nada; a cada FR nuevo se le asigna un identificador independiente de la posición (§6.1) y se registra su correspondencia con el histórico
     - Disposición del paso y de cada histórico
     - Cada paso del sistema con disposición; ningún identificador nuevo repetido

.. _requirements-functional-requirements-56-pasos-que-no-derivan-fr:

5.6 Pasos que no derivan FR
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Instrucción ehangor 1.2.0, §84. El §4.1 dejaba sin medir el reparto de los 80 pasos de flujo básico que no derivan FR. Se midió aplicando a cada paso las expresiones ``STEP`` y ``SYSTEM_STEP`` de ``check_requirements_model.py`` y clasificando a mano los que no empiezan por un actor; la lista permite repetir la clasificación:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Grupo
     - Pasos
     - Cuáles
   * - Del actor
     - 53
     - 49 empiezan por «El User»; 3 nombran al User tras una cláusula (UC-18 paso 4, UC-22 paso 4, UC-41 paso 3); 1 de uv (UC-01 paso 3)
   * - Del sistema con otro sujeto o impersonales
     - 21
     - UC-05 pasos 3, 4 y 5; UC-06 paso 6; UC-07 pasos 3 y 4; UC-11 paso 6; UC-14 pasos 3 y 6; UC-17 pasos 1, 3 y 5; UC-21 pasos 3, 4 y 5; UC-24 paso 5; UC-26 pasos 3 y 5; UC-27 paso 3; UC-32 paso 5; UC-41 paso 4
   * - Repetición o reutilización de otro flujo
     - 4
     - UC-04 pasos 5 y 7; UC-06 paso 7; UC-17 paso 4
   * - Suceso que dispara el caso de uso
     - 2
     - UC-11 paso 1; UC-28 paso 1

**Hechos que revela:** la regla léxica deja fuera pasos cuyo sujeto es el sistema tras dos puntos («El job está ``RUNNING``: el sistema lo pasa a…», UC-05 paso 4) o tras «y» («La comprobación pasa y el sistema envía el job», UC-17 paso 3), y pasos de partes del sistema distintas del worker (``run``, «el proceso de ``run``», «el adaptador del canal»). En sentido contrario, admite pasos mixtos de actor y sistema (FR-31.5). Ninguno de los 21 tiene FR hoy.

.. _requirements-functional-requirements-57-casos-de-cualificacion-anadidos:

5.7 Casos de cualificación añadidos
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Instrucción ehangor 1.2.0, §85. **Evaluación de los diez casos del §5.4** contra los contratos individuales del :ref:`modelo de productos de trabajo <knowledge-base-methodology-work-product-model-14-familia-requisitos>`. No se regeneran: se conservan y se anota lo que el contrato precisa.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Caso
     - Consistencia con los contratos
     - Precisión
   * - 1
     - Consistente (contrato de FR, ejemplo del campo 21)
     - —
   * - 2
     - Consistente
     - Los tres FR sustituyen a FR-01.8 con correspondencia 1 : N (campo 18 del contrato de FR)
   * - 3
     - Consistente: SUP-F01 es una función transversal del contrato de SUP
     - —
   * - 4
     - Consistente en el resultado; su título usa «influye»
     - BR-41 es de restricción (prohibición): la relación es ``CONSTRAINS``; ``INFLUENCES`` va de una BR a un BReq (:ref:`relaciones, §5 <knowledge-base-traceability-semantic-relations-5-cualificacion-de-las-relaciones-111>`)
   * - 5
     - Consistente
     - BR-13 es vigente y divergente de D-16, y BR-32 la sustituirá: la obligación tiene hoy a BR-13 como fuente y su disposición depende de la unidad U3
   * - 6
     - Consistente en la fuente
     - BR-24 es compuesta (dos desencadenadores, :ref:`clasificación <requirements-requirements-classification-2-reglas-de-negocio>`): el resultado esperado son **dos** FR propuestos, uno para la transmisión programada (aplazar) y otro para la activa (duración máxima)
   * - 7
     - Consistente con el contrato de restricción; H-16 sigue pendiente
     - —
   * - 8
     - Consistente con el criterio de separación de necesidad y solución y con el contrato de realización
     - —
   * - 9
     - Consistente
     - La frecuencia ya la fija SUP-U02: no hace falta un SUP nuevo; la condición es ``CONSTRAINS`` SUP-U02
   * - 10
     - Consistente con SUP-F02
     - —

**Casos nuevos**, solo para categorías que los diez no cubrían:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Caso
     - Categoría sin cobertura
     - Fuente real
     - Resultado esperado
     - Contraejemplo
   * - 11
     - Regla de cálculo sin paso que la aplique
     - BR-43 (reparto del ancho de banda, D-20), citada en la sección de reglas de UC-03 y sin paso
     - Un FR propuesto con ``DERIVES_FROM`` BR-43 y estado de implementación ausente: repartir es una obligación verificable por separado, no una condición del envío de FR-03.4
     - Darla por aplicada porque el §2 lo afirma: ningún paso la cita
   * - 12
     - Transición de estados
     - FR-06.2: ``RUNNING`` → ``PENDING`` y ``CANCELLATION_REQUESTED`` → ``CANCELLED`` (paso 16)
     - Dos FR, uno por transición del ciclo de vida del job, cada uno verificable contra las transiciones permitidas
     - Un FR «recuperar los jobs» que no nombra las transiciones
   * - 13
     - Paso mixto de actor y sistema
     - FR-31.5: «El User selecciona qué encolar; el sistema crea los jobs como en UC-02…»
     - La selección es interacción del actor (ningún FR); crear los jobs con el perfil, el destino y la procedencia «suscripción» es un FR, con la duplicación frente a la creación de UC-02 resuelta en el paso 5
     - Conservar la selección del User dentro del FR
   * - 14
     - Paso del sistema excluido por la regla léxica
     - UC-05 paso 4: «El job está ``RUNNING``: el sistema lo pasa a ``CANCELLATION_REQUESTED`` y pide la cancelación al worker» (§5.6)
     - Dos obligaciones (transición y petición al worker) aunque el generador no derive nada del paso
     - Ningún FR porque el generador lo excluyó
   * - 15
     - Fuente no aprobada
     - FR-41.2 (UC-41 candidato)
     - FR propuesto, nunca aprobado por derivarse; implementación ausente (paso 14)
     - Tratarlo como aprobado porque figura en la vista
   * - 16
     - Valor dentro del texto
     - FR-04.3: «Por cada lote (por ejemplo, de 50 entradas)…»
     - FR «publicar las entradas por lotes» sin el número: «por ejemplo» lo marca como ilustración y no hay parámetro de tamaño de lote en las reglas; si el tamaño debiera gobernar el comportamiento, sería un parámetro con evidencia (:ref:`modelo de productos, §14.2 <knowledge-base-methodology-work-product-model-142-parametro-de-regla>`)
     - Un FR cuyo criterio de aceptación es «50»
   * - 17
     - Texto truncado por el generador
     - FR-15.4 «El sistema muestra:» y FR-16.3 «El sistema recoge:»: el paso continúa en una lista que la vista no copia
     - El FR se formula con lo que el paso enumera (título, duración, sitio, formatos, formato elegido), una obligación por elemento verificable por separado o una sola si se muestran juntos
     - Aceptar «El sistema muestra:» como obligación

**Comprobación de discriminación:** los siete casos nuevos dan resultados que los diez no daban (FR desde una regla sin paso, división por transición, separación de actor y sistema, FR de un paso excluido, estado propuesto, ilustración frente a parámetro, texto completo frente a truncado).

.. _requirements-functional-requirements-6-identidad-de-los-requisitos-111:

6. Identidad de los requisitos (1.1.1)
--------------------------------------

Instrucción ehangor 1.1.1, §72. **No se renumera nada.**

**Problema demostrado:** ``FR-NN.S`` codifica la posición del paso. Si se inserta un paso, los FR posteriores cambian de identificador (§2 y §4.5), y una atomización (caso 2) no tendría dónde poner tres FR de un mismo paso.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Cambio
     - Efecto sobre ``FR-NN.S``
     - Propuesta
   * - Posición de un paso
     - Cambia
     - La posición es un **atributo** del FR (``DERIVES_FROM`` «UC-NN paso S»), no su identidad
   * - Numeración de un flujo
     - Cambiaría si se derivaran FR de flujos
     - Ídem para ``A<n>`` y ``E<n>``
   * - Organización de un UC
     - Cambia si el paso pasa a otro UC
     - El identificador no contiene el UC; la relación sí
   * - Redacción
     - No cambia
     - —
   * - Ubicación documental
     - No cambia (la ruta no forma parte)
     - —
   * - Formato documental
     - No cambia
     - En RST, una etiqueta por FR con el mismo identificador

**Propuesta normativa:** cada FR cualificado recibe, al crearse, un identificador **asignado** y no calculado, que nunca se reutiliza. La guía de formato de requisitos de COSMIC identifica un proceso funcional por su **evento desencadenante y su usuario funcional**, no por su posición (:ref:`integración de marcos, §15 <knowledge-base-methodology-framework-integration-15-contrato-de-las-practicas-integradas-111-29>`); ehangor toma de ahí el criterio de que la identidad sea independiente del orden de los pasos, no la sintaxis. El formato concreto se decide al empezar la atomización (fase 1.5.0 del :ref:`plan de continuidad <project-management-continuity-plan-6-secuencia-de-continuidad-110>`), con estas condiciones:

1. Cada ``FR-NN.S`` actual se conserva como **identificador histórico** en una columna de correspondencia; ninguno desaparece sin su sucesor o su motivo.
2. Un FR atomizado desde ``FR-NN.S`` registra que lo sustituye (``SUPERSEDES`` o correspondencia 1 : N).
3. El verificador comprueba que cada identificador histórico tenga una disposición y que ningún identificador nuevo se repita.

.. _requirements-functional-requirements-61-criterios-para-el-identificador:

6.1 Criterios para el identificador
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Instrucción ehangor 1.2.0, §86. Criterios que debe cumplir el identificador de un FR cualificado. **No se elige el formato** (lo hace la atomización con la aprobación del Responsable) y no se asigna ninguno ahora.

1. **Asignado, no calculado:** se fija al crear el FR en el catálogo canónico y no se deriva de ninguna propiedad del FR.
2. **Sin componentes que cambien:** no contiene el caso de uso, el paso, el flujo, la ruta del documento ni el formato. La fuente es un atributo (``DERIVES_FROM`` «UC-NN paso S», «UC-NN A<n>», «BR-NN»), y un FR con varias fuentes no tiene una preferente en su identificador.
3. **Único y no reutilizable:** único en todo el catálogo; un identificador retirado no se vuelve a usar (al contrario de la práctica de versiones de las reglas, C7 del :ref:`modelo de productos <knowledge-base-methodology-work-product-model-193-contradicciones-nuevas-y-correcciones-al-resumen-anterior>`).
4. **Estable:** no cambia al reescribir el texto, insertar o reordenar pasos, mover un paso a otro caso de uso, atomizar otro FR ni migrar el documento a RST (donde será la etiqueta).
5. **Distinguible del histórico:** su forma no coincide con la de ``FR-NN.S``, para que el verificador separe lo histórico de lo nuevo sin una tabla de excepciones.
6. **Sin clasificación incrustada:** no codifica la capacidad, la prioridad ni la plataforma, que pueden cambiar.

La guía de COSMIC identifica un proceso funcional por su evento desencadenante y su usuario funcional (:ref:`integración de marcos, §15 <knowledge-base-methodology-framework-integration-15-contrato-de-las-practicas-integradas-111-29>`); de ahí se toma el criterio 2 (independencia del orden de los pasos), no una sintaxis.

**Correspondencia histórica.** Cada uno de los 133 ``FR-NN.S`` recibe una disposición, con el commit de la vista de la que sale: **conservado** (1 : 1), **dividido** (1 : N), **fusionado** (N : 1), **trasladado** (su contenido lo fija otra autoridad: SUP, BR, parámetro o garantía del UC, nombrada), **sin obligación** (caso FR-15.5) o **retirado** (con motivo). Mientras la atomización no llegue a un caso de uso, sus FR quedan «pendientes de reconciliación», que no es una disposición final.

.. _requirements-functional-requirements-62-decision-pendiente-formato-del-identificador-canonico:

6.2 Decisión pendiente: formato del identificador canónico
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**1.3.0, §52:** la dirección queda confirmada: identificadores persistentes independientes de la posición, como ``FR-0001``, sin semántica de UC, prioridad, nivel, posición, iteración ni orden (:ref:`estándar de requisitos, RQ12 <standards-requirements-and-modeling-51-identificadores-de-fr-52>`). No se renumeran los 133 FR; asignar el primero corresponde a la reconciliación semántica.

Instrucción ehangor 1.2.1, §97, 2026-11-28. Decisión reservada al Responsable; **no se toma aquí, no se asigna ningún identificador y no se renumera ningún FR**.

- **Identidad:** formato del identificador canónico de los FR (contrato del FR, campos 5 y 8, :ref:`modelo de productos, §14.5 <knowledge-base-methodology-work-product-model-145-requisito-funcional>`; :ref:`§27.1 del modelo <knowledge-base-methodology-work-product-model-271-formato-del-identificador-canonico-de-los-fr>`).
- **Pregunta:** ¿qué forma tendrá el identificador asignado de un FR cualificado, que sustituya como identidad a ``FR-NN.S`` y conserve este como histórico?
- **Contexto:** ``FR-NN.S`` es posicional (§6): cambia al insertar un paso y no admite varios FR de un paso. El §6.1 fija seis criterios. El verificador reconoce hoy los FR con la expresión ``\bFR-(\d{2}\.\d+)\b`` (clave ``FR`` del diccionario ``REFERENCES`` de ``tools/requirements/check_requirements_model.py``): un identificador de otra forma no se comprobaría como cita.
- **Alternativas** (contrastadas con los criterios del §6.1):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Alternativa
     - Ejemplo
     - Criterios que cumple
     - Criterios que incumple
     - Observación
   * - \(a) Secuencial global con el mismo prefijo y cuatro cifras
     - ``FR-0001``
     - 1, 2, 3, 4, 5 (sin punto ni dos cifras: la expresión vigente no lo confunde), 6
     - —
     - Legible y citable; cuatro cifras bastan para un orden de magnitud por encima de los 213 pasos y 396 flujos actuales (§5.2)
   * - \(b) Secuencial con otro prefijo
     - ``FN-001``, ``REQ-F-001``
     - 1 a 6
     - —
     - Separa el histórico por prefijo, pero introduce un segundo nombre para el mismo tipo en el vocabulario
   * - \(c) Identificador opaco
     - UUID, *hash*
     - 1 a 6
     - —
     - Inútil para la cita humana en especificaciones y pruebas
   * - \(d) Sufijo sobre el histórico
     - ``FR-01.8a``
     - 3
     - 1, 2, 4, 5
     - Sigue siendo posicional: es el problema que se quiere resolver
   * - \(e) Por proceso funcional (COSMIC: evento y usuario)
     - ``FR-ENQUEUE-USER-1``
     - 1, 3
     - 2 (contiene clasificación), 4, 6
     - COSMIC da el criterio de independencia del orden, no una sintaxis (§6.1)

- **Recomendación:** (a), ``FR-`` más cuatro cifras asignadas por orden de creación en el catálogo canónico, sin significado y nunca reutilizadas.
- **Justificación:** es la única alternativa que cumple los seis criterios sin introducir un segundo prefijo ni perder legibilidad; la forma (cuatro cifras sin punto) es disjunta de ``FR-NN.S`` por construcción, así que el verificador separa histórico y nuevo con dos expresiones y sin tabla de excepciones.
- **Impacto:** el verificador necesita una segunda expresión para los identificadores nuevos y la comprobación de disposición del histórico (fase 3 del §7.1); la plantilla de FR fija la forma en su campo «Identificador»; los 133 ``FR-NN.S`` no cambian (se conservan como históricos con disposición, §6.1); las especificaciones de UC no cambian.
- **Dependencias:** la autorización de la atomización (fase 1.5.0 del plan de continuidad) para crear el catálogo; la decisión de formato puede tomarse antes y no depende de otra.
- **Evidencia:** §6 y §6.1; expresión del verificador citada; :ref:`plantilla de FR, §5 <standards-templates-functional-requirement-5-verificacion>` (verificación con identificadores incorrectos).
- **Actividades bloqueadas:** asignar identificadores a FR cualificados; crear el catálogo canónico (fase 2 del §7.1); verificar la plantilla con productos reales.
- **Actividades no bloqueadas:** cualificar lectores de la vista actual; preservar los identificadores históricos; preparar fixtures y pruebas de estabilidad con identificadores sintéticos de las dos formas; detectar duplicaciones entre FR; la reconciliación estructural (§97 de la instrucción).

.. _requirements-functional-requirements-7-autoridad-del-catalogo-111:

7. Autoridad del catálogo (1.1.1)
---------------------------------

Instrucción ehangor 1.1.1, §73.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Qué es
     - Ejemplo en ehangor
     - Autoridad semántica
   * - Catálogo canónico
     - Lugar donde se crea y cambia un artefacto con identificador
     - Reglas de negocio; especificaciones de UC; especificación suplementaria
     - Sí
   * - Vista generada
     - Tabla calculada desde catálogos canónicos
     - **El §3 de este documento**; matriz de completitud; realización
     - No: si difiere, gana la fuente
   * - Índice
     - Lista navegable de documentos
     - ``index.md`` de cada área
     - No
   * - Matriz
     - Relaciones entre artefactos
     - Matriz de trazabilidad; :doc:`matriz de aplicabilidad </knowledge-base/research/applicability-matrix>`
     - Solo de las relaciones que declara
   * - Informe
     - Registro de una ejecución
     - ``succession/final-report.md`` (ejecución de la 1.0.0); desde la 1.2.1, las ejecuciones se identifican en el registro de ejecuciones (``project-management/execution-register.md``) y no con informes por instrucción
     - No (histórico)
   * - Resultado de un verificador
     - Salida de una comprobación
     - «requirements model: 0 problems»
     - Ninguna: prueba consistencia estructural

**Hecho que esto revela:** hoy los FR no tienen catálogo canónico propio. Su autoridad es el paso del UC, y el §3 es una vista generada que se llama catálogo. **Cuando la atomización empiece**, el catálogo de FR pasará a ser canónico (escrito y aprobado como cualquier otro) y el generador dejará de producirlo: pasará a comprobar que cada FR tenga su fuente y que cada paso del sistema tenga una disposición. Un verificador comprueba consistencia; **no aprueba el significado** de una obligación, que aprueba el Responsable.

.. _requirements-functional-requirements-71-evolucion-hacia-una-autoridad-propia:

7.1 Evolución hacia una autoridad propia
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Instrucción ehangor 1.2.0, §86. Secuencia propuesta; **ninguna fase está autorizada** y ningún ejercicio metodológico aprueba requisitos: un FR con fuente aprobada hereda su aprobación y uno sin ella queda propuesto.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Fase
     - Qué cambia
     - Autoridad de los FR
     - Lo que comprueba el verificador
     - Condición para pasar a la siguiente
   * - \0. Hoy
     - Nada
     - El paso del UC; el §3 es una vista generada
     - Que la vista coincide con las especificaciones
     - Autorización de la atomización (fase 1.5.0 del :ref:`plan de continuidad <project-management-continuity-plan-6-secuencia-de-continuidad-110>`)
   * - \1. Congelar el histórico
     - La vista del §3 se conserva como registro histórico con su commit; la correspondencia del §6.1 parte de ahí
     - Igual que la fase 0
     - Igual, más la existencia del registro
     - Formato de identificador aprobado (§6.1)
   * - \2. Catálogo canónico por casos de uso
     - Se crea el catálogo canónico (con la :doc:`plantilla de requisito funcional </standards/templates/functional-requirement>`) y se reconcilia caso de uso a caso de uso, con el procedimiento del §5
     - Canónica para los UC reconciliados; la vista, para los demás
     - Identificadores nuevos únicos; cada histórico con disposición o «pendiente de reconciliación»; fuentes existentes
     - Todos los UC reconciliados
   * - \3. Verificador de disposición
     - El generador deja de producir FR y pasa a comprobar que cada paso del sistema y cada flujo tienen disposición (FR, SUP, BR, parámetro, garantía, interacción o nada) y que cada FR tiene fuente
     - El catálogo canónico
     - Disposición completa, con pruebas negativas para cada regla
     - Revisión del Responsable
   * - \4. Retirada de la vista
     - El §3 se sustituye por una nota con el commit del registro histórico
     - El catálogo canónico
     - Ninguna vista generada de FR
     - —

En ninguna fase se renumeran ni se borran los ``FR-NN.S`` existentes, y el verificador comprueba consistencia, no el significado de una obligación, que aprueba el Responsable.
