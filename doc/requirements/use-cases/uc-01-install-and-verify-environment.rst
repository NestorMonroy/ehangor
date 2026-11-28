.. _requirements-use-cases-uc-01-install-and-verify-environment:

======================================
UC-01: Instalar y verificar el entorno
======================================

:Objetivo: el entorno queda instalado y verificado, listo para descargar, siguiendo solo el README.
:Actor principal: User
:Disparador: el User quiere usar el programa por primera vez, o tras actualizar el clon.
:Significativo para la arquitectura: sí
:Estado: aceptado (Responsable, 2026-11-26); pasos 1 y 6 y flujos A1, A2, A4 y A5 revisados el 2026-11-27 por :doc:`ADR-0038 </architecture/decisions/adr-0038-ffmpeg-outside-the-repository>` (ffmpeg fuera del repositorio), sin cambiar el objetivo ni los identificadores. Implementación: los escenarios originales están implementados; los ampliados tienen la marca de su flujo (``[estado: …]``).
:Verificación: escenarios implementados verificados con pruebas automáticas en desarrollo (Linux); validación en Windows pendiente de la campaña integral (T42 parcial, :doc:`registro </project-management/t42-results>`).
:Decisiones relacionadas: :doc:`ADR-0003 </architecture/decisions/adr-0003-packaging-with-uv-and-pyproject>`, :doc:`ADR-0005 </architecture/decisions/adr-0005-vendored-ffmpeg-lgpl-shared>` (reemplazada por :doc:`ADR-0038 </architecture/decisions/adr-0038-ffmpeg-outside-the-repository>`), :doc:`ADR-0006 </architecture/decisions/adr-0006-ffmpeg-resolution-and-verification>`, :doc:`ADR-0018 </architecture/decisions/adr-0018-ffmpeg-build-selection>`, :doc:`ADR-0020 </architecture/decisions/adr-0020-repository-branching-and-lfs>`

Breve descripción
-----------------

El User obtiene el proyecto, prepara el entorno con uv y comprueba que ffmpeg, ffprobe, deno y la base de datos están listos para usarse.

Precondiciones
--------------

- Windows 10/11 x64.
- Smart App Control desactivado o en modo de evaluación (:doc:`ADR-0026 </architecture/decisions/adr-0026-smart-app-control-precondition>`).
- uv instalado (por ejemplo, ``winget install astral-sh.uv``).
- Git instalado, si el proyecto se obtiene con ``git clone``.
- Conexión a internet.

Flujo básico
------------

1. El User clona el repositorio (``git clone``).
2. El User ejecuta ``uv sync``.
3. uv descarga un Python ≥3.11 si no hay uno compatible, crea ``.venv`` e instala las versiones exactas de ``uv.lock`` (yt-dlp, deno y el resto de dependencias). El User ejecuta ``uv run python -m scripts.acquire_ffmpeg``, que descarga la build de ffmpeg de la URL fechada del manifiesto (``third_party/ffmpeg/SOURCE.md``), comprueba el SHA-256 del zip y de cada archivo y la instala fuera del repositorio, en ``<datos del usuario>/ehangor/ffmpeg/<build>/`` (ADR-0039).
4. El User ejecuta ``uv run ehangor diagnose``.
5. El sistema carga y valida la configuración.
6. El sistema localiza ffmpeg siguiendo el orden de ADR-0006 (ruta configurada, build gestionada en ``<datos del usuario>/ehangor/ffmpeg/<build>/``, ``PATH``).
7. El sistema verifica que ``ffmpeg.exe`` y ``ffprobe.exe`` existen y responden a ``-version``, y calcula su SHA-256 si no lo tiene en caché o si el archivo cambió.
8. El sistema verifica que deno está disponible y que la base de datos se abre y tiene las migraciones aplicadas (las aplica si faltan).
9. El sistema muestra, en inglés, la versión y la ruta de cada componente y el resultado de cada comprobación, y termina con código de salida ``0``.

Flujos alternativos
-------------------

