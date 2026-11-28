.. _project-management-repository-branches:

=================================
Registro de ramas del repositorio
=================================

:Responsabilidad: inventario vigente de las ramas de ``ehangor`` con su responsabilidad y su disposición, y registro histórico de las ramas temporales cerradas con la evidencia de que su historia se preservó.
:Estado: autoridad persistente desde la instrucción ehangor 1.2.0 (§10 a §16), 2026-11-27. Se actualiza al crear, integrar o cerrar una rama; no se crea un registro por instrucción. La política que lo rige está en la normativa de ramas.
:Fuente de los datos: ``git fetch --prune``, ``git ls-remote --heads origin``, ``git merge-base --is-ancestor``, ``git rev-list --left-right --count`` y la API REST de GitHub (0 solicitudes de integración, abiertas o cerradas) el 2026-11-27.

.. _project-management-repository-branches-1-estado-inicial-de-la-120:

1. Estado inicial de la 1.2.0
-----------------------------

``main`` = ``origin/main`` = ``2409ffe8a0f4de7f1573e956af9805a41568b820`` (la referencia histórica de la 1.1.1). Árbol limpio, índice vacío, sin archivos sin seguimiento, sin *stash*, un solo *worktree*, hooks instalados. No existía ``develop``.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Rama
     - HEAD (local = remoto)
     - Último commit
     - ``main...rama`` (detrás / delante)
     - ¿Antecesora de ``main``?
   * - ``main``
     - ``2409ffe``
     - 2026-11-27 22:06 UTC
     - 0 / 0
     - —
   * - ``close-qualification-gaps``
     - ``2409ffe8a0f4de7f1573e956af9805a41568b820``
     - 2026-11-27 22:06 UTC
     - 0 / 0
     - Sí
   * - ``instruction-1-1-0``
     - ``5e1af48105de00aa3b2b585385cfc37ce2e02691``
     - 2026-11-27 20:38 UTC
     - 15 / 0
     - Sí
   * - ``analyze-libvlcsharp-android``
     - ``bb96157a57ec757edf835e857438bc9e47180edd``
     - 2026-11-27 19:51 UTC
     - 20 / 0
     - Sí (también de ``instruction-1-1-0``)

.. _project-management-repository-branches-2-ramas-vigentes:

2. Ramas vigentes
-----------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Rama
     - Responsabilidad
     - Ciclo de vida
     - Procedencia
   * - ``main``
     - Línea base estable y cualificada
     - Permanente
     - Desde el primer commit
   * - ``develop``
     - Integración del trabajo en evolución
     - Permanente
     - Creada el 2026-11-27 desde ``main`` = ``2409ffe``; publicada con seguimiento ``origin/develop``; HEAD local y remoto iguales al crearla

Las ramas temporales activas se listan aquí mientras existen y pasan al §3 al cerrarse. Al cerrar la 1.2.0 no queda ninguna activa.

**Integración de la 1.2.0 en** ``develop``: *fast-forward* de ``2409ffe`` a ``dd9523de2b17a9928463b0450d578772ded92f2a`` (ancestro común = HEAD previo de ``develop``; sin commits exclusivos en ``develop``), publicada; un segundo *fast-forward* añadió los registros de cierre. ``main`` sigue en ``2409ffe``: la promoción no se hizo (§16 de la 1.2.0) y requiere los criterios del :ref:`estándar de ramas, §4 <standards-git-branches-commits-and-hooks-4-promocion-de-develop-a-main>`.

.. _project-management-repository-branches-3-ramas-temporales-cerradas:

3. Ramas temporales cerradas
----------------------------

Ninguna tenía commits exclusivos. Las tres primeras de la tabla (``analyze-libvlcsharp-android``, ``instruction-1-1-0``, ``close-qualification-gaps``) son antecesoras de ``main`` (y por tanto de ``develop``); las ramas de frente de la 1.2.0 y la rama de trabajo de la 1.2.0 son antecesoras de ``develop``, no de ``main``. Ninguna tenía sin trabajo local sin publicar, sin *worktree* propio ni solicitud de integración. Se cerraron las referencias **locales** con ``git branch -d`` (que rechaza borrar una rama no integrada), sin ``-D`` ni ``--force``.

