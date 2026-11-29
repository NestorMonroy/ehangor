.. _knowledge-base-research-multimedia-playback-analysis:

=================================================
Reproducción multilingüe y operaciones multimedia
=================================================

:Responsabilidad: investigar con evidencia qué necesita ehangor para que el Usuario consuma contenido multimedia en su idioma original o en otros idiomas (pistas, subtítulos, transcripción sincronizada), qué operaciones multimedia exige eso (reproducción, multiplexación, remultiplexación, decodificación, codificación, renderizado, transformaciones), cuáles requieren FFmpeg y cuáles no, qué aceleración multimedia es pertinente y qué formatos sirven a cada finalidad; contrastarlo con la capacidad candidata C19 y con NEED-04 a NEED-07.
:Estado: investigación de la instrucción ehangor 1.4.1 (Parte VIII, §46 a §48; §43, §44 y §35), 2026-11-29. Análisis estático de referencias y un experimento aislado con material sintético. **No es una decisión**: no selecciona reproductor, biblioteca, formato ni aceleración, no crea casos de uso ni requisitos y no modifica ADR-0005, ADR-0018, ADR-0038 ni ADR-0039.
:Fuentes: las referencias del §2 en los commits indicados; el código y la documentación de ehangor en ``37c76d4`` (``ehangor/ffmpeg_discovery/``, ``ehangor/media_extraction/yt_dlp_parameters.py``, ``third_party/ffmpeg/SOURCE.md``, :doc:`ADR-0039 </architecture/decisions/adr-0039-ffmpeg-build-in-user-data-directory>` y las que ajusta); :doc:`capacidades </analysis/capabilities>` (C19); :doc:`interesados y necesidades </business/stakeholders-and-needs>` (NEED-04 a NEED-07); :doc:`UC-33 </requirements/use-cases/uc-33-transcribe-media>` a :doc:`UC-38 </requirements/use-cases/uc-38-dub-media>`, :doc:`UC-24 </requirements/use-cases/uc-24-retrieve-supplementary-media-information>` y :doc:`UC-25 </requirements/use-cases/uc-25-manage-downloaded-media>`; las investigaciones previas :doc:`vlc-android y Android 17 </knowledge-base/research/vlc-android-android-17>` y :doc:`LibVLCSharp en Android y Android 17 </knowledge-base/research/libvlcsharp-android-17>`.
:Alcance de la inspección: clones superficiales (``--depth 1``, ``--filter=blob:none``; *sparse* en VLC, FFmpeg y Kodi). Se leyeron solo los archivos y las líneas que se citan; las búsquedas de ausencia se indican con su alcance. Ninguna referencia se compiló ni se ejecutó; ningún comportamiento de reproductor está probado en un dispositivo. No se copia código: se citan rutas, líneas y símbolos.
:Regla aplicada: la reproducción no se investiga para imitar reproductores (§35): la pregunta es qué necesita el Usuario para consumir y comprender el contenido en varios idiomas. Las categorías de evidencia son las del §21 y las disposiciones, las del §134.

1. Propósito, población y relación con otros documentos
-------------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento (§132)
     - Contenido
   * - Propósito
     - Responder las preguntas de §44 (16 alternativas y 8 operaciones), §47 (operaciones que necesita el producto y papel de FFmpeg), §48 (aceleración multimedia) y §43 (formatos), y preparar la reconciliación de C19 (§35)
   * - Población
     - 10 referencias multimedia y 1 candidata no verificada (§2); 16 alternativas (§4); 20 operaciones (§7); 7 tecnologías de aceleración (§8); 19 formatos (§9); 24 hallazgos (§11)
   * - Autoridad
     - Esta investigación es autoridad solo de su evidencia. Las capacidades, necesidades, casos de uso, ADR, el inventario de referencias y el modelo conceptual conservan su autoridad: este documento les entrega **propuestas** (§13), no cambios
   * - Relación
     - Amplía las dos investigaciones de VLC, que solo trataban Android 17 (no pistas ni subtítulos); no repite ADR-0005/0018/0038/0039, que siguen siendo la autoridad de la build de FFmpeg
   * - Mantenimiento
     - Se actualiza cuando se responda una decisión pendiente (§12) o cuando una referencia cambie de forma que afecte un hallazgo; los commits del §2 permiten volver a leer exactamente lo citado

2. Referencias
--------------

URL verificadas el 2026-11-29 con ``git ls-remote --symref <url> HEAD`` (todas responden; las páginas HTTP de github.com responden 403 a través del proxy del entorno, por lo que no sirven de verificación). La identidad se comprobó por el remoto, el contenido del README y la licencia.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Referencia
     - URL y origen oficial
     - Copia local, rama y commit
     - Profundidad
     - Licencia (por componente)
     - Contribución específica y profundidad aplicada
   * - VLC
     - ``https://github.com/videolan/vlc``. Réplica; el desarrollo está en ``code.videolan.org`` (README, líneas 48–61)
     - ``/tmp/ref141/vlc``, ``master``, ``a75e766d82c461f3f5e8be7e91a8a2aaabc200c1`` (2026-11-27)
     - ``--depth 1 --filter=blob:none``, *sparse*: ``include/``, ``src/player/``, ``lib/``, ``modules/{demux/mkv,mux,codec/webvtt,codec/ttml,hw,video_output}``, ``doc/``
     - Aplicación VLC: GPLv2 o posterior (``README.md``, línea 22; ``COPYING``). libVLC (motor): LGPLv2 o posterior (``README.md``, línea 25; ``COPYING.LIB``). En algunas plataformas «de facto GPLv3» por sus dependencias (línea 23)
     - **Alta.** Contrato del reproductor: pistas, medios asociados (pistas externas), selección simultánea, idioma preferido, restauración de estado. Código del núcleo, no de una interfaz
   * - VLC Android
     - ``https://github.com/videolan/vlc-android`` (réplica de ``code.videolan.org``)
     - ``/tmp/vlc-android``, ``master``, ``17fbcc953672310797009931f5945fe4dfaf8c2c`` (2026-11-26)
     - Completo (recuperado; investigación previa)
     - GPLv2 (``COPYING``, según la investigación previa); usa libVLC (LGPL) como dependencia Maven
     - **Media.** Cómo una aplicación persiste pistas externas y la pista elegida por medio y aplica el idioma preferido
   * - VLC iOS
     - ``https://github.com/videolan/vlc-ios``; el README (líneas 7–9) se declara «official mirror» de ``code.videolan.org``
     - ``/tmp/ref141/vlc-ios``, ``master``, ``f5be42843fee6a8c8e31b78be40c3261b3d75c9f`` (2026-11-27)
     - ``--depth 1 --filter=blob:none``
     - GPLv2 o posterior y MPLv2 (``COPYING``)
     - **Baja.** Confirma en iOS los mismos mecanismos (pista de audio externa, subtítulo primario y secundario)
   * - LibVLCSharp
     - ``https://github.com/videolan/libvlcsharp`` (rama por omisión ``3.x``)
     - ``/tmp/libvlcsharp``, ``3.x`` ``dca4f533f705cc6de60874f3976b6a7939ac8d55`` y ``master`` ``52cb7c5b871752c6beeb3f32984a294a72cc52c8`` (2026-11-03)
     - Completo (recuperado)
     - LGPL 2.1 (``LICENSE``)
     - **Baja.** Expone en .NET el mismo contrato de libVLC (pistas externas de audio y subtítulo; selección por pista)
   * - mpv
     - ``https://github.com/mpv-player/mpv``
     - ``/tmp/ref141/mpv``, ``master``, ``33b4c0511245924df90071f9302c4eb74b0282f8`` (2026-11-28)
     - ``--depth 1 --filter=blob:none``
     - GPLv2 o posterior por omisión; el programa es LGPLv2.1 o posterior si se construye sin los archivos GPL (``-Dgpl=false``), sin que eso sea por sí mismo una concesión (``Copyright``)
     - **Alta.** El contrato documentado más explícito para subtítulo secundario, pistas de audio externas, navegación por eventos de subtítulo y estado guardado por archivo
   * - FFmpeg
     - ``https://github.com/FFmpeg/FFmpeg``. Réplica: las contribuciones van a ``code.ffmpeg.org`` (README, línea 43)
     - ``/tmp/ref141/FFmpeg``, ``master``, ``fd87ea0c4c26f2fa6d178c2c9654440a135019ac`` (2026-11-28)
     - ``--depth 1 --filter=blob:none``, *sparse*: ``doc/``, ``libavformat/``, ``fftools/``, ``configure``, licencias
     - LGPL 2.1 o posterior; GPL v2 o posterior con ``--enable-gpl``; LGPL/GPL v3 con ``--enable-version3``; no redistribuible con ``--enable-nonfree`` (``LICENSE.md``)
     - **Alta.** Definición de *streamcopy* frente a *transcoding*, soporte de subtítulos por contenedor, aceleradores y licencias por opción de construcción
   * - Kodi
     - ``https://github.com/xbmc/xbmc``
     - ``/tmp/ref141/xbmc``, ``master``, ``9fe38e1ee0e96e2c5ea0e4a553a7a9f1721c982e`` (2026-11-29)
     - ``--depth 1 --filter=blob:none``, *sparse*: ``xbmc/cores/VideoPlayer/``, ``xbmc/settings/``, licencias
     - GPL-2.0-or-later (``LICENSE.md``; otras en ``LICENSES/``)
     - **Media.** Cambio de pista de audio conservando la posición y reglas de preferencia de subtítulos según el idioma que se escucha
   * - Jellyfin
     - ``https://github.com/jellyfin/jellyfin``
     - ``/tmp/ref141/jellyfin``, ``master``, ``51a3e2d462f9417ab9302b07e220b3eceb503143`` (2026-11-26)
     - ``--depth 1 --filter=blob:none``
     - GPLv2 (``LICENSE``); usa su propia distribución de FFmpeg (``README.md``, línea 65)
     - **Baja.** Clasificación servidor de reproducción directa, remultiplexación y transcodificación, y de entrega de subtítulos
   * - Seal
     - ``https://github.com/JunkFood02/Seal``
     - ``/tmp/Seal``, ``main``, ``5a4f5fb920e668424b4ffffa321d36f269c2e019`` (2026-11-25)
     - Recuperado
     - GPLv3 (``LICENSE``)
     - **Baja.** Qué opciones de yt-dlp expone una aplicación de obtención para pistas y subtítulos
   * - yt-dlp
     - ``https://github.com/yt-dlp/yt-dlp``
     - ``/tmp/ytdlp-new/yt_dlp-2026.11.23`` (distribución de fuentes, sin Git); ``RELEASE_GIT_HEAD`` ``696c0673e9e06bf50514a11e6796644771ce330e``; la etiqueta ``2026.11.23`` apunta a ``6f73a8d1664a58cdef8c25f01ffb5ab9cf730408`` (``ls-remote``)
     - Archivo ``.tar.gz`` de la versión
     - Unlicense (``LICENSE``)
     - **Media.** Lo que ehangor ya invoca hoy: unión, remultiplexación e incrustación de subtítulos mediante el ejecutable FFmpeg
   * - Opal (candidata **no verificada**)
     - La instrucción solo dice «Opal». Candidato: ``opal-mediaplayer`` de la colección Opal para SailfishOS, ``https://codeberg.org/opal-sfos/opal-mediaplayer``; ``https://github.com/Pretty-SFOS/opal-mediaplayer`` tiene el mismo ``HEAD`` y su README declara que el desarrollo se movió a Codeberg
     - ``/tmp/ref141/opal-mediaplayer``, ``main``, ``eaf4ef12966c1153872ecb2dc559035a7907c366`` (2026-07-21)
     - ``--depth 1``
     - ``REUSE.toml``: todo el repositorio bajo ``LicenseRef-NO-AI-1.0`` (prohíbe el entrenamiento de IA y la minería de textos y datos), además de GPL-3.0-or-later (traducciones), GFDL-1.3-or-later (README) y CC-BY-SA-4.0 (imágenes)
     - **Mínima.** Módulo QML que añade una página de reproducción con subtítulos externos (README). No se inspeccionó su código: ver hallazgo PB-23. No hay evidencia de que sea el «Opal» que la instrucción pretendía

