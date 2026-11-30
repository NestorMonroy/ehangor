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
- Un ADR con disposición ``RESTRICT`` o ``REVALIDATE`` en la auditoría siguiente recibe un campo ``:Revalidación (1.4.3):`` de una línea que remite a ella; su texto y su estado no cambian.

.. _architecture-decisions-index-revalidation-audit:

Auditoría de revalidación (instrucción 1.4.3, §144 a §152)
----------------------------------------------------------

:Fecha: 2026-11-30
:Población: 41 ADR (ADR-0001 a ADR-0041), comprobada en el árbol; la instrucción partía de 40.
:Método: lectura completa de cada ADR y contraste con este índice, con la :doc:`clasificación de la arquitectura </architecture/architecture-classification>` y, donde el ADR afirma algo sobre el código, con ``ehangor/`` y ``pyproject.toml``. Los 17 puntos del §144 de cada ADR, el mapa de decisiones derivadas de ADR-0001 (§146) y los análisis de §147 a §150 están en los hallazgos de la actividad (``.agents/workspace/architecture-revalidation/findings/adr-audit.md``).
:Autoridad: las disposiciones son conclusiones de evaluación del rol de arquitectura; aceptar, sustituir o retirar un ADR es decisión reservada al Responsable (:ref:`gobierno, §2 <project-management-governance-2-roles-y-autoridades>`).

**Criterio de disposición (§151).**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Disposición
     - Criterio
   * - ``RETAIN``
     - Vigente en el ámbito que su propio texto declara
   * - ``RESTRICT``
     - Vigente, pero su texto o su lectura habitual excede el ámbito que la evidencia sostiene; la auditoría delimita el ámbito sin reescribirlo
   * - ``REVALIDATE``
     - Un hecho posterior registrado contradice parte de su texto o de su estado, o su significado necesita una decisión del Responsable
   * - ``SUPERSEDE``
     - Debería sustituirse por una decisión nueva (propuesta)
   * - ``DEFER``
     - Propuesta cuya aceptación o realización depende de condiciones no cumplidas
   * - ``RETIRE``
     - Ya no aplica y no aporta antecedente vivo (propuesta)
   * - ``HISTORICAL``
     - Sustituida; se conserva como antecedente

**Resultado:** ``RETAIN`` 24, ``RESTRICT`` 9, ``REVALIDATE`` 4, ``DEFER`` 2, ``HISTORICAL`` 2; ``SUPERSEDE`` y ``RETIRE`` 0. Ninguna decisión derivada de ADR-0001 se invalida en bloque ni se conserva como universal: su ámbito (descarga, expansión de URLs, yt-dlp, Python, Windows, procesos, SQLite) queda en la columna «Motivo».

