.. _standards-git-branches-commits-and-hooks:

======================
Ramas, commits y hooks
======================

:Responsabilidad: estándar de gestión de configuración en Git de ehangor: tipos de rama y su ciclo de vida (creación, nomenclatura, publicación, integración, resolución de conflictos, cierre), promoción de ``develop`` a ``main``, preservación de la historia, identidad de autor y *committer*, mensajes de commit, hooks, gates, líneas base, *releases*, etiquetas y recuperación.
:Estado: estándar **revisado** (vocabulario de la :ref:`normativa, §7 <standards-index-7-estados-de-normativa-121-51>`); no aprobado. Revisión individual de la instrucción 1.2.1 (§50 a §56), 2026-11-28: integración de ramas auxiliares (§2 y §3), activación de hooks por ``core.hooksPath`` (§10), criterios de promoción contados como condiciones (§14), condiciones G18 a G21 y fundamentos (§13). Reconciliado con la 1.3.0 (§7, §110, §113 y §114), 2026-11-28: G3, G9, G10, G16, G17, G20 y P7 tienen como fuente disposiciones autorizadas y obligan por ellas (:ref:`DN-02 <standards-index-dn-02-aprobacion-de-ramas-commits-y-hooks-y-sustitucion-parcial-de-adr-0020>`); la protección remota efectiva está en DN-09. Establecido en la instrucción ehangor 1.2.0 (§11, §14, §16 y §17). Rige desde su aprobación por el Responsable. Sustituye, para las ramas, la estrategia *trunk-based* de :doc:`ADR-0020 </architecture/decisions/adr-0020-repository-branching-and-lfs>` (que conserva su decisión de alojamiento) y concreta las prácticas de Git del :ref:`caso de desarrollo <engineering-development-case-procedimiento-de-commit-y-publicacion-stop-on-error>`.
:Fuentes: dirección de ramas de la instrucción 1.2.0 (§11), adaptada y no adoptada de Gitflow; prácticas de ``kaupamex-docs``, Thyrox y Sphinx examinadas en el §15, con su procedencia. **Las reglas de este estándar son decisiones de ehangor**; ninguna procede de BABOK, PMBOK 8, UML ni GRAPPLE.
:Registro vivo: el inventario de ramas, su disposición y la evidencia de cierre están en el :doc:`registro de ramas del repositorio </project-management/repository-branches>`; este estándar fija las reglas y no repite ese inventario.

1. Necesidad
------------

Hasta la instrucción 1.1.1 el repositorio solo tenía ``main`` y ramas temporales nombradas por la instrucción (``instruction-1-1-0``) o por la tarea; la estrategia escrita era *trunk-based* con integración por *pull request* (ADR-0020), aunque el registro de ramas consultó la API de GitHub y no encontró ninguna solicitud de integración. La instrucción 1.2.0 introduce ``develop`` y ramas temporales por responsabilidad, y exige que la promoción a ``main`` responda a criterios explícitos (§16). Sin un estándar, cada instrucción decidiría de nuevo cómo se nombra, integra y cierra una rama y cuándo ``main`` cambia.

.. _standards-git-branches-commits-and-hooks-2-tipos-de-rama:

2. Tipos de rama
----------------

