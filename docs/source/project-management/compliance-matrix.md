# Matriz de cumplimiento

- **Responsabilidad:** reconciliar, obligación por obligación, el cumplimiento de las instrucciones operativas del Responsable y derivar de ellas el estado de cada ámbito.
- **Estado:** autoridad persistente. Creada en la instrucción 1.1.0 como matriz de la 1.0.0 por ámbitos (`succession/compliance-1-0-0.md`) y convertida en la 1.1.1 en esta autoridad única: inventario individual de obligaciones de todas las instrucciones y vista por ámbitos generada. Se mantiene con cada instrucción; no se crea una matriz por instrucción. Última comprobación: 2026-11-27.
- **Procedencia de las obligaciones:** el texto de cada instrucción entregado por el Responsable. Cada obligación conserva la sección de la que procede; no se usa ningún registro de conversaciones y no se inventa contenido que no esté en el texto.
- **Verificación:** `scripts/check_requirements_model.py` comprueba que cada obligación tenga un identificador único y un estado conocido, y regenera la vista por ámbitos (§3).

## 1. Unidades y criterios

**Unidad de medida (1.2.0, §77 y §78):** la **obligación individual**, una condición que se puede evaluar con un criterio y un veredicto propios. El **apartado** (sección numerada de una instrucción) no es la unidad: puede no contener ninguna obligación (solo contexto o criterios que repiten otras), contener una o contener varias. Hasta la 1.1.1 la matriz contaba apartados como si fueran obligaciones (280); desde la 1.2.0 cuenta obligaciones y conserva la correspondencia con los apartados (§4.1).

**Cuándo se separan dos obligaciones (1.2.0, §80).** Dentro de un apartado se distinguen dos obligaciones cuando se cumple al menos una de estas condiciones: pueden tener estados diferentes; requieren evidencia diferente; tienen autoridades diferentes; tienen criterios de resolución diferentes; tienen dependencias diferentes; o pueden satisfacerse independientemente. No se divide por viñetas, verbos ni signos de puntuación: una lista de restricciones que se comprueban con la misma evidencia es una sola obligación, y una lista cuyos elementos se comprueban con evidencias distintas se agrupa por evidencia, no por elemento.

**Identificadores.** `I<instrucción>-<apartado>` (por ejemplo, `I100-33` es la 1.0.0, §33). Un apartado con una sola obligación conserva su identificador histórico sin cambios. Un apartado con varias se subdivide con sufijos de una letra sobre el identificador histórico (`I100-72a`, `I100-72b`), y entonces ninguna fila conserva el identificador sin sufijo. No se renumera nada. El verificador admite una sola letra (`^I\d{3}-\d{2,3}[a-z]?$`), es decir, hasta veintiséis obligaciones por apartado; el máximo usado está en el §5.1. Si alguna vez no bastara, la alternativa compatible sería ampliar el patrón a dos letras en el verificador, sin cambiar los identificadores existentes; hoy no hace falta.

**Apartados sin obligación propia.** Salen de la población de obligaciones: no tienen fila en el §4 y figuran en la tabla de correspondencia del §4.1 con su procedencia, su tratamiento y las obligaciones a las que remiten. Son de dos clases: **contexto** (objetivo principal, objetivos específicos que se desarrollan en otros apartados) y **criterio que reitera obligaciones** de la misma instrucción (los criterios de aceptación cuyas viñetas repiten, una a una, obligaciones de otros apartados).

**Obligaciones reiteradas (1.2.0, §79).** Una obligación es **reiterada** cuando otro apartado, de la misma instrucción o de una posterior, exige la misma condición sobre el mismo objeto, de modo que una sola comprobación da el veredicto de ambas (por ejemplo, la identidad en minúsculas de la 1.0.0, §3, que repiten la 1.1.0, §3, y la 1.1.1, §4). Una reiterada tiene **una sola fila**, la de su primera procedencia; su columna «Procedencia» enumera todas las demás («reiterada en 1.1.0, §3, y 1.1.1, §4»), y el apartado posterior figura en el §4.1 con tratamiento «Reiterada» y el identificador al que remite. Así el estado es necesariamente coherente (hay un solo veredicto) y no se marca `NOT_APPLICABLE` algo que sigue siendo aplicable. Si el apartado posterior añade una condición nueva, esa condición es una obligación propia con el identificador del apartado posterior y el apartado figura en el §4.1 como «Reiterada en parte». **No son reiteradas** las restricciones que cada instrucción impone a su propia ejecución («durante esta instrucción»): aunque el texto se repita, se evalúan sobre periodos y commits distintos y pueden tener estados diferentes.

| Tipo | Significado |
|---|---|
| Obligación | Lo que debe hacerse o cumplirse |
| Restricción | Lo que no debe hacerse |
| Entregable | Producto de trabajo que debe existir |
| Criterio | Condición de aceptación de la instrucción que no repite otra obligación |
| Actividad | Paso de ejecución cuyo resultado se registra |

La **evidencia** es el producto o la comprobación que respalda el estado, y el **veredicto** es el estado. Evidencia admisible: para una actividad de una ejecución pasada, su registro con datos comprobables (SHA, cifras, órdenes) y, cuando es posible, su contraste actual con Git (`git merge-base --is-ancestor`, `git ls-remote`); para un entregable o una obligación sobre el contenido, la comprobación de que el contenido exigido está, campo por campo, no la existencia del documento; para una conducta que no deja rastro en el repositorio (no usar subagentes, no pedir autorizaciones intermedias, no usar `--no-verify`), ninguna: su estado es `NOT_VERIFIED`.

| Estado | Significado |
|---|---|
| `SATISFIED` | Satisfecha con evidencia suficiente |
| `PARTIAL` | Satisfecha en parte |
| `PENDING` | Aplicable y pendiente |
| `DEFERRED` | Pospuesta por una decisión fundamentada |
| `NOT_VERIFIED` | Sin evidencia suficiente para un veredicto |
| `NONCOMPLIANT` | Hay evidencia de incumplimiento |
| `NOT_APPLICABLE` | No corresponde, con justificación |

La existencia de un documento no basta como evidencia de completitud semántica; una prueba satisfactoria solo es evidencia de lo que verifica; la publicación no demuestra el cumplimiento de la metodología.

## 2. Regla de consolidación

El estado de un ámbito es el **más grave** de los estados de sus obligaciones aplicables, en este orden: `NONCOMPLIANT`, `PENDING`, `NOT_VERIFIED`, `PARTIAL`, `DEFERRED`, `SATISFIED`. Un ámbito sin obligaciones aplicables es `NOT_APPLICABLE`. Por tanto, un ámbito con una sola obligación pendiente o incumplida no puede figurar como satisfecho. Ningún porcentaje se publica sin su unidad (obligaciones) y su denominador (obligaciones aplicables).

**Cualificación del mecanismo (1.2.0, §81).** `consolidated_state` y `compliance_scopes` de `scripts/check_requirements_model.py` cuentan **filas** del §4 por el valor de la columna «Ámbito»: «Obligaciones» es el número de filas, «Aplicables» descuenta las `NOT_APPLICABLE` y «Otras» reúne `PENDING`, `NOT_VERIFIED` y `DEFERRED`. Las cifras solo son cifras de obligaciones si cada fila es una obligación individual; por eso los apartados sin obligación y las reiteraciones no tienen fila (§1), y una reiterada cuenta una vez, en el ámbito de su fila canónica. El mecanismo comprueba identificadores, columnas y estados conocidos y deriva el estado de cada ámbito; **no** descubre obligaciones ausentes, no juzga si una fila es una obligación individual ni si su estado corresponde a la evidencia: eso es revisión semántica, registrada en esta matriz.

## 3. Vista por ámbitos (generada)

Calculada a partir del §4 con `uv run python scripts/check_requirements_model.py --write`; no se edita a mano.

<!-- compliance-scopes:start -->
| Ámbito | Obligaciones | Aplicables | `SATISFIED` | `PARTIAL` | `NONCOMPLIANT` | Otras | Estado consolidado |
|---|---|---|---|---|---|---|---|
| Identidad | 5 | 5 | 5 | 0 | 0 | 0 | `SATISFIED` |
| Consolidación del predecesor | 8 | 8 | 7 | 0 | 0 | 1 | `NOT_VERIFIED` |
| Propósito y restricciones | 17 | 11 | 9 | 0 | 0 | 2 | `NOT_VERIFIED` |
| Publicación | 17 | 17 | 16 | 0 | 0 | 1 | `NOT_VERIFIED` |
| Verificación y evidencia | 16 | 16 | 16 | 0 | 0 | 0 | `SATISFIED` |
| Inventario y disposición | 2 | 2 | 2 | 0 | 0 | 0 | `SATISFIED` |
| Fundamentos de Kaupamex | 20 | 20 | 17 | 3 | 0 | 0 | `PARTIAL` |
| Base cognitiva | 3 | 3 | 3 | 0 | 0 | 0 | `SATISFIED` |
| Metodologías | 14 | 14 | 13 | 1 | 0 | 0 | `PARTIAL` |
| Negocio y producto | 3 | 3 | 2 | 1 | 0 | 0 | `PARTIAL` |
| Modelo comercial | 3 | 3 | 3 | 0 | 0 | 0 | `SATISFIED` |
| Jerarquía de requisitos | 8 | 8 | 5 | 3 | 0 | 0 | `PARTIAL` |
| Casos de uso y flujos | 4 | 4 | 2 | 2 | 0 | 0 | `PARTIAL` |
| Derivación de FR | 10 | 10 | 9 | 0 | 1 | 0 | `NONCOMPLIANT` |
| Trazabilidad | 6 | 6 | 5 | 1 | 0 | 0 | `PARTIAL` |
| Modelos de análisis | 12 | 12 | 5 | 6 | 0 | 1 | `PENDING` |
| Arquitectura documental | 22 | 22 | 22 | 0 | 0 | 0 | `SATISFIED` |
| Gobernanza | 3 | 3 | 3 | 0 | 0 | 0 | `SATISFIED` |
| Planificación | 10 | 10 | 10 | 0 | 0 | 0 | `SATISFIED` |
| Procedencia | 1 | 1 | 1 | 0 | 0 | 0 | `SATISFIED` |
| Arquitectura existente | 4 | 4 | 4 | 0 | 0 | 0 | `SATISFIED` |
| Preservación funcional | 3 | 3 | 3 | 0 | 0 | 0 | `SATISFIED` |
| FFmpeg | 11 | 11 | 10 | 0 | 0 | 1 | `DEFERRED` |
| Dependencias externas | 1 | 1 | 1 | 0 | 0 | 0 | `SATISFIED` |
| Pruebas | 3 | 3 | 3 | 0 | 0 | 0 | `SATISFIED` |
| Gates | 1 | 1 | 1 | 0 | 0 | 0 | `SATISFIED` |
| Hooks | 1 | 1 | 1 | 0 | 0 | 0 | `SATISFIED` |
| Clon limpio | 1 | 1 | 1 | 0 | 0 | 0 | `SATISFIED` |
| Condiciones de cierre | 8 | 8 | 6 | 2 | 0 | 0 | `PARTIAL` |
| Investigación externa | 10 | 10 | 10 | 0 | 0 | 0 | `SATISFIED` |
| Reconciliación de instrucciones | 10 | 10 | 9 | 1 | 0 | 0 | `PARTIAL` |
| Normativa de referencia | 2 | 2 | 2 | 0 | 0 | 0 | `SATISFIED` |
| Thyrox | 11 | 11 | 9 | 2 | 0 | 0 | `PARTIAL` |
| Productos de trabajo | 7 | 7 | 6 | 1 | 0 | 0 | `PARTIAL` |
| Aplicabilidad | 6 | 6 | 6 | 0 | 0 | 0 | `SATISFIED` |
| Investigación por lotes | 4 | 4 | 4 | 0 | 0 | 0 | `SATISFIED` |
| Sphinx | 7 | 7 | 7 | 0 | 0 | 0 | `SATISFIED` |
| Gestión de configuración | 10 | 10 | 10 | 0 | 0 | 0 | `SATISFIED` |
| Reorganización documental | 5 | 5 | 5 | 0 | 0 | 0 | `SATISFIED` |
<!-- compliance-scopes:end -->

## 4. Obligaciones individuales

