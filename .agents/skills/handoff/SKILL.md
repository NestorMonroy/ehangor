# handoff

Transferir una actividad a otra sesión o agente, o recuperar una actividad
interrumpida, a partir de su estado persistente y no de una conversación.

- Autoridad: [coordinación de agentes](../../../doc/project-management/agent-coordination.rst)
  (§7 frontera recuperable y agente en espera; secciones de Compact, Checkpoint
  y Handoff y de recuperación de agentes interrumpidos).
- Práctica de origen: agente de auditoría de la 1.3.0 que quedó en espera y
  cuyo alcance cubrió la auditoría integral (§7); agotamiento de presupuesto
  tratado como no veredicto (§7).

## Propósito

Que terminar una sesión no pierda trabajo ni obligue a repetirlo (1.4.3, §40,
§85).

## Condiciones de uso

- Quien entrega: antes de terminar, reasignarse, compactar contexto o esperar
  una dependencia.
- Quien recibe (o el coordinador): al reanudar o reasignar una actividad.

## Procedimiento

Entregar:

1. Actualizar la «Frontera» de los hallazgos: qué se realizó, qué evidencia
   existe y dónde (rutas, commits), qué falta, qué restricciones siguen
   vigentes, cómo continuar.
2. Commit en `ws/<task_id>` (los productos de trabajo se conservan en sus
   archivos; la frontera no los sustituye por un resumen).
3. Actualizar `manifest.json` (`integration`, `recovery`).

Recuperar:

1. Leer `common.md`, el rol, `assignment.md` (o el encargo) y la «Frontera».
2. `git log` y `git status` del *worktree* `ws/<task_id>`; si el *worktree* ya
   no existe, `git worktree add <ruta> ws/<task_id>`.
3. Conservar los cambios sin commit del agente interrumpido: commit propio en su
   rama con un mensaje que lo declare, antes de continuar.
4. Identificar trabajo restante sin repetir lo ya examinado; reanudar el agente
   con su identidad o reasignar con un encargo nuevo que cite la carpeta.
5. Si el agente esperaba una autorización: identificar la operación, comprobar
   si ya está autorizada o es una restricción real, resolver dentro de la
   autoridad o elevar al Responsable.

## Restricciones

- No declarar perdido el trabajo porque terminó una sesión (§85).
- No eludir controles de permisos para desbloquear.
- La frontera de la actividad no sustituye la del proyecto: esa vive en el plan
  de continuidad y la escribe el coordinador.

## Evidencia

Commit de frontera en `ws/<task_id>`; en la recuperación, la referencia al
commit desde el que se continuó.

## Resultado esperado

Una actividad que otro agente continúa desde su último hito persistido.
