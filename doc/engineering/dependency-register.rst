.. _engineering-dependency-register:

========================
Registro de dependencias
========================

:Responsabilidad: las dependencias externas que ehangor usa realmente: qué son, de dónde salen, cómo se verifican y qué capacidad aportan.
:Estado: registro de la instrucción ehangor 1.0.0 (§67 a §72), comprobado el 2026-11-27 contra ``uv.lock``, el manifiesto de ffmpeg y el entorno de desarrollo (Linux x86_64); §5 (ubicación de la build) añadido en la 1.4.0 el 2026-11-28.

.. _engineering-dependency-register-1-registro:

1. Registro
-----------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dependencia
     - Naturaleza
     - Versión
     - Procedencia
     - Plataforma y arquitectura
     - Licencia
     - Integridad
     - Descubrimiento
     - Capacidad requerida
     - Pruebas
     - Restricciones
   * - Python
     - Intérprete
     - ≥ 3.11 (``requires-python``); 3.13.18 en desarrollo
     - El que uv descarga o encuentra
     - Windows x64, Linux x86_64 (``[tool.uv] environments``)
     - PSF
     - Gestionada por uv
     - uv
     - Ejecutar el producto
     - Todas
     - Sin Python preinstalado obligatorio (UC-01)
   * - uv
     - Gestor de entorno
     - La que instale el User; 0.11.32 en desarrollo; el backend de construcción es ``uv_build>=0.11,<0.12``
     - Instalación del User
     - Ambas
     - MIT o Apache 2.0
     - —
     - ``PATH``
     - Instalar versiones exactas de ``uv.lock``
     - Hook ``pre-push`` y gates
     - ADR-0003
   * - yt-dlp
     - Librería
     - ``2026.11.23`` (fijada, ADR-0002)
     - PyPI, por ``uv.lock``
     - Independiente
     - The Unlicense
     - Hash de ``uv.lock``
     - Import (solo ``media_extraction``)
     - Extracción, selección de formatos, descarga, postprocesadores
     - ``tests/media_extraction`` (contrato y servidor local)
     - Procedimiento de actualización (SUP-S01)
   * - yt-dlp-ejs
     - Librería (extra ``default``)
     - 0.8.0
     - PyPI
     - Independiente
     - Según su paquete
     - Hash de ``uv.lock``
     - Import por yt-dlp
     - Resolver retos de JavaScript de YouTube
     - Indirectas
     - Cambia con yt-dlp
   * - deno
     - Programa (extra ``deno``, rueda de PyPI)
     - 2.9.8
     - PyPI
     - Ruedas por plataforma
     - MIT
     - Hash de ``uv.lock``
     - Paquete ``deno`` del entorno
     - Ejecutar el JavaScript que yt-dlp-ejs necesita
     - ``diagnose`` (UC-01)
     - —
   * - Otras transitivas de yt-dlp
     - Librerías
     - brotli 1.2.1, certifi 2026.11.20, mutagen 1.48.1, pycryptodomex 3.24.2, requests 2.34.2, urllib3 2.8.0, websockets 17.4
     - PyPI
     - Según su paquete
     - Según su paquete
     - Hash de ``uv.lock``
     - Import
     - Red, cifrado, metadatos
     - Indirectas
     - Cambian con yt-dlp
   * - ffmpeg y ffprobe (Windows)
     - Programas de terceros
     - ``n9.0.2-39-g7adfbe40dc`` (``win64-lgpl-shared``)
     - Release fechada de BtbN ``autobuild-2026-10-31-12-59``
     - Windows x64
     - LGPL v3 o posterior (comprobada en los binarios)
     - SHA-256 del zip y de cada archivo en `el manifiesto <https://github.com/NestorMonroy/ehangor/blob/main/third_party/ffmpeg/SOURCE.md>`__; caché por tamaño y fecha
     - Orden de ADR-0006: ``ffmpeg_path``, build gestionada, ``PATH``
     - Unir audio y video (Merger), extraer audio (FFmpegExtractAudio), comprobar resultados (ffprobe)
     - ``tests/ffmpeg_discovery``, ``tests/scripts/test_acquire_ffmpeg.py``, ``tests/command_line/test_ffmpeg_locations.py``; pruebas ``windows`` de arranque
     - Obtenida con ``scripts.acquire_ffmpeg``; nunca versionada (ADR-0038); instalada fuera del repositorio, en ``<datos del usuario>/ehangor/ffmpeg/<build>/`` (ADR-0039, §5)
   * - DLL de la build
     - Bibliotecas compartidas
     - ``avcodec-63``, ``avdevice-63``, ``avfilter-12``, ``avformat-63``, ``avutil-61``, ``swresample-7``, ``swscale-10``
     - Las de la build
     - Windows x64
     - LGPL v3 o posterior
     - SHA-256 del manifiesto
     - Junto a ``ffmpeg.exe``
     - Las de ffmpeg
     - Las de la build
     - Sustituibles por otras compiladas desde el código fuente
   * - ffmpeg y ffprobe (Linux, desarrollo)
     - Programas del sistema
     - 6.1.1 en el entorno de desarrollo
     - Paquete del sistema
     - Linux x86_64
     - Según la distribución
     - No se verifica (fuente ``SYSTEM_PATH``, «version not validated»)
     - ``PATH``
     - Las mismas
     - Pruebas de integración de ``tests/command_line``
     - No es evidencia de la build de Windows
   * - SQLite
     - Biblioteca del intérprete
     - 3.53.1 en desarrollo
     - Módulo ``sqlite3`` de Python
     - Ambas
     - Dominio público
     - —
     - Stdlib
     - Cola persistente
     - ``tests/job_storage``
     - Solo ``run`` cambia el estado (SUP-C04)
   * - Sistema operativo
     - Plataforma
     - Windows 10/11 x64 (objetivo); Linux (desarrollo)
     - —
     - —
     - —
     - —
     - —
     - Procesos de los workers; Job Objects en Windows; grupos de procesos en POSIX
     - ``tests/workers``; pruebas ``windows``
     - Smart App Control desactivado (ADR-0026)

