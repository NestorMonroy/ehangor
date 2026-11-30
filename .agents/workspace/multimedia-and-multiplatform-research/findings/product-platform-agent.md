# Hallazgos — agente product-platform (ehangor 1.4.2)

Worktree: /tmp/w142-product-platform (rama ws/product-platform desde research/model-resources-and-native-integration = 3a96c90).
Alcance: Parte XXI (§113–§119), Parte XXII (§120–§123), §94–§95; insumos de D141-01, D141-02, D141-03, D141-04, D141-09.
Autor único de: doc/knowledge-base/research/multimedia-playback-analysis.rst y
doc/knowledge-base/research/multiplatform-organization-analysis.rst (ampliación diferencial).

## Hito 0 — contexto (hecho)
- Leídos: common.md, research.md, instrucción §1–§6, §14–§16, §94–§95, §113–§123, §133–§137, §142–§143, §145, §153, §161–§162.
- Autoridad previa leída completa: ambos documentos (1100 y 1091 líneas), /tmp/ctx141/findings/{playback,multiplatform}.md,
  playback-experiment.log.
- Autoridades de ehangor recuperadas:
  - NEED-13: doc/business/stakeholders-and-needs.rst:286-293 (tabla §4) y :417-421 (trazabilidad: OBJ-05 propuesta,
    BReq-06 o propio, C19 con C02, C16.1, C16.2, C16.4, C16.6); §7 validación pendiente :437.
  - C19: doc/analysis/capabilities.rst:152-158 (catálogo), :287 (estado), :478-486 (contrato), §12 :969-1050.
  - D141-01..09: doc/project-management/continuity-plan.rst §14.2 (:757-800).
  - ADR-0032 (aceptada 2026-11-26), ADR-0033 (propuesta cualificada), BR-52/BR-53 (aprobadas 2.6.0)
    doc/requirements/business-rules.rst:294-302; UC-36 A6 y criterio 3; UC-38 paso 6, A5, A7, criterio 4.
  - Conceptos: DC-01, DC-10, DC-11, DC-25 (intermedio, cand.), DC-27 (revisión, cand.), DC-28 (destino ejec., cand.);
    domain-model.rst §… (productos §42: Source Media, Multilingual Media…).
- Observación de alineación: la instrucción 1.4.2 nombra D141-02 «Subtítulos» y D141-03 «Preservación del original»;
  en continuity-plan D141-02 es la ambigüedad de UC-36 A6 y D141-03 la política --embed-subs frente a BR-52/53.
  Son el mismo núcleo con alcance más amplio en 1.4.2 (no contradicción; ampliación). Lo registro así.

## Trabajo restante
- [ ] §113 NEED-13/C19 recuperación
- [ ] §114/§115 niveles A/B/C y escenario de 12 pasos
- [ ] §116 referencias: aspectos nuevos (libmpv, LibVLC eventos, etc.)
- [ ] §117 experimento ampliado /tmp/exp142/playback
- [ ] §118 subtítulos; §119 preservación
- [ ] §120–§123, §94–§95
- [ ] insumos D141-01/02/03/04/09
- [ ] edición de documentos, gates, commits

## Hito 1 — §116 referencias (diferencial; nivel Inspeccionado salvo indicación)
- mpv 33b4c05: libmpv = API C en include/mpv/client.h (DOCS/man/libmpv.rst:1-17); «generally fully thread-safe»
  (client.h:136); eventos MPV_EVENT_START_FILE 6, END_FILE 7, FILE_LOADED 8, SEEK 20, PLAYBACK_RESTART 21,
  PROPERTY_CHANGE 22 (client.h:1250-1374); mpv_observe_property (client.h:1231); render API D3D11/OpenGL/SW
  (render.h:52-54); --wid HWND/X11/android.view.Surface (options.rst:3844-3869); hwdec mediacodec (Android) y
  videotoolbox con --vo=libmpv en iOS (options.rst:1422-1444). seek absolute => exact por omisión, keyframes rápido
  (input.rst:300-324); track-list/N/lang, external, external-filename, selected (input.rst:3545-3648);
  --audio-delay 2235, --sub-delay 2526, --secondary-sub-delay 2529, --hr-seek 395, --audio-file-auto 2431,
  --sub-auto 2913. IPC JSON (ipc.rst:1-17) «explicitly insecure… run command is exposed» → solo control local;
  observe_property con eventos property-change (ipc.rst:267-277). NUEVO frente a 1.4.1 (libmpv.rst «no leído»).