**Bloqueo registrado:** el borrado de las referencias **remotas** (``git push origin --delete <rama>``) fue rechazado por la política de red del entorno de ejecución (HTTP 403 en ``send-pack``), y no se buscó otra vía. Las tres ramas remotas siguen publicadas en ``origin`` con los SHA de esta tabla; su contenido ya está en ``main``, así que no hay trabajo en riesgo. **Acción pendiente:** que el Responsable las borre desde GitHub o desde un entorno con permiso.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Rama
     - SHA final
     - Propósito cumplido
     - Integrada en
     - Ascendencia comprobada
     - Cierre local (remoto pendiente)
   * - ``analyze-libvlcsharp-android``
     - ``bb96157a57ec757edf835e857438bc9e47180edd``
     - Investigaciones de LibVLCSharp y vlc-android frente a Android 17
     - ``main`` (vía ``instruction-1-1-0``)
     - ``git merge-base --is-ancestor bb96157 main`` = 0
     - 2026-11-27, instrucción 1.2.0
   * - ``instruction-1-1-0``
     - ``5e1af48105de00aa3b2b585385cfc37ce2e02691``
     - Ejecución de la instrucción 1.1.0
     - ``main``
     - ``git merge-base --is-ancestor 5e1af48 main`` = 0
     - Ídem
   * - ``close-qualification-gaps``
     - ``2409ffe8a0f4de7f1573e956af9805a41568b820``
     - Ejecución de la instrucción 1.1.1
     - ``main`` y ``develop``
     - Mismo commit que ``main``
     - Ídem
   * - ``ws/standards``
     - ``42e7e73f05e05e7f018f69316ad86c22f888f4ee`` (local, nunca publicada)
     - Frente de normativa de la 1.2.0
     - Rama de trabajo de la 1.2.0, merge ``01fd9c9``
     - ``git rev-parse 01fd9c9^2`` = tip
     - 2026-11-27; *worktree* retirado
   * - ``ws/references``
     - ``9e8f82d3e061961c063f6296326e9b0076c1c9b3`` (ídem)
     - Frente de referencias de la 1.2.0
     - Merge ``2dc31b7``
     - ``git rev-parse 2dc31b7^2`` = tip
     - Ídem
   * - ``ws/obligations``
     - ``47e9ac59305de53103adcfbed0e79fb28f362da9`` (ídem)
     - Frente de obligaciones históricas de la 1.2.0
     - Merge ``7dcd249``
     - ``git rev-parse 7dcd249^2`` = tip
     - Ídem
   * - ``ws/work-products``
     - ``cd09422ca3fe07f6e4f4a208319a8b8c034909a5`` (ídem)
     - Frente de productos de trabajo de la 1.2.0
     - Merge ``d3faf1f``
     - ``git rev-parse d3faf1f^2`` = tip
     - Ídem
   * - ``ws/engineering-tools``
     - ``3deaf9855ef4fa20387c9bb537dd8f05e223a4fa`` (ídem)
     - Frente de herramientas de la 1.2.0
     - Merge ``2a8922c``
     - ``git rev-parse 2a8922c^2`` = tip
     - Ídem
   * - Ronda de obligaciones de la 1.2.0 (nombre de rama no verificable: no queda en el historial)
     - ``bfb907bab270dc4de01babf670bd397f2da41e67``
     - Veredictos de las obligaciones de la 1.2.0
     - Merge ``df5ca96``
     - ``git rev-parse df5ca96^2`` = tip
     - Ídem
   * - ``analysis/engineering-and-documentation-governance``
     - ``2a7e9640e42ea61600bd49c5e019110d873e2217``
     - Ejecución de la instrucción 1.2.0
     - ``develop``
     - Mismo commit que ``develop``
     - 2026-11-27 en local; remoto pendiente (H-37)

Los SHA finales siguen alcanzables: los tres primeros desde ``main``; los de la 1.2.0 desde ``develop`` (``git merge-base --is-ancestor <sha> develop`` = 0; frente a ``main`` = 1). La historia no cambió. No se crearon etiquetas.

4. Estado al empezar la 1.2.1 y referencias remotas pendientes
--------------------------------------------------------------

Comprobado el 2026-11-27 (``git fetch --prune``, ``git ls-remote --heads origin``, API REST: 0 solicitudes de integración): ``main`` = ``origin/main`` = ``2409ffe``; ``develop`` = ``origin/develop`` = ``2a7e9640e42ea61600bd49c5e019110d873e2217``; árbol limpio, sin *stash*, un solo *worktree*, hooks activos (``core.hooksPath = .githooks``).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Referencia remota
     - SHA
     - Ascendencia
     - Commits exclusivos
     - Disposición
   * - ``analysis/engineering-and-documentation-governance``
     - ``2a7e964``
     - Igual a ``develop``
     - 0
     - Integrada; borrado remoto bloqueado
   * - ``close-qualification-gaps``
     - ``2409ffe``
     - Igual a ``main``
     - 0
     - Ídem
   * - ``instruction-1-1-0``
     - ``5e1af48``
     - Antecesora de ``main``
     - 0
     - Ídem
   * - ``analyze-libvlcsharp-android``
     - ``bb96157``
     - Antecesora de ``main``
     - 0
     - Ídem

**Bloqueo (H-37), comprobado de nuevo en la 1.2.1:** un único intento de ``git push origin --delete instruction-1-1-0`` volvió a responder HTTP 403; las condiciones del entorno no han cambiado. No se repite ni se busca otra vía (§105 de la 1.2.1). Ninguna de las cuatro contiene trabajo exclusivo; su borrado corresponde al Responsable o a un entorno con permiso.