3. Operaciones que se confunden
-------------------------------

Evidencia: observación documental de FFmpeg (``doc/ffmpeg.texi``, sección *Streamcopy*, líneas 265–330, y *Transcoding*, líneas 378–392) y de Jellyfin (``MediaBrowser.Model/Session/PlayMethod.cs``), más el experimento del §6.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Operación
     - Qué hace
     - Toca las muestras
     - Pérdida
     - Ejemplo en el escenario del §4
   * - Reproducción
     - Presentar en el tiempo una o varias pistas: leer el contenedor, decodificar las pistas elegidas, sincronizarlas y presentarlas
     - Decodifica para presentar; no escribe ningún archivo
     - Ninguna sobre el archivo
     - Ver la conferencia con el audio en español
   * - Multiplexación
     - Escribir varias pistas (de una o varias entradas) en un contenedor
     - No, si cada pista ya está en un códec que admite el contenedor
     - Ninguna con *streamcopy*
     - Añadir la pista de voz generada y los subtítulos al video original
   * - Remultiplexación
     - Cambiar de contenedor o de conjunto de pistas sin decodificar (``-c copy``); Jellyfin la llama ``DirectStream``: «remuxed into a compatible container but the streams are not re-encoded»
     - No
     - Ninguna; puede fallar si el contenedor destino no admite un códec (§6, MP4 con SRT)
     - Pasar de MP4 a MKV para conservar subtítulos SRT
   * - Decodificación
     - Obtener muestras (PCM, fotogramas) a partir de un flujo comprimido
     - Sí (las produce)
     - Ninguna por sí misma
     - Preparar audio PCM para transcribir (UC-33, paso 4)
   * - Codificación
     - Comprimir muestras en un códec
     - Sí
     - Generalmente con pérdida (FFmpeg: «in most cases degrades the stream quality»)
     - Guardar la voz generada como AAC u Opus
   * - Renderizado
     - Componer y dibujar en la salida: fotogramas, subtítulos sobre el video, mezcla de audio hacia el dispositivo
     - Sí, en memoria de presentación
     - Ninguna sobre el archivo
     - Mostrar dos subtítulos a la vez durante la reproducción
   * - Transformación de audio
     - Filtros sobre audio decodificado: remuestreo, mezcla a mono, cambio de tempo, mezcla de voz y fondo, normalización
     - Sí; exige decodificar y, si se guarda, volver a codificar
     - La de la codificación posterior, si existe
     - Ajustar la voz a la duración del segmento (UC-37 A2); mezclar voz y fondo (UC-38, paso 5)
   * - Transformación de video
     - Filtros sobre fotogramas: escalar, recortar, quemar subtítulos en la imagen
     - Sí; exige decodificar y volver a codificar el video
     - Sí, y coste de cómputo alto
     - Solo si se pidieran subtítulos quemados (§5, PB-14)

La distinción decisiva para ehangor es *streamcopy* frente a *transcoding*: según FFmpeg, la primera «is very fast and there is no quality loss» pero puede fallar porque el contenedor destino no admite algo de la fuente, y en ella no se pueden aplicar filtros, que «work on decoded frames».

4. Las 16 alternativas de reproducción multilingüe (§44)
--------------------------------------------------------