Adaptación propia: se toman de Gitflow los nombres ``develop``, ``release/*`` y ``hotfix/*``, pero **las ramas permanentes no representan versiones comerciales** (§11) y ``main`` no es «producción»: es la línea base estable y cualificada.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Rama
     - Responsabilidad
     - Ciclo de vida
     - Se crea desde
     - Se integra en
   * - ``main``
     - Líneas base estables y cualificadas
     - Permanente
     - —
     - —
   * - ``develop``
     - Integración del trabajo en evolución
     - Permanente
     - ``main``
     - ``main``, solo por promoción (§4)
   * - ``analysis/<responsabilidad>``
     - Actividades de análisis
     - Temporal
     - ``develop``
     - ``develop``
   * - ``research/<tema>``
     - Investigaciones específicas
     - Temporal
     - ``develop``
     - ``develop``
   * - ``docs/<tema>``
     - Cambios solo documentales
     - Temporal
     - ``develop``
     - ``develop``
   * - ``feature/<capacidad>``
     - Desarrollo de capacidades **autorizadas**
     - Temporal
     - ``develop``
     - ``develop``
   * - ``fix/<defecto>``
     - Correcciones
     - Temporal
     - ``develop``
     - ``develop``
   * - ``release/<versión>``
     - Preparación de una versión publicada del producto
     - Cuando corresponda: no hay ninguna publicación
     - ``develop``
     - ``main`` y ``develop``
   * - ``hotfix/<versión>-<defecto>``
     - Corrección urgente de una versión publicada
     - Cuando corresponda: no hay ninguna versión publicada
     - ``main``
     - ``main`` y ``develop``

**Ramas auxiliares locales.** Un trabajo en paralelo sobre una rama temporal puede usar ramas locales derivadas de ella, que no se publican, se integran en esa rama temporal y se eliminan al integrarse. No pueden llamarse ``<tipo>/<responsabilidad>/<parte>``: Git no admite una referencia ``analysis/x/y`` si existe ``analysis/x`` (comprobado con Git 2.43.0: ``cannot lock ref 'refs/heads/analysis/x/y': 'refs/heads/analysis/x' exists``). En la instrucción 1.2.0 se llamaron ``ws/<frente>``, y la :ref:`coordinación de agentes <project-management-agent-coordination-6-aislamiento>` las fija como ``ws/<responsabilidad>``, una por agente. **Se integran en su rama temporal con la misma regla que una rama temporal en** ``develop`` (§3): avance rápido si la rama temporal es antecesora de la auxiliar; si no, ``--no-ff`` con mensaje propio (G18). Se cierran con las condiciones del §6 (G8) y su cierre se registra en el registro de ramas. Práctica observada en la 1.2.0: los cinco frentes y la ronda de obligaciones se integraron con ``--no-ff`` porque ninguna integración admitía avance rápido (en las seis, el primer padre no es antecesor del segundo, ``git merge-base --is-ancestor``), y la rama temporal llegó a ``develop`` por avance rápido (``develop`` = ``2a7e964``).

.. _standards-git-branches-commits-and-hooks-3-ciclo-de-vida-de-una-rama-temporal:

3. Ciclo de vida de una rama temporal
-------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Etapa
     - Regla
   * - Creación
     - Desde el HEAD publicado de su base: ``git fetch origin`` y ``git switch -c <tipo>/<nombre> origin/develop``. La base no tiene cambios pendientes
   * - Nomenclatura
     - ``<tipo>/<nombre>``: tipo de la tabla del §2; nombre en inglés, *kebab-case*, que describe la responsabilidad. **No** el número de una instrucción, una fecha ni una tarea como nombre único (``instruction-1-2-0`` no; ``analysis/engineering-and-documentation-governance`` sí; instrucción 1.2.0, §15). La versión de la instrucción se conserva en la procedencia documental
   * - Identidad
     - Una rama tiene una responsabilidad. Si el trabajo cambia de responsabilidad, se cierra y se abre otra; no se renombra una rama publicada
   * - Publicación
     - ``git push -u origin <rama>`` **con la rama a publicar en HEAD**: el hook ``pre-push`` rechaza publicar un commit distinto del HEAD verificado. Se publica cuando el trabajo debe sobrevivir al entorno, no solo al final
   * - Integración en ``develop``
     - Antes: las siete verificaciones con código 0 sobre el HEAD de la rama, el diff completo revisado contra el alcance autorizado y las identidades comprobadas (§8). Después: ``git switch develop``, ``git merge --ff-only <rama>`` si ``develop`` es antecesora de la rama; si no (otro trabajo se integró antes), ``git merge --no-ff <rama>`` con un mensaje propio al estilo del §9. **Nunca** se reescribe la historia publicada para integrar (``rebase``, *squash*)
   * - Registro
     - La integración y el cierre se registran en el :doc:`registro de ramas </project-management/repository-branches>`

**Los commits de merge pasan por el hook** ``commit-msg``. Comprobado con Git 2.43.0: ``git merge --no-ff`` ejecuta el hook ``commit-msg`` y, si este rechaza el mensaje, no crea el commit («Not committing merge»). El validador exige asunto y cuerpo, así que el mensaje por omisión de Git («Merge branch …», sin cuerpo) se rechaza: el *merge* se hace con ``-m "<asunto>" -m "<cuerpo>"``.

.. _standards-git-branches-commits-and-hooks-4-promocion-de-develop-a-main:

4. Promoción de ``develop`` a ``main``
--------------------------------------

``main`` no cambia por integrar una instrucción (§16). La promoción es una decisión del Responsable sobre un HEAD concreto de ``develop``, y **no es una publicación comercial**. Se promueve cuando se cumplen todos estos criterios:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Criterio
     - Cómo se comprueba
     - Clase
   * - P1. ``main`` es antecesora de ``develop``: la promoción es un avance rápido
     - ``git merge-base --is-ancestor origin/main origin/develop`` termina con 0
     - Automática
   * - P2. Las siete verificaciones pasan sobre el HEAD exacto de ``develop``, con el árbol limpio
     - ``uv run python tools/verification/run_checks.py --record <registro>``: ``exit_code`` 0 y ``worktree_clean`` verdadero
     - Automática
   * - P3. Las siete verificaciones pasan desde un clon limpio de ``origin/develop`` con un entorno virtual nuevo y sin los repositorios de referencia
     - Registro de clon limpio versionado (:ref:`política de evidencia <quality-verification-model-9-politica-de-evidencia>`)
     - Evidencia experimental
   * - P4. Ningún trabajo de ``develop`` queda fuera de su rama de origen ni sin registrar
     - Toda rama temporal integrada aparece en el registro de ramas con su SHA final
     - Revisión semántica
   * - P5. Lo que se promueve está dentro del alcance autorizado: sin capacidades funcionales no autorizadas ni cambios de estados de aprobación sin su autoridad
     - Revisión del diff ``origin/main..origin/develop`` contra las instrucciones y el registro de decisiones
     - Revisión semántica
   * - P6. Las obligaciones de las instrucciones integradas tienen su estado en la matriz de cumplimiento, sin estados pendientes sin justificar
     - El verificador del modelo de requisitos comprueba la estructura de la matriz; la justificación se revisa
     - Automática y revisión semántica
   * - P7. El Responsable aprueba la promoción de ese HEAD
     - Decisión registrada en el :ref:`registro de decisiones <project-management-governance-8-registro-de-decisiones>` con el SHA
     - Aprobación
   * - P8. La promoción se registra
     - El registro de ramas anota SHA anterior y nuevo de ``main`` y la decisión
     - Revisión semántica

**Procedimiento:** ``git switch main``, ``git merge --ff-only origin/develop``, siete verificaciones (las ejecuta además el ``pre-push``), ``git push origin main``, y comprobación de que ``git rev-parse main origin/main`` dan el mismo SHA. Integrar en ``main`` es una decisión reservada al Responsable cuando la instrucción no la delega (:ref:`gobierno, §2 <project-management-governance-2-roles-y-autoridades>`).

5. Resolución de conflictos
---------------------------

1. Un conflicto se resuelve en el commit de integración, entendiendo las dos partes: no se descarta una con ``-X ours`` o ``-X theirs`` ni se elige un lado entero sin analizarlo.
2. Las **secciones generadas** no se resuelven a mano: se regenera su fuente con la orden que las genera (``uv run python tools/requirements/check_requirements_model.py --write``) y se comprueba.
3. Un conflicto entre dos autoridades sobre el mismo contenido se registra como hallazgo; no se resuelve copiando el texto en los dos sitios.
4. El cuerpo del commit de integración nombra los archivos en conflicto y cómo se resolvieron (G19). Los archivos en conflicto de un *merge* ya creado se pueden recalcular con ``git merge-tree --write-tree --name-only <padre1> <padre2>``.
5. Después de resolver, las siete verificaciones se ejecutan de nuevo antes de publicar.

6. Cierre de ramas temporales
-----------------------------

Una rama temporal se cierra cuando se demuestran las seis condiciones de la instrucción 1.2.0, §14:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Condición
     - Comprobación
   * - Cumplió su propósito
     - Revisión contra su responsabilidad
   * - No tiene commits exclusivos pendientes
     - ``git merge-base --is-ancestor <rama> develop`` (o ``main``) termina con 0
   * - No tiene trabajo local sin preservar
     - ``git status --porcelain`` vacío en su *worktree*; sin *stash* propio
   * - No mantiene una ejecución activa
     - Ningún *worktree* la tiene en uso (``git worktree list``) ni hay trabajo en curso declarado
   * - No se conserva por una responsabilidad vigente
     - Revisión
   * - Sus commits son alcanzables desde una rama permanente
     - La misma comprobación de ascendencia, con ``develop`` o ``main``

**Evidencia que se preserva antes de borrar**, en el :doc:`registro de ramas </project-management/repository-branches>`: nombre de la rama, SHA final, rama de integración, resultado de la ascendencia, fecha y disposición.

**Borrado:** ``git branch -d <rama>`` (nunca ``-D``: ``-d`` rehúsa si la rama no está integrada) y ``git push origin --delete <rama>``. **Condición externa registrada:** en el entorno de ejecución de la instrucción 1.2.0, el borrado de ramas remotas con ``git push --delete`` fue rechazado por la política de red del entorno (HTTP 403). Las ramas locales temporales ya cerradas están registradas en el registro de ramas; las referencias remotas ``analyze-libvlcsharp-android``, ``close-qualification-gaps`` e ``instruction-1-1-0`` seguían publicadas el 2026-11-27 (``git ls-remote --heads origin``). Mientras persista la condición, una rama cerrada en local con la referencia remota viva se registra así; su borrado remoto queda pendiente de un entorno con permiso y no exige ``--force``. Nunca se borra una rama con trabajo exclusivo, y no se usan borrados forzados para ocultar trabajo pendiente.

.. _standards-git-branches-commits-and-hooks-7-preservacion-de-la-historia:

7. Preservación de la historia
------------------------------

- Prohibidos: ``git push --force`` y sus variantes, ``--no-verify``, reescribir commits publicados (``rebase``, ``commit --amend``, ``filter-branch`` sobre historia publicada) y la integración por *squash*.
- Un commit publicado incorrecto se corrige con un commit nuevo o con ``git revert``; el incumplimiento se documenta donde corresponda, como se hizo con ``46b897e`` (:ref:`caso de desarrollo <engineering-development-case-procedimiento-de-commit-y-publicacion-stop-on-error>`).
- Commits pequeños por responsabilidad; un traslado con ``git mv`` va en su propio commit, sin cambios de contenido (:ref:`gestión de configuración, CM9 <standards-configuration-management-10-condiciones-y-verificacion-120-59>`).

8. Identidad de autor y *committer*
-----------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Valor vigente
   * - Autor
     - ``Nestor Monroy <46802445+NestorMonroy@users.noreply.github.com>``
   * - *Committer*
     - ``jcg-admin <169318663+jcg-admin@users.noreply.github.com>``

Los 30 commits de ``main`` tienen ese par (``git log --format='%an|%cn' main | sort | uniq -c``, 2026-11-27); el 2026-11-28, también los 90 commits alcanzables desde todas las referencias (``git log --all``). Se fijan con ``GIT_AUTHOR_NAME``, ``GIT_AUTHOR_EMAIL``, ``GIT_COMMITTER_NAME`` y ``GIT_COMMITTER_EMAIL``, o con la configuración del clon; las variables de entorno prevalecen sobre la configuración. **No se usa** ``--reset-author`` para sustituir la autoría. Los mensajes **no llevan remolques** (``Co-Authored-By``, identificadores de sesión ni otros), y ni los commits ni los documentos nombran a herramientas o asistentes como autores.

9. Mensajes de commit
---------------------

Estilo de Tim Pope, en inglés: asunto en imperativo de 50 caracteres como máximo, con mayúscula inicial y sin punto final; una línea en blanco; cuerpo con líneas de 72 caracteres como máximo, que explica qué y por qué. Vale también para los commits de *merge* (§3). Nunca Conventional Commits. ``tools/repository/check_commit_message.py`` valida la longitud del asunto, la mayúscula, el punto final, la línea en blanco con cuerpo, la longitud de las líneas del cuerpo y, desde ``c34f1f5``, la ausencia de remolques (G11); devuelve 2 si no puede leer el mensaje. **No** valida el modo imperativo, que se revisa (§14).

10. Hooks y gates
-----------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Hook
     - Qué hace
     - Mecanismo
   * - ``commit-msg``
     - Aplica el validador al mensaje tal como Git lo guardará; si falla, Git no crea el commit
     - ``.githooks/commit-msg`` → ``python -m tools.repository.git_hooks commit-msg``
   * - ``pre-push``
     - Rechaza si algún commit nuevo tiene un mensaje inválido, si lo publicado no es el HEAD, si el árbol tiene cambios o si fallan las siete verificaciones
     - ``.githooks/pre-push`` → ``python -m tools.repository.git_hooks pre-push`` → ``tools/verification/run_checks.py``

Las siete verificaciones (los *gates*), en orden y con stop-on-error, según ``tools/verification/run_checks.py`` en ``982765d``: ``format`` (``ruff format --check``), ``lint`` (``ruff check``), ``types`` (``mypy``), ``architecture`` (``lint-imports``), ``requirements`` (``check_requirements_model.py`` y ``check_compliance.py``), ``docs`` (``check_links.py``, ``document_disposition.py`` en modo verificación, ``check_report_identity.py`` y la construcción con ``-W``) y ``tests`` (``pytest``). Los dos hooks rehúsan con 2 si no encuentran ``uv``.

**Activación:** una vez por clon, ``uv run python -m tools.repository.git_hooks install``, que configura ``core.hooksPath = .githooks`` en la configuración local del repositorio (desde ``01e48fc``; antes se copiaban a ``.git/hooks``); ``uv run python -m tools.repository.git_hooks check`` termina con 1 si ``core.hooksPath`` no apunta a ``.githooks``. No sustituye otro ``core.hooksPath`` existente. Los *worktrees* de un clon comparten la configuración local, así que heredan la activación (comprobado en el *worktree* de esta revisión: ``git config core.hooksPath`` = ``.githooks``; ``check`` = 0). Los hooks están en el repositorio y no dependen de ningún otro.

11. Líneas base, *releases* y etiquetas
---------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Regla
   * - Línea base en Git
     - Un commit de ``main`` promovido con los criterios del §4. La línea base del proyecto es ese commit **más** la aprobación registrada de sus elementos (:ref:`gestión de configuración, §6 <standards-configuration-management-6-criterios-de-gestion-de-configuracion-57>`)
   * - *Release*
     - Solo existe cuando se prepara una versión publicada del producto; hoy no hay ninguna (``version = "0.1.0"`` en ``pyproject.toml``, sin publicaciones)
   * - Etiquetas
     - **No se crean etiquetas** por instrucción operativa, candidato, evaluación ni línea base interna (instrucción 1.2.0, §14). Una etiqueta solo marcaría en ``main`` una versión publicada del producto, anotada, con el nombre ``v<versión>`` y la versión del paquete según PEP 440. Hoy el repositorio no tiene ninguna etiqueta, ni local ni publicada (``git tag`` y ``git ls-remote --tags origin`` sin salida, 2026-11-27)
   * - Versiones
     - La versión del producto es la del paquete; las versiones de las instrucciones no son versiones del producto (:ref:`gestión de configuración, §1 <standards-configuration-management-1-identidad-persistente-51>`)

12. Recuperación
----------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Situación
     - Recuperación
   * - Commit local perdido (rama borrada sin publicar, ``reset`` accidental)
     - ``git reflog`` y ``git branch <rama> <sha>``; el reflog es local y caduca: se recupera cuanto antes
   * - Rama temporal cerrada que debe reabrirse
     - ``git branch <rama> <sha final>`` con el SHA final del registro de ramas; la historia sigue alcanzable desde la rama permanente
   * - Commit publicado incorrecto
     - ``git revert <sha>`` o un commit de corrección; nunca reescritura
   * - Publicación rechazada por el ``pre-push``
     - Corregir la causa con un commit nuevo y publicar de nuevo; nunca ``--no-verify``
   * - Mensaje rechazado por ``commit-msg``
     - Corregir el mensaje y repetir el commit (no se creó ninguno)
   * - Integración con conflicto abandonada
     - ``git merge --abort`` antes de concluir el *merge*
   * - Divergencia entre local y remoto en una rama permanente
     - Diagnosticar con ``git rev-list --left-right --count <rama>...origin/<rama>``; integrar sin reescribir; nunca forzar
   * - Borrado remoto rechazado por el entorno
     - Registrar la condición externa (§6) y mantener la rama registrada como cerrada en local

13. Contrato del estándar
-------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Contenido
   * - Propósito
     - El del §1: ramas, integración, promoción y cierre con reglas fijas y comprobables, sin perder historia ni identidad
   * - Alcance
     - El repositorio ``ehangor`` y sus clones y *worktrees*. No gobierna los repositorios de referencia, que no se modifican
   * - Autoridad
     - Lo aprueba el Responsable. Lo aplica quien crea commits, ramas o integraciones; la promoción a ``main`` es del Responsable salvo delegación expresa
   * - Fundamentos
     - **Convención propia**: todas sus reglas son decisiones de ehangor (dirección de ramas de la instrucción 1.2.0, §11, adaptada de Gitflow sin adoptarlo). **Fuente primaria leída:** PMBOK 8, glosario, línea base aprobada (``pmbok8.txt``, línea 18646) → §11 y P7. **Ejemplos de referencia leídos** (§15, con ruta y commit): ``kaupamex-docs`` ``source/normativa/procedimientos/proc-git-workflow.rst`` y ``.githooks/commit-msg``; Thyrox ``src/verify/commit_identity.py``, cuyo contrato de salida «0 conforme · 1 violación · 2 sin declaración o sin git» está en su línea 28 (``5bc5c6b``); Sphinx ``doc/internals/contributing.rst``, ``organization.rst`` y ``release-process.rst`` (``035a07c``). Ninguna regla se atribuye a BABOK, PMBOK 8, UML ni GRAPPLE. RUP: no disponible
   * - Elementos sujetos
     - Ramas, commits, mensajes, identidades, hooks, integraciones, promociones, etiquetas y referencias remotas
   * - Excepciones
     - Ramas auxiliares locales (§2); la condición externa del borrado remoto (§6). No hay excepciones a la prohibición de ``--force``, ``--no-verify`` ni ``--reset-author``
   * - Relaciones
     - :doc:`Gestión de configuración documental </standards/configuration-management>` (línea base, traslados); :doc:`registro de ramas </project-management/repository-branches>` (inventario y evidencia); :doc:`caso de desarrollo </engineering/development-case>` (procedimiento de commit y publicación); :doc:`modelo de verificación </quality/verification-model>` (las siete verificaciones y la evidencia); :doc:`gobierno </project-management/governance>` (decisiones reservadas)
   * - Procedimiento de aplicación
     - §3 (ciclo de vida), §4 (promoción), §6 (cierre) y el procedimiento de commit y publicación del caso de desarrollo
   * - Mecanismos de verificación
     - §14
   * - Evidencia
     - Historial de Git, registro de ramas, registros de ``run_checks.py --record``, registros de clon limpio
   * - Condiciones de revisión
     - La primera publicación del producto (*release* y etiquetas); un cambio de alojamiento o de política de red; la protección de ramas en GitHub (DN-09); la incorporación de CI; un incumplimiento que los hooks no detectaron (como G19 en la 1.2.0)

.. _standards-git-branches-commits-and-hooks-14-condiciones-y-verificacion:

14. Condiciones y verificación
------------------------------

Atributos de la :ref:`normativa, §8 <standards-index-8-condiciones-normativas-121-53>`. Aplicabilidad por omisión: el alcance del §13. Fuente por omisión: **convención propia** de ehangor con la instrucción citada. **G6 es una regla de agregación**: la promoción a ``main`` cumple G6 si cumple P1 a P8, que cuentan como condiciones (regla 2 de la población).

**Definición:**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Condición
     - Fuente
     - Aplica a
     - Obligatoriedad
     - Excepciones
     - Estado
   * - G1
     - Toda rama publicada tiene un tipo del §2 y un nombre en *kebab-case*
     - 1.2.0, §11 y §15
     - Ramas publicadas
     - Obligatoria
     - Ramas anteriores al estándar cerradas en local cuyo borrado remoto está bloqueado (G17)
     - Revisada
   * - G2
     - El nombre de una rama describe la responsabilidad, en inglés
     - 1.2.0, §15
     - Ramas temporales y auxiliares
     - Obligatoria
     - Ninguna
     - Revisada
   * - G3
     - Una rama temporal sale de ``develop`` (o de ``main`` para ``hotfix/*``); una auxiliar, de su rama temporal
     - 1.2.0, §11; 1.3.0, §110; :ref:`coordinación de agentes, §6 <project-management-agent-coordination-6-aislamiento>`
     - Ramas temporales y auxiliares
     - Obligatoria
     - Ninguna
     - Revisada
   * - G4
     - Lo publicado es el HEAD verificado y el árbol está limpio
     - Caso de desarrollo
     - Publicaciones
     - Obligatoria
     - Ninguna
     - Revisada
   * - G5
     - La integración en ``develop`` no reescribe historia
     - 1.2.0, §14
     - ``develop`` y ``main``
     - Obligatoria
     - Ninguna
     - Revisada
   * - P1
     - ``main`` es antecesora de ``develop``: la promoción es un avance rápido
     - 1.2.0, §16
     - Promoción a ``main``
     - Condicional: al promover
     - Ninguna
     - Revisada
   * - P2
     - Las siete verificaciones pasan sobre el HEAD exacto de ``develop``, con el árbol limpio
     - 1.2.0, §16
     - Ídem
     - Condicional
     - Ninguna
     - Revisada
   * - P3
     - Las siete verificaciones pasan desde un clon limpio de ``origin/develop``, sin las referencias
     - 1.2.0, §16
     - Ídem
     - Condicional
     - Ninguna
     - Revisada
   * - P4
     - Ningún trabajo de ``develop`` queda sin rama de origen registrada
     - 1.2.0, §16
     - Ídem
     - Condicional
     - Ninguna
     - Revisada
   * - P5
     - Lo promovido está dentro del alcance autorizado
     - 1.2.0, §16
     - Ídem
     - Condicional
     - Ninguna
     - Revisada
   * - P6
     - Las obligaciones de las instrucciones integradas tienen su estado en la matriz, sin pendientes sin justificar
     - 1.2.0, §16
     - Ídem
     - Condicional
     - Ninguna
     - Revisada
   * - P7
     - El Responsable aprueba la promoción de ese HEAD
     - 1.2.0, §16; 1.3.0, §7 y §110 (sin promoción automática); :ref:`gobierno, §2 <project-management-governance-2-roles-y-autoridades>`
     - Ídem
     - Condicional
     - Delegación expresa en una instrucción
     - Revisada
   * - P8
     - La promoción se registra
     - 1.2.0, §16
     - Ídem
     - Condicional
     - Ninguna
     - Revisada
   * - G7
     - Los conflictos de secciones generadas se regeneran, no se resuelven a mano
     - §5.2
     - Integraciones con conflicto en secciones generadas
     - Condicional
     - Ninguna
     - Revisada
   * - G8
     - Una rama temporal o auxiliar se cierra solo con las seis condiciones del §6 y su evidencia registrada
     - 1.2.0, §14; coordinación de agentes, §9
     - Cierres de ramas
     - Obligatoria
     - Borrado remoto bloqueado (G17)
     - Revisada
   * - G9
     - Sin ``--force``, ``--no-verify`` ni reescritura de historia publicada
     - 1.2.0, §14; 1.3.0, §7
     - Todo el repositorio
     - Obligatoria
     - Ninguna
     - Revisada
   * - G10
     - Autor y *committer* de los commits nuevos son los vigentes (§8)
     - Decisión del Responsable registrada en las instrucciones; 1.3.0, §7 (sin ``--reset-author``)
     - Commits nuevos
     - Obligatoria
     - Ninguna
     - Revisada
   * - G11
     - Sin remolques en los mensajes
     - Ídem
     - Mensajes de commit
     - Obligatoria
     - Ninguna
     - Revisada
   * - G12
     - Formato del mensaje: asunto ≤ 50, mayúscula, sin punto, línea en blanco, cuerpo ≤ 72
     - Estilo de Tim Pope (convención adoptada)
     - Mensajes, incluidos los de *merge*
     - Obligatoria
     - Ninguna
     - Revisada
   * - G13
     - Asunto en imperativo y cuerpo que explica el porqué
     - Ídem
     - Mensajes
     - Obligatoria
     - Ninguna
     - Revisada
   * - G14
     - Hooks activados en el clon
     - Caso de desarrollo
     - Clones y *worktrees*
     - Obligatoria
     - Ninguna
     - Revisada
   * - G15
     - Las siete verificaciones pasan antes de publicar
     - Caso de desarrollo
     - Publicaciones
     - Obligatoria
     - Ninguna
     - Revisada (absorbe VE3)
   * - G16
     - Sin etiquetas salvo versiones publicadas del producto, anotadas, ``v<versión>`` según PEP 440
     - 1.2.0, §14; 1.3.0, §7 (sin etiquetas por instrucción; la forma ``v<versión>`` es propuesta)
     - Etiquetas
     - Obligatoria
     - Ninguna
     - Revisada
   * - G17
     - El borrado de referencias remotas depende del permiso del entorno y no se elude
     - 1.2.0; 1.2.1, §105; 1.3.0, §7 y §112
     - Referencias remotas
     - Obligatoria
     - Ninguna
     - Revisada
   * - G18
     - Integración por avance rápido cuando la base es antecesora; si no, ``--no-ff`` con mensaje propio; nunca *rebase* ni *squash*
     - §3
     - Integraciones temporal → ``develop`` y auxiliar → temporal
     - Obligatoria
     - Ninguna
     - Revisada (nueva en la 1.2.1)
   * - G19
     - Un conflicto se resuelve entendiendo las dos partes, sin ``-X ours`` / ``-X theirs`` ni elegir un lado entero sin análisis, y el cuerpo del commit de integración nombra los archivos en conflicto y cómo se resolvieron
     - §5.1, §5.3 y §5.4
     - Integraciones con conflicto
     - Condicional: hay conflicto
     - Ninguna
     - Revisada (nueva en la 1.2.1)
   * - G20
     - Cada commit tiene una sola responsabilidad
     - §7; 1.3.0, §114; :ref:`gestión de configuración, §6 <standards-configuration-management-6-criterios-de-gestion-de-configuracion-57>`
     - Commits
     - Obligatoria
     - Ninguna
     - Revisada (nueva en la 1.2.1)
   * - G21
     - Una rama publicada no se renombra; si cambia su responsabilidad, se cierra y se abre otra
     - §3
     - Ramas publicadas
     - Obligatoria
     - Ninguna
     - Revisada (nueva en la 1.2.1)

**Verificación** (mediciones del 2026-11-28 sobre ``267451a``):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Criterio de cumplimiento
     - Método
     - Instrumento
     - Evidencia
   * - G1
     - ``git ls-remote --heads origin`` solo da ``main``, ``develop`` o ``<tipo>/<kebab-case>``
     - Automática (candidata)
     - La expresión sobre la salida
     - 3 ramas sin tipo (``analyze-libvlcsharp-android``, ``close-qualification-gaps``, ``instruction-1-1-0``), cerradas en local y bloqueadas por G17
   * - G2
     - El nombre describe la responsabilidad
     - Revisión semántica
     - Revisión al crear la rama
     - ``analysis/qualification-closure`` y ``ws/<responsabilidad>`` conformes
   * - G3
     - ``git merge-base`` de la rama con su base es el HEAD de la base al crearla
     - Revisión semántica
     - Registro de ramas; asignación de cada agente
     - Ramas ``ws/*`` de la 1.2.1 creadas desde ``267451a`` (asignaciones)
   * - G4
     - El ``pre-push`` rehúsa si lo publicado no es el HEAD o el árbol tiene cambios
     - Automática integrada
     - ``pre-push`` → ``git_hooks.py``
     - Pruebas de ``tests/tools/repository/test_git_hooks.py``
   * - G5
     - El ``develop`` anterior es antecesor del nuevo
     - Automática (candidata)
     - ``git merge-base --is-ancestor``; protección de ramas en GitHub (DN-09)
     - Sin evidencia de reescritura; ``main`` y ``develop`` sin protección (API de GitHub, ``protected: false``); el 2026-11-28 tampoco aplica ningún *ruleset* (``…/rules/branches/<rama>``: ``[]``; configuración efectiva en :ref:`DN-09 <standards-index-dn-09-proteccion-de-main-y-develop-en-github>`)
   * - P1
     - ``git merge-base --is-ancestor origin/main origin/develop`` termina con 0
     - Automática (candidata): orden del procedimiento
     - La orden
     - 0
   * - P2
     - ``run_checks.py --record``: ``exit_code`` 0 y ``worktree_clean`` verdadero
     - Automática bajo demanda
     - ``tools/verification/run_checks.py --record``
     - Registros de cierre ``closure-1-2-0-checks.json``
   * - P3
     - Registro de clon limpio versionado con código 0
     - Evidencia experimental
     - :ref:`Política de evidencia <quality-verification-model-9-politica-de-evidencia>`
     - ``closure-1-2-0-clean-clone.json``
   * - P4
     - Toda rama integrada aparece en el registro de ramas con su SHA final
     - Revisión semántica
     - Registro de ramas
     - Incompleto: falta la integración ``2dc31b7`` y los SHA finales de las ``ws/*`` de la 1.2.0 (corrección propuesta a su responsable)
   * - P5
     - Revisión del diff ``origin/main..origin/develop`` contra instrucciones y decisiones
     - Revisión semántica
     - Revisión del Responsable
     - No hay promoción en curso
   * - P6
     - Estructura de la matriz sin errores; pendientes justificados
     - Automática integrada; revisión semántica
     - ``check_compliance.py``
     - 406 obligaciones, 0 problemas
   * - P7
     - Decisión registrada con el SHA
     - Aprobación
     - :ref:`Registro de decisiones <project-management-governance-8-registro-de-decisiones>`
     - Sin promoción desde ``2409ffe``
   * - P8
     - SHA anterior y nuevo de ``main`` y la decisión en el registro de ramas
     - Revisión semántica
     - Registro de ramas
     - Sin promoción
   * - G7
     - El verificador no informa de diferencias tras la integración
     - Automática integrada; revisión semántica de que no se editó a mano
     - ``check_requirements_model.py``, ``check_compliance.py``
     - 0
   * - G8
     - Las seis condiciones del §6 con su evidencia
     - Automática (candidata) para la ascendencia, el árbol y los *worktrees*; revisión semántica para el resto
     - ``git merge-base --is-ancestor``, ``git status --porcelain``, ``git worktree list``; registro de ramas
     - ``ws/*`` de la 1.2.0 antecesoras de ``develop``
   * - G9
     - Ningún SHA publicado desaparece de su rama
     - Externa y revisión semántica
     - Protección en GitHub (no activada; DN-09)
     - Sin evidencia de incumplimiento
   * - G10
     - ``git log --format='%an <%ae>|%cn <%ce>'`` solo da el par del §8
     - Automática (candidata)
     - La orden
     - 90 de 90 conformes
   * - G11
     - El validador rechaza un mensaje con remolques (código 1, ``trailers are not allowed``)
     - Automática integrada
     - ``check_commit_message.py`` en ``commit-msg`` y ``pre-push`` (desde ``c34f1f5``, control C4)
     - 0 de 90 commits con remolques (``git interpret-trailers --parse``, 2026-11-28); un mensaje con ``Co-Authored-By`` → código 1 en ``982765d``
   * - G12
     - El validador termina con 0
     - Automática integrada
     - ``check_commit_message.py`` en ``commit-msg`` y ``pre-push``
     - Activo en esta revisión
   * - G13
     - El asunto es imperativo y el cuerpo explica el porqué
     - Revisión semántica
     - Revisión
     - No medida
   * - G14
     - ``python -m tools.repository.git_hooks check`` termina con 0
     - Automática bajo demanda
     - ``git_hooks.py check``
     - 0 («hooks activated»)
   * - G15
     - El ``pre-push`` ejecuta las siete y rehúsa si alguna falla
     - Automática integrada
     - ``pre-push`` → ``run_checks.py``
     - Pruebas de ``test_git_hooks.py`` y ``test_run_checks.py``
   * - G16
     - ``git tag`` vacío mientras no haya publicaciones
     - Automática (candidata)
     - La orden
     - 0 etiquetas
   * - G17
     - El borrado remoto termina con 0
     - Externa
     - Política de red del entorno
     - HTTP 403 en la 1.2.0
   * - G18
     - En cada *merge*, el primer padre no es antecesor del segundo (si lo fuera, debió ser avance rápido)
     - Automática (candidata)
     - ``git merge-base --is-ancestor <padre1> <padre2>`` por *merge*
     - 6 de 6 conformes
   * - G19
     - Cada ruta que ``git merge-tree --write-tree --name-only <padre1> <padre2>`` da en conflicto aparece en el cuerpo; la resolución se revisa
     - Automática (candidata) para los nombres; revisión semántica para la resolución
     - La orden; propuesta C2
     - **0 de 3** integraciones con conflicto nombran sus archivos (``2a8922c``: 4; ``d3faf1f``: 2; ``7dcd249``: 1); ``d3faf1f`` declara elegir un lado entero
   * - G20
     - El diff de cada commit corresponde a una responsabilidad
     - Revisión semántica
     - Revisión antes de integrar
     - No medida
   * - G21
     - Ninguna rama publicada cambia de nombre
     - Revisión semántica
     - Registro de ramas
     - Sin renombrados registrados

**Recuento:** 28 condiciones (G1 a G5, G7 a G21 y P1 a P8; G6 es regla de agregación), medido sobre el código integrado en ``982765d``. Por clase (una condición mixta cuenta en cada clase que la verifica): automática integrada 6 (G4, P6, G7, G11, G12, G15), automática bajo demanda 2 (P2, G14), automática candidata 8 (G1, G5, P1, G8, G10, G16, G18, G19), revisión semántica 13 (G2, G3, P4, P5, P6, P8, G7, G8, G9, G13, G19, G20, G21), evidencia experimental 1 (P3), aprobación 1 (P7), externa 2 (G9, G17). Diferencias con la 1.2.0: G6 sustituida por P1 a P8; G8 y P1 son órdenes manuales, no mecanismos; G14 bajo demanda; G11 integrada por el control C4; G18 a G21 nuevas.

.. _standards-git-branches-commits-and-hooks-15-procedencia-que-se-adopta-y-que-no:

15. Procedencia: qué se adopta y qué no
---------------------------------------

Referencias examinadas en solo lectura: ``kaupamex-docs`` en ``8fa9ef9bf46bf72ac2ffdb6468123b1a3e86cc4f``; Thyrox en la rama de recuperación ``origin/feature/provider-consolidation-recovery``, ``5bc5c6b295c8b698eb036af748a14dfc45044807``; Sphinx en ``035a07c32c3241fd3356f4d827800c1f88525272``. Ninguna es dependencia: lo adoptado está escrito aquí y lo ejecutan mecanismos propios (:doc:`metodología de investigación externa </knowledge-base/methodology/external-research>`).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Práctica observada
     - Procedencia (ruta)
     - Disposición en ehangor
     - Motivo
   * - ``main`` solo recibe *merges* desde ``develop``; ``develop`` como integración; ``feature/*`` y ``fix/*`` desde ``develop``; ``hotfix/*`` desde ``main``
     - ``kaupamex-docs``: ``source/normativa/procedimientos/proc-git-workflow.rst``
     - Adapta
     - ``main`` es línea base cualificada, no «producción»; la promoción tiene criterios (§4) y es avance rápido
   * - Mensajes ``<tipo>(<alcance>): <descripción>`` (Conventional Commits)
     - ``kaupamex-docs``: ``proc-git-workflow.rst``
     - No adopta
     - ehangor usa el estilo de Tim Pope. La propia referencia se contradice: su hook ``.githooks/commit-msg`` valida el estilo de Tim Pope (asunto ≤ 72, mayúscula, sin punto, imperativo heurístico), no el formato del procedimiento
   * - Lista de comprobación de *pull request* en la que cada punto marcado se demuestra con evidencia
     - ``kaupamex-docs``: ``proc-git-workflow.rst``
     - Adapta
     - Cada criterio de integración, promoción y cierre lleva su comprobación (§4, §6); no se exige *pull request*
   * - Rechazo de remolques analizando el bloque real de remolques con ``git interpret-trailers --parse``
     - ``kaupamex-docs``: ``.githooks/commit-msg``; Thyrox: ``src/verify/commit_identity.py`` (subcomando ``trailers``, invocado por ``.githooks/commit-msg``)
     - Adapta (G11)
     - Implementado en ``tools/repository/check_commit_message.py`` (``c34f1f5``, control C4 de la :ref:`normativa, §10 <standards-index-10-condiciones-automatizables-121-54>`) con implementación propia
   * - ``pre-push`` que delega en un *script* de otro repositorio y rehúsa con 2 si no lo encuentra
     - ``kaupamex-docs``: ``.githooks/pre-push``
     - No adopta la delegación
     - Independencia: los hooks de ehangor son propios (``.githooks/``). Rehusar con 2 cuando no se puede medir ya lo hacen los hooks de ehangor si falta ``uv``
   * - Aviso tras ``merge`` por colisiones de identificadores (``post-merge``, no bloquea)
     - ``kaupamex-docs``: ``.githooks/post-merge``
     - No adopta
     - Los duplicados de identificadores ya los rechaza ``check_requirements_model.py`` en el ``pre-push``
   * - Ancho del mensaje medido en columnas; el hook avisa y no bloquea
     - Thyrox: ``.githooks/commit-msg``, ``src/verify/commit_message.py``
     - No adopta
     - En ehangor el formato bloquea: el incumplimiento de ``46b897e`` mostró qué pasa sin bloqueo. ``check_commit_message.py`` cuenta caracteres con ``len()``; para mensajes en inglés coincide con las columnas
   * - Identidad medida con ``git var GIT_AUTHOR_IDENT`` / ``GIT_COMMITTER_IDENT`` contra una identidad declarada, con salidas 0, 1 y 2
     - Thyrox: ``src/verify/commit_identity.py``
     - Adapta como candidata (G10)
     - Medir la identidad efectiva y no la configuración es correcto porque las variables de entorno prevalecen; la identidad declarada es la del §8, no un ``.env``
   * - Gate que detecta que la rama con trabajo quedó fuera del *push*
     - Thyrox: ``src/verify/check_pushed_branch.py``
     - No adopta
     - El ``pre-push`` de ehangor ya exige que lo publicado sea el HEAD verificado
   * - Confirmar por rutas (``git commit -- <ruta>``), no con ``git add -A``
     - Thyrox: ``rules/git.md`` del directorio de configuración de agentes de la rama (leído como dato)
     - Adapta como directriz
     - En un árbol compartido, preparar rutas explícitas evita incluir trabajo ajeno
   * - Rama de trabajo con nombre libre; *pull request* a ``master``
     - Sphinx: ``doc/internals/contributing.rst``
     - No adopta el nombre libre
     - ehangor nombra las ramas por tipo y responsabilidad (§2)
   * - Evitar *push* forzado en la rama de una *pull request*
     - Sphinx: ``doc/internals/contributing.rst``
     - Adopta
     - Ya prohibido; aquí sin excepciones
   * - Integración por *squash merge*
     - Sphinx: ``doc/internals/contributing.rst``
     - No adopta
     - Pierde los commits por responsabilidad y su autoría individual
   * - Cambios dudosos o extensos por *pull request* revisada por otro desarrollador; triviales directos con las pruebas en verde
     - Sphinx: ``doc/internals/organization.rst``
     - Adapta
     - La integración en ``develop`` exige las siete verificaciones y revisión del alcance; la promoción a ``main`` exige la aprobación del Responsable (P7)
   * - Atribuir al autor original en el mensaje de commit
     - Sphinx: ``doc/internals/organization.rst``
     - Adapta
     - En Git, el campo autor conserva la autoría; prohibido ``--reset-author`` (§8)
   * - Versiones PEP 440 ``major.minor.micro``
     - Sphinx: ``doc/internals/release-process.rst``
     - Adapta
     - Solo para las etiquetas de versiones publicadas del producto (§11)