Las herramientas de desarrollo (Ruff, mypy, import-linter, pytest, Sphinx, Furo; MyST y sphinxcontrib-mermaid, con su dependencia transitiva PyYAML, se retiraron en la 1.4.0) están fijadas en ``uv.lock`` por los grupos ``dev`` y ``docs``; no las usa el producto.

.. _engineering-dependency-register-2-equivalencia-de-ffmpeg-72:

2. Equivalencia de ffmpeg (§72)
-------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Comprobación
     - Linux (este entorno)
     - Windows
   * - ``ffmpeg -version`` y ``ffprobe -version``
     - El localizador lee la versión del ffmpeg del ``PATH`` (6.1.1) en ``diagnose`` y en ``run``
     - Pruebas ``windows`` de arranque de la build gestionada; no ejecutadas aquí
   * - Configuración de la build
     - —
     - Lectura estática de los binarios: ``LGPL version 3 or later``, ``--enable-version3``, sin ``--enable-gpl`` ni ``--enable-nonfree``
   * - Unión de audio y video
     - ``test_separate_video_and_audio_are_merged_with_ffmpeg`` (MPEG-4 y AAC) y ``test_audio_only_never_reuses_or_deletes_the_video_of_another_job`` (WebM: VP9 y Opus), con un servidor local
     - Pendiente de la campaña
   * - Extracción de audio
     - ``test_audio_only_keeps_only_the_audio`` (FFmpegExtractAudio)
     - Pendiente de la campaña
   * - Remux
     - **No aplica al alcance implementado:** el producto no configura conversión de contenedor; pertenece a UC-02 (contenedor y conversión), sin implementar
     - —
   * - Integridad de los resultados
     - Las pruebas comprueban con ffprobe los streams del archivo final
     - Pendiente de la campaña
   * - Cancelación con ffmpeg en curso
     - Pruebas de terminación del árbol de procesos (``tests/workers``) con grupos de procesos POSIX
     - Job Objects: pendiente de la campaña (ADR-0029)
   * - Procedencia e integridad de la build
     - —
     - Descarga del 2026-11-27 desde la URL fechada: SHA-256 del zip y de los 9 archivos de ``bin/`` y de ``LICENSE.txt`` coinciden con el manifiesto (prueba ``network``)

**Declaración:** no hubo un entorno Windows real en esta instrucción. Las pruebas de Linux usan otro ffmpeg (6.1.1, del sistema) y no son evidencia del comportamiento de la build de Windows.

.. _engineering-dependency-register-3-pendiente-de-cualificacion:

3. Pendiente de cualificación
-----------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Pendiente
     - Asociado a
   * - Build de ffmpeg
     - Adecuación comercial: licencias de cada biblioteca enlazada (por ejemplo, ``libopenh264``) y derechos sobre códecs. El nombre ``lgpl`` no basta (§69)
     - H-10; D-18 y R-29 (recodificación)
   * - Build de ffmpeg
     - Arranque y capacidades en Windows
     - Campaña de Windows (no iniciada)
   * - yt-dlp, yt-dlp-ejs, deno
     - Actualización controlada y reversible
     - UC-27, BR-44, D-8
   * - Firma de los binarios
     - Los binarios que el proyecto ejecuta no están firmados
     - ADR-0026
   * - Plataformas móviles
     - Disponibilidad de ffmpeg y de un intérprete
     - H3, H4; diseño, Parte 3, §18.9

.. _engineering-dependency-register-4-estado-de-ffmpeg-110:

4. Estado de ffmpeg (1.1.0)
---------------------------

