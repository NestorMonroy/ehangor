.. _architecture-decisions-index:

============================================
Registro de decisiones de arquitectura (ADR)
============================================

Cada decisión se registra en un archivo con: contexto, opciones consideradas, decisión y consecuencias.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - ADR
     - Decisión
     - Estado
   * - :doc:`0001 </architecture/decisions/adr-0001-project-scope>`
     - Alcance inicial: cola de descargas sin GUI
     - Aceptada (nombre actualizado por 0015; aclarada por 0032: la CLI es la primera interfaz)
   * - :doc:`0002 </architecture/decisions/adr-0002-pinned-yt-dlp-version>`
     - Versión de yt-dlp fijada (2026.10.26)
     - Aceptada
   * - :doc:`0003 </architecture/decisions/adr-0003-packaging-with-uv-and-pyproject>`
     - Empaquetado con uv y ``pyproject.toml``
     - Aceptada
   * - :doc:`0004 </architecture/decisions/adr-0004-windows-x64-target-platform>`
     - Plataforma objetivo: Windows x64
     - Aceptada (aclarada por 0032: primera plataforma, no restricción permanente)
   * - :doc:`0005 </architecture/decisions/adr-0005-vendored-ffmpeg-lgpl-shared>`
     - ffmpeg incluido en el repositorio (LGPL compartida)
     - Reemplazada por 0038 en ehangor (build concreta en 0018)
   * - :doc:`0006 </architecture/decisions/adr-0006-ffmpeg-resolution-and-verification>`
     - Resolución y verificación de ffmpeg
     - Aceptada (término actualizado por 0014; segundo paso ajustado por 0038; ubicación de la build ajustada por 0039)
   * - :doc:`0007 </architecture/decisions/adr-0007-project-license-unlicense>`
     - Licencia del proyecto: The Unlicense
     - Aceptada (material de referencia en 0025; excepción de ffmpeg ajustada por 0038)
   * - :doc:`0008 </architecture/decisions/adr-0008-process-based-worker-pool>`
     - Pool fijo de workers en procesos
     - Aceptada (a validar en el prototipo; completada por 0013; acotada por 0032; revisada por 0034: Preserve y Specialize como mecanismo de escritorio)
   * - :doc:`0009 </architecture/decisions/adr-0009-playlist-expansion-into-jobs>`
     - Expansión de playlists en trabajos individuales
     - Aceptada (ajustada por 0012)
   * - :doc:`0010 </architecture/decisions/adr-0010-sqlite-persistent-queue>`
     - Cola persistente en SQLite
     - Aceptada (términos actualizados por 0014)
   * - :doc:`0011 </architecture/decisions/adr-0011-code-conventions>`
     - Convenciones de código
     - Aceptada (pendientes resueltos en 0017 y 0019)
   * - :doc:`0012 </architecture/decisions/adr-0012-no-download-archive-no-database-triggers>`
     - Sin ``download_archive`` ni triggers con reglas de negocio
     - Aceptada
   * - :doc:`0013 </architecture/decisions/adr-0013-process-tree-terminator-abstraction>`
     - Abstracción ``ProcessTreeTerminator``
     - Aceptada
   * - :doc:`0014 </architecture/decisions/adr-0014-use-case-structure-and-vocabulary>`
     - Estructura por casos de uso y vocabulario
     - Aceptada (estructura reemplazada por 0016; prefijo actualizado por 0015)
   * - :doc:`0015 </architecture/decisions/adr-0015-project-and-package-name>`
     - Nombre del proyecto y del paquete: ``queued_media_downloader``
     - Reemplazada por 0037
   * - :doc:`0016 </architecture/decisions/adr-0016-component-packages-and-flat-layout>`
     - Paquetes por componente y paquete en la raíz del proyecto
     - Aceptada (completada por 0017)
   * - :doc:`0017 </architecture/decisions/adr-0017-ffmpeg-inspired-public-api-and-dependency-graph>`
     - API pública por componente, ensamblaje en el programa y grafo comprobado
     - Aceptada (A ampliada por 0032: un ensamblaje del producto)
   * - :doc:`0018 </architecture/decisions/adr-0018-ffmpeg-build-selection>`
     - Build de ffmpeg: BtbN, rama 9.0, LGPL compartida win64
     - Aceptada (ubicación ajustada por 0038)
   * - :doc:`0019 </architecture/decisions/adr-0019-code-quality-tools>`
     - Herramientas de calidad (Ruff, mypy) y comentarios en español
     - Aceptada
   * - :doc:`0020 </architecture/decisions/adr-0020-repository-branching-and-lfs>`
     - Repositorio en GitHub, ramas *trunk-based* y Git LFS
     - Aceptada (Git LFS retirado en ehangor por 0038)
   * - :doc:`0021 </architecture/decisions/adr-0021-tdd-and-windows-validation-without-ci>`
     - TDD y validación en Windows sin integración continua
     - Aceptada
   * - :doc:`0022 </architecture/decisions/adr-0022-hybrid-approach-and-task-decomposition>`
     - Enfoque híbrido (predictivo y ágil) y descomposición en slices
     - Aceptada (tamaño de tarea ajustado por 0023; regla de equilibrio revalidada y ajustada por 0041)
   * - :doc:`0023 </architecture/decisions/adr-0023-roles-and-scope-boxed-iterations>`
     - Roles e iteraciones delimitadas por alcance
     - Aceptada (corregida por 0024 y 0025)
   * - :doc:`0024 </architecture/decisions/adr-0024-verification-by-tdd-and-review-focus>`
     - Verificación por TDD y revisión centrada en las pruebas
     - Aceptada
   * - :doc:`0025 </architecture/decisions/adr-0025-reference-material-distribution>`
     - Distribución del material de referencia
     - Aceptada (ubicación y presentación ajustadas por 0040)
   * - :doc:`0026 </architecture/decisions/adr-0026-smart-app-control-precondition>`
     - Smart App Control desactivado como precondición de E1
     - Aceptada
   * - :doc:`0027 </architecture/decisions/adr-0027-video-links-inside-lists>`
     - Un enlace a un video dentro de una lista descarga solo el video
     - Aceptada
   * - :doc:`0028 </architecture/decisions/adr-0028-playlist-child-output-template>`
     - Plantilla de salida de los hijos de una playlist
     - Aceptada
   * - :doc:`0029 </architecture/decisions/adr-0029-process-tree-termination-on-windows>`
     - Implementación de ``ProcessTreeTerminator`` (D1)
     - Aceptada; validación en Windows pendiente
   * - :doc:`0030 </architecture/decisions/adr-0030-final-file-ownership-claims>`
     - Propiedad de los archivos finales mediante reclamaciones
     - Aceptada; validación en Windows pendiente (generalización propuesta en 0033)
   * - :doc:`0031 </architecture/decisions/adr-0031-site-waits-and-network-waits>`
     - Aplazar jobs y esperar al sitio, a la red y al disco, sin PO Tokens ni cuentas
     - Propuesta
   * - :doc:`0032 </architecture/decisions/adr-0032-reusable-engine-and-platform-capabilities>`
     - Motor reutilizable con contratos independientes de la interfaz y capacidades de plataforma por responsabilidad
     - Aceptada (diseño concreto propuesto)
   * - :doc:`0033 </architecture/decisions/adr-0033-output-identity-and-storage-references>`
     - Identidad de los outputs separada de su ubicación
     - Propuesta cualificada (contrato definido para E3)
   * - :doc:`0034 </architecture/decisions/adr-0034-single-coordinator-and-isolated-execution>`
     - Coordinación única con ejecución intercambiable; el pool de procesos como mecanismo de escritorio
     - Propuesta, recomendada con evidencia
   * - :doc:`0035 </architecture/decisions/adr-0035-derived-results-and-stage-composition>`
     - Resultados derivados con identidad propia y composición de operaciones
     - Orientación aceptada; realización pendiente de cualificación
   * - :doc:`0036 </architecture/decisions/adr-0036-commercial-entitlement-boundary>`
     - Separación de las responsabilidades comerciales respecto del núcleo multimedia
     - Orientación aceptada; integración e implementación pendientes
   * - :doc:`0037 </architecture/decisions/adr-0037-product-identity-ehangor>`
     - Identidad del producto: ``ehangor``
     - Aceptada
   * - :doc:`0038 </architecture/decisions/adr-0038-ffmpeg-outside-the-repository>`
     - ffmpeg fuera del repositorio, obtenido y verificado contra un manifiesto
     - Aceptada (ubicación de la build ajustada por 0039)
   * - :doc:`0039 </architecture/decisions/adr-0039-ffmpeg-build-in-user-data-directory>`
     - Build gestionada de ffmpeg en los datos del usuario, fuera del árbol del repositorio
     - Aceptada
   * - :doc:`0040 </architecture/decisions/adr-0040-reference-material-outside-the-documentation>`
     - Material de referencia fuera de la documentación activa
     - Aceptada
   * - :doc:`0041 </architecture/decisions/adr-0041-early-investigation-and-evidence-based-approval>`
     - Investigar pronto lo costoso, riesgoso o difícil de revertir; aprobarlo con evidencia suficiente y justificación proporcional
     - Orientación aceptada (instrucción 1.4.3, §93); aplicación propuesta

Convenciones de este registro
-----------------------------

- Nombre de archivo: ``adr-NNNN-<titulo-en-ingles>.md`` (:doc:`ADR-0011 </architecture/decisions/adr-0011-code-conventions>`).
- Una decisión aceptada no se edita para cambiarla: se crea un ADR nuevo que la reemplaza y se marca la anterior como *Reemplazada por ADR-NNNN*. Si el ADR nuevo solo ajusta una parte o renombra términos, la anterior recibe una nota que remite a él.

.. toctree::
   :hidden:
   :glob:

   adr-*
