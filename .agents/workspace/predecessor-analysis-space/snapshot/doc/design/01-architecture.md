# Diseño — Parte 1: arquitectura, dominio y ciclo de vida

- **Estado:** Borrador para revisión (versión 2: organizada por casos de uso)
- **Fecha:** 2026-11-22
- **Base:** [vocabulario](00-vocabulary.md) y [ADR-0001 a ADR-0014](../notes/README.md)

---

## 1. Principios de diseño

1. **La arquitectura revela intención** (principio de nombres #9). Al abrir el código, lo primero visible son los **casos de uso** y las **reglas de la cola**, no las capas técnicas ([ADR-0014](../notes/adr-0014-use-case-structure-and-vocabulary.md)).
2. **Los casos de uso guían la estructura** (#12). Cada acción del usuario es un módulo en `use_cases/`.
3. **Las herramientas son plugins** (#10). yt-dlp, SQLite, procesos, ffmpeg y la línea de comandos se conectan a las reglas, nunca al revés.
4. **Las dependencias apuntan hacia dentro** (#11). `download_queue/` no importa nada del proyecto; `use_cases/` solo importa `download_queue/`; los plugins implementan las interfaces de `download_queue/`.
5. **Reglas comprobables sin herramientas** (#13). Los casos de uso se prueban con dobles de las interfaces, sin yt-dlp, sin SQLite y sin procesos.
6. **Solo `media_extraction/` importa `yt_dlp`.** Si una actualización rompe el contrato ([ADR-0002](../notes/adr-0002-pinned-yt-dlp-version.md)), el impacto queda ahí.

---

## 2. Estructura de paquetes

```text
yt-dlp-gui-clone/
├── pyproject.toml
├── uv.lock
├── LICENSE                          The Unlicense + excepción de vendor/ffmpeg
├── vendor/ffmpeg/<version>-win64-lgpl-shared/
├── doc/
└── src/yt_dlp_gui_clone/
    ├── __main__.py                  Punto de entrada: guard de spawn y main()
    ├── composition_root.py          Crea los plugins y los conecta con los casos de uso
    │
    ├── use_cases/                   Lo que el usuario puede hacer
    │   ├── enqueue_media.py
    │   ├── run_queue.py
    │   ├── cancel_job.py
    │   ├── retry_job.py
    │   ├── list_jobs.py
    │   ├── show_job.py
    │   ├── purge_finished_jobs.py
    │   ├── recover_interrupted_jobs.py
    │   ├── diagnose_environment.py
    │   └── worker_event_applier.py  Aplica los worker events a los jobs (usado por run_queue)
    │
    ├── download_queue/              Reglas de la cola: entidades e interfaces que necesitan
    │   ├── job.py                   Job, JobKind, JobStatus
    │   ├── media_key.py             MediaKey
    │   ├── playlist_context.py      PlaylistContext
    │   ├── download_options.py      DownloadOptions
    │   ├── job_lifecycle.py         Transiciones permitidas entre estados
    │   ├── failure_reason.py        FailureReason
    │   ├── worker_events.py         Worker events
    │   ├── job_store.py             Interfaz JobStore
    │   ├── job_request_inbox.py     Interfaz JobRequestInbox
    │   ├── worker_pool.py           Interfaz WorkerPool
    │   ├── media_source.py          Interfaz MediaSource
    │   └── ffmpeg_locator.py        Interfaz FfmpegLocator
    │
    ├── job_storage/                 Plugin: persistencia en SQLite
    │   ├── sqlite_connection.py
    │   ├── sqlite_job_store.py
    │   ├── sqlite_job_request_inbox.py
    │   └── migrations/0001_create_jobs.sql
    ├── job_execution/               Plugin: workers en procesos (o hilos)
    │   ├── process_worker_pool.py
    │   ├── thread_worker_pool.py    Para el prototipo; misma interfaz
    │   ├── worker_loop.py           Bucle que ejecuta jobs dentro del worker
    │   ├── worker_instructions.py   RunJob, CancelJob, ShutDown
    │   ├── process_tree_terminator.py         Interfaz interna (ADR-0013)
    │   └── windows_process_tree_terminator.py
    ├── media_extraction/            Plugin: yt-dlp (único módulo que lo importa)
    │   ├── yt_dlp_media_source.py
    │   ├── yt_dlp_parameters.py     DownloadOptions -> parámetros de YoutubeDL
    │   ├── output_template_builder.py
    │   ├── progress_event_translator.py
    │   ├── failure_classifier.py    Excepciones de yt-dlp -> FailureReason
    │   └── recording_postprocessors.py  SelectedFormatRecorder, FinalPathRecorder
    ├── ffmpeg_discovery/            Plugin: localización y verificación de ffmpeg
    │   ├── vendored_ffmpeg_locator.py
    │   └── ffmpeg_binary_verifier.py
    ├── command_line/                Plugin: interfaz de línea de comandos
    │   ├── command_parser.py
    │   └── job_presenter.py
    └── configuration/
        ├── settings.py
        └── settings_loader.py
```

Lectura de la estructura de arriba abajo: **qué se puede hacer** (`use_cases/`), **con qué reglas** (`download_queue/`) y **con qué herramientas** (cada plugin, nombrado por su propósito y no por "infraestructura").

---

## 3. Dependencias entre módulos

Las flechas significan "depende de". `composition_root` es el único módulo que conoce todas las implementaciones.

```mermaid
---
config:
  theme: base
  darkMode: true
  themeVariables:
    background:         "#0f172a"
    primaryColor:       "#1e293b"
    primaryTextColor:   "#f1f5f9"
    primaryBorderColor: "#94a3b8"
    lineColor:          "#cbd5e1"
    secondaryColor:     "#334155"
    tertiaryColor:      "#1e3a8a"
    noteBkgColor:       "#1e3a8a"
    noteTextColor:      "#f1f5f9"
---
graph TD
    subgraph Entry["Entrada"]
        CompositionRoot["composition_root"]
        CommandLine["command_line"]
    end
    subgraph Core["Núcleo"]
        UseCases["use_cases"]
        DownloadQueue["download_queue"]
    end
    subgraph Plugins["Plugins"]
        JobStorage["job_storage (SQLite)"]
        JobExecution["job_execution (procesos)"]
        MediaExtraction["media_extraction"]
        FfmpegDiscovery["ffmpeg_discovery"]
    end
    YtDlpLibrary[("yt_dlp 2026.10.26")]
    VendoredFfmpeg[("vendor/ffmpeg")]

    CompositionRoot --> CommandLine
    CompositionRoot --> JobStorage
    CompositionRoot --> JobExecution
    CompositionRoot --> MediaExtraction
    CompositionRoot --> FfmpegDiscovery
    CommandLine --> UseCases
    UseCases --> DownloadQueue
    JobStorage --> DownloadQueue
    JobExecution --> DownloadQueue
    MediaExtraction --> DownloadQueue
    FfmpegDiscovery --> DownloadQueue
    MediaExtraction --> YtDlpLibrary
    FfmpegDiscovery --> VendoredFfmpeg

    classDef default fill:#1e293b,stroke:#94a3b8,stroke-width:1px,color:#f1f5f9
    classDef cluster fill:#1e3a8a,stroke:#94a3b8,stroke-width:1px,color:#f1f5f9
    classDef focal fill:#1e3a8a,stroke:#60a5fa,color:#f1f5f9
    classDef external fill:#172032,stroke:#475569,color:#94a3b8
    class UseCases,DownloadQueue focal
    class YtDlpLibrary,VendoredFfmpeg external
```

- **Ningún plugin depende de otro.** `job_execution` no importa `media_extraction`: el worker recibe una fábrica de `MediaSource` que inyecta `composition_root`. La fábrica es una función de módulo, para que pueda enviarse a otro proceso.
- **`command_line` es un plugin como los demás.** Una GUI futura sería otro plugin que llama a los mismos casos de uso.

---

## 4. Reglas de la cola: entidades e interfaces

```mermaid
---
config:
  theme: base
  darkMode: true
  themeVariables:
    background:         "#0f172a"
    primaryColor:       "#1e293b"
    primaryTextColor:   "#f1f5f9"
    primaryBorderColor: "#f1f5f9"
    lineColor:          "#cbd5e1"
    secondaryColor:     "#334155"
    tertiaryColor:      "#1e3a8a"
    noteBkgColor:       "#1e3a8a"
    noteTextColor:      "#f1f5f9"
---
classDiagram
    class Job {
        +JobId id
        +JobKind kind
        +JobStatus status
        +str url
        +JobId parent_id
        +MediaKey media_key
        +str title
        +str selected_format_id
        +PlaylistContext playlist_context
        +DownloadOptions download_options
        +int attempt_count
        +FailureReason failure_reason
        +str failure_message
        +str output_path
    }
    class JobKind {
        <<enumeration>>
        EXPANSION
        DOWNLOAD
    }
    class JobStatus {
        <<enumeration>>
        PENDING
        RUNNING
        CANCELLATION_REQUESTED
        COMPLETED
        FAILED
        CANCELLED
        SKIPPED
    }
    class MediaKey {
        <<value object>>
        +str extractor_key
        +str media_id
    }
    class PlaylistContext {
        <<value object>>
        +str playlist_id
        +str playlist_title
        +int playlist_index
        +int playlist_entry_count
    }
    class DownloadOptions {
        <<value object>>
        +str format_selector
        +str download_directory
        +str output_template
        +bool audio_only
    }
    class FailureReason {
        <<enumeration>>
        NETWORK
        EXTRACTOR_OUTDATED
        GEO_RESTRICTED
        UNAVAILABLE
        UNSUPPORTED_URL
        POSTPROCESSING
        FILESYSTEM
        WORKER_CRASHED
        UNKNOWN
    }
    class JobStore {
        <<interface>>
        +create(job) JobId
        +create_many(jobs) list~JobId~
        +get(job_id) Job
        +update(job) None
        +get_next_pending(limit) list~Job~
        +get_children(parent_id) list~Job~
        +has_active_download(media_key) bool
        +delete_by_status(statuses) int
    }
    class JobRequestInbox {
        <<interface>>
        +create(job_request) None
        +get_unprocessed() list~JobRequest~
        +mark_processed(request_id) None
    }
    class WorkerPool {
        <<interface>>
        +submit(job) None
        +request_cancellation(job_id) None
        +terminate_worker_running(job_id) None
        +collect_events(timeout_seconds) list~WorkerEvent~
        +count_idle_workers() int
        +shut_down() None
    }
    class MediaSource {
        <<interface>>
        +expand(job, publish) None
        +download(job, publish) None
    }
    class FfmpegLocator {
        <<interface>>
        +locate() FfmpegInstallation
    }

    Job --> JobKind
    Job --> JobStatus
    Job --> MediaKey
    Job --> PlaylistContext
    Job --> DownloadOptions
    Job --> FailureReason
    JobStore ..> Job : stores
    WorkerPool ..> Job : runs
    MediaSource ..> Job : processes

    classDef default fill:#1e293b,stroke:#94a3b8,color:#f1f5f9
    classDef interface fill:#0f2942,stroke:#38bdf8,color:#f1f5f9
    classDef enumeration fill:#2d1b4e,stroke:#a78bfa,color:#f1f5f9
    cssClass "JobStore,JobRequestInbox,WorkerPool,MediaSource,FfmpegLocator" interface
    cssClass "JobKind,JobStatus,FailureReason" enumeration
```

### Decisiones de modelado

- **Una entidad para los dos tipos de job.** Expansión y descarga comparten estado, cola y pool; solo cambia qué método de `MediaSource` se invoca.
- **`MediaKey` como objeto de valor.** Agrupa `extractor_key` y `media_id`, que siempre viajan juntos: reduce argumentos (`has_active_download(media_key)` en lugar de dos parámetros) y da nombre a la identidad de un contenido.
- **`JobStore` y `JobRequestInbox` separados** (segregación de interfaces). `cancel_job` y `retry_job` solo necesitan registrar peticiones; no deben depender de todas las operaciones de persistencia de jobs.
- **`WorkerPool` sin argumentos booleanos.** `request_cancellation` (cooperativa) y `terminate_worker_running` (forzada) son dos operaciones con dos nombres; antes eran un solo método con `force=True`.
- **`selected_format_id` vacío hasta que el worker lo elige.** Se fija en el primer intento y se reutiliza al reanudar ([ADR-0010](../notes/adr-0010-sqlite-persistent-queue.md)).
- **`FailureReason` es una clasificación de dominio,** no la excepción de yt-dlp. `failure_classifier.py` traduce. `EXTRACTOR_OUTDATED` indica que probablemente haga falta actualizar yt-dlp.
- **El estado de una playlist no se almacena:** se deriva de sus hijos.
- **`publish`** es la función con la que `MediaSource` envía worker events; no sabe si viajan por una cola entre procesos o entre hilos.

---

## 5. Worker events

Los workers solo comunican worker events; `worker_event_applier` los aplica a los jobs. Son objetos inmutables y serializables (no contienen el `info_dict` de yt-dlp).

| Worker event | Lo publica | Efecto |
|---|---|---|
| `JobStarted` | Ambos tipos | `PENDING` → `RUNNING` |
| `SingleMediaFound(media_key, title)` | Expansión | La URL era un solo contenido: `kind` pasa a `DOWNLOAD` y vuelve a `PENDING` |
| `PlaylistEntriesFound(playlist_entries)` | Expansión | Crea jobs hijos por lotes; los duplicados quedan `SKIPPED` |
| `FormatSelected(selected_format_id)` | Descarga | Guarda el formato antes de que empiece la descarga |
| `DownloadProgressed(downloaded_bytes, total_bytes, bytes_per_second, eta_seconds)` | Descarga | No se persiste; se reenvía a la presentación |
| `PostprocessingProgressed(postprocessor_name, postprocessing_stage)` | Descarga | No se persiste; se reenvía a la presentación |
| `JobCompleted(output_path)` | Ambos tipos | → `COMPLETED` |
| `JobFailed(failure_reason, failure_message)` | Ambos tipos | → `FAILED` |
| `JobCancelled` | Ambos tipos | → `CANCELLED` |

`FormatSelected` se obtiene con un postprocessor propio de yt-dlp (`SelectedFormatRecorder`, registrado con `when='before_dl'`). El progreso no se persiste: escribir en SQLite varias veces por segundo desgastaría un disco modesto sin ayudar a reanudar, que depende de los `.part`.

---

## 6. Ciclo de vida de un job

La máquina de estados es la misma para expansión y descarga. Las reglas viven en `download_queue/job_lifecycle.py`: cualquier transición no listada se rechaza.

```mermaid
---
config:
  theme: base
  darkMode: true
  themeVariables:
    background:         "#0f172a"
    primaryColor:       "#1e293b"
    primaryTextColor:   "#f1f5f9"
    primaryBorderColor: "#94a3b8"
    lineColor:          "#cbd5e1"
    specialStateColor:  "#f1f5f9"
    secondaryColor:     "#334155"
    tertiaryColor:      "#1e3a8a"
    noteBkgColor:       "#1e3a8a"
    noteTextColor:      "#f1f5f9"
---
stateDiagram-v2
    [*] --> PENDING : enqueued or found in playlist
    [*] --> SKIPPED : duplicate or unavailable

    PENDING --> RUNNING : submitted to worker
    PENDING --> CANCELLED : cancel

    RUNNING --> COMPLETED : JobCompleted
    RUNNING --> FAILED : JobFailed
    RUNNING --> CANCELLATION_REQUESTED : cancel
    RUNNING --> PENDING : recovered at startup
    RUNNING --> PENDING : SingleMediaFound

    CANCELLATION_REQUESTED --> CANCELLED : JobCancelled or worker terminated
    CANCELLATION_REQUESTED --> COMPLETED : finished first

    FAILED --> PENDING : retry
    CANCELLED --> PENDING : retry

    COMPLETED --> [*]
    SKIPPED --> [*]

    classDef terminal fill:#0f2942,stroke:#38bdf8,color:#f1f5f9
    classDef failure fill:#1a0a0a,stroke:#f87171,color:#fca5a5
    class COMPLETED,SKIPPED terminal
    class FAILED failure
```

### Reglas

- **Toda URL entra como expansión.** Sin extraer no se sabe si es un contenido o una playlist. Si resulta ser un solo contenido (`SingleMediaFound`), el job pasa a descarga y vuelve a `PENDING`.
- **`CANCELLATION_REQUESTED` es un estado explícito.** La cancelación cooperativa no es inmediata: el job puede terminar antes de recibirla.
- **Cancelación forzada:** si el worker no confirma en `cancellation_grace_seconds`, el pool termina su process tree y el job pasa a `CANCELLED`.
- **Recuperación al arrancar** (`recover_interrupted_jobs`): `RUNNING` → `PENDING` y `CANCELLATION_REQUESTED` → `CANCELLED`.
- **Reintento:** `FAILED` y `CANCELLED` vuelven a `PENDING` e incrementan `attempt_count`. `SKIPPED` no se reintenta.
- **Cancelar una playlist** cancela su expansión y todos sus hijos no terminados.
- **Una expansión termina en `COMPLETED`** cuando encontró todas sus playlist entries, no cuando sus hijos terminan de descargar.

---

## 7. Continúa en

[Parte 2: flujos, persistencia y operación](02-flows-persistence-and-operations.md).
