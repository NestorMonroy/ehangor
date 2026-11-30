# Hallazgos — agente playback (ehangor 1.4.1, Parte VIII §46–§48, §43, §44, §35)

Worktree: /tmp/w141-playback, rama ws/playback desde research/multimedia-and-local-inference (37c76d4).
Producto previsto: doc/knowledge-base/research/multimedia-playback-analysis.rst

## Referencias (identidad)
Existentes:
- vlc-android: /tmp/vlc-android master 17fbcc953672310797009931f5945fe4dfaf8c2c (2026-11-26), clon completo, GPLv2 (COPYING). Investigación previa vlc-android-android-17.rst (solo Android 17; no pistas).
- libvlcsharp: /tmp/libvlcsharp 3.x dca4f533f705cc6de60874f3976b6a7939ac8d55 (2026-11-03), LGPL 2.1. Previa libvlcsharp-android-17.rst.
- Seal: /tmp/Seal main 5a4f5fb920e668424b4ffffa321d36f269c2e019 (2026-11-25).
- yt-dlp: /tmp/ytdlp-new/yt_dlp-2026.11.23 (sdist, no git; RELEASE_GIT_HEAD 696c0673e9e06bf50514a11e6796644771ce330e).
Adquiridas en /tmp/ref141 (depth 1, blob:none; sparse no-cone en vlc, FFmpeg, xbmc):
- vlc a75e766d82c461f3f5e8be7e91a8a2aaabc200c1 (2026-11-27) master
- vlc-ios f5be42843fee6a8c8e31b78be40c3261b3d75c9f (2026-11-27) master
- mpv 33b4c0511245924df90071f9302c4eb74b0282f8 (2026-11-28) master
- FFmpeg fd87ea0c4c26f2fa6d178c2c9654440a135019ac (2026-11-28) master
- xbmc fd... ver doc: 9fe38e1ee0e96e2c5ea0e4a553a7a9f1721c982e (2026-11-29) master
- jellyfin 51a3e2d462f9417ab9302b07e220b3eceb503143 (2026-11-26) master
- Opal: candidato opal-mediaplayer (SailfishOS QML) https://codeberg.org/opal-sfos/opal-mediaplayer = github Pretty-SFOS/opal-mediaplayer (mismo HEAD eaf4ef12966c1153872ecb2dc559035a7907c366, 2026-07-21). La instrucción solo dice "Opal": NO verificado que sea el proyecto que pretendía.

## Estado
- [x] contexto ehangor: C19, NEED-04..07, UC-33..38, UC-24 A3, UC-25 A7, ADR-0005/0018/0038/0039, manifiesto ffmpeg
- [x] investigación por referencia
- [x] experimento ffmpeg
- [x] documento doc/knowledge-base/research/multimedia-playback-analysis.rst (commit 6b1392b, con toctree y enlace en doc/knowledge-base/index.rst)
- [x] fila en document-disposition.csv + vista regenerada (commit fb03714)
- [x] sphinx -E -W: 0; check_links: 0 rotos (antes del commit)
- [x] run_checks sobre fb03714bfa87b23cc5af7cff9bb914ce58c8c163 (árbol limpio): format, lint, types, architecture, requirements, docs, tests PASSED, rc=0

