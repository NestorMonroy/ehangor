.. _project-management-succession-test-equivalence:

=======================
Equivalencia de pruebas
=======================

:Responsabilidad: demostrar que ehangor conserva la cobertura de las pruebas del predecesor (§77): cada prueba de procedencia, su prueba resultante, los cambios y el resultado.
:Estado: generado el 2026-11-27 a partir de ``pytest --collect-only -m ""`` en ambos repositorios (predecesor en ``d40f2d1``, sin cachés) y del informe JUnit de la ejecución completa de ehangor en Linux x86_64. Es un registro de la transición, no se mantiene.

1. Resumen
----------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Medida
     - Predecesor (``d40f2d1``)
     - ehangor
   * - Archivos de prueba
     - 60
     - 62 (+3 nuevos, −1 sustituido)
   * - Pruebas recogidas (todas las marcas)
     - 637
     - 672
   * - Satisfactorias con las marcas por defecto
     - 623
     - 657
   * - Deseleccionadas (``windows``, ``network``)
     - 14 (10, 4)
     - 15 (10, 5)
   * - Fallidas
     - 0
     - 0
   * - Pruebas del predecesor sin correspondencia
     - —
     - 0

Las 35 pruebas recogidas de más son: 12 de la obtención de ffmpeg, 4 de la base del predecesor, 8 de la construcción de la documentación, 9 del verificador de requisitos (catálogo de FR y matriz de trazabilidad) y 2 de los hooks.

**Reglas aplicadas:** ninguna prueba se eliminó por cambiar sus rutas o sus imports; ninguna expectativa se cambió para hacer pasar una prueba sin un cambio de comportamiento decidido. Las tres expectativas que cambian lo hacen por una decisión registrada:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Prueba
     - Expectativa anterior
     - Expectativa nueva
     - Decisión
   * - ``test_file_that_is_not_the_real_binary_asks_to_acquire_the_build`` (antes ``test_git_lfs_pointer_asks_for_git_lfs_pull``, 2 casos)
     - El mensaje indica ``git lfs pull``
     - El mensaje indica ``scripts.acquire_ffmpeg``
     - ADR-0038
   * - ``test_no_ffmpeg_anywhere_explains_every_option``
     - Menciona ``git lfs pull``
     - Menciona ``scripts.acquire_ffmpeg``
     - ADR-0038
   * - ``test_every_component_passes_in_a_ready_environment``
     - La fuente se muestra como ``bundled``
     - Se muestra como ``managed build``
     - ADR-0038

**Pruebas que no se ejecutan en este entorno:** las ``windows`` (10) y las ``network`` (5, entre ellas la nueva que descarga la build) quedan deseleccionadas por ``addopts``. La ``network`` de la build se ejecutó aparte el 2026-11-27 y pasó. Las pruebas de la build obtenida (2) se ejecutan cuando la build está en ``third_party/ffmpeg/<build>/`` y se omiten, con su motivo, si no lo está.

2. Correspondencia por archivo
------------------------------