Comprobado el 2026-11-27 sobre el árbol versionado (``git ls-files``), en la instrucción ehangor 1.1.0 (§61 y §62).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Pregunta
     - Resultado
     - Evidencia
   * - ¿Hay binarios en el repositorio?
     - No
     - 0 archivos ``.exe`` o ``.dll`` versionados
   * - ¿Hay contenido en ``vendor/``?
     - No
     - 0 archivos versionados; el directorio no existe
   * - ¿Se usa Git LFS?
     - No
     - Sin ``.gitattributes`` y sin ``filter=lfs`` en el árbol
   * - ¿Cómo se resuelven ``ffmpeg`` y ``ffprobe``?
     - En el orden de ``FfmpegSource`` (``ehangor/ffmpeg_discovery/ffmpeg_locator.py``): ruta configurada, build gestionada, ``PATH`` (ADR-0006)
     - Código y FR-01.6
   * - ¿Cómo se establece la procedencia?
     - Manifiesto ``third_party/ffmpeg/SOURCE.md``: URL fechada de la release, nombre de la build y código fuente
     - Único archivo versionado de ``third_party/``
   * - ¿Cómo se comprueba la versión?
     - ``-version`` en ``diagnose`` y en ``run``; en Linux, aviso si la versión del ``PATH`` no está validada
     - §2
   * - ¿Cómo se comprueba la integridad?
     - SHA-256 del zip y de cada archivo, en la obtención y en el localizador
     - §2
   * - ¿Diferencias de plataforma?
     - La build gestionada es la de Windows (``win64-lgpl-shared``); Linux usa el ffmpeg del sistema
     - §1
   * - ¿Licencias y atribuciones?
     - LGPL v3 o posterior de la build, declarada en ``LICENSE`` y en el manifiesto
     - §1
   * - ¿Mecanismo de preparación?
     - ``scripts/acquire_ffmpeg.py``, idempotente; deja la build en ``third_party/ffmpeg/<build>/``, ignorada por ``.gitignore`` (regla de la línea 23)
     - Script y ``.gitignore``

**Conclusión:** la transición de la 1.0.0 se mantiene. Los binarios no son código fuente de ehangor, ``vendor/`` no se usa y la resolución es reproducible. **Condiciones sin resolver**, que dependen de decisiones abiertas y no se corrigen aquí: la adecuación comercial de la build (H-10), su arranque en Windows (campaña no iniciada) y la firma de binarios (ADR-0026). Siguen en el §3.

.. _engineering-dependency-register-5-ubicacion-de-la-build-de-ffmpeg-140:

5. Ubicación de la build de ffmpeg (1.4.0)
------------------------------------------

Comprobado el 2026-11-28 en Linux x86_64, en la instrucción ehangor 1.4.0 (grupo V, §141 a §148), tras :doc:`ADR-0039 </architecture/decisions/adr-0039-ffmpeg-build-in-user-data-directory>`. El §4 conserva el estado de la 1.1.0; esta sección no lo reescribe.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Pregunta
     - Resultado
     - Evidencia
   * - ¿Dónde se instala la build?
     - ``<datos del usuario>/ehangor/ffmpeg/<build>/``. Windows: ``%LOCALAPPDATA%`` (por omisión ``~/AppData/Local``); Linux y otros: ``$XDG_DATA_HOME`` absoluto (por omisión ``~/.local/share``)
     - ``composition_root.user_data_directory`` y ``managed_ffmpeg_directory``; ``tests/command_line/test_ffmpeg_locations.py``
   * - ¿Puede quedar dentro del repositorio?
     - No por omisión; la obtención rechaza un destino que, resuelto (enlaces simbólicos incluidos), cae dentro del proyecto
     - ``scripts/acquire_ffmpeg.py`` (``ensure_outside_repository``); pruebas ``test_folder_inside_the_repository_is_rejected_before_writing`` y ``test_link_that_resolves_into_the_repository_is_rejected``
   * - ¿Dónde están el manifiesto, la descarga, los temporales, la configuración y la caché?
     - Manifiesto versionado en ``third_party/ffmpeg/SOURCE.md``; zip en una carpeta temporal del sistema, borrada al terminar (sin caché persistente de descargas); extracción en una carpeta temporal junto a la build; ``ffmpeg_path`` en la configuración; caché de verificación en ``state_directory``
     - ADR-0039, tabla de la decisión
   * - ¿Cambió el orden de resolución?
     - No: ``ffmpeg_path``, build gestionada, ``PATH``; mismos errores. La ubicación anterior no se busca
     - ``tests/ffmpeg_discovery/test_file_system_ffmpeg_locator.py`` sin cambios
   * - ¿Qué pasa con una build en la ubicación anterior?
     - La obtención la avisa y no la borra; el producto la ignora; ``.gitignore`` sigue impidiendo versionarla
     - ``test_build_in_the_previous_location_is_reported_and_kept``
   * - ¿Se trasladó la build de este entorno?
     - Sí: verificada contra el manifiesto (``verify_build``, nombre de la build, SHA-256 de ``LICENSE.txt``), copiada a ``/root/.local/share/ehangor/ffmpeg/``, idéntica (``diff -r``), «already present and verified» (código 0, dos veces); después se retiró la carpeta interna del clon de trabajo
     - Pruebas ``ffmpeg``: 12 dependientes, 8 satisfactorias, 4 deseleccionadas, antes y después de retirar la carpeta interna
   * - ¿Está verificada en Windows?
     - No: la rama de ``%LOCALAPPDATA%`` se prueba con entradas simuladas; las pruebas ``windows`` quedan para la campaña de Windows
     - ADR-0039, consecuencias