## Hallazgos por referencia (observación de código, rutas a commit indicado)
- VLC master a75e766: include/vlc_player.h:944-947 vlc_player_AddAssociatedMedia(cat SPU_ES|UNKNOWN_ES, uri, select); :1373-1385 VLC_PLAYER_SELECT_SIMULTANEOUS (1 audio, 2 subtítulos simultáneos); :1614 SelectTracksByStringIds; src/player/player.c:745-760 vlc_player_SelectCategoryLanguage -> vars audio-language/sub-language; src/player/medialib.c:67-96 restaura progreso y pistas audio/subtítulo por medio; :276-283 guarda. libvlc: include/vlc/libvlc_media.h:144-149 slave type audio; libvlc_media_player.h:2182/2217/2277 select_track(s), add_slave. Licencia: COPYING (GPLv2) + COPYING.LIB (LGPLv2.1 libvlc/núcleo) — verificar en doc.
- libvlcsharp 3.x dca4f53: Media.cs:948 MediaSlaveType {Subtitle, Audio}; MediaPlayer.cs:1692 AddSlave(type, uri, select); :1206 SetAudioTrack(int). master 52cb7c5: src/LibVLCSharp/MediaPlayer.cs:2119/2138/2181 Select(MediaTrack|[]|type,ids).
- vlc-android 17fbcc9: PlayerController.kt:172-174 addSubtitleTrack -> addSlave(Subtitle); :221-224 slaves persistidos reinyectados; SlaveRepository.kt:39-53 (+ test SlaveRepositoryTest.kt); Settings.kt:330/336 KEY_AUDIO/SUBTITLE_PREFERRED_LANGUAGE; VideoPlayerActivity.kt:1610-1625 pista guardada por medio (META_AUDIOTRACK) > idioma preferido; VideoPlayerOverlayDelegate.kt:282 guarda META_AUDIOTRACK.
- vlc-ios f5be428: VLCPlaybackService.m:239-249 addPlaybackSlave audio/subtítulo; :689-692 restaura audioTrackIndex por medio; primary/secondary subtitle track ids (subtítulos dobles). COPYING: GPLv2+ y MPLv2.
- mpv 33b4c05: options.rst:7 --alang, :33 --slang, :52 --aid, :2366-2374 --audio-files/--audio-file (audio externo), :2532 --sub-files, :2550 --secondary-sid (bilingüe; sin estilos en secundario), :1141-1190 watch-later; options.c:1176-1215 opciones guardadas incluyen start, aid, sid, secondary-sid, audio-delay; input.rst:349 sub-seek (navegar por eventos de subtítulo), :687 sub-add, :767 audio-add, :3355/:3382 sub-text/sub-start. Copyright: GPLv2+ por omisión, LGPLv2.1+ con -Dgpl=false.
- Kodi 9fe38e1: VideoPlayer.cpp:3536-3561 PLAYER_SET_AUDIOSTREAM: Close/OpenStream + seek a GetUpdatedTime() accurate (conserva posición); :195-230 lógica de preferencia subtítulos (no mostrar subtítulos del idioma que se escucha, forzados); DVDFactoryInputStream.cpp:52-55 ScanForExternalAudio; Settings.h:108/164 locale.audiolanguage/subtitlelanguage. GPL-2.0-or-later.
- Jellyfin 51a3e2d: PlayMethod.cs Transcode/DirectStream(remux sin recodificar)/DirectPlay; SubtitleDeliveryMethod.cs Encode(burn-in)/Embed/External/Hls/Drop; HardwareAccelerationType.cs none/amf/qsv/nvenc/v4l2m2m/vaapi/videotoolbox/rkmpp; tests/Jellyfin.Model.Tests/Dlna/StreamBuilderTests.cs. GPLv2.
- FFmpeg fd87ea0: doc/ffmpeg.texi:265-330 Streamcopy (sin decodificar/filtrar/codificar; sin pérdida; puede fallar por contenedor); :378-392 Transcoding; :906 -metadata; :966 -disposition; :2300 -map; :2122 -hwaccel. LICENSE.md: LGPL2.1+, GPL con --enable-gpl (x264/x265...), --enable-version3, nonfree no redistribuible. movenc.c: MP4 subtítulos mov_text(tx3g) y TTML; matroskaenc.c: WebVTT/ASS/SRT.
- Build gestionada (lectura estática, no ejecutada): avutil-61.dll SHA coincide con manifiesto; config incluye --enable-amf --enable-ffnvcodec --enable-cuda-llvm --enable-libvpl --enable-vaapi --enable-vulkan --enable-libass --disable-whisper --disable-libx264/x265; avcodec-63.dll contiene nombres h264/hevc/av1 _amf/_nvenc/_qsv/_mf/_d3d12va/_vaapi/_vulkan. Presencia de cadena != funcional.
- Seal 5a4f5fb: DownloadUtil.kt:446 --audio-multistreams; :451-474 subs (--embed-subs, --write-subs, --convert-subs ass/srt/vtt/lrc); :477-479 --remux-video mkv / --merge-output-format mkv. GPLv3.
- yt-dlp 2026.11.23: postprocessor/ffmpeg.py:212-221 stream_copy_opts (-map 0 -c copy; mp4 -> -c:s mov_text); :581-660 FFmpegEmbedSubtitlePP (exts mp4/mov/m4a/webm/mkv/mka; language por pista; os.replace sobre el original -> modifica en sitio); :822-829 FFmpegMergerPP -c copy.
- Opal (candidato opal-mediaplayer): QML SailfishOS, reproductor con subtítulos externos (README). REUSE.toml: "**" LicenseRef-NO-AI-1.0 (prohíbe entrenamiento IA y TDM) + GPL-3.0-or-later/GFDL. Se detuvo la inspección de código: solo identidad, README y metadatos de licencia. Restricción a decidir por el Responsable.

