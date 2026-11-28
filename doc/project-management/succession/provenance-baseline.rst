.. _project-management-succession-provenance-baseline:

=========================
Línea base de procedencia
=========================

:Responsabilidad: identificar con evidencia el estado heredado del predecesor y lo que pasó, se transformó o se excluyó al establecer ehangor.
:Estado: verificada el 2026-11-26 y el 2026-11-27 (instrucción ehangor 1.0.0, §7, §8 y §62).

.. _project-management-succession-provenance-baseline-1-estado-real-del-predecesor-7:

1. Estado real del predecesor (§7)
----------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Comprobación
     - Resultado
   * - Ubicación y remoto
     - Clon de trabajo con remoto ``https://github.com/NestorMonroy/queued-media-downloader.git``
   * - Rama actual
     - ``main``
   * - HEAD, ``main`` y ``origin/main``
     - Los tres en ``d40f2d1b621c53b7fa1f45beb4294aeff5154e93``, sin commits posteriores
   * - Árbol de trabajo
     - Limpio: 0 cambios y 0 archivos no versionados fuera de ``.gitignore``
   * - Ramas y etiquetas
     - ``main`` y ``origin/main``; una etiqueta preexistente (``t42-candidate-1``)
   * - Archivos versionados
     - 359
   * - Ignorados presentes
     - Cachés de herramientas, ``.venv/``, ``__pycache__/`` y ``state/`` (datos operativos: no se abrieron ni se copiaron)
   * - Configuración de Git
     - Filtros de Git LFS configurados en el clon
   * - Hooks instalados
     - ``commit-msg`` y ``pre-push`` del proyecto; ``post-checkout``, ``post-commit`` y ``post-merge`` de Git LFS
   * - Git LFS y binarios
     - 9 objetos LFS, todos reales (empiezan por ``MZ``), no punteros
   * - Dependencias
     - Entorno de uv sincronizado con ``uv.lock``
   * - Pruebas
     - ``pytest``: **623 satisfactorias, 14 deseleccionadas** (10 ``windows``, 4 ``network``), repetido el 2026-11-27 sin cachés; el árbol siguió limpio después

El predecesor no se modificó: ni commits, ni ramas, ni configuración, ni hooks. Su Git LFS se conserva.

.. _project-management-succession-provenance-baseline-2-referencia-cuantitativa-8:

2. Referencia cuantitativa (§8)
-------------------------------

Recalculada con los mecanismos existentes (``check_requirements_model.py`` y ``pytest``) sobre ``d40f2d1``:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Esperado
     - Real en el predecesor
     - Real en ehangor
     - Diferencia
   * - Identificadores UC
     - 43
     - 43
     - 43
     - —
   * - UC aceptados / candidatos / retirados
     - 38 / 3 / 2
     - 38 / 3 / 2
     - 38 / 3 / 2
     - —
   * - Flujos básicos / alternativos / de excepción
     - 41 / 310 / 86
     - 41 / 310 / 86
     - 41 / 310 / 86
     - —
   * - Total de flujos
     - 437
     - 437
     - 437
     - —
   * - BR
     - 55
     - 55
     - 55
     - —
   * - SUP
     - 76
     - 76
     - 76
     - —
   * - Decisiones
     - 28
     - 28
     - 28
     - —
   * - Riesgos
     - 42
     - 42
     - 42
     - — (R-08 y R-09 cerrados en ehangor, no retirados)
   * - Criterios de aceptación
     - 137
     - 137
     - 137
     - —
   * - Pruebas satisfactorias
     - 623
     - 623
     - Ver :doc:`equivalencia de pruebas </project-management/succession/test-equivalence>`
     - Pruebas nuevas; ninguna perdida
   * - Pruebas deseleccionadas
     - 14
     - 14
     - 15
     - +1 prueba ``network`` (URL de la build)
   * - Gates
     - 6
     - 6
     - 7
     - \+ ``docs`` (construcción de la documentación)

.. _project-management-succession-provenance-baseline-3-que-se-incorporo-y-que-se-excluyo-61:

