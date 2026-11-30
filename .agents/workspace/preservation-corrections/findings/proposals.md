# Propuestas para autoridades del coordinador (no aplicadas)

Texto exacto sobre `356cb9b`. Motivo común: AP-06 (citas de `/tmp` a
artefactos propios ya conservados sin su ubicación conservada al lado).

## PC-1 — `doc/engineering/document-disposition.csv`, fila de `knowledge-base/research/search-and-retrieval-analysis.rst` (línea 295)

La vista `document-disposition.rst:2368` se genera desde esta fila; se
propone cambiar la fila y regenerar la vista.

- Texto actual:
  `"Referencias externas en `/tmp/ref141` y `/tmp/ref142` y evidencias en `/tmp/exp142/retrieval` no persistentes: la evidencia queda en rutas, líneas, commits y SHA-256"`
- Texto nuevo:
  `"Referencias externas en `/tmp/ref141` y `/tmp/ref142` y evidencias en `/tmp/exp142/retrieval` no persistentes: la evidencia queda en rutas, líneas, commits y SHA-256; desde la 1.4.3 los guiones y resultados propios de `/tmp/exp142/retrieval` se conservan en `.agents/workspace/search-and-retrieval-research/` y `.agents/workspace/transcript-full-text-search/`"`
- Comprobación: `inventory.tsv` da `PRESERVED_AS_EVIDENCE` a 10 archivos de
  `/tmp/exp142/retrieval` en esas dos carpetas (`gguf_meta.py`,
  `smolvectordb/harness*.cpp`, `minilm-gguf-meta.json`,
  `smolvectordb-evidence.json`, `run-asan.log`, `run-padded.log`,
  `fts_segments.py`, `fts-result.json`, `fts-evidence.json`).

## PC-2 — `doc/project-management/compliance-matrix.rst:8624`

- Texto actual (fragmento):
  `Los experimentos viven fuera del repositorio (``/tmp/exp142``) y solo su evidencia estructurada entra en ``doc/quality/experiments/```
- Texto nuevo:
  `Los experimentos viven fuera del repositorio (``/tmp/exp142``; desde la 1.4.3 sus medios propios se conservan por contenido en ``.agents/workspace/<actividad>/``, véase el :doc:`modelo de verificación, §9 </quality/verification-model>`) y solo su evidencia estructurada entra en ``doc/quality/experiments/``

## PC-3 — `doc/project-management/compliance-matrix.rst:9240`

- Texto actual (fragmento):
  `los guiones de los experimentos viven en ``/tmp/exp142`` con su SHA-256`
- Texto nuevo:
  `los guiones de los experimentos viven en ``/tmp/exp142`` con su SHA-256 (conservados desde la 1.4.3 en ``.agents/workspace/<actividad>/scripts/``, p. ej. ``asr-cpu-comparison/scripts/``)`

## Sin propuesta (con motivo)

- `compliance-matrix.rst:9344` y `execution-register.rst:550`: «los
  experimentos (``/tmp/exp142``) ocultos y restaurados» describe el
  procedimiento del clon limpio de la 1.4.2, no cita un artefacto; igual que
  las rutas de `closure-*-clean-clone.json`, que la auditoría ya excluyó.
- Índice *toctree* `doc/quality/index.rst` (P4): la tabla se puso en
  `doc/quality/verification-model.rst` §9 (autoridad de calidad que no es
  índice), por lo que no hace falta tocar el índice.

## Disposición documental

Ningún documento nuevo en `doc/`: no hace falta fila CSV ni entrada de
índice. Los cambios en `doc/` de esta rama (`750a173`) dejan la vista
`document-disposition.rst` como esté según el verificador; ver
«Verificaciones finales» en `findings/preservation-corrections.md`.