- VLC a75e766 = libVLC 4 (LIBVLC_VERSION_MAJOR 4, libvlc_version.h:36; ABI 12): callbacks en
  libvlc_media_player_cbs (on_position_changed :326, on_track_list_changed :355, on_track_selection_changed :371,
  on_media_stopping :264…); libvlc_media_player_set_time(i_time, b_fast) «prefer fast seeking or precise» (:1800-1811);
  watch_time con interpolación (:3592-3775: actualizaciones cada 5 ms…10 s; interpolar desde el bucle propio);
  embebido set_hwnd :1574, set_xwindow :1550, set_nsobject :1500, set_android_context :1595, output callbacks :1406;
  libvlc_audio_set_delay :3366, libvlc_video_set_spu_delay :2700.
- vlc-android 17fbcc9: build.gradle.kts:13,24-26 VLC 3 por omisión (libvlc 3.7.8), VLC 4 solo con forceVlc4
  («4.0.0-eap29», versionName «4.0.0-preview»). => libVLC 4 no es estable en Android (Declarado/Inspeccionado).
- LibVLCSharp 3.x dca4f53 (src/LibVLCSharp/Shared/MediaPlayer.cs): eventos TimeChanged :2246, SeekableChanged :2264,
  ESAdded :2336, ESDeleted :2345, ESSelected :2354; Time :770; SetAudioTrack :1206; SetAudioDelay :1251; SetSpu :1425;
  SetSpuDelay :1454; AddSlave :1692. README:100-120: LibVLC nativo por NuGet para Windows, UWP, Mac, Android, iOS,
  tvOS; Linux por guía. csproj:30 TFMs netstandard…net10.0. => contrato libVLC 3 (eventos) ≠ libVLC 4 (callbacks).

## Hito 2 — §117 experimento ampliado (Ejecutado) /tmp/exp142/playback; log copia en product-platform-experiment.log
Scripts: /tmp/exp142/playback-scripts/{run.sh,embed_subs_pp.py}. ffmpeg 6.1.1-3ubuntu5 del sistema (--enable-gpl,
libass, libx264): NO es la build gestionada (la gestionada en ~/.local/share/ehangor/ffmpeg es win64, no ejecutable aquí).
- E1 corrobora 1.4.1: original.mp4/dub-es.m4a mismo SHA-256 y mismos hash de paquetes (f2a2fa54…, 2702cac7…, 36dcd43e…).
- E2 SRT con <i>,<b>,<font color>: MKV copy → extraído conserva etiquetas pero tiempos +21 ms (0,500→0,521);
  MP4 mov_text → extraído conserva <i> y <b>, PIERDE <font color>, tiempos exactos. CORRIGE la inferencia de 1.4.1
  («pérdida de estilos»): se pierden color (y posición, E3), no cursiva/negrita.
- E3 ASS con {\an8}, {\pos} y campo Name «Ponente»: MKV conserva todo (+20 ms); MP4 pierde etiquetas de posición y Name.
- E4 bilingüe: (a) dos pistas seleccionables MKV; (b) un SRT con dos líneas por evento como pista única (lang mul);
  (c) quemado: video recodificado (hash de paquetes cambia cb84d560…), audio copiado; 0,239 s frente a 0,052 s copy
  (indicativo, clip 5 s 320x240). Usa libx264 (GPL), ausente en la build gestionada.
- E5 -itsoffset 0.25: audio externo asociado con desfase en MKV sin recodificar (start_time 0.25; paquetes idénticos).
- E6 MKV→MP4 todas las pistas: paquetes de v, a:0, a:1 idénticos; subtítulos → mov_text.
- E7 revisión de doblaje: multi-r2.mkv desde multi.mkv sustituyendo a:1; video idéntico, multi.mkv intacto.
- E9 marcas de tiempo: original.mp4 audio primer paquete -0,021333 (priming AAC). Al pasar a MKV todo se desplaza
  +0,021; en la 2.ª generación (multi-r2) las pistas copiadas del MKV quedan a +0,042/+0,021 y la pista nueva a 0,000.
  => stream copy conserva paquetes, NO necesariamente marcas absolutas; posible desfase de una duración de priming
  (1024 muestras a 48 kHz) entre pistas de distinta generación. Percepción en reproductor: NO verificada (hipótesis).
