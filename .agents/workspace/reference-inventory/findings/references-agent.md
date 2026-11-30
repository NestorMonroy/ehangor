# Hallazgos — Research Agent `references` (ehangor 1.4.0; grupos W y E)

Estado: COMPLETADO (escritura progresiva; ver §6). Solo lectura sobre /tmp/ehangor y referencias.
Base leída: /tmp/ehangor en `7f88cfdcdd215ee52584a939ca06ea932e07f90c`
(`analysis/product-vision-and-domain` = `develop`).

Convención de evidencia: **[H]** hecho verificado en la fuente citada; **[I]** inferencia;
**[Hip]** hipótesis; **[P]** propuesta. Los productos de referencia son una técnica de
descubrimiento (BABOK 10.4 Benchmarking and Market Analysis, 10.18 Document Analysis):
muestran necesidades que *otros productos* decidieron atender. **No son evidencia de
usuarios de ehangor** ni de su frecuencia o importancia.

## 0. Hito 1 — lo ya investigado en ehangor (no se repite)

| Artefacto | Ruta | Qué contiene ya |
|---|---|---|
| Inventario de referencias | `doc/knowledge-base/research/reference-inventory.rst` (122 líneas) | 16 filas: predecesor, kaupamex-docs, BABOK, PMBOK 8, UML24, clean code, yt-dlp, FFmpeg, "Referencias de producto analizadas por el predecesor" (fila agregada), LibVLCSharp, vlc-android, Android 17, Thyrox, Sphinx, COSMIC, tiendas; + "Disposición vigente de reutilización" (1.3.0 §36–§39) |
| Referencias y técnicas | `doc/requirements/requirements-analysis.rst` §5.1 (l.352) y §5.2 (l.412) | Commit, licencia, alcance y límites de qmd, yt-dlp, Seal, VoiceStudio, YTDownload-2026, VoiceBlueprintPro, Kannagi, FFmpeg, BABOK; técnicas BABOK usadas |
| Descubrimiento funcional 2.5.0 | idem §15 (l.3373–5129) | Método L0–L5 (§15 cabecera), procedimiento reproducible (§15.1), inventario de recursos con commit/licencia (§15.2: GreenTuber×3 APK, NewPipe, NewPipeExtractor, YTDLnis, Parabolic, Open Video Downloader, YoutubeDL iOS, VidBee, Seal, GD3, VoiceStudio…), diferencial GreenTuber (§15.3), 191 evidencias → 94 capacidades N01–N94 (§15.4, §15.6), flujos L3 (§15.5), cualificación de candidatos (§15.7) |
| Descubrimiento 2.6.0 | idem §16 (l.5130) | IA (VoiceStudio/VoiceBlueprintPro), Edge0/Janas/kimi-k3-in-c, privacidad, comercial, Electrum/Electron Cash/Chaquopy (§16.8) |
| Consolidación 2.7.0 | idem §17 (l.5606) | Proyectos/voces/regeneración (§17.4 → UC-42 candidato, UC-43), GreenTuber clasificada (§17.7) |
| Contratos de resultado e identidad | idem §13.1 (l.2316), §13.2 (l.2370) | Cardinalidad N resultados por job; cinco identidades (contenido, petición, job, resultado, propiedad); variante/duplicado/ampliación |
| Modelo conceptual | `doc/analysis/domain-model.rst` | Cola, Job, Playlist/Entrada, Contenido (media key), Identidad de la petición, Resultado, Reclamación, Sitio, Condición externa, Perfiles, Ventana, Suscripción, Resultado derivado; ambigüedades A-01..A-05. **Diagrama en Mermaid** (la regla vigente pide PlantUML para lo nuevo) |
| Colecciones | `doc/requirements/use-cases/uc-40-manage-media-collections.rst` | Aceptado (objetivo y flujo básico): colección = lista ordenada de referencias heterogéneas; no mueve archivos; independiente de playlist remota, suscripción, lote, cola, historial y proyecto |
| Proyectos | `doc/requirements/use-cases/uc-42-manage-processing-projects.rst` | Candidato: proyecto ≠ job ≠ colección ≠ output; cada ejecución es un job enlazado |
| Investigación Android 17 | `doc/knowledge-base/research/libvlcsharp-android-17.rst`, `vlc-android-android-17.rst` | Reproducción en Android |
| Metodología de investigación externa | `doc/knowledge-base/methodology/external-research.rst` | Tipos de conocimiento, procedimiento para repos, afirmaciones de ausencia, licencias (§12) |
| Integración de marcos | `doc/knowledge-base/methodology/framework-integration.rst` | Cualificación de fuentes (§5), BABOK (§7, §12), PMBOK 8 (§8, §13), UML/GRAPPLE (§9, §14), COSMIC (§10, DEFER), naturaleza de referencia (§16) |
| GRAPPLE | `doc/knowledge-base/methodology/grapple.rst` | Segmentos y uso |
| Modelo de productos de trabajo | `doc/knowledge-base/methodology/work-product-model.rst` | Contratos: Objetivo de negocio, Propuesta de valor, Necesidad de interesado, Modelo de dominio, Diccionario, Hoja de ruta… |
| Registro de dependencias | `doc/engineering/dependency-register.rst` | Dependencias instaladas (no referencias de producto) |

No existe `doc/engineering/reference-*` (búsqueda `ls -d doc/engineering/reference-*`: sin resultados) [H].

## 1. Objetivo A — necesidades y conceptos desde productos de referencia (hito 2)

**Naturaleza:** técnica de descubrimiento (BABOK 10.4, 10.18, 10.15 Data Modelling sobre
entidades ajenas). Lo que sigue dice qué estructuras *decidieron* otros productos; no prueba
que los usuarios de ehangor las necesiten ni con qué frecuencia. Ningún hallazgo es una
decisión para ehangor.

