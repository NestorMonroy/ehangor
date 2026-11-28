.. _architecture-decisions-adr-0039-ffmpeg-build-in-user-data-directory:

=============================================================
ADR-0039: Build gestionada de ffmpeg en los datos del usuario
=============================================================

:Estado: Aceptada
:Fecha: 2026-11-28
:Autoridad: instrucción operativa ehangor 1.4.0, grupo V (§141 a §148), emitida por el Responsable.
:Ajusta: :doc:`ADR-0038 </architecture/decisions/adr-0038-ffmpeg-outside-the-repository>` (solo la ubicación de la build obtenida; el manifiesto, la obtención, la verificación y la localización no cambian) y :doc:`ADR-0006 </architecture/decisions/adr-0006-ffmpeg-resolution-and-verification>` (dónde está la build del segundo paso).

Contexto
--------

ADR-0038 sacó los binarios de ffmpeg del control de versiones, pero los dejó en ``third_party/ffmpeg/<build>/``, dentro del árbol del repositorio y excluidos solo por ``.gitignore``. Medición de la 1.3.0 (:ref:`plan de continuidad, §12.1 <project-management-continuity-plan-12-1-ubicacion-de-la-build-de-ffmpeg-117>`): 149 MB dentro del árbol de trabajo; la exclusión no los saca del árbol. La 1.3.0 no autorizaba cambiar la resolución del producto y lo dejó como decisión del Responsable; la instrucción 1.4.0 (grupo V) ordena la resolución física: los binarios gestionados no deben quedar dentro del repositorio fuente.

Hechos comprobados el 2026-11-28 (Linux x86_64):

- ``composition_root.managed_ffmpeg_directory()`` devolvía ``project_root()/third_party/ffmpeg``, que contenía a la vez el manifiesto y la build; ``scripts.acquire_ffmpeg --directory`` usaba esa misma carpeta para las dos cosas.
- ``FileSystemFfmpegLocator`` recibe por inyección la carpeta de la build y el manifiesto; el orden (``ffmpeg_path``, build gestionada, ``PATH``) no depende de dónde esté la build.
- ``settings_loader`` rechaza cualquier variable ``EHANGOR_*`` que no sea una clave de configuración («Unknown environment variable»).
- El JAR de PlantUML ya se obtiene fuera del repositorio, en ``$XDG_CACHE_HOME/ehangor-tools/plantuml/`` con anulación por ``PLANTUML_JAR`` (``tools/documentation/diagrams/plantuml.py``, ``managed_jar``).

Opciones consideradas
---------------------

1. **Mantener ``third_party/ffmpeg/<build>/`` ignorada.** Contradice la dirección de la instrucción: ignorar no basta.
2. **Otra carpeta del repositorio** (``vendor/``, ``state/``, otra ignorada). Mismo defecto; ``state_directory`` además depende de la configuración del usuario (motivo por el que ADR-0038 la descartó).
3. **Caché del usuario** (``$XDG_CACHE_HOME``, como PlantUML). La especificación XDG reserva la caché para datos no esenciales que se pueden borrar sin aviso; la build es necesaria en tiempo de ejecución del producto en Windows, a diferencia del JAR, que solo usa una herramienta de documentación.
4. **Datos del usuario por convención de la plataforma.** Ubicación de datos persistentes de la aplicación, fuera de cualquier clon.

Decisión
--------