«Operación» indica qué operación del §3 requiere cada alternativa. «Ev.» usa las categorías del §21: OC = observación de código, OD = observación documental, RE = resultado experimental, IN = inferencia del investigador.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - #
     - Alternativa
     - Mecanismos observados
     - Ev.
     - Operación
     - Disposición y autoridad
   * - 1
     - Reproducir pistas contenidas en un archivo
     - VLC: lista de pistas y ``vlc_player_SelectEsId`` / ``vlc_player_SelectTrack`` (``include/vlc_player.h``, 1630–1645). mpv: ``--aid``, ``--sid`` (``DOCS/man/options.rst``, 52). LibVLCSharp ``master``: ``Select(MediaTrack)`` (``src/LibVLCSharp/MediaPlayer.cs``, 2119)
     - OC, OD
     - Reproducción
     - EXTENDS_EXISTING: C19 (candidata). Abrir con otra aplicación ya lo cubre UC-25 A7
   * - 2
     - Reproducir pistas externas
     - VLC: ``vlc_player_AddAssociatedMedia`` con ``SPU_ES`` o ``UNKNOWN_ES`` (944–947); libVLC: ``libvlc_media_slave_type_audio`` (``include/vlc/libvlc_media.h``, 144–149) y ``libvlc_media_player_add_slave`` (``libvlc_media_player.h``, 2277). LibVLCSharp ``MediaSlaveType {Subtitle, Audio}`` (``Media.cs``, 948) y ``AddSlave`` (``MediaPlayer.cs``, 1692). mpv: ``--audio-files``/``--audio-file`` «Play audio from an external file while viewing a video» (2366–2374), ``--sub-files`` (2532), órdenes ``audio-add`` y ``sub-add`` (``DOCS/man/input.rst``, 767 y 687). vlc-ios: ``addPlaybackSlave`` de audio y subtítulo (``VLCPlaybackService.m``, 239–249). Kodi: ``CUtil::ScanForExternalAudio`` (``DVDFactoryInputStream.cpp``, 52–55)
     - OC, OD
     - Reproducción (sin escribir archivos)
     - NEW_CANDIDATE como alternativa de C19: permite consumir la voz generada **sin multiplexar** y sin tocar el original
   * - 3
     - Asociar audio generado con el video original
     - Dos vías: (a) pista externa en reproducción (alternativa 2); (b) multiplexar la pista en un archivo nuevo con *streamcopy* (§6: MKV y MP4, paquetes idénticos). vlc-android persiste por medio las pistas externas añadidas (``SlaveRepository.kt``, 39–53, con ``SlaveRepositoryTest.kt``) y las reinyecta al reproducir (``PlayerController.kt``, 221–224)
     - OC, RE; prueba existente no ejecutada (``SlaveRepositoryTest``)
     - Reproducción o multiplexación
     - EXTENDS_EXISTING: UC-38 paso 6 (output nuevo), UC-38 A7 (pista de voz como output); concepto DC-11 Resultado derivado
   * - 4
     - Sustituir temporalmente el audio
     - Seleccionar la pista externa o interna como exclusiva: ``VLC_PLAYER_SELECT_EXCLUSIVE`` (``vlc_player.h``, 1370–1385); en mpv cambiar ``aid``. Nada se escribe
     - OC, OD
     - Reproducción
     - EXTENDS_EXISTING: C19
   * - 5
     - Seleccionar idioma predeterminado
     - VLC: ``vlc_player_SelectCategoryLanguage`` fija ``audio-language`` y ``sub-language`` (``src/player/player.c``, 745–760). mpv: ``--alang``, ``--slang`` (7, 33). Kodi: ``locale.audiolanguage`` y ``locale.subtitlelanguage`` (``xbmc/settings/Settings.h``, 108 y 164). vlc-android: ``KEY_AUDIO_PREFERRED_LANGUAGE`` y ``KEY_SUBTITLE_PREFERRED_LANGUAGE`` (``Settings.kt``, 330 y 336). En contenedor: ``-disposition`` y ``-metadata:s:a:N language=`` (FFmpeg, ``doc/ffmpeg.texi``, 906 y 966; §6)
     - OC, OD, RE
     - Reproducción; en archivo, metadatos de multiplexación
     - NEW_CANDIDATE (preferencia del Usuario); relación con UC-20 (configuración) por cualificar
   * - 6
     - Cambiar de pista durante la reproducción
     - Kodi, mensaje ``PLAYER_SET_AUDIOSTREAM``: cierra y abre la pista y busca la posición actual con ``GetUpdatedTime()`` en modo preciso (``VideoPlayer.cpp``, 3516–3561). VLC: ``vlc_player_SelectEsId`` con evento ``on_track_selection_changed``
     - OC
     - Reproducción
     - EXTENDS_EXISTING: C19; escenario §4, paso 12
   * - 7
     - Conservar posición de reproducción
     - Durante el cambio de pista: Kodi (fila 6). Entre sesiones: VLC restaura el progreso por medio (``src/player/medialib.c``, 60–75) y lo guarda (206); mpv ``--save-position-on-quit``, ``--resume-playback`` y ``watch_later`` (``options.rst``, 1141–1190)
     - OC, OD
     - Reproducción y persistencia
     - EXTENDS_EXISTING: C19; relación con N59 del :doc:`análisis de requisitos </requirements/requirements-analysis>` («historial y posiciones de reproducción»)
   * - 8
     - Conservar estado de reproducción
     - VLC restaura las pistas de audio y subtítulo por medio con ``SelectTracksByStringIds`` (``medialib.c``, 85–96; guarda en 276–283). mpv guarda por omisión ``start``, ``aid``, ``sid``, ``secondary-sid``, ``audio-delay``, ``sub-delay`` y otras (``options/options.c``, 1176–1215). vlc-android: la pista guardada del medio (``META_AUDIOTRACK``) prevalece sobre el idioma preferido (``VideoPlayerActivity.kt``, 1603–1625; se guarda en ``VideoPlayerOverlayDelegate.kt``, 282). vlc-ios restaura ``audioTrackIndex`` (``VLCPlaybackService.m``, 689–692)
     - OC
     - Persistencia
     - NEW_CANDIDATE: estado de consumo por contenido; concepto ausente del modelo conceptual (§13)
   * - 9
     - Seleccionar subtítulos
     - Igual que las filas 1, 2 y 5 con la categoría de subtítulos. Kodi decide no mostrar subtítulos del idioma que ya se escucha, salvo forzados (``VideoPlayer.cpp``, 195–230)
     - OC
     - Reproducción y renderizado
     - EXTENDS_EXISTING: C19; UC-36 produce los archivos, no su selección
   * - 10
     - Mostrar subtítulos bilingües
     - VLC: ``VLC_PLAYER_SELECT_SIMULTANEOUS`` admite dos subtítulos a la vez (``vlc_player.h``, 1373–1384) y la orden ``VLC_VOUT_ORDER_SECONDARY`` (``player.c``, 684–701). mpv: ``--secondary-sid`` se muestra arriba y **sin estilos** (2550–2570). vlc-ios: identificadores de subtítulo primario y secundario (``VLCPlaybackService.m``, 125). Alternativa sin reproductor: un archivo de subtítulos con ambas líneas por evento (IN)
     - OC, OD, IN
     - Renderizado
     - NEW_CANDIDATE para el escenario §4, paso 8 (consultar original y traducido a la vez)
   * - 11
     - Consultar transcripciones sincronizadas
     - mpv expone el texto y el inicio del subtítulo actual (``sub-text``, ``sub-start``, ``input.rst``, 3355–3390), también del secundario. **Ningún reproductor inspeccionado tiene una vista de transcripción**: búsqueda ``git grep -i -l transcript`` con 0 coincidencias en mpv, vlc-ios y Kodi (solo rutas del *sparse*) y 1 falso positivo en vlc-android (``ListView.TRANSCRIPT_MODE_NORMAL``, ``DebugLogActivity.kt``, 134)
     - OC, OD; búsqueda de ausencia
     - Reproducción + presentación de texto
     - NEW_CANDIDATE: es una capacidad de consulta, no de reproducción (§10)
   * - 12
     - Navegar desde la transcripción al contenido
     - Buscar una marca de tiempo: VLC ``vlc_player_SetTime`` (``vlc_player.h``, 769); mpv ``seek`` (``input.rst``, 300) y ``--start`` al abrir (``options.rst``, 197). Un reproductor externo que acepte una posición inicial bastaría para «ir al segmento» sin reproductor integrado (IN)
     - OD, IN
     - Reproducción
     - NEW_CANDIDATE; escenario §4, paso 14
   * - 13
     - Navegar desde el contenido a la transcripción
     - Requiere conocer la posición actual y localizar el segmento: mpv ``sub-start`` y ``sub-seek`` (349–360, «seeks video and audio» al evento de subtítulo anterior o siguiente). Con un reproductor externo no se observa ningún canal de retorno salvo el IPC de mpv (``--input-ipc-server``, 4662)
     - OD, IN
     - Reproducción + estado compartido
     - NEW_CANDIDATE; escenario §4, paso 13. Es la alternativa que más justifica un reproductor integrado
   * - 14
     - Exportar archivos con múltiples pistas
     - §6: MKV y MP4 con dos audios y dos subtítulos, con idioma por pista. yt-dlp ``FFmpegEmbedSubtitlePP`` admite ``mp4``, ``mov``, ``m4a``, ``webm``, ``mkv``, ``mka`` y etiqueta el idioma por pista (``postprocessor/ffmpeg.py``, 581–660); Seal expone ``--audio-multistreams`` y ``--embed-subs`` (``DownloadUtil.kt``, 446 y 451–474)
     - RE, OC
     - Multiplexación
     - EXTENDS_EXISTING: UC-36 A6, UC-38 A5 y A7; BR-52 (exportar)
   * - 15
     - Evitar recodificación innecesaria
     - *Streamcopy* (FFmpeg, 312–330); §6 lo demuestra con hash de paquetes idénticos. yt-dlp ``stream_copy_opts`` usa ``-map 0 -c copy`` y en MP4 añade ``-c:s mov_text`` (``ffmpeg.py``, 212–221). Jellyfin distingue ``DirectPlay``, ``DirectStream`` y ``Transcode`` (``PlayMethod.cs``)
     - OD, OC, RE
     - Remultiplexación
     - EXTENDS_EXISTING: escenario §4, paso 20; ADR-0005 ya razonaba que unir, cambiar de contenedor y extraer audio no recodifican video
   * - 16
     - Conservar contenido original
     - §6: el original conserva su SHA-256. **Contraste:** yt-dlp incrusta subtítulos escribiendo un temporal y reemplazando el archivo con ``os.replace`` (``ffmpeg.py``, 653–656), es decir, modifica el resultado en su sitio; UC-36 A6 y UC-38 exigen un output nuevo y el original intacto
     - RE, OC
     - Multiplexación a archivo nuevo
     - ALREADY_COVERED en UC-36 (criterio 3), UC-38 (criterio 4) y BR-52/BR-53; el contraste con yt-dlp es una restricción si se reutiliza ``--embed-subs`` (PB-15)

5. Navegación sincronizada (§35)
--------------------------------

Lo observado separa tres cosas que el escenario junta:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Qué exige
     - Lo que aportan las referencias
     - Evidencia
   * - Sincronía de texto y medio
     - Que cada segmento tenga inicio y fin en la misma línea temporal que el medio
     - La transcripción de UC-33 ya publica «texto, segmentos, marcas de tiempo e idioma» (paso 6); los subtítulos de UC-36 son líneas sincronizadas. Ninguna referencia añade nada aquí
     - Afirmación del proyecto (UC-33, UC-36)
   * - Medio → texto
     - Conocer la posición actual y resaltar el segmento correspondiente
     - mpv: propiedades ``sub-text`` y ``sub-start`` del subtítulo actual (primario y secundario). Exige que el texto esté cargado como subtítulo o que el producto consulte la posición del reproductor
     - Observación documental (mpv, ``input.rst``, 3355–3390)
   * - Texto → medio
     - Buscar una marca de tiempo
     - VLC ``vlc_player_SetTime``; mpv ``seek``, ``sub-seek`` y ``--start``
     - Observación de código y documental
   * - Retardo y desplazamiento
     - Corregir desfases sin cambiar el texto
     - VLC ``vlc_player_SetAudioDelay`` y ``vlc_player_SetSubtitleDelay`` (2050 y 2090); mpv ``sub-step``, ``audio-delay`` y ``sub-delay`` (guardados por archivo). UC-36 A4 ya ajusta la sincronización **en el archivo**
     - Observación de código y documental; afirmación del proyecto (UC-36 A4)