**Rama de trabajo de la 1.2.1:** ``analysis/qualification-closure``, desde ``develop`` = ``2a7e964``. Ramas locales de agentes, desde ``267451a``: ``ws/audit``, ``ws/analysis``, ``ws/standards``, ``ws/engineering``, ``ws/obligations``, ``ws/records``, cada una en su *worktree* (:doc:`coordinación de agentes </project-management/agent-coordination>`).

5. Ramas de agentes de la 1.2.1 (cerradas)
------------------------------------------

Locales, nunca publicadas. Cada una se integró en ``analysis/qualification-closure`` antes de cerrarse con ``git branch -d`` (que rechaza una rama no integrada) y retirar su *worktree*; el SHA final es antecesor de la rama de trabajo (``git merge-base --is-ancestor <sha> analysis/qualification-closure`` = 0, comprobado el 2026-11-28). El orden correcto, registrar el SHA y después cerrar (:doc:`coordinación de agentes </project-management/agent-coordination>`, §9), no se siguió: los SHA se tomaron de la salida de ``git branch -d`` y se registran aquí después del cierre.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Rama
     - SHA final
     - Integración
   * - ``ws/audit``
     - ``267451ab7bcc60ceb3efe30c2757814a181d212e``
     - Sin commits (solo lectura); resultado asentado en el :doc:`registro de ejecuciones </project-management/execution-register>`, §7
   * - ``ws/records``
     - ``378fb758f904c1d1b4a9616f55c23392ced6c625``
     - Merge ``d01e18b``
   * - ``ws/analysis``
     - ``a35b429dcd52a298f43665acd8a0a48553674acf``
     - Merge ``796b5e1``
   * - ``ws/standards``
     - ``b8933ef2efad9a7a394dc69f2509c5b940441985``
     - Merge ``15dfb0d``
   * - ``ws/obligations``
     - ``0d62c5f1b39f66b3195d40d7a5dfadae1ae20825``
     - Merge ``85ab99e`` (conflicto en la matriz, nombrado)
   * - ``ws/engineering``
     - ``f9c385bae61147436ab6a3773bea56d73d9fdad0``
     - Avance rápido (la rama ya había integrado la de trabajo en ``5770640``)
   * - ``ws/obligations-2``
     - ``2d0815c13e69a3133f66bcfda2d3629205bf9b75``
     - Avance rápido
   * - ``ws/analysis-qa``
     - ``d598470ac28042f8e459c726798d43cd51eaf6b7``
     - Merge ``4b0f50f`` (ciclo de corrección tras el QA final; sin conflictos)
   * - ``ws/standards-qa``
     - ``b4293be9bdb89a16e284dd06f7abd571b2b2939e``
     - Merge ``8f69bd1`` (ídem)

6. Estado al empezar la 1.3.0
-----------------------------

Comprobado el 2026-11-28 (``git fetch --prune``; API REST: 0 solicitudes de integración): ``main`` = ``origin/main`` = ``2409ffe``; ``develop`` = ``origin/develop`` = ``b2574759a6b0edfab709fa54bb431c6526f3244a``. Las cuatro referencias remotas del §4 siguen con el mismo SHA, antecesoras de ``develop`` y con 0 commits exclusivos. Un intento de ``git push origin --delete instruction-1-1-0`` respondió de nuevo ``HTTP 403`` (H-37; 1.3.0, §112): no se repite ni se busca otra vía. Rama de trabajo de la 1.3.0: ``docs/documentation-reorganization``, desde ``b257475``; ramas locales de agentes en el :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.3.0.

.. _project-management-repository-branches-7-estado-al-empezar-la-1-4-0:

7. Estado al empezar la 1.4.0
-----------------------------

Comprobado el 2026-11-28 (``git fetch``, ``git ls-remote --heads``): ``main`` = ``origin/main`` = ``2409ffe``; ``develop`` = ``origin/develop`` = ``7f88cfdcdd215ee52584a939ca06ea932e07f90c`` (publicación de la 1.3.0). Las cuatro referencias remotas del §4 siguen existiendo, antecesoras de ``origin/develop`` y con 0 commits exclusivos. Un único intento de ``git push origin --delete instruction-1-1-0`` (1.4.0, §183) terminó con la conexión cortada por el canal de salida («unexpected disconnect while reading sideband packet») y la referencia sigue existiendo; en la 1.2.1 y la 1.3.0 la misma operación respondió ``HTTP 403``. No se repite ni se busca otra vía: la disposición sigue siendo «integradas, pendientes de borrar por quien tenga permiso». Rama de trabajo de la 1.4.0: ``analysis/product-vision-and-domain``, desde ``7f88cfd``; ramas locales de agentes en el :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.0.