**No repetido:** capacidades N01–N94, flujos L3 y disposiciones de §15–§17 de
`requirements-analysis.rst` siguen vigentes. Aquí solo se añade lo que faltaba: **cómo
organiza cada producto contenido y trabajos**, leído en su código en el commit indicado.

### 1.1 Estructuras de organización por producto (nuevo; nivel L2 = mecanismo identificado en código)

| Producto (commit) | Trabajo | Registro terminado | Agrupaciones | Evidencia |
|---|---|---|---|---|
| Seal `5a4f5fb9` (GPL-3.0) | `Task(url, type: URL\|Playlist(index)\|CustomCommand, preferences)`; id = url+tipo+hash de preferencias | `DownloadedVideoInfo` (una `videoPath` por fila; filtro por extractor) | Ninguna entidad de agrupación. Subcarpetas por extractor o por título de playlist (`SUBDIRECTORY_EXTRACTOR`, `SUBDIRECTORY_PLAYLIST_TITLE`); playlist = índice dentro del Task | `app/src/main/java/com/junkfood/seal/download/Task.kt` l.15–45; `database/objects/DownloadedVideoInfo.kt`; `res/values/strings.xml` l.130–131, 194–195 |
| YTDLnis `0c2fd4eb` (GPL-3.0) | `DownloadItem` (tabla `downloads`, `status` ∈ Active, Paused, Queued, QueuedPaused, Error, Cancelled, **Saved**, Processing, Scheduled, **Duplicate**; `queueOrder`; `incognito`) | `HistoryItem` (tabla `history`, **`downloadPath: List<String>`**, `downloadId` → procedencia) | Playlist como **atributos** del item (`playlistTitle`, `playlistURL`, `playlistIndex`), no entidad. `ResultItem` = contenido descubierto antes de ser trabajo. `ObserveSourcesItem` (tabla `sources`) con `downloadItemTemplate`, `ignoredLinks`, `alreadyProcessedLinks`, `syncWithSource` | `app/src/main/java/com/deniscerri/ytdl/database/models/{DownloadItem,HistoryItem,ResultItem}.kt`; `observeSources/ObserveSourcesItem.kt`; `database/repository/DownloadRepository.kt` l.74–76 |
| NewPipe `62c87aa6b` (GPL-3.0) | `Mission` de `us.shandian.giga` (serializada; `kind` a/v/s: audio, video y subtítulo son misiones **separadas y sin enlace**) | `FinishedMission` (`sqlite/FinishedMissionStore.java`) | **Playlists locales** con tabla de unión `PlaylistStreamEntity` (PK `playlist_id`+`join_index`: un stream en varias listas y repetido en la misma); `PlaylistRemoteEntity` (marcador de lista remota); **grupos de feed** con unión `FeedGroupSubscriptionEntity` (PK `group_id`+`subscription_id`: una suscripción en varios grupos). Ninguna relación entre descargas y listas | `app/src/main/java/org/schabi/newpipe/database/playlist/model/PlaylistStreamEntity.kt` l.23–38; `database/feed/model/FeedGroupSubscriptionEntity.kt` l.13–26; `us/shandian/giga/get/Mission.java` l.10–40 |
| VidBee `587f0d0` (MIT) | `Task{kind, parentId, groupKey, priority, status}`; `TaskKind` ∈ video, audio, **subtitles**, playlist, subscription-item, yt-dlp-forward, **transcription**, **conversion**, model-download | `download_history` con **`origin`**, **`subscriptionId`**, `playlistId/Title/Index/Size`, `tags` | `parentId` (playlist → hijos; descarga → **tarea de transcripción hija**: `TRANSCRIBABLE_TASK_KINDS`); `groupKey` = grupo de **concurrencia**, no de organización; «Library» = proyección de tareas multimedia + subtítulos (`isLibraryTaskKind`) | `packages/task-queue/src/types.ts` l.9–51, 100–130, 202–215; `packages/db/src/history.ts` l.3–31; `packages/downloader-core/src/types.ts` l.57–95. El comentario de `types.ts` cita `docs/vidbee-task-queue-state-machine-design.md`, que **no existe en HEAD** (`ls docs`: vacío) [H] |
| Ghost-Downloader-3 `b824a78f` (GPL-3.0) | `Task{steps: list[TaskStep], files: list[TaskFile], category}`; `MergeTaskOptions(video, audio)` | (estado del Task) | **`Category`** exclusiva por tarea (una sola), con carpeta de destino y extensiones (presets vídeo, audio, imagen, **subtítulo**); editable, reordenable; asignada por regla o por el usuario (`categoryOverride`) | `app/models/task.py` l.94–252; `app/services/category_service.py` l.16–50, 110–216; `app/services/task_draft.py` l.24, 80–86 |
| YTDownload-2026 `0abda8e` (sin licencia: solo ideas) | `DownloadTask` (QUEUED, DOWNLOADING, MERGING, DONE, FAILED, CANCELLED) | **`HistoryEntry`** con resultados tipados: `video_path`, `audio_path`, `subtitle_paths`, `description_path`, `thumbnail_path`, `info_json_path` | `playlist_title` como atributo | `src/domain/models/download_task.py` l.17–90; `src/domain/models/history_entry.py` l.19–50 |
| Parabolic `1118e6a3` (MIT) | `Download{Options, FilePath, Status}` (una ruta) | `HistoricDownload{Url, Title, Path, DownloadedOn}` | `DiscoveryResult{Url, Title, Media[]}` (URL → medios descubiertos); `BatchFileEntry{Url, SuggestedSaveFolder, SuggestedFilename}`; `M3UFile` (exportar como lista) | `Nickvision.Parabolic.Shared/Models/{Download,HistoricDownload,DiscoveryResult,Media,BatchFileEntry,M3UFile}.cs` |
| Open Video Downloader `c402ee3` (AGPL-3.0-or-later) | `MediaItem{groupId, isLeader, entries[], playlistId/Index}` | — | **Grupo** = una URL de playlist con un líder; el grupo **sí es unidad de trabajo** (comando `group_cancel`, progreso por grupo `MediaGroupProgressPayload`) | `src/tauri/types/media.ts` l.185–235; `src/tauri/types/progress.ts` l.26–32 |
| VoiceStudio `d9061408c` (AGPL-3.0) | tabla `jobs` con **`project_id` anulable** | `dub_history` (`tracks` = varias pistas/idiomas de una fuente), `generation_history` (`profile_id` FK, `starred`), `export_history` | `studio_projects` (estado editable `state_json`; ≠ jobs); `glossary_terms.project_id NOT NULL`; `voice_profiles` | `backend/core/db.py` (CREATE TABLE de `studio_projects`, `jobs`, `dub_history`, `generation_history`, `export_history`, `glossary_terms`). Ya analizado en §17.4 y UC-42; aquí se añade la anulabilidad de `jobs.project_id` |
| VoiceBlueprintPro `e9a2a63` (AGPL-3.0) | Igual esquema que VoiceStudio (mismas 21 tablas) | ídem | ídem | `backend/core/db.py` l.113–125 |
| vlc-android `17fbcc953` (GPL-2.0) | (reproductor; sin cola de descarga) | — | **Medialibrary**: `Playlist` (append/add/move por posición; `includeMissing`, `onlyFavorites`), `VideoGroup` (add/remove, `userInteracted`), `Folder` (física, subcarpetas), `Album`/`Artist`/`Genre` (derivadas de metadatos), `Bookmark` (posición dentro de un medio), `Subscription`; `MediaWrapper.TYPE_SUBTITLE` | `medialibrary/src/org/videolan/medialibrary/interfaces/media/{Playlist,VideoGroup,Folder,Bookmark}.java`; `MediaWrapper.java` l.46–53 |
| LibVLCSharp `dca4f53` (LGPL-2.1) | — | — | `MediaList`, `MediaDiscoverer` (biblioteca de reproducción; sin modelo de organización del usuario) | `src/LibVLCSharp/Shared/{MediaList,MediaDiscoverer}.cs`. Relevancia para el modelo conceptual: baja [I] |
| Electrum `fa102a250` / Electron Cash `eb4313601` (MIT) | — | — | **Etiquetas** por identificador externo (dirección, txid, outpoint, `group:`), con etiqueta por defecto derivada que el usuario sobrescribe; exportar/importar etiquetas aparte de los datos | `electrum/wallet.py` l.808–820, 1740–1775. Patrón: anotación del usuario indexada por identidad estable, independiente de la existencia del objeto [I] |
| yt-dlp 2026.11.23 (sdist `/tmp/ytdlp-new`, sha256 `1db83772a8de7855…`; Unlicense) | — | `--download-archive` (registro de ids descargados, `in_download_archive`) | Tipos de resultado `playlist`, `multi_video`, `url_transparent`; posprocesadores que derivan resultados (`--split-chapters`, `-k/--keep-video` conserva original y derivado; `--write-subs`) | `yt_dlp/YoutubeDL.py` l.349, 843–861, 1582–1584, 1998, 2080; `yt_dlp/options.py` l.781, 973, 1667, 1806 |
| Kannagi yt-dlp-gui `ae44560` (MIT) | Interfaz de un elemento (ya analizado en §5.1) | — | — | `/tmp/yt-dlp-gui-clone/upstream/source/yt-dlp-gui-kannagi`; ver contradicción C-1 |
| queued-media-downloader `d40f2d1` (Unlicense) | Predecesor: Job, Cola, expansión de playlist → jobs hijos | — | — | Origen del modelo actual de ehangor; ya sucedido (no se reanaliza) |
| GreenTuber (3 APK, sin Git) | Derivado estructural de NewPipe (§15.3) | — | Mismas listas locales y suscripciones que NewPipe (L1–L2) | `/tmp/GreenTuber-example/`; §15.3 y §17.7 |