Inferencia del investigador: la navegación texto → medio es alcanzable con un reproductor externo que acepte una posición inicial; la navegación medio → texto en tiempo real exige compartir la posición del reproductor con la vista de la transcripción, lo que solo se observa con un reproductor controlable (libVLC, libmpv o el IPC de mpv). Ninguna referencia inspeccionada implementa una vista de transcripción completa sincronizada (búsqueda de ausencia del §4, fila 11).

6. Experimento: multiplexar una pista de audio y subtítulos sin recodificar
---------------------------------------------------------------------------

:Tipo: resultado experimental (§21), aislado, con material sintético. No usa la build gestionada ``win64``.
:Entorno: Linux x86_64; ``ffmpeg version 6.1.1-3ubuntu5`` (``/usr/local/bin/ffmpeg``) y ``ffprobe`` 6.1.1-3ubuntu5 (``/usr/bin/ffprobe``) del sistema. Es una build con ``--enable-gpl``: sirve para demostrar las operaciones, **no** es evidencia de la build LGPL del producto. No se añadió ninguna dependencia.
:Carpeta: ``/tmp/exp141-playback`` (desechable); registro completo en ``experiment.log``.

Procedimiento (órdenes escritas para este experimento):

.. code-block:: sh

   # Material sintético: video de prueba de 5 s con tono de 440 Hz («original»)
   ffmpeg -y -f lavfi -i testsrc=size=320x240:rate=25:duration=5 \
     -f lavfi -i sine=frequency=440:sample_rate=48000:duration=5 \
     -c:v libx264 -preset ultrafast -pix_fmt yuv420p -c:a aac -b:a 96k -shortest original.mp4
   # Pista «generada» en español: tono de 660 Hz
   ffmpeg -y -f lavfi -i sine=frequency=660:sample_rate=48000:duration=5 -c:a aac -b:a 96k dub-es.m4a
   # es.srt y en.vtt: dos eventos cada uno, escritos a mano
   # MKV: video + audio original + audio generado + VTT + SRT, todo con streamcopy
   ffmpeg -y -i original.mp4 -i dub-es.m4a -i en.vtt -i es.srt \
     -map 0:v -map 0:a -map 1:a -map 2:s -map 3:s -c copy \
     -metadata:s:a:0 language=eng -metadata:s:a:1 language=spa \
     -metadata:s:a:1 title="Doblaje generado" \
     -metadata:s:s:0 language=eng -metadata:s:s:1 language=spa \
     -disposition:a:0 default -disposition:a:1 0 out.mkv
   # MP4 con -c copy y SRT (debe fallar), y con -c:s mov_text
   ffmpeg -y -i original.mp4 -i dub-es.m4a -i es.srt -map 0:v -map 0:a -map 1:a -map 2:s \
     -c copy out-copy-fail.mp4
   ffmpeg -y -i original.mp4 -i dub-es.m4a -i en.vtt -i es.srt \
     -map 0:v -map 0:a -map 1:a -map 2:s -map 3:s -c:v copy -c:a copy -c:s mov_text \
     -metadata:s:a:0 language=eng -metadata:s:a:1 language=spa \
     -metadata:s:s:0 language=eng -metadata:s:s:1 language=spa -disposition:a:1 0 out.mp4
   # Comprobación de que no hubo recodificación: hash de los paquetes copiados
   ffmpeg -i <archivo> -map 0:v:0 -c copy -f hash -hash sha256 -
   # Extracción de pista sin decodificar, y preparación de audio para transcripción
   ffmpeg -y -i out.mkv -map 0:a:1 -c copy extracted-spa.mka
   ffmpeg -y -i original.mp4 -map 0:a:0 -ac 1 -ar 16000 -c:a pcm_s16le asr-input.wav

Resultados:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Paso
     - Código de salida
     - Resultado observado
   * - MKV con ``-c copy``
     - 0
     - ``ffprobe``: ``h264``; ``aac`` ``eng`` (``default=1``); ``aac`` ``spa`` «Doblaje generado» (``default=0``); ``webvtt`` ``eng``; ``subrip`` ``spa``
   * - MP4 con ``-c copy`` y SRT
     - 234
     - ``Could not find tag for codec subrip in stream #3, codec not currently supported in container``
   * - MP4 con ``-c:s mov_text``
     - 0
     - ``h264``; ``aac`` ``eng``; ``aac`` ``spa``; dos ``mov_text`` (``eng``, ``spa``). El primer subtítulo quedó con ``default=1`` sin pedirlo
   * - Hash de paquetes
     - 0
     - Video: ``f2a2fa54…fbd8ef`` en ``original.mp4``, ``out.mkv`` y ``out.mp4``. Audio original: ``2702cac7…7356c9`` en los tres. Audio generado: ``36dcd43e…f49e`` en ``dub-es.m4a`` y en la segunda pista de audio de ambas salidas
   * - Extracción ``-c copy`` / WAV 16 kHz mono
     - 0 / 0
     - La primera no decodifica; la segunda decodifica y remuestrea (transformación de audio)
   * - Originales
     - 0
     - ``sha256sum -c``: ``original.mp4``, ``dub-es.m4a``, ``es.srt`` y ``en.vtt`` sin cambios

SHA-256 de los archivos: ``original.mp4`` ``25c3eeb7ad60d929e7c7da71e6344d37b53a177acf9d16b9673833e24a950536``; ``dub-es.m4a`` ``a4fe6f06610f66afc609fbe4978b117155cab9241a11534b79ba6c8c7b25d3ab``; ``es.srt`` ``cd1c08946bfa842e1b386fa70d1944f329125bf8ed99594f5d14315718eb98e0``; ``en.vtt`` ``d2f8264dfea862eb7bd642bad91117134b0b2bc967f2899287a5780f3f80f019``; ``out.mkv`` ``227e82dae4e0c2234be7fef16b39881c575288818c204ba858dcfd4e51859d63``; ``out.mp4`` ``92bbfcca038c13de6cfbf8fd61097e480472639ae8ee75facf69e479dc3ea74e``; ``extracted-spa.mka`` ``9c8f11e7f724a53780de23b9b35eb802d84c36e43b111ea7559b9da48d8d3497``; ``asr-input.wav`` ``77c6a088ccfdb759e8da5b6cd0797ccbb5453d40c945df7ca3ebde1fcd20c9a6``. Los hash de los archivos contenedores pueden variar con otra versión de FFmpeg (metadatos del multiplexor); los de paquetes son los que demuestran la ausencia de recodificación.

Conclusiones acotadas: (1) añadir una pista de audio y subtítulos a un video sin recodificar audio ni video es posible en MKV y MP4; (2) en MP4 los subtítulos de texto deben **convertirse** a ``mov_text`` (lo que coincide con ``movenc.c``, que solo etiqueta ``mov_text`` y TTML para MP4, líneas 9938–9944, y con yt-dlp, ``ffmpeg.py``, 220–221), con pérdida de estilos y posiciones que SRT o ASS pudieran tener (inferencia); MKV acepta SRT y WebVTT tal cual; (3) la extracción de pista es remultiplexación, mientras que preparar audio para un modelo de transcripción exige decodificar. No se comprobó la reproducción de estas salidas en ningún reproductor.

7. Operaciones que necesita el producto (§47)
---------------------------------------------

Las operaciones salen del escenario del §4 de la instrucción y de los flujos de UC-33 a UC-38 (más UC-24 y UC-25). «FFmpeg» indica si la operación necesita FFmpeg o algo equivalente (decodificador, multiplexor); «hoy» es lo que ehangor ya hace en ``37c76d4``.

