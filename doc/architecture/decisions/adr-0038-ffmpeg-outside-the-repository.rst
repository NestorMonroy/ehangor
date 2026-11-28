.. _architecture-decisions-adr-0038-ffmpeg-outside-the-repository:

==================================================================================
ADR-0038: ffmpeg fuera del repositorio, obtenido y verificado contra un manifiesto
==================================================================================

:Estado: Aceptada
:Fecha: 2026-11-27
:Autoridad: instrucción operativa ehangor 1.0.0, §66 a §73, emitida por el Responsable.
:Reemplaza: :doc:`ADR-0005 </architecture/decisions/adr-0005-vendored-ffmpeg-lgpl-shared>` (elige su opción C, antes descartada).
:Nota: la ubicación de la build obtenida (``third_party/ffmpeg/<build>/``, apartado «Ubicación» de la decisión) la ajusta :doc:`ADR-0039 </architecture/decisions/adr-0039-ffmpeg-build-in-user-data-directory>`: la build se instala en los datos del usuario, fuera del árbol del repositorio. El resto de esta decisión sigue vigente.
:Ajusta: :doc:`ADR-0006 </architecture/decisions/adr-0006-ffmpeg-resolution-and-verification>` (el segundo paso de la búsqueda), :doc:`ADR-0007 </architecture/decisions/adr-0007-project-license-unlicense>` (la excepción de licencia ya no cubre contenido del repositorio), :doc:`ADR-0018 </architecture/decisions/adr-0018-ffmpeg-build-selection>` (la build elegida no cambia; cambia dónde vive) y :doc:`ADR-0020 </architecture/decisions/adr-0020-repository-branching-and-lfs>` (Git LFS deja de usarse).

Contexto
--------

En el predecesor, la build ``n9.0.2-39-g7adfbe40dc-win64-lgpl-shared`` (unos 151 MiB) estaba en ``vendor/ffmpeg/`` con Git LFS. El Responsable decidió que los binarios no pasen a ehangor por ``vendor/`` ni se trasladen automáticamente con Git LFS, sin reducir las capacidades implementadas: el repositorio debe contener la información y los mecanismos para resolver, localizar y cualificar la dependencia de forma reproducible.

Hechos comprobados el 2026-11-27:

- Los objetos LFS del predecesor estaban disponibles (los 9 archivos de ``bin/`` empiezan por ``MZ``; no son punteros).
- La URL fechada del ``SOURCE.md`` del predecesor responde. El zip descargado tiene el SHA-256 registrado (``e907b01f…ed4c0``) y cada archivo extraído tiene el SHA-256 registrado; ``LICENSE.txt`` coincide con el del predecesor.
- Los binarios contienen la cadena ``LGPL version 3 or later`` y una configuración sin ``--enable-gpl`` ni ``--enable-nonfree`` (detalle en el manifiesto).

Mecanismos existentes reutilizables: ``FileSystemFfmpegLocator`` (orden configurado → build del proyecto → ``PATH``), la verificación de cada archivo contra el SHA-256 registrado, la caché de hashes por tamaño y fecha, y ``diagnose``.

Opciones consideradas
---------------------

1. **Exigir un ffmpeg propio** (``ffmpeg_path`` o ``PATH``). Sin build cualificada: en Windows se pierde la versión probada (``is_validated``).
2. **Ffmpeg como asset de una release de ehangor.** Requiere crear releases, que la instrucción no autoriza.
3. **Obtener la build fechada de su origen y verificarla contra un manifiesto versionado** (opción C de ADR-0005).
4. **Un administrador general de dependencias.** Excluido por la instrucción (§71).

Decisión
--------

**Opción 3**, reutilizando el localizador:

- **Manifiesto versionado:** ``third_party/ffmpeg/SOURCE.md`` conserva los datos del ``SOURCE.md`` del predecesor y añade lo necesario para obtener la build: nombre, carpeta raíz del zip y SHA-256 de ``LICENSE.txt``. Es la autoridad de los hashes: el localizador lee los esperados del manifiesto, no de la carpeta obtenida.
- **Obtención:** ``uv run python -m scripts.acquire_ffmpeg`` descarga el zip de la URL fechada (nunca ``latest``), comprueba su SHA-256, extrae solo los archivos del manifiesto (``bin/`` sin ``ffplay.exe``, y ``LICENSE.txt``) en una carpeta temporal, comprueba cada SHA-256 y que no sobra ningún archivo, y solo entonces la coloca en ``third_party/ffmpeg/<build>/``. Si la build ya está y coincide, no descarga. ``--archive`` acepta un zip obtenido por otra vía, verificado igual.
- **Ubicación:** ``third_party/ffmpeg/<build>/``, excluida por ``.gitignore``. Se eligió una carpeta del proyecto, y no ``state_directory``, para que la build no dependa de la configuración del usuario ni del aislamiento de las pruebas: en Windows, las pruebas que usan la build real la encuentran como antes encontraban ``vendor/``.
- **Localización:** el segundo paso de ADR-0006 pasa a ser la build gestionada; ``FfmpegSource.VENDORED`` pasa a ``MANAGED`` (sigue siendo la única fuente validada). Los mensajes indican ``scripts.acquire_ffmpeg`` en lugar de ``git lfs pull``.
- **Git LFS:** ningún recurso de ehangor lo necesita. No hay ``.gitattributes``; el hook ``pre-push`` ya no exige ``git-lfs`` ni encadena su hook; el instalador sigue sustituyendo el stub que Git LFS pueda dejar. El predecesor conserva su Git LFS.
- **Versión:** se mantiene la build de ADR-0018. No se cambia de versión porque exista otra más reciente.

Consecuencias
-------------

- Un clon de ehangor ocupa lo que su código y documentación; la build se obtiene una vez por clon (unos 73 MiB de descarga).
- La reproducibilidad depende de que BtbN conserve la release fechada (declara dos años para la última build de cada mes). Si desaparece, el SHA-256 permite aceptar el mismo zip de cualquier otra fuente.
- La verificación de equivalencia en Linux usa el ffmpeg del ``PATH`` (las pruebas de integración existentes de unión de audio y video, y de extracción de audio); no es evidencia del comportamiento de la build de Windows, que sigue pendiente de la campaña de Windows.
- Los flujos A1 y A2 de UC-01 se revisan: «clonado sin Git LFS» pasa a «build gestionada no obtenida» y «cuota de Git LFS agotada» a «la URL de la build no responde», con los mismos identificadores.
- El riesgo R-08 (cuota de Git LFS) deja de aplicar a ehangor; R-09 (un archivo de más de 100 MiB) deja de depender de Git LFS porque los binarios no se versionan.
- **Pendiente:** la adecuación comercial de la build (licencias de cada biblioteca enlazada, derechos sobre códecs) no está cualificada; la firma de los binarios para Windows sigue como en ADR-0026; la actualización controlada de dependencias sigue siendo UC-27.