### 1.2 Escenarios de organización y en qué productos aparecen

Clave: ✔ = mecanismo identificado en código (L2); ✘ = el modelo leído no lo representa
(afirmación de ausencia acotada a las entidades citadas en 1.1, no a todo el producto).

| Escenario | Aparece (✔) | No representado (✘) | Estado en ehangor (en `7f88cfd`) |
|---|---|---|---|
| **E1. Un recurso en varias agrupaciones** | NewPipe (stream en N playlists locales; suscripción en N grupos de feed), vlc-android (medio en N playlists + agrupaciones derivadas simultáneas: carpeta, álbum, género), Electrum (etiqueta sobre cualquier id) | Seal, YTDLnis, VidBee, YTDownload-2026, Parabolic (playlist como atributo único); GD3 (categoría exclusiva) | UC-40 (aceptado: objetivo y flujo básico) define colección = lista ordenada de referencias, pero **no dice explícitamente** si un elemento puede estar en varias colecciones ni si puede repetirse [H: texto de UC-40]; la inferencia de que sí es [I] |
| **E2. Resultado derivado de otro** | VidBee (tarea `transcription`/`conversion` hija por `parentId`), VoiceStudio/VBP (`dub_history`, `export_history`, `generation_history`), GD3 (pasos de unión vídeo+audio), yt-dlp (`--split-chapters`, `--keep-video`), YTDLnis (`downloadSections`, `mergeCuts`) | Seal, NewPipe, Parabolic, YTDownload-2026 | `DerivedResult "*" --> "1..*" JobOutput` (domain-model §1; BR-55; ADR-0035; horizonte H5) |
| **E3. Varias representaciones del mismo contenido** | YTDownload-2026 (resultados tipados en una entrada), YTDLnis (`downloadPath: List`), VidBee (`subtitles` como tarea propia), NewPipe (misiones a/v/s separadas sin enlace), VoiceStudio (`tracks`), OVD (`audioTracks`/`videoTracks`), GD3 (categoría «subtítulo»), vlc-android (`TYPE_SUBTITLE`) | Seal, Parabolic (una ruta por registro) | §13.1 (cardinalidad N) y §13.2 (variante, ampliación, colisión; cinco identidades); ADR-0033 propone N resultados |
| **E4. Trabajo sin agrupación** | Todos (descarga de una URL suelta); explícito en VoiceStudio (`jobs.project_id` anulable), VidBee (`parentId: string \| null`), YTDLnis (`playlistURL` por defecto vacío), Seal (`TypeInfo.URL`) | — | Job sin playlist es el caso base (domain-model: `Job "0..1" --> "*" Job : expande en`) |
| **E5. Agrupación que no es trabajo** | NewPipe (listas locales, grupos de feed), vlc-android (playlists, `VideoGroup`), VoiceStudio (`studio_projects`), YTDLnis (`sources`, con plantilla que *origina* trabajos), VidBee (suscripciones), GD3 (categoría = regla de destino), Parabolic (`DiscoveryResult`, `BatchFileEntry`) | — | UC-40 colección (aceptado), UC-30 suscripción (candidato), UC-42 proyecto (candidato); Cola |
| **E5'. Contraejemplo: agrupación que sí es trabajo** | OVD (grupo con `group_cancel`), VidBee (tarea `playlist` padre), ehangor (job de expansión) | — | Job `EXPANSION` (vocabulario §1; ADR-0009) |
| **E6. Procedencia (de dónde vino un trabajo/resultado)** | VidBee (`origin`, `subscriptionId`), YTDLnis (`HistoryItem.downloadId`) | Seal, Parabolic | `Subscription ..> Job : origina` (domain-model) |
| **E7. Historial ≠ propiedad de archivos** | Problema conocido: YTDLnis CHANGELOG.md l.169 «Fix bug in history when deleting selected item, deletes whole folder in sd card», l.166 «Fix bug in history deleting whole history list»; YTDownload-2026 borra la carpeta con `shutil.rmtree` (ya en §6.1 l.604) | — | §17.6 «Propiedad frente a historial»; BR-18; ADR-0030 |
| **E8. Anotación del usuario** | Electrum (etiquetas), VoiceStudio (`starred`), vlc-android (favoritos) | Resto | Sin concepto en el modelo conceptual [H: domain-model §2] |
| **E9. Duplicado como estado para que decida el usuario** | YTDLnis (`Status.Duplicate`), Seal CHANGELOG.md l.145 (archivo de descargas para omitir duplicados), yt-dlp `--download-archive` | — | §13.2 (BR-32; D-16) |