.. list-table:: Matriz Operación–Tecnología
   :header-rows: 1
   :widths: auto

   * - Operación
     - Origen
     - Tipo (§3)
     - ¿FFmpeg?
     - Alternativas observadas
     - Hoy en ehangor
     - Disposición
   * - Unir video y audio obtenidos por separado
     - §4 paso 1; UC-02
     - Multiplexación (*streamcopy*)
     - Sí (ejecutable, vía yt-dlp)
     - yt-dlp ``FFmpegMergerPP`` con ``-c copy`` (``ffmpeg.py``, 822–829)
     - Implementado: ``ffmpeg_location`` pasado a yt-dlp (``yt_dlp_parameters.py``, 99–100)
     - ALREADY_COVERED (ADR-0005/0018/0038/0039)
   * - Extraer el audio a un archivo
     - UC-02 (solo audio)
     - Remultiplexación o recodificación según el códec pedido
     - Sí
     - ``FFmpegExtractAudio`` con ``preferredcodec: best`` (``yt_dlp_parameters.py``, 18)
     - Implementado
     - ALREADY_COVERED
   * - Leer pistas, idiomas y duración
     - UC-33 E3; UC-38 A2 (validar pistas)
     - Análisis del contenedor
     - ``ffprobe`` o biblioteca de demultiplexación
     - ``ffprobe`` (§6); libVLC y mpv lo hacen internamente
     - ``ffprobe`` solo se localiza y se versiona (``FfmpegInstallation.ffprobe_version``)
     - EXTENDS_EXISTING: UC-33 E3, UC-38 A2
   * - Preparar audio para transcribir (PCM, mono, frecuencia del modelo)
     - §4 paso 4; UC-33 paso 4
     - Decodificación + transformación de audio
     - Sí, o un decodificador de la plataforma (IN: en Android y iOS existen decodificadores del sistema; no se investigaron aquí)
     - §6: ``-ac 1 -ar 16000 pcm_s16le``. La build gestionada tiene ``--disable-whisper`` (lectura estática): su filtro de transcripción no está disponible y no se propone
     - Ausente
     - NEW_CANDIDATE como operación preparatoria de UC-33; la autoridad de la inferencia es la Parte XIII
   * - Transcribir, traducir, resumir
     - §4 pasos 4–7, 15; UC-33 a UC-35
     - Inferencia sobre texto o PCM
     - **No**
     - —
     - Ausente
     - NOT_APPLICABLE para FFmpeg
   * - Generar y ajustar subtítulos (SRT, VTT)
     - §4 paso 9; UC-36 pasos 3–4, A2–A5
     - Escritura de texto
     - **No**
     - Archivos de texto; UC-36 los escribe con escritura atómica
     - Ausente
     - NOT_APPLICABLE para FFmpeg
   * - Convertir subtítulos entre formatos de texto
     - UC-24 A3; UC-36 A5
     - Conversión de texto
     - No necesariamente; hoy UC-24 A3 la delega en FFmpeg
     - yt-dlp ``FFmpegSubtitlesConvertorPP`` (``ffmpeg.py``, 939); Seal ``--convert-subs ass|srt|vtt|lrc`` (``DownloadUtil.kt``, 469–474)
     - Ausente (UC-24 A3 propuesto)
     - EXTENDS_EXISTING: UC-24 A3, UC-36 A5
   * - Sintetizar voz
     - §4 paso 10; UC-37 pasos 3–4
     - Inferencia
     - **No**
     - —
     - Ausente
     - NOT_APPLICABLE para FFmpeg
   * - Componer y guardar la voz generada
     - UC-37 paso 5
     - Concatenación + codificación de audio (o PCM sin codificar)
     - Solo si se codifica (AAC, Opus); WAV se escribe sin FFmpeg (IN)
     - Codificadores de audio de FFmpeg (``libopus``, ``libmp3lame`` en la build gestionada, según el manifiesto)
     - Ausente
     - EXTENDS_EXISTING: UC-37
   * - Ajustar la voz a la duración del segmento
     - UC-37 A2
     - Transformación de audio (tempo)
     - Sí, o el motor de síntesis
     - ``librubberband`` está **desactivada** en la build gestionada y es GPL según ``LICENSE.md`` de FFmpeg (líneas 85–98); el filtro ``atempo`` es parte de ``libavfilter`` (IN: no se verificó en el árbol)
     - Ausente
     - DEFERRED; restricción de licencia (PB-17)
   * - Mezclar voz y fondo
     - UC-38 paso 5, A4
     - Transformación de audio + codificación
     - Sí (filtros y codificador)
     - —
     - Ausente
     - EXTENDS_EXISTING: UC-38
   * - Añadir la pista de voz al video original
     - §4 paso 11; UC-38 paso 6
     - Multiplexación (*streamcopy* del video)
     - Sí (multiplexor)
     - §6
     - Ausente
     - EXTENDS_EXISTING: UC-38
   * - Incorporar subtítulos como pista seleccionable
     - UC-36 A6
     - Multiplexación; en MP4 conversión a ``mov_text``
     - Sí
     - §6; yt-dlp ``FFmpegEmbedSubtitlePP``
     - Ausente
     - EXTENDS_EXISTING: UC-36 A6
   * - Quemar subtítulos en la imagen
     - Ninguno explícito (UC-36 A6 es ambiguo)
     - Transformación de video + codificación
     - Sí, y un codificador de video
     - Jellyfin ``SubtitleDeliveryMethod.Encode`` «Burn the subtitles in the video track». La build gestionada tiene ``--enable-libass`` y no tiene ``libx264`` ni ``libx265``; contiene ``libopenh264`` (manifiesto) y nombres de codificadores por hardware (§8)
     - Ausente
     - CONFLICT de interpretación en UC-36 A6 (PB-14)
   * - Exportar con varias pistas y capítulos
     - §4 paso 15; UC-38 A5; UC-35 A2
     - Multiplexación
     - Sí
     - §6; Seal ``--embed-chapters`` (``DownloadUtil.kt``, 484)
     - Ausente
     - EXTENDS_EXISTING: UC-38 A5
   * - Cambiar de contenedor
     - UC-02; UC-38 A5
     - Remultiplexación
     - Sí
     - yt-dlp ``FFmpegVideoRemuxerPP`` (``ffmpeg.py``, 573); Seal ``--remux-video mkv`` (``DownloadUtil.kt``, 478)
     - Expuesto por yt-dlp; no cualificado en ehangor
     - EXTENDS_EXISTING: UC-02
   * - Reproducir
     - §4 pasos 3, 11–14
     - Reproducción
     - No el ejecutable; los reproductores usan las **bibliotecas** de FFmpeg: mpv depende de ``libavcodec``, ``libavfilter`` y ``libavformat`` (``meson.build``, 23–25); VLC tiene el módulo ``modules/codec/avcodec``
     - Aplicación externa (UC-25 A7), libVLC o libmpv (§4)
     - Abrir con otra aplicación: propuesto en UC-25 A7
     - DEFERRED: C19 (§10)
   * - Cambiar de pista, idioma y posición
     - §4 pasos 11–13
     - Reproducción
     - No
     - §4, filas 4–8
     - Ausente
     - DEFERRED: C19
   * - Mostrar transcripción sincronizada y navegar
     - §4 pasos 8, 13–14
     - Presentación de texto + control del reproductor
     - No
     - §5
     - Ausente
     - NEW_CANDIDATE (§10)
   * - Conservar el original
     - §4 paso 2
     - Política de escritura
     - No
     - §6
     - BR-52, BR-53; ADR-0033
     - ALREADY_COVERED

7.1 Ejecutable, bibliotecas e integración nativa
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Modalidad
     - Evidencia
     - Consecuencias observadas
   * - Ejecutable ``ffmpeg``/``ffprobe`` en proceso separado
     - ehangor: ``FfmpegInstallation.ffmpeg_location`` es lo que recibe yt-dlp (``ffmpeg_locator.py``, 18–33); orden ``CONFIGURED`` → ``MANAGED`` → ``SYSTEM_PATH``; solo ``MANAGED`` es ``is_validated``. Seal empaqueta un FFmpeg para Android a través de ``youtubedl-android`` (``gradle/libs.versions.toml``, 108 y 144)
     - Aislamiento de fallos y de licencia (las DLL compartidas se pueden sustituir, ``SOURCE.md``); interfaz por argumentos y códigos de salida; ADR-0039 fija la ubicación en los datos del usuario, que esta investigación **preserva**
   * - Bibliotecas ``libav*`` enlazadas
     - mpv (``meson.build``, 23–25); VLC (``modules/codec/avcodec``); la build gestionada trae ``avcodec-63.dll``, ``avformat-63.dll``, ``avfilter-12.dll`` y otras, pero no ``include/`` ni ``lib/`` (ADR-0018)
     - Control fino (posición, pistas, eventos); obligaciones LGPL de enlace dinámico; la build gestionada no sirve tal cual para enlazar (sin cabeceras ni bibliotecas de importación)
   * - Reproductor como biblioteca (libVLC, libmpv)
     - libVLC LGPL (VLC ``README.md``, 25); LibVLCSharp LGPL 2.1; mpv LGPL solo con ``-Dgpl=false``
     - Resuelve reproducción, pistas externas y subtítulos dobles sin tocar FFmpeg directamente; trae su propio FFmpeg
   * - APIs multimedia de la plataforma (Android, iOS)
     - No investigadas en esta asignación
     - Investigación pendiente (§12); no se afirma su cobertura

7.2 Licencias por componente
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Componente
     - Licencia observada
     - Evidencia
     - Observación
   * - Build gestionada de ehangor (``n9.0.2-39-g7adfbe40dc-win64-lgpl-shared``)
     - LGPL v3 o posterior
     - ``third_party/ffmpeg/SOURCE.md``; lectura estática del 2026-11-29 de ``avutil-61.dll`` (SHA-256 ``cb50cdee…8d09``, igual al manifiesto): ``--enable-version3``, sin ``--enable-gpl`` ni ``--enable-nonfree``
     - La adecuación comercial y los derechos sobre códecs siguen sin cualificar (ADR-0038)
   * - FFmpeg (fuente)
     - LGPL 2.1+; GPL 2+ con ``--enable-gpl``; v3 con ``--enable-version3``; no redistribuible con ``--enable-nonfree``
     - ``LICENSE.md``
     - Bibliotecas GPL externas: ``libx264``, ``libx265``, ``librubberband``, ``libvidstab``, ``frei0r`` y otras (85–98)
   * - FFmpeg del sistema usado en el §6
     - GPL (``--enable-gpl``)
     - Línea de configuración de ``ffmpeg -version``
     - Solo experimento; no es componente del producto
   * - libVLC / aplicación VLC
     - LGPLv2+ / GPLv2+
     - VLC ``README.md``, 22–25
     - —
   * - vlc-android / vlc-ios
     - GPLv2 / GPLv2+ y MPLv2
     - ``COPYING`` de cada uno
     - Aplicaciones: referencia de comportamiento, no de código
   * - LibVLCSharp
     - LGPL 2.1
     - ``LICENSE``
     - —
   * - mpv / libmpv
     - GPLv2+ por omisión; LGPLv2.1+ con ``-Dgpl=false``
     - ``Copyright``
     - El interruptor «does not in itself create a LGPLv2.1+ license grant»
   * - Kodi / Jellyfin / Seal
     - GPL-2.0-or-later / GPLv2 / GPLv3
     - ``LICENSE.md`` / ``LICENSE`` / ``LICENSE``
     - Referencias de comportamiento
   * - yt-dlp
     - Unlicense
     - ``LICENSE``
     - Ya es dependencia de ehangor
   * - Opal (candidato)
     - ``LicenseRef-NO-AI-1.0`` sobre todo el repositorio, además de GPL-3.0-or-later, GFDL-1.3-or-later y CC-BY-SA-4.0 por rutas
     - ``REUSE.toml``; ``LICENSES/LicenseRef-NO-AI-1.0.txt``
     - Prohíbe el entrenamiento de IA y la minería de textos y datos (PB-23)
   * - Contenido multimedia, voces y resultados generados
     - Fuera del alcance de esta investigación
     - —
     - Ver las investigaciones de voz y doblaje de la 1.4.1

