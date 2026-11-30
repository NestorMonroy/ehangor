# Propuestas que quedan fuera de esta actividad

Ninguna está aplicada. Cada una indica autoridad, texto y quién decide.

## Responsable

- **R-1. Visión, §8, enumeración de la dirección** (de SH-A-2). Texto actual:
  `—obtención, reproducción, organización, transcripción, …—`. Propuesto:
  `—obtención, importación de contenido existente, reproducción, consumo multilingüe, organización, transcripción, …—`.
  Cambia la dirección del producto: decide el Responsable. La nota de estado
  del §8 ya registra el hecho sin cambiar la enumeración.
- **R-2. Necesidades de importación e interoperabilidad** (de
  `stakeholder-reconciliation`, B-1 y B-2): reserva de identificador
  (siguiente libre NEED-14) por la coordinación y aceptación del contrato; la
  pregunta de si B-2 cabe en NEED-06 es del Responsable. Relacionada:
  la tensión registrada en capacidades §10 (DR-P-03).
- **R-3. Decisiones del Responsable listadas por los frentes y no
  aplicables aquí:** SH-07 como interesado; SH-03/SH-04 como personas
  distintas; F-1 (actor User); D141-01; DV-18; T-03 (IN-04); Q19 a Q21 y
  las restricciones de Q9, Q11 y Q13; D141-05.

## 1.5.0 (agente de requisitos)

- **R-4. Residuo de MR-P-07:** la clasificación de requisitos §6 no buscó
  Whisper, Moonshine, Qwen3-ASR ni LLM. Búsqueda propia: ninguna aparición en
  BR, FR, SUP, BReq, StReq ni casos de uso; «modelo de lenguaje» aparece en
  UC-35 (`:Significativo para la arquitectura:` y precondición, líneas 11 y
  26) y en el modelo de casos de uso (línea 309). Decidir si es una categoría
  de recurso legítima o una tecnología usada como definición, y añadirla al
  inventario §6 si procede.
- **R-5.** DR-P-04 (reglas candidatas y DV-19) y F-2/F-3 de
  `stakeholder-reconciliation`, sin cambios.

## Coordinación

- **C-1. Vista generada de disposición.** Regenerar una vez al integrar:
  `uv run python -m tools.documentation.document_disposition --data doc/engineering/document-disposition.csv --output doc/engineering/document-disposition.rst`.
  El CSV no cambia (ningún documento nuevo ni renombrado).
- **C-2. Índice del espacio de trabajo** (`.agents/workspace/README.md`):
  añadir la fila de esta actividad con su disposición tras integrar
  (`PENDING_INTEGRATION` hasta entonces; autoridades de destino: las de
  `manifest.json`, `target_authorities`).
- **C-3. Registro de ejecuciones** (RUN-1.4.3): mencionar esta actividad, la
  tabla de `reconciliation.md` y R-59 a R-62 como identificadores asignados.
- **C-4. Convención de nombres de guiones Python** (observación, sin
  decisión): `common.md` §3 pide *kebab-case* para archivos propios, pero los
  guiones nuevos de `recovery-inventory/scripts/` (`compare_fts.py`,
  `verify_preserved.py`) usan guion bajo. Esta actividad usa
  `origin-map.py`. Fijar si los `.py` siguen la convención de módulos de
  Python o la del contexto común.
- **C-5. Lo no aplicado de los frentes y fuera del encargo:** P-01, P-06,
  P-07, P-08 de `agent-roles-and-skills`; P7–P9 de `thyrox-evaluation`;
  G-1 a G-4 de `stakeholder-reconciliation`; P-01 a P-04, P-08 y P-09 de
  `methodological-reconciliation`; propuestas 1, 2, 5 a 8 de
  `knowledge-recovery`. No se comprobó si ya están aplicadas.