### 1.3 Terminología observada (para el diccionario; no se adopta ninguna)

| Producto | Trabajo | Contenido | Registro terminado | Agrupación |
|---|---|---|---|---|
| Seal | Task | VideoInfo | DownloadedVideoInfo («download history») | — |
| YTDLnis | DownloadItem | ResultItem | HistoryItem | Source (`ObserveSourcesItem`) |
| NewPipe | Mission | Stream | FinishedMission | Playlist (local/remote), FeedGroup, Subscription |
| VidBee | Task (kind) | — | download_history | Subscription, Library (proyección) |
| GD3 | Task, TaskStep, TaskFile | RemoteFile | — | Category |
| YTDownload-2026 | DownloadTask | VideoInfo | HistoryEntry | — |
| Parabolic | Download | Media | HistoricDownload | DiscoveryResult, BatchFileEntry |
| OVD | (MediaItem en grupo) | MediaItem | — | group |
| VoiceStudio | job | — | dub/generation/export history | project, voice profile |
| vlc-android | — | MediaWrapper | — | Playlist, VideoGroup, Folder, Album, Genre |
| ehangor | Job | Contenido (media key) | (jobs terminados; «la cola no es un historial», §12.1) | Playlist, Colección, Suscripción, Proyecto (cand.) |

**Colisión terminológica [H]:** «resultado» significa en ehangor el *output* de un job
(domain-model §2; BR-29), mientras que `doc/knowledge-base/foundations/process-and-value.rst`
§2 traduce los *outcomes* de PMBOK como «resultados» («entregables → resultados →
beneficios → valor»). En YTDLnis, `ResultItem` es además un resultado de búsqueda/descubrimiento.
[P] La 1.4.0, al hablar de valor y resultados del producto, necesita un término distinto
para *outcome* (p. ej. «resultado de negocio» o «efecto») o una entrada de ambigüedad A-06 en
el modelo conceptual.

## 2. Objetivo B — fundamentos metodológicos (hito 3)

Fuentes primarias disponibles: `/tmp/babok/babok.txt` (de `BABOK_Guide_v3.pdf`),
`/tmp/pmbok8/pmbok8.txt` (de `pmp-8th.pdf`), `/tmp/uml24-src/uml24.txt` (OCR de
`UMLen24hs--.pdf`). RUP: **sin texto fuente** en el entorno. BPM CBOK y modelado de
negocios: solo síntesis secundaria en `/tmp/kaupamex-docs/source/base-cognitiva/` (commit
`8fa9ef9bf`). Nada de esta sección atribuye a una referencia una decisión de ehangor.