8. Aceleración multimedia (§48)
-------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Tecnología
     - Plataforma y operación
     - Evidencia
     - Pertinencia para ehangor
   * - VA-API
     - Linux; decodificación y codificación de video
     - FFmpeg ``-hwaccel vaapi`` (``doc/ffmpeg.texi``, 2141) y ``hevc_vaapi_encoder_deps`` (``configure``, 3669); VLC ``modules/hw/vaapi``; Jellyfin ``HardwareAccelerationType.vaapi``; build gestionada con ``--enable-vaapi`` (lectura estática)
     - Solo reproducción de video o transformación de video. **No obligatoria**
   * - VideoToolbox
     - macOS, iOS; decodificación y codificación
     - FFmpeg ``-hwaccel videotoolbox`` (2154); Jellyfin ``videotoolbox``
     - Ídem; macOS no es plataforma objetivo (ADR-0039)
   * - MediaCodec
     - Android; decodificación y codificación
     - FFmpeg ``h264_mediacodec_encoder_deps`` (``configure``, 3630)
     - Reproducción en Android; no se investigó en vlc-android en esta asignación
   * - Quick Sync (QSV, libvpl)
     - Intel; decodificación y codificación
     - FFmpeg ``-hwaccel qsv`` (2144), ``av1_qsv_encoder_deps="libvpl"`` (3615); Jellyfin ``qsv``; build gestionada con ``--enable-libvpl`` y nombres ``h264_qsv``, ``hevc_qsv``, ``av1_qsv`` en ``avcodec-63.dll``
     - Ídem
   * - NVENC / NVDEC
     - NVIDIA; codificación / decodificación
     - FFmpeg ``h264_nvenc_encoder_deps="nvenc"`` (3634); VLC ``modules/hw/nvdec``; Jellyfin ``nvenc``; build gestionada con ``--enable-ffnvcodec`` y ``--enable-cuda-llvm``
     - Ídem
   * - AMF
     - AMD; codificación
     - FFmpeg ``h264_amf_encoder_deps="amf"`` (3623); VLC ``modules/hw/amf``; Jellyfin ``amf``; build gestionada con ``--enable-amf``
     - Ídem
   * - Otros (D3D11VA, DXVA2, D3D12VA, Vulkan, Media Foundation, V4L2 M2M, RKMPP)
     - Windows, multiplataforma, Linux embebido
     - FFmpeg (1923–1926, 2073); VLC ``modules/hw/d3d11``, ``d3d9``; Jellyfin ``v4l2m2m``, ``rkmpp``; nombres ``*_d3d12va``, ``*_mf``, ``*_vulkan`` en ``avcodec-63.dll``
     - Ídem

La presencia de una opción de construcción o de un nombre de codificador en un binario (lectura estática con ``strings``, sin ejecutar) **no demuestra** que funcione en un equipo concreto: depende del controlador y del hardware.

Qué operaciones del §7 se benefician: la **reproducción** de video (decodificación, sobre todo en móviles, por energía; inferencia) y la **transformación de video** (quemar subtítulos, recodificar). **No** se benefician: multiplexación, remultiplexación y extracción (no decodifican, §6), la preparación de audio (el audio no usa estos bloques; inferencia) ni la transcripción, traducción o síntesis de voz, que son inferencia y tienen su propia aceleración (Parte XIII). Ninguna operación necesaria del producto exige aceleración multimedia.

.. list-table:: Conceptos que no deben mezclarse
   :header-rows: 1
   :widths: auto

   * - Concepto
     - Qué es
     - Relación con este documento
   * - Hardware multimedia
     - Bloques fijos de decodificación y codificación de video (en la GPU o el SoC)
     - Lo que exponen VA-API, VideoToolbox, MediaCodec, QSV, NVENC/NVDEC y AMF
   * - CPU
     - Procesador general
     - Basta para multiplexar, remultiplexar y procesar audio (§6 corrió sin aceleración)
   * - GPU de propósito general
     - Cómputo paralelo (CUDA, Vulkan, Metal, OpenCL)
     - Aceleración de **inferencia** y de algunos filtros; distinta de los bloques de códec aunque estén en el mismo chip
   * - NPU
     - Acelerador de redes neuronales
     - Solo inferencia; ninguna operación multimedia del §7 la usa
   * - Backend de inferencia
     - Implementación de cómputo de un runtime (CPU, CUDA, Metal, Vulkan, NNAPI…)
     - Fuera de este documento (Parte XIII)
   * - Códec
     - Formato de compresión y su implementación (H.264, AAC, Opus)
     - Lo que decodifica, codifica o copia el §3
   * - Runtime
     - Entorno que ejecuta modelos o código (ONNX Runtime, llama.cpp…)
     - No interviene en multiplexación ni reproducción

9. Formatos por finalidad (§43)
-------------------------------

Independiente del estándar RST de la documentación interna. «Sí/No» se basa en la evidencia citada; donde solo hay conocimiento general del formato se marca como inferencia (IN).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Formato
     - Finalidad
     - Conserva
     - Interoperabilidad y límites
     - Evidencia
   * - MKV (Matroska)
     - Medio con varias pistas de audio y subtítulos
     - Varias pistas, idioma y título por pista, pista predeterminada; subtítulos SRT, WebVTT y ASS sin convertir; capítulos
     - Contenedor de destino natural para «original + doblajes + subtítulos»
     - §6; ``matroskaenc.c`` (WebVTT 1957–2151, ASS por omisión 3775); Seal ``--merge-output-format mkv``
   * - MP4
     - Medio con varias pistas, máxima compatibilidad
     - Varias pistas de audio con idioma; subtítulos solo ``mov_text`` o TTML
     - SRT o WebVTT exigen conversión a ``mov_text`` (pierde estilos, IN); ASS «cannot be properly embedded» (yt-dlp, ``ffmpeg.py``, 630–632)
     - §6; ``movenc.c``, 9938–9944
   * - WebM
     - Medio web (VP9/AV1, Opus)
     - Solo subtítulos WebVTT
     - yt-dlp: «Only WebVTT subtitles can be embedded in webm files»
     - ``ffmpeg.py``, 626–629
   * - M4A
     - Audio AAC suelto; pista de voz generada
     - Audio con metadatos
     - Se multiplexa con *streamcopy* en MKV y MP4 (§6)
     - §6
   * - WAV
     - PCM sin pérdida; entrada de transcripción; intermedio de síntesis
     - Muestras exactas; sin pistas de texto
     - Tamaño grande; se escribe sin códec (IN)
     - §6 (``pcm_s16le``)
   * - FLAC
     - Audio sin pérdida comprimido; archivo de la voz generada
     - Muestras exactas; etiquetas
     - Requiere codificador (sin pérdida)
     - IN; no ensayado
   * - TXT
     - Transcripción o traducción para leer
     - Solo texto
     - Pierde marcas de tiempo, hablantes y segmentos
     - UC-33 A8 («como texto»)
   * - JSON
     - Transcripción estructurada; intercambio entre herramientas
     - Segmentos, marcas de tiempo, idioma, hablantes, procedencia (lo que defina el esquema)
     - Sin esquema estándar de transcripción observado; yt-dlp: «JSON subtitles cannot be embedded»
     - ``ffmpeg.py``, 620–621; UC-33 paso 6
   * - SRT
     - Subtítulos
     - Marcas de tiempo y texto; sin idioma en el archivo (se lleva en el nombre o en la pista)
     - El más compatible; MKV sí, MP4 no sin convertir
     - §6; UC-36 («SRT y WebVTT tienen evidencia en las referencias»)
   * - WebVTT
     - Subtítulos web
     - Marcas de tiempo, estilos, etiqueta de voz ``<v>`` (hablante)
     - VLC interpreta ``<v>`` para dar estilo (``subsvtt.c``, 760 y 1448); WebM y MKV lo aceptan
     - §6; código de VLC
   * - ASS/SSA
     - Subtítulos con estilos y posiciones
     - Estilos, posiciones, campo de nombre por evento (IN)
     - mpv quita los estilos del subtítulo secundario; MP4 no lo admite bien
     - mpv ``options.rst``, 2550–2570; yt-dlp
   * - TTML
     - Subtítulos XML (difusión, MP4)
     - Estilos, regiones, idioma, agente (IN)
     - MP4 lo admite (``movenc.c``, 9943–9944)
     - Código de FFmpeg; VLC ``modules/codec/ttml``
   * - LRC
     - Letras sincronizadas para audio
     - Marcas de tiempo por línea
     - Ofrecido por Seal como conversión
     - ``DownloadUtil.kt``, 473
   * - CSV
     - Glosarios, tablas de segmentos para revisar en hoja de cálculo
     - Columnas (inicio, fin, original, traducción)
     - Sin estilos ni jerarquía
     - IN
   * - Markdown
     - Notas, resúmenes, documentos bilingües legibles
     - Estructura ligera, enlaces; marcas de tiempo como texto
     - Muy interoperable; formato de **exportación**, no de documentación interna
     - IN
   * - RST
     - Exportación a proyectos Sphinx
     - Estructura, tablas, referencias
     - Útil para un público técnico; no se impone
     - IN
   * - PDF
     - Lectura e impresión de transcripciones, resúmenes y glosarios
     - Presentación fija
     - No editable; no reutilizable como datos
     - IN
   * - M3U
     - Listas de reproducción de resultados
     - Rutas
     - Ya propuesto (UC-25 A10)
     - Afirmación del proyecto
   * - MKA
     - Solo audio con varias pistas
     - Varias pistas de audio con idioma
     - Extracción con *streamcopy* (§6)
     - §6; yt-dlp ``SUPPORTED_EXTS``