**Opción 4.** Separación de responsabilidades:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Ubicación
     - Versionado
   * - Dependencia instalada (build verificada)
     - ``<datos del usuario>/ehangor/ffmpeg/<build>/``. Windows: ``%LOCALAPPDATA%`` (por omisión ``~/AppData/Local``). Linux y otros sistemas: ``$XDG_DATA_HOME`` si es una ruta absoluta (por omisión ``~/.local/share``)
     - No
   * - Manifiesto (procedencia, SHA-256, licencia)
     - ``third_party/ffmpeg/SOURCE.md``, en el repositorio; sigue siendo la autoridad de los hashes
     - Sí
   * - Zip descargado
     - Carpeta temporal del sistema (``tempfile``); se borra al terminar. No hay caché persistente de descargas: ``--archive`` cubre la obtención por otra vía
     - No
   * - Extracción a medias
     - Carpeta temporal junto a la build (mismo sistema de archivos, para colocarla con un ``rename``); nunca ocupa la carpeta de la build
     - No
   * - Configuración
     - ``ffmpeg_path`` en ``config.toml``, ``EHANGOR_FFMPEG_PATH`` o la línea de comandos (sin cambios)
     - No
   * - Caché de verificación
     - ``<state_directory>/ffmpeg-verification.json`` (sin cambios)
     - No

- **Resolución:** ``composition_root.user_data_directory()`` aplica la regla de la plataforma; ``managed_ffmpeg_directory()`` devuelve ``<datos>/ehangor/ffmpeg`` y ``ffmpeg_manifest_file()`` el manifiesto del repositorio. El localizador conserva el orden de ADR-0006 y sus errores; la build solo se busca en la nueva carpeta. **No hay búsqueda en la ubicación anterior.**
- **Obtención:** ``scripts.acquire_ffmpeg`` lee ``--manifest`` (por omisión, el versionado) e instala en ``--directory`` (por omisión, la nueva carpeta). Antes de escribir, compara la carpeta de destino **resuelta** (enlaces simbólicos incluidos) con la del proyecto y la rechaza si cae dentro (código 2). Si queda una build en la ubicación anterior, lo avisa sin borrarla: es una ayuda de transición de la obtención, no un paso de la resolución.
- **Sin variable de anulación propia.** ``XDG_DATA_HOME`` y ``LOCALAPPDATA`` ya permiten mover la carpeta, y ``ffmpeg_path`` sigue siendo la vía del usuario para un ffmpeg propio. Una variable ``EHANGOR_*`` que no sea clave de configuración haría fallar la carga (hecho citado); hacerla clave cambiaría el contrato de configuración (SUP-F03), que esta decisión no necesita.
- **macOS:** sigue la regla XDG. No es plataforma objetivo y la build es ``win64``: el localizador nunca la usa fuera de Windows.
- **``.gitignore``:** la regla ``/third_party/ffmpeg/*/`` se conserva como protección para no versionar por error una build que siga en la ubicación anterior; ya no es el mecanismo que la mantiene fuera.

Consecuencias
-------------

- Un clon no contiene binarios ni en el árbol de trabajo; la build se obtiene **una vez por usuario y máquina**, no por clon, y la comparten los clones y *worktrees* del mismo usuario.
- Quien tenía la build en ``third_party/ffmpeg/<build>/`` debe ejecutar de nuevo ``uv run python -m scripts.acquire_ffmpeg`` (o mover la carpeta a la nueva ubicación, que la obtención verifica sin descargar) y después borrar la antigua; la obtención lo avisa.
- Procedencia, integridad, idempotencia, licencia (``LICENSE.txt`` de la build, LGPL v3 o posterior) y la versión de ADR-0018 no cambian.
- **Verificado en Linux** (2026-11-28): la build existente se verificó contra el manifiesto, se trasladó a ``~/.local/share/ehangor/ffmpeg/``, la obtención la encontró «already present and verified» y las 12 pruebas con dependencia de ffmpeg dieron 8 satisfactorias y 4 deseleccionadas (3 ``windows``, 1 ``network``) tras retirar la carpeta interna.
- **No verificado en Windows:** la rama ``%LOCALAPPDATA%`` se prueba con entradas simuladas en Linux, y las pruebas ``windows`` que ejecutan la build desde la nueva ubicación quedan para la campaña de Windows (ADR-0021). Tampoco se ha comprobado ``%LOCALAPPDATA%`` con perfiles itinerantes ni rutas con caracteres no ASCII.
