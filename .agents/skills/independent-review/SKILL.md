# independent-review

Auditar una configuración o una entrega con independencia de quien la produjo,
contrastando artefactos, código, pruebas, historial y evidencia; incluye la
verificación manager–worker del coordinador.

- Autoridad: [coordinación de agentes, §8](../../../doc/project-management/agent-coordination.rst)
  (ciclo de auditoría, clases de hallazgo) y
  [modelo de verificación](../../../doc/quality/verification-model.rst).
- Práctica de origen: auditorías de la 1.2.1 (método `--remerge-diff`, registro
  de ejecuciones §7), 1.4.1 (`audit`, QA141-01 a QA141-18) y 1.4.2 (auditores
  técnico y semántico, QA142-T y QA142-S).

## Propósito

Detectar defectos, afirmaciones sin sustento y pérdidas de información antes de
cualificar un resultado.

## Condiciones de uso

- `qa`: tras integrar (auditoría integral) o por lotes antes de integrar.
- `coordinator`: al recibir cada entrega de un agente (§84 de la 1.4.3).

## Procedimiento

1. Fijar el commit auditado (`git rev-parse`); trabajar en solo lectura sobre
   un *worktree* limpio de ese commit.
2. Comprobación manager–worker de una entrega: existencia de resultados;
   cobertura del alcance asignado; evidencia; coherencia con las autoridades;
   restricciones (`git diff --name-only <base>...<rama>` contra el
   `write_scope`); integridad (nada eliminado sin disposición); criterios de
   aceptación de la asignación.
3. Auditoría de integración: para cada fusión,
   `git show --remerge-diff --format= <merge> -- <archivo>`; para cada frente,
   `git diff <base> <punta>` y `git diff <punta> <integrada> -- <archivos>`,
   explicando cada ausencia.
4. Contrastar afirmaciones con la fuente: código con ruta y línea, registros
   JSON (recalcular métricas), referencias en su revisión. No usar el informe
   del agente como evidencia.
5. Ejecutar verificadores sobre el commit, no sobre el árbol de trabajo, y
   leer cada código de salida sin tuberías.
6. Registrar cada hallazgo: identificador `QA<instrucción>-…`, clase (§8),
   severidad, evidencia, propuesta. Una mejora opcional no es obligación de
   cierre.
7. Tras la corrección, verificación dirigida y nueva auditoría hasta reducir
   pendientes o demostrar un bloqueo real.

## Restricciones

- Quien produjo el trabajo no lo audita.
- No corregir en silencio lo auditado; no cambiar criterios para aprobar.
- Una comprobación de la fuente no prueba lo que publica el sitio: revisar el
  HTML cuando la forma importe.

## Evidencia

Commit auditado; órdenes y códigos de salida; lista de hallazgos con ruta y
línea; para manager–worker, constancia de los siete puntos del paso 2.

## Resultado esperado

Hallazgos clasificados y una propuesta de veredicto que el coordinador
reconcilia.
