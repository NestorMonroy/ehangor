# Ramas, commits y hooks

- **Responsabilidad:** estándar de gestión de configuración en Git de ehangor: tipos de rama y su ciclo de vida (creación, nomenclatura, publicación, integración, resolución de conflictos, cierre), promoción de `develop` a `main`, preservación de la historia, identidad de autor y *committer*, mensajes de commit, hooks, gates, líneas base, *releases*, etiquetas y recuperación.
- **Estado:** estándar propuesto, establecido en la instrucción ehangor 1.2.0 (§11, §14, §16 y §17). Rige desde su aprobación por el Responsable. Sustituye, para las ramas, la estrategia *trunk-based* de [ADR-0020](../architecture/decisions/adr-0020-repository-branching-and-lfs.md) (que conserva su decisión de alojamiento) y concreta las prácticas de Git del [caso de desarrollo](../engineering/development-case.md#procedimiento-de-commit-y-publicación-stop-on-error).
- **Fuentes:** dirección de ramas de la instrucción 1.2.0 (§11), adaptada y no adoptada de Gitflow; prácticas de `kaupamex-docs`, Thyrox y Sphinx examinadas en el §15, con su procedencia. **Las reglas de este estándar son decisiones de ehangor**; ninguna procede de BABOK, PMBOK 8, UML ni GRAPPLE.
- **Registro vivo:** el inventario de ramas, su disposición y la evidencia de cierre están en el [registro de ramas del repositorio](../project-management/repository-branches.md); este estándar fija las reglas y no repite ese inventario.

## 1. Necesidad

Hasta la instrucción 1.1.1 el repositorio solo tenía `main` y ramas temporales nombradas por la instrucción (`instruction-1-1-0`) o por la tarea; la estrategia escrita era *trunk-based* con integración por *pull request* (ADR-0020), aunque el registro de ramas consultó la API de GitHub y no encontró ninguna solicitud de integración. La instrucción 1.2.0 introduce `develop` y ramas temporales por responsabilidad, y exige que la promoción a `main` responda a criterios explícitos (§16). Sin un estándar, cada instrucción decidiría de nuevo cómo se nombra, integra y cierra una rama y cuándo `main` cambia.

## 2. Tipos de rama

Adaptación propia: se toman de Gitflow los nombres `develop`, `release/*` y `hotfix/*`, pero **las ramas permanentes no representan versiones comerciales** (§11) y `main` no es «producción»: es la línea base estable y cualificada.

| Rama | Responsabilidad | Ciclo de vida | Se crea desde | Se integra en |
|---|---|---|---|---|
| `main` | Líneas base estables y cualificadas | Permanente | — | — |
| `develop` | Integración del trabajo en evolución | Permanente | `main` | `main`, solo por promoción (§4) |
| `analysis/<responsabilidad>` | Actividades de análisis | Temporal | `develop` | `develop` |
| `research/<tema>` | Investigaciones específicas | Temporal | `develop` | `develop` |
| `docs/<tema>` | Cambios solo documentales | Temporal | `develop` | `develop` |
| `feature/<capacidad>` | Desarrollo de capacidades **autorizadas** | Temporal | `develop` | `develop` |
| `fix/<defecto>` | Correcciones | Temporal | `develop` | `develop` |
| `release/<versión>` | Preparación de una versión publicada del producto | Cuando corresponda: no hay ninguna publicación | `develop` | `main` y `develop` |
| `hotfix/<versión>-<defecto>` | Corrección urgente de una versión publicada | Cuando corresponda: no hay ninguna versión publicada | `main` | `main` y `develop` |

**Ramas auxiliares locales.** Un trabajo en paralelo sobre una rama temporal puede usar ramas locales derivadas de ella, que no se publican, se integran en esa rama temporal y se eliminan al integrarse. No pueden llamarse `<tipo>/<responsabilidad>/<parte>`: Git no admite una referencia `analysis/x/y` si existe `analysis/x` (comprobado con Git 2.43.0: `cannot lock ref 'refs/heads/analysis/x/y': 'refs/heads/analysis/x' exists`). En la instrucción 1.2.0 se llamaron `ws/<frente>`.

## 3. Ciclo de vida de una rama temporal

| Etapa | Regla |
|---|---|
| Creación | Desde el HEAD publicado de su base: `git fetch origin` y `git switch -c <tipo>/<nombre> origin/develop`. La base no tiene cambios pendientes |
| Nomenclatura | `<tipo>/<nombre>`: tipo de la tabla del §2; nombre en inglés, *kebab-case*, que describe la responsabilidad. **No** el número de una instrucción, una fecha ni una tarea como nombre único (`instruction-1-2-0` no; `analysis/engineering-and-documentation-governance` sí; instrucción 1.2.0, §15). La versión de la instrucción se conserva en la procedencia documental |
| Identidad | Una rama tiene una responsabilidad. Si el trabajo cambia de responsabilidad, se cierra y se abre otra; no se renombra una rama publicada |
| Publicación | `git push -u origin <rama>` **con la rama a publicar en HEAD**: el hook `pre-push` rechaza publicar un commit distinto del HEAD verificado. Se publica cuando el trabajo debe sobrevivir al entorno, no solo al final |
| Integración en `develop` | Antes: las siete verificaciones con código 0 sobre el HEAD de la rama, el diff completo revisado contra el alcance autorizado y las identidades comprobadas (§8). Después: `git switch develop`, `git merge --ff-only <rama>` si `develop` es antecesora de la rama; si no (otro trabajo se integró antes), `git merge --no-ff <rama>` con un mensaje propio al estilo del §9. **Nunca** se reescribe la historia publicada para integrar (`rebase`, *squash*) |
| Registro | La integración y el cierre se registran en el [registro de ramas](../project-management/repository-branches.md) |

**Los commits de *merge* pasan por el hook `commit-msg`.** Comprobado con Git 2.43.0: `git merge --no-ff` ejecuta el hook `commit-msg` y, si este rechaza el mensaje, no crea el commit («Not committing merge»). El validador exige asunto y cuerpo, así que el mensaje por omisión de Git («Merge branch …», sin cuerpo) se rechaza: el *merge* se hace con `-m "<asunto>" -m "<cuerpo>"`.

## 4. Promoción de `develop` a `main`

`main` no cambia por integrar una instrucción (§16). La promoción es una decisión del Responsable sobre un HEAD concreto de `develop`, y **no es una publicación comercial**. Se promueve cuando se cumplen todos estos criterios:

| Criterio | Cómo se comprueba | Clase |
|---|---|---|
| P1. `main` es antecesora de `develop`: la promoción es un avance rápido | `git merge-base --is-ancestor origin/main origin/develop` termina con 0 | Automática |
| P2. Las siete verificaciones pasan sobre el HEAD exacto de `develop`, con el árbol limpio | `uv run python tools/verification/run_checks.py --record <registro>`: `exit_code` 0 y `worktree_clean` verdadero | Automática |
| P3. Las siete verificaciones pasan desde un clon limpio de `origin/develop` con un entorno virtual nuevo y sin los repositorios de referencia | Registro de clon limpio versionado ([política de evidencia](../quality/verification-model.md#9-política-de-evidencia)) | Evidencia experimental |
| P4. Ningún trabajo de `develop` queda fuera de su rama de origen ni sin registrar | Toda rama temporal integrada aparece en el registro de ramas con su SHA final | Revisión semántica |
| P5. Lo que se promueve está dentro del alcance autorizado: sin capacidades funcionales no autorizadas ni cambios de estados de aprobación sin su autoridad | Revisión del diff `origin/main..origin/develop` contra las instrucciones y el registro de decisiones | Revisión semántica |
| P6. Las obligaciones de las instrucciones integradas tienen su estado en la matriz de cumplimiento, sin estados pendientes sin justificar | El verificador del modelo de requisitos comprueba la estructura de la matriz; la justificación se revisa | Automática y revisión semántica |
| P7. El Responsable aprueba la promoción de ese HEAD | Decisión registrada en el [registro de decisiones](../project-management/governance.md#8-registro-de-decisiones) con el SHA | Aprobación |
| P8. La promoción se registra | El registro de ramas anota SHA anterior y nuevo de `main` y la decisión | Revisión semántica |

**Procedimiento:** `git switch main`, `git merge --ff-only origin/develop`, siete verificaciones (las ejecuta además el `pre-push`), `git push origin main`, y comprobación de que `git rev-parse main origin/main` dan el mismo SHA. Integrar en `main` es una decisión reservada al Responsable cuando la instrucción no la delega ([gobierno, §2](../project-management/governance.md#2-roles-y-autoridades)).

## 5. Resolución de conflictos

1. Un conflicto se resuelve en el commit de integración, entendiendo las dos partes: no se descarta una con `-X ours` o `-X theirs` ni se elige un lado entero sin analizarlo.
2. Las **secciones generadas** no se resuelven a mano: se regenera su fuente con la orden que las genera (`uv run python tools/requirements/check_requirements_model.py --write`) y se comprueba.
3. Un conflicto entre dos autoridades sobre el mismo contenido se registra como hallazgo; no se resuelve copiando el texto en los dos sitios.
4. El cuerpo del commit de integración nombra los archivos en conflicto y cómo se resolvieron.
5. Después de resolver, las siete verificaciones se ejecutan de nuevo antes de publicar.

## 6. Cierre de ramas temporales

Una rama temporal se cierra cuando se demuestran las seis condiciones de la instrucción 1.2.0, §14:

| Condición | Comprobación |
|---|---|
| Cumplió su propósito | Revisión contra su responsabilidad |
| No tiene commits exclusivos pendientes | `git merge-base --is-ancestor <rama> develop` (o `main`) termina con 0 |
| No tiene trabajo local sin preservar | `git status --porcelain` vacío en su *worktree*; sin *stash* propio |
| No mantiene una ejecución activa | Ningún *worktree* la tiene en uso (`git worktree list`) ni hay trabajo en curso declarado |
| No se conserva por una responsabilidad vigente | Revisión |
| Sus commits son alcanzables desde una rama permanente | La misma comprobación de ascendencia, con `develop` o `main` |

**Evidencia que se preserva antes de borrar**, en el [registro de ramas](../project-management/repository-branches.md): nombre de la rama, SHA final, rama de integración, resultado de la ascendencia, fecha y disposición.

**Borrado:** `git branch -d <rama>` (nunca `-D`: `-d` rehúsa si la rama no está integrada) y `git push origin --delete <rama>`. **Condición externa registrada:** en el entorno de ejecución de la instrucción 1.2.0, el borrado de ramas remotas con `git push --delete` fue rechazado por la política de red del entorno (HTTP 403). Las ramas locales temporales ya cerradas están registradas en el registro de ramas; las referencias remotas `analyze-libvlcsharp-android`, `close-qualification-gaps` e `instruction-1-1-0` seguían publicadas el 2026-11-27 (`git ls-remote --heads origin`). Mientras persista la condición, una rama cerrada en local con la referencia remota viva se registra así; su borrado remoto queda pendiente de un entorno con permiso y no exige `--force`. Nunca se borra una rama con trabajo exclusivo, y no se usan borrados forzados para ocultar trabajo pendiente.

## 7. Preservación de la historia

- Prohibidos: `git push --force` y sus variantes, `--no-verify`, reescribir commits publicados (`rebase`, `commit --amend`, `filter-branch` sobre historia publicada) y la integración por *squash*.
- Un commit publicado incorrecto se corrige con un commit nuevo o con `git revert`; el incumplimiento se documenta donde corresponda, como se hizo con `46b897e` ([caso de desarrollo](../engineering/development-case.md#procedimiento-de-commit-y-publicación-stop-on-error)).
- Commits pequeños por responsabilidad; un traslado con `git mv` va en su propio commit, sin cambios de contenido ([gestión de configuración, CM9](configuration-management.md#10-condiciones-y-verificación-120-59)).

## 8. Identidad de autor y *committer*

| Campo | Valor vigente |
|---|---|
| Autor | `Nestor Monroy <46802445+NestorMonroy@users.noreply.github.com>` |
| *Committer* | `jcg-admin <169318663+jcg-admin@users.noreply.github.com>` |

Los 30 commits de `main` tienen ese par (`git log --format='%an|%cn' main | sort | uniq -c`, 2026-11-27). Se fijan con `GIT_AUTHOR_NAME`, `GIT_AUTHOR_EMAIL`, `GIT_COMMITTER_NAME` y `GIT_COMMITTER_EMAIL`, o con la configuración del clon; las variables de entorno prevalecen sobre la configuración. **No se usa `--reset-author`** para sustituir la autoría. Los mensajes **no llevan remolques** (`Co-Authored-By`, identificadores de sesión ni otros), y ni los commits ni los documentos nombran a herramientas o asistentes como autores.

## 9. Mensajes de commit

Estilo de Tim Pope, en inglés: asunto en imperativo de 50 caracteres como máximo, con mayúscula inicial y sin punto final; una línea en blanco; cuerpo con líneas de 72 caracteres como máximo, que explica qué y por qué. Vale también para los commits de *merge* (§3). Nunca Conventional Commits. `tools/repository/check_commit_message.py` valida la longitud del asunto, la mayúscula, el punto final, la línea en blanco con cuerpo y la longitud de las líneas del cuerpo; **no** valida el modo imperativo ni los remolques, que se revisan (§14).

## 10. Hooks y gates

| Hook | Qué hace | Mecanismo |
|---|---|---|
| `commit-msg` | Aplica el validador al mensaje tal como Git lo guardará; si falla, Git no crea el commit | `.githooks/commit-msg` → `python -m tools.repository.git_hooks commit-msg` |
| `pre-push` | Rechaza si algún commit nuevo tiene un mensaje inválido, si lo publicado no es el HEAD, si el árbol tiene cambios o si fallan las siete verificaciones | `.githooks/pre-push` → `python -m tools.repository.git_hooks pre-push` → `tools/verification/run_checks.py` |

Las siete verificaciones (los *gates*), en orden y con stop-on-error: `ruff format --check`, `ruff check`, `mypy`, `lint-imports`, `tools/requirements/check_requirements_model.py`, construcción de la documentación con `-W` y `pytest`. Los dos hooks rehúsan con 2 si no encuentran `uv`.

**Instalación:** una vez por clon, `uv run python -m tools.repository.git_hooks install`; `uv run python -m tools.repository.git_hooks check` termina con 1 si faltan o están desactualizados. Los *worktrees* de un clon comparten el directorio de hooks del repositorio principal (`git rev-parse --git-path hooks` en un *worktree* devuelve `<repositorio>/.git/hooks`). Los hooks están en el repositorio y no dependen de ningún otro.

## 11. Líneas base, *releases* y etiquetas

| Elemento | Regla |
|---|---|
| Línea base en Git | Un commit de `main` promovido con los criterios del §4. La línea base del proyecto es ese commit **más** la aprobación registrada de sus elementos ([gestión de configuración, §6](configuration-management.md#6-criterios-de-gestión-de-configuración-57)) |
| *Release* | Solo existe cuando se prepara una versión publicada del producto; hoy no hay ninguna (`version = "0.1.0"` en `pyproject.toml`, sin publicaciones) |
| Etiquetas | **No se crean etiquetas** por instrucción operativa, candidato, evaluación ni línea base interna (instrucción 1.2.0, §14). Una etiqueta solo marcaría en `main` una versión publicada del producto, anotada, con el nombre `v<versión>` y la versión del paquete según PEP 440. Hoy el repositorio no tiene ninguna etiqueta, ni local ni publicada (`git tag` y `git ls-remote --tags origin` sin salida, 2026-11-27) |
| Versiones | La versión del producto es la del paquete; las versiones de las instrucciones no son versiones del producto ([gestión de configuración, §1](configuration-management.md#1-identidad-persistente-51)) |

## 12. Recuperación

| Situación | Recuperación |
|---|---|
| Commit local perdido (rama borrada sin publicar, `reset` accidental) | `git reflog` y `git branch <rama> <sha>`; el reflog es local y caduca: se recupera cuanto antes |
| Rama temporal cerrada que debe reabrirse | `git branch <rama> <sha final>` con el SHA final del registro de ramas; la historia sigue alcanzable desde la rama permanente |
| Commit publicado incorrecto | `git revert <sha>` o un commit de corrección; nunca reescritura |
| Publicación rechazada por el `pre-push` | Corregir la causa con un commit nuevo y publicar de nuevo; nunca `--no-verify` |
| Mensaje rechazado por `commit-msg` | Corregir el mensaje y repetir el commit (no se creó ninguno) |
| Integración con conflicto abandonada | `git merge --abort` antes de concluir el *merge* |
| Divergencia entre local y remoto en una rama permanente | Diagnosticar con `git rev-list --left-right --count <rama>...origin/<rama>`; integrar sin reescribir; nunca forzar |
| Borrado remoto rechazado por el entorno | Registrar la condición externa (§6) y mantener la rama registrada como cerrada en local |

## 13. Contrato del estándar

| Elemento | Contenido |
|---|---|
| Propósito | El del §1: ramas, integración, promoción y cierre con reglas fijas y comprobables, sin perder historia ni identidad |
| Alcance | El repositorio `ehangor` y sus clones y *worktrees*. No gobierna los repositorios de referencia, que no se modifican |
| Autoridad | Lo aprueba el Responsable. Lo aplica quien crea commits, ramas o integraciones; la promoción a `main` es del Responsable salvo delegación expresa |
| Elementos sujetos | Ramas, commits, mensajes, identidades, hooks, integraciones, promociones, etiquetas y referencias remotas |
| Excepciones | Ramas auxiliares locales (§2); la condición externa del borrado remoto (§6). No hay excepciones a la prohibición de `--force`, `--no-verify` ni `--reset-author` |
| Relaciones | [Gestión de configuración documental](configuration-management.md) (línea base, traslados); [registro de ramas](../project-management/repository-branches.md) (inventario y evidencia); [caso de desarrollo](../engineering/development-case.md) (procedimiento de commit y publicación); [modelo de verificación](../quality/verification-model.md) (las siete verificaciones y la evidencia); [gobierno](../project-management/governance.md) (decisiones reservadas) |
| Procedimiento de aplicación | §3 (ciclo de vida), §4 (promoción), §6 (cierre) y el procedimiento de commit y publicación del caso de desarrollo |
| Mecanismos de verificación | §14 |
| Evidencia | Historial de Git, registro de ramas, registros de `run_checks.py --record`, registros de clon limpio |
| Condiciones de revisión | La primera publicación del producto (*release* y etiquetas); un cambio de alojamiento o de política de red; la incorporación de CI; un incumplimiento que los hooks no detectaron |

## 14. Condiciones y verificación

| Condición | Criterio de cumplimiento | Verificación | Mecanismo |
|---|---|---|---|
| G1. Toda rama publicada tiene un tipo del §2 y un nombre en *kebab-case* | `git ls-remote --heads origin` solo da `main`, `develop` o `<tipo>/<kebab-case>` | Automática (candidata) | La expresión sobre la salida; las tres ramas antiguas sin tipo están cerradas en local (§6) |
| G2. El nombre describe la responsabilidad, en inglés | — | Revisión semántica | — |
| G3. Una rama temporal sale de `develop` (o `main` para `hotfix/*`) | `git merge-base` con su base es el HEAD de la base al crearla | Revisión semántica | Registro de ramas |
| G4. Lo publicado es el HEAD verificado y el árbol está limpio | — | Automática | Hook `pre-push` |
| G5. La integración en `develop` no reescribe historia | `develop` anterior es antecesora de la nueva (`git merge-base --is-ancestor`) | Automática (candidata) | La orden; GitHub podría impedir los *push* forzados con una regla de protección de ramas, que no está documentada en el repositorio |
| G6. La promoción a `main` cumple P1 a P8 | Los ocho criterios del §4 | Automática (P1, P2), evidencia experimental (P3), revisión semántica (P4, P5, P8), aprobación (P7); P6 mixta | §4 |
| G7. Los conflictos de secciones generadas se regeneran | El verificador no informa de diferencias | Automática | `check_requirements_model.py` |
| G8. Una rama se cierra solo con las seis condiciones y su evidencia registrada | — | Automática para la ascendencia; revisión semántica para el resto | `git merge-base --is-ancestor`; registro de ramas |
| G9. Sin `--force`, `--no-verify` ni reescritura de historia publicada | Ningún SHA publicado desaparece de su rama | Externa (protección de ramas en GitHub, no documentada) y revisión semántica | — |
| G10. Autor y *committer* son los vigentes en los commits nuevos | `git log --format='%an <%ae>|%cn <%ce>' origin/develop..HEAD` solo da el par del §8 | Automática (candidata) | La orden; Thyrox mide la identidad con `git var` (§15) |
| G11. Sin remolques en los mensajes | `git interpret-trailers --parse` del mensaje vacío | Automática (candidata) | La orden; es la técnica de los hooks de `kaupamex-docs` y Thyrox (§15) |
| G12. Formato del mensaje: asunto ≤ 50, mayúscula, sin punto, línea en blanco, cuerpo ≤ 72 | — | Automática | `tools/repository/check_commit_message.py` en `commit-msg` y `pre-push` |
| G13. Asunto en imperativo y cuerpo que explica el porqué | — | Revisión semántica | — |
| G14. Hooks instalados en el clon | `python -m tools.repository.git_hooks check` termina con 0 | Automática | `tools/repository/git_hooks.py check` |
| G15. Las siete verificaciones pasan antes de publicar | — | Automática | `pre-push` → `run_checks.py` |
| G16. Sin etiquetas salvo versiones publicadas del producto | `git tag` vacío mientras no haya publicaciones | Automática (candidata) | La orden |
| G17. El borrado de referencias remotas depende del permiso del entorno | El borrado remoto termina con 0 | Externa | Política de red del entorno (HTTP 403 en la 1.2.0) |

**Recuento:** 17 condiciones. Por clase (una condición mixta cuenta en cada clase que la verifica): automática 7 (G4, G6, G7, G8, G12, G14, G15), automática candidata 5 (G1, G5, G10, G11, G16), revisión semántica 6 (G2, G3, G6, G8, G9, G13), evidencia experimental 1 (G6), aprobación 1 (G6), externa 2 (G9, G17).

## 15. Procedencia: qué se adopta y qué no

Referencias examinadas en solo lectura: `kaupamex-docs` en `8fa9ef9bf46bf72ac2ffdb6468123b1a3e86cc4f`; Thyrox en la rama de recuperación `origin/feature/provider-consolidation-recovery`, `5bc5c6b295c8b698eb036af748a14dfc45044807`; Sphinx en `035a07c32c3241fd3356f4d827800c1f88525272`. Ninguna es dependencia: lo adoptado está escrito aquí y lo ejecutan mecanismos propios ([metodología de investigación externa](../knowledge-base/methodology/external-research.md)).

| Práctica observada | Procedencia (ruta) | Disposición en ehangor | Motivo |
|---|---|---|---|
| `main` solo recibe *merges* desde `develop`; `develop` como integración; `feature/*` y `fix/*` desde `develop`; `hotfix/*` desde `main` | `kaupamex-docs`: `source/normativa/procedimientos/proc-git-workflow.rst` | Adapta | `main` es línea base cualificada, no «producción»; la promoción tiene criterios (§4) y es avance rápido |
| Mensajes `<tipo>(<alcance>): <descripción>` (Conventional Commits) | `kaupamex-docs`: `proc-git-workflow.rst` | No adopta | ehangor usa el estilo de Tim Pope. La propia referencia se contradice: su hook `.githooks/commit-msg` valida el estilo de Tim Pope (asunto ≤ 72, mayúscula, sin punto, imperativo heurístico), no el formato del procedimiento |
| Lista de comprobación de *pull request* en la que cada punto marcado se demuestra con evidencia | `kaupamex-docs`: `proc-git-workflow.rst` | Adapta | Cada criterio de integración, promoción y cierre lleva su comprobación (§4, §6); no se exige *pull request* |
| Rechazo de remolques analizando el bloque real de remolques con `git interpret-trailers --parse` | `kaupamex-docs`: `.githooks/commit-msg`; Thyrox: `src/verify/commit_identity.py` (subcomando `trailers`, invocado por `.githooks/commit-msg`) | Adapta como candidata (G11) | La regla ya rige; su automatización exige cambiar `scripts/`, fuera del alcance de este estándar |
| `pre-push` que delega en un *script* de otro repositorio y rehúsa con 2 si no lo encuentra | `kaupamex-docs`: `.githooks/pre-push` | No adopta la delegación | Independencia: los hooks de ehangor son propios (`.githooks/`). Rehusar con 2 cuando no se puede medir ya lo hacen los hooks de ehangor si falta `uv` |
| Aviso tras `merge` por colisiones de identificadores (`post-merge`, no bloquea) | `kaupamex-docs`: `.githooks/post-merge` | No adopta | Los duplicados de identificadores ya los rechaza `check_requirements_model.py` en el `pre-push` |
| Ancho del mensaje medido en columnas; el hook avisa y no bloquea | Thyrox: `.githooks/commit-msg`, `src/verify/commit_message.py` | No adopta | En ehangor el formato bloquea: el incumplimiento de `46b897e` mostró qué pasa sin bloqueo. `check_commit_message.py` cuenta caracteres con `len()`; para mensajes en inglés coincide con las columnas |
| Identidad medida con `git var GIT_AUTHOR_IDENT` / `GIT_COMMITTER_IDENT` contra una identidad declarada, con salidas 0, 1 y 2 | Thyrox: `src/verify/commit_identity.py` | Adapta como candidata (G10) | Medir la identidad efectiva y no la configuración es correcto porque las variables de entorno prevalecen; la identidad declarada es la del §8, no un `.env` |
| Gate que detecta que la rama con trabajo quedó fuera del *push* | Thyrox: `src/verify/check_pushed_branch.py` | No adopta | El `pre-push` de ehangor ya exige que lo publicado sea el HEAD verificado |
| Confirmar por rutas (`git commit -- <ruta>`), no con `git add -A` | Thyrox: `rules/git.md` del directorio de configuración de agentes de la rama (leído como dato) | Adapta como directriz | En un árbol compartido, preparar rutas explícitas evita incluir trabajo ajeno |
| Rama de trabajo con nombre libre; *pull request* a `master` | Sphinx: `doc/internals/contributing.rst` | No adopta el nombre libre | ehangor nombra las ramas por tipo y responsabilidad (§2) |
| Evitar *push* forzado en la rama de una *pull request* | Sphinx: `doc/internals/contributing.rst` | Adopta | Ya prohibido; aquí sin excepciones |
| Integración por *squash merge* | Sphinx: `doc/internals/contributing.rst` | No adopta | Pierde los commits por responsabilidad y su autoría individual |
| Cambios dudosos o extensos por *pull request* revisada por otro desarrollador; triviales directos con las pruebas en verde | Sphinx: `doc/internals/organization.rst` | Adapta | La integración en `develop` exige las siete verificaciones y revisión del alcance; la promoción a `main` exige la aprobación del Responsable (P7) |
| Atribuir al autor original en el mensaje de commit | Sphinx: `doc/internals/organization.rst` | Adapta | En Git, el campo autor conserva la autoría; prohibido `--reset-author` (§8) |
| Versiones PEP 440 `major.minor.micro` | Sphinx: `doc/internals/release-process.rst` | Adapta | Solo para las etiquetas de versiones publicadas del producto (§11) |
