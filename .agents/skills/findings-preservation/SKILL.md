# findings-preservation

Guardar los hallazgos durante la ejecución, por hito, en la carpeta de la
actividad del Persistent Agent Workspace, de modo que sobrevivan a la sesión.

- Autoridad: [coordinación de agentes](../../../doc/project-management/agent-coordination.rst)
  (§7, persistencia de hallazgos; sección del Persistent Agent Workspace) y
  `.agents/context/common.md` §6.
- Práctica de origen: hallazgos por agente de la 1.4.0 a la 1.4.2, entonces
  fuera del repositorio; desde la 1.4.3, versionados en
  `.agents/workspace/<task_id>/findings/`.

## Propósito

Que una actividad interrumpida pueda continuar sin repetir la investigación:
qué se examinó, comprobó y descartó, qué falta, qué evidencia existe, qué
restricciones siguen y qué autoridad debe actualizarse (§81).

## Condiciones de uso

Durante toda asignación; obligatoriamente tras cada hito y antes de terminar,
compactar contexto, cambiar de estrategia, esperar una dependencia o
reasignarse.

## Procedimiento

1. Si no existe, crear `.agents/workspace/<task_id>/` con `README.md`,
   `manifest.json` y `findings/` (solo lo que la actividad use).
2. Comprobar que nada de lo que se guardará queda ignorado:
   `git check-ignore -v <ruta>` (código 1 = no ignorado). `.gitignore` ignora
   sin ancla `state/` y `config.toml`: no usar esos nombres dentro de la
   carpeta.
3. Registrar cada hallazgo significativo con: referencia, revisión, ubicación
   (ruta:línea), símbolo, descripción, nivel de evidencia, restricción,
   aplicabilidad, necesidad relacionada, cobertura, disposición y autoridad de
   destino (common.md §6). Separar hechos comprobados de inferencias.
4. Mantener una sección «Frontera» actualizada: hecho, pendiente, bloqueos,
   cómo continuar.
5. Las propuestas para autoridades fuera del `write_scope` van en
   `findings/proposals.md` como texto exacto (archivo, texto actual, texto
   nuevo, motivo).
6. Commit del hito en la rama propia (`ws/<task_id>`), con mensaje conforme al
   *hook*.
7. Actualizar en `manifest.json` `artifacts`, `evidence`, `limitations` e
   `integration`.

## Restricciones

- No escribir informes narrativos ni razonamientos extensos: resultados,
  fuentes, decisiones y pendientes.
- No copiar investigaciones canónicas de `doc/knowledge-base/`: referenciarlas.
- No guardar credenciales, cookies, tokens, datos privados, conversaciones ni
  razonamientos internos; no versionar entornos, pesos, cachés ni builds.
- Un hallazgo significativo no queda en un directorio ignorado ni solo en
  `/tmp`.

## Evidencia

Un commit por hito en `ws/<task_id>` que modifica
`.agents/workspace/<task_id>/findings/`.

## Resultado esperado

Una carpeta de actividad desde la que otro agente recupera el estado con
`assignment.md` (o el encargo), la «Frontera» y `git log`.