| Fundamento | Ubicación en la fuente (verificada ahora) | Ya documentado en ehangor | Técnica concreta aplicable a la 1.4.0 | Falta |
|---|---|---|---|---|
| **BABOK v3 — BACCM** (Change, Need, Solution, Stakeholder, Value, Context) | §2.1, `babok.txt` l.727–775 | **No**: 0 apariciones de «BACCM» o «Core Concept Model» en `doc/` [H] | Usar los seis conceptos como lista de comprobación de la visión: cada afirmación de la visión debe nombrar a qué concepto responde (necesidad, interesado, valor, contexto…) | Una tabla de correspondencia BACCM ↔ secciones de `product/vision.rst` y `business/` |
| **BABOK 6.1–6.4 Strategy Analysis** | 6.1 l.5065, 6.2 l.5442, 6.3 l.5887, 6.4 l.6128 | `framework-integration.rst` §7 (solo correspondencia en tabla); `requirements-analysis.rst` §1 «Necesidad (6.1)» y §2 «Estado actual (6.1)» (sobre continuidad, no sobre la visión) | 6.1 estado actual del *producto* (no solo de la cola); 6.2 estado futuro con horizontes; 6.3 riesgos de la visión; 6.4 estrategia de cambio | 6.2–6.4 aplicados explícitamente a la visión: hoy «6.2 Define» y «6.3 Assess» aparecen una sola vez, en la tabla de correspondencia [H] |
| **BABOK cap. 4 Elicitation and Collaboration** | 4.1–4.5; técnicas 10.25 Interviews l.13932, 10.43 Stakeholder List, Map, or Personas l.16567, 10.45 Survey l.16901, 10.50 Workshops l.17500 | `framework-integration.rst` §7: 4.1 y 4.3 («las instrucciones del Responsable son la fuente principal») | 10.43 para cualificar interesados (la propia §7 dice «su cualificación está en la fase 1.4.0»); 4.3 Confirm Elicitation Results = aprobación del Responsable | 4.2 Conduct Elicitation y 10.43: 0 apariciones [H]. **Límite:** no hay elicitación con usuarios; la visión no puede presentar necesidades de usuarios como verificadas |
| **BABOK cap. 7 RADD** (Requirements Analysis and Design Definition) | 7.1 l.6608, 7.2 l.6916, 7.3 l.7016, **7.4 Define Requirements Architecture l.7199**, 7.5 l.7398, **7.6 Analyze Potential Value and Recommend Solution l.7673** | 7.1, 7.2, 7.3, 7.5 (`framework-integration.rst` §7) | 7.4: comprobar que visión → objetivos → BR → UC forman un todo coherente (la fuente distingue arquitectura de requisitos de trazabilidad, l.7222–7230); 7.6: valor potencial de cada horizonte | 7.4 y 7.6: 0 apariciones [H] |
| **BABOK 10.11 Concept Modelling** | l.11775–11800: organiza el vocabulario del negocio con definiciones independientes del diseño; parte de un glosario | **No** (0 apariciones) [H]; ehangor usa 10.15 Data Modelling y 10.23 Glossary (§15.1) | Es la técnica que corresponde al modelo conceptual de la 1.4.0 (`analysis/domain-model.rst`): sustantivos del dominio, definiciones sin sesgo de datos | Citarla en el modelo conceptual |
| **BABOK 10.4 Benchmarking and Market Analysis** | l.10810 | §5.2 y §15.1 | Lo hecho en el Objetivo A | — |
| Errores de numeración BABOK en ehangor [H] | 10.16 = Decision Analysis (l.12535); 10.17 = Decision Modelling (l.12708); 10.21 = Focus Groups (l.13436); 10.23 = Glossary (l.13756) | `requirements-analysis.rst` l.431 «10.16 Decision Modelling» y l.453 «10.21 Glossary» (§5.2); §15.1 y `framework-integration.rst` §1 usan la numeración correcta | — | [P] corregir esas dos filas de §5.2 (corrección de cita, no semántica) |
| **PMBOK 8 — valor, resultados, beneficios** | Estándar §2 «A System for Value Delivery», §2.1 Creating Value, §2.1.1 Value Delivery Components, §2.1.2 Assessing Project Success (TOC l.194–198); cadena «deliverables used to produce outcomes … outcomes create benefits» l.1246–1249; «Business value is a net quantifiable benefit» l.1135 | `framework-integration.rst` §8; `foundations/process-and-value.rst` §2 (cadena tomada de la síntesis de `kaupamex-docs`, «la referencia toma de PMBOK») | Verificación primaria de la cadena en PMBOK 8 (hecha ahora: l.1246–1249) | `process-and-value.rst` §2 atribuye la cadena a la referencia secundaria; [P] añadir la cita primaria PMBOK 8. Colisión «resultado» (ver §1.3) |
| **PMBOK 8 — visión y hoja de ruta** | Guía, Figura 5-1 «Relationship Among Product Vision, Release Planning, and Iteration Planning» (TOC l.528; texto l.11943–12007; índice «Product roadmap, 146, 147» l.20067); «Roadmapping, 71» (índice l.4338) | `product/product-roadmap.rst` (horizontes H1–H9); `framework-integration.rst` §8 (2.3 Product Management Considerations) | Relación visión → hoja de ruta → versión → iteración, que ehangor ya reparte en niveles de autoridad (§8) | Citar la Figura 5-1 como apoyo de la jerarquía visión/hoja de ruta (hoy no citada) |
| **PMBOK 8 — beneficios** | «Benefits management plan» l.10307–10374 (índice: pp.115–116) | `business/business-objectives.rst` l.42: «el caso de negocio declara beneficios cualitativos y ningún importe» | Declarar cómo y cuándo se comprobaría cada beneficio, sin inventar cifras | No hay artefacto de beneficios; [P] sección dentro de `business-objectives.rst`, no documento nuevo |
| **UML en 24 horas / GRAPPLE** | Hora 15, l.7678–8240; «Recopilación de necesidades» l.7935; «Descubra los procesos de negocios» l.7941 (diagramas de actividades; vocabulario del cliente); «Realice un análisis del dominio» l.7953–7970 (sustantivos → clases, verbos → operaciones; diagrama de clases de alto nivel; «tratan de conceptos, no del sistema») | `methodology/grapple.rst` §3 (actividades 1–6 → visión, procesos, modelo conceptual, vocabulario) y §4; `framework-integration.rst` §9, §14 | Análisis del dominio sobre conceptos del negocio, no del sistema; diagrama de clases conceptual en PlantUML | GRAPPLE supone entrevistas con el cliente: en ehangor la única fuente es el Responsable (límite que debe declararse). El modelo conceptual actual está en **Mermaid** y la norma pide PlantUML para lo nuevo |
| **RUP** (visión, modelado del negocio) | **No disponible** | `framework-integration.rst` §4–§5 («Sin texto en el entorno»); `product/vision.rst` «:Fase RUP: Inicio» | Solo la adaptación ya aprobada del caso de desarrollo (conocimiento documentado) | No se pueden citar secciones de RUP; la plantilla de problema de `vision.rst` §1 no puede atribuirse a RUP con fuente en este entorno |
| **BPM CBOK** | Secundaria: `kaupamex-docs/source/base-cognitiva/bpm/` (26 archivos; `bpm-cbok-*.rst`) | `framework-integration.rst` §5 l.130 («Secundaria consultada»); `kaupamex-inventory.rst` (corpus `REFERENCE`) | Modelado de procesos de negocio para `analysis/processes.rst` (P1–P6) | Fuente primaria; cualquier cita debe marcarse como secundaria |
| **Modelado de negocios (U4 modelo conceptual)** | `kaupamex-docs/source/base-cognitiva/modelado-negocios/mn-u4-modelo-conceptual.rst` (glosario del negocio, recursos y metas, diagramas) | `kaupamex-inventory.rst` l.1551: `QUALIFIED`, `ADAPT` | Glosario del negocio + modelado de recursos y metas para el modelo conceptual | No se ha usado en `analysis/domain-model.rst` |
| **COSMIC** | Corpus en `kaupamex-docs/source/base-cognitiva/cosmic/` | `framework-integration.rst` §10: `DEFER` | Solo como comprobación de consistencia: «grupo de datos» ↔ concepto del modelo conceptual; «usuario funcional» ↔ actor | Sin cambio: medir sigue en `DEFER` |
| **OAIS** (CCSDS 650.0-M-3, *Magenta Book*, diciembre 2024) | `kaupamex-docs/source/base-cognitiva/oais/ccsds-650-0-m-3.txt`: Archival Information Collection l.860, Content Information l.910, Provenance Information l.1161, Representation Information l.1190 | `kaupamex-inventory.rst` l.1558: `EXCLUDED`, `DEFER` (reingresa con la retención) | Vocabulario normalizado para E3 (representaciones), E6 (procedencia) y E1/E5 (colecciones) | [P] reconsiderar como referencia conceptual de vocabulario (no de archivo); decisión del Responsable |