Una fila por obligación individual (§1). La columna «Procedencia» da el apartado de origen y, si la obligación se repite, todas las demás procedencias; la columna «Pendiente» dice la acción y el criterio de resolución de lo que no está satisfecho; las dependencias están en el [plan de continuidad, §8](continuity-plan.md#8-pendientes-reconciliados-110-66). Los estados se revisaron en la 1.2.0 abriendo la evidencia de cada fila; los cambios respecto de la 1.1.1 están en el §6.

<!-- compliance-obligations:start -->
| Id | Procedencia | Tipo | Obligación | Ámbito | Estado | Evidencia | Pendiente |
|---|---|---|---|---|---|---|---|
| I100-03a | 1.0.0, §3; reiterada en 1.1.0, §3, y 1.1.1, §4 | Obligación | Nombre `ehangor` en minúsculas en textos, títulos, metadatos y diagramas, y como distribución, paquete y comando | Identidad | `SATISFIED` | `git grep` de variantes con mayúsculas (2026-11-27): ninguna en texto; solo el identificador Mermaid `Ehangor` de `analysis/system-context.md` y las variables `EHANGOR_*`, que son identificadores técnicos (I100-03b). `pyproject.toml`: distribución y comando `ehangor`; ADR-0037 | — |
| I100-03b | 1.0.0, §3; reiterada en 1.1.0, §3, y 1.1.1, §4 | Obligación | Identificadores técnicos con las convenciones de su lenguaje, sin forzar la regla de minúsculas | Identidad | `SATISFIED` | Ruff con `N` (pep8-naming) en la verificación `lint`; variables de entorno `EHANGOR_*` en mayúsculas por convención | — |
| I100-04a | 1.0.0, §4; reiterada en §60 y en el criterio del §84 | Obligación | Historia Git independiente, sin importar commits, ramas ni etiquetas del predecesor | Consolidación del predecesor | `SATISFIED` | `git rev-list --max-parents=0 HEAD` = `fd20093` (sin padres); sin etiquetas (`git tag`, `git ls-remote` de ehangor); [línea base, §3](succession/provenance-baseline.md#3-qué-se-incorporó-y-qué-se-excluyó-61) | — |
| I100-04b | 1.0.0, §4; criterio en §90 | Restricción | El predecesor permanece intacto: sin eliminarlo, reescribir su historia ni modificarlo | Consolidación del predecesor | `SATISFIED` | `git ls-remote` del predecesor (2026-11-27): `main` en `d40f2d1b621c…` y solo la etiqueta preexistente `t42-candidate-1`, como registra la [línea base, §1](succession/provenance-baseline.md#1-estado-real-del-predecesor-7) | — |
| I100-04c | 1.0.0, §4; criterio en §84 y §87 | Obligación | Preservar lo heredado: capacidades, requisitos e identificadores, decisiones, riesgos, mecanismos, cobertura de pruebas, evidencia, procedencia, licencias, planificación e investigaciones | Consolidación del predecesor | `SATISFIED` | Recuento del verificador igual al del predecesor en UC, flujos, BR, SUP, decisiones, riesgos y criterios ([línea base, §2](succession/provenance-baseline.md#2-referencia-cuantitativa-8)); [equivalencia de pruebas](succession/test-equivalence.md): 0 pruebas sin correspondencia; licencias en la [línea base, §4](succession/provenance-baseline.md#4-licencias-y-atribuciones-62); planificación en I100-59 | — |
| I100-05a | 1.0.0, §5; criterio en §90 | Restricción | Durante la 1.0.0: sin E3, capacidades nuevas, cambios de estados de aprobación, frameworks gráficos, aplicaciones móviles, rediseño de concurrencia o persistencia ni administrador universal de dependencias | Propósito y restricciones | `SATISFIED` | Paquete del predecesor (`fd20093`) frente al de `050afa5`, con el nombre normalizado: 71 líneas distintas, solo en la identidad y en la localización de ffmpeg (`managed_build.py` sustituye a `vendored_build.py`); estados de UC sin cambios (38 / 3 / 2) | — |
| I100-05b | 1.0.0, §5; criterio en §90 | Restricción | Sin campaña general de Windows ni etiquetas o releases comerciales | Propósito y restricciones | `SATISFIED` | Sin etiquetas en ehangor (`git ls-remote`); la última ejecución en Windows registrada es del 2026-11-25, sobre el predecesor ([resultados de T42](t42-results.md)) | — |
| I100-05c | 1.0.0, §5; reiterada en §92 | Restricción | Publicación sin push forzado y sin reescribir commits publicados | Publicación | `SATISFIED` | `4c76776` y `050afa5`, publicados según el [informe final, §4](succession/final-report.md#4-publicación-y-clon-limpio), son antecesores de `origin/main` (`git merge-base --is-ancestor`) | — |
| I100-05d | 1.0.0, §5; reiterada en §92 | Restricción | Sin `--no-verify` | Publicación | `NOT_VERIFIED` | Omitir los hooks no deja rastro en Git. Indicio, no prueba: los 31 mensajes de la historia pasan `check_commit_message.py` | No comprobable a posteriori; solo un registro de la ejecución de los hooks lo resolvería |
| I100-05e | 1.0.0, §5; criterio en §84 | Restricción | Sin credenciales, datos operativos, cookies, tokens ni información privada publicados | Propósito y restricciones | `SATISFIED` | `git ls-files` sin bases, registros, cookies, `.env` ni claves, salvo la fixture sintética `tests/job_storage/fixtures/predecessor-queue-d40f2d1.sqlite3` ([línea base, §3](succession/provenance-baseline.md#3-qué-se-incorporó-y-qué-se-excluyó-61)) | — |
| I100-05f | 1.0.0, §5 | Restricción | Sin mecanismos duplicados, directorios vacíos ni documentos sin contenido sustantivo | Propósito y restricciones | `SATISFIED` | Los verificadores se ampliaron, no se duplicaron ([informe final, respuestas 43 y 44](succession/final-report.md#documentación-y-dependencias)); Git no versiona directorios vacíos; los documentos más cortos son índices con `toctree` | — |
| I100-05g | 1.0.0, §5 | Restricción | Sin subagentes y sin deuda técnica o documental creada deliberadamente | Propósito y restricciones | `NOT_VERIFIED` | Conducta de la ejecución que no deja rastro en el repositorio ni en Git | No comprobable a posteriori |
| I100-06a | 1.0.0, §6 | Obligación | Ejecución integral por fases, sin reducir el alcance a un diagnóstico, con los bloqueos documentados y las actividades independientes continuadas | Propósito y restricciones | `SATISFIED` | Siete commits por fase (`fd20093` a `050afa5`); bloqueo de Windows declarado ([registro de dependencias, §2](../engineering/dependency-register.md#2-equivalencia-de-ffmpeg-72)); entregables del §93 presentes (I100-93) | — |
| I100-06b | 1.0.0, §6; reiterada en 1.1.0, §53 | Obligación | Ante un fallo: identificar, clasificar, corregir, repetir y conservar evidencia; ningún mecanismo oculta el código de salida real | Verificación y evidencia | `SATISFIED` | `run_checks.py` se detiene en el primer fallo con su código (`test_run_checks_stops_at_the_first_failure_with_its_code`); `pre-push` conserva el código del gate (`test_a_failing_gate_stops_the_push_and_keeps_its_exit_code`); procedimiento en el [caso de desarrollo](../engineering/development-case.md#procedimiento-de-commit-y-publicación-stop-on-error) | — |
| I100-06c | 1.0.0, §6 | Restricción | Sin solicitar autorizaciones intermedias para decisiones técnicas ordinarias | Propósito y restricciones | `NOT_VERIFIED` | Conducta de la ejecución que no deja rastro en el repositorio ni en Git | No comprobable a posteriori |
| I100-07 | 1.0.0, §7 | Actividad | Verificar el estado real del predecesor y registrar el SHA completo | Consolidación del predecesor | `SATISFIED` | [Línea base, §1](succession/provenance-baseline.md#1-estado-real-del-predecesor-7): `d40f2d1b621c53b7fa1f45beb4294aeff5154e93`; `git ls-remote` del predecesor coincide hoy | — |
| I100-08 | 1.0.0, §8 | Actividad | Recalcular la referencia cuantitativa con los mecanismos existentes y explicar las diferencias | Consolidación del predecesor | `SATISFIED` | [Línea base, §2](succession/provenance-baseline.md#2-referencia-cuantitativa-8): diferencias explicadas (+1 prueba `network`, + verificación `docs`) | — |
| I100-09 | 1.0.0, §9; criterio en §84 | Entregable | Inventario exhaustivo del predecesor, que distinga fuente, generados, dependencias, datos operativos y temporales | Inventario y disposición | `SATISFIED` | [Inventario](succession/predecessor-inventory.md) generado por `scripts/experiments/predecessor_disposition.py`: 359 archivos por tipo, 10 paquetes, 85 módulos, clases, funciones, métodos, pruebas y fixtures | — |
| I100-10 | 1.0.0, §10; criterio en §84 | Entregable | Matriz de disposición con los diez campos y ningún contenido vigente sin clasificar | Inventario y disposición | `SATISFIED` | Matriz por archivo con los diez campos del §10; 359 archivos, 0 sin disposición | — |
| I100-11 | 1.0.0, §11 | Actividad | Obtener y registrar la referencia de Kaupamex sin modificarla, sin copiar su `.git` ni incorporarla como submódulo | Fundamentos de Kaupamex | `SATISFIED` | `8fa9ef9bf46b…` registrado con rama y alcance ([análisis, §7](../knowledge-base/research/kaupamex-analysis.md#7-referencia-y-cobertura-110)); sin `.gitmodules` | — |
| I100-12a | 1.0.0, §12; criterio en §85 | Obligación | Inventariar el árbol completo de `base-cognitiva/`, no solo `fundamentos/` | Fundamentos de Kaupamex | `SATISFIED` | 224 elementos con estado en el [inventario](../knowledge-base/research/kaupamex-inventory.md), comprobado contra el commit por `reference_inventory.py` | — |
| I100-12b | 1.0.0, §12; criterio en §85 | Obligación | Clasificar el contenido por las responsabilidades que enumera el §12 | Fundamentos de Kaupamex | `PARTIAL` | Clasificado por 19 categorías de responsabilidad propias | Correspondencia de las 19 categorías con las 17 del §12 |
| I100-13 | 1.0.0, §13; criterio en §85 | Obligación | Revisar íntegramente FND_00 a FND_10 y su índice | Fundamentos de Kaupamex | `SATISFIED` | Leídos completos; atributos por fundamento en el [análisis, §10](../knowledge-base/research/kaupamex-analysis.md#10-fundamentos-por-atributo-110-16) | — |
| I100-14 | 1.0.0, §14; criterio en §85 | Obligación | Reconciliar críticamente los fundamentos con las ocho clasificaciones y los aspectos señalados, sin copiarlos | Fundamentos de Kaupamex | `SATISFIED` | Clasificación por elemento (generalizable, histórico, divergente, específico) en el [análisis, §1 y §2](../knowledge-base/research/kaupamex-analysis.md#2-fundamentos-revisados); inconsistencias F-01 a F-14 ([§3](../knowledge-base/research/kaupamex-analysis.md#3-inconsistencias-encontradas)) | — |
| I100-15 | 1.0.0, §15 | Obligación | Analizar la arquitectura documental de Kaupamex | Fundamentos de Kaupamex | `SATISFIED` | [Análisis, §4](../knowledge-base/research/kaupamex-analysis.md#4-arquitectura-documental-de-la-referencia): motor, tema, formato, extensiones, navegación, referencias, metadatos, diagramas, verificadores y áreas | — |
| I100-16 | 1.0.0, §16; criterio en §85 | Entregable | Matriz de reutilización metodológica con los once campos y referencias por repositorio, commit y ruta | Fundamentos de Kaupamex | `SATISFIED` | [Matriz de reutilización](../knowledge-base/research/kaupamex-analysis.md#5-matriz-de-reutilización): ruta y sección en `8fa9ef9`, concepto, propósito, aplicabilidad, adaptación, dependencias, producto, inconsistencias y disposición | — |
| I100-17 | 1.0.0, §17; criterio en §85 | Obligación | Base cognitiva propia, separada de requisitos, código, plan, procedimientos, decisiones y documentación del usuario | Base cognitiva | `SATISFIED` | [Base de conocimiento](../knowledge-base/index.md): conceptos y métodos, no el producto | — |
| I100-18 | 1.0.0, §18; criterio en §85 | Obligación | Integrar los marcos sin procesos duplicados, con prácticas clasificadas y sin citas inventadas | Metodologías | `SATISFIED` | [Integración de marcos, §5](../knowledge-base/methodology/framework-integration.md#5-cualificación-de-las-fuentes-110-20) (fuentes por tipo de consulta) y [§6](../knowledge-base/methodology/framework-integration.md#6-clasificación-de-las-prácticas-100-18) (prácticas obligatorias, recomendadas, opcionales, condicionadas, no aplicables y pendientes) | — |
| I100-19 | 1.0.0, §19 | Obligación | Integrar iterativamente las quince actividades de UML y GRAPPLE, sin cascada ni componentes anticipados | Metodologías | `SATISFIED` | [GRAPPLE, §3](../knowledge-base/methodology/grapple.md#3-las-quince-actividades-de-la-instrucción-frente-a-ehangor) | — |
| I100-20 | 1.0.0, §20; criterio en §85 | Obligación | Distinguir los diez productos de trabajo metodológicos y cómo se aplican | Base cognitiva | `SATISFIED` | [Modelo de productos, §1](../knowledge-base/methodology/work-product-model.md#1-productos-metodológicos) | — |
| I100-21 | 1.0.0, §21 | Actividad | Organizar la base cognitiva desde el inventario real, sin directorios vacíos | Base cognitiva | `SATISFIED` | Cinco carpetas con contenido; `ontology/` y `templates/` no se crean, justificado en el índice de la base | — |
| I100-22 | 1.0.0, §22 | Obligación | Diferenciar estrategia, modelo de negocio, producto, proyecto, versión, iteración y paquete de trabajo | Negocio y producto | `SATISFIED` | [Modelo de negocio, §1](../business/business-model-and-case.md#1-separación-de-responsabilidades-d-24); FND_10 en [proceso y valor, §2](../knowledge-base/foundations/process-and-value.md#2-objetivos-y-entrega-de-valor) | — |
| I100-23 | 1.0.0, §23 | Entregable | Objetivos de negocio candidatos con los nueve campos, sin metas inventadas | Negocio y producto | `PARTIAL` | [Objetivos](../business/business-objectives.md#1-catálogo): OBJ-01 a OBJ-05 con enunciado, medida, fuente, estado y relación con los BReq; sin metas inventadas | Beneficiario, justificación y relaciones con capacidades e iniciativas de cada objetivo |
| I100-24 | 1.0.0, §24; reiterada en 1.1.0, §63 | Entregable | Propuesta de valor más allá de un descargador, con capacidades aceptadas, candidatas, condicionadas y futuras | Negocio y producto | `SATISFIED` | [Visión, §4](../product/vision.md#4-capacidades-del-producto) y [hoja de ruta](../product/product-roadmap.md) (horizontes H1 a H9, incluida la reproducción integrada en H8) | — |
| I100-25 | 1.0.0, §25; reiterada en 1.1.0, §64, y 1.1.1, §86 | Obligación | Preservar las decisiones comerciales aprobadas, mantener abiertas las pendientes y no deducir condiciones | Modelo comercial | `SATISFIED` | [Modelo de negocio, §3 y §4](../business/business-model-and-case.md#3-modelo-comercial-aprobado); D-25 a D-28 pendientes en el registro de decisiones | — |
| I100-26 | 1.0.0, §26 | Obligación | Jerarquía propia desde FND_05 y FND_10, con relaciones de muchos a muchos | Jerarquía de requisitos | `SATISFIED` | [Jerarquía de requisitos](../knowledge-base/foundations/requirements-hierarchy.md), §2 a §4 | — |
| I100-27 | 1.0.0, §27 | Obligación | Evaluar los niveles BR, BReq, UC, FR y RNF, con los objetivos por encima y los SUP preservados | Jerarquía de requisitos | `SATISFIED` | [Jerarquía, §2 a §4](../knowledge-base/foundations/requirements-hierarchy.md#2-niveles); requisito de stakeholder evaluado y no creado, con justificación ([modelo de productos, §2](../knowledge-base/methodology/work-product-model.md#2-población-reconciliada)) | — |
| I100-28 | 1.0.0, §28; criterio en §87 | Obligación | Analizar individualmente las BR con los doce campos y detectar las ambiguas, compuestas, redundantes, contradictorias, incompletas, dependientes, no trazadas o técnicas | Jerarquía de requisitos | `PARTIAL` | [Clasificación, §2](../requirements/requirements-classification.md#2-reglas-de-negocio): tipo y modalidad de las 55; 15 compuestas; contradicciones BR-13 frente a D-16 y BR-22 (H-03) | Alcance, justificación, condiciones y UC afectados por regla; revisión de las categorías ambigua, redundante, incompleta, dependiente, no trazada y técnica |
| I100-29 | 1.0.0, §29; criterio en §87 | Entregable | Catálogo de BReq con los diez campos, separando los derivados de decisiones aprobadas de los que requieren aprobación | Jerarquía de requisitos | `PARTIAL` | [Requisitos de negocio, §1](../requirements/business-requirements.md#1-catálogo): BReq-01 a BReq-07 con enunciado, medida, objetivo, reglas, UC y estado | Necesidad de procedencia, beneficiario y alcance de cada BReq; distinguir los que derivan de decisiones aprobadas |
| I100-30a | 1.0.0, §30; criterio en §87 | Obligación | Preservar los 43 identificadores UC y sus estados, sin reutilizar retirados, renumerar ni aprobar candidatos | Casos de uso y flujos | `SATISFIED` | `check_requirements_model.py`: 43 identificadores; 38 aceptados, 3 candidatos, 2 retirados, como en el predecesor | — |
| I100-30b | 1.0.0, §30 | Obligación | Revisar la completitud de los UC desde las diez perspectivas del §30 | Casos de uso y flujos | `PARTIAL` | Objetivos, procesos y capacidades por UC en la [matriz descendente](../requirements/traceability.md#3-matriz-descendente); actores y sucesos externos y temporales en el [análisis, §4](../requirements/requirements-analysis.md#4-identificación-sistemática-de-casos-de-uso); reglas desencadenadoras en la clasificación | Revisión registrada desde las entidades del dominio y las excepciones |
| I100-31 | 1.0.0, §31 | Obligación | Preservar UC-41 a UC-43 como candidatos y examinar su coherencia sin aprobarlos | Casos de uso y flujos | `SATISFIED` | Candidatos en el [modelo de casos de uso](../requirements/use-case-model.md#43-casos-de-uso-candidatos-instrucción-270), con BReq y proceso propios | — |
| I100-32 | 1.0.0, §32; criterio en §87 | Obligación | Analizar los flujos sin mezclar definición, aprobación, aplicabilidad, implementación, verificación y aceptación | Casos de uso y flujos | `PARTIAL` | 437 flujos con estado de implementación; la [matriz de completitud](../requirements/use-case-model.md#5-matriz-de-completitud) separa definición, implementación y verificación | Aplicabilidad y aceptación como dimensiones propias; la aprobación comparte el campo «Estado» con la definición |
| I100-33 | 1.0.0, §33; criterio en §87 | Obligación | Derivar FR como obligaciones verificables, sin convertir cada paso narrativo en un FR | Derivación de FR | `NONCOMPLIANT` | Procedimiento cualificado con 14 pasos y 10 casos ([FR, §5](../requirements/functional-requirements.md#5-procedimiento-de-derivación-cualificado-111)); los 133 FR siguen siendo uno por paso | Atomización semántica (1.5.0) |
| I100-34 | 1.0.0, §34; criterio en §87 | Obligación | Analizar individualmente los SUP, clasificar su naturaleza real y expresar los atributos de calidad como condiciones verificables cuando haya información | Jerarquía de requisitos | `PARTIAL` | [Clasificación, §3](../requirements/requirements-classification.md#3-requisitos-suplementarios): por categoría FURPS+ con las excepciones individuales; sin renumerar ni inventar umbrales | Registro por SUP de su clase y, donde haya información, su condición verificable |
| I100-35 | 1.0.0, §35 | Obligación | Reconciliación descendente y ascendente con las nueve categorías de resultado | Trazabilidad | `SATISFIED` | [Matriz descendente](../requirements/traceability.md#3-matriz-descendente) y [análisis ascendente](../requirements/traceability.md#4-análisis-ascendente), con las nueve categorías | — |
| I100-36 | 1.0.0, §36; criterio en §86 | Actividad | Inventariar los modelos existentes y clasificarlos con los siete estados del §36 | Modelos de análisis | `PARTIAL` | [Inventario de modelos](../analysis/index.md#1-inventario-de-modelos) completo, con etiquetas propias (existía, parcial, consolidado, nuevo) | Correspondencia con `EXISTING`, `PARTIAL`, `DIVERGENT`, `ABSENT`, `PROPOSED`, `NOT_APPLICABLE` y `UNVERIFIED` |
| I100-37 | 1.0.0, §37; criterio en §86 | Entregable | Contexto del producto: frontera y elementos externos, sin componentes técnicos | Modelos de análisis | `SATISFIED` | [Contexto del sistema](../analysis/system-context.md) | — |
| I100-38 | 1.0.0, §38; criterio en §86 | Entregable | Modelo de actores por objetivos, diferenciado de stakeholders, roles y componentes, con los ocho campos | Modelos de análisis | `PARTIAL` | [Actores, §1](../analysis/actors.md#1-actores-del-producto): clase, objetivos, UC y proceso; actores del proyecto separados | Condiciones particulares, generalizaciones y evidencia por actor; diferencia explícita con stakeholder, beneficiario y componente interno |
| I100-39 | 1.0.0, §39; criterio en §86 | Entregable | Modelo de procesos que produzcan valor, distinguidos de procedimientos y actividades internas | Modelos de análisis | `SATISFIED` | [Procesos](../analysis/processes.md): P1 a P6; procedimientos separados (§3); P5 y P6 sin actividades porque sus UC son futuros o candidatos (brecha registrada) | — |
| I100-40 | 1.0.0, §40 | Obligación | Elegir la representación por la naturaleza del conocimiento, sin duplicar UML y BPMN | Modelos de análisis | `SATISFIED` | [Integración de marcos, §6](../knowledge-base/methodology/framework-integration.md#6-clasificación-de-las-prácticas-100-18): BPMN opcional; los procesos se modelan con diagramas de actividades | — |
| I100-41 | 1.0.0, §41; criterio en §86 | Entregable | Modelo de capacidades independiente de la organización del código | Modelos de análisis | `SATISFIED` | [Capacidades](../analysis/capabilities.md): C01 a C18 y su relación con la arquitectura (§3) | — |
| I100-42 | 1.0.0, §42; criterio en §86 | Entregable | Modelo conceptual del dominio: examinar los conceptos candidatos y distinguir entidades, valores, roles, eventos, estados y recursos | Modelos de análisis | `PARTIAL` | [Modelo conceptual, §2](../analysis/domain-model.md#2-conceptos): 14 conceptos con regla e implementación | Disposición de los veinte conceptos candidatos del §42 (Execution, Attempt, Artifact, Model, Device, Resource, Access…) y su clase conceptual |
| I100-43 | 1.0.0, §43; criterio en §86 | Entregable | Diccionario canónico con los diez campos y las doce distinciones del §43 | Modelos de análisis | `PARTIAL` | [Vocabulario](../architecture/00-vocabulary.md): 144 términos con significado y términos que no se usan; distinciones resueltas en [ambigüedades](../analysis/domain-model.md#3-ambigüedades) A-01 a A-03 y en la jerarquía | Ámbito, relaciones, reglas, ciclo de vida, procedencia y estado por concepto; distinciones Execution/Attempt, Model/Model Installation y Voice/Voice Profile |
| I100-44 | 1.0.0, §44; criterio en §86 | Entregable | Modelos de estados de los conceptos con ciclo de vida significativo | Modelos de análisis | `PARTIAL` | 2 modelos ([comportamiento, §1](../analysis/behavior-models.md#1-modelos-de-estados)); brechas G-01 a G-03 | Modelos de la cola, del resultado y del acceso comercial (PR-01, PR-02) |
| I100-45 | 1.0.0, §45; criterio en §86 | Entregable | Modelos de interacción de análisis de caja negra | Modelos de análisis | `PARTIAL` | 5 secuencias; brecha G-04 | Secuencias de 6 flujos (PR-03) |
| I100-46 | 1.0.0, §46 | Obligación | Evaluar tablas y árboles de decisión, invariantes, dependencias entre reglas y contratos de operación | Modelos de análisis | `PENDING` | Búsqueda en `docs/source/` (2026-11-27) de esas representaciones: ninguna evaluación registrada; la clasificación de reglas no la sustituye | Evaluación registrada de esas representaciones para las reglas compuestas |
| I100-47 | 1.0.0, §47; criterio en §88 | Obligación | Organizar la documentación por responsabilidades y autoridades | Arquitectura documental | `SATISFIED` | Áreas por responsabilidad en `docs/source/`; [inventario documental](../engineering/documentation-strategy.md#1-inventario-documental) | — |
| I100-48 | 1.0.0, §48 | Obligación | Determinar la estructura documental desde el inventario, sin crear todos los directorios candidatos | Arquitectura documental | `SATISFIED` | `docs/source/` con áreas con contenido ([informe final, respuestas 40 y 41](succession/final-report.md#documentación-y-dependencias)) | — |
| I100-49 | 1.0.0, §49 | Obligación | Sistema documental con Sphinx y Furo, MyST evaluado y Markdown preservado | Arquitectura documental | `SATISFIED` | Sphinx, Furo, MyST y sphinxcontrib-mermaid fijados en `uv.lock` | — |
| I100-50 | 1.0.0, §50; criterio en §88 | Obligación | Preservar los diagramas válidos y comprobar su construcción | Arquitectura documental | `SATISFIED` | Diagramas Mermaid construidos con `-W` en la verificación `docs` | — |
| I100-51 | 1.0.0, §51 | Obligación | Evaluar metadatos útiles y diferenciar las versiones del documento, de la instrucción y del producto | Arquitectura documental | `SATISFIED` | [Gestión de configuración, §2](../engineering/configuration-management.md#2-ciclos-de-vida-52) y [§7](../engineering/configuration-management.md#7-metadatos-58) | — |
| I100-52 | 1.0.0, §52; criterio en §88 | Obligación | Adaptar los verificadores sin pérdidas y con pruebas negativas | Arquitectura documental | `SATISFIED` | `check_requirements_model.py` ampliado con 9 pruebas; construcción con `-W` | — |
| I100-53 | 1.0.0, §53; criterio en §88 | Obligación | Construcción documental reproducible que no acepte errores propios y distinga los externos | Arquitectura documental | `SATISFIED` | Verificación `docs` de `run_checks.py`; los avisos del material de terceros se cuentan sin fallar | — |
| I100-54 | 1.0.0, §54 | Entregable | Relaciones semánticas con significado, sin relaciones artificiales | Trazabilidad | `SATISFIED` | [Relaciones semánticas](../knowledge-base/traceability/semantic-relations.md) | — |
| I100-55 | 1.0.0, §55; criterio en §87 | Obligación | Trazabilidad bidireccional de la necesidad a la evidencia | Trazabilidad | `PARTIAL` | `VERIFIES` no se comprueba por prueba (H-07) | Convención de trazabilidad de pruebas (PR-04) |
| I100-56 | 1.0.0, §56 | Entregable | Matriz de completitud del análisis con cuatro completitudes separadas | Trazabilidad | `SATISFIED` | [Matriz de completitud del análisis](../requirements/traceability.md#5-matriz-de-completitud-del-análisis): documental, del análisis, funcional y de verificación | — |
| I100-57 | 1.0.0, §57 | Obligación | Diferenciar solicitudes, hallazgos y demás registros con una disposición verificable, sin segundo backlog | Gobernanza | `SATISFIED` | [Registro S-n y H-n](../requirements/traceability.md#6-solicitudes-de-cambio-y-hallazgos) | — |
| I100-58 | 1.0.0, §58 | Obligación | Reconciliar la gestión con los dominios de PMBOK 8 y separar aprobación, ejecución, verificación y aceptación | Gobernanza | `SATISFIED` | [Plan de continuidad, §3](continuity-plan.md#3-gestión-del-proyecto-con-pmbok-8-58); [gobierno](governance.md) | — |
| I100-59 | 1.0.0, §59; criterio en §90; reiterada en parte en 1.1.0, §65, y 1.1.1, §87 | Obligación | Preservar la hoja de ruta, E3 y U1 a U16 sin iniciarlas, renumerarlas ni duplicarlas, con las propuestas de reconciliación registradas | Planificación | `SATISFIED` | [Plan de continuidad, §1 y §2](continuity-plan.md#1-planificación-preservada-59); U1 a U16 verificadas por `check_requirements_model.py` | — |
| I100-60 | 1.0.0, §60 | Actividad | Inspeccionar el repositorio destino antes de escribir y conservar su contenido válido | Consolidación del predecesor | `NOT_VERIFIED` | No hay registro del estado previo del repositorio destino; el primer commit (`fd20093`) no tiene padres | No comprobable a posteriori; la historia independiente está en I100-04a |
| I100-61 | 1.0.0, §61 | Actividad | Transferencia selectiva conforme a la matriz, sin datos operativos ni cachés | Consolidación del predecesor | `SATISFIED` | `git archive d40f2d1` y exclusiones justificadas ([línea base, §3](succession/provenance-baseline.md#3-qué-se-incorporó-y-qué-se-excluyó-61)) | — |
| I100-62 | 1.0.0, §62; criterio en §84 y §89 | Obligación | Preservar la procedencia: repositorio, SHA, fecha, inventario, disposición, licencias, cambios, diferencias, equivalencia y pendientes | Procedencia | `SATISFIED` | [Línea base de procedencia](succession/provenance-baseline.md), §1 a §6 | — |
| I100-63 | 1.0.0, §63 | Obligación | Migrar las referencias activas a la identidad, conservando las históricas de procedencia | Identidad | `SATISFIED` | ADR-0037; `queued-media-downloader` solo aparece en código y pruebas como procedencia (generador del inventario, fixture del predecesor, protección del entorno real) | — |
| I100-64 | 1.0.0, §64; criterio en §90 | Restricción | Sin rediseñar la organización física del código ni imponer arquitecturas o paquetes nuevos | Arquitectura existente | `SATISFIED` | Los mismos 10 paquetes; diferencias limitadas a la identidad y a ffmpeg (I100-05a) | — |
| I100-65 | 1.0.0, §65 | Obligación | Sin pérdida ni apropiación de datos por el cambio de identidad, y sin usar datos reales en las pruebas | Preservación funcional | `SATISFIED` | [ADR-0037, datos existentes](../architecture/decisions/adr-0037-product-identity-ehangor.md#datos-existentes-del-predecesor-65); `tests/job_storage/test_predecessor_queue_database.py`; `tests/real_environment_guard.py` | — |
| I100-66 | 1.0.0, §66; criterio en §89; reiterada en 1.1.0, §62, y en parte en 1.1.1, §84 | Obligación | FFmpeg fuera de `vendor/` y de Git LFS, con los mecanismos para resolverlo y cualificarlo | FFmpeg | `SATISFIED` | ADR-0038; 0 binarios versionados ([registro de dependencias, §4](../engineering/dependency-register.md#4-estado-de-ffmpeg-110)) | — |
| I100-67 | 1.0.0, §67 | Entregable | Inventario de dependencias con sus doce atributos | Dependencias externas | `SATISFIED` | [Registro de dependencias, §1](../engineering/dependency-register.md#1-registro) | — |
| I100-68 | 1.0.0, §68; criterio en §89 | Obligación | Reutilizar los mecanismos existentes de ffmpeg sin administrador general de dependencias | FFmpeg | `SATISFIED` | El localizador de ADR-0006 se conserva; la build gestionada es su segundo paso | — |
| I100-69 | 1.0.0, §69; criterio en §89 | Obligación | Identificar la build exacta, sus hashes, licencias, código fuente y bibliotecas, sin presumir su adecuación comercial | FFmpeg | `SATISFIED` | `third_party/ffmpeg/SOURCE.md`; la adecuación comercial queda abierta (H-10, [registro, §3](../engineering/dependency-register.md#3-pendiente-de-cualificación)) | — |
| I100-70 | 1.0.0, §70; criterio en §89 | Obligación | Alternativa mínima reproducible sin binarios en el repositorio ni `latest` como garantía | FFmpeg | `SATISFIED` | `scripts/acquire_ffmpeg.py` con release fechada y SHA-256 del manifiesto | — |
| I100-71 | 1.0.0, §71 | Restricción | Implementar solo lo indispensable para ffmpeg y dejar como trabajo futuro el resto | FFmpeg | `SATISFIED` | Cambios limitados a la obtención y la verificación (I100-05a) | — |
| I100-72a | 1.0.0, §72; criterio en §89 | Obligación | Comprobar las capacidades de ffmpeg del alcance implementado en el entorno disponible y declarar la ausencia de Windows | FFmpeg | `SATISFIED` | [Registro de dependencias, §2](../engineering/dependency-register.md#2-equivalencia-de-ffmpeg-72): unión, extracción de audio, integridad y cancelación en Linux (`tests/command_line/test_run_command.py`, `tests/workers`); remux fuera del alcance implementado; declaración de la ausencia de Windows | — |
| I100-72b | 1.0.0, §72; criterio en §89 y en el estado objetivo del §96 | Obligación | Capacidades de la build gestionada y Job Objects en Windows real | FFmpeg | `DEFERRED` | El §72 y el §83 de la 1.0.0 prohíben la campaña general de Windows; se ejecuta una sola vez al terminar la implementación ([plan de E2, §7](iteration-plan-e2.md#7-campaña-final-de-validación-en-windows)) | Campaña final de Windows (T42), no autorizada |
| I100-73 | 1.0.0, §73 | Obligación | Retirar Git LFS del sucesor si no es necesario y conservarlo en el predecesor | FFmpeg | `SATISFIED` | Sin `.gitattributes` ni `filter=lfs`; `pre-push` sin Git LFS (`test_push_does_not_depend_on_git_lfs`) | — |
| I100-74 | 1.0.0, §74 | Entregable | Clasificar el conocimiento arquitectónico sin mezclar lo implementado con el diseño objetivo | Arquitectura existente | `SATISFIED` | [Clasificación de la arquitectura, §1 y §2](../architecture/architecture-classification.md#2-conocimiento-arquitectónico-clasificado) | — |
| I100-75 | 1.0.0, §75; criterio en §84 y §90 | Restricción | Preservar los mecanismos funcionales existentes sin sustituirlos | Arquitectura existente | `SATISFIED` | [Mecanismos preservados](../architecture/architecture-classification.md#3-mecanismos-preservados-75); código sin cambios fuera de la identidad y ffmpeg | — |
| I100-76 | 1.0.0, §76; criterio en §90 | Entregable | Preservar y clasificar las decisiones arquitectónicas pendientes sin resolverlas | Arquitectura existente | `SATISFIED` | [Clasificación, §4](../architecture/architecture-classification.md#4-decisiones-arquitectónicas-pendientes-76) | — |
| I100-77 | 1.0.0, §77; criterio en §84 y §89 | Obligación | Conservar la cobertura de pruebas con correspondencia verificable | Pruebas | `SATISFIED` | [Equivalencia de pruebas](succession/test-equivalence.md): 0 pruebas del predecesor sin correspondencia; tres expectativas cambiadas por ADR-0038 | — |
| I100-78 | 1.0.0, §78 | Obligación | Preservar los gates e integrar la verificación documental en stop-on-error | Gates | `SATISFIED` | Siete verificaciones en `run_checks.py` (format, lint, types, architecture, requirements, docs, tests) | — |
| I100-79 | 1.0.0, §79 | Obligación | Preservar los hooks y comprobar los seis comportamientos del §79 | Hooks | `SATISFIED` | `tests/test_git_hooks.py`: mensaje inválido sin commit, gate fallido con su código, cambios pendientes, otro commit que HEAD, publicación satisfactoria y sin Git LFS | — |
| I100-80 | 1.0.0, §80; criterio en §88 | Obligación | Pruebas negativas para cada mecanismo de verificación nuevo o modificado | Pruebas | `SATISFIED` | Negativas de hooks, gates y verificador (H-14 y H-21 corregidos) | — |
| I100-81 | 1.0.0, §81 | Actividad | Verificar desde un clon limpio tras publicar | Clon limpio | `SATISFIED` | [Informe final, §4](succession/final-report.md#4-publicación-y-clon-limpio), sobre `4c76776`, antecesor de `origin/main` | — |
| I100-82 | 1.0.0, §82 | Restricción | No ejecutar pruebas contra datos, colas, descargas o configuraciones reales | Pruebas | `SATISFIED` | `tests/real_environment_guard.py` y su prueba | — |
| I100-83 | 1.0.0, §83 | Restricción | No presentar Linux como evidencia de Windows, Android o iOS; preservar las pruebas de plataforma y registrar las no ejecutadas | Preservación funcional | `SATISFIED` | 10 pruebas `windows` conservadas y deseleccionadas, declaradas en la [equivalencia de pruebas](succession/test-equivalence.md); Windows `NOT_VERIFIED` en el [estado de cierre](succession/final-report.md#3-estado-de-cierre-96) | — |
| I100-86 | 1.0.0, §86 | Criterio | Matriz de brechas, registro de contradicciones y conocimiento pendiente clasificado, sin inventar información para completar modelos | Modelos de análisis | `SATISFIED` | [Matriz de brechas](../analysis/index.md#2-matriz-de-brechas) G-01 a G-08; [ambigüedades](../analysis/domain-model.md#3-ambigüedades) A-01 a A-05; [comportamiento, §3](../analysis/behavior-models.md#3-estados-e-interacciones-que-necesitan-análisis-adicional) | — |
| I100-87 | 1.0.0, §87 | Criterio | Diferenciar las propuestas de las obligaciones aprobadas | Jerarquía de requisitos | `SATISFIED` | Flujos propuestos en columna propia de la [matriz de completitud](../requirements/use-case-model.md#5-matriz-de-completitud); OBJ y BReq marcados como candidatos | — |
| I100-91a | 1.0.0, §91 | Actividad | Commits coherentes, con las convenciones y la identidad Git autorizadas | Publicación | `SATISFIED` | Siete commits por responsabilidad; los 31 mensajes de la historia pasan `check_commit_message.py`; autor y committer autorizados en todos (`git log`) | — |
| I100-91b | 1.0.0, §91 | Restricción | Sin números de tarea, iteración o campaña en los nombres de scripts reutilizables | Publicación | `SATISFIED` | `git ls-files scripts`: 17 rutas, ninguna con números de tarea o de iteración | — |
| I100-92 | 1.0.0, §92 | Entregable | Publicar la línea base y verificar antes de concluir HEAD, rama, remoto, árbol, gates, documentación, hooks, pruebas, clon, procedencia, matrices y pendientes | Publicación | `SATISFIED` | [Informe final, §4](succession/final-report.md#4-publicación-y-clon-limpio); `050afa5` es antecesor de `origin/main` | — |
| I100-93 | 1.0.0, §93 | Entregable | Productos de trabajo que cubran las diecinueve responsabilidades del §93 | Publicación | `SATISFIED` | Las diecinueve tienen autoridad; su calidad se evalúa en sus obligaciones (por ejemplo, I100-43 e I100-44 son parciales) | — |
| I100-94 | 1.0.0, §94 | Entregable | Informe cuantitativo con conteos reales y `NOT_AVAILABLE` justificado | Publicación | `SATISFIED` | [Informe final, §1](succession/final-report.md#1-informe-cuantitativo) | — |
| I100-95 | 1.0.0, §95 | Entregable | Responder las sesenta preguntas con evidencia o pendiente explícito | Publicación | `SATISFIED` | [Informe final, §2](succession/final-report.md#2-respuestas-95): 60 respuestas | — |
| I100-96 | 1.0.0, §96 | Criterio | Informar el estado de cierre con estados reales, sin declarar `VERIFIED` sin evidencia | Condiciones de cierre | `SATISFIED` | [Informe final, §3](succession/final-report.md#3-estado-de-cierre-96): `functional_equivalence` verificado en Linux y Windows `NOT_VERIFIED`. Los componentes del estado objetivo se evalúan en sus obligaciones (Windows: I100-72b) | — |
| I100-97a | 1.0.0, §97 | Entregable | Concluir con una propuesta fundamentada para la siguiente fase | Planificación | `SATISFIED` | [Plan de continuidad, §5](continuity-plan.md#5-propuesta-para-la-siguiente-fase-no-iniciada) | — |
| I100-97b | 1.0.0, §97 | Restricción | No iniciar la siguiente fase | Planificación | `SATISFIED` | Ningún commit entre `050afa5` y el primero de la 1.1.0 (`18a2de0`); la propuesta se declara no iniciada | — |
| I110-01 | 1.1.0, §1 | Apartado | Objetivo principal | Propósito y restricciones | `NOT_APPLICABLE` | Propósito | — |
| I110-02 | 1.1.0, §2 | Apartado | Objetivos específicos | Propósito y restricciones | `NOT_APPLICABLE` | Objetivos desarrollados después | — |
| I110-03 | 1.1.0, §3 | Obligación | Identidad del producto | Identidad | `SATISFIED` | Sin cambios de identidad | — |
| I110-04 | 1.1.0, §4 | Restricción | Restricciones generales | Propósito y restricciones | `SATISFIED` | Sin subagentes, E3, móviles ni dependencias nuevas | — |
| I110-05 | 1.1.0, §5 | Restricción | Continuidad de ejecución | Propósito y restricciones | `SATISFIED` | Ejecución continua | — |
| I110-06 | 1.1.0, §6 | Actividad | Estado del repositorio | Consolidación del predecesor | `SATISFIED` | Informe 1.1.0, respuesta 1 | — |
| I110-07 | 1.1.0, §7 | Actividad | Recuperación de investigaciones pendientes | Investigación externa | `SATISFIED` | Investigaciones localizadas en su rama | — |
| I110-08 | 1.1.0, §8 | Obligación | Cualificación de las investigaciones existentes | Investigación externa | `SATISFIED` | Clasificación del conocimiento en cada investigación; H-13 | — |
| I110-09 | 1.1.0, §9 | Obligación | Preservación y publicación | Publicación | `SATISFIED` | `bb96157` integrado | — |
| I110-10 | 1.1.0, §10 | Actividad | Recuperación de las obligaciones originales | Reconciliación de instrucciones | `SATISFIED` | Obligaciones reconstruidas del texto de la 1.0.0 | — |
| I110-11 | 1.1.0, §11 | Entregable | Matriz canónica de cumplimiento | Reconciliación de instrucciones | `SATISFIED` | Esta matriz; en la 1.1.0 solo por ámbitos, completada con obligaciones individuales | — |
| I110-12 | 1.1.0, §12 | Entregable | Reconciliación cuantitativa | Reconciliación de instrucciones | `SATISFIED` | Reconciliación cuantitativa (§4) | — |
| I110-13 | 1.1.0, §13 | Actividad | Obtención de la referencia | Fundamentos de Kaupamex | `SATISFIED` | Referencia comprobada | — |
| I110-14 | 1.1.0, §14 | Obligación | Alcance obligatorio del análisis | Fundamentos de Kaupamex | `SATISFIED` | Árbol inventariado por elemento con estado ([inventario](../knowledge-base/research/kaupamex-inventory.md)); resuelto en la 1.1.1 (I111-19) | — |
| I110-15 | 1.1.0, §15 | Entregable | Inventario de la base cognitiva | Fundamentos de Kaupamex | `SATISFIED` | Cobertura con denominadores (análisis, §7) | — |
| I110-16 | 1.1.0, §16 | Obligación | Fundamentos FND_00–FND_10 | Fundamentos de Kaupamex | `SATISFIED` | Análisis, §10 | — |
| I110-17 | 1.1.0, §17 | Obligación | Normativa y estándares | Normativa de referencia | `SATISFIED` | 54 / 54 elementos de normativa con estado; resuelto en la 1.1.1 (I111-21) | — |
| I110-18 | 1.1.0, §18 | Obligación | Plantillas y productos reales | Fundamentos de Kaupamex | `SATISFIED` | Análisis, §9 | — |
| I110-19 | 1.1.0, §19 | Obligación | Reconstrucción de la cadena metodológica | Fundamentos de Kaupamex | `SATISFIED` | Análisis, §11 | — |
| I110-20 | 1.1.0, §20 | Obligación | Fuentes y marcos | Metodologías | `SATISFIED` | Integración de marcos, §5 | — |
| I110-21 | 1.1.0, §21 | Obligación | BABOK | Metodologías | `SATISFIED` | Integración de marcos, §7 | — |
| I110-22 | 1.1.0, §22 | Obligación | PMBOK 8 | Metodologías | `SATISFIED` | Integración de marcos, §8 | — |
| I110-23 | 1.1.0, §23 | Obligación | UML, GRAPPLE y modelado de negocios | Metodologías | `SATISFIED` | Figuras inspeccionadas visualmente en la 1.1.1 (I111-28) | — |
| I110-24 | 1.1.0, §24 | Obligación | COSMIC | Metodologías | `SATISFIED` | Integración de marcos, §10 | — |
| I110-25 | 1.1.0, §25 | Obligación | Clean Code y fundamentos arquitectónicos | Metodologías | `SATISFIED` | Integración de marcos, §11 | — |
| I110-26 | 1.1.0, §26 | Obligación | Naturaleza de la investigación | Thyrox | `SATISFIED` | Análisis de Thyrox, §2 | — |
| I110-27 | 1.1.0, §27 | Obligación | Inspección de mecanismos | Thyrox | `PARTIAL` | Mecanismos priorizados con interfaz, dependencias y pruebas en la 1.1.1 (I111-33) | Ver I111-33 |
| I110-28 | 1.1.0, §28 | Obligación | Verificadores documentales candidatos | Thyrox | `SATISFIED` | Análisis de Thyrox, §3 | — |
| I110-29 | 1.1.0, §29 | Obligación | Mecanismos adicionales de investigación prioritaria | Thyrox | `SATISFIED` | Análisis de Thyrox, §3 | — |
| I110-30 | 1.1.0, §30 | Obligación | Contratos Provider–Consumer | Thyrox | `SATISFIED` | Análisis de Thyrox, §5 | — |
| I110-31 | 1.1.0, §31 | Entregable | Responsabilidad de la investigación | Investigación externa | `SATISFIED` | [Metodología](../knowledge-base/methodology/external-research.md) | — |
| I110-32 | 1.1.0, §32 | Obligación | Tipos de conocimiento | Investigación externa | `SATISFIED` | Ídem, §2 | — |
| I110-33 | 1.1.0, §33 | Obligación | Secuencia de investigación | Investigación externa | `SATISFIED` | Ídem, §3 | — |
| I110-34 | 1.1.0, §34 | Obligación | Investigación de repositorios externos | Investigación externa | `SATISFIED` | Ídem, §4 | — |
| I110-35 | 1.1.0, §35 | Obligación | Afirmaciones de ausencia | Investigación externa | `SATISFIED` | Ídem, §5 | — |
| I110-36 | 1.1.0, §36 | Obligación | Aplicación a las investigaciones existentes | Investigación externa | `SATISFIED` | Ídem, §7 | — |
| I110-37 | 1.1.0, §37 | Obligación | Objetivo | Productos de trabajo | `SATISFIED` | [Modelo de productos](../knowledge-base/methodology/work-product-model.md) | — |
| I110-38 | 1.1.0, §38 | Obligación | Inventario candidato | Productos de trabajo | `SATISFIED` | Ídem, §2 | — |
| I110-39 | 1.1.0, §39 | Obligación | Contrato de cada producto de trabajo | Productos de trabajo | `SATISFIED` | Ídem, §3 | — |
| I110-40 | 1.1.0, §40 | Obligación | Relaciones semánticas | Trazabilidad | `SATISFIED` | Relaciones, §4 | — |
| I110-41 | 1.1.0, §41 | Restricción | Preservación de autoridades existentes | Jerarquía de requisitos | `SATISFIED` | Ningún identificador ni estado cambiado | — |
| I110-42 | 1.1.0, §42 | Obligación | Requisitos funcionales preliminares | Derivación de FR | `SATISFIED` | FR, §4.1 | — |
| I110-43 | 1.1.0, §43 | Obligación | Cobertura semántica | Derivación de FR | `SATISFIED` | FR, §4.2 | — |
| I110-44 | 1.1.0, §44 | Obligación | Cualificación de los FR | Derivación de FR | `SATISFIED` | FR, §4.3 y §4.4 | — |
| I110-45 | 1.1.0, §45 | Obligación | Restricciones externas cambiantes | Jerarquía de requisitos | `SATISFIED` | Investigación externa, §6; H-16 | — |
| I110-46 | 1.1.0, §46 | Obligación | Inventario documental actual | Arquitectura documental | `SATISFIED` | Estrategia documental, §1 | — |
| I110-47 | 1.1.0, §47 | Obligación | Dirección documental hacia reStructuredText | Arquitectura documental | `SATISFIED` | Estrategia documental, §4 | — |
| I110-48 | 1.1.0, §48 | Obligación | Preparación de verificadores | Arquitectura documental | `SATISFIED` | Estrategia documental, §3; rechazo de población vacía | — |
| I110-49 | 1.1.0, §49 | Obligación | Sphinx y PlantUML | Arquitectura documental | `SATISFIED` | Estrategia documental, §6 | — |
| I110-50 | 1.1.0, §50 | Obligación | Organización documental candidata | Arquitectura documental | `SATISFIED` | Estrategia documental, §7 | — |
| I110-51 | 1.1.0, §51 | Obligación | Contrato de veredictos | Verificación y evidencia | `SATISFIED` | Modelo de verificación, §2 | — |
| I110-52 | 1.1.0, §52 | Obligación | Cobertura de verificadores | Verificación y evidencia | `SATISFIED` | Ídem, §3 | — |
| I110-53 | 1.1.0, §53 | Obligación | Stop-on-error | Verificación y evidencia | `SATISFIED` | Ídem, §4 | — |
| I110-54 | 1.1.0, §54 | Obligación | Verificación incremental e integral | Verificación y evidencia | `SATISFIED` | Ídem, §5 | — |
| I110-55 | 1.1.0, §55 | Obligación | Pruebas negativas | Verificación y evidencia | `SATISFIED` | Ídem, §7; 8 pruebas negativas nuevas | — |
| I110-56 | 1.1.0, §56 | Obligación | Investigación de antecedentes | Verificación y evidencia | `SATISFIED` | Ídem, §6 | — |
| I110-57 | 1.1.0, §57 | Obligación | Transformación de hallazgos en prevención | Verificación y evidencia | `SATISFIED` | Ídem, §6 | — |
| I110-58 | 1.1.0, §58 | Obligación | Clasificaciones | Aplicabilidad | `SATISFIED` | [Matriz de aplicabilidad](../knowledge-base/research/applicability-matrix.md) | — |
| I110-59 | 1.1.0, §59 | Obligación | Información mínima | Aplicabilidad | `SATISFIED` | Ídem, §2 y §3 | — |
| I110-60 | 1.1.0, §60 | Obligación | Dimensiones independientes | Aplicabilidad | `SATISFIED` | Ídem, §1 | — |
| I110-61 | 1.1.0, §61 | Obligación | Reconciliación de la obligación original | FFmpeg | `SATISFIED` | Registro de dependencias, §4 | — |
| I110-62 | 1.1.0, §62 | Obligación | Dirección de tratamiento | FFmpeg | `SATISFIED` | Ídem | — |
| I110-63 | 1.1.0, §63 | Obligación | Alcance estratégico del producto | Planificación | `SATISFIED` | Plan de continuidad, §7 | — |
| I110-64 | 1.1.0, §64 | Obligación | Modelo comercial | Modelo comercial | `SATISFIED` | Plan de continuidad, §7 | — |
| I110-65 | 1.1.0, §65 | Obligación | Horizontes y unidades existentes | Planificación | `SATISFIED` | Plan de continuidad, §7 | — |
| I110-66 | 1.1.0, §66 | Obligación | Reconciliación de pendientes | Gobernanza | `SATISFIED` | Plan de continuidad, §8 | — |
| I110-67 | 1.1.0, §67 | Obligación | Secuencia candidata | Planificación | `SATISFIED` | Plan de continuidad, §6 | — |
| I110-68 | 1.1.0, §68 | Obligación | Criterios de secuenciación | Planificación | `SATISFIED` | Plan de continuidad, §6 | — |
| I110-69 | 1.1.0, §69 | Entregable | Entregables obligatorios | Publicación | `SATISFIED` | Informe 1.1.0 | — |
| I110-70 | 1.1.0, §70 | Obligación | Metadatos | Arquitectura documental | `SATISFIED` | Encabezados de responsabilidad y estado | — |
| I110-71 | 1.1.0, §71 | Criterio | Reconciliación | Reconciliación de instrucciones | `SATISFIED` | Informe 1.1.0, §2 | — |
| I110-72 | 1.1.0, §72 | Criterio | Investigación | Fundamentos de Kaupamex | `PARTIAL` | Cobertura medida por elemento; un elemento examinado en parte (I111-20) | Ver I111-20 |
| I110-73 | 1.1.0, §73 | Criterio | Metodología | Metodologías | `SATISFIED` | Integración de marcos y modelo de productos | — |
| I110-74 | 1.1.0, §74 | Criterio | Documentación | Arquitectura documental | `SATISFIED` | Construcción y verificadores | — |
| I110-75 | 1.1.0, §75 | Criterio | Calidad y publicación | Publicación | `SATISFIED` | Informe 1.1.0, §6 | — |
| I110-76 | 1.1.0, §76 | Entregable | Informe cuantitativo | Publicación | `SATISFIED` | Informe 1.1.0, §1 | — |
| I110-77 | 1.1.0, §77 | Entregable | Informe de cumplimiento | Publicación | `SATISFIED` | Informe 1.1.0, §2 | — |
| I110-78 | 1.1.0, §78 | Entregable | Informe de aplicabilidad | Publicación | `SATISFIED` | Informe 1.1.0, §3 | — |
| I110-79 | 1.1.0, §79 | Entregable | Preguntas obligatorias | Publicación | `SATISFIED` | Informe 1.1.0, §4 | — |
| I110-80 | 1.1.0, §80 | Criterio | Estado objetivo | Condiciones de cierre | `PARTIAL` | Referencia de Kaupamex cubierta por elemento; método de derivación cualificado, sin aplicar a los 133 FR | Ver I111-20 y la atomización (1.5.0) |
| I110-81 | 1.1.0, §81 | Apartado | Directiva final | Propósito y restricciones | `NOT_APPLICABLE` | Directiva final | — |
| I111-01 | 1.1.1, §1 | Apartado | Objetivo principal | Propósito y restricciones | `NOT_APPLICABLE` | Propósito; desarrollado en las secciones siguientes | — |
| I111-02 | 1.1.1, §2 | Apartado | Objetivos específicos | Propósito y restricciones | `NOT_APPLICABLE` | Objetivos desarrollados después | — |
| I111-03 | 1.1.1, §3 | Restricción | Principios obligatorios | Propósito y restricciones | `SATISFIED` | Hechos, declaraciones e hipótesis separados; inferencias marcadas como tales ([investigación externa, §8](../knowledge-base/methodology/external-research.md#8-distinciones-de-la-instrucción-111-74-y-75)) | — |
| I111-04 | 1.1.1, §4 | Obligación | Identidad del producto | Identidad | `SATISFIED` | `ehangor` en minúsculas; sin cambios de identidad | — |
| I111-05 | 1.1.1, §5 | Restricción | Restricciones | Propósito y restricciones | `SATISFIED` | Sin credenciales, E3, móviles ni cambios en las referencias; Thyrox sin modificar | — |
| I111-06 | 1.1.1, §6 | Actividad | Continuidad de ejecución | Reconciliación de instrucciones | `SATISFIED` | Ocho lotes con commits propios en la rama `close-qualification-gaps` | — |
| I111-07 | 1.1.1, §7 | Actividad | Verificación del estado real | Reconciliación de instrucciones | `SATISFIED` | Al empezar: `main` = `origin/main` = `5e1af48105de00aa3b2b585385cfc37ce2e02691`; árbol limpio, sin *stash*, hooks instalados (`git_hooks.py check` = 0), sin commits posteriores | — |
| I111-08 | 1.1.1, §8 | Obligación | Resultados que deben preservarse | Reconciliación de instrucciones | `SATISFIED` | Autoridades localizadas y ampliadas, sin duplicados ([disposición, §2](../engineering/document-disposition.md#2-autoridades-existentes-111-83)) | — |
| I111-09 | 1.1.1, §9 | Obligación | Línea base cuantitativa de referencia | Verificación y evidencia | `SATISFIED` | Recalculadas con el verificador: 43 UC (38, 3, 2), 41 / 310 / 86 flujos (437), 213 pasos, 55 BR, 76 SUP, 133 FR; coinciden. Pruebas: registro de cierre | — |
| I111-10 | 1.1.1, §10 | Obligación | Preservación de correcciones | Verificación y evidencia | `SATISFIED` | Las 9 pruebas de las correcciones de la 1.1.0 pasan | — |
| I111-11 | 1.1.1, §11 | Obligación | Revisión de la matriz de cumplimiento | Reconciliación de instrucciones | `SATISFIED` | Obligaciones individuales con tipo; vista por ámbitos generada (§3) | — |
| I111-12 | 1.1.1, §12 | Obligación | Cobertura de instrucciones anteriores | Reconciliación de instrucciones | `PARTIAL` | 178 obligaciones de 1.0.0 y 1.1.0 con procedencia, tipo, ámbito, estado, evidencia y pendiente | Columnas de dependencias y criterio de resolución por obligación |
| I111-13 | 1.1.1, §13 | Obligación | Clasificaciones | Reconciliación de instrucciones | `SATISFIED` | Siete estados y regla de consolidación verificada (5 pruebas y control de anulación) | — |
| I111-14 | 1.1.1, §14 | Actividad | Divide y vencerás | Investigación por lotes | `SATISFIED` | Ocho lotes; cada uno con su commit | — |
| I111-15 | 1.1.1, §15 | Obligación | Inventario y estados de investigación | Investigación por lotes | `SATISFIED` | Estados por elemento ([inventario](../knowledge-base/research/kaupamex-inventory.md)) y por fuente ([aplicabilidad, §5](../knowledge-base/research/applicability-matrix.md#5-estado-de-investigación-y-cobertura-por-fuente-111-82)) | — |
| I111-16 | 1.1.1, §16 | Obligación | Continuidad entre lotes | Investigación por lotes | `SATISFIED` | Fronteras persistidas en el inventario (§2) y en la matriz de aplicabilidad (§5) | — |
| I111-17 | 1.1.1, §17 | Obligación | Evidencia de cobertura | Investigación por lotes | `SATISFIED` | Correspondencia uno a uno comprobada por `reference_inventory.py` (278 / 278) | — |
| I111-18 | 1.1.1, §18 | Actividad | Referencia metodológica | Fundamentos de Kaupamex | `SATISFIED` | Misma referencia `8fa9ef9` comprobada | — |
| I111-19 | 1.1.1, §19 | Obligación | Brecha de cobertura | Fundamentos de Kaupamex | `SATISFIED` | Brecha medida y cerrada por elemento | — |
| I111-20 | 1.1.1, §20 | Obligación | Base cognitiva completa | Fundamentos de Kaupamex | `PARTIAL` | 224 elementos: 42 `QUALIFIED`, 20 `EXAMINED`, 161 `EXCLUDED`, 1 `PARTIALLY_EXAMINED` | Capítulos 3 a 7 de `cosmicnfr.txt` |
| I111-21 | 1.1.1, §21 | Obligación | Investigación normativa completa | Normativa de referencia | `SATISFIED` | 54 elementos: 27 `QUALIFIED`, 26 `EXAMINED`, 1 `EXCLUDED`; [análisis, §13](../knowledge-base/research/kaupamex-analysis.md#13-normativa-cómo-se-establece-aplica-modifica-y-verifica-111) | — |
| I111-22 | 1.1.1, §22 | Obligación | Ejemplos reales | Fundamentos de Kaupamex | `SATISFIED` | [Análisis, §14](../knowledge-base/research/kaupamex-analysis.md#14-ejemplos-reales-ampliados-111-22) | — |
| I111-23 | 1.1.1, §23 | Obligación | Cadena metodológica | Fundamentos de Kaupamex | `SATISFIED` | [Análisis, §15](../knowledge-base/research/kaupamex-analysis.md#15-cadena-metodológica-con-procedimiento-111-23) | — |
| I111-24 | 1.1.1, §24 | Obligación | Lecciones aprendidas | Fundamentos de Kaupamex | `SATISFIED` | [Análisis, §16](../knowledge-base/research/kaupamex-analysis.md#16-lecciones-aprendidas-clasificadas-111-24) | — |
| I111-25 | 1.1.1, §25 | Obligación | Cualificación de las fuentes | Metodologías | `SATISFIED` | Clasificación de fuentes ([integración, §5](../knowledge-base/methodology/framework-integration.md#5-cualificación-de-las-fuentes-110-20)) | — |
| I111-26 | 1.1.1, §26 | Obligación | BABOK | Metodologías | `PARTIAL` | Capítulo 5 completo en propósito y elementos ([integración, §12](../knowledge-base/methodology/framework-integration.md#12-babok-v3-ciclo-de-vida-de-los-requisitos-111-26)) | Elementos de los capítulos 3, 4, 6, 7 y 8 |
| I111-27 | 1.1.1, §27 | Obligación | PMBOK 8 | Metodologías | `SATISFIED` | [Integración, §13](../knowledge-base/methodology/framework-integration.md#13-pmbok-8-configuración-cambios-conocimiento-y-cierre-111-27); sin reglas de nombres atribuidas a PMBOK | — |
| I111-28 | 1.1.1, §28 | Obligación | UML en 24 horas y GRAPPLE | Metodologías | `SATISFIED` | 11 páginas inspeccionadas visualmente ([integración, §14](../knowledge-base/methodology/framework-integration.md#14-uml-en-24-horas-parte-ii-y-grapple-111-28)) | — |
| I111-29 | 1.1.1, §29 | Obligación | Integración de marcos | Metodologías | `SATISFIED` | [Integración, §15](../knowledge-base/methodology/framework-integration.md#15-contrato-de-las-prácticas-integradas-111-29) | — |
| I111-30 | 1.1.1, §30 | Restricción | Naturaleza del Provider | Thyrox | `SATISFIED` | Thyrox no es dependencia; ehangor no se declara consumidor cualificado | — |
| I111-31 | 1.1.1, §31 | Obligación | Reconciliación de la referencia | Thyrox | `SATISFIED` | 55 ramas relacionadas; referencia `5bc5c6b` seleccionada ([Thyrox, §7](../knowledge-base/research/thyrox-analysis.md#7-rama-featureprovider-consolidation-recovery-111-31)) | — |
| I111-32 | 1.1.1, §32 | Obligación | Inventario de verificadores | Thyrox | `SATISFIED` | Poblaciones recalculadas en las dos referencias ([Thyrox, §8](../knowledge-base/research/thyrox-analysis.md#8-poblaciones-recalculadas-111-32)) | — |
| I111-33 | 1.1.1, §33 | Obligación | Investigación prioritaria | Thyrox | `PARTIAL` | Interfaz, dependencias y pruebas de los mecanismos priorizados; 8 suites ejecutadas ([Thyrox, §9](../knowledge-base/research/thyrox-analysis.md#9-mecanismos-priorizados-111-33)) | Mecanismos de `src/hooks/` y `.githooks/`; los `check_*` no priorizados |
| I111-34 | 1.1.1, §34 | Obligación | Resolución de raíces documentales | Thyrox | `SATISFIED` | Brecha demostrada para `doc/` sin `source/` ([Thyrox, §10](../knowledge-base/research/thyrox-analysis.md#10-resolución-de-la-raíz-documental-111-34)) | — |
| I111-35 | 1.1.1, §35 | Obligación | Clasificación de aplicabilidad | Aplicabilidad | `SATISFIED` | Clasificaciones con contrato ([Thyrox, §5 y §9](../knowledge-base/research/thyrox-analysis.md#9-mecanismos-priorizados-111-33)); matriz de aplicabilidad, filas 39 a 43 | — |
| I111-36 | 1.1.1, §36 | Actividad | Obtención de la referencia | Sphinx | `SATISFIED` | `master@035a07c`, versión 9.3.0 beta, BSD ([análisis de Sphinx](../knowledge-base/research/sphinx-analysis.md)) | — |
| I111-37 | 1.1.1, §37 | Obligación | Estructura documental de Sphinx | Sphinx | `SATISFIED` | Árbol de 209 archivos por elemento ([Sphinx, §1](../knowledge-base/research/sphinx-analysis.md#1-árbol-doc-37)) | — |
| I111-38 | 1.1.1, §38 | Obligación | Archivos de investigación obligatoria | Sphinx | `SATISFIED` | 12 / 12 archivos leídos completos ([Sphinx, §2](../knowledge-base/research/sphinx-analysis.md#2-lecturas-obligatorias-38)) | — |
| I111-39 | 1.1.1, §39 | Obligación | Prácticas documentales | Sphinx | `SATISFIED` | Prácticas y `nitpicky` sin copiar excepciones ([Sphinx, §4](../knowledge-base/research/sphinx-analysis.md#4-nitpicky-y-sus-excepciones-39)) | — |
| I111-40 | 1.1.1, §40 | Obligación | Construcción documental | Sphinx | `SATISFIED` | [Sphinx, §3](../knowledge-base/research/sphinx-analysis.md#3-construcción-y-raíces-40); `uv` conservado | — |
| I111-41 | 1.1.1, §41 | Obligación | Gobierno y contribución | Sphinx | `SATISFIED` | [Sphinx, §7](../knowledge-base/research/sphinx-analysis.md#7-gobierno-y-contribución-41) | — |
| I111-42 | 1.1.1, §42 | Obligación | Historial de cambios | Sphinx | `SATISFIED` | [Sphinx, §6](../knowledge-base/research/sphinx-analysis.md#6-registro-de-cambios-changesrst-frente-a-docchanges-42); sin historial comercial inventado | — |
| I111-43 | 1.1.1, §43 | Obligación | Decisiones documentales | Arquitectura documental | `SATISFIED` | [Estrategia, §8](../engineering/documentation-strategy.md#8-dirección-documental-aprobada-111-43); migración no iniciada | — |
| I111-44 | 1.1.1, §44 | Obligación | Estructura candidata | Arquitectura documental | `SATISFIED` | [Estrategia, §9](../engineering/documentation-strategy.md#9-estructura-candidata-con-raíz-doc-111-44-a-46); ningún directorio creado | — |
| I111-45 | 1.1.1, §45 | Obligación | Separación de responsabilidades | Arquitectura documental | `SATISFIED` | Ídem; `compliance/` no reúne el cumplimiento de instrucciones | — |
| I111-46 | 1.1.1, §46 | Restricción | Prioridades de la etapa actual | Arquitectura documental | `SATISFIED` | Sin tutoriales ni manuales de capacidades no aprobadas | — |
| I111-47 | 1.1.1, §47 | Obligación | Plantillas | Arquitectura documental | `SATISFIED` | [Estrategia, §10](../engineering/documentation-strategy.md#10-plantillas-111-47) | — |
| I111-48 | 1.1.1, §48 | Obligación | Recursos gráficos | Arquitectura documental | `SATISFIED` | 22 diagramas clasificados ([estrategia, §11](../engineering/documentation-strategy.md#11-recursos-gráficos-111-48)) | — |
| I111-49 | 1.1.1, §49 | Obligación | Glosario | Arquitectura documental | `SATISFIED` | [Estrategia, §12](../engineering/documentation-strategy.md#12-glosario-111-49) | — |
| I111-50 | 1.1.1, §50 | Obligación | Navegación documental | Arquitectura documental | `SATISFIED` | [Estrategia, §13](../engineering/documentation-strategy.md#13-navegación-111-50) | — |
| I111-51 | 1.1.1, §51 | Obligación | Principio de identidad persistente | Gestión de configuración | `SATISFIED` | [Gestión de configuración, §1](../engineering/configuration-management.md#1-identidad-persistente-51) | — |
| I111-52 | 1.1.1, §52 | Obligación | Separación de ciclos de vida | Gestión de configuración | `SATISFIED` | Siete ciclos ([§2](../engineering/configuration-management.md#2-ciclos-de-vida-52)) | — |
| I111-53 | 1.1.1, §53 | Obligación | Censo de denominaciones documentales | Gestión de configuración | `SATISFIED` | 101 rutas clasificadas ([§3](../engineering/configuration-management.md#3-censo-de-denominaciones-53)) | — |
| I111-54 | 1.1.1, §54 | Obligación | Documentos canónicos | Gestión de configuración | `SATISFIED` | [§4](../engineering/configuration-management.md#4-documentos-canónicos-54); sin sucesiones por instrucción | — |
| I111-55 | 1.1.1, §55 | Obligación | Registros históricos | Gestión de configuración | `SATISFIED` | [§5](../engineering/configuration-management.md#5-registros-históricos-55-y-56) | — |
| I111-56 | 1.1.1, §56 | Obligación | Reconciliación de documentos existentes | Gestión de configuración | `SATISFIED` | Matriz persistente; sin `compliance-1-1-1.md` ni `report-1-1-1.md` | — |
| I111-57 | 1.1.1, §57 | Obligación | Gestión de configuración | Gestión de configuración | `SATISFIED` | [§6](../engineering/configuration-management.md#6-criterios-de-gestión-de-configuración-57) | — |
| I111-58 | 1.1.1, §58 | Obligación | Metadatos documentales | Gestión de configuración | `SATISFIED` | [§7](../engineering/configuration-management.md#7-metadatos-58); sin YAML impuesto | — |
| I111-59 | 1.1.1, §59 | Obligación | Estándar de nomenclatura | Gestión de configuración | `SATISFIED` | [§8](../engineering/configuration-management.md#8-estándar-de-nombres-59); sin comprobador numérico | — |
| I111-60 | 1.1.1, §60 | Obligación | Inventario de dependencias de rutas | Reorganización documental | `SATISFIED` | [Estrategia, §14](../engineering/documentation-strategy.md#14-dependencias-de-rutas-111-60) | — |
| I111-61 | 1.1.1, §61 | Entregable | Matriz de disposición documental | Reorganización documental | `SATISFIED` | [Matriz de disposición](../engineering/document-disposition.md), generada y comprobada uno a uno | — |
| I111-62 | 1.1.1, §62 | Obligación | Separación de cambios | Reorganización documental | `SATISFIED` | [Estrategia, §16](../engineering/documentation-strategy.md#16-separación-de-cambios-111-62) | — |
| I111-63 | 1.1.1, §63 | Obligación | Compatibilidad con los verificadores | Reorganización documental | `SATISFIED` | [Estrategia, §15](../engineering/documentation-strategy.md#15-compatibilidad-de-los-verificadores-111-63) | — |
| I111-64 | 1.1.1, §64 | Obligación | Modelo existente | Productos de trabajo | `SATISFIED` | Modelo existente ampliado ([§6](../knowledge-base/methodology/work-product-model.md#6-contraste-con-las-fuentes-investigadas-111-64)) | — |
| I111-65 | 1.1.1, §65 | Obligación | Contrato semántico | Productos de trabajo | `PARTIAL` | Campos del contrato localizados ([§7](../knowledge-base/methodology/work-product-model.md#7-campos-del-contrato-semántico-111-65)) | Valores por producto de los campos nuevos (identidad, cambio y retirada) donde hoy son comunes |
| I111-66 | 1.1.1, §66 | Obligación | Diferenciación de conceptos | Productos de trabajo | `SATISFIED` | 15 conceptos y 6 contradicciones o diferencias ([§8](../knowledge-base/methodology/work-product-model.md#8-diferenciación-de-conceptos-111-66)) | — |
| I111-67 | 1.1.1, §67 | Obligación | Relaciones semánticas | Trazabilidad | `SATISFIED` | 12 relaciones cualificadas ([relaciones, §5](../knowledge-base/traceability/semantic-relations.md#5-cualificación-de-las-relaciones-111)) | — |
| I111-68 | 1.1.1, §68 | Obligación | Naturaleza del incumplimiento existente | Derivación de FR | `SATISFIED` | [FR, §5.1](../requirements/functional-requirements.md#51-qué-hace-hoy-el-generador-y-qué-no-68) | — |
| I111-69 | 1.1.1, §69 | Obligación | Poblaciones de análisis | Derivación de FR | `SATISFIED` | [FR, §5.2](../requirements/functional-requirements.md#52-poblaciones-de-análisis-69) | — |
| I111-70 | 1.1.1, §70 | Obligación | Procedimiento de derivación | Derivación de FR | `SATISFIED` | 14 pasos ([FR, §5.3](../requirements/functional-requirements.md#53-procedimiento-70)) | — |
| I111-71 | 1.1.1, §71 | Obligación | Casos de cualificación | Derivación de FR | `SATISFIED` | 10 casos con contraejemplos ([FR, §5.4](../requirements/functional-requirements.md#54-casos-de-cualificación-71)); sin reconciliación masiva | — |
| I111-72 | 1.1.1, §72 | Obligación | Identificadores | Derivación de FR | `SATISFIED` | [FR, §6](../requirements/functional-requirements.md#6-identidad-de-los-requisitos-111); nada renumerado | — |
| I111-73 | 1.1.1, §73 | Obligación | Autoridad del catálogo | Derivación de FR | `SATISFIED` | [FR, §7](../requirements/functional-requirements.md#7-autoridad-del-catálogo-111) | — |
| I111-74 | 1.1.1, §74 | Obligación | Metodología de investigación externa | Investigación externa | `SATISFIED` | [Investigación externa, §8](../knowledge-base/methodology/external-research.md#8-distinciones-de-la-instrucción-111-74-y-75) | — |
| I111-75 | 1.1.1, §75 | Obligación | Afirmaciones de ausencia | Investigación externa | `SATISFIED` | Ídem; campos de ausencia completados | — |
| I111-76 | 1.1.1, §76 | Obligación | Preservación durable de evidencia | Verificación y evidencia | `SATISFIED` | [Política de evidencia](../quality/verification-model.md#9-política-de-evidencia); `run_checks.py --record` | — |
| I111-77 | 1.1.1, §77 | Obligación | Stop-on-error | Verificación y evidencia | `SATISFIED` | [Modelo de verificación, §10](../quality/verification-model.md#10-controles-de-la-instrucción-111) | — |
| I111-78 | 1.1.1, §78 | Obligación | Contrato de veredictos | Verificación y evidencia | `SATISFIED` | Ídem; los instrumentos nuevos rehúsan con 2 | — |
| I111-79 | 1.1.1, §79 | Obligación | Controles de anulación | Verificación y evidencia | `SATISFIED` | Cuatro controles de anulación (ídem) | — |
| I111-80 | 1.1.1, §80 | Obligación | Eficiencia de ejecución | Verificación y evidencia | `SATISFIED` | Niveles con el estructural añadido ([§5](../quality/verification-model.md#5-verificación-incremental-e-integral)) | — |
| I111-81 | 1.1.1, §81 | Obligación | Matriz de aplicabilidad | Aplicabilidad | `SATISFIED` | 60 elementos en una sola matriz | — |
| I111-82 | 1.1.1, §82 | Obligación | Dimensiones independientes | Aplicabilidad | `SATISFIED` | Estado de investigación y cobertura como dimensiones ([aplicabilidad, §5](../knowledge-base/research/applicability-matrix.md#5-estado-de-investigación-y-cobertura-por-fuente-111-82)) | — |
| I111-83 | 1.1.1, §83 | Obligación | Autoridades existentes | Reorganización documental | `SATISFIED` | [Disposición, §2](../engineering/document-disposition.md#2-autoridades-existentes-111-83) | — |
| I111-84 | 1.1.1, §84 | Restricción | FFmpeg | FFmpeg | `SATISFIED` | Mecanismo sin cambios; sin binarios ni LFS | — |
| I111-85 | 1.1.1, §85 | Restricción | Alcance funcional | Preservación funcional | `SATISFIED` | Identificadores, estados y criterios sin cambios | — |
| I111-86 | 1.1.1, §86 | Restricción | Modelo comercial | Modelo comercial | `SATISFIED` | D-25 a D-28 pendientes; sin condiciones inventadas | — |
| I111-87 | 1.1.1, §87 | Restricción | Planificación | Planificación | `SATISFIED` | E3, U1 a U16, horizontes y campaña conservados | — |
| I111-88 | 1.1.1, §88 | Obligación | Secuencia operativa | Planificación | `SATISFIED` | [Plan de continuidad, §9](continuity-plan.md#9-continuidad-tras-la-111-84-a-89); ninguna versión posterior iniciada | — |
| I111-89 | 1.1.1, §89 | Obligación | Condiciones para iniciar la infraestructura normativa | Planificación | `SATISFIED` | Doce condiciones evaluadas; 1.2.0 no iniciada (ídem) | — |
| I111-90 | 1.1.1, §90 | Entregable | Productos de trabajo obligatorios | Condiciones de cierre | `SATISFIED` | Las 24 responsabilidades en sus autoridades (respuesta final, §99) | — |
| I111-91 | 1.1.1, §91 | Entregable | Informe operativo | Condiciones de cierre | `SATISFIED` | Respuesta final de la ejecución, no versionada como autoridad | — |
| I111-92 | 1.1.1, §92 | Criterio | Cobertura | Condiciones de cierre | `PARTIAL` | Poblaciones y coberturas con denominador; fronteras individuales | Fronteras abiertas: BABOK (capítulos 3, 4, 6, 7, 8), Thyrox no priorizado, `cosmicnfr.txt` |
| I111-93 | 1.1.1, §93 | Criterio | Gestión documental | Gestión de configuración | `SATISFIED` | §51 a §63 | — |
| I111-94 | 1.1.1, §94 | Criterio | Metodología | Productos de trabajo | `SATISFIED` | §64 a §73 | — |
| I111-95 | 1.1.1, §95 | Criterio | Thyrox | Thyrox | `SATISFIED` | §30 a §35; ehangor no declarado consumidor cualificado | — |
| I111-96 | 1.1.1, §96 | Criterio | Calidad | Verificación y evidencia | `SATISFIED` | Registro de cierre: siete verificaciones con código 0 | — |
| I111-97 | 1.1.1, §97 | Actividad | Commits | Publicación | `SATISFIED` | Commits por responsabilidad, identidad vigente, sin `--reset-author` | — |
| I111-98 | 1.1.1, §98 | Actividad | Publicación | Publicación | `SATISFIED` | Rama, HEAD, remoto, hooks, verificaciones y árbol comprobados; integración `--ff-only` | — |
| I111-99 | 1.1.1, §99 | Entregable | Métricas | Condiciones de cierre | `SATISFIED` | Respuesta final, §99 | — |
| I111-100 | 1.1.1, §100 | Entregable | Preguntas obligatorias | Condiciones de cierre | `SATISFIED` | Respuesta final, 44 respuestas | — |
| I111-101 | 1.1.1, §101 | Criterio | Estado objetivo | Condiciones de cierre | `SATISFIED` | Estados reales en la respuesta final | — |
| I111-102 | 1.1.1, §102 | Apartado | Directiva final | Propósito y restricciones | `NOT_APPLICABLE` | Directiva final | — |
<!-- compliance-obligations:end -->

### 4.1 Correspondencia de los apartados sin fila propia

Cada apartado de las instrucciones tiene al menos una fila en el §4 (con su identificador o con sufijos) o figura en esta tabla. Aquí están los apartados sin obligación propia, los reiterados y los reiterados en parte; los que solo se subdividen se reconocen por sus sufijos en el §4.

| Apartado | Procedencia | Título | Tratamiento | Obligaciones a las que remite |
|---|---|---|---|---|
| I100-01 | 1.0.0, §1 | Objetivo principal | Sin obligación propia: contexto | La preservación de la arquitectura existente, que el apartado anuncia, se evalúa en I100-74 a I100-76 |
| I100-02 | 1.0.0, §2 | Objetivos específicos | Sin obligación propia: contexto | Los quince objetivos se desarrollan en los §3 a §97 |
| I100-60 | 1.0.0, §60 | Preparación del repositorio destino | Reiterada en parte | Historia independiente → I100-04a; la inspección previa es I100-60 |
| I100-84 | 1.0.0, §84 | Criterios de consolidación | Sin obligación propia: criterio que reitera obligaciones | I100-03a, I100-04a, I100-62, I100-09, I100-10, I100-75, I100-77, I100-04c, I100-05e |
| I100-85 | 1.0.0, §85 | Criterios metodológicos | Sin obligación propia: criterio que reitera obligaciones | I100-12a, I100-12b, I100-13, I100-16, I100-18, I100-14, I100-17, I100-20 |
| I100-86 | 1.0.0, §86 | Criterios de análisis | Reiterada en parte | I100-36 a I100-45, I100-35; lo nuevo es I100-86 |
| I100-87 | 1.0.0, §87 | Criterios de requisitos | Reiterada en parte | I100-30a, I100-32, I100-28, I100-29, I100-33, I100-34, I100-04c, I100-55; lo nuevo es I100-87 |
| I100-88 | 1.0.0, §88 | Criterios documentales | Sin obligación propia: criterio que reitera obligaciones | I100-47, I100-50, I100-52, I100-53, I100-80 |
| I100-89 | 1.0.0, §89 | Criterios relativos a FFmpeg | Sin obligación propia: criterio que reitera obligaciones | I100-66, I100-62, I100-68 a I100-70, I100-72a, I100-72b, I100-77 |
| I100-90 | 1.0.0, §90 | Criterios de continuidad | Sin obligación propia: criterio que reitera obligaciones | I100-75, I100-64, I100-76, I100-59, I100-05a, I100-05b, I100-04b |
| I100-92 | 1.0.0, §92 | Publicación de la línea base | Reiterada en parte | Sin force ni bypass → I100-05c e I100-05d; lo nuevo es I100-92 |
| I100-96 | 1.0.0, §96 | Estado esperado | Reiterada en parte | Cada componente del estado objetivo → su obligación (Windows: I100-72b); lo nuevo es I100-96 |
| I100-97 | 1.0.0, §97 | Directiva final | Reiterada en parte | Publicación → I100-92; pendientes → I100-59; lo nuevo es I100-97a e I100-97b |

## 5. Reconciliación cuantitativa

### 5.1 Obligaciones de las instrucciones

Unidades que no se mezclan: **apartado** (sección numerada de una instrucción, contado en el texto de la instrucción) y **obligación individual** (fila del §4). Un apartado reiterado o sin obligación no es una obligación; una obligación reiterada cuenta una vez, en su primera procedencia. No se publica ningún porcentaje: los estados se cuentan en obligaciones.

Reconciliación en curso por lotes en la 1.2.0: la 1.0.0 está reconciliada; las filas de la 1.1.0 y la 1.1.1 conservan todavía la unidad «apartado» de la 1.1.1.

| Instrucción | Apartados | Con fila propia | Sin obligación propia | Reiterados | Reiterados en parte | Obligaciones |
|---|---|---|---|---|---|---|
| 1.0.0 | 97 | 90 (9 subdivididos) | 7 (2 de contexto, 5 criterios) | 0 | 6 | 106 |

| Instrucción | `SATISFIED` | `PARTIAL` | `PENDING` | `DEFERRED` | `NOT_VERIFIED` | `NONCOMPLIANT` | `NOT_APPLICABLE` | Total |
|---|---|---|---|---|---|---|---|---|
| 1.0.0 | 85 | 14 | 1 | 1 | 4 | 1 | 0 | 106 |

### 5.2 Poblaciones del producto (1.1.1)

Recalculada el 2026-11-27 con las funciones de `scripts/check_requirements_model.py` (`use_case_rows`, `functional_requirements`, `defined_identifiers`) al iniciar la 1.1.1, sobre `5e1af48`. Las referencias históricas no se imponen: se comparan.

| Elemento | Unidad | Referencia | Recalculado | Diferencia |
|---|---|---|---|---|
| Identificadores UC | Identificador | 43 | 43 | — |
| UC aceptados / candidatos / retirados | Especificación o identificador | 38 / 3 / 2 | 38 / 3 / 2 | — |
| Flujos básicos / alternativos / de excepción | Flujo | 41 / 310 / 86 | 41 / 310 / 86 | — |
| Total de flujos | Flujo | 437 | 437 | — |
| Pasos de flujos básicos | Paso | 213 | 213 | — |
| BR | Regla | 55 | 55 | — |
| SUP | Requisito | 76 | 76 | — |
| Decisiones | `D-n` | 28 | 28 | (más 38 ADR, otra unidad) |
| Riesgos | Riesgo | 42 | 42 | — |
| Criterios de aceptación | Criterio | 137 | 137 | — |
| FR preliminares | Requisito generado | 133 | 133 | — |
| Pruebas satisfactorias / deseleccionadas | Prueba | 665 / 15 | Ver el [registro de verificación de cierre](../quality/verification-model.md#9-política-de-evidencia) | — |
| Gates | Verificación | 7 | 7 | — |

**Unidades que no se mezclan:** flujos no son pasos; pasos no son FR; obligaciones de las instrucciones no son requisitos del producto; criterios de aceptación no son pruebas.

## 6. Historia de esta autoridad

| Momento | Cambio |
|---|---|
| Instrucción 1.1.0 | Matriz de la 1.0.0 en 32 ámbitos, con el estado al iniciar y tras la 1.1.0 (`succession/compliance-1-0-0.md`, conservada en el historial de Git) |
| Instrucción 1.1.1 | Renombrada a `compliance-matrix.md` y trasladada a `project-management/`; obligaciones individuales de la 1.0.0, la 1.1.0 y la 1.1.1; vista por ámbitos derivada por mecanismo. Los 32 ámbitos ejecutivos se conservan como nombres de ámbito; se añaden los ámbitos de las instrucciones posteriores |
