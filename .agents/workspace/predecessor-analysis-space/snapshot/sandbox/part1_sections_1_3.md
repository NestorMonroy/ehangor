## 1. Principios de diseño

1. **La arquitectura revela intención** (principio de nombres #9). Al abrir el paquete se ven los **componentes del dominio** (`jobs`, `job_queue`, `workers`, `media_extraction`…), no categorías técnicas como `domain/`, `application/` o `use_cases/` ([ADR-0016](../notes/adr-0016-component-packages-and-flat-layout.md)).
2. **Un paquete por componente, con su contrato y sus implementaciones**, como en yt-dlp (`downloader/` contiene `FileDownloader` y sus descargadores) y en FFmpeg (`libavcodec/` contiene `FFCodec` y sus códecs).
3. **Cada componente expone una API pública en su `__init__.py`**, como las cabeceras públicas de FFmpeg; el resto del paquete es interno ([ADR-0017](../notes/adr-0017-ffmpeg-inspired-public-api-and-dependency-graph.md)).
4. **Motor y programa separados**, como las librerías y `fftools/` en FFmpeg. Los componentes son el motor; `command_line/` es el programa que los ensambla, y el único que conoce las implementaciones.
5. **Los casos de uso son módulos con nombre de acción** (`enqueue_media.py`, `cancel_job.py`) dentro del componente al que pertenecen (#12).
6. **Grafo de dependencias declarado y comprobado**, como los `*_deps` de FFmpeg: `import-linter` falla si alguien lo rompe.
7. **Reglas comprobables sin herramientas** (#13). `job_queue/` se prueba con dobles de los contratos, sin yt-dlp, sin SQLite y sin procesos.
8. **Solo los módulos `yt_dlp_*` de `media_extraction/` importan `yt_dlp`.** Si una actualización rompe el contrato ([ADR-0002](../notes/adr-0002-pinned-yt-dlp-version.md)), el impacto queda ahí.

### Qué se toma de yt-dlp y de FFmpeg, y qué no

| Proyecto | Se toma | No se toma |
|---|---|---|
| yt-dlp | Un paquete por componente del dominio; contrato e implementaciones juntos; paquete en la raíz, sin `src/`; pruebas fuera del paquete | `YoutubeDL.py` (4.552 líneas, 70 métodos públicos, 140 parámetros en un diccionario); `utils/` (`_utils.py`: 5.747 líneas); archivos `common.py`; la CLI en `__init__.py`; estado mutable en `globals.py` |
| FFmpeg | Motor (librerías) separado de los programas (`fftools/`); API pública mínima por componente; dependencias declaradas y comprobadas; registro explícito de implementaciones | Librerías compiladas y distribuidas por separado (tenemos un solo producto); prefijos `libav*`, `sws`, `ff_` (en C suplen la falta de espacios de nombres; aquí serían codificaciones, #6); carpetas de miles de archivos; `cmdutils.c` |

---

## 2. Estructura de paquetes

```text
queued-media-downloader/               Proyecto (nombre de la distribución)
├── pyproject.toml                     module-root = "" y contratos de import-linter
├── uv.lock
├── README.md
├── LICENSE                            The Unlicense + excepción de vendor/ffmpeg
├── vendor/ffmpeg/<version>-win64-lgpl-shared/
├── doc/
├── tests/                             Mismos paquetes que el código (tests/jobs/, tests/job_queue/…)
│   └── doubles/                       Dobles de los contratos
└── queued_media_downloader/           Paquete de Python (espacio de nombres)
    ├── __main__.py                    Llama a command_line; incluye el guard de spawn
    │
    ├── jobs/                          Qué es un job
    │   ├── __init__.py                API pública: Job, JobKind, JobStatus, MediaKey, job events…
    │   ├── job.py
    │   ├── job_lifecycle.py           Transiciones permitidas
    │   ├── job_events.py
    │   ├── media_key.py
    │   ├── playlist_context.py
    │   ├── download_options.py
    │   └── failure_reason.py
    │
    ├── job_queue/                     Lo que el usuario hace con la cola
    │   ├── __init__.py                API pública: EnqueueMedia, RunQueue, CancelJob…
    │   ├── enqueue_media.py
    │   ├── run_queue.py
    │   ├── cancel_job.py
    │   ├── retry_job.py
    │   ├── list_jobs.py
    │   ├── show_job.py
    │   ├── purge_finished_jobs.py
    │   ├── recover_interrupted_jobs.py
    │   └── job_event_applier.py       Interno: lo usa run_queue
    │
    ├── job_storage/                   Dónde se guardan los jobs
    │   ├── __init__.py                API pública: JobStore, JobRequestInbox
    │   ├── job_store.py               Contrato
    │   ├── job_request_inbox.py       Contrato
    │   ├── sqlite_connection.py       Implementación (interna)
    │   ├── sqlite_job_store.py        Implementación (interna)
    │   ├── sqlite_job_request_inbox.py
    │   └── migrations/0001_create_jobs.sql
    │
    ├── workers/                       Quién ejecuta los jobs
    │   ├── __init__.py                API pública: WorkerPool
    │   ├── worker_pool.py             Contrato
    │   ├── process_worker_pool.py
    │   ├── thread_worker_pool.py      Para el prototipo
    │   ├── worker_loop.py
    │   ├── worker_instructions.py     RunJob, CancelJob, ShutDown
    │   ├── process_tree_terminator.py         Contrato interno del componente (ADR-0013)
    │   └── windows_process_tree_terminator.py
    │
    ├── media_extraction/              Cómo se expande y se descarga
    │   ├── __init__.py                API pública: MediaSource (no importa yt_dlp)
    │   ├── media_source.py            Contrato
    │   ├── yt_dlp_media_source.py
    │   ├── yt_dlp_parameters.py
    │   ├── output_template_builder.py
    │   ├── progress_event_translator.py
    │   ├── failure_classifier.py
    │   └── recording_postprocessors.py
    │
    ├── ffmpeg_discovery/              Dónde está ffmpeg y si es válido
    │   ├── __init__.py                API pública: FfmpegLocator, FfmpegInstallation
    │   ├── ffmpeg_locator.py          Contrato
    │   ├── vendored_ffmpeg_locator.py
    │   └── ffmpeg_binary_verifier.py
    │
    ├── diagnostics/
    │   ├── __init__.py                API pública: DiagnoseEnvironment
    │   └── diagnose_environment.py
    │
    ├── configuration/
    │   ├── __init__.py                API pública: Settings, load_settings
    │   ├── settings.py
    │   └── settings_loader.py
    │
    └── command_line/                  El programa (como fftools/ en FFmpeg)
        ├── __init__.py                API pública: main
        ├── composition_root.py        Ensambla las implementaciones para la línea de comandos
        ├── command_parser.py
        └── job_presenter.py
```

- **Carpeta del proyecto con guiones y paquete con guiones bajos:** la forma del nombre indica qué es cada nivel ([ADR-0015](../notes/adr-0015-project-and-package-name.md)). El nombre del paquete se repite porque en Python el nombre del `import` es el nombre de la carpeta; es la misma regla que FFmpeg aplica con `#include "libavformat/avformat.h"`.
- **Sin `src/`:** `uv sync` instala el proyecto en modo editable, de modo que el import apunta a la misma carpeta con o sin `src/` (comprobado con `uv_build` y `module-root = ""`). El proyecto no se publica en PyPI ([ADR-0005](../notes/adr-0005-vendored-ffmpeg-lgpl-shared.md)).
- **El ensamblaje pertenece al programa:** una GUI futura sería otro paquete hermano de `command_line/`, con su propio `composition_root.py` (por ejemplo, con otra presentación o con `ThreadWorkerPool`).

---

## 3. Reglas de dependencia

1. **Cada componente se usa solo a través de su `__init__.py`.** `job_queue/` escribe `from queued_media_downloader.job_storage import JobStore`; nunca importa `job_storage.sqlite_job_store`.
2. **El `__init__.py` exporta contratos y tipos, nunca implementaciones.** `job_storage/__init__.py` exporta `JobStore`, no `SqliteJobStore`.
3. **Solo `command_line/composition_root.py` importa módulos internos de otros componentes**, para crear las implementaciones. Cumple la función de los registros de yt-dlp (`get_suitable_downloader`) y de FFmpeg (`allcodecs.c`), pero explícito y en un solo lugar.
4. **Dentro de un componente, los módulos se importan entre sí libremente.**
5. **Solo los módulos `yt_dlp_*` importan `yt_dlp`.**
6. **Sin ciclos:** cada componente solo depende de componentes de niveles inferiores.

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
    CommandLine["command_line (programa)"]
    JobQueue["job_queue"]
    Diagnostics["diagnostics"]
    Workers["workers"]
    MediaExtraction["media_extraction"]
    JobStorage["job_storage"]
    FfmpegDiscovery["ffmpeg_discovery"]
    Jobs["jobs"]
    Configuration["configuration"]
    YtDlpLibrary[("yt_dlp 2026.10.26")]
    VendoredFfmpeg[("vendor/ffmpeg")]

    CommandLine --> JobQueue
    CommandLine --> Diagnostics
    CommandLine --> Configuration
    JobQueue --> JobStorage
    JobQueue --> Workers
    JobQueue --> Jobs
    Diagnostics --> FfmpegDiscovery
    Diagnostics --> JobStorage
    Workers --> MediaExtraction
    Workers --> Jobs
    JobStorage --> Jobs
    MediaExtraction --> Jobs
    MediaExtraction --> YtDlpLibrary
    FfmpegDiscovery --> VendoredFfmpeg

    classDef default fill:#1e293b,stroke:#94a3b8,stroke-width:1px,color:#f1f5f9
    classDef focal fill:#1e3a8a,stroke:#60a5fa,color:#f1f5f9
    classDef external fill:#172032,stroke:#475569,color:#94a3b8
    class Jobs,JobQueue focal
    class YtDlpLibrary,VendoredFfmpeg external
```

- `command_line/composition_root.py` importa además los módulos internos con las implementaciones de todos los componentes; no se dibuja para no saturar el diagrama.
- `workers/` recibe una fábrica de `MediaSource` que inyecta `composition_root`; la fábrica es una función de módulo, para que pueda enviarse a otro proceso.

### Comprobación automática

Las reglas se declaran en `pyproject.toml` y las comprueba `import-linter` (dependencia de desarrollo; comando `lint-imports`). Configuración validada con `import-linter` 2.17 sobre un paquete de prueba con esta estructura: pasa con la estructura correcta y detecta los ciclos y los imports de módulos internos.

```toml
[tool.importlinter]
root_package = "queued_media_downloader"

# Regla 6: sin ciclos. Un nivel solo depende de niveles inferiores;
# los componentes de un mismo nivel (separados por "|") no se importan entre sí.
[[tool.importlinter.contracts]]
name = "Components only depend on lower components"
type = "layers"
containers = ["queued_media_downloader"]
layers = [
    "command_line",
    "job_queue | diagnostics",
    "workers",
    "media_extraction | job_storage | ffmpeg_discovery",
    "jobs | configuration",
]

# Reglas 1 a 3: un contrato por componente. Fuera del componente, solo su
# __init__.py; la única excepción es composition_root.
[[tool.importlinter.contracts]]
name = "job_storage is only used through its public API"
type = "protected"
protected_modules = ["queued_media_downloader.job_storage.*"]
allowed_importers = [
    "queued_media_downloader.job_storage",
    "queued_media_downloader.command_line.composition_root",
]

# ... un contrato igual para jobs, job_queue, workers, media_extraction,
# ffmpeg_discovery, diagnostics y configuration.

# Regla 5: yt_dlp solo dentro de media_extraction.
[[tool.importlinter.contracts]]
name = "Only media_extraction imports yt_dlp"
type = "forbidden"
source_modules = ["queued_media_downloader"]
forbidden_modules = ["yt_dlp"]
ignore_imports = ["queued_media_downloader.media_extraction.** -> yt_dlp"]
```

- **Un contrato `protected` por componente, no uno compartido:** en la prueba, proteger varios componentes en un solo contrato autoriza a cada paquete a usar el interior de los demás.
- **Regla 5** (`forbidden` sobre `yt_dlp`) queda pendiente de validar cuando exista el código real, porque requiere que `yt_dlp` esté instalado para analizar los imports externos.

---