## 3. Objetivo C — inventario persistente de referencias (§121) (hito 4)

**Inventario existente:** `doc/knowledge-base/research/reference-inventory.rst` (16 filas
+ disposición de reutilización). Los commits de las referencias de producto **no** están en
ese inventario: están en `requirements-analysis.rst` §5.1, §15.2 y §16.1. No tengo el texto
de §123 de la instrucción; tomo como lista de §123 la de la tarea recibida (supuesto).

### 3.1 Estado comprobado en `/tmp` (2026-11-28)

| Referencia | Disponible | Commit / integridad | Historial | Licencia (archivo) | Investigación previa en ehangor | Mecanismos aprovechables para la 1.4.0 | Restricción concreta |
|---|---|---|---|---|---|---|---|
| Seal | `/tmp/Seal` | `5a4f5fb9` (2026-11-25) | completo, 1443 | GPL-3.0 (`LICENSE`) | §5.1, §15.2 | Task con identidad url+tipo+preferencias; modo privado; subcarpetas | No incorporar código (GPL-3.0 vs Unlicense) |
| VidBee | `/tmp/VidBee` (+ `/tmp/VidBee-d483045` docs históricas; `/tmp/ref-new/VidBee` duplicado superficial) | `587f0d0` (2026-11-21) | completo, 343 | MIT | §15.2 | `TaskKind` con derivados hijos; procedencia `origin`/`subscriptionId`; «Library» como proyección | MIT: copiable con aviso; doc de diseño citado inexistente |
| Ghost-Downloader-3 | `/tmp/Ghost-Downloader-3` | `b824a78f` (2026-11-25) | completo, 1805 | GPL-3.0 | §15.2 | `TaskStep`/`TaskFile`; categoría exclusiva con destino | GPL-3.0 |
| YTDownload-2026 | `/tmp/YTDownload-2026` | `0abda8e` (2026-07-02) | completo, 33 | **ninguno** | §5.1 | `HistoryEntry` con resultados tipados | Solo ideas (todos los derechos reservados) |
| GreenTuber-example | `/tmp/GreenTuber-example` (sin Git) | SHA-256 de APK en §15.2 | — | desconocida | §15.2, §15.3, §17.7 | Ninguno nuevo (derivado de NewPipe) | APK modificados firmados por terceros: solo análisis estático |
| VoiceStudio | `/tmp/VoiceStudio` | `d9061408c` (2026-11-26) | completo, 8419 | AGPL-3.0 (`LICENSE`, `LICENSE-NOTICE.md`) | §5.1, §15.2, §16, §17.3–§17.4 | `jobs.project_id` anulable; proyecto ≠ job | AGPL-3.0 |
| VoiceBlueprintPro | `/tmp/VoiceBlueprintPro` | `e9a2a63` (2026-11-22) | completo, 89 | AGPL-3.0 (`LICENSE`, `NOTICE`) | §5.1, §16, §17.3 | Igual esquema que VoiceStudio | AGPL-3.0 |
| LibVLCSharp | `/tmp/libvlcsharp` | `dca4f53` (2026-11-03) | completo, 1299 | LGPL-2.1 | `libvlcsharp-android-17.rst` | Ninguno para organización | LGPL-2.1 |
| vlc-android | `/tmp/vlc-android` | `17fbcc953` (2026-11-26) | completo, 18448 | GPL-2.0 (`COPYING`) | `vlc-android-android-17.rst` | Medialibrary: playlists N:M, agrupaciones derivadas, `includeMissing`, favoritos | GPL-2.0 |
| Electron Cash | `/tmp/Electron-Cash` | `eb4313601` (2026-11-18) | completo, 12840 | MIT (`LICENCE`) | §16.1, §16.8 | (ya usado para Android/Chaquopy) | MIT |
| Electrum | `/tmp/electrum` | `fa102a250` (2026-11-26) | completo, 21123 | MIT (`LICENCE`) | §16.1, §16.8 | Etiquetas por identidad, exportables aparte | MIT |
| yt-dlp (sdist) | `/tmp/ytdlp-new/yt_dlp-2026.11.23` (+ `.tar.gz`) | sha256 `1db83772a8de7855…` (sin Git) | — | Unlicense | §5.1, §7.1; ADR-0002 | `_type` playlist/multi_video; `--download-archive`; posprocesadores derivados | Ninguna |
| yt-dlp-gui-clone | `/tmp/yt-dlp-gui-clone` (sin Git propio) | contiene yt-dlp `f264a6cb` (tag 2026.10.26) y Kannagi `ae44560` | — | propio (antecedente) | Mencionado como espacio de análisis en §5.1 (2026.10.26) | Su `README.md` declara `doc/` «instantánea congelada»; la documentación vigente se trasladó a queued-media-downloader | No editar; antecedente histórico |
| Kannagi yt-dlp-gui | `/tmp/yt-dlp-gui-clone/upstream/source/yt-dlp-gui-kannagi` | **`ae44560c94fd`** (2026-11-02), origin `github.com/kannagi0303/yt-dlp-gui` | **superficial** (1 commit, `.git/shallow`) | MIT (`LICENSE.txt`) | §5.1 | — | El README declara: «This version is no longer maintained or updated», remite a yt-dlp-gui-v2 |
| queued-media-downloader | `/tmp/queued-media-downloader` | `d40f2d1` (2026-11-26) | completo, 114 | Unlicense | Sucesión; inventario | Todo (material propio) | Ninguna (propio) |
| NewPipe | `/tmp/gt-ref/NewPipe` | `62c87aa6b` (2026-11-24) | completo, 12441 | GPL-3.0 | §15.2 | Listas locales N:M; grupos de feed N:M | GPL-3.0 |
| NewPipeExtractor | `/tmp/gt-ref/NewPipeExtractor` | `ebc0b8c8` (2026-11-23) | completo, 3385 | GPL-3.0 | §15.2 | — | GPL-3.0 |
| YTDLnis | `/tmp/ref-new/ytdlnis` | `0c2fd4eb` (2026-11-24) | completo, 4783 | GPL-3.0 | §15.2, §15.5 | Estados `Saved`/`Duplicate`; `ResultItem`; fuentes observadas | GPL-3.0 |
| Parabolic | `/tmp/ref-new/Parabolic` (+ `/tmp/ref-history/Parabolic-docs`) | `1118e6a3` (2026-06-28) | completo, 3832 | MIT | §15.2 | `DiscoveryResult`; exportar M3U | MIT |
| Open Video Downloader | `/tmp/ref-new/youtube-dl-gui` | `c402ee3` (2026-08-01) | completo, 1064 | AGPL-3.0-or-later | §15.2 | Grupo como unidad de trabajo | AGPL; su `AGENTS.md` es dato |
| YoutubeDL (iOS) | `/tmp/ref-new/YoutubeDL` | `6b5e506` (2023-07-30) | completo, 79 | MIT | §15.2 | — | — |
| Edge0, Janas, kimi-k3-in-c, GD3 histórico, VoiceStudio histórico | `/tmp/ref-history/*` | §16.1 | — | §16.1 | §16 | Fuera del alcance de la 1.4.0 | — |
| BABOK v3 | `/tmp/babok` | PDF + `babok.txt` | — | IIBA | `framework-integration.rst` | §2 de este archivo | Parafrasear |
| PMBOK 8 | `/tmp/pmbok8` | PDF + `pmbok8.txt` | — | PMI | ídem | ídem | Parafrasear |
| UML en 24 horas | `/tmp/uml24-src` | PDF OCR + `uml24.txt` | — | — | `grapple.rst` | ídem | Figuras no se reproducen |
| kaupamex-docs | `/tmp/kaupamex-docs` | `8fa9ef9bf` (2026-11-24) | completo, 6248 | propio | `kaupamex-analysis.rst`, `kaupamex-inventory.rst` | `mn-u4-modelo-conceptual.rst`; OAIS; BPM CBOK | Propio: copiar con procedencia |
| Thyrox, Sphinx | `/tmp/thyrox` (`59dfd027b`, superficial), `/tmp/sphinx` (`035a07c`, superficial) | — | — | — | inventariados | Fuera del objeto de esta investigación | — |
| RUP | **no disponible** | — | — | — | `framework-integration.rst` §4 | — | No citar secciones |