- **A1. Build gestionada no obtenida** ``[estado: implementado]`` (paso 7): falta un archivo de la build registrado en el manifiesto, o el archivo no es el binario real (por ejemplo, un puntero de Git LFS copiado de un clon del predecesor). El sistema lo detecta, indica ejecutar ``uv run python -m scripts.acquire_ffmpeg`` y termina con código ``2``. Antes de ADR-0038: «Clonado sin Git LFS».
- **A2. La URL de la build no responde** ``[estado: implementado]`` (paso 3): la obtención termina con código ``2`` y la causa, sin dejar una build a medias. El User puede obtener el mismo zip por otra vía y pasarlo con ``--archive``, que se verifica igual, o configurar ``ffmpeg_path`` con un ffmpeg propio; mientras tanto continúa como A1. Antes de ADR-0038: «Cuota de Git LFS agotada».
- **A3. Plataforma no soportada** ``[estado: implementado]`` (paso 3): uv se detiene con un error de plataforma por la restricción ``[tool.uv] environments`` (por ejemplo, en Windows ARM64).
- **A4. ffmpeg desde PATH** ``[estado: implementado]`` (paso 6): no hay ruta configurada ni build gestionada para el sistema (en Linux la build gestionada, de Windows, no aplica), pero sí un ffmpeg en el ``PATH``. El sistema lo usa y avisa de que su versión no está validada.
- **A5. Binario corrupto** ``[estado: implementado]`` (paso 7): el SHA-256 no coincide con el registrado en el manifiesto o el binario no responde a ``-version``. El sistema lo indica y termina con código ``2``.
- **A6. Configuración no válida** ``[estado: implementado]`` (paso 5): el sistema indica la clave y el valor no válidos y termina con código ``2``.
- **A7. Smart App Control activado** ``[estado: implementado]`` (paso 2 o posteriores): Windows bloquea ``uv.exe``, o un binario sin firmar del proyecto, con el mensaje "Una directiva de Control de aplicaciones bloqueó este archivo". El sistema no llega a ejecutarse, así que no puede informar; el User comprueba la precondición (:doc:`ADR-0026 </architecture/decisions/adr-0026-smart-app-control-precondition>`).
- **A8. La base de datos no se puede abrir o una migración falla** ``[estado: implementado]`` (paso 8): la migración se deshace (la base de datos queda en su última versión completa) y se cierra la conexión. ``diagnose`` muestra la comprobación ``database`` como fallida, con la causa, y termina con código ``2``; los demás comandos indican la ruta y la causa sin traza y terminan con código ``1`` (si otro proceso la tiene ocupada más allá de ``busy_timeout``, ``the queue is busy``).
- **A9. Sin conexión** ``[estado: ausente]`` (:doc:`UC-11 </requirements/use-cases/uc-11-preserve-jobs-under-external-conditions>` A2): ``diagnose`` resuelve el nombre de los sitios configurados (por defecto, ``www.youtube.com``) sin descargar nada; si falla, muestra la comprobación ``network`` como aviso, no como fallo, porque el entorno está instalado.
- **A10. Destino o estado no utilizables** ``[estado: ausente]``: ``diagnose`` comprueba que ``download_directory`` y ``state_directory`` existen, admiten escritura y tienen espacio libre por encima del margen configurado (:doc:`BR-28 </requirements/business-rules>`), con la misma comprobación que hace ``run`` antes de enviar un job (:doc:`UC-17 </requirements/use-cases/uc-17-preserve-work-under-storage-failures>` paso 2). Si una carpeta aún no existe, el espacio se mide en la unidad de su antecesor existente más cercano. Si no, muestra la carpeta y la causa. Una carpeta sin permiso es un fallo; poco espacio, un aviso. Origen: la comprobación previa del destino de VoiceStudio y la medición del espacio de VoiceBlueprintPro.
- **A11. Proxy en uso** ``[estado: ausente]`` (decisión D-7; los perfiles de acceso son UC-19): ``diagnose`` informa de si las descargas usarán un proxy, configurado o tomado del sistema (yt-dlp usa el del sistema si no se configura otro), sin mostrar credenciales (SUP-SEC01).

Postcondiciones
---------------

- **Éxito:** entorno listo y reproducible; el estado de verificación de ffmpeg queda guardado en ``state/`` para no recalcular el hash en cada arranque.
- **Fallo:** el User recibe una acción concreta para corregir el problema.

Requisitos especiales
---------------------

- Ningún paso requiere Python preinstalado ni permisos de administrador.
- La verificación completa (con hash) se ejecuta solo cuando hace falta; la comprobación de arranque de ``run`` reutiliza el estado guardado.

Reglas, requisitos y restricciones asociados
--------------------------------------------

- **Reglas:** ninguna regla de la cola; A10 usa BR-27 y BR-28; A11, BR-12.
- **Requisitos suplementarios:** SUP-U01, SUP-U03, SUP-O02, SUP-C01, SUP-C03, SUP-L02; SUP-SEC01 (A11).
- **Restricciones:** sin permisos de administrador ni Python preinstalado; Smart App Control desactivado (ADR-0026).
- **Dependencias:** ninguna; es la precondición de los demás casos de uso.

Criterios de aceptación
-----------------------

1. Siguiendo solo el README, un equipo limpio con Windows 10/11 x64 queda listo con ``diagnose`` en código ``0``.
2. Cada comprobación fallida indica una acción concreta y termina con el código de su flujo (A1, A5, A6: ``2``; A8: ``2`` en ``diagnose``).
3. La segunda ejecución de ``diagnose`` reutiliza el estado guardado de ffmpeg y no recalcula el hash.

Escenarios de prueba
--------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Escenario
     - Dónde se prueba
   * - Orden de localización (configurada, build gestionada, ``PATH``)
     - Cualquier sistema
   * - Archivo de la build ausente o que no es el binario real (A1)
     - Cualquier sistema
   * - Obtención de la build: zip o archivo distinto del manifiesto, archivo ausente, URL que no responde, build dañada que se repone (A2)
     - Cualquier sistema
   * - La URL fechada sigue entregando la build del manifiesto
     - Cualquier sistema, prueba ``network``
   * - Caché del hash por tamaño y fecha
     - Cualquier sistema
   * - Configuración no válida (A6)
     - Cualquier sistema
   * - Migraciones: base nueva, actualización desde cada versión (1, 2), conservación de datos, integridad referencial e índices, migración fallida deshecha (A8)
     - Cualquier sistema
   * - ``ffmpeg.exe`` y ``ffprobe.exe`` de la build gestionada arrancan con sus DLL
     - **Windows**
   * - Flujo completo desde un clon nuevo
     - **Windows**, manual, al cerrar la iteración
