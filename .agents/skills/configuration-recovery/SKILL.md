# configuration-recovery

Recuperar la configuración vigente del repositorio y el estado del proyecto
antes de actuar, desde Git y las autoridades, no desde una conversación.

- Autoridad: [registro de ejecuciones, §2](../../../doc/project-management/execution-register.rst)
  (campo «Configuración inicial») y
  [coordinación de agentes, §4](../../../doc/project-management/agent-coordination.rst).
- Práctica de origen: «Configuración inicial» de RUN-1.4.2 (rama activa, SHA
  de `develop`, `main` y sus remotas, árbol limpio, *stash*, *worktrees*,
  ramas, remoto, *hooks*, identidad del último commit).

## Propósito

Saber sobre qué configuración se trabaja y qué estado tiene el proyecto, para no
repetir trabajo ni partir de un supuesto.

## Condiciones de uso

Al iniciar una ejecución, una asignación o la recuperación de una actividad
interrumpida; antes de integrar o publicar.

## Procedimiento

1. Configuración Git (cada orden por separado, leyendo su código de salida):

   ```bash
   git status --short --branch
   git stash list
   git worktree list
   git branch -a
   git rev-parse HEAD develop origin/develop main origin/main
   git remote -v
   git config --get core.hooksPath          # debe ser .githooks
   git log -1 --format='%an <%ae>%n%cn <%ce>'
   ```

2. Si `core.hooksPath` no es `.githooks`:
   `uv run python -m tools.repository.git_hooks install`.
3. Rama de partida de la asignación: comprobar que existe y anotar su SHA; crear
   el *worktree*: `git worktree add <ruta> -b ws/<task_id> <rama-de-partida>`.
4. Estado del proyecto, por este orden y solo lo necesario: última entrada del
   registro de ejecuciones; frontera del plan de continuidad; manifiestos de
   `.agents/workspace/*/manifest.json` relacionados con la asignación; filas de
   la matriz de cumplimiento de las obligaciones asignadas.
5. Trabajo pendiente de integración: `git branch --no-merged <rama-de-trabajo>`
   y, para cada rama de agente,
   `git merge-base --is-ancestor <rama> <rama-de-trabajo>` (código 0 = integrada).
6. Registrar lo obtenido en el manifiesto (`git`) o en los hallazgos.

## Restricciones

- No deducir el estado de un resumen conversacional (§39 de la 1.4.3).
- No modificar nada antes de registrar la configuración inicial.
- No ocultar códigos de salida con tuberías (`set -o pipefail`).
- No tocar `develop` ni `main` ni *worktrees* ajenos.

## Evidencia

SHA de cada referencia, estado del árbol y del *stash*, lista de *worktrees* y
ramas, valor de `core.hooksPath` e identidad del último commit, con la fecha de
consulta.

## Resultado esperado

Una configuración inicial identificada y anotada, y la lista de lo que ya está
hecho, pendiente o bloqueado según las autoridades.
