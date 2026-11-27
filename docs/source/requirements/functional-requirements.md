# Requisitos funcionales

- **Responsabilidad:** catálogo de los requisitos funcionales (FR) derivados de los casos de uso.
- **Estado:** primera derivación, instrucción ehangor 1.0.0 (2026-11-27); cualificación preliminar del procedimiento en la 1.1.0 (§4). Los FR heredan el estado de su caso de uso (aceptado o candidato); derivarlos no aprueba nada nuevo.
- **Fundamento:** [jerarquía de requisitos, §5](../knowledge-base/foundations/requirements-hierarchy.md#5-derivar-no-transformar).

## 1. Cómo se derivan

1. **Origen:** cada paso del **flujo básico** de una especificación de caso de uso cuyo sujeto es el sistema o uno de sus workers («El sistema…», «Durante la descarga, el worker…»). Los pasos de un actor (User, Media site, uv) no derivan FR: son interacciones, no capacidades del sistema.
2. **Identificador:** `FR-NN.S`, donde `NN` es el caso de uso y `S` el número del paso. Un FR nombra así su origen sin una tabla de correspondencias.
3. **Texto:** el del paso, sin enlaces. El catálogo **se genera** con `uv run python scripts/check_requirements_model.py --write` y la verificación `requirements` falla si no coincide con las especificaciones: no hay copias divergentes.
4. **Estado de implementación:** el del flujo básico del caso de uso (implementado o pendiente), según su campo «Estado».

## 2. Alcance de esta derivación y trabajo pendiente

- **Nivel de paso, no atómico.** Un paso puede contener varias capacidades («El sistema valida…, y guarda…»). La atomización (FND_07: un FR, una capacidad) requiere análisis por paso y queda pendiente: dividir ahora, sin ese análisis, produciría FR artificiales.
- **Flujos alternativos y de excepción.** Sus 310 flujos alternativos y 86 de excepción ya tienen identificador (`UC-NN A<n>`, `UC-NN E<n>`) y estado propios y son la autoridad de esos comportamientos; no se derivan FR de ellos en esta línea base.
- **Pasos con otro sujeto.** Algunos pasos describen al sistema con otro sujeto (`run`, el proceso, un adaptador) o con una construcción impersonal. No se derivan automáticamente; la revisión de esos pasos es parte de la atomización pendiente.
- **Estabilidad.** Si una especificación inserta un paso, los identificadores siguientes cambian. Mientras los FR no tengan referencias externas, la regeneración lo refleja; cuando se citen desde pruebas o diseño, la atomización deberá fijar identificadores estables.
- **Reglas de cálculo.** BR-25 y BR-43 (cálculos) se aplican en pasos ya derivados; no generan FR propios.

## 3. Catálogo

<!-- functional-requirements:start -->
Pasos de flujos básicos: **213**. FR derivados (pasos con el sistema como sujeto): **133**, de **41** casos de uso.

| FR | Origen | Capacidad (paso del sistema) | Definición del UC | Flujo básico |
|---|---|---|---|---|
| FR-01.5 | UC-01 paso 5 | El sistema carga y valida la configuración. | aceptado | implementado |
| FR-01.6 | UC-01 paso 6 | El sistema localiza ffmpeg siguiendo el orden de ADR-0006 (ruta configurada, build gestionada en `third_party/ffmpeg/<build>/`, `PATH`). | aceptado | implementado |
| FR-01.7 | UC-01 paso 7 | El sistema verifica que `ffmpeg.exe` y `ffprobe.exe` existen y responden a `-version`, y calcula su SHA-256 si no lo tiene en caché o si el archivo cambió. | aceptado | implementado |
| FR-01.8 | UC-01 paso 8 | El sistema verifica que deno está disponible y que la base de datos se abre y tiene las migraciones aplicadas (las aplica si faltan). | aceptado | implementado |
| FR-01.9 | UC-01 paso 9 | El sistema muestra, en inglés, la versión y la ruta de cada componente y el resultado de cada comprobación, y termina con código de salida `0`. | aceptado | implementado |
| FR-02.2 | UC-02 paso 2 | El sistema construye las download options combinando los argumentos con la configuración (argumentos > variables de entorno > `config.toml` > valores por defecto). | aceptado | implementado |
| FR-02.3 | UC-02 paso 3 | El sistema valida cada URL (forma de URL) y las download options. | aceptado | implementado |
| FR-02.4 | UC-02 paso 4 | Para cada URL, el sistema crea un job `EXPANSION` en estado `PENDING` con sus download options fijadas. | aceptado | implementado |
| FR-02.5 | UC-02 paso 5 | El sistema muestra el id de cada job creado (por ejemplo, `Queued job 42`) y termina con código `0`. | aceptado | implementado |
| FR-03.2 | UC-03 paso 2 | El sistema recupera los jobs interrumpidos (UC-06) y verifica ffmpeg con el estado guardado. | aceptado | implementado |
| FR-03.3 | UC-03 paso 3 | El sistema arranca el pool con `worker_count` workers. | aceptado | implementado |
| FR-03.4 | UC-03 paso 4 | El sistema toma un job `EXPANSION` pendiente y lo envía a un worker libre; el job pasa a `RUNNING`. | aceptado | implementado |
| FR-03.5 | UC-03 paso 5 | El worker extrae la URL con el Media site y descubre que es un solo contenido; publica `SingleMediaFound`. El job pasa a `DOWNLOAD` y vuelve a `PENDING`. | aceptado | implementado |
| FR-03.6 | UC-03 paso 6 | El sistema vuelve a enviar el job a un worker; pasa a `RUNNING`. | aceptado | implementado |
| FR-03.7 | UC-03 paso 7 | El worker construye los parámetros de yt-dlp y la plantilla de salida, y empieza la descarga. | aceptado | implementado |
| FR-03.8 | UC-03 paso 8 | Antes de descargar, el worker publica `FormatSelected`; el sistema guarda `selected_format_id`. | aceptado | implementado |
| FR-03.9 | UC-03 paso 9 | Durante la descarga, el worker publica `DownloadProgressed` como máximo cada `progress_interval_seconds`; el sistema muestra el progreso en inglés. | aceptado | implementado |
| FR-03.10 | UC-03 paso 10 | Si el formato requiere unir audio y video, ffmpeg los une; el worker publica `PostprocessingProgressed`. | aceptado | implementado |
| FR-03.11 | UC-03 paso 11 | El worker publica `JobCompleted` con la ruta final; el job pasa a `COMPLETED`. | aceptado | implementado |
| FR-03.12 | UC-03 paso 12 | Cuando no quedan jobs pendientes, el sistema detiene el pool y termina con código `0`. | aceptado | implementado |
| FR-04.1 | UC-04 paso 1 | El worker extrae la URL sin resolver sus entradas (`process=False`). | aceptado | implementado |
| FR-04.2 | UC-04 paso 2 | El worker recorre las playlist entries de forma perezosa, calculando `playlist_index` al enumerar. | aceptado | implementado |
| FR-04.3 | UC-04 paso 3 | Por cada lote (por ejemplo, de 50 entradas), el worker publica `PlaylistEntriesFound`. | aceptado | implementado |
| FR-04.4 | UC-04 paso 4 | El sistema crea un job hijo `DOWNLOAD` `PENDING` por entrada, con su `PlaylistContext` (id, título, índice y número de entradas de la playlist). | aceptado | implementado |
| FR-04.6 | UC-04 paso 6 | El worker publica `JobCompleted`; la expansión pasa a `COMPLETED`. | aceptado | implementado |
| FR-05.2 | UC-05 paso 2 | El sistema registra una job request `CANCEL` por cada job y termina con código `0`. | aceptado | implementado |
| FR-05.6 | UC-05 paso 6 | El worker publica `JobCancelled`; el job pasa a `CANCELLED`. | aceptado | implementado |
| FR-05.7 | UC-05 paso 7 | El sistema marca la job request como procesada. | aceptado | implementado |
| FR-06.2 | UC-06 paso 2 | El sistema pasa los jobs `RUNNING` a `PENDING` y los `CANCELLATION_REQUESTED` a `CANCELLED`. | aceptado | implementado |
| FR-06.3 | UC-06 paso 3 | El sistema procesa las job requests pendientes (por ejemplo, cancelaciones registradas mientras `run` no estaba activo). | aceptado | implementado |
| FR-06.4 | UC-06 paso 4 | El sistema envía un job de descarga interrumpido a un worker. | aceptado | implementado |
| FR-06.5 | UC-06 paso 5 | El worker pide a yt-dlp el formato `selected_format_id` guardado, con la misma plantilla de salida y `continuedl` activo. | aceptado | implementado |
| FR-07.2 | UC-07 paso 2 | El sistema registra, en una sola transacción, una job request `RETRY` por cada job `FAILED` o `CANCELLED` (una sola por job aunque se repita el id), informa de cada una y termina con código `0`. | aceptado | implementado |
| FR-07.5 | UC-07 paso 5 | El sistema marca la job request como procesada; el job se ejecuta como en UC-03 o UC-04. | aceptado | implementado |
| FR-08.2 | UC-08 paso 2 | El sistema lee los jobs en orden de creación, con los filtros indicados. | aceptado | implementado |
| FR-08.3 | UC-08 paso 3 | El sistema escribe una línea por job: id, tipo, estado, título (o la URL, si aún no tiene título) y, si falló, su failure reason. Termina con código `0`. | aceptado | implementado |
| FR-09.2 | UC-09 paso 2 | El sistema lee el job. | aceptado | implementado |
| FR-09.3 | UC-09 paso 3 | El sistema escribe: id, tipo, estado, URL, título, intento (`attempt_count + 1`), formato elegido (o el format selector), solo audio, carpeta de descargas y archivo final. Termina con código `0`. | aceptado | implementado |
| FR-10.2 | UC-10 paso 2 | El sistema elige los estados: los indicados o, **sin opciones, `COMPLETED` y `CANCELLED`** (decisión del Responsable). | aceptado | implementado |
| FR-10.3 | UC-10 paso 3 | Por cada job en esos estados, el sistema reúne sus descendientes (si es una playlist). | aceptado | implementado |
| FR-10.4 | UC-10 paso 4 | El sistema borra los jobs en una sola transacción (con sus job requests, por `ON DELETE CASCADE`). | aceptado | implementado |
| FR-10.5 | UC-10 paso 5 | El sistema borra la carpeta de parciales de cada job borrado y las reclamaciones de nombres finales cuyo job ya no está en la cola. | aceptado | implementado |
| FR-10.6 | UC-10 paso 6 | El sistema informa cuántos jobs borró (`downloaded files are kept`) y termina con código `0`. | aceptado | implementado |
| FR-11.2 | UC-11 paso 2 | El sistema aplaza el job (BR-04): vuelve a la cola sin gastar un intento y conserva sus parciales y la reclamación de su nombre. | aceptado | pendiente |
| FR-11.3 | UC-11 paso 3 | El sistema deja de enviar los jobs afectados por la condición (BR-03); los demás continúan (continuidad selectiva). | aceptado | pendiente |
| FR-11.4 | UC-11 paso 4 | El sistema informa al User de la condición, su alcance, los jobs aplazados y lo que hará la cola (BR-11). | aceptado | pendiente |
| FR-11.5 | UC-11 paso 5 | El sistema aplica la política de continuidad (decisión D-2): esperar y comprobar, o terminar de forma ordenada cuando solo queden jobs aplazados. | aceptado | pendiente |
| FR-14.2 | UC-14 paso 2 | El sistema registra la pausa, informa (`Queue paused; running jobs will finish`) y termina con código `0`. | aceptado | pendiente |
| FR-14.5 | UC-14 paso 5 | El sistema registra la continuación, informa (`Queue resumed`) y termina con código `0`. | aceptado | pendiente |
| FR-15.2 | UC-15 paso 2 | El sistema valida la URL, como en UC-02. | aceptado | pendiente |
| FR-15.3 | UC-15 paso 3 | El sistema extrae la información del contenido con yt-dlp, sin descargar. | aceptado | pendiente |
| FR-15.4 | UC-15 paso 4 | El sistema muestra: | aceptado | pendiente |
| FR-15.5 | UC-15 paso 5 | El sistema termina con código `0`. La cola no cambia. | aceptado | pendiente |
| FR-16.2 | UC-16 paso 2 | El sistema ejecuta las comprobaciones de `diagnose` (UC-01). | aceptado | pendiente |
| FR-16.3 | UC-16 paso 3 | El sistema recoge: | aceptado | pendiente |
| FR-16.4 | UC-16 paso 4 | El sistema limpia los datos sensibles de todo el contenido (SUP-SEC01). | aceptado | pendiente |
| FR-16.5 | UC-16 paso 5 | El sistema escribe el `.zip` y muestra su ruta. | aceptado | pendiente |
| FR-17.2 | UC-17 paso 2 | El sistema comprueba el destino del job (BR-28): la carpeta de descargas y la de parciales existen o se pueden crear, admiten escritura, y sus unidades tienen espacio libre por encima del tamaño estimado del job, si se conoce, más el margen configurado. | aceptado | pendiente |
| FR-18.2 | UC-18 paso 2 | El sistema valida cada opción y su combinación (BR-33). | aceptado | pendiente |
| FR-18.3 | UC-18 paso 3 | El sistema guarda el perfil en la configuración y muestra su contenido efectivo. | aceptado | pendiente |
| FR-19.2 | UC-19 paso 2 | El sistema valida el archivo: formato Netscape, tamaño razonable y cookies del sitio indicado. Nunca muestra su contenido. | aceptado | pendiente |
| FR-19.3 | UC-19 paso 3 | El sistema guarda el perfil con la referencia al archivo y los sitios. No copia las cookies a la configuración ni a la base de datos (BR-34). | aceptado | pendiente |
| FR-19.4 | UC-19 paso 4 | Al enviar un job de ese sitio, el sistema hace una copia temporal de las cookies para ese job (BR-35) y se la pasa a yt-dlp. | aceptado | pendiente |
| FR-19.5 | UC-19 paso 5 | Al terminar el job, con cualquier resultado, el sistema borra la copia. El archivo original no cambia. | aceptado | pendiente |
| FR-20.2 | UC-20 paso 2 | El sistema resuelve la configuración con la precedencia vigente (SUP-F03). | aceptado | pendiente |
| FR-20.3 | UC-20 paso 3 | El sistema muestra cada clave con su valor efectivo y su origen (argumento, variable de entorno, `config.toml` o valor por defecto) y oculta los valores sensibles (SUP-SEC01). | aceptado | pendiente |
| FR-21.2 | UC-21 paso 2 | El sistema valida la ventana y la guarda con la zona horaria local. | aceptado | pendiente |
| FR-22.2 | UC-22 paso 2 | El sistema lee los jobs en una transacción de solo lectura. | aceptado | pendiente |
| FR-22.3 | UC-22 paso 3 | El sistema escribe el documento con la versión del formato, la versión del programa y la fecha, sin credenciales ni rutas de reclamaciones (BR-34). | aceptado | pendiente |
| FR-22.5 | UC-22 paso 5 | El sistema valida el documento completo: versión, campos y URLs. | aceptado | pendiente |
| FR-22.6 | UC-22 paso 6 | El sistema crea un job `PENDING` por cada entrada que requiere trabajo, con sus download options, en una sola transacción. Las playlists se reconstruyen con su relación con las entradas. | aceptado | pendiente |
| FR-22.7 | UC-22 paso 7 | El sistema muestra cuántos jobs creó, cuántos omitió por duplicados y por qué. | aceptado | pendiente |
| FR-23.2 | UC-23 paso 2 | El sistema copia la base de datos con la API de copia de seguridad de SQLite, también si `run` está activo, y copia las reclamaciones. | aceptado | pendiente |
| FR-23.3 | UC-23 paso 3 | El sistema verifica la copia (integridad de SQLite) y muestra su ruta y su tamaño. | aceptado | pendiente |
| FR-24.2 | UC-24 paso 2 | El sistema crea el job con esas opciones (UC-02). | aceptado | pendiente |
| FR-24.3 | UC-24 paso 3 | `run` envía el job; el worker extrae la información sin descargar el contenido. | aceptado | pendiente |
| FR-24.4 | UC-24 paso 4 | El worker escribe cada resultado pedido junto al nombre del contenido, con la reclamación de ese nombre (BR-31). | aceptado | pendiente |
| FR-25.2 | UC-25 paso 2 | El sistema lee los resultados registrados del job. | aceptado | pendiente |
| FR-25.3 | UC-25 paso 3 | El sistema comprueba cada ruta en el disco y muestra el tipo, la ruta, el tamaño y su estado (presente, ausente o cambiado de tamaño). | aceptado | pendiente |
| FR-26.2 | UC-26 paso 2 | El sistema obtiene los resultados registrados del job y lo que se pidió. | aceptado | pendiente |
| FR-26.4 | UC-26 paso 4 | El sistema informa por resultado: correcto, ausente, ajeno, ilegible o distinto de lo pedido, con el motivo. | aceptado | pendiente |
| FR-27.2 | UC-27 paso 2 | El sistema muestra cada dependencia con su versión en uso, la cualificada y su origen (incluida, del sistema o configurada). | aceptado | pendiente |
| FR-28.2 | UC-28 paso 2 | El sistema comprueba si ya avisó de ese mismo suceso en el intervalo de agrupación (BR-39). | aceptado | pendiente |
| FR-28.3 | UC-28 paso 3 | El sistema emite un aviso con el suceso, su alcance (job, sitio, unidad o cola) y, si hace falta, la acción esperada. | aceptado | pendiente |
| FR-29.2 | UC-29 paso 2 | El sistema comprueba el estado de cada job: un job terminado no se modifica (A3) y uno activo exige detenerlo antes (A6). | aceptado | pendiente |
| FR-29.3 | UC-29 paso 3 | El sistema valida el resultado de aplicar los cambios con las mismas reglas que UC-02 y UC-18 (combinaciones incompatibles, perfil de acceso existente). | aceptado | pendiente |
| FR-29.4 | UC-29 paso 4 | El sistema clasifica cada cambio con la matriz de modificaciones: recalcula la identidad **portable** si cambia la especificación del resultado o la clase de contexto de acceso, recalcula la identidad **local** si cambia la portable o el destino, y comprueba duplicados con la identidad local (BR-32, BR-47). | aceptado | pendiente |
| FR-29.5 | UC-29 paso 5 | El sistema registra los cambios con un suceso por job, conserva el identificador, el orden y la procedencia, e informa del resultado por job. | aceptado | pendiente |
| FR-30.2 | UC-30 paso 2 | El sistema comprueba que la URL corresponde a una fuente que yt-dlp puede listar (canal, playlist o feed), sin descargar contenido. | aceptado | pendiente |
| FR-30.3 | UC-30 paso 3 | El sistema registra la suscripción y, si el User lo pidió, marca como conocido el contenido actual de la fuente sin encolarlo (solo lo nuevo a partir de ahora). | aceptado | pendiente |
| FR-30.4 | UC-30 paso 4 | El sistema informa de la suscripción creada. | aceptado | pendiente |
| FR-31.2 | UC-31 paso 2 | El sistema lista cada fuente con yt-dlp sin descargar contenido. | aceptado | pendiente |
| FR-31.3 | UC-31 paso 3 | El sistema calcula el contenido nuevo: lo que no está en el conjunto conocido y supera los filtros. | aceptado | pendiente |
| FR-31.4 | UC-31 paso 4 | El sistema presenta el contenido nuevo por suscripción. | aceptado | pendiente |
| FR-31.5 | UC-31 paso 5 | El User selecciona qué encolar; el sistema crea los jobs como en UC-02, con el perfil y el destino de la suscripción y la procedencia «suscripción». | aceptado | pendiente |
| FR-31.6 | UC-31 paso 6 | El sistema añade al conjunto conocido lo presentado (encolado o descartado) y registra la consulta. | aceptado | pendiente |
| FR-32.2 | UC-32 paso 2 | El sistema identifica el canal de la instalación y consulta la versión publicada en él. | aceptado | pendiente |
| FR-32.3 | UC-32 paso 3 | El sistema informa de la versión instalada, de la publicada y de sus notas. | aceptado | pendiente |
| FR-33.2 | UC-33 paso 2 | El sistema calcula la especificación de procesamiento y busca un resultado reutilizable que cumpla las condiciones de BR-55. | aceptado | pendiente |
| FR-33.3 | UC-33 paso 3 | Si no lo hay, el sistema crea un job de transcripción admitido según los recursos de la operación (diseño, §18.4). | aceptado | pendiente |
| FR-33.4 | UC-33 paso 4 | El sistema prepara la entrada de audio: la extrae del archivo local o del resultado, o la obtiene del contenido remoto sin exigir el video completo. | aceptado | pendiente |
| FR-33.5 | UC-33 paso 5 | El sistema transcribe por segmentos y conserva cada segmento terminado como evidencia de recuperación. | aceptado | pendiente |
| FR-33.6 | UC-33 paso 6 | El sistema publica la transcripción (texto, segmentos, marcas de tiempo e idioma) como resultado del job, con su procedencia. | aceptado | pendiente |
| FR-34.2 | UC-34 paso 2 | El sistema busca un resultado reutilizable según BR-55. | aceptado | pendiente |
| FR-34.3 | UC-34 paso 3 | Si no lo hay, el sistema crea un job de traducción. | aceptado | pendiente |
| FR-34.4 | UC-34 paso 4 | El sistema traduce por segmentos, conservando sus marcas de tiempo cuando existen. | aceptado | pendiente |
| FR-34.5 | UC-34 paso 5 | El sistema publica la traducción como resultado del job, con su procedencia. | aceptado | pendiente |
| FR-35.2 | UC-35 paso 2 | El sistema obtiene la transcripción de la entrada. | aceptado | pendiente |
| FR-35.3 | UC-35 paso 3 | El sistema busca un resultado reutilizable según BR-55. | aceptado | pendiente |
| FR-35.4 | UC-35 paso 4 | Si no lo hay, el sistema crea un job y genera el resumen. | aceptado | pendiente |
| FR-35.5 | UC-35 paso 5 | El sistema publica el resumen como resultado del job, con su procedencia y las referencias a segmentos cuando existen. | aceptado | pendiente |
| FR-36.2 | UC-36 paso 2 | El sistema busca un resultado reutilizable según BR-55. | aceptado | pendiente |
| FR-36.3 | UC-36 paso 3 | El sistema segmenta el texto en líneas con límites de longitud y duración. | aceptado | pendiente |
| FR-36.4 | UC-36 paso 4 | El sistema escribe el archivo con escritura atómica y lo registra como output reclamado (ADR-0033). | aceptado | pendiente |
| FR-36.5 | UC-36 paso 5 | El sistema informa de la ruta del archivo. | aceptado | pendiente |
| FR-37.2 | UC-37 paso 2 | El sistema busca un resultado reutilizable según BR-55. | aceptado | pendiente |
| FR-37.3 | UC-37 paso 3 | El sistema crea un job y divide el texto en fragmentos. | aceptado | pendiente |
| FR-37.4 | UC-37 paso 4 | El sistema sintetiza cada fragmento y conserva cada uno terminado como evidencia de recuperación. | aceptado | pendiente |
| FR-37.5 | UC-37 paso 5 | El sistema compone el audio, lo escribe con escritura atómica y lo registra como output. | aceptado | pendiente |
| FR-38.2 | UC-38 paso 2 | El sistema determina qué operaciones hacen falta y busca resultados reutilizables según BR-55. | aceptado | pendiente |
| FR-38.3 | UC-38 paso 3 | El sistema obtiene el texto de destino: reutiliza la traducción, traduce una transcripción o subtítulos existentes, o transcribe y traduce. | aceptado | pendiente |
| FR-38.4 | UC-38 paso 4 | El sistema genera la voz de cada segmento (UC-37), o usa la voz o las pistas aportadas. | aceptado | pendiente |
| FR-38.5 | UC-38 paso 5 | El sistema sincroniza, mezcla la voz con el fondo si se pidió y compone el medio doblado. | aceptado | pendiente |
| FR-38.6 | UC-38 paso 6 | El sistema publica el medio doblado como output nuevo, con reclamación, y conserva el original. | aceptado | pendiente |
| FR-39.2 | UC-39 paso 2 | El sistema muestra, para cada modelo conocido o instalado, sus operaciones, formato, tamaño, requisitos, compatibilidad con el equipo, licencia y estado. | aceptado | pendiente |
| FR-39.4 | UC-39 paso 4 | El sistema comprueba el espacio y descarga con reanudación. | aceptado | pendiente |
| FR-39.5 | UC-39 paso 5 | El sistema verifica la integridad y publica el modelo con escritura atómica. | aceptado | pendiente |
| FR-39.6 | UC-39 paso 6 | El sistema registra el modelo con su procedencia y su licencia. | aceptado | pendiente |
| FR-40.3 | UC-40 paso 3 | El sistema guarda las referencias en orden. | aceptado | pendiente |
| FR-41.2 | UC-41 paso 2 | El sistema muestra el estado del periodo inicial y la modalidad vigente. | candidato | pendiente |
| FR-41.5 | UC-41 paso 5 | El sistema registra el resultado de la adquisición y la interfaz deja de mostrar publicidad; los jobs, outputs y datos no cambian. | candidato | pendiente |
| FR-42.3 | UC-42 paso 3 | El sistema guarda el proyecto. | candidato | pendiente |
| FR-43.2 | UC-43 paso 2 | El sistema genera una muestra con la voz. | candidato | pendiente |
<!-- functional-requirements:end -->

## 4. Cualificación preliminar (1.1.0)

Instrucción ehangor 1.1.0, §42 a §44, 2026-11-27. Esta sección no cambia ningún FR ni su estado: cualifica el procedimiento y registra sus límites. No se inicia la reconciliación masiva.

### 4.1 Cómo se obtuvieron (§42)

| Elemento | Situación |
|---|---|
| Generador | `functional_requirements()` de `scripts/check_requirements_model.py` |
| Parser | La sección «Flujo básico» de cada especificación (`section()`), pasos con la forma `N. texto` (expresión `STEP`) |
| Regla de derivación | Un paso deriva un FR si su sujeto es «El sistema» o «el worker» (expresión `SYSTEM_STEP`, que también acepta el sujeto tras una coma o un punto y coma) |
| Población | 41 especificaciones, 213 pasos de flujo básico |
| Resultado | 133 FR de 41 casos de uso |
| Exclusiones | 80 pasos no derivan FR: los de un actor (User, Media site, uv…) y los del sistema con otro sujeto o con construcción impersonal. **El reparto entre los dos grupos no se ha medido** (`NOT_AVAILABLE`). Tampoco derivan FR los 310 flujos alternativos ni los 86 de excepción |
| Referencias | Se quitan los enlaces del texto del paso |
| Agrupación | Por caso de uso y número de paso (`FR-NN.S`) |
| Pruebas | `test_fr_are_derived_only_from_steps_of_the_system`, `test_a_cited_fr_must_exist`, `test_an_outdated_fr_catalog_fails_until_it_is_regenerated`, `test_a_fr_catalog_without_markers_fails` |

**Generación documental frente a derivación semántica.** El catálogo es una **generación documental**: copia el texto de los pasos que cumplen una regla léxica. Una **derivación semántica** (FND_06) haría explícitas las capacidades que el paso contiene, una por FR. Que un FR se haya generado desde un paso no lo cualifica: lo hace cumplir los criterios del §4.3.

### 4.2 Procedimiento de cobertura semántica (§43)

Para cada caso de uso, en este orden:

1. **Flujo básico:** cada paso del sistema se descompone en las capacidades que contiene; cada capacidad es un FR candidato.
2. **Flujos alternativos y de excepción:** cada flujo se lee para decidir si añade una capacidad nueva (un FR), si solo restringe una existente (una condición del FR) o si no añade nada.
3. **Reglas de negocio:** cada BR que el UC cita se clasifica según actúe como restricción (condición de un FR), cálculo (FR propio, si no existe ya), desencadenador (origen de un flujo) o hecho (vocabulario).
4. **Necesidades y BReq:** se comprueba que cada BReq que justifica el UC tenga al menos un FR que contribuya a satisfacerlo.
5. **Estados:** cada transición del modelo de estados que el UC provoca tiene un FR que la realiza.
6. **Restricciones y SUP:** se registran como condiciones de calidad del FR (`CONSTRAINS`), no como FR.
7. **Capacidades e interacciones:** se comprueba la correspondencia con la capacidad y la secuencia del UC.
8. **Condiciones transversales:** idioma de la salida, códigos de salida o privacidad se tratan como SUP, no se repiten en cada FR.

No hay relación fija entre pasos y FR: una obligación puede aparecer en varias fuentes, una fuente puede contener varias obligaciones y otra puede no originar ninguna.

### 4.3 Criterios de cualificación de un FR (§44)

| Criterio | Pregunta | Cómo se comprueba |
|---|---|---|
| Atomicidad | ¿Expresa una sola capacidad? | Revisión: una sola acción verificable del sistema |
| Claridad | ¿Tiene una sola interpretación? | Revisión: sin términos vagos («razonable», «si hace falta») |
| Necesidad | ¿Desaparecería un comportamiento necesario si se quitara? | Trazabilidad a su paso y a su BReq |
| Corrección | ¿Dice lo que el UC aprobado dice? | Comparación con la especificación |
| Ausencia de ambigüedad | ¿Sus condiciones están definidas? | Revisión de parámetros y umbrales |
| Consistencia | ¿Contradice otro FR, una BR o un SUP? | Revisión cruzada |
| Verificabilidad | ¿Se puede escribir una prueba que falle sin él? | Criterio de aceptación del UC o prueba existente |
| Trazabilidad | ¿Nombra su origen? | `DERIVES_FROM` (automático) |
| Ausencia de duplicación | ¿Lo dice ya otro FR? | Revisión del catálogo del UC y de los UC relacionados |
| Necesidad frente a solución | ¿Dice qué, no cómo? | Revisión: sin componentes, rutas ni bibliotecas no exigidas por una decisión aprobada |
| Funcionalidad frente a calidad | ¿Mezcla una capacidad con una condición de calidad? | La condición pasa a un SUP o a la condición del FR |
| Independencia de decisiones no aprobadas | ¿Depende de una decisión técnica pendiente? | Revisión contra el registro de decisiones y los ADR |

No se fija una cantidad objetivo de FR.

### 4.4 Aplicación a una muestra representativa

Muestra de 12 FR de 6 casos de uso, con FR implementados y pendientes. **No se modifica ninguno**: el resultado alimenta la atomización pendiente (PR-05).

| FR | Resultado | Criterios incumplidos |
|---|---|---|
| FR-01.6 | Localiza ffmpeg «siguiendo el orden de ADR-0006» y nombra la ruta `third_party/ffmpeg/<build>/` | Necesidad frente a solución (la ruta es de diseño; la decisión está aprobada, así que no incumple la independencia) |
| FR-01.7 | Verifica la existencia y la respuesta de dos programas y calcula un hash con caché | Atomicidad (tres capacidades); necesidad frente a solución (caché) |
| FR-01.8 | Verifica deno, abre la base de datos y aplica migraciones | Atomicidad (tres capacidades) |
| FR-01.9 | Muestra versiones y resultados, «en inglés», y termina con código 0 | Atomicidad; funcionalidad frente a calidad (el idioma es transversal) |
| FR-03.4 | Toma un job pendiente, lo envía y cambia su estado | Atomicidad (selección y transición); cumple los demás |
| FR-03.5 | El worker extrae, publica un evento y el job cambia de tipo y de estado | Atomicidad; interacción con el Media site dentro del FR |
| FR-03.9 | Publica el progreso «como máximo cada `progress_interval_seconds`» y lo muestra «en inglés» | Funcionalidad frente a calidad (frecuencia e idioma) |
| FR-03.12 | Detiene el pool y termina con código 0 | Atomicidad (dos obligaciones) |
| FR-19.2 | Valida el archivo de cookies: formato, «tamaño razonable» y sitio | Claridad y ausencia de ambigüedad («tamaño razonable»); atomicidad |
| FR-19.5 | Borra la copia temporal al terminar el job | Cumple |
| FR-25.2 | Lee los resultados registrados del job | Cumple |
| FR-28.3 | Emite un aviso con su alcance y, «si hace falta», la acción esperada | Claridad («si hace falta» no está definido) |

**Resultado de la muestra:** 2 de 12 cumplen todos los criterios. Los incumplimientos más frecuentes son la atomicidad (7) y la mezcla de funcionalidad y calidad (2). Ningún FR de la muestra depende de una decisión técnica no aprobada.

### 4.5 Limitaciones de los FR actuales

1. Son de paso, no atómicos (ya declarado en el §2); la muestra lo confirma en 7 de 12.
2. Incluyen condiciones de calidad (idioma, frecuencia) que corresponden a SUP.
3. Contienen términos vagos en pasos pendientes de implementación.
4. Sus identificadores cambian si se inserta un paso.
5. La regla léxica del sujeto deja fuera pasos del sistema con otro sujeto, en una cantidad no medida.
6. No cubren los flujos alternativos ni los de excepción, que son la mayor parte del comportamiento (396 de 437 flujos).

Estas limitaciones se registran en el hallazgo H-20 del [registro](traceability.md#6-solicitudes-de-cambio-y-hallazgos) y se tratan en la fase 1.5.0 del [plan de continuidad](../project-management/continuity-plan.md#6-secuencia-de-continuidad-110).