### 3.2 Contradicciones con lo documentado

- **C-1 [H] Kannagi sí tiene Git.** `requirements-analysis.rst` §5.1 («Sin Git ni versión
  declarada»), §10 l.1703 («no tiene versión ni historial») y §15.2 («Kannagi … no tienen
  historial Git») contradicen el estado actual: clon superficial con commit `ae44560`
  (2026-11-02) y origin `kannagi0303/yt-dlp-gui`. [Hip] El `.git` pudo existir ya en el
  análisis anterior (fechas de archivo 2026-11-23) y no detectarse. Además el proyecto se
  declara sin mantenimiento.
- **C-2 [H] Numeración BABOK** en §5.2 (l.431 y l.453): ver §2.
- **C-3 [H] Colisión «resultado»** output vs *outcome*: ver §1.3.
- **C-4 [H]** El modelo conceptual (`analysis/domain-model.rst`) está en Mermaid; la regla
  vigente de la 1.4.0 exige PlantUML para diagramas nuevos (no se pide migrar lo existente;
  un diagrama *modificado* en la 1.4.0 tendría que decidirse).

### 3.3 Altas y cambios propuestos a `reference-inventory.rst` [P]

1. **Fila agregada «Referencias de producto analizadas por el predecesor»:** añadir las que
   faltan (NewPipeExtractor, Open Video Downloader, YoutubeDL para iOS) y un enlace a §15.2
   y §16.1 como fuente de commits; o desagregar en una fila por producto con commit y
   licencia (tabla 3.1). Desagregar evita depender de `requirements-analysis.rst` para la
   procedencia.
