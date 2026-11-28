.. _architecture-decisions-adr-0037-product-identity-ehangor:

=========================================
ADR-0037: Identidad del producto: ehangor
=========================================

:Estado: Aceptada
:Fecha: 2026-11-26
:Autoridad: instrucción operativa ehangor 1.0.0, §3 (identidad oficial) y §63 (migración de identidad), emitida por el Responsable.
:Reemplaza: :doc:`ADR-0015 </architecture/decisions/adr-0015-project-and-package-name>`
:Relación: :doc:`ADR-0016 </architecture/decisions/adr-0016-component-packages-and-flat-layout>` (paquete en la raíz del proyecto, sin ``src/``) sigue vigente con el nombre nuevo.

Contexto
--------

El producto se publicó como ``queued-media-downloader`` (repositorio ``NestorMonroy/queued-media-downloader``, último commit ``d40f2d1b621c53b7fa1f45beb4294aeff5154e93``). El Responsable estableció ``ehangor`` como producto sucesor independiente, con repositorio propio (``NestorMonroy/ehangor``) e historia Git nueva. El repositorio predecesor queda intacto como antecedente.

La instrucción fija que el nombre se escribe solo en minúsculas y que esa regla no altera las convenciones de los identificadores de cada lenguaje.

Opciones consideradas
---------------------

1. **Renombrar todas las referencias, también las históricas.** Borraría la procedencia: experimentos, auditorías y planes de E1/E2 describen ejecuciones reales del predecesor.
2. **Renombrar las referencias activas y conservar las históricas.** Las activas son las que el producto o su documento vigente usan hoy; las históricas registran algo que ocurrió con el nombre anterior.

Decisión
--------

**Opción 2.**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Antes
     - Ahora
   * - Producto, repositorio
     - ``queued-media-downloader``
     - ``ehangor`` (``NestorMonroy/ehangor``)
   * - Distribución (``[project] name``) y comando
     - ``queued-media-downloader``
     - ``ehangor``
   * - Paquete de Python
     - ``queued_media_downloader``
     - ``ehangor``
   * - Prefijo de variables de entorno
     - ``QUEUED_MEDIA_DOWNLOADER_``
     - ``EHANGOR_``
   * - Carpeta de descargas por defecto
     - ``~/Downloads/queued-media-downloader``
     - ``~/Downloads/ehangor``
   * - Archivo de log
     - ``state/logs/queued-media-downloader.log``
     - ``state/logs/ehangor.log``
   * - Logger de yt-dlp
     - ``queued_media_downloader.yt_dlp``
     - ``ehangor.yt_dlp``
   * - Marca de los hooks de Git
     - ``queued-media-downloader git hook``
     - ``ehangor git hook``
   * - Raíz de la campaña de Windows
     - ``QMD_VALIDATION_ROOT``, ``C:\qmd-validation``
     - ``EHANGOR_VALIDATION_ROOT``, ``C:\ehangor-validation``

Se conservan sin cambios, por expresar procedencia:

- los resultados de experimentos (``doc/quality/experiments/*.json`` y sus informes);
- los planes, guías y resultados de iteraciones ya cerradas (E1, E2, T42) y la auditoría previa a la aceptación;
- los ADR 0001 a 0036 en su texto (este registro añade notas, no reescribe decisiones);
- el inventario de fuentes del análisis de requisitos.

.. _architecture-decisions-adr-0037-product-identity-ehangor-datos-existentes-del-predecesor-65:

Datos existentes del predecesor (§65)
-------------------------------------

El cambio de nombre no migra ni abre datos del predecesor por sí mismo:

- **Estado:** el predecesor guarda la cola, la caché de yt-dlp, las reclamaciones de salida y el log en ``state/`` dentro de su propio clon. ehangor usa ``state/`` dentro del suyo. Al ser clones distintos, ninguno ve el estado del otro y no hay apropiación de archivos ajenos.
- **Descargas:** la carpeta por defecto cambia; las descargas anteriores siguen en ``~/Downloads/queued-media-downloader`` y ehangor no las reclama.
- **Variables de entorno:** las ``QUEUED_MEDIA_DOWNLOADER_*`` ya no se leen.
- **Continuar una cola existente:** el esquema SQLite no cambia, así que quien quiera seguir con una cola del predecesor configura ``state_directory`` y ``download_directory`` con sus rutas. Es una decisión explícita del usuario, no un comportamiento automático. La apertura de una base creada por el predecesor se comprueba con una prueba (``tests/job_storage/test_predecessor_queue_database.py``); el uso simultáneo de los dos productos sobre el mismo estado no se verificó en esta transición.
- **Pruebas:** la protección de datos reales (``tests/real_environment_guard.py``) incluye también la carpeta de descargas por defecto del predecesor.

Consecuencias
-------------

- ADR-0015 queda *Reemplazada por ADR-0037*; su análisis de nombres sigue siendo válido como antecedente.
- Las aplicaciones futuras de Windows, Android e iOS usarán la identidad ``ehangor``; esta decisión no selecciona sus tecnologías.
- La verificación desde un clon limpio comprueba el nombre de la distribución, el comando y el paquete.