- E8 yt-dlp 2026.11.23 FFmpegEmbedSubtitlePP.run sobre copia: inode cambia (2843316→2843318), SHA cambia,
  la pista de subtítulo spa ya incrustada DESAPARECE (código: '-map','-0:s', ffmpeg.py:640-643 «we may be running
  the postprocessor a second time») y devuelve files_to_delete=[sidecar] (sin already_have_subtitle). Amplía PB-15
  de Inspeccionado a Ejecutado y añade la pérdida de pistas de subtítulo existentes.
- Los SHA-256 de contenedores MKV varían entre ejecuciones (e2.mkv 43f19…/1ea29…); los de paquetes son estables.
- Originales intactos (sha256sum -c OK).

## Hito 3 — §123 organización de repositorios y §94 integración (Inspeccionado)
- OGAM 25ed01f: package.json:44-55 12 deps file:../shared/packages/*; .gitmodules submódulo pro (mobile-pro, privado);
  release.yml:32-43 pro fijado por commit (git rev-parse HEAD:pro) pero shared-ref: main (NO fijado); release-ios.yml:45 ídem;
  uat-dev.yml:76 «records the shared commit in the beta tag» (solo UAT). llama.rn como alias de fork publicado
  "npm:@ogai/llama.rn@0.13.0-b12722" (package.json:71); whisper.rn ^0.7.4 (:112); react-native-executorch ^0.11.1 (:83);
  native/video módulo propio (OffgridVideo.podspec, RUNTIME-LICENSE). Detalle de paquetes y licencias: ogam-platform
  (/tmp/ctx142/findings/ogam-platform.md; off-grid-ai-analysis.rst).
- SmolChat af1ad0a: settings.gradle.kts include :app, :smollm, :hf-model-hub-api, :smolvectordb (monorepo Gradle);
  app/build.gradle.kts:95-96 project(":smollm"), project(":hf-model-hub-api"); sin maven-publish (búsqueda en *.kts: 0);
  smollm/src/main/cpp/CMakeLists.txt:4-5 add_subdirectory(external/llama.cpp, external/cpu_features) = submódulos;
  smollm/build.gradle.kts:25 ndkVersion 27.2.12479018. Detalle: smolchat-native (smolchat-android-analysis.rst).
- PocketPal 25b1c1c: package.json llama.rn 0.13.0-rc.11 (:62), whisper.rn 0.7.4 (:104), RN 0.87.1 (:72), patch-package (:140);
  patches/llama.rn+0.13.0-rc.11.patch, whisper.rn+0.7.4.patch, onnxruntime-react-native+1.24.3.patch → parches locales
  sobre bindings publicados. Repositorio único, sin paquetes internos.
- llama.rn a8b691b (sparse): package.json version 0.13.0-rc.12, MIT; vendor/llama.cpp «committed as-is (vendored + patched by
  scripts/sync-vendor.sh)» (scripts/bootstrap.sh:14-16) → el binding posee una copia parcheada del motor; cpp/jsi (JSI).
- Gallery e4624eb: repo con Android/ (settings include :app; litertlm-android 0.18.1 libs.versions.toml:23,80; MediaPipe tasks)
  y model_allowlist.json; README:15-17,61 publica app en Google Play, App Store (iOS 17+) y DMG macOS, pero el repositorio
  no contiene código iOS ni macOS (ls raíz: Android, mcp, skills, model_allowlists) → fuente pública parcial (inferencia:
  las otras apps se construyen fuera de este repositorio).
- VoiceBlueprintPro e9a2a63: monorepo poliglota (backend Python, electron, frontend, mobile/{android,ios,contract,native},
  native/, omnivoice/); mobile/native/pins.json (ya en 1.4.1 §7).
- §94: on-device-inference-analysis.rst §10.1 (integración por runtime) y §10.2 (modalidad) ya cubren integración por
  modalidad; aporte 1.4.2: evaluación por cadena (7) con 12 criterios + evidencia de propiedad de la copia del motor
  (submódulo SmolChat / vendor parcheado llama.rn / fork publicado OGAM / parches patch-package PocketPal).

## Opal (D141-09) — verificado 2026-11-29
- ls-remote codeberg.org/opal-sfos/opal-mediaplayer y github.com/Pretty-SFOS/opal-mediaplayer → mismo HEAD eaf4ef12966c1153872ecb2dc559035a7907c366
  (árbol af8c3dc46ac3660c2d07129256c747919d85bd35, 2026-07-21, «Clarify that AI is not permitted; and move to Codeberg»).
- REUSE.toml: SPDX-PackageName Opal.MediaPlayer; "**" LicenseRef-NO-AI-1.0 (aggregate); translations GPL-3.0-or-later;
  imágenes CC-BY-SA-4.0. Cabeceras del código QML: GPL-3.0-or-later (12+2) y GPL-3.0-or-later OR AGPL-3.0-or-later (2)
  (solo metadatos SPDX, código no leído). NO-AI 1.0 §1: «AI training and Text/Data Mining… explicitly forbidden».
- README: módulo QML para Sailfish OS con página de reproducción y subtítulos; basado en videoPlayer de L. Lesner; CHANGELOG 1.0.11 (2026-01-10).
- Búsqueda web (standard) sin otro «Opal» multimedia identificable. Disposición: identidad del candidato verificada;
  correspondencia con el «Opal» de la instrucción: UNVERIFIED; aplicabilidad mínima (Sailfish OS no es plataforma objetivo).

## Hito 4 — documentos y commits (rama ws/product-platform)
- 5aeda80 «Extend multilingual playback research»: multimedia-playback-analysis.rst §14 (14.1–14.11), cabecera ampliada.
  Hallazgos PB-25..PB-37; cambios de disposición §162: PB-15 (ampliado por PB-34), PB-02 (precisado por PB-31),
  PB-23 (sin cambio, ampliado por PB-37), pendiente libmpv resuelto (PB-27).
- c198023 «Extend multiplatform organization research»: multiplatform-organization-analysis.rst §16 (16.1–16.8).
  Hallazgos MP-18..MP-25.
- sphinx -E -W rc=0; check_links 0 rotos (antes del commit, árbol = commit). git show --stat: solo los dos documentos asignados.
- Ningún documento nuevo → sin fila CSV de disposición ni entrada de índice.

## PROPUESTAS INTEGRABLES

### A. Disposición documental e índice
- Ninguna: no hay documentos nuevos. Las filas existentes de document-disposition.csv de ambos documentos no cambian de
  disposición (siguen PRESERVE). Si la coordinación registra la fecha/versión, basta con anotar «ampliado en 1.4.2».

### B. Inventario de referencias (campos §14) — actualizaciones
1. Opal (candidato): identidad Opal.MediaPlayer (REUSE.toml SPDX-PackageName); URL https://codeberg.org/opal-sfos/opal-mediaplayer
   (vigente) y https://github.com/Pretty-SFOS/opal-mediaplayer (anterior; mismo HEAD); commit eaf4ef12966c1153872ecb2dc559035a7907c366;
   árbol af8c3dc46ac3660c2d07129256c747919d85bd35; rama main; versión 1.0.11 (CHANGELOG, 2026-01-10); fecha commit 2026-07-21;
   licencia LicenseRef-NO-AI-1.0 sobre "**" + GPL-3.0-or-later (código QML, traducciones; 2 archivos GPL-3.0-or-later OR
   AGPL-3.0-or-later) + CC-BY-SA-4.0 (imágenes) + GFDL-1.3-or-later (README); submódulos: ninguno; dependencias: Sailfish Silica/QML;
   disponibilidad: pública (git); investigaciones: multimedia-playback-analysis §2, §14.9; hallazgos PB-23, PB-37; aplicabilidad mínima
   (Sailfish OS no objetivo); restricciones: adición NO-AI (prohíbe entrenamiento de IA y TDM) — código no leído;
   disposición UNVERIFIED (correspondencia con la instrucción) / NOT_APPLICABLE como referencia funcional; evidencia Inspeccionado (identidad), Declarado (licencia).
2. mpv (33b4c0511245924df90071f9302c4eb74b0282f8): añadir a investigaciones «libmpv: client.h, render.h, libmpv.rst, ipc.rst (§14.5)»;
   hallazgos PB-27, PB-29; restricción: IPC JSON declarado inseguro.
3. VLC (a75e766d82c461f3f5e8be7e91a8a2aaabc200c1): versión = libVLC 4 en desarrollo (LIBVLC_VERSION_MAJOR 4, ABI 12);
   hallazgos PB-27, PB-28.
4. vlc-android (17fbcc953672310797009931f5945fe4dfaf8c2c): dependencias: libvlc 3.7.8 por omisión, 4.0.0-eap29 con forceVlc4
   (build.gradle.kts:13, 24-26); hallazgo PB-28.
5. LibVLCSharp 3.x (dca4f533f705cc6de60874f3976b6a7939ac8d55): contrato libVLC 3 por eventos (.NET); hallazgo PB-27, PB-28.
6. llama.rn (a8b691b5be592ab540265f0d528d8f0c9ed7ce68, clon disperso; package.json 0.13.0-rc.12; MIT): dependencias:
   vendor/llama.cpp copia parcheada (scripts/bootstrap.sh:14-16, scripts/sync-vendor.sh); investigaciones:
   multiplatform-organization-analysis §16.4–§16.5; hallazgo MP-23.
7. PocketPal AI (25b1c1c495c8a280e5579b4ddd670c2587ddbea2): añadir parches patch-package sobre llama.rn 0.13.0-rc.11,
   whisper.rn 0.7.4, onnxruntime-react-native 1.24.3 (patches/); hallazgo MP-23.
8. Google AI Edge Gallery (e4624ebf590d9b20da531f4f60b0a03f03609321): restricción: repositorio solo con Android; apps iOS
   (iOS 17+) y macOS (DMG) distribuidas sin fuente en el repositorio (README:15-17, 61); hallazgo MP-24.
   (OGAM y SmolChat: identidades a cargo de ogam-platform y smolchat-native; aquí solo MP-20, MP-22, MP-23.)

### C. Riesgos (lista de riesgos; texto propuesto)
- R-51 (precisión): sustituir «con pérdida de estilos» por «con pérdida de color, posiciones y nombre de hablante (la cursiva
  y la negrita se conservan; experimento 1.4.2, PB-31)».
- R-47 (ampliación): «además, al combinar pistas de distintas generaciones de remultiplexación puede aparecer un desfase de
  un relleno inicial del códec (≈21 ms con AAC a 48 kHz); percepción no verificada (PB-30)».
- Candidato nuevo: «Madurez desigual del contrato de un reproductor como biblioteca por plataforma: libVLC 4 (retrollamadas,
  watch_time) no es estable en Android (por omisión 3.7.8) ni en iOS (VLCKit 4.0.0-a26); LibVLCSharp 3.x expone libVLC 3»
  — causa PB-28; tratamiento: evaluar el nivel C contra la versión estable de cada plataforma; momento: antes de elegir
  reproductor para C19; estado Abierto, sin cualificar.
- Candidato nuevo (o dentro de R-49 si se prefiere): «Control de un reproductor externo por IPC sin autenticación (mpv
  declara su IPC inseguro y expone la orden run)» — PB-29; tratamiento: solo control local, nunca expuesto a red.
- R-46 o R-50 (ampliación): «propiedad de la copia del motor (submódulo, copia parcheada en el binding, fork publicado o
  parche local) como coste de seguimiento de versiones» — MP-23.

### D. Cambios a otras autoridades (para el agente de dominio / coordinación)
- capacidades.rst §12 (C19): añadir 12.5 «Alcance objetivo y secuencia» con: A no satisface los pasos 7, 8, 10 y 11 del
  escenario 1.4.2 (§115) — PB-25; A y B no impiden C — PB-26; sin elegir reproductor. Sin cambiar la población ni el estado de C19.
- stakeholders-and-needs.rst: NEED-13 sin cambio (ya separa necesidad de solución). Nota de validación: la necesidad
  funcional del nivel C está en la redacción de NEED-13; lo pendiente es la demanda de usuarios externos.
- business-rules.rst BR-53 (o su §5 de hallazgos): registrar que FFmpegEmbedSubtitlePP de yt-dlp, además de reemplazar en
  sitio, descarta pistas de subtítulo ya incrustadas y marca el subtítulo externo para borrar (PB-34, Ejecutado).
- UC-36 A6: además de PB-14, indicar que la pista seleccionable no recodifica y la quemada sí (PB-36), y que en MP4 se pierden
  color/posición/nombre (PB-31).
- domain-model.rst: sin conceptos nuevos. Correspondencia §119: Source Media → DC-01 (+DC-03); Acquired Artifact → DC-10
  (lo importado sin job: Q5 pendiente); Derived Artifact → DC-11 (+DC-25, DC-27 candidatos); Exported Artifact → operación
  exportar de BR-52 (PB-35). PB-33 aporta evidencia a DC-27 (revisión que parte de un derivado anterior sin modificarlo).
- ADR-0032: NO modificar. Propuesta solo para el Responsable: nota de que «26 casos de uso» (decisión 1) está desactualizado
  (41 archivos UC) — MP-18.

### E. Insumos de decisiones (formato §143) — PROPUESTA para el agente de decisiones; no son decisiones

#### D141-01 — Consumo multilingüe
1. Pregunta: ¿Qué alcance funcional objetivo debe tener C19 para atender NEED-13 (A exportación interoperable, B consulta
   sincronizada, C reproducción integrada, o combinación), y qué secuencia incremental se adopta, sabiendo que la secuencia
   no fija el alcance?
2. Contexto: NEED-13 declarada (1.4.1 §33); C19 candidata sin UC; recomendación 1.4.1: empezar por A, B evaluable, C con necesidad demostrada.
3. Necesidad: NEED-13 (pasar del medio a transcripción/traducción/subtítulos y de vuelta sin perder la posición).
4. Alternativas: (i) alcance A permanente; (ii) alcance A+B; (iii) alcance A+B+C con secuencia A→B→C; (iv) alcance C directo.
5. Evidencia: multimedia §14.3–§14.4 (A no satisface pasos 7, 8, 10, 11; PB-25), §14.5 (libmpv/libVLC cubren C; PB-27),
   §6 y §14.6 (A ejecutado sin recodificar; PB-26), PB-09 (sin vista de transcripción en referencias).
6. Restricciones: sin reproductor ni framework elegido (ADR-0032 d.8); libVLC 4 preliminar en móvil (PB-28); IPC mpv inseguro
   (PB-29); políticas de segundo plano móviles; licencias LGPL/GPL de reproductores (§7.2).
7. Ventajas: (i) mínimo coste; (ii) cubre consulta y búsqueda sin reproductor propio; (iii) cubre NEED-13 completa con entrega
   incremental; (iv) cubre NEED-13 de una vez.
8. Desventajas: (i) deja sin atender 7, 8, 10, 11 (contradice la redacción de NEED-13); (ii) medio→texto y revisión con medio
   quedan fuera; (iii) exige más adelante integrar un reproductor por plataforma; (iv) coste alto antes de validar demanda.
9. Riesgos: R-48 (no condicionar consumo a IA), riesgo candidato de madurez de libVLC 4, R-52 si se arrastra GPL, R-49 con IPC remoto.
10. Consecuencias funcionales: (ii)/(iii) exigen UC de consumo nuevos (los 9 candidatos de trazabilidad §12); (i) no.
11. Consecuencias conceptuales: estado de consumo por contenido (PB-07) solo con C; vista de productos textuales con marcas
    de tiempo (DC-26 Segmento) con B y C.
12. Consecuencias técnicas conocidas: A reutiliza multiplexación sin recodificar (FFmpeg existente); C requiere biblioteca de
    reproducción por plataforma (contratos distintos libVLC 3/4, libmpv).
13. Reversibilidad: A y B reversibles y acumulativos (PB-26); elegir biblioteca para C es difícil de revertir.
14. Actividades condicionadas: requisitos de C19, UC de consumo, evaluación de reproductores por plataforma.
15. Recomendación fundamentada: fijar como alcance objetivo A+B+C (NEED-13 lo exige en su redacción) y como secuencia A→B→C,
    sin elegir reproductor; C condicionado a la validación de demanda externa y a la evaluación por plataforma. Matiza la
    recomendación 1.4.1: la necesidad de C ya está declarada; falta la demanda, no la necesidad.
16. Autoridad: Responsable del producto.

#### D141-02 — Subtítulos
1. Pregunta: ¿Qué preferencia funcional rige la entrega de subtítulos (seleccionables, externos, permanentes, bilingües) y qué
   significa UC-36 A6?
2. Contexto: UC-36 A6 ambiguo (PB-14); orientación §118: preferir seleccionables con permanentes como alternativa explícita.
3. Necesidad: NEED-13 (elegir subtítulos, dos idiomas); NEED-05 (subtítulos como producto).
4. Alternativas: (i) seleccionables por omisión + permanentes como opción explícita; (ii) solo seleccionables; (iii) permanentes
   por omisión; (iv) externos solamente.
5. Evidencia: §14.6 E2–E4 (seleccionables sin recodificar; quemado recodifica video; mov_text pierde color/posición/nombre),
   §14.7, §6 (MP4 exige mov_text).
6. Restricciones: build gestionada sin libx264 (codificador para quemar: solo libopenh264 según manifiesto; no cualificado);
   R-51; R-52; reproductores con soporte desigual del secundario (mpv sin estilos).
7. Ventajas: (i) conserva original, cambio de idioma, sin recodificar, y cubre reproductores sin soporte de pistas.
8. Desventajas: (i) dos caminos que mantener; (iii) irreversible y costoso; (iv) asociación frágil al renombrar.
9. Riesgos: R-51, R-52; pérdida de calidad por recodificación.
10. Consecuencias funcionales: precisar UC-36 A6 en dos flujos (pista seleccionable; quemado explícito); bilingüe como opción.
11. Consecuencias conceptuales: el medio con subtítulos incorporados es un resultado derivado nuevo (DC-11); el bilingüe en un
    archivo es una representación, no un producto nuevo (inferencia).
12. Consecuencias técnicas: el contenedor sigue la finalidad (MKV conserva todo; MP4 convierte); quemar necesita codificador de video.
13. Reversibilidad: preferencia reversible; un archivo quemado no.
14. Actividades condicionadas: FR de UC-36, exportación multipista, elección de codificador.
15. Recomendación: (i), con advertencia explícita de pérdida en MP4 y de irreversibilidad al quemar. Coincide con 1.4.1.
16. Autoridad: Responsable.

#### D141-03 — Preservación del original
1. Pregunta: ¿Qué política evita la pérdida silenciosa del original y de resultados válidos sin imponer duplicación, en
   particular al reutilizar postprocesadores de yt-dlp (--embed-subs)?
2. Contexto: BR-52/BR-53 aprobadas; ADR-0033 propuesta cualificada; PB-15/PB-34.
3. Necesidad: NEED-05 (procedencia), NEED-04 (recuperar), garantía de BR-53.
4. Alternativas: (i) exigir siempre resultado nuevo y no reutilizar FFmpegEmbedSubtitlePP sobre resultados reclamados;
   (ii) admitir reemplazo solo con petición explícita conforme a BR-53 (y advertir de la pérdida de pistas existentes);
   (iii) reutilizarlo sin restricción.
5. Evidencia: §14.6 E8 (Ejecutado: reemplazo, pérdida de pistas existentes, borrado del sidecar), E7 (revisión sin tocar el
   anterior), §14.8 (correspondencias; Q5).
6. Restricciones: BR-53 (reemplazo explícito, atómico); BR-52 (exportar no modifica); coste de almacenamiento.
7. Ventajas: (i) cumple BR-52/53 sin excepción; (ii) permite ahorrar espacio cuando el Usuario lo pide.
8. Desventajas: (i) un archivo más por composición; (ii) exige confirmar y explicar pérdidas; (iii) incumple BR-53.
9. Riesgos: pérdida silenciosa de subtítulos originales (E8); conflicto con reclamaciones (ADR-0030).
10. Consecuencias funcionales: UC-36 A6/UC-38 paso 6 ya piden output nuevo; la política lo extiende a la reutilización de yt-dlp.
11. Consecuencias conceptuales: Source/Acquired/Derived/Exported se resuelven con DC-01/DC-10/DC-11/BR-52 (PB-35); Q5 pendiente.
12. Consecuencias técnicas: no usar --embed-subs sobre el resultado reclamado; o pasar already_have_subtitle y trabajar sobre copia.
13. Reversibilidad: política reversible; una pérdida no lo es.
14. Actividades condicionadas: diseño de incrustación, perfiles que activen --embed-subs.
15. Recomendación: (i) por omisión y (ii) solo como petición explícita del Usuario conforme a BR-53, informando de que se
    descartarán las pistas existentes. Amplía la recomendación 1.4.1.
16. Autoridad: Responsable.

#### D141-04 — Motor único multiplataforma
1. Pregunta: ¿Qué interpretación de «motor único» (ADR-0032) rige, entre las diez del §121 / nueve del §6.2?
2. Contexto: ADR-0032 aceptada; contempla identidad funcional, contratos, capacidades por responsabilidad, datos en parte.
3. Necesidad: NEED-08 (cada contexto), dirección del producto (multiplataforma sin duplicar reglas).
4. Alternativas: (i) la interpretación declarada (Product Core, Functional Contract, Information Model; Binding/Backend/Build
   Artifact por plataforma); (ii) además Source Code común del producto; (iii) además Runtime común.
5. Evidencia: multiplataforma §16.2 (MP-19), §16.3 (MP-21: solo código y contratos se comparten), MP-20 (OGAM con tres runtimes),
   §16.5 (MP-25), Electron Cash (MP-03), §6.
6. Restricciones: Python solo embebido en móvil; sin procesos en iOS; viabilidad iOS no demostrada de 6 UC.
7. Ventajas: (i) compatible con todas las organizaciones observadas; (ii) menos reimplementación; (iii) un solo motor que cualificar.
8. Desventajas: (i) más pruebas de conformidad por plataforma; (ii)/(iii) atan todas las plataformas a la más restrictiva y
   exigen cualificación propia en iOS y Android.
9. Riesgos: R-46 (dependencia de un runtime), R-33, R-36.
10. Consecuencias funcionales: ninguna sobre UC con (i).
11. Consecuencias conceptuales: DC-28 Destino de ejecución como dimensión, no como motor.
12. Consecuencias técnicas: binarios y distribución por plataforma en cualquier caso (§16.3).
13. Reversibilidad: (i) reversible; (ii)/(iii) difíciles de revertir una vez construidas.
14. Actividades condicionadas: organización de repositorios (DEFERRED), selección de runtimes.
15. Recomendación: (i), coincidente con 1.4.1; registrar Binding, Backend y Build Artifact como dimensiones por plataforma;
    no imponer código ni runtime común sin experimento en Android e iOS. Sin cambiar ADR-0032 (nota de «26 UC», MP-18, aparte).
16. Autoridad: Responsable (decisión vigente: ADR-0032; esta decisión solo la interpreta).

#### D141-09 — Opal
1. Pregunta: ¿Cuál es la referencia «Opal» que pretendía la instrucción y puede investigarse dada su adición NO-AI?
2. Contexto: candidato opal-mediaplayer (1.4.1, PB-23).
3. Necesidad: ninguna propia; referencia multimedia complementaria de NEED-13.
4. Alternativas: (i) confirmar el candidato; (ii) indicar otra referencia; (iii) retirarla.
5. Evidencia: multimedia §14.9 (identidad, URL, commit, licencia; PB-37).
6. Restricciones: LicenseRef-NO-AI-1.0 (prohíbe entrenamiento de IA y TDM); Sailfish OS no objetivo.
7. Ventajas: (iii) cierra la cuestión sin pérdida (VLC, mpv y Kodi cubren lo que declara).
8. Desventajas: (i) aporte mínimo y restricción de licencia; (ii) requiere que el Responsable dé el dato.
9. Riesgos: incumplir la adición NO-AI si se inspeccionara con medios que la contravengan.
10–12. Consecuencias: ninguna funcional ni conceptual; técnica: ninguna.
13. Reversible.
14. Ninguna actividad condicionada (la investigación multimedia no depende de ella).
15. Recomendación: (iii) retirarla o mantenerla UNVERIFIED, salvo que el Responsable identifique otra referencia (ii).
16. Autoridad: Responsable.

## Métricas
- Hallazgos nuevos: 21 (PB-25..PB-37 = 13; MP-18..MP-25 = 8). Reutilizados (citados sin repetir): PB-01..PB-24, MP-01..MP-17,
  inferencia §10.1–§10.2. Corroborados: 1 (experimento §6 reproducido, E1). Corregidos: 1 (inferencia de estilos, PB-31).
  No verificados: 3 (PB-30 percepción, PB-37 correspondencia, MP-24 origen de la fuente iOS/macOS). No aplicables: 2 (PB-37 como
  referencia funcional, MP-24).

## Limitaciones / pendiente
- Sin reproducción de salidas en VLC/mpv; build gestionada no ejecutada (win64); sin APIs Android/iOS multimedia;
  llama.rn y Gallery superficiales; shared/pro de OGAM inaccesibles; documentos de ogam-platform y smolchat-native citados por
  ruta, aún no integrados (sin :doc:).
- Ninguna autorización del entorno pendiente.

## Hito 5 — gates (sobre c198023)
- Árbol limpio: format, lint, types, architecture, requirements PASSED; docs FAILED solo por «view out of date:
  doc/engineering/document-disposition.rst» (la vista cuenta referencias: ADR-0033 entrantes 7→8; salientes de
  multimedia-playback-analysis 13→17 y multiplatform-organization-analysis 13→15). Es efecto esperado de cualquier
  ampliación y lo regenera la coordinación.
- Con la vista regenerada SOLO en el árbol de trabajo: siete gates PASSED (1142 passed, 16 deselected), rc=0.
  Vista restaurada con git checkout; árbol limpio. PROPUESTA: la coordinación regenera la vista en el punto de integración.
