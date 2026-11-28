.. _architecture-decisions-adr-0006-ffmpeg-resolution-and-verification:

=============================================
ADR-0006: Resolución y verificación de ffmpeg
=============================================

:Estado: Aceptada
:Fecha: 2026-11-22
:Nota: en ehangor, el segundo paso es la build gestionada de ``third_party/ffmpeg/<build>/``, verificada contra su manifiesto, y el mensaje de un archivo que falta indica ``scripts.acquire_ffmpeg`` (:doc:`ADR-0038 </architecture/decisions/adr-0038-ffmpeg-outside-the-repository>`).
:Nota: la build gestionada se instala en los datos del usuario (``<datos>/ehangor/ffmpeg/<build>/``), fuera del árbol del repositorio (:doc:`ADR-0039 </architecture/decisions/adr-0039-ffmpeg-build-in-user-data-directory>`); el orden de la búsqueda no cambia.
:Nota: el comando ``doctor`` se llama ``diagnose`` desde :doc:`ADR-0014 </architecture/decisions/adr-0014-use-case-structure-and-vocabulary>`.

Contexto
--------

Con ffmpeg en el repositorio (:doc:`ADR-0005 </architecture/decisions/adr-0005-vendored-ffmpeg-lgpl-shared>`) no hay paso de descarga, pero los binarios pueden faltar, estar corruptos o ser punteros de Git LFS si se clonó sin LFS. yt-dlp-gui busca los ejecutables en subcarpetas anidadas; ese enfoque es lento en discos modestos y ambiguo si hay varias copias.

Decisión
--------

**Orden de resolución explícito:**

1. Ruta configurada por el usuario (variable de entorno o configuración).
2. ``vendor/ffmpeg/`` del proyecto.
3. ``PATH`` del sistema, con aviso de versión no validada.

**Verificación automática al arrancar la cola,** antes de procesar trabajos:

- Existen ``ffmpeg.exe`` y ``ffprobe.exe`` y responden a ``-version``.
- El SHA-256 completo se calcula solo la primera vez o cuando cambian el tamaño o la fecha del archivo (guardados en un archivo de estado).
- Si un binario es un puntero de Git LFS (archivo de texto de ~130 bytes), el mensaje indica ejecutar ``git lfs pull``.

**Comando** ``doctor``: muestra qué ffmpeg, ffprobe y deno se usan, sus versiones y el resultado de la verificación.

La ruta resultante se pasa a yt-dlp en el parámetro ``ffmpeg_location``.

Consecuencias
-------------

- Los fallos se detectan al inicio, no al final de una descarga.
- El usuario no ejecuta ningún paso de preparación.
- La lógica vive en un módulo de resolución independiente que la cola consulta antes de crear cada ``YoutubeDL``, reutilizable por una GUI futura.