«Recogidas» incluye las deseleccionadas; «Satisfactorias», «Omitidas» y «Fallidas» son de la ejecución con las marcas por defecto.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Prueba de procedencia
     - Prueba resultante
     - Recogidas antes
     - Recogidas ahora
     - Cambios
     - Satisfactorias
     - Omitidas
     - Fallidas
     - Disposición
   * - ``tests/command_line/conftest.py``
     - ``tests/command_line/conftest.py``
     - —
     - —
     - En Windows, ffmpeg de las pruebas viene de la build gestionada en lugar de ``vendor/``
     - 0
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/command_line/test_cancel_command.py``
     - ``tests/command_line/test_cancel_command.py``
     - 4
     - 4
     - Solo identidad (``ehangor``)
     - 4
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/command_line/test_command_parser.py``
     - ``tests/command_line/test_command_parser.py``
     - 2
     - 2
     - Solo identidad (``ehangor``)
     - 2
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/command_line/test_console_interruption.py``
     - ``tests/command_line/test_console_interruption.py``
     - 5
     - 5
     - Solo identidad (``ehangor``)
     - 5
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/command_line/test_diagnose_command.py``
     - ``tests/command_line/test_diagnose_command.py``
     - 3
     - 3
     - Solo identidad (``ehangor``)
     - 3
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/command_line/test_enqueue_command.py``
     - ``tests/command_line/test_enqueue_command.py``
     - 7
     - 7
     - Solo identidad (``ehangor``)
     - 7
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/command_line/test_enqueue_locked_database.py``
     - ``tests/command_line/test_enqueue_locked_database.py``
     - 4
     - 4
     - Solo identidad (``ehangor``)
     - 4
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/command_line/test_job_presenter.py``
     - ``tests/command_line/test_job_presenter.py``
     - 16
     - 16
     - Solo identidad (``ehangor``)
     - 16
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/command_line/test_list_command.py``
     - ``tests/command_line/test_list_command.py``
     - 6
     - 6
     - Solo identidad (``ehangor``)
     - 6
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/command_line/test_output_encoding.py``
     - ``tests/command_line/test_output_encoding.py``
     - 1
     - 1
     - Solo identidad (``ehangor``)
     - 1
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/command_line/test_output_ownership.py``
     - ``tests/command_line/test_output_ownership.py``
     - 4
     - 4
     - Solo identidad (``ehangor``)
     - 4
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/command_line/test_purge_command.py``
     - ``tests/command_line/test_purge_command.py``
     - 2
     - 2
     - Solo identidad (``ehangor``)
     - 2
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/command_line/test_retry_command.py``
     - ``tests/command_line/test_retry_command.py``
     - 3
     - 3
     - Solo identidad (``ehangor``)
     - 3
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/command_line/test_run_busy_queue.py``
     - ``tests/command_line/test_run_busy_queue.py``
     - 1
     - 1
     - Solo identidad (``ehangor``)
     - 1
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/command_line/test_run_command.py``
     - ``tests/command_line/test_run_command.py``
     - 16
     - 16
     - Solo identidad (``ehangor``)
     - 16
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/command_line/test_run_interruption.py``
     - ``tests/command_line/test_run_interruption.py``
     - 4
     - 4
     - Solo identidad (``ehangor``)
     - 4
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/command_line/test_unusable_database.py``
     - ``tests/command_line/test_unusable_database.py``
     - 2
     - 2
     - Solo identidad (``ehangor``)
     - 2
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/command_line/test_worker_start_failure.py``
     - ``tests/command_line/test_worker_start_failure.py``
     - 2
     - 2
     - Solo identidad (``ehangor``)
     - 2
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/command_line/test_youtube_challenge_solving.py``
     - ``tests/command_line/test_youtube_challenge_solving.py``
     - 1
     - 1
     - Identidad y formato
     - 0
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/configuration/test_settings_loader.py``
     - ``tests/configuration/test_settings_loader.py``
     - 15
     - 15
     - Identidad y formato
     - 15
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/conftest.py``
     - ``tests/conftest.py``
     - —
     - —
     - Solo identidad (``ehangor``)
     - 0
     - 0
     - 0
     - ``PRESERVE``
   * - ``tests/dependency_rules/test_import_contracts.py``
     - ``tests/dependency_rules/test_import_contracts.py``
     - 5
     - 5
     - Solo identidad (``ehangor``)
     - 5
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/diagnostics/test_diagnose_environment.py``
     - ``tests/diagnostics/test_diagnose_environment.py``
     - 8
     - 8
     - Etiqueta de la fuente ``bundled`` → ``managed build`` y texto de ejemplo del error (ADR-0038); mismas comprobaciones
     - 8
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/doubles/__init__.py``
     - ``tests/doubles/__init__.py``
     - —
     - —
     - Solo identidad (``ehangor``)
     - 0
     - 0
     - 0
     - ``PRESERVE``
   * - ``tests/doubles/abandoned_tree_owner.py``
     - ``tests/doubles/abandoned_tree_owner.py``
     - —
     - —
     - Solo identidad (``ehangor``)
     - 0
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/doubles/fake_media_source.py``
     - ``tests/doubles/fake_media_source.py``
     - —
     - —
     - Solo identidad (``ehangor``)
     - 0
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/doubles/fake_process_tree_terminator.py``
     - ``tests/doubles/fake_process_tree_terminator.py``
     - —
     - —
     - Solo identidad (``ehangor``)
     - 0
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/doubles/in_memory_job_request_inbox.py``
     - ``tests/doubles/in_memory_job_request_inbox.py``
     - —
     - —
     - Solo identidad (``ehangor``)
     - 0
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/doubles/in_memory_job_store.py``
     - ``tests/doubles/in_memory_job_store.py``
     - —
     - —
     - Solo identidad (``ehangor``)
     - 0
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/doubles/process_tree.py``
     - ``tests/doubles/process_tree.py``
     - —
     - —
     - Solo identidad (``ehangor``)
     - 0
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/doubles/scripted_worker_pool.py``
     - ``tests/doubles/scripted_worker_pool.py``
     - —
     - —
     - Solo identidad (``ehangor``)
     - 0
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/ffmpeg_discovery/test_file_system_ffmpeg_locator.py``
     - ``tests/ffmpeg_discovery/test_file_system_ffmpeg_locator.py``
     - 15
     - 15
     - Build gestionada con manifiesto aparte (ADR-0038). La prueba del puntero de Git LFS se conserva con sus 2 casos como «archivo que no es el binario real»; el mensaje esperado indica ``scripts.acquire_ffmpeg`` en lugar de ``git lfs pull``
     - 15
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/job_queue/test_cancel_job.py``
     - ``tests/job_queue/test_cancel_job.py``
     - 9
     - 9
     - Solo identidad (``ehangor``)
     - 9
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/job_queue/test_cancellation_with_real_workers.py``
     - ``tests/job_queue/test_cancellation_with_real_workers.py``
     - 2
     - 2
     - Solo identidad (``ehangor``)
     - 2
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/job_queue/test_enqueue_media.py``
     - ``tests/job_queue/test_enqueue_media.py``
     - 7
     - 7
     - Solo identidad (``ehangor``)
     - 7
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/job_queue/test_job_event_applier.py``
     - ``tests/job_queue/test_job_event_applier.py``
     - 12
     - 12
     - Solo identidad (``ehangor``)
     - 12
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/job_queue/test_list_jobs.py``
     - ``tests/job_queue/test_list_jobs.py``
     - 5
     - 5
     - Solo identidad (``ehangor``)
     - 5
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/job_queue/test_purge_finished_jobs.py``
     - ``tests/job_queue/test_purge_finished_jobs.py``
     - 14
     - 14
     - Solo identidad (``ehangor``)
     - 14
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/job_queue/test_real_interruption_recovery.py``
     - ``tests/job_queue/test_real_interruption_recovery.py``
     - 1
     - 1
     - Solo identidad (``ehangor``)
     - 1
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/job_queue/test_recover_interrupted_jobs.py``
     - ``tests/job_queue/test_recover_interrupted_jobs.py``
     - 3
     - 3
     - Solo identidad (``ehangor``)
     - 3
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/job_queue/test_retry_job.py``
     - ``tests/job_queue/test_retry_job.py``
     - 3
     - 3
     - Solo identidad (``ehangor``)
     - 3
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/job_queue/test_run_queue.py``
     - ``tests/job_queue/test_run_queue.py``
     - 12
     - 12
     - Solo identidad (``ehangor``)
     - 12
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/job_queue/test_run_queue_job_requests.py``
     - ``tests/job_queue/test_run_queue_job_requests.py``
     - 15
     - 15
     - Solo identidad (``ehangor``)
     - 15
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/job_storage/test_busy_queue_waiting.py``
     - ``tests/job_storage/test_busy_queue_waiting.py``
     - 3
     - 3
     - Solo identidad (``ehangor``)
     - 3
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/job_storage/test_sqlite_connection.py``
     - ``tests/job_storage/test_sqlite_connection.py``
     - 16
     - 16
     - Solo identidad (``ehangor``)
     - 16
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/job_storage/test_sqlite_job_request_inbox.py``
     - ``tests/job_storage/test_sqlite_job_request_inbox.py``
     - 4
     - 4
     - Solo identidad (``ehangor``)
     - 4
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/job_storage/test_sqlite_job_store.py``
     - ``tests/job_storage/test_sqlite_job_store.py``
     - 25
     - 25
     - Solo identidad (``ehangor``)
     - 25
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/jobs/test_job.py``
     - ``tests/jobs/test_job.py``
     - 28
     - 28
     - Solo identidad (``ehangor``)
     - 28
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/jobs/test_job_events.py``
     - ``tests/jobs/test_job_events.py``
     - 22
     - 22
     - Solo identidad (``ehangor``)
     - 22
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/jobs/test_job_lifecycle.py``
     - ``tests/jobs/test_job_lifecycle.py``
     - 88
     - 88
     - Solo identidad (``ehangor``)
     - 88
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/jobs/test_media_key.py``
     - ``tests/jobs/test_media_key.py``
     - 4
     - 4
     - Solo identidad (``ehangor``)
     - 4
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/jobs/test_playlist_context.py``
     - ``tests/jobs/test_playlist_context.py``
     - 6
     - 6
     - Solo identidad (``ehangor``)
     - 6
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/jobs/test_playlist_entry.py``
     - ``tests/jobs/test_playlist_entry.py``
     - 4
     - 4
     - Solo identidad (``ehangor``)
     - 4
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/media_extraction/test_failure_classifier.py``
     - ``tests/media_extraction/test_failure_classifier.py``
     - 15
     - 15
     - Solo identidad (``ehangor``)
     - 15
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/media_extraction/test_output_claims.py``
     - ``tests/media_extraction/test_output_claims.py``
     - 18
     - 18
     - Solo identidad (``ehangor``)
     - 15
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/media_extraction/test_playlist_output_template.py``
     - ``tests/media_extraction/test_playlist_output_template.py``
     - 8
     - 8
     - Solo identidad (``ehangor``)
     - 8
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/media_extraction/test_progress_event_translator.py``
     - ``tests/media_extraction/test_progress_event_translator.py``
     - 9
     - 9
     - Solo identidad (``ehangor``)
     - 9
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/media_extraction/test_yt_dlp_download_retry_contract.py``
     - ``tests/media_extraction/test_yt_dlp_download_retry_contract.py``
     - 1
     - 1
     - Solo identidad (``ehangor``)
     - 1
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/media_extraction/test_yt_dlp_format_error_contract.py``
     - ``tests/media_extraction/test_yt_dlp_format_error_contract.py``
     - 5
     - 5
     - Solo identidad (``ehangor``)
     - 5
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/media_extraction/test_yt_dlp_javascript_runtime.py``
     - ``tests/media_extraction/test_yt_dlp_javascript_runtime.py``
     - 1
     - 1
     - Solo identidad (``ehangor``)
     - 1
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/media_extraction/test_yt_dlp_media_source.py``
     - ``tests/media_extraction/test_yt_dlp_media_source.py``
     - 35
     - 35
     - Solo identidad (``ehangor``)
     - 32
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/media_extraction/test_yt_dlp_parameters.py``
     - ``tests/media_extraction/test_yt_dlp_parameters.py``
     - 9
     - 9
     - Solo cambia una ruta ficticia de ejemplo
     - 9
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/media_extraction/test_yt_dlp_playlist_entries.py``
     - ``tests/media_extraction/test_yt_dlp_playlist_entries.py``
     - 13
     - 13
     - Solo identidad (``ehangor``)
     - 13
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/real_environment_guard.py``
     - ``tests/real_environment_guard.py``
     - —
     - —
     - Protege también la carpeta de descargas del predecesor
     - 0
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/test_check_commit_message.py``
     - ``tests/test_check_commit_message.py``
     - 6
     - 6
     - Solo identidad (``ehangor``)
     - 6
     - 0
     - 0
     - ``PRESERVE``
   * - ``tests/test_check_requirements_model.py``
     - ``tests/test_check_requirements_model.py``
     - 54
     - 63
     - Rutas de ``docs/source/``; 9 pruebas nuevas del catálogo de FR y de la matriz de trazabilidad (positivas y negativas)
     - 63
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/test_git_hooks.py``
     - ``tests/test_git_hooks.py``
     - 11
     - 13
     - Ya no exige ``git-lfs``; 2 pruebas nuevas: la publicación no invoca ``git-lfs`` y el instalador sustituye su stub
     - 13
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/test_real_environment_guard.py``
     - ``tests/test_real_environment_guard.py``
     - 4
     - 4
     - Solo identidad (``ehangor``)
     - 4
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/vendor/test_vendored_ffmpeg.py``
     - ``tests/ffmpeg_discovery/test_managed_ffmpeg_build.py``
     - 10
     - 10
     - Sustituido: las comprobaciones del manifiesto (contenido, URL fechada, SHA-256, código fuente) corren en cualquier sistema; las de los binarios, cuando la build está obtenida; las de arranque siguen marcadas ``windows``; 1 prueba ``network`` nueva verifica la URL
     - 6
     - 0
     - 0
     - ``REPLACE``
   * - ``tests/workers/test_process_tree_terminator.py``
     - ``tests/workers/test_process_tree_terminator.py``
     - 10
     - 10
     - Solo identidad (``ehangor``)
     - 6
     - 0
     - 0
     - ``UPDATE``
   * - ``tests/workers/test_process_worker_pool.py``
     - ``tests/workers/test_process_worker_pool.py``
     - 19
     - 19
     - Solo identidad (``ehangor``)
     - 19
     - 0
     - 0
     - ``UPDATE``
   * - —
     - ``tests/test_acquire_ffmpeg.py``
     - —
     - 12
     - Nuevo: obtención de la build (12 pruebas, 10 negativas)
     - 12
     - 0
     - 0
     - ``NEW``
   * - —
     - ``tests/job_storage/test_predecessor_queue_database.py``
     - —
     - 4
     - Nuevo: una base del predecesor se abre en ehangor (4 pruebas)
     - 4
     - 0
     - 0
     - ``NEW``
   * - —
     - ``tests/test_documentation_build.py``
     - —
     - 8
     - Nuevo: la verificación docs detecta toctree, anclas, enlaces y documentos huérfanos, y admite el material de terceros y Mermaid (8 pruebas, 4 negativas)
     - 8
     - 0
     - 0
     - ``NEW``
