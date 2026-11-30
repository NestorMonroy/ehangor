# publication

Cerrar una ejecución: candidata verificada, evidencia de cierre, clon limpio,
registro de la ejecución y publicación cuando la instrucción la delega.

- Autoridades: [modelo de verificación, §9](../../../doc/quality/verification-model.rst)
  (registro de cierre y clon limpio);
  [registro de ejecuciones](../../../doc/project-management/execution-register.rst)
  (§2 campos, §3 identidad de configuraciones y evidencia posterior);
  [Git, ramas, commits y hooks](../../../doc/standards/git-branches-commits-and-hooks.rst).
- Práctica de origen: cierres de RUN-1.4.1 y RUN-1.4.2 (candidata,
  `closure-<versión>-checks.json`, `closure-<versión>-clean-clone.json`, commit
  de evidencia, publicación).

## Propósito

Que lo publicado sea exactamente lo verificado y que su identidad y evidencia
queden registradas.

## Condiciones de uso

Solo el `coordinator`, al cerrar una ejecución y únicamente si la instrucción
delega la publicación. Los agentes de un frente nunca publican.

## Procedimiento

1. Árbol limpio en la candidata: `git status --short` vacío.
2. `uv run python -m tools.verification.run_checks --record doc/quality/experiments/closure-<versión>-checks.json`
   (siete gates con código 0; `worktree_clean` verdadero).
3. Clon limpio de la candidata en un directorio nuevo, con las referencias
   externas ocultas: `uv sync`, `ehangor --version`, *hooks* `install` y
   `check`, `scripts.acquire_ffmpeg`, siete gates; registrar en
   `closure-<versión>-clean-clone.json`.
4. Commit de evidencia (solo registros y su fila de disposición); clasificar el
   cambio según el registro de ejecuciones, §3.
5. Completar la entrada `RUN-<versión>` del registro de ejecuciones y la
   frontera en el plan de continuidad.
6. Publicar con `git push` solo si está delegado; el *hook* `pre-push` verifica
   mensajes, HEAD, árbol limpio y `run_checks`.

## Restricciones

- Sin `--no-verify`, *force*, *tags* ni reescritura.
- Un cambio posterior a la candidata exige las verificaciones que fija el
  registro de ejecuciones, §3.
- No declarar ausencia de pérdida de información por gates verdes (1.4.3,
  §20).

## Evidencia

Los dos registros JSON versionados; SHA de candidata y publicada; entrada del
registro de ejecuciones.

## Resultado esperado

Una configuración publicada idéntica a la verificada, con su evidencia y su
frontera de continuación.
