# Gestión de configuración documental

- **Responsabilidad:** fijar cómo se identifican, revisan, aprueban, cambian, sustituyen y retiran los productos de trabajo de ehangor, separar los documentos canónicos de los registros históricos y establecer el estándar de nombres.
- **Estado:** propuesta normativa de la instrucción ehangor 1.1.1 (§51 a §59), 2026-11-27. Rige desde su aprobación por el Responsable; hasta entonces orienta el trabajo y no autoriza renombrados ni movimientos.
- **Fuentes:** PMBOK 8 para línea base, plan de gestión de configuración y control de cambios ([integración de marcos, §13](../knowledge-base/methodology/framework-integration.md#13-pmbok-8-configuración-cambios-conocimiento-y-cierre-111-27)); BABOK v3, 5.2 a 5.5 ([§12](../knowledge-base/methodology/framework-integration.md#12-babok-v3-ciclo-de-vida-de-los-requisitos-111-26)); la clasificación vigente frente a histórico de la referencia metodológica ([análisis de kaupamex-docs](../knowledge-base/research/kaupamex-analysis.md)); el registro de cambios de Sphinx ([análisis de Sphinx, §6](../knowledge-base/research/sphinx-analysis.md#6-registro-de-cambios-changesrst-frente-a-docchanges-42)). **Las reglas de nombres de este documento son convenciones de ehangor**: PMBOK 8 no establece reglas de nombres de archivos.

## 1. Identidad persistente (§51)

La identidad de un producto de trabajo la fija su **responsabilidad**, no la instrucción durante la cual se creó o cambió. Las versiones 1.0.0, 1.1.0 y 1.1.1 identifican **instrucciones operativas**: solicitudes de cambio del Responsable. No identifican versiones del producto, de los requisitos ni de un documento, fases, *releases* ni líneas base.

## 2. Ciclos de vida (§52)

| Ciclo | Qué identifica | Estados o transiciones | Identidad | Relación con los demás |
|---|---|---|---|---|
| 1. Producto | ehangor y lo que se entrega | Versión del paquete (`0.1.0`), publicaciones (ninguna) | Nombre y versión del producto | Lo cambian los proyectos |
| 2. Proyecto | El esfuerzo que cambia el producto | Etapa de análisis; iteraciones E1, E2, E3 ([gobierno](../project-management/governance.md)) | Iteración | Ejecuta solicitudes de cambio |
| 3. Metodológico | Cómo se trabaja | Propuesta → aprobada → vigente → sustituida | Documento metodológico | Gobierna a los ciclos 4, 5 y 6 |
| 4. Producto de trabajo | Cada documento o artefacto | Borrador → en revisión → aprobado → sustituido o retirado | Ruta estable más etiqueta | Puede contener requisitos (ciclo 5) |
| 5. Requisitos | Cada requisito con identificador | Estados de su catálogo (`proposed`, `accepted`, `retired`…) | `UC-NN`, `BR-NN`, `FR-…` | Su catálogo es un producto de trabajo |
| 6. Ejecución operativa | La ejecución de una instrucción | Recibida → en ejecución → publicada → cerrada | Versión de la instrucción | Cambia productos de trabajo; deja evidencia y, si procede, un registro histórico |
| 7. Evidencia | Lo que demuestra un hecho | Producida → versionada → citada; o temporal → descartada | Ruta del registro y su fecha o ejecución | Respalda estados de los ciclos 4 y 5 |

Ninguna transición de un ciclo implica la de otro: publicar una ejecución (6) no aprueba un documento (4); aprobar un catálogo (4) no acepta cada requisito (5).

## 3. Censo de denominaciones (§53)

Población: las 101 rutas versionadas cuyo nombre contiene una versión, una fecha, un identificador de sesión, de iteración o de tarea, un *hash*, un ordinal o un sufijo temporal, el 2026-11-27 (`git ls-files` y búsqueda por patrón; los falsos positivos se descartaron a mano).

| Clase | Rutas | Responsabilidad semántica | Juicio |
|---|---|---|---|
| Identificador de producto de trabajo | 38 ADR (`adr-0001-…` a `adr-0038-…`); 41 especificaciones de UC (`uc-01-…` a `uc-43-…`; los identificadores retirados no tienen archivo) | El número **es** la identidad de la decisión o del caso de uso; el resto del nombre la describe | Legítimo |
| Ordinal de lectura | `architecture/00-vocabulary.md` a `03-target-architecture-and-evolution.md` (4) | Orden de las partes del diseño | Legítimo mientras las partes no cambien de orden; un ordinal no es identidad |
| Iteración | `iteration-plan-e1.md`, `-e2.md`, `-e3.md`, `evaluation-guide-e1.md` (4) | Un plan por iteración: la iteración forma parte de la responsabilidad | Legítimo |
| Tarea | `t42-results.md`, `quality/experiments/t33-linux-results.json` y `t33-process-tree-termination.md` (3) | Resultados de una tarea concreta: registro de evidencia | Legítimo |
| Ejecución o *commit* | `t33-windows-results-f3e041a.json`, `t33-windows-results-candidate-1.json`; `tests/job_storage/fixtures/predecessor-queue-d40f2d1.sqlite3` y sus archivos `-shm` y `-wal` (5) | Evidencia de una ejecución o de una procedencia concreta | Legítimo |
| Migración | `ehangor/job_storage/migrations/0001_…` a `0004_…` (4) | El mecanismo de migraciones exige el orden | Legítimo y obligatorio |
| Versión de instrucción | `succession/report-1-1-0.md` | Registro histórico de la ejecución de la 1.1.0 | Legítimo como registro (§5) |
| Sufijo temporal | `succession/final-report.md` | Registro histórico de la ejecución de la 1.0.0; «final» se refiere a la transición, no a una versión | Ambiguo: no dice de qué ejecución es. Disposición `DEFER` (§5) |
| Versión de instrucción en un documento vigente | Ninguna desde que `succession/compliance-1-0-0.md` pasó a `compliance-matrix.md` | — | Era una infracción; corregida |

**Falsos positivos descartados:** `uc-31-retrieve-new-content.md` («new» es contenido del dominio) y `playlist_output_template.py` y su prueba («temp» forma parte de *template*). No hay nombres con fechas ni con identificadores de sesión.

## 4. Documentos canónicos (§54)

Un documento canónico es la autoridad vigente de una responsabilidad. Conserva su nombre mientras conserve su responsabilidad, y sus revisiones son commits del mismo archivo. Ejemplos actuales: `business-requirements.md`, `functional-requirements.md`, `domain-model.md`, `traceability.md`, `verification-model.md`, `continuity-plan.md`, `compliance-matrix.md`, `applicability-matrix.md`.

**Prohibido:** crear sucesiones por instrucción (`functional-requirements-1-1-1.md`), por fecha o con sufijos temporales. Si una instrucción cambia un documento canónico, lo cambia en su sitio y deja constancia en su estado o en su historial.

## 5. Registros históricos (§55 y §56)

Un registro histórico documenta un hecho cerrado: un resultado experimental, la ejecución de una instrucción, un cierre, una evidencia de verificación o una publicación. Puede llevar en su nombre la ejecución, la versión, la fecha o el hito que lo identifica. **No es autoridad del estado vigente** y no se borra porque su nombre contenga una versión. Declara su naturaleza en su cabecera y remite a las autoridades vigentes.

Discriminador: **¿el documento sobrevive a la ejecución que lo produjo?** Si sí, es canónico y no lleva la ejecución en su nombre; si no, es un registro histórico.

| Documento | Responsabilidad | Autoridad | Naturaleza | Contenido duplicado | Referencias entrantes | Condición de mantenimiento |
|---|---|---|---|---|---|---|
| `compliance-matrix.md` (antes `succession/compliance-1-0-0.md`) | Cumplimiento de todas las instrucciones por obligación | Única del cumplimiento | Canónica | Ninguno: la vista por ámbitos se genera | Plan de continuidad, informes históricos, trazabilidad | Se actualiza en cada instrucción; el verificador la comprueba |
| `succession/report-1-1-0.md` | Ejecución de la 1.1.0 | Ninguna vigente | Histórica | Sus cifras del cumplimiento, válidas para su fecha | Índice de sucesión | Inmutable salvo enlaces rotos por movimientos |
| `succession/final-report.md` | Ejecución de la 1.0.0 | Ninguna vigente | Histórica | Ídem | Índice de sucesión, plan de continuidad | Ídem. Su nombre no dice de qué ejecución es; renombrarlo a un nombre con la ejecución exige actualizar sus referencias y queda para la reorganización ([disposición](../engineering/document-disposition.md)) |

**En la 1.1.1 no se crean** `compliance-1-1-1.md` ni `report-1-1-1.md`. El cierre de esta instrucción se registra en la matriz de cumplimiento (obligaciones `I111-…`) y en la evidencia de cierre ([política de evidencia](../quality/verification-model.md#9-política-de-evidencia)); su informe es la respuesta final de la ejecución, que no se versiona como autoridad.

## 6. Criterios de gestión de configuración (§57)

Git es el mecanismo de control de versiones. **No sustituye** los estados de aprobación ni la gestión de cambios: un commit publicado prueba que un contenido existió en una fecha, no que se aprobó.

| Aspecto | Criterio |
|---|---|
| Identificación | Elemento de configuración: todo documento canónico, código, prueba, manifiesto y dato versionado. Se identifica por su ruta estable; los requisitos y decisiones, además, por su identificador |
| Revisión | Cada cambio es un commit con mensaje que explica el porqué; un cambio por responsabilidad (§62 de la instrucción; [estrategia documental](../engineering/documentation-strategy.md#16-separación-de-cambios-111-62)) |
| Estado | Lo declara el propio artefacto (cabecera del documento o columna del catálogo) con un vocabulario fijo; el estado no se infiere del historial |
| Autoridad | Una sola por responsabilidad; las vistas derivadas se generan y el verificador rechaza la copia manual |
| Aprobación | Decisión del Responsable registrada en el artefacto o en el registro de decisiones (`D-n`); BABOK 5.5 |
| Cambio | Toda modificación de un elemento aprobado se origina en una solicitud de cambio (`S-n`) con análisis de impacto; BABOK 5.4 |
| Sustitución | El sucesor se nombra en el sustituido, con fecha, motivo y forma de medir que la sustitución se completó; **el sucesor no se crea «al lado» con otra versión en el nombre**: si la responsabilidad es la misma, se cambia el mismo archivo |
| Retirada | El elemento conserva su identificador y pasa a un estado de retirado con su motivo (como las reglas de «4. Reglas retiradas»); un identificador retirado no se reutiliza |
| Línea base | Un commit **más** la aprobación registrada de los elementos que la componen (PMBOK 8: versión aprobada que solo cambia por control de cambios formal) |
| Historial | Git para el detalle; el estado y la cabecera para lo que un lector necesita sin abrir el historial |
| Auditoría | Verificadores ejecutables (modelo de requisitos, construcción documental, clon limpio) y la matriz de cumplimiento |
| Trazabilidad | Relaciones declaradas y verificadas ([relaciones semánticas](../knowledge-base/traceability/semantic-relations.md)) |

## 7. Metadatos (§58)

ehangor ya escribe sus metadatos como una lista al principio de cada documento (`- **Responsabilidad:**`, `- **Estado:**`, `- **Fuentes:**`…). **Se conserva esa forma** mientras el formato sea Markdown; en reStructuredText se escribirá como lista de campos de docutils al principio del documento (`:Responsabilidad:`), que docutils interpreta como metadatos sin dependencias nuevas. No se impone YAML: ni la construcción ni el verificador lo leen hoy, y añadirlo crearía un segundo lugar para el mismo dato.

| Metadato | Canónico | Registro histórico | Evidencia | Fila de catálogo |
|---|---|---|---|---|
| Identificador | Ruta; etiqueta en RST | Ruta | Ruta | Identificador (`UC-NN`…) |
| Título | Sí | Sí | Sí | Nombre |
| Responsabilidad | Obligatoria | Obligatoria | Qué demuestra | Descripción |
| Estado | Obligatorio | «Registro histórico» y su fecha | Fecha y ejecución | Columna de estado |
| Autoridad | Si comparte área con otros | Las autoridades vigentes a las que remite | — | El catálogo |
| Procedencia y fuentes | Si deriva de fuentes | Instrucción y commit | Orden, entorno y versiones | Origen |
| Relaciones | Si las tiene | — | Lo que respalda | Columnas de relación |
| Criterios | Si define aceptación | — | — | Criterio |
| Evidencia | Si declara hechos verificados | La propia | — | Enlace |
| Condiciones de actualización | Obligatorio si se genera o se verifica | «No se actualiza» | «No se actualiza» | — |

No se introduce un sistema nuevo de identificadores globales: las rutas y los identificadores de catálogo ya existentes bastan.

## 8. Estándar de nombres (§59)

Reglas comprobables, para documentos propios de `docs/source/` (en la estructura objetivo, `doc/`):

| Regla | Comprobación | Excepciones justificadas |
|---|---|---|
| N1. *kebab-case* en minúsculas ASCII, extensión del formato | Expresión `^[a-z0-9]+(-[a-z0-9]+)*\.(md|rst)$` sobre el nombre | `index`; `conf.py`; material de terceros, que conserva sus nombres |
| N2. Idioma de los nombres: inglés | Revisión (no automatizable con fiabilidad) | Nombres propios |
| N3. El nombre describe la responsabilidad, no la etapa ni la ejecución | Los sufijos `final`, `new`, `updated`, `latest`, `old`, `copy`, `v<n>`, `draft` y las versiones `n-n-n` solo se admiten en registros históricos | Registros históricos (§5) |
| N4. Identificadores de producto de trabajo como prefijo con ancho fijo | `adr-NNNN-`, `uc-NN-`; el número coincide con el identificador del contenido | — |
| N5. Ordinal de lectura solo en series cerradas con orden propio | `NN-` en `architecture/` | Se revisa si se añade una parte |
| N6. Registros de evidencia con su ejecución | Prefijo de tarea (`tNN-`) y sufijo de ejecución o *commit* | — |
| N7. Un nombre no se reutiliza para otra responsabilidad | Al renombrar, comprobar que el nombre antiguo no existe en otra parte | — |
| N8. Sustitución sin nombre paralelo | Al sustituir con la misma responsabilidad, se cambia el archivo; con responsabilidad distinta, nombre nuevo y referencia en el antiguo | — |
| N9. Referencias por etiqueta, no por posición | En RST, `:ref:` a etiquetas explícitas; en Markdown, anclas comprobadas por el verificador | — |

**Una infracción** es un nombre que incumple N1, N3 o N4 sin pertenecer a una excepción. **Una diferencia semántica legítima** es un número o una fecha que forma parte de la identidad (N4, N5, N6, migraciones, registros históricos). Por eso un comprobador que solo buscara dígitos en los nombres sería incorrecto: marcaría las 38 ADR, las 41 especificaciones de UC y las 4 migraciones. Un comprobador futuro aplicaría N1, N3 y N4 con la lista de clases del §3; queda diferido hasta la reorganización.
