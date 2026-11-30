.. _architecture-architecture-classification:

================================
Clasificación de la arquitectura
================================

:Responsabilidad: separar la arquitectura que existe de la que se propone, y registrar qué mecanismos deben preservarse y qué decisiones siguen pendientes.
:Estado: clasificación de la instrucción ehangor 1.0.0 (§74 a §76). La transición no rediseñó nada: el código de ehangor es el del predecesor con la identidad nueva y la obtención de ffmpeg fuera del repositorio (ADR-0037, ADR-0038).

1. Estados
----------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Estado
     - Significado en ehangor
   * - ``AS_IS``
     - Existe hoy en el código o en la configuración
   * - ``IMPLEMENTED``
     - Existe y una prueba automática lo realiza
   * - ``QUALIFIED``
     - Tiene evidencia (experimento o campaña) además de pruebas, con su entorno
   * - ``PROPOSED``
     - Evolución candidata, sin aceptar
   * - ``ACCEPTED_DIRECTION``
     - Orientación aceptada por el Responsable; realización pendiente
   * - ``DEFERRED``
     - Diseño pendiente, sin propuesta concreta o sin autorización
   * - ``SUPERSEDED``
     - Sustituido por otra decisión

.. _architecture-architecture-classification-2-conocimiento-arquitectonico-clasificado:

2. Conocimiento arquitectónico clasificado
------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Vista (Kruchten)
     - Estado
     - Autoridad
     - Evidencia
   * - Paquetes por componente en la raíz del proyecto, sin ``src/``
     - Desarrollo
     - ``IMPLEMENTED``
     - ADR-0016, :ref:`Parte 1, §2 <architecture-01-architecture-2-estructura-de-paquetes>`
     - Gate ``architecture`` (import-linter)
   * - API pública por componente y grafo de dependencias por niveles
     - Lógica, desarrollo
     - ``IMPLEMENTED``
     - ADR-0017, ``pyproject.toml`` (14 contratos)
     - Gate ``architecture``
   * - Entidades, estados y reglas sin mecanismos variables
     - Lógica
     - ``IMPLEMENTED``
     - Contrato «jobs does not import variable mechanisms»
     - Gate ``architecture``; ``tests/jobs``
   * - Cola persistente en SQLite con migraciones
     - Lógica, física
     - ``IMPLEMENTED``
     - ADR-0010, :doc:`Parte 2, §2 </architecture/current-flows-persistence-and-operations>`
     - ``tests/job_storage``; fixture del predecesor (ADR-0037)
   * - Pool fijo de workers en procesos
     - Proceso
     - ``QUALIFIED`` en Linux; validación en Windows pendiente
     - ADR-0008 (revisada por ADR-0034)
     - ``tests/workers``; experimentos de alternativas de ejecución
   * - Terminación del árbol de procesos (Job Objects en Windows, grupos en POSIX)
     - Proceso, física
     - ``QUALIFIED`` en Linux; Windows parcial (T33)
     - ADR-0013, ADR-0029
     - ``tests/workers``; experimento T33
   * - Reclamaciones de nombres finales
     - Lógica
     - ``IMPLEMENTED``; Windows pendiente
     - ADR-0030
     - ``tests/command_line/test_output_ownership.py``
   * - Localización y verificación de ffmpeg
     - Física
     - ``IMPLEMENTED``
     - ADR-0006, ADR-0038
     - ``tests/ffmpeg_discovery``, ``tests/scripts/test_acquire_ffmpeg.py``
   * - Obtención reproducible de la build de ffmpeg
     - Física
     - ``QUALIFIED`` (descarga verificada el 2026-11-27)
     - ADR-0038
     - Prueba ``network``; manifiesto
   * - Motor reutilizable con contratos independientes de la interfaz
     - Lógica
     - ``ACCEPTED_DIRECTION`` (regla de ``argparse`` vigente; resto pendiente)
     - ADR-0032
     - Contrato «Only command_line imports argparse»
   * - Identidad de los outputs separada de su ubicación
     - Lógica
     - ``PROPOSED`` (cualificada)
     - ADR-0033
     - Diseño, Parte 3
   * - Coordinación única con ejecución intercambiable
     - Proceso
     - ``PROPOSED`` (recomendada con evidencia)
     - ADR-0034
     - Diseño, Parte 3, §16
   * - Esperas del sitio y de la red
     - Proceso
     - ``PROPOSED``
     - ADR-0031
     - —
   * - Resultados derivados y composición de operaciones
     - Lógica
     - ``ACCEPTED_DIRECTION``
     - ADR-0035
     - —
   * - Frontera comercial
     - Lógica
     - ``ACCEPTED_DIRECTION``
     - ADR-0036
     - —
   * - Arquitectura objetivo (vista lógica, ejecución, persistencia, integración, interfaces)
     - Todas
     - ``PROPOSED``
     - :ref:`Parte 3, §10 <architecture-03-target-architecture-and-evolution-10-arquitectura-objetivo>`
     - —
   * - GUI de Windows, Android, iOS
     - Física
     - ``DEFERRED``
     - Hoja de ruta H2 a H4
     - —
   * - Inferencia local y procesamiento
     - Lógica, física
     - ``DEFERRED``
     - H5, H6; D-28
     - —
   * - ffmpeg en el repositorio con Git LFS
     - Física
     - ``SUPERSEDED``
     - ADR-0005, ADR-0020 (parte de LFS) → ADR-0038
     - —
   * - Nombre ``queued_media_downloader``
     - Desarrollo
     - ``SUPERSEDED``
     - ADR-0015 → ADR-0037
     - —
   * - Estructura por capas técnicas
     - Desarrollo
     - ``SUPERSEDED``
     - ADR-0014 (estructura) → ADR-0016
     - —

