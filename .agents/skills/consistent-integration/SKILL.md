# consistent-integration

Integrar la rama de un agente en la rama de trabajo de modo que cada commit de
la línea de integración sea una configuración semánticamente consistente:
productos, filas de disposición, índices y vistas en el mismo commit.

- Autoridad: [coordinación de agentes, §5](../../../doc/project-management/agent-coordination.rst)
  (correcciones de I141-124b y QA142-S-09/S-17) y §9 (cierre de ramas).
- Práctica de origen: integraciones de la 1.4.2; incidente I141-124b (vista
  regenerada en 18 commits en la 1.4.1; 13 de 20 commits intermedios sin pasar
  `docs` en la 1.4.2).

## Propósito

Evitar configuraciones intermedias que no pasan los gates y regeneraciones
repetidas de autoridades compartidas.

## Condiciones de uso

Solo el `coordinator`, al integrar una rama `ws/<task_id>` que añade, mueve o
retira documentos, o que entrega propuestas para autoridades transversales. Si
la rama no toca documentos ni autoridades compartidas, basta un
`merge --no-ff` ordinario (no usar el procedimiento de forma ceremonial, 1.4.3
§89).

## Procedimiento

1. Verificar la entrega antes de integrar (lista del §84 en
   `independent-review`): resultados, alcance, evidencia, `write_scope`
   respetado (`git diff --name-only <base>...ws/<task_id>`).
2. Desde la rama de trabajo con árbol limpio:
   `git merge --no-ff --no-commit ws/<task_id>`.
3. Aplicar en el mismo árbol las propuestas del agente
   (`.agents/workspace/<task_id>/findings/proposals.md`): filas de
   `doc/engineering/document-disposition.csv`, entradas de `index.rst`,
   autoridades transversales.
4. Regenerar una sola vez las vistas afectadas:
   `uv run python -m tools.documentation.document_disposition --data doc/engineering/document-disposition.csv --output doc/engineering/document-disposition.rst`.
5. Verificar el árbol integrado: `check_links`, `check_compliance`,
   `check_requirements_model` y la construcción Sphinx con `-W`, o los siete
   gates (`uv run python -m tools.verification.run_checks`).
6. Solo con código 0, `git commit` (asunto ≤50 caracteres; el *hook* valida).
   Si falla, corregir en el mismo árbol o `git merge --abort`.
7. Actualizar el manifiesto de la actividad (`integration.state`,
   `integration.commit`) en un commit propio del coordinador o en el mismo
   commit de fusión.
8. Cierre: `git merge-base --is-ancestor ws/<task_id> <rama-de-trabajo>`;
   retirar el *worktree*; `git branch -d ws/<task_id>`; registrar en el
   registro de ramas.

## Restricciones

- Ningún agente de un frente edita filas de disposición, índices ni vistas
  generadas en sus commits.
- No dejar para un commit posterior el índice, la disposición, las
  referencias o la vista de un documento integrado (1.4.3, §88).
- La unión automática de conflictos en tablas RST se revisa a mano (incidencia
  de RUN-1.4.1).

## Evidencia

Commit de fusión cuyo árbol pasa el gate `docs`; una sola regeneración de la
vista por punto de integración; ancestros comprobados.

## Resultado esperado

Una línea de integración en la que todo commit de fusión es verificable.
