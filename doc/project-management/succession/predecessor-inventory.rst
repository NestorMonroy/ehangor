.. _project-management-succession-predecessor-inventory:

=================================================
Inventario del predecesor y matriz de disposición
=================================================

:Generado por: ``scripts/experiments/predecessor_disposition.py``; no se edita a mano.
:Predecesor: ``queued-media-downloader``, commit ``d40f2d1b621c53b7fa1f45beb4294aeff5154e93``.
:Destino: el árbol de trabajo de ehangor en el que se ejecutó.
:Nota (instrucción 1.2.1): registro histórico de la transición. El generador se trasladó a ``tools/research/predecessor_disposition.py`` en la 1.2.0 (``55ddd4a``); este contenido no se ha regenerado y la ruta de arriba es la de su ejecución.
:Nota (instrucción 1.4.0): convertido de Markdown a RST sin regenerar (§127; ``convert_markdown``, comparación estructural sin diferencias). El generador se retiró en la 1.3.0 (recuperable con ``git show 951c7cf:tools/research/predecessor_disposition.py``). Las rutas de destino (``docs/source/…``) son las de su ejecución; el material de referencia está hoy en ``reference-material/`` (ADR-0040).

1. Censo
--------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Cantidad
   * - Archivos versionados
     - 359
   * - Archivos: ADR
     - 36
   * - Archivos: binario de terceros
     - 9
   * - Archivos: configuración
     - 4
   * - Archivos: código fuente
     - 85
   * - Archivos: documentación
     - 68
   * - Archivos: evidencia
     - 11
   * - Archivos: experimento
     - 4
   * - Archivos: licencia
     - 2
   * - Archivos: material de referencia
     - 58
   * - Archivos: migración
     - 4
   * - Archivos: prueba
     - 71
   * - Archivos: script
     - 7
   * - Paquetes de Python (``__init__.py``)
     - 10
   * - Módulos de Python del paquete
     - 85
   * - Clases: Protocol
     - 9
   * - Clases: clase
     - 39
   * - Clases: dataclass
     - 35
   * - Clases: enum
     - 8
   * - Clases: excepción
     - 14
   * - Funciones de módulo
     - 127
   * - Métodos
     - 218
   * - Funciones de prueba (sin expandir parámetros)
     - 415
   * - Fixtures de pytest
     - 25

2. Disposiciones
----------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Disposición
     - Archivos
   * - ``ARCHIVE``
     - 16
   * - ``EXCLUDE``
     - 11
   * - ``MOVE``
     - 134
   * - ``PRESERVE``
     - 5
   * - ``RENAME``
     - 144
   * - ``REPLACE``
     - 2
   * - ``UPDATE``
     - 47

