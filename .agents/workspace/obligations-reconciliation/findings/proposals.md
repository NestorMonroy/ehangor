# Propuestas para la coordinación

Ninguna se ha aplicado. Cada una indica archivo, texto actual (o lugar),
texto nuevo y motivo.

## P-1. I141-124b: verificación de la 1.4.3 (no cierra el incumplimiento)

- Archivo: `doc/project-management/compliance-matrix.rst`, §5.3, registro
  I141-124b, columna «Verificación».
- Texto actual: termina en «… la acción preventiva de la coordinación de
  agentes, §5, se amplía con la int[egración en el mismo commit de fusión]…»
  (texto vigente sin cambios en `37adc62`).
- Texto nuevo (añadir al final, si la coordinación lo decide): «En la 1.4.3,
  ``integration-consistency`` aporta evidencia discriminante (sonda
  sintética: integración incompleta falla y completa pasa; línea de la
  1.4.2: 17 de 26 commits *first-parent* fallan) y la ejecución parcial
  sobre ``5d15513..37adc62`` da 2 de 12 commits con enlaces rotos
  (I143-88); la eficacia se evalúa en I143-91 con la línea completa al
  cierre.»
- Motivo: el encargo reserva a la coordinación la decisión sobre
  I141-124b; esta actividad no cambia su registro (identidad y evidencia
  histórica preservadas, §87).

## P-2. `verify_preserved.py` y el contrato del manifiesto (I143-29, I143-201)

- Archivo: `.agents/workspace/recovery-inventory/scripts/verify_preserved.py`.
- Lugar: `check_artifact` y `main`.
- Cambio propuesto: tratar como problema (no como traza) un artefacto sin
  `sha256` o un `artifacts` que no sea lista, y resolver `path` también
  relativo a la raíz del repositorio, como admite la coordinación de
  agentes, §19.5 («``path`` (relativa a la carpeta o al repositorio)»).
- Motivo: en `37adc62` el guion termina con `KeyError: 'sha256'` (código
  1) y da «no existe» para los 27 artefactos de `agent-roles-and-skills`;
  no distingue manifiestos válidos de inválidos (§201). Mientras tanto,
  `scripts/check_preserved_subset.py` de esta carpeta reproduce la
  comprobación sobre los artefactos con `sha256`.

## P-3. Manifiestos ausentes o incompletos (I143-29)

- Carpetas sin `manifest.json`: `thyrox-evaluation`,
  `semantic-document-identity`, `domain-and-requirements-independence`,
  `methodological-reconciliation`.
- Manifiestos sin `reproduction` ni `limitations`: `recovery-inventory`,
  `stakeholder-reconciliation`.
- `integration-consistency/manifest.json`: `artifacts` es un objeto y
  `reproduction`, `limitations` e `integration` son cadenas; la
  coordinación de agentes, §19.5, pide lista de artefactos con `path` y
  `sha256`, `reproduction` como lista de rutas e `integration` con `state`
  y `commit`.
- Motivo: coordinación de agentes, §19.5 (ocho campos obligatorios) y
  §19.7, paso 3 (manifiesto en el primer commit).

## P-4. Índice del espacio de trabajo desactualizado

- Archivo: `.agents/workspace/README.md`.
- Texto actual: «Estado común de integración: `PENDING_INTEGRATION` (rama
  `ws/knowledge-recovery`, pendiente de la coordinación).» y «Actividades
  de otras ramas, no presentes en este árbol: `agent-roles-and-skills/`
  (`ws/agent-roles-and-skills`) y `thyrox-evaluation/`
  (`ws/thyrox-evaluation`).»
- Texto nuevo: el estado de integración real (`ws/knowledge-recovery`
  integrada en `351a05d`) y las filas de las carpetas integradas después
  (`agent-roles-and-skills`, `thyrox-evaluation`,
  `semantic-document-identity`, `domain-and-requirements-independence`,
  `stakeholder-reconciliation`, `methodological-reconciliation`,
  `integration-consistency`, `architecture-revalidation`,
  `cross-authority-reconciliation` y esta).
- Motivo: en `37adc62` las diez actividades están integradas
  (`git log --first-parent 5d15513..37adc62`).

## P-5. Nombres con ordinal y versión dentro de una carpeta de actividad

- Archivos: `.agents/workspace/domain-and-requirements-independence/findings/0N-*.md`
  (`01-domain-reconciliation.md` … `05-proposals-for-other-authorities.md`;
  `03-results-of-1-4-2.md` lleva además la versión de una instrucción).
- Motivo: `.agents/context/common.md`, §3, pide nombres semánticos «nunca
  con el número de una instrucción ni con prefijos ordinales de lectura».
  Renombrarlos exige actualizar el `README.md` de esa carpeta y la
  evidencia de I143-175 de la matriz (cita `03-results-of-1-4-2.md`).

## P-6. Registro de la coordinación de la 1.4.3 (I143-80, I143-84, I143-86)

- Archivo: `doc/project-management/execution-register.rst`, RUN-1.4.3,
  campos «Coordinación» e «Incidencias» («Se completa durante la
  ejecución»).
- Contenido que falta para pasar esas filas a su veredicto: reparto y
  descomposición de las actividades, verificación de cada entrega antes
  de integrarla e incidencias (entre ellas I143-88: `7368367` corrigió sin
  declararlo tres enlaces rotos por `2d0082b`).

## P-7. Matriz al cierre

- Pasar a su veredicto las `PENDING` y `PARTIAL` con «Pendiente de la
  instrucción actual» cuando se integren la segunda pasada de
  preservación, la continuidad y las métricas, las auditorías, la
  configuración limpia, el cierre y la publicación; recomprobar las filas
  con «Evaluada sobre ``37adc62``» en la configuración publicada.
- I143-88: resolución («Abierto» → «Resuelto») solo con la acción
  preventiva aplicada y la línea de integración completa sin fallos.

## Filas de disposición e índices

Ningún documento nuevo en `doc/`: no hay filas CSV ni entradas de índice
que añadir. La vista `doc/engineering/document-disposition.rst` queda
desactualizada por esta rama (la matriz añade enlaces `:doc:` y los
Markdown de esta carpeta citan rutas de `doc/`); la regenera la
coordinación al integrar.