2. **Kannagi:** identificación `ae44560` (superficial), MIT, «sin mantenimiento según su
   README»; corregir C-1 en §5.1, §10 y §15.2 (corrección factual).
3. **yt-dlp:** añadir la identificación del sdist (ruta y SHA-256) junto a la versión.
4. **Alta: espacio de análisis `yt-dlp-gui-clone`** como antecedente histórico congelado
   (no fuente vigente), con yt-dlp `f264a6cb` (2026.10.26).
5. **kaupamex-docs:** mencionar el uso en la 1.4.0 de `modelado-negocios/mn-u4` y, si el
   Responsable lo acepta, de OAIS como vocabulario.
6. **BABOK:** ampliar «Uso» con BACCM (§2.1), 7.4, 7.6 y 10.11 si la 1.4.0 los aplica.
7. **PMBOK 8:** ampliar «Uso» con Figura 5-1 (visión/hoja de ruta) y el plan de beneficios.
8. **Nota de disponibilidad:** `/tmp/ref-new/VidBee` es un duplicado superficial de
   `/tmp/VidBee`; la fuente de cita es `/tmp/VidBee`.

## 4. Implicaciones para el modelo conceptual (inferencias y preguntas; no decisiones)

- [I] Las referencias muestran dos familias: **trabajo con atributos de agrupación**
  (Seal, YTDLnis, VidBee, YTDownload, Parabolic: playlist como atributo de un único padre) y
  **agrupación como entidad con tabla de unión** (NewPipe, vlc-android: N:M, sin relación con
  las descargas). Ninguna referencia leída une ambas cosas: agrupaciones N:M del usuario que
  además contengan trabajos y resultados heterogéneos, que es lo que UC-40 plantea.
- [I] Agrupación ≠ trabajo es la norma (E5); el contraejemplo (OVD, VidBee `playlist`,
  ehangor `EXPANSION`) es siempre la **expansión de una URL**, no una organización del usuario.
- [I] Lo derivado (E2) aparece siempre como trabajo hijo o como historial propio, nunca
  como miembro de una agrupación del usuario.
- Preguntas para el Responsable (decisiones pendientes, no resueltas aquí):
  - Q1. ¿Puede un elemento estar en varias colecciones y repetirse en una (UC-40)?
  - Q2. ¿Una variante (otra calidad) y un complementario (subtítulo) son el *mismo
    contenido* con varias representaciones o elementos distintos en una colección?
  - Q3. ¿La anotación del usuario (etiqueta, favorito; E8) es necesidad del producto? Sin
    evidencia en ehangor.
  - Q4. ¿Qué término usa ehangor para *outcome* (C-3)?
  - Q5. ¿OAIS entra como referencia de vocabulario (hoy `DEFER`)?

## 5. Limitaciones

- Lectura estática de código; ningún producto se ejecutó. Niveles: L2 salvo lo citado de §15
  con su nivel original.
- Las ausencias (✘) se limitan a las entidades leídas; un producto puede tener otra
  agrupación en código no examinado (interfaz, preferencias).
- No se leyeron issues remotos: solo `CHANGELOG.md` de YTDLnis y Seal y lo ya citado de VidBee
  (`docs/vidbee-issue-triage.md` en `581b6af`, §15.4).
- No dispongo del texto de §123 de la instrucción; la lista de §3.1 sigue la tarea recibida.
- La extracción de PMBOK 8 está desordenada en las páginas de figuras; los números de página
  proceden del índice del propio texto.

## 6. Trabajo restante / traspaso

- Ningún documento de `/tmp/ehangor` fue modificado (solo lectura). Las propuestas [P] de
  §2 y §3.3 requieren a quien tenga autoridad sobre `reference-inventory.rst`,
  `requirements-analysis.rst` (§5.1, §5.2, §10, §15.2), `process-and-value.rst` y
  `domain-model.rst`.

Estado: COMPLETADO (2026-11-28).