3. Matriz por archivo
---------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Procedencia
     - Tipo
     - Responsabilidad
     - Estado
     - Disposición
     - Destino
     - Justificación
     - Relaciones afectadas
     - Evidencia
     - Resultado
   * - ``.gitattributes``
     - configuración
     - proyecto
     - vigente
     - ``EXCLUDE``
     - —
     - Binario o configuración de Git LFS de ffmpeg: no se versiona (ADR-0038); se obtiene con scripts.acquire_ffmpeg y se verifica contra third_party/ffmpeg/SOURCE.md
     - ADR-0005, ADR-0020, UC-01 A1 y A2
     - run_checks (siete verificaciones)
     - comprobado
   * - ``.gitignore``
     - configuración
     - proyecto
     - vigente
     - ``UPDATE``
     - ``.gitignore``
     - Contenido reconciliado en la transición
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``LICENSE``
     - licencia
     - proyecto
     - vigente
     - ``UPDATE``
     - ``LICENSE``
     - Contenido reconciliado en la transición
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``README.md``
     - documentación
     - proyecto
     - vigente
     - ``UPDATE``
     - ``README.md``
     - Contenido reconciliado en la transición
     - —
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/design/00-vocabulary.md``
     - documentación
     - documentación: design
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/00-vocabulary.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/design/01-architecture.md``
     - documentación
     - documentación: design
     - vigente
     - ``UPDATE``
     - ``docs/source/architecture/01-architecture.md``
     - Cambia de ubicación y su contenido se reconcilió
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/design/02-flows-persistence-and-operations.md``
     - documentación
     - documentación: design
     - vigente
     - ``UPDATE``
     - ``docs/source/architecture/02-flows-persistence-and-operations.md``
     - Cambia de ubicación y su contenido se reconcilió
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/design/03-target-architecture-and-evolution.md``
     - documentación
     - documentación: design
     - vigente
     - ``UPDATE``
     - ``docs/source/architecture/03-target-architecture-and-evolution.md``
     - Cambia de ubicación y su contenido se reconcilió
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/README.md``
     - documentación
     - documentación: notes
     - vigente
     - ``UPDATE``
     - ``docs/source/architecture/decisions/index.md``
     - Cambia de ubicación y su contenido se reconcilió
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0001-project-scope.md``
     - ADR
     - documentación: notes
     - vigente
     - ``UPDATE``
     - ``docs/source/architecture/decisions/adr-0001-project-scope.md``
     - Cambia de ubicación y su contenido se reconcilió
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0002-pinned-yt-dlp-version.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0002-pinned-yt-dlp-version.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0003-packaging-with-uv-and-pyproject.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0003-packaging-with-uv-and-pyproject.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0004-windows-x64-target-platform.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0004-windows-x64-target-platform.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0005-vendored-ffmpeg-lgpl-shared.md``
     - ADR
     - documentación: notes
     - vigente
     - ``UPDATE``
     - ``docs/source/architecture/decisions/adr-0005-vendored-ffmpeg-lgpl-shared.md``
     - Cambia de ubicación y su contenido se reconcilió
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0006-ffmpeg-resolution-and-verification.md``
     - ADR
     - documentación: notes
     - vigente
     - ``UPDATE``
     - ``docs/source/architecture/decisions/adr-0006-ffmpeg-resolution-and-verification.md``
     - Cambia de ubicación y su contenido se reconcilió
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0007-project-license-unlicense.md``
     - ADR
     - documentación: notes
     - vigente
     - ``UPDATE``
     - ``docs/source/architecture/decisions/adr-0007-project-license-unlicense.md``
     - Cambia de ubicación y su contenido se reconcilió
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0008-process-based-worker-pool.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0008-process-based-worker-pool.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0009-playlist-expansion-into-jobs.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0009-playlist-expansion-into-jobs.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0010-sqlite-persistent-queue.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0010-sqlite-persistent-queue.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0011-code-conventions.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0011-code-conventions.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0012-no-download-archive-no-database-triggers.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0012-no-download-archive-no-database-triggers.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0013-process-tree-terminator-abstraction.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0013-process-tree-terminator-abstraction.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0014-use-case-structure-and-vocabulary.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0014-use-case-structure-and-vocabulary.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0015-project-and-package-name.md``
     - ADR
     - documentación: notes
     - vigente
     - ``UPDATE``
     - ``docs/source/architecture/decisions/adr-0015-project-and-package-name.md``
     - Cambia de ubicación y su contenido se reconcilió
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0016-component-packages-and-flat-layout.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0016-component-packages-and-flat-layout.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0017-ffmpeg-inspired-public-api-and-dependency-graph.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0017-ffmpeg-inspired-public-api-and-dependency-graph.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0018-ffmpeg-build-selection.md``
     - ADR
     - documentación: notes
     - vigente
     - ``UPDATE``
     - ``docs/source/architecture/decisions/adr-0018-ffmpeg-build-selection.md``
     - Cambia de ubicación y su contenido se reconcilió
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0019-code-quality-tools.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0019-code-quality-tools.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0020-repository-branching-and-lfs.md``
     - ADR
     - documentación: notes
     - vigente
     - ``UPDATE``
     - ``docs/source/architecture/decisions/adr-0020-repository-branching-and-lfs.md``
     - Cambia de ubicación y su contenido se reconcilió
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0021-tdd-and-windows-validation-without-ci.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0021-tdd-and-windows-validation-without-ci.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0022-hybrid-approach-and-task-decomposition.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0022-hybrid-approach-and-task-decomposition.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0023-roles-and-scope-boxed-iterations.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0023-roles-and-scope-boxed-iterations.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0024-verification-by-tdd-and-review-focus.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0024-verification-by-tdd-and-review-focus.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0025-reference-material-distribution.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0025-reference-material-distribution.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0026-smart-app-control-precondition.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0026-smart-app-control-precondition.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0027-video-links-inside-lists.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0027-video-links-inside-lists.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0028-playlist-child-output-template.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0028-playlist-child-output-template.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0029-process-tree-termination-on-windows.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0029-process-tree-termination-on-windows.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0030-final-file-ownership-claims.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0030-final-file-ownership-claims.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0031-site-waits-and-network-waits.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0031-site-waits-and-network-waits.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0032-reusable-engine-and-platform-capabilities.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0032-reusable-engine-and-platform-capabilities.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0033-output-identity-and-storage-references.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0033-output-identity-and-storage-references.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0034-single-coordinator-and-isolated-execution.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0034-single-coordinator-and-isolated-execution.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0035-derived-results-and-stage-composition.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0035-derived-results-and-stage-composition.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/adr-0036-commercial-entitlement-boundary.md``
     - ADR
     - documentación: notes
     - vigente
     - ``MOVE``
     - ``docs/source/architecture/decisions/adr-0036-commercial-entitlement-boundary.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/experiments/architecture-inventory-linux.json``
     - evidencia
     - documentación: notes
     - histórico
     - ``ARCHIVE``
     - ``docs/source/quality/experiments/architecture-inventory-linux.json``
     - Registro de una iteración o experimento cerrado
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/experiments/architecture-inventory.md``
     - evidencia
     - documentación: notes
     - histórico
     - ``ARCHIVE``
     - ``docs/source/quality/experiments/architecture-inventory.md``
     - Registro de una iteración o experimento cerrado
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/experiments/execution-alternatives-linux-run2.json``
     - evidencia
     - documentación: notes
     - histórico
     - ``ARCHIVE``
     - ``docs/source/quality/experiments/execution-alternatives-linux-run2.json``
     - Registro de una iteración o experimento cerrado
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/experiments/execution-alternatives-linux.json``
     - evidencia
     - documentación: notes
     - histórico
     - ``ARCHIVE``
     - ``docs/source/quality/experiments/execution-alternatives-linux.json``
     - Registro de una iteración o experimento cerrado
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/experiments/execution-alternatives.md``
     - evidencia
     - documentación: notes
     - histórico
     - ``ARCHIVE``
     - ``docs/source/quality/experiments/execution-alternatives.md``
     - Registro de una iteración o experimento cerrado
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/experiments/requirements-qualification-linux.json``
     - evidencia
     - documentación: notes
     - histórico
     - ``ARCHIVE``
     - ``docs/source/quality/experiments/requirements-qualification-linux.json``
     - Registro de una iteración o experimento cerrado
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/experiments/requirements-qualification.md``
     - evidencia
     - documentación: notes
     - histórico
     - ``ARCHIVE``
     - ``docs/source/quality/experiments/requirements-qualification.md``
     - Registro de una iteración o experimento cerrado
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/experiments/t33-linux-results.json``
     - evidencia
     - documentación: notes
     - histórico
     - ``ARCHIVE``
     - ``docs/source/quality/experiments/t33-linux-results.json``
     - Registro de una iteración o experimento cerrado
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/experiments/t33-process-tree-termination.md``
     - evidencia
     - documentación: notes
     - histórico
     - ``ARCHIVE``
     - ``docs/source/quality/experiments/t33-process-tree-termination.md``
     - Registro de una iteración o experimento cerrado
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/experiments/t33-windows-results-candidate-1.json``
     - evidencia
     - documentación: notes
     - histórico
     - ``ARCHIVE``
     - ``docs/source/quality/experiments/t33-windows-results-candidate-1.json``
     - Registro de una iteración o experimento cerrado
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/notes/experiments/t33-windows-results-f3e041a.json``
     - evidencia
     - documentación: notes
     - histórico
     - ``ARCHIVE``
     - ``docs/source/quality/experiments/t33-windows-results-f3e041a.json``
     - Registro de una iteración o experimento cerrado
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/process/development-case.md``
     - documentación
     - documentación: process
     - vigente
     - ``UPDATE``
     - ``docs/source/engineering/development-case.md``
     - Cambia de ubicación y su contenido se reconcilió
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/process/validation-use-case-model.md``
     - documentación
     - documentación: process
     - vigente
     - ``MOVE``
     - ``docs/source/engineering/validation-use-case-model.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/process/yt-dlp-update-procedure.md``
     - documentación
     - documentación: process
     - vigente
     - ``MOVE``
     - ``docs/source/engineering/yt-dlp-update-procedure.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/product-management/business-model-and-case.md``
     - documentación
     - documentación: product-management
     - vigente
     - ``MOVE``
     - ``docs/source/business/business-model-and-case.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/product-management/product-roadmap.md``
     - documentación
     - documentación: product-management
     - vigente
     - ``MOVE``
     - ``docs/source/product/product-roadmap.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/project-management/evaluation-guide-e1.md``
     - documentación
     - documentación: project-management
     - histórico
     - ``ARCHIVE``
     - ``docs/source/project-management/evaluation-guide-e1.md``
     - Registro de una iteración o experimento cerrado
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/project-management/governance.md``
     - documentación
     - documentación: project-management
     - vigente
     - ``UPDATE``
     - ``docs/source/project-management/governance.md``
     - Cambia de ubicación y su contenido se reconcilió
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/project-management/iteration-plan-e1.md``
     - documentación
     - documentación: project-management
     - histórico
     - ``ARCHIVE``
     - ``docs/source/project-management/iteration-plan-e1.md``
     - Registro de una iteración o experimento cerrado
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/project-management/iteration-plan-e2.md``
     - documentación
     - documentación: project-management
     - histórico
     - ``ARCHIVE``
     - ``docs/source/project-management/iteration-plan-e2.md``
     - Registro de una iteración o experimento cerrado
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/project-management/iteration-plan-e3.md``
     - documentación
     - documentación: project-management
     - vigente
     - ``UPDATE``
     - ``docs/source/project-management/iteration-plan-e3.md``
     - Cambia de ubicación y su contenido se reconcilió
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/project-management/pre-acceptance-audit.md``
     - documentación
     - documentación: project-management
     - histórico
     - ``ARCHIVE``
     - ``docs/source/project-management/pre-acceptance-audit.md``
     - Registro de una iteración o experimento cerrado
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/project-management/risk-list.md``
     - documentación
     - documentación: project-management
     - vigente
     - ``UPDATE``
     - ``docs/source/project-management/risk-list.md``
     - Cambia de ubicación y su contenido se reconcilió
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/project-management/t42-results.md``
     - documentación
     - documentación: project-management
     - histórico
     - ``ARCHIVE``
     - ``docs/source/project-management/t42-results.md``
     - Registro de una iteración o experimento cerrado
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/project-management/windows-validation-campaign.md``
     - documentación
     - documentación: project-management
     - vigente
     - ``UPDATE``
     - ``docs/source/project-management/windows-validation-campaign.md``
     - Cambia de ubicación y su contenido se reconcilió
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/README.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/README.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/design-pattern/composition.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/design-pattern/composition.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/glossary/availability.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/glossary/availability.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/glossary/case.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/glossary/case.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/glossary/cognitive.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/glossary/cognitive.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/glossary/cohesion.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/glossary/cohesion.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/glossary/coupling.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/glossary/coupling.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/glossary/dependability.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/glossary/dependability.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/glossary/efficiency.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/glossary/efficiency.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/glossary/extendability.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/glossary/extendability.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/glossary/extensibility-extendability.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/glossary/extensibility-extendability.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/glossary/extensibility.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/glossary/extensibility.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/glossary/fragility.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/glossary/fragility.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/glossary/immobility.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/glossary/immobility.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/glossary/maintainability.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/glossary/maintainability.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/glossary/portability.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/glossary/portability.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/glossary/readability.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/glossary/readability.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/glossary/refactor.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/glossary/refactor.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/glossary/reliability.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/glossary/reliability.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/glossary/reusability.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/glossary/reusability.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/glossary/rigidity.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/glossary/rigidity.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/glossary/robustness.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/glossary/robustness.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/glossary/scalability.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/glossary/scalability.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/glossary/usability.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/glossary/usability.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/method/extraction.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/method/extraction.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/method/inversion.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/method/inversion.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/practise/assert.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/practise/assert.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/practise/boolean.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/practise/boolean.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/practise/class.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/practise/class.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/practise/clean.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/practise/clean.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/practise/comment.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/practise/comment.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/practise/documentation.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/practise/documentation.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/practise/exception.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/practise/exception.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/practise/function.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/practise/function.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/practise/magic.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/practise/magic.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/practise/naming.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/practise/naming.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/practise/nesting.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/practise/nesting.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/practise/optimization.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/practise/optimization.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/practise/order.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/practise/order.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/practise/readability.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/practise/readability.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/practise/security.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/practise/security.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/principle/aaa.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/principle/aaa.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/principle/bduf.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/principle/bduf.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/principle/bsr.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/principle/bsr.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/principle/dip.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/principle/dip.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/principle/dry.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/principle/dry.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/principle/dtsttcpw.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/principle/dtsttcpw.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/principle/first.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/principle/first.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/principle/isp.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/principle/isp.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/principle/kiss.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/principle/kiss.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/principle/lod.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/principle/lod.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/principle/ocp.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/principle/ocp.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/principle/pola.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/principle/pola.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/principle/sod.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/principle/sod.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/principle/srp.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/principle/srp.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/principle/xp.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/principle/xp.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/clean-code-guidelines/principle/yagni.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``MOVE``
     - ``docs/source/knowledge-base/references/clean-code-guidelines/principle/yagni.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/reference/naming-principles/clean-code-naming-principles.md``
     - material de referencia
     - documentación: reference
     - vigente
     - ``UPDATE``
     - ``docs/source/knowledge-base/references/naming-principles/clean-code-naming-principles.md``
     - Cambia de ubicación y su contenido se reconcilió
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/business-rules.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/business-rules.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/failure-conditions.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/failure-conditions.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/requirements-analysis.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/requirements-analysis.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/supplementary-specification.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``UPDATE``
     - ``docs/source/requirements/supplementary-specification.md``
     - Cambia de ubicación y su contenido se reconcilió
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-case-model.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``UPDATE``
     - ``docs/source/requirements/use-case-model.md``
     - Cambia de ubicación y su contenido se reconcilió
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-01-install-and-verify-environment.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``UPDATE``
     - ``docs/source/requirements/use-cases/uc-01-install-and-verify-environment.md``
     - Cambia de ubicación y su contenido se reconcilió
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-02-enqueue-media.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-02-enqueue-media.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-03-download-single-media.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-03-download-single-media.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-04-expand-playlist.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-04-expand-playlist.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-05-cancel-job.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-05-cancel-job.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-06-recover-and-resume-queue.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-06-recover-and-resume-queue.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-07-retry-job.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-07-retry-job.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-08-list-jobs.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-08-list-jobs.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-09-show-job.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-09-show-job.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-10-purge-finished-jobs.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-10-purge-finished-jobs.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-11-preserve-jobs-under-external-conditions.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-11-preserve-jobs-under-external-conditions.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-14-control-queue-execution.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-14-control-queue-execution.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-15-inspect-media-before-enqueueing.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-15-inspect-media-before-enqueueing.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-16-prepare-a-diagnostic-report.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-16-prepare-a-diagnostic-report.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-17-preserve-work-under-storage-failures.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-17-preserve-work-under-storage-failures.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-18-manage-download-profiles.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-18-manage-download-profiles.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-19-manage-authorized-access-profiles.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-19-manage-authorized-access-profiles.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-20-manage-application-configuration.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-20-manage-application-configuration.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-21-schedule-queue-execution.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-21-schedule-queue-execution.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-22-export-and-import-queue.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-22-export-and-import-queue.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-23-back-up-and-restore-queue.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-23-back-up-and-restore-queue.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-24-retrieve-supplementary-media-information.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-24-retrieve-supplementary-media-information.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-25-manage-downloaded-media.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-25-manage-downloaded-media.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-26-verify-downloaded-media.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-26-verify-downloaded-media.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-27-manage-media-dependencies.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-27-manage-media-dependencies.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-28-receive-operational-notifications.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-28-receive-operational-notifications.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-29-modify-pending-jobs.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-29-modify-pending-jobs.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-30-manage-content-subscriptions.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-30-manage-content-subscriptions.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-31-retrieve-new-content.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-31-retrieve-new-content.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-32-update-the-application.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-32-update-the-application.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-33-transcribe-media.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-33-transcribe-media.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-34-translate-transcript.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-34-translate-transcript.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-35-summarize-media-content.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-35-summarize-media-content.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-36-generate-subtitles.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-36-generate-subtitles.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-37-generate-speech.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-37-generate-speech.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-38-dub-media.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-38-dub-media.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-39-manage-inference-models.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-39-manage-inference-models.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-40-manage-media-collections.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-40-manage-media-collections.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-41-acquire-ad-free-mode.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-41-acquire-ad-free-mode.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-42-manage-processing-projects.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-42-manage-processing-projects.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/use-cases/uc-43-manage-voices.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``MOVE``
     - ``docs/source/requirements/use-cases/uc-43-manage-voices.md``
     - Cambia de ubicación o de nombre; contenido equivalente
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``doc/requirements/vision.md``
     - documentación
     - documentación: requirements
     - vigente
     - ``UPDATE``
     - ``docs/source/product/vision.md``
     - Cambia de ubicación y su contenido se reconcilió
     - enlaces relativos reescritos
     - check_requirements_model (enlaces) y docs
     - comprobado
   * - ``pyproject.toml``
     - configuración
     - proyecto
     - vigente
     - ``UPDATE``
     - ``pyproject.toml``
     - Contenido reconciliado en la transición
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/__init__.py``
     - código fuente
     - proyecto
     - vigente
     - ``RENAME``
     - ``ehangor/__init__.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/__main__.py``
     - código fuente
     - proyecto
     - vigente
     - ``RENAME``
     - ``ehangor/__main__.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/command_line/__init__.py``
     - código fuente
     - componente command_line
     - vigente
     - ``RENAME``
     - ``ehangor/command_line/__init__.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/command_line/cancel_command.py``
     - código fuente
     - componente command_line
     - vigente
     - ``RENAME``
     - ``ehangor/command_line/cancel_command.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/command_line/command_parser.py``
     - código fuente
     - componente command_line
     - vigente
     - ``RENAME``
     - ``ehangor/command_line/command_parser.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/command_line/command_settings.py``
     - código fuente
     - componente command_line
     - vigente
     - ``RENAME``
     - ``ehangor/command_line/command_settings.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/command_line/composition_root.py``
     - código fuente
     - componente command_line
     - vigente
     - ``UPDATE``
     - ``ehangor/command_line/composition_root.py``
     - Cambia de ubicación y su contenido se reconcilió
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/command_line/console_interruption.py``
     - código fuente
     - componente command_line
     - vigente
     - ``RENAME``
     - ``ehangor/command_line/console_interruption.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/command_line/diagnose_command.py``
     - código fuente
     - componente command_line
     - vigente
     - ``RENAME``
     - ``ehangor/command_line/diagnose_command.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/command_line/enqueue_command.py``
     - código fuente
     - componente command_line
     - vigente
     - ``RENAME``
     - ``ehangor/command_line/enqueue_command.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/command_line/exit_code.py``
     - código fuente
     - componente command_line
     - vigente
     - ``RENAME``
     - ``ehangor/command_line/exit_code.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/command_line/job_presenter.py``
     - código fuente
     - componente command_line
     - vigente
     - ``RENAME``
     - ``ehangor/command_line/job_presenter.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/command_line/list_command.py``
     - código fuente
     - componente command_line
     - vigente
     - ``RENAME``
     - ``ehangor/command_line/list_command.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/command_line/log_file.py``
     - código fuente
     - componente command_line
     - vigente
     - ``RENAME``
     - ``ehangor/command_line/log_file.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/command_line/purge_command.py``
     - código fuente
     - componente command_line
     - vigente
     - ``RENAME``
     - ``ehangor/command_line/purge_command.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/command_line/retry_command.py``
     - código fuente
     - componente command_line
     - vigente
     - ``RENAME``
     - ``ehangor/command_line/retry_command.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/command_line/run_command.py``
     - código fuente
     - componente command_line
     - vigente
     - ``UPDATE``
     - ``ehangor/command_line/run_command.py``
     - Cambia de ubicación y su contenido se reconcilió
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/configuration/__init__.py``
     - código fuente
     - componente configuration
     - vigente
     - ``RENAME``
     - ``ehangor/configuration/__init__.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/configuration/settings.py``
     - código fuente
     - componente configuration
     - vigente
     - ``RENAME``
     - ``ehangor/configuration/settings.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/configuration/settings_loader.py``
     - código fuente
     - componente configuration
     - vigente
     - ``RENAME``
     - ``ehangor/configuration/settings_loader.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/diagnostics/__init__.py``
     - código fuente
     - componente diagnostics
     - vigente
     - ``RENAME``
     - ``ehangor/diagnostics/__init__.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/diagnostics/diagnose_environment.py``
     - código fuente
     - componente diagnostics
     - vigente
     - ``UPDATE``
     - ``ehangor/diagnostics/diagnose_environment.py``
     - Cambia de ubicación y su contenido se reconcilió
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/ffmpeg_discovery/__init__.py``
     - código fuente
     - componente ffmpeg_discovery
     - vigente
     - ``RENAME``
     - ``ehangor/ffmpeg_discovery/__init__.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/ffmpeg_discovery/checksum_cache.py``
     - código fuente
     - componente ffmpeg_discovery
     - vigente
     - ``RENAME``
     - ``ehangor/ffmpeg_discovery/checksum_cache.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/ffmpeg_discovery/ffmpeg_locator.py``
     - código fuente
     - componente ffmpeg_discovery
     - vigente
     - ``UPDATE``
     - ``ehangor/ffmpeg_discovery/ffmpeg_locator.py``
     - Cambia de ubicación y su contenido se reconcilió
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/ffmpeg_discovery/file_system_ffmpeg_locator.py``
     - código fuente
     - componente ffmpeg_discovery
     - vigente
     - ``UPDATE``
     - ``ehangor/ffmpeg_discovery/file_system_ffmpeg_locator.py``
     - Cambia de ubicación y su contenido se reconcilió
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/ffmpeg_discovery/vendored_build.py``
     - código fuente
     - componente ffmpeg_discovery
     - vigente
     - ``REPLACE``
     - ``ehangor/ffmpeg_discovery/managed_build.py``
     - Sustituido por la build gestionada (ADR-0038)
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/job_queue/__init__.py``
     - código fuente
     - componente job_queue
     - vigente
     - ``RENAME``
     - ``ehangor/job_queue/__init__.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/job_queue/cancel_job.py``
     - código fuente
     - componente job_queue
     - vigente
     - ``RENAME``
     - ``ehangor/job_queue/cancel_job.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/job_queue/enqueue_media.py``
     - código fuente
     - componente job_queue
     - vigente
     - ``RENAME``
     - ``ehangor/job_queue/enqueue_media.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/job_queue/job_event_applier.py``
     - código fuente
     - componente job_queue
     - vigente
     - ``RENAME``
     - ``ehangor/job_queue/job_event_applier.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/job_queue/list_jobs.py``
     - código fuente
     - componente job_queue
     - vigente
     - ``RENAME``
     - ``ehangor/job_queue/list_jobs.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/job_queue/purge_finished_jobs.py``
     - código fuente
     - componente job_queue
     - vigente
     - ``RENAME``
     - ``ehangor/job_queue/purge_finished_jobs.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/job_queue/recover_interrupted_jobs.py``
     - código fuente
     - componente job_queue
     - vigente
     - ``RENAME``
     - ``ehangor/job_queue/recover_interrupted_jobs.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/job_queue/retry_job.py``
     - código fuente
     - componente job_queue
     - vigente
     - ``RENAME``
     - ``ehangor/job_queue/retry_job.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/job_queue/run_queue.py``
     - código fuente
     - componente job_queue
     - vigente
     - ``RENAME``
     - ``ehangor/job_queue/run_queue.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/job_storage/__init__.py``
     - código fuente
     - componente job_storage
     - vigente
     - ``RENAME``
     - ``ehangor/job_storage/__init__.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/job_storage/busy_queue_waiting.py``
     - código fuente
     - componente job_storage
     - vigente
     - ``RENAME``
     - ``ehangor/job_storage/busy_queue_waiting.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/job_storage/job_request_inbox.py``
     - código fuente
     - componente job_storage
     - vigente
     - ``RENAME``
     - ``ehangor/job_storage/job_request_inbox.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/job_storage/job_store.py``
     - código fuente
     - componente job_storage
     - vigente
     - ``RENAME``
     - ``ehangor/job_storage/job_store.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/job_storage/migrations/0001_create_jobs.sql``
     - migración
     - componente job_storage
     - vigente
     - ``RENAME``
     - ``ehangor/job_storage/migrations/0001_create_jobs.sql``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/job_storage/migrations/0002_duplicates_by_output_kind.sql``
     - migración
     - componente job_storage
     - vigente
     - ``RENAME``
     - ``ehangor/job_storage/migrations/0002_duplicates_by_output_kind.sql``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/job_storage/migrations/0003_job_identity_and_output_ownership.sql``
     - migración
     - componente job_storage
     - vigente
     - ``RENAME``
     - ``ehangor/job_storage/migrations/0003_job_identity_and_output_ownership.sql``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/job_storage/migrations/0004_undecided_ownership_of_shared_files.sql``
     - migración
     - componente job_storage
     - vigente
     - ``RENAME``
     - ``ehangor/job_storage/migrations/0004_undecided_ownership_of_shared_files.sql``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/job_storage/sqlite_connection.py``
     - código fuente
     - componente job_storage
     - vigente
     - ``RENAME``
     - ``ehangor/job_storage/sqlite_connection.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/job_storage/sqlite_job_request_inbox.py``
     - código fuente
     - componente job_storage
     - vigente
     - ``RENAME``
     - ``ehangor/job_storage/sqlite_job_request_inbox.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/job_storage/sqlite_job_store.py``
     - código fuente
     - componente job_storage
     - vigente
     - ``RENAME``
     - ``ehangor/job_storage/sqlite_job_store.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/job_storage/sqlite_migrations.py``
     - código fuente
     - componente job_storage
     - vigente
     - ``RENAME``
     - ``ehangor/job_storage/sqlite_migrations.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/jobs/__init__.py``
     - código fuente
     - componente jobs
     - vigente
     - ``RENAME``
     - ``ehangor/jobs/__init__.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/jobs/download_options.py``
     - código fuente
     - componente jobs
     - vigente
     - ``RENAME``
     - ``ehangor/jobs/download_options.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/jobs/failure_reason.py``
     - código fuente
     - componente jobs
     - vigente
     - ``RENAME``
     - ``ehangor/jobs/failure_reason.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/jobs/job.py``
     - código fuente
     - componente jobs
     - vigente
     - ``RENAME``
     - ``ehangor/jobs/job.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/jobs/job_events.py``
     - código fuente
     - componente jobs
     - vigente
     - ``RENAME``
     - ``ehangor/jobs/job_events.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/jobs/job_kind.py``
     - código fuente
     - componente jobs
     - vigente
     - ``RENAME``
     - ``ehangor/jobs/job_kind.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/jobs/job_lifecycle.py``
     - código fuente
     - componente jobs
     - vigente
     - ``RENAME``
     - ``ehangor/jobs/job_lifecycle.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/jobs/job_request.py``
     - código fuente
     - componente jobs
     - vigente
     - ``RENAME``
     - ``ehangor/jobs/job_request.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/jobs/job_status.py``
     - código fuente
     - componente jobs
     - vigente
     - ``RENAME``
     - ``ehangor/jobs/job_status.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/jobs/media_key.py``
     - código fuente
     - componente jobs
     - vigente
     - ``RENAME``
     - ``ehangor/jobs/media_key.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/jobs/playlist_context.py``
     - código fuente
     - componente jobs
     - vigente
     - ``RENAME``
     - ``ehangor/jobs/playlist_context.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/jobs/playlist_entry.py``
     - código fuente
     - componente jobs
     - vigente
     - ``RENAME``
     - ``ehangor/jobs/playlist_entry.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/media_extraction/__init__.py``
     - código fuente
     - componente media_extraction
     - vigente
     - ``RENAME``
     - ``ehangor/media_extraction/__init__.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/media_extraction/failure_classifier.py``
     - código fuente
     - componente media_extraction
     - vigente
     - ``RENAME``
     - ``ehangor/media_extraction/failure_classifier.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/media_extraction/javascript_runtime.py``
     - código fuente
     - componente media_extraction
     - vigente
     - ``RENAME``
     - ``ehangor/media_extraction/javascript_runtime.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/media_extraction/media_source.py``
     - código fuente
     - componente media_extraction
     - vigente
     - ``RENAME``
     - ``ehangor/media_extraction/media_source.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/media_extraction/media_source_settings.py``
     - código fuente
     - componente media_extraction
     - vigente
     - ``RENAME``
     - ``ehangor/media_extraction/media_source_settings.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/media_extraction/output_claims.py``
     - código fuente
     - componente media_extraction
     - vigente
     - ``RENAME``
     - ``ehangor/media_extraction/output_claims.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/media_extraction/partial_files.py``
     - código fuente
     - componente media_extraction
     - vigente
     - ``RENAME``
     - ``ehangor/media_extraction/partial_files.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/media_extraction/playlist_output_template.py``
     - código fuente
     - componente media_extraction
     - vigente
     - ``RENAME``
     - ``ehangor/media_extraction/playlist_output_template.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/media_extraction/progress_event_translator.py``
     - código fuente
     - componente media_extraction
     - vigente
     - ``RENAME``
     - ``ehangor/media_extraction/progress_event_translator.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/media_extraction/recording_postprocessors.py``
     - código fuente
     - componente media_extraction
     - vigente
     - ``RENAME``
     - ``ehangor/media_extraction/recording_postprocessors.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/media_extraction/yt_dlp_expansion.py``
     - código fuente
     - componente media_extraction
     - vigente
     - ``RENAME``
     - ``ehangor/media_extraction/yt_dlp_expansion.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/media_extraction/yt_dlp_javascript_runtime.py``
     - código fuente
     - componente media_extraction
     - vigente
     - ``RENAME``
     - ``ehangor/media_extraction/yt_dlp_javascript_runtime.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/media_extraction/yt_dlp_media_source.py``
     - código fuente
     - componente media_extraction
     - vigente
     - ``RENAME``
     - ``ehangor/media_extraction/yt_dlp_media_source.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/media_extraction/yt_dlp_parameters.py``
     - código fuente
     - componente media_extraction
     - vigente
     - ``RENAME``
     - ``ehangor/media_extraction/yt_dlp_parameters.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/media_extraction/yt_dlp_playlist_entries.py``
     - código fuente
     - componente media_extraction
     - vigente
     - ``RENAME``
     - ``ehangor/media_extraction/yt_dlp_playlist_entries.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/media_extraction/yt_dlp_versions.py``
     - código fuente
     - componente media_extraction
     - vigente
     - ``RENAME``
     - ``ehangor/media_extraction/yt_dlp_versions.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/workers/__init__.py``
     - código fuente
     - componente workers
     - vigente
     - ``RENAME``
     - ``ehangor/workers/__init__.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/workers/console_interrupts.py``
     - código fuente
     - componente workers
     - vigente
     - ``RENAME``
     - ``ehangor/workers/console_interrupts.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/workers/job_cancellation.py``
     - código fuente
     - componente workers
     - vigente
     - ``RENAME``
     - ``ehangor/workers/job_cancellation.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/workers/posix_process_tree_terminator.py``
     - código fuente
     - componente workers
     - vigente
     - ``RENAME``
     - ``ehangor/workers/posix_process_tree_terminator.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/workers/process_queue_receiver.py``
     - código fuente
     - componente workers
     - vigente
     - ``RENAME``
     - ``ehangor/workers/process_queue_receiver.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/workers/process_tree_terminator.py``
     - código fuente
     - componente workers
     - vigente
     - ``RENAME``
     - ``ehangor/workers/process_tree_terminator.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/workers/process_worker_pool.py``
     - código fuente
     - componente workers
     - vigente
     - ``RENAME``
     - ``ehangor/workers/process_worker_pool.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/workers/windows_process_tree_terminator.py``
     - código fuente
     - componente workers
     - vigente
     - ``RENAME``
     - ``ehangor/workers/windows_process_tree_terminator.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/workers/worker_instructions.py``
     - código fuente
     - componente workers
     - vigente
     - ``RENAME``
     - ``ehangor/workers/worker_instructions.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/workers/worker_logging.py``
     - código fuente
     - componente workers
     - vigente
     - ``RENAME``
     - ``ehangor/workers/worker_logging.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/workers/worker_loop.py``
     - código fuente
     - componente workers
     - vigente
     - ``RENAME``
     - ``ehangor/workers/worker_loop.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/workers/worker_message.py``
     - código fuente
     - componente workers
     - vigente
     - ``RENAME``
     - ``ehangor/workers/worker_message.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``queued_media_downloader/workers/worker_pool.py``
     - código fuente
     - componente workers
     - vigente
     - ``RENAME``
     - ``ehangor/workers/worker_pool.py``
     - Cambia de ubicación o de nombre; contenido equivalente
     - imports y contratos de import-linter
     - run_checks (siete verificaciones)
     - comprobado
   * - ``scripts/check_commit_message.py``
     - script
     - automatización
     - vigente
     - ``PRESERVE``
     - ``scripts/check_commit_message.py``
     - Sin cambios
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``scripts/check_requirements_model.py``
     - script
     - automatización
     - vigente
     - ``UPDATE``
     - ``scripts/check_requirements_model.py``
     - Contenido reconciliado en la transición
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``scripts/experiments/architecture_inventory.py``
     - experimento
     - automatización
     - vigente
     - ``RENAME``
     - ``scripts/experiments/architecture_inventory.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``scripts/experiments/execution_alternatives.py``
     - experimento
     - automatización
     - vigente
     - ``RENAME``
     - ``scripts/experiments/execution_alternatives.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``scripts/experiments/process_tree_termination.py``
     - experimento
     - automatización
     - vigente
     - ``PRESERVE``
     - ``scripts/experiments/process_tree_termination.py``
     - Sin cambios
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``scripts/experiments/requirements_qualification.py``
     - experimento
     - automatización
     - vigente
     - ``UPDATE``
     - ``scripts/experiments/requirements_qualification.py``
     - Contenido reconciliado en la transición
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``scripts/git_hooks.py``
     - script
     - automatización
     - vigente
     - ``UPDATE``
     - ``scripts/git_hooks.py``
     - Contenido reconciliado en la transición
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``scripts/hooks/commit-msg``
     - script
     - automatización
     - vigente
     - ``RENAME``
     - ``scripts/hooks/commit-msg``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``scripts/hooks/pre-push``
     - script
     - automatización
     - vigente
     - ``UPDATE``
     - ``scripts/hooks/pre-push``
     - Contenido reconciliado en la transición
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``scripts/run_checks.py``
     - script
     - automatización
     - vigente
     - ``UPDATE``
     - ``scripts/run_checks.py``
     - Contenido reconciliado en la transición
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``scripts/windows/validation_campaign.ps1``
     - script
     - automatización
     - vigente
     - ``UPDATE``
     - ``scripts/windows/validation_campaign.ps1``
     - Contenido reconciliado en la transición
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/command_line/conftest.py``
     - prueba
     - pruebas de command_line
     - vigente
     - ``UPDATE``
     - ``tests/command_line/conftest.py``
     - Contenido reconciliado en la transición
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/command_line/test_cancel_command.py``
     - prueba
     - pruebas de command_line
     - vigente
     - ``RENAME``
     - ``tests/command_line/test_cancel_command.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/command_line/test_command_parser.py``
     - prueba
     - pruebas de command_line
     - vigente
     - ``RENAME``
     - ``tests/command_line/test_command_parser.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/command_line/test_console_interruption.py``
     - prueba
     - pruebas de command_line
     - vigente
     - ``RENAME``
     - ``tests/command_line/test_console_interruption.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/command_line/test_diagnose_command.py``
     - prueba
     - pruebas de command_line
     - vigente
     - ``RENAME``
     - ``tests/command_line/test_diagnose_command.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/command_line/test_enqueue_command.py``
     - prueba
     - pruebas de command_line
     - vigente
     - ``RENAME``
     - ``tests/command_line/test_enqueue_command.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/command_line/test_enqueue_locked_database.py``
     - prueba
     - pruebas de command_line
     - vigente
     - ``RENAME``
     - ``tests/command_line/test_enqueue_locked_database.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/command_line/test_job_presenter.py``
     - prueba
     - pruebas de command_line
     - vigente
     - ``RENAME``
     - ``tests/command_line/test_job_presenter.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/command_line/test_list_command.py``
     - prueba
     - pruebas de command_line
     - vigente
     - ``RENAME``
     - ``tests/command_line/test_list_command.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/command_line/test_output_encoding.py``
     - prueba
     - pruebas de command_line
     - vigente
     - ``RENAME``
     - ``tests/command_line/test_output_encoding.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/command_line/test_output_ownership.py``
     - prueba
     - pruebas de command_line
     - vigente
     - ``RENAME``
     - ``tests/command_line/test_output_ownership.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/command_line/test_purge_command.py``
     - prueba
     - pruebas de command_line
     - vigente
     - ``RENAME``
     - ``tests/command_line/test_purge_command.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/command_line/test_retry_command.py``
     - prueba
     - pruebas de command_line
     - vigente
     - ``RENAME``
     - ``tests/command_line/test_retry_command.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/command_line/test_run_busy_queue.py``
     - prueba
     - pruebas de command_line
     - vigente
     - ``RENAME``
     - ``tests/command_line/test_run_busy_queue.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/command_line/test_run_command.py``
     - prueba
     - pruebas de command_line
     - vigente
     - ``RENAME``
     - ``tests/command_line/test_run_command.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/command_line/test_run_interruption.py``
     - prueba
     - pruebas de command_line
     - vigente
     - ``RENAME``
     - ``tests/command_line/test_run_interruption.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/command_line/test_unusable_database.py``
     - prueba
     - pruebas de command_line
     - vigente
     - ``RENAME``
     - ``tests/command_line/test_unusable_database.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/command_line/test_worker_start_failure.py``
     - prueba
     - pruebas de command_line
     - vigente
     - ``RENAME``
     - ``tests/command_line/test_worker_start_failure.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/command_line/test_youtube_challenge_solving.py``
     - prueba
     - pruebas de command_line
     - vigente
     - ``UPDATE``
     - ``tests/command_line/test_youtube_challenge_solving.py``
     - Contenido reconciliado en la transición
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/configuration/test_settings_loader.py``
     - prueba
     - pruebas de configuration
     - vigente
     - ``UPDATE``
     - ``tests/configuration/test_settings_loader.py``
     - Contenido reconciliado en la transición
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/conftest.py``
     - prueba
     - pruebas
     - vigente
     - ``PRESERVE``
     - ``tests/conftest.py``
     - Sin cambios
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/dependency_rules/test_import_contracts.py``
     - prueba
     - pruebas de dependency_rules
     - vigente
     - ``RENAME``
     - ``tests/dependency_rules/test_import_contracts.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/diagnostics/test_diagnose_environment.py``
     - prueba
     - pruebas de diagnostics
     - vigente
     - ``UPDATE``
     - ``tests/diagnostics/test_diagnose_environment.py``
     - Contenido reconciliado en la transición
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/doubles/__init__.py``
     - prueba
     - pruebas de doubles
     - vigente
     - ``PRESERVE``
     - ``tests/doubles/__init__.py``
     - Sin cambios
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/doubles/abandoned_tree_owner.py``
     - prueba
     - pruebas de doubles
     - vigente
     - ``RENAME``
     - ``tests/doubles/abandoned_tree_owner.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/doubles/fake_media_source.py``
     - prueba
     - pruebas de doubles
     - vigente
     - ``RENAME``
     - ``tests/doubles/fake_media_source.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/doubles/fake_process_tree_terminator.py``
     - prueba
     - pruebas de doubles
     - vigente
     - ``RENAME``
     - ``tests/doubles/fake_process_tree_terminator.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/doubles/in_memory_job_request_inbox.py``
     - prueba
     - pruebas de doubles
     - vigente
     - ``RENAME``
     - ``tests/doubles/in_memory_job_request_inbox.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/doubles/in_memory_job_store.py``
     - prueba
     - pruebas de doubles
     - vigente
     - ``RENAME``
     - ``tests/doubles/in_memory_job_store.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/doubles/process_tree.py``
     - prueba
     - pruebas de doubles
     - vigente
     - ``RENAME``
     - ``tests/doubles/process_tree.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/doubles/scripted_worker_pool.py``
     - prueba
     - pruebas de doubles
     - vigente
     - ``RENAME``
     - ``tests/doubles/scripted_worker_pool.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/ffmpeg_discovery/test_file_system_ffmpeg_locator.py``
     - prueba
     - pruebas de ffmpeg_discovery
     - vigente
     - ``UPDATE``
     - ``tests/ffmpeg_discovery/test_file_system_ffmpeg_locator.py``
     - Contenido reconciliado en la transición
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/job_queue/test_cancel_job.py``
     - prueba
     - pruebas de job_queue
     - vigente
     - ``RENAME``
     - ``tests/job_queue/test_cancel_job.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/job_queue/test_cancellation_with_real_workers.py``
     - prueba
     - pruebas de job_queue
     - vigente
     - ``RENAME``
     - ``tests/job_queue/test_cancellation_with_real_workers.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/job_queue/test_enqueue_media.py``
     - prueba
     - pruebas de job_queue
     - vigente
     - ``RENAME``
     - ``tests/job_queue/test_enqueue_media.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/job_queue/test_job_event_applier.py``
     - prueba
     - pruebas de job_queue
     - vigente
     - ``RENAME``
     - ``tests/job_queue/test_job_event_applier.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/job_queue/test_list_jobs.py``
     - prueba
     - pruebas de job_queue
     - vigente
     - ``RENAME``
     - ``tests/job_queue/test_list_jobs.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/job_queue/test_purge_finished_jobs.py``
     - prueba
     - pruebas de job_queue
     - vigente
     - ``RENAME``
     - ``tests/job_queue/test_purge_finished_jobs.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/job_queue/test_real_interruption_recovery.py``
     - prueba
     - pruebas de job_queue
     - vigente
     - ``RENAME``
     - ``tests/job_queue/test_real_interruption_recovery.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/job_queue/test_recover_interrupted_jobs.py``
     - prueba
     - pruebas de job_queue
     - vigente
     - ``RENAME``
     - ``tests/job_queue/test_recover_interrupted_jobs.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/job_queue/test_retry_job.py``
     - prueba
     - pruebas de job_queue
     - vigente
     - ``RENAME``
     - ``tests/job_queue/test_retry_job.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/job_queue/test_run_queue.py``
     - prueba
     - pruebas de job_queue
     - vigente
     - ``RENAME``
     - ``tests/job_queue/test_run_queue.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/job_queue/test_run_queue_job_requests.py``
     - prueba
     - pruebas de job_queue
     - vigente
     - ``RENAME``
     - ``tests/job_queue/test_run_queue_job_requests.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/job_storage/test_busy_queue_waiting.py``
     - prueba
     - pruebas de job_storage
     - vigente
     - ``RENAME``
     - ``tests/job_storage/test_busy_queue_waiting.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/job_storage/test_sqlite_connection.py``
     - prueba
     - pruebas de job_storage
     - vigente
     - ``RENAME``
     - ``tests/job_storage/test_sqlite_connection.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/job_storage/test_sqlite_job_request_inbox.py``
     - prueba
     - pruebas de job_storage
     - vigente
     - ``RENAME``
     - ``tests/job_storage/test_sqlite_job_request_inbox.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/job_storage/test_sqlite_job_store.py``
     - prueba
     - pruebas de job_storage
     - vigente
     - ``RENAME``
     - ``tests/job_storage/test_sqlite_job_store.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/jobs/test_job.py``
     - prueba
     - pruebas de jobs
     - vigente
     - ``RENAME``
     - ``tests/jobs/test_job.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/jobs/test_job_events.py``
     - prueba
     - pruebas de jobs
     - vigente
     - ``RENAME``
     - ``tests/jobs/test_job_events.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/jobs/test_job_lifecycle.py``
     - prueba
     - pruebas de jobs
     - vigente
     - ``RENAME``
     - ``tests/jobs/test_job_lifecycle.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/jobs/test_media_key.py``
     - prueba
     - pruebas de jobs
     - vigente
     - ``RENAME``
     - ``tests/jobs/test_media_key.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/jobs/test_playlist_context.py``
     - prueba
     - pruebas de jobs
     - vigente
     - ``RENAME``
     - ``tests/jobs/test_playlist_context.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/jobs/test_playlist_entry.py``
     - prueba
     - pruebas de jobs
     - vigente
     - ``RENAME``
     - ``tests/jobs/test_playlist_entry.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/media_extraction/test_failure_classifier.py``
     - prueba
     - pruebas de media_extraction
     - vigente
     - ``RENAME``
     - ``tests/media_extraction/test_failure_classifier.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/media_extraction/test_output_claims.py``
     - prueba
     - pruebas de media_extraction
     - vigente
     - ``RENAME``
     - ``tests/media_extraction/test_output_claims.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/media_extraction/test_playlist_output_template.py``
     - prueba
     - pruebas de media_extraction
     - vigente
     - ``RENAME``
     - ``tests/media_extraction/test_playlist_output_template.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/media_extraction/test_progress_event_translator.py``
     - prueba
     - pruebas de media_extraction
     - vigente
     - ``RENAME``
     - ``tests/media_extraction/test_progress_event_translator.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/media_extraction/test_yt_dlp_download_retry_contract.py``
     - prueba
     - pruebas de media_extraction
     - vigente
     - ``RENAME``
     - ``tests/media_extraction/test_yt_dlp_download_retry_contract.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/media_extraction/test_yt_dlp_format_error_contract.py``
     - prueba
     - pruebas de media_extraction
     - vigente
     - ``RENAME``
     - ``tests/media_extraction/test_yt_dlp_format_error_contract.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/media_extraction/test_yt_dlp_javascript_runtime.py``
     - prueba
     - pruebas de media_extraction
     - vigente
     - ``RENAME``
     - ``tests/media_extraction/test_yt_dlp_javascript_runtime.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/media_extraction/test_yt_dlp_media_source.py``
     - prueba
     - pruebas de media_extraction
     - vigente
     - ``RENAME``
     - ``tests/media_extraction/test_yt_dlp_media_source.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/media_extraction/test_yt_dlp_parameters.py``
     - prueba
     - pruebas de media_extraction
     - vigente
     - ``UPDATE``
     - ``tests/media_extraction/test_yt_dlp_parameters.py``
     - Contenido reconciliado en la transición
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/media_extraction/test_yt_dlp_playlist_entries.py``
     - prueba
     - pruebas de media_extraction
     - vigente
     - ``RENAME``
     - ``tests/media_extraction/test_yt_dlp_playlist_entries.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/real_environment_guard.py``
     - prueba
     - pruebas
     - vigente
     - ``UPDATE``
     - ``tests/real_environment_guard.py``
     - Contenido reconciliado en la transición
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/test_check_commit_message.py``
     - prueba
     - pruebas
     - vigente
     - ``PRESERVE``
     - ``tests/test_check_commit_message.py``
     - Sin cambios
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/test_check_requirements_model.py``
     - prueba
     - pruebas
     - vigente
     - ``UPDATE``
     - ``tests/test_check_requirements_model.py``
     - Contenido reconciliado en la transición
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/test_git_hooks.py``
     - prueba
     - pruebas
     - vigente
     - ``UPDATE``
     - ``tests/test_git_hooks.py``
     - Contenido reconciliado en la transición
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/test_real_environment_guard.py``
     - prueba
     - pruebas
     - vigente
     - ``RENAME``
     - ``tests/test_real_environment_guard.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/vendor/test_vendored_ffmpeg.py``
     - prueba
     - pruebas de vendor
     - vigente
     - ``REPLACE``
     - ``tests/ffmpeg_discovery/test_managed_ffmpeg_build.py``
     - Sustituido por la build gestionada (ADR-0038)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/workers/test_process_tree_terminator.py``
     - prueba
     - pruebas de workers
     - vigente
     - ``RENAME``
     - ``tests/workers/test_process_tree_terminator.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``tests/workers/test_process_worker_pool.py``
     - prueba
     - pruebas de workers
     - vigente
     - ``RENAME``
     - ``tests/workers/test_process_worker_pool.py``
     - Solo cambia la identidad del producto (ADR-0037)
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``uv.lock``
     - configuración
     - proyecto
     - vigente
     - ``UPDATE``
     - ``uv.lock``
     - Contenido reconciliado en la transición
     - —
     - run_checks (siete verificaciones)
     - comprobado
   * - ``vendor/ffmpeg/n9.0.2-39-g7adfbe40dc-win64-lgpl-shared/LICENSE.txt``
     - licencia
     - dependencia ffmpeg
     - vigente
     - ``EXCLUDE``
     - —
     - Binario o configuración de Git LFS de ffmpeg: no se versiona (ADR-0038); se obtiene con scripts.acquire_ffmpeg y se verifica contra third_party/ffmpeg/SOURCE.md
     - ADR-0005, ADR-0020, UC-01 A1 y A2
     - SHA-256 del manifiesto y scripts.acquire_ffmpeg
     - comprobado
   * - ``vendor/ffmpeg/n9.0.2-39-g7adfbe40dc-win64-lgpl-shared/SOURCE.md``
     - documentación
     - dependencia ffmpeg
     - vigente
     - ``UPDATE``
     - ``third_party/ffmpeg/SOURCE.md``
     - Cambia de ubicación y su contenido se reconcilió
     - —
     - SHA-256 del manifiesto y scripts.acquire_ffmpeg
     - comprobado
   * - ``vendor/ffmpeg/n9.0.2-39-g7adfbe40dc-win64-lgpl-shared/bin/avcodec-63.dll``
     - binario de terceros
     - dependencia ffmpeg
     - vigente
     - ``EXCLUDE``
     - —
     - Binario o configuración de Git LFS de ffmpeg: no se versiona (ADR-0038); se obtiene con scripts.acquire_ffmpeg y se verifica contra third_party/ffmpeg/SOURCE.md
     - ADR-0005, ADR-0020, UC-01 A1 y A2
     - SHA-256 del manifiesto y scripts.acquire_ffmpeg
     - comprobado
   * - ``vendor/ffmpeg/n9.0.2-39-g7adfbe40dc-win64-lgpl-shared/bin/avdevice-63.dll``
     - binario de terceros
     - dependencia ffmpeg
     - vigente
     - ``EXCLUDE``
     - —
     - Binario o configuración de Git LFS de ffmpeg: no se versiona (ADR-0038); se obtiene con scripts.acquire_ffmpeg y se verifica contra third_party/ffmpeg/SOURCE.md
     - ADR-0005, ADR-0020, UC-01 A1 y A2
     - SHA-256 del manifiesto y scripts.acquire_ffmpeg
     - comprobado
   * - ``vendor/ffmpeg/n9.0.2-39-g7adfbe40dc-win64-lgpl-shared/bin/avfilter-12.dll``
     - binario de terceros
     - dependencia ffmpeg
     - vigente
     - ``EXCLUDE``
     - —
     - Binario o configuración de Git LFS de ffmpeg: no se versiona (ADR-0038); se obtiene con scripts.acquire_ffmpeg y se verifica contra third_party/ffmpeg/SOURCE.md
     - ADR-0005, ADR-0020, UC-01 A1 y A2
     - SHA-256 del manifiesto y scripts.acquire_ffmpeg
     - comprobado
   * - ``vendor/ffmpeg/n9.0.2-39-g7adfbe40dc-win64-lgpl-shared/bin/avformat-63.dll``
     - binario de terceros
     - dependencia ffmpeg
     - vigente
     - ``EXCLUDE``
     - —
     - Binario o configuración de Git LFS de ffmpeg: no se versiona (ADR-0038); se obtiene con scripts.acquire_ffmpeg y se verifica contra third_party/ffmpeg/SOURCE.md
     - ADR-0005, ADR-0020, UC-01 A1 y A2
     - SHA-256 del manifiesto y scripts.acquire_ffmpeg
     - comprobado
   * - ``vendor/ffmpeg/n9.0.2-39-g7adfbe40dc-win64-lgpl-shared/bin/avutil-61.dll``
     - binario de terceros
     - dependencia ffmpeg
     - vigente
     - ``EXCLUDE``
     - —
     - Binario o configuración de Git LFS de ffmpeg: no se versiona (ADR-0038); se obtiene con scripts.acquire_ffmpeg y se verifica contra third_party/ffmpeg/SOURCE.md
     - ADR-0005, ADR-0020, UC-01 A1 y A2
     - SHA-256 del manifiesto y scripts.acquire_ffmpeg
     - comprobado
   * - ``vendor/ffmpeg/n9.0.2-39-g7adfbe40dc-win64-lgpl-shared/bin/ffmpeg.exe``
     - binario de terceros
     - dependencia ffmpeg
     - vigente
     - ``EXCLUDE``
     - —
     - Binario o configuración de Git LFS de ffmpeg: no se versiona (ADR-0038); se obtiene con scripts.acquire_ffmpeg y se verifica contra third_party/ffmpeg/SOURCE.md
     - ADR-0005, ADR-0020, UC-01 A1 y A2
     - SHA-256 del manifiesto y scripts.acquire_ffmpeg
     - comprobado
   * - ``vendor/ffmpeg/n9.0.2-39-g7adfbe40dc-win64-lgpl-shared/bin/ffprobe.exe``
     - binario de terceros
     - dependencia ffmpeg
     - vigente
     - ``EXCLUDE``
     - —
     - Binario o configuración de Git LFS de ffmpeg: no se versiona (ADR-0038); se obtiene con scripts.acquire_ffmpeg y se verifica contra third_party/ffmpeg/SOURCE.md
     - ADR-0005, ADR-0020, UC-01 A1 y A2
     - SHA-256 del manifiesto y scripts.acquire_ffmpeg
     - comprobado
   * - ``vendor/ffmpeg/n9.0.2-39-g7adfbe40dc-win64-lgpl-shared/bin/swresample-7.dll``
     - binario de terceros
     - dependencia ffmpeg
     - vigente
     - ``EXCLUDE``
     - —
     - Binario o configuración de Git LFS de ffmpeg: no se versiona (ADR-0038); se obtiene con scripts.acquire_ffmpeg y se verifica contra third_party/ffmpeg/SOURCE.md
     - ADR-0005, ADR-0020, UC-01 A1 y A2
     - SHA-256 del manifiesto y scripts.acquire_ffmpeg
     - comprobado
   * - ``vendor/ffmpeg/n9.0.2-39-g7adfbe40dc-win64-lgpl-shared/bin/swscale-10.dll``
     - binario de terceros
     - dependencia ffmpeg
     - vigente
     - ``EXCLUDE``
     - —
     - Binario o configuración de Git LFS de ffmpeg: no se versiona (ADR-0038); se obtiene con scripts.acquire_ffmpeg y se verifica contra third_party/ffmpeg/SOURCE.md
     - ADR-0005, ADR-0020, UC-01 A1 y A2
     - SHA-256 del manifiesto y scripts.acquire_ffmpeg
     - comprobado
