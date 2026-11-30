# Propuestas para otras autoridades (no aplicadas)

Texto exacto donde procede. Ninguna se aplicó en esta rama.

## PR-01 — CSV de disposición: títulos de los documentos de diseño (coordinación)

Archivo: `doc/engineering/document-disposition.csv` (y su vista generada
`document-disposition.rst`). Columna del título, filas 41 a 44:

| Fila (ruta) | Texto actual | Texto nuevo |
|---|---|---|
| `architecture/design-vocabulary.rst` | `Diseño — Parte 0: vocabulario del proyecto` | `Vocabulario de diseño` |
| `architecture/current-architecture.rst` | `"Diseño — Parte 1: arquitectura, dominio y ciclo de vida"` | `"Arquitectura vigente: componentes, dominio y ciclo de vida"` |
| `architecture/current-flows-persistence-and-operations.rst` | `"Diseño — Parte 2: flujos, persistencia y operación"` | `"Flujos, persistencia y operación vigentes"` |
| `architecture/target-architecture-and-evolution.rst` | `"Diseño — Parte 3: arquitectura objetivo, contratos públicos y evolución multiplataforma"` | `"Arquitectura objetivo, contratos públicos y evolución multiplataforma"` |

Motivo: P-01 aplicado (commit «Give the design documents semantic titles»).
Ningún verificador compara esa columna con el título del documento
(`tools/documentation/document_disposition.py` no lee títulos), así que los
gates pasan sin el cambio; la vista quedaría con el título anterior.

## PR-02 — Análisis de requisitos: fecha de las guías de Apple (agente `requirements`)

Archivo: `doc/requirements/requirements-analysis.rst`, tabla de fuentes, fila
«Apple, App Review Guidelines 5.2.3», última celda.

- Texto actual: `La página no muestra fecha de versión`
- Texto nuevo: `La página muestra «Last Updated: October 16, 2026» (consulta del 2026-11-30, multiplataforma §17.2)`

Motivo: MP-26.

## PR-03 — Lista de riesgos (coordinación; identificador reservado por ella)

Archivo: `doc/project-management/risk-list.rst`.

1. R-34, al final de la descripción, añadir: `**1.4.3 (2026-11-30):** guía 5.2.3 vigente consultada («Last Updated: October 16, 2026»), texto literal en el análisis multiplataforma, §17.2; la restricción es de canal y de autorización de la fuente, no nominal de yt-dlp.`
2. Riesgo nuevo candidato (número que reserve la coordinación): `La separación de licencia de ADR-0007 se apoya en invocar ffmpeg como programa externo; en una plataforma sin procesos (iOS) FFmpeg solo podría enlazarse, lo que obliga a revisar el cumplimiento de la LGPL y la adecuación comercial (ADR-0038). Fuente: multiplataforma, MP-27. Estado: sin cualificar.`

## PR-04 — ADR-0029: tabla de estado (Responsable; decisión R-A4)

Archivo: `doc/architecture/decisions/adr-0029-process-tree-termination-on-windows.rst`,
fila «Validación en ejecución sobre Windows».

- Texto actual: `**PENDIENTE**: experimento de T33 y pruebas ``windows``, en la campaña final (…)`
- Texto propuesto (si el Responsable decide la alternativa a de R-A4): `**EJECUTADA EN EL PREDECESOR** (T42, candidato ``5f30151``: ``pytest -m windows`` 16 pasadas y escenarios ``job_object`` de T33 sin procesos vivos; segunda ejecución de T33 en ``f3e041a``); pendiente de repetirse con ehangor en la campaña de Windows`

Esta actividad solo añadió la nota de una línea de revalidación.

## PR-05 — ADR-0021: campaña única (Responsable; decisión R-A3)

Alternativa a de R-A3, campo nuevo tras `:Fecha:`:
`:Nota: la decisión 4 («al cerrar cada iteración») se sustituyó por una campaña única de validación en Windows tras implementar todos los escenarios (:ref:`plan de E2, §7 <project-management-iteration-plan-e2-7-campana-final-de-validacion-en-windows>`).`

## PR-06 — Población de casos de uso fuera de arquitectura (P-02; agente `requirements` y coordinación)

Sin cambio desde la propuesta P-02 de `semantic-document-identity`, comprobada
el 2026-11-30: `use-case-model.rst:1263` («los 26 casos de uso», dos veces),
`requirements-analysis.rst` (1127, 1689, 3112, 3217) y
`iteration-plan-e3.rst:25`. Dentro de `doc/architecture/` las menciones ya
estaban anotadas (arquitectura objetivo, nota de reclasificación y notas en
§1, §5.1 y §12) y las de ADR-0032 y ADR-0034 quedan anotadas en la auditoría
del índice de decisiones (P-03).

## PR-07 — Matriz de cumplimiento y registro de ejecuciones (coordinación)

Obligaciones de la 1.4.3 cubiertas por esta entrega, para que la
coordinación decida su estado tras verificar: §142, §143 (clasificación, §5),
§144 a §152 (índice de decisiones y `findings/adr-audit.md`), §153 a §156
(inventario de mecanismos, §16), §170 a §174 (multiplataforma, §17), §111
(componentes existentes con su ámbito: inventario §16.1), §112 y §173
(modalidades: multiplataforma §17.5), §121 y §122 (§17.5), §221 (criterio de
aceptación de arquitectura).

## Estado de las propuestas recibidas de otros frentes

| Id | Origen | Estado en esta rama |
|---|---|---|
| P-01 | `semantic-document-identity` | Aplicada: títulos semánticos, campo «Designación anterior» y tabla de equivalencias en `doc/architecture/index.rst`; ADR sin cambios por esta causa |
| P-02 | `semantic-document-identity` | Fuera de alcance: PR-06 |
| P-03 | `semantic-document-identity` | Aplicada en la auditoría del índice de decisiones (párrafo «Población de casos de uso»); texto de ADR-0032 y ADR-0034 sin cambios |
| P-05 | `semantic-document-identity` | Cubierta por P-01: el título es «Vocabulario de diseño». El texto de enlace «00-vocabulary.md» de ADR-0014 es histórico y no se cambia |
| P-06 | `semantic-document-identity` | Cubierta por la tabla de equivalencias: las anotaciones «Parte N, §x» de las fuentes PlantUML siguen resolviendo; sin regenerar diagramas |
| P-04 | `methodological-reconciliation` | Verificada y completada: el estado ya estaba reclasificado (§141); se añade el párrafo «Revalidación (1.4.3, ADR-0041)» en la arquitectura objetivo. Coherente con ADR-0041 y con la auditoría (ADR-0032 y ADR-0034 en `REVALIDATE`) |
