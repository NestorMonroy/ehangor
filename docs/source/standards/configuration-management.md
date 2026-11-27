# Gestión de configuración documental

- **Responsabilidad:** estándar de identidad documental, gestión de configuración, nomenclatura y metadatos: fijar cómo se identifican, revisan, aprueban, cambian, sustituyen y retiran los productos de trabajo de ehangor, separar los documentos canónicos de los registros históricos, establecer el estándar de nombres y los metadatos de cada familia documental.
- **Estado:** estándar propuesto. Redactado en la instrucción ehangor 1.1.1 (§51 a §59) como propuesta de ingeniería; trasladado a la [normativa](index.md) y completado con el contrato de un estándar en la 1.2.0 (§58 a §65). Rige desde su aprobación por el Responsable; hasta entonces orienta el trabajo y no autoriza renombrados ni movimientos. Los números de sección entre paréntesis de los títulos remiten a la instrucción 1.1.1 y se conservan porque otros documentos enlazan esas anclas (N9).
- **Fuentes:** PMBOK 8 para línea base, plan de gestión de configuración y control de cambios ([integración de marcos, §13](../knowledge-base/methodology/framework-integration.md#13-pmbok-8-configuración-cambios-conocimiento-y-cierre-111-27)); BABOK v3, 5.2 a 5.5 ([§12](../knowledge-base/methodology/framework-integration.md#12-babok-v3-ciclo-de-vida-de-los-requisitos-111-26)); la clasificación vigente frente a histórico de la referencia metodológica ([análisis de kaupamex-docs](../knowledge-base/research/kaupamex-analysis.md)); el registro de cambios de Sphinx ([análisis de Sphinx, §6](../knowledge-base/research/sphinx-analysis.md#6-registro-de-cambios-changesrst-frente-a-docchanges-42)). **Las reglas de nombres de este documento son convenciones de ehangor**: PMBOK 8 no establece reglas de nombres de archivos.

## 1. Identidad persistente (§51)

La identidad de un producto de trabajo la fija su **responsabilidad**, no la instrucción durante la cual se creó o cambió (principio confirmado en la instrucción 1.2.0, §60). Las versiones 1.0.0, 1.1.0, 1.1.1 y 1.2.0 identifican **instrucciones operativas**: solicitudes de cambio del Responsable. No identifican versiones del producto, de los requisitos ni de un documento, fases, *releases* ni líneas base.

Una versión operativa **no se convierte** en:

| No es | Qué lo identifica en ehangor |
|---|---|
| Versión documental | La ruta estable del documento y su historial en Git (§6) |
| Versión comercial | La versión del paquete (`0.1.0` en `pyproject.toml`) y, cuando haya publicaciones, su etiqueta ([estándar de Git](git-branches-commits-and-hooks.md)) |
| Identidad de un requisito | Su identificador de catálogo (`UC-NN`, `BR-NN`, `FR-…`), que no cambia entre instrucciones |
| Identidad de un modelo | El documento del modelo y su responsabilidad (por ejemplo, el modelo de dominio) |
| Identidad de un estándar | Su ruta en `standards/` y su responsabilidad |
| Identidad de un procedimiento | Su ruta y su responsabilidad; un procedimiento cambiado sigue siendo el mismo procedimiento |

La instrucción que cambió un documento se registra en su estado (procedencia), no en su nombre ni en su identidad.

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

Git es el mecanismo de control de revisiones. **No sustituye** la gestión de la aprobación, la gestión de cambios, la autoridad funcional, el control de vigencia ni la cualificación semántica (instrucción 1.2.0, §63): un commit publicado prueba que un contenido existió en una fecha, no que se aprobó, que está vigente ni que es correcto.

| Aspecto | Criterio |
|---|---|
| Identificación | Elemento de configuración: todo documento canónico, código, prueba, manifiesto y dato versionado. Se identifica por su ruta estable; los requisitos y decisiones, además, por su identificador |
| Revisión | Cada cambio es un commit con mensaje que explica el porqué; un cambio por responsabilidad (§62 de la instrucción; [estrategia documental](../engineering/documentation-strategy.md#16-separación-de-cambios-111-62)) |
| Estado | Lo declara el propio artefacto (cabecera del documento o columna del catálogo) con un vocabulario fijo; el estado no se infiere del historial |
| Autoridad | Una sola por responsabilidad; las vistas derivadas se generan y el verificador rechaza la copia manual |
| Aprobación | Decisión del Responsable registrada en el artefacto o en el registro de decisiones (`D-n`); BABOK 5.5 |
| Vigencia | Un elemento está vigente si su estado lo declara aprobado o vigente y ningún sucesor lo sustituye; mientras es una propuesta, orienta pero no obliga. La vigencia la declara el artefacto, no la fecha del último commit ni la rama en que está |
| Cambio | Toda modificación de un elemento aprobado se origina en una solicitud de cambio (`S-n`) con análisis de impacto; BABOK 5.4 |
| Sustitución | El sucesor se nombra en el sustituido, con fecha, motivo y forma de medir que la sustitución se completó; **el sucesor no se crea «al lado» con otra versión en el nombre**: si la responsabilidad es la misma, se cambia el mismo archivo |
| Retirada | El elemento conserva su identificador y pasa a un estado de retirado con su motivo (como las reglas de «4. Reglas retiradas»); un identificador retirado no se reutiliza |
| Línea base | Un commit **más** la aprobación registrada de los elementos que la componen (PMBOK 8: versión aprobada que solo cambia por control de cambios formal). En Git, la línea base estable es `main`; la promoción a `main` sigue criterios explícitos ([estándar de Git, §4](git-branches-commits-and-hooks.md#4-promoción-de-develop-a-main)). Las líneas base del proyecto están en el [gobierno, §6](../project-management/governance.md#6-líneas-base) |
| Historial | Git para el detalle; el estado y la cabecera para lo que un lector necesita sin abrir el historial |
| Auditoría | Verificadores ejecutables (modelo de requisitos, construcción documental, clon limpio) y la matriz de cumplimiento |
| Trazabilidad | Relaciones declaradas y verificadas ([relaciones semánticas](../knowledge-base/traceability/semantic-relations.md)) |

## 7. Metadatos (§58)

ehangor ya escribe sus metadatos como una lista al principio de cada documento (`- **Responsabilidad:**`, `- **Estado:**`, `- **Fuentes:**`…). **Se conserva esa forma** mientras el formato sea Markdown; en reStructuredText se escribirá como lista de campos de docutils tras el título, que docutils convierte en metadatos del documento sin dependencias nuevas ([representación RST, §4](rst-representation.md#4-metadatos)). No se impone YAML: ni la construcción ni el verificador lo leen hoy, y añadirlo crearía un segundo lugar para el mismo dato. Ningún documento propio empieza hoy con un bloque YAML (0 de 163; recuento de la primera línea de los `.md` propios de `docs/source/` fuera de `references/`, 2026-11-27).

**Metadatos por familia documental** (instrucción 1.2.0, §65). Cada familia lleva los que su responsabilidad necesita y en la forma que ya usa; ninguno se rellena con un valor ficticio para completar la tabla:

| Metadato (§65) | Documento canónico | Estándar | ADR | Especificación de UC | Índice | Registro histórico | Evidencia | Fila de catálogo | Material de terceros |
|---|---|---|---|---|---|---|---|---|---|
| Identidad | Ruta; etiqueta en RST | Ruta | `ADR-NNNN` en el nombre y el título | `UC-NN` en el nombre y el título | Ruta del área | Ruta con la ejecución | Ruta con la tarea o ejecución | Identificador | Ruta bajo `references/` |
| Título | `# Título` | `# Título` | `# ADR-NNNN: título` | `# UC-NN: objetivo` | `# Área` | `# Título` | `# Título` | Nombre | El original |
| Responsabilidad | Obligatoria | Obligatoria | Contexto y decisión | Objetivo | Párrafo inicial | Obligatoria: qué ejecución registra | Qué demuestra | Descripción | No |
| Autoridad | Si comparte área con otros | Autoridad del §9 | Estado «Aceptada» y quién la acepta | Estado con quién lo aceptó | No | Las autoridades vigentes a las que remite | No | El catálogo | No (la tiene su autor) |
| Estado | Obligatorio | Obligatorio | Obligatorio | Obligatorio | No | «Registro histórico» y su fecha | Fecha y ejecución | Columna de estado | No |
| Procedencia | `Fuentes` si deriva de fuentes; instrucción que lo cambió en el estado | `Fuentes` | Fecha | Fecha y decisión en el estado | No | Instrucción y commit | Orden, entorno, versiones y commit | Origen | Inventario de referencias |
| Relaciones | Si las tiene | §9 del estándar | Notas que lo ajustan o sustituyen | BReq, proceso, capacidad, reglas | `toctree` | No | Lo que respalda | Columnas de relación | No |
| Evidencia | Si declara hechos verificados | Mecanismos y evidencia del §9 | Consecuencias | Verificación | No | La propia | — | Enlace | No |
| Condiciones de cambio | Obligatorio si se genera o se verifica | Condiciones de revisión | Solo por un ADR nuevo que lo ajuste o sustituya | Solicitud `S-n` con impacto | No | «No se actualiza» salvo enlaces rotos por movimientos | «No se actualiza» | Solicitud `S-n` | No se modifica |
| Condiciones de retirada | Sucesor, fecha, motivo y medición (§6) | Ídem | Estado «Sustituida» con el sucesor | Estado retirado; el identificador no se reutiliza | Al vaciarse el área | No se retira por tener versión en el nombre | Cuando deja de respaldar un estado vigente, sigue como histórica | Estado retirado | Al retirar la referencia del inventario |

**Situación medida** (2026-11-27, `grep` de la línea de cabecera en los 163 `.md` propios de `docs/source/` fuera de `references/`, antes de crear esta sección de normativa): 49 tienen `- **Responsabilidad:**`; los 114 restantes son 41 especificaciones de UC y 38 ADR (con su forma propia, en la tabla), 10 índices y 25 documentos con otra cabecera: 17 declaran `Versión` o `Fecha` (por ejemplo, el gobierno y el caso de desarrollo) y 8 no tienen lista de cabecera (planes de E1 y E2, guía de evaluación de E1, resultados de T42, campaña de Windows, inventario del predecesor, experimento de T33 y procedimiento de actualización de yt-dlp). Esos 25 **no se corrigen en bloque**: reciben `Responsabilidad` y `Estado` cuando se cambian por otra razón (condición CM8 del §10), para no crear metadatos sin revisar su contenido.

No se introduce un sistema nuevo de identificadores globales: las rutas y los identificadores de catálogo ya existentes bastan.

## 8. Estándar de nombres (§59)

**Convención** (instrucción 1.2.0, §64): los documentos propios llevan nombres descriptivos **en inglés** y en ***kebab-case***. Es una convención de ehangor, no una regla de ninguna fuente metodológica. **No hay una prohibición genérica de números**: un número es legítimo cuando forma parte de la identidad (N4 a N6) y es una infracción solo cuando sustituye a la responsabilidad (N3).

**Excepciones justificadas**, que no incumplen el estándar:

| Clase | Ejemplos reales | Justificación |
|---|---|---|
| Convenciones de herramientas | `index.md` (raíz de cada `toctree`), `conf.py`, `README.md`, `LICENSE`, `.gitignore` | La herramienta o la plataforma fija el nombre |
| Identificadores | `adr-0020-…`, `uc-03-…` | El número es la identidad del artefacto (N4) |
| Registros históricos | `succession/report-1-1-0.md`, `t42-results.md`, `t33-windows-results-f3e041a.json` | La ejecución forma parte de su responsabilidad (§5, N6) |
| Material bibliográfico | `knowledge-base/references/` (incluido su `README.md`) | Material de terceros: conserva sus nombres |
| Configuración | `pyproject.toml`, `uv.lock`, `document-disposition.csv` | Formato estructurado cuyo nombre fija la herramienta o su consumidor |
| Código | `tools/requirements/check_requirements_model.py`, módulos de `ehangor/`, migraciones `0001_…` | Las convenciones del lenguaje (PEP 8: `snake_case`) y del mecanismo de migraciones ([ADR-0011](../architecture/decisions/adr-0011-code-conventions.md)) |

**Situación medida:** de los 163 `.md` propios de `docs/source/` fuera de `references/`, 0 incumplen la expresión de N1 (`git ls-files` y la expresión de N1 sobre el nombre base, 2026-11-27, antes de crear esta sección).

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

**Una infracción** es un nombre que incumple N1, N3 o N4 sin pertenecer a una excepción. **Una diferencia semántica legítima** es un número o una fecha que forma parte de la identidad (N4, N5, N6, migraciones, registros históricos). Por eso un comprobador que solo buscara dígitos en los nombres sería incorrecto: marcaría las 38 ADR, las 41 especificaciones de UC y las 4 migraciones. Un comprobador futuro aplicaría N1, N3 y N4 con la lista de clases del §3; queda diferido hasta la reorganización. La clase de verificación de cada regla está en el §10.

## 9. Contrato del estándar (1.2.0, §58)

| Elemento | Contenido |
|---|---|
| Propósito | Que cada producto de trabajo tenga una identidad estable fijada por su responsabilidad, un estado declarado, metadatos adecuados a su familia y un nombre comprobable, y que ninguna instrucción operativa produzca copias de una autoridad vigente |
| Necesidad (§57) | Las instrucciones 1.0.0 a 1.1.1 generaron nombres con la versión de la instrucción (`succession/compliance-1-0-0.md`, corregido) y registros con nombres ambiguos (`succession/final-report.md`, §3); sin criterio escrito, cada instrucción decidiría de nuevo qué es una autoridad y qué es un registro |
| Alcance | Documentos propios de `docs/source/` (objetivo `doc/`), registros de evidencia de `quality/experiments/` y elementos de configuración del §6. No gobierna el material de terceros más allá de su excepción, ni los nombres de código (los gobiernan ADR-0011 y PEP 8) |
| Autoridad | Lo aprueba el Responsable. Lo aplica quien crea, cambia, mueve o retira un producto de trabajo |
| Elementos sujetos | Nombres de archivo y directorio documentales, cabeceras de metadatos, estados, sustituciones y retiradas, movimientos y renombrados, registros históricos |
| Excepciones | Las del §8 y los registros históricos del §5 |
| Relaciones | [Normativa](index.md) (contrato y clases de verificación); [estándar de Git](git-branches-commits-and-hooks.md) (commits, líneas base, etiquetas); [representación RST](rst-representation.md) (metadatos y etiquetas en RST); [gobierno](../project-management/governance.md) (control de cambios y líneas base del proyecto); [modelo de productos de trabajo](../knowledge-base/methodology/work-product-model.md) (qué productos existen); [política de evidencia](../quality/verification-model.md#9-política-de-evidencia) |
| Procedimiento de aplicación | Antes de crear un documento, los siete pasos de preservación de autoridades (instrucción 1.2.0, §115): responsabilidad, autoridad existente, ampliación posible, duplicaciones, ciclo de vida, relaciones, justificación. Para mover o renombrar, los siete pasos del renombrado de la matriz de cumplimiento ([disposición documental](../engineering/document-disposition.md)) con `git mv` en un commit propio |
| Mecanismos de verificación | Los del §10 |
| Evidencia | Historial de Git (renombrados detectados como tales), salida del verificador del modelo de requisitos, construcción con `-W`, y los recuentos con su orden citados en este documento |
| Condiciones de revisión | Al migrar a `doc/` y a RST; al crear una familia documental nueva; cuando un comprobador de nombres se implemente; cuando una condición de revisión semántica se incumpla dos veces |

## 10. Condiciones y verificación (1.2.0, §59)

Las reglas de nombres N1 a N9 del §8 y las condiciones de identidad y configuración (CM):

| Condición | Criterio de cumplimiento | Verificación | Mecanismo |
|---|---|---|---|
| CM1. La identidad la fija la responsabilidad: ningún documento canónico lleva en su nombre una versión de instrucción, una fecha o un sufijo temporal | Ningún nombre fuera de los registros históricos contiene `n-n-n`, una fecha o los sufijos de N3 | Automática (candidata) | Expresión de N3 sobre `git ls-files`, con la lista de registros históricos del §3 |
| CM2. Una sola autoridad por responsabilidad; las vistas derivadas se generan | Las secciones generadas coinciden con su cálculo | Automática | `tools/requirements/check_requirements_model.py` (secciones entre marcas) |
| CM3. Una autoridad sin sección generada no se duplica en otro documento | Ningún documento repite el contenido normativo de otro; remite a él | Revisión semántica | Revisión al crear o ampliar un documento (§115) |
| CM4. El estado lo declara el artefacto con un vocabulario fijo | El documento o la fila tiene su estado | Revisión semántica; automática donde el verificador fija vocabularios | `check_requirements_model.py` para los estados de diseño, plataformas y planificación; revisión para el resto |
| CM5. Aprobar, aceptar o retirar es una decisión del Responsable | La decisión consta en el artefacto o en el registro de decisiones | Aprobación | Registro de decisiones del [gobierno, §8](../project-management/governance.md#8-registro-de-decisiones) |
| CM6. Un cambio en un elemento aprobado se origina en una solicitud con impacto | Existe la solicitud `S-n` con su análisis | Revisión semántica | [Trazabilidad](../requirements/traceability.md) (solicitudes) |
| CM7. Un identificador retirado no se reutiliza; un identificador no se define dos veces | El verificador no informa de duplicados | Automática (UC, BR fuera de «Reglas retiradas», SUP, D); revisión semántica (reutilización tras retirar) | `check_requirements_model.py` (identificadores definidos más de una vez) |
| CM8. Un documento propio que se cambia en su contenido declara `Responsabilidad` y `Estado` según su familia (§7) | Cabecera presente en los documentos tocados | Automática (candidata) para la presencia; revisión semántica para el contenido | `grep` de la cabecera en los archivos del diff |
| CM9. Un movimiento o renombrado va en un commit propio, sin cambios de contenido | `git show -M --name-status` del commit solo muestra renombrados `R100` | Automática (candidata) | La orden indicada |
| CM10. Un registro histórico declara su naturaleza y remite a las autoridades vigentes | Su estado dice «registro histórico» y enlaza la autoridad | Revisión semántica | Revisión al crearlo |
| CM11. Una línea base es un commit más la aprobación registrada | Existe la decisión del Responsable que la aprueba | Aprobación | Gobierno y [estándar de Git, §4](git-branches-commits-and-hooks.md#4-promoción-de-develop-a-main) |
| CM12. No se imponen metadatos YAML ni identificadores globales nuevos | Ningún documento propio empieza con `---`; no aparece un esquema de identificadores sin decisión | Automática (candidata) para YAML; revisión semántica para identificadores | `head -1` de los documentos propios |
| N1. *kebab-case* en minúsculas ASCII | Expresión del §8 | Automática (candidata) | La expresión sobre `git ls-files`; hoy 0 incumplimientos |
| N2. Nombres en inglés | — | Revisión semántica | — |
| N3. El nombre describe la responsabilidad | Sufijos prohibidos solo en registros históricos | Automática (candidata) para los sufijos; revisión semántica para la descripción | — |
| N4. Prefijo de identificador con ancho fijo | El número coincide con el del contenido | Automática para la unicidad de los UC; automática (candidata) para la correspondencia nombre–título | `check_requirements_model.py` toma el número del UC del nombre del archivo y rechaza duplicados |
| N5. Ordinal solo en series cerradas | — | Revisión semántica | — |
| N6. Registros de evidencia con su ejecución | — | Revisión semántica | — |
| N7. Un nombre no se reutiliza para otra responsabilidad | El nombre antiguo no existe para otra responsabilidad | Automática (candidata) | `git log --all --diff-filter=D --name-only` contra el nombre nuevo |
| N8. Sustitución sin nombre paralelo | — | Revisión semántica | — |
| N9. Referencias por etiqueta, no por posición | Enlaces y anclas resuelven | Automática | `check_requirements_model.py` (enlaces y anclas de Markdown); en RST, la construcción con `-W` |

**Recuento:** 21 condiciones. Por clase (una condición mixta cuenta en cada clase que la verifica): automática 5 (CM2, CM4, CM7, N4, N9), automática candidata 8 (CM1, CM8, CM9, CM12, N1, N3, N4, N7), revisión semántica 12, evidencia experimental 0, aprobación 2 (CM5, CM11), externa 0.