3. Qué se incorporó y qué se excluyó (§61)
------------------------------------------

La transferencia se hizo con ``git archive d40f2d1`` (sin ``.git``, sin cachés, sin ``.venv/``, sin ``state/``, sin archivos ignorados) y la disposición de cada archivo está en la :doc:`matriz </project-management/succession/predecessor-inventory>`.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Excluido
     - Motivo
   * - ``.git/`` e historial (y la etiqueta ``t42-candidate-1``)
     - ehangor tiene historia independiente (§4); la procedencia queda en este documento y en el primer commit
   * - ``vendor/ffmpeg/*/bin/`` (9 binarios) y ``vendor/ffmpeg/*/LICENSE.txt``
     - No se versionan (ADR-0038); se obtienen de la URL fechada y se verifican por SHA-256. El texto de la licencia viene con la build obtenida
   * - ``.gitattributes``
     - Solo configuraba Git LFS para esos binarios
   * - ``tests/vendor/test_vendored_ffmpeg.py``
     - Sustituido por ``tests/ffmpeg_discovery/test_managed_ffmpeg_build.py``
   * - ``state/``, ``.venv/``, cachés, ``__pycache__/``
     - Datos operativos y artefactos generados; nunca se versionaron

Examinado y no presente en el árbol versionado: bases SQLite operativas, descargas, parciales, logs, cookies, tokens y credenciales. La única base SQLite versionada en ehangor es la fixture sintética ``tests/job_storage/fixtures/predecessor-queue-d40f2d1.sqlite3``, generada con el código del predecesor y URL locales.

.. _project-management-succession-provenance-baseline-4-licencias-y-atribuciones-62:

4. Licencias y atribuciones (§62)
---------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Licencia
     - Tratamiento
   * - Código y documentación del predecesor
     - The Unlicense
     - Se conserva en ehangor (``LICENSE``)
   * - Build de ffmpeg
     - LGPL v3 o posterior
     - Fuera del repositorio; el manifiesto registra el código fuente; ``LICENSE`` lo declara
   * - Material de referencia de clean code
     - Distribuido con el proyecto (ADR-0025)
     - Se conserva, sin modificar
   * - Referencias analizadas (incluida ``kaupamex-docs``)
     - Las suyas
     - Solo se citan por repositorio, commit y ruta; no se copia su contenido

5. Cambios realizados y diferencias funcionales
-----------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Cambio
     - Diferencia funcional
     - Decisión
   * - Identidad ``ehangor`` (paquete, distribución, comando, variables, carpeta de descargas, log, logger, hooks)
     - Nombres distintos; mismo comportamiento
     - ADR-0037
   * - ffmpeg gestionado fuera del repositorio
     - En Windows, la build se obtiene con un comando y se verifica igual; la fuente se llama ``MANAGED``
     - ADR-0038
   * - Sin Git LFS
     - Ninguna para el producto
     - ADR-0038
   * - Documentación en ``docs/source/`` con Sphinx
     - Ninguna para el producto
     - :doc:`Arquitectura documental </index>`
   * - Catálogo de FR y matriz de trazabilidad generados
     - Ninguna para el producto; el verificador comprueba más
     - :doc:`Trazabilidad </requirements/traceability>`

6. Evidencia de equivalencia
----------------------------

- Pruebas: :doc:`equivalencia de pruebas </project-management/succession/test-equivalence>`.
- Persistencia: una cola escrita por el predecesor se abre en ehangor con su versión de esquema, sus jobs, estados y resultados (``tests/job_storage/test_predecessor_queue_database.py``).
- ffmpeg: :ref:`registro de dependencias, §2 <engineering-dependency-register-2-equivalencia-de-ffmpeg-72>`.
- Modelo de requisitos: cifras del §2, sin diferencias.

7. Datos existentes del predecesor (§65)
----------------------------------------

Tratados en :ref:`ADR-0037 <architecture-decisions-adr-0037-product-identity-ehangor-datos-existentes-del-predecesor-65>`: no hay migración automática ni apropiación de archivos; el esquema es el mismo y una cola existente se puede seguir usando configurando sus rutas.