Ningún formato cubre todas las finalidades: subtítulos (SRT/VTT/ASS/TTML) para reproducción, JSON para conservar estructura y procedencia, TXT/Markdown/PDF para lectura, MKV para reunir pistas. Coincide con UC-36 A5: «no hay un formato único impuesto».

10. Contraste con C19 y NEED-04 a NEED-07 (§35)
-----------------------------------------------

C19 «Reproducción y consulta integradas» es candidata, sin caso de uso, sin requisito de negocio y sin necesidad propia; su contrato propone «valorar si atiende NEED-06 o NEED-04» (:doc:`capacidades </analysis/capabilities>`, §1 y §3). La visión registra la misma tensión.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Necesidad
     - Relación con el consumo multilingüe
     - Evaluación (inferencia del investigador)
   * - NEED-04 (organizar, localizar y recuperar)
     - Localizar un momento del contenido desde su transcripción es una forma de «localizar y recuperar»
     - Parcial: cubre la navegación texto → medio (§4, fila 12), no la reproducción
   * - NEED-05 (obtener información derivada)
     - Transcripciones, traducciones, subtítulos y voz son información derivada; consumirlas junto al medio es su aprovechamiento
     - La más directa: el escenario §4 (pasos 8, 11–14) es el uso de los resultados de UC-33 a UC-38
   * - NEED-06 (no repartir actividades entre aplicaciones; hipótesis)
     - Abrir un reproductor externo por cada idioma o subtítulo es fragmentación
     - Justifica la integración solo si se confirma la hipótesis
   * - NEED-07 (control de recursos y privacidad)
     - Reproducción local sin servicios; aceleración opcional
     - Restricción, no motivo: el consumo multilingüe no exige aceleración ni red (§8)

Lo que el Usuario necesita, según el escenario del §4 y lo observado, es **consumir y comprender**: elegir la pista de audio y los subtítulos por idioma, verlos a la vez si quiere, volver a donde estaba, y moverse entre el texto y el medio. Eso se descompone en tres alternativas que no se deciden aquí:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Alternativa
     - Cubre (§4 de esta investigación)
     - Requiere
     - No cubre
   * - A. Resultados interoperables + reproductor externo
     - 1, 2 (con reproductores que admitan pistas externas), 3 (multiplexado), 4–10 (los da el reproductor del Usuario), 14–16
     - Multiplexación sin recodificar (§6) y archivos de subtítulos; UC-25 A7 (abrir con otra aplicación)
     - 11 y 13; 12 solo si el reproductor acepta una posición inicial
   * - B. Consulta de la transcripción con salto al reproductor externo
     - A más 11 y 12
     - Vista de transcripción del producto; abrir el reproductor en una posición (mpv ``--start``)
     - 13 en tiempo real
   * - C. Reproducción integrada controlable
     - Las 16
     - Un reproductor como biblioteca (libVLC, libmpv u otro); persistencia del estado de consumo (§4, fila 8)
     - —

Inferencia: la alternativa A no necesita C19 y ya encaja en UC-36 A6, UC-38 y UC-25 A7; B y C son las que dan contenido a C19 como «consumo y consulta multilingüe sincronizados» y no como «reproductor». La elección corresponde al Responsable (§12).

11. Hallazgos
-------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - ID
     - Hallazgo
     - Evidencia (§21)
     - Disposición (§134)
     - Autoridad afectada
   * - PB-01
     - Añadir una pista de audio y subtítulos a un video se hace sin recodificar audio ni video, en MKV y en MP4
     - Resultado experimental (§6)
     - EXTENDS_EXISTING
     - UC-38 paso 6, UC-36 A6; escenario §4 paso 20
   * - PB-02
     - En MP4 los subtítulos de texto requieren conversión a ``mov_text``; ``-c copy`` falla con código 234
     - Resultado experimental; observación de código (``movenc.c``; yt-dlp ``ffmpeg.py``, 220–221)
     - NEW_CANDIDATE (restricción de formato)
     - UC-36 A5–A6
   * - PB-03
     - Los reproductores de referencia reproducen pistas externas de audio y subtítulo sin multiplexar
     - Observación de código (VLC, libVLC, LibVLCSharp, vlc-ios, Kodi) y documental (mpv)
     - NEW_CANDIDATE
     - C19
   * - PB-04
     - VLC permite dos subtítulos simultáneos y mpv un subtítulo secundario sin estilos
     - Observación de código (``vlc_player.h``, 1373–1384) y documental (mpv, 2550–2570)
     - NEW_CANDIDATE
     - C19; escenario §4 paso 8
   * - PB-05
     - El idioma preferido de audio y subtítulos es una preferencia del reproductor en las cuatro aplicaciones inspeccionadas
     - Observación de código (VLC, vlc-android, Kodi) y documental (mpv)
     - NEW_CANDIDATE
     - C19; UC-20 por cualificar
   * - PB-06
     - Kodi conserva la posición al cambiar de pista de audio buscando el tiempo actual en modo preciso
     - Observación de código (``VideoPlayer.cpp``, 3516–3561)
     - EXTENDS_EXISTING
     - C19; escenario §4 paso 12
   * - PB-07
     - VLC, mpv, vlc-android y vlc-ios guardan por contenido la posición y la pista elegida; en vlc-android la pista guardada prevalece sobre el idioma preferido
     - Observación de código
     - NEW_CANDIDATE
     - Modelo conceptual (estado de consumo: ausente); N59
   * - PB-08
     - vlc-android persiste por medio las pistas externas añadidas y tiene prueba de ese repositorio
     - Observación de código; comportamiento cubierto por prueba existente no ejecutada (``SlaveRepositoryTest.kt``)
     - NEW_CANDIDATE
     - DC-11 Resultado derivado (asociación pista–contenido)
   * - PB-09
     - Ningún reproductor inspeccionado ofrece vista de transcripción; mpv expone el texto y el inicio del subtítulo actual y salta entre eventos
     - Búsqueda de ausencia; observación documental (mpv ``input.rst``)
     - NEW_CANDIDATE
     - C19; escenario §4 pasos 13–14
   * - PB-10
     - La navegación texto → medio no exige reproductor integrado; medio → texto en tiempo real sí exige un reproductor controlable
     - Inferencia del investigador sobre PB-09 y §5
     - NEW_CANDIDATE
     - C19 (alternativas B y C)
   * - PB-11
     - Ni transcripción, ni traducción, ni resumen, ni generación de subtítulos, ni síntesis de voz requieren FFmpeg; sí lo requieren preparar audio, mezclar, multiplexar y codificar
     - Evaluación de aplicabilidad sobre §7
     - EXTENDS_EXISTING
     - UC-33 a UC-38; ADR-0039 (sin cambio)
   * - PB-12
     - Preparar audio para transcribir es decodificación y transformación de audio, no extracción: UC-33 paso 4 dice «extrae»
     - Resultado experimental (§6); afirmación del proyecto (UC-33)
     - EXTENDS_EXISTING
     - UC-33 paso 4 (precisión de redacción)
   * - PB-13
     - Los reproductores usan las bibliotecas de FFmpeg, no el ejecutable; ehangor usa el ejecutable a través de yt-dlp
     - Observación de código (mpv ``meson.build``; VLC ``modules/codec/avcodec``; ``ffmpeg_locator.py``)
     - ALREADY_COVERED (ADR-0005/0039 para el ejecutable)
     - ADR-0039; C19
   * - PB-14
     - UC-36 A6 «incorporar a un medio» no distingue pista seleccionable (multiplexar) de subtítulos quemados (recodificar video); Jellyfin los separa (``Embed`` frente a ``Encode``)
     - Observación de código (``SubtitleDeliveryMethod.cs``); afirmación del proyecto (UC-36)
     - CONFLICT (ambigüedad)
     - UC-36 A6
   * - PB-15
     - yt-dlp incrusta subtítulos reemplazando el archivo original en su sitio
     - Observación de código (``ffmpeg.py``, 653–656)
     - CONFLICT con BR-52/BR-53 si se reutiliza ``--embed-subs`` sobre un resultado reclamado
     - BR-52, BR-53; UC-36 A6
   * - PB-16
     - La build gestionada contiene opciones y nombres de codificadores por hardware (AMF, NVENC, QSV, VA-API, Vulkan, Media Foundation, D3D12VA), ``libass`` y ``--disable-whisper``, y no contiene ``libx264`` ni ``libx265``
     - Observación de código por lectura estática de binarios (no ejecutados)
     - UNVERIFIED (funcionamiento)
     - ADR-0018 (sin cambio)
   * - PB-17
     - ``librubberband`` (cambio de tempo de calidad) es GPL y está desactivada en la build gestionada
     - Observación documental (``LICENSE.md``); lectura estática
     - DEFERRED
     - UC-37 A2; ADR-0018
   * - PB-18
     - Ninguna operación necesaria exige aceleración multimedia; solo la reproducción y la transformación de video se benefician
     - Evaluación de aplicabilidad (§8)
     - ALREADY_COVERED por la instrucción (§48)
     - NEED-07; Parte XIII (inferencia)
   * - PB-19
     - Ningún formato cubre todas las finalidades; MKV es el único contenedor ensayado que acepta SRT y WebVTT sin conversión
     - Resultado experimental; observación de código
     - EXTENDS_EXISTING
     - UC-36 A5, UC-33 A8, UC-38 A5
   * - PB-20
     - El consumo multilingüe atiende sobre todo NEED-05 y, como hipótesis, NEED-06; NEED-04 solo en la navegación texto → medio
     - Evaluación de aplicabilidad (§10)
     - EXTENDS_EXISTING
     - C19; NEED-04 a NEED-06
   * - PB-21
     - El análisis de requisitos marca N58 y N59 como «pendiente D-23», mientras D-23 figura «resuelta en la instrucción 2.6.0»
     - Afirmación del proyecto (:doc:`análisis de requisitos </requirements/requirements-analysis>`, filas N58–N59 y D-23)
     - CONFLICT (documental)
     - Análisis de requisitos §15
   * - PB-22
     - Jellyfin clasifica la entrega en reproducción directa, remultiplexación y transcodificación; útil como vocabulario, no como mecanismo (servidor de streaming)
     - Observación de código (``PlayMethod.cs``)
     - NOT_APPLICABLE como mecanismo
     - —
   * - PB-23
     - El candidato Opal declara una adición «NO-AI» que prohíbe el entrenamiento de IA y la minería de textos y datos; no se inspeccionó su código más allá de README, ``REUSE.toml`` y licencias, y su identidad con el «Opal» de la instrucción no está verificada
     - Observación documental (``REUSE.toml``, ``LICENSES/LicenseRef-NO-AI-1.0.txt``)
     - UNVERIFIED
     - Inventario de referencias
   * - PB-24
     - Kodi oculta los subtítulos del idioma que se escucha salvo los forzados
     - Observación de código (``VideoPlayer.cpp``, 195–230)
     - DEFERRED
     - C19 (regla de preferencia)

