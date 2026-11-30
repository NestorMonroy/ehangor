# Decisiones de la actividad y propuestas fuera del alcance

## Decisiones tomadas (dentro del alcance delegado)

1. **Nombres por responsabilidad** (tabla en `rename-table.tsv`). Evidencia:
   Inspeccionado (lectura de los cuatro documentos: encabezados de sección y
   metadatos). El candidato `current-execution-and-persistence` se descartó
   porque el documento también contiene la CLI y la configuración (§4) y la
   estrategia de pruebas (§5).
2. **El nombre no lleva el estado.** `target-architecture-and-evolution` y no
   `inherited-…` o `historical-…`: la clasificación de la arquitectura sigue
   citando su §10 como autoridad de la arquitectura objetivo (`PROPOSED`). El
   alcance heredado y el cierre se expresan en los metadatos (§141).
3. **Diagramas: prefijo del documento propietario**, como en los demás
   `diagrams/` (`behavior-models-*`, `domain-model-*`,
   `requirements-analysis-*`). Dos diagramas de `target-architecture-*`
   muestran el estado vigente (§2.2 y §16.2); el prefijo nombra el documento,
   no el estado.
4. **SVG sin regenerar**: el SVG incrusta la fuente y su SHA-256, no el nombre
   del archivo (`grep` de los prefijos antiguos en los 13 SVG: 0).
   `render_diagrams` sin `--force`: ningún SVG desactualizado; `check_diagrams`:
   34 fuentes, 0 problemas. Evidencia: Ejecutado.
5. **Etiquetas conservadas** sin alias nuevos (ver `residual-occurrences.md`, §1).
6. **CSV de disposición**: 30 filas pasan a `RENAME` con destino nuevo y la
   justificación anterior conservada tras la nota del renombrado; la fila del
   documento objetivo cambia su estado con la reclasificación. Las filas se
   sustituyeron registro a registro para no alterar las comillas del resto del
   CSV.
7. **Vocabulario (§140)**: las seis definiciones no cambian (DV-03 del
   diccionario reserva la redacción al Responsable); se añade una nota y una
   tabla que delimitan cada término a su realización en el código y remiten al
   concepto del diccionario. Rutas de código: Inspeccionado
   (`ehangor/jobs/job.py`, `job_kind.py`, `media_key.py`, `playlist_entry.py`,
   `download_options.py`).
8. **Reclasificación (§141)**: el texto original del estado se conserva
   literal en «Estado histórico»; nota con la población vigente y con los
   estados de la clasificación existente (ningún estado nuevo). Procedencia del
   predecesor: commit `fd20093` («Import queued-media-downloader as ehangor
   baseline») e inventario del predecesor, líneas 182-187. Población:
   Ejecutado (`check_requirements_model`: 43 UC, 41 especificaciones) e
   Inspeccionado (`use-case-model.rst`: 38 aceptados, 3 candidatos, 2
   retirados; versiones 3.0, 3.3 y 3.4 del modelo: 26, 30 y 38 aceptados).
9. **Regla N5** del estándar de gestión de la configuración: admitía `NN-` en
   `architecture/`; contradecía §133 tras el renombrado. Se reescribe con el
   texto anterior como historia.

## No renombrado (números que no son ordinales de lectura)

Juicio del censo de denominaciones (`configuration-management.rst`, §3), que
esta actividad no cambia: `adr-NNNN-*` y `uc-NN-*` (identidad), `*-e1`,
`*-e2`, `*-e3` (iteración), `t33-*`, `t42-*` (tarea), `*-f3e041a`,
`*-candidate-1`, `*-run2`, `predecessor-queue-d40f2d1.*` (ejecución o commit),
`closure-1-N-N-*` (evidencia de cierre), `*android-17*` (versión de
plataforma). Ningún directorio de `doc/` lleva número.

## Propuestas para otras autoridades (no aplicadas)

| Id | Propuesta | Autoridad |
|---|---|---|
| P-01 | Los títulos conservan «Diseño — Parte N»: es un ordinal de lectura en el título, y las citas «Parte 3, §16» están en ADR y en otros documentos. Decidir si se sustituyen por títulos de responsabilidad («Vocabulario de diseño», «Arquitectura vigente»…) y cómo se citan | Responsable; estándar RST |
| P-02 | `use-case-model.rst:1263`, `requirements-analysis.rst` (1127, 1689, 3112, 3217) y `iteration-plan-e3.rst:25` mencionan «26 casos de uso» como población; revisar si alguna se lee como población vigente | Agente `requirements`; coordinación (plan) |
| P-03 | ADR-0032 (decisión 1) y ADR-0034 citan 26 casos de uso; ya registrado en `multiplatform-organization-analysis.rst` (1132, 1468). Sin cambio de ADR | Responsable |
| P-04 | Textos de enlace con rutas del predecesor en la tabla de artefactos de `development-case.rst` | Coordinación |
| P-05 | El título del vocabulario dice «vocabulario del proyecto»; su responsabilidad es el vocabulario de diseño. ADR-0014 usa el mismo título | Responsable |
| P-06 | Las anotaciones de las fuentes PlantUML empiezan por «Parte N, §x»; siguen P-01 | Responsable |

## Archivos de la coordinación tocados

- `doc/architecture/index.rst`, `doc/analysis/index.rst`,
  `doc/knowledge-base/index.rst`: solo destinos de `toctree`/`:doc:`
  (la asignación pide actualizar `toctree` y `:doc:`).
- `doc/project-management/compliance-matrix.rst`: solo el destino de un
  `:doc:` (línea 1172); sin él la construcción con `-W` falla. Si la
  coordinación prefiere integrarlo ella, es la única línea a aplicar.
- `doc/engineering/document-disposition.csv` y su vista: delegados en
  exclusiva por la asignación.