**Población de casos de uso.** ADR-0032 (decisión 1) y ADR-0034 (contexto) citan «26 casos de uso»: es la población aceptada en la instrucción 2.3.0 del predecesor. La vigente, comprobada el 2026-11-30, tiene 43 identificadores, 38 aceptados, 3 candidatos y 2 retirados (:doc:`modelo de casos de uso </requirements/use-case-model>`; nota de reclasificación de la :doc:`arquitectura objetivo </architecture/target-architecture-and-evolution>`). El texto de los ADR se conserva.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - ADR
     - Estado registrado
     - Disposición
     - Motivo
   * - 0001
     - Aceptada (aclarada por 0032)
     - ``RESTRICT``
     - Alcance del descargador heredado y de la CLI como primera interfaz; «yt-dlp como biblioteca» es una realización. No es el alcance de ehangor
   * - 0002
     - Aceptada
     - ``RETAIN``
     - Fijar una dependencia sin semver y actualizarla por procedimiento; vale mientras la adquisición use yt-dlp
   * - 0003
     - Aceptada
     - ``RESTRICT``
     - Construcción, dependencias y distribución actual por clon; no decide la distribución a usuarios finales (ADR-0026, Transición)
   * - 0004
     - Aceptada (aclarada por 0032)
     - ``RESTRICT``
     - Primera plataforma; la exclusión de ARM64 depende de un dato de PyPI de 2026-11
   * - 0005
     - Reemplazada por 0038
     - ``HISTORICAL``
     - Antecedente (opciones de distribución de ffmpeg)
   * - 0006
     - Aceptada (notas 0014, 0038, 0039)
     - ``RETAIN``
     - Ámbito: ffmpeg como ejecutable externo; no aplica donde no hay procesos o se usan bibliotecas
   * - 0007
     - Aceptada
     - ``RETAIN``
     - La separación de licencia se apoya en invocar ffmpeg como programa; enlazar bibliotecas obligaría a revisarla
   * - 0008
     - Aceptada (a validar en el prototipo; revisada por 0034)
     - ``RESTRICT``
     - Mecanismo de ejecución de escritorio, no contrato (0032); el estado «a validar» no recoge las validaciones posteriores
   * - 0009
     - Aceptada
     - ``RETAIN``
     - Adquisición desde listas con yt-dlp; el principio (cada contenido visible, cancelable y reintentable) es general
   * - 0010
     - Aceptada
     - ``RESTRICT``
     - Realización SQLite con un proceso principal escritor; se conserva el principio de dueño único del estado
   * - 0011
     - Aceptada
     - ``RETAIN``
     - Reglas de idioma y calidad independientes del lenguaje
   * - 0012
     - Aceptada
     - ``RETAIN``
     - Las reglas viven en el código; la base solo guarda
   * - 0013
     - Aceptada
     - ``RETAIN``
     - Patrón de capacidad inyectada que 0032 generaliza
   * - 0014
     - Aceptada (estructura reemplazada por 0016)
     - ``RESTRICT``
     - Solo el vocabulario sigue vigente
   * - 0015
     - Reemplazada por 0037
     - ``HISTORICAL``
     - Antecedente del análisis de nombres
   * - 0016
     - Aceptada
     - ``RESTRICT``
     - Principios (separación, contratos, sin ciclos) conservados; paquetes Python y ``module-root`` son realizaciones de la implementación Python
   * - 0017
     - Aceptada (A ampliada por 0032)
     - ``RESTRICT``
     - Principios conservados; ``__init__.py`` e ``import-linter`` son realizaciones Python
   * - 0018
     - Aceptada (ubicación ajustada por 0038)
     - ``RETAIN``
     - Elección de la build Windows x64; no es estrategia para otras plataformas
   * - 0019
     - Aceptada
     - ``RETAIN``
     - Herramientas para código Python
   * - 0020
     - Aceptada (LFS retirado por 0038; ramas por el estándar)
     - ``RESTRICT``
     - Solo el alojamiento sin servicios de la plataforma sigue vigente
   * - 0021
     - Aceptada
     - ``REVALIDATE``
     - La decisión 4 («al cerrar cada iteración») contradice la campaña única del plan de E2, §7, sin nota en el ADR
   * - 0022
     - Aceptada (ajustada por 0041)
     - ``RETAIN``
     - Coherencia con 0041 verificada: decisión 1 ajustada, 2 a 4 vigentes
   * - 0023
     - Aceptada
     - ``RETAIN``
     - El catálogo de Agent Roles subdivide los roles sin sustituirlos
   * - 0024
     - Aceptada
     - ``RETAIN``
     - Aplicable a cualquier realización
   * - 0025
     - Aceptada (ajustada por 0040)
     - ``RETAIN``
     - Distribución del material sin cambios
   * - 0026
     - Aceptada
     - ``RETAIN``
     - Precondición de las campañas; la distribución firmada sigue diferida a Transición por su propio texto
   * - 0027
     - Aceptada
     - ``RETAIN``
     - Comportamiento de adquisición
   * - 0028
     - Aceptada
     - ``RETAIN``
     - Ligada a rutas de archivos; no aplica tal cual a almacenamiento por URI
   * - 0029
     - Aceptada; validación en Windows pendiente
     - ``REVALIDATE``
     - Estado de validación: la tabla del ADR dice «PENDIENTE», pero el predecesor ejecutó en Windows T33 y ``pytest -m windows`` (T42); ADR-0034 la da por validada. La decisión no se discute
   * - 0030
     - Aceptada; validación en Windows pendiente
     - ``RETAIN``
     - Sus restricciones delimitan el ámbito; móvil por 0033
   * - 0031
     - Propuesta
     - ``DEFER``
     - Pendiente de D-1 a D-7 y de su revisión en Analysis and Design
   * - 0032
     - Aceptada (diseño propuesto)
     - ``REVALIDATE``
     - Fija modelo conceptual y contratos comunes; no fija código, componentes, runtime ni binario comunes en móvil. El alcance de «sin reescribir el motor» es decisión reservada. El alcance de la decisión 7 («No se construye un servidor», formulada para la ejecución del motor) frente al procesamiento mediante servidor de la instrucción 1.4.3 (§112 y §173) y de D-28 es la decisión reservada R-A5
   * - 0033
     - Propuesta cualificada
     - ``DEFER``
     - Aceptación con la autorización de su realización; reclamación móvil pendiente
   * - 0034
     - Propuesta recomendada
     - ``REVALIDATE``
     - Antes de aceptarla: no evaluada para operaciones de procesamiento ni para ejecución en otro dispositivo o servidor; su decisión 4 no es la realización actual
   * - 0035
     - Orientación aceptada
     - ``RETAIN``
     - Orientación vigente; revisión, procedencia y regeneración no son explícitas y quedan para su cualificación
   * - 0036
     - Orientación aceptada
     - ``RETAIN``
     - Independiente de la plataforma
   * - 0037
     - Aceptada
     - ``RETAIN``
     - Identidad vigente
   * - 0038
     - Aceptada
     - ``RETAIN``
     - Artefacto de Windows x64; no estrategia para otras plataformas (§174)
   * - 0039
     - Aceptada
     - ``RETAIN``
     - Su texto ya excluye otras plataformas; Windows no verificado
   * - 0040
     - Aceptada
     - ``RETAIN``
     - No depende de la plataforma
   * - 0041
     - Orientación aceptada
     - ``RETAIN``
     - Criterios 3 y 4 pendientes de revisión del Responsable por su propio estado

**Decisiones reservadas (§152).** Cada una es independiente y no bloquea otras actividades; alternativas, consecuencias y evidencia en los hallazgos de la actividad:

- **R-A1.** Qué niveles de reutilización compromete ADR-0032 (modelo y contratos comunes; además código fuente compartido; además componentes y runtime comunes).
- **R-A2.** Si ADR-0034 se acepta con E3 tal como está, limitada a la ejecución de descargas en escritorio, o se revalida antes su alcance.
- **R-A3.** Cómo registrar en ADR-0021 la campaña única de validación en Windows (nota o ADR nuevo).
- **R-A4.** Si la evidencia de Windows del predecesor cuenta para el estado de ADR-0029 en ehangor y qué falta para su aceptación final.
- **R-A5.** Si la decisión 7 de ADR-0032 («No se construye un servidor») alcanza al procesamiento (UC-33 a UC-40) o solo a la ejecución del motor de la cola; D-28 y la instrucción 1.4.3 (§112, §173) mantienen el servidor como alternativa.

.. toctree::
   :hidden:
   :glob:

   adr-*