11.1 Aplicabilidad de los hallazgos principales (§22)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - PB-01 (multiplexar sin recodificar)
     - PB-03/PB-04 (pistas externas y subtítulos dobles)
     - PB-10 (navegación sincronizada)
   * - Problema
     - Ofrecer el doblaje y los subtítulos sin degradar ni alterar el original
     - Consumir la voz generada y dos idiomas de texto sin crear archivos nuevos
     - Moverse entre transcripción y medio
   * - Actor
     - User (SH-01)
     - User (SH-01)
     - User (SH-01)
   * - Capacidad
     - Componer outputs multilingües (C16)
     - Consumo multilingüe (C19 candidata)
     - Consulta sincronizada (C19 candidata)
   * - Mecanismo
     - *Streamcopy* con ``-map`` y metadatos por pista
     - Medios asociados de libVLC; ``--audio-file`` y ``--secondary-sid`` de mpv
     - Búsqueda por tiempo; posición actual del reproductor
   * - Evidencia
     - Resultado experimental
     - Observación de código y documental
     - Inferencia sobre observación documental
   * - Alternativas
     - Recodificar (innecesario)
     - Multiplexar (PB-01)
     - Reproductor externo con posición inicial (alternativa B)
   * - Ventajas
     - Sin pérdida; rápido; original intacto
     - Sin escritura; reversible
     - Aprovecha transcripciones ya existentes
   * - Restricciones
     - MP4 exige ``mov_text`` (PB-02); políticas de BR-52/BR-53
     - Requiere un reproductor que lo admita; licencias LGPL/GPL de cada biblioteca
     - Medio → texto exige reproductor controlable
   * - Aplicabilidad
     - Alta
     - Media, condicionada a C19
     - Media, condicionada a C19
   * - Cobertura
     - UC-36 A6, UC-38 paso 6
     - Ninguna
     - Ninguna
   * - Disposición
     - EXTENDS_EXISTING
     - NEW_CANDIDATE
     - NEW_CANDIDATE
   * - Trazabilidad
     - NEED-05 → C16 → UC-36, UC-38
     - NEED-05 (NEED-06 hipótesis) → C19 → sin UC
     - NEED-05, NEED-04 → C19 → sin UC

12. Lo que no se adapta, decisiones pendientes e investigación restante
-----------------------------------------------------------------------

**No se adapta (NOT_APPLICABLE):** la transcodificación en servidor y la entrega HLS de Jellyfin; la navegación de DVD y Blu-ray de Kodi; el servidor de acceso remoto de vlc-android; la aceleración multimedia como requisito; VA-API como dependencia; quemar subtítulos por omisión; el filtro de transcripción de FFmpeg (desactivado en la build y ajeno a la decisión de modelos); imitar la interfaz de cualquier reproductor.

**Decisiones del Responsable** (no se toman aquí):

1. Si el consumo multilingüe se atiende con resultados interoperables (alternativa A), con consulta y salto al reproductor externo (B) o con reproducción integrada (C), y con qué necesidad se justifica C19.
2. Si UC-36 A6 significa pista seleccionable, subtítulos quemados o ambas (PB-14).
3. Si el estado de consumo (posición, pista y subtítulos elegidos) forma parte del dominio (PB-07).
4. Si se admite modificar un resultado reclamado al incrustar subtítulos o se exige siempre un output nuevo cuando se reutilicen postprocesadores de yt-dlp (PB-15).
5. Cómo identificar el «Opal» de la instrucción y si su adición «NO-AI» permite investigarlo (PB-23).

**Investigación pendiente:** APIs multimedia de Android e iOS como alternativa a FFmpeg para decodificar y multiplexar; comprobación en Windows con la build gestionada de las operaciones del §6 (campaña de Windows); reproducción real de las salidas del §6 en VLC y mpv; derechos sobre códecs y adecuación comercial de la build (pendiente de ADR-0038); presencia de ``atempo`` y ``amix`` en la build gestionada; el contrato de pistas de libmpv (``DOCS/man/libmpv.rst``, no leído).

13. Propuestas para autoridades compartidas
-------------------------------------------

No se modificó ninguna autoridad compartida. Propuestas concretas:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Autoridad
     - Propuesta
     - Fundamento
   * - :doc:`Capacidades </analysis/capabilities>`, C19
     - Reformular el contrato como «consumo y consulta multilingüe sincronizados» con necesidad NEED-05 (y NEED-06 como hipótesis), y registrar las alternativas A, B y C del §10 sin elegir
     - PB-03, PB-09, PB-10, PB-20
   * - :doc:`Interesados y necesidades </business/stakeholders-and-needs>`
     - No crear necesidad nueva: el consumo multilingüe es aprovechamiento de NEED-05; registrar la relación con C19 como propuesta pendiente de validación. *Superada por la coordinación: el Responsable declaró la necesidad y se registró NEED-13 (``d4a19db``).*
     - PB-20
   * - :doc:`UC-36 </requirements/use-cases/uc-36-generate-subtitles>` A6
     - Distinguir «incorporar como pista» (multiplexación) de «quemar en la imagen» (recodificación de video); añadir la restricción de MP4 (``mov_text``)
     - PB-02, PB-14
   * - :doc:`UC-33 </requirements/use-cases/uc-33-transcribe-media>` paso 4
     - Precisar que preparar la entrada es decodificar y transformar el audio, no solo extraerlo
     - PB-12
   * - :doc:`Modelo conceptual </analysis/domain-model>`
     - Evaluar como candidato el estado de consumo por contenido (posición, pista de audio y subtítulos elegidos) y la asociación de una pista derivada con su contenido (DC-11)
     - PB-07, PB-08
   * - :doc:`Análisis de requisitos </requirements/requirements-analysis>`
     - Reconciliar el estado de N58 y N59 con D-23
     - PB-21
   * - :doc:`Inventario de referencias </knowledge-base/research/reference-inventory>`
     - Añadir VLC, VLC iOS, mpv, FFmpeg, Kodi, Jellyfin y el candidato Opal con la identidad del §2; actualizar vlc-android y LibVLCSharp con esta investigación
     - §2
   * - Riesgos
     - Candidato: pérdida de estilos o rechazo de subtítulos al elegir MP4 como contenedor de exportación; candidato: obligaciones GPL si se activaran ``librubberband``, ``libx264`` o ``libx265`` en una build del producto
     - PB-02, PB-17
