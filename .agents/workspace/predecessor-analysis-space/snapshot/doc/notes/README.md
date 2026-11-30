# Registro de decisiones de arquitectura (ADR)

Cada decisión se registra en un archivo con: contexto, opciones consideradas, decisión y consecuencias.

| ADR | Decisión | Estado |
|---|---|---|
| [0001](adr-0001-project-scope.md) | Alcance inicial: cola de descargas sin GUI | Aceptada |
| [0002](adr-0002-pinned-yt-dlp-version.md) | Versión de yt-dlp fijada (2026.10.26) | Aceptada |
| [0003](adr-0003-packaging-with-uv-and-pyproject.md) | Empaquetado con uv y `pyproject.toml` | Aceptada |
| [0004](adr-0004-windows-x64-target-platform.md) | Plataforma objetivo: Windows x64 | Aceptada |
| [0005](adr-0005-vendored-ffmpeg-lgpl-shared.md) | ffmpeg incluido en el repositorio (LGPL compartida) | Aceptada |
| [0006](adr-0006-ffmpeg-resolution-and-verification.md) | Resolución y verificación de ffmpeg | Aceptada (término actualizado por 0014) |
| [0007](adr-0007-project-license-unlicense.md) | Licencia del proyecto: The Unlicense | Aceptada |
| [0008](adr-0008-process-based-worker-pool.md) | Pool fijo de workers en procesos | Aceptada (a validar en el prototipo; completada por 0013) |
| [0009](adr-0009-playlist-expansion-into-jobs.md) | Expansión de playlists en trabajos individuales | Aceptada (ajustada por 0012) |
| [0010](adr-0010-sqlite-persistent-queue.md) | Cola persistente en SQLite | Aceptada (términos actualizados por 0014) |
| [0011](adr-0011-code-conventions.md) | Convenciones de código | Aceptada |
| [0012](adr-0012-no-download-archive-no-database-triggers.md) | Sin `download_archive` ni triggers con reglas de negocio | Aceptada |
| [0013](adr-0013-process-tree-terminator-abstraction.md) | Abstracción `ProcessTreeTerminator` | Aceptada |
| [0014](adr-0014-use-case-structure-and-vocabulary.md) | Estructura por casos de uso y vocabulario | Aceptada |

## Convenciones de este registro

- Nombre de archivo: `adr-NNNN-<titulo-en-ingles>.md` ([ADR-0011](adr-0011-code-conventions.md)).
- Una decisión aceptada no se edita para cambiarla: se crea un ADR nuevo que la reemplaza y se marca la anterior como *Reemplazada por ADR-NNNN*. Si el ADR nuevo solo ajusta una parte o renombra términos, la anterior recibe una nota que remite a él.