## Más evidencias
- mpv meson.build:23-25 depende de libavcodec/libavfilter/libavformat (FFmpeg como bibliotecas). options.rst:197 --start.
- VLC modules/codec/avcodec (FFmpeg como bibliotecas), modules/hw/{amf,d3d11,d3d9,mmal,nvdec,vaapi,vdpau}; webvtt/subsvtt.c:760,1448 etiqueta <v> (voz/hablante) se interpreta para estilo.
- Seal gradle/libs.versions.toml:108,144 youtubedl-android ffmpeg (ejecutable FFmpeg empaquetado en Android).
- yt-dlp LICENSE: Unlicense (dominio público). Tag 2026.11.23 = 6f73a8d1664a58cdef8c25f01ffb5ab9cf730408 (ls-remote).
- Búsqueda de ausencia 'transcript' (git grep -i -l): mpv 0, vlc-ios 0, vlc-android 1 falso positivo (ListView.TRANSCRIPT_MODE), xbmc 0 (solo rutas del sparse). => en lo inspeccionado, ningún reproductor ofrece vista de transcripción; la navegación sincronizada se apoya en subtítulos (mpv sub-seek/sub-text/sub-start).
- URL: todas responden a git ls-remote (HTTP de github.com da 403 por el proxy). VLC/vlc-ios/vlc-android: oficiales en code.videolan.org (README de vlc:48-61; vlc-ios README:7-9 "official mirror"). FFmpeg README:43: revisión en code.ffmpeg.org; GitHub es réplica.
- Conflicto documental: requirements-analysis.rst N58/N59 dicen "Decisión estratégica pendiente D-23"/"Depende de D-23" pero D-23 (l.4857-4860) "resuelta en 2.6.0".
- UC-36 A6 "Incorporar a un medio": ambiguo entre multiplexar (pista seleccionable) y quemar (burn-in, recodifica video). Experimento: MP4 exige convertir SRT->mov_text.

## Experimento (resultado experimental) — /tmp/exp141-playback, log copiado a findings/playback-experiment.log
ffmpeg 6.1.1-3ubuntu5 (sistema, --enable-gpl). MKV: video+audio original+audio generado+VTT+SRT con -c copy, exit 0; hash de paquetes v:0, a:0 y a:1 idénticos a las entradas (sin recodificar). MP4 con -c copy y SRT: exit 234 "Could not find tag for codec subrip"; con -c:s mov_text exit 0 y paquetes AV idénticos. Originales sin cambios (sha256sum -c OK). out.mkv 227e82da..., out.mp4 92bbfcca...

## Hallazgos PB-01..PB-24 (ver documento §11). Propuestas a autoridades compartidas (§13):
- C19: reformular como "consumo y consulta multilingüe sincronizados", necesidad NEED-05 (+NEED-06 hipótesis); alternativas A (resultados interoperables + reproductor externo), B (+ vista de transcripción con salto al reproductor externo), C (reproducción integrada controlable). Sin elegir.
- stakeholders-and-needs: no crear necesidad nueva.
- UC-36 A6: distinguir pista seleccionable vs quemado; restricción MP4 mov_text.
- UC-33 paso 4: preparar = decodificar + transformar audio.
- domain-model: candidato estado de consumo por contenido; asociación pista derivada–contenido (DC-11).
- requirements-analysis: reconciliar N58/N59 con D-23 (resuelta 2.6.0).
- reference-inventory: añadir VLC, VLC iOS, mpv, FFmpeg, Kodi, Jellyfin, Opal candidato; actualizar vlc-android/LibVLCSharp.
- Riesgos candidatos: MP4 pierde/rechaza subtítulos; GPL si rubberband/x264/x265.
## Decisiones del Responsable: alternativa A/B/C; UC-36 A6; estado de consumo en dominio; política --embed-subs (os.replace) vs BR-52/53; identidad y licencia NO-AI de Opal.
## Pendiente: APIs Android/iOS; Windows con build gestionada; reproducción real de salidas; derechos de códecs; atempo/amix en build; libmpv.rst.