Los escenarios (la vista «+1») son los casos de uso; su realización está en la :ref:`Parte 3, §12 <architecture-03-target-architecture-and-evolution-12-realizacion-de-los-26-casos-de-uso>`. Las perspectivas transversales se expresan como SUP (:ref:`clasificación <requirements-requirements-classification-3-requisitos-suplementarios>`).

.. _architecture-architecture-classification-3-mecanismos-preservados-75:

3. Mecanismos preservados (§75)
-------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Mecanismo
     - Dónde está
     - Estado tras la transición
   * - Cola de trabajos
     - ``ehangor/job_queue/``
     - Preservado (solo cambia el nombre del paquete)
   * - Persistencia y migraciones
     - ``ehangor/job_storage/`` y sus migraciones SQL
     - Preservado; una base del predecesor se abre sin cambios
   * - Inbox de solicitudes
     - ``ehangor/job_storage/sqlite_job_request_inbox.py``
     - Preservado
   * - Ejecución concurrente y workers
     - ``ehangor/workers/``
     - Preservado
   * - Administración de procesos: Job Objects y grupos POSIX
     - ``windows_process_tree_terminator.py``, ``posix_process_tree_terminator.py``
     - Preservado
   * - Cancelación
     - ``ehangor/job_queue/cancel_job.py``, ``ehangor/workers/job_cancellation.py``
     - Preservado
   * - Recuperación
     - ``ehangor/job_queue/recover_interrupted_jobs.py``
     - Preservado
   * - Reintentos
     - ``ehangor/job_queue/retry_job.py``
     - Preservado
   * - Reclamaciones de resultados
     - ``ehangor/media_extraction/output_claims.py``
     - Preservado
   * - Aislamiento de archivos parciales
     - ``ehangor/media_extraction/partial_files.py``
     - Preservado
   * - Identidad de los jobs (owner token)
     - ``ehangor/jobs/job.py``
     - Preservado
   * - Diagnóstico
     - ``ehangor/diagnostics/``
     - Preservado; la etiqueta de la fuente de ffmpeg cambia a «managed build»
   * - Verificación de ffmpeg
     - ``ehangor/ffmpeg_discovery/``
     - Adaptado: la build se lee de ``third_party/ffmpeg/`` y su manifiesto (ADR-0038); desde ADR-0039 solo el manifiesto sigue en el repositorio y la build se instala en los datos del usuario
   * - Contratos de import-linter
     - ``pyproject.toml``
     - Preservados con el paquete ``ehangor``

Ningún mecanismo se sustituyó por otra tecnología. Problemas estructurales detectados: ninguno nuevo; los conocidos siguen en la Parte 3 (§15) y en la lista de riesgos.

.. _architecture-architecture-classification-4-decisiones-arquitectonicas-pendientes-76:

4. Decisiones arquitectónicas pendientes (§76)
----------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Tema
     - Estado
     - Dónde se cualifica
     - Fundamento de análisis
   * - Núcleo compartido y contratos públicos
     - ``ACCEPTED_DIRECTION`` / ``PROPOSED``
     - ADR-0032; Parte 3, §4 y §5
     - Capacidad C10; BReq-04
   * - Identidad portable y local
     - ``PROPOSED``
     - ADR-0033; SUP-C08
     - Modelo conceptual: identidad de la petición (A-05)
   * - Resultados múltiples y derivados
     - ``PROPOSED`` / ``ACCEPTED_DIRECTION``
     - ADR-0033, ADR-0035
     - BR-29, BR-55; brecha G-02
   * - Propiedad y recuperación
     - ``IMPLEMENTED`` (un resultado) / ``PROPOSED`` (N)
     - ADR-0030, ADR-0033
     - BR-17, BR-31
   * - Modificación de solicitudes y priorización
     - ``PROPOSED``
     - U13; BR-46, BR-47
     - Brecha G-01
   * - Administración de recursos
     - ``PROPOSED``
     - U8; SUP-P01 a SUP-P09
     - Capacidad C09
   * - Perfiles
     - ``PROPOSED``
     - U6; UC-18, UC-19
     - BR-33, BR-34
   * - Privacidad
     - ``PROPOSED``
     - U16; BR-49, SUP-D03
     - BReq-07
   * - Acceso comercial
     - ``ACCEPTED_DIRECTION``
     - ADR-0036
     - BR-54; brecha G-03
   * - Portabilidad móvil
     - ``DEFERRED``
     - H3, H4
     - Contexto del sistema, §3
   * - Inferencia local
     - ``DEFERRED``
     - H5, H6; D-28
     - Capacidad C16

Estas decisiones no se resolvieron para cerrar la transición.
