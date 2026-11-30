.. _project-management-compliance-matrix:

======================
Matriz de cumplimiento
======================

:Responsabilidad: reconciliar, obligación por obligación, el cumplimiento de las instrucciones operativas del Responsable y derivar de ellas el estado de cada ámbito.
:Estado: autoridad persistente. Creada en la instrucción 1.1.0 como matriz de la 1.0.0 por ámbitos (``succession/compliance-1-0-0.md``) y convertida en la 1.1.1 en esta autoridad única: inventario de obligaciones de todas las instrucciones y vista por ámbitos generada. En la 1.2.0 (§77 a §81) su unidad pasó de apartado a obligación individual; en la 1.2.1 (§9, §10 y §87 a §96) se añadieron los cambios autorizados, la vigencia, los criterios de aceptación y la clasificación de lo que falta. En la fase 2 de la 1.2.1 se fijaron los veredictos de la 1.2.0 que dependían del trabajo de esa ejecución, se añadieron las obligaciones de la 1.2.1 y el verificador pasó a leer la matriz en Markdown o en RST. En la 1.3.0 (§104 a §109) se añadieron sus obligaciones con el mismo método, se reconciliaron de forma focalizada las obligaciones históricas afectadas por la reorganización y los incumplimientos pasaron a registrar acción preventiva, estado de resolución y aplicabilidad actual (§5.3). En la 1.4.0 (§176 a §178) se añadieron sus obligaciones con el mismo método, agrupando los apartados que solo reiteran o precisan otros (§2), y se reconciliaron de forma focalizada las obligaciones de visión, negocio, interesados, dominio, RST, Mermaid, FFmpeg, reutilización y agentes, con dos cambios autorizados nuevos (AC-07 y AC-08). En la 1.4.1 (§11) se asentó la publicación de la 1.4.0 y se añadieron sus obligaciones con el mismo método, agrupando los apartados que solo reiteran o precisan otros, con las investigaciones integradas como evidencia, las dependientes del cierre ``PENDING`` y un incumplimiento nuevo (I141-124b, regeneraciones repetidas de una vista generada). En la 1.4.2 la coordinación asentó la publicación de la 1.4.1 (``24ef86f``) y se añadieron sus obligaciones con el mismo método, agrupando en una fila los apartados que precisan un aspecto de cada Parte de investigación, con las investigaciones integradas como evidencia, las dependientes del cierre ``PENDING`` y la eficacia de la medida preventiva de I141-124b por comprobar (I142-151b), sin cerrar ese incumplimiento. En la 1.4.3 se añadieron sus obligaciones con el mismo método sobre ``37adc62`` de la rama de trabajo ``process/agent-development-reconciliation``, con las actividades integradas como evidencia, las que dependen de actividades en curso ``PENDING`` o ``PARTIAL``, la eficacia de la medida preventiva de I141-124b ``PARTIAL`` sin cerrar ese incumplimiento (I143-91) y un incumplimiento nuevo (I143-88, referencias a un documento renombrado rotas en dos fusiones intermedias). Se mantiene con cada instrucción; no se crea una matriz por instrucción. Última comprobación: 2026-11-30, sobre ``6e052e0`` (candidata de cierre) para las filas de la 1.4.3 (antes, ``3ccdddd`` y ``37adc62``); 2026-11-29, sobre ``1f3500a`` de la rama de trabajo de la 1.4.1 (``research/multimedia-and-local-inference``) y, para las filas reconciliadas tras la integración y la auditoría independiente, sobre ``a9ff759`` y las correcciones que la siguen; las filas de la 1.4.2, sobre ``dd03102`` de su rama de trabajo (``research/model-resources-and-native-integration``); las filas de cierre se completan con la configuración examinada.
:Procedencia de las obligaciones: el texto de cada instrucción entregado por el Responsable. Cada obligación conserva la sección de la que procede; no se usa ningún registro de conversaciones y no se inventa contenido que no esté en el texto. Un cambio autorizado (§4.2) procede del texto de una instrucción o de una orden del Responsable que una instrucción posterior o un documento versionado registra; la matriz cita esa fuente.
:Verificación: ``tools/governance/check_compliance.py``, que lee esta matriz en Markdown o en RST con los lectores comunes, comprueba identificadores, columnas, estados, evidencia, clasificación de lo que falta, población declarada, correspondencia, cambios autorizados, criterios y registros de incumplimiento (§5.3), y regenera la vista por ámbitos y las métricas (§2 y §3). Es una comprobación estructural: **no sustituye la auditoría semántica**; no comprueba que una fila sea una obligación individual ni que su estado corresponda a la evidencia.

.. _project-management-compliance-matrix-1-unidades-y-criterios:

1. Unidades y criterios
-----------------------

**Unidad de medida (1.2.0, §77 y §78):** la **obligación individual**, una condición que se puede evaluar con un criterio y un veredicto propios. El **apartado** (sección numerada de una instrucción) no es la unidad: puede no contener ninguna obligación (solo contexto o criterios que repiten otras), contener una o contener varias. Hasta la 1.1.1 la matriz contaba apartados como si fueran obligaciones (280); desde la 1.2.0 cuenta obligaciones y conserva la correspondencia con los apartados (§4.1).

**Cuándo se separan dos obligaciones (1.2.0, §80).** Dentro de un apartado se distinguen dos obligaciones cuando se cumple al menos una de estas condiciones: pueden tener estados diferentes; requieren evidencia diferente; tienen autoridades diferentes; tienen criterios de resolución diferentes; tienen dependencias diferentes; o pueden satisfacerse independientemente. No se divide por viñetas, verbos ni signos de puntuación: una lista de restricciones que se comprueban con la misma evidencia es una sola obligación, y una lista cuyos elementos se comprueban con evidencias distintas se agrupa por evidencia, no por elemento.

**Identificadores.** ``I<instrucción>-<apartado>`` (por ejemplo, ``I100-33`` es la 1.0.0, §33). Un apartado con una sola obligación conserva su identificador histórico sin cambios. Un apartado con varias se subdivide con sufijos de una letra sobre el identificador histórico (``I100-72a``, ``I100-72b``), y entonces ninguna fila conserva el identificador sin sufijo. No se renumera nada. El verificador admite una sola letra (``^I\d{3}-\d{2,3}[a-z]?$``), es decir, hasta veintiséis obligaciones por apartado; el máximo usado está en el §5.1. Si alguna vez no bastara, la alternativa compatible sería ampliar el patrón a dos letras en el verificador, sin cambiar los identificadores existentes; hoy no hace falta.

**Apartados sin obligación propia.** Salen de la población de obligaciones: no tienen fila en el §4 y figuran en la tabla de correspondencia del §4.1 con su procedencia, su tratamiento y las obligaciones a las que remiten. Son de dos clases: **contexto** (objetivo principal, objetivos específicos que se desarrollan en otros apartados) y **criterio que reitera obligaciones** de la misma instrucción (los criterios de aceptación cuyas viñetas repiten, una a una, obligaciones de otros apartados).

**Obligaciones reiteradas (1.2.0, §79).** Una obligación es **reiterada** cuando otro apartado, de la misma instrucción o de una posterior, exige la misma condición sobre el mismo objeto, de modo que una sola comprobación da el veredicto de ambas (por ejemplo, la identidad en minúsculas de la 1.0.0, §3, que repiten la 1.1.0, §3, y la 1.1.1, §4). Una reiterada tiene **una sola fila**, la de su primera procedencia; su columna «Procedencia» enumera todas las demás («reiterada en 1.1.0, §3, y 1.1.1, §4»), y el apartado posterior figura en el §4.1 con tratamiento «Reiterada» y el identificador al que remite. Así el estado es necesariamente coherente (hay un solo veredicto) y no se marca ``NOT_APPLICABLE`` algo que sigue siendo aplicable. Si el apartado posterior añade una condición nueva, esa condición es una obligación propia con el identificador del apartado posterior y el apartado figura en el §4.1 como «Reiterada en parte». **No son reiteradas** las restricciones que cada instrucción impone a su propia ejecución («durante esta instrucción»): aunque el texto se repita, se evalúan sobre periodos y commits distintos y pueden tener estados diferentes.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Tipo
     - Significado
   * - Obligación
     - Lo que debe hacerse o cumplirse
   * - Restricción
     - Lo que no debe hacerse
   * - Entregable
     - Producto de trabajo que debe existir
   * - Criterio
     - Condición de aceptación de la instrucción que no repite otra obligación
   * - Actividad
     - Paso de ejecución cuyo resultado se registra

La **evidencia** es el producto o la comprobación que respalda el estado, y el **veredicto** es el estado. Evidencia admisible: para una actividad de una ejecución pasada, su registro con datos comprobables (SHA, cifras, órdenes) y, cuando es posible, su contraste actual con Git (``git merge-base --is-ancestor``, ``git ls-remote``); para un entregable o una obligación sobre el contenido, la comprobación de que el contenido exigido está, campo por campo, no la existencia del documento; para una conducta que no deja rastro en el repositorio (no usar subagentes, no pedir autorizaciones intermedias, no usar ``--no-verify``), ninguna: su estado es ``NOT_VERIFIED``.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Estado
     - Significado
   * - ``SATISFIED``
     - Satisfecha con evidencia suficiente
   * - ``PARTIAL``
     - Satisfecha en parte
   * - ``PENDING``
     - Aplicable y pendiente
   * - ``DEFERRED``
     - Pospuesta por una decisión fundamentada
   * - ``NOT_VERIFIED``
     - Sin evidencia suficiente para un veredicto
   * - ``NONCOMPLIANT``
     - Hay evidencia de incumplimiento
   * - ``NOT_APPLICABLE``
     - No corresponde, con justificación

La existencia de un documento no basta como evidencia de completitud semántica; una prueba satisfactoria solo es evidencia de lo que verifica; la publicación no demuestra el cumplimiento de la metodología.

**Dimensiones independientes (1.2.1, §10).** La vigencia y el cumplimiento no comparten estado:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dimensión
     - Dónde se representa
     - Valores
   * - Obligación o restricción original
     - Fila del §4 (tipo, enunciado y procedencia). No se reescribe cuando un cambio posterior la afecta, y no se declara inexistente
     - Tipos de esta sección
   * - Excepción, modificación o sustitución autorizada
     - Tabla de cambios autorizados (§4.2): un registro por cambio, con identificador ``AC-NN``, obligaciones afectadas, procedencia, autoridad, alcance y vigencia (``Desde`` y ``Hasta``, en versiones de instrucción). Cada fila afectada cita el cambio
     - **Excepción:** autoriza, dentro de su alcance y su vigencia, una conducta que la obligación prohibía; fuera de ese alcance la obligación rige. **Modificación:** cambia el contenido, el alcance o el plazo de una obligación que sigue vigente. **Sustitución:** la obligación deja de regir desde una fecha y otra la reemplaza
   * - Vigencia
     - Derivada de los cambios por el verificador, no declarada (§3, métricas)
     - Vigente sin cambios; exceptuada, modificada o sustituida en su ejecución; cambiada después de su ejecución
   * - Aplicabilidad
     - ``NOT_APPLICABLE`` solo para lo que no corresponde desde su origen, con justificación; nunca para lo exceptuado, modificado o sustituido. El alcance de un cambio delimita a qué se aplica la obligación durante su vigencia
     - Aplicable; no aplicable con justificación
   * - Veredicto
     - Columna «Estado»
     - Los siete estados de abajo

Un cambio **cubre** una obligación si su vigencia incluye la instrucción de la que procede la obligación, es decir, la ejecución que su veredicto evalúa. Reglas que el verificador comprueba: una obligación cubierta por una sustitución no es ``NONCOMPLIANT`` ni ``PENDING``; una cubierta por una excepción no es ``NONCOMPLIANT`` (si la conducta excede el alcance de la excepción, eso es otra obligación, que se separa); ninguna cubierta es ``NOT_APPLICABLE``. Si el cambio empieza después de la ejecución, el veredicto histórico se conserva y la obligación figura como «cambiada después de su ejecución».

*Por qué una tabla y no un estado o una columna.* Antes de ampliar el modelo se comprobó si bastaba el existente: los siete estados son veredictos, y los dos con contenido temporal o de aplicabilidad (``DEFERRED``, ``NOT_APPLICABLE``) mezclarían vigencia y cumplimiento si se usaran para lo exceptuado o sustituido, que es lo que el §10 prohíbe; las ocho columnas no tienen dónde registrar la autoridad, el alcance y la vigencia de un cambio, y un mismo cambio afecta a varias obligaciones (AC-02 afecta a cuatro). Un registro por cambio, citado desde las filas, evita repetirlo y una columna vacía en casi todas las filas; la vigencia se deriva y no puede contradecir los cambios.

**Veredicto de una obligación de una ejecución anterior.** Una obligación sobre un producto o un resultado (entregable, actividad que deja un producto, obligación de contenido) se evalúa sobre el estado vigente de lo exigido: si una ejecución posterior lo completa o lo corrige, pasa a ``SATISFIED`` citando la autoridad o el commit de esa ejecución, y su evidencia conserva el defecto original (por ejemplo, I120-59 e I120-68 en la 1.2.1). Una restricción o una conducta de una ejecución («durante esta instrucción») se evalúa solo en esa ejecución y no se corrige después. Un cambio autorizado posterior no cambia el veredicto histórico (regla de cobertura de arriba). Las obligaciones de la instrucción en curso que dependen de actividades todavía no realizadas (verificación final, clon limpio, auditoría independiente, integración, publicación, cierre de ramas y respuesta final) quedan ``PENDING`` con la condición exacta, y las restricciones de la ejecución en curso se evalúan sobre la configuración integrada que citan y se recomprueban en la publicada.

**Clasificación de lo que falta (1.2.1, §92, §93 y §95).** La columna «Pendiente» de una obligación no satisfecha empieza por su clase, y el verificador lo exige:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Estado
     - Clases admitidas al inicio de «Pendiente»
   * - ``NOT_VERIFIED``
     - Evidencia no localizada; Evidencia perdida; Evidencia insuficiente; Verificación no ejecutada; Evidencia histórica irrecuperable. Una actividad no realizada es ``PENDING`` o ``NONCOMPLIANT``, no ``NOT_VERIFIED``, y una verificación reproducible se ejecuta
   * - ``PARTIAL``, ``PENDING``
     - Pendiente de la instrucción actual; Pendiente de instrucciones anteriores; Diferida deliberadamente; Fuera del alcance actual; Decisión del Responsable; Bloqueo real
   * - ``DEFERRED``
     - Diferida deliberadamente (no se exige ejecutar trabajo diferido, como E3 o la campaña de Windows, para satisfacer obligaciones de análisis)
   * - ``NONCOMPLIANT``
     - Contiene «Acción correctiva:», aunque la acción sea imposible o esté aplazada; la reclasificación no sustituye a la corrección (§5.3)

**Reiteración y cambios (1.2.1, §91).** Se distinguen: **reiteración** (la misma condición; una fila y todas las procedencias; tratamiento «Reiterada» en el §4.1); **reiteración con cambio de alcance** (el apartado posterior amplía o precisa el objeto sin crear una condición separable, y la fila canónica lo cubre: «Reiterada con cambio de alcance», con lo añadido y dónde se evalúa); **reiteración en parte** (el apartado añade una condición separable, que tiene fila propia); **modificación** y **sustitución** (cambios autorizados del §4.2, que no son reiteraciones); **cambio de autoridad** (la condición procede de una autoridad distinta del texto original, como una orden del Responsable: columna «Autoridad» del §4.2). Ninguna obligación reiterada se cuenta dos veces.

2. Regla de consolidación
-------------------------

El estado de un ámbito es el **más grave** de los estados de sus obligaciones aplicables, en este orden: ``NONCOMPLIANT``, ``PENDING``, ``NOT_VERIFIED``, ``PARTIAL``, ``DEFERRED``, ``SATISFIED``. Un ámbito sin obligaciones aplicables es ``NOT_APPLICABLE``. Por tanto, un ámbito con una sola obligación pendiente o incumplida no puede figurar como satisfecho. Ningún porcentaje se publica sin su unidad (obligaciones) y su denominador (obligaciones aplicables).

**Consolidación de una obligación desde sus criterios (1.2.1, §90).** La jerarquía es ``Instrucción → Apartado → Obligación → Criterio de aceptación → Evidencia → Veredicto``. Una obligación puede tener criterios explícitos con estado propio (§4.3); entonces su estado es el consolidado de sus criterios y el verificador rechaza otro: un ``NONCOMPLIANT`` domina; criterios con el mismo estado dan ese estado; una mezcla de algo satisfecho (``SATISFIED`` o ``PARTIAL``) con algo que falta (``PARTIAL``, ``PENDING`` o ``NOT_VERIFIED``) da ``PARTIAL``; cualquier otra mezcla da el más grave en el orden de los ámbitos (satisfecho y diferido da ``DEFERRED``). Así ningún criterio pendiente queda oculto en un registro agregado. Una obligación sin criterios explícitos tiene un criterio implícito, su enunciado, con su mismo estado. No hace falta una fila por criterio en todas las obligaciones: se descomponen las que tienen condiciones con estados distintos.

**Cualificación del mecanismo (1.2.0, §81).** ``consolidated_state`` y ``compliance_scopes`` de ``tools/governance/check_compliance.py`` (antes en ``scripts/check_requirements_model.py``) cuentan **filas** del §4 por el valor de la columna «Ámbito»: «Obligaciones» es el número de filas, «Aplicables» descuenta las ``NOT_APPLICABLE`` y «Otras» reúne ``PENDING``, ``NOT_VERIFIED`` y ``DEFERRED``. Las cifras solo son cifras de obligaciones si cada fila es una obligación individual; por eso los apartados sin obligación y las reiteraciones no tienen fila (§1), y una reiterada cuenta una vez, en el ámbito de su fila canónica. El mecanismo comprueba identificadores, columnas y estados conocidos y deriva el estado de cada ámbito; **no** descubre obligaciones ausentes, no juzga si una fila es una obligación individual ni si su estado corresponde a la evidencia: eso es revisión semántica, registrada en esta matriz.

3. Vista por ámbitos (generada)
-------------------------------

Calculada a partir del §4 con ``uv run python -m tools.governance.check_compliance --write``; no se edita a mano.

.. compliance-scopes:start

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Ámbito
     - Obligaciones
     - Aplicables
     - ``SATISFIED``
     - ``PARTIAL``
     - ``NONCOMPLIANT``
     - Otras
     - Estado consolidado
   * - Identidad
     - 7
     - 7
     - 6
     - 0
     - 0
     - 1
     - ``PENDING``
   * - Consolidación del predecesor
     - 8
     - 8
     - 7
     - 0
     - 0
     - 1
     - ``NOT_VERIFIED``
   * - Propósito y restricciones
     - 48
     - 48
     - 34
     - 0
     - 0
     - 14
     - ``NOT_VERIFIED``
   * - Publicación
     - 45
     - 45
     - 38
     - 0
     - 1
     - 6
     - ``NONCOMPLIANT``
   * - Verificación y evidencia
     - 79
     - 79
     - 74
     - 3
     - 2
     - 0
     - ``NONCOMPLIANT``
   * - Inventario y disposición
     - 12
     - 12
     - 10
     - 1
     - 0
     - 1
     - ``NOT_VERIFIED``
   * - Fundamentos de Kaupamex
     - 20
     - 20
     - 16
     - 4
     - 0
     - 0
     - ``PARTIAL``
   * - Base cognitiva
     - 3
     - 3
     - 3
     - 0
     - 0
     - 0
     - ``SATISFIED``
   * - Metodologías
     - 30
     - 30
     - 29
     - 1
     - 0
     - 0
     - ``PARTIAL``
   * - Negocio y producto
     - 29
     - 29
     - 29
     - 0
     - 0
     - 0
     - ``SATISFIED``
   * - Modelo comercial
     - 7
     - 7
     - 7
     - 0
     - 0
     - 0
     - ``SATISFIED``
   * - Jerarquía de requisitos
     - 23
     - 23
     - 21
     - 2
     - 0
     - 0
     - ``PARTIAL``
   * - Casos de uso y flujos
     - 7
     - 7
     - 5
     - 2
     - 0
     - 0
     - ``PARTIAL``
   * - Derivación de FR
     - 18
     - 18
     - 17
     - 0
     - 1
     - 0
     - ``NONCOMPLIANT``
   * - Trazabilidad
     - 14
     - 14
     - 13
     - 1
     - 0
     - 0
     - ``PARTIAL``
   * - Modelos de análisis
     - 68
     - 68
     - 62
     - 6
     - 0
     - 0
     - ``PARTIAL``
   * - Arquitectura documental
     - 72
     - 72
     - 71
     - 1
     - 0
     - 0
     - ``PARTIAL``
   * - Gobernanza
     - 8
     - 8
     - 7
     - 1
     - 0
     - 0
     - ``PARTIAL``
   * - Planificación
     - 51
     - 51
     - 50
     - 0
     - 1
     - 0
     - ``NONCOMPLIANT``
   * - Procedencia
     - 1
     - 1
     - 1
     - 0
     - 0
     - 0
     - ``SATISFIED``
   * - Arquitectura existente
     - 8
     - 8
     - 8
     - 0
     - 0
     - 0
     - ``SATISFIED``
   * - Preservación funcional
     - 4
     - 4
     - 4
     - 0
     - 0
     - 0
     - ``SATISFIED``
   * - FFmpeg
     - 22
     - 22
     - 20
     - 1
     - 0
     - 1
     - ``PARTIAL``
   * - Dependencias externas
     - 3
     - 3
     - 3
     - 0
     - 0
     - 0
     - ``SATISFIED``
   * - Pruebas
     - 13
     - 13
     - 13
     - 0
     - 0
     - 0
     - ``SATISFIED``
   * - Gates
     - 6
     - 6
     - 6
     - 0
     - 0
     - 0
     - ``SATISFIED``
   * - Hooks
     - 2
     - 2
     - 2
     - 0
     - 0
     - 0
     - ``SATISFIED``
   * - Clon limpio
     - 8
     - 8
     - 8
     - 0
     - 0
     - 0
     - ``SATISFIED``
   * - Condiciones de cierre
     - 76
     - 76
     - 36
     - 1
     - 0
     - 39
     - ``PENDING``
   * - Reconciliación de instrucciones
     - 56
     - 56
     - 53
     - 3
     - 0
     - 0
     - ``PARTIAL``
   * - Investigación externa
     - 124
     - 124
     - 118
     - 1
     - 0
     - 5
     - ``NOT_VERIFIED``
   * - Normativa de referencia
     - 2
     - 2
     - 2
     - 0
     - 0
     - 0
     - ``SATISFIED``
   * - Thyrox
     - 30
     - 30
     - 28
     - 2
     - 0
     - 0
     - ``PARTIAL``
   * - Productos de trabajo
     - 36
     - 36
     - 36
     - 0
     - 0
     - 0
     - ``SATISFIED``
   * - Aplicabilidad
     - 18
     - 18
     - 18
     - 0
     - 0
     - 0
     - ``SATISFIED``
   * - Investigación por lotes
     - 4
     - 4
     - 4
     - 0
     - 0
     - 0
     - ``SATISFIED``
   * - Sphinx
     - 18
     - 18
     - 18
     - 0
     - 0
     - 0
     - ``SATISFIED``
   * - Gestión de configuración
     - 57
     - 57
     - 49
     - 2
     - 1
     - 5
     - ``NONCOMPLIANT``
   * - Reorganización documental
     - 23
     - 23
     - 23
     - 0
     - 0
     - 0
     - ``SATISFIED``
   * - Herramientas de ingeniería
     - 34
     - 34
     - 34
     - 0
     - 0
     - 0
     - ``SATISFIED``
   * - Normativa propia
     - 17
     - 17
     - 17
     - 0
     - 0
     - 0
     - ``SATISFIED``
   * - Agentes
     - 78
     - 78
     - 60
     - 3
     - 4
     - 11
     - ``NONCOMPLIANT``
   * - Lectura RST
     - 21
     - 21
     - 21
     - 0
     - 0
     - 0
     - ``SATISFIED``
   * - Visión del producto
     - 9
     - 9
     - 9
     - 0
     - 0
     - 0
     - ``SATISFIED``

.. compliance-scopes:end

3.1 Métricas (generadas)
~~~~~~~~~~~~~~~~~~~~~~~~

Calculadas con la misma orden a partir del §4, del §4.2 y del §4.3 (1.2.1, §140). Unidades separadas: la primera tabla cuenta obligaciones por instrucción de procedencia y veredicto; la segunda, las mismas obligaciones por vigencia (derivada de los cambios autorizados) y veredicto; la tercera, criterios de aceptación, explícitos (§4.3) e implícitos (uno por obligación sin criterios explícitos). Las obligaciones diferidas son la columna ``DEFERRED``; las sustituidas, exceptuadas o modificadas, las filas de vigencia; las no aplicables, la columna ``NOT_APPLICABLE``.

.. compliance-metrics:start

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Instrucción
     - Obligaciones
     - ``SATISFIED``
     - ``PARTIAL``
     - ``PENDING``
     - ``DEFERRED``
     - ``NOT_VERIFIED``
     - ``NONCOMPLIANT``
     - ``NOT_APPLICABLE``
   * - 1.0.0
     - 107
     - 89
     - 11
     - 0
     - 1
     - 5
     - 1
     - 0
   * - 1.1.0
     - 83
     - 73
     - 6
     - 1
     - 0
     - 3
     - 0
     - 0
   * - 1.1.1
     - 99
     - 88
     - 3
     - 0
     - 0
     - 7
     - 1
     - 0
   * - 1.2.0
     - 119
     - 115
     - 2
     - 0
     - 0
     - 2
     - 0
     - 0
   * - 1.2.1
     - 137
     - 117
     - 2
     - 0
     - 0
     - 17
     - 1
     - 0
   * - 1.3.0
     - 144
     - 130
     - 0
     - 0
     - 0
     - 13
     - 1
     - 0
   * - 1.4.0
     - 157
     - 148
     - 1
     - 0
     - 0
     - 7
     - 1
     - 0
   * - 1.4.1
     - 136
     - 124
     - 2
     - 0
     - 0
     - 9
     - 1
     - 0
   * - 1.4.2
     - 104
     - 93
     - 0
     - 0
     - 0
     - 11
     - 0
     - 0
   * - 1.4.3
     - 133
     - 113
     - 8
     - 3
     - 0
     - 5
     - 4
     - 0
   * - Total
     - 1219
     - 1090
     - 35
     - 4
     - 1
     - 79
     - 10
     - 0

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Vigencia
     - Obligaciones
     - ``SATISFIED``
     - ``PARTIAL``
     - ``PENDING``
     - ``DEFERRED``
     - ``NOT_VERIFIED``
     - ``NONCOMPLIANT``
     - ``NOT_APPLICABLE``
   * - Vigente sin cambios
     - 1207
     - 1082
     - 35
     - 4
     - 1
     - 76
     - 9
     - 0
   * - Exceptuada en su ejecución
     - 1
     - 1
     - 0
     - 0
     - 0
     - 0
     - 0
     - 0
   * - Modificada en su ejecución
     - 0
     - 0
     - 0
     - 0
     - 0
     - 0
     - 0
     - 0
   * - Sustituida en su ejecución
     - 0
     - 0
     - 0
     - 0
     - 0
     - 0
     - 0
     - 0
   * - Cambiada después de su ejecución
     - 11
     - 7
     - 0
     - 0
     - 0
     - 3
     - 1
     - 0

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Criterios de aceptación
     - Criterios
     - ``SATISFIED``
     - ``PARTIAL``
     - ``PENDING``
     - ``DEFERRED``
     - ``NOT_VERIFIED``
     - ``NONCOMPLIANT``
     - ``NOT_APPLICABLE``
   * - Explícitos (31 obligaciones)
     - 75
     - 49
     - 4
     - 21
     - 0
     - 0
     - 1
     - 0
   * - Implícitos, uno por obligación (1188 obligaciones)
     - 1188
     - 1080
     - 15
     - 4
     - 1
     - 79
     - 9
     - 0
   * - Total
     - 1263
     - 1129
     - 19
     - 25
     - 1
     - 79
     - 10
     - 0

.. compliance-metrics:end

4. Obligaciones individuales
----------------------------

Una fila por obligación individual (§1). La columna «Procedencia» da el apartado de origen y, si la obligación se repite, todas las demás procedencias; la columna «Pendiente» dice la acción y el criterio de resolución de lo que no está satisfecho; las dependencias están en el :ref:`plan de continuidad, §8 <project-management-continuity-plan-8-pendientes-reconciliados-110-66>`. Los estados se revisaron en la 1.2.0 abriendo la evidencia de cada fila; los cambios respecto de la 1.1.1 están en el §6.

.. compliance-obligations:start

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Procedencia
     - Tipo
     - Obligación
     - Ámbito
     - Estado
     - Evidencia
     - Pendiente
   * - I100-03a
     - 1.0.0, §3; reiterada en 1.1.0, §3, y 1.1.1, §4; reiterada en 1.2.0, §4, 1.2.1, §5, 1.3.0, §4, y 1.4.0, §7; reiterada con cambio de alcance en 1.4.1, §6
     - Obligación
     - Nombre ``ehangor`` en minúsculas en textos, títulos, metadatos y diagramas, y como distribución, paquete y comando
     - Identidad
     - ``SATISFIED``
     - ``git grep`` de variantes con mayúsculas (2026-11-28, sobre ``261d966``): ninguna en texto; solo el alias PlantUML ``Ehangor`` de ``analysis/diagrams/system-context-overview.puml``, cuya etiqueta visible es «ehangor» (antes, el identificador Mermaid de ``analysis/system-context.md``), y las variables ``EHANGOR_*``, que son identificadores técnicos (I100-03b). ``pyproject.toml``: distribución y comando ``ehangor``; ADR-0037
     - —
   * - I100-03b
     - 1.0.0, §3; reiterada en 1.1.0, §3, y 1.1.1, §4; reiterada en 1.2.0, §4, 1.2.1, §5, 1.3.0, §4, y 1.4.0, §7; reiterada con cambio de alcance en 1.4.1, §6
     - Obligación
     - Identificadores técnicos con las convenciones de su lenguaje, sin forzar la regla de minúsculas
     - Identidad
     - ``SATISFIED``
     - Ruff con ``N`` (pep8-naming) en la verificación ``lint``; variables de entorno ``EHANGOR_*`` en mayúsculas por convención
     - —
   * - I100-04a
     - 1.0.0, §4; reiterada en §60 y en el criterio del §84
     - Obligación
     - Historia Git independiente, sin importar commits, ramas ni etiquetas del predecesor
     - Consolidación del predecesor
     - ``SATISFIED``
     - ``git rev-list --max-parents=0 HEAD`` = ``fd20093`` (sin padres); sin etiquetas (``git tag``, ``git ls-remote`` de ehangor); :ref:`línea base, §3 <project-management-succession-provenance-baseline-3-que-se-incorporo-y-que-se-excluyo-61>`
     - —
   * - I100-04b
     - 1.0.0, §4; criterio en §90
     - Restricción
     - El predecesor permanece intacto: sin eliminarlo, reescribir su historia ni modificarlo
     - Consolidación del predecesor
     - ``SATISFIED``
     - ``git ls-remote`` del predecesor (2026-11-27): ``main`` en ``d40f2d1b621c…`` y solo la etiqueta preexistente ``t42-candidate-1``, como registra la :ref:`línea base, §1 <project-management-succession-provenance-baseline-1-estado-real-del-predecesor-7>`
     - —
   * - I100-04c
     - 1.0.0, §4; criterio en §84 y §87; reiterada en 1.1.1, §85
     - Obligación
     - Preservar lo heredado: capacidades, requisitos e identificadores, decisiones, riesgos, mecanismos, cobertura de pruebas, evidencia, procedencia, licencias, planificación e investigaciones
     - Consolidación del predecesor
     - ``SATISFIED``
     - Recuento del verificador igual al del predecesor en UC, flujos, BR, SUP, decisiones, riesgos y criterios (:ref:`línea base, §2 <project-management-succession-provenance-baseline-2-referencia-cuantitativa-8>`); :doc:`equivalencia de pruebas </project-management/succession/test-equivalence>`: 0 pruebas sin correspondencia; licencias en la :ref:`línea base, §4 <project-management-succession-provenance-baseline-4-licencias-y-atribuciones-62>`; planificación en I100-59
     - —
   * - I100-05a
     - 1.0.0, §5; criterio en §90
     - Restricción
     - Durante la 1.0.0: sin E3, capacidades nuevas, cambios de estados de aprobación, frameworks gráficos, aplicaciones móviles, rediseño de concurrencia o persistencia ni administrador universal de dependencias
     - Propósito y restricciones
     - ``SATISFIED``
     - Paquete del predecesor (``fd20093``) frente al de ``050afa5``, con el nombre normalizado: 71 líneas distintas, solo en la identidad y en la localización de ffmpeg (``managed_build.py`` sustituye a ``vendored_build.py``); estados de UC sin cambios (38 / 3 / 2)
     - —
   * - I100-05b
     - 1.0.0, §5; criterio en §90
     - Restricción
     - Sin campaña general de Windows ni etiquetas o releases comerciales
     - Propósito y restricciones
     - ``SATISFIED``
     - Sin etiquetas en ehangor (``git ls-remote``); la última ejecución en Windows registrada es del 2026-11-25, sobre el predecesor (:doc:`resultados de T42 </project-management/t42-results>`)
     - —
   * - I100-05c
     - 1.0.0, §5; reiterada en §92
     - Restricción
     - Publicación sin push forzado y sin reescribir commits publicados
     - Publicación
     - ``SATISFIED``
     - ``4c76776`` y ``050afa5``, publicados según el :ref:`informe final, §4 <project-management-succession-final-report-4-publicacion-y-clon-limpio>`, son antecesores de ``origin/main`` (``git merge-base --is-ancestor``)
     - —
   * - I100-05d
     - 1.0.0, §5; reiterada en §92
     - Restricción
     - Sin ``--no-verify``
     - Publicación
     - ``NOT_VERIFIED``
     - Omitir los hooks no deja rastro en Git. Indicio, no prueba: los 8 mensajes de commit de la ejecución (``fd20093`` a ``050afa5``) pasan hoy ``tools/repository/check_commit_message.py`` (2026-11-28; control: un mensaje inválido da código 1)
     - Evidencia histórica irrecuperable: la conducta no deja rastro y no se registró la ejecución de los hooks; no se reconstruye
   * - I100-05e
     - 1.0.0, §5; criterio en §84
     - Restricción
     - Sin credenciales, datos operativos, cookies, tokens ni información privada publicados
     - Propósito y restricciones
     - ``SATISFIED``
     - ``git ls-files`` sin bases, registros, cookies, ``.env`` ni claves, salvo la fixture sintética ``tests/job_storage/fixtures/predecessor-queue-d40f2d1.sqlite3`` (:ref:`línea base, §3 <project-management-succession-provenance-baseline-3-que-se-incorporo-y-que-se-excluyo-61>`)
     - —
   * - I100-05f
     - 1.0.0, §5
     - Restricción
     - Sin mecanismos duplicados, directorios vacíos ni documentos sin contenido sustantivo
     - Propósito y restricciones
     - ``SATISFIED``
     - Los verificadores se ampliaron, no se duplicaron (:ref:`informe final, respuestas 43 y 44 <project-management-succession-final-report-documentacion-y-dependencias>`); Git no versiona directorios vacíos; los documentos más cortos son índices con ``toctree``
     - —
   * - I100-05g
     - 1.0.0, §5
     - Restricción
     - Sin subagentes
     - Propósito y restricciones
     - ``NOT_VERIFIED``
     - Conducta sin rastro en el repositorio. Indicio, no prueba: historia lineal, sin *merges* ni ramas auxiliares registradas antes de la 1.2.0 (``git log --merges``: el primero es ``01fd9c9``); el Responsable atribuye a la 1.2.0 «los cinco agentes utilizados anteriormente» (1.2.1, §3, objetivo 3; declaración). Restricción conservada como antecedente: AC-02 la sustituye desde la 1.2.1, sin efecto sobre este veredicto
     - Evidencia histórica irrecuperable: no se registró la forma de ejecución; no se reconstruye
   * - I100-05h
     - 1.0.0, §5
     - Restricción
     - Sin deuda técnica o documental creada deliberadamente para resolverla después
     - Propósito y restricciones
     - ``NOT_VERIFIED``
     - Intención de la ejecución, sin rastro en el repositorio; separada de I100-05g en la 1.2.1 porque tiene otra vigencia (AC-02 solo sustituye la de subagentes)
     - Evidencia histórica irrecuperable: la intención no se registró; no se reconstruye
   * - I100-06a
     - 1.0.0, §6
     - Obligación
     - Ejecución integral por fases, sin reducir el alcance a un diagnóstico, con los bloqueos documentados y las actividades independientes continuadas
     - Propósito y restricciones
     - ``SATISFIED``
     - Siete commits por fase (``fd20093`` a ``050afa5``); bloqueo de Windows declarado (:ref:`registro de dependencias, §2 <engineering-dependency-register-2-equivalencia-de-ffmpeg-72>`); entregables del §93 presentes (I100-93)
     - —
   * - I100-06b
     - 1.0.0, §6; reiterada en 1.1.0, §53, y en parte en 1.1.1, §77; reiterada en 1.2.0, §98
     - Obligación
     - Ante un fallo: identificar, clasificar, corregir, repetir y conservar evidencia; ningún mecanismo oculta el código de salida real
     - Verificación y evidencia
     - ``SATISFIED``
     - ``run_checks.py`` se detiene en el primer fallo con su código (``test_run_checks_stops_at_the_first_failure_with_its_code``); ``pre-push`` conserva el código del gate (``test_a_failing_gate_stops_the_push_and_keeps_its_exit_code``); procedimiento en el :ref:`caso de desarrollo <engineering-development-case-procedimiento-de-commit-y-publicacion-stop-on-error>`
     - —
   * - I100-06c
     - 1.0.0, §6
     - Restricción
     - Sin solicitar autorizaciones intermedias para decisiones técnicas ordinarias
     - Propósito y restricciones
     - ``NOT_VERIFIED``
     - Conducta de la ejecución que no deja rastro en el repositorio ni en Git
     - Evidencia histórica irrecuperable: conducta de la ejecución sin rastro en el repositorio ni en Git; no se reconstruye
   * - I100-07
     - 1.0.0, §7
     - Actividad
     - Verificar el estado real del predecesor y registrar el SHA completo
     - Consolidación del predecesor
     - ``SATISFIED``
     - :ref:`Línea base, §1 <project-management-succession-provenance-baseline-1-estado-real-del-predecesor-7>`: ``d40f2d1b621c53b7fa1f45beb4294aeff5154e93``; ``git ls-remote`` del predecesor coincide hoy
     - —
   * - I100-08
     - 1.0.0, §8
     - Actividad
     - Recalcular la referencia cuantitativa con los mecanismos existentes y explicar las diferencias
     - Consolidación del predecesor
     - ``SATISFIED``
     - :ref:`Línea base, §2 <project-management-succession-provenance-baseline-2-referencia-cuantitativa-8>`: diferencias explicadas (+1 prueba ``network``, + verificación ``docs``)
     - —
   * - I100-09
     - 1.0.0, §9; criterio en §84
     - Entregable
     - Inventario exhaustivo del predecesor, que distinga fuente, generados, dependencias, datos operativos y temporales
     - Inventario y disposición
     - ``SATISFIED``
     - :doc:`Inventario </project-management/succession/predecessor-inventory>` generado entonces por ``scripts/experiments/predecessor_disposition.py``, hoy ``tools/research/predecessor_disposition.py`` (traslado de la 1.2.0): 359 archivos por tipo, 10 paquetes, 85 módulos, clases, funciones, métodos, pruebas y fixtures
     - —
   * - I100-10
     - 1.0.0, §10; criterio en §84
     - Entregable
     - Matriz de disposición con los diez campos y ningún contenido vigente sin clasificar
     - Inventario y disposición
     - ``SATISFIED``
     - Matriz por archivo con los diez campos del §10; 359 archivos, 0 sin disposición
     - —
   * - I100-11
     - 1.0.0, §11
     - Actividad
     - Obtener y registrar la referencia de Kaupamex sin modificarla, sin copiar su ``.git`` ni incorporarla como submódulo
     - Fundamentos de Kaupamex
     - ``SATISFIED``
     - ``8fa9ef9bf46b…`` registrado con rama y alcance (:ref:`análisis, §7 <knowledge-base-research-kaupamex-analysis-7-referencia-y-cobertura-110>`); sin ``.gitmodules``
     - —
   * - I100-12a
     - 1.0.0, §12; criterio en §85
     - Obligación
     - Inventariar el árbol completo de ``base-cognitiva/``, no solo ``fundamentos/``
     - Fundamentos de Kaupamex
     - ``SATISFIED``
     - 224 elementos con estado en el :doc:`inventario </knowledge-base/research/kaupamex-inventory>`, comprobado contra el commit por ``reference_inventory.py``
     - —
   * - I100-12b
     - 1.0.0, §12; criterio en §85
     - Obligación
     - Clasificar el contenido por las responsabilidades que enumera el §12
     - Fundamentos de Kaupamex
     - ``PARTIAL``
     - Clasificado por 19 categorías de responsabilidad propias
     - Pendiente de instrucciones anteriores: Correspondencia de las 19 categorías con las 17 del §12
   * - I100-13
     - 1.0.0, §13; criterio en §85
     - Obligación
     - Revisar íntegramente FND_00 a FND_10 y su índice
     - Fundamentos de Kaupamex
     - ``SATISFIED``
     - Leídos completos; atributos por fundamento en el :ref:`análisis, §10 <knowledge-base-research-kaupamex-analysis-10-fundamentos-por-atributo-110-16>`
     - —
   * - I100-14
     - 1.0.0, §14; criterio en §85
     - Obligación
     - Reconciliar críticamente los fundamentos con las ocho clasificaciones y los aspectos señalados, sin copiarlos
     - Fundamentos de Kaupamex
     - ``SATISFIED``
     - Clasificación por elemento (generalizable, histórico, divergente, específico) en el :ref:`análisis, §1 y §2 <knowledge-base-research-kaupamex-analysis-2-fundamentos-revisados>`; inconsistencias F-01 a F-14 (:ref:`§3 <knowledge-base-research-kaupamex-analysis-3-inconsistencias-encontradas>`)
     - —
   * - I100-15
     - 1.0.0, §15
     - Obligación
     - Analizar la arquitectura documental de Kaupamex
     - Fundamentos de Kaupamex
     - ``SATISFIED``
     - :ref:`Análisis, §4 <knowledge-base-research-kaupamex-analysis-4-arquitectura-documental-de-la-referencia>`: motor, tema, formato, extensiones, navegación, referencias, metadatos, diagramas, verificadores y áreas
     - —
   * - I100-16
     - 1.0.0, §16; criterio en §85
     - Entregable
     - Matriz de reutilización metodológica con los once campos y referencias por repositorio, commit y ruta
     - Fundamentos de Kaupamex
     - ``SATISFIED``
     - :ref:`Matriz de reutilización <knowledge-base-research-kaupamex-analysis-5-matriz-de-reutilizacion>`: ruta y sección en ``8fa9ef9``, concepto, propósito, aplicabilidad, adaptación, dependencias, producto, inconsistencias y disposición
     - —
   * - I100-17
     - 1.0.0, §17; criterio en §85
     - Obligación
     - Base cognitiva propia, separada de requisitos, código, plan, procedimientos, decisiones y documentación del usuario
     - Base cognitiva
     - ``SATISFIED``
     - :doc:`Base de conocimiento </knowledge-base/index>`: conceptos y métodos, no el producto
     - —
   * - I100-18
     - 1.0.0, §18; criterio en §85
     - Obligación
     - Integrar los marcos sin procesos duplicados, con prácticas clasificadas y sin citas inventadas
     - Metodologías
     - ``SATISFIED``
     - :ref:`Integración de marcos, §5 <knowledge-base-methodology-framework-integration-5-cualificacion-de-las-fuentes-110-20>` (fuentes por tipo de consulta) y :ref:`§6 <knowledge-base-methodology-framework-integration-6-clasificacion-de-las-practicas-100-18>` (prácticas obligatorias, recomendadas, opcionales, condicionadas, no aplicables y pendientes)
     - —
   * - I100-19
     - 1.0.0, §19
     - Obligación
     - Integrar iterativamente las quince actividades de UML y GRAPPLE, sin cascada ni componentes anticipados
     - Metodologías
     - ``SATISFIED``
     - :ref:`GRAPPLE, §3 <knowledge-base-methodology-grapple-3-las-quince-actividades-de-la-instruccion-frente-a-ehangor>`
     - —
   * - I100-20
     - 1.0.0, §20; criterio en §85
     - Obligación
     - Distinguir los diez productos de trabajo metodológicos y cómo se aplican
     - Base cognitiva
     - ``SATISFIED``
     - :ref:`Modelo de productos, §1 <knowledge-base-methodology-work-product-model-1-productos-metodologicos>`
     - —
   * - I100-21
     - 1.0.0, §21
     - Actividad
     - Organizar la base cognitiva desde el inventario real, sin directorios vacíos
     - Base cognitiva
     - ``SATISFIED``
     - Cinco carpetas con contenido; ``ontology/`` y ``templates/`` no se crean, justificado en el índice de la base
     - —
   * - I100-22
     - 1.0.0, §22
     - Obligación
     - Diferenciar estrategia, modelo de negocio, producto, proyecto, versión, iteración y paquete de trabajo
     - Negocio y producto
     - ``SATISFIED``
     - :ref:`Modelo de negocio, §1 <business-business-model-and-case-1-separacion-de-responsabilidades-d-24>`; FND_10 en :ref:`proceso y valor, §2 <knowledge-base-foundations-process-and-value-2-objetivos-y-entrega-de-valor>`
     - —
   * - I100-23
     - 1.0.0, §23
     - Entregable
     - Objetivos de negocio candidatos con los nueve campos, sin metas inventadas
     - Negocio y producto
     - ``SATISFIED``
     - :ref:`Objetivos <business-business-objectives-1-catalogo>`: OBJ-01 a OBJ-05 con enunciado, medida, fuente, estado y relación con los BReq; sin metas inventadas. Beneficiarios, justificación (necesidad), capacidades y dependencias con horizontes en el contrato de cada objetivo y en la relación objetivo–valor (:doc:`objetivos </business/business-objectives>`, §3 y §4; 1.4.0, ``c410deb``)
     - —
   * - I100-24
     - 1.0.0, §24; reiterada en 1.1.0, §63; reiterada en 1.2.0, §108
     - Entregable
     - Propuesta de valor más allá de un descargador, con capacidades aceptadas, candidatas, condicionadas y futuras
     - Negocio y producto
     - ``SATISFIED``
     - :ref:`Visión, §4 <product-vision-4-capacidades-del-producto>` y :doc:`hoja de ruta </product/product-roadmap>` (horizontes H1 a H9, incluida la reproducción integrada en H8)
     - —
   * - I100-25
     - 1.0.0, §25; reiterada en 1.1.0, §64, y 1.1.1, §86; reiterada en 1.2.0, §109
     - Obligación
     - Preservar las decisiones comerciales aprobadas, mantener abiertas las pendientes y no deducir condiciones
     - Modelo comercial
     - ``SATISFIED``
     - :ref:`Modelo de negocio, §3 y §4 <business-business-model-and-case-3-modelo-comercial-aprobado>`; D-25 a D-28 pendientes en el registro de decisiones
     - —
   * - I100-26
     - 1.0.0, §26
     - Obligación
     - Jerarquía propia desde FND_05 y FND_10, con relaciones de muchos a muchos
     - Jerarquía de requisitos
     - ``SATISFIED``
     - :doc:`Jerarquía de requisitos </knowledge-base/foundations/requirements-hierarchy>`, §2 a §4
     - —
   * - I100-27
     - 1.0.0, §27
     - Obligación
     - Evaluar los niveles BR, BReq, UC, FR y RNF, con los objetivos por encima y los SUP preservados
     - Jerarquía de requisitos
     - ``SATISFIED``
     - :ref:`Jerarquía, §2 a §4 <knowledge-base-foundations-requirements-hierarchy-2-niveles>`; requisito de stakeholder evaluado y no creado, con justificación (:ref:`modelo de productos, §2 <knowledge-base-methodology-work-product-model-2-poblacion-reconciliada>`); en la 1.4.0 se crea con su población real (:doc:`requisitos de stakeholder </requirements/stakeholder-requirements>`, ``e03fb43``)
     - —
   * - I100-28
     - 1.0.0, §28; criterio en §87
     - Obligación
     - Analizar individualmente las BR con los doce campos y detectar las ambiguas, compuestas, redundantes, contradictorias, incompletas, dependientes, no trazadas o técnicas
     - Jerarquía de requisitos
     - ``SATISFIED``
     - :ref:`Clasificación, §2 <requirements-requirements-classification-2-reglas-de-negocio>`: tipo y modalidad de las 55; 15 compuestas; contradicciones BR-13 frente a D-16 y BR-22 (H-03). En la 1.4.0 (``96327f5``), ficha de las 55 con procedencia, alcance (UC), condiciones y excepciones, necesidad y estado (:doc:`reglas de negocio </requirements/business-rules>`, §6.2) y hallazgos por categoría: técnicas, de redacción, compuestas, redundantes, incompletas, dependientes, sin autoridad o sin contexto (BRF-01 a BRF-12, §6.3; BRF-11 y BRF-12 en ``2a49603``), con las ambigüedades «procedencia» y «perfil» (§6.4)
     - —
   * - I100-29
     - 1.0.0, §29; criterio en §87
     - Entregable
     - Catálogo de BReq con los diez campos, separando los derivados de decisiones aprobadas de los que requieren aprobación
     - Jerarquía de requisitos
     - ``SATISFIED``
     - :ref:`Requisitos de negocio, §1 <requirements-business-requirements-1-catalogo>`: BReq-01 a BReq-07 con enunciado, medida, objetivo, reglas, UC y estado. En la 1.4.0 (``d0883fb``), contrato aplicado a cada BReq con necesidad, justificación (la decisión de la que deriva), interesados, resultado esperado, restricciones, autoridad y estado (:doc:`requisitos de negocio </requirements/business-requirements>`, §4.1); los siete siguen candidatos y requieren la aprobación del Responsable (§4.2)
     - —
   * - I100-30a
     - 1.0.0, §30; criterio en §87
     - Obligación
     - Preservar los 43 identificadores UC y sus estados, sin reutilizar retirados, renumerar ni aprobar candidatos
     - Casos de uso y flujos
     - ``SATISFIED``
     - ``check_requirements_model.py``: 43 identificadores; 38 aceptados, 3 candidatos, 2 retirados, como en el predecesor
     - —
   * - I100-30b
     - 1.0.0, §30
     - Obligación
     - Revisar la completitud de los UC desde las diez perspectivas del §30
     - Casos de uso y flujos
     - ``PARTIAL``
     - Objetivos, procesos y capacidades por UC en la :ref:`matriz descendente <requirements-traceability-3-matriz-descendente>`; actores y sucesos externos y temporales en el :ref:`análisis, §4 <requirements-requirements-analysis-4-identificacion-sistematica-de-casos-de-uso>`; reglas desencadenadoras en la clasificación
     - Pendiente de instrucciones anteriores: Revisión registrada desde las entidades del dominio y las excepciones
   * - I100-31
     - 1.0.0, §31
     - Obligación
     - Preservar UC-41 a UC-43 como candidatos y examinar su coherencia sin aprobarlos
     - Casos de uso y flujos
     - ``SATISFIED``
     - Candidatos en el :ref:`modelo de casos de uso <requirements-use-case-model-43-casos-de-uso-candidatos-instruccion-270>`, con BReq y proceso propios
     - —
   * - I100-32
     - 1.0.0, §32; criterio en §87
     - Obligación
     - Analizar los flujos sin mezclar definición, aprobación, aplicabilidad, implementación, verificación y aceptación
     - Casos de uso y flujos
     - ``PARTIAL``
     - 437 flujos con estado de implementación; la :ref:`matriz de completitud <requirements-use-case-model-5-matriz-de-completitud>` separa definición, implementación y verificación
     - Pendiente de instrucciones anteriores: Aplicabilidad y aceptación como dimensiones propias; la aprobación comparte el campo «Estado» con la definición
   * - I100-33
     - 1.0.0, §33; criterio en §87
     - Obligación
     - Derivar FR como obligaciones verificables, sin convertir cada paso narrativo en un FR
     - Derivación de FR
     - ``NONCOMPLIANT``
     - Procedimiento cualificado con 14 pasos y 10 casos (:ref:`FR, §5 <requirements-functional-requirements-5-procedimiento-de-derivacion-cualificado-111>`); los 133 FR siguen siendo uno por paso
     - Acción correctiva: atomización semántica de los 133 FR con el procedimiento cualificado (I111-70), prevista para la 1.5.0 en el :doc:`plan de continuidad </project-management/continuity-plan>`; aplazada por AC-03 (prohibición de la reconciliación masiva) y dependiente de la decisión sobre los identificadores de FR (1.2.1, §97)
   * - I100-34
     - 1.0.0, §34; criterio en §87
     - Obligación
     - Analizar individualmente los SUP, clasificar su naturaleza real y expresar los atributos de calidad como condiciones verificables cuando haya información
     - Jerarquía de requisitos
     - ``PARTIAL``
     - :ref:`Clasificación, §3 <requirements-requirements-classification-3-requisitos-suplementarios>`: por categoría FURPS+ con las excepciones individuales; sin renumerar ni inventar umbrales
     - Pendiente de instrucciones anteriores: Registro por SUP de su clase y, donde haya información, su condición verificable
   * - I100-35
     - 1.0.0, §35
     - Obligación
     - Reconciliación descendente y ascendente con las nueve categorías de resultado
     - Trazabilidad
     - ``SATISFIED``
     - :ref:`Matriz descendente <requirements-traceability-3-matriz-descendente>` y :ref:`análisis ascendente <requirements-traceability-4-analisis-ascendente>`, con las nueve categorías
     - —
   * - I100-36
     - 1.0.0, §36; criterio en §86
     - Actividad
     - Inventariar los modelos existentes y clasificarlos con los siete estados del §36
     - Modelos de análisis
     - ``PARTIAL``
     - :ref:`Inventario de modelos <analysis-index-1-inventario-de-modelos>` completo, con etiquetas propias (existía, parcial, consolidado, nuevo)
     - Pendiente de instrucciones anteriores: Correspondencia con ``EXISTING``, ``PARTIAL``, ``DIVERGENT``, ``ABSENT``, ``PROPOSED``, ``NOT_APPLICABLE`` y ``UNVERIFIED``
   * - I100-37
     - 1.0.0, §37; criterio en §86
     - Entregable
     - Contexto del producto: frontera y elementos externos, sin componentes técnicos
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`Contexto del sistema </analysis/system-context>`
     - —
   * - I100-38
     - 1.0.0, §38; criterio en §86
     - Entregable
     - Modelo de actores por objetivos, diferenciado de stakeholders, roles y componentes, con los ocho campos
     - Modelos de análisis
     - ``PARTIAL``
     - :ref:`Actores, §1 <analysis-actors-1-actores-del-producto>`: clase, objetivos, UC y proceso; actores del proyecto separados. En la 1.4.0 (``66018fc``), diferencia explícita entre interesado, actor, rol, sistema, servicio y entidad, y correspondencia actor–interesado (:doc:`actores </analysis/actors>`, §3 y §4)
     - Pendiente de instrucciones anteriores: Condiciones particulares, generalizaciones y evidencia por actor
   * - I100-39
     - 1.0.0, §39; criterio en §86
     - Entregable
     - Modelo de procesos que produzcan valor, distinguidos de procedimientos y actividades internas
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`Procesos </analysis/processes>`: P1 a P6; procedimientos separados (§3); P5 y P6 sin actividades porque sus UC son futuros o candidatos (brecha registrada)
     - —
   * - I100-40
     - 1.0.0, §40
     - Obligación
     - Elegir la representación por la naturaleza del conocimiento, sin duplicar UML y BPMN
     - Modelos de análisis
     - ``SATISFIED``
     - :ref:`Integración de marcos, §6 <knowledge-base-methodology-framework-integration-6-clasificacion-de-las-practicas-100-18>`: BPMN opcional; los procesos se modelan con diagramas de actividades
     - —
   * - I100-41
     - 1.0.0, §41; criterio en §86
     - Entregable
     - Modelo de capacidades independiente de la organización del código
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`Capacidades </analysis/capabilities>`: C01 a C18 y su relación con la arquitectura (§3)
     - —
   * - I100-42
     - 1.0.0, §42; criterio en §86
     - Entregable
     - Modelo conceptual del dominio: examinar los conceptos candidatos y distinguir entidades, valores, roles, eventos, estados y recursos
     - Modelos de análisis
     - ``PARTIAL``
     - :ref:`Modelo conceptual, §2 <analysis-domain-model-2-conceptos>`: 14 conceptos con regla e implementación. En la 1.4.0 (``7c51a1a``), 25 conceptos con contrato y estado de cualificación y disposición de los 17 candidatos del §77 de la 1.4.0 (:doc:`modelo conceptual </analysis/domain-model>`, §2.2 y §4). En la 1.4.1 (``bd2ac76``), 28 conceptos (DC-26 a DC-28, candidatos) y disposición de los 33 candidatos del §112 de la 1.4.1 (§2.5 y §10 del modelo)
     - Pendiente de instrucciones anteriores: disposición de los candidatos del §42 de la 1.0.0 que la lista de la 1.4.0 no recoge (por ejemplo, Device) y clase conceptual (entidad, valor, rol, suceso, estado, recurso) de cada concepto
   * - I100-43
     - 1.0.0, §43; criterio en §86
     - Entregable
     - Diccionario canónico con los diez campos y las doce distinciones del §43
     - Modelos de análisis
     - ``PARTIAL``
     - :doc:`Vocabulario </architecture/design-vocabulary>`: 144 términos con significado y términos que no se usan; distinciones resueltas en :ref:`ambigüedades <analysis-domain-model-3-ambiguedades>` A-01 a A-03 y en la jerarquía. En la 1.4.0, :doc:`diccionario del dominio </analysis/domain-dictionary>` (``e14dba5``) y contratos de concepto con contexto, relaciones, restricciones, invariantes, evidencia y estado (modelo conceptual, §4); Execution/Attempt resuelta (intento como propiedad del job; ejecución candidata)
     - Pendiente de instrucciones anteriores: distinciones Model/Model Installation y Voice/Voice Profile
   * - I100-44
     - 1.0.0, §44; criterio en §86
     - Entregable
     - Modelos de estados de los conceptos con ciclo de vida significativo
     - Modelos de análisis
     - ``SATISFIED``
     - En la 1.4.0 (``e381ff7``): ciclo de vida del job, del resultado, pausa de la cola, acceso comercial (Android e iOS; Windows depende de D-25 a D-27) y suscripción (:doc:`comportamiento </analysis/behavior-models>`, §1.3 a §1.8); antes, 2 modelos y brechas G-01 a G-03
     - —
   * - I100-45
     - 1.0.0, §45; criterio en §86
     - Entregable
     - Modelos de interacción de análisis de caja negra
     - Modelos de análisis
     - ``PARTIAL``
     - 5 secuencias y, en la 1.4.0, 3 interacciones de análisis (:doc:`comportamiento </analysis/behavior-models>`, §2.2, ``e381ff7``); brecha G-04 (§2.3)
     - Pendiente de instrucciones anteriores: Secuencias de 6 flujos (PR-03)
   * - I100-46
     - 1.0.0, §46
     - Obligación
     - Evaluar tablas y árboles de decisión, invariantes, dependencias entre reglas y contratos de operación
     - Modelos de análisis
     - ``PARTIAL``
     - En la 1.4.0: invariantes IN-01 a IN-13 (:doc:`modelo conceptual </analysis/domain-model>`, §6, ``7c51a1a``) y dependencias entre reglas (:doc:`reglas de negocio </requirements/business-rules>`, §6.3: BRF-05 y BRF-07, ``96327f5``). Antes (2026-11-27) no había ninguna evaluación registrada
     - Pendiente de instrucciones anteriores: evaluación registrada de tablas y árboles de decisión y de contratos de operación para las reglas compuestas
   * - I100-47
     - 1.0.0, §47; criterio en §88
     - Obligación
     - Organizar la documentación por responsabilidades y autoridades
     - Arquitectura documental
     - ``SATISFIED``
     - Áreas por responsabilidad en ``docs/source/``; :ref:`inventario documental <engineering-documentation-strategy-1-inventario-documental>`
     - —
   * - I100-48
     - 1.0.0, §48
     - Obligación
     - Determinar la estructura documental desde el inventario, sin crear todos los directorios candidatos
     - Arquitectura documental
     - ``SATISFIED``
     - ``docs/source/`` con áreas con contenido (:ref:`informe final, respuestas 40 y 41 <project-management-succession-final-report-documentacion-y-dependencias>`)
     - —
   * - I100-49
     - 1.0.0, §49
     - Obligación
     - Sistema documental con Sphinx y Furo, MyST evaluado y Markdown preservado
     - Arquitectura documental
     - ``SATISFIED``
     - Sphinx y Furo fijados en ``uv.lock``; MyST evaluado (1.2.1 y 1.3.0) y retirado en la 1.4.0 al desaparecer el Markdown de la raíz documental (``0eed0f5``; AC-08); el Markdown original de terceros se preserva sin cambios en ``reference-material/`` (``e196d0b``)
     - —
   * - I100-50
     - 1.0.0, §50; criterio en §88
     - Obligación
     - Preservar los diagramas válidos y comprobar su construcción
     - Arquitectura documental
     - ``SATISFIED``
     - Hasta la 1.3.0, diagramas Mermaid construidos con ``-W``; desde la 1.4.0, los 22 sustituidos por PlantUML conservando su significado, con fuente y SVG verificados por ``check_diagrams`` en el gate ``docs`` (estrategia documental, §24; AC-07)
     - —
   * - I100-51
     - 1.0.0, §51
     - Obligación
     - Evaluar metadatos útiles y diferenciar las versiones del documento, de la instrucción y del producto
     - Arquitectura documental
     - ``SATISFIED``
     - :ref:`Gestión de configuración, §2 <standards-configuration-management-2-ciclos-de-vida-52>` y :ref:`§7 <standards-configuration-management-7-metadatos-58>`
     - —
   * - I100-52
     - 1.0.0, §52; criterio en §88
     - Obligación
     - Adaptar los verificadores sin pérdidas y con pruebas negativas
     - Arquitectura documental
     - ``SATISFIED``
     - ``check_requirements_model.py`` ampliado con 9 pruebas; construcción con ``-W``
     - —
   * - I100-53
     - 1.0.0, §53; criterio en §88
     - Obligación
     - Construcción documental reproducible que no acepte errores propios y distinga los externos
     - Arquitectura documental
     - ``SATISFIED``
     - Verificación ``docs`` de ``run_checks.py``; los avisos del material de terceros se cuentan sin fallar
     - —
   * - I100-54
     - 1.0.0, §54
     - Entregable
     - Relaciones semánticas con significado, sin relaciones artificiales
     - Trazabilidad
     - ``SATISFIED``
     - :doc:`Relaciones semánticas </knowledge-base/traceability/semantic-relations>`
     - —
   * - I100-55
     - 1.0.0, §55; criterio en §87
     - Obligación
     - Trazabilidad bidireccional de la necesidad a la evidencia
     - Trazabilidad
     - ``PARTIAL``
     - ``VERIFIES`` no se comprueba por prueba (H-07)
     - Pendiente de instrucciones anteriores: Convención de trazabilidad de pruebas (PR-04)
   * - I100-56
     - 1.0.0, §56
     - Entregable
     - Matriz de completitud del análisis con cuatro completitudes separadas
     - Trazabilidad
     - ``SATISFIED``
     - :ref:`Matriz de completitud del análisis <requirements-traceability-5-matriz-de-completitud-del-analisis>`: documental, del análisis, funcional y de verificación
     - —
   * - I100-57
     - 1.0.0, §57
     - Obligación
     - Diferenciar solicitudes, hallazgos y demás registros con una disposición verificable, sin segundo backlog
     - Gobernanza
     - ``SATISFIED``
     - :ref:`Registro S-n y H-n <requirements-traceability-6-solicitudes-de-cambio-y-hallazgos>`
     - —
   * - I100-58
     - 1.0.0, §58
     - Obligación
     - Reconciliar la gestión con los dominios de PMBOK 8 y separar aprobación, ejecución, verificación y aceptación
     - Gobernanza
     - ``SATISFIED``
     - :ref:`Plan de continuidad, §3 <project-management-continuity-plan-3-gestion-del-proyecto-con-pmbok-8-58>`; :doc:`gobierno </project-management/governance>`
     - —
   * - I100-59
     - 1.0.0, §59; criterio en §90; reiterada en parte en 1.1.0, §65, y 1.1.1, §87; reiterada en 1.2.0, §110
     - Obligación
     - Preservar la hoja de ruta, E3 y U1 a U16 sin iniciarlas, renumerarlas ni duplicarlas, con las propuestas de reconciliación registradas
     - Planificación
     - ``SATISFIED``
     - :ref:`Plan de continuidad, §1 y §2 <project-management-continuity-plan-1-planificacion-preservada-59>`; U1 a U16 verificadas por ``check_requirements_model.py``
     - —
   * - I100-60
     - 1.0.0, §60
     - Actividad
     - Inspeccionar el repositorio destino antes de escribir y conservar su contenido válido
     - Consolidación del predecesor
     - ``NOT_VERIFIED``
     - No hay registro del estado previo del repositorio destino; el primer commit (``fd20093``) no tiene padres
     - Evidencia histórica irrecuperable: no se registró el estado previo del repositorio destino; indicio, no prueba: ``fd20093`` no tiene padres y es antecesor de ``origin/main``; la historia independiente se evalúa en I100-04a
   * - I100-61
     - 1.0.0, §61
     - Actividad
     - Transferencia selectiva conforme a la matriz, sin datos operativos ni cachés
     - Consolidación del predecesor
     - ``SATISFIED``
     - ``git archive d40f2d1`` y exclusiones justificadas (:ref:`línea base, §3 <project-management-succession-provenance-baseline-3-que-se-incorporo-y-que-se-excluyo-61>`)
     - —
   * - I100-62
     - 1.0.0, §62; criterio en §84 y §89
     - Obligación
     - Preservar la procedencia: repositorio, SHA, fecha, inventario, disposición, licencias, cambios, diferencias, equivalencia y pendientes
     - Procedencia
     - ``SATISFIED``
     - :doc:`Línea base de procedencia </project-management/succession/provenance-baseline>`, §1 a §6
     - —
   * - I100-63
     - 1.0.0, §63
     - Obligación
     - Migrar las referencias activas a la identidad, conservando las históricas de procedencia
     - Identidad
     - ``SATISFIED``
     - ADR-0037; ``queued-media-downloader`` solo aparece en código y pruebas como procedencia (generador del inventario, fixture del predecesor, protección del entorno real)
     - —
   * - I100-64
     - 1.0.0, §64; criterio en §90
     - Restricción
     - Sin rediseñar la organización física del código ni imponer arquitecturas o paquetes nuevos
     - Arquitectura existente
     - ``SATISFIED``
     - Los mismos 10 paquetes; diferencias limitadas a la identidad y a ffmpeg (I100-05a)
     - —
   * - I100-65
     - 1.0.0, §65
     - Obligación
     - Sin pérdida ni apropiación de datos por el cambio de identidad, y sin usar datos reales en las pruebas
     - Preservación funcional
     - ``SATISFIED``
     - :ref:`ADR-0037, datos existentes <architecture-decisions-adr-0037-product-identity-ehangor-datos-existentes-del-predecesor-65>`; ``tests/job_storage/test_predecessor_queue_database.py``; ``tests/real_environment_guard.py``
     - —
   * - I100-66
     - 1.0.0, §66; criterio en §89; reiterada en 1.1.0, §62, y en parte en 1.1.1, §84; reiterada en 1.2.0, §107
     - Obligación
     - FFmpeg fuera de ``vendor/`` y de Git LFS, con los mecanismos para resolverlo y cualificarlo
     - FFmpeg
     - ``SATISFIED``
     - ADR-0038; 0 binarios versionados (:ref:`registro de dependencias, §4 <engineering-dependency-register-4-estado-de-ffmpeg-110>`); build gestionada instalada fuera del árbol fuente en la 1.4.0 (:doc:`ADR-0039 </architecture/decisions/adr-0039-ffmpeg-build-in-user-data-directory>`, ``c2354f2``)
     - —
   * - I100-67
     - 1.0.0, §67
     - Entregable
     - Inventario de dependencias con sus doce atributos
     - Dependencias externas
     - ``SATISFIED``
     - :ref:`Registro de dependencias, §1 <engineering-dependency-register-1-registro>`
     - —
   * - I100-68
     - 1.0.0, §68; criterio en §89; reiterada en 1.1.0, §62
     - Obligación
     - Reutilizar los mecanismos existentes de ffmpeg sin administrador general de dependencias
     - FFmpeg
     - ``SATISFIED``
     - El localizador de ADR-0006 se conserva; la build gestionada es su segundo paso
     - —
   * - I100-69
     - 1.0.0, §69; criterio en §89
     - Obligación
     - Identificar la build exacta, sus hashes, licencias, código fuente y bibliotecas, sin presumir su adecuación comercial
     - FFmpeg
     - ``SATISFIED``
     - ``third_party/ffmpeg/SOURCE.md``; la adecuación comercial queda abierta (H-10, :ref:`registro, §3 <engineering-dependency-register-3-pendiente-de-cualificacion>`)
     - —
   * - I100-70
     - 1.0.0, §70; criterio en §89; reiterada en 1.1.0, §62
     - Obligación
     - Alternativa mínima reproducible sin binarios en el repositorio ni ``latest`` como garantía
     - FFmpeg
     - ``SATISFIED``
     - ``scripts/acquire_ffmpeg.py`` con release fechada y SHA-256 del manifiesto
     - —
   * - I100-71
     - 1.0.0, §71; reiterada en 1.1.0, §62
     - Restricción
     - Implementar solo lo indispensable para ffmpeg y dejar como trabajo futuro el resto
     - FFmpeg
     - ``SATISFIED``
     - Cambios limitados a la obtención y la verificación (I100-05a)
     - —
   * - I100-72a
     - 1.0.0, §72; criterio en §89
     - Obligación
     - Comprobar las capacidades de ffmpeg del alcance implementado en el entorno disponible y declarar la ausencia de Windows
     - FFmpeg
     - ``SATISFIED``
     - :ref:`Registro de dependencias, §2 <engineering-dependency-register-2-equivalencia-de-ffmpeg-72>`: unión, extracción de audio, integridad y cancelación en Linux (``tests/command_line/test_run_command.py``, ``tests/workers``); remux fuera del alcance implementado; declaración de la ausencia de Windows
     - —
   * - I100-72b
     - 1.0.0, §72; criterio en §89 y en el estado objetivo del §96
     - Obligación
     - Capacidades de la build gestionada y Job Objects en Windows real
     - FFmpeg
     - ``DEFERRED``
     - El §72 y el §83 de la 1.0.0 prohíben la campaña general de Windows; se ejecuta una sola vez al terminar la implementación (:ref:`plan de E2, §7 <project-management-iteration-plan-e2-7-campana-final-de-validacion-en-windows>`)
     - Diferida deliberadamente: campaña final de Windows (T42), que la 1.0.0 (§72 y §83) y la 1.2.1 (§11) no autorizan
   * - I100-73
     - 1.0.0, §73; reiterada en parte en 1.1.1, §84; reiterada en 1.2.0, §107
     - Obligación
     - Retirar Git LFS del sucesor si no es necesario y conservarlo en el predecesor
     - FFmpeg
     - ``SATISFIED``
     - Sin ``.gitattributes`` ni ``filter=lfs``; ``pre-push`` sin Git LFS (``test_push_does_not_depend_on_git_lfs``)
     - —
   * - I100-74
     - 1.0.0, §74
     - Entregable
     - Clasificar el conocimiento arquitectónico sin mezclar lo implementado con el diseño objetivo
     - Arquitectura existente
     - ``SATISFIED``
     - :ref:`Clasificación de la arquitectura, §1 y §2 <architecture-architecture-classification-2-conocimiento-arquitectonico-clasificado>`
     - —
   * - I100-75
     - 1.0.0, §75; criterio en §84 y §90
     - Restricción
     - Preservar los mecanismos funcionales existentes sin sustituirlos
     - Arquitectura existente
     - ``SATISFIED``
     - :ref:`Mecanismos preservados <architecture-architecture-classification-3-mecanismos-preservados-75>`; código sin cambios fuera de la identidad y ffmpeg
     - —
   * - I100-76
     - 1.0.0, §76; criterio en §90
     - Entregable
     - Preservar y clasificar las decisiones arquitectónicas pendientes sin resolverlas
     - Arquitectura existente
     - ``SATISFIED``
     - :ref:`Clasificación, §4 <architecture-architecture-classification-4-decisiones-arquitectonicas-pendientes-76>`
     - —
   * - I100-77
     - 1.0.0, §77; criterio en §84 y §89
     - Obligación
     - Conservar la cobertura de pruebas con correspondencia verificable
     - Pruebas
     - ``SATISFIED``
     - :doc:`Equivalencia de pruebas </project-management/succession/test-equivalence>`: 0 pruebas del predecesor sin correspondencia; tres expectativas cambiadas por ADR-0038
     - —
   * - I100-78
     - 1.0.0, §78
     - Obligación
     - Preservar los gates e integrar la verificación documental en stop-on-error
     - Gates
     - ``SATISFIED``
     - Siete verificaciones en ``run_checks.py`` (format, lint, types, architecture, requirements, docs, tests)
     - —
   * - I100-79
     - 1.0.0, §79
     - Obligación
     - Preservar los hooks y comprobar los seis comportamientos del §79
     - Hooks
     - ``SATISFIED``
     - ``tests/tools/repository/test_git_hooks.py`` (en ``tests/test_git_hooks.py`` hasta el traslado de la 1.2.0, ``bd0faf8``): mensaje inválido sin commit, gate fallido con su código, cambios pendientes, otro commit que HEAD, publicación satisfactoria y sin Git LFS
     - —
   * - I100-80
     - 1.0.0, §80; criterio en §88
     - Obligación
     - Pruebas negativas para cada mecanismo de verificación nuevo o modificado
     - Pruebas
     - ``SATISFIED``
     - Negativas de hooks, gates y verificador (H-14 y H-21 corregidos)
     - —
   * - I100-81
     - 1.0.0, §81
     - Actividad
     - Verificar desde un clon limpio tras publicar
     - Clon limpio
     - ``SATISFIED``
     - :ref:`Informe final, §4 <project-management-succession-final-report-4-publicacion-y-clon-limpio>`, sobre ``4c76776``, antecesor de ``origin/main``
     - —
   * - I100-82
     - 1.0.0, §82
     - Restricción
     - No ejecutar pruebas contra datos, colas, descargas o configuraciones reales
     - Pruebas
     - ``SATISFIED``
     - ``tests/real_environment_guard.py`` y su prueba
     - —
   * - I100-83
     - 1.0.0, §83
     - Restricción
     - No presentar Linux como evidencia de Windows, Android o iOS; preservar las pruebas de plataforma y registrar las no ejecutadas
     - Preservación funcional
     - ``SATISFIED``
     - 10 pruebas ``windows`` conservadas y deseleccionadas, declaradas en la :doc:`equivalencia de pruebas </project-management/succession/test-equivalence>`; Windows ``NOT_VERIFIED`` en el :ref:`estado de cierre <project-management-succession-final-report-3-estado-de-cierre-96>`
     - —
   * - I100-86
     - 1.0.0, §86
     - Criterio
     - Matriz de brechas, registro de contradicciones y conocimiento pendiente clasificado, sin inventar información para completar modelos
     - Modelos de análisis
     - ``SATISFIED``
     - :ref:`Matriz de brechas <analysis-index-2-matriz-de-brechas>` G-01 a G-08; :ref:`ambigüedades <analysis-domain-model-3-ambiguedades>` A-01 a A-05; :ref:`comportamiento, §3 <analysis-behavior-models-3-estados-e-interacciones-que-necesitan-analisis-adicional>`
     - —
   * - I100-87
     - 1.0.0, §87
     - Criterio
     - Diferenciar las propuestas de las obligaciones aprobadas
     - Jerarquía de requisitos
     - ``SATISFIED``
     - Flujos propuestos en columna propia de la :ref:`matriz de completitud <requirements-use-case-model-5-matriz-de-completitud>`; OBJ y BReq marcados como candidatos
     - —
   * - I100-91a
     - 1.0.0, §91
     - Actividad
     - Commits coherentes, con las convenciones y la identidad Git autorizadas
     - Publicación
     - ``SATISFIED``
     - Siete commits por responsabilidad; los 31 mensajes de la historia pasan ``check_commit_message.py``; autor y committer autorizados en todos (``git log``)
     - —
   * - I100-91b
     - 1.0.0, §91
     - Restricción
     - Sin números de tarea, iteración o campaña en los nombres de scripts reutilizables
     - Publicación
     - ``SATISFIED``
     - ``git ls-files scripts``: 17 rutas, ninguna con números de tarea o de iteración
     - —
   * - I100-92
     - 1.0.0, §92
     - Entregable
     - Publicar la línea base y verificar antes de concluir HEAD, rama, remoto, árbol, gates, documentación, hooks, pruebas, clon, procedencia, matrices y pendientes
     - Publicación
     - ``SATISFIED``
     - :ref:`Informe final, §4 <project-management-succession-final-report-4-publicacion-y-clon-limpio>`; ``050afa5`` es antecesor de ``origin/main``
     - —
   * - I100-93
     - 1.0.0, §93
     - Entregable
     - Productos de trabajo que cubran las diecinueve responsabilidades del §93
     - Publicación
     - ``SATISFIED``
     - Las diecinueve tienen autoridad; su calidad se evalúa en sus obligaciones (por ejemplo, I100-43 e I100-44 son parciales)
     - —
   * - I100-94
     - 1.0.0, §94
     - Entregable
     - Informe cuantitativo con conteos reales y ``NOT_AVAILABLE`` justificado
     - Publicación
     - ``SATISFIED``
     - :ref:`Informe final, §1 <project-management-succession-final-report-1-informe-cuantitativo>`
     - —
   * - I100-95
     - 1.0.0, §95
     - Entregable
     - Responder las sesenta preguntas con evidencia o pendiente explícito
     - Publicación
     - ``SATISFIED``
     - :ref:`Informe final, §2 <project-management-succession-final-report-2-respuestas-95>`: 60 respuestas
     - —
   * - I100-96
     - 1.0.0, §96
     - Criterio
     - Informar el estado de cierre con estados reales, sin declarar ``VERIFIED`` sin evidencia
     - Condiciones de cierre
     - ``SATISFIED``
     - :ref:`Informe final, §3 <project-management-succession-final-report-3-estado-de-cierre-96>`: ``functional_equivalence`` verificado en Linux y Windows ``NOT_VERIFIED``. Los componentes del estado objetivo se evalúan en sus obligaciones (Windows: I100-72b)
     - —
   * - I100-97a
     - 1.0.0, §97
     - Entregable
     - Concluir con una propuesta fundamentada para la siguiente fase
     - Planificación
     - ``SATISFIED``
     - :ref:`Plan de continuidad, §5 <project-management-continuity-plan-5-propuesta-para-la-siguiente-fase-no-iniciada>`
     - —
   * - I100-97b
     - 1.0.0, §97
     - Restricción
     - No iniciar la siguiente fase
     - Planificación
     - ``SATISFIED``
     - Ningún commit entre ``050afa5`` y el primero de la 1.1.0 (``18a2de0``); la propuesta se declara no iniciada
     - —
   * - I110-03a
     - 1.1.0, §3; reiterada en 1.1.1, §4; reiterada en 1.2.0, §4; reiterada en 1.2.1, §5, 1.3.0, §4, y 1.4.0, §7; reiterada con cambio de alcance en 1.4.1, §6
     - Obligación
     - Identificadores técnicos en inglés
     - Identidad
     - ``SATISFIED``
     - Extracción con ``ast`` de los identificadores de ``ehangor/``, ``scripts/`` y ``tests/`` (2026-11-27): 2 643 identificadores en 174 archivos, 1 372 componentes revisados uno a uno, ninguno en español
     - —
   * - I110-03b
     - 1.1.0, §3; reiterada en 1.1.1, §4; reiterada en 1.2.0, §4; reiterada en 1.2.1, §5, 1.3.0, §4 y §108, y 1.4.0, §7; reiterada con cambio de alcance en 1.4.1, §6
     - Obligación
     - Documentación explicativa en español técnico, sin traducciones artificiales, ambigüedades terminológicas ni spanglish innecesario
     - Identidad
     - ``PENDING``
     - Los documentos propios están en español. Criterio terminológico escrito en la 1.3.0 como condición CM14 (propuesta) de la :doc:`gestión de configuración </standards/configuration-management>`, §8 y §10; no hay todavía una revisión registrada con ese criterio que permita afirmar la ausencia de spanglish o de traducciones artificiales
     - Pendiente de instrucciones anteriores: ejecutar la revisión documental registrada de CM14 (una muestra por área); el criterio ya existe
   * - I110-04a
     - 1.1.0, §4
     - Restricción
     - Durante la 1.1.0: sin E3, capacidades nuevas, móviles, frameworks, motor multimedia, LibVLC como dependencia, rediseño técnico, cambios de concurrencia, persistencia o ejecución, estados de aprobación ni UC canónicos nuevos
     - Propósito y restricciones
     - ``SATISFIED``
     - ``git diff 050afa5 5e1af48 -- ehangor pyproject.toml uv.lock``: vacío; UC 38 / 3 / 2 sin cambios
     - —
   * - I110-04b
     - 1.1.0, §4
     - Restricción
     - Sin campaña general de Windows
     - Propósito y restricciones
     - ``SATISFIED``
     - Ninguna ejecución de Windows registrada después del 2026-11-25 (:doc:`resultados de T42 </project-management/t42-results>`)
     - —
   * - I110-04c
     - 1.1.0, §4
     - Restricción
     - Sin crear TASK automáticamente a partir de hallazgos
     - Propósito y restricciones
     - ``SATISFIED``
     - Los hallazgos nuevos de la 1.1.0 (H-13 a H-22) se registran con disposición en el :ref:`registro <requirements-traceability-6-solicitudes-de-cambio-y-hallazgos>`, sin TASK
     - —
   * - I110-04d
     - 1.1.0, §4
     - Restricción
     - Sin modificar ``kaupamex-docs``, Thyrox ni el predecesor
     - Propósito y restricciones
     - ``SATISFIED``
     - ``git ls-remote`` (2026-11-27): ``feature/vm-x2hokp-orm-root`` en ``8fa9ef9``, Thyrox ``develop`` en ``59dfd02`` y el predecesor en ``d40f2d1``, los commits registrados; vale para esas ramas
     - —
   * - I110-04e
     - 1.1.0, §4
     - Restricción
     - Publicación sin push forzado y sin reescribir commits publicados
     - Publicación
     - ``SATISFIED``
     - ``195d6fe`` y ``5e1af48``, publicados según el informe retirado de la 1.1.0, §6 (``git show 2a7e964:docs/source/project-management/succession/report-1-1-0.md``; :ref:`RUN-1.1.0 <project-management-execution-register-run-110>`), son antecesores de ``origin/main``
     - —
   * - I110-04f
     - 1.1.0, §4
     - Restricción
     - Sin ``--no-verify``
     - Publicación
     - ``NOT_VERIFIED``
     - Omitir los hooks no deja rastro en Git. Indicio, no prueba: los 7 mensajes de commit de la ejecución (``050afa5..5e1af48``) pasan hoy ``tools/repository/check_commit_message.py`` (2026-11-28; control: un mensaje inválido da código 1)
     - Evidencia histórica irrecuperable: la conducta no deja rastro y no se registró la ejecución de los hooks; no se reconstruye
   * - I110-04g
     - 1.1.0, §4
     - Restricción
     - Sin directorios vacíos, documentos de marcador ni mecanismos redundantes
     - Propósito y restricciones
     - ``SATISFIED``
     - Los documentos nuevos de la 1.1.0 tienen contenido propio; los controles nuevos amplían el verificador existente (``80dd76f``, ``a33b961``)
     - —
   * - I110-04h
     - 1.1.0, §4
     - Restricción
     - Sin publicar credenciales, configuraciones privadas, cookies ni datos operativos
     - Propósito y restricciones
     - ``SATISFIED``
     - ``git diff --name-only 050afa5 5e1af48``: solo documentos, el verificador y sus pruebas
     - —
   * - I110-04i
     - 1.1.0, §4
     - Restricción
     - Sin subagentes
     - Propósito y restricciones
     - ``NOT_VERIFIED``
     - Conducta sin rastro en el repositorio. Indicio, no prueba: historia lineal, sin *merges* ni ramas auxiliares registradas antes de la 1.2.0 (``git log --merges``: el primero es ``01fd9c9``); el Responsable atribuye a la 1.2.0 «los cinco agentes utilizados anteriormente» (1.2.1, §3, objetivo 3; declaración). Restricción conservada como antecedente: AC-02 la sustituye desde la 1.2.1, sin efecto sobre este veredicto
     - Evidencia histórica irrecuperable: no se registró la forma de ejecución; no se reconstruye
   * - I110-05a
     - 1.1.0, §5
     - Obligación
     - Ejecución progresiva y autónoma, con las decisiones que requieren aprobación identificadas y sin sustituir entregables por propuestas
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - Seis commits en dos ramas (informe, §6 (``git show 2a7e964:docs/source/project-management/succession/report-1-1-0.md``; :ref:`RUN-1.1.0 <project-management-execution-register-run-110>`)); decisiones que requieren aprobación en el :ref:`plan de continuidad, §8 <project-management-continuity-plan-8-pendientes-reconciliados-110-66>`; entregables del §69 presentes (I110-69)
     - —
   * - I110-05b
     - 1.1.0, §5
     - Restricción
     - Sin solicitar autorizaciones intermedias
     - Propósito y restricciones
     - ``NOT_VERIFIED``
     - Conducta de la ejecución que no deja rastro en el repositorio ni en Git
     - Evidencia histórica irrecuperable: conducta de la ejecución sin rastro en el repositorio ni en Git; no se reconstruye
   * - I110-06
     - 1.1.0, §6; criterio en §71
     - Actividad
     - Verificar el estado real del repositorio con la línea base ``050afa5`` como referencia
     - Consolidación del predecesor
     - ``SATISFIED``
     - Informe retirado de la 1.1.0, respuesta 1 (``git show 2a7e964:docs/source/project-management/succession/report-1-1-0.md``; :ref:`RUN-1.1.0 <project-management-execution-register-run-110>`): HEAD, ``main`` y ``origin/main`` en ``050afa5…``, sin stashes ni cambios preparados
     - —
   * - I110-07
     - 1.1.0, §7; criterio en §71
     - Actividad
     - Recuperar las investigaciones de Android 17 y su ubicación real
     - Investigación externa
     - ``SATISFIED``
     - Informe retirado de la 1.1.0, respuestas 2 y 3 (``git show 2a7e964:docs/source/project-management/succession/report-1-1-0.md``; :ref:`RUN-1.1.0 <project-management-execution-register-run-110>`); rama remota ``analyze-libvlcsharp-android`` en ``bb96157``
     - —
   * - I110-08
     - 1.1.0, §8
     - Obligación
     - Cualificar las investigaciones distinguiendo hechos, evidencias, inferencias, hipótesis, ausencias y limitaciones
     - Investigación externa
     - ``SATISFIED``
     - Clasificación del conocimiento en :ref:`LibVLCSharp, §5 <knowledge-base-research-libvlcsharp-android-17-5-clasificacion-del-conocimiento>` y :ref:`vlc-android, §5 <knowledge-base-research-vlc-android-android-17-5-clasificacion-del-conocimiento>`; «Android 17» frente a «API 17» en sus §1; H-13
     - —
   * - I110-09
     - 1.1.0, §9; criterio en §71
     - Actividad
     - Preservar y publicar las investigaciones e integrarlas en ``main``
     - Publicación
     - ``SATISFIED``
     - ``bb96157`` es antecesor de ``origin/main``
     - —
   * - I110-10
     - 1.1.0, §10; criterio en §71
     - Actividad
     - Reconstruir las obligaciones de la 1.0.0 desde su texto, sin afirmar las que no se puedan establecer
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - Reconstruidas del texto de la 1.0.0; en la 1.2.0, por obligación individual (filas ``I100-…``)
     - —
   * - I110-11a
     - 1.1.0, §11; criterio en §71; reiterada en parte en 1.1.1, §13
     - Entregable
     - Matriz canónica de cumplimiento con los siete estados, sin usar la existencia de un documento, una prueba ajena o la publicación como evidencia
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - Esta matriz: siete estados (§1) y criterios de evidencia admisible aplicados fila por fila en la revisión de la 1.2.0
     - —
   * - I110-11b
     - 1.1.0, §11; reiterada en parte en 1.1.1, §12
     - Entregable
     - Cada registro con sus doce campos: obligación, procedencia, alcance, producto esperado y encontrado, estado, evidencia, limitaciones, brecha, acción, dependencias y criterio de aceptación
     - Reconciliación de instrucciones
     - ``PARTIAL``
     - Ocho columnas: obligación, procedencia, tipo, ámbito, estado, evidencia (con producto y limitaciones) y pendiente (con brecha, acción y criterio de resolución)
     - Pendiente de instrucciones anteriores: dependencias de cada obligación no satisfecha y producto esperado por obligación (criterios I110-11b.2 e I110-11b.3)
   * - I110-12
     - 1.1.0, §12
     - Actividad
     - Recalcular las poblaciones sin mezclar flujos, pasos, escenarios, obligaciones, requisitos, criterios, pruebas ni evidencias
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - Poblaciones del producto en el §5.2; apartados y obligaciones separados en el §5.1 desde la 1.2.0 (hasta entonces, «obligaciones» eran apartados)
     - —
   * - I110-13
     - 1.1.0, §13
     - Actividad
     - Localizar la referencia de Kaupamex y registrar repositorio, rama, commit, fecha, estado, alcance y limitaciones
     - Fundamentos de Kaupamex
     - ``SATISFIED``
     - :ref:`Análisis, §7 <knowledge-base-research-kaupamex-analysis-7-referencia-y-cobertura-110>`
     - —
   * - I110-14
     - 1.1.0, §14; criterio en §72
     - Obligación
     - Inspeccionar íntegramente la base cognitiva e investigar las áreas relacionadas, con atención a ``normativa/``, ``requisitos/metodologia/``, ``negocio/``, ``gestion/`` y ``arquitectura-tecnica/``
     - Fundamentos de Kaupamex
     - ``PARTIAL``
     - Base cognitiva (224) y normativa (54) por elemento; ``requisitos/``, ``gestion/`` y ``arquitectura-tecnica/`` muestreados; ``requisitos/metodologia/`` (12) y ``negocio/`` (5) solo inventariados (:ref:`análisis, §7 <knowledge-base-research-kaupamex-analysis-7-referencia-y-cobertura-110>`)
     - Pendiente de instrucciones anteriores: Leer ``requisitos/metodologia/`` y ``negocio/`` o registrar por elemento por qué no hace falta
   * - I110-15
     - 1.1.0, §15; criterio en §72
     - Entregable
     - Inventario de la base cognitiva que distinga lo inspeccionado de lo inventariado, con métricas de cobertura de denominador explícito
     - Fundamentos de Kaupamex
     - ``SATISFIED``
     - :doc:`Inventario </knowledge-base/research/kaupamex-inventory>` por elemento con estado y profundidad; denominadores en el :ref:`análisis, §7 <knowledge-base-research-kaupamex-analysis-7-referencia-y-cobertura-110>`
     - —
   * - I110-16
     - 1.1.0, §16
     - Obligación
     - Revisar FND_00 a FND_10 con sus trece atributos
     - Fundamentos de Kaupamex
     - ``SATISFIED``
     - :ref:`Análisis, §10 <knowledge-base-research-kaupamex-analysis-10-fundamentos-por-atributo-110-16>`
     - —
   * - I110-17
     - 1.1.0, §17
     - Obligación
     - Reconstruir la estructura normativa de Kaupamex y su jerarquía de autoridades, sin adoptar sus políticas
     - Normativa de referencia
     - ``SATISFIED``
     - :ref:`Análisis, §8 <knowledge-base-research-kaupamex-analysis-8-estructura-normativa-110>` y :ref:`§13 <knowledge-base-research-kaupamex-analysis-13-normativa-como-se-establece-aplica-modifica-y-verifica-111>`; 54 de 54 elementos con estado
     - —
   * - I110-18
     - 1.1.0, §18; criterio en §72
     - Obligación
     - Ejemplos reales de los diecisiete productos del §18, contrastados con su fundamento, plantilla y verificador
     - Fundamentos de Kaupamex
     - ``PARTIAL``
     - :ref:`Análisis, §9 <knowledge-base-research-kaupamex-analysis-9-plantillas-frente-a-productos-reales-110>` y :ref:`§14 <knowledge-base-research-kaupamex-analysis-14-ejemplos-reales-ampliados-111-22>`: objetivos, BR, BReq, UC, FR, RNF, criterios, matrices, solicitudes, hallazgos, decisiones, riesgos y evidencia; modelos de dominio y de comportamiento buscados y no localizados
     - Pendiente de instrucciones anteriores: Requisitos de stakeholders y requisitos suplementarios: un ejemplo o la ausencia registrada con su búsqueda
   * - I110-19
     - 1.1.0, §19
     - Obligación
     - Reconstruir la cadena metodológica con las relaciones demostradas y las brechas
     - Fundamentos de Kaupamex
     - ``SATISFIED``
     - :ref:`Análisis, §11 <knowledge-base-research-kaupamex-analysis-11-cadena-metodologica-110-19>`
     - —
   * - I110-20
     - 1.1.0, §20; criterio en §72; reiterada en parte en 1.1.1, §25; reiterada en 1.2.0, §103
     - Obligación
     - Clasificar las fuentes y marcos por su tipo de consulta, sin metodologías independientes ni citas inventadas
     - Metodologías
     - ``SATISFIED``
     - :ref:`Integración de marcos, §5 <knowledge-base-methodology-framework-integration-5-cualificacion-de-las-fuentes-110-20>`
     - —
   * - I110-21
     - 1.1.0, §21
     - Obligación
     - Profundizar en BABOK para un producto existente que evoluciona
     - Metodologías
     - ``SATISFIED``
     - :ref:`Integración, §7 <knowledge-base-methodology-framework-integration-7-babok-v3-para-un-producto-existente-21>`
     - —
   * - I110-22
     - 1.1.0, §22
     - Obligación
     - Prácticas de PMBOK 8 y autoridades de negocio, producto, proyecto, versión, iteración y paquete
     - Metodologías
     - ``SATISFIED``
     - :ref:`Integración, §8 <knowledge-base-methodology-framework-integration-8-pmbok-8-22>`
     - —
   * - I110-23
     - 1.1.0, §23
     - Obligación
     - UML, GRAPPLE y modelado de negocios, incluidas las figuras, sin comprometer la arquitectura
     - Metodologías
     - ``SATISFIED``
     - :ref:`Integración, §9 <knowledge-base-methodology-framework-integration-9-uml-grapple-y-modelado-de-negocios-23>`; figuras inspeccionadas visualmente en la 1.1.1 (:ref:`§14 <knowledge-base-methodology-framework-integration-14-uml-en-24-horas-parte-ii-y-grapple-111-28>`)
     - —
   * - I110-24
     - 1.1.0, §24
     - Obligación
     - Utilidad de COSMIC, sin medición definitiva
     - Metodologías
     - ``SATISFIED``
     - :ref:`Integración, §10 <knowledge-base-methodology-framework-integration-10-cosmic-24>`
     - —
   * - I110-25
     - 1.1.0, §25
     - Obligación
     - Preservar Clean Code y clasificar Kruchten y Rozanski & Woods para después, sin diseño objetivo
     - Metodologías
     - ``SATISFIED``
     - :ref:`Integración, §11 <knowledge-base-methodology-framework-integration-11-clean-code-y-fundamentos-arquitectonicos-25>`
     - —
   * - I110-26
     - 1.1.0, §26; reiterada en 1.1.1, §30, y en el criterio del §95
     - Restricción
     - Thyrox como Provider potencial: ehangor no es Consumer cualificado ni Thyrox dependencia de ejecución; cinco clases de dependencia diferenciadas
     - Thyrox
     - ``SATISFIED``
     - :ref:`Thyrox, §2 <knowledge-base-research-thyrox-analysis-2-naturaleza-y-dependencias>`; ninguna referencia a Thyrox en ``pyproject.toml``, ``uv.lock``, ``scripts/`` ni ``ehangor/``; interpretación sustituida desde la 1.2.0 por AC-04 (Thyrox es referencia, no Provider): el veredicto evalúa la 1.1.0
     - —
   * - I110-27
     - 1.1.0, §27; criterio en §72
     - Obligación
     - Localizar los mecanismos de Thyrox y sus pruebas en las trece áreas
     - Thyrox
     - ``PARTIAL``
     - :ref:`Thyrox, §1, §3 y §8 <knowledge-base-research-thyrox-analysis-3-mecanismos-inspeccionados>`
     - Pendiente de instrucciones anteriores: Mecanismos de ``src/hooks/`` y ``.githooks/`` (como I111-33)
   * - I110-28
     - 1.1.0, §28
     - Obligación
     - Inspeccionar los verificadores RST candidatos con sus trece aspectos
     - Thyrox
     - ``SATISFIED``
     - :ref:`Thyrox, §3 <knowledge-base-research-thyrox-analysis-3-mecanismos-inspeccionados>`
     - —
   * - I110-29
     - 1.1.0, §29
     - Obligación
     - Investigar los mecanismos adicionales prioritarios
     - Thyrox
     - ``SATISFIED``
     - :ref:`Thyrox, §3 <knowledge-base-research-thyrox-analysis-3-mecanismos-inspeccionados>`
     - —
   * - I110-30
     - 1.1.0, §30
     - Obligación
     - Contrato Provider–Consumer de cada mecanismo candidato, sin copiar scripts ni modificar Thyrox
     - Thyrox
     - ``SATISFIED``
     - :ref:`Thyrox, §5 <knowledge-base-research-thyrox-analysis-5-contratos-providerconsumer-y-aplicabilidad>`; interpretación sustituida desde la 1.2.0 por AC-04 (Thyrox es referencia, no Provider): el veredicto evalúa la 1.1.0
     - —
   * - I110-31
     - 1.1.0, §31
     - Entregable
     - Metodología propia de investigación que no modifique el alcance
     - Investigación externa
     - ``SATISFIED``
     - :doc:`Metodología de investigación externa </knowledge-base/methodology/external-research>`
     - —
   * - I110-32
     - 1.1.0, §32
     - Obligación
     - Diferenciar los diez tipos de conocimiento
     - Investigación externa
     - ``SATISFIED``
     - :ref:`Investigación externa, §2 <knowledge-base-methodology-external-research-2-tipos-de-conocimiento>`
     - —
   * - I110-33
     - 1.1.0, §33
     - Obligación
     - Secuencia reproducible de investigación sin derivación obligatoria a requisitos
     - Investigación externa
     - ``SATISFIED``
     - :ref:`Investigación externa, §3 <knowledge-base-methodology-external-research-3-secuencia>`
     - —
   * - I110-34
     - 1.1.0, §34
     - Obligación
     - Procedimiento de dieciséis pasos para repositorios externos
     - Investigación externa
     - ``SATISFIED``
     - :ref:`Investigación externa, §4 <knowledge-base-methodology-external-research-4-procedimiento-para-repositorios-externos>`
     - —
   * - I110-35
     - 1.1.0, §35; reiterada en parte en 1.1.1, §75
     - Obligación
     - Criterios para las afirmaciones de ausencia, sin búsquedas truncadas como evidencia
     - Investigación externa
     - ``SATISFIED``
     - :ref:`Investigación externa, §5 <knowledge-base-methodology-external-research-5-afirmaciones-de-ausencia>`
     - —
   * - I110-36
     - 1.1.0, §36
     - Obligación
     - Aplicar la metodología a LibVLCSharp y vlc-android sin repetirlas
     - Investigación externa
     - ``SATISFIED``
     - :ref:`Investigación externa, §7 <knowledge-base-methodology-external-research-7-aplicacion-a-las-investigaciones-existentes>`
     - —
   * - I110-37
     - 1.1.0, §37
     - Obligación
     - Establecer qué productos de trabajo necesita ehangor, sin confundirlos con archivos
     - Productos de trabajo
     - ``SATISFIED``
     - :doc:`Modelo de productos de trabajo </knowledge-base/methodology/work-product-model>`
     - —
   * - I110-38
     - 1.1.0, §38
     - Obligación
     - Reconciliar el inventario candidato sin documentos artificiales
     - Productos de trabajo
     - ``SATISFIED``
     - :ref:`Modelo de productos, §2 <knowledge-base-methodology-work-product-model-2-poblacion-reconciliada>`: 29 productos; el requisito de stakeholder no se crea, con justificación; en la 1.4.0 se crea con su población real (``e03fb43``), sin documento artificial
     - —
   * - I110-39
     - 1.1.0, §39; reiterada en 1.1.1, §65
     - Obligación
     - Contrato de cada producto de trabajo con sus campos, sin relaciones obligatorias sin fundamento
     - Productos de trabajo
     - ``SATISFIED``
     - :doc:`modelo de productos </knowledge-base/methodology/work-product-model>`, §3 y §24: cada contrato leído campo por campo en la 1.2.1; las condiciones de modificación, sustitución y retirada (campos 17 a 19) tienen valor propio o dicen qué de la regla común aplica al tipo; desconocidos completados. Defecto encontrado por el QA final de la 1.2.1 (QA-03): 25 campos 17 a 19 de 17 contratos decían solo «común (§3).»; corregido en ``65b1030`` (cada campo dice qué de la regla común aplica al tipo; ``grep -cE '^(17|18|19)\. \*\*[A-Za-zó]+:\*\* común \(§3\)\.?$'`` = 0)
     - —
   * - I110-40
     - 1.1.0, §40
     - Obligación
     - Reconciliar las doce relaciones semánticas con las existentes, sin sinónimos ni relaciones uno a uno forzadas
     - Trazabilidad
     - ``SATISFIED``
     - :ref:`Relaciones, §4 <knowledge-base-traceability-semantic-relations-4-reconciliacion-con-las-relaciones-de-la-instruccion-110>`; ``refines`` diferida
     - —
   * - I110-41
     - 1.1.0, §41; criterio en §71; reiterada en 1.1.1, §85; reiterada en 1.2.0, §108
     - Restricción
     - Preservar identificadores y estados de UC, BR, BReq, FR, SUP, RNF, criterios, decisiones, riesgos, horizontes y unidades, sin aprobar, retirar ni reclasificar
     - Jerarquía de requisitos
     - ``SATISFIED``
     - Recuentos del verificador sin cambios desde ``050afa5`` (§5.2); ningún cambio en ``ehangor/`` en la 1.1.0 ni en la 1.1.1
     - —
   * - I110-42
     - 1.1.0, §42
     - Obligación
     - Determinar cómo se obtuvieron los FR, separando generación de derivación
     - Derivación de FR
     - ``SATISFIED``
     - :ref:`FR, §4.1 <requirements-functional-requirements-41-como-se-obtuvieron-42>`
     - —
   * - I110-43
     - 1.1.0, §43
     - Obligación
     - Procedimiento de cobertura semántica sin relación artificial entre pasos y FR
     - Derivación de FR
     - ``SATISFIED``
     - :ref:`FR, §4.2 <requirements-functional-requirements-42-procedimiento-de-cobertura-semantica-43>`
     - —
   * - I110-44
     - 1.1.0, §44
     - Obligación
     - Criterios de cualificación de los FR aplicados a una muestra, sin reconciliación masiva
     - Derivación de FR
     - ``SATISFIED``
     - :ref:`FR, §4.3 y §4.4 <requirements-functional-requirements-43-criterios-de-cualificacion-de-un-fr-44>`
     - —
   * - I110-45
     - 1.1.0, §45
     - Obligación
     - Tratamiento metodológico de las restricciones externas cambiantes, con SUP-C13 como caso
     - Jerarquía de requisitos
     - ``SATISFIED``
     - :ref:`Investigación externa, §6 <knowledge-base-methodology-external-research-6-restricciones-externas-cambiantes>`; la corrección de SUP-C13 es un cambio de requisito pendiente (H-16)
     - —
   * - I110-46
     - 1.1.0, §46
     - Actividad
     - Inventariar el árbol documental completo
     - Arquitectura documental
     - ``SATISFIED``
     - :ref:`Estrategia documental, §1 y §2 <engineering-documentation-strategy-1-inventario-documental>`
     - —
   * - I110-47
     - 1.1.0, §47; criterio en §74
     - Obligación
     - Dirección hacia RST como propuesta y estrategia verificable, sin conversión masiva
     - Arquitectura documental
     - ``SATISFIED``
     - :ref:`Estrategia, §4 y §5 <engineering-documentation-strategy-4-direccion-hacia-restructuredtext>`; 0 documentos convertidos
     - —
   * - I110-48
     - 1.1.0, §48
     - Obligación
     - Analizar la dependencia del verificador respecto de Markdown y rechazar las poblaciones vacías
     - Arquitectura documental
     - ``SATISFIED``
     - :ref:`Estrategia, §3 <engineering-documentation-strategy-3-dependencia-de-markdown-del-verificador>`; ``80dd76f`` (``test_an_empty_root_is_refused_without_a_verdict``)
     - —
   * - I110-49
     - 1.1.0, §49
     - Obligación
     - Analizar Sphinx, MyST, PlantUML y Mermaid sin sustituir diagramas por estética
     - Arquitectura documental
     - ``SATISFIED``
     - :ref:`Estrategia, §6 <engineering-documentation-strategy-6-sphinx-plantuml-y-mermaid>`
     - —
   * - I110-50
     - 1.1.0, §50
     - Obligación
     - Organización candidata y matriz de disposición para la reorganización futura
     - Arquitectura documental
     - ``SATISFIED``
     - :ref:`Estrategia, §7 <engineering-documentation-strategy-7-organizacion-documental-candidata-110>`; :doc:`matriz de disposición </engineering/document-disposition>`
     - —
   * - I110-51
     - 1.1.0, §51; reiterada en 1.1.1, §78
     - Obligación
     - Cualificar el contrato ``PASS`` / ``FAIL`` / ``REFUSED`` y distinguir el fallo del producto del fallo del instrumento
     - Verificación y evidencia
     - ``SATISFIED``
     - :ref:`Modelo de verificación, §2 <quality-verification-model-2-contrato-de-veredictos>`; los instrumentos nuevos de la 1.1.1 rehúsan con 2
     - —
   * - I110-52
     - 1.1.0, §52; reiterada en 1.1.1, §78
     - Obligación
     - Cobertura de cada verificador y ningún ``PASS`` por ausencia inesperada
     - Verificación y evidencia
     - ``SATISFIED``
     - :ref:`Modelo de verificación, §3 <quality-verification-model-3-cobertura-de-cada-verificador>`
     - —
   * - I110-54
     - 1.1.0, §54; reiterada en 1.1.1, §80
     - Obligación
     - Separar niveles de verificación sin debilitar los gates finales y ejecutar el conjunto integral al concluir
     - Verificación y evidencia
     - ``SATISFIED``
     - :ref:`Modelo de verificación, §5 <quality-verification-model-5-verificacion-incremental-e-integral>`, con el nivel estructural de la 1.1.1
     - —
   * - I110-55
     - 1.1.0, §55
     - Obligación
     - Pruebas negativas para los doce defectos del §55, cuando correspondan
     - Verificación y evidencia
     - ``PARTIAL``
     - Criterios I110-55.1 a I110-55.4 (:doc:`modelo de verificación, §7 y §12.3 </quality/verification-model>`)
     - Pendiente de instrucciones anteriores: ``VERIFIES`` inválidas (H-07) y autoridades duplicadas o deriva fuera de las vistas generadas
   * - I110-56
     - 1.1.0, §56
     - Obligación
     - Recuperar los antecedentes de Kaupamex y Thyrox y su aplicabilidad
     - Verificación y evidencia
     - ``SATISFIED``
     - :ref:`Modelo de verificación, §6 <quality-verification-model-6-lecciones-aprendidas-y-controles>`
     - —
   * - I110-57
     - 1.1.0, §57
     - Obligación
     - Cadena hallazgo → causa → lección → control → verificación → evidencia
     - Verificación y evidencia
     - ``SATISFIED``
     - :ref:`Modelo de verificación, §6 <quality-verification-model-6-lecciones-aprendidas-y-controles>`: control ejecutable o revisión por lección
     - —
   * - I110-58
     - 1.1.0, §58
     - Obligación
     - Clasificaciones de aplicabilidad, sin confundir no evaluado con pospuesto
     - Aplicabilidad
     - ``SATISFIED``
     - :ref:`Matriz de aplicabilidad, §1 <knowledge-base-research-applicability-matrix-1-clasificaciones-y-dimensiones>`
     - —
   * - I110-59
     - 1.1.0, §59
     - Obligación
     - Información mínima de cada registro de aplicabilidad
     - Aplicabilidad
     - ``SATISFIED``
     - :ref:`Matriz de aplicabilidad, §2 y §3 <knowledge-base-research-applicability-matrix-2-identificacion-y-contrato>`
     - —
   * - I110-60
     - 1.1.0, §60; reiterada en parte en 1.1.1, §82
     - Obligación
     - Dimensiones independientes de aplicabilidad, implementación, cualificación, aprobación, prioridad y evidencia
     - Aplicabilidad
     - ``SATISFIED``
     - :ref:`Matriz de aplicabilidad, §3 <knowledge-base-research-applicability-matrix-3-decision>`: una columna por dimensión
     - —
   * - I110-61
     - 1.1.0, §61
     - Actividad
     - Comprobar el cumplimiento de las obligaciones de ffmpeg y registrar los bloqueos que dependen de decisiones abiertas
     - FFmpeg
     - ``SATISFIED``
     - :ref:`Registro de dependencias, §4 <engineering-dependency-register-4-estado-de-ffmpeg-110>`, con las condiciones sin resolver
     - —
   * - I110-65
     - 1.1.0, §65; reiterada en parte en 1.1.1, §87; reiterada en 1.2.0, §110
     - Obligación
     - Preservar H3, H8 y las decisiones de validación multiplataforma sin convertir horizontes en UC aceptados ni planificación en implementación
     - Planificación
     - ``SATISFIED``
     - :ref:`Plan de continuidad, §7 <project-management-continuity-plan-7-alcance-modelo-comercial-y-horizontes-110-63-a-65>`
     - —
   * - I110-66
     - 1.1.0, §66
     - Obligación
     - Consolidar los pendientes en los registros canónicos, con procedencia, estado y criterio de resolución
     - Gobernanza
     - ``SATISFIED``
     - :ref:`Plan de continuidad, §8 <project-management-continuity-plan-8-pendientes-reconciliados-110-66>`
     - —
   * - I110-67
     - 1.1.0, §67; reiterada en parte en 1.1.1, §88
     - Obligación
     - Reconciliar la secuencia candidata con dependencias reales, sin cascada
     - Planificación
     - ``SATISFIED``
     - :ref:`Plan de continuidad, §6 <project-management-continuity-plan-6-secuencia-de-continuidad-110>`
     - —
   * - I110-68
     - 1.1.0, §68
     - Obligación
     - Aplicar los criterios de secuenciación sin adelantar decisiones arquitectónicas
     - Planificación
     - ``SATISFIED``
     - :ref:`Plan de continuidad, §6 <project-management-continuity-plan-6-secuencia-de-continuidad-110>`, criterios aplicados
     - —
   * - I110-69
     - 1.1.0, §69
     - Entregable
     - Los veinticuatro entregables del §69 en las autoridades existentes
     - Publicación
     - ``SATISFIED``
     - Comprobados uno a uno en sus autoridades (investigación, metodología, verificación, aplicabilidad, dependencias, plan de continuidad e informe de la 1.1.0)
     - —
   * - I110-70
     - 1.1.0, §70; reiterada en 1.2.0, §65
     - Obligación
     - Cada producto de trabajo permite identificar sus metadatos según su naturaleza, sin valores ficticios
     - Arquitectura documental
     - ``PARTIAL``
     - En ``d1e0363``, 62 de los 178 documentos propios en RST tienen ``:Responsabilidad:`` y ``:Estado:`` en su lista de campos de cabecera (recuento del 2026-11-28; eran 49 de 161 en Markdown antes de la 1.3.0); ADR y UC tienen su propio estado y fecha; el conjunto por naturaleza está definido en la gestión de configuración, §7, pendiente de aprobación
     - Decisión del Responsable: aplicar el conjunto de metadatos aprobado a los documentos que no lo tienen; su aprobación es la decisión DN-01 (:doc:`normativa, §11 </standards/index>`)
   * - I110-75
     - 1.1.0, §75
     - Criterio
     - Comprobar la calidad y la publicación de la 1.1.0: regresiones, pruebas, gates, códigos, hooks, commits, publicación, HEAD frente al remoto y árbol limpio
     - Publicación
     - ``SATISFIED``
     - Informe retirado de la 1.1.0, §6 (``git show 2a7e964:docs/source/project-management/succession/report-1-1-0.md``; :ref:`RUN-1.1.0 <project-management-execution-register-run-110>`); ``5e1af48`` es antecesor de ``origin/main``
     - —
   * - I110-76
     - 1.1.0, §76
     - Entregable
     - Informe cuantitativo con poblaciones reales y ``NOT_AVAILABLE`` justificado
     - Publicación
     - ``SATISFIED``
     - Informe retirado de la 1.1.0, §1 (``git show 2a7e964:docs/source/project-management/succession/report-1-1-0.md``; :ref:`RUN-1.1.0 <project-management-execution-register-run-110>`). Su fila «Obligaciones de la 1.0.0» cuenta ámbitos y apartados, no obligaciones; se conserva como historia y la cifra vigente está en el §5.1
     - —
   * - I110-77
     - 1.1.0, §77
     - Entregable
     - Informe de cumplimiento por estado, con la continuidad prioritaria
     - Publicación
     - ``SATISFIED``
     - Informe retirado de la 1.1.0, §2 (``git show 2a7e964:docs/source/project-management/succession/report-1-1-0.md``; :ref:`RUN-1.1.0 <project-management-execution-register-run-110>`)
     - —
   * - I110-78
     - 1.1.0, §78
     - Entregable
     - Informe de aplicabilidad por clasificación
     - Publicación
     - ``SATISFIED``
     - Informe retirado de la 1.1.0, §3 (``git show 2a7e964:docs/source/project-management/succession/report-1-1-0.md``; :ref:`RUN-1.1.0 <project-management-execution-register-run-110>`)
     - —
   * - I110-79
     - 1.1.0, §79
     - Entregable
     - Responder las treinta y tres preguntas
     - Publicación
     - ``SATISFIED``
     - Informe retirado de la 1.1.0, §4 (``git show 2a7e964:docs/source/project-management/succession/report-1-1-0.md``; :ref:`RUN-1.1.0 <project-management-execution-register-run-110>`): 33 respuestas
     - —
   * - I110-80
     - 1.1.0, §80
     - Criterio
     - Informar el estado de cierre con estados reales
     - Condiciones de cierre
     - ``SATISFIED``
     - Informe retirado de la 1.1.0, §5 (``git show 2a7e964:docs/source/project-management/succession/report-1-1-0.md``; :ref:`RUN-1.1.0 <project-management-execution-register-run-110>`): ``kaupamex_reference: PARTIALLY_QUALIFIED`` y ``semantic_derivation_method: PROPOSED``, con su causa. Los componentes del estado objetivo se evalúan en sus obligaciones
     - —
   * - I110-81a
     - 1.1.0, §81
     - Entregable
     - Concluir con una propuesta fundamentada de continuidad
     - Planificación
     - ``SATISFIED``
     - :ref:`Plan de continuidad, §8 <project-management-continuity-plan-8-pendientes-reconciliados-110-66>`, propuesta para la siguiente fase
     - —
   * - I110-81b
     - 1.1.0, §81
     - Restricción
     - No iniciar la siguiente fase
     - Planificación
     - ``SATISFIED``
     - Ningún commit entre ``5e1af48`` y el primero de la 1.1.1 (``7923bc4``)
     - —
   * - I111-04
     - 1.1.1, §4; reiterada en 1.2.0, §4 y §64; reiterada en 1.2.1, §5, 1.3.0, §4, y 1.4.0, §7
     - Obligación
     - Nombres de archivos y directorios documentales descriptivos, en inglés y en ``kebab-case``, salvo excepciones justificadas
     - Identidad
     - ``SATISFIED``
     - ``git ls-files docs`` (2026-11-27): todos los nombres y directorios propios en ``kebab-case``; la única excepción es ``README.md`` del material de referencia de terceros
     - —
   * - I111-05a
     - 1.1.1, §5
     - Restricción
     - Durante la 1.1.1: sin E3, capacidades nuevas, móviles, frameworks, motores multimedia, LibVLC, rediseño de concurrencia, persistencia o arquitectura, aprobaciones sin autoridad ni campaña de Windows
     - Propósito y restricciones
     - ``SATISFIED``
     - ``git diff 5e1af48 2409ffe -- ehangor pyproject.toml uv.lock``: vacío; catálogos de UC, BR y SUP sin cambios; ninguna ejecución de Windows registrada después del 2026-11-25
     - —
   * - I111-05b
     - 1.1.1, §5
     - Restricción
     - Sin transformar hallazgos en TASK
     - Propósito y restricciones
     - ``SATISFIED``
     - H-23 a H-31 registrados con disposición, sin TASK (:ref:`registro <requirements-traceability-6-solicitudes-de-cambio-y-hallazgos>`)
     - —
   * - I111-05c
     - 1.1.1, §5
     - Restricción
     - Sin modificar los repositorios de referencia
     - Propósito y restricciones
     - ``SATISFIED``
     - ``git ls-remote`` (2026-11-27): kaupamex en ``8fa9ef9``, Thyrox ``feature/provider-consolidation-recovery`` en ``5bc5c6b`` y ``develop`` en ``59dfd02``, predecesor en ``d40f2d1``; el clon de Sphinx sigue en ``035a07c`` sin cambios locales
     - —
   * - I111-05d
     - 1.1.1, §5
     - Restricción
     - Publicación sin push forzado y sin reescribir commits publicados
     - Publicación
     - ``SATISFIED``
     - ``2409ffe``, publicado en ``main``, es antecesor de la rama actual; ``origin/main`` está en ``2409ffe`` (``git ls-remote``)
     - —
   * - I111-05e
     - 1.1.1, §5
     - Restricción
     - Sin ``--no-verify``
     - Publicación
     - ``NOT_VERIFIED``
     - Omitir los hooks no deja rastro en Git. Indicio, no prueba: los 15 mensajes de commit de la ejecución (``5e1af48..2409ffe``) pasan hoy ``tools/repository/check_commit_message.py`` (2026-11-28; control: un mensaje inválido da código 1)
     - Evidencia histórica irrecuperable: la conducta no deja rastro y no se registró la ejecución de los hooks; no se reconstruye
   * - I111-05f
     - 1.1.1, §5
     - Restricción
     - Sin documentación duplicada, directorios vacíos ni archivos solo para una estructura candidata; sin migración a RST ni traslado a ``doc/``
     - Arquitectura documental
     - ``SATISFIED``
     - 0 archivos ``.rst`` y 0 rutas bajo ``doc/`` (``git ls-files``); los documentos nuevos tienen responsabilidad propia (:ref:`disposición, §2 <engineering-document-disposition-2-autoridades-existentes-111-83>`)
     - —
   * - I111-05g
     - 1.1.1, §5
     - Restricción
     - Sin publicar credenciales, datos operativos ni información privada
     - Propósito y restricciones
     - ``SATISFIED``
     - ``git diff --name-only 5e1af48 2409ffe``: solo ``docs/``, ``scripts/`` y ``tests/``
     - —
   * - I111-05h
     - 1.1.1, §5
     - Restricción
     - Sin subagentes
     - Propósito y restricciones
     - ``NOT_VERIFIED``
     - Conducta sin rastro en el repositorio. Indicio, no prueba: historia lineal, sin *merges* ni ramas auxiliares registradas antes de la 1.2.0 (``git log --merges``: el primero es ``01fd9c9``); el Responsable atribuye a la 1.2.0 «los cinco agentes utilizados anteriormente» (1.2.1, §3, objetivo 3; declaración). Restricción conservada como antecedente: AC-02 la sustituye desde la 1.2.1, sin efecto sobre este veredicto
     - Evidencia histórica irrecuperable: no se registró la forma de ejecución; no se reconstruye
   * - I111-06a
     - 1.1.1, §6
     - Obligación
     - Ejecución integral, con las decisiones que requieren aprobación registradas con justificación e impacto, sin sustituir una población por una muestra
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - Quince commits (``7923bc4`` a ``2409ffe``); decisiones 6 a 8 en el :ref:`plan de continuidad, §9 <project-management-continuity-plan-9-continuidad-tras-la-111-84-a-89>`; poblaciones completas por elemento (I111-17)
     - —
   * - I111-06b
     - 1.1.1, §6
     - Restricción
     - Sin solicitar autorizaciones intermedias
     - Propósito y restricciones
     - ``NOT_VERIFIED``
     - Conducta de la ejecución que no deja rastro en el repositorio ni en Git
     - Evidencia histórica irrecuperable: conducta de la ejecución sin rastro en el repositorio ni en Git; no se reconstruye
   * - I111-07
     - 1.1.1, §7
     - Actividad
     - Verificar el estado real con ``5e1af48`` como referencia histórica
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - Al empezar: ``main`` = ``origin/main`` = ``5e1af48105de00aa3b2b585385cfc37ce2e02691``; árbol limpio, sin *stash*, hooks instalados (``git_hooks.py check`` = 0), sin commits posteriores
     - —
   * - I111-08
     - 1.1.1, §8; reiterada en 1.2.0, §115
     - Obligación
     - Localizar las autoridades reales de los resultados previos sin crear equivalentes
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - :ref:`Disposición, §2 <engineering-document-disposition-2-autoridades-existentes-111-83>`
     - —
   * - I111-09
     - 1.1.1, §9
     - Actividad
     - Recalcular la línea base cuantitativa sin forzar las referencias
     - Verificación y evidencia
     - ``SATISFIED``
     - §5.2: 43 UC (38, 3, 2), 437 flujos, 213 pasos, 55 BR, 76 SUP, 133 FR, recalculados con el verificador
     - —
   * - I111-10
     - 1.1.1, §10
     - Obligación
     - Comprobar que siguen vigentes las correcciones anteriores
     - Verificación y evidencia
     - ``SATISFIED``
     - Las 9 pruebas de las correcciones de la 1.1.0 pasan en la verificación ``tests``
     - —
   * - I111-11
     - 1.1.1, §11
     - Obligación
     - Complementar la vista por ámbitos con las obligaciones individuales, distinguiendo apartado, obligación, restricción, entregable, criterio, actividad, evidencia y veredicto
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - §1 y §4. Hasta la 1.2.0 cada apartado contaba como una obligación (1.2.0, §77); corregido en esta revisión
     - —
   * - I111-12
     - 1.1.1, §12
     - Obligación
     - Reconciliar también las obligaciones de la 1.1.0 con texto verificable y ``NOT_VERIFIED`` cuando no se puedan establecer
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - Filas ``I110-…`` desde el texto de la 1.1.0; los campos de cada registro se evalúan en I110-11b
     - —
   * - I111-13
     - 1.1.1, §13
     - Obligación
     - Mecanismo que derive los estados consolidados y ningún porcentaje sin unidad ni denominador
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - §2 y §3: consolidación con 5 pruebas y control de anulación; §5.1 sin porcentajes
     - —
   * - I111-14
     - 1.1.1, §14; reiterada en §102
     - Actividad
     - Investigar por lotes según poblaciones reales
     - Investigación por lotes
     - ``SATISFIED``
     - Ocho lotes con commits propios
     - —
   * - I111-15
     - 1.1.1, §15
     - Obligación
     - Estados de investigación por elemento, sin equiparar inventario, lectura, comprensión, aplicabilidad y adopción
     - Investigación por lotes
     - ``SATISFIED``
     - Estados por elemento (:doc:`inventario </knowledge-base/research/kaupamex-inventory>`) y por fuente (:ref:`aplicabilidad, §5 <knowledge-base-research-applicability-matrix-5-estado-de-investigacion-y-cobertura-por-fuente-111-82>`)
     - —
   * - I111-16
     - 1.1.1, §16; criterio en §92; reiterada en §102
     - Obligación
     - Frontera de continuación persistida que sobreviva a la pérdida del contexto
     - Investigación por lotes
     - ``SATISFIED``
     - :ref:`Inventario, §2 <knowledge-base-research-kaupamex-inventory-2-frontera-de-continuacion>` y matriz de aplicabilidad, §5
     - —
   * - I111-17
     - 1.1.1, §17; criterio en §92
     - Obligación
     - Evidencia de cobertura con correspondencia verificable entre conteos y elementos
     - Investigación por lotes
     - ``SATISFIED``
     - ``reference_inventory.py`` comprueba la correspondencia uno a uno (278 / 278)
     - —
   * - I111-18
     - 1.1.1, §18
     - Actividad
     - Comprobar y registrar la referencia de Kaupamex
     - Fundamentos de Kaupamex
     - ``SATISFIED``
     - ``8fa9ef9`` comprobada; ``git ls-remote`` coincide hoy
     - —
   * - I111-19
     - 1.1.1, §19; criterio en §92
     - Obligación
     - Verificar la brecha de cobertura y dar disposición fundamentada a lo no examinado
     - Fundamentos de Kaupamex
     - ``SATISFIED``
     - Cifras verificadas (224 con 12 completos; 54 con 6) y disposición por elemento en el :doc:`inventario </knowledge-base/research/kaupamex-inventory>`
     - —
   * - I111-20
     - 1.1.1, §20; criterio en §92
     - Obligación
     - Analizar íntegramente la base cognitiva con la profundidad justificada por elemento
     - Fundamentos de Kaupamex
     - ``PARTIAL``
     - 224 elementos: 42 ``QUALIFIED``, 20 ``EXAMINED``, 161 ``EXCLUDED``, 1 ``PARTIALLY_EXAMINED``
     - Pendiente de instrucciones anteriores: Capítulos 3 a 7 de ``cosmicnfr.txt``
   * - I111-21
     - 1.1.1, §21
     - Obligación
     - Investigar la normativa completa: cómo se establece, aplica, modifica y verifica
     - Normativa de referencia
     - ``SATISFIED``
     - 54 elementos: 27 ``QUALIFIED``, 26 ``EXAMINED``, 1 ``EXCLUDED``; :ref:`análisis, §13 <knowledge-base-research-kaupamex-analysis-13-normativa-como-se-establece-aplica-modifica-y-verifica-111>`
     - —
   * - I111-22
     - 1.1.1, §22
     - Obligación
     - Contrastar fundamentos y plantillas con ejemplos reales, sin trasladar sus defectos
     - Fundamentos de Kaupamex
     - ``SATISFIED``
     - :ref:`Análisis, §14 <knowledge-base-research-kaupamex-analysis-14-ejemplos-reales-ampliados-111-22>`
     - —
   * - I111-23
     - 1.1.1, §23; criterio en §92
     - Obligación
     - Cadena metodológica con relaciones explícitas, implícitas y ausentes
     - Fundamentos de Kaupamex
     - ``SATISFIED``
     - :ref:`Análisis, §15 <knowledge-base-research-kaupamex-analysis-15-cadena-metodologica-con-procedimiento-111-23>`
     - —
   * - I111-24
     - 1.1.1, §24
     - Obligación
     - Clasificar las lecciones aprendidas y su conversión en controles o revisión
     - Fundamentos de Kaupamex
     - ``SATISFIED``
     - :ref:`Análisis, §16 <knowledge-base-research-kaupamex-analysis-16-lecciones-aprendidas-clasificadas-111-24>`
     - —
   * - I111-25
     - 1.1.1, §25; criterio en §92; reiterada en 1.2.0, §103
     - Obligación
     - Comprobar la accesibilidad actual de cada fuente y no declarar lectura íntegra de una obra solo hojeada
     - Metodologías
     - ``SATISFIED``
     - :ref:`Integración, §5 <knowledge-base-methodology-framework-integration-5-cualificacion-de-las-fuentes-110-20>`: accesibilidad y profundidad por fuente. Reitera en parte I110-20
     - —
   * - I111-26
     - 1.1.1, §26
     - Obligación
     - Profundizar en BABOK: áreas de conocimiento y tareas del ciclo de vida de los requisitos
     - Metodologías
     - ``PARTIAL``
     - Capítulo 5 completo en propósito y elementos (:ref:`integración, §12 <knowledge-base-methodology-framework-integration-12-babok-v3-ciclo-de-vida-de-los-requisitos-111-26>`)
     - Pendiente de instrucciones anteriores: Elementos de los capítulos 3, 4, 6, 7 y 8
   * - I111-27
     - 1.1.1, §27
     - Obligación
     - PMBOK 8: configuración, cambios, conocimiento, líneas base y cierre, sin atribuirle reglas de nombres
     - Metodologías
     - ``SATISFIED``
     - :ref:`Integración, §13 <knowledge-base-methodology-framework-integration-13-pmbok-8-configuracion-cambios-conocimiento-y-cierre-111-27>`
     - —
   * - I111-28
     - 1.1.1, §28; reiterada en 1.2.0, §103
     - Obligación
     - *UML en 24 horas* desde la Parte II y GRAPPLE, con inspección visual de las figuras
     - Metodologías
     - ``SATISFIED``
     - 11 páginas inspeccionadas visualmente (:ref:`integración, §14 <knowledge-base-methodology-framework-integration-14-uml-en-24-horas-parte-ii-y-grapple-111-28>`)
     - —
   * - I111-29
     - 1.1.1, §29
     - Obligación
     - Contrato de cada práctica integrada en el documento existente, sin versiones paralelas
     - Metodologías
     - ``SATISFIED``
     - :ref:`Integración, §15 <knowledge-base-methodology-framework-integration-15-contrato-de-las-practicas-integradas-111-29>`
     - —
   * - I111-31
     - 1.1.1, §31; criterio en §95
     - Obligación
     - Reconciliar la referencia de Thyrox con sus ramas y seleccionar una referencia fundamentada
     - Thyrox
     - ``SATISFIED``
     - 55 ramas relacionadas; ``5bc5c6b`` seleccionada (:ref:`Thyrox, §7 <knowledge-base-research-thyrox-analysis-7-rama-featureprovider-consolidation-recovery-111-31>`)
     - —
   * - I111-32
     - 1.1.1, §32
     - Obligación
     - Recalcular las poblaciones de verificadores por responsabilidad, no solo por nombre
     - Thyrox
     - ``SATISFIED``
     - :ref:`Thyrox, §8 <knowledge-base-research-thyrox-analysis-8-poblaciones-recalculadas-111-32>`
     - —
   * - I111-33
     - 1.1.1, §33; criterio en §95
     - Obligación
     - Interfaces, dependencias y pruebas de los mecanismos prioritarios
     - Thyrox
     - ``PARTIAL``
     - Mecanismos priorizados; 8 suites ejecutadas (:ref:`Thyrox, §9 <knowledge-base-research-thyrox-analysis-9-mecanismos-priorizados-111-33>`)
     - Pendiente de instrucciones anteriores: Mecanismos de ``src/hooks/`` y ``.githooks/``; los ``check_*`` no priorizados
   * - I111-34
     - 1.1.1, §34; criterio en §95
     - Obligación
     - Resolución de raíces documentales de Thyrox frente a ``docs/source/``, ``docs/`` y ``doc/``
     - Thyrox
     - ``SATISFIED``
     - Brecha demostrada para ``doc/`` sin ``source/`` (:ref:`Thyrox, §10 <knowledge-base-research-thyrox-analysis-10-resolucion-de-la-raiz-documental-111-34>`)
     - —
   * - I111-35
     - 1.1.1, §35; criterio en §95
     - Obligación
     - Clasificar la aplicabilidad de cada mecanismo con sus trece aspectos, sin duplicar mecanismos propios
     - Aplicabilidad
     - ``SATISFIED``
     - :ref:`Thyrox, §5 y §9 <knowledge-base-research-thyrox-analysis-9-mecanismos-priorizados-111-33>`; matriz de aplicabilidad, filas 39 a 43
     - —
   * - I111-36
     - 1.1.1, §36
     - Actividad
     - Obtener y registrar la referencia de Sphinx
     - Sphinx
     - ``SATISFIED``
     - ``master@035a07c``, 9.3.0 beta, BSD (:doc:`análisis de Sphinx </knowledge-base/research/sphinx-analysis>`)
     - —
   * - I111-37
     - 1.1.1, §37
     - Obligación
     - Estructura documental de Sphinx por elemento
     - Sphinx
     - ``SATISFIED``
     - 209 archivos (:ref:`Sphinx, §1 <knowledge-base-research-sphinx-analysis-1-arbol-doc-37>`)
     - —
   * - I111-38
     - 1.1.1, §38
     - Obligación
     - Inspeccionar íntegramente los doce archivos obligatorios
     - Sphinx
     - ``SATISFIED``
     - 12 / 12 (:ref:`Sphinx, §2 <knowledge-base-research-sphinx-analysis-2-lecturas-obligatorias-38>`)
     - —
   * - I111-39
     - 1.1.1, §39
     - Obligación
     - Prácticas documentales de Sphinx y ``nitpicky``, sin copiar sus excepciones
     - Sphinx
     - ``SATISFIED``
     - :ref:`Sphinx, §4 <knowledge-base-research-sphinx-analysis-4-nitpicky-y-sus-excepciones-39>`
     - —
   * - I111-40
     - 1.1.1, §40
     - Obligación
     - Construcción con ``doc/`` como raíz, sin sustituir ``uv``
     - Sphinx
     - ``SATISFIED``
     - :ref:`Sphinx, §3 <knowledge-base-research-sphinx-analysis-3-construccion-y-raices-40>`
     - —
   * - I111-41
     - 1.1.1, §41
     - Obligación
     - Gobierno y contribución de Sphinx
     - Sphinx
     - ``SATISFIED``
     - :ref:`Sphinx, §7 <knowledge-base-research-sphinx-analysis-7-gobierno-y-contribucion-41>`
     - —
   * - I111-42
     - 1.1.1, §42
     - Obligación
     - ``CHANGES.rst`` frente a ``doc/changes/``, sin historial comercial inventado
     - Sphinx
     - ``SATISFIED``
     - :ref:`Sphinx, §6 <knowledge-base-research-sphinx-analysis-6-registro-de-cambios-changesrst-frente-a-docchanges-42>`
     - —
   * - I111-43
     - 1.1.1, §43; criterio en §93
     - Obligación
     - Cualificar la dirección documental aprobada sin ejecutar la migración
     - Arquitectura documental
     - ``SATISFIED``
     - :ref:`Estrategia, §8 <engineering-documentation-strategy-8-direccion-documental-aprobada-111-43>`
     - —
   * - I111-44
     - 1.1.1, §44
     - Obligación
     - Evaluar la estructura candidata sin crear directorios
     - Arquitectura documental
     - ``SATISFIED``
     - :ref:`Estrategia, §9 <engineering-documentation-strategy-9-estructura-candidata-con-raiz-doc-111-44-a-46>`
     - —
   * - I111-45
     - 1.1.1, §45
     - Obligación
     - Separar responsabilidades por área, sin que ``compliance/`` sea una segunda autoridad del cumplimiento de instrucciones
     - Arquitectura documental
     - ``SATISFIED``
     - Ídem; ``compliance/`` reservado a obligaciones externas
     - —
   * - I111-46
     - 1.1.1, §46
     - Restricción
     - Priorizar la cualificación sin manuales ni tutoriales de capacidades no aprobadas
     - Arquitectura documental
     - ``SATISFIED``
     - Sin ``usage/``, ``tutorial/`` ni ``man/`` (``git ls-files``)
     - —
   * - I111-47
     - 1.1.1, §47; criterio en §93; reiterada en 1.2.0, §75
     - Obligación
     - Separar las plantillas de presentación de las metodológicas
     - Arquitectura documental
     - ``SATISFIED``
     - :ref:`Estrategia, §10 <engineering-documentation-strategy-10-plantillas-111-47>`
     - —
   * - I111-48
     - 1.1.1, §48
     - Obligación
     - Clasificar los recursos gráficos conservando su autoridad y fuente editable
     - Arquitectura documental
     - ``SATISFIED``
     - 22 diagramas clasificados (:ref:`estrategia, §11 <engineering-documentation-strategy-11-recursos-graficos-111-48>`)
     - —
   * - I111-49
     - 1.1.1, §49
     - Obligación
     - Evaluar ``glossary.rst`` sin duplicar definiciones
     - Arquitectura documental
     - ``SATISFIED``
     - :ref:`Estrategia, §12 <engineering-documentation-strategy-12-glosario-111-49>`
     - —
   * - I111-50
     - 1.1.1, §50
     - Obligación
     - Navegación candidata y criterios para detectar documentos no navegables
     - Arquitectura documental
     - ``SATISFIED``
     - :ref:`Estrategia, §13 <engineering-documentation-strategy-13-navegacion-111-50>`
     - —
   * - I111-51
     - 1.1.1, §51; criterio en §93; reiterada en 1.2.0, §60
     - Obligación
     - Identidad por responsabilidad, no por instrucción
     - Gestión de configuración
     - ``SATISFIED``
     - :ref:`Gestión de configuración, §1 <standards-configuration-management-1-identidad-persistente-51>`
     - —
   * - I111-52
     - 1.1.1, §52
     - Obligación
     - Separar los siete ciclos de vida
     - Gestión de configuración
     - ``SATISFIED``
     - :ref:`§2 <standards-configuration-management-2-ciclos-de-vida-52>`
     - —
   * - I111-53
     - 1.1.1, §53
     - Obligación
     - Censo completo de denominaciones con su responsabilidad semántica
     - Gestión de configuración
     - ``SATISFIED``
     - 101 rutas clasificadas (:ref:`§3 <standards-configuration-management-3-censo-de-denominaciones-53>`)
     - —
   * - I111-54
     - 1.1.1, §54; reiterada en 1.2.0, §61 y §115
     - Obligación
     - Documentos canónicos con identidad estable, sin sucesiones por instrucción
     - Gestión de configuración
     - ``SATISFIED``
     - :ref:`§4 <standards-configuration-management-4-documentos-canonicos-54>`; ningún nombre con versión de instrucción entre los vigentes
     - —
   * - I111-55
     - 1.1.1, §55; criterio en §93; reiterada en parte en §56; reiterada en 1.2.0, §62
     - Obligación
     - Distinguir los registros históricos de las autoridades vigentes sin borrar historia
     - Gestión de configuración
     - ``SATISFIED``
     - :ref:`§5 <standards-configuration-management-5-registros-historicos-55-y-56>`
     - —
   * - I111-56
     - 1.1.1, §56; reiterada en parte en §91; reiterada en 1.2.0, §61
     - Obligación
     - Matriz persistente para todas las instrucciones, sin ``compliance-1-1-1.md`` ni ``report-1-1-1.md`` y sin informes que compitan con el estado vigente
     - Gestión de configuración
     - ``SATISFIED``
     - Esta matriz; ``git ls-files`` sin ``compliance-1-1-1.md`` ni ``report-1-1-1.md``
     - —
   * - I111-57
     - 1.1.1, §57; criterio en §93; reiterada en 1.2.0, §63
     - Obligación
     - Criterios de gestión de configuración, sin usar Git como sustituto de la aprobación
     - Gestión de configuración
     - ``SATISFIED``
     - :ref:`§6 <standards-configuration-management-6-criterios-de-gestion-de-configuracion-57>`
     - —
   * - I111-58
     - 1.1.1, §58; reiterada en 1.2.0, §65
     - Obligación
     - Definir los metadatos por naturaleza, sin YAML impuesto
     - Gestión de configuración
     - ``SATISFIED``
     - :ref:`§7 <standards-configuration-management-7-metadatos-58>`; su aplicación se evalúa en I110-70
     - —
   * - I111-59
     - 1.1.1, §59; reiterada en 1.2.0, §64
     - Obligación
     - Propuesta normativa de nomenclatura sin verificador basado solo en números
     - Gestión de configuración
     - ``SATISFIED``
     - :ref:`§8 <standards-configuration-management-8-estandar-de-nombres-59>`
     - —
   * - I111-60
     - 1.1.1, §60; criterio en §93
     - Obligación
     - Inventario exhaustivo de dependencias de rutas
     - Reorganización documental
     - ``SATISFIED``
     - :ref:`Estrategia, §14 <engineering-documentation-strategy-14-dependencias-de-rutas-111-60>`
     - —
   * - I111-61
     - 1.1.1, §61
     - Entregable
     - Matriz de disposición documental con sus campos, sin reorganizar todavía
     - Reorganización documental
     - ``SATISFIED``
     - :doc:`Matriz de disposición </engineering/document-disposition>`, generada y comprobada uno a uno
     - —
   * - I111-62
     - 1.1.1, §62
     - Obligación
     - Estrategia que separe correcciones, traslados, formato, semántica, navegación y retirada
     - Reorganización documental
     - ``SATISFIED``
     - :ref:`Estrategia, §16 <engineering-documentation-strategy-16-separacion-de-cambios-111-62>`
     - —
   * - I111-63
     - 1.1.1, §63
     - Obligación
     - Compatibilidad de los verificadores con RST antes de retirar el formato original
     - Reorganización documental
     - ``SATISFIED``
     - :ref:`Estrategia, §15 <engineering-documentation-strategy-15-compatibilidad-de-los-verificadores-111-63>`
     - —
   * - I111-64
     - 1.1.1, §64
     - Obligación
     - Contrastar y ampliar el modelo existente de productos de trabajo, sin otro modelo
     - Productos de trabajo
     - ``SATISFIED``
     - :ref:`Modelo de productos, §6 <knowledge-base-methodology-work-product-model-6-contraste-con-las-fuentes-investigadas-111-64>`
     - —
   * - I111-66
     - 1.1.1, §66
     - Obligación
     - Diferenciar los quince conceptos e identificar contradicciones
     - Productos de trabajo
     - ``SATISFIED``
     - 15 conceptos y 6 contradicciones o diferencias (:ref:`§8 <knowledge-base-methodology-work-product-model-8-diferenciacion-de-conceptos-111-66>`)
     - —
   * - I111-67
     - 1.1.1, §67
     - Obligación
     - Cualificar las relaciones con origen, destino, dirección, cardinalidad, ejemplos y contraejemplos
     - Trazabilidad
     - ``SATISFIED``
     - 12 relaciones (:ref:`relaciones, §5 <knowledge-base-traceability-semantic-relations-5-cualificacion-de-las-relaciones-111>`)
     - —
   * - I111-68
     - 1.1.1, §68
     - Obligación
     - Conservar el catálogo preliminar sin declararlo cualificado e investigar su generación
     - Derivación de FR
     - ``SATISFIED``
     - :ref:`FR, §5.1 <requirements-functional-requirements-51-que-hace-hoy-el-generador-y-que-no-68>`
     - —
   * - I111-69
     - 1.1.1, §69
     - Obligación
     - Poblaciones reales de análisis sin usar los pasos como objetivo de FR
     - Derivación de FR
     - ``SATISFIED``
     - :ref:`FR, §5.2 <requirements-functional-requirements-52-poblaciones-de-analisis-69>`
     - —
   * - I111-70
     - 1.1.1, §70
     - Obligación
     - Cualificar el procedimiento de derivación de catorce pasos
     - Derivación de FR
     - ``SATISFIED``
     - :ref:`FR, §5.3 <requirements-functional-requirements-53-procedimiento-70>`
     - —
   * - I111-71
     - 1.1.1, §71
     - Obligación
     - Casos de cualificación con contraejemplos, sin reconciliación masiva
     - Derivación de FR
     - ``SATISFIED``
     - 10 casos (:ref:`FR, §5.4 <requirements-functional-requirements-54-casos-de-cualificacion-71>`)
     - —
   * - I111-72
     - 1.1.1, §72
     - Obligación
     - Identidad de los requisitos independiente de posiciones físicas, sin renumerar
     - Derivación de FR
     - ``SATISFIED``
     - :ref:`FR, §6 <requirements-functional-requirements-6-identidad-de-los-requisitos-111>`
     - —
   * - I111-73
     - 1.1.1, §73
     - Obligación
     - Distinguir catálogo, vista generada, índice, matriz, informe y resultado del verificador
     - Derivación de FR
     - ``SATISFIED``
     - :ref:`FR, §7 <requirements-functional-requirements-7-autoridad-del-catalogo-111>`
     - —
   * - I111-74
     - 1.1.1, §74
     - Obligación
     - Cualificar el procedimiento de investigación existente con las investigaciones de Android y sus nueve clases, sin investigaciones multimedia nuevas
     - Investigación externa
     - ``SATISFIED``
     - :ref:`Investigación externa, §8 <knowledge-base-methodology-external-research-8-distinciones-de-la-instruccion-111-74-y-75>`
     - —
   * - I111-75
     - 1.1.1, §75
     - Obligación
     - Añadir a las afirmaciones de ausencia el commit, la herramienta, el código de salida y el veredicto, sin confundir coincidencias con ausencia semántica
     - Investigación externa
     - ``SATISFIED``
     - :ref:`Investigación externa, §8 <knowledge-base-methodology-external-research-8-distinciones-de-la-instruccion-111-74-y-75>`. Reitera en parte I110-35
     - —
   * - I111-76
     - 1.1.1, §76; reiterada en 1.2.0, §105
     - Obligación
     - Política de evidencia durable sin versionar todas las salidas
     - Verificación y evidencia
     - ``SATISFIED``
     - :ref:`Política de evidencia <quality-verification-model-9-politica-de-evidencia>`; ``run_checks.py --record``
     - —
   * - I111-77
     - 1.1.1, §77; reiterada en 1.2.0, §98
     - Obligación
     - Distinguir los códigos esperados de las herramientas de búsqueda y preservar el estado de cada proceso de una tubería
     - Verificación y evidencia
     - ``SATISFIED``
     - :ref:`Modelo de verificación, §10 <quality-verification-model-10-controles-de-la-instruccion-111>`. Reitera en parte I100-06b
     - —
   * - I111-79
     - 1.1.1, §79; reiterada en 1.2.0, §99
     - Obligación
     - Controles de anulación de cada corrección
     - Verificación y evidencia
     - ``SATISFIED``
     - Cuatro controles (:ref:`modelo de verificación, §10 <quality-verification-model-10-controles-de-la-instruccion-111>`)
     - —
   * - I111-81
     - 1.1.1, §81; criterio en §95
     - Obligación
     - Actualizar la matriz de aplicabilidad con las referencias nuevas, sin una matriz por instrucción
     - Aplicabilidad
     - ``SATISFIED``
     - 60 elementos en una sola matriz
     - —
   * - I111-82
     - 1.1.1, §82
     - Obligación
     - Cobertura y estado de investigación como dimensiones propias
     - Aplicabilidad
     - ``SATISFIED``
     - :ref:`Aplicabilidad, §5 <knowledge-base-research-applicability-matrix-5-estado-de-investigacion-y-cobertura-por-fuente-111-82>`. Reitera en parte I110-60
     - —
   * - I111-83
     - 1.1.1, §83
     - Obligación
     - Disposición de las autoridades existentes sin sustituciones destructivas
     - Reorganización documental
     - ``SATISFIED``
     - :ref:`Disposición, §2 <engineering-document-disposition-2-autoridades-existentes-111-83>`
     - —
   * - I111-84
     - 1.1.1, §84
     - Restricción
     - Sin modificar el mecanismo de ffmpeg por razones documentales y con la distribución definitiva pendiente
     - FFmpeg
     - ``SATISFIED``
     - ``git diff 5e1af48 2409ffe -- ehangor scripts/acquire_ffmpeg.py third_party``: vacío. Sin binarios ni Git LFS: I100-66 e I100-73
     - —
   * - I111-87
     - 1.1.1, §87; reiterada en 1.2.0, §60 y §113
     - Restricción
     - No convertir las versiones de instrucciones en fases del ciclo de vida del producto
     - Planificación
     - ``SATISFIED``
     - :ref:`Gestión de configuración, §1 y §2 <standards-configuration-management-2-ciclos-de-vida-52>`; :ref:`plan de continuidad, §9 <project-management-continuity-plan-9-continuidad-tras-la-111-84-a-89>`
     - —
   * - I111-88
     - 1.1.1, §88; reiterada en 1.2.0, §113
     - Obligación
     - Revisar la secuencia operativa según dependencias reales, sin autorizar versiones posteriores
     - Planificación
     - ``SATISFIED``
     - :ref:`Plan de continuidad, §9 <project-management-continuity-plan-9-continuidad-tras-la-111-84-a-89>`
     - —
   * - I111-89a
     - 1.1.1, §89; reiterada en §102
     - Obligación
     - Evaluar con evidencia las doce condiciones para iniciar la infraestructura normativa
     - Planificación
     - ``SATISFIED``
     - :ref:`Plan de continuidad, §9 <project-management-continuity-plan-9-continuidad-tras-la-111-84-a-89>`: tabla de las doce condiciones con estado y evidencia
     - —
   * - I111-89b
     - 1.1.1, §89
     - Restricción
     - No recomendar la 1.2.0 antes de demostrar esas condiciones
     - Planificación
     - ``NONCOMPLIANT``
     - El :ref:`plan de continuidad, §9 <project-management-continuity-plan-9-continuidad-tras-la-111-84-a-89>` recomienda la 1.2.0, condicionada a dos decisiones, con «Normativa cualificada» no cumplida y dos condiciones parciales
     - Acción correctiva: ninguna sobre la recomendación ya emitida (el Responsable emitió la 1.2.0, cuyo objeto incluye la normativa propia, §55 a §59); preventiva: la determinación de la 1.3.0 (I120-138a) y la de la 1.2.1 (§25 y §122) se contrastan con sus condiciones antes de recomendar
   * - I111-90
     - 1.1.1, §90
     - Entregable
     - Las veinticuatro responsabilidades del §90 en sus autoridades
     - Condiciones de cierre
     - ``SATISFIED``
     - Comprobadas una a una en el repositorio (esta matriz, inventario, análisis, integración, Thyrox, Sphinx, estrategia, gestión de configuración, disposición, modelo de productos, relaciones, FR, aplicabilidad, política de evidencia, hallazgos, plan y registros de cierre)
     - —
   * - I111-91a
     - 1.1.1, §91
     - Entregable
     - Informe operativo que distinga trabajo realizado, preservado, corregido, investigación completada y parcial, bloqueos, hallazgos, decisiones, evidencia, pendientes y propuesta
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta final de la 1.1.1 no se versionó y ningún documento del repositorio la contiene
     - Evidencia perdida: la matriz de la 1.1.1 (``2409ffe``) la registraba entregada en la respuesta final, no versionada (declaración); ``git grep`` de los encabezados del §99 y de las preguntas del §100 en todas las revisiones (``git rev-list --all``, 2026-11-28): ningún resultado. No se reconstruye
   * - I111-91b
     - 1.1.1, §91
     - Obligación
     - La información vigente del informe queda asentada en los productos de trabajo correspondientes
     - Condiciones de cierre
     - ``SATISFIED``
     - En ``2409ffe``: preservado, secuencia, condiciones del §89 con estado, recomendación y decisiones 6 a 8 en el :ref:`plan de continuidad, §9 <project-management-continuity-plan-9-continuidad-tras-la-111-84-a-89>`; hallazgos H-23 a H-31 en el :ref:`registro <requirements-traceability-6-solicitudes-de-cambio-y-hallazgos>`; registros de verificación de cierre en la :ref:`política de evidencia <quality-verification-model-9-politica-de-evidencia>`; obligaciones de la 1.1.1 en esta matriz
     - —
   * - I111-96
     - 1.1.1, §96
     - Criterio
     - Calidad de la 1.1.1: sin regresiones, gates satisfactorios, códigos preservados, evidencia durable, hooks, sin pérdida de requisitos ni cambios funcionales y arquitectura preservada
     - Verificación y evidencia
     - ``SATISFIED``
     - :download:`Registro de cierre <../quality/experiments/closure-1-1-1-checks.json>` y :download:`clon limpio <../quality/experiments/closure-1-1-1-clean-clone.json>`: siete verificaciones con código 0; sin cambios en ``ehangor/``
     - —
   * - I111-97
     - 1.1.1, §97
     - Actividad
     - Commits por responsabilidad con la identidad vigente y sin ``--reset-author``
     - Publicación
     - ``SATISFIED``
     - Quince commits; autor y committer autorizados en todos (``git log``)
     - —
   * - I111-98
     - 1.1.1, §98; reiterada en §102
     - Actividad
     - Publicar solo lo comprendido en la instrucción, comprobando rama, HEAD, remoto, integración, hooks, gates y árbol
     - Publicación
     - ``SATISFIED``
     - ``origin/main`` en ``2409ffe`` (``git ls-remote``); integración ``--ff-only``; :download:`clon limpio <../quality/experiments/closure-1-1-1-clean-clone.json>`
     - —
   * - I111-99
     - 1.1.1, §99
     - Entregable
     - Métricas reales de las quince poblaciones
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta final de la 1.1.1 no se versionó (I111-91a) y ningún documento del repositorio la contiene
     - Evidencia perdida: la matriz de la 1.1.1 (``2409ffe``) la registraba entregada en la respuesta final, no versionada (declaración); ``git grep`` de los encabezados del §99 y de las preguntas del §100 en todas las revisiones (``git rev-list --all``, 2026-11-28): ningún resultado. No se reconstruye
   * - I111-100
     - 1.1.1, §100
     - Entregable
     - Responder las cuarenta y cuatro preguntas
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta final de la 1.1.1 no se versionó (I111-91a) y ningún documento del repositorio la contiene
     - Evidencia perdida: la matriz de la 1.1.1 (``2409ffe``) la registraba entregada en la respuesta final, no versionada (declaración); ``git grep`` de los encabezados del §99 y de las preguntas del §100 en todas las revisiones (``git rev-list --all``, 2026-11-28): ningún resultado. No se reconstruye
   * - I111-101
     - 1.1.1, §101
     - Criterio
     - Informar el estado de cierre con estados reales
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta final de la 1.1.1 no se versionó (I111-91a) y ningún documento del repositorio la contiene
     - Evidencia perdida: la matriz de la 1.1.1 (``2409ffe``) la registraba entregada en la respuesta final, no versionada (declaración); ``git grep`` de los encabezados del §99 y de las preguntas del §100 en todas las revisiones (``git rev-list --all``, 2026-11-28): ningún resultado. No se reconstruye
   * - I111-102
     - 1.1.1, §102
     - Restricción
     - No iniciar la 1.2.0
     - Planificación
     - ``SATISFIED``
     - Ningún commit entre ``2409ffe`` y el primero de la 1.2.0 (``cf43cf5``), que el Responsable autorizó al emitirla
     - —
   * - I120-05a
     - 1.2.0, §5
     - Restricción
     - No utilizar subagentes
     - Propósito y restricciones
     - ``SATISFIED``
     - La restricción original se conserva como antecedente. AC-01: el Responsable autorizó, después de la restricción, usar agentes en la 1.2.0 (1.2.1, §9). Aplicación dentro de la excepción: cinco frentes ``ws/*`` en *worktrees* propios del trabajo de ehangor, integrados en ``01fd9c9``, ``2dc31b7``, ``7dcd249``, ``d3faf1f`` y ``2a8922c`` (:ref:`registro de ramas, §3 <project-management-repository-branches-3-ramas-temporales-cerradas>`); ninguna otra utilización registrada. AC-02 la sustituye desde la 1.2.1
     - —
   * - I120-05b
     - 1.2.0, §5; criterio en §124
     - Restricción
     - Durante la 1.2.0: sin E3, capacidades nuevas, móviles, frameworks, motores multimedia, LibVLC, rediseño de concurrencia, persistencia o arquitectura, campaña de Windows, cambios de estados de aprobación ni UC canónicos nuevos
     - Propósito y restricciones
     - ``SATISFIED``
     - ``git diff cf43cf5 2a8922c -- ehangor scripts/acquire_ffmpeg.py``: vacío; ``pyproject.toml`` solo cambia configuración de herramientas; UC 38 / 3 / 2 (verificador)
     - —
   * - I120-05c
     - 1.2.0, §5
     - Restricción
     - Sin convertir hallazgos en TASK automáticamente
     - Propósito y restricciones
     - ``SATISFIED``
     - H-32 a H-37 registrados con disposición, sin TASK (:ref:`registro <requirements-traceability-6-solicitudes-de-cambio-y-hallazgos>`)
     - —
   * - I120-05d
     - 1.2.0, §5; criterio en §124
     - Restricción
     - Sin modificar los repositorios de referencia
     - Propósito y restricciones
     - ``SATISFIED``
     - ``git ls-remote`` (2026-11-27): kaupamex en ``8fa9ef9``, Thyrox en ``5bc5c6b`` y ``59dfd02``, predecesor en ``d40f2d1``
     - —
   * - I120-05e
     - 1.2.0, §5; criterio en §117
     - Restricción
     - ehangor no es Consumer de Thyrox: sin dependencia de ejecución, construcción, gestión o verificación, sin réplica y sin ``.ehangor/``
     - Thyrox
     - ``SATISFIED``
     - Ninguna dependencia de Thyrox en ``pyproject.toml``, ``uv.lock``, ``tools/``, ``ehangor/`` ni ``tests/`` (solo la atribución de ``tools/documentation/check_toctree.py``); sin ``.ehangor/``; :ref:`Thyrox, §11 <knowledge-base-research-thyrox-analysis-11-naturaleza-de-la-referencia-120-18-y-22>`
     - —
   * - I120-05f
     - 1.2.0, §5; criterio en §116
     - Restricción
     - Publicación sin push forzado y sin reescribir commits publicados
     - Publicación
     - ``SATISFIED``
     - ``2409ffe`` y los commits publicados de la rama de trabajo son antecesores de la integración actual (``git merge-base --is-ancestor``)
     - —
   * - I120-05g
     - 1.2.0, §5; criterio en §116
     - Restricción
     - Sin ``--no-verify``
     - Publicación
     - ``NOT_VERIFIED``
     - Omitir los hooks no deja rastro en Git. Indicio, no prueba: los 51 y los 6 de *merge* mensajes de commit de la ejecución (``2409ffe..2a7e964``) pasan hoy ``tools/repository/check_commit_message.py`` (2026-11-28; control: un mensaje inválido da código 1)
     - Evidencia histórica irrecuperable: la conducta no deja rastro y no se registró la ejecución de los hooks; no se reconstruye
   * - I120-05h
     - 1.2.0, §5
     - Restricción
     - Sin autoridades documentales duplicadas, directorios vacíos ni documentos solo para una estructura candidata
     - Arquitectura documental
     - ``SATISFIED``
     - Las normas nuevas están en ``docs/source/standards/`` con su necesidad (:ref:`catálogo <standards-index-5-catalogo-de-estandares>`); la gestión de configuración se trasladó, no se copió (``deb77d4``)
     - —
   * - I120-05i
     - 1.2.0, §5
     - Restricción
     - Sin publicar credenciales, datos operativos ni información privada
     - Propósito y restricciones
     - ``SATISFIED``
     - ``git diff --name-only cf43cf5 2a8922c``: documentos, herramientas, pruebas, hooks y configuración de herramientas
     - —
   * - I120-05j
     - 1.2.0, §5; criterio en §124
     - Restricción
     - Sin reconciliación masiva de FR, sin migración general a ``doc/`` y sin conversión masiva a RST
     - Reorganización documental
     - ``SATISFIED``
     - 0 archivos ``.rst``, sin directorio ``doc/``; el catálogo de FR sigue generado y preliminar. Sustituida desde la 1.3.0 por la autorización del traslado y la conversión (AC-06); el veredicto evalúa la 1.2.0
     - —
   * - I120-06a
     - 1.2.0, §6
     - Obligación
     - Ejecución integral con bloqueos registrados, actividades independientes continuadas y frontera de continuación persistida
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - Bloqueo del borrado remoto registrado (H-37) sin detener lo demás; fronteras en las autoridades (:ref:`mecanismos, §11 <engineering-mechanism-inventory-11-pendientes>`, inventario de Kaupamex, esta matriz)
     - —
   * - I120-06b
     - 1.2.0, §6; reiterada en §112
     - Restricción
     - Sin solicitar autorizaciones intermedias
     - Propósito y restricciones
     - ``NOT_VERIFIED``
     - Conducta de la ejecución que no deja rastro en el repositorio ni en Git
     - Evidencia histórica irrecuperable: conducta de la ejecución sin rastro en el repositorio ni en Git; no se reconstruye
   * - I120-07
     - 1.2.0, §7; criterio en §116
     - Actividad
     - Comprobar el estado real con ``2409ffe`` como referencia
     - Gestión de configuración
     - ``SATISFIED``
     - :ref:`Registro de ramas, §1 <project-management-repository-branches-1-estado-inicial-de-la-120>`
     - —
   * - I120-08
     - 1.2.0, §8
     - Actividad
     - Recalcular las poblaciones históricas y explicar las diferencias
     - Verificación y evidencia
     - ``SATISFIED``
     - Recalculadas el 2026-11-27 con las funciones del verificador (``use_case_rows``, ``functional_requirements``, ``defined_identifiers``) sobre la integración de la 1.2.0: UC 43 (38 / 3 / 2), flujos 41 / 310 / 86 (437), pasos 213, BR 55, SUP 76, FR 133, decisiones 28, riesgos 42, criterios 137, gates 7: iguales a las referencias del §8. Pruebas: 787 satisfactorias y 15 deseleccionadas frente a 691 / 15; la diferencia son pruebas de herramientas (561 del producto, sin cambios) (:ref:`verificación, §11.8 <quality-verification-model-118-poblaciones-y-metricas-de-pruebas-51-a-53>`)
     - —
   * - I120-09
     - 1.2.0, §9
     - Obligación
     - Recuperar y preservar los resultados anteriores sin reconstruirlos
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - Las autoridades existentes se ampliaron con secciones de la 1.2.0 (verificación §11, modelo de productos §9 a §23, Thyrox §11 a §15, estrategia §17 y §18); ninguna se recreó
     - —
   * - I120-10
     - 1.2.0, §10
     - Actividad
     - Verificar la organización Git antes de cualquier otra modificación
     - Gestión de configuración
     - ``SATISFIED``
     - ``cf43cf5``, primer commit de la 1.2.0, registra las ramas y ``develop`` (:doc:`registro de ramas </project-management/repository-branches>`)
     - —
   * - I120-11
     - 1.2.0, §11; criterio en §116
     - Obligación
     - Estrategia de ramas adaptada, sin Gitflow íntegro
     - Gestión de configuración
     - ``SATISFIED``
     - :ref:`Normativa de ramas, §2 a §4 <standards-git-branches-commits-and-hooks-2-tipos-de-rama>` y su procedencia (§15)
     - —
   * - I120-12
     - 1.2.0, §12; criterio en §116
     - Actividad
     - Crear y publicar ``develop`` desde el HEAD cualificado de ``main`` y registrar su procedencia
     - Gestión de configuración
     - ``SATISFIED``
     - ``develop`` desde ``main`` = ``2409ffe``, publicada con seguimiento (:ref:`registro de ramas, §2 <project-management-repository-branches-2-ramas-vigentes>`); ``git ls-remote``: ``develop`` existe
     - —
   * - I120-13
     - 1.2.0, §13; criterio en §116
     - Actividad
     - Reconciliar individualmente las ramas existentes con comprobaciones de ascendencia
     - Gestión de configuración
     - ``SATISFIED``
     - :ref:`Registro de ramas, §1 y §3 <project-management-repository-branches-3-ramas-temporales-cerradas>`: ascendencia, detrás/delante y 0 solicitudes de integración
     - —
   * - I120-14
     - 1.2.0, §14; criterio en §116
     - Actividad
     - Cerrar las referencias locales y remotas de las ramas concluidas preservando la evidencia
     - Gestión de configuración
     - ``PARTIAL``
     - Referencias locales cerradas con ``git branch -d``; el borrado remoto fue rechazado (HTTP 403, H-37) y las tres ramas siguen en ``origin`` (:ref:`registro de ramas, §3 <project-management-repository-branches-3-ramas-temporales-cerradas>`); bloqueo comprobado de nuevo en la 1.2.1 con un único intento (HTTP 403; :doc:`registro de ramas, §4 </project-management/repository-branches>`); y en la 1.3.0, con otro intento único (HTTP 403; registro de ramas, §6)
     - Bloqueo real: borrado remoto rechazado (HTTP 403, H-37); requiere una vía autorizada o la acción del Responsable (1.2.1, §105; 1.3.0, §112) (criterio I120-14.2)
   * - I120-15
     - 1.2.0, §15
     - Actividad
     - Rama de trabajo temporal derivada de ``develop`` con nombre de responsabilidad
     - Gestión de configuración
     - ``SATISFIED``
     - ``analysis/engineering-and-documentation-governance``, cuyo primer commit (``cf43cf5``) tiene por padre ``2409ffe`` = ``develop``; publicada (``git ls-remote``)
     - —
   * - I120-16
     - 1.2.0, §16; criterio en §116
     - Obligación
     - Integrar en ``develop`` los cambios cualificados sin promover a ``main``
     - Gestión de configuración
     - ``SATISFIED``
     - ``develop`` avanzado por *fast-forward* de ``2409ffe`` a ``dd9523d`` y siguientes, publicado; ``main`` sin cambios (:doc:`registro de ramas </project-management/repository-branches>`)
     - —
   * - I120-17
     - 1.2.0, §17; criterio en §116
     - Obligación
     - Normativa Git propia con lo investigado de Kaupamex, Thyrox y Sphinx, preservando la identidad vigente
     - Gestión de configuración
     - ``SATISFIED``
     - :doc:`Normativa de ramas, commits y hooks </standards/git-branches-commits-and-hooks>`, §2 a §15
     - —
   * - I120-18
     - 1.2.0, §18; criterio en §117
     - Obligación
     - Corregir la interpretación de Thyrox como Provider en las autoridades vigentes, preservando la historia
     - Thyrox
     - ``SATISFIED``
     - :ref:`Thyrox, §11 <knowledge-base-research-thyrox-analysis-11-naturaleza-de-la-referencia-120-18-y-22>`; secciones históricas conservadas
     - —
   * - I120-19
     - 1.2.0, §19
     - Obligación
     - Tratar cada referencia como fuente de conocimiento, no como dependencia
     - Investigación externa
     - ``SATISFIED``
     - :ref:`Investigación externa, §9 <knowledge-base-methodology-external-research-9-naturaleza-comun-de-las-referencias-120-19>`; :ref:`integración, §16 <knowledge-base-methodology-framework-integration-16-naturaleza-de-referencia-de-los-marcos-120-19-20-y-101>`
     - —
   * - I120-20
     - 1.2.0, §20
     - Obligación
     - Procedimiento de incorporación de conocimiento que distinga adoptar, adaptar, trasladar, reutilizar, sustituir, conservar y posponer
     - Investigación externa
     - ``SATISFIED``
     - :ref:`Investigación externa, §10 <knowledge-base-methodology-external-research-10-proceso-de-incorporacion-de-conocimiento-120-20>`
     - —
   * - I120-21
     - 1.2.0, §21; criterio en §117
     - Obligación
     - Reconciliar las clasificaciones de aplicabilidad, incluido el significado histórico de ``REUSE`` e ``INTEGRATE``
     - Aplicabilidad
     - ``SATISFIED``
     - :ref:`Matriz de aplicabilidad, §1 <knowledge-base-research-applicability-matrix-1-clasificaciones-y-dimensiones>`
     - —
   * - I120-22
     - 1.2.0, §22; criterio en §117
     - Restricción
     - Mecanismos propios que funcionan sin clones, rutas ni entornos de las referencias
     - Thyrox
     - ``SATISFIED``
     - :ref:`Investigación externa, §11 <knowledge-base-methodology-external-research-11-independencia-de-ehangor-120-22>`; ninguna ruta de las referencias en ``tools/``, ``ehangor/`` ni ``tests/``. La demostración en un clon limpio sin referencias es I120-126
     - —
   * - I120-23
     - 1.2.0, §23; criterio en §117
     - Obligación
     - Comprobar licencia y procedencia antes de trasladar una implementación
     - Thyrox
     - ``SATISFIED``
     - :ref:`Thyrox, §12 <knowledge-base-research-thyrox-analysis-12-disponibilidad-licencia-y-procedencia-120-23-y-24>`; ningún código trasladado: ``check_toctree.py`` es propio y cita lo aprendido
     - —
   * - I120-24
     - 1.2.0, §24
     - Actividad
     - Comprobar que la referencia ``5bc5c6b`` sigue disponible y basta
     - Thyrox
     - ``SATISFIED``
     - :ref:`Thyrox, §12 <knowledge-base-research-thyrox-analysis-12-disponibilidad-licencia-y-procedencia-120-23-y-24>`
     - —
   * - I120-25
     - 1.2.0, §25
     - Obligación
     - Investigar los mecanismos prioritarios sin trasladarlos por obligación
     - Thyrox
     - ``SATISFIED``
     - :ref:`Thyrox, §13 <knowledge-base-research-thyrox-analysis-13-evaluacion-de-los-mecanismos-prioritarios-120-25-y-26>`
     - —
   * - I120-26
     - 1.2.0, §26
     - Obligación
     - Criterios de selección de cada mecanismo con su necesidad demostrada en ehangor
     - Thyrox
     - ``SATISFIED``
     - :ref:`Thyrox, §13 <knowledge-base-research-thyrox-analysis-13-evaluacion-de-los-mecanismos-prioritarios-120-25-y-26>`
     - —
   * - I120-27
     - 1.2.0, §27
     - Obligación
     - Resolver dentro de ehangor la raíz documental, sin modificar Thyrox ni adaptadores permanentes
     - Thyrox
     - ``SATISFIED``
     - :ref:`Thyrox, §14 <knowledge-base-research-thyrox-analysis-14-resolucion-propia-de-la-raiz-documental-y-de-la-navegacion-120-27-y-28>`; ``DOCUMENTATION_ROOT`` en ``tools/documentation/layout.py``
     - —
   * - I120-28
     - 1.2.0, §28
     - Obligación
     - Incorporar solo mecanismos con necesidad demostrada, sin migración masiva ni plataforma de agentes
     - Thyrox
     - ``SATISFIED``
     - Un mecanismo incorporado (``check_toctree.py``, con pruebas); ninguna migración de Thyrox
     - —
   * - I120-30
     - 1.2.0, §30
     - Obligación
     - Diferenciar los ámbitos de producto, documentación, herramientas, gestión, pruebas, dependencias, evidencia y generados
     - Herramientas de ingeniería
     - ``SATISFIED``
     - :ref:`Mecanismos, §5 <engineering-mechanism-inventory-5-separacion-de-naturalezas-gestion-operativa-y-persistencia-48-a-50>`; :ref:`estándar de mecanismos <standards-engineering-mechanisms-2-naturalezas-que-se-separan>`
     - —
   * - I120-31
     - 1.2.0, §31
     - Obligación
     - Distinciones entre script, herramienta, orden, gate, verificador, generador, experimento, procedimiento, evidencia y estado
     - Herramientas de ingeniería
     - ``SATISFIED``
     - :ref:`Mecanismos, §2 <engineering-mechanism-inventory-2-distinciones-conceptuales-31>`
     - —
   * - I120-32
     - 1.2.0, §32; criterio en §118
     - Actividad
     - Inventario exhaustivo de mecanismos ejecutables de todo el repositorio
     - Herramientas de ingeniería
     - ``SATISFIED``
     - :ref:`Mecanismos, §1 y §3 <engineering-mechanism-inventory-3-inventario>`: 27 mecanismos en ``cf43cf5`` y 28 tras la 1.2.0
     - —
   * - I120-33
     - 1.2.0, §33; criterio en §118
     - Actividad
     - Responsabilidad real de los mecanismos conocidos
     - Herramientas de ingeniería
     - ``SATISFIED``
     - :ref:`Mecanismos, §3 <engineering-mechanism-inventory-3-inventario>`
     - —
   * - I120-34
     - 1.2.0, §34; criterio en §118
     - Entregable
     - Contrato de cada mecanismo con sus diecinueve campos
     - Herramientas de ingeniería
     - ``SATISFIED``
     - :ref:`Mecanismos, §4 <engineering-mechanism-inventory-4-matriz-de-contratos-34>`
     - —
   * - I120-35
     - 1.2.0, §35; criterio en §118
     - Obligación
     - Detectar responsabilidades mezcladas por cohesión y razones de cambio
     - Herramientas de ingeniería
     - ``SATISFIED``
     - :ref:`Mecanismos, §6 <engineering-mechanism-inventory-6-responsabilidades-mezcladas-35>`
     - —
   * - I120-36
     - 1.2.0, §36
     - Obligación
     - Analizar exhaustivamente ``check_requirements_model.py``
     - Herramientas de ingeniería
     - ``SATISFIED``
     - :ref:`Mecanismos, §8 <engineering-mechanism-inventory-8-responsabilidades-internas-de-checkrequirementsmodelpy-36-a-40>`
     - —
   * - I120-37
     - 1.2.0, §37
     - Obligación
     - Separar la consistencia de requisitos del cumplimiento de instrucciones
     - Herramientas de ingeniería
     - ``SATISFIED``
     - ``tools/governance/check_compliance.py`` separado de ``tools/requirements/check_requirements_model.py`` (``3347046``)
     - —
   * - I120-38
     - 1.2.0, §38
     - Entregable
     - Matriz de responsabilidades internas en la autoridad de mecanismos
     - Herramientas de ingeniería
     - ``SATISFIED``
     - :ref:`Mecanismos, §8 <engineering-mechanism-inventory-8-responsabilidades-internas-de-checkrequirementsmodelpy-36-a-40>`
     - —
   * - I120-39
     - 1.2.0, §39; criterio en §118
     - Obligación
     - Separación acotada con comportamiento, contratos y pruebas preservados y sin duplicación
     - Herramientas de ingeniería
     - ``SATISFIED``
     - 45 pruebas del verificador de cumplimiento y controles de anulación (:ref:`verificación, §11.6 <quality-verification-model-116-controles-de-anulacion-99>`); una sola implementación
     - —
   * - I120-40
     - 1.2.0, §40
     - Restricción
     - El generador de FR sigue siendo una representación preliminar
     - Derivación de FR
     - ``SATISFIED``
     - :ref:`Verificación, §11.4 <quality-verification-model-114-generadores-97>`: no aprueba ni renumera FR
     - —
   * - I120-41
     - 1.2.0, §41
     - Obligación
     - Evaluar la organización candidata de herramientas sin reorganización masiva previa a la matriz
     - Herramientas de ingeniería
     - ``SATISFIED``
     - :ref:`Mecanismos, §9 <engineering-mechanism-inventory-9-organizacion-de-herramientas-41-a-45>`
     - —
   * - I120-42
     - 1.2.0, §42
     - Obligación
     - Determinar las responsabilidades de ``tools/`` sin adoptar todos los nombres
     - Herramientas de ingeniería
     - ``SATISFIED``
     - :ref:`Mecanismos, §9 <engineering-mechanism-inventory-9-organizacion-de-herramientas-41-a-45>`: sin ``tools/dependencies/``
     - —
   * - I120-43
     - 1.2.0, §43
     - Obligación
     - Justificar la disposición de cada mecanismo
     - Herramientas de ingeniería
     - ``SATISFIED``
     - :ref:`Mecanismos, §7 <engineering-mechanism-inventory-7-matriz-de-disposicion-46>`
     - —
   * - I120-44
     - 1.2.0, §44
     - Obligación
     - Determinar si ``scripts/`` conserva una responsabilidad propia
     - Herramientas de ingeniería
     - ``SATISFIED``
     - :ref:`Mecanismos, §9 <engineering-mechanism-inventory-9-organizacion-de-herramientas-41-a-45>`: órdenes operativas de instalación y validación
     - —
   * - I120-45
     - 1.2.0, §45; criterio en §116
     - Obligación
     - Hooks en ``.githooks/`` con activación demostrada tras un clon limpio
     - Hooks
     - ``SATISFIED``
     - ``core.hooksPath = .githooks``; activación demostrada en un clon local (:ref:`mecanismos, §9 <engineering-mechanism-inventory-9-organizacion-de-herramientas-41-a-45>`)
     - —
   * - I120-46
     - 1.2.0, §46; criterio en §118
     - Entregable
     - Matriz de disposición de herramientas
     - Herramientas de ingeniería
     - ``SATISFIED``
     - :ref:`Mecanismos, §7 <engineering-mechanism-inventory-7-matriz-de-disposicion-46>`
     - —
   * - I120-47
     - 1.2.0, §47; criterio en §118
     - Obligación
     - Condiciones previas a cada traslado, sin mezclar traslado y cambio funcional
     - Herramientas de ingeniería
     - ``SATISFIED``
     - :ref:`Mecanismos, §10 <engineering-mechanism-inventory-10-traslados-ejecutados-47>`; traslados (``55ddd4a``, ``bc343c5``) separados de la actualización de rutas (``d6be5e3``)
     - —
   * - I120-48
     - 1.2.0, §48
     - Obligación
     - Separar documentación, herramientas, estado operativo, evidencia y generados
     - Herramientas de ingeniería
     - ``SATISFIED``
     - :ref:`Mecanismos, §5 <engineering-mechanism-inventory-5-separacion-de-naturalezas-gestion-operativa-y-persistencia-48-a-50>`
     - —
   * - I120-49
     - 1.2.0, §49
     - Obligación
     - Gestión operativa según necesidades reales, sin ``.ehangor/`` ni la gestión de Thyrox
     - Herramientas de ingeniería
     - ``SATISFIED``
     - :ref:`Mecanismos, §5 <engineering-mechanism-inventory-5-separacion-de-naturalezas-gestion-operativa-y-persistencia-48-a-50>`
     - —
   * - I120-50
     - 1.2.0, §50
     - Obligación
     - Política de persistencia que no confunda evidencia con datos del usuario
     - Herramientas de ingeniería
     - ``SATISFIED``
     - :ref:`Mecanismos, §5 <engineering-mechanism-inventory-5-separacion-de-naturalezas-gestion-operativa-y-persistencia-48-a-50>`; :ref:`política de evidencia <quality-verification-model-9-politica-de-evidencia>`
     - —
   * - I120-51
     - 1.2.0, §51
     - Obligación
     - Poblaciones de pruebas independientes
     - Pruebas
     - ``SATISFIED``
     - :ref:`Verificación, §11.8 <quality-verification-model-118-poblaciones-y-metricas-de-pruebas-51-a-53>`; ``tests/populations.py`` con 17 pruebas
     - —
   * - I120-52
     - 1.2.0, §52; criterio en §118
     - Obligación
     - Organizar las pruebas por responsabilidad sin tocar las funcionales
     - Pruebas
     - ``SATISFIED``
     - ``tests/tools/`` y ``tests/documentation/``; las pruebas del producto conservan su directorio (``bd0faf8``)
     - —
   * - I120-53
     - 1.2.0, §53
     - Obligación
     - Métricas reproducibles por población y plataforma
     - Pruebas
     - ``SATISFIED``
     - ``pytest --population-summary`` y ``run_checks.py --record`` (:ref:`verificación, §11.8 <quality-verification-model-118-poblaciones-y-metricas-de-pruebas-51-a-53>`)
     - —
   * - I120-54
     - 1.2.0, §54
     - Obligación
     - Pruebas pertinentes de cada mecanismo incorporado o adaptado
     - Pruebas
     - ``SATISFIED``
     - ``check_toctree.py`` y ``check_compliance.py`` con pruebas propias; las pruebas se trasladaron con sus herramientas
     - —
   * - I120-55
     - 1.2.0, §55; criterio en §119
     - Obligación
     - Normativa propia que distinga sus piezas, sin nueva investigación general
     - Normativa propia
     - ``SATISFIED``
     - :ref:`Normativa, §1 y §2 <standards-index-1-que-gobierna-y-que-no>`
     - —
   * - I120-56
     - 1.2.0, §56; criterio en §119
     - Obligación
     - Autoridad normativa diferenciada en la raíz vigente, sin segunda raíz
     - Normativa propia
     - ``SATISFIED``
     - ``docs/source/standards/``; sin ``doc/``
     - —
   * - I120-57
     - 1.2.0, §57
     - Obligación
     - Normas de los ámbitos prioritarios con su necesidad
     - Normativa propia
     - ``SATISFIED``
     - :ref:`Catálogo de estándares <standards-index-5-catalogo-de-estandares>`: siete estándares cubren los dieciocho ámbitos
     - —
   * - I120-58
     - 1.2.0, §58; criterio en §119
     - Obligación
     - Contrato de cada estándar, sin atribuir a los marcos convenciones propias
     - Normativa propia
     - ``SATISFIED``
     - :ref:`Normativa, §3 <standards-index-3-contrato-de-un-estandar>` y la sección de contrato de cada estándar
     - —
   * - I120-59
     - 1.2.0, §59; criterio en §119
     - Obligación
     - Clases de verificación de cada condición normativa, sin automatizarlo todo
     - Normativa propia
     - ``SATISFIED``
     - :doc:`Normativa, §4, §8 y §10 </standards/index>`: la 1.2.0 contó como automáticas órdenes escritas a mano (G6, G8, P1) y dos condiciones duplicadas (VE3, VE7); corregido en la 1.2.1: 103 condiciones con su clase, 23 con instrumento y 28 automatizables candidatas, sin automatizarlo todo. Veredicto sobre el estado vigente (§1)
     - —
   * - I120-66
     - 1.2.0, §66; criterio en §120
     - Actividad
     - Verificar la población de tipos de productos de trabajo
     - Productos de trabajo
     - ``SATISFIED``
     - :ref:`Modelo de productos, §9 <knowledge-base-methodology-work-product-model-9-verificacion-de-la-poblacion>`: 43 tipos
     - —
   * - I120-67
     - 1.2.0, §67
     - Obligación
     - Cualificar por familias reconciliadas con el modelo
     - Productos de trabajo
     - ``SATISFIED``
     - :ref:`Modelo de productos, §11 a §18 <knowledge-base-methodology-work-product-model-10-contratos-individuales-como-leerlos>`
     - —
   * - I120-68
     - 1.2.0, §68; criterio en §120
     - Entregable
     - Contrato individual de veinticuatro campos para cada tipo, sin campos genéricos
     - Productos de trabajo
     - ``SATISFIED``
     - :doc:`modelo de productos </knowledge-base/methodology/work-product-model>`, §21 y §24: los 48 tipos tienen contrato individual con los campos 1 a 24 (recuento del 2026-11-28 sobre ``3dcf0c4``), revisado campo a campo y sin campos genéricos; 47 cualificados con ejemplos. Los campos 5 y 8 del requisito de stakeholder (§12.3) dependen de la decisión del §27.3 y están delimitados, como permite la 1.2.1, §44. Defecto original: ``PARTIAL`` al cerrar la 1.2.0 (40 de 43 contratos, cuatro con campos desconocidos); completado en la 1.2.1. Defecto encontrado por el QA final de la 1.2.1 (QA-03): 25 campos 17 a 19 de 17 contratos decían solo «común (§3).»; corregido en ``65b1030`` (cada campo dice qué de la regla común aplica al tipo; ``grep -cE '^(17|18|19)\. \*\*[A-Za-zó]+:\*\* común \(§3\)\.?$'`` = 0)
     - —
   * - I120-69
     - 1.2.0, §69; criterio en §120
     - Obligación
     - Diferencias semánticas prioritarias sin jerarquía universal
     - Productos de trabajo
     - ``SATISFIED``
     - :ref:`Modelo de productos, §19 <knowledge-base-methodology-work-product-model-19-diferencias-semanticas>`
     - —
   * - I120-70
     - 1.2.0, §70; criterio en §120
     - Obligación
     - Reconciliar las relaciones con los contratos, sin relaciones artificiales
     - Trazabilidad
     - ``SATISFIED``
     - :ref:`Relaciones, §6 <knowledge-base-traceability-semantic-relations-6-revision-con-los-contratos-individuales>`; H-33
     - —
   * - I120-71
     - 1.2.0, §71; criterio en §120
     - Obligación
     - Comprobar los contratos con artefactos reales, sin reconciliación masiva
     - Productos de trabajo
     - ``SATISFIED``
     - :ref:`Modelo de productos, §20 <knowledge-base-methodology-work-product-model-20-cualificacion-con-ejemplos-reales>`
     - —
   * - I120-72
     - 1.2.0, §72
     - Obligación
     - Métrica de completitud por etapas, sin declarar cualificado un contrato incompleto
     - Productos de trabajo
     - ``SATISFIED``
     - :ref:`Modelo de productos, §21 <knowledge-base-methodology-work-product-model-21-metrica-de-completitud>`
     - —
   * - I120-73
     - 1.2.0, §73
     - Obligación
     - Plantillas derivadas de los contratos
     - Productos de trabajo
     - ``SATISFIED``
     - :ref:`Plantillas, §1 <standards-templates-index-1-que-es-y-que-no-es-una-plantilla>`; :ref:`modelo de productos, §23 <knowledge-base-methodology-work-product-model-23-plantillas>`
     - —
   * - I120-74
     - 1.2.0, §74; criterio en §120
     - Entregable
     - Plantillas pertinentes, sin una por elemento
     - Productos de trabajo
     - ``SATISFIED``
     - Siete plantillas tras evaluar dieciséis candidatas (:ref:`modelo de productos, §23 <knowledge-base-methodology-work-product-model-23-plantillas>`)
     - —
   * - I120-76
     - 1.2.0, §76
     - Obligación
     - Criterios de calidad de requisitos, sin que una plantilla garantice el significado
     - Productos de trabajo
     - ``SATISFIED``
     - :ref:`Modelo de productos, §22 <knowledge-base-methodology-work-product-model-22-criterios-de-calidad-de-los-requisitos>`
     - —
   * - I120-77
     - 1.2.0, §77; criterio en §121
     - Obligación
     - Corregir la interpretación de apartado como obligación
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - Esta matriz, §1 y §5.1
     - —
   * - I120-78
     - 1.2.0, §78; criterio en §121
     - Obligación
     - Unidad semántica sin equivalencia automática entre apartado y obligación
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - §1
     - —
   * - I120-79
     - 1.2.0, §79; criterio en §121
     - Actividad
     - Reconciliar la matriz con procedencia, sufijos y sin duplicar reiteraciones
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - §4 y §4.1: 280 apartados históricos reconciliados
     - —
   * - I120-80
     - 1.2.0, §80; criterio en §121
     - Obligación
     - Individualizar por las seis condiciones, no por viñetas
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - §1
     - —
   * - I120-81
     - 1.2.0, §81; criterio en §121
     - Obligación
     - Preservar los siete estados, cualificar la consolidación, sin porcentajes mixtos ni veredictos por existencia de documentos
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - §1, §2 y §5.1; correcciones de estado en el §6
     - —
   * - I120-82
     - 1.2.0, §82
     - Obligación
     - Separar el verificador de cumplimiento con pruebas de duplicados, ausencias, estados, poblaciones, consolidación y evidencia
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - ``tools/governance/check_compliance.py``, 45 pruebas y controles de anulación (:ref:`verificación, §11.6 <quality-verification-model-116-controles-de-anulacion-99>`); no descubre obligaciones semánticas
     - —
   * - I120-83
     - 1.2.0, §83
     - Restricción
     - Preservar los 133 FR preliminares sin declararlos cualificados
     - Derivación de FR
     - ``SATISFIED``
     - Catálogo generado sin cambios de identificadores; ``I100-33`` sigue ``NONCOMPLIANT``
     - —
   * - I120-84
     - 1.2.0, §84
     - Obligación
     - Ampliar y cualificar el procedimiento de derivación
     - Derivación de FR
     - ``SATISFIED``
     - :ref:`FR, §5.5 y §5.6 <requirements-functional-requirements-55-dimensiones-del-procedimiento>`
     - —
   * - I120-85
     - 1.2.0, §85
     - Obligación
     - Preservar los diez casos, contrastarlos con los contratos y ampliarlos
     - Derivación de FR
     - ``SATISFIED``
     - :ref:`FR, §5.7 <requirements-functional-requirements-57-casos-de-cualificacion-anadidos>`
     - —
   * - I120-86
     - 1.2.0, §86
     - Obligación
     - Evolución del catálogo hacia una autoridad propia con identificadores independientes de la posición
     - Derivación de FR
     - ``SATISFIED``
     - :ref:`FR, §6.1 <requirements-functional-requirements-61-criterios-para-el-identificador>` y :ref:`§7.1 <requirements-functional-requirements-71-evolucion-hacia-una-autoridad-propia>`
     - —
   * - I120-87
     - 1.2.0, §87; criterio en §122
     - Obligación
     - Aplicar las decisiones documentales confirmadas sin pedir de nuevo su aprobación
     - Reorganización documental
     - ``SATISFIED``
     - :ref:`Estrategia, §17 <engineering-documentation-strategy-17-decisiones-confirmadas-120-87>`
     - —
   * - I120-88
     - 1.2.0, §88
     - Obligación
     - Recuperar la investigación de Sphinx sin repetirla
     - Sphinx
     - ``SATISFIED``
     - :doc:`Análisis de Sphinx </knowledge-base/research/sphinx-analysis>` conservado; usado por la normativa RST
     - —
   * - I120-89
     - 1.2.0, §89
     - Obligación
     - Evaluar la estructura objetivo sin directorios vacíos ni documentación de capacidades no aprobadas
     - Reorganización documental
     - ``SATISFIED``
     - :ref:`Estrategia, §9 y §17 <engineering-documentation-strategy-17-decisiones-confirmadas-120-87>`
     - —
   * - I120-90
     - 1.2.0, §90; criterio en §122
     - Actividad
     - Recalcular las dependencias de rutas con las herramientas nuevas
     - Reorganización documental
     - ``SATISFIED``
     - :ref:`Estrategia, §14 <engineering-documentation-strategy-14-dependencias-de-rutas-111-60>`: matriz de disposición regenerada con 249 elementos, enlaces recontados (1 811 líneas y 2 171 enlaces; 1 305 y 1 543 en ``2409ffe``), rutas del verificador relativas a ``DOCUMENTATION_ROOT``
     - —
   * - I120-91
     - 1.2.0, §91
     - Obligación
     - Mecanismos preparados para la raíz objetivo, con fixtures aislados y sin dos autoridades
     - Reorganización documental
     - ``SATISFIED``
     - :ref:`Verificación, §11.7 <quality-verification-model-117-raiz-documental-configurable-91>`
     - —
   * - I120-92
     - 1.2.0, §92
     - Obligación
     - Estrategia de transición diferenciada sin migración general
     - Reorganización documental
     - ``SATISFIED``
     - :ref:`Estrategia, §18 <engineering-documentation-strategy-18-transicion-en-ocho-pasos-120-92>`
     - —
   * - I120-93
     - 1.2.0, §93; criterio en §122
     - Obligación
     - Criterios de representación RST sin conversión masiva
     - Reorganización documental
     - ``SATISFIED``
     - :doc:`Representación en reStructuredText </standards/rst-representation>`
     - —
   * - I120-94
     - 1.2.0, §94
     - Obligación
     - Cualificar el contrato de veredictos y reconciliar otros códigos
     - Verificación y evidencia
     - ``SATISFIED``
     - :ref:`Verificación, §11.3 <quality-verification-model-113-contrato-de-veredictos-94>`
     - —
   * - I120-95
     - 1.2.0, §95
     - Obligación
     - Cobertura de cada verificador sin ``PASS`` ante población ausente
     - Verificación y evidencia
     - ``SATISFIED``
     - :ref:`Verificación, §11.2 <quality-verification-model-112-cobertura-95>`
     - —
   * - I120-96
     - 1.2.0, §96
     - Obligación
     - Verificación documental propia con la construcción real de Sphinx
     - Verificación y evidencia
     - ``SATISFIED``
     - ``sphinx-build -E -W`` y ``tools/documentation/check_toctree.py``
     - —
   * - I120-97
     - 1.2.0, §97
     - Obligación
     - Generadores diferenciados de sus autoridades y comprobados
     - Verificación y evidencia
     - ``SATISFIED``
     - :ref:`Verificación, §11.4 <quality-verification-model-114-generadores-97>`
     - —
   * - I120-100
     - 1.2.0, §100
     - Obligación
     - Orquestación de los siete gates sin eliminarlos ni duplicarlos
     - Gates
     - ``SATISFIED``
     - :ref:`Verificación, §11.1 <quality-verification-model-111-gates-100>`
     - —
   * - I120-101
     - 1.2.0, §101
     - Obligación
     - Investigación vinculada a necesidades concretas
     - Metodologías
     - ``SATISFIED``
     - :ref:`Integración, §16 <knowledge-base-methodology-framework-integration-16-naturaleza-de-referencia-de-los-marcos-120-19-20-y-101>`
     - —
   * - I120-102
     - 1.2.0, §102
     - Obligación
     - Reconciliar las exclusiones de la base cognitiva
     - Fundamentos de Kaupamex
     - ``SATISFIED``
     - :ref:`Inventario de Kaupamex <knowledge-base-research-kaupamex-inventory-reconciliacion-de-exclusiones-120-102>`
     - —
   * - I120-104
     - 1.2.0, §104
     - Obligación
     - Preservar la capacidad de registrar ejecuciones tras el traslado
     - Verificación y evidencia
     - ``SATISFIED``
     - ``tools/verification/run_checks.py --record`` con sus pruebas en ``tests/tools/verification/test_run_checks.py``
     - —
   * - I120-106
     - 1.2.0, §106
     - Obligación
     - Autoridad persistente de continuidad reconciliada con la 1.2.0
     - Planificación
     - ``SATISFIED``
     - :ref:`Plan de continuidad, §10 <project-management-continuity-plan-10-continuidad-tras-la-120-106-110-a-113>`: hecho, pendiente, bloqueos, decisiones, investigación, frontera y condiciones para reanudar
     - —
   * - I120-107
     - 1.2.0, §107
     - Restricción
     - Preservar el mecanismo de ffmpeg durante la 1.2.0
     - FFmpeg
     - ``SATISFIED``
     - ``git diff cf43cf5 2a8922c -- scripts/acquire_ffmpeg.py ehangor``: vacío. Sin binarios ni Git LFS: I100-66 e I100-73
     - —
   * - I120-112
     - 1.2.0, §112
     - Actividad
     - Empezar por la recuperación del estado, la reconciliación Git y ``develop``
     - Gestión de configuración
     - ``SATISFIED``
     - El primer commit de la 1.2.0 (``cf43cf5``) registra el estado, las ramas y ``develop``
     - —
   * - I120-114
     - 1.2.0, §114
     - Entregable
     - Los treinta y cuatro entregables en sus autoridades
     - Condiciones de cierre
     - ``SATISFIED``
     - Criterios I120-114.1 a I120-114.6 (dos entregables pendientes al cerrar la 1.2.0 y completados en la 1.2.1)
     - —
   * - I120-123
     - 1.2.0, §123
     - Criterio
     - Calidad de la 1.2.0: regresiones, gates, códigos, pruebas discriminantes, anulación, evidencia, aislamiento y sin cambios funcionales
     - Condiciones de cierre
     - ``SATISFIED``
     - Siete verificaciones con código 0 (:download:`closure-1-2-0-checks.json <../quality/experiments/closure-1-2-0-checks.json>`); 561 pruebas del producto sin cambios; controles de anulación en el :doc:`modelo de verificación </quality/verification-model>`; configuración examinada ``dd9523d``; la publicada, ``2a7e964``, solo cambió documentación y sus verificaciones documentales dan 0 en la 1.2.1 (:doc:`registro de ejecuciones, §3.4 </project-management/execution-register>`; H-39)
     - —
   * - I120-125
     - 1.2.0, §125
     - Actividad
     - Commits diferenciados por responsabilidad
     - Publicación
     - ``SATISFIED``
     - Commits separados por responsabilidad y traslados separados de cambios (``git log cf43cf5..2a8922c``)
     - —
   * - I120-126
     - 1.2.0, §126
     - Actividad
     - Verificación integral antes de integrar, con clon limpio sin las referencias
     - Condiciones de cierre
     - ``SATISFIED``
     - Clon limpio de ``develop`` con los repositorios de referencia ocultos: siete verificaciones con código 0 (:download:`closure-1-2-0-clean-clone.json <../quality/experiments/closure-1-2-0-clean-clone.json>`); registro de ``dd9523d``. El commit de evidencia ``2a7e964`` se integró sin registro de verificación (H-39); sus verificaciones documentales se ejecutaron en la 1.2.1 con código 0 (:doc:`registro de ejecuciones, §3.4 </project-management/execution-register>`)
     - —
   * - I120-127
     - 1.2.0, §127
     - Actividad
     - Integrar en ``develop`` con comprobaciones, sin promover a ``main``
     - Condiciones de cierre
     - ``SATISFIED``
     - Integración por *fast-forward* (ancestro común = HEAD de ``develop``, sin commits exclusivos en ``develop``); HEAD local y remoto iguales; árbol limpio (:doc:`registro de ramas </project-management/repository-branches>`)
     - —
   * - I120-128
     - 1.2.0, §128
     - Actividad
     - Cerrar la rama de trabajo tras integrar y verificar
     - Condiciones de cierre
     - ``PARTIAL``
     - Rama de trabajo cerrada en local tras integrar (sin commits exclusivos); las cinco auxiliares, locales, cerradas (:doc:`registro de ramas </project-management/repository-branches>`); bloqueo comprobado de nuevo en la 1.2.1 con un único intento (HTTP 403; :doc:`registro de ramas, §4 </project-management/repository-branches>`); y en la 1.3.0, con otro intento único (HTTP 403; registro de ramas, §6)
     - Bloqueo real: borrado de la referencia remoto rechazado (HTTP 403, H-37); requiere una vía autorizada o la acción del Responsable (1.2.1, §105; 1.3.0, §112) (criterio I120-128.2)
   * - I120-129
     - 1.2.0, §129
     - Entregable
     - Métricas obligatorias con unidades diferenciadas
     - Condiciones de cierre
     - ``SATISFIED``
     - Informe retirado de la 1.2.0, §1: ``git show 2a7e964:docs/source/project-management/succession/report-1-2-0.md``; identidad de la ejecución en el :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.2.0; sus cifras que difieren de las autoridades están reconciliadas en el §5.2 de ese registro
     - —
   * - I120-130
     - 1.2.0, §130
     - Entregable
     - Resultados de pruebas por población
     - Condiciones de cierre
     - ``SATISFIED``
     - Informe retirado de la 1.2.0, §2: ``git show 2a7e964:docs/source/project-management/succession/report-1-2-0.md``; identidad de la ejecución en el :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.2.0
     - —
   * - I120-131
     - 1.2.0, §131
     - Entregable
     - Respuestas sobre repositorio y Git
     - Condiciones de cierre
     - ``SATISFIED``
     - Informe retirado de la 1.2.0, §3: ``git show 2a7e964:docs/source/project-management/succession/report-1-2-0.md``; identidad de la ejecución en el :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.2.0
     - —
   * - I120-132
     - 1.2.0, §132
     - Entregable
     - Respuestas sobre las referencias
     - Condiciones de cierre
     - ``SATISFIED``
     - Informe retirado de la 1.2.0, §3: ``git show 2a7e964:docs/source/project-management/succession/report-1-2-0.md``; identidad de la ejecución en el :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.2.0
     - —
   * - I120-133
     - 1.2.0, §133
     - Entregable
     - Respuestas sobre las herramientas
     - Condiciones de cierre
     - ``SATISFIED``
     - Informe retirado de la 1.2.0, §3: ``git show 2a7e964:docs/source/project-management/succession/report-1-2-0.md``; identidad de la ejecución en el :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.2.0
     - —
   * - I120-134
     - 1.2.0, §134
     - Entregable
     - Respuestas sobre normativa y análisis
     - Condiciones de cierre
     - ``SATISFIED``
     - Informe retirado de la 1.2.0, §3: ``git show 2a7e964:docs/source/project-management/succession/report-1-2-0.md``; identidad de la ejecución en el :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.2.0
     - —
   * - I120-135
     - 1.2.0, §135
     - Entregable
     - Respuestas sobre obligaciones y requisitos
     - Condiciones de cierre
     - ``SATISFIED``
     - Informe retirado de la 1.2.0, §3: ``git show 2a7e964:docs/source/project-management/succession/report-1-2-0.md``; identidad de la ejecución en el :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.2.0
     - —
   * - I120-136
     - 1.2.0, §136
     - Entregable
     - Respuestas sobre documentación y calidad
     - Condiciones de cierre
     - ``SATISFIED``
     - Informe retirado de la 1.2.0, §3: ``git show 2a7e964:docs/source/project-management/succession/report-1-2-0.md``; identidad de la ejecución en el :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.2.0
     - —
   * - I120-137
     - 1.2.0, §137
     - Criterio
     - Informar el estado objetivo con estados reales
     - Condiciones de cierre
     - ``SATISFIED``
     - Informe retirado de la 1.2.0, §4: ``git show 2a7e964:docs/source/project-management/succession/report-1-2-0.md``; identidad de la ejecución en el :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.2.0
     - —
   * - I120-138a
     - 1.2.0, §138
     - Entregable
     - Concluir determinando si hay condiciones para iniciar la 1.3.0
     - Planificación
     - ``SATISFIED``
     - :ref:`Plan de continuidad, §10 <project-management-continuity-plan-10-continuidad-tras-la-120-106-110-a-113>`: la 1.3.0 puede empezar por el lector RST y la reorganización física; no la conversión de ``requirements/``
     - —
   * - I120-138b
     - 1.2.0, §138
     - Restricción
     - No iniciar la 1.3.0
     - Planificación
     - ``SATISFIED``
     - Sin directorio ``doc/``, sin archivos ``.rst`` ni commits de reorganización documental en ``cf43cf5..2a8922c``
     - —
   * - I121-06a
     - 1.2.1, §6
     - Restricción
     - Agentes y subagentes en el trabajo autorizado de ehangor, sin ampliar el alcance, iniciar E3 ni cambiar la arquitectura técnica futura (AC-02)
     - Agentes
     - ``SATISFIED``
     - Seis agentes en *worktrees* y ramas ``ws/<responsabilidad>`` desde ``267451a`` (:doc:`registro de ramas </project-management/repository-branches>`, §4; :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.2.1); procedimiento y límites en la :doc:`coordinación de agentes </project-management/agent-coordination>`, §1. ``git diff 2a7e964 3dcf0c4 -- ehangor scripts``: vacío; ``pyproject.toml`` solo añade ``types-docutils`` (grupo ``dev``) y el marcador ``ffmpeg``.
     - —
   * - I121-06b
     - 1.2.1, §6
     - Restricción
     - Agentes solo por VM-a753, no en otras VM ni proyectos (AC-02)
     - Agentes
     - ``NOT_VERIFIED``
     - Los agentes registrados son los de la :doc:`coordinación de agentes </project-management/agent-coordination>` y RUN-1.2.1, todos en este repositorio
     - Evidencia insuficiente: un uso en otra VM o proyecto no deja rastro en este repositorio
   * - I121-08
     - 1.2.1, §8
     - Obligación
     - Usar agentes para cobertura, profundidad, independencia o separación de responsabilidades, evitando investigación duplicada, soluciones múltiples para una responsabilidad e integraciones prematuras
     - Agentes
     - ``SATISFIED``
     - Seis responsabilidades distintas (auditoría, análisis, normativa, ingeniería, obligaciones, registros) con archivos propios; ninguna responsabilidad con dos implementaciones (:doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §13); la fase 2 de obligaciones se hizo tras integrar todos los frentes (``3dcf0c4``). La edición concurrente de la matriz se evalúa en I121-30
     - —
   * - I121-09
     - 1.2.1, §9
     - Obligación
     - Reconciliar I120-05a: restricción original conservada como antecedente, autorización posterior con su procedencia, autoridad, alcance y vigencia, y veredicto que no sea ``NONCOMPLIANT`` por usar agentes
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - I120-05a ``SATISFIED`` con AC-01 (excepción) y AC-02 (sustitución) en el §4.2; análisis en el §5.3; el verificador rechaza un ``NONCOMPLIANT`` cubierto por una excepción (control de anulación R9, §5.4)
     - —
   * - I121-10
     - 1.2.1, §10
     - Obligación
     - Modelo de cumplimiento que distinga obligación y restricción originales, excepción, modificación, sustitución, vigencia, aplicabilidad y veredicto, sin un estado común para vigencia y cumplimiento
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - Dimensiones del §1; tabla de cambios autorizados (§4.2); vigencia derivada en las métricas (§3.1); reglas de veredicto frente a vigencia en ``tools/governance/compliance_changes.py``, con pruebas y controles (§5.4)
     - —
   * - I121-11
     - 1.2.1, §11
     - Restricción
     - Durante la 1.2.1: sin E3, capacidades nuevas, móviles, frameworks gráficos, motores multimedia, LibVLC, rediseño de concurrencia o persistencia, arquitectura futura, campaña de Windows, cambios comerciales, aprobaciones sin autoridad, UC canónicos nuevos, renumeraciones ni reconciliación masiva de FR
     - Propósito y restricciones
     - ``SATISFIED``
     - Sobre ``3dcf0c4``: ``git diff 2a7e964`` 3dcf0c4 ``-- ehangor scripts`` vacío; verificador de requisitos: 43 UC (38 aceptados, 3 candidatos, 2 retirados), 437 flujos, 133 FR, 55 BR, 76 SUP, 28 D, 42 R, igual que en la 1.2.0; ninguna ejecución de Windows registrada después del 2026-11-25. Se recomprueba en la configuración publicada; recomprobado sobre la configuración publicada ``b257475``: ``git diff 2a7e964 b257475 -- ehangor scripts`` vacío
     - —
   * - I121-12
     - 1.2.1, §12
     - Restricción
     - Sin informes ni matrices por instrucción (``report-1-2-1``, ``compliance-1-2-1`` o equivalentes), matrices duplicadas, directorios vacíos, documentación ficticia, reorganización a ``doc/``, conversión masiva a RST ni segunda raíz canónica
     - Arquitectura documental
     - ``SATISFIED``
     - Sobre ``3dcf0c4``: ``check_report_identity`` en el gate ``docs`` (código 0); ``git ls-files 'docs/source/**/*.rst' 'doc/**'``: 0; los dos documentos nuevos (``git diff --name-status 2a7e964 3dcf0c4 | grep ^A``) son la coordinación de agentes y el registro de ejecuciones, persistentes y no por instrucción (I121-36); sin directorios vacíos ni marcadores versionados (``git ls-files`` sin ``.gitkeep``; QA final). Se recomprueba en la configuración publicada; recomprobado sobre ``b257475``: 0 rutas ``report-1-2-1``/``compliance-1-2-1`` (``git ls-tree``)
     - —
   * - I121-13
     - 1.2.1, §13
     - Restricción
     - Sin convertir ehangor en Consumer de Thyrox ni instalarlo, sin réplica, sin ``.ehangor/``, sin acumular mecanismos sin responsabilidad, sin eliminar mecanismos funcionales, sin frameworks innecesarios y sin cambiar el producto por razones documentales
     - Thyrox
     - ``SATISFIED``
     - ``uv.lock`` solo añade ``types-docutils``; sin ``.ehangor/``; ``git diff 2a7e964`` 3dcf0c4 ``-- ehangor`` vacío; disposiciones de cada mecanismo en el :doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §13 y §14 (ningún mecanismo con dos implementaciones; ``scripts/`` conserva S1 y S2)
     - —
   * - I121-14a
     - 1.2.1, §14
     - Restricción
     - Sin push forzado, sin reescribir historia publicada, sin eliminar trabajo exclusivo, sin promover ``develop`` a ``main`` y sin etiquetas comerciales
     - Publicación
     - ``SATISFIED``
     - Sobre ``3dcf0c4``: ``origin/main`` = ``main`` = ``2409ffe`` y ``origin/develop`` = ``2a7e964``, antecesor de ``3dcf0c4`` (``git merge-base --is-ancestor``); 0 etiquetas; las ramas de agentes, integradas antes de cerrarse (ascendencia de cada SHA final en el :doc:`registro de ramas </project-management/repository-branches>`, §5); recomprobado sobre ``b257475``: avance rápido desde ``2a7e964``, ``main`` = ``2409ffe``, 0 etiquetas
     - —
   * - I121-14b
     - 1.2.1, §14
     - Restricción
     - Sin ``--no-verify`` y sin eludir las restricciones de permisos del entorno
     - Publicación
     - ``NOT_VERIFIED``
     - Indicio, no prueba: los 51 mensajes de commit de ``2a7e964`` a ``3dcf0c4`` (46 y 5 de *merge*; ``git rev-list --count``) pasan ``tools/repository/check_commit_message.py``. El borrado remoto rechazado (HTTP 403) se intentó una vez y no se buscó otra vía (registro de ramas, §4). En el experimento aislado de PlantUML, Maven Central respondió HTTP 403 y el JAR se obtuvo de un paquete npm (registro permitido): vía alternativa registrada como límite del experimento en el :doc:`estándar RST </standards/rst-representation>`, §10 (QA-17); no se publicó nada ni se cambió el repositorio
     - Evidencia insuficiente: omitir los hooks no deja rastro en Git
   * - I121-15a
     - 1.2.1, §15
     - Obligación
     - Identificar y documentar las decisiones reservadas al Responsable sin usarlas para detener actividades independientes
     - Gobernanza
     - ``SATISFIED``
     - DN-01 a DN-09 con actividades bloqueadas y que continúan (:doc:`normativa </standards/index>`, §11); decisiones del modelo en su §27; FR, §6.2 (identificador canónico)
     - —
   * - I121-15b
     - 1.2.1, §15
     - Restricción
     - Sin solicitar aprobaciones intermedias ordinarias
     - Propósito y restricciones
     - ``NOT_VERIFIED``
     - Conducta de la ejecución sin rastro en el repositorio
     - Evidencia insuficiente: conducta sin rastro en el repositorio ni en Git
   * - I121-16
     - 1.2.1, §16
     - Actividad
     - Comprobar las referencias históricas ``main``, ``develop`` y ``dd9523d`` sin asumir que son los HEAD vigentes
     - Gestión de configuración
     - ``SATISFIED``
     - :doc:`registro de ramas </project-management/repository-branches>`, §4: ``main`` = ``origin/main`` = ``2409ffe``, ``develop`` = ``origin/develop`` = ``2a7e964``; :doc:`registro de ejecuciones </project-management/execution-register>`, §3.4: ``dd9523d`` examinado frente a ``2a7e964`` publicado
     - —
   * - I121-17
     - 1.2.1, §17
     - Actividad
     - Verificar el estado real del repositorio (remoto, ramas, HEAD, árbol, índice, *stash*, *worktrees*, hooks, solicitudes de integración) y clasificar los cambios posteriores
     - Gestión de configuración
     - ``SATISFIED``
     - :doc:`registro de ramas </project-management/repository-branches>`, §4 (2026-11-27, ``git fetch --prune``, ``git ls-remote``, API REST: 0 solicitudes; árbol limpio, sin *stash*, un *worktree*, ``core.hooksPath = .githooks``); cambios posteriores a la línea base clasificados en el :doc:`registro de ejecuciones </project-management/execution-register>`, §3.4
     - —
   * - I121-18
     - 1.2.1, §18
     - Actividad
     - Recalcular las poblaciones históricas sin forzar las referencias
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - §5.2 de esta matriz, recalculada sobre ``3dcf0c4`` con las fuentes de cada población
     - —
   * - I121-19
     - 1.2.1, §19
     - Obligación
     - Verificar la permanencia de los mecanismos del §19 sin volver a implementarlos
     - Herramientas de ingeniería
     - ``SATISFIED``
     - Separación requisitos y cumplimiento (gate ``requirements``, dos órdenes), ``check_toctree`` (237 de 237 alcanzables), raíz documental configurable, poblaciones de pruebas, registro de ``run_checks.py --record``, hooks activos, matriz de obligaciones, :doc:`matriz de aplicabilidad </knowledge-base/research/applicability-matrix>`, modelo de productos, normativa, plantillas y evidencia de ``quality/experiments/`` presentes en ``3dcf0c4``; :doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §13 (ninguno reimplementado)
     - —
   * - I121-20
     - 1.2.1, §20
     - Actividad
     - Auditoría inicial de lo publicado en la 1.2.0 que contraste obligaciones, criterios, productos, contratos, evidencia, estados, decisiones, restricciones y cambios autorizados, e identifique lo realmente pendiente
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - Hallazgos H-38 a H-40 (:doc:`registro de hallazgos </requirements/traceability>`); :doc:`registro de ejecuciones </project-management/execution-register>`, §3.4 y §5.2; revisión de veredictos de esta matriz (§5.3, §6). El detalle por frente y por conflicto se evalúa en I121-22, I121-23 e I121-25
     - —
   * - I121-21
     - 1.2.1, §21
     - Actividad
     - Recuperar con Git el alcance de los cinco frentes de la 1.2.0 sin depender de sus *worktrees*
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.2.0: commits, SHA final (segundo padre del *merge*) y *merge* de cada frente, más la segunda entrega de obligaciones
     - —
   * - I121-22
     - 1.2.1, §22
     - Actividad
     - Auditar cada frente: responsabilidad, obligaciones, cambios, mecanismos, documentos, pruebas, evidencia, limitaciones, pendientes, conflictos, resultado integrado y diferencias
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - :doc:`registro de ejecuciones </project-management/execution-register>`, §7.1: responsabilidad, cambios, conflictos, diferencias con ``2a7e964``, clasificación y corrección por frente; commits y SHA en RUN-1.2.0
     - —
   * - I121-23
     - 1.2.1, §23
     - Actividad
     - Investigar los conflictos reales de las integraciones de la 1.2.0 con padres, diffs e historial, no solo con marcadores
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - :doc:`registro de ejecuciones </project-management/execution-register>`, §7.2: cada resolución por archivo con padres y ``git show --remerge-diff``, incluido el cambio de comportamiento hecho dentro de ``2a8922c``; G19 en la :doc:`normativa </standards/index>`
     - —
   * - I121-24
     - 1.2.1, §24
     - Obligación
     - Verificar que las resoluciones no perdieron criterios, relaciones, fuentes ni obligaciones, y corregir las pérdidas demostradas
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - Pérdidas de H-40 corregidas en ``3dcf0c4``: ``check_toctree.py`` en el :doc:`inventario de mecanismos </engineering/mechanism-inventory>`; recuentos del modelo (48 tipos, §21); cifras del :doc:`modelo de verificación </quality/verification-model>` (§11); filas con SHA del registro de ramas y fila de disposición (``dfbf685``)
     - —
   * - I121-25
     - 1.2.1, §25
     - Entregable
     - Clasificación individual de los resultados auditados (preservado, correcto, parcial, perdido, inconsistente, pendiente, no verificable, bloqueado) integrada en las autoridades existentes
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - :doc:`registro de ejecuciones </project-management/execution-register>`, §7.1 (clasificación individual por frente) y §7.2 (por resolución), integradas en la autoridad de ejecuciones, sin informe por agente
     - —
   * - I121-26
     - 1.2.1, §26
     - Obligación
     - Planificar por dependencias, sin ejecutar a la vez actividades que modifican las mismas autoridades o dependen unas de otras
     - Agentes
     - ``SATISFIED``
     - Secuencia en la :doc:`coordinación de agentes </project-management/agent-coordination>`, §3; fase 1 de cada frente desde ``267451a`` con archivos propios y fase 2 de obligaciones tras integrar los demás (``3dcf0c4``). La edición concurrente de la matriz se evalúa en I121-30
     - —
   * - I121-28
     - 1.2.1, §28
     - Obligación
     - Respetar las dependencias del §28: plantillas tras contratos, controles tras condiciones, generadores tras su autoridad, RST tras la representación, matriz final tras los resultados integrados y auditoría final sobre una configuración identificable
     - Agentes
     - ``SATISFIED``
     - Criterios I121-28.1 e I121-28.2
     - —
   * - I121-29
     - 1.2.1, §29
     - Obligación
     - Asignación escrita a cada agente con objetivo, obligaciones, alcance, exclusiones, referencia, archivos, autoridades, dependencias, resultados, criterios, pruebas, evidencia y condición de entrega
     - Agentes
     - ``SATISFIED``
     - Criterios I121-29.1 e I121-29.2
     - —
   * - I121-30
     - 1.2.1, §30
     - Obligación
     - Un responsable de integración por autoridad transversal y propuestas en lugar de ediciones simultáneas del mismo archivo
     - Agentes
     - ``NONCOMPLIANT``
     - Criterios I121-30.1 e I121-30.2
     - Acción correctiva: regla añadida a la :doc:`coordinación de agentes </project-management/agent-coordination>`, §5 (ningún contrato autoriza editar líneas de una autoridad transversal ajena; se entregan propuestas); el conflicto de ``85ab99e`` se resolvió sin pérdida (20 enlaces reapuntados, ninguna fila perdida). Hecho consumado en esta ejecución. Resolución: «Resuelto» en el §5.3 (regla verificada en la 1.3.0); el antecedente se conserva
   * - I121-31a
     - 1.2.1, §31
     - Restricción
     - Aislamiento comprobable de cada agente: rama y SHA iniciales, entorno propio; ningún agente integra en ramas permanentes, publica ni modifica las referencias
     - Agentes
     - ``SATISFIED``
     - Ramas ``ws/*`` desde ``267451a`` en ``/tmp/wt121-<agente>`` (:doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.2.1; :doc:`registro de ramas </project-management/repository-branches>`, §5); ``develop`` y ``main`` sin cambios durante el trabajo de los agentes (``git ls-remote``: ``develop`` = ``2a7e964``, ``main`` = ``2409ffe``, 2026-11-28); referencias sin cambios locales (kaupamex ``8fa9ef9``, Thyrox ``5bc5c6b``, Sphinx ``035a07c``; ``git status --porcelain`` vacío y *reflog* solo con el clon, QA final)
     - —
   * - I121-31b
     - 1.2.1, §31
     - Restricción
     - Ningún agente modifica *worktrees* ajenos ni borra trabajo ajeno
     - Agentes
     - ``NOT_VERIFIED``
     - Indicio, no prueba: cada rama ``ws/*`` solo contiene commits sobre sus archivos autorizados salvo la edición asignada de la matriz por ``ws/records`` (I121-30)
     - Evidencia insuficiente: escribir en un *worktree* ajeno sin hacer commit no deja rastro en Git
   * - I121-33
     - 1.2.1, §33
     - Obligación
     - Cierre de cada agente con resultado, evidencia, pruebas, limitaciones, pendientes, archivos, referencia Git y estado de sus obligaciones; lo pendiente y corregible se reasigna
     - Agentes
     - ``SATISFIED``
     - Comprobable: la referencia Git e integración de cada agente (:doc:`registro de ramas </project-management/repository-branches>`, §5), su asignación (:doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.2.1) y la reasignación de lo pendiente y corregible (fase 2 de obligaciones; ciclo de corrección ``ws/analysis-qa`` y ``ws/standards-qa``; correcciones de coordinación, §8). Declarado: el contenido de cada entrega (resultado, pruebas, limitaciones, pendientes y estado de sus obligaciones), que no se versiona como informe por agente; lo que de ella es conocimiento vigente está en las autoridades que cada agente modificó
     - —
   * - I121-34
     - 1.2.1, §34
     - Restricción
     - Sin informes documentales por versión de instrucción ni su variante RST
     - Arquitectura documental
     - ``SATISFIED``
     - ``report-1-1-0.md`` y ``report-1-2-0.md`` retirados con ``git rm`` (``378fb75``, H-38); ``check_report_identity`` en el gate ``docs`` (``e6243d9``), código 0 sobre ``3dcf0c4``
     - —
   * - I121-35
     - 1.2.1, §35
     - Obligación
     - Diferenciar autoridad vigente, registro de ejecuciones, evidencia histórica, registro de cambios, línea base e informe de respuesta
     - Gestión de configuración
     - ``SATISFIED``
     - :doc:`registro de ejecuciones </project-management/execution-register>`, §1 (qué toma de cada autoridad), §3.1 y §6; ciclos de vida de la normativa de gestión de configuración
     - —
   * - I121-36
     - 1.2.1, §36
     - Entregable
     - Autoridad persistente de ejecuciones con identidad, instrucción, fecha, alcance, configuraciones inicial, examinada y publicada, resultado, obligaciones, decisiones, limitaciones, evidencia y frontera, sin duplicar otras autoridades
     - Gestión de configuración
     - ``SATISFIED``
     - :doc:`registro de ejecuciones </project-management/execution-register>`: campos del §2 (los trece del §36), entradas RUN-1.0.0 a RUN-1.2.0 completas y remisiones a la matriz, el plan y el registro de ramas; necesidad justificada en su §1. La entrada RUN-1.2.1 se completa al cerrar (I121-125)
     - —
   * - I121-37
     - 1.2.1, §37
     - Obligación
     - Evidencia estructurada con identificador de ejecución cuando hace falta, sin volver a los informes narrativos por versión
     - Verificación y evidencia
     - ``SATISFIED``
     - Registros ``quality/experiments/closure-*.json``; criterio del :doc:`registro de ejecuciones </project-management/execution-register>`, §6, aplicado por ``check_report_identity``
     - —
   * - I121-38
     - 1.2.1, §38
     - Actividad
     - Reconciliar ``report-1-2-0.md`` en los doce pasos del §38 y retirarlo sin perder información, conservando su historia
     - Gestión de configuración
     - ``SATISFIED``
     - :doc:`registro de ejecuciones </project-management/execution-register>`, §5 (lectura por Git), §5.1 (dónde queda cada parte) y §5.2 (diferencias con la matriz y la evidencia); retirada en ``378fb75``; referencias actualizadas en ``9f189e0``
     - —
   * - I121-39
     - 1.2.1, §39
     - Actividad
     - Separar el cierre de la sucesión de las ejecuciones posteriores y no usar ``succession/`` como contenedor general
     - Gestión de configuración
     - ``SATISFIED``
     - ``succession/`` conserva el informe final de la 1.0.0 y los registros de la transición; los informes de la 1.1.0 y la 1.2.0 se retiraron (:doc:`registro de ejecuciones </project-management/execution-register>`, §1 y §5)
     - —
   * - I121-40
     - 1.2.1, §40
     - Actividad
     - Comprobar la consistencia de las cifras publicadas con su fuente, fecha, configuración, población, autoridad, valor correcto, diferencia y corrección, sin mantenerlas a mano en varios documentos
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - :doc:`registro de ejecuciones </project-management/execution-register>`, §5.2; las cifras por estado de esta matriz se generan (§3.1); el :doc:`plan de continuidad </project-management/continuity-plan>`, §10, remite ahora a la matriz de disposición con 249 (cierre de la 1.2.0) y 252 (``2a7e964``) fechadas
     - —
   * - I121-41
     - 1.2.1, §41
     - Obligación
     - Criterios verificables y control acotado contra informes operativos sucesivos, sin prohibir números, fechas o versiones en general
     - Arquitectura documental
     - ``SATISFIED``
     - :doc:`registro de ejecuciones </project-management/execution-register>`, §6 (criterio y límite); ``tools/documentation/check_report_identity.py`` con pruebas, integrado en el gate ``docs`` (control de anulación en el :doc:`modelo de verificación </quality/verification-model>`, §12.4)
     - —
   * - I121-42
     - 1.2.1, §42
     - Actividad
     - Comprobar las poblaciones históricas de tipos, contratos y ejemplos sin suponer que los 40 contratos bastan
     - Productos de trabajo
     - ``SATISFIED``
     - :doc:`modelo de productos </knowledge-base/methodology/work-product-model>`, §21 («Comprobación de las cifras de la 1.2.0»): la fila Total de la 1.2.0 contradecía sus filas (36 frente a 35)
     - —
   * - I121-43
     - 1.2.1, §43
     - Entregable
     - Contratos de requisito de stakeholder, registros de gestión y obligación operativa, con la descomposición de las categorías genéricas
     - Productos de trabajo
     - ``SATISFIED``
     - :doc:`modelo de productos </knowledge-base/methodology/work-product-model>`: §12.3, §17.6.1 a §17.6.6 (seis registros de gestión con autoridades y ciclos propios) y §17.7; los campos 5 y 8 del §12.3 delimitados por la decisión del §27.3, resuelta por la 1.4.0, §106, con el catálogo StReq-01 a StReq-06 y StReq-08 (``e03fb43``)
     - —
   * - I121-44
     - 1.2.1, §44
     - Obligación
     - Identificar y completar los campos desconocidos sin ``TBD`` ni equivalentes, delimitando solo los que dependen de una decisión
     - Productos de trabajo
     - ``SATISFIED``
     - :doc:`modelo de productos </knowledge-base/methodology/work-product-model>`, §24: campos «desconocido» de §11.1, §12.1, §12.4, §14.9 y otros completados; búsqueda de «desconocido», «no declarado», «implícito» y «no prevista» en todos los contratos
     - —
   * - I121-45
     - 1.2.1, §45
     - Entregable
     - Contrato individual de veinticuatro campos para cada tipo, sin definiciones comunes como sustituto
     - Productos de trabajo
     - ``SATISFIED``
     - Recuento del 2026-11-28 sobre ``3dcf0c4``: los 48 contratos de los §11 a §18 del modelo tienen los campos 1 a 24 numerados; revisión campo a campo en el §24. Defecto encontrado por el QA final de la 1.2.1 (QA-03): 25 campos 17 a 19 de 17 contratos decían solo «común (§3).»; corregido en ``65b1030`` (cada campo dice qué de la regla común aplica al tipo; ``grep -cE '^(17|18|19)\. \*\*[A-Za-zó]+:\*\* común \(§3\)\.?$'`` = 0)
     - —
   * - I121-46
     - 1.2.1, §46
     - Actividad
     - Clasificar los contratos existentes (completos, incompletos, incorrectos, contradictorios, restrictivos, sin evidencia, dependientes de decisiones) y corregir los defectos demostrados
     - Productos de trabajo
     - ``SATISFIED``
     - :doc:`modelo de productos </knowledge-base/methodology/work-product-model>`, §24: de los 40 de la 1.2.0, 24 completos, 10 incompletos, 1 incorrecto y restrictivo, 1 sin evidencia, 2 con cifras desactualizadas y 2 dependientes de decisión; corregidos en su campo
     - —
   * - I121-47
     - 1.2.1, §47
     - Obligación
     - Ejemplos y contraejemplos, preferentemente reales; los sintéticos identificados, aislados y sin valor de requisito
     - Productos de trabajo
     - ``SATISFIED``
     - :doc:`modelo de productos </knowledge-base/methodology/work-product-model>`, §21 y §26: 48 contraejemplos reales; 47 tipos con ejemplo real; el ejemplo del §12.3 es sintético, marcado y aislado
     - —
   * - I121-48
     - 1.2.1, §48
     - Obligación
     - Vocabularios de estado diferenciados por dimensión, con los que necesitan control ejecutable y los que requieren revisión
     - Productos de trabajo
     - ``SATISFIED``
     - :doc:`modelo de productos </knowledge-base/methodology/work-product-model>`, §25 (columna «Control»: ejecutable existente, ejecutable propuesto o revisión)
     - —
   * - I121-49
     - 1.2.1, §49
     - Criterio
     - No declarar completo un contrato solo por tener encabezado, tabla, definición, plantilla, ejemplo o pasar un verificador
     - Productos de trabajo
     - ``SATISFIED``
     - :doc:`modelo de productos </knowledge-base/methodology/work-product-model>`, §21: etapas separadas y regla «contrato completo no es tipo cualificado ni aprobado»; ningún tipo aprobado
     - —
   * - I121-50
     - 1.2.1, §50
     - Actividad
     - Revisar individualmente los siete estándares en sus ubicaciones reales, sin copias
     - Normativa propia
     - ``SATISFIED``
     - :doc:`normativa </standards/index>`, §9: los siete en estado «revisado» con nota de revisión y fundamentos en su cabecera (commits ``b062f8a`` a ``d75d7ea``)
     - —
   * - I121-51
     - 1.2.1, §51
     - Obligación
     - Estados de normativa diferenciados, sin aprobar en nombre del Responsable y sin usar la falta de aprobación para omitir la cualificación
     - Normativa propia
     - ``SATISFIED``
     - :doc:`normativa </standards/index>`, §7: diez estados con criterio de paso y quién los declara; ningún estándar aprobado
     - —
   * - I121-52
     - 1.2.1, §52
     - Actividad
     - Comprobar el contrato de cada estándar e identificar contradicciones entre estándares
     - Normativa propia
     - ``SATISFIED``
     - :doc:`normativa </standards/index>`, §9: defectos corregidos por estándar y siete contradicciones con su resolución
     - —
   * - I121-53
     - 1.2.1, §53
     - Actividad
     - Recalcular la población de condiciones normativas con sus atributos, sin contar viñetas
     - Normativa propia
     - ``SATISFIED``
     - :doc:`normativa </standards/index>`, §8: regla de población y diferencias con las 91 de la 1.2.0 (103 condiciones)
     - —
   * - I121-54
     - 1.2.1, §54
     - Actividad
     - Examinar las condiciones automatizables: problema, mecanismo propio, suficiencia, adaptación, control nuevo, revisión complementaria y alcance
     - Normativa propia
     - ``SATISFIED``
     - :doc:`normativa </standards/index>`, §10: las 23 con instrumento y las 28 candidatas; adaptaciones C1, C3 y C4 y control de CM13 implementados (``e6243d9``, ``c34f1f5``); C2 (archivos en conflicto en los *merges*) queda propuesto
     - —
   * - I121-55
     - 1.2.1, §55
     - Entregable
     - Decisiones normativas individuales con identidad, pregunta, contexto, alternativas, recomendación, justificación, impacto, dependencias, evidencia y actividades bloqueadas y que continúan
     - Normativa propia
     - ``SATISFIED``
     - :doc:`normativa </standards/index>`, §11: DN-01 a DN-09 con todos los elementos
     - —
   * - I121-56
     - 1.2.1, §56
     - Obligación
     - Fundamentos metodológicos necesarios para cualificar los estándares, sin otra investigación general
     - Normativa propia
     - ``SATISFIED``
     - Fundamentos con localizador o convención propia declarada en el contrato de cada estándar (:doc:`normativa </standards/index>`, §9, «Fundamentos sin localizador» corregido)
     - —
   * - I121-57
     - 1.2.1, §57
     - Actividad
     - Recuperar las plantillas con población, responsabilidad, contrato, estado, evidencia, criterios y limitaciones
     - Productos de trabajo
     - ``SATISFIED``
     - :doc:`plantillas </standards/templates/index>`, §2 (siete plantillas con contrato y verificación); :doc:`modelo de productos </knowledge-base/methodology/work-product-model>`, §23.3
     - —
   * - I121-58
     - 1.2.1, §58
     - Actividad
     - Identificar la plantilla pendiente, por qué no pudo verificarse y completar sus actividades independientes de la aprobación
     - Productos de trabajo
     - ``SATISFIED``
     - Plantilla de FR: sin productos reales hasta la atomización y el formato del identificador (§97); estructura verificada con ejemplos sintéticos y FR existentes como contraejemplos (:doc:`plantillas </standards/templates/index>`, §2)
     - —
   * - I121-59
     - 1.2.1, §59
     - Obligación
     - Cada plantilla corresponde a un contrato, sin campos sin significado, obligatorios injustificados, estados incompatibles, relaciones incorrectas ni identidades posicionales
     - Productos de trabajo
     - ``SATISFIED``
     - :doc:`plantillas </standards/templates/index>`, §2 y §5 de cada plantilla (siete clases de caso); vocabulario de hallazgos corregido («Bloqueo»); plantilla de FR con sus defectos registrados
     - —
   * - I121-60
     - 1.2.1, §60
     - Obligación
     - Decidir qué productos necesitan plantilla propia, sin una por categoría
     - Productos de trabajo
     - ``SATISFIED``
     - :doc:`modelo de productos </knowledge-base/methodology/work-product-model>`, §23.2: ninguna plantilla adicional, con el motivo por tipo
     - —
   * - I121-61
     - 1.2.1, §61
     - Actividad
     - Verificar las plantillas con conformes, contraejemplos, campos ausentes, estados incorrectos, relaciones inválidas, identificadores incorrectos y condiciones incompletas
     - Productos de trabajo
     - ``SATISFIED``
     - §5 de cada plantilla (:doc:`plantillas </standards/templates/index>`); commit ``81a7dc8``
     - —
   * - I121-63
     - 1.2.1, §63
     - Actividad
     - Recuperar entradas, rutas, formatos, marcas, identificadores, tablas, estados, relaciones, salidas, generadores, efectos y pruebas de los mecanismos derivados de ``check_requirements_model.py``
     - Lectura RST
     - ``SATISFIED``
     - :doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §8 y §12.2
     - —
   * - I121-64
     - 1.2.1, §64
     - Obligación
     - Separar resolución de raíz, lectura, interpretación de formato, extracción, representación, validación, generación de vistas y construcción, sin un lector único ni una arquitectura general
     - Lectura RST
     - ``SATISFIED``
     - :doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §12.1 (``layout.py``, ``source_documents.py``, ``markdown_reader.py``, ``rst_reader.py``, ``document_structure.py``, ``requirements_sources.py``, ``generated_sections.py``)
     - —
   * - I121-65
     - 1.2.1, §65
     - Actividad
     - Identificar las estructuras Markdown de cada artefacto y cuáles necesitan soporte RST
     - Lectura RST
     - ``SATISFIED``
     - :doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §12.2 (incluida la matriz de cumplimiento, V3)
     - —
   * - I121-66
     - 1.2.1, §66
     - Obligación
     - Estrategia de interpretación RST que preserve la semántica de las extensiones de Sphinx o declare los límites del lector
     - Lectura RST
     - ``SATISFIED``
     - Lector con docutils y sustitutos de las extensiones; límites en el :doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §12.4
     - —
   * - I121-67
     - 1.2.1, §67
     - Obligación
     - Representación estructurada suficiente para los verificadores, sin otro modelo de dominio ni plataforma documental
     - Lectura RST
     - ``SATISFIED``
     - ``tools/documentation/document_structure.py``, común a los dos lectores y a todos los consumidores
     - —
   * - I121-68
     - 1.2.1, §68
     - Entregable
     - Fixtures aislados en Markdown y RST con los tipos y estructuras que los verificadores necesitan, sin convertir documentos canónicos ni crear otra raíz activa
     - Lectura RST
     - ``SATISFIED``
     - ``tests/tools/requirements/fixtures/`` (``markdown/``, ``rst/``); matrices de cumplimiento mínimas en los dos formatos en ``tests/tools/governance/test_check_compliance.py`` (``2a19894``); 0 documentos ``.rst`` en ``docs/source``
     - —
   * - I121-69
     - 1.2.1, §69
     - Obligación
     - Equivalencia estructural Markdown–RST de identificadores, estados, textos, relaciones, flujos, criterios, referencias, restricciones, obligaciones y procedencia
     - Lectura RST
     - ``SATISFIED``
     - :doc:`modelo de verificación </quality/verification-model>`, §12.2 (requisitos: 0 diferencias); obligaciones: ``test_both_formats_give_the_same_rows`` y ``test_an_rst_matrix_detects_the_same_defects`` (``2a19894``)
     - —
   * - I121-70
     - 1.2.1, §70
     - Obligación
     - Casos negativos del §70; ningún resultado aparentemente válido ante una población no comprendida
     - Lectura RST
     - ``SATISFIED``
     - :doc:`modelo de verificación </quality/verification-model>`, §12.3 (36 + 9 + 4 + 7 pruebas); la matriz rehúsa en dos formatos, formato no reconocido, documento no interpretable y tabla no uniforme (``2a19894``)
     - —
   * - I121-71
     - 1.2.1, §71
     - Obligación
     - Preservar ``PASS``, ``FAIL`` y ``REFUSED``, sin dar por leído un documento RST ni por legítimo un resultado vacío con población esperada
     - Lectura RST
     - ``SATISFIED``
     - :doc:`modelo de verificación </quality/verification-model>`, §12.1; el verificador de cumplimiento rehúsa (2) una población vacía o un documento no interpretable
     - —
   * - I121-72
     - 1.2.1, §72
     - Obligación
     - Cualificar los generadores que deban producir RST, con identidad, contenido, relaciones, procedencia, estados y determinismo, sin convertir vistas en autoridades
     - Lectura RST
     - ``SATISFIED``
     - :doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §12.3 (vistas de V2, D1 e I1); la vista por ámbitos y las métricas de esta matriz se escriben en el formato del documento (``2a19894``)
     - —
   * - I121-73
     - 1.2.1, §73
     - Obligación
     - Pruebas de equivalencia con extracción estructurada y criterios explícitos, no solo construcción HTML
     - Lectura RST
     - ``SATISFIED``
     - :doc:`modelo de verificación </quality/verification-model>`, §12.2; filas de la matriz extraídas de los dos formatos y comparadas (``2a19894``)
     - —
   * - I121-74
     - 1.2.1, §74
     - Restricción
     - Soporte de dos formatos solo transitorio, sin dos catálogos canónicos ni documentos duplicados con otra extensión
     - Lectura RST
     - ``SATISFIED``
     - :doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §12.5; la resolución rehúsa un artefacto en dos formatos, también la matriz
     - —
   * - I121-75
     - 1.2.1, §75
     - Actividad
     - Verificar con Sphinx la raíz actual y fixtures de ``doc/``: referencias, navegación, directivas, inclusiones, etiquetas, recursos, avisos y códigos
     - Lectura RST
     - ``SATISFIED``
     - Gate ``docs`` (construcción con ``-W``); diez pruebas de construcción RST con raíz ``doc`` temporal (:doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §12.3)
     - —
   * - I121-76
     - 1.2.1, §76
     - Criterio
     - La infraestructura RST solo se declara cualificada si los mecanismos que dependen de Markdown tienen soporte, pruebas discriminantes, límites, correspondencia con artefactos reales, evidencia y contrato
     - Lectura RST
     - ``SATISFIED``
     - :doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §12.3: V2+V4, D3, vistas, D1 y construcción cualificados; V3 (cumplimiento) con soporte desde ``2a19894`` (pruebas y controles R19 a R22 en el §5.4; lectura de la matriz real sin diferencias semánticas: solo se pierden las marcas de formato). Límite: no existe una matriz real en RST
     - —
   * - I121-77
     - 1.2.1, §77
     - Actividad
     - Recuperar el inventario real de responsabilidades mezcladas sin confundir mover con separar
     - Herramientas de ingeniería
     - ``SATISFIED``
     - :doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §13: las 11 de la 1.2.0 y una nueva
     - —
   * - I121-78
     - 1.2.1, §78
     - Actividad
     - Revisar las responsabilidades prioritarias en sus ubicaciones vigentes
     - Herramientas de ingeniería
     - ``SATISFIED``
     - :doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §12.2 y §13
     - —
   * - I121-79
     - 1.2.1, §79
     - Actividad
     - Criterios de cohesión de cada mecanismo: responsabilidad, razones de cambio, consumidores, dependencias, entradas, salidas, efectos, pruebas, contrato y relaciones
     - Herramientas de ingeniería
     - ``SATISFIED``
     - :doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §13 (columnas por criterio)
     - —
   * - I121-80
     - 1.2.1, §80
     - Obligación
     - Disposición de cada responsabilidad pendiente, sin declarar pendiente lo resuelto ni separar lo cohesionado
     - Herramientas de ingeniería
     - ``SATISFIED``
     - :doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §13: ``PRESERVE``, ``ADAPT``, ``SPLIT``, ``MERGE`` y ``DEFER`` justificados
     - —
   * - I121-81
     - 1.2.1, §81
     - Obligación
     - Separaciones acotadas necesarias, sin dos implementaciones permanentes de una responsabilidad
     - Herramientas de ingeniería
     - ``SATISFIED``
     - :doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §13: filas 3, 4, 10 y 12 ejecutadas; 5 y 9 diferidas con motivo; ninguna responsabilidad duplicada
     - —
   * - I121-82
     - 1.2.1, §82
     - Obligación
     - Organización ``ehangor/``, ``docs/``, ``tools/``, ``tests/``, ``.githooks/``, con ``scripts/`` según su responsabilidad real
     - Herramientas de ingeniería
     - ``SATISFIED``
     - :doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §14
     - —
   * - I121-83
     - 1.2.1, §83
     - Obligación
     - Mecanismos propios utilizables sin los clones de Thyrox, Kaupamex y Sphinx
     - Thyrox
     - ``SATISFIED``
     - Criterios I121-83.1 e I121-83.2
     - —
   * - I121-84
     - 1.2.1, §84
     - Obligación
     - Procedencia de cada adaptación: repositorio, commit, archivo, símbolo, responsabilidad, conocimiento, adaptación, pruebas y limitaciones
     - Investigación externa
     - ``SATISFIED``
     - Criterios I121-84.1 e I121-84.2
     - —
   * - I121-85
     - 1.2.1, §85
     - Restricción
     - Tratar Thyrox como ``UNLICENSED``: sin copiar código, con implementaciones propias cualificadas y la decisión delimitada si hiciera falta autorización
     - Thyrox
     - ``SATISFIED``
     - ``check_toctree.py`` es implementación propia con la procedencia y la licencia declaradas en su cabecera; lectores y verificadores de la 1.2.1 propios; :doc:`estándar de referencias </standards/references-and-external-research>`, RF8. Sustituida como disposición vigente por la 1.3.0, §38 (AC-05) (:doc:`referencias </standards/references-and-external-research>`, RF11); el veredicto histórico se conserva
     - —
   * - I121-86
     - 1.2.1, §86
     - Obligación
     - Preservar y reconciliar las clasificaciones de aplicabilidad, sin relación Provider–Consumer
     - Aplicabilidad
     - ``SATISFIED``
     - :doc:`matriz de aplicabilidad </knowledge-base/research/applicability-matrix>`: ``ADOPT``, ``ADAPT``, ``PORT``, ``PRESERVE``, ``SUPERSEDE``, ``REFERENCE``, ``DEFER``, ``NOT_APPLICABLE`` y ``NOT_EVALUATED`` en uso; Thyrox como referencia (I120-18)
     - —
   * - I121-87
     - 1.2.1, §87
     - Actividad
     - Comprobar la población histórica de apartados y obligaciones
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - §5.1: 418 apartados y 406 obligaciones recalculados sobre ``267451a`` con la población declarada que el verificador contrasta
     - —
   * - I121-88
     - 1.2.1, §88
     - Actividad
     - Recalcular los estados históricos con la autoridad vigente
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - §5.1: 357/27/17/3/1/1 recalculados con el verificador; los vigentes, en las métricas generadas (§3.1)
     - —
   * - I121-89
     - 1.2.1, §89
     - Actividad
     - Auditar la granularidad de los registros que agrupan condiciones independientes, sin dividir por viñetas
     - Reconciliación de instrucciones
     - ``PARTIAL``
     - Separaciones demostradas (I100-05g/h, I111-91a/b, I121-06a/b, I121-31a/b) y criterios explícitos donde las condiciones tienen estados distintos (§4.3, incluidos I120-114.1 a .6); muestreo de 39 filas satisfechas por el QA final (:doc:`registro de ejecuciones </project-management/execution-register>`, §8)
     - Pendiente de instrucciones anteriores: I111-90 agrupa las veinticuatro responsabilidades del 1.1.1, §90, con una sola evidencia; queda como agregado conocido sin dividir. La 1.3.0, §107, solo pide dividir los agregados que afectan al trabajo actual, y ninguna obligación de la 1.3.0 depende de I111-90 (I130-107)
   * - I121-90
     - 1.2.1, §90
     - Obligación
     - Representación jerárquica que derive estados consolidados sin ocultar criterios pendientes
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - §2 y §4.3; ``tools/governance/compliance_criteria.py`` con controles R13 a R16 (§5.4)
     - —
   * - I121-91
     - 1.2.1, §91
     - Obligación
     - Obligaciones reiteradas con identidad y procedencias preservadas, distinguiendo reiteración, modificación, sustitución y cambios de alcance y de autoridad
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - §1 (reiteración y cambios), §4.1 (tratamientos, revisados uno a uno en la 1.2.1) y §4.2 (modificaciones y sustituciones)
     - —
   * - I121-92
     - 1.2.1, §92
     - Actividad
     - Investigar individualmente las ``NOT_VERIFIED`` con su clase y sin reconstruir evidencia ficticia
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - Cada ``NOT_VERIFIED`` declara su clase del §92 al inicio de «Pendiente», exigida por el verificador (R1); ``I111-91b`` obtuvo evidencia de ``2409ffe``
     - —
   * - I121-93
     - 1.2.1, §93
     - Actividad
     - Investigar los incumplimientos con causa, alcance, evidencia, consecuencia, acción correctiva, dependencias, verificación y estado
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - §5.3
     - —
   * - I121-94
     - 1.2.1, §94
     - Actividad
     - Determinar qué condición falta en cada parcial y resolver las que están dentro del alcance
     - Reconciliación de instrucciones
     - ``PARTIAL``
     - Cada parcial declara su clase y su condición; resueltas I120-68 e I110-39 con la evidencia integrada. En la 1.4.0 (§176) pasan a ``SATISFIED`` I100-23, I100-28, I100-29 e I100-44 y se reducen I100-38, I100-42, I100-43, I100-45 e I100-46 con el análisis del negocio y del dominio
     - Fuera del alcance actual: las parciales de análisis, requisitos e investigación sin dependencia de decisiones (I100-12b a I100-45, I100-55, I110-14, I110-18, I110-27, I111-20, I111-26, I111-33) no se trabajaron en la 1.2.1, y la 1.3.0, §156, no inicia el análisis del negocio y del dominio, que es su contexto
   * - I121-95
     - 1.2.1, §95
     - Actividad
     - Clasificar los pendientes (instrucción actual, anteriores, diferidos, fuera de alcance, decisión, bloqueo) sin exigir trabajo diferido
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - Clase del §95 al inicio de «Pendiente» en cada ``PARTIAL``, ``PENDING`` y ``DEFERRED``, exigida por el verificador (R2, R3)
     - —
   * - I121-96
     - 1.2.1, §96
     - Obligación
     - Verificador de cumplimiento que detecte duplicados, estados inválidos, poblaciones incompletas, referencias ausentes, criterios inconsistentes, consolidados incorrectos, sustituidas mal interpretadas y evidencia insuficiente, sin presentarse como auditoría semántica
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - ``tools/governance/check_compliance.py`` y módulos ``compliance_*``; 151 pruebas; controles R1 a R22 (§5.4); su docstring y el §2 declaran que no sustituye la auditoría semántica
     - —
   * - I121-97
     - 1.2.1, §97
     - Obligación
     - Alternativas fundamentadas para el identificador canónico de FR, sin renumerar
     - Derivación de FR
     - ``SATISFIED``
     - :doc:`FR </requirements/functional-requirements>`, §6.2 y :doc:`modelo de productos </knowledge-base/methodology/work-product-model>`, §27.1; los 133 FR sin cambios
     - —
   * - I121-98
     - 1.2.1, §98
     - Actividad
     - Tratamiento de una BR cuyo significado cambia, por clases de cambio, preservando las 55 identidades
     - Jerarquía de requisitos
     - ``SATISFIED``
     - :doc:`modelo de productos </knowledge-base/methodology/work-product-model>`, §27.2: ocho clases de cambio y alternativas; 55 BR sin cambios
     - —
   * - I121-99
     - 1.2.1, §99
     - Actividad
     - Condiciones de representación y construcción de PlantUML con fixtures aislados, sin cambiar diagramas existentes
     - Arquitectura documental
     - ``SATISFIED``
     - Experimento aislado en el :doc:`estándar RST </standards/rst-representation>` y decisión DN-08 (:doc:`normativa </standards/index>`, §11); sin cambios en ``docs/source/analysis/``. DN-08 quedó resuelta técnicamente en la 1.3.0 (I130-98)
     - —
   * - I121-100
     - 1.2.1, §100
     - Obligación
     - Presentar la aprobación de los estándares individualmente y continuar su elaboración y cualificación
     - Normativa propia
     - ``SATISFIED``
     - :doc:`normativa </standards/index>`, §11: una ficha por estándar (DN-01 a DN-07) y dos decisiones más
     - —
   * - I121-101
     - 1.2.1, §101
     - Obligación
     - Cada bloqueo identifica obligación, causa, evidencia, autoridad, actividades dependientes e independientes, alternativas y frontera
     - Gestión de configuración
     - ``SATISFIED``
     - H-37: :doc:`registro de ramas </project-management/repository-branches>`, §4 (causa, evidencia, autoridad, sin otra vía) y criterios I120-14.2 e I120-128.2; decisiones con actividades bloqueadas y que continúan (:doc:`normativa </standards/index>`, §11)
     - —
   * - I121-102
     - 1.2.1, §102
     - Obligación
     - Preservar ``main`` y ``develop`` y partir de ``develop``
     - Gestión de configuración
     - ``SATISFIED``
     - ``analysis/qualification-closure`` desde ``develop`` = ``2a7e964``; ``main`` en ``2409ffe`` (:doc:`registro de ramas </project-management/repository-branches>`, §4)
     - —
   * - I121-103
     - 1.2.1, §103
     - Obligación
     - Rama temporal descriptiva y ramas de agentes con responsabilidad identificable
     - Gestión de configuración
     - ``SATISFIED``
     - ``analysis/qualification-closure`` y ``ws/<responsabilidad>`` (:doc:`registro de ramas </project-management/repository-branches>`, §4)
     - —
   * - I121-104
     - 1.2.1, §104
     - Actividad
     - Comprobar las cuatro ramas remotas pendientes: SHA, ascendencia, commits exclusivos, integración, solicitudes, *worktrees* y disposición
     - Gestión de configuración
     - ``SATISFIED``
     - :doc:`registro de ramas </project-management/repository-branches>`, §4
     - —
   * - I121-105
     - 1.2.1, §105
     - Actividad
     - Ante el bloqueo de borrado remoto, comprobar si cambió el entorno sin repetir ni eludir, y registrar la disposición
     - Gestión de configuración
     - ``SATISFIED``
     - :doc:`registro de ramas </project-management/repository-branches>`, §4: un intento con HTTP 403; ramas integradas pendientes identificadas
     - —
   * - I121-106
     - 1.2.1, §106
     - Obligación
     - Actualizar el registro persistente de ramas sin un inventario por instrucción
     - Gestión de configuración
     - ``SATISFIED``
     - :doc:`registro de ramas </project-management/repository-branches>`, §4 (y filas completadas en ``dfbf685``); el cierre de las ramas de agentes se registra en I121-107
     - —
   * - I121-107
     - 1.2.1, §107
     - Actividad
     - Tras integrar y verificar, cerrar ramas y *worktrees* de agentes sin perder trabajo exclusivo
     - Gestión de configuración
     - ``SATISFIED``
     - Ramas de agentes ``ws/audit``, ``ws/records``, ``ws/analysis``, ``ws/standards``, ``ws/obligations``, ``ws/engineering``, ``ws/obligations-2``, ``ws/analysis-qa`` y ``ws/standards-qa`` integradas y cerradas (:doc:`registro de ramas </project-management/repository-branches>`, §5); rama de trabajo ``analysis/qualification-closure`` cerrada con ``git branch -d`` tras integrar en ``develop`` (era ``b257475``; nunca se publicó). Asentado en la 1.3.0 (§105)
     - —
   * - I121-108
     - 1.2.1, §108
     - Actividad
     - Recalcular las poblaciones de pruebas distinguiendo passed, failed, skipped, deselected y errors, sin ajustar pruebas a cifras históricas
     - Pruebas
     - ``SATISFIED``
     - :doc:`modelo de verificación </quality/verification-model>`, §12.5: 1021 recogidas medidas sobre ``f9c385b``; la población de la configuración examinada para publicar queda en ``quality/experiments/closure-1-2-1-checks.json``, que introduce el commit de evidencia (I121-117.2); las 561 del producto sin cambios
     - —
   * - I121-109
     - 1.2.1, §109
     - Obligación
     - Verificación incremental con comprobaciones acotadas y el commit examinado identificado
     - Verificación y evidencia
     - ``SATISFIED``
     - :doc:`modelo de verificación </quality/verification-model>`, §11.2 y §12: cada cifra con el commit sobre el que se midió (``f9c385b``, ``2d0815c``, ``0d62c5f``, ``cf07423``), corregido tras el QA final (QA-04, ``5d290f8``); :doc:`registro de ejecuciones </project-management/execution-register>`, §3
     - —
   * - I121-110
     - 1.2.1, §110
     - Obligación
     - Preservar el código de salida real y el procedimiento ante errores
     - Verificación y evidencia
     - ``SATISFIED``
     - ``run_checks.py`` se detiene en el primer fallo con su código; un mensaje de commit ilegible da 2 (``c34f1f5``, :doc:`modelo de verificación </quality/verification-model>`, §12.4)
     - —
   * - I121-111
     - 1.2.1, §111
     - Obligación
     - Controles de anulación de los mecanismos nuevos o corregidos
     - Verificación y evidencia
     - ``SATISFIED``
     - :doc:`modelo de verificación </quality/verification-model>`, §12.4 (24 controles en su tabla); verificador de cumplimiento, §5.4 de esta matriz (R1 a R22)
     - —
   * - I121-112
     - 1.2.1, §112
     - Obligación
     - Política que distinga commit examinado, de evidencia y de publicación, y configuraciones funcional, documental y de herramientas
     - Verificación y evidencia
     - ``SATISFIED``
     - :doc:`registro de ejecuciones </project-management/execution-register>`, §3.1 y §3.2
     - —
   * - I121-113
     - 1.2.1, §113
     - Obligación
     - Procedimiento que evite cadenas de commits de evidencia y determine qué verificaciones repetir
     - Verificación y evidencia
     - ``SATISFIED``
     - :doc:`registro de ejecuciones </project-management/execution-register>`, §3.3; caso aplicado en el §3.4
     - —
   * - I121-114
     - 1.2.1, §114
     - Actividad
     - Verificaciones sobre la configuración candidata y las afectadas por cambios posteriores, con la configuración examinada registrada
     - Condiciones de cierre
     - ``SATISFIED``
     - :download:`closure-1-2-1-checks.json <../quality/experiments/closure-1-2-1-checks.json>`: ``run_checks.py --record`` sobre la candidata ``8778813``, árbol limpio, siete verificaciones con código 0. El commit de evidencia posterior es solo documental: ``requirements``, ``docs`` y ``check_toctree`` se ejecutan sobre él antes de publicar (:doc:`registro de ejecuciones </project-management/execution-register>`, §3.2 y RUN-1.2.1)
     - —
   * - I121-115
     - 1.2.1, §115
     - Actividad
     - Verificar desde un clon limpio sin Thyrox, Kaupamex, Sphinx, predecesor ni archivos temporales
     - Clon limpio
     - ``SATISFIED``
     - :download:`closure-1-2-1-clean-clone.json <../quality/experiments/closure-1-2-1-clean-clone.json>`: clon limpio de ``8778813`` con Thyrox, kaupamex-docs, Sphinx y el predecesor ocultos; 510 archivos, ``uv sync``, ``ehangor --version``, hooks y siete verificaciones con código 0 (:doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.2.1)
     - —
   * - I121-116
     - 1.2.1, §116
     - Obligación
     - Separar las pruebas dependientes de ffmpeg, explicar las omitidas y usar la adquisición existente, sin binarios ni campaña de Windows
     - FFmpeg
     - ``SATISFIED``
     - :doc:`modelo de verificación </quality/verification-model>`, §12.6: marcador ``ffmpeg`` (12 pruebas), causas de las 2 omitidas, adquisición con ``scripts/acquire_ffmpeg.py`` y borrado posterior
     - —
   * - I121-117
     - 1.2.1, §117
     - Obligación
     - Evidencia durable con órdenes, códigos, commit, rama, entorno, población, exclusiones, resultados, limitaciones, fecha e integridad
     - Verificación y evidencia
     - ``SATISFIED``
     - Criterios I121-117.1 e I121-117.2
     - —
   * - I121-118
     - 1.2.1, §118
     - Actividad
     - Auditoría independiente después de integrar y antes del cierre, sobre la configuración integrada
     - Condiciones de cierre
     - ``SATISFIED``
     - Auditoría independiente sobre la configuración integrada ``982765d`` y reauditoría sobre ``fd96e7e``, por agentes que no participaron en el trabajo, en *worktrees* desprendidos de solo lectura (:doc:`registro de ejecuciones </project-management/execution-register>`, §8 y §8.2)
     - —
   * - I121-119
     - 1.2.1, §119
     - Actividad
     - La auditoría examina obligaciones de la 1.2.0 y la 1.2.1, brechas, contratos, estándares, plantillas, lectores, generadores, verificadores, evidencia, configuración, identidad documental, Git y alcance
     - Condiciones de cierre
     - ``SATISFIED``
     - Las catorce poblaciones del §119: obligaciones de la 1.2.0 (QA-05) y de la 1.2.1 (QA-06, RQA2-01), brechas históricas pertinentes (QA-05, QA-14), contratos (QA-03), estándares (QA-02, RQA-04), plantillas (QA-08), lectores (RQA-02 y controles de anulación), generadores (RQA2-04), verificadores (QA-C2, R9), evidencia (QA-04, RQA-05), configuración (QA-01, RQA-01), identidad documental (QA-15, QA-19), Git (QA-10, G19) y alcance (sin cambios en ``ehangor/``) (:doc:`registro de ejecuciones </project-management/execution-register>`, §8)
     - —
   * - I121-120
     - 1.2.1, §120
     - Obligación
     - QA contrasta artefactos, código, pruebas, historial, referencias, criterios y evidencias, no solo las afirmaciones de los agentes
     - Condiciones de cierre
     - ``SATISFIED``
     - Cada hallazgo cita archivo, obligación afectada y evidencia reproducible (órdenes y salidas); cinco controles de anulación repetidos por QA y uno por la reauditoría (:doc:`registro de ejecuciones </project-management/execution-register>`, §8)
     - —
   * - I121-121
     - 1.2.1, §121
     - Actividad
     - Ciclo resultado → auditoría → hallazgo → corrección → verificación dirigida → reauditoría, con reducción de pendientes en cada vuelta
     - Condiciones de cierre
     - ``SATISFIED``
     - Tres auditorías independientes (``982765d``, ``fd96e7e``, ``0b4fdbf``) con corrección tras cada una; pendientes de QA 30 → 15 → 15 sin bloqueantes → 0 sin corrección aplicada; verificación dirigida de la última vuelta: :download:`closure-1-2-1-checks.json <../quality/experiments/closure-1-2-1-checks.json>` y :download:`closure-1-2-1-clean-clone.json <../quality/experiments/closure-1-2-1-clean-clone.json>` sobre ``8778813`` (:doc:`registro de ejecuciones </project-management/execution-register>`, §8 a §8.3)
     - —
   * - I121-122
     - 1.2.1, §122
     - Obligación
     - Veredicto final reconciliado por VM-a753 con evidencia (agentes, integración, QA, obligaciones, decisiones, restricciones, bloqueos)
     - Condiciones de cierre
     - ``SATISFIED``
     - Veredictos de esta matriz reconciliados por la coordinación tras las tres auditorías, con evidencia por obligación; agentes, integraciones y correcciones en :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.2.1 y §7 a §8.3; decisiones y bloqueos en el :doc:`plan de continuidad </project-management/continuity-plan>`, §11
     - —
   * - I121-125
     - 1.2.1, §125
     - Obligación
     - Frontera persistente de continuación con bloque, obligaciones, agentes, resultados, pendientes, bloqueos, configuración y próxima actividad
     - Planificación
     - ``SATISFIED``
     - :doc:`plan de continuidad </project-management/continuity-plan>`, §11; configuración publicada ``develop`` = ``origin/develop`` = ``b2574759a6b0edfab709fa54bb431c6526f3244a`` (commit 2026-11-28T03:34:25Z; avance rápido desde ``2a7e964``, ``git merge-base --is-ancestor`` = 0; ``pre-push`` ejecutó las siete verificaciones antes del envío); próxima actividad: la instrucción 1.3.0 (:doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.2.1 y RUN-1.3.0). Asentado en la 1.3.0
     - —
   * - I121-135
     - 1.2.1, §135
     - Entregable
     - Los veintinueve resultados del §135 en sus autoridades
     - Condiciones de cierre
     - ``SATISFIED``
     - 1 a 27 y 29 en las autoridades citadas por I121-16 a I121-152a; 28 (resultado de la publicación) asentado en la 1.3.0 en el registro de ejecuciones, RUN-1.2.1, fila «Publicada, resultado» (``6dfd8ae``), y comprobado con ``git fetch`` y ``git rev-parse`` (I121-138). Defecto original: en el cierre de la 1.2.1 el 28 quedaba pendiente de asentar
     - —
   * - I121-136
     - 1.2.1, §136
     - Entregable
     - Respuesta final con los resultados, sin convertirla en ``report-1-2-1.md``; conocimiento vigente en sus autoridades
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta de cierre de la 1.2.1 se entregó en la conversación del Responsable el 2026-11-28 (declarado)
     - Evidencia no localizada: no versionada por diseño; la respuesta de cierre no se convierte en documento (1.2.1, §136); su contenido no consta en una autoridad del repositorio. Los datos de cada tabla son recuperables de las autoridades en ``b257475``
   * - I121-137
     - 1.2.1, §137
     - Obligación
     - Commits diferenciados por responsabilidad
     - Publicación
     - ``SATISFIED``
     - Commits de ``2a7e964`` a ``8778813`` separados por responsabilidad (agentes por archivos propios; integraciones con su mensaje; correcciones de coordinación por autoridad), mensajes validados por el *hook* ``commit-msg`` y por las auditorías; una excepción menor sin reescritura: ``79d14b3`` corrigió dos hallazgos (RQA2-10)
     - —
   * - I121-138
     - 1.2.1, §138
     - Actividad
     - Integrar en ``develop`` comprobando ascendencia, commits, diferencias, gates, hooks, evidencia, remoto y árbol, sin promover a ``main``
     - Publicación
     - ``SATISFIED``
     - ``develop`` = ``origin/develop`` = ``b2574759a6b0edfab709fa54bb431c6526f3244a`` (commit 2026-11-28T03:34:25Z; avance rápido desde ``2a7e964``, ``git merge-base --is-ancestor`` = 0; ``pre-push`` ejecutó las siete verificaciones antes del envío); ``main`` = ``2409ffe`` sin cambios; árbol limpio. Comprobado en la 1.3.0 con ``git fetch`` y ``git rev-parse``
     - —
   * - I121-139
     - 1.2.1, §139
     - Actividad
     - Cerrar las ramas temporales cuando el entorno lo permita, sin declarar cerrada una referencia remota que existe
     - Publicación
     - ``SATISFIED``
     - Rama de trabajo cerrada en local y nunca publicada; las cuatro referencias remotas integradas siguen existiendo y se registran como existentes, no como cerradas: su borrado volvió a responder HTTP 403 en la 1.3.0 (H-37; :doc:`registro de ramas </project-management/repository-branches>`)
     - —
   * - I121-140
     - 1.2.1, §140
     - Entregable
     - Métricas de cumplimiento por población y estado, con diferidas, sustituidas y no aplicables aparte
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta de cierre de la 1.2.1 se entregó en la conversación del Responsable el 2026-11-28 (declarado); métricas en el §3.1 de esta matriz
     - Evidencia no localizada: no versionada por diseño; la respuesta de cierre no se convierte en documento (1.2.1, §136); su contenido no consta en una autoridad del repositorio. Los datos de cada tabla son recuperables de las autoridades en ``b257475``
   * - I121-141
     - 1.2.1, §141
     - Entregable
     - Métricas de productos de trabajo distinguiendo revisión, cualificación y aprobación
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta de cierre de la 1.2.1 se entregó en la conversación del Responsable el 2026-11-28 (declarado); :doc:`modelo de productos </knowledge-base/methodology/work-product-model>`, §21; :doc:`normativa </standards/index>`, §5
     - Evidencia no localizada: no versionada por diseño; la respuesta de cierre no se convierte en documento (1.2.1, §136); su contenido no consta en una autoridad del repositorio. Los datos de cada tabla son recuperables de las autoridades en ``b257475``
   * - I121-142
     - 1.2.1, §142
     - Entregable
     - Métricas de herramientas y RST sin declarar soporte integral parcial
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta de cierre de la 1.2.1 se entregó en la conversación del Responsable el 2026-11-28 (declarado); :doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §12 y §13
     - Evidencia no localizada: no versionada por diseño; la respuesta de cierre no se convierte en documento (1.2.1, §136); su contenido no consta en una autoridad del repositorio. Los datos de cada tabla son recuperables de las autoridades en ``b257475``
   * - I121-143
     - 1.2.1, §143
     - Entregable
     - Pruebas por población, incluido el clon limpio
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta de cierre de la 1.2.1 se entregó en la conversación del Responsable el 2026-11-28 (declarado); ``closure-1-2-1-checks.json`` y ``closure-1-2-1-clean-clone.json``
     - Evidencia no localizada: no versionada por diseño; la respuesta de cierre no se convierte en documento (1.2.1, §136); su contenido no consta en una autoridad del repositorio. Los datos de cada tabla son recuperables de las autoridades en ``b257475``
   * - I121-144
     - 1.2.1, §144
     - Entregable
     - Tabla de agentes con obligaciones, resultados, hallazgos, pendientes y veredicto, sin inventar agentes
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta de cierre de la 1.2.1 se entregó en la conversación del Responsable el 2026-11-28 (declarado); registro de ejecuciones, RUN-1.2.1
     - Evidencia no localizada: no versionada por diseño; la respuesta de cierre no se convierte en documento (1.2.1, §136); su contenido no consta en una autoridad del repositorio. Los datos de cada tabla son recuperables de las autoridades en ``b257475``
   * - I121-145
     - 1.2.1, §145
     - Entregable
     - Responder las preguntas sobre recuperación y agentes con evidencia o limitación explícita
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta de cierre de la 1.2.1 se entregó en la conversación del Responsable el 2026-11-28 (declarado)
     - Evidencia no localizada: no versionada por diseño; la respuesta de cierre no se convierte en documento (1.2.1, §136); su contenido no consta en una autoridad del repositorio. Los datos de cada tabla son recuperables de las autoridades en ``b257475``
   * - I121-146
     - 1.2.1, §146
     - Entregable
     - Responder las preguntas sobre gestión documental con evidencia o limitación explícita
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta de cierre de la 1.2.1 se entregó en la conversación del Responsable el 2026-11-28 (declarado)
     - Evidencia no localizada: no versionada por diseño; la respuesta de cierre no se convierte en documento (1.2.1, §136); su contenido no consta en una autoridad del repositorio. Los datos de cada tabla son recuperables de las autoridades en ``b257475``
   * - I121-147
     - 1.2.1, §147
     - Entregable
     - Responder las preguntas sobre contratos y normativa con evidencia o limitación explícita
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta de cierre de la 1.2.1 se entregó en la conversación del Responsable el 2026-11-28 (declarado)
     - Evidencia no localizada: no versionada por diseño; la respuesta de cierre no se convierte en documento (1.2.1, §136); su contenido no consta en una autoridad del repositorio. Los datos de cada tabla son recuperables de las autoridades en ``b257475``
   * - I121-148
     - 1.2.1, §148
     - Entregable
     - Responder las preguntas sobre RST y herramientas con evidencia o limitación explícita
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta de cierre de la 1.2.1 se entregó en la conversación del Responsable el 2026-11-28 (declarado)
     - Evidencia no localizada: no versionada por diseño; la respuesta de cierre no se convierte en documento (1.2.1, §136); su contenido no consta en una autoridad del repositorio. Los datos de cada tabla son recuperables de las autoridades en ``b257475``
   * - I121-149
     - 1.2.1, §149
     - Entregable
     - Responder las preguntas sobre obligaciones con evidencia o limitación explícita
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta de cierre de la 1.2.1 se entregó en la conversación del Responsable el 2026-11-28 (declarado)
     - Evidencia no localizada: no versionada por diseño; la respuesta de cierre no se convierte en documento (1.2.1, §136); su contenido no consta en una autoridad del repositorio. Los datos de cada tabla son recuperables de las autoridades en ``b257475``
   * - I121-150
     - 1.2.1, §150
     - Entregable
     - Responder las preguntas sobre Git y calidad con evidencia o limitación explícita
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta de cierre de la 1.2.1 se entregó en la conversación del Responsable el 2026-11-28 (declarado)
     - Evidencia no localizada: no versionada por diseño; la respuesta de cierre no se convierte en documento (1.2.1, §136); su contenido no consta en una autoridad del repositorio. Los datos de cada tabla son recuperables de las autoridades en ``b257475``
   * - I121-151
     - 1.2.1, §151
     - Criterio
     - Informar el estado objetivo con estados reales
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta de cierre de la 1.2.1 se entregó en la conversación del Responsable el 2026-11-28 (declarado)
     - Evidencia no localizada: no versionada por diseño; la respuesta de cierre no se convierte en documento (1.2.1, §136); su contenido no consta en una autoridad del repositorio. Los datos de cada tabla son recuperables de las autoridades en ``b257475``
   * - I121-152a
     - 1.2.1, §152
     - Actividad
     - Determinar mediante auditoría independiente si hay condiciones para iniciar la 1.3.0
     - Planificación
     - ``SATISFIED``
     - Determinación en el :doc:`plan de continuidad </project-management/continuity-plan>`, §11, contrastada por la segunda reauditoría independiente y corregida según ella (:doc:`registro de ejecuciones </project-management/execution-register>`, §8.3): condiciones para la reorganización física con recálculo de rutas y autorización del Responsable; ninguna conversión todavía; la 1.3.0 no se inicia
     - —
   * - I121-152b
     - 1.2.1, §152
     - Restricción
     - No iniciar la 1.3.0
     - Planificación
     - ``SATISFIED``
     - Sobre ``3dcf0c4``: ninguna solicitud posterior a S-05 en el :doc:`registro de hallazgos </requirements/traceability>` y ninguna rama ni commit de la 1.3.0. Se recomprueba en la configuración publicada; recomprobado: la 1.3.0 se inició solo por instrucción posterior del Responsable
     - —

   * - I130-03
     - 1.3.0, §3; reiterada con cambio de alcance en §20 y §101
     - Obligación
     - Antes de crear una herramienta, documento, procedimiento, matriz, verificador o estructura, identificar necesidad, problema demostrado, autoridad existente, mecanismos disponibles, costo de mantenimiento, reutilización y resultado; no crecer en mecanismos administrativos para comprobar otros
     - Herramientas de ingeniería
     - ``SATISFIED``
     - Mecanismos nuevos de la 1.3.0 (``git diff b257475 d1e0363``, archivos añadidos en ``tools/``): convertidor D8 y comparador D9, con alternativas, elección (``IMPLEMENT`` sobre ``PRESERVE`` del analizador de MyST), reutilización de V4 y carácter de instrumento de migración (inventario de mecanismos, §15.1 y §15.4); diagramas (cuatro módulos en ``tools/documentation/diagrams/``) con alternativas, impacto y mantenimiento en DN-08 (normativa, §11); ``rst_standard.py`` amplía D3 (§15.2). Documentos añadidos: ninguno nuevo fuera de las conversiones (los ``A`` del diff son ``.rst`` de documentos existentes) y cinco registros de evidencia en ``quality/experiments/``. Las siete verificaciones siguen siendo siete
     - —
   * - I130-05
     - 1.3.0, §5; reiterada en §8
     - Restricción
     - No solicitar de nuevo autorización para las actividades autorizadas ni autorizaciones intermedias para decisiones técnicas ordinarias
     - Propósito y restricciones
     - ``NOT_VERIFIED``
     - Indicio, no prueba: ninguna autoridad de ``d1e0363`` registra una solicitud de autorización de la 1.3.0; las decisiones reservadas están individualizadas en la normativa, §11
     - Evidencia insuficiente: la conducta no deja rastro en el repositorio ni en Git
   * - I130-06
     - 1.3.0, §6
     - Restricción
     - Durante la 1.3.0: sin E3, capacidades nuevas, móviles, interfaces gráficas, frameworks, motor multimedia, LibVLC, rediseño de concurrencia o persistencia, arquitectura futura, campaña de Windows, cambios comerciales, FR aprobados o UC canónicos nuevos, renumeraciones, reconciliación semántica de FR, 1.4.0, Consumer de Thyrox, plataforma de agentes, ``.ehangor/`` ni otro Thyrox; la conversión no cambia decisiones funcionales
     - Propósito y restricciones
     - ``SATISFIED``
     - ``git diff b257475 d1e0363`` ``-- ehangor``: vacío; en ``scripts/`` solo cambia una línea de comentario de ``scripts/windows/validation_campaign.ps1``; ``pyproject.toml`` solo cambia las exclusiones de Ruff; sin ``.ehangor/`` (``git ls-tree d1e0363``). Verificador de requisitos en ``d1e0363``: 43 UC, 41 flujos básicos, 396 alternativos y de excepción, 213 pasos, 133 FR, 137 criterios, 55 BR, 76 SUP, 28 D, 42 R, igual que en la línea base ``9f2b0e9`` (``documentation-baseline.json``); comparación completa de la conversión con el modelo de requisitos: ``EQUIVALENT`` (``rst-conversion-comparison.json``). Sin ramas ni commits de la 1.4.0. Evaluada sobre ``d1e0363``; se recomprueba en la configuración publicada (I130-126).
     - —
   * - I130-07a
     - 1.3.0, §7
     - Restricción
     - Sin push forzado, sin reescribir commits publicados, sin eliminar trabajo exclusivo, sin promover ``develop`` a ``main``, sin releases ni tags por instrucción, con la autoría y el committer de las reglas vigentes y sin ``--reset-author``
     - Publicación
     - ``SATISFIED``
     - ``main`` = ``origin/main`` = ``2409ffe`` y ``develop`` = ``origin/develop`` = ``b257475`` (``git branch -a``, 2026-11-28), los mismos que al empezar (registro de ramas, §6); ``git tag``: ninguna; los 51 commits de ``b257475..d1e0363`` tienen autor Nestor Monroy y committer jcg-admin con las direcciones de las reglas (``git log --format``); ninguna referencia remota borrada (las cuatro del registro de ramas, §6, siguen). Evaluada sobre ``d1e0363``; se recomprueba en la configuración publicada (I130-126).
     - —
   * - I130-07b
     - 1.3.0, §7
     - Restricción
     - Sin ``--no-verify`` y sin eludir las restricciones del entorno
     - Publicación
     - ``NONCOMPLIANT``
     - Hecho registrado: el agente ``inventory`` hizo un commit con ``--no-verify`` en un clon desechable del repositorio, fuera de las ramas de trabajo; lo descartó y repitió la simulación sin commit (:doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.3.0, incidencia 1). Restricciones del entorno: el borrado remoto rechazado (HTTP 403) se intentó una vez y no se buscó otra vía (registro de ramas, §6); el JAR de PlantUML procede de Maven Central con SHA-256 verificado (DN-08). Omitir los hooks en otros commits no deja rastro en Git
     - Acción correctiva: commit descartado sin integrar ni publicar; simulación repetida sin commit. Registro en la tabla de incumplimientos (§5.3)
   * - I130-08a
     - 1.3.0, §8
     - Obligación
     - Individualizar cada decisión reservada sin usar una decisión pendiente como bloqueo general y, ante una condición externa, identificar la obligación, preservar evidencia, determinar dependencias, continuar lo independiente y mantener una frontera
     - Gobernanza
     - ``SATISFIED``
     - Fichas DN-01 a DN-09 con decisión reservada, actividades bloqueadas y actividades que continúan (normativa, §11); DN-09 no bloquea la 1.3.0; condición externa del borrado remoto (HTTP 403, H-37): evidencia y disposición en el registro de ramas, §6, y la reorganización continuó (``0d15699`` y siguientes)
     - —
   * - I130-08b
     - 1.3.0, §8; reiterada con cambio de alcance en §30
     - Restricción
     - No finalizar mientras existan actividades autorizadas, necesarias y ejecutables, ni declarar completado un trabajo interrumpido; distinguir la terminación de un comando, un agente, una actividad, una obligación y la instrucción
     - Condiciones de cierre
     - ``SATISFIED``
     - En la configuración publicada (``7f88cfd``) las únicas obligaciones I130 no satisfechas eran la publicación (posterior al commit) y las que se cumplen con la respuesta de cierre; las demás actividades no ejecutadas son diferidas (instrucción 1.3.0, §6) o bloqueadas con su evidencia (H-37, DN-09). Distinción entre terminación de agente y satisfacción de una obligación en la coordinación de agentes, §2 y §7
     - —
   * - I130-09a
     - 1.3.0, §9
     - Obligación
     - Agentes y subagentes de VM-a753 en el alcance autorizado (investigación, análisis, documentación, ingeniería, pruebas y auditoría) (AC-02, confirmada por la 1.3.0)
     - Agentes
     - ``SATISFIED``
     - Cuatro agentes de preparación en ramas ``ws/norms``, ``ws/inventory``, ``ws/rsttools`` y ``ws/diagrams`` desde ``9f2b0e9`` (registro de ejecuciones, RUN-1.3.0) e integrados en ``50bab43``, ``226784b``, ``00a99e8`` y ``951c7cf``; sus archivos son normativa, inventario y disposición, herramientas RST y diagramas (``git diff --name-only`` de cada rama contra su base); ninguno toca ``ehangor/``; procedimiento y límites en la coordinación de agentes, §1
     - —
   * - I130-09b
     - 1.3.0, §9
     - Restricción
     - La autorización no se extiende a otras VM ni a otros proyectos, no sustituye restricciones de otros repositorios y no se propaga (AC-02)
     - Agentes
     - ``NOT_VERIFIED``
     - Indicio, no prueba: los repositorios de referencia siguen en sus commits sin cambios locales (``/tmp/thyrox`` ``59dfd02``, ``/tmp/kaupamex-docs`` ``8fa9ef9``, ``/tmp/sphinx`` ``035a07c``; ``git status --porcelain`` vacío, 2026-11-28)
     - Evidencia insuficiente: un uso en otra VM o proyecto no deja rastro en este repositorio
   * - I130-10
     - 1.3.0, §10
     - Obligación
     - El coordinador conserva la responsabilidad del resultado integrado (planificación, asignación, propiedad, verificación, conflictos, integración, cumplimiento, evidencia y publicación) sin delegar decisiones reservadas
     - Agentes
     - ``SATISFIED``
     - Coordinación de agentes, §2 y §5; las ramas de agentes se integran solo en la rama de trabajo, con mensajes que nombran lo integrado y los conflictos (ninguno: ``50bab43``, ``226784b``, ``00a99e8``, ``951c7cf``); ninguna rama ``ws/*`` en ``origin``. La integración en ``develop`` y la publicación se evalúan en I130-138
     - —
   * - I130-11
     - 1.3.0, §11; reiterada con cambio de alcance en §29
     - Obligación
     - Planificación dinámica (``Plan → Execute → Observe → RePlan → Verify``) que incorpora el trabajo descubierto y replanifica ante fallos sin repetir una estrategia que no funciona
     - Planificación
     - ``SATISFIED``
     - Procedimiento en la coordinación de agentes, §3. Aplicado: los hallazgos de las auditorías por lotes se corrigieron en la misma ejecución, cambiando el convertidor en lugar de repetirlo (``0b96773``, ``d4ab588``; inventario de mecanismos, §15.8); el generador I2 se retiró al demostrarse no aplicable (``1b17135``); el borrado remoto rechazado no se repitió (registro de ramas, §6)
     - —
   * - I130-12
     - 1.3.0, §12
     - Obligación
     - Descomposición objetivo → obligación → actividad → operación → criterio → evidencia, sin una obligación por orden ni una tarea por apartado
     - Planificación
     - ``SATISFIED``
     - Coordinación de agentes, §3; esta matriz agrupa los apartados de la 1.3.0 por obligación (§5.1) y no registra órdenes ni estados operativos
     - —
   * - I130-13
     - 1.3.0, §13
     - Obligación
     - Cada actividad con entradas, resultados, precedentes, independientes, autoridades y condiciones de inicio y terminación; sin actividades incompatibles simultáneas ni barreras generales
     - Planificación
     - ``SATISFIED``
     - Coordinación de agentes, §3. Orden comprobable en Git: inventario de rutas (``path-dependencies.json``, ``9f2b0e9``) antes del traslado (``0d15699``); convertidor y comparador (``b935cb3``) antes del primer lote (``627fee2``); PlantUML en paralelo con el inventario (ramas desde ``9f2b0e9``)
     - —
   * - I130-14
     - 1.3.0, §14
     - Restricción
     - Usar los estados existentes y no introducir los estados operativos en la matriz de cumplimiento; ejecución, vigencia y veredicto son dimensiones distintas
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - Estados operativos en la coordinación de agentes, §3, fuera de la matriz; ``ALL_STATES`` de ``tools/governance/compliance_vocabulary.py`` sigue con los siete veredictos y la vigencia se deriva de los cambios (§1 de esta matriz)
     - —
   * - I130-15
     - 1.3.0, §15
     - Obligación
     - Agentes organizados por responsabilidad (investigación, ejecución, verificación, integración); la verificación no corrige en silencio lo que audita
     - Agentes
     - ``SATISFIED``
     - Roles en la coordinación de agentes, §4; responsabilidades por agente en el registro de ejecuciones, RUN-1.3.0; las correcciones de los hallazgos de las auditorías por lotes las hizo la coordinación en commits propios (``0b96773``, ``d4ab588``, ``e51339d``, ``bf1f448``) y ninguna rama de auditoría se integró
     - —
   * - I130-16
     - 1.3.0, §16; reiterada con cambio de alcance en §20
     - Obligación
     - Asignaciones delimitadas con objetivo, obligaciones, contexto, alcance, mecanismos existentes con su contrato, dependencias, criterios, ejecución y entrega; sin encargos ambiguos
     - Agentes
     - ``SATISFIED``
     - Comprobable: contrato de asignación en la coordinación de agentes, §4 (incluye nombre, ubicación, interfaz, contrato, pruebas y limitaciones de los mecanismos); apartados y responsabilidad de cada agente en el registro de ejecuciones, RUN-1.3.0; archivos disjuntos entre las cuatro ramas integradas. Declarado: el texto de cada encargo, que se conserva fuera del repositorio por diseño (coordinación, §4)
     - —
   * - I130-17
     - 1.3.0, §17; reiterada con cambio de alcance en §18
     - Obligación
     - Contexto en tres niveles (común obligatorio, específico y bajo demanda) con carga progresiva, sin resúmenes en lugar de fuentes cuando se debe comprobar su contenido
     - Agentes
     - ``SATISFIED``
     - Comprobable: los tres niveles y la carga progresiva en la coordinación de agentes, §4. Declarado: el archivo de reglas comunes de la ejecución y los encargos, fuera del repositorio por diseño
     - —
   * - I130-19
     - 1.3.0, §19
     - Restricción
     - El estado se recupera de las autoridades existentes y de Git, no del historial conversacional, sin una plataforma de memoria nueva
     - Agentes
     - ``SATISFIED``
     - Ningún documento ni herramienta de memoria o estado de agentes añadido (``git diff b257475 d1e0363`` ``--name-status``: los añadidos son conversiones, evidencia y herramientas documentales); las autoridades del §19 existen (matriz, plan de continuidad, registro de ejecuciones, inventario de referencias, inventario de mecanismos, coordinación)
     - —
   * - I130-22
     - 1.3.0, §22
     - Obligación
     - Ejecución no bloqueante: esperar solo cuando un resultado es indispensable y avanzar lo independiente
     - Agentes
     - ``SATISFIED``
     - Procedimiento en la coordinación de agentes, §7. En Git: mientras los cuatro agentes de preparación trabajaban desde ``9f2b0e9``, la coordinación avanzó en la rama de trabajo (``190981a``, ``6dfd8ae``, ``74fa45a``) e integró cada rama al terminar
     - —
   * - I130-23
     - 1.3.0, §23
     - Obligación
     - Concurrencia según actividades independientes, contención y recursos, sin un número fijo de agentes ni agentes para trabajo que resuelve un mecanismo determinista
     - Agentes
     - ``SATISFIED``
     - Coordinación de agentes, §7; preparación en cuatro frentes con archivos disjuntos; la conversión de los 178 documentos la hizo el convertidor D8 por lotes, no agentes (estrategia documental, §22)
     - —
   * - I130-24
     - 1.3.0, §24
     - Obligación
     - Presupuesto y progreso con las métricas que dé el entorno, sin inventarlas; el agotamiento preserva estado y lleva a reanudar o reasignar, no a un veredicto
     - Agentes
     - ``SATISFIED``
     - Comprobable: regla del agotamiento en la coordinación de agentes, §7. Las métricas disponibles se informan en la respuesta final (I130-149)
     - —
   * - I130-25
     - 1.3.0, §25
     - Obligación
     - Un responsable de modificación por autoridad compartida; los demás entregan propuestas; se preserva la lección de la propiedad concurrente
     - Agentes
     - ``SATISFIED``
     - Regla y lección de la 1.2.1 en la coordinación de agentes, §5. En la 1.3.0, los conjuntos de archivos de las cuatro ramas de agentes integradas son disjuntos (normativa e investigación; disposición, estrategia y evidencia; herramientas RST y sus pruebas; diagramas) y ninguna modificó la matriz, el plan de continuidad, el registro de ejecuciones ni el registro de ramas, que solo cambian en commits de la coordinación (``git log b257475..d1e0363 --`` de cada uno)
     - —
   * - I130-26a
     - 1.3.0, §26
     - Restricción
     - Aislamiento comprobable de cada agente: rama y SHA iniciales, entorno propio; sin integraciones unilaterales en ramas permanentes, publicaciones no coordinadas ni cambios destructivos sobre referencias
     - Agentes
     - ``SATISFIED``
     - Las cuatro ramas parten de ``9f2b0e9`` (``git merge-base``); ``develop`` y ``main`` sin cambios (I130-07a); ninguna rama ``ws/*`` en ``origin``; las referencias remotas del registro de ramas, §6, intactas
     - —
   * - I130-26b
     - 1.3.0, §26
     - Restricción
     - Ningún agente modifica worktrees ajenos ni elimina trabajo de otros
     - Agentes
     - ``NOT_VERIFIED``
     - Indicio, no prueba: ningún commit de una rama de agente toca archivos de otra
     - Evidencia insuficiente: escribir en un worktree ajeno sin hacer commit no deja rastro en Git
   * - I130-27
     - 1.3.0, §27
     - Obligación
     - Ciclo ``Generate → Self-Review → Verify → Correct → Re-Verify → Integrate``: los defectos se identifican con criterio, artefacto, ubicación, evidencia, naturaleza, impacto y resultado esperado, se corrigen y no se integra lo conocido como incorrecto
     - Verificación y evidencia
     - ``SATISFIED``
     - Cada lote pasó comparación estructural, enlaces, modelo de requisitos, cumplimiento, navegación y construcción antes de su commit (estrategia documental, §22); verificación independiente de los lotes A a C y F y, para D y E, en la auditoría integral; correcciones aplicadas y reverificadas (:doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.3.0 y §9). Defecto del procedimiento registrado: la verificación de un lote se hizo sobre el árbol de trabajo y no sobre su commit (incidencia 2; lección en la coordinación de agentes, §8)
     - —
   * - I130-28
     - 1.3.0, §28
     - Obligación
     - Clasificar los hallazgos por clase y gravedad sin convertir una mejora opcional en obligación de cierre
     - Verificación y evidencia
     - ``SATISFIED``
     - Hallazgos de las auditorías por lotes, de la auditoría integral y de la reverificación clasificados con las clases del §28 y asentados con su corrección en el :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.3.0 y §9
     - —
   * - I130-31
     - 1.3.0, §31; reiterada con cambio de alcance en §21
     - Obligación
     - Actualizar la autoridad de coordinación de agentes con las prácticas de la parte III, sin documentos por técnica, y usar las operaciones del entorno sin construir planificador, base de datos de agentes, reclamaciones, mensajería, runtime ni observabilidad
     - Agentes
     - ``SATISFIED``
     - ``9f2b0e9`` reconcilia la coordinación de agentes con la 1.3.0 (§9 a §31; operaciones del entorno en su §7); ningún documento ni módulo de agentes añadido (``git diff b257475 d1e0363`` ``--name-status``)
     - —
   * - I130-33
     - 1.3.0, §33; reiterada con cambio de alcance en §32
     - Actividad
     - Comprobar el estado real (remoto, ramas, HEAD, ``main``, ``develop``, árbol, índice, stash, worktrees, hooks, configuración, commits y evidencia) sin asumir los SHA históricos y crear la rama temporal desde ``develop``
     - Gestión de configuración
     - ``SATISFIED``
     - Registro de ramas, §6 (``git fetch --prune``, API: 0 solicitudes; ``main`` y ``develop`` con los SHA del §32) y registro de ejecuciones, RUN-1.3.0 (árbol limpio, sin stash, un worktree, hooks activos); rama ``docs/documentation-reorganization`` desde ``b257475`` (``git merge-base --is-ancestor b257475 d1e0363`` = 0)
     - —
   * - I130-34
     - 1.3.0, §34
     - Actividad
     - Recalcular las poblaciones pertinentes frente a las históricas sin ajustar resultados
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - Requisitos recalculados antes del traslado (``documentation-baseline.json``, ``9f2b0e9``), después del traslado (``documentation-move-checks.json``, ``1d129ac``) y después de convertir (``rst-conversion-comparison.json``): las mismas cifras que el §34 (437 flujos = 41 + 396); 545 obligaciones (verificador de cumplimiento); pruebas del producto 561 y siete verificaciones (``documentation-move-checks.json``). Las demás poblaciones del §34 están en documentos convertidos y su preservación la cubre la comparación estructural completa (``EQUIVALENT``), sin recuento separado
     - —
   * - I130-35
     - 1.3.0, §35
     - Obligación
     - Preservar lectores, representación, generadores, verificadores, resolución de raíces, navegación, registro de ejecuciones, matrices, contratos, estándares, plantillas, evidencia, pruebas, separación de herramientas, política Git y coordinación, sin redesarrollarlos
     - Herramientas de ingeniería
     - ``SATISFIED``
     - Los mecanismos siguen en ``tools/`` con sus pruebas y las siete verificaciones dan código 0 tras el traslado (``documentation-move-checks.json``); D9 reutiliza V4 en lugar de otro comparador (inventario de mecanismos, §15.4); I2 se retiró por no aplicable, con su disposición (I130-65)
     - —
   * - I130-36
     - 1.3.0, §36
     - Obligación
     - Principio obligatorio de aprovechar conocimiento e implementaciones existentes de todas las referencias, no solo de Thyrox
     - Investigación externa
     - ``SATISFIED``
     - RF4 y RF11 del estándar de referencias (``a1dc9f7``; origen 1.3.0, §38, §39 y §46); disposición vigente en el inventario de referencias, la investigación externa y la matriz de aplicabilidad (``a1dc9f7``)
     - —
   * - I130-37
     - 1.3.0, §37
     - Obligación
     - Aprovechar código, pruebas, configuraciones y demás material pertinente de las referencias disponibles, sin limitarse a su descripción conceptual
     - Investigación externa
     - ``SATISFIED``
     - Diagramas adaptados de kaupamex-docs ``8fa9ef9`` (``scripts/prerender_plantuml.py`` y ``source/plantuml_cached.py``), con procedencia en el mensaje de ``3283e54`` y en DN-08; ``doc/Makefile`` y ``doc/make.bat`` de la plantilla de ``sphinx-quickstart`` de Sphinx 8.2.3 (estrategia documental, §22); D8 usa el analizador de MyST fijado en ``uv.lock`` (inventario de mecanismos, §15.1)
     - —
   * - I130-38
     - 1.3.0, §38
     - Obligación
     - Copiar, trasladar y adaptar material propio o con derechos del Responsable sin usar ``UNLICENSED`` como impedimento, conservando las condiciones de terceros y sin extrapolar restricciones particulares
     - Investigación externa
     - ``SATISFIED``
     - RF11 del estándar de referencias; restricción general de copia de Thyrox sustituida con su antecedente (``a1dc9f7``, ``74fa45a``; AC-05 en esta matriz)
     - —
   * - I130-39
     - 1.3.0, §39
     - Restricción
     - Preservar las fuentes de solo lectura sin modificaciones, distinguiendo modificar, consultar, trasladar, adaptar, incorporar pruebas y crear dependencias
     - Investigación externa
     - ``SATISFIED``
     - RF4 del estándar de referencias (significado de solo lectura); ``/tmp/thyrox`` ``59dfd02``, ``/tmp/kaupamex-docs`` ``8fa9ef9`` y ``/tmp/sphinx`` ``035a07c`` sin cambios locales (``git status --porcelain`` vacío, 2026-11-28)
     - —
   * - I130-40
     - 1.3.0, §40
     - Obligación
     - Orden de aprovechamiento ``PRESERVE → PORT → ADAPT → EXTEND → IMPLEMENT`` como preferencia, justificando lo implementado desde cero
     - Investigación externa
     - ``SATISFIED``
     - D8: ``IMPLEMENT`` justificado frente a pandoc y al analizador de MyST (inventario de mecanismos, §15.1); D9: ``EXTEND`` de V4 (§15.4); diagramas: ``ADAPT`` de kaupamex-docs (DN-08); ``check_toctree`` y lectores: ``PRESERVE``
     - —
   * - I130-41
     - 1.3.0, §41; reiterada con cambio de alcance en §42
     - Actividad
     - Inspeccionar las referencias disponibles y recuperar el inventario con identidad, origen, ruta, commit, rama, investigación, mecanismos, condiciones y aplicabilidad, sin clonar de nuevo lo disponible
     - Investigación externa
     - ``SATISFIED``
     - Inventario de referencias actualizado con la disposición de la 1.3.0 (``a1dc9f7``); sin clones nuevos de Thyrox, kaupamex-docs ni Sphinx (mismos commits que en la 1.2.1)
     - —
   * - I130-43
     - 1.3.0, §43
     - Actividad
     - Si una implementación pertinente ya no está en el HEAD de una referencia, investigar su historia antes de descartarla
     - Investigación externa
     - ``NOT_VERIFIED``
     - Ninguna autoridad de ``d1e0363`` registra una implementación pertinente retirada del HEAD de una referencia
     - Evidencia no localizada: no consta si el caso se presentó; si no se presentó, la obligación no llegó a activarse
   * - I130-44
     - 1.3.0, §44
     - Obligación
     - Mecanismos incorporados utilizables sin acceso permanente a Thyrox, kaupamex-docs, el código de Sphinx, el predecesor ni otros clones; sin adaptadores de consumo
     - Thyrox
     - ``SATISFIED``
     - :download:`closure-1-3-0-clean-clone.json <../quality/experiments/closure-1-3-0-clean-clone.json>`: clon limpio de ``33e94ff`` con Thyrox, kaupamex-docs, Sphinx y el predecesor ocultos; instalación, hooks, construcción con ``-W``, diagramas y siete verificaciones con código 0 (:doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.3.0)
     - —
   * - I130-45
     - 1.3.0, §45
     - Actividad
     - Corregir en las autoridades de referencias las expresiones generales que impiden copiar, trasladar, aprovechar pruebas, adaptar, consultar versiones históricas o reutilizar plantillas, conservando los antecedentes y fijando la disposición vigente
     - Investigación externa
     - ``SATISFIED``
     - ``a1dc9f7`` (investigación externa, matriz de aplicabilidad, inventario de referencias, análisis de Thyrox y estándar de referencias) y ``74fa45a`` (fecha de la restricción de Thyrox sustituida)
     - —
   * - I130-46
     - 1.3.0, §46
     - Obligación
     - Preservar las nueve clasificaciones de aplicabilidad, sin categorías nuevas ni ``NOT_APPLICABLE`` fundado solo en una condición general de licencia
     - Aplicabilidad
     - ``SATISFIED``
     - Matriz de aplicabilidad reconciliada en ``a1dc9f7``; RF11 del estándar de referencias (aplicabilidad no fundada en la licencia)
     - —
   * - I130-47
     - 1.3.0, §47
     - Restricción
     - No sustituir mecanismos propios suficientes y probados; aprovechar de una referencia solo la mejora necesaria
     - Herramientas de ingeniería
     - ``SATISFIED``
     - Sin sustituciones de mecanismos propios en ``git diff b257475 d1e0363`` ``-- tools``: se añaden D8, D9, D3 (``rst_standard.py``) y diagramas, y se retira I2; los lectores, ``check_toctree`` y ``check_links`` se amplían (inventario de mecanismos, §15)
     - —
   * - I130-48
     - 1.3.0, §48
     - Actividad
     - Revisar individualmente los siete estándares en sus ubicaciones reales, sin versiones nuevas, y comprobar su consistencia con las disposiciones vigentes
     - Normativa propia
     - ``SATISFIED``
     - ``a1dc9f7``, ``f93a722`` y ``5dd6a7a`` editan los siete en su sitio; normativa, §11 («Reconciliación con la 1.3.0»)
     - —
   * - I130-49
     - 1.3.0, §49
     - Obligación
     - Reconciliar DN-01 a DN-07 separando disposiciones autorizadas, condiciones cualificadas, condiciones corregidas, propuestas no aprobadas y decisiones reservadas, sin aprobación automática ni bloqueo
     - Normativa propia
     - ``SATISFIED``
     - Tabla «Reconciliación (1.3.0)» con las cinco clases en cada ficha DN-01 a DN-07 y correspondencia de las decisiones autorizadas (normativa, §11; ``f93a722``)
     - —
   * - I130-50
     - 1.3.0, §50
     - Obligación
     - Aplicar las decisiones documentales confirmadas sin pedir de nuevo su aprobación: ``doc/`` sin ``source/``, RST, Sphinx, Furo, ``doc/_build/``, identidad persistente, etiquetas estables, PlantUML preferente, plantillas separadas, sin informes versionados, registro de ejecuciones y Git
     - Arquitectura documental
     - ``SATISFIED``
     - ``git ls-tree d1e0363``: raíz ``doc/`` y ningún ``docs/``; 178 ``.rst`` propios; ``doc/conf.py``: ``html_theme = "furo"``, ``exclude_patterns`` con ``_build``; ``.gitignore``: ``/doc/_build/``; etiquetas fijadas al convertir (estrategia documental, §19); DN-08 resuelta con PlantUML prerenderizado; ``check_report_identity``: 0 informes por versión (2026-11-28); registro de ejecuciones, RUN-1.3.0
     - —
   * - I130-51
     - 1.3.0, §51
     - Obligación
     - Separar identidad, revisión, vigencia, aprobación, línea base, estado, procedencia, evidencia, sustitución y retirada; un commit no es una aprobación; las versiones de instrucciones no identifican documentos canónicos
     - Gestión de configuración
     - ``SATISFIED``
     - Gestión de configuración, §6, y CM1, CM7, CM11 y CM13 como disposiciones autorizadas (normativa, §11, DN-01); etiquetas de documento derivadas de la ruta, no de la instrucción (estrategia documental, §19); ``check_report_identity``: 0
     - —
   * - I130-52
     - 1.3.0, §52
     - Restricción
     - Dirección de identificadores persistentes de FR (``FR-0001``) sin renumerar ni reconciliar los 133 FR preliminares, que conservan identidad y condición
     - Derivación de FR
     - ``SATISFIED``
     - Dirección registrada en el catálogo de FR (``74fa45a``) y RQ12 del estándar de requisitos; 133 FR con los mismos identificadores (comparación completa con el modelo de requisitos: ``EQUIVALENT``)
     - —
   * - I130-53
     - 1.3.0, §53
     - Obligación
     - Criterios de identidad de BR por clase de cambio, sin cambiar las 55 BR por la reorganización
     - Jerarquía de requisitos
     - ``SATISFIED``
     - RQ13 del estándar de requisitos y análisis de requisitos (``74fa45a``); 55 BR iguales antes y después (``rst-conversion-comparison.json``)
     - —
   * - I130-54
     - 1.3.0, §54
     - Obligación
     - Conservar el contrato de requisito de stakeholder para su aplicación posterior, sin inventar requisitos ni usar su ausencia como bloqueo
     - Productos de trabajo
     - ``SATISFIED``
     - Estado del contrato en el modelo de productos de trabajo (``74fa45a``); ningún requisito de stakeholder añadido (verificador de requisitos sin población nueva). Aplicado en la 1.4.0 sin requisitos inventados: StReq-01 a StReq-06 y StReq-08, candidatos (``e03fb43``)
     - —
   * - I130-55
     - 1.3.0, §55
     - Obligación
     - Plantilla FR cualificada por ejemplos, contraejemplos y casos controlados, utilizable sin dependencia circular de los FR reales
     - Productos de trabajo
     - ``SATISFIED``
     - Plantilla de requisito funcional marcada como utilizable, con la validación por FR reales remitida a la reconciliación semántica (``74fa45a``)
     - —
   * - I130-56
     - 1.3.0, §56
     - Restricción
     - Automatización proporcionada: priorizar controles de pérdidas, identidades, poblaciones vacías, referencias, navegación y duplicaciones; sin expresiones regulares para lo semántico ni gates nuevos sin necesidad
     - Verificación y evidencia
     - ``SATISFIED``
     - Siete verificaciones antes y después del traslado (``documentation-move-checks.json``); los controles nuevos entran en el gate ``docs`` (diagramas, ``4addf7f``; R1, R2, R3, R6 y R15 en D3) y la comparación D9 rehúsa lo que no sabe comparar (modelo de verificación, §13)
     - —
   * - I130-57
     - 1.3.0, §57
     - Actividad
     - Recalcular el inventario documental antes del traslado (archivos, directorios, canónicos, históricos, generados, diagramas, recursos, configuraciones, plantillas, datos, referencias externas)
     - Reorganización documental
     - ``SATISFIED``
     - ``documentation-baseline.json`` sobre ``9f2b0e9``: 254 archivos versionados, 28 directorios, clases, 16 vistas generadas, 22 bloques Mermaid en 10 documentos, 2 enlaces externos, sin ``_static``, ``_templates`` ni imágenes (estrategia documental, §21)
     - —
   * - I130-58
     - 1.3.0, §58
     - Entregable
     - Matriz de disposición actualizada al árbol real con disposiciones fundamentadas, sin eliminar documentos que no encajen
     - Reorganización documental
     - ``SATISFIED``
     - Matriz de disposición: 258 filas con destino bajo ``doc/`` y columna de conversión (estrategia documental, §20; ``355e60d``, ``8b607bd``, ``17e7cc3``); ninguna fila eliminada sin destino
     - —
   * - I130-59
     - 1.3.0, §59
     - Actividad
     - Inventario exhaustivo de consumidores de rutas, incluidas las construidas por ``Path``, variables, padres, resolución de raíz, globs y expresiones regulares
     - Reorganización documental
     - ``SATISFIED``
     - ``path-dependencies.json`` (``9f2b0e9``): 52 consumidores de código y configuración revisados, 344 líneas en 40 documentos, y simulación del traslado en un clon desechable con siete verificaciones
     - —
   * - I130-60
     - 1.3.0, §60
     - Entregable
     - Contrato de disposición por documento o conjunto homogéneo: origen, identidad, responsabilidad, formato, autoridad, consumidores, referencias, recursos, destino, disposición y verificación
     - Reorganización documental
     - ``SATISFIED``
     - Matriz de disposición (ruta, responsabilidad, autoridad, estado, disposición, destino, conversión, justificación, riesgos y pruebas) más consumidores (``path-dependencies.json``), enlaces entrantes y salientes (``internal-links.json``) y etiquetas (``rst-label-map.csv``)
     - —
   * - I130-61
     - 1.3.0, §61
     - Entregable
     - Correspondencia entre anclas Markdown, encabezados, etiquetas, enlaces, identificadores y referencias Sphinx, con etiquetas explícitas y sin reescribir referencias históricas
     - Reorganización documental
     - ``SATISFIED``
     - ``rst-label-map.csv`` y esquema determinista de etiquetas, 429 anclas citadas y 0 colisiones (estrategia documental, §19); referencias ``git show <sha>:docs/source/…`` conservadas (§19); la comparación completa compara referencias por destino (``EQUIVALENT``)
     - —
   * - I130-62
     - 1.3.0, §62
     - Actividad
     - Línea base previa al traslado con árbol, poblaciones, construcción, mecanismos, problemas preexistentes y configuración examinada
     - Reorganización documental
     - ``SATISFIED``
     - Estrategia documental, §21, y ``documentation-baseline.json`` (``9f2b0e9``, siete órdenes con código 0 y problemas preexistentes)
     - —
   * - I130-63
     - 1.3.0, §63
     - Actividad
     - Recuperar los mecanismos documentales vigentes en sus ubicaciones e interfaces reales sin reconstruirlos
     - Lectura RST
     - ``SATISFIED``
     - Inventario de mecanismos, §15 (con las órdenes y los hechos medidos en ``ws/rsttools``)
     - —
   * - I130-64
     - 1.3.0, §64
     - Actividad
     - Condiciones R1, R2, R3, R6, R14 y R15 con significado, responsabilidad, necesidad, aplicabilidad, mecanismo, limitación, verificación, artefactos y dependencia, y controles para lo que se convierte
     - Lectura RST
     - ``SATISFIED``
     - Inventario de mecanismos, §15.2 (los ocho atributos por condición, significado en el estándar RST, §16); controles en D3 dentro del gate ``docs`` y anulaciones N12 a N16 (modelo de verificación, §13.3)
     - —
   * - I130-65
     - 1.3.0, §65
     - Actividad
     - Localizar el generador I2, determinar su responsabilidad y necesidad de salida RST y completar su soporte o demostrar que dejó de aplicar
     - Lectura RST
     - ``SATISFIED``
     - Inventario de mecanismos, §15.3: responsabilidad terminada en la 1.0.0, sin consumidores automáticos y sin poder reproducir su registro; retirado (``1b17135``), recuperable con ``git show 951c7cf:tools/research/predecessor_disposition.py``; su salida se conserva como registro histórico en Markdown (disposición ``NONE``)
     - —
   * - I130-66
     - 1.3.0, §66
     - Actividad
     - Recuperar los 17 tipos documentales interpretados y qué mecanismos necesita cada uno, con soporte suficiente antes de convertir los documentos cuya estructura usan los verificadores
     - Lectura RST
     - ``SATISFIED``
     - Población de los 17 tipos documentales con su clase, el mecanismo que los interpreta y su lote en el :doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §12.6; los narrativos, plantillas, evidencia y configuración se verifican sin lector especializado; soporte RST de cada tipo cualificado antes de convertir (§12.3, §15)
     - —
   * - I130-67
     - 1.3.0, §67
     - Obligación
     - Comparación Markdown–RST por representación estructurada en las dimensiones pertinentes, sin confundir equivalencia con identidad textual ni omitir campos desconocidos
     - Lectura RST
     - ``SATISFIED``
     - D9 (``compare_conversion.py``): dimensiones del §67 y rechazo de nodos que no sabe comparar (inventario de mecanismos, §15.4; anulaciones N5 a N8 en el modelo de verificación, §13.3)
     - —
   * - I130-68
     - 1.3.0, §68
     - Obligación
     - Preservar y ampliar los casos negativos cuando haya condiciones no cubiertas, sin dar por satisfactorio lo no interpretado y con ``PASS``, ``FAIL`` y ``REFUSED``
     - Lectura RST
     - ``SATISFIED``
     - Modelo de verificación, §13.1 (veredictos 0, 1 y 2 de D8, D9 y D3) y §13.2 (casos negativos); pruebas ``test_convert_markdown.py``, ``test_compare_conversion.py`` y ``test_rst_standard.py``
     - —
   * - I130-69
     - 1.3.0, §69
     - Obligación
     - Investigar los mecanismos de las referencias antes de ampliar lectores o verificadores, sin otro verificador para una condición ya comprobada
     - Lectura RST
     - ``SATISFIED``
     - Alternativas examinadas para D8 (pandoc, analizador de MyST; inventario de mecanismos, §15.1); construcción real de Sphinx con ``-W`` como validación de referencias, etiquetas y ``toctree``; ``check_toctree`` y ``check_links`` se amplían en lugar de duplicarse (``82d1dca``)
     - —
   * - I130-70
     - 1.3.0, §70
     - Obligación
     - Raíz documental única ``doc/``, sin ``doc/source/`` ni dos raíces canónicas
     - Arquitectura documental
     - ``SATISFIED``
     - ``git ls-tree d1e0363``: ``doc/`` sin ``source/`` y sin ``docs/``; ``DOCUMENTATION_ROOT`` = ``doc`` (``tools/documentation/layout.py``); ``check_toctree --root doc``: 237 de 237 alcanzables (2026-11-28)
     - —
   * - I130-71
     - 1.3.0, §71
     - Restricción
     - Evaluar la estructura candidata sin adoptarla automáticamente, sin directorios vacíos, documentación ficticia ni de capacidades inexistentes
     - Arquitectura documental
     - ``SATISFIED``
     - Estrategia documental, §20: ubicación de cada directorio por responsabilidad y directorios candidatos no creados; ``git ls-tree d1e0363 doc/``: solo áreas con contenido
     - —
   * - I130-72
     - 1.3.0, §72
     - Obligación
     - Ubicar cada documento por su responsabilidad, no por la similitud de nombres
     - Arquitectura documental
     - ``SATISFIED``
     - Estrategia documental, §20 (columna «Fundamento»); ningún documento cambia de área en el traslado (``0d15699``: misma ruta relativa)
     - —
   * - I130-73
     - 1.3.0, §73
     - Obligación
     - Configuración Sphinx con raíz directa, ``Makefile``, ``make.bat``, ``conf.py``, ``index.rst``, ``toctree``, referencias, glosario, recursos, plantillas y exclusiones, sin copiar el tema de Sphinx ni extensiones innecesarias
     - Sphinx
     - ``SATISFIED``
     - ``doc/conf.py`` (extensiones ``myst_parser`` y ``sphinxcontrib.mermaid``; Furo); ``doc/Makefile`` y ``doc/make.bat`` (``382148e``); ``doc/index.rst``; sin tema propio ni ``_static``/``_templates`` (no hacen falta); glosario: el vocabulario se conserva en ``architecture/`` (estrategia documental, §12 y §22)
     - —
   * - I130-74
     - 1.3.0, §74
     - Obligación
     - Directorios auxiliares según su responsabilidad, ``doc/_build/`` excluido de Git y sin evidencia canónica solo en ``_build/``
     - Sphinx
     - ``SATISFIED``
     - ``.gitignore``: ``/doc/_build/``; ``exclude_patterns`` con ``_build``; ``check_report_identity`` excluye ``_build/**`` (``6d7e749``); evidencia versionada en ``doc/quality/experiments/``
     - —
   * - I130-75
     - 1.3.0, §75
     - Obligación
     - Navegación que identifique fundamentos, normativa, negocio, producto, análisis, requisitos, gestión, ingeniería y calidad, sin índices redundantes
     - Sphinx
     - ``SATISFIED``
     - ``doc/index.rst`` y los índices de área convertidos; ``check_toctree --root doc``: 0 rotas, 0 huérfanos, 237 de 237 alcanzables (2026-11-28)
     - —
   * - I130-76
     - 1.3.0, §76
     - Obligación
     - Traslado y conversión como actividades distinguibles, sin mezclar movimiento, renombrado, conversión, corrección semántica, cambio de autoridad ni sustitución
     - Reorganización documental
     - ``SATISFIED``
     - ``0d15699``: 258 renombrados ``R100`` sin cambios de contenido; consumidores en ``9d56743``; menciones en ``1d129ac``; conversión en seis commits de lote (``627fee2`` a ``5ec0b9e``); correcciones en commits propios (``2133fe4``, ``a40412b``, ``e51339d``, ``bf1f448``)
     - —
   * - I130-77
     - 1.3.0, §77
     - Actividad
     - Trasladar según la matriz de disposición preservando contenido, identidad, procedencia, historial, relaciones, recursos, configuración y evidencia, con movimientos reconocibles por Git
     - Reorganización documental
     - ``SATISFIED``
     - ``git show -M --name-status 0d15699``: 258 ``R100``, los mismos archivos que la matriz de disposición
     - —
   * - I130-78
     - 1.3.0, §78
     - Obligación
     - Actualizar todos los consumidores del cambio de raíz sin dejar mecanismos dependientes de una ruta retirada ni aliases permanentes
     - Reorganización documental
     - ``SATISFIED``
     - ``9d56743`` (los once cambios obligatorios del inventario y los recomendados en herramientas); siete verificaciones con código 0 sobre ``1d129ac`` (``documentation-move-checks.json``); ``DOCUMENTATION_ROOT`` = ``doc`` sin alias (la opción ``--documentation-root`` solo se prueba con otra raíz). Las menciones de nombres ``.md`` que deja la conversión se evalúan en I130-87
     - —
   * - I130-79
     - 1.3.0, §79
     - Actividad
     - Verificar el traslado antes de la conversión general (población, disposición, referencias, rutas, navegación, construcción, mecanismos, pruebas y ausencia de pérdida) y preservar la evidencia intermedia
     - Reorganización documental
     - ``SATISFIED``
     - ``documentation-move-checks.json``: ``1d129ac``, árbol limpio, siete verificaciones con código 0, 1 173 pruebas (1 157 satisfactorias, 16 deseleccionadas; producto 561), antes del primer lote (``627fee2``)
     - —
   * - I130-80
     - 1.3.0, §80
     - Obligación
     - Documentos canónicos propios en RST, sin Markdown como segundo formato canónico, con excepciones según la naturaleza del artefacto
     - Arquitectura documental
     - ``SATISFIED``
     - En ``d1e0363``, 178 documentos propios en ``.rst`` y 59 ``.md``: 58 de terceros en ``knowledge-base/references/`` y ``succession/predecessor-inventory.md`` (registro generado), con disposición ``NONE``. En la 1.4.0 (AC-08), 0 ``.md`` en ``doc/``: el inventario del predecesor se convierte a RST (``d4e61aa``) y el material de terceros sale a ``reference-material/`` (ADR-0040); JSON, CSV, configuración y ``README.md`` conservan su formato
     - —
   * - I130-81
     - 1.3.0, §81
     - Actividad
     - Conversión por poblaciones y dependencias (lotes A a G)
     - Arquitectura documental
     - ``SATISFIED``
     - Seis lotes (``627fee2``, ``0a68203``, ``708ccc5``, ``006b9ac``, ``5c38f45``, ``5ec0b9e``); los índices y el índice raíz se convierten con su lote (estrategia documental, §22); Mermaid se conserva (I130-92)
     - —
   * - I130-82
     - 1.3.0, §82
     - Actividad
     - Antes de convertir un lote: población, autoridades, contratos, estructuras, lectores, referencias, criterios y línea base; sin convertir lo que no se puede comprobar
     - Arquitectura documental
     - ``SATISFIED``
     - Población y destino de cada documento en la matriz de disposición; comparador D9 (``b935cb3``) y piloto de las 178 conversiones (inventario de mecanismos, §15.5) antes de ``627fee2``; línea base ``documentation-baseline.json``
     - —
   * - I130-83
     - 1.3.0, §83
     - Obligación
     - Representación RST adecuada, sin sustituciones textuales indiscriminadas ni estructuras que alteren el significado
     - Arquitectura documental
     - ``SATISFIED``
     - D8 convierte desde el árbol de ``markdown-it``, no por sustitución de texto (inventario de mecanismos, §15.1); defecto original: un literal dentro de una negrita perdía ``--`` en el sitio (auditorías por lotes F-01 y AUD-ABC-01), corregido en el convertidor (``0b96773``, prueba ``test_inline_code_inside_bold_keeps_its_dashes_on_the_site``) y en los documentos (``d4ab588``); en la construcción de ``d1e0363`` ningún ``<strong>`` contiene «–» seguido de letra (2026-11-28)
     - —
   * - I130-84
     - 1.3.0, §84
     - Obligación
     - Conservar identificadores, estados, autoridades, definiciones, condiciones, flujos, relaciones, criterios, decisiones, riesgos, hallazgos, limitaciones y procedencia, sin resolver contradicciones en silencio
     - Arquitectura documental
     - ``SATISFIED``
     - ``rst-conversion-comparison.json``: 237 documentos, 70 694 bloques, ``EQUIVALENT`` con 53 diferencias aceptadas y justificadas, modelo de requisitos igual; verificador de requisitos igual en ``d1e0363``. La pérdida de marcas de literal en negritas es límite declarado (inventario de mecanismos, §15.8)
     - —
   * - I130-85
     - 1.3.0, §85
     - Actividad
     - Comparación estructural antes y después de los catálogos que leen lectores y verificadores (población, identidad, campos, estados, relaciones, referencias, orden, ausentes, adicionales, duplicados)
     - Arquitectura documental
     - ``SATISFIED``
     - ``rst-conversion-comparison.json`` incluye el modelo de requisitos (UC, flujos, pasos, FR, criterios, BR, SUP, D, R), también para el lote F, cuya comparación de lote no lo incluía
     - —
   * - I130-86
     - 1.3.0, §86
     - Obligación
     - Criterios para los documentos narrativos sin un analizador por documento
     - Arquitectura documental
     - ``SATISFIED``
     - D9 compara la secuencia de bloques de los narrativos (secciones, texto, tablas, citas, código, recursos y referencias) con un único comparador (inventario de mecanismos, §15.4)
     - —
   * - I130-87
     - 1.3.0, §87
     - Obligación
     - Etiquetas estables y referencias de Sphinx con destinos comprobados, actualizando las relaciones afectadas por cambios de nombre y ubicación
     - Arquitectura documental
     - ``SATISFIED``
     - Etiquetas fijadas y enlaces reescritos a ``:ref:``/``:doc:`` (estrategia documental, §19); ``check_links``: 0 rotos y construcción con ``-W``; menciones de rutas de documentos convertidos en herramientas y guiones actualizadas a ``.rst`` (``44ae128``); las referencias históricas ``git show <sha>:docs/source/…`` se conservan
     - —
   * - I130-88
     - 1.3.0, §88
     - Obligación
     - Preservar y reconciliar el glosario distinguiendo glosario, diccionario del dominio, modelo conceptual, definiciones normativas e identificadores, sin investigación terminológica general
     - Arquitectura documental
     - ``SATISFIED``
     - Vocabulario convertido en su sitio, ``architecture/00-vocabulary.rst`` (``2430545``), sin ``glossary.rst``; autoridades de cada vocabulario en la estrategia documental, §12
     - —
   * - I130-89
     - 1.3.0, §89
     - Actividad
     - Cada lote sigue ``Inventory → Convert → Compare → Verify → Correct → Re-Verify → Integrate`` y no se cierra con pérdidas demostradas
     - Arquitectura documental
     - ``SATISFIED``
     - Comparación y verificaciones por lote antes de su commit; pérdidas demostradas por las auditorías de A a C y F, corregidas (``0b96773``, ``d4ab588``) o aceptadas como límite (inventario de mecanismos, §15.8); lotes D y E sin pérdidas según la auditoría integral; correcciones reverificadas (:doc:`registro de ejecuciones </project-management/execution-register>`, §9)
     - —
   * - I130-90
     - 1.3.0, §90
     - Obligación
     - Retirar las representaciones Markdown sustituidas una vez demostrada la preservación, sin copias Markdown y RST equivalentes ni retirar fuentes originales
     - Arquitectura documental
     - ``SATISFIED``
     - Ningún ``.rst`` de ``d1e0363`` tiene un ``.md`` con la misma ruta (``git ls-files doc``); el material de terceros se conserva (``knowledge-base/references/`` sin cambios de contenido, auditoría del lote B)
     - —
   * - I130-91
     - 1.3.0, §91
     - Obligación
     - Determinar las dependencias reales de MyST, sin retirarla prematuramente ni conservarla por precaución
     - Sphinx
     - ``SATISFIED``
     - Inventario de mecanismos, §15.6: dependencias y condición de retirada; necesidad vigente por los 59 ``.md`` de la construcción (estrategia documental, §22). Retirada en la 1.4.0 al quedar sin dependencias (``0eed0f5``; I140-130)
     - —
   * - I130-92
     - 1.3.0, §92
     - Obligación
     - PlantUML preferente para UML formal sin transformar automáticamente los Mermaid; la herramienta responde a la naturaleza del modelo
     - Arquitectura documental
     - ``SATISFIED``
     - DN-08 (normativa, §11): los Mermaid no cambian y los diez modelos UML formales candidatos se sustituyen uno a uno; ``check_diagrams``: 0 fuentes PlantUML en ``doc`` (2026-11-28). Sustituida en la 1.4.0 por PlantUML como única herramienta (AC-07): 0 bloques Mermaid y 32 fuentes PlantUML en ``261d966``
     - —
   * - I130-93
     - 1.3.0, §93
     - Actividad
     - Recuperar e investigar ``plantuml_cached.py`` y ``prerender_plantuml.py`` (código, contratos, dependencias, pruebas, historial, limitaciones) y aprovecharlos
     - Arquitectura documental
     - ``SATISFIED``
     - Adaptados de kaupamex-docs ``8fa9ef9`` (``3283e54``; DN-08, «Evidencia»), con la limitación encontrada (su comprobación de errores dejó versionadas tres imágenes de error)
     - —
   * - I130-94
     - 1.3.0, §94
     - Obligación
     - Mecanismos que rendericen, preserven SVG, detecten cambios, dependencias, recursos ausentes, correspondencia, configuraciones, resultados desactualizados y errores, sin Java en cada construcción
     - Arquitectura documental
     - ``SATISFIED``
     - ``tools/documentation/diagrams/`` (``render_diagrams``, ``check_diagrams``, ``plantuml``, ``acquire_plantuml``): sello de fuente, JAR y Graphviz; comprobación de frescura sin Java en el gate ``docs`` (``4addf7f``)
     - —
   * - I130-95
     - 1.3.0, §95
     - Obligación
     - Prerenderizado reproducible justificado por pruebas, con versiones, configuración, identificación de cambios, integridad y correspondencia, sin una plataforma de caché
     - Arquitectura documental
     - ``SATISFIED``
     - DN-08: JAR 1.2026.10 verificado por SHA-256, una invocación de Java por lote, sello en el SVG; pruebas en ``tests/tools/documentation/diagrams/`` y seis anulaciones registradas (modelo de verificación, §13)
     - —
   * - I130-96
     - 1.3.0, §96
     - Obligación
     - Detectar resultados inválidos aunque la construcción termine con 0, sin usar la existencia del SVG como evidencia
     - Arquitectura documental
     - ``SATISFIED``
     - Rechazo de imágenes de error, también la salida con código 0 sin Graphviz, y de SVG sin correspondencia (DN-08; fixtures ``error-images/`` y ``test_check_diagrams.py``; ``9a2e5e7``)
     - —
   * - I130-97
     - 1.3.0, §97
     - Actividad
     - Investigar Java, ``plantuml.jar``, Graphviz, fuentes, extensiones y renderizado aislado con versiones y fuentes verificables
     - Arquitectura documental
     - ``SATISFIED``
     - DN-08, «Dependencias»: Java y Graphviz solo para regenerar; JAR de Maven Central verificado por SHA-256 con adquisición idempotente fuera del repositorio; ``sphinxcontrib-plantuml`` descartado por el falso verde sin Graphviz
     - —
   * - I130-98
     - 1.3.0, §98
     - Obligación
     - Resolver técnicamente DN-08 con una solución proporcionada y documentarla, sin convertirla en decisión de arquitectura del producto
     - Arquitectura documental
     - ``SATISFIED``
     - DN-08 «Resuelta técnicamente en la 1.3.0 (§98)» (``1dc7cde``; normativa, §11), sin cambios en ``ehangor/``
     - —
   * - I130-99
     - 1.3.0, §99
     - Obligación
     - Preservar ``ehangor/``, ``doc/``, ``tools/``, ``tests/`` y ``.githooks/`` por responsabilidad, sin hacer de ``tools/`` un cajón ni trasladar ``scripts/`` indiscriminadamente
     - Herramientas de ingeniería
     - ``SATISFIED``
     - ``git ls-tree d1e0363``; ``scripts/`` sin traslados en ``git diff b257475 d1e0363``; herramientas nuevas en ``tools/documentation/`` y ``tools/documentation/diagrams/``
     - —
   * - I130-100
     - 1.3.0, §100
     - Actividad
     - Determinar si la separación del registro de decisiones y de la planificación de E3 corresponde a esta ejecución, sin iniciar E3
     - Herramientas de ingeniería
     - ``SATISFIED``
     - Inventario de mecanismos, §15.7: no la exige la conversión (leen la estructura común y el piloto da las mismas filas en RST); traslado diferido
     - —
   * - I130-102
     - 1.3.0, §102
     - Obligación
     - Pruebas de los mecanismos nuevos o modificados (contrato, entradas válidas e inválidas, ausencias, poblaciones vacías, errores, códigos, determinismo, aislamiento y anulación)
     - Pruebas
     - ``SATISFIED``
     - Pruebas añadidas para D8, D9, D3 y diagramas (``git diff b257475 d1e0363`` ``-- tests``); veredictos, casos negativos y anulaciones en el modelo de verificación, §13
     - —
   * - I130-103
     - 1.3.0, §103
     - Restricción
     - Sin directorio de estado operativo nuevo ni datos reales de usuarios en el repositorio
     - Propósito y restricciones
     - ``SATISFIED``
     - ``git ls-tree d1e0363``: sin directorios nuevos en la raíz ni ``.ehangor/``; ``.gitignore`` excluye el estado de la aplicación
     - —
   * - I130-104
     - 1.3.0, §104
     - Actividad
     - Reconciliación focalizada de la matriz: identificar las obligaciones afectadas por la reorganización, RST, referencias, herramientas o configuración, satisfacibles ahora, con veredicto incorrecto o con acontecimientos posteriores, y resolver las pertinentes sin revisar de nuevo los 545 registros
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - Reconciliación focalizada integrada (``22761a6``): cierre de la 1.2.1 asentado (``190981a``), AC-05 y AC-06, I120-14, I120-128, I110-70, I121-99, I121-85, I120-05j; contrastada por la auditoría integral y su reverificación (:doc:`registro de ejecuciones </project-management/execution-register>`, §9)
     - —
   * - I130-105
     - 1.3.0, §105
     - Actividad
     - Comprobar los acontecimientos reales del cierre de la 1.2.1 sin conservar ``PENDING`` demostrables ni fabricar evidencia
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - ``190981a``: publicación, cierre de ramas y frontera de la 1.2.1 comprobados sobre la configuración publicada; tablas de la respuesta de cierre clasificadas como ``NOT_VERIFIED`` (no versionadas por diseño); I121-135 asentada; integrado en ``22761a6`` y contrastado por la auditoría integral
     - —
   * - I130-106
     - 1.3.0, §106
     - Actividad
     - Diferenciar en I100-33, I111-89b e I121-30 incumplimiento, consecuencia, corrección, acción preventiva, estado de resolución y aplicabilidad actual, sin borrar el antecedente ni mantenerlo abierto si se resolvió, y sin resolver la reconciliación de FR con un cambio de estado
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - Tabla de incumplimientos (§5.3) con causa, consecuencia, acción correctiva, acción preventiva, estado de resolución y aplicabilidad actual de I100-33 (abierto), I111-89b, I120-05a e I121-30 (resueltos), sin cambiar sus veredictos; verificada por ``compliance_noncompliance.py`` (R23 a R31; R31 desde ``817d0cf``: la tabla no puede faltar mientras haya incumplimientos)
     - —
   * - I130-107
     - 1.3.0, §107
     - Actividad
     - Corregir la granularidad de los agregados que afecten al trabajo actual, sin auditoría exhaustiva ni más registros como medida de calidad
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - Granularidad de los agregados que afectan al trabajo actual decidida en esta matriz: I121-06 e I121-31 divididos en la 1.2.1; I111-90 se mantiene porque ninguna obligación de la 1.3.0 depende de él (reconciliación integrada en ``22761a6`` y contrastada por la auditoría integral, :doc:`registro de ejecuciones </project-management/execution-register>`, §9)
     - —
   * - I130-108
     - 1.3.0, §108
     - Obligación
     - Resolver las ambigüedades terminológicas que afectan a representación, lectura, identidades, referencias, contratos, estados y conversión, sin bloquear el traslado por cuestiones del análisis posterior
     - Identidad
     - ``SATISFIED``
     - Resueltas: vocabulario de disposición y conversión (estrategia documental, §20), esquema de etiquetas e identidad documental (§19), significado de R1 a R15 (estándar RST, §16), separación entre estados operativos, vigencia y veredicto (coordinación de agentes, §3) y criterio terminológico de la documentación propia (CM14, :doc:`gestión de configuración </standards/configuration-management>`, §8); las cuestiones terminológicas de negocio y dominio quedan para su análisis (§156)
     - —
   * - I130-109
     - 1.3.0, §109
     - Restricción
     - Preservar el registro de ejecuciones como autoridad, sin ``report-1-3-0`` ni informes por fecha o sesión ni matrices por instrucción, sin duplicar cifras
     - Gestión de configuración
     - ``SATISFIED``
     - Registro de ejecuciones, RUN-1.3.0; ``check_report_identity`` en ``d1e0363``: 179 narrativos, 0 informes por versión (2026-11-28); esta matriz sigue siendo la única de cumplimiento y la 1.3.0 se añade a ella; sus cifras se generan (§3.1). Evaluada sobre ``d1e0363``; se recomprueba en la configuración publicada (I130-126).
     - —
   * - I130-110
     - 1.3.0, §110
     - Restricción
     - Preservar ``main`` y ``develop``, trabajar en ramas temporales desde ``develop`` y no promover a ``main``
     - Gestión de configuración
     - ``SATISFIED``
     - ``main`` = ``origin/main`` = ``2409ffe``; ``develop`` = ``origin/develop`` = ``b257475``; rama de trabajo y ramas de agentes descendientes de ``b257475``. Evaluada sobre ``d1e0363``; se recomprueba en la configuración publicada (I130-126).
     - —
   * - I130-111
     - 1.3.0, §111
     - Actividad
     - Comprobar las ramas remotas pendientes y las demás (SHA, ascendencia, commits exclusivos, integración, trabajo activo, solicitudes, disposición)
     - Gestión de configuración
     - ``SATISFIED``
     - Registro de ramas, §6: las cuatro referencias con el mismo SHA, antecesoras de ``develop``, 0 commits exclusivos, 0 solicitudes (API)
     - —
   * - I130-112
     - 1.3.0, §112
     - Actividad
     - Comprobar si cambió el bloqueo del borrado remoto, registrar evidencia, conservar la disposición y continuar sin eludir controles
     - Gestión de configuración
     - ``SATISFIED``
     - Registro de ramas, §6: un intento de ``git push origin --delete instruction-1-1-0`` respondió de nuevo HTTP 403 (H-37); no se repitió ni se buscó otra vía
     - —
   * - I130-113
     - 1.3.0, §113
     - Actividad
     - Evaluar la protección de ``main`` y ``develop`` (DN-09), registrar la configuración efectiva y las recomendaciones sin aprobaciones obligatorias, sin cambiar configuración remota sin permisos y sin bloquear
     - Gestión de configuración
     - ``SATISFIED``
     - DN-09 (normativa, §11; ``5dd6a7a``): configuración efectiva medida por la API (sin protección ni *rulesets*; HTTP 403 en ``…/protection``), recomendación (a) y «DN-09 no bloquea la 1.3.0»
     - —
   * - I130-114
     - 1.3.0, §114
     - Obligación
     - Commits separados por responsabilidad (normativa, herramientas, traslado, rutas, lotes, diagramas, referencias, pruebas, evidencia, retirada de dependencias)
     - Publicación
     - ``SATISFIED``
     - ``git log --oneline b257475..d1e0363``: normativa (``a1dc9f7``, ``f93a722``, ``5dd6a7a``), herramientas (``82d1dca``, ``67f5c6c``, ``b935cb3``), traslado (``0d15699``), rutas (``9d56743``, ``1d129ac``), lotes (``627fee2`` a ``5ec0b9e``), diagramas (``3283e54``, ``9a2e5e7``), evidencia (``291e356``), retirada (``1b17135``); mensajes validados por el hook ``commit-msg``
     - —
   * - I130-115
     - 1.3.0, §115
     - Actividad
     - Antes de integrar un agente examinar diff, alcance, criterios, dependencias y conflictos sin ``--ours``/``--theirs``, y verificar después la configuración común
     - Agentes
     - ``SATISFIED``
     - Integraciones ``50bab43``, ``226784b``, ``00a99e8`` y ``951c7cf`` sin conflictos, con el alcance en su mensaje; siete verificaciones con código 0 sobre la configuración posterior a las integraciones y al traslado (``documentation-move-checks.json``, ``1d129ac``)
     - —
   * - I130-116
     - 1.3.0, §116
     - Restricción
     - No modificar el comportamiento funcional de ``ehangor``; los cambios por rutas se limitan a consumidores de infraestructura
     - Preservación funcional
     - ``SATISFIED``
     - ``git diff b257475 d1e0363`` ``-- ehangor``: vacío; pruebas del producto: 561 (``documentation-move-checks.json``). Evaluada sobre ``d1e0363``; se recomprueba en la configuración publicada (I130-126).
     - —
   * - I130-117
     - 1.3.0, §117
     - Actividad
     - Comprobar la ubicación real de la build de FFmpeg (no basta ``.gitignore``) y, si hay una instalación administrada en el árbol, registrar la divergencia y evaluar su resolución acotada, preservando la adquisición
     - FFmpeg
     - ``SATISFIED``
     - Ubicación medida: ``third_party/ffmpeg/n9.0.2-39-g7adfbe40dc-win64-lgpl-shared/`` (149 MB) dentro del árbol, fuera de Git por ``.gitignore`` (``git ls-files``, ``git check-ignore -v``); divergencia registrada y resolución acotada evaluada y no aplicada por cambiar la ruta que resuelve el producto (§116) en el :ref:`plan de continuidad, §12.1 <project-management-continuity-plan-12-1-ubicacion-de-la-build-de-ffmpeg-117>`; adquisición, procedencia, integridad, idempotencia y pruebas sin cambios (``git diff b257475 -- ehangor``: vacío). Resuelta en la 1.4.0 (I140-141 a I140-147b): build trasladada fuera del árbol fuente (:doc:`ADR-0039 </architecture/decisions/adr-0039-ffmpeg-build-in-user-data-directory>`, ``c2354f2``); este registro conserva la medición de la 1.3.0
     - —
   * - I130-118
     - 1.3.0, §118
     - Restricción
     - Preservar las decisiones comerciales y de alcance, sin resolver D-25 a D-28 ni cambiar estados de capacidades por la conversión
     - Modelo comercial
     - ``SATISFIED``
     - 28 decisiones y 42 riesgos iguales; comparación completa ``EQUIVALENT`` (estados incluidos); ningún cambio de contenido fuera de la representación salvo las correcciones de ``2133fe4``, ``a40412b``, ``e51339d`` y ``bf1f448``. Evaluada sobre ``d1e0363``; se recomprueba en la configuración publicada (I130-126).
     - —
   * - I130-119
     - 1.3.0, §119
     - Obligación
     - Verificación incremental durante cada actividad, de integración tras los lotes y verificación integral al finalizar
     - Verificación y evidencia
     - ``SATISFIED``
     - Verificaciones por lote antes de cada commit e integración tras cada lote (estrategia documental, §22); verificación integral de la candidata: :download:`closure-1-3-0-checks.json <../quality/experiments/closure-1-3-0-checks.json>` y :download:`closure-1-3-0-clean-clone.json <../quality/experiments/closure-1-3-0-clean-clone.json>` (:doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.3.0)
     - —
   * - I130-120
     - 1.3.0, §120
     - Obligación
     - Preservar los códigos de salida reales, sin tuberías que oculten fallos, y tratar cada fallo hasta su corrección y evidencia
     - Verificación y evidencia
     - ``SATISFIED``
     - ``run_checks.py`` se detiene en el primer fallo y registra el código de cada verificación (``documentation-move-checks.json``: ``exit_code`` por verificación); D8 y D9 terminan con 2 cuando rehúsan (modelo de verificación, §13.1)
     - —
   * - I130-121
     - 1.3.0, §121
     - Obligación
     - Comprobar la construcción con el motor real de Sphinx (sintaxis, configuración, extensiones, etiquetas, referencias, navegación, directivas, recursos, diagramas, avisos y códigos)
     - Sphinx
     - ``SATISFIED``
     - Gate ``docs`` (``sphinx-build -E -W``) con código 0 tras el traslado (``documentation-move-checks.json``) y en cada lote (estrategia documental, §22); ``sphinx-build -E -W --keep-going`` sobre ``d1e0363``: código 0 (2026-11-28)
     - —
   * - I130-122
     - 1.3.0, §122
     - Obligación
     - Comparar las poblaciones antes y después y explicar toda diferencia, preservando autoridades, identidades, relaciones, estados, contenido, evidencia y procedencia
     - Verificación y evidencia
     - ``SATISFIED``
     - ``rst-conversion-comparison.json`` (``EQUIVALENT``; 53 diferencias aceptadas, cada una con su motivo, y 0 aceptaciones obsoletas); 258 archivos trasladados ``R100``
     - —
   * - I130-123
     - 1.3.0, §123
     - Obligación
     - Controles discriminantes de los mecanismos incorporados o corregidos (defecto previo, prueba, corrección, anulación, fallo, restauración), sin cambiar expectativas
     - Verificación y evidencia
     - ``SATISFIED``
     - Modelo de verificación, §13.3 (N1 a N19, con defecto previo) y seis anulaciones de los diagramas; corrección del convertidor con prueba que falla sin el escape (inventario de mecanismos, §15.8)
     - —
   * - I130-124
     - 1.3.0, §124
     - Obligación
     - Diferenciar las poblaciones de pruebas y comprobar la preservación de las 561 del producto
     - Pruebas
     - ``SATISFIED``
     - ``documentation-move-checks.json``: producto 561 (546 satisfactorias, 15 deseleccionadas), verificadores 135, gobernanza 180, documentación 254, herramientas 19, infraestructura 24; en ``d1e0363`` el producto sigue con 561 (``run_checks``, 2026-11-28)
     - —
   * - I130-125
     - 1.3.0, §125
     - Actividad
     - Verificar la configuración final desde un clon limpio: instalación, dependencias, construcción, hooks, verificadores, herramientas, independencia de referencias y producto, con las omisiones diferenciadas
     - Clon limpio
     - ``SATISFIED``
     - :download:`closure-1-3-0-clean-clone.json <../quality/experiments/closure-1-3-0-clean-clone.json>`: clon limpio de ``33e94ff``, 540 archivos, ``uv sync`` 0, ``ehangor --version`` → ``ehangor 0.1.0``, hooks ``install`` y ``check`` 0, siete verificaciones con código 0 (1203 recogidas, 1185 satisfactorias, 2 omitidas sin la build de FFmpeg, 16 deseleccionadas), referencias restauradas con sus HEAD sin cambios (:doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.3.0)
     - —
   * - I130-126
     - 1.3.0, §126
     - Actividad
     - Identificar commit examinado, integrado y publicado, su evidencia y los cambios posteriores, sin cadenas de commits de evidencia
     - Condiciones de cierre
     - ``SATISFIED``
     - Examinada: ``33e94ff`` (:download:`closure-1-3-0-checks.json <../quality/experiments/closure-1-3-0-checks.json>`, árbol limpio, siete verificaciones con código 0); el commit de evidencia que la sigue es solo documental y sobre él se ejecutan requisitos, documentación y cumplimiento antes de publicar; integrada y publicada: ese commit, por avance rápido, sin cadena de commits de evidencia (:doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.3.0)
     - —
   * - I130-127
     - 1.3.0, §127
     - Obligación
     - Evidencia durable con orden, código, commit, rama, entorno, población, exclusiones, resultado, limitaciones, fecha e integridad, no solo en ``/tmp/`` y con los mecanismos estructurados existentes
     - Verificación y evidencia
     - ``SATISFIED``
     - Registros versionados: ``documentation-baseline.json``, ``path-dependencies.json``, ``documentation-move-checks.json``, ``rst-conversion-comparison.json`` y sus diferencias aceptadas; resultados de las auditorías por lotes, integral y de su reverificación asentados en el :doc:`registro de ejecuciones </project-management/execution-register>` (RUN-1.3.0 y §9), sin informes por agente
     - —
   * - I130-128
     - 1.3.0, §128
     - Actividad
     - Auditoría por lotes por agentes de verificación antes de la integración definitiva (alcance, criterios, población, cambios, referencias, pruebas, evidencia y limitaciones)
     - Verificación y evidencia
     - ``SATISFIED``
     - Verificación por lotes antes de la auditoría integral: lotes A a C y F por agentes independientes (hallazgos AUD-ABC y F, corregidos), lotes D y E por la auditoría integral; resultados asentados en el :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.3.0 y §9
     - —
   * - I130-129
     - 1.3.0, §129
     - Actividad
     - Auditoría independiente de la configuración común integrada (raíz, organización, autoridades, formato, identidades, estados, relaciones, recursos, referencias, construcción, mecanismos, Git, evidencia, producto y restricciones)
     - Condiciones de cierre
     - ``SATISFIED``
     - Auditoría integral independiente sobre ``0e2f2e1`` (:doc:`registro de ejecuciones </project-management/execution-register>`, §9): raíz, organización, formato, identidades, estados, relaciones, recursos, referencias, construcción, lectores, generadores, verificadores, herramientas, Git, evidencia, producto y restricciones; sin defectos que impidan el objetivo
     - —
   * - I130-130
     - 1.3.0, §130
     - Actividad
     - Ante un defecto corregible de QA: obligación, frente, asignación, pruebas, nueva verificación y plan, demostrando progreso en cada ciclo
     - Condiciones de cierre
     - ``SATISFIED``
     - Hallazgos QA130-01 a QA130-05 corregidos (``da0e9e2``, ``22f9bc2``, ``817d0cf``, ``ea16e43``) y reverificados por un agente independiente sobre ``ac02892``; hallazgos de la reverificación (RQA130-01 a RQA130-08) corregidos (:doc:`registro de ejecuciones </project-management/execution-register>`, §9)
     - —
   * - I130-131
     - 1.3.0, §131
     - Restricción
     - QA proporcionada: sin obligaciones administrativas indefinidas, distinguiendo defectos, regresiones, pérdidas, incumplimientos, mejoras, investigación futura y optimizaciones
     - Condiciones de cierre
     - ``SATISFIED``
     - La auditoría distinguió defectos que impiden el objetivo (ninguno), regresiones (ninguna), pérdidas (ninguna) y mejoras opcionales (QA130-06, no aplicada); la reverificación se limitó a las correcciones (:doc:`registro de ejecuciones </project-management/execution-register>`, §9)
     - —
   * - I130-132
     - 1.3.0, §132
     - Actividad
     - Bloque inicial: recuperación Git y de autoridades, reconciliación pertinente, procedimiento de agentes, actividades, asignación, referencias y dependencias
     - Planificación
     - ``SATISFIED``
     - Registro de ramas, §6; coordinación reconciliada (``9f2b0e9``); cierre de la 1.2.1 asentado (``190981a``, ``6dfd8ae``); asignaciones de preparación en el registro de ejecuciones, RUN-1.3.0
     - —
   * - I130-133
     - 1.3.0, §133
     - Actividad
     - Bloque de preparación con las actividades independientes en paralelo, sin esperar a todos los frentes
     - Planificación
     - ``SATISFIED``
     - Cuatro frentes desde ``9f2b0e9`` (normativa y reutilización; inventario, rutas y anclas; mecanismos RST; PlantUML), integrados por separado al terminar cada uno
     - —
   * - I130-134
     - 1.3.0, §134
     - Actividad
     - Bloque de reorganización: traslado, consumidores, construcción, preservación y configuración
     - Reorganización documental
     - ``SATISFIED``
     - ``0d15699``, ``9d56743``, ``382148e``, ``1d129ac`` y ``documentation-move-checks.json``
     - —
   * - I130-135
     - 1.3.0, §135
     - Actividad
     - Bloque de conversión (lotes, comparación, verificación, corrección e integración), sin dejarla como propuesta futura
     - Arquitectura documental
     - ``SATISFIED``
     - Seis lotes convertidos e incorporados a la rama de trabajo con su comparación y sus correcciones (estrategia documental, §22; ``0b96773``, ``d4ab588``). Lo pendiente de la auditoría por lotes está en I130-128
     - —
   * - I130-136
     - 1.3.0, §136
     - Actividad
     - Bloque de consolidación: referencias, navegación, diagramas, duplicaciones, dependencias obsoletas, herramientas y autoridades
     - Arquitectura documental
     - ``SATISFIED``
     - Navegación (237 de 237), diagramas (DN-08), sin duplicados Markdown/RST, I2 retirado, MyST evaluado y autoridades actualizadas (``d1e0363``: estrategia, inventario y modelo de verificación); menciones ``.md`` convertidas (I130-87, ``44ae128``); registro de ejecuciones y plan de continuidad completados en el commit de evidencia
     - —
   * - I130-137
     - 1.3.0, §137
     - Actividad
     - Bloque de cualificación: gates, pruebas, construcción, clon limpio, auditoría independiente, correcciones y reauditoría
     - Condiciones de cierre
     - ``SATISFIED``
     - Gates, pruebas y construcción (:download:`closure-1-3-0-checks.json <../quality/experiments/closure-1-3-0-checks.json>`), clon limpio (I130-125), auditoría integral y su reverificación con correcciones (I130-129, I130-130; registro de ejecuciones, §9 y §9.1)
     - —
   * - I130-138
     - 1.3.0, §138
     - Actividad
     - Bloque de publicación: integración en ``develop``, publicación, verificación remota, cierre seguro de ramas, registro de ejecuciones y plan de continuidad
     - Publicación
     - ``SATISFIED``
     - ``develop`` = ``origin/develop`` = ``7f88cfdcdd215ee52584a939ca06ea932e07f90c``: avance rápido desde ``b257475`` (70 commits), ``pre-push`` con las siete verificaciones en código 0 antes del envío; ``main`` = ``2409ffe`` sin cambios; comprobado al empezar la 1.4.0 con ``git fetch`` y ``git rev-parse``; ramas de agentes y rama de trabajo cerradas en local, nunca publicadas; las cuatro ramas remotas integradas siguen existiendo (HTTP 403, H-37)
     - —
   * - I130-146
     - 1.3.0, §146
     - Entregable
     - Los veintidós productos de trabajo del §146 en sus autoridades
     - Condiciones de cierre
     - ``SATISFIED``
     - 1 a 16 en las autoridades citadas por I130-31, I130-36 a I130-49, I130-57 a I130-62, I130-70 a I130-98 y I130-122; 17 obligaciones reconciliadas (I130-104 a I130-107); 18 auditoría independiente (I130-129, I130-130); 19 evidencia de pruebas final (I130-125, I130-126); 20 publicación (I130-138); 21 :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.3.0; 22 :doc:`plan de continuidad </project-management/continuity-plan>`, §12
     - —
   * - I130-147
     - 1.3.0, §147
     - Entregable
     - Métricas documentales reales (inicial, final, verificada, pendiente) con las diferencias explicadas y sin porcentajes de poblaciones incompatibles
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta de cierre de la 1.3.0 se entregó en la conversación del Responsable el 2026-11-28 (declarado)
     - Evidencia no localizada: no versionada por diseño; la respuesta de cierre no se convierte en documento (1.3.0, §152); su contenido no consta en una autoridad del repositorio. Los datos de cada tabla son recuperables de las autoridades y registros en ``7f88cfd`` (``closure-1-3-0-checks.json``, ``closure-1-3-0-clean-clone.json``)
   * - I130-148
     - 1.3.0, §148
     - Entregable
     - Métricas de preservación semántica antes y después
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta de cierre de la 1.3.0 se entregó en la conversación del Responsable el 2026-11-28 (declarado)
     - Evidencia no localizada: no versionada por diseño; la respuesta de cierre no se convierte en documento (1.3.0, §152); su contenido no consta en una autoridad del repositorio. Los datos de cada tabla son recuperables de las autoridades y registros en ``7f88cfd`` (``closure-1-3-0-checks.json``, ``closure-1-3-0-clean-clone.json``)
   * - I130-149
     - 1.3.0, §149
     - Entregable
     - Métricas de agentes con la información realmente disponible
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta de cierre de la 1.3.0 se entregó en la conversación del Responsable el 2026-11-28 (declarado)
     - Evidencia no localizada: no versionada por diseño; la respuesta de cierre no se convierte en documento (1.3.0, §152); su contenido no consta en una autoridad del repositorio. Los datos de cada tabla son recuperables de las autoridades y registros en ``7f88cfd`` (``closure-1-3-0-checks.json``, ``closure-1-3-0-clean-clone.json``)
   * - I130-150
     - 1.3.0, §150
     - Entregable
     - Métricas de reutilización recuperadas con los mecanismos existentes
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta de cierre de la 1.3.0 se entregó en la conversación del Responsable el 2026-11-28 (declarado)
     - Evidencia no localizada: no versionada por diseño; la respuesta de cierre no se convierte en documento (1.3.0, §152); su contenido no consta en una autoridad del repositorio. Los datos de cada tabla son recuperables de las autoridades y registros en ``7f88cfd`` (``closure-1-3-0-checks.json``, ``closure-1-3-0-clean-clone.json``)
   * - I130-151
     - 1.3.0, §151
     - Entregable
     - Resultados de pruebas por población con el clon limpio, diferenciando infraestructura y funcionales
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta de cierre de la 1.3.0 se entregó en la conversación del Responsable el 2026-11-28 (declarado)
     - Evidencia no localizada: no versionada por diseño; la respuesta de cierre no se convierte en documento (1.3.0, §152); su contenido no consta en una autoridad del repositorio. Los datos de cada tabla son recuperables de las autoridades y registros en ``7f88cfd`` (``closure-1-3-0-checks.json``, ``closure-1-3-0-clean-clone.json``)
   * - I130-152
     - 1.3.0, §152
     - Entregable
     - Respuesta final con los resultados de repositorio, agentes, referencias, documentación, diagramas, calidad y continuidad, sin un documento versionado adicional
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta de cierre de la 1.3.0 se entregó en la conversación del Responsable el 2026-11-28 (declarado)
     - Evidencia no localizada: no versionada por diseño; la respuesta de cierre no se convierte en documento (1.3.0, §152); su contenido no consta en una autoridad del repositorio. Los datos de cada tabla son recuperables de las autoridades y registros en ``7f88cfd`` (``closure-1-3-0-checks.json``, ``closure-1-3-0-clean-clone.json``)
   * - I130-153
     - 1.3.0, §153
     - Entregable
     - Responder las veinticinco preguntas con evidencia o limitación explícita
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta de cierre de la 1.3.0 se entregó en la conversación del Responsable el 2026-11-28 (declarado)
     - Evidencia no localizada: no versionada por diseño; la respuesta de cierre no se convierte en documento (1.3.0, §152); su contenido no consta en una autoridad del repositorio. Los datos de cada tabla son recuperables de las autoridades y registros en ``7f88cfd`` (``closure-1-3-0-checks.json``, ``closure-1-3-0-clean-clone.json``)
   * - I130-154
     - 1.3.0, §154
     - Criterio
     - Veredicto de ejecución reconciliado con el modelo existente, sin vocabularios nuevos ni ``COMPLETED_WITH_GAPS`` para ocultar obligaciones corregibles
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta de cierre de la 1.3.0 se entregó en la conversación del Responsable el 2026-11-28 (declarado)
     - Evidencia no localizada: no versionada por diseño; la respuesta de cierre no se convierte en documento (1.3.0, §152); su contenido no consta en una autoridad del repositorio. Los datos de cada tabla son recuperables de las autoridades y registros en ``7f88cfd`` (``closure-1-3-0-checks.json``, ``closure-1-3-0-clean-clone.json``)
   * - I130-155
     - 1.3.0, §155
     - Criterio
     - Informar el estado objetivo con estados reales, sin declarar lo no demostrado
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta de cierre de la 1.3.0 se entregó en la conversación del Responsable el 2026-11-28 (declarado)
     - Evidencia no localizada: no versionada por diseño; la respuesta de cierre no se convierte en documento (1.3.0, §152); su contenido no consta en una autoridad del repositorio. Los datos de cada tabla son recuperables de las autoridades y registros en ``7f88cfd`` (``closure-1-3-0-checks.json``, ``closure-1-3-0-clean-clone.json``)
   * - I130-156
     - 1.3.0, §156
     - Restricción
     - No iniciar el análisis del negocio y del dominio durante la 1.3.0; la reorganización debe facilitarlo
     - Propósito y restricciones
     - ``SATISFIED``
     - Ningún producto de análisis nuevo en ``git diff b257475 d1e0363`` (los ``.rst`` añadidos son conversiones con contenido ``EQUIVALENT``); poblaciones de requisitos iguales. Evaluada sobre ``d1e0363``; se recomprueba en la configuración publicada (I130-126).
     - —
   * - I130-157a
     - 1.3.0, §157
     - Obligación
     - Determinar si existen condiciones suficientes para iniciar la 1.4.0
     - Planificación
     - ``SATISFIED``
     - :doc:`Plan de continuidad </project-management/continuity-plan>`, §12.3: condiciones suficientes una vez publicada la ejecución, con las plantillas de requisito de negocio y de stakeholder como parcial no bloqueante; contrastada por la reverificación independiente (registro de ejecuciones, §9.1, RQA130-08). No se inicia la 1.4.0
     - —
   * - I130-157b
     - 1.3.0, §157
     - Restricción
     - No iniciar la 1.4.0
     - Planificación
     - ``SATISFIED``
     - Sin ramas, commits ni autoridades de la 1.4.0 en ``b257475..d1e0363``. Evaluada sobre ``d1e0363``; se recomprueba en la configuración publicada (I130-126).
     - —

   * - I140-02
     - 1.4.0, §2; reiterada con cambio de alcance en §20 y §175
     - Restricción
     - No convertir la gestión, la documentación, la verificación ni la coordinación de agentes en objetivos propios ni crecer en infraestructura administrativa para verificar otros mecanismos administrativos
     - Propósito y restricciones
     - ``SATISFIED``
     - ``git diff --name-status 7f88cfd 261d966``: los documentos añadidos son productos de análisis (:doc:`análisis estratégico </business/strategy-analysis>`, :doc:`interesados y necesidades </business/stakeholders-and-needs>`, :doc:`diccionario del dominio </analysis/domain-dictionary>`, :doc:`requisitos de stakeholder </requirements/stakeholder-requirements>`), dos ADR y el inventario del predecesor convertido; ningún verificador ni matriz nueva; en ``tools/`` solo se añade el experimento E5 de literales técnicos (§131) y se retiran D8 y D9; las siete verificaciones siguen siendo siete. Las filas I140 agrupan los apartados reiterados o de contexto (§4.1). Evaluada sobre ``261d966``; se recomprueba en la configuración publicada (I140-195).
     - —
   * - I140-06
     - 1.4.0, §6
     - Restricción
     - Durante la 1.4.0: sin E3, capacidades nuevas, móviles, interfaces gráficas, frameworks, motores multimedia o modelos de IA definitivos, arquitectura futura, rediseño de concurrencia o persistencia, esquemas de datos, administrador de modelos, motor de workflows, plataforma de agentes, otro Thyrox, Consumer de Thyrox, ``.ehangor/``, campaña de Windows, cambios comerciales, aprobaciones en nombre del Responsable, renumeraciones, reconciliación semántica de FR ni 1.5.0
     - Propósito y restricciones
     - ``SATISFIED``
     - ``git diff --stat 7f88cfd 261d966 -- ehangor``: solo ``composition_root.py``, ``file_system_ffmpeg_locator.py`` y ``managed_build.py``, la resolución de FFmpeg autorizada (§6, último párrafo, y §142); sin ``.ehangor/``; verificador de requisitos sobre ``261d966``: 43 UC, 41 flujos básicos, 396 alternativos y de excepción, 213 pasos, 133 FR, 137 criterios, 55 BR, 76 SUP, 28 D y 42 R, como en ``7f88cfd``; registro de decisiones sin cambios; los objetivos, BReq y StReq nuevos o revisados siguen candidatos. Sin ramas ni commits de la 1.5.0. Evaluada sobre ``261d966``; se recomprueba en la configuración publicada (I140-195).
     - —
   * - I140-08a
     - 1.4.0, §8
     - Restricción
     - No solicitar autorizaciones intermedias para actividades ordinarias comprendidas en la instrucción
     - Propósito y restricciones
     - ``NOT_VERIFIED``
     - Indicio, no prueba: ninguna autoridad de ``261d966`` ni ningún archivo de hallazgos registra una solicitud de autorización de la 1.4.0
     - Evidencia insuficiente: la conducta no deja rastro en el repositorio ni en Git
   * - I140-08b
     - 1.4.0, §8; reiterada con cambio de alcance en §31
     - Obligación
     - Diferenciar decisión técnica delegada, metodológica, propuesta funcional, decisión comercial, aprobación reservada, restricción del entorno y bloqueo, e individualizar las decisiones pendientes sin paralizar lo independiente
     - Gobernanza
     - ``SATISFIED``
     - :doc:`modelo de negocio </business/business-model-and-case>`, §4.1 (qué requiere autoridad expresa, ``9441885``) y §4.2; :doc:`visión </product/vision>`, §14 (clase de cada afirmación); D-25 a D-28 siguen pendientes y los frentes de negocio, dominio y requisitos avanzaron en paralelo desde ``0f844b6``
     - —
   * - I140-08c
     - 1.4.0, §8; reiterada en §191 y §233
     - Restricción
     - No finalizar mientras existan actividades autorizadas, necesarias y ejecutables
     - Condiciones de cierre
     - ``SATISFIED``
     - En la configuración publicada (``37c76d4``) las únicas obligaciones I140 no satisfechas eran la publicación y el cierre de rama (posteriores al commit) y las que se cumplen con la respuesta de cierre; lo demás es diferido (1.4.0, §6), bloqueado con evidencia (I140-147b, H-37, DN-09) o decisión del Responsable (plan de continuidad, §13.1)
     - —
   * - I140-09
     - 1.4.0, §9
     - Actividad
     - Comprobar los valores reales de la línea base histórica sin asumir que siguen siendo los HEAD vigentes
     - Gestión de configuración
     - ``SATISFIED``
     - ``git rev-parse`` (2026-11-28): ``main`` = ``origin/main`` = ``2409ffe``; ``develop`` = ``origin/develop`` = ``7f88cfd``, iguales a la referencia; ``7f88cfd`` es antecesor de la rama de trabajo (``git merge-base --is-ancestor``)
     - —
   * - I140-10
     - 1.4.0, §10
     - Actividad
     - Identificar el estado inicial (remoto, ramas, árbol, índice, stashes, worktrees, hooks, configuración, evidencia y continuidad) sin descartar trabajo y crear la rama descriptiva desde ``develop``
     - Gestión de configuración
     - ``SATISFIED``
     - :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.0, «Configuración inicial» (remoto, ramas permanentes y remotas, árbol, *stash*, *worktrees*, hooks) y :doc:`registro de ramas </project-management/repository-branches>`, §7
     - —
   * - I140-11
     - 1.4.0, §11
     - Actividad
     - Comprobar las poblaciones históricas sin usarlas como objetivos y justificar las diferencias
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - Sobre ``261d966``: requisitos iguales a la referencia (I140-06); documentos: 185 ``.rst`` y 0 ``.md`` en ``doc/`` (178 y 59 en la referencia: 7 ``.rst`` nuevos y el material de terceros fuera de ``doc/``, :doc:`ADR-0040 </architecture/decisions/adr-0040-reference-material-outside-the-documentation>`); 0 bloques Mermaid y 32 fuentes PlantUML (22 y 0: I140-132, I140-136); pruebas: 1180 recogidas, 1164 satisfactorias y 16 deseleccionadas (1203, 1187 y 16 en la referencia: se retiraron las 36 de D8 y D9 en ``0eed0f5`` y se añadieron, entre otras, las 8 de ubicación de FFmpeg; producto 569 = 561 + 8); obligaciones: 689 más las de la 1.4.0 (§5.1)
     - —
   * - I140-12
     - 1.4.0, §12
     - Obligación
     - Corregir las autoridades que confundan tipos de productos de trabajo, contratos, tipos documentales, representaciones físicas, artefactos interpretados e instancias reales
     - Productos de trabajo
     - ``SATISFIED``
     - Búsqueda de las poblaciones 17 y 48 en ``doc/``: el :doc:`modelo de productos </knowledge-base/methodology/work-product-model>` (§2 y §21, 48 tipos tras la 1.4.0) cuenta tipos de productos y contratos, y el :doc:`inventario de mecanismos </engineering/mechanism-inventory>` (§12.6), los 17 tipos documentales que leen los verificadores; la auditoría metodológica independiente no encontró confusión (:doc:`registro de ejecuciones </project-management/execution-register>`, §10)
     - —
   * - I140-13
     - 1.4.0, §13; reiterada con cambio de alcance en §18 a §22
     - Obligación
     - Recuperar el conocimiento investigado e investigar solo lo necesario (BABOK, PMBOK 8, UML, GRAPPLE, RUP, BPM CBOK, COSMIC, kaupamex-docs), diferenciando fundamento, técnica, metodología, procedimiento, estándar propio, producto, criterio y evidencia, sin atribuir a una referencia decisiones de ehangor ni dimensionar con COSMIC
     - Metodologías
     - ``SATISFIED``
     - :doc:`análisis estratégico </business/strategy-analysis>`, §1 a §6 (``2a3a95b``), con las secciones de BABOK citadas; :doc:`inventario de referencias </knowledge-base/research/reference-inventory>` y correcciones de citas de BABOK en el análisis de requisitos (``e7c96e2``); RUP sin texto fuente en el entorno, declarado; COSMIC sigue ``DEFER`` (:doc:`integración de marcos </knowledge-base/methodology/framework-integration>`, §10) y ningún FR se dimensiona
     - —
   * - I140-14
     - 1.4.0, §14
     - Obligación
     - PMBOK 8: relación necesidad, visión, objetivo, resultado esperado, beneficio y valor, con retroalimentación y sin tratar la cantidad de entregables como éxito
     - Metodologías
     - ``SATISFIED``
     - :doc:`análisis estratégico </business/strategy-analysis>`, §2 (``2a3a95b``); «resultado esperado» para el *outcome* (ambigüedad A-06 del :doc:`modelo conceptual </analysis/domain-model>`)
     - —
   * - I140-15
     - 1.4.0, §15
     - Obligación
     - Aplicar los seis conceptos del BACCM a ehangor, sin definiciones aisladas
     - Metodologías
     - ``SATISFIED``
     - :doc:`análisis estratégico </business/strategy-analysis>`, §1: cambio, necesidad, solución, interesado, valor y contexto aplicados al producto
     - —
   * - I140-16
     - 1.4.0, §16
     - Obligación
     - Análisis estratégico (BABOK 6.1 a 6.4) sin fases rígidas ni estrategia técnica definitiva
     - Metodologías
     - ``SATISFIED``
     - :doc:`análisis estratégico </business/strategy-analysis>`, §3 (estado actual), §4 (estado futuro), §5 (riesgos para el valor) y §6 (estrategia de cambio)
     - —
   * - I140-17
     - 1.4.0, §17; reiterada con cambio de alcance en §41
     - Restricción
     - Distinguir necesidades expresadas e inferidas y fuentes primarias e inferencias; la investigación de referencias no equivale a una entrevista; sin fabricar entrevistas, encuestas, preferencias, estadísticas ni testimonios
     - Negocio y producto
     - ``SATISFIED``
     - :doc:`interesados y necesidades </business/stakeholders-and-needs>`, §1 (fuentes y límites: ninguna necesidad validada por usuarios) y §7 (validación pendiente); estado de validación por necesidad en el §4; búsqueda de entrevistas o encuestas en ``doc/``: ninguna
     - —
   * - I140-23
     - 1.4.0, §23
     - Obligación
     - Integrar los fundamentos en las autoridades existentes sin crear una metodología por referencia ni sustituir el análisis por una clasificación bibliográfica
     - Metodologías
     - ``SATISFIED``
     - Responsabilidad de cada marco en la :doc:`integración de marcos </knowledge-base/methodology/framework-integration>`, §1 y §2 (existente); su aplicación a ehangor en el :doc:`análisis estratégico </business/strategy-analysis>`; ningún documento de metodología nuevo en ``7f88cfd..261d966``
     - —
   * - I140-24
     - 1.4.0, §24
     - Obligación
     - Recuperar y actualizar la visión vigente en su ubicación real, sin una segunda visión ni documentos ``vision-1-4-0``, ``new-vision`` o ``updated-vision``
     - Visión del producto
     - ``SATISFIED``
     - :doc:`visión </product/vision>` 2.0 en ``doc/product/vision.rst`` (``0f844b6``, reconciliada en ``944ffd0``); ``git ls-files`` sin otro documento de visión
     - —
   * - I140-25
     - 1.4.0, §25
     - Actividad
     - Evaluar si la visión permite comprender sus veinte elementos, sin confundir una lista de funcionalidades con una visión
     - Visión del producto
     - ``SATISFIED``
     - :doc:`visión </product/vision>`, §13.1: defectos de la versión 1.7 (texto de la visión 1.0 del predecesor, contradicciones C-1 a C-5) y su corrección; la versión 2.0 trata los veinte elementos en los §1 a §15
     - —
   * - I140-26
     - 1.4.0, §26
     - Obligación
     - Analizar la dirección conceptual autorizada contrastándola, sin convertir capacidades candidatas en requisitos aprobados
     - Visión del producto
     - ``SATISFIED``
     - :doc:`visión </product/vision>`, §1, §8 y §14 (dirección «expresamente autorizada»; capacidades nuevas como propuesta o hipótesis)
     - —
   * - I140-27
     - 1.4.0, §27
     - Obligación
     - Contrastar la propuesta de visión con los antecedentes, preservar las decisiones aprobadas e identificar lo que requiere validación
     - Visión del producto
     - ``SATISFIED``
     - :doc:`visión </product/vision>`, §13.2 (disposición de cada elemento de la propuesta) y §14; decisiones aprobadas conservadas (38 UC, modelo comercial, ADR-0032)
     - —
   * - I140-28
     - 1.4.0, §28; reiterada con cambio de alcance en §29
     - Restricción
     - No imponer en la visión un modelo de organización (proyectos, colecciones, bibliotecas, workspaces, etiquetas, flujos, listas, jerarquías) ni confundir necesidades con abstracciones
     - Visión del producto
     - ``SATISFIED``
     - :doc:`visión </product/vision>`, §9 y principio de evolución 1; la organización se evalúa en el :doc:`modelo conceptual </analysis/domain-model>`, §2.3 (``7c51a1a``)
     - —
   * - I140-30
     - 1.4.0, §30
     - Restricción
     - Mantener en la visión la dirección general, sin catálogos de requisitos, tecnologías, clases, almacenamiento, componentes, interfaces específicas, concurrencia ni persistencia
     - Visión del producto
     - ``SATISFIED``
     - ``grep`` de yt-dlp, ffmpeg, SQLite, Python y deno en la visión: ninguno; catálogo de capacidades y restricciones técnicas retirados a sus autoridades (:doc:`visión </product/vision>`, §13.1)
     - —
   * - I140-31
     - 1.4.0, §31
     - Restricción
     - Diferenciar visión aprobada, dirección autorizada, propuesta, afirmación fundamentada, supuesto, hipótesis, decisión pendiente, contradicción y restricción, sin inventar aprobaciones
     - Visión del producto
     - ``SATISFIED``
     - :doc:`visión </product/vision>`, §14 (clase y fuente de cada afirmación); ninguna aprobación nueva en el registro de decisiones
     - —
   * - I140-32
     - 1.4.0, §32; reiterada con cambio de alcance en §159
     - Obligación
     - Retroalimentar la visión con los hallazgos del análisis (hallazgo, evidencia, parte afectada, propuesta, dependientes) aplicando solo lo autorizado; los agentes no la modifican
     - Visión del producto
     - ``SATISFIED``
     - :doc:`visión </product/vision>`, §13.3 (contradicciones y retroalimentación); los cambios en la visión están solo en commits de la coordinación (``0f844b6``, ``944ffd0``) y los agentes entregaron propuestas en sus hallazgos
     - —
   * - I140-34
     - 1.4.0, §34
     - Actividad
     - Recuperar el conocimiento del producto predecesor con la evidencia existente, sin repetir la sucesión ni reconstruir su repositorio
     - Negocio y producto
     - ``SATISFIED``
     - :doc:`análisis estratégico </business/strategy-analysis>`, §3.2: propósito original, capacidades, limitaciones y razones de la evolución, con la razón de negocio de la sucesión declarada como no documentada
     - —
   * - I140-35
     - 1.4.0, §35
     - Actividad
     - Comprobar las capacidades actuales diferenciando documentada, aprobada, implementada, verificada, parcial, candidata y futura
     - Negocio y producto
     - ``SATISFIED``
     - :doc:`análisis estratégico </business/strategy-analysis>`, §3.1; :doc:`capacidades </analysis/capabilities>`, §2 (estado de cada capacidad, ``a6f6eca``), con la verificación limitada a Linux
     - —
   * - I140-36
     - 1.4.0, §36
     - Actividad
     - Identificar los problemas del estado actual diferenciando observados, inferidos y oportunidades no validadas
     - Negocio y producto
     - ``SATISFIED``
     - :doc:`análisis estratégico </business/strategy-analysis>`, §3.3
     - —
   * - I140-37
     - 1.4.0, §37; reiterada con cambio de alcance en §124
     - Restricción
     - Usar los productos de referencia para comprender necesidades, flujos, terminología y modelos, sin convertir sus funcionalidades en requisitos
     - Investigación externa
     - ``SATISFIED``
     - :doc:`interesados y necesidades </business/stakeholders-and-needs>`, §8 (organización en productos de referencia, leída en código con su commit); :doc:`diccionario del dominio </analysis/domain-dictionary>`, §5; ningún requisito nuevo procede de una referencia
     - —
   * - I140-38
     - 1.4.0, §38
     - Obligación
     - Definir el estado futuro diferenciando resultado esperado, capacidad, solución candidata, decisión técnica e implementación
     - Negocio y producto
     - ``SATISFIED``
     - :doc:`análisis estratégico </business/strategy-analysis>`, §4; :doc:`visión </product/vision>`, §7
     - —
   * - I140-39
     - 1.4.0, §39
     - Entregable
     - Necesidades con identidad, interesado, contexto, problema u oportunidad, situación, resultado deseado, impacto, valor, evidencia, restricciones, supuestos y estado de validación, con los contratos existentes
     - Negocio y producto
     - ``SATISFIED``
     - :doc:`interesados y necesidades </business/stakeholders-and-needs>`, §4: NEED-01 a NEED-12 con el contrato del :doc:`modelo de productos </knowledge-base/methodology/work-product-model>`, §12.2
     - —
   * - I140-40
     - 1.4.0, §40
     - Obligación
     - Diferenciar problema, necesidad no satisfecha y oportunidades de mejora, comerciales y tecnológicas, con el valor que las justificaría
     - Negocio y producto
     - ``SATISFIED``
     - :doc:`interesados y necesidades </business/stakeholders-and-needs>`, §5: OPP-01 a OPP-05
     - —
   * - I140-42
     - 1.4.0, §42
     - Obligación
     - Tratar la incertidumbre: hipótesis, procedencia, información que la validaría, impacto y estado, sin usarla como requisito
     - Negocio y producto
     - ``SATISFIED``
     - :doc:`análisis estratégico </business/strategy-analysis>`, §7 (U-01 a U-05); :doc:`interesados y necesidades </business/stakeholders-and-needs>`, §7
     - —
   * - I140-43
     - 1.4.0, §43
     - Obligación
     - Reconciliar los objetivos del negocio con la visión con necesidad, resultado, beneficiados, valor, criterios, dependencias, riesgos, restricciones, autoridad y estado
     - Negocio y producto
     - ``SATISFIED``
     - :doc:`objetivos </business/business-objectives>`, §3 (``c410deb``): OBJ-01 a OBJ-05, todos candidatos (§7)
     - —
   * - I140-44
     - 1.4.0, §44
     - Restricción
     - Diferenciar objetivos del negocio, del usuario, del producto, de calidad, de gestión, de ingeniería y de implementación, sin presentar RST, verificadores o PlantUML como objetivos del negocio
     - Negocio y producto
     - ``SATISFIED``
     - :doc:`objetivos </business/business-objectives>`, §2
     - —
   * - I140-45
     - 1.4.0, §45
     - Obligación
     - Relacionar objetivo, capacidad, resultado esperado, beneficio, interesado y valor, con las condiciones de materialización
     - Negocio y producto
     - ``SATISFIED``
     - :doc:`objetivos </business/business-objectives>`, §4
     - —
   * - I140-46
     - 1.4.0, §46
     - Restricción
     - Criterios de evaluación sin valores objetivo, porcentajes ni métricas comerciales inventadas; sin línea base, pendientes de cualificación
     - Negocio y producto
     - ``SATISFIED``
     - :doc:`objetivos </business/business-objectives>`, §5
     - —
   * - I140-47
     - 1.4.0, §47
     - Obligación
     - Actualizar la propuesta de valor distinguiendo necesidad, interesado, resultado, beneficio, alternativas, diferenciación, restricciones, evidencia e hipótesis
     - Negocio y producto
     - ``SATISFIED``
     - :doc:`modelo de negocio </business/business-model-and-case>`, §2.1 (``c410deb``)
     - —
   * - I140-48
     - 1.4.0, §48
     - Obligación
     - Reconciliar el modelo de negocio existente sin crear otro
     - Modelo comercial
     - ``SATISFIED``
     - :doc:`modelo de negocio </business/business-model-and-case>` versión 2.1 (``c410deb``, ``9441885``): reconciliación declarada en su cabecera
     - —
   * - I140-49
     - 1.4.0, §49
     - Restricción
     - Preservar las decisiones comerciales aprobadas (15 días, sin publicidad en el periodo, Android, iOS, modalidades, Windows sin publicidad, datos del usuario)
     - Modelo comercial
     - ``SATISFIED``
     - :doc:`modelo de negocio </business/business-model-and-case>`, §3 conservado literalmente (cabecera); BR-54 sin cambios (verificador de requisitos)
     - —
   * - I140-50
     - 1.4.0, §50
     - Restricción
     - Analizar D-25 a D-28 con sus identidades, sin inventar precio, suscripción, licenciamiento ni monetización, identificando lo que requiere autoridad
     - Modelo comercial
     - ``SATISFIED``
     - :doc:`modelo de negocio </business/business-model-and-case>`, §4 y §4.1 (``9441885``); D-25 a D-28 siguen «Pendiente» en el registro de decisiones
     - —
   * - I140-51
     - 1.4.0, §51
     - Obligación
     - Diferenciar decisión comercial, regla, restricción, capacidad, requisito, mecanismo e implementación sin diseñar mecanismos de suscripción, publicidad o licenciamiento
     - Modelo comercial
     - ``SATISFIED``
     - :doc:`modelo de negocio </business/business-model-and-case>`, §4.2
     - —
   * - I140-52
     - 1.4.0, §52
     - Obligación
     - Analizar las alternativas comerciales y de producto preservando la decisión pendiente, sin elegir por semejanza
     - Modelo comercial
     - ``SATISFIED``
     - :doc:`modelo de negocio </business/business-model-and-case>`, §4.3
     - —
   * - I140-53
     - 1.4.0, §53; reiterada con cambio de alcance en §54
     - Entregable
     - Interesados relevantes, sin limitarlos a quienes usan la aplicación ni crear interesados ficticios, con el contrato de interesado
     - Negocio y producto
     - ``SATISFIED``
     - :doc:`interesados y necesidades </business/stakeholders-and-needs>`, §2: SH-01 a SH-08 con responsabilidad e interés, necesidades, influencia, restricciones y relaciones, evidencia y validación (SH-07 hipótesis, SH-08 candidato); expectativas, resultados y valor por sus necesidades (§4) y en la :doc:`visión </product/vision>`, §4
     - —
   * - I140-55
     - 1.4.0, §55
     - Restricción
     - Diferenciar segmento, perfil, rol, interesado, actor, usuario concreto e hipótesis de uso, sin perfiles demográficos ficticios
     - Negocio y producto
     - ``SATISFIED``
     - :doc:`interesados y necesidades </business/stakeholders-and-needs>`, §3: perfiles P-A a P-E como hipótesis o declaraciones
     - —
   * - I140-56
     - 1.4.0, §56
     - Obligación
     - Identificar los actores diferenciando interesado, actor, rol, sistema, servicio y entidad, sin convertir componentes técnicos en actores
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`actores </analysis/actors>`, §3 y §4 (``66018fc``)
     - —
   * - I140-57
     - 1.4.0, §57
     - Obligación
     - Relacionar interesado, necesidad, objetivo, resultado, beneficio, capacidad y requisito de stakeholder con justificación semántica
     - Negocio y producto
     - ``SATISFIED``
     - :doc:`interesados y necesidades </business/stakeholders-and-needs>`, §6 (relaciones; ajustada en ``5dc917c`` y ``944ffd0``)
     - —
   * - I140-58
     - 1.4.0, §58; reiterada con cambio de alcance en §62
     - Entregable
     - Modelo de contexto comprensible sin la estructura interna (entorno, entidades, participantes, interacciones, recursos, restricciones, dependencias y límites)
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`contexto del sistema </analysis/system-context>`, §1 a §3 y §7, con diagrama PlantUML ``system-context-overview`` (``66018fc``)
     - —
   * - I140-59
     - 1.4.0, §59
     - Obligación
     - Establecer el alcance diferenciando actual, aprobado, candidato, futuro, fuera de alcance e investigación pendiente, sin incorporar todo lo de las referencias
     - Negocio y producto
     - ``SATISFIED``
     - :doc:`contexto del sistema </analysis/system-context>`, §4; :doc:`visión </product/vision>`, §8 y §9
     - —
   * - I140-60
     - 1.4.0, §60
     - Obligación
     - Determinar las responsabilidades de ehangor, del usuario, del sistema, de servicios, fuentes, herramientas y recursos externos
     - Negocio y producto
     - ``SATISFIED``
     - :doc:`contexto del sistema </analysis/system-context>`, §5
     - —
   * - I140-61
     - 1.4.0, §61
     - Obligación
     - Preservar la dirección multiplataforma e investigar las diferencias de contexto sin elegir frameworks ni suponer interfaces idénticas
     - Negocio y producto
     - ``SATISFIED``
     - :doc:`contexto del sistema </analysis/system-context>`, §6; :doc:`interesados y necesidades </business/stakeholders-and-needs>`, §3
     - —
   * - I140-63
     - 1.4.0, §63
     - Obligación
     - Identificar los procesos relevantes sin suponer que toda actividad es un proceso independiente
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`procesos </analysis/processes>`, §1: P1 a P6 y subprocesos P5.1 a P5.3 (``62dd5c0``)
     - —
   * - I140-64
     - 1.4.0, §64; reiterada con cambio de alcance en §21
     - Restricción
     - Diferenciar proceso de negocio, proceso del usuario, comportamiento del producto y proceso técnico, sin diseñar procesos técnicos futuros
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`procesos </analysis/processes>`, §1.1 (niveles de análisis) y columna de nivel del catálogo
     - —
   * - I140-65
     - 1.4.0, §65
     - Entregable
     - Contrato de cada proceso (propósito, inicio, participantes, entradas, actividades, decisiones, salidas, resultados, valor, terminación, excepciones, dependencias, evidencia, relaciones)
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`procesos </analysis/processes>`, §2 (``62dd5c0``)
     - —
   * - I140-67
     - 1.4.0, §67
     - Restricción
     - Investigar escenarios representativos sin convertirlos en casos de uso ni requisitos
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`procesos </analysis/processes>`, §5: ES-01 a ES-08, declarados no UC
     - —
   * - I140-69
     - 1.4.0, §69
     - Obligación
     - Recuperar las capacidades históricas sin suponer su aprobación y descubrir otras con evidencia
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`capacidades </analysis/capabilities>`, §1 (C01 a C19, C19 candidata nueva; ``a6f6eca``)
     - —
   * - I140-70
     - 1.4.0, §70
     - Obligación
     - Clasificar cada capacidad (propósito, necesidad, interesado, objetivo, resultado, alcance, dependencias, restricciones, valor, estados, autoridad, evidencia) sin confundir candidata, aprobada, implementada y verificada
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`capacidades </analysis/capabilities>`, §2 y §3
     - —
   * - I140-71
     - 1.4.0, §71
     - Restricción
     - Investigar la jerarquía de capacidades sin jerarquías artificiales
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`capacidades </analysis/capabilities>`, §4 (C09 y C10 transversales; C16.1 a C16.8)
     - —
   * - I140-72
     - 1.4.0, §72; reiterada con cambio de alcance en §73
     - Restricción
     - Analizar la IA como capacidad habilitadora y el procesamiento local de forma conceptual, diferenciando resultado y mecanismo, sin elegir formatos, motores, serving, modelos, scheduling ni GPU
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`capacidades </analysis/capabilities>`, §5 (IA como capacidad habilitadora) y C16.7; :doc:`análisis estratégico </business/strategy-analysis>`, U-04; ninguna tecnología de inferencia elegida
     - —
   * - I140-74
     - 1.4.0, §74
     - Restricción
     - Relacionar visión y capacidades con los horizontes vigentes e identificar contradicciones, sin replanificar E3 ni convertir horizontes en restricciones de la visión
     - Planificación
     - ``SATISFIED``
     - :doc:`hoja de ruta </product/product-roadmap>`, §2 y §7.1 (``e48d452``); plan de E3 sin cambios de alcance
     - —
   * - I140-76
     - 1.4.0, §76
     - Restricción
     - Descubrir conceptos desde las fuentes del análisis sin inferirlos de sustantivos ni copiar clases, tablas o directorios
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`modelo conceptual </analysis/domain-model>`, §1 (método y fuentes) y §8 (comparación con el código) (``7c51a1a``)
     - —
   * - I140-77
     - 1.4.0, §77
     - Actividad
     - Evaluar los conceptos candidatos sin tratarlos como modelo obligatorio ni conservar un término por estar en el código
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`modelo conceptual </analysis/domain-model>`, §2.2 (los 17 candidatos) y §2.4
     - —
   * - I140-78
     - 1.4.0, §78; reiterada con cambio de alcance en §79
     - Restricción
     - Tratar Project y Collection como candidatos y evaluar las alternativas de organización con ejemplos y contraejemplos, sin elegir por familiaridad
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`modelo conceptual </analysis/domain-model>`, §2.3 (escenarios E1 a E9 frente a los candidatos)
     - —
   * - I140-80
     - 1.4.0, §80
     - Entregable
     - Contrato de cada concepto relevante, sin definirlo por su representación técnica
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`modelo conceptual </analysis/domain-model>`, §4: DC-01 a DC-25
     - —
   * - I140-81
     - 1.4.0, §81
     - Restricción
     - Identificar sinónimos, polisemias, ambigüedades y términos heredados o técnicos, sin tratar como sinónimos Job, Task, Execution, Attempt, Process y Workflow ni Media, Content, Asset, Resource, Artifact y Result
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`modelo conceptual </analysis/domain-model>`, §3 (A-01 a A-15); :doc:`diccionario del dominio </analysis/domain-dictionary>`, §4
     - —
   * - I140-82
     - 1.4.0, §82; reiterada con cambio de alcance en §83
     - Restricción
     - Relaciones conceptuales con significado y cardinalidades solo con conocimiento suficiente (conocida, inferida, candidata o pendiente)
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`modelo conceptual </analysis/domain-model>`, §5: 33 relaciones (18 conocidas, 9 inferidas, 6 candidatas; 9 con cardinalidad pendiente según el §10 del modelo, donde esta fila decía 8). En la 1.4.1 (``bd2ac76``), 39 relaciones: RC-35 a RC-40 candidatas, sin cambiar la clase de ninguna existente, y 10 cardinalidades pendientes
     - —
   * - I140-84
     - 1.4.0, §84
     - Obligación
     - Identificar invariantes con necesidad conceptual, sin convertir la implementación en invariante
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`modelo conceptual </analysis/domain-model>`, §6: IN-01 a IN-13
     - —
   * - I140-85
     - 1.4.0, §85
     - Restricción
     - Comparar el modelo conceptual con el código sin modificar el código y conservando las diferencias
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`modelo conceptual </analysis/domain-model>`, §8; ``git diff 7f88cfd 261d966 -- ehangor``: solo FFmpeg (I140-06)
     - —
   * - I140-87
     - 1.4.0, §87
     - Restricción
     - Vistas coherentes que compartan identidades, sin un diagrama ilegible ni contextos delimitados como decisión técnica
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`modelo conceptual </analysis/domain-model>`, §7: tres vistas PlantUML
     - —
   * - I140-88
     - 1.4.0, §88
     - Obligación
     - Establecer la responsabilidad del diccionario del dominio diferenciándolo de glosarios técnicos y metodológicos, definiciones normativas, clases e identificadores
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`diccionario del dominio </analysis/domain-dictionary>`, §1 (``e14dba5``); vocabulario de diseño con remisión al diccionario (``fa4b347``)
     - —
   * - I140-89
     - 1.4.0, §89; reiterada con cambio de alcance en §90
     - Restricción
     - Definiciones distintivas, no circulares ni dependientes de ejemplos o tecnologías, con el identificador en inglés y su significado en español técnico
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`diccionario del dominio </analysis/domain-dictionary>`, §2 (reglas de redacción y de correspondencia) y §3
     - —
   * - I140-91
     - 1.4.0, §91
     - Restricción
     - Comprobar la coherencia terminológica entre visión, objetivos, procesos, capacidades, modelo, diccionario, estados, UC, reglas y requisitos sin modificar requisitos en silencio
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`diccionario del dominio </analysis/domain-dictionary>`, §6 (DV-01 a DV-15, con propuestas para cada autoridad); requisitos sin cambios por divergencia terminológica
     - —
   * - I140-92
     - 1.4.0, §92
     - Restricción
     - Identificar los conceptos cuyo comportamiento requiere ciclo de vida, sin imponer estados a todas las entidades
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`comportamiento </analysis/behavior-models>`, §1.1 (``e381ff7``)
     - —
   * - I140-93
     - 1.4.0, §93
     - Restricción
     - Diferenciar estados del dominio, de actividad, de ejecución, de aprobación, de implementación, comerciales y técnicos
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`comportamiento </analysis/behavior-models>`, §1.2
     - —
   * - I140-94
     - 1.4.0, §94
     - Restricción
     - Identificar sucesos significativos diferenciando sus clases, sin introducir una arquitectura dirigida por eventos
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`comportamiento </analysis/behavior-models>`, §2.1 (siete clases de sucesos)
     - —
   * - I140-95
     - 1.4.0, §95
     - Restricción
     - Transiciones con origen, suceso, condición, resultado, destino, restricciones, excepciones y evidencia, sin inventar estados
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`comportamiento </analysis/behavior-models>`, §1.3 a §1.6 (T-01 a T-16, RT-01 a RT-09, QT-01 a QT-03, CT-01 a CT-03; las inferidas, marcadas)
     - —
   * - I140-97
     - 1.4.0, §97
     - Restricción
     - Modelar las interacciones relevantes con abstracción de análisis, sin secuencias de clases de implementación
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`comportamiento </analysis/behavior-models>`, §2.2 (tres interacciones de análisis) y §2.3 (brecha G-04 registrada)
     - —
   * - I140-99
     - 1.4.0, §99
     - Actividad
     - Recuperar las 55 BR y determinar por regla identidad, significado, autoridad, procedencia, necesidad, alcance, condiciones, excepciones, relaciones, estado y evidencia
     - Jerarquía de requisitos
     - ``SATISFIED``
     - :doc:`reglas de negocio </requirements/business-rules>`, §6.1 y §6.2 (``96327f5``)
     - —
   * - I140-100
     - 1.4.0, §100
     - Restricción
     - Reconciliar la clasificación de las reglas con sus fundamentos sin cambiar categorías mecánicamente
     - Jerarquía de requisitos
     - ``SATISFIED``
     - :doc:`clasificación de requisitos </requirements/requirements-classification>`, §5 (``96327f5``); ninguna regla reclasificada
     - —
   * - I140-101
     - 1.4.0, §101
     - Restricción
     - Preservar la identidad de las BR, evaluar los refinamientos con su autoridad y no renumerarlas
     - Jerarquía de requisitos
     - ``SATISFIED``
     - :doc:`reglas de negocio </requirements/business-rules>`, §6.3 (tratamiento de identidad de cada hallazgo); 55 BR con los mismos identificadores (verificador de requisitos)
     - —
   * - I140-102
     - 1.4.0, §102
     - Obligación
     - Relacionar las reglas con conceptos, relaciones, estados, invariantes, procesos, necesidades, objetivos y requisitos, sin exigir un FR por regla
     - Jerarquía de requisitos
     - ``SATISFIED``
     - :doc:`reglas de negocio </requirements/business-rules>`, §6.4
     - —
   * - I140-103
     - 1.4.0, §103
     - Restricción
     - Identificar reglas que mezclan responsabilidades, describen soluciones, carecen de autoridad o contradicen la visión u otras reglas, preservando identidad y procedencia y manteniendo como propuestas los cambios funcionales
     - Jerarquía de requisitos
     - ``SATISFIED``
     - :doc:`reglas de negocio </requirements/business-rules>`, §6.3: BRF-01 a BRF-12 como propuestas (BRF-11 y BRF-12 en ``2a49603``)
     - —
   * - I140-104
     - 1.4.0, §104; reiterada con cambio de alcance en §105
     - Obligación
     - Reconciliar los BReq con visión, necesidades, objetivos, propuesta de valor, estado futuro, alcance y resultados con el contrato existente, sin confundirlos con objetivos, funcionalidades, reglas, tareas, soluciones o criterios
     - Jerarquía de requisitos
     - ``SATISFIED``
     - :doc:`requisitos de negocio </requirements/business-requirements>`, §4 (``d0883fb``): contrato aplicado a BReq-01 a BReq-07, diagnóstico y necesidades sin BReq
     - —
   * - I140-106
     - 1.4.0, §106
     - Entregable
     - Catálogo de requisitos de stakeholder desde interesados, necesidades, contextos, resultados, restricciones y evidencia, sin requisitos para completar el modelo ni solicitudes inventadas
     - Jerarquía de requisitos
     - ``SATISFIED``
     - :doc:`requisitos de stakeholder </requirements/stakeholder-requirements>` (``e03fb43``): StReq-01 a StReq-06 y StReq-08, candidatos, de SH-01; StReq-07 no se crea, con motivo
     - —
   * - I140-107
     - 1.4.0, §107
     - Actividad
     - Cualificar el contrato de requisito de stakeholder con la población real, diferenciando contrato, definición, ejemplo, aplicación, validación y aprobación, sin dependencias circulares
     - Productos de trabajo
     - ``SATISFIED``
     - :doc:`modelo de productos </knowledge-base/methodology/work-product-model>`, §12.3 (tabla de cualificación y nota de no circularidad) y §27.3, resuelta por la 1.4.0, §106 (``e03fb43``)
     - —
   * - I140-108
     - 1.4.0, §108
     - Restricción
     - Preservar los estados de aprobación y dar a lo nuevo su procedencia, estado y autoridad, sin aprobar un requisito por estar elaborado y verificado
     - Jerarquía de requisitos
     - ``SATISFIED``
     - BReq y StReq candidatos (:doc:`requisitos de negocio </requirements/business-requirements>`, §4.2; :doc:`requisitos de stakeholder </requirements/stakeholder-requirements>`, §5); estados de UC, BR, FR, SUP y D sin cambios (verificador de requisitos)
     - —
   * - I140-109
     - 1.4.0, §109
     - Restricción
     - Preservar los 133 FR y comprender sus dependencias y contradicciones, sin reconciliación semántica, renumeración ni declarar su cualificación
     - Derivación de FR
     - ``SATISFIED``
     - :doc:`trazabilidad </requirements/traceability>`, §11.2 (``63463e1``): seis grupos de FR, catálogo «no cualificado»; 133 FR sin renumerar; FR-01.6 regenerado solo por la ubicación de FFmpeg (``b85271c``)
     - —
   * - I140-110
     - 1.4.0, §110
     - Restricción
     - Preservar los UC, sus flujos, identidades y estados e identificar alineación, insuficiencias y dependencias, sin UC canónicos nuevos
     - Casos de uso y flujos
     - ``SATISFIED``
     - :doc:`trazabilidad </requirements/traceability>`, §11.1 y §11.4; 43 UC y 437 flujos (verificador de requisitos)
     - —
   * - I140-112
     - 1.4.0, §112; reiterada con cambio de alcance en §113
     - Obligación
     - Relaciones prioritarias con origen, destino, significado, dirección, justificación, evidencia y estado, reutilizando las relaciones semánticas y sin relaciones por coincidencia textual
     - Trazabilidad
     - ``SATISFIED``
     - :doc:`trazabilidad </requirements/traceability>`, §8 (``713059e``, reconciliada en ``055a07a`` tras la auditoría QA140-01): las trece relaciones por tipo con origen, destino, significado, dirección, justificación, evidencia y estado; «Capacidades y procesos» y «Procesos y conceptos» declaradas por :doc:`procesos </analysis/processes>`, §2, y los contratos de concepto
     - —
   * - I140-114
     - 1.4.0, §114
     - Obligación
     - Identificar la cobertura (objetivos, necesidades, capacidades, conceptos, reglas, requisitos y relaciones sin justificación) sin rellenarla con información ficticia
     - Trazabilidad
     - ``SATISFIED``
     - :doc:`trazabilidad </requirements/traceability>`, §9
     - —
   * - I140-115
     - 1.4.0, §115
     - Restricción
     - Preservar la información necesaria para la reconciliación semántica de la 1.5.0 sin iniciarla
     - Trazabilidad
     - ``SATISFIED``
     - :doc:`trazabilidad </requirements/traceability>`, §10 y §11
     - —
   * - I140-116
     - 1.4.0, §116; reiterada con cambio de alcance en §118 y §120
     - Obligación
     - Reutilizar conocimiento e implementaciones de todas las referencias antes de desarrollar, sin usar ``UNLICENSED``, la falta de ``LICENSE`` ni GPL, AGPL o LGPL como motivo automático de rechazo, individualizando cada restricción concreta (AC-05)
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inventario de referencias </knowledge-base/research/reference-inventory>`, disposición de reutilización extendida a todas las referencias (``e7c96e2``); mecanismos reutilizados: PlantUML (cuatro módulos), lectores comunes, obtención de FFmpeg y práctica de ubicación externa de PlantUML (:doc:`ADR-0039 </architecture/decisions/adr-0039-ffmpeg-build-in-user-data-directory>`)
     - —
   * - I140-117
     - 1.4.0, §117; reiterada con cambio de alcance en §122 y §175
     - Obligación
     - Antes de un mecanismo nuevo, comprobar el equivalente propio, investigar implementaciones y pruebas de las referencias, evaluar traslado y adaptación, preservar la procedencia y justificar lo nuevo
     - Herramientas de ingeniería
     - ``SATISFIED``
     - FFmpeg resuelto sobre la obtención existente y la práctica de PlantUML (:doc:`ADR-0039 </architecture/decisions/adr-0039-ffmpeg-build-in-user-data-directory>`); Mermaid sustituido con los mecanismos PlantUML existentes; búsqueda de equivalentes de E5 en verificadores propios, Sphinx, kaupamex-docs y Thyrox, sin equivalente, registrada en el :doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §15.9 (``f91ce48``)
     - —
   * - I140-119
     - 1.4.0, §119
     - Restricción
     - Mecanismos incorporados dentro de la infraestructura propia, sin Thyrox como Provider (AC-04) y sin exigir su instalación ni acceso a su repositorio
     - Thyrox
     - ``SATISFIED``
     - ``pyproject.toml`` y ``uv.lock`` sin dependencias de referencias; ``git grep /tmp/ -- tools ehangor scripts``: ninguna ruta a referencias
     - —
   * - I140-121
     - 1.4.0, §121; reiterada con cambio de alcance en §123
     - Entregable
     - Inventario persistente de referencias (disponibilidad, revisiones, investigaciones, aplicabilidad, mecanismos) y reconciliación de las restricciones generales incompatibles, conservando la historia
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inventario de referencias </knowledge-base/research/reference-inventory>` (``e7c96e2``): estado comprobado de cada referencia de producto y extensión de la disposición; restricciones generales reconciliadas en la 1.3.0 (estándar de referencias, RF11) y sin restos en ``grep -i unlicensed doc``
     - —
   * - I140-125
     - 1.4.0, §125; reiterada con cambio de alcance en §129
     - Obligación
     - RST como único formato de la documentación canónica activa, sin documentos Markdown propios activos en ``doc/`` (AC-08)
     - Arquitectura documental
     - ``SATISFIED``
     - ``find doc -name '*.md'``: 0 (59 en ``7f88cfd``); ``check_links`` rechaza cualquier ``.md`` en la raíz documental (R16 del :doc:`estándar RST </standards/rst-representation>`); :doc:`estrategia documental </engineering/documentation-strategy>`, §23
     - —
   * - I140-127
     - 1.4.0, §127; reiterada con cambio de alcance en §126
     - Actividad
     - Convertir a RST el inventario histórico del predecesor preservando contenido, identidad, procedencia, población y disposición, sin recuperar su generador retirado
     - Arquitectura documental
     - ``SATISFIED``
     - ``succession/predecessor-inventory.rst`` (``d4e61aa``): comparación EQUIVALENT, 3677 bloques, 0 diferencias (:download:`evidencia <../quality/experiments/predecessor-inventory-conversion.json>`); generador sin recuperar
     - —
   * - I140-128
     - 1.4.0, §128; reiterada con cambio de alcance en §126
     - Obligación
     - Diferenciar el material original de referencia de la documentación activa y disponerlo sin eliminar información ni convertir lo que debe conservar su formato
     - Arquitectura documental
     - ``SATISFIED``
     - 58 archivos de terceros en ``reference-material/`` (``ad28525``), idénticos a los entregados (``e196d0b``), con página propia y enlaces ``:download:`` (``14c5642``); :doc:`ADR-0040 </architecture/decisions/adr-0040-reference-material-outside-the-documentation>`
     - —
   * - I140-130
     - 1.4.0, §130
     - Obligación
     - Retirar MyST de la construcción con sus dependencias, lectores, generadores, pruebas y herramientas, sin conservar un analizador Markdown permanente para documentos inexistentes ni eliminar evidencia sin disposición
     - Sphinx
     - ``SATISFIED``
     - ``0eed0f5``: ``conf.py`` solo RST; ``myst-parser`` y ``mdit-py-plugins`` fuera de ``pyproject.toml`` y ``uv.lock``; D8 y D9 retirados con sus pruebas, recuperables en ``d4e61aa`` (:doc:`estrategia documental </engineering/documentation-strategy>`, §23). ``88c328e`` (QA140-07): ``markdown_reader`` sustituido por un lector solo de enlaces y anclas de ``README.md``; los verificadores, lectores comunes y *fixtures* leen solo RST; un artefacto en Markdown se rehúsa (:doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §15.9)
     - —
   * - I140-131
     - 1.4.0, §131
     - Actividad
     - Verificar los literales técnicos en la fuente RST y en el HTML, sin declarar preservado un literal alterado por la tipografía
     - Arquitectura documental
     - ``SATISFIED``
     - E5 (``1e79134``): 21 440 literales, 0 alteraciones significativas (:download:`evidencia <../quality/experiments/technical-literals.json>`); límites declarados en la :doc:`estrategia documental </engineering/documentation-strategy>`, §23 (39 títulos de flujo, 1 negrita del registro de ejecuciones, 43 textos de enlace)
     - —
   * - I140-132
     - 1.4.0, §132
     - Obligación
     - PlantUML como herramienta de diagramación, sin Mermaid nuevo y con los diagramas activos sustituidos (AC-07)
     - Arquitectura documental
     - ``SATISFIED``
     - 0 bloques ``.. mermaid::`` en ``doc/`` y una directiva ``mermaid`` hace fallar la construcción (``261d966``); :doc:`estándar RST </standards/rst-representation>`, §10 (``37af96b``)
     - —
   * - I140-133
     - 1.4.0, §133
     - Actividad
     - Inventariar los diagramas (ubicación, identidad, propósito, autoridad, tipo, nivel, elementos, relaciones, estado, consumidores, fuente, disposición) sin suponer que todos son UML
     - Arquitectura documental
     - ``SATISFIED``
     - Población real 22: 19 sustituidos y 3 rehechos por el análisis, con el inventario por diagrama (ubicación, representación real, disposición) y las divergencias registradas y no corregidas en la :doc:`estrategia documental </engineering/documentation-strategy>`, §24 (``8a42e76``)
     - —
   * - I140-134
     - 1.4.0, §134
     - Restricción
     - Reconciliar el significado de cada diagrama antes de sustituirlo, documentar las correcciones semánticas y no introducir arquitectura futura
     - Arquitectura documental
     - ``SATISFIED``
     - Correcciones documentadas en los commits ``426c4f1`` (UC significativos), ``5a6d850`` (U13 a U16), ``6e07dff`` (transición recuperada), ``4b04100`` (mensajes asíncronos, padre opcional) y ``7530409`` (dirección de flechas); sin elementos de arquitectura nuevos
     - —
   * - I140-135
     - 1.4.0, §135
     - Restricción
     - Usar los mecanismos PlantUML existentes sin redesarrollar adquisición, prerenderizado ni verificación
     - Herramientas de ingeniería
     - ``SATISFIED``
     - ``plantuml.py``, ``acquire_plantuml.py``, ``render_diagrams.py`` y ``check_diagrams.py`` sin cambios salvo la exclusión de ``doc/_build`` en ``check_diagrams`` (``7eae489``, con prueba)
     - —
   * - I140-136
     - 1.4.0, §136; reiterada con cambio de alcance en §19, §62, §66, §86, §96 y §98
     - Restricción
     - Representar en PlantUML los modelos de análisis que lo requieran (contexto, actividades, casos de uso, clases conceptuales, estados, secuencias) con el nivel de análisis y sin diagramas para aumentar su número
     - Modelos de análisis
     - ``SATISFIED``
     - 13 diagramas de análisis nuevos, cada uno con su pregunta: contexto (``66018fc``), dos de actividades (``62dd5c0``), tres vistas conceptuales sin métodos ni persistencia (``7c51a1a``), cuatro de estados y tres de secuencia (``e381ff7``)
     - —
   * - I140-137
     - 1.4.0, §137; reiterada con cambio de alcance en §138
     - Obligación
     - Preservar fuentes ``.puml`` y SVG generados con su correspondencia y cualificar sintaxis, renderizado, ausencia de errores, referencias, legibilidad, significado y nivel, sin usar solo el código de Sphinx
     - Arquitectura documental
     - ``SATISFIED``
     - ``check_diagrams``: 32 fuentes y 32 SVG con sello de la fuente, 0 problemas (gate ``docs``); revisión visual y comparación de etiquetas y aristas de los 19 sustituidos registradas por el agente; DN-08 (:doc:`normativa </standards/index>`, §11)
     - —
   * - I140-139
     - 1.4.0, §139
     - Obligación
     - Retirar Mermaid (directivas, extensión, dependencias, configuración, referencias, herramientas, pruebas y documentación metodológica) sin mantenerlo como segundo mecanismo
     - Sphinx
     - ``SATISFIED``
     - ``261d966``: ``sphinxcontrib-mermaid`` y PyYAML fuera de ``pyproject.toml`` y ``uv.lock``; ``conf.py`` sin ``mermaid_version`` ni gancho; lector y estándar RST sin la directiva; prueba de construcción; control discriminante en la :doc:`estrategia documental </engineering/documentation-strategy>`, §24
     - —
   * - I140-141
     - 1.4.0, §141
     - Obligación
     - Los binarios administrados de FFmpeg no permanecen físicamente dentro del repositorio fuente (``.gitignore`` no basta)
     - FFmpeg
     - ``SATISFIED``
     - ``third_party/ffmpeg/`` solo contiene ``SOURCE.md`` en ``261d966`` y en el clon de la coordinación (``ls``, ``git ls-files``); build trasladada (``c2354f2``; :doc:`registro de dependencias </engineering/dependency-register>`, §5)
     - —
   * - I140-143
     - 1.4.0, §143
     - Restricción
     - Investigar los mecanismos de adquisición y resolución de FFmpeg y la ubicación externa de PlantUML, sin un administrador universal de dependencias
     - FFmpeg
     - ``SATISFIED``
     - :doc:`ADR-0039 </architecture/decisions/adr-0039-ffmpeg-build-in-user-data-directory>`, contexto y alternativas; ningún mecanismo general de dependencias
     - —
   * - I140-144
     - 1.4.0, §144
     - Restricción
     - Ubicación externa por plataforma, diferenciando instalación, caché, configuración, manifiesto, datos y temporales, sin ``vendor/`` ni otro directorio ignorado del repositorio y comprobando la ruta resuelta
     - FFmpeg
     - ``SATISFIED``
     - :doc:`registro de dependencias </engineering/dependency-register>`, §5: ``<datos del usuario>/ehangor/ffmpeg/``; la obtención rechaza un destino que resuelto cae en el proyecto (pruebas ``test_folder_inside_the_repository_is_rejected_before_writing`` y ``test_link_that_resolves_into_the_repository_is_rejected``)
     - —
   * - I140-145
     - 1.4.0, §145; reiterada con cambio de alcance en §142
     - Restricción
     - Preservar el contrato de resolución (configuración, precedencia, validación, ausencia, errores) sin cambiar opciones ni buscar dentro del repositorio
     - FFmpeg
     - ``SATISFIED``
     - Orden ``ffmpeg_path``, build gestionada, ``PATH`` y errores sin cambios (``test_file_system_ffmpeg_locator.py`` sin cambios); la ubicación anterior no se busca (:doc:`registro de dependencias </engineering/dependency-register>`, §5)
     - —
   * - I140-146
     - 1.4.0, §146
     - Actividad
     - Trasladar la build interna: identidad, procedencia, integridad, destino, traslado, resolución, pruebas, funcionamiento, independencia del árbol anterior y retirada segura, sin perder procedencia ni licencia
     - FFmpeg
     - ``SATISFIED``
     - :doc:`registro de dependencias </engineering/dependency-register>`, §5 (verificación contra el manifiesto, copia idéntica, «already present and verified» dos veces, pruebas antes y después de retirar la carpeta interna); manifiesto y licencia conservados en ``third_party/ffmpeg/SOURCE.md``
     - —
   * - I140-147a
     - 1.4.0, §147
     - Obligación
     - Demostrar adquisición reproducible, integridad, idempotencia, resolución externa, ausencia de binarios, comportamiento ante ausencia, opciones conservadas, pruebas e independencia de clones
     - FFmpeg
     - ``SATISFIED``
     - ``tests/command_line/test_ffmpeg_locations.py`` (8 pruebas nuevas) y pruebas de la obtención (``c2354f2``); :doc:`registro de dependencias </engineering/dependency-register>`, §5; :doc:`modelo de verificación </quality/verification-model>`, §12.6
     - —
   * - I140-147b
     - 1.4.0, §147
     - Restricción
     - No declarar verificada en Windows la ubicación nueva si el entorno no permite ejecutarla, sin iniciar la campaña general
     - FFmpeg
     - ``PARTIAL``
     - La rama de Windows (``%LOCALAPPDATA%``) se prueba con entradas simuladas; las tres pruebas ``windows`` no se ejecutaron y no se declara la verificación nativa (:doc:`ADR-0039 </architecture/decisions/adr-0039-ffmpeg-build-in-user-data-directory>`)
     - Bloqueo real: el entorno de ejecución es Linux; la verificación nativa (arranque de ffmpeg y ffprobe desde la ubicación nueva) corresponde a la campaña de Windows, que la instrucción no autoriza
   * - I140-149a
     - 1.4.0, §149
     - Obligación
     - Agentes y subagentes solo en VM-a753 con los mecanismos nativos, sin implementar un sistema de agentes (AC-02, confirmada por la 1.4.0)
     - Agentes
     - ``SATISFIED``
     - Ramas ``ws/plantuml``, ``ws/ffmpeg``, ``ws/markdown``, ``ws/business``, ``ws/domain`` y ``ws/requirements`` integradas en ``f3db241``, ``9a40eff``, ``ebd01d4``, ``9ff4242``, ``c14baba`` y ``5dc917c``; ningún archivo de plataforma de agentes en el repositorio; :doc:`coordinación de agentes </project-management/agent-coordination>`, §1 (``f5394da``)
     - —
   * - I140-149b
     - 1.4.0, §149
     - Restricción
     - La autorización no se extiende a otras VM, proyectos ni repositorios (AC-02)
     - Agentes
     - ``NOT_VERIFIED``
     - Indicio, no prueba: los repositorios de referencia no tienen cambios atribuibles a esta ejecución
     - Evidencia insuficiente: un uso en otra VM o proyecto no deja rastro en este repositorio
   * - I140-150
     - 1.4.0, §150
     - Obligación
     - El coordinador conserva la responsabilidad del resultado integrado sin delegarla con las actividades
     - Agentes
     - ``SATISFIED``
     - Integraciones con conflictos nombrados en sus mensajes (``9a40eff``, ``9ff4242``, ``c14baba``, ``5dc917c``, ``ebd01d4``); visión y retirada de Mermaid en commits de la coordinación (``944ffd0``, ``261d966``); la publicación se evalúa en I140-181b
     - —
   * - I140-151
     - 1.4.0, §151; reiterada con cambio de alcance en §152 y §167
     - Obligación
     - Planificación dinámica ``Plan → Execute → Observe → RePlan → Verify`` y descomposición objetivo, obligación, actividad, operación, criterio y evidencia, sin una tarea por apartado ni repetir lo que no funciona
     - Planificación
     - ``SATISFIED``
     - :doc:`coordinación de agentes </project-management/agent-coordination>`, §3; replanificación comprobable: colisión de ADR resuelta renumerando (``4ebff10``), Mermaid retirado después de rehacer los diagramas del análisis (``261d966``), propuestas de los agentes aplicadas por la coordinación (``944ffd0``); esta matriz agrupa los 233 apartados por obligación (§5.1)
     - —
   * - I140-153
     - 1.4.0, §153
     - Obligación
     - Respetar las dependencias metodológicas sin cadena rígida ni frentes sin sus entradas
     - Planificación
     - ``SATISFIED``
     - Visión 2.0 y análisis estratégico (``0f844b6``, ``2a3a95b``) antes de las ramas de negocio, dominio y requisitos, creadas desde ``0f844b6``; correcciones técnicas desde ``7f88cfd`` en paralelo (§200)
     - —
   * - I140-155
     - 1.4.0, §155; reiterada con cambio de alcance en §157
     - Obligación
     - Asignaciones acotadas con objetivo, obligaciones, responsabilidad, alcance, restricciones, entradas, contexto, referencias, mecanismos existentes, autoridades, dependencias, condiciones, resultados, criterios y evidencia
     - Agentes
     - ``SATISFIED``
     - Comprobable: contrato de asignación en la :doc:`coordinación de agentes </project-management/agent-coordination>`, §4; archivos disjuntos por rama salvo los registros compartidos (I140-158). Declarado: el texto de cada encargo, fuera del repositorio por diseño
     - —
   * - I140-156
     - 1.4.0, §156
     - Obligación
     - Contexto en tres niveles (común, específico y bajo demanda), sin entregar toda la instrucción a cada agente ni duplicar investigaciones
     - Agentes
     - ``SATISFIED``
     - Comprobable: niveles en la :doc:`coordinación de agentes </project-management/agent-coordination>`, §4. Declarado: el contexto común y el específico del análisis (tabla de propietarios), fuera del repositorio por diseño
     - —
   * - I140-158
     - 1.4.0, §158
     - Restricción
     - Propietarios de modificación para las autoridades compartidas (registro de decisiones incluido), sin modificaciones concurrentes no coordinadas
     - Agentes
     - ``NONCOMPLIANT``
     - Hecho: ``ws/ffmpeg`` y ``ws/markdown``, desde ``7f88cfd``, registraron cada uno un ADR-0039 distinto en el registro de decisiones; la colisión se corrigió antes de integrar renumerando el de ``ws/markdown`` a ADR-0040 (``4ebff10``). La tabla de propietarios del análisis no incluía el registro de decisiones. Las demás autoridades compartidas cambiaron solo por su propietario; la matriz de disposición admitía filas de cualquiera por regla
     - Acción correctiva: renumeración antes de integrar (``4ebff10``), sin reescribir historia y sin pérdida; acción preventiva en la coordinación de agentes, §5. Registro en la tabla de incumplimientos (§5.3), resuelto
   * - I140-160
     - 1.4.0, §160; reiterada con cambio de alcance en §161 y §165
     - Obligación
     - Cada agente guarda progresivamente sus resultados (fuentes, rutas, commits, hallazgos, contradicciones, hipótesis, decisiones, cambios, limitaciones y trabajo restante) y entrega propuestas cuando no tiene autoridad, con fronteras recuperables
     - Agentes
     - ``SATISFIED``
     - Procedimiento en la :doc:`coordinación de agentes </project-management/agent-coordination>`, §5 (``f5394da``); nueve archivos de hallazgos con hitos sucesivos y propuestas para autoridades ajenas, aplicadas en parte por la coordinación (``944ffd0``, ``5dc917c``). La durabilidad de lo que solo consta en ellos se evalúa en I140-196
     - —
   * - I140-162
     - 1.4.0, §162; reiterada con cambio de alcance en §164
     - Obligación
     - Ejecución no bloqueante con la concurrencia que permiten dependencias y recursos, sin número fijo de agentes ni paralelismo a costa de la consistencia
     - Agentes
     - ``SATISFIED``
     - Tres frentes de corrección desde ``7f88cfd`` en paralelo con la visión; tres de análisis desde ``0f844b6``; integraciones a medida que terminaban (``f3db241`` a ``ebd01d4``)
     - —
   * - I140-163
     - 1.4.0, §163
     - Actividad
     - Ante un agente que espera una autorización, detectar, identificar la operación, resolver dentro de la autoridad y reanudar o reasignar sin eludir controles
     - Agentes
     - ``NOT_VERIFIED``
     - Procedimiento en la :doc:`coordinación de agentes </project-management/agent-coordination>`, §5 (``f5394da``)
     - Evidencia no localizada: no consta si en esta ejecución un agente quedó esperando una autorización; si no ocurrió, la obligación no llegó a activarse
   * - I140-166
     - 1.4.0, §166
     - Obligación
     - Verificación por actividad ``Generate → Self-Review → Verify → Correct → Re-Verify → Integrate`` con verificador independiente cuando corresponda, sin corregir en silencio lo auditado
     - Verificación y evidencia
     - ``SATISFIED``
     - Cada rama de agente pasó las siete verificaciones sobre su último commit antes de integrarse y corrigió sus defectos en commits propios; auditoría independiente sobre ``ad90989``, corrección por los ejecutores o la coordinación y reverificación sobre ``1aa5cc4`` (:doc:`registro de ejecuciones </project-management/execution-register>`, §10 y §10.1)
     - —
   * - I140-168
     - 1.4.0, §168
     - Restricción
     - Sin ``--no-verify`` para el coordinador, los agentes, worktrees, clones auxiliares ni simulaciones, preservando las medidas del incidente histórico
     - Gestión de configuración
     - ``NOT_VERIFIED``
     - Indicio, no prueba: los 57 commits de ``7f88cfd..261d966`` cumplen las reglas del validador (asunto, autoría, sin trailers) y ningún archivo de hallazgos registra su uso; medidas del incidente de la 1.3.0 en la :doc:`coordinación de agentes </project-management/agent-coordination>`, §5
     - Evidencia insuficiente: omitir los hooks no deja rastro en Git
   * - I140-170
     - 1.4.0, §170; reiterada con cambio de alcance en §169
     - Restricción
     - Actualizar el procedimiento de agentes en su autoridad, sin documentos por técnica ni scheduler, base de datos, claims, mensajería, memoria, runtime u observabilidad propios
     - Agentes
     - ``SATISFIED``
     - :doc:`coordinación de agentes </project-management/agent-coordination>` actualizada (``f5394da``), con la evaluación de agentes del §169; ningún mecanismo de esa lista en el repositorio
     - —
   * - I140-171
     - 1.4.0, §171
     - Restricción
     - Usar los siete estándares vigentes en su ubicación real sin reelaborarlos
     - Normativa propia
     - ``SATISFIED``
     - Siete estándares en ``doc/standards/``, actualizados en su lugar (``37af96b``, ``0eed0f5``, ``1e79134``, ``261d966``)
     - —
   * - I140-172
     - 1.4.0, §172
     - Obligación
     - Reconciliar las decisiones vigentes (RST, PlantUML, retirada de Mermaid y MyST, reutilización, identidad, agentes, hallazgos, análisis frente a diseño, independencia de referencias) sin aprobar condiciones no revisadas
     - Normativa propia
     - ``SATISFIED``
     - :doc:`estándar RST </standards/rst-representation>`, §1 (solo RST, R16) y §10 (PlantUML único); DN-08 (:doc:`normativa </standards/index>`); :doc:`inventario de referencias </knowledge-base/research/reference-inventory>`; :doc:`coordinación de agentes </project-management/agent-coordination>`; los estándares siguen «revisados», no aprobados
     - —
   * - I140-173
     - 1.4.0, §173
     - Obligación
     - Corregir los defectos de los contratos que afecten la actividad actual sin otra auditoría general
     - Productos de trabajo
     - ``SATISFIED``
     - :doc:`modelo de productos </knowledge-base/methodology/work-product-model>`, §11 y §12.1 a §12.3 con la población real (``e03fb43``); §2, §5, §8, §19.1, §21, §23, §24, §26 y §27.3 actualizados (``cbfb554``, ``57de198``): requisito de stakeholder cualificado con ejemplos y premisa de elicitación no cumplida declarada
     - —
   * - I140-174
     - 1.4.0, §174
     - Restricción
     - Usar las plantillas existentes sin una plantilla por documento
     - Productos de trabajo
     - ``SATISFIED``
     - Ninguna plantilla nueva; ``templates/finding.rst`` solo cambia la forma de un literal (``1e79134``)
     - —
   * - I140-176
     - 1.4.0, §176
     - Actividad
     - Reconciliación focalizada de las obligaciones relacionadas con visión, negocio, interesados, dominio, terminología, RST, Mermaid, PlantUML, FFmpeg, reutilización, agentes, evidencia y publicación, sin auditar las 689
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - Esta matriz: filas anteriores revisadas y cambios autorizados AC-07 y AC-08 (§6, fila de la 1.4.0)
     - —
   * - I140-177
     - 1.4.0, §177
     - Actividad
     - Reconocer los acontecimientos de cierre anteriores con evidencia, sin mantener pendiente lo demostrado ni fabricar evidencia
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - Publicación de la 1.3.0 registrada (``1d00df7``): ``develop`` = ``origin/develop`` = ``7f88cfd``; obligaciones de cierre de la 1.3.0 resueltas o ``NOT_VERIFIED`` con su causa
     - —
   * - I140-178
     - 1.4.0, §178
     - Actividad
     - Preservar los incumplimientos históricos con causa, consecuencia, acciones, resolución, pendiente y aplicabilidad, sin borrarlos ni mantener abiertos los resueltos
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - §5.3: I100-33 (FR, abierto por AC-03), I111-89b, I120-05a, I121-30 e I130-07b resueltos, con su aplicabilidad actualizada a la 1.4.0
     - —
   * - I140-179a
     - 1.4.0, §179
     - Restricción
     - Sin ``report-1-4-0``, informes por fecha o sesión, matrices por instrucción ni visiones versionadas por instrucción
     - Condiciones de cierre
     - ``SATISFIED``
     - ``git ls-files``: ningún ``report-1-4-0`` ni documento de visión o matriz nuevo; ``check_report_identity`` en el gate ``docs``. Evaluada sobre ``261d966``; se recomprueba en la configuración publicada (I140-195).
     - —
   * - I140-179b
     - 1.4.0, §179
     - Actividad
     - Registrar la ejecución en el registro de ejecuciones
     - Condiciones de cierre
     - ``SATISFIED``
     - :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.0 (configuración, coordinación, incidencias, examinada, frontera) y §10 (auditoría)
     - —
   * - I140-180
     - 1.4.0, §180
     - Actividad
     - Mantener una frontera persistente (objetivo, configuración, visión, decisiones, hallazgos, productos, agentes, dependencias, resultados, pendientes, bloqueos y próxima actividad)
     - Planificación
     - ``SATISFIED``
     - :doc:`plan de continuidad </project-management/continuity-plan>`, §13.1: hecho, pendiente, bloqueos, decisiones del Responsable, diferido y condiciones para reanudar
     - —
   * - I140-181a
     - 1.4.0, §181
     - Restricción
     - Preservar ``main`` sin promoverlo
     - Publicación
     - ``SATISFIED``
     - ``main`` = ``origin/main`` = ``2409ffe`` (2026-11-28). Evaluada sobre ``261d966``; se recomprueba en la configuración publicada (I140-195).
     - —
   * - I140-181b
     - 1.4.0, §181; reiterada en §205 y §215
     - Actividad
     - Integrar los resultados cualificados en ``develop`` y publicarlos
     - Publicación
     - ``SATISFIED``
     - ``develop`` = ``origin/develop`` = ``37c76d45042dd678dcee58c89f52bf57d30c886f``: avance rápido desde ``7f88cfd`` (83 commits), ``pre-push`` con las siete verificaciones en código 0; ``main`` = ``2409ffe`` sin cambios; comprobado al empezar la 1.4.1 con ``git fetch`` y ``git rev-parse``
     - —
   * - I140-182
     - 1.4.0, §182; reiterada con cambio de alcance en §183
     - Actividad
     - Comprobar las ramas remotas pendientes (ascendencia, commits exclusivos, estado, disposición) y cerrar las concluidas sin repetir indefinidamente una eliminación rechazada
     - Publicación
     - ``SATISFIED``
     - Rama de trabajo ``analysis/product-vision-and-domain`` y ramas ``ws/*`` cerradas en local tras la publicación, nunca publicadas; las cuatro ramas remotas integradas siguen existiendo con 0 commits exclusivos (borrado sin permiso efectivo, :doc:`registro de ramas </project-management/repository-branches>`, §7); comprobado al empezar la 1.4.1
     - —
   * - I140-184
     - 1.4.0, §184
     - Restricción
     - Preservar las decisiones de protección de ramas sin introducir políticas no autorizadas
     - Publicación
     - ``SATISFIED``
     - DN-09 sigue pendiente (:doc:`normativa </standards/index>`, §11); ningún cambio de protección propuesto ni aplicado en esta ejecución
     - —
   * - I140-185
     - 1.4.0, §185
     - Restricción
     - Commits diferenciados por responsabilidad, sin mezclar cambios semánticos y físicos, con la autoría vigente y sin push forzado ni ``--reset-author``
     - Gestión de configuración
     - ``SATISFIED``
     - 57 commits de ``7f88cfd..261d966`` con autor Nestor Monroy y committer jcg-admin (``git log --format``); traslado y restauración del material de terceros separados (``ad28525``, ``e196d0b``); referencias remotas sin cambios. Evaluada sobre ``261d966``; se recomprueba en la configuración publicada (I140-195).
     - —
   * - I140-186a
     - 1.4.0, §186
     - Actividad
     - Comprobaciones acotadas durante las actividades y verificaciones tras cada integración
     - Verificación y evidencia
     - ``SATISFIED``
     - Comprobaciones acotadas y siete verificaciones registradas por cada agente; conflictos de integración resueltos con la vista regenerada (mensajes de ``9a40eff`` a ``ebd01d4``)
     - —
   * - I140-186b
     - 1.4.0, §186; reiterada en §204
     - Actividad
     - Verificación integral al finalizar
     - Verificación y evidencia
     - ``SATISFIED``
     - :download:`closure-1-4-0-checks.json <../quality/experiments/closure-1-4-0-checks.json>`: siete verificaciones con código 0 sobre ``0b8e06f`` con árbol limpio, incluida la construcción con ``-W`` y ``check_diagrams``
     - —
   * - I140-187
     - 1.4.0, §187
     - Obligación
     - Preservar el código de salida real y tratar cada error (identificar, clasificar, corregir, repetir, preservar evidencia) sin ocultarlo ni paralizar lo independiente
     - Verificación y evidencia
     - ``SATISFIED``
     - Errores corregidos en commits propios: subrayado que rompía ``sphinx -W`` (``3e050d4``), copias de ``doc/_build`` en ``check_links`` (``82a62e2``) y en ``check_diagrams`` (``7eae489``), fila de disposición exigida por el gate (``0015415``)
     - —
   * - I140-188
     - 1.4.0, §188; reiterada en §204
     - Actividad
     - Auditoría metodológica independiente de visión, necesidades, estados actual y futuro, objetivos, valor, interesados, alcance, procesos, capacidades, modelo, diccionario, estados, interacciones, reglas, BReq, StReq y trazabilidad, más allá de archivos y encabezados
     - Verificación y evidencia
     - ``SATISFIED``
     - Auditoría metodológica independiente sobre ``ad90989`` con las preguntas del §189 (:doc:`registro de ejecuciones </project-management/execution-register>`, §10)
     - —
   * - I140-190
     - 1.4.0, §190
     - Actividad
     - Auditoría documental y técnica (RST, Markdown, MyST, Mermaid, PlantUML, referencias, navegación, Sphinx, FFmpeg, herramientas, pruebas, hooks y Git)
     - Verificación y evidencia
     - ``SATISFIED``
     - Auditoría documental y técnica independiente sobre ``ad90989`` (RST, Markdown, MyST, Mermaid, PlantUML, referencias, navegación, literales, FFmpeg, herramientas, pruebas, hooks, Git) (:doc:`registro de ejecuciones </project-management/execution-register>`, §10)
     - —
   * - I140-191
     - 1.4.0, §191
     - Actividad
     - Corregir los hallazgos de QA con criterio, asignación, evidencia, nueva verificación y plan actualizado, distinguiendo defectos de optimizaciones
     - Verificación y evidencia
     - ``SATISFIED``
     - QA140-01 a QA140-11 corregidos y reverificados sobre ``1aa5cc4``; RQA140-01 a RQA140-06 corregidos o registrados (RQA140-06 como pendiente proporcional) (:doc:`registro de ejecuciones </project-management/execution-register>`, §10.1)
     - —
   * - I140-192
     - 1.4.0, §192
     - Obligación
     - Controles discriminantes de los mecanismos nuevos o corregidos sin alterar expectativas
     - Pruebas
     - ``SATISFIED``
     - ``check_diagrams`` (``7eae489``) y ``check_links`` (``82a62e2``) con prueba que falla sin la corrección; guarda de la obtención de FFmpeg con prueba de enlace simbólico (``c2354f2``); retirada de Mermaid con control discriminante (:doc:`estrategia documental </engineering/documentation-strategy>`, §24)
     - —
   * - I140-193
     - 1.4.0, §193
     - Restricción
     - Preservar la población funcional y dar pruebas pertinentes a las modificaciones de FFmpeg, sin tratar las de infraestructura como capacidades
     - Pruebas
     - ``SATISFIED``
     - Producto: 569 pruebas recogidas sobre ``261d966`` (561 de la referencia y 8 de ``test_ffmpeg_locations.py``; ``run_checks``, población ``product``); ninguna capacidad funcional nueva
     - —
   * - I140-194
     - 1.4.0, §194; reiterada en §204
     - Actividad
     - Verificar la configuración final desde un clon limpio (instalación, dependencias, FFmpeg externo, construcción, PlantUML, hooks, herramientas, pruebas e independencia de referencias)
     - Clon limpio
     - ``SATISFIED``
     - :download:`closure-1-4-0-clean-clone.json <../quality/experiments/closure-1-4-0-clean-clone.json>`: clon limpio de ``0b8e06f`` con las referencias ocultas, ``uv sync``, ``ehangor --version``, hooks, FFmpeg externo verificado y siete verificaciones con código 0
     - —
   * - I140-195
     - 1.4.0, §195
     - Actividad
     - Identificar los commits examinado, integrado y publicado con sus resultados y limitaciones, sin cadenas indefinidas de commits de evidencia
     - Condiciones de cierre
     - ``SATISFIED``
     - Examinada ``0b8e06f`` (:download:`closure-1-4-0-checks.json <../quality/experiments/closure-1-4-0-checks.json>`); el commit de evidencia que la sigue es solo documental y sobre él se ejecutan requisitos, documentación y cumplimiento antes de publicar; integrada y publicada: ese commit, por avance rápido (:doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.0)
     - —
   * - I140-196
     - 1.4.0, §196
     - Obligación
     - Evidencia durable (fuente, comando, código, commit, rama, entorno, población, exclusiones, resultado, fecha, limitaciones) sin información indispensable solo en ubicaciones temporales ni duplicada
     - Verificación y evidencia
     - ``SATISFIED``
     - :download:`closure-1-4-0-checks.json <../quality/experiments/closure-1-4-0-checks.json>` y :download:`closure-1-4-0-clean-clone.json <../quality/experiments/closure-1-4-0-clean-clone.json>` (orden, códigos, commit, rama, árbol limpio, entorno, herramientas, ``uv.lock``, poblaciones, exclusiones, fecha); ``technical-literals.json``, ``predecessor-inventory-conversion.json``; inventario de diagramas en la estrategia documental, §24; hallazgos de los agentes asentados en sus autoridades y propuestas pendientes en el plan de continuidad, §13
     - —
   * - I140-218
     - 1.4.0, §218; reiterada con cambio de alcance en §165, §169 y §219 a §222
     - Entregable
     - Métricas reales de análisis, documentación, agentes, reutilización y pruebas (inicial, final, cualificada, pendiente), sin cantidades como objetivo ni resultados inventados
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta de cierre de la 1.4.0 se entregó en la conversación del Responsable el 2026-11-29 (declarado)
     - Evidencia no localizada: no versionada por diseño (1.4.0, §229: sin informe narrativo versionado); los datos son recuperables de las autoridades y registros en ``37c76d4`` (``closure-1-4-0-checks.json``, ``closure-1-4-0-clean-clone.json``, registro de ejecuciones, RUN-1.4.0 y §10)
   * - I140-223
     - 1.4.0, §223; reiterada con cambio de alcance en §224 a §229
     - Entregable
     - Respuesta final al Responsable con la visión y sus cambios, el análisis del negocio, el dominio (Project, Collection, Library, Job, Execution, Attempt, Workflow, Media, Artifact), requisitos y trazabilidad, correcciones técnicas, agentes y referencias, publicación y continuidad, sin informe versionado
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta de cierre de la 1.4.0 se entregó en la conversación del Responsable el 2026-11-29 (declarado)
     - Evidencia no localizada: no versionada por diseño (1.4.0, §229: sin informe narrativo versionado); los datos son recuperables de las autoridades y registros en ``37c76d4`` (``closure-1-4-0-checks.json``, ``closure-1-4-0-clean-clone.json``, registro de ejecuciones, RUN-1.4.0 y §10)
   * - I140-230
     - 1.4.0, §230
     - Criterio
     - Veredicto de la ejecución con el vocabulario del §230, sin ocultar trabajo corregible tras un veredicto de completitud
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La respuesta de cierre de la 1.4.0 se entregó en la conversación del Responsable el 2026-11-29 (declarado)
     - Evidencia no localizada: no versionada por diseño (1.4.0, §229: sin informe narrativo versionado); los datos son recuperables de las autoridades y registros en ``37c76d4`` (``closure-1-4-0-checks.json``, ``closure-1-4-0-clean-clone.json``, registro de ejecuciones, RUN-1.4.0 y §10)
   * - I140-232a
     - 1.4.0, §232
     - Actividad
     - Determinar las condiciones reales para iniciar la 1.5.0
     - Planificación
     - ``SATISFIED``
     - :doc:`plan de continuidad </project-management/continuity-plan>`, §13.2: condiciones y determinación (comenzar es posible para UC-01 a UC-31 con dependencias condicionadas; no para los requisitos de hipótesis o decisiones pendientes); contrastada por la reverificación independiente (RQA140-04) y corregida (:doc:`registro de ejecuciones </project-management/execution-register>`, §10.1). No se inicia la 1.5.0
     - —
   * - I140-232b
     - 1.4.0, §232; reiterada en §233
     - Restricción
     - No iniciar la 1.5.0
     - Planificación
     - ``SATISFIED``
     - Sin ramas, commits ni autoridades de la 1.5.0 en ``7f88cfd..261d966``. Evaluada sobre ``261d966``; se recomprueba en la configuración publicada (I140-195).
     - —
   * - I141-01a
     - 1.4.1, §1
     - Restricción
     - Orientar la ejecución hacia el producto y no hacia las herramientas de investigación, documentación, coordinación o verificación
     - Propósito y restricciones
     - ``SATISFIED``
     - ``git diff --name-status 37c76d4 1f3500a``: solo cambia ``doc/``; lo añadido son seis investigaciones, un registro experimental y un diagrama de análisis, y lo modificado son autoridades del producto (necesidades, visión, capacidades, trazabilidad, reglas, modelo conceptual, diccionario, riesgos); ningún cambio en ``tools/``, ``scripts/`` ni en las siete verificaciones; las filas I141 agrupan los apartados que solo reiteran o precisan otros (§4.1). Evaluada sobre ``1f3500a``; se recomprueba en la configuración publicada (I141-145).
     - —
   * - I141-01b
     - 1.4.1, §1; reiterada con cambio de alcance en §166
     - Restricción
     - No finalizar por hitos parciales (una investigación, una campaña de agentes, un documento, una compilación, una matriz, una restricción o una decisión pendiente) mientras existan actividades independientes ejecutables, preservando los resultados y delimitando lo condicionado
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La ejecución cerró tras integrar los diez frentes, la auditoría con tres pasadas y la publicación; las obligaciones abiertas al cierre eran solo las de cierre y las conductas sin rastro (declarado en la respuesta final)
     - Evidencia no localizada: no versionada por diseño (la respuesta final no se versiona); los datos son recuperables de las autoridades y registros en ``3a96c90`` (``closure-1-4-1-checks.json``, ``closure-1-4-1-clean-clone.json``, RUN-1.4.1 y plan de continuidad, §14)
   * - I141-04
     - 1.4.1, §4
     - Actividad
     - Usar el escenario del curso universitario como escenario central, analizar otros escenarios representativos y contrastarlos con los vigentes, sin convertir sus pasos en casos de uso
     - Casos de uso y flujos
     - ``SATISFIED``
     - Pasos del escenario aplicados: :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §10 (puntos 4 a 16); :doc:`capacidades </analysis/capabilities>`, §11 y §12 (paso 19 y «no obliga a doblar para traducir»); :doc:`interesados y necesidades </business/stakeholders-and-needs>`, NEED-13 (§4 de la 1.4.1); :doc:`trazabilidad </requirements/traceability>`, §12 (paso 19). Contraste con los escenarios vigentes: ES-09 (escenario central) y ES-10 (equipo vinculado) en la tabla de escenarios de los :doc:`procesos </analysis/processes>`, junto a ES-01 a ES-08. Ningún UC nuevo: verificador de requisitos sobre ``1f3500a`` con 43 UC, como en ``37c76d4``
     - —
   * - I141-05
     - 1.4.1, §5; reiterada con cambio de alcance en §143
     - Restricción
     - Durante la 1.4.1: sin funcionalidades ni casos de uso nuevos, aplicaciones de ehangor, repositorios, servidor de inferencia, sistema de coordinación, procesamiento distribuido, selección definitiva de lenguaje, runtime o modelos, diseño de APIs, servicios, clases o componentes, cambios no autorizados de decisiones aprobadas, dependencias de producto para experimentar, alternativas convertidas en decisiones, rediseño de la infraestructura documental ni 1.5.0
     - Propósito y restricciones
     - ``SATISFIED``
     - ``git diff --stat 37c76d4 1f3500a -- ehangor tools scripts pyproject.toml uv.lock``: vacío; ningún ``.gitmodules`` ni binario o peso añadido (``git diff --name-status``: solo ``.rst``, ``.puml``, ``.svg``, ``.csv`` y un ``.json`` de evidencia); verificador de requisitos sobre ``1f3500a``: 43 UC, 41 flujos básicos, 396 alternativos y de excepción, 213 pasos, 133 FR, 137 criterios, 55 BR, 76 SUP y 28 D, como en ``37c76d4`` (R pasa de 42 a 53 por los riesgos R-43 a R-53, I141-119); registro de decisiones sin cambios; ADR-0032 interpretado sin revocarse (I141-52); un único repositorio. Evaluada sobre ``1f3500a``; se recomprueba en la configuración publicada (I141-145).
     - —
   * - I141-07
     - 1.4.1, §7
     - Actividad
     - Recuperar el estado inicial (ubicación, rama, árbol, cambios, *stash*, ramas, remotos, ``develop`` y ``origin/develop``, configuración de la 1.4.0, instrucciones persistentes, decisiones, frontera y obligaciones pendientes) sin asumir el HEAD antecedente ni restaurar configuraciones antiguas
     - Gestión de configuración
     - ``PARTIAL``
     - ``develop`` = ``origin/develop`` = ``37c76d45042dd678dcee58c89f52bf57d30c886f`` comprobado al empezar con ``git fetch`` y ``git rev-parse`` (I140-181b, ``6c8fa8f``); ``main`` = ``2409ffe``; árbol limpio; rama de trabajo creada desde ``37c76d4``; asentado en el :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.1 (``4720ff4``); obligaciones pendientes de la 1.4.0 reconciliadas (I141-11); frontera recuperada del :doc:`plan de continuidad </project-management/continuity-plan>`, §13
     - Pendiente de instrucciones anteriores: el estado inicial de *stash*, *worktrees* y hooks de la 1.4.1 no se registró y no puede reconstruirse; el defecto se corrigió desde RUN-1.4.2, que registra el estado inicial completo
   * - I141-08a
     - 1.4.1, §8
     - Restricción
     - Sin operaciones destructivas (``git reset --hard``, ``git clean -fd``, push forzado o equivalentes), sin descartar cambios desconocidos ni eliminar ramas con trabajo no integrado
     - Gestión de configuración
     - ``NOT_VERIFIED``
     - Indicio, no prueba: ``37c76d4`` es antecesor de ``1f3500a``; las ocho ramas ``ws/*`` integradas se conservan en local y sus trabajos entraron por fusiones (``f651134`` a ``671675a``); ``develop`` y ``main`` sin cambios
     - Evidencia insuficiente: una operación destructiva local no deja rastro en el historial integrado
   * - I141-08b
     - 1.4.1, §8
     - Actividad
     - Identificar y preservar el trabajo existente distinguiendo integrado, publicado, local, pendiente de integración, evidencia temporal, productos documentales, referencias externas y cambios de origen indeterminado, con los mecanismos existentes
     - Gestión de configuración
     - ``SATISFIED``
     - Trabajo de los frentes preservado por fusión sin reescritura en la rama de trabajo; evidencia temporal de los agentes fuera del repositorio por diseño (:doc:`coordinación de agentes </project-management/agent-coordination>`, §7) y su contenido con autoridad asentado en las seis investigaciones; referencias externas sin cambios atribuibles (I141-16b); material recuperado, duplicados, copias sin Git y artefactos experimentales clasificados en el :doc:`inventario de referencias </knowledge-base/research/reference-inventory>`, §13 (``b762cf2``); configuración inicial en RUN-1.4.1
     - —
   * - I141-09
     - 1.4.1, §9; reiterada con cambio de alcance en §129
     - Obligación
     - Identificar las autoridades vigentes de visión, estrategia, interesados, necesidades, objetivos, capacidades, procesos, contexto, modelo, diccionario, reglas, UC, FR, SUP, trazabilidad, referencias, investigaciones, riesgos, decisiones, obligaciones, cualificación y continuidad, e incorporar la investigación en ellas sin autoridades paralelas
     - Arquitectura documental
     - ``SATISFIED``
     - Las investigaciones nuevas están en ``doc/knowledge-base/research/`` con su relación con las autoridades (:doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §1; :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §1; :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §1; :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §1) y sus propuestas para autoridades compartidas; lo aceptado se asentó en las autoridades existentes: visión 2.1 y necesidades (``d4a19db``), capacidades §11 a §14 (``27cc1e5``), trazabilidad §12 (``6e2361e``), reglas §7 (``feff325``), modelo conceptual y diccionario (``bd2ac76``, ``3c5b04e``), riesgos (``cee766a``), análisis de requisitos §16.8 y diseño §18.6 (``01c8238``); ninguna visión, catálogo de necesidades o modelo paralelo (``git diff --name-status 37c76d4 1f3500a``)
     - —
   * - I141-10
     - 1.4.1, §10
     - Actividad
     - Reconstruir las poblaciones vigentes desde sus autoridades e identificar diferencias con los antecedentes, sin imponerlos ni confundir aceptado, implementado, verificado y cualificado
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - :doc:`plan de continuidad </project-management/continuity-plan>`, §14.6: los trece antecedentes del §10 con su valor vigente y su lectura (38 UC aceptados de 43 identificadores; los 43 FR del «alcance básico» son los implementados; NEED-13 eleva las necesidades a 13; 28 conceptos, 39 relaciones y 16 invariantes; modelos de estados, sucesos e interacciones sin cambios); verificador de requisitos (I141-05)
     - —
   * - I141-11
     - 1.4.1, §11
     - Actividad
     - Reconciliar las obligaciones anteriores: asentar las demostrables (publicación, evidencia preservada), conservar las restricciones restantes y no cambiar estados para obtener una métrica, sin desplazar la investigación
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - Publicación de la 1.4.0 asentada (``6c8fa8f``): de 145 obligaciones I140 ``SATISFIED`` (las del antecedente del §11) a 148, con I140-08c, I140-181b e I140-182; I140-218, I140-223 e I140-230 pasan de ``PENDING`` a ``NOT_VERIFIED`` (respuesta no versionada); I140-147b sigue ``PARTIAL`` (Windows nativo). Corrección focalizada de filas con cifras desactualizadas (BRF-01 a BRF-12, poblaciones del modelo conceptual, ``ab88299``); preguntas abiertas del dominio en el :doc:`modelo conceptual </analysis/domain-model>`, §9 (Q1 a Q17); I100-33 sigue abierto (AC-03)
     - —
   * - I141-12
     - 1.4.1, §12
     - Obligación
     - Recuperar BRF-01 a BRF-12, reconciliar la población de 55 reglas con sus disposiciones y contrastar el criterio de identidad de la 1.4.1 con la convención vigente, sin renumerar ni adelantar la reconciliación semántica
     - Jerarquía de requisitos
     - ``SATISFIED``
     - :doc:`reglas de negocio </requirements/business-rules>`, §7 (``feff325``): grupos recuperados (§7.1), población frente a disposiciones (§7.2: 39 reglas en algún grupo, 16 en ninguno), criterio de identidad frente al §27.2 (§7.3) y efecto de los candidatos (§7.4); ningún texto, tipo, estado ni identificador de regla cambia (55 BR en el verificador)
     - —
   * - I141-13
     - 1.4.1, §13
     - Actividad
     - Recuperar exhaustivamente las referencias de ``/tmp/`` (repositorios, *worktrees*, clones, copias, distribuciones, material documental, experimental, histórico y metodológico, duplicados e indisponibles), sin limitarse a la lista dada ni reclonar lo utilizable
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inventario de referencias </knowledge-base/research/reference-inventory>`, §13 (``b762cf2``): las 13 referencias del §13 localizadas, 33 recuperadas, duplicados (VidBee, whisper.cpp, AAR de ``lvs-aar``), copias sin Git, artefactos experimentales y referencias inaccesibles; procedencia de dos copias de Thyrox registrada como inferencia
     - —
   * - I141-14
     - 1.4.1, §14
     - Entregable
     - Inventario de referencias ampliado con los veinte campos por referencia pertinente, de modo que la desaparición de la copia local no pierda identidad ni conocimiento
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inventario de referencias </knowledge-base/research/reference-inventory>`, §14 (``b762cf2``) y métricas del §146 (``4b971c4``): 87 referencias en siete clases con los veinte campos (campos 1 a 13 y 14 a 20 en dos tablas por clase), commit completo, profundidad, *sparse*, licencia por componente, autoridad, hallazgos, disposición e investigación pendiente
     - —
   * - I141-15a
     - 1.4.1, §15
     - Obligación
     - Adquirir solo lo necesario: comprobar existencia e investigación previa, revisión requerida, suficiencia de la copia, duplicados y coste, con clones parciales o superficiales y historial solo cuando la pregunta lo requiere
     - Investigación externa
     - ``SATISFIED``
     - Profundidad y forma de cada clon registradas (``--depth 1``, ``--filter=blob:none``, *sparse*): :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §2; :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §1.2; :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §2; :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §2; VoiceBlueprintPro y Electron Cash sin reclonar (historial completo existente, :doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §1; :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §3.1); clon completo propio de whisper.cpp solo para compilar el experimento (:doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §11); ONNX Runtime no clonable y tratado con evidencia documental (:doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §1.2)
     - —
   * - I141-15b
     - 1.4.1, §15; reiterada en §125 y §163
     - Restricción
     - No solicitar autorización individual para clonar referencias públicas pertinentes ni decisiones del Responsable mientras existan investigaciones independientes ejecutables, ni convertir hallazgos en solicitudes de autorización
     - Propósito y restricciones
     - ``NOT_VERIFIED``
     - Indicio, no prueba: ninguna autoridad de ``1f3500a`` registra una solicitud de autorización de la 1.4.1; las decisiones reservadas se acumulan como propuestas en las investigaciones (por ejemplo, :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §12) sin detener otros frentes
     - Evidencia insuficiente: la conducta no deja rastro en el repositorio ni en Git
   * - I141-16a
     - 1.4.1, §16; reiterada con cambio de alcance en §143
     - Restricción
     - Mantener las referencias como fuentes: sin submódulos, dependencias, componentes, paquetes, ``vendor/``, código incorporado, servicios ni *providers* obligatorios, sin pesos ni binarios en Git, y con necesidad, procedencia, licencia, integridad y coste determinados para lo que un experimento adquiere
     - Dependencias externas
     - ``SATISFIED``
     - ``git diff --name-status 37c76d4 1f3500a``: ningún ``.gitmodules``, ``vendor/``, binario ni peso; ``pyproject.toml`` y ``uv.lock`` sin cambios; los pesos del experimento (``ggml-tiny.en`` y ``ggml-base.en``, 77,7 MB y 148,0 MB) quedan fuera del repositorio con revisión, SHA-256 y licencia registrados en :download:`whisper-cpp-cpu-transcription.json <../quality/experiments/whisper-cpp-cpu-transcription.json>`. Evaluada sobre ``1f3500a``; se recomprueba en la configuración publicada (I141-145).
     - —
   * - I141-16b
     - 1.4.1, §16
     - Restricción
     - No modificar ni publicar cambios en repositorios externos ni ejecutar scripts de instalación desconocidos sin inspeccionarlos, ni descargar indiscriminadamente artefactos de varios gigabytes
     - Investigación externa
     - ``NOT_VERIFIED``
     - Indicio, no prueba: las investigaciones declaran lectura estática y whisper.cpp se compiló fuera del árbol de su clon y la multiplexación se hizo sobre archivos sintéticos (:doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §11; :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §6); los pesos descargados suman 225,7 MB (:download:`whisper-cpp-cpu-transcription.json <../quality/experiments/whisper-cpp-cpu-transcription.json>`)
     - Evidencia insuficiente: una modificación local de una referencia o la ejecución de un script no dejan rastro en este repositorio
   * - I141-17
     - 1.4.1, §17
     - Obligación
     - Preservar los resultados en las autoridades de ehangor con evidencia que permita identificar la referencia y su revisión, localizar los símbolos, comprender el comportamiento, reproducir las comprobaciones, conocer las restricciones y continuar desde la frontera
     - Verificación y evidencia
     - ``SATISFIED``
     - Las seis investigaciones citan commit completo, ``ruta:línea`` y símbolo, clasifican la evidencia y cierran con sus limitaciones y frontera (:doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §21; :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §12; :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §13; :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §18; :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §14; :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §15); el experimento conserva órdenes, entradas con SHA-256 y resultados (:download:`whisper-cpp-cpu-transcription.json <../quality/experiments/whisper-cpp-cpu-transcription.json>`). La identidad de las referencias en el inventario se evalúa en I141-14
     - —
   * - I141-18
     - 1.4.1, §18
     - Obligación
     - Investigación diferencial: recuperar lo investigado, lo respondido y la evidencia, comprobar su vigencia y contradicciones y ampliar solo donde aporte, sin investigaciones superficiales
     - Investigación externa
     - ``SATISFIED``
     - :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §3.1 (qué estaba respondido y qué se amplía; corrección de la versión de Chaquopy asentada en ``01c8238``); :doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §1.1 (atribución histórica de VoiceStudio); :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §2 (investigaciones previas de LibVLCSharp y vlc-android); :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §6 (verificación de las cifras de la instrucción)
     - —
   * - I141-19
     - 1.4.1, §19
     - Obligación
     - Investigar las referencias prioritarias desde las perspectivas aplicables (funcional a aplicabilidad) sin declarar completa una perspectiva con documentación introductoria
     - Investigación externa
     - ``SATISFIED``
     - :doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §3 (cobertura por perspectiva; la dinámica se declara no ejecutada); :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §4 y §9 (soporte declarado frente a ejecución efectiva); :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §3
     - —
   * - I141-20
     - 1.4.1, §20
     - Obligación
     - Reconstruir los comportamientos relevantes (entrada, contratos, flujo, transformaciones, estados, persistencia, errores, cancelación, recuperación y pruebas) sin cadenas de llamadas supuestas ni interfaces inventadas
     - Investigación externa
     - ``SATISFIED``
     - :doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §11 (transcribir, traducir, doblar y recuperar) y §12 (pruebas, no ejecutadas); :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §3.3 (integración Python–Kotlin); :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §4.2 (ciclo de ejecución de los runtimes); la discrepancia del enlace JNI de VoiceBlueprintPro queda como inferencia no verificada (:doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §10.3)
     - —
   * - I141-21
     - 1.4.1, §21
     - Obligación
     - Distinguir afirmación del proyecto, observación documental o de código, pruebas existentes o ejecutadas, resultado experimental, inferencia, evaluación de aplicabilidad, propuesta y decisión
     - Verificación y evidencia
     - ``SATISFIED``
     - :doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §1.2; :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §2; :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §1.1; :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §12; las demás clasifican cada hallazgo en sus tablas de disposición
     - —
   * - I141-22
     - 1.4.1, §22
     - Obligación
     - Evaluar la aplicabilidad de cada hallazgo relevante (problema, actor, capacidad, mecanismo, evidencia, alternativas, ventajas, restricciones, cobertura, disposición y trazabilidad)
     - Aplicabilidad
     - ``SATISFIED``
     - :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §11.1; :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §10; :doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §15 y §16 (lo que no se adapta); :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §12 y §13
     - —
   * - I141-23
     - 1.4.1, §23
     - Obligación
     - VoiceBlueprintPro como referencia funcional principal, con identidad, remoto, revisión, historial, licencia y estado comprobados y sin atribuirle lo observado solo en VoiceStudio, cuya procedencia histórica se conserva
     - Investigación externa
     - ``SATISFIED``
     - :doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §1 (``/tmp/VoiceBlueprintPro``, ``main`` = ``e9a2a637d8710dfa7106c988c50be9525ce6d768``, remoto y licencia por componente) y §1.1 (atribución separada de VoiceStudio; por ejemplo, la validación de SRT existe en VoiceStudio y no en VoiceBlueprintPro)
     - —
   * - I141-24
     - 1.4.1, §24; reiterada con cambio de alcance en §25 a §31
     - Obligación
     - Investigar a fondo VoiceBlueprintPro (propósito, actores, actividades, funcionalidades implementadas, experimentales y declaradas, plataformas, dependencias, limitaciones, licencias, evolución) con transcripción, traducción, subtítulos, voz, doblaje, organización y persistencia, e inferencia nativa, documentando lo que no se adapta y lo que no implementa
     - Investigación externa
     - ``SATISFIED``
     - :doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`: §2 y §2.1 (alcance por grado de corroboración), §4 (transcripción), §5 (traducción, propósito y varias traducciones sin repetir el ASR), §6 (subtítulos; tiempos estimados distinguidos), §7 (voz; clonación condicionada al consentimiento, sin requerimiento), §8 (doblaje y uso independiente de intermedios), §9 (esquemas reales; trabajo distinto de proyecto), §10 (inferencia; ausencias documentadas), §16 (lo que no se adapta) y §20 (referencias para lo que no cubre)
     - —
   * - I141-33
     - 1.4.1, §33
     - Obligación
     - Recuperar las necesidades vigentes (NEED-04 a NEED-07) y reconciliar las siete necesidades declaradas por el Responsable como dirección del producto, distinguiendo declaración, aprobación de alcance, validación y viabilidad
     - Negocio y producto
     - ``SATISFIED``
     - :doc:`interesados y necesidades </business/stakeholders-and-needs>` (``d4a19db``): NEED-04 a NEED-07 declaradas por el Responsable y no validadas por usuarios externos; NEED-05 incluye la transcripción completa como producto; NEED-13 nueva (consumo multilingüe); :doc:`visión </product/vision>` 2.1 (cabecera y §14) sin tecnología seleccionada
     - —
   * - I141-34
     - 1.4.1, §34
     - Obligación
     - Contrastar los cinco dominios funcionales con las capacidades como perspectivas de análisis, sin convertirlos en paquetes, módulos ni contextos
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`capacidades </analysis/capabilities>`, §11 (``27cc1e5``): dominio frente a capacidades y capacidades frente a dominios; Media Consumption solo con C19 candidata
     - —
   * - I141-35
     - 1.4.1, §35
     - Obligación
     - Reconciliar C19 con la necesidad de consumo multilingüe e investigar la navegación sincronizada entre video, audio, transcripción y subtítulos, sin implementar un reproductor por semejanza
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`capacidades </analysis/capabilities>`, §12 (estado, representación, propuesta y relaciones de la navegación sincronizada); NEED-13 en :doc:`interesados y necesidades </business/stakeholders-and-needs>` (``d4a19db``); :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §5 y §10
     - —
   * - I141-36
     - 1.4.1, §36; reiterada con cambio de alcance en §37
     - Obligación
     - Contrastar individualmente los 56 candidatos funcionales con UC, flujos, FR, BR, SUP y capacidades por propósito, actor, comportamiento y resultado, con su disposición y autoridad, sin crear UC ni relacionar por nombre
     - Trazabilidad
     - ``SATISFIED``
     - :doc:`trazabilidad </requirements/traceability>`, §12 (``6e2361e``): método (§12.1), disposición individual (§12.2) y sumas (§12.3: 29 ``ALREADY_COVERED``, 19 ``EXTENDS_EXISTING``, 3 ``NEW_CANDIDATE``, 5 ``DEFERRED``); los identificadores A-01 a G-08 se escriben como literales de control, sin identidad en el repositorio
     - —
   * - I141-38
     - 1.4.1, §38
     - Obligación
     - Recuperar los contratos de UC-33 a UC-40 y UC-42 y los UC relacionados, con cobertura, omisiones, contradicciones y dependencias para la 1.5.0, sin inventar denominaciones
     - Casos de uso y flujos
     - ``SATISFIED``
     - :doc:`trazabilidad </requirements/traceability>`, §12.4 (contratos recuperados) y §12.5 (cobertura, omisiones, contradicciones y dependencias, como propuestas para la 1.5.0)
     - —
   * - I141-39
     - 1.4.1, §39
     - Obligación
     - Investigar la transcripción como producto independiente (formas, segmentos, hablantes, tiempos, idioma, procedencia, revisiones, relaciones y exportación) y qué capacidades necesitan marcas temporales
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`capacidades </analysis/capabilities>`, §14; :doc:`modelo conceptual </analysis/domain-model>`, §2.6 y §4.23 (``bd2ac76``); :doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §4 y §14; DV-16 del :doc:`diccionario del dominio </analysis/domain-dictionary>`
     - —
   * - I141-40
     - 1.4.1, §40; reiterada con cambio de alcance en §41
     - Obligación
     - Investigar la traducción técnica, para estudio, bilingüe, para voz y para doblaje, con criterios de fidelidad, terminología y naturalidad y metodologías de evaluación, y cómo conservar traducciones de distinto propósito sin sustituirlas
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §7.2 (evaluación de la traducción técnica); :doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §5; :doc:`modelo conceptual </analysis/domain-model>`, §2.6 (propósito de la traducción); :doc:`reglas de negocio </requirements/business-rules>`, §7.4 (propuestas sin identificador para la 1.5.0)
     - —
   * - I141-42
     - 1.4.1, §42
     - Obligación
     - Reconciliar los quince productos de información como candidatos conceptuales (conceptos, especializaciones, representaciones, atributos, resultados o no aplicables) sin convertirlos en esquema de almacenamiento
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`modelo conceptual </analysis/domain-model>`, §2.6 y vista §7.4 (``bd2ac76``, ``domain-model-information-products.puml``); :doc:`capacidades </analysis/capabilities>`, §14 (lectura de los quince productos)
     - —
   * - I141-43
     - 1.4.1, §43
     - Obligación
     - Investigar formatos por finalidad (video, audio, contenedores, transcripciones, traducciones, subtítulos, glosarios, notas) sin imponer un formato único ni confundirlos con el estándar RST interno
     - Investigación externa
     - ``SATISFIED``
     - :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §9
     - —
   * - I141-44
     - 1.4.1, §44
     - Obligación
     - Investigar las dieciséis alternativas de reproducción multilingüe y diferenciar reproducción, multiplexación, remultiplexación, decodificación, codificación, renderizado y transformaciones
     - Investigación externa
     - ``SATISFIED``
     - :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §3 y §4; experimento de multiplexación sin recodificar, §6 (MKV con ``-c copy``; MP4 exige ``mov_text``)
     - —
   * - I141-45
     - 1.4.1, §45
     - Obligación
     - Investigar capacidades de comprensión multimodal y las necesidades que podrían justificarlas, sin incorporar generación de imágenes ni chat por imitación
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`capacidades </analysis/capabilities>`, §13 (CAP-AI-11 diferida sin necesidad; CAP-AI-12 como ampliación); :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §5.2 (Video Moment Finder) y §10
     - —
   * - I141-46
     - 1.4.1, §46
     - Obligación
     - Recuperar y adquirir las referencias multimedia (VLC, VLC Android, VLC iOS, LibVLCSharp, mpv, FFmpeg, Kodi, Jellyfin, Opal, Seal, yt-dlp), verificar URL e identidad y evaluar su contribución con profundidad proporcional
     - Investigación externa
     - ``PARTIAL``
     - :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §2: identidad, commit y licencia de diez referencias; Opal solo como candidato (``opal-mediaplayer``) con su licencia ``LicenseRef-NO-AI-1.0``, inspección detenida en la identidad
     - Decisión del Responsable: confirmar si ``opal-mediaplayer`` es el proyecto que la instrucción llama «Opal» y si su licencia permite investigar su código (:doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §12)
   * - I141-47
     - 1.4.1, §47
     - Obligación
     - Preservar ADR-0039 y la ubicación gestionada de FFmpeg, diferenciar ejecutable, bibliotecas, códecs, contenedores, filtros y operaciones y determinar qué necesita el producto, sin dependencias nuevas
     - FFmpeg
     - ``SATISFIED``
     - :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §7, §7.1 y §7.2; ``git diff 37c76d4 1f3500a -- ehangor scripts``: vacío (obtención y resolución de FFmpeg sin cambios)
     - —
   * - I141-48
     - 1.4.1, §48
     - Obligación
     - Investigar la aceleración multimedia solo para operaciones pertinentes, distinguiéndola de la aceleración de inferencia, sin hacer obligatoria VA-API
     - Investigación externa
     - ``SATISFIED``
     - :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §8; :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §5 (hardware, backend y runtime separados)
     - —
   * - I141-49
     - 1.4.1, §49; reiterada con cambio de alcance en §50
     - Obligación
     - Investigar diferencialmente Electron Cash (núcleo, interfaces, paquetes, plugins, Android, iOS, escritorio, construcción, distribución, pruebas) y su integración Python en Android e iOS, sin adoptar una configuración histórica como vigente
     - Investigación externa
     - ``SATISFIED``
     - :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §3 (``eb43136013ee6eec5613563c682b40795ede608e``): componentes (§3.2), Chaquopy y puente Kotlin (§3.3), cadena Android vigente (§3.4), cadena iOS histórica no vigente (§3.5), escritorio (§3.6) y lo específico frente a lo general (§3.7); corrección de la versión de Chaquopy en el análisis de requisitos, §16.8 (``01c8238``)
     - —
   * - I141-51
     - 1.4.1, §51
     - Obligación
     - Preservar las cuatro perspectivas (núcleo, integración de plataforma, aplicación, construcción y distribución) más la ejecución intensiva, sin confundir organización de repositorios con componentes o artefactos
     - Investigación externa
     - ``SATISFIED``
     - :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §5
     - —
   * - I141-52
     - 1.4.1, §52
     - Obligación
     - Recuperar la decisión de motor único multiplataforma y documentar sus interpretaciones y consecuencias sin revocarla
     - Investigación externa
     - ``SATISFIED``
     - :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §6 (ADR-0032 solo interpretado; cabecera «Autoridades afectadas»)
     - —
   * - I141-53
     - 1.4.1, §53
     - Obligación
     - Comparar las estrategias de las referencias (núcleo compartido, aplicaciones nativas, frameworks, bibliotecas, procesos, servicios, equipos vinculados) con lo que resuelven y sus compromisos
     - Investigación externa
     - ``SATISFIED``
     - :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §7; :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §8
     - —
   * - I141-54
     - 1.4.1, §54
     - Obligación
     - Evaluar monorepo, multirepo y organización híbrida sin crear repositorios ni fijar la organización definitiva del código
     - Investigación externa
     - ``SATISFIED``
     - :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §8; ningún repositorio nuevo (I141-05)
     - —
   * - I141-55
     - 1.4.1, §55
     - Obligación
     - Investigar la construcción y distribución en Windows (SDK, MSVC, CMake, DLL, EXE, MSI, MSIX, firma, arquitecturas, actualización) con las restricciones de cualificación nativa, sin declarar verificada una ejecución inspeccionada solo en Linux
     - Investigación externa
     - ``SATISFIED``
     - :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §9.1 (lectura documental y de configuración, sin ejecución en Windows); restricción vigente en I140-147b
     - —
   * - I141-56
     - 1.4.1, §56
     - Obligación
     - Investigar la construcción y distribución en Linux (compiladores, bibliotecas, AppImage, DEB, RPM, Flatpak, arquitecturas, drivers, backends)
     - Investigación externa
     - ``SATISFIED``
     - :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §9.2
     - —
   * - I141-57
     - 1.4.1, §57
     - Obligación
     - Investigar la construcción y distribución en macOS (Xcode, SDK, Apple Silicon, APP, DMG, PKG, firma, notarización, Metal, MLX, Core ML)
     - Investigación externa
     - ``SATISFIED``
     - :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §9.3
     - —
   * - I141-58
     - 1.4.1, §58
     - Obligación
     - Investigar y diferenciar la cadena Android (SDK, NDK, Gradle, CMake, JNI, ABI, APK, AAB, WorkManager, servicios en primer plano, MediaCodec, permisos, memoria, temperatura, batería) y cómo las referencias integran bibliotecas nativas de inferencia
     - Investigación externa
     - ``SATISFIED``
     - :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §9.4 y §9.6; :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §10.1
     - —
   * - I141-59
     - 1.4.1, §59
     - Obligación
     - Investigar y diferenciar la cadena iOS e iPadOS con las herramientas de Apple (Xcode, Swift, XCFrameworks, IPA, Metal, Core ML, BackgroundTasks, Jetsam, sandbox, firma, descarga de modelos, restricciones al código ejecutable)
     - Investigación externa
     - ``SATISFIED``
     - :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §9.5 y §9.6; :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §10.1
     - —
   * - I141-60
     - 1.4.1, §60
     - Obligación
     - Distinguir los artefactos (fuentes, dependencias, bibliotecas, ejecutables, paquetes, pesos, tokenizers, configuraciones, catálogo, datos, resultados, temporales) y su ciclo de distribución, sin almacenarlos indiscriminadamente en Git ni extender las decisiones de FFmpeg a modelos y runtimes
     - Investigación externa
     - ``SATISFIED``
     - :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §10
     - —
   * - I141-61
     - 1.4.1, §61
     - Entregable
     - Inventario verificado de las 22 referencias de aplicación, con identidad, disponibilidad y ubicación oficial, sin inventar acceso ni comportamiento
     - Investigación externa
     - ``SATISFIED``
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §3 (22 identidades con URL, rama y commit o ausencia de código público) y §7 (aplicaciones sin código público)
     - —
   * - I141-62
     - 1.4.1, §62; reiterada con cambio de alcance en §68
     - Obligación
     - Clasificar cada aplicación (plataformas, código, licencia, estado, ejecución, framework, integración, runtimes, formatos, modelos, aceleradores, descarga, memoria, recuperación, multimodalidad, Internet, otros equipos, aplicabilidad) distinguiendo soporte declarado de ejecución efectiva, con profundidad proporcional para las demás
     - Investigación externa
     - ``SATISFIED``
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §4.1 a §4.3, §6 (otras aplicaciones) y §9
     - —
   * - I141-63
     - 1.4.1, §63
     - Obligación
     - Investigación profunda de PocketPal AI (React Native, ``llama.rn``, ``whisper.rn``, JSI, JNI, iOS, administración, descarga, verificación, carga, contexto, cancelación, benchmarks, dispositivos)
     - Investigación externa
     - ``SATISFIED``
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §5.1
     - —
   * - I141-64
     - 1.4.1, §64
     - Obligación
     - Investigación profunda de Google AI Edge Gallery (organización, Android, iOS si hay código, LiteRT-LM, modelos, funcionalidades declaradas comprobadas en la revisión, aceleradores) sin presuponer paridad
     - Investigación externa
     - ``SATISFIED``
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §5.2
     - —
   * - I141-65
     - 1.4.1, §65
     - Obligación
     - Investigar Alibaba MNN (motor, aplicaciones, inferencia LLM y multimodal, cuantización, memoria, backends, construcción) y la relación entre modelo, runtime y hardware
     - Investigación externa
     - ``SATISFIED``
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §5.3
     - —
   * - I141-66
     - 1.4.1, §66
     - Obligación
     - Investigar AiPaca como separación entre aplicación e inferencia (``llama-server``, procesos, servicios, API local, gestión de modelos, recuperación) frente a una biblioteca integrada
     - Investigación externa
     - ``SATISFIED``
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §5.4
     - —
   * - I141-67
     - 1.4.1, §67
     - Obligación
     - Investigar PrismLocal (JNI, runtime, servicios, SQLite, RAG, embeddings, búsqueda semántica, privacidad) y su aporte a la consulta de transcripciones
     - Investigación externa
     - ``SATISFIED``
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §5.5
     - —
   * - I141-69
     - 1.4.1, §69
     - Obligación
     - Definir y diferenciar on-device, edge, local, local-first, offline, self-hosted, hybrid, inferencia distribuida, *offloading* y adaptación al hardware y a los recursos, sin sinónimos
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §2.1; :doc:`diccionario del dominio </analysis/domain-dictionary>`, §1.1 (``3c5b04e``)
     - —
   * - I141-70
     - 1.4.1, §70
     - Obligación
     - Tratar la IA como capacidad habilitadora: qué actividades la necesitan y cuáles no, sin convertir ehangor en administrador de modelos ni en aplicación de chat
     - Propósito y restricciones
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §2.2; :doc:`capacidades </analysis/capabilities>`, §13; R-48 en la :doc:`lista de riesgos </project-management/risk-list>` (``cee766a``)
     - —
   * - I141-71
     - 1.4.1, §71
     - Obligación
     - Documentar las familias de modelos con compatibilidad, licencias, tamaños y condiciones de fuentes primarias, sin aprobar modelos
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §3
     - —
   * - I141-72
     - 1.4.1, §72; reiterada con cambio de alcance en §73
     - Obligación
     - Inventariar y evaluar los runtimes pertinentes (finalidad, modelos, formatos, cuantizaciones, plataformas, bindings, backends, memoria, carga, cancelación, concurrencia, liberación, errores, pruebas, licencias, limitaciones) sin inferir compatibilidad universal
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §4.1 y §4.2 (diez runtimes con su commit; ONNX Runtime con evidencia documental porque el clon no fue accesible, §1.2)
     - —
   * - I141-74
     - 1.4.1, §74
     - Obligación
     - Separar capacidad, familia, arquitectura, modelo, revisión, pesos, formato, cuantización, tokenizer, configuración, runtime, binding, backend, dispositivo, sistema operativo, operación y resultado
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §5
     - —
   * - I141-75
     - 1.4.1, §75
     - Obligación
     - Verificar las cifras de modelos ligeros como hipótesis (modelo exacto, revisión, formato, cuantización, archivos adicionales), sin declararlas tamaños universales
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §6.1 (origen en el catálogo móvil de VoiceBlueprintPro) y §6.2 (tamaños y SHA-256 contrastados con la fuente en las revisiones fijadas; conflicto de licencia de OmniVoice)
     - —
   * - I141-76
     - 1.4.1, §76
     - Obligación
     - Investigar la cuantización distinguiendo tamaño teórico y real y los casos en que menos bits no mejoran el rendimiento
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §7.1 a §7.3
     - —
   * - I141-77
     - 1.4.1, §77
     - Obligación
     - Investigar las optimizaciones y asignar sus responsabilidades a runtime, modelo, sistema operativo o aplicación, sin convertirlas en mecanismos obligatorios
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §8
     - —
   * - I141-78
     - 1.4.1, §78
     - Obligación
     - Investigar la integración móvil en las referencias (Kotlin y Swift con C/C++, JNI, JSI, interfaces C, XCFrameworks, carga, errores, cancelación) con sus archivos reales, sin inventar rutas
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §10.1; :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §9.6; :doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §10.2
     - —
   * - I141-79
     - 1.4.1, §79
     - Obligación
     - Comparar biblioteca integrada, proceso independiente, servicio local, equipo vinculado y servidor propio sin seleccionar una alternativa
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §10.2; :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §8
     - —
   * - I141-80
     - 1.4.1, §80
     - Obligación
     - Investigar las modalidades de ejecución favoreciendo la local cuando satisfaga calidad y recursos, sin impedir resultados existentes ni equipos autorizados
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §10.3
     - —
   * - I141-81
     - 1.4.1, §81
     - Obligación
     - Determinar necesidades, escenarios, restricciones y alternativas del procesamiento en un equipo vinculado, sin protocolos, APIs ni servidores
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §10.4; R-49 en la :doc:`lista de riesgos </project-management/risk-list>`
     - —
   * - I141-82
     - 1.4.1, §82
     - Obligación
     - Investigar perfiles funcionales proporcionales con dimensionamientos verificables, sin requerimientos de instalación ni ediciones comerciales
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §10.5 (sumas del catálogo frente a las cifras de la instrucción)
     - —
   * - I141-83
     - 1.4.1, §83
     - Obligación
     - Documentar el ciclo de vida de modelos distinguiendo actividades del usuario y responsabilidades internas
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §11.1
     - —
   * - I141-84
     - 1.4.1, §84
     - Obligación
     - Contrastar los estados conceptuales de un modelo como dimensiones no excluyentes, sin implementar una máquina de estados (INSTALLED no equivale a QUALIFIED)
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §11.2; ningún modelo de estados nuevo en el :doc:`modelo de comportamiento </analysis/behavior-models>`
     - —
   * - I141-85
     - 1.4.1, §85
     - Obligación
     - Determinar la información de catálogo para administrar modelos sin elegir su representación
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §11.3
     - —
   * - I141-86
     - 1.4.1, §86
     - Obligación
     - Investigar la descarga bajo demanda frente a la adquisición, reanudación y verificación existentes, sin un segundo sistema de descargas
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §11.4 (la reanudación de descargas de modelos no es un mecanismo existente: corrección del diseño §18.6, ``01c8238``)
     - —
   * - I141-87
     - 1.4.1, §87
     - Obligación
     - Investigar el descubrimiento de hardware distinguiendo detección, disponibilidad, compatibilidad y ejecución demostrada
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §12.1
     - —
   * - I141-88
     - 1.4.1, §88
     - Obligación
     - Investigar los componentes del consumo de memoria sin usar el tamaño de descarga como RAM necesaria
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §12.2; mediciones de memoria residente del experimento (:download:`whisper-cpp-cpu-transcription.json <../quality/experiments/whisper-cpp-cpu-transcription.json>`)
     - —
   * - I141-89
     - 1.4.1, §89
     - Obligación
     - Investigar la admisión por recursos y las alternativas ante insuficiencia, sin reducir en silencio la calidad requerida
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §12.3
     - —
   * - I141-90
     - 1.4.1, §90
     - Obligación
     - Diferenciar selección de modelo, runtime, backend y destino, admisión y política de ejecución, sin convertirlos en componentes
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §12.4
     - —
   * - I141-91
     - 1.4.1, §91
     - Obligación
     - Determinar si la concurrencia y el ciclo de vida de recursos requieren mecanismos, sin reproducir los de otros productos sin necesidad demostrada
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §12.5
     - —
   * - I141-92
     - 1.4.1, §92
     - Obligación
     - Investigar el procesamiento por partes de contenido extenso con ventanas y segmentaciones alternativas, sin imponer una ventana por imitación
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §13.1
     - —
   * - I141-93
     - 1.4.1, §93
     - Obligación
     - Distinguir la segmentación física de la semántica (solapamiento, continuidad, duplicados, tiempos, identidad, reconciliación)
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §13.2; Segment (DC-26) en el :doc:`modelo conceptual </analysis/domain-model>`, §4.22
     - —
   * - I141-94
     - 1.4.1, §94
     - Obligación
     - Investigar qué preservan los *checkpoints* de las referencias y qué hace falta para continuar sin repetir operaciones válidas
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §13.3; :doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §10.2 (punto de control de Android) y §11.4
     - —
   * - I141-95
     - 1.4.1, §95
     - Obligación
     - Investigar escenarios de recuperación distinguiendo recuperación, reanudación, reintento y nueva ejecución
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §13.4; :doc:`modelo conceptual </analysis/domain-model>`, §2.8
     - —
   * - I141-96
     - 1.4.1, §96
     - Obligación
     - Investigar la validez de un resultado ante cambios, sin regenerarlo todo ni reutilizar resultados de validez no establecida
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §13.5; IN-14 a IN-16 candidatas en el :doc:`modelo conceptual </analysis/domain-model>`, §6
     - —
   * - I141-97
     - 1.4.1, §97
     - Obligación
     - Recuperar los mecanismos de ehangor (cola, job, reintentos, cancelación, recuperación, persistencia, estados, descargas, integridad) y su cobertura, sin una segunda cola, sistema de trabajos o de recuperación
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §13.6 (observación del código de ``ehangor/jobs/`` en ``37c76d4``); :doc:`modelo conceptual </analysis/domain-model>`, §2.8
     - —
   * - I141-98
     - 1.4.1, §98
     - Obligación
     - Recuperar e investigar las referencias de cualificación (metodología, fuentes, disponibilidad) sin presentar resultados publicados como reproducidos por ehangor
     - Investigación externa
     - ``SATISFIED``
     - :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §2 y §5 (regla del §98 aplicada)
     - —
   * - I141-99
     - 1.4.1, §99
     - Obligación
     - Investigación profunda de PocketPal Device Rules (clasificación, SoC, memoria, umbrales, exclusiones, Qwen3.5-9B) sin adoptar sus categorías ni sus umbrales de chat
     - Investigación externa
     - ``SATISFIED``
     - :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §3.1 a §3.6
     - —
   * - I141-100
     - 1.4.1, §100
     - Obligación
     - Investigar XeBench y lo adaptable a la cualificación de ehangor
     - Investigación externa
     - ``SATISFIED``
     - :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §4
     - —
   * - I141-101
     - 1.4.1, §101
     - Obligación
     - Desagregar la unidad de cualificación y distinguir compatibilidad, ejecución, cualificación y recomendación
     - Verificación y evidencia
     - ``SATISFIED``
     - :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §6; :doc:`diccionario del dominio </analysis/domain-dictionary>`, §1.1 y DV-17
     - —
   * - I141-102
     - 1.4.1, §102
     - Obligación
     - Investigar métricas por dominio sin umbrales arbitrarios
     - Verificación y evidencia
     - ``SATISFIED``
     - :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §7.1
     - —
   * - I141-103
     - 1.4.1, §103
     - Obligación
     - Investigar un corpus representativo con material de uso permitido, sin distribuir contenido de terceros sin revisar sus condiciones
     - Verificación y evidencia
     - ``SATISFIED``
     - :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §8 (LibriSpeech dev-clean, CC BY 4.0, para el experimento; corpus técnico propio pendiente)
     - —
   * - I141-104
     - 1.4.1, §104
     - Obligación
     - Documentar un procedimiento experimental reproducible y ejecutar experimentos aislados y justificados, sin tratar la falta de hardware móvil como bloqueo general
     - Verificación y evidencia
     - ``SATISFIED``
     - :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §9 y §11; :download:`whisper-cpp-cpu-transcription.json <../quality/experiments/whisper-cpp-cpu-transcription.json>` (whisper.cpp ``79b11911`` en CPU, tres repeticiones por modelo); :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §6 (multiplexación con FFmpeg)
     - —
   * - I141-105
     - 1.4.1, §105
     - Obligación
     - Contrastar los veredictos candidatos con las categorías existentes sin declarar incompatible lo no verificado ni cualificado un modelo por responder
     - Verificación y evidencia
     - ``SATISFIED``
     - :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §10 y §11 (veredicto ``EXECUTABLE_NOT_QUALIFIED`` del experimento)
     - —
   * - I141-106
     - 1.4.1, §106; reiterada con cambio de alcance en §107
     - Obligación
     - Evaluar las licencias por componente (aplicación, runtime, bibliotecas, dependencias, modelos, pesos, tokenizers, datos, voces, resultados, binarios, instaladores) y las obligaciones de GPL, LGPL y AGPL por modalidad, sin abandonar por ellas la investigación
     - Investigación externa
     - ``SATISFIED``
     - :doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §13; :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §7.2; :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §11; :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §14; :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §11; R-52 en la :doc:`lista de riesgos </project-management/risk-list>`
     - —
   * - I141-108
     - 1.4.1, §108
     - Restricción
     - No copiar código de las referencias durante la 1.4.1; preservar el conocimiento conceptual y la evidencia para una eventual implementación propia
     - Investigación externa
     - ``SATISFIED``
     - ``git diff --stat 37c76d4 1f3500a -- ehangor tools scripts``: vacío; las investigaciones citan rutas, líneas y símbolos sin reproducir implementaciones. Evaluada sobre ``1f3500a``; se recomprueba en la configuración publicada (I141-145).
     - —
   * - I141-109
     - 1.4.1, §109
     - Restricción
     - Sin Thyrox como *provider* ni dependencias, contratos o infraestructura de Thyrox en ehangor (AC-04)
     - Thyrox
     - ``SATISFIED``
     - ``pyproject.toml`` y ``uv.lock`` sin cambios en ``37c76d4..1f3500a``; ``git grep -n thyrox -- ehangor tools scripts``: ninguna dependencia de ejecución. Evaluada sobre ``1f3500a``; se recomprueba en la configuración publicada (I141-145).
     - —
   * - I141-110
     - 1.4.1, §110
     - Obligación
     - Investigar las condiciones para que el usuario conozca dónde se procesa su información, qué se transfiere, qué modelos y proveedores intervienen, qué se conserva y qué permisos se requieren, sin suponer que lo local garantiza privacidad
     - Negocio y producto
     - ``SATISFIED``
     - :doc:`Inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §12.6: las diez preguntas del §110 con la condición necesaria propuesta, lo que existe y su estado; ejemplos de referencias en las que lo local no impide la salida de datos (PocketPal AI, VoiceBlueprintPro)
     - —
   * - I141-111
     - 1.4.1, §111
     - Obligación
     - Recuperar los conceptos cualificados, candidatos, descartados y pendientes con sus fundamentos, relaciones, cardinalidades, invariantes y disposiciones, sin eliminar ni introducir conceptos por similitud
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`modelo conceptual </analysis/domain-model>`, §2.1 y §10 (``bd2ac76``): población recuperada y conservada; los tres candidatos nuevos tienen evidencia propia de ehangor
     - —
   * - I141-112
     - 1.4.1, §112; reiterada con cambio de alcance en §113 a §116
     - Obligación
     - Investigar las poblaciones conceptuales candidatas con significado, identidad, responsabilidad, necesidad, relaciones, cardinalidad, invariantes, estados, preguntas y disposición, y reconsiderar Project y Collection, Job, Execution y Attempt, Workflow y la procedencia, sin pertenencia exclusiva, entidades automáticas, motor de workflows ni sistema administrativo de procedencia
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`modelo conceptual </analysis/domain-model>`, §2.5 (33 candidatos), §2.7 (Project y Collection), §2.8 (Job, Execution y Attempt), §2.9 (Workflow), §2.10 (productos y procedencia), §5 (RC-35 a RC-40) y §9 (Q9 a Q17)
     - —
   * - I141-117
     - 1.4.1, §117
     - Obligación
     - Contrastar los dieciocho principios candidatos con las decisiones y requisitos vigentes sin incorporar sus identificadores
     - Visión del producto
     - ``SATISFIED``
     - :doc:`análisis estratégico </business/strategy-analysis>`, §8 (``d4a19db``): ninguno aprobado ni con identidad en el repositorio
     - —
   * - I141-118
     - 1.4.1, §118
     - Obligación
     - Determinar la cobertura de las doce capacidades candidatas sin incrementar automáticamente las 19 capacidades
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`capacidades </analysis/capabilities>`, §13 (``27cc1e5``): ninguna capacidad nueva
     - —
   * - I141-119
     - 1.4.1, §119
     - Obligación
     - Contrastar los dieciocho riesgos candidatos con el registro existente (equivalencias, ampliaciones y nuevos) sin probabilidades ni severidades infundadas
     - Planificación
     - ``SATISFIED``
     - :doc:`lista de riesgos </project-management/risk-list>`: R-43 a R-53 nuevos y R-37 ampliado (``cee766a``), sin usar los números provisionales que colisionan con R-01 a R-18; equivalencias en :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §16
     - —
   * - I141-120a
     - 1.4.1, §120
     - Obligación
     - Usar agentes y subagentes en VM-a753 para investigaciones y verificaciones independientes cuando aporten valor (AC-02, confirmada por la 1.4.1)
     - Agentes
     - ``SATISFIED``
     - Ramas ``ws/playback``, ``ws/vbp``, ``ws/ai-apps``, ``ws/qualification``, ``ws/inference``, ``ws/multiplatform``, ``ws/functional`` y ``ws/conceptual`` integradas en ``f651134``, ``e92d985``, ``494d352``, ``c933494``, ``dc15bc1``, ``d1714ff``, ``bafdf53`` y ``671675a``; ningún archivo de plataforma de agentes en el repositorio
     - —
   * - I141-120b
     - 1.4.1, §120
     - Restricción
     - La autorización no se extiende a otros entornos (AC-02)
     - Agentes
     - ``NOT_VERIFIED``
     - Indicio, no prueba: los repositorios de referencia no tienen cambios atribuibles a esta ejecución en las investigaciones integradas
     - Evidencia insuficiente: un uso en otro entorno no deja rastro en este repositorio
   * - I141-121
     - 1.4.1, §121
     - Obligación
     - Distribuir las responsabilidades por conocimiento, dependencias y recursos, agrupando o subdividiendo los frentes justificadamente, sin cantidad obligatoria de agentes
     - Agentes
     - ``SATISFIED``
     - Comprobable: ocho frentes integrados por tema (reproducción, VoiceBlueprintPro, aplicaciones de IA, cualificación, inferencia, multiplataforma, reconciliación funcional y conceptual), con los frentes de inventario y obligaciones en curso; los frentes A a S de la instrucción se agrupan en ellos. Declarado: el texto de cada encargo y la justificación de la agrupación, fuera del repositorio por diseño
     - —
   * - I141-122
     - 1.4.1, §122; reiterada con cambio de alcance en §123
     - Obligación
     - Cada agente recupera su alcance y conocimiento, evita duplicaciones, investiga, evalúa, documenta y persiste progresivamente sus resultados con evidencia y disposición, y entrega resultados integrables sin dejarlos solo en su contexto
     - Agentes
     - ``SATISFIED``
     - Cada frente entregó su autoridad o investigación con commits propios y siete verificaciones sobre su último commit; las propuestas para autoridades ajenas están en las investigaciones (por ejemplo, :doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §19; :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §13; :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §17) y la coordinación aplicó parte (``d4a19db``, ``cee766a``, ``01c8238``, ``1f3500a``); archivos de hallazgos por agente fuera del repositorio con el procedimiento de la :doc:`coordinación de agentes </project-management/agent-coordination>`, §7
     - —
   * - I141-124a
     - 1.4.1, §124
     - Obligación
     - El coordinador conserva distribución, dependencias, alcance, autoridades, identidades canónicas, integración, conflictos y publicación, sin asignaciones simultáneas de identificadores ni modificaciones concurrentes no coordinadas de autoridades compartidas
     - Agentes
     - ``SATISFIED``
     - Identificadores nuevos asignados por un solo frente o por la coordinación: R-43 a R-53 (``cee766a``), NEED-13 (``d4a19db``), DC-26 a DC-28, RC-35 a RC-40 e IN-14 a IN-16 (``bd2ac76``); visión, necesidades, estrategia y riesgos solo en commits de la coordinación; capacidades, trazabilidad y reglas solo en ``ws/functional``, modelo y diccionario solo en ``ws/conceptual``; los identificadores provisionales de la instrucción no se adoptan. La edición del índice de la base de conocimiento y del CSV de disposición por cada frente se evalúa en I141-124b
     - —
   * - I141-124b
     - 1.4.1, §124
     - Restricción
     - La producción distribuida de hallazgos evita regeneraciones repetitivas de vistas y matrices canónicas
     - Agentes
     - ``NONCOMPLIANT``
     - Hecho: la vista generada ``doc/engineering/document-disposition.rst`` cambió en 22 commits de ``37c76d4..a9ff759`` (``git log -- doc/engineering/document-disposition.rst``; 18 hasta ``1f3500a`` y después ``a3059b9`` y ``0ca5cc6`` de los frentes de inventario y obligaciones, con sus fusiones ``12d50d1`` y ``1cc10f2``): nueve de frentes (siete al añadir su fila al CSV y dos del frente conceptual), siete fusiones que la regeneraron al resolver conflictos y dos de la coordinación; la vista de ``3d15d17`` contó un archivo que solo se versionó en ``d9f02ac``. El contexto de la ejecución pidió a cada frente añadir su fila y su entrada de índice, mientras la :doc:`coordinación de agentes </project-management/agent-coordination>`, §5, reserva los índices compartidos a un único responsable. La matriz de cumplimiento solo la modifican la coordinación y este frente
     - Acción correctiva: en lo que queda de la 1.4.1, las filas de disposición y entradas de índice de los frentes se entregan como propuesta y las aplica el coordinador con una sola regeneración por integración; acción preventiva aplicada en la :doc:`coordinación de agentes </project-management/agent-coordination>`, §5. Registro en la tabla de incumplimientos (§5.3), abierto hasta comprobar la eficacia de la acción preventiva
   * - I141-125
     - 1.4.1, §125
     - Obligación
     - Ante una restricción, identificar causa y alcance, preservar la evidencia, buscar alternativas, corregir lo posible, continuar con lo independiente y recuperar la actividad, sin tomar decisiones reservadas al Responsable
     - Planificación
     - ``SATISFIED``
     - Restricciones con causa y alternativa: clon de ONNX Runtime no accesible → evidencia documental (:doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §1.2); clon *sparse* de whisper.cpp sin fuentes → clon completo propio (:doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §11); páginas de benchmarks fuera de la lista de la herramienta web → ``curl`` con fecha y SHA-256 (:doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §2); licencia de Opal → inspección detenida y decisión al Responsable (:doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §2). Registro de decisiones sin cambios (D: 28)
     - —
   * - I141-126
     - 1.4.1, §126
     - Obligación
     - Cobertura individual de los 56 grupos temáticos (bloques 1 a 7), con disposición y fundamento de los no aplicables, sin que representen agentes ni documentos
     - Planificación
     - ``SATISFIED``
     - :doc:`plan de continuidad </project-management/continuity-plan>`, §14.5: los 56 grupos (A a BD) con su autoridad y su disposición; ninguno sin autoridad; las restricciones y decisiones pendientes remiten a las autoridades y al §14.2
     - —
   * - I141-127
     - 1.4.1, §127
     - Obligación
     - Aplicar las prioridades de investigación (profunda, especializada, comparativa) a la profundidad y la secuencia, sin omitir poblaciones
     - Planificación
     - ``SATISFIED``
     - Nivel 1 con investigación profunda: VoiceBlueprintPro (:doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`), Electron Cash (:doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §3), PocketPal AI, Google AI Edge Gallery y MNN (:doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §5.1 a §5.3), Device Rules y XeBench (:doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §3 y §4); nivel 2 en :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>` e :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`; nivel 3 en :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §6, sin omitir ninguna de las 22
     - —
   * - I141-128
     - 1.4.1, §128
     - Obligación
     - Usar los catálogos de descubrimiento solo para descubrir alternativas, verificando las fuentes primarias
     - Investigación externa
     - ``SATISFIED``
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §1 (población: los dos catálogos solo para descubrir), §3 (identidades contrastadas) y §13 (descubrimientos no verificados en fuente primaria, ``DEFERRED``)
     - —
   * - I141-130
     - 1.4.1, §130
     - Restricción
     - Preservar Sphinx, ``doc/``, RST, PlantUML, referencias cruzadas, índices e identidades, sin MyST, Mermaid, mecanismos de migración retirados, SVG como URI ni Markdown para las investigaciones nuevas
     - Arquitectura documental
     - ``SATISFIED``
     - Sobre ``1f3500a``: 0 archivos ``.md`` versionados en ``doc/``; ninguna directiva ``mermaid``; ningún ``data:image/svg`` en ``doc/``; 33 fuentes PlantUML (32 en ``37c76d4`` más ``domain-model-information-products.puml`` con su SVG, ``bd2ac76``); las seis investigaciones en RST. Evaluada sobre ``1f3500a``; se recomprueba en la configuración publicada (I141-145).
     - —
   * - I141-131
     - 1.4.1, §131
     - Restricción
     - Nombres documentales semánticos y permanentes, sin sufijos de instrucción o campaña, consolidando en las autoridades existentes
     - Arquitectura documental
     - ``SATISFIED``
     - ``git ls-files | grep -c 1-4-1``: 0; los siete archivos nuevos tienen nombres semánticos (``voiceblueprintpro-analysis.rst``, ``multimedia-playback-analysis.rst``, ``local-ai-applications-analysis.rst``, ``on-device-inference-analysis.rst``, ``inference-qualification-analysis.rst``, ``multiplatform-organization-analysis.rst``, ``whisper-cpp-cpu-transcription.json``); ``check_report_identity`` en el gate ``docs``. Evaluada sobre ``1f3500a``; se recomprueba en la configuración publicada (I141-145).
     - —
   * - I141-132
     - 1.4.1, §132
     - Obligación
     - Determinar propósito, población, responsabilidad, autoridad, relación, estructura, evidencia y mantenimiento antes de un documento especializado, sin una segunda base de conocimiento
     - Arquitectura documental
     - ``SATISFIED``
     - Cada investigación nueva declara ``:Responsabilidad:``, ``:Estado:`` y ``:Fuentes:`` y su propósito, población y relación en su §1; todas en ``doc/knowledge-base/research/`` con entrada en el índice de la base de conocimiento y fila en el :doc:`registro de disposición </engineering/document-disposition>`
     - —
   * - I141-133
     - 1.4.1, §133
     - Obligación
     - Integrar los productos de información esperados (inventario, investigaciones, catálogos, matrices, restricciones, recursos, cualificación, corpus, evidencia, aplicabilidad, glosario, riesgos, decisiones pendientes, frontera) en secciones y autoridades existentes
     - Productos de trabajo
     - ``SATISFIED``
     - Matrices Modelo–Runtime, Runtime–Plataforma y Capacidad–Modelo (:doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §9; :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §9.6); candidatos frente a UC y capacidades (:doc:`trazabilidad </requirements/traceability>`, §12.2); operación frente a tecnología (:doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §3 y §7); metodología y corpus de cualificación (:doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §8 y §9); evidencia (:download:`whisper-cpp-cpu-transcription.json <../quality/experiments/whisper-cpp-cpu-transcription.json>`); aplicabilidad (:doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §10; :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §11.1); glosario (:doc:`diccionario del dominio </analysis/domain-dictionary>`, §1.1); riesgos (``cee766a``); inventario (:doc:`inventario de referencias </knowledge-base/research/reference-inventory>`, §13 y §14); decisiones pendientes y frontera (:doc:`plan de continuidad </project-management/continuity-plan>`, §14)
     - —
   * - I141-134
     - 1.4.1, §134
     - Obligación
     - Clasificar cada hallazgo relevante con las disposiciones vigentes, sin una taxonomía nueva
     - Aplicabilidad
     - ``SATISFIED``
     - :doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §15; :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §11; :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §15; :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §12; :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §13; :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §10; las mismas siete disposiciones en :doc:`trazabilidad </requirements/traceability>`, §12
     - —
   * - I141-135
     - 1.4.1, §135
     - Obligación
     - Relacionar necesidad, capacidad, caso de uso, requisito, criterio y evidencia, con objetivos, interesados, reglas, conceptos, restricciones, riesgos, referencias y decisiones cuando corresponda, cada relación con fundamento
     - Trazabilidad
     - ``SATISFIED``
     - :doc:`trazabilidad </requirements/traceability>`, §12.2 a §12.5; :doc:`capacidades </analysis/capabilities>`, §11 a §14; NEED-13 → C19 en :doc:`interesados y necesidades </business/stakeholders-and-needs>`; :doc:`reglas de negocio </requirements/business-rules>`, §7.4
     - —
   * - I141-136
     - 1.4.1, §136
     - Restricción
     - No reasignar identificadores, aprobar candidatos, exigir ADR por una investigación ni eliminar disposiciones históricas, preservando la identidad ante cambios de significado
     - Jerarquía de requisitos
     - ``SATISFIED``
     - Verificador de requisitos sobre ``1f3500a``: poblaciones iguales a ``37c76d4`` salvo los riesgos añadidos (I141-05); ningún ADR nuevo; DC-26 a DC-28, RC-35 a RC-40 e IN-14 a IN-16 candidatos; NEED-13 declarada, no validada; criterio de identidad de reglas en :doc:`reglas de negocio </requirements/business-rules>`, §7.3. Evaluada sobre ``1f3500a``; se recomprueba en la configuración publicada (I141-145).
     - —
   * - I141-137
     - 1.4.1, §137
     - Actividad
     - Auditoría independiente de cobertura (referencias, VoiceBlueprintPro, 56 candidatos, 22 aplicaciones, 11 familias, runtimes, benchmarks, 18 principios, 12 capacidades, 18 riesgos, 56 grupos, autoridades, trazabilidad, restricciones y evidencia) contrastando los productos integrados y no las declaraciones de los agentes
     - Verificación y evidencia
     - ``SATISFIED``
     - Auditoría de cobertura por un agente independiente sobre ``a9ff759`` (:doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.1, campo «Auditoría independiente»): 56 candidatos con una única disposición (29/19/3/5), 22 aplicaciones, 15 productos del §42, 11 familias, 18 principios, 12 capacidades y 87 referencias; hallazgos QA141-11, QA141-15, QA141-16 y QA141-18 corregidos
     - —
   * - I141-138
     - 1.4.1, §138
     - Actividad
     - Auditoría semántica (necesidades falsamente validadas, requisitos no autorizados, conceptos impuestos, arquitectura anticipada, tecnologías seleccionadas, licencias, atribuciones, verificaciones o experimentos inexistentes, métricas, duplicados, identidades), corrigiendo lo resoluble y preservando lo que requiere decisión
     - Verificación y evidencia
     - ``SATISFIED``
     - Auditoría semántica independiente sobre ``a9ff759`` (:doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.1, campo «Auditoría independiente»): cifras muestreadas contra fuentes y experimento; hallazgos QA141-01 a QA141-06, QA141-08 a QA141-10, QA141-12 a QA141-14 y QA141-17 corregidos
     - —
   * - I141-139
     - 1.4.1, §139
     - Actividad
     - Auditoría específica de VoiceBlueprintPro (referencia principal, identidad y revisión, evidencia propia, atribuciones, licencias, restricciones, aplicabilidad y ausencia de copia de código)
     - Verificación y evidencia
     - ``SATISFIED``
     - Auditoría específica de VoiceBlueprintPro sobre ``a9ff759`` (:doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.1, campo «Auditoría independiente»): identidad ``e9a2a637``, licencias de modelos, discrepancia JNI, consentimiento limitado a llamadas y render de doblaje confirmados contra el clon; VoiceStudio separado como referencia histórica; sin copia de código
     - —
   * - I141-140
     - 1.4.1, §140
     - Actividad
     - Auditoría de reutilización (conocimiento, referencias, investigaciones ampliadas, adquisiciones y duplicaciones evitadas, descartes, mecanismos existentes, consolidación) con los desperdicios y correcciones de mecanismos sin infraestructura nueva
     - Verificación y evidencia
     - ``SATISFIED``
     - Auditoría de reutilización sobre ``a9ff759`` (:doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.1, campo «Auditoría independiente»): 30 archivos cambiados, todos en ``doc/``; ``pyproject.toml``, ``uv.lock``, ``ehangor/``, ``tools/`` y ``tests/`` sin cambios; ningún peso ni binario en Git; licencias por componente registradas; QA141-07 (alcance de la verificación SHA-256 de PocketPal) corregido
     - —
   * - I141-141
     - 1.4.1, §141
     - Actividad
     - Verificación integral con los siete mecanismos vigentes, sin desactivarlos, eliminar pruebas ni confundir deseleccionadas u omitidas con satisfactorias
     - Gates
     - ``SATISFIED``
     - Siete verificaciones sobre la candidata ``bd57403`` con árbol limpio (:download:`closure-1-4-1-checks.json <../quality/experiments/closure-1-4-1-checks.json>`): 1158 recogidas, 1142 satisfactorias, 0 fallidas, 0 errores, 0 omitidas, 16 deseleccionadas; repetidas en un clon limpio con las referencias ocultas (:download:`closure-1-4-1-clean-clone.json <../quality/experiments/closure-1-4-1-clean-clone.json>`); ningún mecanismo desactivado ni prueba eliminada (auditoría independiente, §140)
     - —
   * - I141-142
     - 1.4.1, §142
     - Actividad
     - Verificación documental (Sphinx, referencias, identificadores, índices, inclusión, PlantUML, tablas, enlaces, trazabilidad, sin documentación paralela ni sufijos de instrucción, inventario coherente), corrigiendo lo introducido sin un proyecto de infraestructura
     - Sphinx
     - ``SATISFIED``
     - Gate ``docs`` de la candidata ``bd57403`` en código 0 (enlaces, disposición documental con ``--check-output``, identidad de informes, PlantUML y ``sphinx-build -W``) en los dos registros de cierre; inventario de referencias integrado y auditado (QA141-11 y QA141-20); sin documentación paralela ni sufijos de instrucción (auditoría independiente)
     - —
   * - I141-144a
     - 1.4.1, §144
     - Restricción
     - Commits coherentes y trazables con las convenciones vigentes, separación de responsabilidades y autoría vigente, sin push forzado ni reescritura destructiva de lo integrado
     - Gestión de configuración
     - ``SATISFIED``
     - 30 commits en ``37c76d4..1f3500a`` (22 y 8 fusiones) con autor Nestor Monroy y committer jcg-admin y sin *trailers* (``git log --format``); asuntos validados por ``commit-msg``; un frente por rama y la reconciliación de autoridades compartidas en commits propios de la coordinación; ``develop`` y referencias remotas sin cambios. Evaluada sobre ``1f3500a``; se recomprueba en la configuración publicada (I141-145).
     - —
   * - I141-144b
     - 1.4.1, §144
     - Restricción
     - Sin ``--no-verify`` ni desactivación de controles en ninguna operación de la ejecución
     - Gestión de configuración
     - ``NOT_VERIFIED``
     - Indicio, no prueba: los 30 commits de ``37c76d4..1f3500a`` cumplen las reglas del validador y la prohibición figura en el contexto común de cada frente (coordinación de agentes, §7)
     - Evidencia insuficiente: omitir los hooks no deja rastro en Git
   * - I141-144c
     - 1.4.1, §144
     - Actividad
     - Integrar el trabajo verificado en ``develop`` con el procedimiento vigente
     - Publicación
     - ``SATISFIED``
     - Avance rápido de ``develop`` de ``37c76d4`` a ``3a96c90`` (candidata ``bd57403`` más el commit de evidencia); ``develop`` = ``origin/develop`` = ``3a96c906cacf83e2beb212a55f85bb96d0044b13`` comprobado al reanudar con ``git fetch`` y ``git rev-parse`` (2026-11-29, inicio de la 1.4.2); ``37c76d4`` es antecesor; ``main`` = ``origin/main`` = ``2409ffe`` sin cambios
     - —
   * - I141-144d
     - 1.4.1, §144
     - Restricción
     - No hacer merge a ``main`` como consecuencia de la instrucción
     - Publicación
     - ``SATISFIED``
     - ``main`` = ``origin/main`` = ``2409ffe`` (``git rev-parse``, 2026-11-29). Evaluada sobre ``1f3500a``; se recomprueba en la configuración publicada (I141-145).
     - —
   * - I141-145
     - 1.4.1, §145
     - Actividad
     - Publicar la configuración integrada y verificada comprobando HEAD local y remoto, integración, verificaciones, árbol, *stash*, trabajo pendiente, evidencia y frontera, sin declarar publicada una configuración no verificada en el remoto
     - Publicación
     - ``SATISFIED``
     - Envío con el ``pre-push`` (siete verificaciones con código 0; 1158 / 1142 / 0 / 16) y ``develop`` = ``origin/develop`` = ``3a96c906cacf83e2beb212a55f85bb96d0044b13`` comprobado al reanudar con ``git fetch`` y ``git rev-parse`` (2026-11-29, inicio de la 1.4.2); ``37c76d4`` es antecesor; ``main`` = ``origin/main`` = ``2409ffe`` sin cambios; árbol limpio, sin *stash*, un solo *worktree*; ramas de agentes y de trabajo cerradas en local (registro de ejecuciones, RUN-1.4.1)
     - —
   * - I141-146
     - 1.4.1, §146; reiterada con cambio de alcance en §147 a §152
     - Entregable
     - Métricas iniciales y finales de referencias, funcionales, de dominio, tecnológicas, de agentes, documentales y de verificación, con sumas reconciliadas y sin cantidades como sustituto de calidad ni valores inventados
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - Métricas entregadas en la respuesta de cierre de la 1.4.1 en la conversación del Responsable el 2026-11-29 (declarado); las de dominio, en el :doc:`modelo conceptual </analysis/domain-model>`; las de referencias, en el :doc:`inventario </knowledge-base/research/reference-inventory>`; las poblaciones, en el plan de continuidad, §14.6
     - Evidencia no localizada: no versionada por diseño (la respuesta final no se versiona); los datos son recuperables de las autoridades y registros en ``3a96c90`` (``closure-1-4-1-checks.json``, ``closure-1-4-1-clean-clone.json``, RUN-1.4.1 y plan de continuidad, §14)
   * - I141-162a
     - 1.4.1, §162
     - Actividad
     - Preparar la frontera para la 1.5.0 (necesidades declaradas y por validar, capacidades, UC afectados, requisitos candidatos, reglas, contradicciones, conceptos y relaciones pendientes, restricciones, criterios de cualificación, decisiones reservadas, dependencias y actividades independientes)
     - Planificación
     - ``SATISFIED``
     - :doc:`Plan de continuidad </project-management/continuity-plan>`, §14.1 (frontera), §14.3 (preparación para la 1.5.0, con los quince elementos del §162 y la determinación) y §14.4 (actividades independientes) (``4720ff4``); entrada: :doc:`trazabilidad </requirements/traceability>`, §12.5, y Q1 a Q17 del :doc:`modelo conceptual </analysis/domain-model>`
     - —
   * - I141-162b
     - 1.4.1, §162
     - Restricción
     - No iniciar la implementación ni la reconciliación integral de la 1.5.0
     - Planificación
     - ``SATISFIED``
     - Sin ramas, commits ni autoridades de la 1.5.0 en ``37c76d4..1f3500a``; ningún FR, UC ni BR cambia (I141-05). Evaluada sobre ``1f3500a``; se recomprueba en la configuración publicada (I141-145).
     - —
   * - I141-163
     - 1.4.1, §163
     - Obligación
     - Formular cada decisión del Responsable con pregunta exacta, necesidad, alternativas, evidencia, consecuencias, elementos afectados, actividades condicionadas y recomendación, sin listas genéricas
     - Planificación
     - ``SATISFIED``
     - :doc:`Plan de continuidad </project-management/continuity-plan>`, §14.2 (``4720ff4``): D141-01 a D141-09, cada una con pregunta exacta y necesidad, alternativas, evidencia, consecuencias, elementos afectados y actividades condicionadas, y recomendación de la coordinación; las actividades independientes no quedan detenidas (§14.4)
     - —
   * - I141-164
     - 1.4.1, §164
     - Criterio
     - Veredicto integral con las categorías vigentes, distinguiendo completado, completado con restricciones, parcial, diferido, no verificado, incumplimientos y restricciones externas, sin declarar cumplimiento integral con obligaciones sin evidencia ni bloqueo general por una actividad condicionada
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - Veredicto entregado en la respuesta de cierre de la 1.4.1 (declarado): investigación completada con restricciones, un incumplimiento abierto (I141-124b) y seis obligaciones de cierre
     - Evidencia no localizada: no versionada por diseño (la respuesta final no se versiona); los datos son recuperables de las autoridades y registros en ``3a96c90`` (``closure-1-4-1-checks.json``, ``closure-1-4-1-clean-clone.json``, RUN-1.4.1 y plan de continuidad, §14)
   * - I141-165
     - 1.4.1, §165
     - Entregable
     - Respuesta final con identidad de ejecución, recuperación, VoiceBlueprintPro, investigación multiplataforma, inteligencia artificial, análisis funcional, dominio, evaluación y documentación, auditoría, verificación y continuidad, comprobable en las autoridades persistentes
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - Respuesta de cierre con las secciones A a K entregada en la conversación del Responsable el 2026-11-29 (declarado)
     - Evidencia no localizada: no versionada por diseño (la respuesta final no se versiona); los datos son recuperables de las autoridades y registros en ``3a96c90`` (``closure-1-4-1-checks.json``, ``closure-1-4-1-clean-clone.json``, RUN-1.4.1 y plan de continuidad, §14)

   * - I142-01
     - 1.4.2, §1; reiterada con cambio de alcance en §15
     - Obligación
     - Ampliar selectivamente lo investigado en la 1.4.1, sobre todo OGAM y SmolChat-Android, sin repetirlo: recuperar el conocimiento y su evidencia, identificar las brechas y profundizar solo donde haya una aportación demostrable, determinando para cada hallazgo si ya se investigó, su evidencia y revisión, su interpretación, si necesita corroboración dinámica, la autoridad que se actualiza y su disposición, sin una campaña de lectura, documentos o métricas sin utilidad para ehangor
     - Investigación externa
     - ``SATISFIED``
     - Las investigaciones nuevas abren con su recuperación diferencial y citan lo ya investigado en lugar de repetirlo (:doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`, §1.3; :doc:`ejecución vinculada </knowledge-base/research/linked-device-execution-analysis>`, §1.3; :doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §2; :doc:`SmolChat-Android </knowledge-base/research/smolchat-android-analysis>`, §1; :doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>`, §1); las ampliaciones van en secciones nuevas de las autoridades existentes (:doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §14; :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §16; :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §15 a §24; :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §19; :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §14); el experimento de whisper.cpp de la 1.4.1 se recupera y solo se repite como control (:doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>`, §8; :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §16). Cada hallazgo registra su nivel de evidencia y su disposición frente a ehangor (I142-161). Evaluada sobre ``dd03102``; se recomprueba en la configuración publicada (I142-173).
     - —
   * - I142-04
     - 1.4.2, §4
     - Restricción
     - No convertir ehangor en un motor de inferencia, una implementación propia de llama.cpp, un administrador generalista de modelos, una aplicación de chat, una plataforma de agentes, un framework de IA ni una infraestructura distribuida sin justificación funcional, con la tecnología subordinada al propósito del producto
     - Propósito y restricciones
     - ``SATISFIED``
     - ``git diff --stat 3a96c90 dd03102 -- ehangor tools scripts tests pyproject.toml uv.lock``: vacío. Las investigaciones declaran no aplicable lo que acercaría ehangor a esos productos (:doc:`Off Grid AI </knowledge-base/research/off-grid-ai-analysis>`, §15; :doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`, §13; :doc:`ejecución vinculada </knowledge-base/research/linked-device-execution-analysis>`, §13; :doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>`, §15) y descartan el clasificador de intención porque la actividad ya está determinada (:doc:`Off Grid AI </knowledge-base/research/off-grid-ai-analysis>`, §6). Evaluada sobre ``dd03102``; se recomprueba en la configuración publicada (I142-173).
     - —
   * - I142-05
     - 1.4.2, §5; reiterada con cambio de alcance en §168
     - Restricción
     - Durante la 1.4.2: sin implementar capacidades de IA, runtimes, Model Residency, Resource Admission, otra cola de trabajos, aplicaciones móviles, servidores de inferencia, sincronización entre dispositivos ni Workflow Engine, sin repositorios nuevos, sin seleccionar definitivamente lenguajes, modelos o motores, sin diseñar APIs, clases, servicios o componentes definitivos y sin adelantar etapas posteriores; identificar una responsabilidad no autoriza implementarla
     - Propósito y restricciones
     - ``SATISFIED``
     - ``git diff --name-status 3a96c90 dd03102``: solo ``doc/`` (22 ``.rst``, un ``.csv``, un ``.json`` de evidencia y un ``.puml`` con su ``.svg``); nada en ``ehangor/``, ``tools/``, ``scripts/``, ``tests/``, ``pyproject.toml``, ``uv.lock`` ni ``.gitmodules``; un único repositorio. Los experimentos viven fuera del repositorio (``/tmp/exp142``; desde la 1.4.3 sus medios propios se conservan por contenido en ``.agents/workspace/<actividad>/``, véase el :doc:`modelo de verificación, §9 </quality/verification-model>`) y solo su evidencia estructurada entra en ``doc/quality/experiments/`` (:download:`asr-cpu-comparison.json <../quality/experiments/asr-cpu-comparison.json>`). Las responsabilidades identificadas quedan como cobertura y disposición, no como diseño (:doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §19.6: sin segunda cola ni coordinador; :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §16.6: la separación no es un diagrama de componentes). La auditoría de alcance del §168 repite esta comprobación sobre la configuración publicada. Evaluada sobre ``dd03102``; se recomprueba en la configuración publicada (I142-173).
     - —
   * - I142-06a
     - 1.4.2, §6; reiterada con cambio de alcance en §192
     - Restricción
     - No finalizar por hitos parciales (una investigación, una campaña de agentes, un resultado experimental, una restricción de hardware, una dependencia privada, una licencia restrictiva, una construcción documental, una matriz, las decisiones preparadas o una actividad que requiera autorización posterior) mientras existan actividades independientes autorizadas y ejecutables
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - La ejecución cerró tras integrar tres olas, dos auditorías con reverificación y la publicación (declarado en la respuesta final; RUN-1.4.2)
     - Evidencia no localizada: no versionada por diseño (la respuesta final no se versiona); los datos son recuperables de las autoridades y registros en ``5d15513`` (``closure-1-4-2-checks.json``, ``closure-1-4-2-clean-clone.json``, RUN-1.4.2 y plan de continuidad, §15)
   * - I142-06b
     - 1.4.2, §6
     - Restricción
     - No solicitar autorizaciones intermedias para actividades comprendidas en la instrucción; corregir de inmediato lo resoluble y detener la progresión de una actividad con error hasta tratar su causa, sin propagarlo ni detener los frentes independientes
     - Propósito y restricciones
     - ``NOT_VERIFIED``
     - Indicio, no prueba: ninguna autoridad de ``dd03102`` registra una solicitud de autorización de la 1.4.2; la contradicción entre dos frentes sobre la disposición de la inferencia local se resolvió con evidencia antes de integrar (:doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §19.2); las decisiones reservadas se preparan sin detener otros frentes (:doc:`plan de continuidad </project-management/continuity-plan>`, §15.1)
     - Evidencia insuficiente: la conducta no deja rastro en el repositorio ni en Git
   * - I142-07a
     - 1.4.2, §7
     - Actividad
     - Recuperar el estado Git (ubicación, rama activa, HEAD local y remoto, ``develop``, ``origin/develop``, ``main``, ``origin/main``, cambios locales, archivos no versionados, *stash*, *worktrees*, ramas, hooks, remotos, trabajo pendiente y convenciones de autoría) sin presuponer que ``3a96c90`` sigue siendo la más reciente y preservando el trabajo posterior legítimo
     - Gestión de configuración
     - ``SATISFIED``
     - :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.2 (``24ef86f``): rama activa ``develop``; ``develop`` = ``origin/develop`` = ``3a96c906cacf83e2beb212a55f85bb96d0044b13``; ``main`` = ``origin/main`` = ``2409ffe``; árbol limpio, sin archivos no versionados, *stash* vacío, un solo *worktree*; ramas locales y remotas (cuatro remotas integradas cuyo borrado no está permitido); remoto ``origin``; hooks por ``core.hooksPath`` (``commit-msg`` y ``pre-push``); sin trabajo pendiente de integración; identidad de autor y *committer* conforme; rama de trabajo desde ``3a96c90``
     - —
   * - I142-07b
     - 1.4.2, §7
     - Restricción
     - No usar operaciones destructivas para simplificar la recuperación
     - Gestión de configuración
     - ``NOT_VERIFIED``
     - Indicio, no prueba: ``3a96c90`` es antecesor de ``dd03102``; los doce frentes integrados entraron por fusiones sin reescritura (``4a50bf7`` a ``dd03102``) y sus ramas se conservan en local; ``develop`` y ``main`` sin cambios
     - Evidencia insuficiente: una operación destructiva local no deja rastro en el historial integrado
   * - I142-08
     - 1.4.2, §8
     - Actividad
     - Reconstruir las poblaciones vigentes desde sus autoridades sin imponer las declaradas de la 1.4.1 y sin confundir referencia con repositorio, repositorio con revisión, investigación con documento, hallazgo con requisito, candidato con aprobado ni modelo instalado con cualificado
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - :doc:`plan de continuidad </project-management/continuity-plan>`, §15.6: las 18 poblaciones del §8 reconstruidas desde sus autoridades con su lectura (referencias 87→121, repositorios 73→80, revisiones 76→85 commits más 49 de Hugging Face, productos 65→72; preguntas 17→18; obligaciones 982→1086), distinguiendo referencia, repositorio, revisión, investigación, hallazgo, candidato y modelo ejecutado frente a cualificado
     - —
   * - I142-09
     - 1.4.2, §9
     - Actividad
     - Recuperar las condiciones en que se obtuvieron las siete verificaciones de la configuración publicada de la 1.4.1 (1158 recogidas, 1142 satisfactorias, 16 deseleccionadas) sin confundir las pruebas del producto con la cualificación de capacidades futuras
     - Gates
     - ``SATISFIED``
     - :download:`closure-1-4-1-checks.json <../quality/experiments/closure-1-4-1-checks.json>`: mecanismo ``run_checks``, commit ``bd57403``, árbol limpio, plataforma, versiones de Python, ruff, mypy, import-linter, Sphinx y pytest, SHA-256 de ``uv.lock`` y órdenes con su código de salida; ``pre-push`` del envío de ``3a96c90`` con 1158 / 1142 / 0 / 16 (I141-145, ``24ef86f``). Las pruebas son del producto existente; la cualificación de inferencia sigue en :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §22 (veredictos sin criterios aprobados)
     - —
   * - I142-10
     - 1.4.2, §10
     - Actividad
     - Recuperar individualmente las obligaciones de la 1.4.1 no satisfechas (contenido, fundamento, evidencia y disposición) y asentar la publicación de la 1.4.1 cuando se pueda comprobar, sin cambiar estados por una métrica ni reconstruir evidencia no preservada
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - Reconciliación de la coordinación (``24ef86f``): la publicación de ``3a96c90`` se comprueba al reanudar (``git fetch``, ``git rev-parse``) e I141-144c e I141-145 pasan a ``SATISFIED``; I141-01b, I141-146, I141-164 e I141-165 pasan a ``NOT_VERIFIED`` porque la respuesta de cierre no se versiona; I141-07 sigue ``PARTIAL`` (el estado inicial de *stash*, *worktrees* y hooks de la 1.4.1 no se reconstruye) e I141-46 ``PARTIAL`` (Opal); I141-124b sigue ``NONCOMPLIANT`` y abierto (§5.3). La tabla del §10 de la instrucción (122 / 6 / 5 / 2 / 1) es el estado de ``3a96c90``; tras la reconciliación quedan 124 / 0 / 9 / 2 / 1
     - —
   * - I142-11
     - 1.4.2, §11
     - Obligación
     - Distinguir incumplimiento histórico, acción correctiva, medida preventiva, implementación de la medida, verificación de su eficacia y disposición actual, sin que una ejecución posterior satisfactoria elimine el incumplimiento anterior
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - Tabla de incumplimientos (§5.3) con causa, acción correctiva, acción preventiva, verificación, resolución, aplicabilidad actual y estado resultante por registro; I141-124b conserva su veredicto ``NONCOMPLIANT`` y su resolución «Abierto» con la medida aplicada y la eficacia por comprobar (I142-151b); los registros resueltos conservan su antecedente. Evaluada sobre ``dd03102``; se recomprueba en la configuración publicada (I142-173).
     - —
   * - I142-12
     - 1.4.2, §12
     - Actividad
     - Recuperar las referencias locales de ``/tmp/`` (incluidas las de la 1.4.1: VoiceBlueprintPro, Electron Cash, ``/tmp/ref141`` y las enumeradas) con su identidad por Git y el inventario vigente, sin presuponer nombres de directorio ni eliminar clones, revisiones o modificaciones desconocidas
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inventario de referencias </knowledge-base/research/reference-inventory>` (``0712c41``, ``6a7934f``): cada fila comprobada contra su clon (commit, árbol, URL, árbol de trabajo limpio) sin discrepancias; referencias de la 1.4.1 recuperadas por identidad Git; clones y revisiones históricas conservados
     - —
   * - I142-13a
     - 1.4.2, §13
     - Obligación
     - Adquirir solo lo justificado: comprobar antes la copia local, su investigación, su remoto y revisión y el conocimiento que falta; no reclonar OGAM ni SmolChat si sus copias bastan; no descargar todos los modelos de los catálogos; tratar las restricciones HTTP, las referencias inaccesibles y las dependencias privadas como limitaciones concretas
     - Investigación externa
     - ``SATISFIED``
     - OGAM y SmolChat se investigan sobre las copias de ``/tmp/ref141`` (mismos commits que la 1.4.1; :doc:`Off Grid AI </knowledge-base/research/off-grid-ai-analysis>`, §1; :doc:`SmolChat-Android </knowledge-base/research/smolchat-android-analysis>`, §1); adquisiciones nuevas en ``/tmp/ref142`` con su motivo: escritorio de Off Grid AI ``fe1b086`` (§20), historial de OGAM sin árboles (§47), commits fijados de ``llama.cpp`` y ``cpu_features`` de SmolChat, Moonshine, Android-Document-QA y Sentence-Embeddings-Android (§91); pesos limitados a la campaña con revisión y SHA-256 y Qwen3-ASR no descargado por presupuesto (:download:`asr-cpu-comparison.json <../quality/experiments/asr-cpu-comparison.json>`, ``not_executed``); ``mobile-pro`` y ``shared`` piden credenciales y quedan como restricción (:doc:`Off Grid AI </knowledge-base/research/off-grid-ai-analysis>`, §5)
     - —
   * - I142-13b
     - 1.4.2, §13
     - Restricción
     - No ejecutar scripts externos sin inspeccionar antes su comportamiento
     - Investigación externa
     - ``NOT_VERIFIED``
     - Indicio, no prueba: la campaña ASR instaló ruedas de PyPI y usó binarios propios con SHA-256 registrado (:download:`asr-cpu-comparison.json <../quality/experiments/asr-cpu-comparison.json>`, ``provenance``); la investigación de la ejecución vinculada es estática (:doc:`ejecución vinculada </knowledge-base/research/linked-device-execution-analysis>`, §1.1) y los experimentos de SmolChat compilan fuentes copiadas fuera del repositorio, sin pesos (:doc:`SmolChat-Android </knowledge-base/research/smolchat-android-analysis>`, §23)
     - Evidencia insuficiente: la ejecución de un script externo no deja rastro en este repositorio
   * - I142-14
     - 1.4.2, §14
     - Entregable
     - Inventario de referencias actualizado con los campos del §14 (identidad, URL, commit completo, árbol cuando proceda, rama, versión, fecha, licencia, submódulos, dependencias, disponibilidad, investigaciones, hallazgos, aplicabilidad, restricciones, disposición y evidencia), sin confundir el SHA de un árbol con el de un commit
     - Investigación externa
     - ``SATISFIED``
     - :doc:`inventario de referencias </knowledge-base/research/reference-inventory>`: 121 referencias en siete clases con los veinte campos; commit y árbol registrados por separado (OGAM ``25ed01f`` / ``4a7b299e``; SmolChat ``af1ad0a`` / ``b7d2e3c1``); licencias por componente (§144) y modalidades de reutilización (§145); métricas inicial y final reconciliadas (19 + 18 + 68 + 16 = 121)
     - —
   * - I142-16
     - 1.4.2, §16
     - Obligación
     - Distinguir los niveles de evidencia (declarado, inspeccionado, cubierto por pruebas, ejecutado, evaluado, cualificado, propuesto, restringido) sin declarar implementada una capacidad por un documento estratégico, cualificada por una prueba ni reproducible por un README
     - Verificación y evidencia
     - ``SATISFIED``
     - Cada investigación nueva declara su escala y etiqueta cada hallazgo (:doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`, §1.1; :doc:`ejecución vinculada </knowledge-base/research/linked-device-execution-analysis>`, §1.1; :doc:`SmolChat-Android </knowledge-base/research/smolchat-android-analysis>`, §1; :doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §1; :doc:`adquisición de artefactos </knowledge-base/research/model-artifact-acquisition-analysis>`, §1); las pruebas de OGAM y SmolChat figuran como «cubierto por pruebas (no ejecutado)» tras leer sus aserciones (:doc:`Off Grid AI </knowledge-base/research/off-grid-ai-analysis>`, §12; :doc:`SmolChat-Android </knowledge-base/research/smolchat-android-analysis>`, §20); las estrategias declaradas de OGAM se contrastan con las dependencias efectivas (:doc:`Off Grid AI </knowledge-base/research/off-grid-ai-analysis>`, §6 y §7); los veredictos ejecutados son ``EXECUTABLE_NOT_QUALIFIED`` sin criterios aprobados (:doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>`, §11.7)
     - —
   * - I142-17
     - 1.4.2, §17; reiterada con cambio de alcance en §18 a §21
     - Obligación
     - Investigar a fondo Off Grid AI (OGAM) como referencia prioritaria: identidad efectiva de la copia local, organización por directorios y responsabilidades, los doce paquetes ``@offgrid/*`` por su uso real, la aplicación de escritorio y sus diferencias, y la construcción con sus dependencias privadas (disponibilidad real, construcción pública, necesidad por actividad, Node.js declarado frente al de CI), sin deducir responsabilidades de los nombres ni adoptar sus versiones como requisito de ehangor
     - Investigación externa
     - ``SATISFIED``
     - :doc:`Off Grid AI </knowledge-base/research/off-grid-ai-analysis>`, §1 a §5 y §13 a §16: commit ``25ed01f`` (no «árbol»: árbol ``4a7b299e``), 4038 entradas = 3561 blobs + 476 árboles + submódulo ``pro``, versión 0.0.128, MIT; importaciones reales de cada paquete en ``src/`` y paquete transitivo ``@offgrid/automation``, declarados AGPL-3.0-only en el *lockfile*; escritorio ``fe1b086`` (AGPL-3.0, Electron, distinto de la aplicación iOS en Apple Silicon); ``mobile-pro`` y ``shared`` sin acceso público, ``pro`` con *stub* y ``shared`` sin él, por lo que no hay construcción pública independiente (inspeccionado, no ejecutado); Node.js 26 exigido por la suite de pruebas en CI, no por la aplicación; disposición por hallazgo y lo no aplicable
     - —
   * - I142-21
     - 1.4.2, §21
     - Restricción
     - No intentar acceder a componentes privados sin autorización
     - Investigación externa
     - ``NOT_VERIFIED``
     - Indicio, no prueba: el acceso a ``mobile-pro`` y ``shared`` se limitó a ``git ls-remote`` sin credenciales, que las pidió, y no se reintentó (:doc:`Off Grid AI </knowledge-base/research/off-grid-ai-analysis>`, §5); lo privado queda como Restringido (:doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`, §14)
     - Evidencia insuficiente: un intento de acceso no deja rastro en el repositorio
   * - I142-22
     - 1.4.2, §22; reiterada con cambio de alcance en §24 a §31
     - Obligación
     - Reconstruir el comportamiento real de la residencia de modelos de OGAM (gestor, consumidores, contratos, carga, permanencia, protección, liberación, sustitución, recuperación y pruebas), sus políticas, el Memory Budget efectivo, la clasificación de memoria, mmap y presión, *pinning* y expulsión, la co-residencia en escenarios de ehangor, el *lock* FIFO global con su cadena real de llamadas y la presión de memoria en Android e iOS, sin reproducir sus porcentajes como política de ehangor, sin una estrategia universal de residencia y sin diseñar un coordinador de recursos
     - Investigación externa
     - ``SATISFIED``
     - :doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`, §2 a §11 y §13 a §14, con el diagrama PlantUML de la cadena del *lock* (``model-residency-fifo-chain``): política pura en ``@offgrid/models`` (no público), verificada por las pruebas; fracciones 0,50 y 0,60 confirmadas por aserciones exactas; 0,70 (Android) y 0,78 (iOS) solo en comentarios (la prueba de 0,70 es tautológica; QA142-T-05, ``f8842ff``); sin llamadores de producción de ``markUsed`` ni ``pinned: true`` en ``src/``; liberaciones fuera del coordinador; en Android, memoria del sistema y no del proceso; disposición NOT_APPLICABLE para las cifras y escenarios A a E sin estrategia universal (§8)
     - —
   * - I142-23
     - 1.4.2, §23
     - Obligación
     - Diferenciar Model Management, Selection, Qualification, Loading, Residency, Eviction, Memory Budget, Resource Admission, Routing, Execution Target Selection e Inference Execution y determinar cuáles corresponden a necesidades diferenciadas de ehangor, sin convertir sus nombres en componentes
     - Aplicabilidad
     - ``SATISFIED``
     - :doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`, §12.1 a §12.3: evidencia contractual de ehangor por responsabilidad y disposición propuesta; la cobertura consolidada está en :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §19.4 y §19.5 (I142-97)
     - —
   * - I142-32
     - 1.4.2, §32; reiterada con cambio de alcance en §33 a §36
     - Obligación
     - Investigar Model Routing (implementado frente a propuesto), la estrategia de aceleración frente a dependencias e integraciones efectivas, las diez capas de compatibilidad, los binarios Hexagon y QNN (procedencia, versión, licencia, selección, *fallback*, riesgos) y los Engine Packs (distribución, adquisición y separación aplicación–motor–modelo), sin introducir un clasificador de intención, sin declarar integrado un runtime por la estrategia ni aceleración efectiva por la presencia de bibliotecas
     - Investigación externa
     - ``SATISFIED``
     - :doc:`Off Grid AI </knowledge-base/research/off-grid-ai-analysis>`, §6 a §10: ``MODEL_ROUTING.md`` es una propuesta y ``orchestrateTurn`` no existe; ``onnxruntime-react-native`` no está en las dependencias; ``libggml-htp-v*.so`` son binarios DSP compilados en una bifurcación de llama.rn, con licencia no verificada, y QNN sin licencia declarada (Restringido); los Engine Packs son binarios del motor por ABI con manifiesto firmado, no pesos; clasificador de intención NOT_APPLICABLE para ehangor
     - —
   * - I142-37
     - 1.4.2, §37; reiterada con cambio de alcance en §38 a §43
     - Obligación
     - Investigar el ASR y el TTS de OGAM (catálogo Whisper con su revisión y archivos, Qwen3-ASR mediante llama.rn, *fallback* de ASR, carril nativo y seguridad de contextos, contratos TTS frente a motores registrados) y diferenciar la voz conversacional del audio persistente, sin tamaños universales, sin interpretar la configuración como capacidad demostrada sobre archivos largos, sin degradaciones silenciosas y sin declarar cualificado un motor por su estado documental
     - Investigación externa
     - ``SATISFIED``
     - :doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>`, §3 a §5: catálogo contrastado con los modelos del experimento de ehangor (§3.2); Qwen3-ASR con contexto de 4096 tokens, sin segmentación ni marcas temporales (§3.3); el *fallback* no conserva qué modelo se usó (§3.4); tipos de *fallback* distinguidos; carril nativo y antecedentes de fallos también en :doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`, §11; Kokoro en el submódulo privado (Restringido) y Qwen3-TTS sin registrar (§4); VoiceBlueprintPro sigue como referencia funcional (§5)
     - —
   * - I142-44
     - 1.4.2, §44; reiterada con cambio de alcance en §45 y §46
     - Obligación
     - Investigar la Project Knowledge Base de OGAM, el ciclo de vida de los embeddings (verificando cada dato declarado) y la reconstrucción de índices, distinguiendo búsqueda textual, búsqueda semántica y RAG y relacionándolos con procedencia, revisión, validez y regeneración selectiva, sin seleccionar una base de datos vectorial
     - Investigación externa
     - ``SATISFIED``
     - :doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §3 a §5 y §10: declarado frente a código, motor compartido no público, verificación de los antecedentes del modelo de embeddings y del *rebuild* con sus condiciones de publicación; identidad de embeddings e índices frente a procedencia y revisión; ninguna tecnología seleccionada
     - —
   * - I142-47
     - 1.4.2, §47; reiterada con cambio de alcance en §48, §49 y §51
     - Obligación
     - Investigar la evolución de las descargas de OGAM (problemas históricos, corregidos y vigentes), ``ModelDownloadService`` con sus proveedores y operaciones efectivas, los grupos de artefactos de un modelo (identidad, dependencias, integridad individual y conjunta, estado parcial) y los artefactos versionados en Git, sin considerar disponible un modelo por existir su archivo principal ni adoptar la inclusión de modelos y binarios en Git
     - Investigación externa
     - ``SATISFIED``
     - :doc:`adquisición de artefactos </knowledge-base/research/model-artifact-acquisition-analysis>`, §2 a §5 y §9 a §13: cronología con el historial de OGAM, operaciones por proveedor y aserciones de las pruebas nativas de descarga, criterios candidatos de grupo de artefactos (precisión de DC-18) e inventario de artefactos en ``android/app/src/main/assets/`` con tamaño, procedencia y licencia; la decisión de FFmpeg y la separación de artefactos se preservan
     - —
   * - I142-50
     - 1.4.2, §50
     - Obligación
     - Contrastar la adquisición, la cola, los trabajos, reintentos, reanudación, cancelación, integridad, persistencia y la adquisición de FFmpeg de ehangor con la adquisición de video, audio, subtítulos, modelos, proyectores, tokenizers, runtimes, bibliotecas nativas y Engine Packs, sin declarar necesaria otra cola de descargas sin una diferencia contractual
     - Aplicabilidad
     - ``SATISFIED``
     - :doc:`adquisición de artefactos </knowledge-base/research/model-artifact-acquisition-analysis>`, §8: mecanismos existentes con su código, matriz de adquisición por tipo de artefacto y condiciones que la reanudación de modelos tendría que respetar; ninguna cola nueva
     - —
   * - I142-52
     - 1.4.2, §52; reiterada con cambio de alcance en §53 y §54
     - Obligación
     - Investigar Personal Mesh (alcance, vinculación, descubrimiento, identidad, autorización, cifrado, comunicación, sincronización, revocación) distinguiendo lo público de lo Pro, separar las diez capacidades entre dispositivos y determinar las necesidades del usuario independientes del mecanismo de comunicación, sin atribuir comportamiento a código no inspeccionable, sin confundir sincronización con procesamiento distribuido y sin diseñar protocolos
     - Investigación externa
     - ``SATISFIED``
     - :doc:`ejecución vinculada </knowledge-base/research/linked-device-execution-analysis>`, §2, §3 y §10: canal de archivos inspeccionado, aserciones de las pruebas indicadas, residencia del proceso en segundo plano (no de modelos), contradicciones internas de OGAM y lo Pro como Restringido; necesidades sin protocolo
     - —
   * - I142-55
     - 1.4.2, §55; reiterada con cambio de alcance en §56 y §57
     - Obligación
     - Investigar la documentación de ingeniería prioritaria de OGAM (problemas, alternativas, resultados, correcciones, divergencias y conocimiento aplicable), inspeccionar las aserciones, entradas y precondiciones de sus pruebas prioritarias y evaluar su CI y la consolidación de pruebas frente a los mecanismos de ehangor, sin introducir herramientas innecesarias
     - Investigación externa
     - ``SATISFIED``
     - :doc:`Off Grid AI </knowledge-base/research/off-grid-ai-analysis>`, §11 y §12 (documentos desactualizados respecto del código y particiones de Jest con su motivo); aserciones de las pruebas de residencia en :doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`, §2.6, de descarga en :doc:`adquisición de artefactos </knowledge-base/research/model-artifact-acquisition-analysis>`, §3.4, de Personal Mesh en :doc:`ejecución vinculada </knowledge-base/research/linked-device-execution-analysis>`, §2.3, y de empaquetado de embeddings en :doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §4.3, como «cubierto por pruebas (no ejecutado)»; ninguna herramienta añadida (I142-155)
     - —
   * - I142-58
     - 1.4.2, §58; reiterada con cambio de alcance en §59 a §61
     - Obligación
     - Investigar a fondo SmolChat-Android como referencia prioritaria: revisión efectiva, módulos (dependencias, responsabilidades, artefactos, uso funcional real, pruebas y licencias), el módulo ``smollm`` y su AAR, y la separación de artefactos por plataforma, sin confundir la inclusión en Gradle con el uso efectivo ni exigir una construcción Android que el entorno no permite
     - Investigación externa
     - ``SATISFIED``
     - :doc:`SmolChat-Android </knowledge-base/research/smolchat-android-analysis>`, §1 a §4: commit ``af1ad0a`` y árbol ``b7d2e3c1``, submódulos no inicializados con sus commits fijados adquiridos aparte; ``smolvectordb`` declarado y no usado por la aplicación; contenido del AAR por inspección: sin SDK ni NDK no se construyó AAR, APK ni ``.so`` ARM, y los experimentos se hicieron en un anfitrión x86_64, registrado como limitación (§23)
     - —
   * - I142-62
     - 1.4.2, §62; reiterada con cambio de alcance en §63 a §67
     - Obligación
     - Investigar la cadena de construcción nativa de SmolChat (configuración y su alcance, responsabilidades de SDK, NDK, Gradle, CMake, Clang, JNI y llama.cpp por fase, ABI frente a ISA, detección de instrucciones con ``cpu_features``, variantes de bibliotecas con su alcance real y Vulkan clasificado por niveles), sin usar la arquitectura como criterio completo de cualificación, sin declarar optimizado el runtime por los *flags* de la biblioteca JNI ni inferencia Vulkan sin evidencia
     - Investigación externa
     - ``SATISFIED``
     - :doc:`SmolChat-Android </knowledge-base/research/smolchat-android-analysis>`, §5 a §10: valores verificados con su alcance por módulo; selección de la variante con ``cpu_features``; las optimizaciones de las variantes alcanzan el código JNI y no el de llama.cpp ni los *kernels* GGML (SC-VAR-01, corregido también en :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §14.4); Vulkan en la orden de enlace del JNI, pero ``GGML_VULKAN`` desactivado: backend no construido ni seleccionado
     - —
   * - I142-68
     - 1.4.2, §68; reiterada con cambio de alcance en §69 a §74
     - Obligación
     - Reconstruir el flujo Kotlin–JNI–C++–llama.cpp de SmolChat, documentar por operación la API de inferencia (contrato, precondiciones, estado, recursos, errores, cancelación y pruebas) separando lo de chat de lo general, ``InferenceParams``, ``GGUFReader``, ``mmap``/``mlock``, la seguridad del ciclo de vida y la compatibilidad JNI en relación con la divergencia de VoiceBlueprintPro, sin tratar la lectura de metadatos como compatibilidad ni una diferencia estática como fallo demostrado
     - Investigación externa
     - ``SATISFIED``
     - :doc:`SmolChat-Android </knowledge-base/research/smolchat-android-analysis>`, §11 a §17 (con el contraste con el carril nativo y el gestor de residencia de OGAM); discrepancia JNI de VoiceBlueprintPro ampliada sin declararla fallo de ejecución (:doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §10.3; ``68e2354``)
     - —
   * - I142-75
     - 1.4.2, §75; reiterada con cambio de alcance en §76 a §80
     - Obligación
     - Investigar el servidor de inferencia Ktor de SmolChat (implementación, subconjunto HTTP efectivo, configuración, seguridad), los servicios en primer plano de Android con sus propiedades de continuidad y el teléfono como proveedor de recursos, distinguiendo código existente de funcionalidad cualificada, sin declarar compatibilidad completa con la API de OpenAI, sin recomendar su configuración para ehangor y sin fijar un dispositivo como cliente o servidor permanente
     - Investigación externa
     - ``SATISFIED``
     - :doc:`ejecución vinculada </knowledge-base/research/linked-device-execution-analysis>`, §4 a §9: rutas y campos efectivos, valores verificados en su origen, exposición en ``0.0.0.0`` sin autenticación efectiva, *wake lock* de cuatro horas verificado y continuidad no garantizada; escenarios entre dispositivos como necesidades, restricciones y alternativas
     - —
   * - I142-78
     - 1.4.2, §78; reiterada en §147
     - Restricción
     - No exponer servicios experimentales a redes externas ni información del usuario; si se experimenta, hacerlo en entornos controlados y aislados
     - Investigación externa
     - ``NOT_VERIFIED``
     - Indicio, no prueba: el servidor de SmolChat se investigó sin ejecutarlo (ningún hallazgo de :doc:`ejecución vinculada </knowledge-base/research/linked-device-execution-analysis>` alcanza el nivel Ejecutado, §1.1); el experimento de búsqueda y el de multiplexación son locales y sin red (:doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §9.2; :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §14.6)
     - Evidencia insuficiente: la exposición de un servicio durante un experimento no deja rastro en el repositorio
   * - I142-81
     - 1.4.2, §81; reiterada con cambio de alcance en §82
     - Obligación
     - Investigar Moonshine en SmolChat y en su biblioteca (variantes, formatos, revisiones, licencias y capacidades efectivas) y distinguir dictado, reconocimiento en tiempo real y transcripción multimedia completa, sin atribuirles transcripción multimedia por reconocer voz desde el micrófono
     - Investigación externa
     - ``SATISFIED``
     - :doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>`, §6 y §7: uso de Moonshine en SmolChat, biblioteca ``moonshine`` adquirida con su commit, licencia por modelo (no comercial para los modelos sin *streaming* de idiomas distintos del inglés, incluido el español base) y alternativas *upstream* para la transcripción de archivos
     - —
   * - I142-83
     - 1.4.2, §83; reiterada con cambio de alcance en §84
     - Obligación
     - Investigar el módulo de Hugging Face de SmolChat y su descarga y registro de modelos (identidad, integridad, SHA-256, revisiones fijadas, reanudación, recuperación, transacciones, conjuntos de archivos) y contrastarlos con OGAM y con ehangor
     - Investigación externa
     - ``SATISFIED``
     - :doc:`adquisición de artefactos </knowledge-base/research/model-artifact-acquisition-analysis>`, §6 (lo que se sabe antes y después de descargar y las comprobaciones del §84) y §8 a §9 (contraste)
     - —
   * - I142-85
     - 1.4.2, §85; reiterada con cambio de alcance en §86
     - Obligación
     - Determinar el comportamiento efectivo de ``Task`` de SmolChat sin confundirlo con Job de ehangor y si los perfiles, configuración, trabajos y proyectos existentes satisfacen las actividades repetibles de los escenarios A a D, sin implementar un motor de *workflows* ni reintroducir Workflow sin justificación semántica y funcional
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`capacidades </analysis/capabilities>`, §15.1 y :doc:`modelo conceptual </analysis/domain-model>`, §2.15: ``Task`` es un *preset* copiado al usarse; las actividades repetibles se clasifican con los conceptos y capacidades existentes; Workflow sigue descartado
     - —
   * - I142-87
     - 1.4.2, §87
     - Obligación
     - Investigar SmolVectorDB (contrato, identidad de datos, persistencia, dimensiones, métrica, carga, liberación y pruebas) y comprobar si la aplicación lo usa, sin declarar RAG de extremo a extremo por la existencia de una biblioteca vectorial
     - Investigación externa
     - ``SATISFIED``
     - :doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §6; :doc:`SmolChat-Android </knowledge-base/research/smolchat-android-analysis>`, §2 (módulo no usado por la aplicación)
     - —
   * - I142-88
     - 1.4.2, §88; reiterada con cambio de alcance en §89 y §90
     - Obligación
     - Investigar el *benchmark* integrado de SmolChat frente a XeBench, el significado y las condiciones de la tabla histórica de *flags* ARM y las aserciones y brechas de sus pruebas instrumentadas, sin extrapolar resultados a otros dispositivos ni declarar ejecutadas pruebas solo identificadas
     - Investigación externa
     - ``SATISFIED``
     - :doc:`SmolChat-Android </knowledge-base/research/smolchat-android-analysis>`, §18 a §20
     - —
   * - I142-91
     - 1.4.2, §91
     - Obligación
     - Adquirir las referencias adicionales con aportación diferencial (priorizando Moonshine, Android-Document-QA, Sentence-Embeddings-Android y ``cpu_features``) y determinar la aplicabilidad de las referencias visuales según las necesidades reales de comprensión multimedia, sin ampliar indiscriminadamente el alcance
     - Investigación externa
     - ``SATISFIED``
     - Moonshine (:doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>`, §6.2), ``cpu_features`` en el commit fijado por SmolChat (:doc:`SmolChat-Android </knowledge-base/research/smolchat-android-analysis>`, §8), Android-Document-QA y Sentence-Embeddings-Android (:doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §7) adquiridas en ``/tmp/ref142``; CLIP, Segment-Anything y Depth-Anything evaluadas por aplicabilidad sin adquirirlas (:doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §8)
     - —
   * - I142-92
     - 1.4.2, §92; reiterada con cambio de alcance en §93
     - Obligación
     - Consolidar la comparación de responsabilidades principales de las doce referencias y la comparación OGAM–SmolChat, verificando cada afirmación en las revisiones investigadas y ampliando las dimensiones pertinentes, sin convertir la clasificación en dependencia tecnológica
     - Investigación externa
     - ``SATISFIED``
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §14.1 a §14.4 y §14.6: doce referencias y doce dimensiones verificadas o precisadas, tres «investigar» resueltos y ocho dimensiones añadidas; correcciones trazables de la 1.4.1 (licencia de OGAM, alcance de las variantes de SmolChat)
     - —
   * - I142-94
     - 1.4.2, §94; reiterada con cambio de alcance en §95
     - Obligación
     - Evaluar las siete alternativas de integración de inferencia (portabilidad, rendimiento, costes, mantenimiento, dependencias, aislamiento, compatibilidad, ciclo de vida, seguridad, pruebas, distribución y licencias) y preservar la separación entre núcleo, aplicación, integración de plataforma, *binding*, runtime, backend, modelo, gestión de recursos y construcción, sin seleccionar una alternativa por el lenguaje ni aprobar un diagrama de componentes
     - Investigación externa
     - ``SATISFIED``
     - :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §16.5 y §16.6; citado sin duplicar en :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §14.5
     - —
   * - I142-96
     - 1.4.2, §96
     - Obligación
     - Recuperar la disposición ALREADY_COVERED de la concurrencia y el ciclo de vida y reconsiderarla mediante una comparación contractual con OGAM y SmolChat, sin cambiarla automáticamente
     - Aplicabilidad
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §19.2: disposición anterior, evidencia nueva, fundamento, impacto y nueva disposición (EXTENDS_EXISTING por responsabilidad, conservando ALREADY_COVERED para lo que tenía contrato); la contradicción entre las propuestas de dos frentes se resuelve dividiendo la frase; el texto del §12.5 se conserva
     - —
   * - I142-97
     - 1.4.2, §97; reiterada con cambio de alcance en §98
     - Entregable
     - Matriz diferencial de las diecinueve responsabilidades (necesidad, contrato esperado, implementación existente, evidencia, pruebas, cobertura, restricciones, disposición, relación funcional y trabajo futuro) en la autoridad existente, con las categorías de cobertura vigentes y sin declarar cubierta una responsabilidad por similitud de nombres
     - Aplicabilidad
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §19.3 a §19.5 y §19.7: 4 cubiertas, 8 parciales, 3 no cubiertas (Model Residency, Native Operation Serialization, Model Fallback), 3 diferidas y 1 no aplicable; la cola controla trabajos y no memoria residente, y cancelar un trabajo no demuestra cancelación segura de operaciones nativas
     - —
   * - I142-99
     - 1.4.2, §99
     - Restricción
     - No justificar una segunda cola, sistema de trabajos, mecanismo de descargas, coordinador ni sistema de recuperación; determinar qué responsabilidades se consolidan y cuáles necesitan contratos diferenciados, sin presuponer servicios independientes
     - Aplicabilidad
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §19.6; :doc:`adquisición de artefactos </knowledge-base/research/model-artifact-acquisition-analysis>`, §8 (sin cola de descargas nueva)
     - —
   * - I142-100
     - 1.4.2, §100; reiterada con cambio de alcance en §101
     - Actividad
     - Recuperar íntegramente el experimento de whisper.cpp de la 1.4.1 (hardware, runtime, revisión, *flags*, modelos, *hashes*, corpus, configuración, repeticiones, normalización y cálculo de WER, RSS y RTF), comprobar la reproducibilidad de sus condiciones e interpretar si la mejora de WER justifica el coste, sin repetirlo por la mera mención ni generalizar una diferencia pequeña
     - Verificación y evidencia
     - ``SATISFIED``
     - :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §16 (condiciones, reproducibilidad e interpretación diferencial) y :doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>`, §8 y §9; control repetido solo como parte de la campaña: tiny.en tres de tres con WER 0,117 idéntico y RSS máximo 253,9 MiB frente a 253,6 (:download:`asr-cpu-comparison.json <../quality/experiments/asr-cpu-comparison.json>`; :download:`whisper-cpp-cpu-transcription.json <../quality/experiments/whisper-cpp-cpu-transcription.json>`)
     - —
   * - I142-102
     - 1.4.2, §102
     - Obligación
     - Investigar las alternativas ASR (Whisper tiny, base y otras justificadas, Moonshine Tiny y Base, Qwen3-ASR, Zipformer, Parakeet y sherpa-onnx) con modelo exacto, revisión, idioma, tamaño, representación, runtime, backend, licencia, marcas temporales, segmentación, *streaming* y requisitos, sin clasificar por número de parámetros
     - Investigación externa
     - ``SATISFIED``
     - :doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>`, §10
     - —
   * - I142-103
     - 1.4.2, §103; reiterada con cambio de alcance en §104 y §105
     - Actividad
     - Realizar experimentos ASR aislados, proporcionados y justificados, con métricas generales y críticas para el propósito del usuario y con la segmentación de contenido extenso, preservando causa, combinación, evidencia, preparación, procedimiento y veredicto de lo no ejecutable, sin descargas indiscriminadas de varios gigabytes ni servicios remotos como sustituto de la inferencia local
     - Verificación y evidencia
     - ``SATISFIED``
     - :download:`asr-cpu-comparison.json <../quality/experiments/asr-cpu-comparison.json>`: 24 combinaciones registradas, cada una con sus repeticiones, con procedencia de guiones, binarios y modelos con SHA-256, corpus inglés (LibriSpeech, el de la 1.4.1) y español (MLS) y tres combinaciones no ejecutadas con su causa y procedimiento (Qwen3-ASR por presupuesto); :doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>`, §11 a §13 (WER, CER, RSS, tiempos, contención de la máquina compartida, archivo largo entero frente a VAD); veredictos candidatos ``EXECUTABLE_NOT_QUALIFIED``
     - —
   * - I142-106
     - 1.4.2, §106
     - Obligación
     - Ampliar la unidad de cualificación con las dimensiones de identidad pertinentes (modelo, formato, artefactos, runtime, *binding*, construcción, ABI, ISA, backend, hardware, sistema, configuración, condiciones de recursos, caso de uso, corpus y criterios) sin convertirlas en entidades de software
     - Verificación y evidencia
     - ``SATISFIED``
     - :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §15 (dieciséis dimensiones y su aplicación retroactiva al experimento de la 1.4.1)
     - —
   * - I142-107
     - 1.4.2, §107
     - Obligación
     - Investigar modelos pequeños y especializados distinguiendo capacidad, calidad, coste, tamaño, contexto, memoria, rendimiento y reutilización, buscando la combinación de menor coste que satisfaga cada actividad, sin imponer Qwen3.5-9B ni elegir un modelo solo porque se ejecuta
     - Verificación y evidencia
     - ``SATISFIED``
     - :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §17
     - —
   * - I142-108
     - 1.4.2, §108; reiterada con cambio de alcance en §109
     - Obligación
     - Investigar corpus diferenciados por actividad, priorizando contenido técnico de larga duración y con distintos acentos, con material cuya investigación y conservación estén permitidas, sin un corpus genérico único ni confundir precisión general con suficiencia técnica
     - Verificación y evidencia
     - ``SATISFIED``
     - :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §18 (referencia por actividad, inventario de corpus candidatos y condiciones de uso) y §19
     - —
   * - I142-110
     - 1.4.2, §110
     - Obligación
     - Recuperar los criterios de calidad de traducción, distinguir la traducción técnica escrita de la adaptada al doblaje e investigar la evaluación automática y humana, sin umbrales arbitrarios
     - Verificación y evidencia
     - ``SATISFIED``
     - :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §20
     - —
   * - I142-111
     - 1.4.2, §111
     - Obligación
     - Investigar la cualificación de rendimiento (procesamiento del *prompt*, generación, TTFT, RTF, tiempo total, memoria, carga, liberación, rendimiento sostenido, energía, temperatura, concurrencia y recuperación) sin usar los tokens por segundo como criterio único
     - Verificación y evidencia
     - ``SATISFIED``
     - :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §21
     - —
   * - I142-112
     - 1.4.2, §112
     - Obligación
     - Conservar los veredictos de cualificación vigentes sin declarar incompatible una combinación por falta de hardware ni cualificada por producir una respuesta
     - Verificación y evidencia
     - ``SATISFIED``
     - :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §22 (con la divergencia DV-17); Qwen3-ASR no ejecutado queda ``UNVERIFIED``, no ``INCOMPATIBLE`` (:doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>`, §11.6 y §11.7)
     - —
   * - I142-113
     - 1.4.2, §113; reiterada con cambio de alcance en §114 y §115
     - Obligación
     - Recuperar NEED-13 y su relación con C19 distinguiendo la necesidad de la solución, investigar por separado los niveles A (exportación), B (consulta sincronizada) y C (reproducción integrada) y el escenario de reproducción multilingüe, determinando qué satisface un reproductor externo, sin ordenar todavía la implementación
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §14.2 a §14.4: el reproductor externo satisface parte de los doce pasos y no la transcripción relacionada, la búsqueda de terminología ni las revisiones; sin orden de implementación
     - —
   * - I142-116
     - 1.4.2, §116; reiterada con cambio de alcance en §117
     - Obligación
     - Ampliar solo lo necesario de las referencias multimedia (audio externo, pistas, idioma, sincronización, *seeking*, eventos, subtítulos, integración y compatibilidad) y el experimento de multiplexación, distinguiendo reproducir, crear contenedor, asociar, recodificar y transformar, sin un reproductor propio ni exigir aceleración de video donde no hace falta
     - Investigación externa
     - ``SATISFIED``
     - :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §14.5 y §14.6 (experimento aislado sobre material sintético, sin red, con órdenes fuera del repositorio)
     - —
   * - I142-118
     - 1.4.2, §118
     - Obligación
     - Investigar los subtítulos externos, seleccionables, permanentes, bilingües, originales y traducidos con su sincronización, importación y exportación, usando la preferencia por los seleccionables solo como orientación para preparar decisiones
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §14.7
     - —
   * - I142-119
     - 1.4.2, §119
     - Obligación
     - Investigar las relaciones entre contenido de origen, artefacto adquirido, derivado y exportado y los mecanismos conceptuales de identidad, procedencia, revisiones, conservación, sustitución autorizada, eliminación y recuperación, sin duplicación innecesaria ni destrucción silenciosa
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §14.8
     - —
   * - I142-120
     - 1.4.2, §120; reiterada con cambio de alcance en §121
     - Obligación
     - Recuperar la decisión de motor único multiplataforma (significado, fundamento, alcance, restricciones, autoridad, alternativas, elementos afectados) y contrastar sus interpretaciones, sin revocarla ni modificarla y sin equiparar motor funcional único con runtime único
     - Investigación externa
     - ``SATISFIED``
     - :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §16.1 y §16.2 (ADR-0032 recuperado; las interpretaciones del §121 frente a las nueve del §6.2)
     - —
   * - I142-122
     - 1.4.2, §122
     - Obligación
     - Contrastar la construcción por plataforma (Android, iOS/iPadOS, Windows, Linux, macOS) distinguiendo código, configuración, binarios, aplicación y distribución, sin tomar la disponibilidad de una cadena como prueba de portabilidad funcional
     - Investigación externa
     - ``SATISFIED``
     - :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §16.3
     - —
   * - I142-123
     - 1.4.2, §123
     - Restricción
     - Contrastar de nuevo la organización de repositorios de las referencias sin crear repositorios de ehangor ni convertir la organización de una referencia en decisión del producto
     - Investigación externa
     - ``SATISFIED``
     - :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §16.4; un único repositorio (I142-05)
     - —
   * - I142-124
     - 1.4.2, §124
     - Obligación
     - Recuperar la disposición individual de los 56 candidatos distinguiendo cobertura aceptada, mediante propuestas, parcial, ampliación, contradicción, diferimiento y candidato nuevo, sin aprobar flujos propuestos por disposición administrativa ni repetir la evaluación completa
     - Trazabilidad
     - ``SATISFIED``
     - :doc:`trazabilidad </requirements/traceability>`, §13: siete clases dentro de las cuatro disposiciones vigentes (16 aceptadas, 1 mixta y 12 mediante propuestas dentro de los 29 cubiertos), evidencia nueva con el formato del §162 y propuestas para la 1.5.0; ninguna disposición cambia ni se aprueba un flujo
     - —
   * - I142-125
     - 1.4.2, §125
     - Obligación
     - Recuperar las propuestas de extracción de términos y glosarios y clasificarlas como capacidad, caso de uso, requisito, regla, producto de información o configuración reutilizable, sin imponer identificadores fuera de las autoridades vigentes
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`capacidades </analysis/capabilities>`, §15.2
     - —
   * - I142-126
     - 1.4.2, §126
     - Obligación
     - Contrastar las necesidades de búsqueda entre transcripciones con búsqueda textual, por metadatos, por idioma, semántica, embeddings, fragmentos, referencias temporales y RAG, y determinar si se localiza un fragmento sin generar una respuesta con un LLM
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`capacidades </analysis/capabilities>`, §15.3; :doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §9 (con un experimento aislado que localiza un segmento sin LLM)
     - —
   * - I142-127
     - 1.4.2, §127; reiterada con cambio de alcance en §128 a §130
     - Obligación
     - Recuperar los contratos de Segment, Revision y Execution Target (significado, identidad, responsabilidad, perspectiva, relaciones, cardinalidades, invariantes, restricciones y preguntas), distinguiendo las segmentaciones con identidad persistente, la revisión de un producto frente a versión de modelo y nueva ejecución, y si Execution Target es dominio o soporte, sin convertir conceptos tecnológicos en conceptos de negocio ni Execution Target en un servidor obligatorio
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`modelo conceptual </analysis/domain-model>`, §2.11 a §2.14 y §11: DC-26 a DC-28 precisados sin cambio de estado; Q18 nueva
     - —
   * - I142-131
     - 1.4.2, §131
     - Obligación
     - Recuperar el fundamento del descarte de Workflow y Attempt y reconsiderarlo solo con evidencia nueva, determinando si las necesidades se satisfacen con los conceptos existentes, sin reabrirlos por similitud
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`modelo conceptual </analysis/domain-model>`, §2.15: descartes preservados con la evidencia de SmolChat y de las actividades repetibles
     - —
   * - I142-132
     - 1.4.2, §132
     - Obligación
     - Recuperar Q9 a Q17 desde sus autoridades con texto exacto, contexto, conceptos, necesidades, capacidades, UC, alternativas, evidencia existente y nueva, restricciones, consecuencias, recomendación, actividades condicionadas y autoridad de aprobación, priorizando Q9, Q11 y Q13, resolviendo las sustentadas por decisiones vigentes y preparando las demás
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`modelo conceptual </analysis/domain-model>`, §9.1 y §9.2: Q9 a Q18 con los catorce elementos; Q11 y Q13 resueltas en parte por decisiones y reglas vigentes; ninguna se cierra
     - —
   * - I142-133
     - 1.4.2, §133; reiterada con cambio de alcance en §134 a §142
     - Obligación
     - Recuperar e investigar D141-01 a D141-09 y preparar recomendaciones fundamentadas con la evaluación específica de cada una (consumo multilingüe, subtítulos, preservación del original, motor único, clonación de voz, licencias de modelos, corpus y cualificación, modelo conceptual y Opal), relacionando las cuestiones resueltas por decisiones vigentes, sin registrar recomendaciones como decisiones aprobadas ni volver a pedir una decisión ya aprobada
     - Planificación
     - ``SATISFIED``
     - :doc:`plan de continuidad </project-management/continuity-plan>`, §15.1 (``b89ecd6``): nueve decisiones preparadas y ninguna aprobada; relaciones con decisiones vigentes no registradas en la 1.4.1 (BR-53 y D-22 con D141-03; D-24 con D141-06); cambios de recomendación con su fundamento (D141-01, D141-03, D141-05, D141-06, D141-08); licencias de NLLB, Sortformer y OmniVoice por revisión; Opal identificado como candidato con su disposición (:doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §14.9)
     - —
   * - I142-143
     - 1.4.2, §143
     - Obligación
     - Preparar cada decisión en las autoridades existentes con sus dieciséis elementos (pregunta, contexto, necesidad, alternativas, evidencia, restricciones, ventajas, desventajas, riesgos, consecuencias funcionales, conceptuales y técnicas, reversibilidad, actividades condicionadas, recomendación y autoridad), sin decisiones genéricas
     - Planificación
     - ``SATISFIED``
     - :doc:`plan de continuidad </project-management/continuity-plan>`, §15.1: una tabla de dieciséis filas por decisión y dieciséis actividades condicionadas registradas
     - —
   * - I142-144
     - 1.4.2, §144
     - Obligación
     - Verificar de forma independiente las licencias de OGAM, SmolChat, VoiceBlueprintPro, llama.cpp, GGML, whisper.cpp, Moonshine, ``cpu_features``, *bindings*, bibliotecas nativas, modelos, pesos y artefactos distribuidos, sin extender las licencias principales a dependencias y modelos
     - Investigación externa
     - ``SATISFIED``
     - :doc:`Off Grid AI </knowledge-base/research/off-grid-ai-analysis>`, §13 (MIT del repositorio frente a paquetes AGPL-3.0-only, escritorio AGPL-3.0 y binarios sin licencia declarada); :doc:`SmolChat-Android </knowledge-base/research/smolchat-android-analysis>`, §21 (Apache-2.0 y MIT por componente); :doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>`, §2 y §6.2 (Moonshine por modelo; whisper.cpp MIT); :doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>` sin cambio (AGPL-3.0-only); modelos por revisión en :doc:`plan de continuidad </project-management/continuity-plan>`, §15.1 (D141-06)
     - —
   * - I142-145
     - 1.4.2, §145
     - Restricción
     - Distinguir investigación, comprensión contractual, reutilización conceptual, incorporación de código, integración como biblioteca, proceso independiente, distribución e implementación propia; no copiar código de productos externos a ehangor durante la 1.4.2 y buscar modalidades permitidas en lugar de abandonar una necesidad por su licencia
     - Investigación externa
     - ``SATISFIED``
     - Ningún archivo fuera de ``doc/`` en ``3a96c90..dd03102`` (I142-05); las investigaciones citan rutas, líneas y símbolos sin copiar código; las licencias restrictivas se tratan por modalidad (modelos de Moonshine no comerciales investigables y no aplicables al producto mientras D141-06 no diga otra cosa: :doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>`, §15; distribución sin pesos no comerciales: :doc:`plan de continuidad </project-management/continuity-plan>`, §15.1, D141-06). Evaluada sobre ``dd03102``; se recomprueba en la configuración publicada (I142-173).
     - —
   * - I142-146
     - 1.4.2, §146
     - Restricción
     - Sin Thyrox como *provider* ni dependencias, contratos obligatorios, servicios, infraestructura o código de Thyrox sin autorización en ehangor (AC-04)
     - Thyrox
     - ``SATISFIED``
     - ``pyproject.toml`` y ``uv.lock`` sin cambios y ningún archivo fuera de ``doc/`` en ``3a96c90..dd03102``; ninguna investigación de la 1.4.2 usa Thyrox. Evaluada sobre ``dd03102``; se recomprueba en la configuración publicada (I142-173).
     - —
   * - I142-147
     - 1.4.2, §147
     - Obligación
     - Investigar la privacidad y seguridad de la inferencia local y remota, telemetría, transferencia, exposición de servidores, identidad y autorización de dispositivos, cifrado, eliminación, consentimiento, procedencia e integridad de modelos y artefactos, datos sensibles y referencias vocales, sin declarar privacidad garantizada por ser local
     - Negocio y producto
     - ``SATISFIED``
     - :doc:`ejecución vinculada </knowledge-base/research/linked-device-execution-analysis>`, §7 y §11 (servidores, credenciales en claro en la red local en OGAM, autorización y revocación); integridad y procedencia de artefactos en :doc:`adquisición de artefactos </knowledge-base/research/model-artifact-acquisition-analysis>`, §2 y §6; firma y verificación de Engine Packs en :doc:`Off Grid AI </knowledge-base/research/off-grid-ai-analysis>`, §10; referencias vocales y consentimiento en :doc:`plan de continuidad </project-management/continuity-plan>`, §15.1 (D141-05)
     - —
   * - I142-148a
     - 1.4.2, §148
     - Obligación
     - Usar agentes y subagentes en VM-a753 para investigación, inspección, comparación, experimentación aislada, documentación y auditoría (AC-02, confirmada por la 1.4.2)
     - Agentes
     - ``SATISFIED``
     - :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.2, Coordinación: diez frentes en la primera ola (``ws/ogam-platform`` a ``ws/domain``) y, en la segunda, cobertura, decisiones, inventario y obligaciones; doce fusiones en ``3a96c90..dd03102``
     - —
   * - I142-148b
     - 1.4.2, §148
     - Restricción
     - La autorización corresponde exclusivamente a VM-a753 (AC-02)
     - Agentes
     - ``NOT_VERIFIED``
     - Indicio, no prueba: los commits de ``3a96c90..dd03102`` y los hallazgos de los frentes proceden de esta VM
     - Evidencia insuficiente: un uso en otro entorno no deja rastro en este repositorio
   * - I142-149
     - 1.4.2, §149
     - Obligación
     - Distribuir los frentes A a Q agrupando responsabilidades y evitando duplicaciones, sin un agente por frente
     - Agentes
     - ``SATISFIED``
     - Catorce frentes de agentes para diecisiete frentes de la instrucción: OGAM en dos (plataforma; residencia y memoria) más adquisición, voz, búsqueda y dispositivos vinculados agrupando partes de B a I; cobertura y decisiones en la segunda ola sobre lo integrado (:doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.2); las contradicciones entre frentes se resolvieron en un solo lugar (:doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §19.2). La auditoría independiente (frente Q) está pendiente (I142-163). Evaluada sobre ``dd03102``; se recomprueba en la configuración publicada (I142-173).
     - —
   * - I142-150
     - 1.4.2, §150
     - Obligación
     - Cada agente preserva progresivamente referencia, revisión, ubicación, símbolos, contratos, hallazgos, evidencia, pruebas, restricciones, evaluación, disposición, preguntas y estado, sin dejarlos solo en su contexto, con los mecanismos existentes y sin un sistema de persistencia nuevo
     - Agentes
     - ``SATISFIED``
     - Archivos de hallazgos por agente fuera del repositorio, actualizados por hitos, con el procedimiento de la :doc:`coordinación de agentes </project-management/agent-coordination>`, §7; su contenido con autoridad está en las investigaciones integradas y las propuestas para autoridades ajenas se entregan como «propuestas integrables»; ningún mecanismo nuevo (I142-155)
     - —
   * - I142-151a
     - 1.4.2, §151
     - Obligación
     - Recuperar el incumplimiento I141-124b e investigar su causa, responsabilidades, autoridades afectadas, comportamiento de los agentes y medidas correctivas y preventivas, sin declararlo resuelto porque exista una regla documental
     - Agentes
     - ``SATISFIED``
     - Registro I141-124b de la tabla de incumplimientos (§5.3) con causa, alcance, evidencia (22 commits de la vista generada en ``37c76d4..a9ff759``), acción correctiva y preventiva (coordinación de agentes, §5); sigue «Abierto» y ``NONCOMPLIANT`` en ``dd03102``; la regla preventiva rige el reparto de la 1.4.2 (:doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.2, Coordinación). La eficacia y las reincidencias se evalúan en I142-151b. Evaluada sobre ``dd03102``; se recomprueba en la configuración publicada (I142-173).
     - —
   * - I142-152
     - 1.4.2, §152
     - Restricción
     - Identificar qué autoridades compartidas son fuentes y cuáles vistas generadas (CSV y vista de disposición, índices, inventario, matrices, registros de obligaciones y de ejecución, trazabilidad) y no permitir modificaciones concurrentes no coordinadas
     - Agentes
     - ``SATISFIED``
     - Contexto de los frentes: CSV, vista de disposición, índices, inventario, matriz, registro de ejecuciones, continuidad y riesgos prohibidos en sus commits salvo delegación exclusiva; la comprobación de cada fusión no encuentra archivos prohibidos tocados salvo el plan de continuidad por su único delegado (``b89ecd6``); ``git log 3a96c90..dd03102`` de esos archivos: solo ``24ef86f`` y ``f797d18`` de la coordinación y ``b89ecd6``. Evaluada sobre ``dd03102``; se recomprueba en la configuración publicada (I142-173).
     - —
   * - I142-153
     - 1.4.2, §153
     - Obligación
     - Establecer responsabilidades explícitas de agentes y coordinador antes de distribuir el trabajo, sin que cada agente regenere vistas compartidas: la regeneración la hace el coordinador en puntos de integración justificados, tras consolidar las fuentes
     - Agentes
     - ``SATISFIED``
     - :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.2, Coordinación (``24ef86f``, antes de la primera fusión): los frentes entregan propuestas y la coordinación las aplica con una regeneración por punto de integración; en ``3a96c90..dd03102`` la vista de disposición cambia en un solo commit, de la coordinación (``f797d18``), y ninguna rama ``ws/*`` tiene commits propios sobre la vista, el CSV ni el índice. Evaluada sobre ``dd03102``; se recomprueba en la configuración publicada (I142-173).
     - —
   * - I142-151b
     - 1.4.2, §151; reiterada con cambio de alcance en §154
     - Actividad
     - Investigar la eficacia y las reincidencias de la medida preventiva de I141-124b reuniendo durante la ejecución su evidencia (regeneraciones necesarias y realizadas, quién y por qué, duplicadas, conflictos evitables y reincidencias), distinguiendo cambios de fuentes de regeneraciones de vistas, y ante una reincidencia identificar su causa, corregir el mecanismo, verificar de nuevo y preservar el incumplimiento, sin borrar el registro histórico ni cerrarlo retrospectivamente
     - Agentes
     - ``SATISFIED``
     - En la 1.4.2 la regla rigió desde el reparto (RUN-1.4.2): en ``3a96c90..3979a6c`` la vista solo cambia en cuatro commits de integración de la coordinación, una regeneración por punto de integración (``f797d18``, ``541c955``, ``a250e61`` y ``e316eab``), ningún commit de los frentes (30 en ``3a96c90..a250e61`` y los de las correcciones) toca la vista, el CSV ni el índice, y ninguna fusión tuvo conflictos en ellos; la auditoría de coordinación (QA142-S, §184) lo confirma y deja como residuos la mezcla de regeneración y cambios semánticos (S-08), commits intermedios que no pasan ``docs`` (S-09) y delegaciones secuenciales de autoridades compartidas (S-07). Eficacia demostrada para las regeneraciones y no para los commits intermedios (QA142-S-09, S-17): la acción preventiva se amplía en la coordinación de agentes, §5, y se comprueba en la siguiente ejecución con agentes; I141-124b sigue abierto. El JSON de la campaña ASR (166 KB) supera el «JSON pequeño» del contexto de los frentes; la coordinación lo aceptó al integrarlo (QA142-S-15). Registro: I141-124b, §5.3
     - —
   * - I142-155
     - 1.4.2, §155; reiterada con cambio de alcance en §159
     - Restricción
     - No implementar otro coordinador, registro de agentes, sistema de *claims*, generador documental, framework de investigación ni mecanismo de sincronización, ni convertir ``ehangor/scripts/`` en utilerías de documentación o administración de la ejecución; corregir el uso de los mecanismos existentes
     - Herramientas de ingeniería
     - ``SATISFIED``
     - ``git diff --stat 3a96c90 dd03102 -- tools scripts ehangor``: vacío; los frentes usan ``run_checks``, ``render_diagrams``, ``check_links`` y ``document_disposition`` existentes; los guiones de los experimentos viven en ``/tmp/exp142`` con su SHA-256 (conservados desde la 1.4.3 en ``.agents/workspace/<actividad>/scripts/``, p. ej. ``asr-cpu-comparison/scripts/``) (:download:`asr-cpu-comparison.json <../quality/experiments/asr-cpu-comparison.json>`). Evaluada sobre ``dd03102``; se recomprueba en la configuración publicada (I142-173).
     - —
   * - I142-156
     - 1.4.2, §156
     - Obligación
     - Cobertura individual de los 75 grupos temáticos (bloques A a F) con su disposición, sin que representen agentes, documentos ni tareas obligatorias
     - Planificación
     - ``SATISFIED``
     - :doc:`plan de continuidad </project-management/continuity-plan>`, §15.5: los 75 grupos (A a BW) con autoridad y disposición; ninguno sin autoridad; cuatro remiten al cierre (BQ, BT, BU, BV)
     - —
   * - I142-157
     - 1.4.2, §157
     - Restricción
     - Recuperar las autoridades vigentes de ``doc/`` y consolidar en ellas, sin autoridades paralelas
     - Arquitectura documental
     - ``SATISFIED``
     - Siete investigaciones nuevas en ``doc/knowledge-base/research/`` por responsabilidades no cubiertas (Off Grid AI, residencia, adquisición, SmolChat, ejecución vinculada, búsqueda, voz) y el resto en secciones nuevas de autoridades existentes: comparación integral en :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §14; matriz diferencial en :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §19; conceptos y preguntas en :doc:`modelo conceptual </analysis/domain-model>`; candidatos en :doc:`trazabilidad </requirements/traceability>`, §13; decisiones en :doc:`plan de continuidad </project-management/continuity-plan>`, §15.1. Evaluada sobre ``dd03102``; se recomprueba en la configuración publicada (I142-173).
     - —
   * - I142-158
     - 1.4.2, §158
     - Restricción
     - Preservar Sphinx, ``doc/``, RST, PlantUML, referencias cruzadas, índices, identidades y nombres semánticos y permanentes, sin MyST, Mermaid, mecanismos de migración retirados, representaciones accidentales ni nombres con la versión de la instrucción
     - Arquitectura documental
     - ``SATISFIED``
     - Archivos nuevos de ``3a96c90..dd03102`` en RST con nombres semánticos (``off-grid-ai-analysis.rst``, ``model-residency-and-memory-analysis.rst``, ``model-artifact-acquisition-analysis.rst``, ``smolchat-android-analysis.rst``, ``linked-device-execution-analysis.rst``, ``search-and-retrieval-analysis.rst``, ``speech-processing-analysis.rst``), el diagrama en PlantUML con su SVG generado y la evidencia ``asr-cpu-comparison.json``; ninguno contiene ``1-4-2``; ninguna directiva Mermaid ni MyST añadida; ``check_links`` sin enlaces rotos en ``dd03102``. Evaluada sobre ``dd03102``; se recomprueba en la configuración publicada (I142-173).
     - —
   * - I142-160
     - 1.4.2, §160
     - Obligación
     - Integrar los productos de conocimiento esperados donde resulte pertinente, sin un documento independiente por producto
     - Productos de trabajo
     - ``SATISFIED``
     - OGAM en :doc:`Off Grid AI </knowledge-base/research/off-grid-ai-analysis>`; SmolChat en :doc:`SmolChat-Android </knowledge-base/research/smolchat-android-analysis>`; comparación en :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §14; matriz de responsabilidades en :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §19; memoria y residencia en :doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`; JNI en :doc:`SmolChat-Android </knowledge-base/research/smolchat-android-analysis>`, §17 y :doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §10.3; matriz de construcción en :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §16.3; ASR en :doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>`; metodología y corpus en :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §15 a §24; reproducción en :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §14; reconciliación conceptual en :doc:`modelo conceptual </analysis/domain-model>`, §2.11 a §2.15; decisiones y licencias de modelos en :doc:`plan de continuidad </project-management/continuity-plan>`, §15.1. La evidencia de coordinación y la frontera dependen del cierre (I142-151b e I142-187a)
     - —
   * - I142-161
     - 1.4.2, §161
     - Obligación
     - Registrar cada hallazgo significativo con referencia, revisión, ubicación, símbolo, descripción, comportamiento, evidencia, restricción, alternativas, aplicabilidad, necesidad, cobertura, disposición y autoridad, identificando lo no aplicable y sin convertir hallazgos en requisitos
     - Aplicabilidad
     - ``SATISFIED``
     - Secciones de hallazgos y de lo no aplicable de cada investigación nueva (:doc:`Off Grid AI </knowledge-base/research/off-grid-ai-analysis>`, §14 y §15; :doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`, §12 y §13; :doc:`adquisición de artefactos </knowledge-base/research/model-artifact-acquisition-analysis>`, §10 y §11; :doc:`SmolChat-Android </knowledge-base/research/smolchat-android-analysis>`, §22; :doc:`ejecución vinculada </knowledge-base/research/linked-device-execution-analysis>`, §12 y §13; :doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §11; :doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>`, §14 y §15) y de las ampliaciones (:doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §14.10; :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §16.7); ningún FR, UC ni BR nuevo (I142-05)
     - —
   * - I142-162
     - 1.4.2, §162
     - Obligación
     - Clasificar con las disposiciones vigentes y, cuando la evidencia nueva contradiga una disposición anterior, preservar disposición anterior, evidencia, fundamento, impacto y nueva disposición
     - Aplicabilidad
     - ``SATISFIED``
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §19.2 (§12.5 de la 1.4.1); :doc:`ejecución vinculada </knowledge-base/research/linked-device-execution-analysis>`, §12.3; :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §14.4; :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §14.10; :doc:`trazabilidad </requirements/traceability>`, §13.2; cambios de recomendación de D141-01, D141-03, D141-05, D141-06 y D141-08 con su fundamento (:doc:`plan de continuidad </project-management/continuity-plan>`, §15.1)
     - —
   * - I142-163
     - 1.4.2, §163; reiterada con cambio de alcance en §164
     - Actividad
     - Auditoría independiente de la cobertura de OGAM y SmolChat contra el código correspondiente, no contra las declaraciones de los agentes, manteniendo diferenciadas las funcionalidades declaradas y las implementadas
     - Verificación y evidencia
     - ``SATISFIED``
     - Auditoría técnica independiente sobre ``a250e61`` (:doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.2, campo «Auditoría independiente»): unas 110 afirmaciones contrastadas con el código de OGAM, SmolChat, llama.cpp, cpu_features, Moonshine y PocketPal y con los tres JSON de evidencia; 11 hallazgos (QA142-T-01 a T-11, sin severidad alta) corregidos en ``ws/corrections``
     - —
   * - I142-165
     - 1.4.2, §165
     - Actividad
     - Auditoría semántica (capacidades o requisitos no autorizados, conceptos impuestos, interpretaciones incorrectas, cobertura por similitud, arquitectura anticipada, dependencias, cualificación sin evidencia, falsa compatibilidad, licencias generalizadas, atribuciones incorrectas), corrigiendo las divergencias demostradas
     - Verificación y evidencia
     - ``SATISFIED``
     - Auditoría semántica independiente sobre ``a250e61`` (:doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.2, campo «Auditoría independiente»): 15 hallazgos (QA142-S-01 a S-15, sin severidad alta); los de documentos corregidos en ``ws/corrections`` (fuentes solo en ``/tmp``, bases de Q11 y Q13, compatibilidad multiplataforma sin sustento, recuento de licencias, NLLB, evidencia ejecutada sin versionar, enunciados superados); los de coordinación registrados en RUN-1.4.2 sin reescribir historia; ningún requisito, capacidad ni concepto aprobado sin autorización
     - —
   * - I142-166
     - 1.4.2, §166
     - Actividad
     - Auditoría individual de D141-01 a D141-09 y Q9 a Q17 (alternativas, evidencia, recomendaciones, impacto, autoridad, actividades condicionadas), sin declarar resuelta una decisión por existir una recomendación
     - Verificación y evidencia
     - ``SATISFIED``
     - Auditoría de decisiones sobre ``a250e61`` (:doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.2, campo «Auditoría independiente»): D141-01 a D141-09 con los 16 elementos y ninguna como resuelta; Q9 a Q18 abiertas salvo Q11 y Q13 en parte, cuyas bases se precisaron (QA142-S-02)
     - —
   * - I142-167
     - 1.4.2, §167
     - Actividad
     - Auditoría de coordinación (distribución, persistencia, exclusividad sobre autoridades, regeneraciones justificadas y duplicadas, conflictos, integración, eficacia de las medidas preventivas) que determine si la ejecución mejora respecto de I141-124b, con el veredicto histórico y la evidencia actual por separado
     - Agentes
     - ``SATISFIED``
     - Auditoría de coordinación sobre ``a250e61`` (:doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.2, campo «Auditoría independiente»): tres regeneraciones de la vista, todas de la coordinación, ninguna de los frentes, sin conflictos; mejora demostrada frente a I141-124b (25 commits de vista en ``37c76d4..3a96c90``), con el veredicto histórico separado; residuos S-07, S-08, S-09 y S-11 registrados
     - —
   * - I142-169
     - 1.4.2, §169
     - Actividad
     - Verificación técnica con los siete mecanismos vigentes, sin desactivarlos ni modificar pruebas para ocultar errores, corrigiendo las regresiones y distinguiendo errores preexistentes, restricciones externas y errores nuevos
     - Gates
     - ``SATISFIED``
     - Siete verificaciones sobre la candidata ``81ce94b`` con árbol limpio (:download:`closure-1-4-2-checks.json <../quality/experiments/closure-1-4-2-checks.json>`): 1158 recogidas, 1142 satisfactorias, 0 fallidas, 0 errores, 0 omitidas, 16 deseleccionadas; ningún mecanismo desactivado ni prueba modificada (``tests/`` y ``tools/`` sin cambios desde ``3a96c90``)
     - —
   * - I142-170
     - 1.4.2, §170
     - Actividad
     - Verificación documental (Sphinx, advertencias, referencias, índices, identidades, tablas, PlantUML, integridad de autoridades, trazabilidad, inventario, disposición de referencias, sin duplicaciones) sin convertirla en un proyecto de infraestructura
     - Sphinx
     - ``SATISFIED``
     - Gate ``docs`` de la candidata en código 0 en los dos registros (enlaces, disposición con ``--check-output``, identidad de informes, PlantUML y ``sphinx-build -W``); inventario y disposición coherentes (306 filas antes del commit de evidencia)
     - —
   * - I142-171
     - 1.4.2, §171
     - Restricción
     - La configuración resultante no depende de clones de ``/tmp/``, entornos experimentales, componentes privados, modelos descargados, Thyrox, kaupamex-docs ni referencias metodológicas no distribuidas, y la documentación conserva el conocimiento aunque desaparezcan
     - Dependencias externas
     - ``SATISFIED``
     - Clon limpio de la candidata con Thyrox, kaupamex-docs, Sphinx, el predecesor, ``/tmp/ref142`` y ``/tmp/exp142`` ocultos (:download:`closure-1-4-2-clean-clone.json <../quality/experiments/closure-1-4-2-clean-clone.json>`): siete verificaciones con código 0; la documentación conserva commit, árbol, ruta, línea, licencia y SHA-256 de lo citado
     - —
   * - I142-172a
     - 1.4.2, §172
     - Restricción
     - Commits coherentes con las convenciones Git vigentes y responsabilidades preservadas, sin *force push*, operaciones destructivas, alteración injustificada de la autoría ni reescritura del trabajo publicado
     - Gestión de configuración
     - ``SATISFIED``
     - 35 commits en ``3a96c90..dd03102`` (23 y 12 fusiones) con autor Nestor Monroy y *committer* jcg-admin y sin *trailers* (``git log --format``); asuntos de hasta 50 caracteres validados por ``commit-msg``; un frente por rama y las autoridades compartidas en commits de la coordinación; ``3a96c90`` es antecesor. Evaluada sobre ``dd03102``; se recomprueba en la configuración publicada (I142-173).
     - —
   * - I142-172b
     - 1.4.2, §172
     - Restricción
     - Sin ``--no-verify`` en ninguna operación de la ejecución
     - Gestión de configuración
     - ``NOT_VERIFIED``
     - Indicio, no prueba: los 35 commits de ``3a96c90..dd03102`` cumplen las reglas del validador y la prohibición, extendida a clones desechables y simulaciones, figura en el contexto común de cada frente
     - Evidencia insuficiente: omitir los hooks no deja rastro en Git
   * - I142-172c
     - 1.4.2, §172
     - Actividad
     - Integrar los resultados verificados en ``develop``
     - Publicación
     - ``SATISFIED``
     - Avance rápido de ``develop`` de ``3a96c90`` a ``5d15513`` (candidata ``81ce94b`` más el commit de evidencia); ``develop`` = ``origin/develop`` = ``5d155136a326e6920aa25f46049591af0326cd15`` comprobado al reanudar con ``git fetch`` y ``git rev-parse`` (inicio de la 1.4.3); ``3a96c90`` es antecesor; ``main`` = ``origin/main`` = ``2409ffe`` sin cambios; 71 commits (16 fusiones) y 35 archivos en ``3a96c90..5d15513``, ninguno fuera de ``doc/`` ni eliminado
     - —
   * - I142-172d
     - 1.4.2, §172
     - Restricción
     - No hacer merge a ``main`` como consecuencia automática de la instrucción
     - Publicación
     - ``SATISFIED``
     - ``main`` = ``origin/main`` = ``2409ffe`` (:doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.2). Evaluada sobre ``dd03102``; se recomprueba en la configuración publicada (I142-173).
     - —
   * - I142-173
     - 1.4.2, §173
     - Actividad
     - Publicar la configuración integrada comprobando HEAD local y remoto, coincidencia de referencias, verificaciones, árbol, *stash*, *worktrees*, ramas, evidencia y frontera, sin declarar publicada una configuración no comprobada en el remoto y preservando el trabajo ante una restricción real
     - Publicación
     - ``SATISFIED``
     - Envío con el ``pre-push`` (siete verificaciones con código 0; 1158 / 1142 / 0 / 16) y ``develop`` = ``origin/develop`` = ``5d155136a326e6920aa25f46049591af0326cd15`` comprobado al reanudar con ``git fetch`` y ``git rev-parse`` (inicio de la 1.4.3); ``3a96c90`` es antecesor; ``main`` = ``origin/main`` = ``2409ffe`` sin cambios; 71 commits (16 fusiones) y 35 archivos en ``3a96c90..5d15513``, ninguno fuera de ``doc/`` ni eliminado; árbol limpio, sin *stash*, un solo *worktree*; ramas de los frentes y de trabajo cerradas en local (RUN-1.4.2)
     - —
   * - I142-174
     - 1.4.2, §174; reiterada con cambio de alcance en §175 a §178
     - Entregable
     - Métricas iniciales y finales de investigación, cobertura (con las diferencias respecto de la 1.4.1), experimentales, de decisiones y de coordinación, solo con valores obtenidos, sin el crecimiento de archivos como sustituto de calidad ni confundir preparación con aprobación o una instrucción documental con una conducta corregida
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - Métricas entregadas en la respuesta de cierre de la 1.4.2 (declarado); en las autoridades: poblaciones (plan de continuidad, §15.6), cobertura (inferencia en dispositivo, §19.7), experimentales (``asr-cpu-comparison.json``, ``qwen3-asr-cpu-transcription.json``), referencias (inventario) y coordinación (RUN-1.4.2)
     - Evidencia no localizada: no versionada por diseño (la respuesta final no se versiona); los datos son recuperables de las autoridades y registros en ``5d15513`` (``closure-1-4-2-checks.json``, ``closure-1-4-2-clean-clone.json``, RUN-1.4.2 y plan de continuidad, §15)
   * - I142-187a
     - 1.4.2, §187; reiterada con cambio de alcance en §189
     - Actividad
     - Identificar la frontera concreta para la reconciliación semántica de requisitos (necesidades, capacidades, UC, requisitos, reglas, SUP, conceptos, relaciones, cardinalidades, invariantes, preguntas, decisiones, criterios, restricciones, evidencia, alternativas y actividades independientes) con conocimiento suficiente para que otro responsable continúe sin el contexto de un agente
     - Planificación
     - ``SATISFIED``
     - :doc:`plan de continuidad </project-management/continuity-plan>`, §15.2 (frontera) y §15.4 (preparación para la 1.5.0: necesidades, capacidades, casos de uso, requisitos y reglas, conceptos, relaciones, cardinalidades, invariantes, preguntas, decisiones, criterios, restricciones, evidencia, alternativas y actividades independientes) con su determinación; la 1.5.0 no se inicia
     - —
   * - I142-187b
     - 1.4.2, §187
     - Restricción
     - No iniciar anticipadamente la reconciliación integral de la 1.5.0
     - Planificación
     - ``SATISFIED``
     - Sin ramas, commits ni autoridades de la 1.5.0 en ``3a96c90..dd03102``; ningún FR, UC ni BR cambia (I142-05). Evaluada sobre ``dd03102``; se recomprueba en la configuración publicada (I142-173).
     - —
   * - I142-188
     - 1.4.2, §188
     - Actividad
     - Clasificar los pendientes (decisión, hardware, acceso externo, cualificación, reconciliación semántica, arquitectura posterior, no aplicable, resoluble ahora) y ejecutar lo resoluble antes de finalizar, sin transferir actividades ejecutables
     - Planificación
     - ``SATISFIED``
     - :doc:`plan de continuidad </project-management/continuity-plan>`, §15.3: pendientes clasificados en las ocho clases del §188; lo que podía resolverse se ejecutó en la instrucción (Qwen3-ASR en CPU y orden de Model2Vec, ``ws/experiments``)
     - —
   * - I142-190
     - 1.4.2, §190
     - Entregable
     - Respuesta final con las secciones A a M (identidad, recuperación, OGAM, SmolChat, cobertura, cualificación, producto, dominio, decisiones, coordinación, auditoría, verificación y continuidad), comprobable en las autoridades persistentes
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - Respuesta de cierre con las secciones A a M entregada en la conversación del Responsable (declarado)
     - Evidencia no localizada: no versionada por diseño (la respuesta final no se versiona); los datos son recuperables de las autoridades y registros en ``5d15513`` (``closure-1-4-2-checks.json``, ``closure-1-4-2-clean-clone.json``, RUN-1.4.2 y plan de continuidad, §15)
   * - I142-191
     - 1.4.2, §191
     - Criterio
     - Veredicto integral con las categorías vigentes, distinguiendo completado, completado con restricciones, parcial, incumplimientos, diferido y no verificado, sin declarar cumplimiento integral con obligaciones sin evidencia ni bloqueo general por actividades individuales
     - Condiciones de cierre
     - ``NOT_VERIFIED``
     - Veredicto entregado en la respuesta de cierre (declarado): investigación completada con restricciones, un incumplimiento histórico abierto (I141-124b) y ningún modelo cualificado
     - Evidencia no localizada: no versionada por diseño (la respuesta final no se versiona); los datos son recuperables de las autoridades y registros en ``5d15513`` (``closure-1-4-2-checks.json``, ``closure-1-4-2-clean-clone.json``, RUN-1.4.2 y plan de continuidad, §15)

   * - I143-04
     - 1.4.3, §4
     - Restricción
     - Distinguir el desarrollo de ehangor (organización del trabajo, agentes, *Context Engineering*, Skills, investigación, análisis, planificación, verificación, integración, preservación y continuidad), que puede mejorarse en la instrucción, del producto (capacidades, experiencia del usuario, multimedia, persistencia, clientes, runtimes, modelos, bibliotecas, arquitectura y distribución), que sigue bajo análisis según su madurez; mejorar la infraestructura de desarrollo no autoriza funcionalidad nueva del producto
     - Propósito y restricciones
     - ``SATISFIED``
     - :doc:`gobierno </project-management/governance>`, §10 («Dos responsabilidades separadas (1.4.3, §4)»); ``git diff --name-status 5d15513 37adc62 -- ehangor scripts uv.lock .gitmodules``: vacío; fuera de ``doc/`` solo se añade ``.agents/`` y la exclusión de ``.agents/workspace`` en ``ruff`` (``pyproject.toml``). Evaluada sobre ``37adc62``; se recomprueba en la configuración publicada (I143-214).
     - —
   * - I143-05
     - 1.4.3, §5
     - Obligación
     - Establecer como descripción del enfoque *Human-directed, agent-executed software development*: el Responsable conserva la dirección estratégica, las decisiones reservadas y la autoridad sobre el producto y los agentes ejecutan actividades autorizadas; es una adaptación operativa, no una metodología internacional estandarizada
     - Gobernanza
     - ``SATISFIED``
     - :doc:`gobierno </project-management/governance>`, §10 (definición); :doc:`coordinación de agentes </project-management/agent-coordination>`, §10 («no una metodología internacional estandarizada»); ``.agents/README.md``, primer párrafo
     - —
   * - I143-06a
     - 1.4.3, §6; reiterada con cambio de alcance en §232
     - Restricción
     - Ejecutar la instrucción de forma continua y no finalizar por hitos parciales (primera investigación, diagnóstico, plan, ola de agentes, matriz, resumen, restricción que afecta solo una parte, cantidad de documentos o commits); ante una actividad que no puede continuar, identificar su causa, preservar el estado y seleccionar otra elegible
     - Condiciones de cierre
     - ``SATISFIED``
     - La ejecución continuó tras cada hito parcial hasta la candidata de cierre ``6e052e0``: 30 integraciones *first-parent* en ``5d15513..ff35a4a`` (``.agents/workspace/integration-consistency/results/integration-line-5d15513-ff35a4a.tsv``) que incluyen la segunda pasada de preservación, las obligaciones, la continuidad y las métricas, la configuración limpia, cuatro auditorías independientes y sus correcciones; las restricciones parciales (decisiones reservadas R-A1 a R-A5 y D141, enmiendas, incidencias INC1 a INC6) se registraron sin detener las demás actividades (:doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.3; :doc:`plan de continuidad </project-management/continuity-plan>`, §16.4); ``doc/quality/experiments/closure-1-4-3-checks.json`` (en el commit de evidencia de cierre): ``run_checks --record`` sobre ``6e052e0`` (``process/agent-development-reconciliation``), árbol limpio, siete gates con código 0, 1196 recogidas, 1180 satisfactorias, 0 fallidas, 16 deseleccionadas
     - —
   * - I143-06b
     - 1.4.3, §6
     - Restricción
     - No convertir decisiones reservadas al Responsable en bloqueos globales ni solicitar autorizaciones reiteradas para actividades comprendidas en la instrucción
     - Propósito y restricciones
     - ``NOT_VERIFIED``
     - Indicio, no prueba: las decisiones reservadas se preparan con su identidad, alternativas y consecuencias y las actividades continúan (R-A1 a R-A4 en ``.agents/workspace/architecture-revalidation/findings/adr-audit.md``; D141-01 a D141-09 reconciliadas sin aprobar en el :doc:`plan de continuidad </project-management/continuity-plan>`, §16.1); ninguna autoridad de ``37adc62`` registra una solicitud de autorización de la 1.4.3
     - Evidencia insuficiente: la conducta no deja rastro completo en el repositorio ni en Git
   * - I143-08
     - 1.4.3, §8
     - Restricción
     - Durante la 1.4.3, no seleccionar lenguaje, sustituir Python, eliminar yt-dlp, sustituir SQLite, elegir *framework* gráfico ni runtime universal de inferencia, construir aplicaciones Android o iOS, motor multimedia, administración de modelos, sistema de trabajos, Model Residency, Native Lane ni Model Routing, establecer microservicios o APIs definitivas, crear repositorios del producto, reescribir la implementación, fijar una arquitectura objetivo definitiva, imponer paridad funcional, construir un Agent Runtime o un sistema distribuido de agentes ni reproducir Thyrox; la modificación de una herramienta de desarrollo se evalúa con independencia de la arquitectura del producto
     - Propósito y restricciones
     - ``SATISFIED``
     - ``git diff --name-status 5d15513 37adc62 -- ehangor scripts uv.lock .gitmodules .githooks doc/conf.py``: vacío; ``tools/`` y ``tests/``: cinco archivos con rutas renombradas (``d3ba212``); un único repositorio. Las disposiciones de ADR y de mecanismos son conclusiones de evaluación que no autorizan modificaciones (:doc:`índice de decisiones </architecture/decisions/index>`, «Auditoría de revalidación»; :doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §16). Evaluada sobre ``37adc62``; se recomprueba en la configuración publicada (I143-214).
     - —
   * - I143-09
     - 1.4.3, §9
     - Restricción
     - Mantener operativas las capacidades actuales, sin regresiones por la reconciliación metodológica y sin eliminar código ni pruebas porque su arquitectura esté bajo revalidación; la disposición futura queda fundamentada y diferenciada del estado actual
     - Preservación funcional
     - ``SATISFIED``
     - ``git diff --diff-filter=D --name-only 5d15513 37adc62``: vacío; ``ehangor/`` sin cambios; siete gates de ``tools.verification.run_checks`` sobre ``b5bf6d3`` de la rama de esta actividad (``37adc62`` más su carpeta de ``.agents/workspace/``), con la vista de disposición regenerada solo en el árbol de trabajo: código 0, 1142 pruebas satisfactorias y 16 deseleccionadas (Ejecutado, 2026-11-30); disposiciones futuras separadas del estado actual en el :doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §16 («conclusiones de evaluación: no autorizan ninguna modificación»). Evaluada sobre ``37adc62``; se recomprueba en la configuración publicada (I143-214).
     - —
   * - I143-10
     - 1.4.3, §10
     - Actividad
     - Recuperar y comprobar ``develop``, ``origin/develop``, ``main`` y ``origin/main`` sin presuponer que ``5d15513`` sigue siendo la más reciente, y verificar HEAD, árbol de trabajo, ramas, *worktrees*, *stashes*, cambios pendientes, hooks, dependencias, autoridades, artefactos anteriores y directorios temporales disponibles, preservando el trabajo legítimo no integrado
     - Gestión de configuración
     - ``SATISFIED``
     - :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.3, «Configuración inicial» (``c882fdf``): ``develop`` = ``origin/develop`` = ``5d155136a326e6920aa25f46049591af0326cd15``; ``main`` = ``origin/main`` = ``2409ffe``; árbol limpio, *stash* vacío, un *worktree*; ramas locales y remotas; ``core.hooksPath`` = ``.githooks``; ``uv.lock`` sin cambios; directorios temporales de ejecuciones anteriores disponibles. ``git rev-parse develop origin/develop main origin/main`` da esos valores (Ejecutado, 2026-11-30). El trabajo de ``/tmp`` no integrado se inventaría y conserva en I143-14a
     - —
   * - I143-11
     - 1.4.3, §11
     - Actividad
     - Reconciliar y verificar antes de usarlas como línea base las métricas entre las configuraciones publicadas de la 1.4.1 y la 1.4.2 (71 commits, 35 archivos, 0 eliminados, 0 fuera de ``doc/``, 1142 pruebas satisfactorias, 7 de 7 gates, 0 modelos cualificados), sin confundirlas con las de la candidata (70 commits, 33 archivos)
     - Gestión de configuración
     - ``SATISFIED``
     - Ejecutado sobre ``37adc62``: ``git rev-list --count 3a96c90..5d15513`` = 71 (16 fusiones); ``git diff --name-only 3a96c90 5d15513``: 35 archivos, 0 eliminados, 0 fuera de ``doc/``; candidata ``81ce94b``: 70 commits y 33 archivos. Pruebas y gates: :download:`closure-1-4-2-checks.json <../quality/experiments/closure-1-4-2-checks.json>` (``81ce94b``, árbol limpio; 1158 recogidas, 1142 satisfactorias, 16 deseleccionadas). RUN-1.4.2 del :doc:`registro de ejecuciones </project-management/execution-register>` distingue ambas configuraciones con esas cifras. Modelos cualificados: 0 según la respuesta de cierre de la 1.4.2 (declarado; I142-191)
     - —
   * - I143-12
     - 1.4.3, §12
     - Actividad
     - Identificar las autoridades efectivas de visión, estrategia, interesados, necesidades, objetivos, dominio, capacidades, procesos, contexto, casos de uso, requisitos, reglas, restricciones, arquitectura, decisiones, investigación, calidad, experimentos, metodología, gobierno, coordinación de agentes, cumplimiento y continuidad, comprobando ubicación, responsabilidad, relaciones y vigencia, sin crear autoridades nuevas cuando una existente satisface la responsabilidad
     - Gobernanza
     - ``PARTIAL``
     - Las doce rutas que cita el apartado existen en ``37adc62`` (Ejecutado); las actividades integradas actualizan autoridades existentes y solo se añade un documento a ``doc/`` (``git diff --diff-filter=A --name-only 5d15513 37adc62 -- doc``: ADR-0041, mecanismo de revisión de ADR-0022, I143-93); el inventario de referencias y el análisis de Thyrox se corrigen en su lugar (``.agents/workspace/cross-authority-reconciliation/findings/reconciliation.md``, TX-P5 y TX-P6)
     - Diferida deliberadamente: no se crea en la 1.4.3 un registro que reúna las 23 autoridades efectivas; la prueba desde configuración limpia localiza once responsabilidades por navegación y el resto queda para la reconciliación de la 1.5.0. Clase decidida por la coordinación al integrar la fase final de ``obligations-reconciliation`` (propuesta de esa actividad), con la frontera en el :ref:`plan de continuidad, §16.4 <project-management-continuity-plan-16-4-frontera>`.
   * - I143-13a
     - 1.4.3, §13
     - Actividad
     - Recuperar y contrastar individualmente con la evidencia disponible las obligaciones pendientes que afectan la continuidad (I141-07, I141-46, I141-124b, I142-06a, I142-172c, I142-173, I142-174, I142-190 e I142-191) y la población declarada de la 1.4.2 (91 ``SATISFIED``, 7 ``NOT_VERIFIED`` y 6 ``PENDING``)
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - ``c882fdf``: publicación de ``5d15513`` comprobada; I142-172c e I142-173 pasan a ``SATISFIED`` con su evidencia, e I142-06a, I142-174, I142-190 e I142-191, que dependen de la respuesta de cierre, a ``NOT_VERIFIED`` con «Evidencia no localizada»; I141-07 se reclasifica como «Pendiente de instrucciones anteriores». En ``37adc62`` la 1.4.2 tiene 93 ``SATISFIED`` y 11 ``NOT_VERIFIED`` (la diferencia con 91 / 7 / 6 es ese asentamiento; §5.1); I141-46 sigue ``PARTIAL`` por decisión del Responsable; la eficacia de I141-124b se evalúa en I143-91
     - —
   * - I143-13b
     - 1.4.3, §13
     - Restricción
     - No reclasificar automáticamente una obligación por haber publicado una configuración, no fabricar evidencia de actividades conversacionales que no puedan comprobarse y no iniciar otra campaña indiscriminada de revisión de las obligaciones históricas
     - Reconciliación de instrucciones
     - ``SATISFIED``
     - ``git diff 5d15513 37adc62 -- doc/project-management/compliance-matrix.rst``: 36 líneas cambiadas, las de ``c882fdf`` (seis obligaciones de la 1.4.2, I141-07 y métricas generadas) y las de las rutas renombradas (``d3ba212``); las obligaciones que dependen de la respuesta final quedan ``NOT_VERIFIED`` y no ``SATISFIED``, porque la respuesta no se versiona. La reconciliación de la 1.4.3 añade sus filas sin cambiar estados históricos (§6)
     - —
   * - I143-14a
     - 1.4.3, §14
     - Actividad
     - Recuperar, antes de nuevas investigaciones extensas, los artefactos propios que siguen fuera del control de configuración, de modo que la desaparición de una sesión, un agente, un directorio temporal o la VM no obligue a repetir una investigación cuyo conocimiento ya se obtuvo
     - Inventario y disposición
     - ``SATISFIED``
     - Primera pasada (``351a05d``) y segunda pasada por contenido, archivo por archivo, de los 77 directorios diferidos y ``ev130`` (``4c7d65c``: 445 artefactos propios más con su SHA-256); ``.agents/workspace/recovery-inventory/inventory.tsv`` en ``3ccdddd``: 1230 filas, 0 ``DEFERRED`` (620 ``PRESERVED_AS_EVIDENCE``, 429 ``DISCARDED``, 89 ``INTEGRATED``, 88 ``SUPERSEDED``, 4 ``NOT_RECOVERED``; Ejecutado). Correcciones de la auditoría de preservación AP-01, AP-02, AP-05 y AP-09 (``.agents/workspace/preservation-corrections/findings/dispositions.md``)
     - —
   * - I143-14b
     - 1.4.3, §14
     - Restricción
     - No realizar operaciones de limpieza antes de identificar qué información necesita preservarse
     - Inventario y disposición
     - ``NOT_VERIFIED``
     - Indicio, no prueba: RUN-1.4.3 registra al empezar los directorios temporales de las ejecuciones anteriores todavía disponibles y ``.agents/workspace/recovery-inventory/inventory.tsv`` (594 filas) los examina y dispone
     - Evidencia insuficiente: una limpieza local no deja rastro en Git; la segunda pasada clasificó por contenido los directorios de ``/tmp`` todavía presentes (``4c7d65c``)
   * - I143-15
     - 1.4.3, §15
     - Actividad
     - Inventariar la población de recuperación (hallazgos, contextos, planes, asignaciones, *checkpoints*, guiones y configuraciones experimentales, manifiestos, procedimientos, resultados, evidencia negativa, salidas discriminantes, corpus propios y referencias de corpus externos, auditorías, investigaciones interrumpidas, resultados pendientes e información de decisiones anteriores), extendida a instrucciones anteriores cuando haya riesgo real de pérdida
     - Inventario y disposición
     - ``SATISFIED``
     - ``.agents/workspace/recovery-inventory/README.md`` («Segunda pasada», «Filas de grupo») e ``inventory.tsv`` (1230 filas, 0 ``DEFERRED``); miembros por archivo de las 205 filas de grupo en ``group-members.tsv.gz`` (AP-05, ``2beb7b1``) y 34 elementos sueltos de ``/tmp`` inventariados (AP-09); descarte por nombre de la primera pasada revisado por contenido (AP-02, ``4316068``, ``2beb7b1``) (``.agents/workspace/preservation-corrections/findings/dispositions.md``)
     - —
   * - I143-16
     - 1.4.3, §16
     - Actividad
     - Localizar los medios que produjeron ``asr-cpu-comparison.json``, ``qwen3-asr-cpu-transcription.json``, ``model2vec-batch-order.json``, ``multilingual-muxing-experiment.json`` y ``transcript-full-text-search.json`` (entre otros, los doce nombres del apartado), sin presuponer su disponibilidad ni que pertenezcan a un mismo experimento, y contrastar su identidad por hash cuando haya referencias registradas
     - Inventario y disposición
     - ``SATISFIED``
     - Los doce nombres están versionados en ``37adc62`` en cuatro actividades distintas: ``.agents/workspace/asr-cpu-comparison/`` (``prepare_spanish_audio.py``, ``prepare_long_spanish.py``, ``asr_worker.py``, ``run_asr_campaign.py``, ``finalize_campaign.py`` y ``configuration/campaign.json``), ``model2vec-batch-order/scripts/harness/`` (``main.rs``, ``Cargo.toml``, ``Cargo.lock``), ``multilingual-muxing/scripts/`` (``run.sh``, ``embed_subs_pp.py``) y ``transcript-full-text-search/scripts/`` (``fts_segments.py``). Los 23 medios con SHA-256 registrado antes coinciden (``recovery-inventory/README.md``); recomprobado el 2026-11-30 con ``check_artifact`` de ``verify_preserved.py`` sobre los 142 artefactos de las actividades recuperadas: 0 discrepancias (el guion completo termina con error en ``37adc62`` por manifiestos posteriores, I143-29) En ``3ccdddd``, ``verify_preserved.py`` completo: 45 manifiestos, 730 artefactos, 0 problemas (Ejecutado).
     - —
   * - I143-17
     - 1.4.3, §17
     - Obligación
     - No considerar suficiente una ruta temporal, un SHA-256, el nombre de un guion, una afirmación de ejecución o una captura sin procedimiento: preservar el contenido efectivo, o una representación de equivalencia demostrada, de los artefactos propios, significativos y necesarios para reproducir una investigación
     - Inventario y disposición
     - ``SATISFIED``
     - 142 artefactos conservados por contenido con su SHA-256 en los manifiestos de ``.agents/workspace/`` (``351a05d``); ``asr-cpu-comparison.json``, ``qwen3-asr-cpu-transcription.json``, ``model2vec-batch-order.json`` y ``whisper-cpp-cpu-transcription.json`` se regeneran byte a byte desde lo conservado y ``fts_segments.py`` reproduce el resultado bruto de ``transcript-full-text-search.json`` (``.agents/workspace/recovery-inventory/README.md``, «Reproducción»; ``verification.json``); las autoridades de investigación añaden la ubicación conservada junto a la ruta de ``/tmp`` (``.agents/workspace/cross-authority-reconciliation/findings/reconciliation.md``, KR-4: 142 de 142 coinciden, con control negativo)
     - —
   * - I143-18
     - 1.4.3, §18
     - Obligación
     - Para un artefacto no localizable, registrar su identidad, investigación, evidencia disponible, conocimiento preservado, capacidad de reproducción perdida y posibilidad de reconstrucción, diferenciando reconstrucción de recuperación exacta, sin presentar un guion aproximado como original ni repetir automáticamente la campaña
     - Inventario y disposición
     - ``SATISFIED``
     - ``.agents/workspace/recovery-inventory/README.md``, «Artefactos no recuperados (§18)»: cinco ``NOT_RECOVERED`` con identidad, investigación, evidencia, conocimiento preservado, reproducción perdida y reconstrucción; «No se ha generado ningún guion aproximado ni se presenta una reconstrucción como recuperación exacta»; ninguna reproducción repite la inferencia de modelos
     - —
   * - I143-19
     - 1.4.3, §19
     - Obligación
     - Dar a todo hallazgo significativo una disposición verificable que distinga integrado, conservado como evidencia, pendiente de integración, diferido, sustituido, descartado, no verificable y no recuperado, usando la clasificación existente si satisface estas responsabilidades
     - Inventario y disposición
     - ``PARTIAL``
     - :doc:`coordinación de agentes </project-management/agent-coordination>`, §19.8: ocho disposiciones con lo que exige cada una, tras comprobar que la disposición documental, la cobertura y la aplicabilidad son ejes distintos; aplicadas a cada artefacto del inventario y de los manifiestos (``.agents/workspace/recovery-inventory/README.md``)
     - Diferida deliberadamente: los hallazgos dentro de cada informe conservado no reciben disposición individual en la 1.4.3: todos los archivos la tienen y la de cada hallazgo interno se hará cuando su autoridad de destino lo integre. Clase decidida por la coordinación al integrar la fase final de ``obligations-reconciliation`` (propuesta de esa actividad), con la frontera en el :ref:`plan de continuidad, §16.4 <project-management-continuity-plan-16-4-frontera>`.
   * - I143-20
     - 1.4.3, §20
     - Obligación
     - No declarar ausencia de pérdida de información porque Git esté limpio, todo esté publicado, existan JSON, no se eliminaran archivos o los gates pasen; evaluar persistencia, integridad, procedencia, localización, vigencia, reproducibilidad, trazabilidad, continuidad, completitud semántica e independencia, sin veredicto absoluto con evidencia parcial
     - Inventario y disposición
     - ``SATISFIED``
     - ``.agents/workspace/recovery-inventory/README.md``, «Evaluación de ausencia de pérdida (§20)»: las diez dimensiones con evaluación, fundamento y límite; «Sin veredicto absoluto: la evidencia es parcial»
     - —
   * - I143-21
     - 1.4.3, §21
     - Restricción
     - Conservar selectivamente: no copiar directorios completos ni versionar por omisión entornos virtuales, pesos, cachés, repositorios de terceros, compilaciones reconstruibles, credenciales, tokens, información sensible, conversaciones, razonamientos internos ni redundancias; conservar artefactos propios, procedimientos, configuraciones, evidencia, resultados y referencias cuando su valor lo justifique
     - Inventario y disposición
     - ``SATISFIED``
     - ``.agents/workspace/recovery-inventory/inventory.tsv``: 321 ``DISCARDED`` (terceros, construcciones, entornos, temporales); copias de fichas, páginas y README de terceros no conservadas (``.agents/workspace/recovery-inventory/README.md``, «Limitaciones»); política en la :doc:`coordinación de agentes </project-management/agent-coordination>`, §19.6. ``.agents/workspace/`` ocupa 3,2 MB en ``37adc62``; su mayor archivo versionado es ``asr-cpu-comparison/results/raw-merged.json`` (296 KB, entrada bruta que regenera la evidencia publicada). Evaluada sobre ``37adc62``; se recomprueba en la configuración publicada (I143-214).
     - —
   * - I143-22
     - 1.4.3, §22
     - Obligación
     - Establecer ``.agents/`` como raíz de los recursos propios de desarrollo mediante agentes, sin usar ``.claude/`` ni ``workbench/``, sin dependencias nominales u operativas de un proveedor de IA y sin implicar conformidad con un estándar externo
     - Agentes
     - ``SATISFIED``
     - ``.agents/`` (``b76c634`` y ``387782a``); :doc:`coordinación de agentes </project-management/agent-coordination>`, §10; ``git ls-files``: ninguna ruta ``.claude/`` ni ``workbench/``; ``git grep -i -E "claude|codex|gemini|openai|anthropic"`` sobre ``.agents/README.md``, ``.agents/context``, ``.agents/roles`` y ``.agents/skills``: sin coincidencias (Ejecutado)
     - —
   * - I143-23
     - 1.4.3, §23
     - Obligación
     - Establecer ``.agents/workspace/`` como *Persistent Agent Workspace* para conservar actividades, hallazgos y artefactos que deban sobrevivir a las sesiones, con fines de continuidad y recuperación y sin convertirlo en una segunda base de conocimiento del producto
     - Agentes
     - ``SATISFIED``
     - :doc:`coordinación de agentes </project-management/agent-coordination>`, §19 y §19.3; ``.agents/workspace/README.md`` (índice de actividades)
     - —
   * - I143-24
     - 1.4.3, §24; reiterada con cambio de alcance en §28
     - Obligación
     - Evaluar y establecer la estructura mínima de ``.agents/`` (``roles/``, ``skills/``, ``workspace/``) adaptada al repositorio, con responsabilidad y justificación por directorio, sin directorios vacíos ni estructuras ceremoniales, y la organización interna de cada carpeta de actividad como referencia adaptable
     - Agentes
     - ``SATISFIED``
     - :doc:`coordinación de agentes </project-management/agent-coordination>`, §19.1 (``README.md``, ``context/``, ``roles/``, ``skills/<skill>/SKILL.md`` y ``workspace/<task_id>/`` con su responsabilidad; dentro de una carpeta, solo lo que la actividad usa y sin ``agents/``); ``.agents/README.md``, tabla de rutas
     - —
   * - I143-25
     - 1.4.3, §25
     - Actividad
     - Evaluar ``context/``, ``handoffs/``, ``execution-records/``, ``checkpoints/`` y ``templates/`` con los siete pasos del apartado, sin duplicar el registro de ejecuciones, el plan de continuidad ni las autoridades documentales
     - Agentes
     - ``SATISFIED``
     - :doc:`coordinación de agentes </project-management/agent-coordination>`, §19.2: ``context/`` incorporada con su autoridad, ciclo de vida y persistencia; las otras cuatro no incorporadas, con su mecanismo equivalente (frontera de los hallazgos, registro de ejecuciones, commits por hito, plantilla en ``.agents/context/``)
     - —
   * - I143-26
     - 1.4.3, §26
     - Obligación
     - Establecer la diferencia entre ``.agents/workspace/`` y ``doc/knowledge-base/``, ``doc/quality/``, ``doc/analysis/``, ``doc/requirements/``, ``doc/architecture/`` y ``doc/project-management/``, sin copiar al espacio de trabajo investigaciones cuyo contenido canónico está en ``doc/`` y con referencia a su autoridad
     - Agentes
     - ``SATISFIED``
     - :doc:`coordinación de agentes </project-management/agent-coordination>`, §19.3; ``.agents/workspace/asr-cpu-comparison/`` no contiene copia de ``doc/quality/experiments/asr-cpu-comparison.json`` (ningún archivo del espacio de trabajo tiene su SHA-256, Ejecutado)
     - —
   * - I143-27
     - 1.4.3, §27
     - Obligación
     - Identificar cada espacio de trabajo por la actividad o investigación que representa, sin la versión de una instrucción como identidad principal, conservando varias ejecuciones sin duplicar la estructura
     - Agentes
     - ``SATISFIED``
     - :doc:`coordinación de agentes </project-management/agent-coordination>`, §19.4 (versión como procedencia; campo ``executions``); las 34 carpetas de ``.agents/workspace/`` en ``37adc62`` llevan nombre de actividad sin versión, fecha ni ordinal (Ejecutado)
     - —
   * - I143-29
     - 1.4.3, §29
     - Obligación
     - Evaluar los manifiestos de Thyrox y los formatos existentes y establecer un manifiesto que permita recuperar identidad, objetivo, configuración Git, alcance, responsabilidades, referencias, artefactos, procedencia, hashes, dependencias, condiciones experimentales, evidencia, autoridades de destino, integración, recuperación y disposición, sin un formato complejo innecesario
     - Agentes
     - ``SATISFIED``
     - Contrato en la :doc:`coordinación de agentes </project-management/agent-coordination>`, §19.5, con verificador desde ``00f213b``: ``uv run python -m tools.governance.check_agent_workspace --git`` (en el gate ``requirements`` desde ``356cb9b``): 45 carpetas, 757 artefactos, 0 problemas, 0 archivos no declarados (Ejecutado sobre ``3ccdddd``); ``verify_preserved.py``: 45 manifiestos, 730 artefactos, 0 problemas, 27 sin SHA-256 declarados no verificables. Correcciones de AT-01 a AT-04 y hallazgo de coordinación n.º 7 (``.agents/workspace/workspace-integrity/findings/workspace-integrity.md``; manifiestos que faltaban, ``adff5b0``). La evaluación sobre ``37adc62`` registró cuatro carpetas sin manifiesto, dos manifiestos incompletos y la traza de ``verify_preserved.py``
     - —
   * - I143-30
     - 1.4.3, §30
     - Obligación
     - Organizar la recuperación de la comparación ASR en ``.agents/workspace/asr-cpu-comparison/`` (guiones y ``configuration/campaign.json``), relacionada con ``doc/quality/experiments/asr-cpu-comparison.json``, que conserva su autoridad y no se copia
     - Inventario y disposición
     - ``SATISFIED``
     - ``.agents/workspace/asr-cpu-comparison/``: ``scripts/`` con los cinco guiones del apartado, ``configuration/campaign.json`` y las entradas brutas en ``results/``; ``finalize_campaign.py`` regenera byte a byte el JSON publicado (``.agents/workspace/recovery-inventory/README.md``, «Reproducción»); ningún archivo del espacio de trabajo tiene el SHA-256 de ``asr-cpu-comparison.json`` (Ejecutado)
     - —
   * - I143-31
     - 1.4.3, §31
     - Obligación
     - Establecer una política de versionado que distinga artefactos propios versionables, información persistente, recuperable por referencias, temporal, sensible y que requiere almacenamiento independiente, sin dejar hallazgos significativos en directorios ignorados ni versionar todos los temporales
     - Agentes
     - ``SATISFIED``
     - :doc:`coordinación de agentes </project-management/agent-coordination>`, §19.6 (seis clases con tratamiento y clase de evidencia); Skill ``.agents/skills/findings-preservation/SKILL.md`` (``git check-ignore``)
     - —
   * - I143-32
     - 1.4.3, §32
     - Obligación
     - Definir un ciclo de vida proporcionado del espacio de trabajo (identificar, asignar, registrar condiciones, ejecutar, persistir, verificar, integrar, disponer y recuperar), sin acumular espacios sin valor operativo ni eliminar información significativa para reducir el tamaño
     - Agentes
     - ``SATISFIED``
     - :doc:`coordinación de agentes </project-management/agent-coordination>`, §19.7 (nueve pasos con responsable y lugar; «Retirada» con sus condiciones y lectura por ``git show``)
     - —
   * - I143-33
     - 1.4.3, §33
     - Restricción
     - Mantener RST y Sphinx como autoridades de la documentación formal; Markdown, JSON, TSV y código solo en ``.agents/`` para contenido operativo, sin regresar ``doc/`` a Markdown
     - Sphinx
     - ``SATISFIED``
     - ``git ls-files doc``: ningún ``.md`` (Ejecutado); :doc:`coordinación de agentes </project-management/agent-coordination>`, §10; ``.agents/context/common.md``, §3. Evaluada sobre ``37adc62``; se recomprueba en la configuración publicada (I143-214).
     - —
   * - I143-34
     - 1.4.3, §34
     - Obligación
     - No suponer que los entornos descubren ``.agents/roles/`` o ``.agents/skills/``; evaluar cómo recibe cada agente sus contratos, usar los mecanismos de carga existentes y no construir integraciones de un proveedor sin necesidad demostrada
     - Agentes
     - ``SATISFIED``
     - :doc:`coordinación de agentes </project-management/agent-coordination>`, §17, «Consulta (§34, §75)»; ``.agents/README.md``, «Cómo se carga (carga progresiva)» («Ningún entorno descubre estos archivos automáticamente; la coordinación los indica en cada asignación»)
     - —
   * - I143-35
     - 1.4.3, §35; reiterada con cambio de alcance en §36
     - Obligación
     - Distinguir Agent Runtime, Agent Loop, Workspace, Memory System, Context, Tools, Skills y Harness sin construir un Agent Runtime propio, y aplicar Working, Episodic, Semantic y Procedural Memory sobre Git, documentos y registros, sin bases de datos dedicadas ni base vectorial
     - Agentes
     - ``SATISFIED``
     - :doc:`coordinación de agentes </project-management/agent-coordination>`, §11 (realización de cada concepto en ehangor y lugar de cada memoria); ``ehangor/`` sin cambios y ``tools/`` solo con rutas renombradas en ``5d15513..37adc62``
     - —
   * - I143-37
     - 1.4.3, §37; reiterada con cambio de alcance en §38 y §39
     - Obligación
     - Construir el contexto de los agentes por capas (común, rol, iteración, asignación, retroalimentación) sin copiar instrucciones históricas, con carga progresiva que no omita restricciones obligatorias y sin tratar la ventana de contexto, la compactación ni un resumen conversacional como almacenamiento durable
     - Agentes
     - ``SATISFIED``
     - :doc:`coordinación de agentes </project-management/agent-coordination>`, §12; ``.agents/context/common.md``; ``.agents/README.md``, «Cómo se carga (carga progresiva)»
     - —
   * - I143-40
     - 1.4.3, §40; reiterada con cambio de alcance en §41
     - Obligación
     - Distinguir Compact, Checkpoint, Handoff, Work Product y Git, con traspasos que identifican lo realizado, la evidencia, su ubicación, lo que falta y las restricciones sin sustituir los productos, y distinguir plan de preparación, progreso de la sesión, plan de continuidad y planificación del proyecto sin mantener solo en el contexto de un modelo lo necesario para recuperar
     - Agentes
     - ``SATISFIED``
     - :doc:`coordinación de agentes </project-management/agent-coordination>`, §13; Skill ``.agents/skills/handoff/SKILL.md``
     - —
   * - I143-42
     - 1.4.3, §42; reiterada con cambio de alcance en §43
     - Obligación
     - Aplicar controles proporcionados (restricciones de escritura, verificadores, aislamiento, revisión independiente, evidencia de ejecución, depuración, prevención de duplicación, integración controlada, recuperación y comprobación de resultados), sin verificadores que solo comprueben la existencia de archivos y sin medir el éxito solo por cantidades
     - Agentes
     - ``SATISFIED``
     - :doc:`coordinación de agentes </project-management/agent-coordination>`, §14 (mecanismo y límite conocido de cada control; evaluación de agentes con el criterio del §8)
     - —
   * - I143-44
     - 1.4.3, §44
     - Restricción
     - Mantener Thyrox como proyecto independiente: no usarlo como *provider* obligatorio ni establecer dependencias operativas entre los repositorios; se autoriza investigar sus mecanismos de desarrollo y gestión
     - Thyrox
     - ``SATISFIED``
     - ``git grep -i thyrox -- pyproject.toml ehangor tools scripts .githooks``: una mención de procedencia en un comentario de ``tools/documentation/check_toctree.py``, sin importación ni ruta (Ejecutado); :doc:`análisis de Thyrox </knowledge-base/research/thyrox-analysis>`, §17.1. Evaluada sobre ``37adc62``; se recomprueba en la configuración publicada (I143-214).
     - —
   * - I143-45
     - 1.4.3, §45
     - Actividad
     - Localizar las referencias de Thyrox disponibles y comprobar ubicación, repositorio, revisión, rama, estado, integridad, alcance y disponibilidad de los componentes, aprovechando la investigación existente
     - Thyrox
     - ``SATISFIED``
     - :doc:`análisis de Thyrox </knowledge-base/research/thyrox-analysis>`, §17.1; :doc:`inventario de referencias </knowledge-base/research/reference-inventory>`, ficha de Thyrox corregida en ``37adc62`` (``.agents/workspace/cross-authority-reconciliation/findings/reconciliation.md``, TX-P5 y TX-P6: ``59dfd02`` y ``5bc5c6b`` comparadas por blob, 0 ausentes y 0 distintos)
     - —
   * - I143-46
     - 1.4.3, §46; reiterada con cambio de alcance en §48, §49 y §51
     - Actividad
     - Investigar por responsabilidad y comportamiento, con proporcionalidad, los contratos y realizaciones de los mecanismos prioritarios de Thyrox (de ``workbench`` a ``pool_integrate`` y, si procede, ``model_coordinator``, ``resource_admission`` y ``headless-pool``) con los doce criterios de la evaluación diferencial y una disposición de reutilización, sin crear componentes equivalentes ni reconstruir Thyrox
     - Thyrox
     - ``SATISFIED``
     - :doc:`análisis de Thyrox </knowledge-base/research/thyrox-analysis>`, §17.2 (criterios 1 a 7), §17.3 (8 a 12), §17.4 (conteo de disposiciones) y §17.8 (límites); los diecisiete nombres del apartado aparecen en el §17 (Ejecutado)
     - —
   * - I143-47
     - 1.4.3, §47
     - Actividad
     - Recuperar el propósito de ``thyrox/.claude/workbench/`` y adaptar sus responsabilidades pertinentes a ``.agents/workspace/`` sin trasladar el nombre, copiar los bancos históricos ni reproducir proliferación, duplicación o acumulación
     - Thyrox
     - ``SATISFIED``
     - :doc:`análisis de Thyrox </knowledge-base/research/thyrox-analysis>`, §17.5 y §17.6; prácticas adoptadas sin código en la :doc:`coordinación de agentes </project-management/agent-coordination>`, §19.9
     - —
   * - I143-50
     - 1.4.3, §50
     - Restricción
     - Respetar la autorización, procedencia y condiciones de cada elemento al incorporar literalmente código o artefactos de Thyrox; sin licencia aplicable, no inventarla ni equiparar disponibilidad con autorización, y diseñar una realización propia verificada cuando esté justificada, sin detener la instrucción
     - Thyrox
     - ``SATISFIED``
     - :doc:`análisis de Thyrox </knowledge-base/research/thyrox-analysis>`, §17.1 («Referencias y autorización»); :doc:`coordinación de agentes </project-management/agent-coordination>`, §19.9 (prácticas adoptadas «sin código ni dependencia»)
     - —
   * - I143-52
     - 1.4.3, §52
     - Obligación
     - Separar Stakeholder, Actor, Project Role, Agent Role, Agent Instance, Tool, Model y Approval Authority
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`actores </analysis/actors>`, §3.1; :doc:`coordinación de agentes </project-management/agent-coordination>`, §15 (corregida para coincidir con actores, §2: ``.agents/workspace/cross-authority-reconciliation/findings/reconciliation.md``, AR-P-04) Auditoría semántica, AS-06 (distinciones distintas entre actores y coordinación de agentes): ``CORRECTED`` (``.agents/workspace/semantic-corrections/findings/corrections.md``).
     - —
   * - I143-53
     - 1.4.3, §53
     - Obligación
     - Adaptar las categorías de interesados de BABOK v3 sin exigir personas distintas, delegando a agentes solo responsabilidades operativas y sin sustituir a interesados reales cuyo consentimiento, experiencia, derechos o autoridad no puedan representarse
     - Negocio y producto
     - ``SATISFIED``
     - :doc:`interesados y necesidades </business/stakeholders-and-needs>`, §2.3
     - —
   * - I143-54
     - 1.4.3, §54
     - Actividad
     - Revisar cada interesado distinguiendo existencia, participación, interés, necesidad, evidencia, autoridad, restricción y ausencia de interacción, y evaluar responsable, usuarios, clientes, titulares, canales, proveedores y reguladores, sin inventar departamentos, equipos, entrevistas, encuestas ni interesados
     - Negocio y producto
     - ``SATISFIED``
     - :doc:`interesados y necesidades </business/stakeholders-and-needs>`, §2.1 y §2.2 («—» indica ausencia comprobada: ningún documento registra usuarios distintos del Responsable, entrevistas, encuestas, datos de uso ni reguladores)
     - —
   * - I143-55
     - 1.4.3, §55
     - Restricción
     - Identificar los resultados de los agentes sobre perspectivas de usuarios como escenario, hipótesis, investigación, propuesta, evaluación heurística o evidencia indirecta, sin declararlos validación de usuarios reales
     - Negocio y producto
     - ``SATISFIED``
     - :doc:`interesados y necesidades </business/stakeholders-and-needs>`, §2.3 (fila «Escenarios, evaluaciones heurísticas y prototipos de baja fidelidad (1.4.3, §55)»); ``.agents/workspace/stakeholder-reconciliation/README.md`` (los prototipos «**no** son interfaces aprobadas ni validación con usuarios»)
     - —
   * - I143-56
     - 1.4.3, §56
     - Obligación
     - Distinguir las direcciones declaradas por el Responsable de la evidencia de demanda o aceptación externa, sin degradarlas a hipótesis por falta de entrevistas ni elevarlas a demanda demostrada, en especial en organización, productos derivados, reducción de fragmentación, control de recursos y privacidad
     - Negocio y producto
     - ``SATISFIED``
     - :doc:`interesados y necesidades </business/stakeholders-and-needs>`, §4.1; :doc:`objetivos de negocio </business/business-objectives>` y :doc:`análisis de estrategia </business/strategy-analysis>`, §7 (actualizados el 2026-11-30 por el §56); :doc:`visión </product/vision>`, «Nota de estado (1.4.3)» Auditoría semántica, AS-08 (importación como dirección y como cambio de dirección): ``CORRECTED`` en ``3ecd22f`` (``.agents/workspace/semantic-corrections/findings/corrections.md``).
     - —
   * - I143-57
     - 1.4.3, §57
     - Obligación
     - Separar Agent Role de la asignación, sin una definición de agente por investigación: una responsabilidad asume varias actividades, una sesión varias responsabilidades compatibles y no se exige una instancia por rol
     - Agentes
     - ``SATISFIED``
     - :doc:`coordinación de agentes </project-management/agent-coordination>`, §16, primer párrafo; ``.agents/context/assignment-template.md``, «Identidades que la asignación no confunde»
     - —
   * - I143-58
     - 1.4.3, §58; reiterada con cambio de alcance en §59 y §72
     - Entregable
     - Catálogo de Agent Roles en ``.agents/roles/`` (Coordinator, Business Analysis, Domain Analysis, Requirements, Research, UI/UX, Backend, Architecture, DevOps, QA, Knowledge Management, Security, AI/ML y Multimedia) reconciliado con los roles documentados, sin redundancias, con nombres en inglés y activación por iteración
     - Agentes
     - ``SATISFIED``
     - Catorce contratos en ``.agents/roles/`` (``387782a``); :doc:`coordinación de agentes </project-management/agent-coordination>`, §16 (rol de proyecto al que sirve, rol anterior y activación; «Backend» establecido como ``core-engineering.md`` por el §66); ``.agents/README.md``, catálogo de roles
     - —
   * - I143-60
     - 1.4.3, §60; reiterada con cambio de alcance en §61 a §71
     - Entregable
     - Contrato de cada Agent Role con identidad, propósito, responsabilidad, competencias, contexto obligatorio, autoridades, operaciones permitidas y restringidas, Skills, productos, evidencia, relaciones, preservación, condiciones de revisión y límites de autoridad, sin definirlo como «experto en» un tema y con las responsabilidades y restricciones específicas de los §61 a §71
     - Agentes
     - ``SATISFIED``
     - Cada uno de los catorce archivos de ``.agents/roles/`` tiene quince secciones numeradas (``grep -c '^## [0-9]'``, Ejecutado); restricciones específicas en la :doc:`coordinación de agentes </project-management/agent-coordination>`, §16; Backend, Core y Server distinguidos (§66) Auditoría de coordinación, hallazgo de coordinación n.º 12 (``ai-ml.md`` sin la prohibición del §71): ``CORRECTED`` en ``7d709b9`` (``.agents/workspace/workspace-integrity/findings/workspace-integrity.md``).
     - —
   * - I143-74
     - 1.4.3, §74; reiterada con cambio de alcance en §73 y §75
     - Entregable
     - Skills necesarias en ``.agents/skills/``, distinguidas de Agent Role, Tool, Task y Work Product, con propósito, condiciones de uso, procedimiento, restricciones, evidencia y resultado esperado, aprovechando procedimientos existentes, sin Skills sin aplicación efectiva ni suponer descubrimiento automático
     - Agentes
     - ``SATISFIED``
     - Nueve ``SKILL.md`` con las seis secciones (Ejecutado); :doc:`coordinación de agentes </project-management/agent-coordination>`, §17 (práctica de procedencia de cada Skill; las no creadas con la autoridad que ya tiene su procedimiento; evaluación arquitectónica diferida; «Consulta (§34, §75)»)
     - —
   * - I143-76
     - 1.4.3, §76; reiterada con cambio de alcance en §77
     - Entregable
     - Contrato de asignación que permita recuperar ``role``, ``task_id``, ``objective``, ``scope``, ``dependencies``, ``authorities``, ``allowed_operations``, ``write_scope``, ``constraints``, ``acceptance_criteria``, ``evidence``, ``reviewer`` y ``continuation``, sin imponer JSON, con identidades separadas que no dependen del nombre temporal del agente ni de ordinales de tablero
     - Agentes
     - ``PARTIAL``
     - ``.agents/context/assignment-template.md`` (trece campos e identidades); :doc:`coordinación de agentes </project-management/agent-coordination>`, §18
     - Diferida deliberadamente: los campos de asignación de siete actividades que no constan en ninguna fuente no se pueden recuperar; quedan marcados «No registrado en la asignación original» y la plantilla rige desde la ejecución siguiente. Clase decidida por la coordinación al integrar la fase final de ``obligations-reconciliation`` (propuesta de esa actividad), con la frontera en el :ref:`plan de continuidad, §16.4 <project-management-continuity-plan-16-4-frontera>`.
   * - I143-78
     - 1.4.3, §78
     - Restricción
     - Los agentes no inventan aprobaciones, no aprueban cambios de alcance, no declaran validadas hipótesis sin evidencia, no modifican políticas reservadas, no cambian criterios para obtener un veredicto favorable ni reinterpretan una restricción como autorización
     - Agentes
     - ``NOT_VERIFIED``
     - Regla en ``.agents/context/common.md``, §2, y en la :doc:`coordinación de agentes </project-management/agent-coordination>`, §18. Indicio, no prueba: la auditoría semántica independiente (``.agents/workspace/independent-audit/findings/audit-semantic-97b50c5.md``) encontró una afirmación elevada (AS-07, alcance de D-28, corregida en ``9c5a6bf``) y ninguna aprobación inventada; dos agentes leyeron declaraciones del Responsable que solo constan fuera del repositorio y no las usaron como decisiones (RUN-1.4.3, «Incidencias»)
     - Evidencia insuficiente: la conducta de cada instancia no deja rastro completo
   * - I143-79
     - 1.4.3, §79
     - Restricción
     - Usar agentes para esta instrucción en VM-a753 con los mecanismos del entorno, sin construir otra infraestructura de ejecución y sin que los agentes secundarios inicien agentes indiscriminadamente
     - Agentes
     - ``NOT_VERIFIED``
     - Autorización registrada en la :doc:`coordinación de agentes </project-management/agent-coordination>`, §1 y §20. Parte comprobable: el repositorio no contiene infraestructura de ejecución de agentes (``tools/`` solo cambia rutas en ``5d15513..37adc62``; ``.agents/`` contiene Markdown, JSON, TSV y guiones de actividades)
     - Evidencia insuficiente: que los agentes secundarios no iniciaran agentes no deja rastro en el repositorio
   * - I143-80
     - 1.4.3, §80
     - Actividad
     - Identificar antes de asignar en paralelo independencia, dependencias, autoridades compartidas, alcance de escritura, recursos, evidencia, riesgo de duplicación y condiciones de integración, sin confundir grupos de trabajo con instancias
     - Agentes
     - ``PARTIAL``
     - Regla en la :doc:`coordinación de agentes </project-management/agent-coordination>`, §20; RUN-1.4.3, «Coordinación», registra las tres olas y sus bases. Auditoría de coordinación (``.agents/workspace/independent-audit/findings/audit-coordination-97b50c5.md``): hallazgo de coordinación n.º 2, los ``write_scope`` concurrentes de la primera ola se contenían por prefijo (``semantic-document-identity`` declaró ``doc/``) y el solapamiento originó el conflicto de INC2; hallazgo de coordinación n.º 3, contratos incompletos en siete actividades (``PARTIALLY_CORRECTED``, ``e4f5849``: los campos sin fuente no son recuperables, ``.agents/workspace/workspace-integrity/findings/workspace-integrity.md``)
     - Diferida deliberadamente: el hallazgo de coordinación n.º 2 tiene disposición en RUN-1.4.3, «Incidencias» (``6e052e0``): aceptado como incidencia sin corrección retroactiva; la regla de prefijos y la exclusividad para toda la ejecución están en la plantilla de asignación desde ``600505e``; se aplican desde la ejecución siguiente. Clase decidida por la coordinación al integrar la fase final de ``obligations-reconciliation`` (propuesta de esa actividad), con la frontera en el :ref:`plan de continuidad, §16.4 <project-management-continuity-plan-16-4-frontera>`.
   * - I143-81
     - 1.4.3, §81
     - Obligación
     - Cada agente conserva sus hallazgos durante la ejecución (qué examinó, comprobó y descartó, qué falta, evidencia, restricciones y autoridad que actualizar) sin esperar a la respuesta final, que no sustituye esa persistencia
     - Agentes
     - ``PARTIAL``
     - Regla en la :doc:`coordinación de agentes </project-management/agent-coordination>`, §7 y §20, y Skill ``findings-preservation``. Auditoría de coordinación, hallazgo de coordinación n.º 4 (``.agents/workspace/independent-audit/findings/audit-coordination-97b50c5.md``): todas las ramas tienen commits intermedios, pero tres (``knowledge-recovery``, ``cross-authority-reconciliation``, ``knowledge-recovery-second-pass``) versionaron tras 19 a 27 minutos y en ráfagas de 21 a 23 commits en menos de un minuto
     - Diferida deliberadamente: el hallazgo de coordinación n.º 4 tiene disposición en RUN-1.4.3, «Incidencias» (``6e052e0``): aceptado como incidencia sin corrección retroactiva; la persistencia progresiva de la coordinación de agentes, §81, sigue vigente; las ráfagas ya ocurridas no se corrigen retroactivamente. Clase decidida por la coordinación al integrar la fase final de ``obligations-reconciliation`` (propuesta de esa actividad), con la frontera en el :ref:`plan de continuidad, §16.4 <project-management-continuity-plan-16-4-frontera>`.
   * - I143-82
     - 1.4.3, §82
     - Restricción
     - Cada agente escribe solo en su alcance autorizado, aislado en directorios, ramas o *worktrees*; índices, matrices, vistas generadas, catálogos, identificadores, registros y autoridades centrales los consolida la coordinación
     - Agentes
     - ``NONCOMPLIANT``
     - Regla en la :doc:`coordinación de agentes </project-management/agent-coordination>`, §5 y §6, vigente en ``c882fdf``: un único responsable por autoridad transversal, sin delegar su edición. Auditoría de coordinación, hallazgo de coordinación n.º 1 y hallazgo de coordinación n.º 2 (``.agents/workspace/independent-audit/findings/audit-coordination-97b50c5.md``): ``ws/semantic-document-identity`` editó la matriz, el inventario de mecanismos, el índice de la base de conocimiento y el CSV y regeneró la vista en tres commits; ``ws/domain-and-requirements-independence`` añadió 186 líneas al plan de continuidad y ``ws/architecture-revalidation`` 160 al inventario de mecanismos; ``write_scope`` concurrentes contenidos por prefijo que originaron el conflicto de INC2. RUN-1.4.3, INC5 (``600505e``), lo declara. Sin pérdida de contenido (``git show --remerge-diff`` de las fusiones)
     - Acción correctiva: declarado en RUN-1.4.3, INC5. Acción preventiva: la plantilla de asignación exige desde ``600505e`` que una delegación de autoridad transversal sea exclusiva para toda la ejecución; la disposición de hallazgo de coordinación n.º 2 (prefijos concurrentes) no se localizó. Registro en el §5.3
   * - I143-83
     - 1.4.3, §83
     - Restricción
     - Mientras haya actividades independientes elegibles, la coordinación sigue trabajando sin esperas prolongadas como planificación; ante una dependencia real, registrar qué se espera y por qué, evaluar alternativas, continuar con lo independiente y reanudar, sin un sistema complejo de planificación
     - Agentes
     - ``NOT_VERIFIED``
     - Regla en la :doc:`coordinación de agentes </project-management/agent-coordination>`, §7 y §20. Auditoría de coordinación, «Ejecución no bloqueante (§83), en lo observable» (``.agents/workspace/independent-audit/findings/audit-coordination-97b50c5.md``): la tercera ola se creó mientras la segunda pasada seguía abierta, las dependencias de la segunda ola constan en sus asignaciones y las fusiones de la primera siguieron el orden de terminación
     - Evidencia insuficiente: la actividad del coordinador entre fusiones no deja rastro en Git (auditoría de coordinación, «Limitaciones»)
   * - I143-84
     - 1.4.3, §84
     - Actividad
     - El coordinador no confía solo en la declaración de terminación de un agente: comprueba existencia de resultados, cobertura, evidencia, coherencia, restricciones, integridad y criterios de aceptación, y da retroalimentación específica cuando el resultado es insuficiente
     - Agentes
     - ``SATISFIED``
     - :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.3, «Coordinación» (olas, dependencias, fusiones preparadas); ``cross-authority-reconciliation/findings/reconciliation.md``, §1 (cada propuesta comprobada antes de aplicarla); cuatro auditorías independientes encargadas sobre ``97b50c5`` y sus hallazgos dispuestos (I143-200). La verificación previa falló en ``2d0082b`` y ``065758e`` (I143-88)
     - —
   * - I143-85
     - 1.4.3, §85
     - Actividad
     - Ante la interrupción de una instancia, recuperar su asignación y estado persistente, preservar resultados parciales, no repetir lo investigado, identificar lo restante y reasignar, sin declarar perdido el trabajo porque terminó una sesión
     - Agentes
     - ``SATISFIED``
     - Auditoría de coordinación, «Recuperación (§85)» (``.agents/workspace/independent-audit/findings/audit-coordination-97b50c5.md``): la segunda pasada de recuperación reanudó la primera desde lo persistido (84 filas ``DEFERRED`` en ``5ef1741``, 0 en ``216553d``); ocho de diez carpetas tienen «Frontera» o «Recuperación». Regla en la :doc:`coordinación de agentes </project-management/agent-coordination>`, §20, y Skill ``handoff``
     - —
   * - I143-86
     - 1.4.3, §86
     - Actividad
     - Evaluar investigaciones duplicadas, regeneraciones, conflictos, relecturas, esperas, contexto redundante, hallazgos no integrados y correcciones repetidas, sin imponer métricas que incentiven trabajo innecesario
     - Agentes
     - ``SATISFIED``
     - :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.3, «Incidencias» (INC1 a INC5 y las de los agentes, contrastadas con Git por la auditoría de coordinación, ``.agents/workspace/independent-audit/findings/audit-coordination-97b50c5.md``); regeneraciones sin cambio de disposición (hallazgo de coordinación n.º 8) y su causa en ``.agents/workspace/integration-consistency/README.md``
     - —
   * - I143-87
     - 1.4.3, §87
     - Obligación
     - Preservar el incumplimiento I141-124b sin eliminar su identidad ni modificar retrospectivamente su evidencia histórica, comprobando las poblaciones exactas (25 regeneraciones anteriores, 6 posteriores, 13 de 20 commits intermedios) antes de compararlas
     - Verificación y evidencia
     - ``SATISFIED``
     - I141-124b sigue en el §4 (``NONCOMPLIANT``) y en el §5.3 («Abierto»); su fila y su registro son idénticos en ``5d15513`` y ``37adc62`` (Ejecutado). Poblaciones comprobadas (Ejecutado): 25 commits cambian la vista de disposición en ``37c76d4..3a96c90`` (22 hasta ``a9ff759``, la cifra del §5.3); 6 en ``3a96c90..5d15513`` (RUN-1.4.2); 20 commits *first-parent* en ``3a96c90..a250e61``, de los que 13 no pasaban el gate ``docs`` (QA142-S-09, RUN-1.4.2, «Incidencias»); con otro criterio y rango, 17 de 26 commits *first-parent* de ``3a96c90..5d15513`` fallan alguna comprobación (``.agents/workspace/integration-consistency/results/integration-line-3a96c90-5d15513.tsv``) ``integration-consistency/README.md`` (``f9362da``) recuenta las mismas poblaciones: 1.4.1, 25 en total y 15 en la línea *first-parent*; 1.4.2, 6 y 6.
     - —
   * - I143-88
     - 1.4.3, §88
     - Restricción
     - No integrar un documento nuevo dejando para un commit posterior su entrada de índice, su disposición, su autoridad, sus referencias o sus vistas generadas
     - Verificación y evidencia
     - ``NONCOMPLIANT``
     - En ``5d15513..37adc62`` el único documento nuevo de ``doc/`` (ADR-0041) entra en la fusión ``698bae0`` con su entrada en el índice de decisiones y su fila del CSV, que la rama ``ws/methodological-reconciliation`` no tocó (``git log 7368367..3600196`` sobre esos archivos: vacío); los renombrados de ``d3ba212`` cambian CSV, vista, ``toctree`` y referencias en el mismo commit. ``check_integration_line.sh`` de ``integration-consistency`` sobre ``5d15513..37adc62`` (Ejecutado el 2026-11-30; ``.agents/workspace/obligations-reconciliation/findings/integration-line-5d15513-37adc62.tsv``): de 12 commits *first-parent*, ``2d0082b`` y ``065758e`` fallan ``check_links`` porque tres ``:doc:`` de ``doc/project-management/agent-coordination.rst`` (integrado en ``387782a``) apuntan a ``/architecture/00-vocabulary``, renombrado por la rama integrada en ``2d0082b``; los corrige la fusión posterior ``7368367``. Reincidencia de la causa de I141-124b en la línea de la 1.4.3, confirmada por las auditorías técnica (AT-05) y de coordinación (hallazgo de coordinación n.º 9) sobre ``5d15513..97b50c5`` y declarada en RUN-1.4.3, INC2 (``600505e``), que corrige la explicación inicial (hallazgo de coordinación n.º 6: ``check_links`` sí detecta destinos ``:doc:``).
     - Acción correctiva: aplicada en ``7368367`` (las tres referencias apuntan a ``/architecture/design-vocabulary``; ``check_links`` pasa desde ese commit). Acción preventiva aplicada: desde ``7368367`` el guion de integración del coordinador se detiene ante cualquier fallo de enlaces, navegación, cumplimiento o ``sphinx-build -W`` y está conservado en ``.agents/workspace/integration-consistency/scripts/`` (``merge-prepared.sh``, ``finish-integration.sh``; ``600505e``); RUN-1.4.3 lo declara en INC2. Registro en el §5.3; su eficacia en toda la línea se comprueba al cierre (I143-91)
   * - I143-89
     - 1.4.3, §89
     - Actividad
     - Integrar, cuando proceda, con ``git merge --no-ff --no-commit``, preparando juntos productos, referencias, índices, disposiciones, vistas y correcciones, y verificar el árbol integrado antes de crear el commit, sin uso ceremonial
     - Verificación y evidencia
     - ``PARTIAL``
     - Procedimiento en la :doc:`coordinación de agentes </project-management/agent-coordination>`, §5, y guiones conservados en ``.agents/workspace/integration-consistency/scripts/``. ``.agents/workspace/integration-consistency/results/integration-line-5d15513-ff35a4a.tsv``: 30 commits *first-parent* de ``5d15513..ff35a4a``, 27 pasan; fallan ``2d0082b`` y ``065758e`` en enlaces (INC2, I143-88) y ``00f213b`` en el verificador del workspace (INC6: se creó antes de que ``check_agent_workspace`` estuviera en el gate y en el guion de cierre; corregido en ``356cb9b``); desde ``356cb9b`` los cuatro pasan las cuatro comprobaciones; la disposición pasa en los 30. Tres fusiones se crearon sin que la verificación del árbol integrado impidiera el commit: las dos primeras porque el guion no se detenía ante el fallo (I143-88, I143-202) y ``00f213b`` porque el verificador nuevo aún no formaba parte de la comprobación (INC6); las tres se corrigieron en commits posteriores
     - Diferida deliberadamente: la verificación previa endurecida (desde ``7368367`` para enlaces y desde ``356cb9b`` para el workspace) solo cubre cuatro fusiones de la 1.4.3; su eficacia sobre una línea completa se comprueba en la siguiente ejecución con agentes, con I141-124b abierto
   * - I143-90
     - 1.4.3, §90
     - Restricción
     - Regenerar solo las vistas afectadas, sin que agentes independientes regeneren repetidamente autoridades compartidas y sin aplazar una regeneración necesaria más allá de una configuración que deba pasar los gates
     - Verificación y evidencia
     - ``SATISFIED``
     - En ``5d15513..6e052e0`` la vista de disposición cambia en 28 commits: 25 de la línea *first-parent*, de la coordinación, una vez por punto de integración, y 3 de ``ws/semantic-document-identity`` (``d3ba212``, ``14f26c9``, ``9571f86``) bajo una delegación registrada como incumplimiento en I143-82 (Ejecutado: ``git rev-list --count`` y ``--first-parent``). La comprobación de disposición pasa en los 30 commits de ``.agents/workspace/integration-consistency/results/integration-line-5d15513-ff35a4a.tsv``: ninguna regeneración necesaria se aplazó. Las regeneraciones sin cambio de disposición responden a referencias desde ``.agents/``, que la coordinación de agentes, §19.1, cuenta como uso real desde ``5cf87e2`` (hallazgo de coordinación n.º 8)
     - —
   * - I143-91
     - 1.4.3, §91
     - Actividad
     - Cualificar la medida preventiva de I141-124b con evidencia discriminante: la integración consistente pasa los verificadores, una integración incompleta se detecta, la regeneración está delimitada, las configuraciones presentadas como integradas cumplen sus contratos y no se depende solo de una corrección posterior; sin confundir commits provisionales con configuraciones integradas y sin cerrar I141-124b hasta tener evidencia suficiente, preservando su historial
     - Verificación y evidencia
     - ``PARTIAL``
     - ``.agents/workspace/integration-consistency/``: ``results/synthetic-probe-three-defects.tsv`` (seis commits sintéticos: cada defecto falla solo en su columna y cada integración completa pasa) e ``integration-line-3a96c90-5d15513.tsv`` (1.4.2: 17 de 26 con fallos). Línea de la 1.4.3, ``.agents/workspace/integration-consistency/results/integration-line-5d15513-ff35a4a.tsv``: 30 commits *first-parent* de ``5d15513..ff35a4a``, 27 pasan; fallan ``2d0082b`` y ``065758e`` en enlaces (INC2, I143-88) y ``00f213b`` en el verificador del workspace (INC6: se creó antes de que ``check_agent_workspace`` estuviera en el gate y en el guion de cierre; corregido en ``356cb9b``); desde ``356cb9b`` los cuatro pasan las cuatro comprobaciones; la disposición pasa en los 30. La configuración de cierre pasa los siete gates (``doc/quality/experiments/closure-1-4-3-checks.json``) y la verificación desde un clon limpio (``doc/quality/experiments/closure-1-4-3-clean-clone.json``); la regeneración está delimitada salvo en la rama de I143-82. Valoración frente a los cinco criterios del §91: la integración consistente pasa los verificadores y una integración incompleta se detecta (sonda y línea); la regeneración está delimitada con una excepción registrada; pero no todas las configuraciones presentadas como integradas cumplieron sus contratos (3 de 30) y en esas tres el cumplimiento dependió de una corrección posterior. Por eso no se declara ``SATISFIED``. I141-124b sigue ``NONCOMPLIANT`` y «Abierto» (§5.3)
     - Diferida deliberadamente: la eficacia se demuestra con una línea de integración completa sin fallos en la siguiente ejecución con agentes; la decisión sobre I141-124b queda para esa ejecución
   * - I143-92
     - 1.4.3, §92
     - Obligación
     - Reconciliar BABOK, PMBOK 8, RUP, GRAPPLE, UML, Agile, Clean Code, Git, Sphinx y Agent Engineering según su responsabilidad efectiva, sin fusionarlos como equivalentes ni inventar una metodología completa
     - Metodologías
     - ``SATISFIED``
     - :doc:`integración de marcos </knowledge-base/methodology/framework-integration>`, §17.2
     - —
   * - I143-93
     - 1.4.3, §93
     - Obligación
     - Revalidar ADR-0022 y las autoridades que dependen de su formulación y establecer el principio «investigar tempranamente lo costoso, riesgoso o difícil de revertir; aprobarlo con evidencia suficiente y justificación proporcional», con su tabla de orientaciones, sin borrar el ADR histórico y con el mecanismo vigente de revisión trazable
     - Metodologías
     - ``SATISFIED``
     - :doc:`ADR-0041 </architecture/decisions/adr-0041-early-investigation-and-evidence-based-approval>` (ajusta la decisión 1 de ADR-0022; las decisiones 2 a 4 siguen vigentes); ADR-0022 se conserva con una nota que remite a ADR-0041; :doc:`caso de desarrollo </engineering/development-case>`, «Principio de decisión»; :doc:`plan de iteración E2 </project-management/iteration-plan-e2>` (``.agents/workspace/cross-authority-reconciliation/findings/reconciliation.md``, MR-P-05). ADR-0041 deja sus criterios de aprobación como redacción propuesta pendiente de revisión del Responsable
     - —
   * - I143-94
     - 1.4.3, §94; reiterada con cambio de alcance en §95
     - Obligación
     - Distinguir las fases de RUP de las disciplinas de cada iteración, sin cascada rígida ni lectura de Agile como ausencia de análisis o arquitectura, admitiendo investigar y validar arquitectura en Elaboration sin aprobarla solo por experimentos ni seleccionar tecnología sin la incertidumbre que resuelve
     - Metodologías
     - ``SATISFIED``
     - :doc:`caso de desarrollo </engineering/development-case>`, §1.1; ADR-0041 (cita el §95)
     - —
   * - I143-96
     - 1.4.3, §96
     - Obligación
     - Evaluar la madurez por capacidad y producto de trabajo, sin inferir una fase global de todo ehangor por la cola de descargas implementada
     - Metodologías
     - ``SATISFIED``
     - :doc:`caso de desarrollo </engineering/development-case>`, §1.2; :doc:`modelo de productos de trabajo </knowledge-base/methodology/work-product-model>`, §28.3 Auditoría semántica, AS-09 (lectura de fases del alcance heredado): ``CORRECTED`` en ``90ac1ae`` (``.agents/workspace/semantic-corrections/findings/corrections.md``).
     - —
   * - I143-97
     - 1.4.3, §97
     - Actividad
     - Revalidar ``development-case.rst``: qué criterios históricos (descargador, casos de uso iniciales, actualización de yt-dlp, pruebas Windows, instalación del producto heredado) siguen válidos, y reconciliarlo con la visión ampliada, el consumo multilingüe, los productos de información, el procesamiento, la organización, los dispositivos, el desarrollo mediante agentes, la recuperación y la verificación independiente, sin criterios históricos como condiciones universales
     - Metodologías
     - ``SATISFIED``
     - :doc:`caso de desarrollo </engineering/development-case>`, §6 («Revalidación del caso de desarrollo (1.4.3, §97)»): §6.1 criterios históricos y §6.2 reconciliación con la dirección vigente
     - —
   * - I143-98
     - 1.4.3, §98
     - Obligación
     - Tratar una instrucción como configuración de trabajo y no como fase completa de RUP: cerrarla no concluye las disciplinas, se admite retroalimentación hacia productos anteriores y se preservan las configuraciones históricas
     - Metodologías
     - ``SATISFIED``
     - :doc:`caso de desarrollo </engineering/development-case>`, §1.3
     - —
   * - I143-99
     - 1.4.3, §99; reiterada con cambio de alcance en §100 a §123
     - Obligación
     - Aplicar UML y GRAPPLE (las 24 horas de los §100 a §123) para comprender el problema, comunicar, modelar comportamiento y evaluar soluciones, como adaptación metodológica y no como citas literales ni requisitos normativos, sin documentar solo código ni exigir un diagrama por concepto, con modelos que respondan preguntas concretas
     - Metodologías
     - ``SATISFIED``
     - :doc:`integración de marcos </knowledge-base/methodology/framework-integration>`, §17.3 (aplicación por hora, §99 a §123) y §17.5 (§100); aspectos con sección propia: :doc:`GRAPPLE </knowledge-base/methodology/grapple>`, §2.1 (§114); :doc:`modelo conceptual </analysis/domain-model>`, §12.3 (§101), §12.4 (§104) y §12.9 (§107); :doc:`actores </analysis/actors>` y :doc:`contexto del sistema </analysis/system-context>` (§106); :doc:`procesos </analysis/processes>` (§115)
     - —
   * - I143-124
     - 1.4.3, §124
     - Obligación
     - Atender a las figuras indicadas cuando la fuente esté disponible, sin bloquear la ejecución por la falta de una figura ni afirmar que se examinó una fuente no disponible
     - Metodologías
     - ``SATISFIED``
     - :doc:`integración de marcos </knowledge-base/methodology/framework-integration>`, §17.4 (figuras del §124 localizadas en el PDF, páginas 195 a 360, y examinadas una a una); pasajes con archivo y línea o página en ``.agents/workspace/methodological-reconciliation/findings/source-verification.md``
     - —
   * - I143-125
     - 1.4.3, §125; reiterada con cambio de alcance en §128 a §132
     - Obligación
     - Distinguir negocio, dominio, requisitos, análisis de solución, diseño, implementación y distribución como perspectivas y no como fases rígidas, separando necesidades de realizaciones en adquisición, transcripción, traducción, persistencia y concurrencia
     - Metodologías
     - ``SATISFIED``
     - :doc:`modelo de productos de trabajo </knowledge-base/methodology/work-product-model>`, §28.1 y §28.2 (ejemplos de los §128 a §132 como guía de separación; «No son requisitos»)
     - —
   * - I143-126
     - 1.4.3, §126; reiterada con cambio de alcance en §127
     - Obligación
     - Recuperar del código existente comportamientos, contratos, dependencias, arquitectura, restricciones, evidencia y decisiones como conocimiento de la solución examinada, no como requisitos universales, y partir de visión, necesidades, objetivos, procesos, dominio, casos de uso y restricciones para evaluar después las realizaciones
     - Metodologías
     - ``SATISFIED``
     - :doc:`investigación externa </knowledge-base/methodology/external-research>`, §14 («Ingeniería inversa e ingeniería directa (1.4.3, §126 y §127)»)
     - —
   * - I143-133
     - 1.4.3, §133; reiterada con cambio de alcance en §134 y §137
     - Obligación
     - Nombrar los archivos de todo ``doc/`` (documentos, diagramas, fuentes PlantUML, SVG, directorios, índices, etiquetas, referencias, verificadores y recursos) por su responsabilidad, sin ordinales que solo fijen el orden de lectura, que da ``toctree``
     - Arquitectura documental
     - ``SATISFIED``
     - :doc:`gestión de configuración </standards/configuration-management>`, regla N5 (``47185e6``); ``git ls-files doc``: ningún nombre con prefijo ``NN-`` en ``37adc62`` (Ejecutado); renombrados de ``d3ba212`` en ``.agents/workspace/semantic-document-identity/findings/rename-table.tsv``
     - —
   * - I143-135
     - 1.4.3, §135
     - Restricción
     - No eliminar números que representan identidades persistentes (ADR-0022, UC-33, FR-0001, BR-53, NEED-07), distinguir identidad de posición ordinal y no renumerar poblaciones por estética
     - Arquitectura documental
     - ``SATISFIED``
     - Las 53 etiquetas ``architecture-0N-…`` se conservan (``.agents/workspace/semantic-document-identity/README.md``); ``check_requirements_model`` OK con las poblaciones sin renumerar (``findings/verification.md`` de la misma carpeta)
     - —
   * - I143-136
     - 1.4.3, §136
     - Actividad
     - Renombrar los documentos de arquitectura según su responsabilidad efectiva, eliminando los prefijos ordinales innecesarios y sin aplicar mecánicamente los nombres candidatos
     - Arquitectura documental
     - ``SATISFIED``
     - ``d3ba212``: ``00-vocabulary.rst`` → ``design-vocabulary.rst``, ``01-architecture.rst`` → ``current-architecture.rst``, ``02-flows-persistence-and-operations.rst`` → ``current-flows-persistence-and-operations.rst`` y ``03-target-architecture-and-evolution.rst`` → ``target-architecture-and-evolution.rst``; ``architecture-classification.rst`` e ``index.rst`` se conservan; títulos semánticos en ``6ac9099``
     - —
   * - I143-138
     - 1.4.3, §138
     - Actividad
     - Verificar la población efectiva de diagramas y renombrar semánticamente las fuentes PlantUML manteniendo sincronizados sus productos generados y la correspondencia entre fuente, representación y autoridad, sin Mermaid
     - Arquitectura documental
     - ``SATISFIED``
     - ``d3ba212``: 13 ``.puml`` y 13 ``.svg`` de ``doc/architecture/diagrams/`` renombrados por pares (similitud 100 %); ``check_diagrams`` sin problemas (``.agents/workspace/semantic-document-identity/findings/verification.md``)
     - —
   * - I143-139
     - 1.4.3, §139
     - Actividad
     - Verificar tras los cambios ``toctree``, etiquetas, referencias internas, rutas de imágenes, enlaces, manifiestos, índices, verificadores, configuraciones y herramientas, preservando las etiquetas compatibles
     - Arquitectura documental
     - ``SATISFIED``
     - ``.agents/workspace/semantic-document-identity/findings/updated-references.tsv`` (102 referencias en 44 archivos) y ``verification.md`` (``check_links`` 0 rotos, ``check_requirements_model``, ``document_disposition``, ``check_diagrams``, ``sphinx-build -W`` y siete gates); ``tools/requirements/requirements_sources.py``, su prueba y su *fixture* actualizados en ``d3ba212``
     - —
   * - I143-140
     - 1.4.3, §140
     - Obligación
     - Delimitar los términos job, job kind, media, media key, playlist y format selector del vocabulario de diseño a la realización que representan, sin que sustituyan al diccionario del dominio
     - Arquitectura documental
     - ``SATISFIED``
     - :doc:`vocabulario de diseño </architecture/design-vocabulary>`, «Términos de la realización actual (1.4.3, §140)» (``130675e``) Auditoría semántica, AS-03 (el vocabulario seguía declarado «diccionario canónico»): ``CORRECTED`` en ``fd32f47`` (``.agents/workspace/semantic-corrections/findings/corrections.md``).
     - —
   * - I143-141
     - 1.4.3, §141
     - Actividad
     - Investigar «Analysis and Design cerrado» y las poblaciones de 26 y 38 casos de uso, verificar las vigentes y reclasificar las declaraciones de cierre por alcance y configuración
     - Arquitectura documental
     - ``SATISFIED``
     - :doc:`arquitectura objetivo </architecture/target-architecture-and-evolution>`, «Nota de reclasificación (1.4.3, §141)» (``14f26c9``: texto original conservado; población vigente de 43 identificadores, 38 aceptados) Auditoría semántica, AS-05 (afirmación obsoleta sobre el estado): ``CORRECTED`` en ``99a77f3`` (``.agents/workspace/semantic-corrections/findings/corrections.md``).
     - —
   * - I143-142
     - 1.4.3, §142; reiterada con cambio de alcance en §143
     - Obligación
     - Distinguir las perspectivas AS-IS, Reference, Candidate, TO-BE y Transition y verificar si la clasificación existente (``AS_IS`` … ``SUPERSEDED``) representa estado, vigencia, aplicabilidad, evidencia y restricciones, sin taxonomía paralela
     - Arquitectura existente
     - ``SATISFIED``
     - :doc:`clasificación de la arquitectura </architecture/architecture-classification>`, §5 («Contratos de los estados y perspectivas (1.4.3, §142 y §143)»); :doc:`arquitectura objetivo </architecture/target-architecture-and-evolution>`, «Perspectivas (1.4.3, §142)»
     - —
   * - I143-144
     - 1.4.3, §144; reiterada con cambio de alcance en §145 a §151
     - Actividad
     - Auditar individualmente todos los ADR, verificando antes la población efectiva, con los diecisiete puntos por decisión, los ADR prioritarios, las decisiones derivadas de ADR-0001, los principios de ADR-0016 y ADR-0017, ADR-0032, ADR-0034 y ADR-0035, y una disposición (``RETAIN`` … ``HISTORICAL``) que preserve identidad, evidencia y contexto
     - Arquitectura existente
     - ``SATISFIED``
     - :doc:`índice de decisiones </architecture/decisions/index>`, «Auditoría de revalidación (instrucción 1.4.3, §144 a §152)»: población 41 (ADR-0001 a ADR-0041) comprobada en el árbol (41 archivos ``adr-*.rst``, Ejecutado); RETAIN 24, RESTRICT 9, REVALIDATE 4, DEFER 2 y HISTORICAL 2; fichas de diecisiete puntos y §146 a §150 en ``.agents/workspace/architecture-revalidation/findings/adr-audit.md``; campo ``:Revalidación (1.4.3):`` en los 13 ADR en RESTRICT o REVALIDATE (``6ef6506``) Auditoría semántica, AS-01 (17 puntos no identificados en 8 de 41 fichas): ``CORRECTED`` en ``6c96540`` con ``scripts/check-adr-audit-points.py`` (0 problemas; ``.agents/workspace/semantic-corrections/findings/corrections.md``).
     - —
   * - I143-152
     - 1.4.3, §152
     - Obligación
     - Para cada conclusión que requiera aprobación del Responsable, conservar su identidad, documentar alternativas y consecuencias, registrar evidencia y precisar la decisión necesaria, continuando lo independiente y sin pedir una aprobación global
     - Arquitectura existente
     - ``SATISFIED``
     - R-A1 a R-A4 en ``.agents/workspace/architecture-revalidation/findings/adr-audit.md`` (pregunta, alternativas, consecuencias y evidencia por decisión) y en el ``README.md`` de la actividad; la auditoría declara las disposiciones conclusiones de evaluación y reserva al Responsable aceptar, sustituir o retirar un ADR R-A5 (alcance de la decisión 7 de ADR-0032 frente al procesamiento en servidor) añadida en ``1c4c8b3`` (AS-02).
     - —
   * - I143-153
     - 1.4.3, §153; reiterada con cambio de alcance en §154 y §155
     - Actividad
     - Inventariar los mecanismos relevantes de la implementación actual (integración yt-dlp y FFmpeg, cola, persistencia, concurrencia, expansión, configuración, recuperación, cancelación, identidad, interfaces, distribución y dependencias Python) con responsabilidad, contrato, alcance, dependencias, pruebas, restricciones, estado, acoplamiento, portabilidad y reutilización, con disposiciones que no autorizan modificaciones y sin reescritura
     - Arquitectura existente
     - ``SATISFIED``
     - :doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §16 y §16.1 (13 mecanismos evaluados desde el código de ``698bae0``: RETAIN 6, RESTRICT 4, ADAPT 2, DEFER 1; «conclusiones de evaluación: no autorizan ninguna modificación»)
     - —
   * - I143-156
     - 1.4.3, §156
     - Restricción
     - Distinguir pruebas funcionales, de implementación, arquitectónicas, de regresión, de cualificación y de aceptación; una prueba verde demuestra solo el contrato comprobado; preservar las pruebas vigentes sin eliminarlas para obtener una configuración aparentemente satisfactoria
     - Pruebas
     - ``SATISFIED``
     - :doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §16.2 (grupos por el contrato que demuestran; 1158 pruebas recogidas); ``git diff --diff-filter=D --name-only 5d15513 37adc62 -- tests``: vacío (Ejecutado). Evaluada sobre ``37adc62``; se recomprueba en la configuración publicada (I143-214).
     - —
   * - I143-157
     - 1.4.3, §157
     - Actividad
     - Recuperar la configuración del modelo del dominio y verificar la población reportada (28 conceptos, 39 relaciones, 10 cardinalidades pendientes, 16 invariantes), sin darla por cerrada ni aumentar conceptos artificialmente
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`modelo conceptual </analysis/domain-model>`, §12.1 («Población verificada (§157)»: valor reportado frente a verificado) y §12.11 (poblaciones antes y después de la 1.4.3)
     - —
   * - I143-158
     - 1.4.3, §158
     - Actividad
     - Investigar los conceptos prioritarios (de Media a Resource Availability) distinguiendo conceptos del negocio, del dominio, operativos, de análisis, de diseño, de implementación y de infraestructura, sin suponer que todos pertenecen al dominio
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`modelo conceptual </analysis/domain-model>`, §12.2 («Perspectiva de los conceptos prioritarios (§158, §161)»)
     - —
   * - I143-159
     - 1.4.3, §159
     - Actividad
     - Profundizar en escenarios del usuario (conferencias, material educativo, información técnica, idiomas, traducciones, transcripciones, reutilización, continuidad y dispositivos limitados) sin fabricar validación externa
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`modelo conceptual </analysis/domain-model>`, §12.7; :doc:`procesos </analysis/processes>` (escenarios citados con el §159)
     - —
   * - I143-160
     - 1.4.3, §160
     - Actividad
     - Investigar organización, agrupación, referencia, pertenencia, identidad, propiedad, reutilización, eliminación, navegación y relaciones múltiples de proyectos, colecciones y biblioteca, distinguiendo entidad del dominio de vista de interfaz y sin descartar Project o Library porque una referencia use otro mecanismo
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`modelo conceptual </analysis/domain-model>`, §12.4 (fila Library: el descarte se funda en que no añade responsabilidad, no en el mecanismo de una referencia); :doc:`procesos </analysis/processes>`, §5.3
     - —
   * - I143-161
     - 1.4.3, §161
     - Actividad
     - Distinguir actividad solicitada, trabajo, ejecución, intento, operación interna, perfil reutilizable, workflow y resultado, sin la cola actual como autoridad única y conservando la pertinencia operativa de lo descartado como entidad
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`modelo conceptual </analysis/domain-model>`, §12.5
     - —
   * - I143-162
     - 1.4.3, §162
     - Actividad
     - Investigar independencia, identidad, revisiones, procedencia, relaciones, integridad, exportación, reutilización, validez y dependencias de los productos de información, sin exigir que todos se generen en el sistema y considerando la importación
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`modelo conceptual </analysis/domain-model>`, §12.6 («Productos de información e importación (§162)»)
     - —
   * - I143-163
     - 1.4.3, §163
     - Actividad
     - Recuperar y evaluar individualmente las preguntas del dominio, en especial Q9, Q11, Q13 y Q18, comprobando sus formulaciones efectivas y sin inventar respuestas para cerrar la población
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`modelo conceptual </analysis/domain-model>`, §12.10 («Preguntas Q1 a Q19 (§163)», con la comparación de formulaciones); Q9, Q11 y Q13 quedan restringidas sin responderse (:doc:`plan de continuidad </project-management/continuity-plan>`, §16.1); Q20 y Q21 añadidas después (``.agents/workspace/cross-authority-reconciliation/findings/reconciliation.md``, SH-D) Auditoría semántica, AS-04 (población declarada 19, real 21): ``CORRECTED`` en ``957eac2`` y ``9c5a6bf`` (``.agents/workspace/semantic-corrections/findings/corrections.md``).
     - —
   * - I143-164
     - 1.4.3, §164
     - Actividad
     - Investigar la corrección de un término en una transcripción y sus consecuencias sobre segmento, revisión anterior, traducciones, subtítulos, audio generado, índices, referencias temporales y resultados reutilizables, distinguiendo vigencia de existencia, sin implementar mecanismos de invalidación o regeneración
     - Modelos de análisis
     - ``SATISFIED``
     - :doc:`modelo conceptual </analysis/domain-model>`, §12.8 («Revisión de un segmento: corrección de un término (§164)»; Q19 nueva)
     - —
   * - I143-165
     - 1.4.3, §165; reiterada con cambio de alcance en §167
     - Actividad
     - Identificar los requisitos que describen necesidad, comportamiento, restricción, decisión o implementación, mezclan perspectivas, dependen de tecnología histórica o carecen de fundamento, y las redacciones que convierten una realización en comportamiento obligatorio, reubicándolas o delimitándolas sin eliminar la información técnica ni renumerar
     - Jerarquía de requisitos
     - ``PARTIAL``
     - :doc:`clasificación de requisitos </requirements/requirements-classification>`, §6 (§6.1 clases y detección, §6.2 inventario, §6.3 recuento: 80 entradas sobre 149 identificadores, §6.4 «Lo que esta sección no hace»); resumen en :doc:`trazabilidad </requirements/traceability>`, §14.1
     - Diferida deliberadamente: la detección de «modelo de lenguaje» (UC-35, propuesta R-4) queda para la reconciliación semántica de requisitos de la 1.5.0. Clase decidida por la coordinación al integrar la fase final de ``obligations-reconciliation`` (propuesta de esa actividad), con la frontera en el :ref:`plan de continuidad, §16.4 <project-management-continuity-plan-16-4-frontera>`.
   * - I143-166
     - 1.4.3, §166
     - Actividad
     - Examinar NEED, SH, OBJ, BReq, StReq, UC, FR, BR, SUP, capacidades, criterios, trazabilidad y decisiones e identificar sus poblaciones efectivas y autoridades
     - Jerarquía de requisitos
     - ``SATISFIED``
     - :doc:`clasificación de requisitos </requirements/requirements-classification>`, §6.1 («Poblaciones examinadas» con su autoridad; «Poblaciones efectivas»: 43 UC, 133 FR, 137 criterios, 55 BR, 76 SUP, 28 D, 13 NEED, 8 SH, 5 OBJ, 7 BReq, 7 StReq y 19 capacidades)
     - —
   * - I143-168
     - 1.4.3, §168
     - Restricción
     - Preservar los identificadores de requisitos distinguiendo corrección editorial, clarificación, refinamiento, cambio semántico, división, consolidación, sustitución y retiro, registrando la transición y sin renumerar poblaciones
     - Jerarquía de requisitos
     - ``SATISFIED``
     - :doc:`clasificación de requisitos </requirements/requirements-classification>`, §6.2 y §6.3 (una transición por entrada; «Lo que esta sección no hace», §6.4); siete gates de ``tools.verification.run_checks`` sobre ``b5bf6d3`` de la rama de esta actividad (``37adc62`` más su carpeta de ``.agents/workspace/``), con la vista de disposición regenerada solo en el árbol de trabajo: código 0, 1142 pruebas satisfactorias y 16 deseleccionadas (Ejecutado, 2026-11-30)
     - —
   * - I143-169
     - 1.4.3, §169
     - Obligación
     - Preparar la reconciliación semántica de la 1.5.0 partiendo de visión, necesidades, objetivos, procesos, dominio, comportamientos y restricciones, sin el código como autoridad superior a las necesidades
     - Trazabilidad
     - ``SATISFIED``
     - :doc:`trazabilidad </requirements/traceability>`, §14.3 («Frontera para la 1.5.0 (§169)»)
     - —
   * - I143-170
     - 1.4.3, §170; reiterada con cambio de alcance en §172
     - Actividad
     - Investigar restricciones de Windows, Linux, macOS, Android, iOS e iPadOS por compatibilidad, recursos, construcción, distribución, licencias, seguridad, operación, experiencia y cualificación, y las actividades viables por plataforma, sin imponer paridad tecnológica ni funcional
     - Investigación externa
     - ``SATISFIED``
     - :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §17 (alcance: viabilidad, no selección), §17.1 (restricciones por dimensión) y §17.3 (capacidades por plataforma)
     - —
   * - I143-171
     - 1.4.3, §171
     - Actividad
     - Evaluar el caso yt-dlp e iOS por comportamiento, derechos, fuentes y canal de distribución, consultando y registrando las condiciones vigentes, sin leerlo como prohibición nominal de yt-dlp, sin mecanismos para eludir restricciones y sin eliminar toda capacidad de adquisición
     - Investigación externa
     - ``SATISFIED``
     - :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §17.2 (guías 5.2.2 y 5.2.3 en texto literal, consultadas el 2026-11-30, página «Last Updated: October 16, 2026»; interpretación declarada como evaluación); ``.agents/workspace/architecture-revalidation/findings/apple-distribution-clause.md``
     - —
   * - I143-173
     - 1.4.3, §173
     - Obligación
     - Establecer que «doblaje solo en servidor» y «local donde sea viable, servidor para tareas pesadas» no son decisiones aprobadas ni restricciones permanentes, mantener como alternativas las cuatro modalidades sin una obligatoria y mantener D-28, Q13 y las decisiones relacionadas bajo evaluación
     - Investigación externa
     - ``SATISFIED``
     - :doc:`plan de continuidad </project-management/continuity-plan>`, §16.1, «Procesamiento local y servidor (§173)» (las dos expresiones no son decisiones aprobadas ni restricciones permanentes; cuatro alternativas sin orden; D-28, Q13, D-17 y Q15 bajo evaluación) Auditoría semántica, AS-07 (alcance de D-28 elevado): ``CORRECTED`` en ``9c5a6bf``; AS-02: tensión con ADR-0032, decisión 7, registrada como R-A5 (``.agents/workspace/semantic-corrections/findings/corrections.md``).
     - —
   * - I143-174
     - 1.4.3, §174
     - Actividad
     - Revalidar el alcance de las decisiones de distribución de FFmpeg distinguiendo herramienta de investigación, dependencia, bibliotecas, ejecutables, artefactos y operaciones requeridas, sin incorporar binarios a ``vendor/`` ni elegir una estrategia definitiva para todas las plataformas
     - FFmpeg
     - ``SATISFIED``
     - :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §17.4; ADR-0039 en la auditoría de revalidación del :doc:`índice de decisiones </architecture/decisions/index>`; ``git ls-files vendor``: vacío (Ejecutado)
     - —
   * - I143-175
     - 1.4.3, §175; reiterada con cambio de alcance en §176 a §185
     - Obligación
     - Aprovechar los resultados de la 1.4.2 (OGAM, Model Residency, Model Routing, SmolChat-Android, voz, experimentos ASR, búsqueda, Model2Vec, reproducción multilingüe y preservación del original) para retroalimentar necesidades, requisitos, dominio, restricciones, riesgos, calidad, alternativas y decisiones, sin otra campaña de descubrimiento ni implementar residencia, *routing* ni reproductor propio
     - Investigación externa
     - ``SATISFIED``
     - :doc:`trazabilidad </requirements/traceability>`, §14.2 (una fila por cada uno de los §176 a §185 con su hallazgo clave); ``.agents/workspace/domain-and-requirements-independence/findings/results-of-1-4-2.md``; ``ehangor/`` sin cambios
     - —
   * - I143-186
     - 1.4.3, §186; reiterada con cambio de alcance en §187 a §190
     - Actividad
     - Recuperar y evaluar individualmente D141-01 a D141-09 con las orientaciones del §187, sin aprobarlas en bloque, con las distinciones de la voz (§188), la cualificación de modelos (§189) y la traducción técnica sin evidencia suficiente ni corpus o licencias inventados (§190)
     - Planificación
     - ``SATISFIED``
     - :doc:`plan de continuidad </project-management/continuity-plan>`, §16.1 (una fila por decisión con orientación, reconciliación, cambio frente al §15.1 y estado; «Reconciliar no es aprobar»; §188, §189 y §190 citados en sus filas)
     - —
   * - I143-191
     - 1.4.3, §191
     - Actividad
     - Organizar la instrucción mediante los grupos A a BG de los bloques A a G como responsabilidades, sin un agente, archivo o tarea por grupo, integrándolos en los mecanismos existentes sin una segunda autoridad de planificación
     - Planificación
     - ``SATISFIED``
     - :doc:`plan de continuidad </project-management/continuity-plan>`, §16.2: los 59 grupos A a BG (no 75) con estado, actividad y autoridad comprobada, como control de cobertura y no como segunda autoridad de planificación (``c11ca41``; ``.agents/workspace/continuity-and-metrics/findings/continuity-and-metrics.md``, hitos 1 y 2)
     - —
   * - I143-192
     - 1.4.3, §192
     - Restricción
     - Actualizar las autoridades existentes según su responsabilidad, sin un documento por sección de la instrucción ni sufijos de versión como identidad de documentos permanentes, registrando la versión en la configuración y la procedencia
     - Propósito y restricciones
     - ``SATISFIED``
     - ``git diff --diff-filter=A --name-only 5d15513 37adc62 -- doc``: solo ADR-0041; ``git ls-files``: ningún nombre con ``1-4-3`` (Ejecutado); la versión figura en ``:Estado:`` o ``:Fecha:`` de las autoridades y en ``provenance`` de los manifiestos. Evaluada sobre ``37adc62``; se recomprueba en la configuración publicada (I143-214).
     - —
   * - I143-193
     - 1.4.3, §193
     - Entregable
     - Los treinta productos de trabajo del apartado integrados en las autoridades pertinentes, no necesariamente treinta archivos
     - Productos de trabajo
     - ``SATISFIED``
     - En ``6e052e0`` los treinta productos tienen su autoridad: 1 a 27 (filas citadas en la evaluación anterior), 28 (``.agents/workspace/integration-consistency/``, con ``.agents/workspace/integration-consistency/results/integration-line-5d15513-ff35a4a.tsv`` y la sonda de tres defectos), 29 (cuatro auditorías independientes en ``.agents/workspace/independent-audit/findings/audit-*-97b50c5.md`` con sus disposiciones) y 30 (:doc:`plan de continuidad </project-management/continuity-plan>`, §16.4, sobre ``3ccdddd``, y RUN-1.4.3, «Frontera»)
     - —
   * - I143-194
     - 1.4.3, §194
     - Restricción
     - No incorporar conclusiones no verificadas como decisiones aprobadas, distinguiendo declaración, hipótesis, investigación, inspección estática, prueba existente y ejecutada, evidencia discriminante, evaluación, cualificación y decisión aprobada, y preservando las limitaciones de cada hallazgo
     - Verificación y evidencia
     - ``SATISFIED``
     - Auditoría semántica independiente sobre ``97b50c5`` (``.agents/workspace/independent-audit/findings/audit-semantic-97b50c5.md``): AS-01 a AS-09, entre ellos AS-07 (alcance de D-28 elevado) y AS-02 (alternativa de servidor frente a ADR-0032); disposiciones en ``.agents/workspace/semantic-corrections/findings/corrections.md``: ocho ``CORRECTED`` y AS-02 ``PARTIALLY_CORRECTED`` como decisión reservada R-A5 (``1c4c8b3``). Distinciones en ``.agents/context/common.md``, §2 y §8
     - —
   * - I143-195
     - 1.4.3, §195
     - Restricción
     - Aprovechar las referencias metodológicas disponibles en el entorno sin depender de recursos externos de disponibilidad no comprobada, sin inventar citas ni declarar consultas inexistentes
     - Metodologías
     - ``SATISFIED``
     - ``.agents/workspace/methodological-reconciliation/README.md`` (fuentes disponibles: textos de *UML en 24 horas*, BABOK y PMBOK 8; «RUP no tiene texto fuente en el entorno») y ``findings/source-verification.md`` (pasajes comprobados con archivo y línea o página)
     - —
   * - I143-196
     - 1.4.3, §196
     - Actividad
     - Auditoría técnica independiente de la estructura ``.agents/``, artefactos, manifiestos, recuperación, verificadores, configuración, integración, independencia de Thyrox, ausencia de regresiones y herramientas afectadas
     - Verificación y evidencia
     - ``SATISFIED``
     - Auditoría técnica: estructura ``.agents/``, manifiestos, verificadores, configuración, línea de integración, independencia de Thyrox y regresiones; AT-01 a AT-08, sobre ``97b50c5``, por agentes sin participación en el trabajo auditado (``.agents/workspace/independent-audit/findings/audit-technical-97b50c5.md``, integrada en ``8dd4824`` o ``defb14d``). Límite declarado: no auditó las ramas de obligaciones ni de continuidad, integradas después
     - —
   * - I143-197
     - 1.4.3, §197
     - Actividad
     - Auditoría semántica independiente de independencia tecnológica, visión, interesados, roles, dominio, requisitos, arquitectura, ADR, autoridades, clasificaciones y trazabilidad, detectando afirmaciones elevadas indebidamente a decisiones o evidencia
     - Verificación y evidencia
     - ``SATISFIED``
     - Auditoría semántica: AS-01 a AS-09, sobre ``97b50c5``, por agentes sin participación en el trabajo auditado (``.agents/workspace/independent-audit/findings/audit-semantic-97b50c5.md``, integrada en ``8dd4824`` o ``defb14d``). Límite declarado: no auditó las ramas de obligaciones ni de continuidad, integradas después
     - —
   * - I143-198
     - 1.4.3, §198
     - Actividad
     - Auditoría de preservación de hallazgos originales, destinos, evidencia, disposiciones, artefactos recuperados, hashes, reproducibilidad e información no recuperada, sin aceptar como completitud una declaración del coordinador
     - Verificación y evidencia
     - ``SATISFIED``
     - Auditoría de preservación con muestra comprobada contra ``/tmp``: AP-01 a AP-11, sobre ``97b50c5``, por agentes sin participación en el trabajo auditado (``.agents/workspace/independent-audit/findings/audit-preservation-97b50c5.md``, integrada en ``8dd4824`` o ``defb14d``). Límite declarado: no auditó las ramas de obligaciones ni de continuidad, integradas después
     - —
   * - I143-199
     - 1.4.3, §199
     - Actividad
     - Auditoría de coordinación de contratos de roles, asignaciones, independencia, persistencia progresiva, escritura delimitada, duplicación, integración consistente, recuperación, ejecución no bloqueante y eficacia de I141-124b
     - Verificación y evidencia
     - ``SATISFIED``
     - Auditoría de coordinación (roles, asignaciones, persistencia, escritura, duplicación, integración, recuperación, ejecución no bloqueante y eficacia de I141-124b): hallazgo de coordinación n.º 1 a hallazgo de coordinación n.º 13, sobre ``97b50c5``, por agentes sin participación en el trabajo auditado (``.agents/workspace/independent-audit/findings/audit-coordination-97b50c5.md``, integrada en ``8dd4824`` o ``defb14d``). Límite declarado: no auditó las ramas de obligaciones ni de continuidad, integradas después
     - —
   * - I143-200
     - 1.4.3, §200
     - Actividad
     - Ante cada hallazgo, identificar la causa, preservar evidencia, corregir dentro del alcance, verificar, comprobar la ausencia de regresión y registrar la disposición, sin detenerse tras la primera auditoría ni declarar resuelto un hallazgo solo por modificar un documento
     - Verificación y evidencia
     - ``SATISFIED``
     - Disposiciones con commit y verificación: AS en ``.agents/workspace/semantic-corrections/findings/corrections.md``; AP en ``.agents/workspace/preservation-corrections/findings/dispositions.md`` (AP-10 ``NOT_CORRECTED``: decisión del Responsable); AT-01 a AT-03, AT-07, AT-08, hallazgo de coordinación n.º 3, hallazgo de coordinación n.º 7 y hallazgo de coordinación n.º 12 en ``.agents/workspace/workspace-integrity/findings/workspace-integrity.md``; hallazgo de coordinación n.º 1 y hallazgo de coordinación n.º 5 como INC5 e INC4, hallazgo de coordinación n.º 6 y hallazgo de coordinación n.º 9 en INC2 (:doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.3, ``600505e``); hallazgo de coordinación n.º 10 y hallazgo de coordinación n.º 11 en ``.agents/workspace/integration-consistency/`` (``f9362da``, ``600505e``); disposición de los hallazgos de coordinación n.º 2, 4, 8 y 13, los únicos sin otro registro, en RUN-1.4.3, «Incidencias» (``6e052e0``)
     - —
   * - I143-201
     - 1.4.3, §201
     - Obligación
     - Al incorporar mecanismos de desarrollo o verificadores, establecer evidencia que distinga configuración válida e inválida, artefacto recuperable y ausente, integración completa e incompleta y referencia válida e inconsistente, sin verificadores tautológicos
     - Verificación y evidencia
     - ``SATISFIED``
     - ``tools/governance/check_agent_workspace.py`` con 38 pruebas, cinco mutantes y casos A a H (AT-03, ``ba404e5``; ``.agents/workspace/workspace-integrity/findings/workspace-integrity.md``); ``.agents/workspace/integration-consistency/results/synthetic-probe-three-defects.tsv`` (tres tipos de defecto, cada uno falla solo en su columna); ``cross-authority-reconciliation/scripts/origin-map.py`` con control negativo. ``verify_preserved.py`` ya no termina con traza (45 manifiestos, 0 problemas; Ejecutado)
     - —
   * - I143-202
     - 1.4.3, §202
     - Restricción
     - Ante un error efectivo de verificación, no acumular cambios incompatibles: investigar la causa, corregir, reejecutar las verificaciones afectadas y continuar, sin convertir un error localizado en la terminación global
     - Verificación y evidencia
     - ``NONCOMPLIANT``
     - RUN-1.4.3, INC2 (``600505e``): el bucle de fusión continuó tras un conflicto y creó ``e3d9b90`` con marcadores; ``2d0082b`` y ``065758e`` se crearon con ``check_links`` fallando porque el guion «no se detenía ante el fallo»; confirmado por la auditoría de coordinación (hallazgo de coordinación n.º 9 y «Incidencias de RUN-1.4.3 contrastadas con Git», ``.agents/workspace/independent-audit/findings/audit-coordination-97b50c5.md``). Antes, ``semantic-document-identity`` registró un fallo del gate ``docs``, su causa y su corrección antes de continuar (``findings/verification.md``)
     - Acción correctiva: ``e3d9b90`` se resolvió en ``7368367``, que corrige también los tres enlaces. Acción preventiva: desde ``7368367`` el guion rechaza conflictos y marcadores y se detiene ante cualquier fallo (I143-88). Registro en el §5.3
   * - I143-203
     - 1.4.3, §203; reiterada con cambio de alcance en §228
     - Actividad
     - Comprobar con aislamiento seguro, sin destruir originales, que una sesión, instancia, modelo o entorno nuevos recuperan el trabajo sin la conversación anterior, la identidad de un agente, temporales no preservados, un proveedor de IA, Thyrox como servicio ni configuraciones privadas no declaradas
     - Clon limpio
     - ``SATISFIED``
     - ``.agents/workspace/clean-configuration-recovery/``: sesión nueva sobre un clon ``--no-hardlinks`` de ``97b50c5`` en un directorio desechable, sin la conversación ni temporales de otras actividades (``findings/independence.md``, §203: sin dependencia de la conversación, de un agente ni de un proveedor; tres casos de temporales no preservados, corregidos después: sonda sustituida por ``run-synthetic-probe.sh``, citas de ``/tmp`` del modelo conceptual en ``5cf87e2``, rutas de evidencia en ``750a173``). Se recomprueba en el clon limpio de cierre (I143-214) Clon limpio de cierre: ``doc/quality/experiments/closure-1-4-3-clean-clone.json``: siete gates con código 0 y las mismas cifras de pruebas en un clon limpio de ``6e052e0``; según el coordinador (no consta en el JSON), con Thyrox y sus copias, kaupamex-docs, Sphinx, el predecesor, ``/tmp/ref141``, ``/tmp/ref142``, ``/tmp/exp142`` y ``/tmp/exp141-playback`` ocultos y restaurados, 1488 archivos, ``uv sync`` 0, ``ehangor --version`` → ``ehangor 0.1.0``, hooks ``install`` y ``check`` 0 y ``scripts.acquire_ffmpeg`` 0.
     - —
   * - I143-204
     - 1.4.3, §204
     - Actividad
     - Verificar desde una configuración limpia que se identifican visión, estado del producto, metodología, Agent Roles, Skills, autoridades, decisiones pendientes, hallazgos, evidencia, medios experimentales y continuidad
     - Clon limpio
     - ``SATISFIED``
     - ``.agents/workspace/clean-configuration-recovery/findings/documentary-recovery.md`` y ``results/documentary-recovery.json``: diez de los once elementos del §204 localizados desde ``README.md`` y uno ambiguo (decisiones pendientes); corregidos después el ambiguo y los enlaces de ``.agents/`` (P1 y P3 en ``5cf87e2``; P2 en ``356cb9b``: ``.agents/roles/ai-ml.md`` y ``core-engineering.md`` enlazan ``design-vocabulary.rst``)
     - —
   * - I143-205
     - 1.4.3, §205
     - Actividad
     - Seleccionar experimentos de reproducción proporcionada y comprobar identidad de guiones, configuraciones, procedencia, dependencias, procedimiento y correspondencia con resultados, distinguiendo recuperación de medios, reconstrucción y reproducción parcial, exacta e independiente, sin descargar todos los modelos ni repetir campañas
     - Clon limpio
     - ``SATISFIED``
     - ``.agents/workspace/clean-configuration-recovery/findings/experimental-recovery.md``: búsqueda de texto completo, reproducción exacta; multiplexación, reproducción parcial (MKV distintas, como declara la evidencia); sonda y línea de la 1.4.2, reproducción exacta; sin descargar modelos. Clasificación del §205 como campo ``reproduction_class`` en la Skill ``experiment-reproduction`` (P9, ``3d9970e``)
     - —
   * - I143-206
     - 1.4.3, §206
     - Obligación
     - Verificar que ehangor sigue siendo independiente de Thyrox y de los repositorios de referencia para su funcionamiento ordinario, sin confundir referencia documental con dependencia de ejecución
     - Clon limpio
     - ``SATISFIED``
     - ``.agents/workspace/clean-configuration-recovery/findings/independence.md`` y ``results/runtime-independence.json``: ``uv sync --offline``, siete gates, Sphinx y ``ehangor --help`` sin módulos de otro origen ni de Thyrox; ninguna dependencia de ejecución de Thyrox, repositorios de referencia ni ``/tmp``. Se recomprueba en el clon limpio de cierre (I143-214) Clon limpio de cierre: ``doc/quality/experiments/closure-1-4-3-clean-clone.json``: siete gates con código 0 y las mismas cifras de pruebas en un clon limpio de ``6e052e0``; según el coordinador (no consta en el JSON), con Thyrox y sus copias, kaupamex-docs, Sphinx, el predecesor, ``/tmp/ref141``, ``/tmp/ref142``, ``/tmp/exp142`` y ``/tmp/exp141-playback`` ocultos y restaurados, 1488 archivos, ``uv sync`` 0, ``ehangor --version`` → ``ehangor 0.1.0``, hooks ``install`` y ``check`` 0 y ``scripts.acquire_ffmpeg`` 0.
     - —
   * - I143-207
     - 1.4.3, §207; reiterada con cambio de alcance en §208 y §209
     - Actividad
     - Establecer métricas iniciales y finales comparables de configuración, conocimiento, agentes, metodología, arquitectura, dominio y requisitos y calidad, con su población, sin confundir frentes con instancias, resultados experimentales con modelos cualificados ni archivos con conocimiento, y distinguiendo configuraciones inicial, candidatas, verificada, integrada y publicada
     - Planificación
     - ``SATISFIED``
     - :doc:`plan de continuidad </project-management/continuity-plan>`, §16.3 («Métricas iniciales y de cierre»): configuraciones inicial ``5d15513``, intermedia ``37adc62`` e integrada de cierre ``3ccdddd`` en columnas separadas, con población y orden de cada métrica y advertencia de que ninguna cifra vale para otra configuración ni para el commit publicado; medio ``.agents/workspace/continuity-and-metrics/scripts/measure-execution-metrics.py`` con ``results/metrics-5d15513.json``, ``results/metrics-37adc62.json`` y ``results/metrics-3ccdddd.json``; lecturas no permitidas (§208)
     - —
   * - I143-210
     - 1.4.3, §210
     - Obligación
     - Recuperar la organización de ramas y usar una rama de trabajo con identidad semántica, no solo un número de versión, manteniendo ``main`` como autoridad estable y ``develop`` como configuración de evolución
     - Gestión de configuración
     - ``SATISFIED``
     - RUN-1.4.3, «Ramas»: ``process/agent-development-reconciliation`` desde ``5d15513``; ramas ``ws/<task_id>`` por actividad; ``git rev-parse main origin/main`` = ``2409ffe8a0f4de7f1573e956af9805a41568b820`` (Ejecutado). Evaluada sobre ``37adc62``; se recomprueba en la configuración publicada (I143-214).
     - —
   * - I143-211a
     - 1.4.3, §211
     - Obligación
     - Commits coherentes y trazables, sin commits artificiales para aumentar métricas, preservando autores, identidades y procedencia
     - Gestión de configuración
     - ``SATISFIED``
     - ``git log 5d15513..37adc62``: los 112 commits tienen autor «Nestor Monroy» y *committer* «jcg-admin» (Ejecutado); asunto y cuerpo validados por ``.githooks/commit-msg``; renombrado físico separado de los cambios semánticos (``d3ba212`` frente a ``130675e`` y ``14f26c9``). Evaluada sobre ``37adc62``; se recomprueba en la configuración publicada (I143-214).
     - —
   * - I143-211b
     - 1.4.3, §211
     - Restricción
     - No usar operaciones destructivas para modificar historial legítimo
     - Gestión de configuración
     - ``NONCOMPLIANT``
     - Auditoría de coordinación, hallazgo de coordinación n.º 5 (``.agents/workspace/independent-audit/findings/audit-coordination-97b50c5.md``; ``git reflog`` de la rama de trabajo): ``614e13c`` → ``b76c634`` y ``e3d9b90`` → ``7368367`` por ``commit --amend``, antes de publicar y, en el primer caso, antes de que ningún agente ramificara; los objetos originales solo quedan como inalcanzables. ``.agents/context/common.md``, §4, prohíbe reescribir historia sin exceptuar commits no publicados. RUN-1.4.3 declara ambas (INC2, INC4; ``600505e``)
     - Acción correctiva: ambas enmiendas declaradas en RUN-1.4.3 (INC2 e INC4); no es posible deshacerlas sin otra reescritura. Acción preventiva: pendiente de que la coordinación decida si la regla admite enmiendas locales no publicadas y lo escriba, y conserve la evidencia de los objetos inalcanzables (hallazgo de coordinación n.º 5). Registro en el §5.3
   * - I143-212
     - 1.4.3, §212
     - Actividad
     - Integrar los productos de trabajo con los mecanismos existentes, reconciliando autoridades, índices, referencias, vistas, disposiciones, evidencia, contratos y métricas, y comprobar que la configuración integrada es consistente
     - Publicación
     - ``SATISFIED``
     - Productos integrados por fusiones en ``process/agent-development-reconciliation`` con filas, índices, vistas y manifiestos en el mismo commit (:doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.3, «Coordinación»); configuración integrada de cierre comprobada: ``doc/quality/experiments/closure-1-4-3-checks.json`` (en el commit de evidencia de cierre): ``run_checks --record`` sobre ``6e052e0`` (``process/agent-development-reconciliation``), árbol limpio, siete gates con código 0, 1196 recogidas, 1180 satisfactorias, 0 fallidas, 16 deseleccionadas; ``check_agent_workspace --git`` en el gate ``requirements``; fallos intermedios de la línea en I143-89
     - —
   * - I143-213
     - 1.4.3, §213
     - Actividad
     - Ejecutar los verificadores vigentes, incluidos los gates de formato, lint, tipos, arquitectura, requisitos, documentación y pruebas, comprobando sus nombres y contratos y añadiendo verificaciones solo ante una responsabilidad insuficientemente cubierta
     - Gates
     - ``SATISFIED``
     - ``doc/quality/experiments/closure-1-4-3-checks.json`` (en el commit de evidencia de cierre): ``run_checks --record`` sobre ``6e052e0`` (``process/agent-development-reconciliation``), árbol limpio, siete gates con código 0, 1196 recogidas, 1180 satisfactorias, 0 fallidas, 16 deseleccionadas; ``doc/quality/experiments/closure-1-4-3-clean-clone.json``: siete gates con código 0 y las mismas cifras de pruebas en un clon limpio de ``6e052e0``; según el coordinador (no consta en el JSON), con Thyrox y sus copias, kaupamex-docs, Sphinx, el predecesor, ``/tmp/ref141``, ``/tmp/ref142``, ``/tmp/exp142`` y ``/tmp/exp141-playback`` ocultos y restaurados, 1488 archivos, ``uv sync`` 0, ``ehangor --version`` → ``ehangor 0.1.0``, hooks ``install`` y ``check`` 0 y ``scripts.acquire_ffmpeg`` 0. Nombres y contratos de los gates: ``tools/verification/run_checks.py``; verificación añadida solo donde había una responsabilidad sin cubrir (``check_agent_workspace``, ``356cb9b``)
     - —
   * - I143-214
     - 1.4.3, §214
     - Actividad
     - Integrar en ``develop``, publicar, verificar el commit remoto y la correspondencia local y remota y confirmar el estado final, sin modificar ``main`` sin autorización, sin envío forzado, sin ``--no-verify`` y sin eliminar ramas con trabajo no recuperado
     - Publicación
     - ``PENDING``
     - Configuración candidata ``6e052e0`` verificada (``doc/quality/experiments/closure-1-4-3-checks.json`` (en el commit de evidencia de cierre): ``run_checks --record`` sobre ``6e052e0`` (``process/agent-development-reconciliation``), árbol limpio, siete gates con código 0, 1196 recogidas, 1180 satisfactorias, 0 fallidas, 16 deseleccionadas; ``doc/quality/experiments/closure-1-4-3-clean-clone.json``: siete gates con código 0 y las mismas cifras de pruebas en un clon limpio de ``6e052e0``; según el coordinador (no consta en el JSON), con Thyrox y sus copias, kaupamex-docs, Sphinx, el predecesor, ``/tmp/ref141``, ``/tmp/ref142``, ``/tmp/exp142`` y ``/tmp/exp141-playback`` ocultos y restaurados, 1488 archivos, ``uv sync`` 0, ``ehangor --version`` → ``ehangor 0.1.0``, hooks ``install`` y ``check`` 0 y ``scripts.acquire_ffmpeg`` 0); ``main`` sin cambios en la candidata
     - Pendiente de la instrucción actual: integración en ``develop``, envío, ``origin/develop`` y correspondencia local y remota solo pueden comprobarse después del commit de evidencia de cierre; se verifica al reanudar en la ejecución siguiente, como I142-172c e I142-173 en la 1.4.3
   * - I143-226
     - 1.4.3, §226
     - Obligación
     - Preparar la reconciliación semántica de requisitos de la 1.5.0 sin comenzar automáticamente bajo esa denominación una implementación general de arquitectura
     - Planificación
     - ``SATISFIED``
     - :doc:`plan de continuidad </project-management/continuity-plan>`, §16.5 («Preparación para la 1.5.0 (1.4.3, §169 y §226)») y §16 («no implementa funcionalidad ni inicia la 1.5.0»); :doc:`trazabilidad </requirements/traceability>`, §14.3; ``git diff --name-status 5d15513 3ccdddd -- ehangor``: vacío (Ejecutado). Evaluada sobre ``3ccdddd``; se recomprueba en la configuración publicada (I143-214).
     - —
   * - I143-227
     - 1.4.3, §227
     - Entregable
     - Frontera de continuación con actividades elegibles, dependencias, decisiones reservadas, preguntas del dominio, requisitos afectados, evidencia, restricciones, responsabilidades, artefactos y configuración, no un resumen narrativo
     - Planificación
     - ``SATISFIED``
     - :doc:`plan de continuidad </project-management/continuity-plan>`, §16.4 («Frontera de continuación (1.4.3, §227)»: estado en ``3ccdddd``, configuración integrada de cierre, con los aspectos del §227 y su autoridad) y §16.5; :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.3, «Frontera» (abiertos: I141-124b, I143-82, I143-88, I143-202 e I143-211b; preguntas al Responsable)
     - —
   * - I143-229
     - 1.4.3, §229
     - Obligación
     - Consolidar los mecanismos persistentes para que las instrucciones siguientes no tengan que repetir las reglas de Git, preservación, roles, evidencia, coordinación, *Context Engineering*, integración, verificación y metodología, recuperables desde sus autoridades
     - Planificación
     - ``SATISFIED``
     - :doc:`plan de continuidad </project-management/continuity-plan>`, §16.6: tabla que localiza dónde se recuperan las reglas de Git, preservación, roles, evidencia, coordinación, contexto, integración, verificación y metodología (``.agents/context/common.md``, coordinación de agentes, Skills, caso de desarrollo)
     - —
   * - I143-230
     - 1.4.3, §230
     - Entregable
     - Respuesta final verificable con las treinta partes del apartado, sin introducir conocimiento significativo no preservado antes
     - Condiciones de cierre
     - ``PENDING``
     - —
     - Pendiente de la instrucción actual: la respuesta final no se versiona; los datos que debe contener están en las autoridades y en los registros de cierre; se verifica al reanudar en la ejecución siguiente
   * - I143-231
     - 1.4.3, §231; reiterada con cambio de alcance en §225
     - Obligación
     - Emitir el veredicto con la clasificación existente y la evidencia efectiva, distinguiendo cumplimiento, cumplimiento con restricciones, responsabilidades parciales, actividades no verificadas, decisiones pendientes e incumplimientos, sin modificar retrospectivamente hechos históricos ni usar un porcentaje como sustituto
     - Condiciones de cierre
     - ``PENDING``
     - —
     - Pendiente de la instrucción actual: el veredicto se entrega en la respuesta final, que no se versiona; se verifica al reanudar en la ejecución siguiente

.. compliance-obligations:end

4.1 Correspondencia de los apartados sin fila propia
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Los tratamientos «Reiterada» se revisaron uno a uno en la 1.2.1 (§91) contra el texto de las dos instrucciones; tres pasan a «Reiterada con cambio de alcance» (I110-53, I111-65, I120-105, además de I120-63 e I120-65 en la fase 1) y uno remite a una obligación sustituida (I111-30, AC-04). Cada apartado de las instrucciones tiene al menos una fila en el §4 (con su identificador o con sufijos) o figura en esta tabla. Aquí están los apartados sin obligación propia, los reiterados y los reiterados en parte; los que solo se subdividen se reconocen por sus sufijos en el §4.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Apartado
     - Procedencia
     - Título
     - Tratamiento
     - Obligaciones a las que remite
   * - I100-01
     - 1.0.0, §1
     - Objetivo principal
     - Sin obligación propia: contexto
     - La preservación de la arquitectura existente, que el apartado anuncia, se evalúa en I100-74 a I100-76
   * - I100-02
     - 1.0.0, §2
     - Objetivos específicos
     - Sin obligación propia: contexto
     - Los quince objetivos se desarrollan en los §3 a §97
   * - I100-60
     - 1.0.0, §60
     - Preparación del repositorio destino
     - Reiterada en parte
     - Historia independiente → I100-04a; la inspección previa es I100-60
   * - I100-84
     - 1.0.0, §84
     - Criterios de consolidación
     - Sin obligación propia: criterio que reitera obligaciones
     - I100-03a, I100-04a, I100-62, I100-09, I100-10, I100-75, I100-77, I100-04c, I100-05e
   * - I100-85
     - 1.0.0, §85
     - Criterios metodológicos
     - Sin obligación propia: criterio que reitera obligaciones
     - I100-12a, I100-12b, I100-13, I100-16, I100-18, I100-14, I100-17, I100-20
   * - I100-86
     - 1.0.0, §86
     - Criterios de análisis
     - Reiterada en parte
     - I100-36 a I100-45, I100-35; lo nuevo es I100-86
   * - I100-87
     - 1.0.0, §87
     - Criterios de requisitos
     - Reiterada en parte
     - I100-30a, I100-32, I100-28, I100-29, I100-33, I100-34, I100-04c, I100-55; lo nuevo es I100-87
   * - I100-88
     - 1.0.0, §88
     - Criterios documentales
     - Sin obligación propia: criterio que reitera obligaciones
     - I100-47, I100-50, I100-52, I100-53, I100-80
   * - I100-89
     - 1.0.0, §89
     - Criterios relativos a FFmpeg
     - Sin obligación propia: criterio que reitera obligaciones
     - I100-66, I100-62, I100-68 a I100-70, I100-72a, I100-72b, I100-77
   * - I100-90
     - 1.0.0, §90
     - Criterios de continuidad
     - Sin obligación propia: criterio que reitera obligaciones
     - I100-75, I100-64, I100-76, I100-59, I100-05a, I100-05b, I100-04b
   * - I100-92
     - 1.0.0, §92
     - Publicación de la línea base
     - Reiterada en parte
     - Sin force ni bypass → I100-05c e I100-05d; lo nuevo es I100-92
   * - I100-96
     - 1.0.0, §96
     - Estado esperado
     - Reiterada en parte
     - Cada componente del estado objetivo → su obligación (Windows: I100-72b); lo nuevo es I100-96
   * - I100-97
     - 1.0.0, §97
     - Directiva final
     - Reiterada en parte
     - Publicación → I100-92; pendientes → I100-59; lo nuevo es I100-97a e I100-97b
   * - I110-01
     - 1.1.0, §1
     - Objetivo principal
     - Sin obligación propia: contexto
     - La arquitectura futura fuera del alcance se evalúa en I110-04a
   * - I110-02
     - 1.1.0, §2
     - Objetivos específicos
     - Sin obligación propia: contexto
     - Los dieciséis objetivos se desarrollan en los §3 a §81
   * - I110-03
     - 1.1.0, §3
     - Identidad del producto
     - Reiterada en parte
     - Minúsculas → I100-03a; convenciones del lenguaje → I100-03b; lo nuevo es I110-03a e I110-03b
   * - I110-53
     - 1.1.0, §53
     - Stop-on-error
     - Reiterada con cambio de alcance
     - I100-06b (código de salida y procedimiento ante un fallo); pruebas negativas → I110-55. Añade que el resumen se presente después de preservar la ejecución completa: ``run_checks.py`` muestra la salida de cada gate antes de su tabla final
   * - I110-62
     - 1.1.0, §62
     - Dirección de tratamiento
     - Reiterada
     - I100-66, I100-68, I100-70, I100-71; los bloqueos se registran en I110-61
   * - I110-63
     - 1.1.0, §63
     - Alcance estratégico del producto
     - Reiterada
     - I100-24 (incluida la reproducción integrada, H8)
   * - I110-64
     - 1.1.0, §64
     - Modelo comercial
     - Reiterada
     - I100-25
   * - I110-65
     - 1.1.0, §65
     - Horizontes y unidades existentes
     - Reiterada en parte
     - U1 a U16 y E3 → I100-59; no iniciar E3 → I110-04a; lo nuevo es I110-65
   * - I110-71
     - 1.1.0, §71
     - Reconciliación (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I110-06, I110-07, I110-09, I110-10, I110-11a, I110-41, I110-66
   * - I110-72
     - 1.1.0, §72
     - Investigación (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I110-14, I110-15, I110-18, I110-20, I110-27 a I110-29, I110-35, I110-58
   * - I110-73
     - 1.1.0, §73
     - Metodología (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I110-17, I100-20, I110-31, I110-33, I110-42, I110-39, I110-40, I110-44, I110-54
   * - I110-74
     - 1.1.0, §74
     - Documentación (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I100-52, I100-53, I110-41, I110-47
   * - I110-80
     - 1.1.0, §80
     - Estado objetivo
     - Reiterada en parte
     - Cada componente del estado objetivo → su obligación; lo nuevo es I110-80
   * - I110-81
     - 1.1.0, §81
     - Directiva final
     - Reiterada en parte
     - Publicación → I110-75; pendientes → I110-66; lo nuevo es I110-81a e I110-81b
   * - I111-01
     - 1.1.1, §1
     - Objetivo principal
     - Sin obligación propia: contexto
     - Preservar la arquitectura existente y posponer la futura → I111-05a; continuidad → I111-06a
   * - I111-02
     - 1.1.1, §2
     - Objetivos específicos
     - Sin obligación propia: contexto
     - Los diecinueve objetivos se desarrollan en los §4 a §102
   * - I111-03
     - 1.1.1, §3
     - Principios obligatorios
     - Sin obligación propia: contexto
     - Principios orientadores; sus condiciones evaluables están en I111-08, I111-17, I111-51, I111-83, I110-35 e I111-75
   * - I111-04
     - 1.1.1, §4
     - Identidad del producto
     - Reiterada en parte
     - Minúsculas → I100-03a; convenciones → I100-03b; inglés y español técnico → I110-03a e I110-03b; lo nuevo es I111-04
   * - I111-30
     - 1.1.1, §30
     - Naturaleza del Provider
     - Reiterada
     - I110-26, cuya interpretación sustituye AC-04 desde la 1.2.0
   * - I111-56
     - 1.1.1, §56
     - Reconciliación de documentos existentes
     - Reiterada en parte
     - Los informes históricos no compiten con el estado vigente → I111-55; lo nuevo es I111-56
   * - I111-65
     - 1.1.1, §65
     - Contrato semántico
     - Reiterada con cambio de alcance
     - I110-39. Añade las condiciones de cambio y que una plantilla no cualifica un producto; los contratos de 24 campos (I120-68) y la regla del modelo, §21, los cubren
   * - I111-78
     - 1.1.1, §78
     - Contrato de veredictos
     - Reiterada
     - I110-51 e I110-52
   * - I111-80
     - 1.1.1, §80
     - Eficiencia de ejecución
     - Reiterada
     - I110-54
   * - I111-85
     - 1.1.1, §85
     - Alcance funcional
     - Reiterada
     - I110-41 e I100-04c
   * - I111-86
     - 1.1.1, §86
     - Modelo comercial
     - Reiterada
     - I100-25
   * - I111-87
     - 1.1.1, §87
     - Planificación
     - Reiterada en parte
     - E3, U1 a U16, horizontes y campaña → I100-59 e I110-65; lo nuevo es I111-87
   * - I111-91
     - 1.1.1, §91
     - Informe operativo
     - Reiterada en parte
     - No convertirlo en autoridad permanente → I111-56; lo nuevo es I111-91a (contenido del informe) e I111-91b (información vigente asentada en los productos de trabajo), separadas en la 1.2.1 porque tienen evidencia y estado distintos
   * - I111-92
     - 1.1.1, §92
     - Cobertura (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I111-16, I111-17, I111-19, I111-20, I111-23, I111-25, I110-35, I111-81
   * - I111-93
     - 1.1.1, §93
     - Gestión documental (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I111-51, I111-55, I111-56, I111-54, I111-57, I111-43, I111-47, I111-60, I111-63
   * - I111-94
     - 1.1.1, §94
     - Metodología (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I111-29, I110-39, I111-66, I111-67, I111-70, I110-41
   * - I111-95
     - 1.1.1, §95
     - Thyrox (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I111-31, I111-33, I111-34, I111-35, I111-81, I110-26
   * - I111-102
     - 1.1.1, §102
     - Directiva final
     - Reiterada en parte
     - Determinar si hay condiciones → I111-89a; continuidad por lotes → I111-14 e I111-16; publicar → I111-98; lo nuevo es I111-102
   * - I120-01
     - 1.2.0, §1
     - Objetivo principal
     - Sin obligación propia: contexto
     - Arquitectura pospuesta e implementación heredada → I120-05b
   * - I120-02
     - 1.2.0, §2
     - Objetivos específicos
     - Sin obligación propia: contexto
     - Los veinticinco objetivos se desarrollan en los §3 a §138
   * - I120-03
     - 1.2.0, §3
     - Principios obligatorios
     - Sin obligación propia: contexto
     - Principios orientadores, como los de la 1.1.1 (I111-03); sus condiciones evaluables están en otros apartados
   * - I120-04
     - 1.2.0, §4
     - Identidad del producto
     - Reiterada
     - I100-03a, I100-03b, I110-03a, I110-03b, I111-04
   * - I120-29
     - 1.2.0, §29
     - Problema identificado
     - Sin obligación propia: contexto
     - Diagnóstico de ``scripts/``; la separación se evalúa en I120-30 a I120-47
   * - I120-60
     - 1.2.0, §60
     - Identidad persistente
     - Reiterada
     - I111-51 e I111-87
   * - I120-61
     - 1.2.0, §61
     - Autoridades persistentes
     - Reiterada
     - I111-54 e I111-56
   * - I120-62
     - 1.2.0, §62
     - Registros históricos
     - Reiterada
     - I111-55
   * - I120-63
     - 1.2.0, §63
     - Gestión de configuración
     - Reiterada con cambio de alcance
     - I111-57 (ahora en la normativa de gestión de configuración). Añade el criterio de vigencia y que Git no sustituye la autoridad funcional, el control de vigencia ni la cualificación semántica; los cubre la misma normativa (§6 y su introducción)
   * - I120-64
     - 1.2.0, §64
     - Nomenclatura
     - Reiterada
     - I111-04 e I111-59
   * - I120-65
     - 1.2.0, §65
     - Metadatos
     - Reiterada con cambio de alcance
     - I111-58 e I110-70. Precisa el conjunto por familia documental y sustituye «condiciones de actualización» por condiciones de cambio y de retirada; la normativa de gestión de configuración (§7) los recoge por familia
   * - I120-75
     - 1.2.0, §75
     - Separación de plantillas
     - Reiterada
     - I111-47
   * - I120-98
     - 1.2.0, §98
     - Stop-on-error
     - Reiterada
     - I100-06b e I111-77
   * - I120-99
     - 1.2.0, §99
     - Controles de anulación
     - Reiterada
     - I111-79
   * - I120-103
     - 1.2.0, §103
     - Fuentes no disponibles
     - Reiterada
     - I110-20, I111-25 e I111-28
   * - I120-105
     - 1.2.0, §105
     - Contenido mínimo
     - Reiterada con cambio de alcance
     - I111-76; el registro de cierre de la 1.2.0 es I120-126. Precisa los quince campos del registro de cierre; los tiene el formato 2 de ``run_checks.py --record`` (:doc:`registro de ejecuciones, §3.1 </project-management/execution-register>`)
   * - I120-107
     - 1.2.0, §107
     - FFmpeg
     - Reiterada en parte
     - Sin binarios, Git LFS ni ``vendor/`` → I100-66 e I100-73; lo nuevo es I120-107
   * - I120-108
     - 1.2.0, §108
     - Alcance y capacidades
     - Reiterada
     - I100-24 e I110-41
   * - I120-109
     - 1.2.0, §109
     - Modelo comercial
     - Reiterada
     - I100-25
   * - I120-110
     - 1.2.0, §110
     - Planificación funcional
     - Reiterada
     - I100-59 e I110-65
   * - I120-111
     - 1.2.0, §111
     - Grupos de trabajo
     - Sin obligación propia: contexto
     - Organización del trabajo en grupos A a N; cada grupo se evalúa en sus apartados
   * - I120-112
     - 1.2.0, §112
     - Secuencia mínima
     - Reiterada en parte
     - Sin autorizaciones tras cada lote → I120-06b; lo nuevo es I120-112
   * - I120-113
     - 1.2.0, §113
     - Plan operativo histórico y futuro
     - Reiterada
     - I111-88 e I111-87
   * - I120-115
     - 1.2.0, §115
     - Preservación de autoridades
     - Reiterada
     - I111-08, I111-54 e I120-05h
   * - I120-116
     - 1.2.0, §116
     - Gestión Git (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I120-07, I120-12, I120-13, I120-14, I120-16, I120-11, I120-45, I120-17, I120-05f, I120-05g
   * - I120-117
     - 1.2.0, §117
     - Independencia (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I120-18, I120-05e, I120-22, I120-23, I120-21
   * - I120-118
     - 1.2.0, §118
     - Herramientas (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I120-32 a I120-35, I120-39, I120-46, I120-47, I120-52
   * - I120-119
     - 1.2.0, §119
     - Normativa (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I120-55, I120-56, I120-58, I120-59
   * - I120-120
     - 1.2.0, §120
     - Productos de trabajo (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I120-66, I120-68 a I120-71, I120-74
   * - I120-121
     - 1.2.0, §121
     - Obligaciones (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I120-77 a I120-81
   * - I120-122
     - 1.2.0, §122
     - Documentación (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I111-51, I111-57, I120-05h, I120-56, I120-87, I120-90, I120-93
   * - I120-124
     - 1.2.0, §124
     - Preservación del alcance (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I120-05b, I110-41, I100-04b, I120-05d, I120-05j
   * - I120-138
     - 1.2.0, §138
     - Directiva final
     - Reiterada en parte
     - Thyrox, referencias, herramientas y apartados → I120-05e, I120-19, I120-30 e I120-77; lo nuevo es I120-138a e I120-138b
   * - I121-01
     - 1.2.1, §1
     - Objetivo principal
     - Sin obligación propia: contexto
     - Lo pendiente de la 1.2.0 se evalúa en sus filas; restricciones → I121-11 e I121-12
   * - I121-02
     - 1.2.1, §2
     - Naturaleza de esta instrucción
     - Sin obligación propia: contexto
     - Sin autoridades nuevas → I121-12; no iniciar la 1.3.0 → I121-152b
   * - I121-03
     - 1.2.1, §3
     - Objetivos específicos
     - Sin obligación propia: contexto
     - Los veinticinco objetivos se desarrollan en los §6 a §152
   * - I121-04
     - 1.2.1, §4
     - Principios obligatorios
     - Sin obligación propia: contexto
     - Principios orientadores, como I111-03 e I120-03
   * - I121-05
     - 1.2.1, §5
     - Identidad del producto
     - Reiterada
     - I100-03a, I100-03b, I110-03a, I110-03b, I111-04
   * - I121-07
     - 1.2.1, §7
     - Responsabilidad del ejecutor principal
     - Reiterada
     - I121-122 (veredicto con evidencia) e I121-33 (cierre de agentes)
   * - I121-27
     - 1.2.1, §27
     - Roles
     - Sin obligación propia: contexto
     - Roles orientadores; asignación → I121-29; QA → I121-118
   * - I121-32
     - 1.2.1, §32
     - Verificación independiente
     - Reiterada
     - I121-118, I121-120 e I121-122
   * - I121-62
     - 1.2.1, §62
     - Obligación pendiente (RST)
     - Sin obligación propia: contexto
     - La brecha se evalúa en I121-63 a I121-76; condición de preparación → I121-76
   * - I121-123
     - 1.2.1, §123
     - Grupos de trabajo
     - Sin obligación propia: contexto
     - Cada grupo se evalúa en sus apartados
   * - I121-124
     - 1.2.1, §124
     - Secuencia de dependencias
     - Sin obligación propia: contexto
     - I121-26 e I121-28
   * - I121-126
     - 1.2.1, §126
     - Agentes (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I121-06a, I121-06b, I121-09, I121-29, I121-28, I121-118, I121-24, I121-23
   * - I121-127
     - 1.2.1, §127
     - Gestión documental (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I121-34, I121-36, I121-38, I121-39, I121-40
   * - I121-128
     - 1.2.1, §128
     - Productos de trabajo (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I121-42 a I121-49
   * - I121-129
     - 1.2.1, §129
     - Normativa (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I121-50 a I121-56
   * - I121-130
     - 1.2.1, §130
     - RST (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I121-63 a I121-76
   * - I121-131
     - 1.2.1, §131
     - Herramientas (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I121-77 a I121-83
   * - I121-132
     - 1.2.1, §132
     - Obligaciones (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I121-87 a I121-96, I121-120
   * - I121-133
     - 1.2.1, §133
     - Calidad (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I121-108, I121-111, I121-112, I121-114, I121-115
   * - I121-134
     - 1.2.1, §134
     - Alcance (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I121-11, I121-12, I121-31a, I121-31b
   * - I130-01
     - 1.3.0, §1
     - Objetivo principal
     - Sin obligación propia: contexto
     - La infraestructura al servicio del análisis → I130-03; no iniciar el análisis del negocio → I130-156
   * - I130-02
     - 1.3.0, §2
     - Objetivos específicos
     - Sin obligación propia: contexto
     - Los diecinueve objetivos se desarrollan en los §5 a §157; el 19 → I130-157a
   * - I130-04
     - 1.3.0, §4
     - Identidad y convenciones generales
     - Reiterada
     - I100-03a, I100-03b, I110-03a, I110-03b, I111-04
   * - I130-18
     - 1.3.0, §18
     - Carga progresiva
     - Reiterada con cambio de alcance
     - I130-17 (carga progresiva del contexto bajo demanda; misma evidencia)
   * - I130-20
     - 1.3.0, §20
     - Descubrimiento efectivo de herramientas
     - Reiterada con cambio de alcance
     - I130-16 (mecanismos existentes en la asignación) e I130-03 (comprobar un equivalente antes de implementar)
   * - I130-21
     - 1.3.0, §21
     - Ciclo de vida de agentes
     - Reiterada con cambio de alcance
     - I130-31 (operaciones del entorno sin desarrollarlas)
   * - I130-29
     - 1.3.0, §29
     - Replanificación ante fallos
     - Reiterada con cambio de alcance
     - I130-11 (replanificar sin repetir una estrategia que no funciona)
   * - I130-30
     - 1.3.0, §30
     - Condiciones de terminación
     - Reiterada con cambio de alcance
     - I130-08b (no finalizar con actividades ejecutables; distinguir terminaciones)
   * - I130-32
     - 1.3.0, §32
     - Configuración histórica
     - Reiterada con cambio de alcance
     - I130-33 (comprobar el estado real sin asumir los SHA históricos)
   * - I130-42
     - 1.3.0, §42
     - Recuperación eficiente
     - Reiterada con cambio de alcance
     - I130-41 (campos de cada referencia; sin clonar de nuevo)
   * - I130-101
     - 1.3.0, §101
     - Proporcionalidad
     - Reiterada con cambio de alcance
     - I130-03 (añade la revisión manual y la frecuencia y el riesgo como alternativas)
   * - I130-139
     - 1.3.0, §139
     - Organización documental (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I130-70, I130-58, I130-73, I130-75, I130-90, I130-87, I130-74
   * - I130-140
     - 1.3.0, §140
     - RST (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I130-80, I130-84, I130-35, I130-121, I130-90
   * - I130-141
     - 1.3.0, §141
     - Reutilización (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I130-36 a I130-41, I130-44 a I130-47
   * - I130-142
     - 1.3.0, §142
     - Agentes (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I130-09a, I130-09b, I130-16, I130-11, I130-13, I130-17, I130-25, I130-22, I130-128, I130-130, I130-115, I130-08b
   * - I130-143
     - 1.3.0, §143
     - Calidad (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I130-116, I130-124, I130-56, I130-121, I130-120, I130-127, I130-125, I130-126
   * - I130-144
     - 1.3.0, §144
     - Gestión (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I130-109, I130-104, I130-49, I130-08a, I130-157a, I130-07a, I130-110
   * - I130-145
     - 1.3.0, §145
     - Preservación del alcance (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I130-06, I130-52, I130-118, I130-44
   * - I140-01
     - 1.4.0, §1
     - Objetivo principal
     - Sin obligación propia: contexto
     - Visión como autoridad de dirección → I140-24 a I140-32; ehangor sigue en análisis → I140-06
   * - I140-03
     - 1.4.0, §3
     - Objetivos específicos
     - Sin obligación propia: contexto
     - Los treinta y cuatro objetivos se desarrollan en los §9 a §232
   * - I140-04
     - 1.4.0, §4
     - Principios rectores
     - Sin obligación propia: contexto
     - Se aplican en las obligaciones de cada parte; reutilización → I140-116; verificación antes de integrar → I140-166
   * - I140-05
     - 1.4.0, §5
     - Actividades autorizadas
     - Sin obligación propia: contexto
     - Agentes → I140-149a; FFmpeg → I140-141 a I140-147b; publicación → I140-181b
   * - I140-07
     - 1.4.0, §7
     - Identidad del producto
     - Reiterada
     - I100-03a, I100-03b, I110-03a, I110-03b, I111-04
   * - I140-18
     - 1.4.0, §18
     - BABOK: análisis de requisitos y definición del diseño
     - Reiterada con cambio de alcance
     - I140-13 (fundamentos recuperados para el nivel de negocio) e I140-06 (sin selección de soluciones técnicas)
   * - I140-19
     - 1.4.0, §19
     - UML en 24 horas y GRAPPLE
     - Reiterada con cambio de alcance
     - I140-13 (fundamentos) e I140-136 (diagramas de análisis antes que técnicos)
   * - I140-20
     - 1.4.0, §20
     - RUP
     - Reiterada con cambio de alcance
     - I140-13 (sin adopción mecánica) e I140-02 (sin documentos por catálogo)
   * - I140-21
     - 1.4.0, §21
     - BPM CBOK
     - Reiterada con cambio de alcance
     - I140-13 e I140-64 (niveles de proceso)
   * - I140-22
     - 1.4.0, §22
     - COSMIC
     - Reiterada con cambio de alcance
     - I140-13 (conocimiento preservado; ningún dimensionamiento)
   * - I140-29
     - 1.4.0, §29
     - Necesidad antes que solución
     - Reiterada con cambio de alcance
     - I140-28 (no confundir necesidades con abstracciones propuestas)
   * - I140-33
     - 1.4.0, §33
     - Criterios de aceptación de la visión
     - Sin obligación propia: criterio que reitera obligaciones
     - I140-25, I140-31 e I140-188 (la cualificación no se declara por modificar el archivo)
   * - I140-41
     - 1.4.0, §41
     - Fuentes de necesidades
     - Reiterada con cambio de alcance
     - I140-17 (fuentes primarias frente a inferencias; nada fabricado)
   * - I140-54
     - 1.4.0, §54
     - Contrato de stakeholder
     - Reiterada con cambio de alcance
     - I140-53
   * - I140-62
     - 1.4.0, §62
     - Diagramas de contexto
     - Reiterada con cambio de alcance
     - I140-58 e I140-136
   * - I140-66
     - 1.4.0, §66
     - Diagramas de actividades
     - Reiterada con cambio de alcance
     - I140-136
   * - I140-68
     - 1.4.0, §68
     - Naturaleza de una capacidad
     - Sin obligación propia: contexto
     - Definición aplicada en I140-69 e I140-70
   * - I140-73
     - 1.4.0, §73
     - Procesamiento local y modelos
     - Reiterada con cambio de alcance
     - I140-72
   * - I140-75
     - 1.4.0, §75
     - Objetivo del modelo conceptual
     - Sin obligación propia: contexto
     - I140-76 a I140-87
   * - I140-79
     - 1.4.0, §79
     - Ejemplos y contraejemplos de organización
     - Reiterada con cambio de alcance
     - I140-78
   * - I140-83
     - 1.4.0, §83
     - Cardinalidad
     - Reiterada con cambio de alcance
     - I140-82
   * - I140-86
     - 1.4.0, §86
     - Diagramas de clases conceptuales
     - Reiterada con cambio de alcance
     - I140-136
   * - I140-90
     - 1.4.0, §90
     - Correspondencia terminológica
     - Reiterada con cambio de alcance
     - I140-89
   * - I140-96
     - 1.4.0, §96
     - Diagramas de estados
     - Reiterada con cambio de alcance
     - I140-136
   * - I140-98
     - 1.4.0, §98
     - Diagramas de secuencia
     - Reiterada con cambio de alcance
     - I140-136
   * - I140-105
     - 1.4.0, §105
     - Contrato de BReq
     - Reiterada con cambio de alcance
     - I140-104
   * - I140-111
     - 1.4.0, §111
     - Naturaleza de la trazabilidad
     - Sin obligación propia: contexto
     - I140-112 e I140-114
   * - I140-113
     - 1.4.0, §113
     - Autoridad de las relaciones
     - Reiterada con cambio de alcance
     - I140-112
   * - I140-118
     - 1.4.0, §118
     - Condiciones de reutilización
     - Reiterada con cambio de alcance
     - I140-116
   * - I140-120
     - 1.4.0, §120
     - Aprovechamiento integral de referencias
     - Reiterada con cambio de alcance
     - I140-116
   * - I140-122
     - 1.4.0, §122
     - Investigación de pruebas de referencia
     - Reiterada con cambio de alcance
     - I140-117
   * - I140-123
     - 1.4.0, §123
     - Referencias disponibles
     - Reiterada con cambio de alcance
     - I140-121
   * - I140-124
     - 1.4.0, §124
     - Referencias para análisis del producto
     - Reiterada con cambio de alcance
     - I140-37
   * - I140-126
     - 1.4.0, §126
     - Inventario pendiente de Markdown
     - Reiterada con cambio de alcance
     - I140-127 e I140-128
   * - I140-129
     - 1.4.0, §129
     - Corpus documental activo
     - Reiterada con cambio de alcance
     - I140-125 e I140-128
   * - I140-138
     - 1.4.0, §138
     - Cualificación de diagramas
     - Reiterada con cambio de alcance
     - I140-137
   * - I140-140
     - 1.4.0, §140
     - Estado objetivo documental (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I140-125, I140-128, I140-130, I140-132, I140-137, I140-139, I140-186b
   * - I140-142
     - 1.4.0, §142
     - Autorización técnica de FFmpeg
     - Sin obligación propia: contexto
     - Autoriza I140-141 a I140-147b; preservación del contrato → I140-145
   * - I140-148
     - 1.4.0, §148
     - Criterio de aceptación de FFmpeg
     - Sin obligación propia: criterio que reitera obligaciones
     - I140-141, I140-144, I140-145, I140-146, I140-147a, I140-147b
   * - I140-152
     - 1.4.0, §152
     - Descomposición jerárquica
     - Reiterada con cambio de alcance
     - I140-151
   * - I140-154
     - 1.4.0, §154
     - Roles
     - Sin obligación propia: contexto
     - Roles orientadores; asignación → I140-155; verificación → I140-166
   * - I140-157
     - 1.4.0, §157
     - Descubrimiento de herramientas
     - Reiterada con cambio de alcance
     - I140-155 (mecanismos existentes en la asignación) e I140-117
   * - I140-159
     - 1.4.0, §159
     - Autoridad sobre la visión
     - Reiterada con cambio de alcance
     - I140-32
   * - I140-161
     - 1.4.0, §161
     - Puntos de recuperación
     - Reiterada con cambio de alcance
     - I140-160
   * - I140-164
     - 1.4.0, §164
     - Concurrencia y recursos
     - Reiterada con cambio de alcance
     - I140-162
   * - I140-165
     - 1.4.0, §165
     - Control de presupuesto
     - Reiterada con cambio de alcance
     - I140-160 (agotamiento sin pérdida de estado) e I140-218 (métricas disponibles)
   * - I140-167
     - 1.4.0, §167
     - Replanificación
     - Reiterada con cambio de alcance
     - I140-151
   * - I140-169
     - 1.4.0, §169
     - Evaluación de agentes
     - Reiterada con cambio de alcance
     - I140-170 (criterios en la coordinación de agentes) e I140-218
   * - I140-175
     - 1.4.0, §175
     - Proporcionalidad de herramientas
     - Reiterada con cambio de alcance
     - I140-117 e I140-02
   * - I140-183
     - 1.4.0, §183
     - Eliminación remota
     - Reiterada con cambio de alcance
     - I140-182
   * - I140-189
     - 1.4.0, §189
     - Preguntas de auditoría
     - Sin obligación propia: criterio que reitera obligaciones
     - I140-188
   * - I140-197
     - 1.4.0, §197
     - Grupos de trabajo
     - Sin obligación propia: contexto
     - Cada grupo se evalúa en sus apartados
   * - I140-198
     - 1.4.0, §198
     - Bloque inicial
     - Sin obligación propia: contexto
     - I140-09, I140-10 e I140-151
   * - I140-199
     - 1.4.0, §199
     - Bloque estratégico
     - Sin obligación propia: contexto
     - I140-153 e I140-24 a I140-32
   * - I140-200
     - 1.4.0, §200
     - Bloque concurrente de correcciones
     - Sin obligación propia: contexto
     - I140-162 e I140-158
   * - I140-201
     - 1.4.0, §201
     - Bloque de análisis del negocio
     - Sin obligación propia: contexto
     - I140-43 a I140-74
   * - I140-202
     - 1.4.0, §202
     - Bloque de dominio
     - Sin obligación propia: contexto
     - I140-76 a I140-97
   * - I140-203
     - 1.4.0, §203
     - Bloque de requisitos
     - Sin obligación propia: contexto
     - I140-99 a I140-115
   * - I140-204
     - 1.4.0, §204
     - Bloque de cualificación
     - Sin obligación propia: contexto
     - I140-186b, I140-188, I140-190, I140-191 e I140-194
   * - I140-205
     - 1.4.0, §205
     - Bloque de publicación
     - Sin obligación propia: contexto
     - I140-181b, I140-182, I140-179b e I140-180
   * - I140-206
     - 1.4.0, §206
     - Visión y análisis estratégico (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I140-24 a I140-32, I140-34 a I140-42, I140-108 e I140-78
   * - I140-207
     - 1.4.0, §207
     - Negocio (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I140-39, I140-40, I140-43 a I140-57, I140-63 a I140-72
   * - I140-208
     - 1.4.0, §208
     - Dominio (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I140-76 a I140-97 e I140-136
   * - I140-209
     - 1.4.0, §209
     - Requisitos (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I140-99 a I140-115 e I140-232a
   * - I140-210
     - 1.4.0, §210
     - Documentación (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I140-125, I140-127, I140-128, I140-130, I140-131 e I140-186b
   * - I140-211
     - 1.4.0, §211
     - Diagramas (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I140-132 a I140-139
   * - I140-212
     - 1.4.0, §212
     - FFmpeg (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I140-141 a I140-147b
   * - I140-213
     - 1.4.0, §213
     - Referencias (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I140-116, I140-117, I140-119, I140-121 e I140-37
   * - I140-214
     - 1.4.0, §214
     - Agentes (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I140-149a, I140-149b, I140-151, I140-153, I140-155, I140-156, I140-158, I140-160, I140-162, I140-166 e I140-168
   * - I140-215
     - 1.4.0, §215
     - Calidad y Git (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I140-186b, I140-188, I140-190, I140-193, I140-194, I140-195, I140-196, I140-181a, I140-181b e I140-182
   * - I140-216
     - 1.4.0, §216
     - Preservación del alcance (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I140-06, I140-49, I140-109, I140-147b e I140-119
   * - I140-217
     - 1.4.0, §217
     - Productos de trabajo esperados (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - Cada producto se evalúa en su obligación (I140-24 a I140-196); no exige 36 archivos
   * - I140-219
     - 1.4.0, §219
     - Métricas de documentación
     - Reiterada con cambio de alcance
     - I140-218
   * - I140-220
     - 1.4.0, §220
     - Métricas de agentes
     - Reiterada con cambio de alcance
     - I140-218
   * - I140-221
     - 1.4.0, §221
     - Métricas de reutilización
     - Reiterada con cambio de alcance
     - I140-218
   * - I140-222
     - 1.4.0, §222
     - Resultados de pruebas
     - Reiterada con cambio de alcance
     - I140-218
   * - I140-224
     - 1.4.0, §224
     - Análisis del negocio (respuesta)
     - Reiterada con cambio de alcance
     - I140-223
   * - I140-225
     - 1.4.0, §225
     - Modelo del dominio (respuesta)
     - Reiterada con cambio de alcance
     - I140-223
   * - I140-226
     - 1.4.0, §226
     - Requisitos y trazabilidad (respuesta)
     - Reiterada con cambio de alcance
     - I140-223
   * - I140-227
     - 1.4.0, §227
     - Correcciones técnicas (respuesta)
     - Reiterada con cambio de alcance
     - I140-223
   * - I140-228
     - 1.4.0, §228
     - Agentes y referencias (respuesta)
     - Reiterada con cambio de alcance
     - I140-223
   * - I140-229
     - 1.4.0, §229
     - Publicación y continuidad (respuesta)
     - Reiterada con cambio de alcance
     - I140-223
   * - I140-231
     - 1.4.0, §231
     - Estado objetivo (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I140-223 e I140-230 (sin declarar resultados sin evidencia)
   * - I140-233
     - 1.4.0, §233
     - Ejecución integral (criterio)
     - Sin obligación propia: criterio que reitera obligaciones
     - I140-24, I140-28, I140-116, I140-125, I140-132, I140-141, I140-149a, I140-181b, I140-232a e I140-232b
   * - I141-02
     - 1.4.1, §2
     - Objetivo general
     - Sin obligación propia: contexto
     - Los trece frentes se desarrollan en las Partes V a XIX (I141-23 a I141-110); orientación al producto → I141-01a; sin arquitectura técnica definitiva → I141-05; relación con las autoridades → I141-135
   * - I141-03
     - 1.4.1, §3
     - Objetivo persistente del producto
     - Sin obligación propia: contexto
     - Dirección del producto reconciliada en I141-33; la IA no es obligatoria para todas las actividades → I141-70
   * - I141-06
     - 1.4.1, §6
     - Terminología y convenciones
     - Reiterada con cambio de alcance
     - I100-03a, I100-03b, I110-03a e I110-03b (añade conservar los nombres propios de proyectos externos y distinguir significado, denominación, representación y responsabilidad, que se evalúan con la misma revisión terminológica)
   * - I141-25
     - 1.4.1, §25
     - Transcripción en VoiceBlueprintPro
     - Reiterada con cambio de alcance
     - I141-24 (aspecto de la investigación profunda de VoiceBlueprintPro, con su sección propia en el análisis)
   * - I141-26
     - 1.4.1, §26
     - Traducción en VoiceBlueprintPro
     - Reiterada con cambio de alcance
     - I141-24 (aspecto de la investigación profunda de VoiceBlueprintPro, con su sección propia en el análisis)
   * - I141-27
     - 1.4.1, §27
     - Subtítulos
     - Reiterada con cambio de alcance
     - I141-24 (aspecto de la investigación profunda de VoiceBlueprintPro, con su sección propia en el análisis)
   * - I141-28
     - 1.4.1, §28
     - Generación de voz
     - Reiterada con cambio de alcance
     - I141-24 (aspecto de la investigación profunda de VoiceBlueprintPro, con su sección propia en el análisis)
   * - I141-29
     - 1.4.1, §29
     - Doblaje
     - Reiterada con cambio de alcance
     - I141-24 (aspecto de la investigación profunda de VoiceBlueprintPro, con su sección propia en el análisis)
   * - I141-30
     - 1.4.1, §30
     - Organización, trabajos y persistencia
     - Reiterada con cambio de alcance
     - I141-24 (aspecto de la investigación profunda de VoiceBlueprintPro, con su sección propia en el análisis)
   * - I141-31
     - 1.4.1, §31
     - Inferencia y ejecución nativa
     - Reiterada con cambio de alcance
     - I141-24 (aspecto de la investigación profunda de VoiceBlueprintPro, con su sección propia en el análisis)
   * - I141-32
     - 1.4.1, §32
     - Resultado esperado de VoiceBlueprintPro
     - Sin obligación propia: criterio que reitera obligaciones
     - I141-23 e I141-24 (las trece preguntas se responden en el §19 del análisis de VoiceBlueprintPro)
   * - I141-37
     - 1.4.1, §37
     - Disposición de los candidatos funcionales
     - Reiterada con cambio de alcance
     - I141-36
   * - I141-41
     - 1.4.1, §41
     - Traducción destinada al doblaje
     - Reiterada con cambio de alcance
     - I141-40
   * - I141-50
     - 1.4.1, §50
     - Integración Python en Electron Cash
     - Reiterada con cambio de alcance
     - I141-49
   * - I141-68
     - 1.4.1, §68
     - Otras aplicaciones
     - Reiterada con cambio de alcance
     - I141-62 (profundidad proporcional para las demás referencias del inventario)
   * - I141-73
     - 1.4.1, §73
     - Evaluación de runtimes
     - Reiterada con cambio de alcance
     - I141-72
   * - I141-107
     - 1.4.1, §107
     - GPL, LGPL y AGPL
     - Reiterada con cambio de alcance
     - I141-106
   * - I141-113
     - 1.4.1, §113
     - Project y Collection
     - Reiterada con cambio de alcance
     - I141-112
   * - I141-114
     - 1.4.1, §114
     - Job, Execution y Attempt
     - Reiterada con cambio de alcance
     - I141-112
   * - I141-115
     - 1.4.1, §115
     - Workflow
     - Reiterada con cambio de alcance
     - I141-112
   * - I141-116
     - 1.4.1, §116
     - Productos y procedencia
     - Reiterada con cambio de alcance
     - I141-112
   * - I141-123
     - 1.4.1, §123
     - Preservación progresiva
     - Reiterada con cambio de alcance
     - I141-122
   * - I141-125
     - 1.4.1, §125
     - Continuidad no bloqueante
     - Reiterada en parte
     - No solicitar decisiones mientras existan investigaciones independientes → I141-15b; lo nuevo es I141-125
   * - I141-129
     - 1.4.1, §129
     - Autoridades documentales
     - Reiterada con cambio de alcance
     - I141-09
   * - I141-143
     - 1.4.1, §143
     - Verificación de alcance
     - Reiterada con cambio de alcance
     - I141-05 (sin funcionalidades, aplicaciones, repositorios, servicios de inferencia ni diseños definitivos) e I141-16a (sin runtimes como dependencias ni pesos o binarios en Git); se recomprueban en la configuración publicada (I141-145)
   * - I141-147
     - 1.4.1, §147
     - Métricas funcionales
     - Reiterada con cambio de alcance
     - I141-146
   * - I141-148
     - 1.4.1, §148
     - Métricas de dominio
     - Reiterada con cambio de alcance
     - I141-146
   * - I141-149
     - 1.4.1, §149
     - Métricas tecnológicas
     - Reiterada con cambio de alcance
     - I141-146
   * - I141-150
     - 1.4.1, §150
     - Métricas de agentes
     - Reiterada con cambio de alcance
     - I141-146
   * - I141-151
     - 1.4.1, §151
     - Métricas documentales
     - Reiterada con cambio de alcance
     - I141-146
   * - I141-152
     - 1.4.1, §152
     - Métricas de verificación
     - Reiterada con cambio de alcance
     - I141-146
   * - I141-153
     - 1.4.1, §153
     - Aceptación de recuperación
     - Sin obligación propia: criterio que reitera obligaciones
     - I141-07, I141-08b, I141-09, I141-11, I141-13 e I141-18
   * - I141-154
     - 1.4.1, §154
     - Aceptación de investigación funcional
     - Sin obligación propia: criterio que reitera obligaciones
     - I141-24, I141-34, I141-35, I141-36, I141-38, I141-39, I141-40, I141-42 e I141-44
   * - I141-155
     - 1.4.1, §155
     - Aceptación de investigación multiplataforma
     - Sin obligación propia: criterio que reitera obligaciones
     - I141-49, I141-52, I141-53, I141-54, I141-55 a I141-59 e I141-60
   * - I141-156
     - 1.4.1, §156
     - Aceptación de investigación de inteligencia artificial
     - Sin obligación propia: criterio que reitera obligaciones
     - I141-61 a I141-67, I141-71, I141-72, I141-74, I141-76, I141-80, I141-83, I141-87, I141-98 e I141-104
   * - I141-157
     - 1.4.1, §157
     - Aceptación de continuidad y recursos
     - Sin obligación propia: criterio que reitera obligaciones
     - I141-89, I141-90, I141-91, I141-92 a I141-96 e I141-97
   * - I141-158
     - 1.4.1, §158
     - Aceptación documental
     - Sin obligación propia: criterio que reitera obligaciones
     - I141-09, I141-17, I141-22, I141-130, I141-132, I141-134 e I141-135
   * - I141-159
     - 1.4.1, §159
     - Aceptación de alcance
     - Sin obligación propia: criterio que reitera obligaciones
     - I141-05, I141-136 e I141-162b
   * - I141-160
     - 1.4.1, §160
     - Aceptación de auditoría
     - Sin obligación propia: criterio que reitera obligaciones
     - I141-137 a I141-140 (los hallazgos corregibles se tratan antes de finalizar, I141-138)
   * - I141-161
     - 1.4.1, §161
     - Aceptación de publicación
     - Sin obligación propia: criterio que reitera obligaciones
     - I141-144c e I141-145 (la respuesta final no sustituye la evidencia de publicación)
   * - I141-163
     - 1.4.1, §163
     - Preguntas para el responsable del producto
     - Reiterada en parte
     - No convertir hallazgos en solicitudes de autorización ni detener actividades independientes → I141-15b; lo nuevo es I141-163
   * - I141-166
     - 1.4.1, §166
     - Prohibición de finalización prematura
     - Reiterada con cambio de alcance
     - I141-01b
   * - I142-02
     - 1.4.2, §2
     - Objetivo general
     - Sin obligación propia: contexto
     - Los catorce objetivos se desarrollan en las Partes IV a XXXII (I142-17 a I142-187a); sin implementación de la arquitectura técnica → I142-05
   * - I142-03
     - 1.4.2, §3
     - Dirección del producto
     - Sin obligación propia: contexto
     - Sin IA donde no hace falta → I142-04; las actividades del producto se contrastan en I142-85, I142-113, I142-126 e I142-133
   * - I142-15
     - 1.4.2, §15
     - Investigación diferencial
     - Reiterada con cambio de alcance
     - I142-01 (las ocho determinaciones por hallazgo se registran con la misma evidencia)
   * - I142-18
     - 1.4.2, §18
     - Organización del producto
     - Reiterada con cambio de alcance
     - I142-17 (aspecto de la investigación de OGAM, con su sección propia en el análisis)
   * - I142-19
     - 1.4.2, §19
     - Paquetes compartidos
     - Reiterada con cambio de alcance
     - I142-17 (aspecto de la investigación de OGAM, con su sección propia en el análisis)
   * - I142-20
     - 1.4.2, §20
     - Aplicación de escritorio
     - Reiterada con cambio de alcance
     - I142-17 (aspecto de la investigación de OGAM, con su sección propia en el análisis)
   * - I142-21
     - 1.4.2, §21
     - Construcción y dependencias privadas
     - Reiterada en parte
     - Investigación de la construcción y las dependencias privadas → I142-17; lo nuevo es I142-21
   * - I142-24
     - 1.4.2, §24
     - Políticas de residencia
     - Reiterada con cambio de alcance
     - I142-22 (aspecto de la residencia de OGAM, con su sección propia en el análisis)
   * - I142-25
     - 1.4.2, §25
     - Memory Budget
     - Reiterada con cambio de alcance
     - I142-22 (aspecto de la residencia de OGAM, con su sección propia en el análisis)
   * - I142-26
     - 1.4.2, §26
     - Clasificación de memoria
     - Reiterada con cambio de alcance
     - I142-22 (aspecto de la residencia de OGAM, con su sección propia en el análisis)
   * - I142-27
     - 1.4.2, §27
     - Memory Mapping y presión de memoria
     - Reiterada con cambio de alcance
     - I142-22 (aspecto de la residencia de OGAM, con su sección propia en el análisis)
   * - I142-28
     - 1.4.2, §28
     - Model Pinning y Model Eviction
     - Reiterada con cambio de alcance
     - I142-22 (aspecto de la residencia de OGAM, con su sección propia en el análisis)
   * - I142-29
     - 1.4.2, §29
     - Co-residency
     - Reiterada con cambio de alcance
     - I142-22 (aspecto de la residencia de OGAM, con su sección propia en el análisis)
   * - I142-30
     - 1.4.2, §30
     - Concurrencia y global FIFO lock
     - Reiterada con cambio de alcance
     - I142-22 (aspecto de la residencia de OGAM, con su sección propia en el análisis)
   * - I142-31
     - 1.4.2, §31
     - Memory Pressure
     - Reiterada con cambio de alcance
     - I142-22 (aspecto de la residencia de OGAM, con su sección propia en el análisis)
   * - I142-33
     - 1.4.2, §33
     - Hardware Acceleration Strategy
     - Reiterada con cambio de alcance
     - I142-32
   * - I142-34
     - 1.4.2, §34
     - Capas de compatibilidad
     - Reiterada con cambio de alcance
     - I142-32
   * - I142-35
     - 1.4.2, §35
     - NPU, Qualcomm Hexagon y QNN
     - Reiterada con cambio de alcance
     - I142-32
   * - I142-36
     - 1.4.2, §36
     - Engine Packs
     - Reiterada con cambio de alcance
     - I142-32
   * - I142-38
     - 1.4.2, §38
     - Catálogo Whisper
     - Reiterada con cambio de alcance
     - I142-37
   * - I142-39
     - 1.4.2, §39
     - Qwen3-ASR
     - Reiterada con cambio de alcance
     - I142-37
   * - I142-40
     - 1.4.2, §40
     - Fallback de ASR
     - Reiterada con cambio de alcance
     - I142-37
   * - I142-41
     - 1.4.2, §41
     - Native Lane y seguridad de contextos
     - Reiterada con cambio de alcance
     - I142-37
   * - I142-42
     - 1.4.2, §42
     - TTS Engine Interface
     - Reiterada con cambio de alcance
     - I142-37
   * - I142-43
     - 1.4.2, §43
     - Voz conversacional frente a audio persistente
     - Reiterada con cambio de alcance
     - I142-37
   * - I142-45
     - 1.4.2, §45
     - Embedding Lifecycle
     - Reiterada con cambio de alcance
     - I142-44
   * - I142-46
     - 1.4.2, §46
     - Reconstrucción de índices
     - Reiterada con cambio de alcance
     - I142-44
   * - I142-48
     - 1.4.2, §48
     - ModelDownloadService
     - Reiterada con cambio de alcance
     - I142-47
   * - I142-49
     - 1.4.2, §49
     - Model Artifact Group
     - Reiterada con cambio de alcance
     - I142-47
   * - I142-51
     - 1.4.2, §51
     - Artefactos incluidos en Git
     - Reiterada con cambio de alcance
     - I142-47
   * - I142-53
     - 1.4.2, §53
     - Separación conceptual
     - Reiterada con cambio de alcance
     - I142-52
   * - I142-54
     - 1.4.2, §54
     - Aplicabilidad al producto
     - Reiterada con cambio de alcance
     - I142-52
   * - I142-56
     - 1.4.2, §56
     - Pruebas prioritarias
     - Reiterada con cambio de alcance
     - I142-55
   * - I142-57
     - 1.4.2, §57
     - CI y desperdicios
     - Reiterada con cambio de alcance
     - I142-55
   * - I142-59
     - 1.4.2, §59
     - Organización de módulos
     - Reiterada con cambio de alcance
     - I142-58
   * - I142-60
     - 1.4.2, §60
     - Módulo smollm
     - Reiterada con cambio de alcance
     - I142-58
   * - I142-61
     - 1.4.2, §61
     - Separación de artefactos
     - Reiterada con cambio de alcance
     - I142-58
   * - I142-63
     - 1.4.2, §63
     - Responsabilidades de herramientas
     - Reiterada con cambio de alcance
     - I142-62
   * - I142-64
     - 1.4.2, §64
     - ABI e ISA
     - Reiterada con cambio de alcance
     - I142-62
   * - I142-65
     - 1.4.2, §65
     - Detección de instrucciones
     - Reiterada con cambio de alcance
     - I142-62
   * - I142-66
     - 1.4.2, §66
     - Variantes de bibliotecas
     - Reiterada con cambio de alcance
     - I142-62
   * - I142-67
     - 1.4.2, §67
     - Vulkan
     - Reiterada con cambio de alcance
     - I142-62
   * - I142-69
     - 1.4.2, §69
     - API de inferencia
     - Reiterada con cambio de alcance
     - I142-68
   * - I142-70
     - 1.4.2, §70
     - InferenceParams
     - Reiterada con cambio de alcance
     - I142-68
   * - I142-71
     - 1.4.2, §71
     - GGUFReader
     - Reiterada con cambio de alcance
     - I142-68
   * - I142-72
     - 1.4.2, §72
     - Memory Mapping y Memory Locking
     - Reiterada con cambio de alcance
     - I142-68
   * - I142-73
     - 1.4.2, §73
     - Seguridad del ciclo de vida
     - Reiterada con cambio de alcance
     - I142-68
   * - I142-74
     - 1.4.2, §74
     - Compatibilidad JNI
     - Reiterada con cambio de alcance
     - I142-68
   * - I142-76
     - 1.4.2, §76
     - Contrato HTTP
     - Reiterada con cambio de alcance
     - I142-75
   * - I142-77
     - 1.4.2, §77
     - Configuración del servidor
     - Reiterada con cambio de alcance
     - I142-75
   * - I142-79
     - 1.4.2, §79
     - Android Foreground Services
     - Reiterada con cambio de alcance
     - I142-75
   * - I142-80
     - 1.4.2, §80
     - El teléfono como proveedor de recursos
     - Reiterada con cambio de alcance
     - I142-75
   * - I142-78
     - 1.4.2, §78
     - Seguridad
     - Reiterada en parte
     - Investigación de la seguridad del servidor → I142-75; lo nuevo es I142-78
   * - I142-82
     - 1.4.2, §82
     - Dictado frente a transcripción multimedia
     - Reiterada con cambio de alcance
     - I142-81
   * - I142-84
     - 1.4.2, §84
     - Descarga y registro de modelos
     - Reiterada con cambio de alcance
     - I142-83
   * - I142-86
     - 1.4.2, §86
     - Aplicabilidad a actividades repetibles
     - Reiterada con cambio de alcance
     - I142-85 (sin motor de *workflows*: también I142-05)
   * - I142-89
     - 1.4.2, §89
     - Investigación de flags ARM
     - Reiterada con cambio de alcance
     - I142-88
   * - I142-90
     - 1.4.2, §90
     - Pruebas instrumentadas
     - Reiterada con cambio de alcance
     - I142-88
   * - I142-93
     - 1.4.2, §93
     - OGAM frente a SmolChat
     - Reiterada con cambio de alcance
     - I142-92
   * - I142-95
     - 1.4.2, §95
     - Separación de responsabilidades
     - Reiterada con cambio de alcance
     - I142-94
   * - I142-98
     - 1.4.2, §98
     - Criterio de cobertura
     - Reiterada con cambio de alcance
     - I142-97
   * - I142-101
     - 1.4.2, §101
     - Interpretación diferencial
     - Reiterada con cambio de alcance
     - I142-100
   * - I142-104
     - 1.4.2, §104
     - Métricas ASR
     - Reiterada con cambio de alcance
     - I142-103
   * - I142-105
     - 1.4.2, §105
     - Segmentación de contenido extenso
     - Reiterada con cambio de alcance
     - I142-103
   * - I142-109
     - 1.4.2, §109
     - Contenido técnico
     - Reiterada con cambio de alcance
     - I142-108
   * - I142-114
     - 1.4.2, §114
     - Alcance objetivo frente a secuencia de implementación
     - Reiterada con cambio de alcance
     - I142-113
   * - I142-115
     - 1.4.2, §115
     - Escenario de reproducción multilingüe
     - Reiterada con cambio de alcance
     - I142-113
   * - I142-117
     - 1.4.2, §117
     - Multiplexación y reproducción
     - Reiterada con cambio de alcance
     - I142-116
   * - I142-121
     - 1.4.2, §121
     - Interpretaciones que deben contrastarse
     - Reiterada con cambio de alcance
     - I142-120
   * - I142-128
     - 1.4.2, §128
     - Segment
     - Reiterada con cambio de alcance
     - I142-127
   * - I142-129
     - 1.4.2, §129
     - Revision
     - Reiterada con cambio de alcance
     - I142-127
   * - I142-130
     - 1.4.2, §130
     - Execution Target
     - Reiterada con cambio de alcance
     - I142-127
   * - I142-134
     - 1.4.2, §134
     - D141-01 — Consumo multilingüe
     - Reiterada con cambio de alcance
     - I142-133 (evaluación específica de cada decisión, con su bloque propio en el plan de continuidad, §15.1)
   * - I142-135
     - 1.4.2, §135
     - D141-02 — Subtítulos
     - Reiterada con cambio de alcance
     - I142-133 (evaluación específica de cada decisión, con su bloque propio en el plan de continuidad, §15.1)
   * - I142-136
     - 1.4.2, §136
     - D141-03 — Preservación del original
     - Reiterada con cambio de alcance
     - I142-133 (evaluación específica de cada decisión, con su bloque propio en el plan de continuidad, §15.1)
   * - I142-137
     - 1.4.2, §137
     - D141-04 — Motor único multiplataforma
     - Reiterada con cambio de alcance
     - I142-133 (evaluación específica de cada decisión, con su bloque propio en el plan de continuidad, §15.1)
   * - I142-138
     - 1.4.2, §138
     - D141-05 — Clonación de voz
     - Reiterada con cambio de alcance
     - I142-133 (evaluación específica de cada decisión, con su bloque propio en el plan de continuidad, §15.1)
   * - I142-139
     - 1.4.2, §139
     - D141-06 — Licencias de modelos
     - Reiterada con cambio de alcance
     - I142-133 (evaluación específica de cada decisión, con su bloque propio en el plan de continuidad, §15.1)
   * - I142-140
     - 1.4.2, §140
     - D141-07 — Corpus y cualificación
     - Reiterada con cambio de alcance
     - I142-133 (evaluación específica de cada decisión, con su bloque propio en el plan de continuidad, §15.1)
   * - I142-141
     - 1.4.2, §141
     - D141-08 — Modelo conceptual
     - Reiterada con cambio de alcance
     - I142-133 (evaluación específica de cada decisión, con su bloque propio en el plan de continuidad, §15.1)
   * - I142-142
     - 1.4.2, §142
     - D141-09 — Opal
     - Reiterada con cambio de alcance
     - I142-133 (evaluación específica de cada decisión, con su bloque propio en el plan de continuidad, §15.1)
   * - I142-147
     - 1.4.2, §147
     - Privacidad y seguridad
     - Reiterada en parte
     - No exponer servicios experimentales ni información del usuario → I142-78; lo nuevo es I142-147
   * - I142-154
     - 1.4.2, §154
     - Verificación de eficacia
     - Reiterada con cambio de alcance
     - I142-151b (recuento de regeneraciones necesarias y realizadas, autores, motivos, duplicados, conflictos y reincidencias)
   * - I142-159
     - 1.4.2, §159
     - Separación de responsabilidades
     - Reiterada con cambio de alcance
     - I142-155
   * - I142-164
     - 1.4.2, §164
     - Auditoría de SmolChat
     - Reiterada con cambio de alcance
     - I142-163
   * - I142-168
     - 1.4.2, §168
     - Auditoría de alcance
     - Reiterada con cambio de alcance
     - I142-05 (sin implementación anticipada; experimentos aislados del código de producto); se recomprueba en la configuración publicada (I142-173)
   * - I142-175
     - 1.4.2, §175
     - Métricas de cobertura
     - Reiterada con cambio de alcance
     - I142-174
   * - I142-176
     - 1.4.2, §176
     - Métricas experimentales
     - Reiterada con cambio de alcance
     - I142-174
   * - I142-177
     - 1.4.2, §177
     - Métricas de decisiones
     - Reiterada con cambio de alcance
     - I142-174
   * - I142-178
     - 1.4.2, §178
     - Métricas de coordinación
     - Reiterada con cambio de alcance
     - I142-174
   * - I142-179
     - 1.4.2, §179
     - Condición de aceptación: OGAM
     - Sin obligación propia: criterio que reitera obligaciones
     - I142-17, I142-22, I142-32, I142-37, I142-44, I142-47, I142-52, I142-55 e I142-144
   * - I142-180
     - 1.4.2, §180
     - Condición de aceptación: SmolChat
     - Sin obligación propia: criterio que reitera obligaciones
     - I142-58, I142-62, I142-68, I142-75, I142-81, I142-83, I142-88 e I142-144 (inspección, ejecución y cualificación diferenciadas: I142-16)
   * - I142-181
     - 1.4.2, §181
     - Condición de aceptación: recursos
     - Sin obligación propia: criterio que reitera obligaciones
     - I142-23, I142-96 e I142-97
   * - I142-182
     - 1.4.2, §182
     - Condición de aceptación: cualificación
     - Sin obligación propia: criterio que reitera obligaciones
     - I142-100, I142-102, I142-103, I142-106, I142-108 e I142-112
   * - I142-183
     - 1.4.2, §183
     - Condición de aceptación: producto
     - Sin obligación propia: criterio que reitera obligaciones
     - I142-85, I142-113, I142-116, I142-118, I142-119, I142-120, I142-126, I142-132 e I142-133
   * - I142-184
     - 1.4.2, §184
     - Condición de aceptación: coordinación
     - Sin obligación propia: criterio que reitera obligaciones
     - I142-151a e I142-151b (reincidencia: causa, corrección, nueva verificación y preservación del incumplimiento; sin cierre retrospectivo de I141-124b)
   * - I142-185
     - 1.4.2, §185
     - Condición de aceptación: alcance
     - Sin obligación propia: criterio que reitera obligaciones
     - I142-05, I142-99 e I142-187b
   * - I142-186
     - 1.4.2, §186
     - Condición de aceptación: publicación
     - Sin obligación propia: criterio que reitera obligaciones
     - I142-172c e I142-173 (la respuesta de cierre no sustituye a las autoridades persistentes)
   * - I142-189
     - 1.4.2, §189
     - Continuidad autónoma
     - Reiterada con cambio de alcance
     - I142-187a
   * - I142-192
     - 1.4.2, §192
     - Prohibición de finalización prematura
     - Reiterada con cambio de alcance
     - I142-06a
   * - I143-01
     - 1.4.3, §1
     - Objetivo principal
     - Sin obligación propia: contexto
     - Desarrollado en las Partes II a XXXII (I143-04 a I143-231); sin otro informe aislado → I143-192
   * - I143-02
     - 1.4.3, §2
     - Dirección del producto
     - Sin obligación propia: contexto
     - Población de análisis, no funcionalidad aprobada → I143-56; sin funcionalidad del producto → I143-04 e I143-08
   * - I143-03
     - 1.4.3, §3
     - Principio rector
     - Sin obligación propia: contexto
     - La implementación como realización histórica se evalúa en I143-126, I143-144 e I143-153
   * - I143-07
     - 1.4.3, §7
     - Actividades autorizadas
     - Sin obligación propia: contexto
     - Autorización; sus límites son I143-08 e I143-09
   * - I143-28
     - 1.4.3, §28
     - Organización interna
     - Reiterada con cambio de alcance
     - I143-24 (organización de la carpeta de actividad como referencia adaptable, coordinación de agentes, §19.1)
   * - I143-36
     - 1.4.3, §36
     - Tipos de memoria
     - Reiterada con cambio de alcance
     - I143-35 (coordinación de agentes, §11)
   * - I143-38
     - 1.4.3, §38
     - Carga progresiva
     - Reiterada con cambio de alcance
     - I143-37 (coordinación de agentes, §12; ``.agents/README.md``)
   * - I143-39
     - 1.4.3, §39
     - Contexto frente a memoria persistente
     - Reiterada con cambio de alcance
     - I143-37 (coordinación de agentes, §12)
   * - I143-41
     - 1.4.3, §41
     - Planificación persistente
     - Reiterada con cambio de alcance
     - I143-40 (coordinación de agentes, §13)
   * - I143-43
     - 1.4.3, §43
     - Evaluación de agentes
     - Reiterada con cambio de alcance
     - I143-42 (coordinación de agentes, §14)
   * - I143-48
     - 1.4.3, §48
     - Evaluación diferencial
     - Reiterada con cambio de alcance
     - I143-46 (criterios 1 a 12 en el análisis de Thyrox, §17.2 y §17.3)
   * - I143-49
     - 1.4.3, §49
     - Disposiciones de reutilización
     - Reiterada con cambio de alcance
     - I143-46 (análisis de Thyrox, §17.4)
   * - I143-51
     - 1.4.3, §51
     - Proporcionalidad
     - Reiterada con cambio de alcance
     - I143-46 (análisis de Thyrox, §17.8)
   * - I143-59
     - 1.4.3, §59
     - Organización inicial
     - Reiterada con cambio de alcance
     - I143-58 (catorce archivos de ``.agents/roles/``; Backend como ``core-engineering.md``)
   * - I143-61
     - 1.4.3, §61
     - Coordinator
     - Reiterada con cambio de alcance
     - I143-60 (restricciones específicas en cada contrato y en la coordinación de agentes, §16)
   * - I143-62
     - 1.4.3, §62
     - Business Analysis
     - Reiterada con cambio de alcance
     - I143-60 (restricciones específicas en cada contrato y en la coordinación de agentes, §16)
   * - I143-63
     - 1.4.3, §63
     - Domain Analysis
     - Reiterada con cambio de alcance
     - I143-60 (restricciones específicas en cada contrato y en la coordinación de agentes, §16)
   * - I143-64
     - 1.4.3, §64
     - Requirements
     - Reiterada con cambio de alcance
     - I143-60 (restricciones específicas en cada contrato y en la coordinación de agentes, §16)
   * - I143-65
     - 1.4.3, §65
     - UI/UX
     - Reiterada con cambio de alcance
     - I143-60 (restricciones específicas en cada contrato y en la coordinación de agentes, §16)
   * - I143-66
     - 1.4.3, §66
     - Backend
     - Reiterada con cambio de alcance
     - I143-60 (restricciones específicas en cada contrato y en la coordinación de agentes, §16)
   * - I143-67
     - 1.4.3, §67
     - Architecture
     - Reiterada con cambio de alcance
     - I143-60 (restricciones específicas en cada contrato y en la coordinación de agentes, §16)
   * - I143-68
     - 1.4.3, §68
     - QA
     - Reiterada con cambio de alcance
     - I143-60 (restricciones específicas en cada contrato y en la coordinación de agentes, §16)
   * - I143-69
     - 1.4.3, §69
     - DevOps
     - Reiterada con cambio de alcance
     - I143-60 (restricciones específicas en cada contrato y en la coordinación de agentes, §16)
   * - I143-70
     - 1.4.3, §70
     - Research y Knowledge Management
     - Reiterada con cambio de alcance
     - I143-60 (restricciones específicas en cada contrato y en la coordinación de agentes, §16)
   * - I143-71
     - 1.4.3, §71
     - Security, AI/ML y Multimedia
     - Reiterada con cambio de alcance
     - I143-60 (restricciones específicas en cada contrato y en la coordinación de agentes, §16)
   * - I143-72
     - 1.4.3, §72
     - Activación por iteración
     - Reiterada con cambio de alcance
     - I143-58 (columna «Activación» de la coordinación de agentes, §16)
   * - I143-73
     - 1.4.3, §73
     - Skill frente a Agent Role
     - Reiterada con cambio de alcance
     - I143-74 (coordinación de agentes, §17)
   * - I143-75
     - 1.4.3, §75
     - Organización de Skills
     - Reiterada con cambio de alcance
     - I143-74 (seis secciones por ``SKILL.md``; consulta sin descubrimiento automático)
   * - I143-77
     - 1.4.3, §77
     - Identidades
     - Reiterada con cambio de alcance
     - I143-76 (coordinación de agentes, §18; ``.agents/context/assignment-template.md``)
   * - I143-95
     - 1.4.3, §95
     - Arquitectura durante Elaboration
     - Reiterada con cambio de alcance
     - I143-94 (caso de desarrollo, §1.1; ADR-0041)
   * - I143-100
     - 1.4.3, §100
     - Hora 1 — Introducción a UML
     - Reiterada con cambio de alcance
     - I143-99 (integración de marcos, §17.3; §17.5)
   * - I143-101
     - 1.4.3, §101
     - Hora 2 — Orientación a objetos
     - Reiterada con cambio de alcance
     - I143-99 (integración de marcos, §17.3; modelo conceptual, §12.3)
   * - I143-102
     - 1.4.3, §102
     - Hora 3 — Conceptos y responsabilidades
     - Reiterada con cambio de alcance
     - I143-99 (integración de marcos, §17.3)
   * - I143-103
     - 1.4.3, §103
     - Hora 4 — Relaciones
     - Reiterada con cambio de alcance
     - I143-99 (integración de marcos, §17.3)
   * - I143-104
     - 1.4.3, §104
     - Hora 5 — Agregación, composición e interfaces
     - Reiterada con cambio de alcance
     - I143-99 (integración de marcos, §17.3; modelo conceptual, §12.4)
   * - I143-105
     - 1.4.3, §105
     - Hora 6 — Casos de uso
     - Reiterada con cambio de alcance
     - I143-99 (integración de marcos, §17.3)
   * - I143-106
     - 1.4.3, §106
     - Hora 7 — Límites y actores
     - Reiterada con cambio de alcance
     - I143-99 (integración de marcos, §17.3; actores y contexto del sistema)
   * - I143-107
     - 1.4.3, §107
     - Hora 8 — Estados
     - Reiterada con cambio de alcance
     - I143-99 (integración de marcos, §17.3; modelo conceptual, §12.9)
   * - I143-108
     - 1.4.3, §108
     - Hora 9 — Secuencias
     - Reiterada con cambio de alcance
     - I143-99 (integración de marcos, §17.3)
   * - I143-109
     - 1.4.3, §109
     - Hora 10 — Colaboraciones
     - Reiterada con cambio de alcance
     - I143-99 (integración de marcos, §17.3)
   * - I143-110
     - 1.4.3, §110
     - Hora 11 — Actividades
     - Reiterada con cambio de alcance
     - I143-99 (integración de marcos, §17.3)
   * - I143-111
     - 1.4.3, §111
     - Hora 12 — Componentes
     - Reiterada con cambio de alcance
     - I143-99 (integración de marcos, §17.3)
   * - I143-112
     - 1.4.3, §112
     - Hora 13 — Distribución
     - Reiterada con cambio de alcance
     - I143-99 (integración de marcos, §17.3)
   * - I143-113
     - 1.4.3, §113
     - Hora 14 — Organización de modelos
     - Reiterada con cambio de alcance
     - I143-99 (integración de marcos, §17.3)
   * - I143-114
     - 1.4.3, §114
     - Hora 15 — GRAPPLE
     - Reiterada con cambio de alcance
     - I143-99 (integración de marcos, §17.3; GRAPPLE, §2.1)
   * - I143-115
     - 1.4.3, §115
     - Hora 16 — Procesos del negocio
     - Reiterada con cambio de alcance
     - I143-99 (integración de marcos, §17.3; procesos)
   * - I143-116
     - 1.4.3, §116
     - Hora 17 — Análisis del dominio
     - Reiterada con cambio de alcance
     - I143-99 (integración de marcos, §17.3)
   * - I143-117
     - 1.4.3, §117
     - Hora 18 — Necesidades del sistema
     - Reiterada con cambio de alcance
     - I143-99 (integración de marcos, §17.3)
   * - I143-118
     - 1.4.3, §118
     - Hora 19 — Análisis de casos de uso
     - Reiterada con cambio de alcance
     - I143-99 (integración de marcos, §17.3)
   * - I143-119
     - 1.4.3, §119
     - Hora 20 — Interacciones y estados
     - Reiterada con cambio de alcance
     - I143-99 (integración de marcos, §17.3)
   * - I143-120
     - 1.4.3, §120
     - Hora 21 — Interfaces y distribución
     - Reiterada con cambio de alcance
     - I143-99 (integración de marcos, §17.3)
   * - I143-121
     - 1.4.3, §121
     - Hora 22 — Patrones de diseño
     - Reiterada con cambio de alcance
     - I143-99 (integración de marcos, §17.3)
   * - I143-122
     - 1.4.3, §122
     - Hora 23 — Sistemas incrustados
     - Reiterada con cambio de alcance
     - I143-99 (integración de marcos, §17.3)
   * - I143-123
     - 1.4.3, §123
     - Hora 24 — Negocio, interfaces y conocimiento
     - Reiterada con cambio de alcance
     - I143-99 (integración de marcos, §17.3)
   * - I143-127
     - 1.4.3, §127
     - Ingeniería directa
     - Reiterada con cambio de alcance
     - I143-126 (investigación externa, §14)
   * - I143-128
     - 1.4.3, §128
     - Ejemplo de adquisición
     - Reiterada con cambio de alcance
     - I143-125 (modelo de productos de trabajo, §28.2)
   * - I143-129
     - 1.4.3, §129
     - Ejemplo de transcripción
     - Reiterada con cambio de alcance
     - I143-125 (modelo de productos de trabajo, §28.2)
   * - I143-130
     - 1.4.3, §130
     - Ejemplo de traducción
     - Reiterada con cambio de alcance
     - I143-125 (modelo de productos de trabajo, §28.2)
   * - I143-131
     - 1.4.3, §131
     - Ejemplo de persistencia
     - Reiterada con cambio de alcance
     - I143-125 (modelo de productos de trabajo, §28.2)
   * - I143-132
     - 1.4.3, §132
     - Ejemplo de concurrencia
     - Reiterada con cambio de alcance
     - I143-125 (modelo de productos de trabajo, §28.2)
   * - I143-134
     - 1.4.3, §134
     - Alcance de la convención
     - Reiterada con cambio de alcance
     - I143-133 (todo ``doc/``, sin nombres con prefijo ordinal)
   * - I143-137
     - 1.4.3, §137
     - Orden de navegación
     - Reiterada con cambio de alcance
     - I143-133 (regla N5: el orden lo da el ``toctree``)
   * - I143-143
     - 1.4.3, §143
     - Clasificación existente
     - Reiterada con cambio de alcance
     - I143-142 (clasificación de la arquitectura, §5)
   * - I143-145
     - 1.4.3, §145
     - Decisiones prioritarias
     - Reiterada con cambio de alcance
     - I143-144 (los catorce ADR prioritarios dentro de la población de 41)
   * - I143-146
     - 1.4.3, §146
     - ADR-0001 y decisiones derivadas
     - Reiterada con cambio de alcance
     - I143-144 (fichas de ``adr-audit.md``)
   * - I143-147
     - 1.4.3, §147
     - ADR-0016 y ADR-0017
     - Reiterada con cambio de alcance
     - I143-144 (fichas de ``adr-audit.md``)
   * - I143-148
     - 1.4.3, §148
     - ADR-0032
     - Reiterada con cambio de alcance
     - I143-144 (fichas de ``adr-audit.md``; decisión reservada R-A1 en I143-152)
   * - I143-149
     - 1.4.3, §149
     - ADR-0034
     - Reiterada con cambio de alcance
     - I143-144 (fichas de ``adr-audit.md``; decisión reservada R-A2 en I143-152)
   * - I143-150
     - 1.4.3, §150
     - ADR-0035
     - Reiterada con cambio de alcance
     - I143-144 (fichas de ``adr-audit.md``)
   * - I143-151
     - 1.4.3, §151
     - Disposición de decisiones
     - Reiterada con cambio de alcance
     - I143-144 (criterio de disposición del índice de decisiones)
   * - I143-154
     - 1.4.3, §154
     - Poblaciones prioritarias
     - Reiterada con cambio de alcance
     - I143-153 (inventario de mecanismos, §16.1)
   * - I143-155
     - 1.4.3, §155
     - Disposiciones de implementación
     - Reiterada con cambio de alcance
     - I143-153 (inventario de mecanismos, §16)
   * - I143-167
     - 1.4.3, §167
     - Requisitos condicionados por tecnología
     - Reiterada con cambio de alcance
     - I143-165 (clasificación de requisitos, §6.2)
   * - I143-172
     - 1.4.3, §172
     - Capacidades por plataforma
     - Reiterada con cambio de alcance
     - I143-170 (organización multiplataforma, §17.3)
   * - I143-176
     - 1.4.3, §176
     - OGAM
     - Reiterada con cambio de alcance
     - I143-175 (trazabilidad, §14.2, fila del §176)
   * - I143-177
     - 1.4.3, §177
     - Model Residency
     - Reiterada con cambio de alcance
     - I143-175 (trazabilidad, §14.2, fila del §177)
   * - I143-178
     - 1.4.3, §178
     - Model Routing y sustitución
     - Reiterada con cambio de alcance
     - I143-175 (trazabilidad, §14.2, fila del §178)
   * - I143-179
     - 1.4.3, §179
     - SmolChat-Android
     - Reiterada con cambio de alcance
     - I143-175 (trazabilidad, §14.2, fila del §179)
   * - I143-180
     - 1.4.3, §180
     - Procesamiento de voz
     - Reiterada con cambio de alcance
     - I143-175 (trazabilidad, §14.2, fila del §180)
   * - I143-181
     - 1.4.3, §181
     - Experimentos ASR
     - Reiterada con cambio de alcance
     - I143-175 (trazabilidad, §14.2, fila del §181)
   * - I143-182
     - 1.4.3, §182
     - Búsqueda y recuperación
     - Reiterada con cambio de alcance
     - I143-175 (trazabilidad, §14.2, fila del §182)
   * - I143-183
     - 1.4.3, §183
     - Model2Vec
     - Reiterada con cambio de alcance
     - I143-175 (trazabilidad, §14.2, fila del §183)
   * - I143-184
     - 1.4.3, §184
     - Reproducción multilingüe
     - Reiterada con cambio de alcance
     - I143-175 (trazabilidad, §14.2, fila del §184)
   * - I143-185
     - 1.4.3, §185
     - Preservación del original
     - Reiterada con cambio de alcance
     - I143-175 (trazabilidad, §14.2, fila del §185)
   * - I143-187
     - 1.4.3, §187
     - Orientaciones de evaluación
     - Reiterada con cambio de alcance
     - I143-186 (plan de continuidad, §16.1, columna «Orientación (§187)»)
   * - I143-188
     - 1.4.3, §188
     - Generación y clonación de voz
     - Reiterada con cambio de alcance
     - I143-186 (plan de continuidad, §16.1, D141-05)
   * - I143-189
     - 1.4.3, §189
     - Cualificación de modelos
     - Reiterada con cambio de alcance
     - I143-186 (plan de continuidad, §16.1, D141-07)
   * - I143-190
     - 1.4.3, §190
     - Traducción técnica
     - Reiterada con cambio de alcance
     - I143-186 (plan de continuidad, §16.1)
   * - I143-208
     - 1.4.3, §208
     - Denominadores
     - Reiterada con cambio de alcance
     - I143-207
   * - I143-209
     - 1.4.3, §209
     - Métricas finales reales
     - Reiterada con cambio de alcance
     - I143-207
   * - I143-215
     - 1.4.3, §215
     - Preservación
     - Sin obligación propia: criterio que reitera obligaciones
     - I143-14a, I143-15, I143-17, I143-18, I143-19 e I143-205
   * - I143-216
     - 1.4.3, §216
     - Agent Workspace
     - Sin obligación propia: criterio que reitera obligaciones
     - I143-22, I143-23, I143-31, I143-26, I143-17 e I143-205
   * - I143-217
     - 1.4.3, §217
     - Agent Roles y Skills
     - Sin obligación propia: criterio que reitera obligaciones
     - I143-58, I143-60, I143-57, I143-74, I143-37, I143-78 e I143-196
   * - I143-218
     - 1.4.3, §218
     - Reutilización de Thyrox
     - Sin obligación propia: criterio que reitera obligaciones
     - I143-46, I143-47, I143-50 e I143-44
   * - I143-219
     - 1.4.3, §219
     - Metodología
     - Sin obligación propia: criterio que reitera obligaciones
     - I143-93, I143-97, I143-94, I143-99, I143-53, I143-05 e I143-125
   * - I143-220
     - 1.4.3, §220
     - Documentación
     - Sin obligación propia: criterio que reitera obligaciones
     - I143-133, I143-135, I143-136, I143-138, I143-139 e I143-213
   * - I143-221
     - 1.4.3, §221
     - Arquitectura
     - Sin obligación propia: criterio que reitera obligaciones
     - I143-144, I143-142, I143-152 e I143-08
   * - I143-222
     - 1.4.3, §222
     - Dominio y requisitos
     - Sin obligación propia: criterio que reitera obligaciones
     - I143-163, I143-165, I143-168, I143-169 e I143-186
   * - I143-223
     - 1.4.3, §223
     - Coordinación
     - Sin obligación propia: criterio que reitera obligaciones
     - I143-81, I143-80, I143-82, I143-90, I143-91 e I143-196 a I143-199
   * - I143-224
     - 1.4.3, §224
     - Producto existente
     - Sin obligación propia: criterio que reitera obligaciones
     - I143-09, I143-156 e I143-08
   * - I143-225
     - 1.4.3, §225
     - Condición integral
     - Reiterada con cambio de alcance
     - I143-231 (cada responsabilidad con su evidencia, sin porcentaje)
   * - I143-228
     - 1.4.3, §228
     - Recuperación por otra sesión
     - Reiterada con cambio de alcance
     - I143-203
   * - I143-232
     - 1.4.3, §232
     - Condición final de la instrucción
     - Sin obligación propia: criterio que reitera obligaciones
     - I143-06a, I143-212, I143-213, I143-214 e I143-231

.. _project-management-compliance-matrix-42-cambios-autorizados:

4.2 Cambios autorizados
~~~~~~~~~~~~~~~~~~~~~~~

Un registro por cambio autorizado de una instrucción (1.2.1, §9 y §10; definiciones y reglas en el §1). La obligación afectada conserva su texto, su procedencia y su veredicto, y cita el cambio; el verificador comprueba que el cambio exista, que cada obligación afectada lo cite y que el veredicto no contradiga un cambio que cubre su ejecución.

.. compliance-changes:start

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Tipo
     - Afecta
     - Procedencia
     - Autoridad
     - Alcance
     - Desde
     - Hasta
     - Evidencia
   * - AC-01
     - Excepción
     - I120-05a
     - Orden del Responsable en su mensaje de encargo de la 1.2.0, después de la restricción del §5. Declarada en el informe retirado de la 1.2.0, cabecera (``git show 2a7e964:docs/source/project-management/succession/report-1-2-0.md``) y en el :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.2.0 (Decisiones); reconocida por la 1.2.1, §3 (objetivo 4) y §9
     - El Responsable
     - Utilización de agentes por el ejecutor en el trabajo de ehangor durante la 1.2.0; no amplía el alcance de esa instrucción
     - 1.2.0
     - 1.2.0
     - 1.2.1, §9: «La utilización de agentes durante la instrucción 1.2.0 fue autorizada expresamente por el Responsable después de la restricción original»; :ref:`coordinación de agentes, §1 <project-management-agent-coordination-1-autorizacion>`
   * - AC-02
     - Sustitución
     - I100-05g, I110-04i, I111-05h, I120-05a
     - 1.2.1, §6; confirmada por la 1.3.0, §5 y §9, por la 1.4.0, §5 y §149, por la 1.4.1, §120, por la 1.4.2, §148, y por la 1.4.3, §79
     - El Responsable
     - Exclusivamente VM-a753 y el trabajo autorizado de ehangor (investigación, análisis, herramientas de ingeniería, pruebas y auditoría); no amplía el alcance, no autoriza E3 ni la arquitectura técnica futura y no se extiende a otras VM, otros proyectos ni a las restricciones de Kaupamex o Thyrox
     - 1.2.1
     - —
     - 1.2.1, §6: «Esta autorización sustituye, exclusivamente para VM-a753, las restricciones anteriores que prohibían el uso de subagentes»; procedimiento en la :doc:`coordinación de agentes </project-management/agent-coordination>`. Las restricciones afectadas regían su propia ejecución, anterior a la 1.2.1: sus veredictos se conservan
   * - AC-03
     - Modificación
     - I100-33
     - 1.1.0, §44; 1.1.1, §71; 1.2.0, §5; 1.2.1, §11; 1.4.0, §6 y §109
     - El Responsable
     - Aplaza la corrección del catálogo de FR (reconciliación semántica masiva de los 133 FR preliminares); no cambia la obligación de derivar FR verificables ni su veredicto
     - 1.1.0
     - —
     - «No iniciar todavía la reconciliación masiva de todos los requisitos» (1.1.0, §44); «No iniciar todavía la reconciliación masiva de los 133 FR preliminares» (1.1.1, §71); «No iniciar la reconciliación semántica masiva del catálogo de requisitos funcionales» (1.2.0, §5); «No iniciar la reconciliación semántica masiva de los FR» (1.2.1, §11)
   * - AC-04
     - Sustitución
     - I110-26, I110-30
     - 1.2.0, §18; confirmada por la 1.2.1, §83; reiterada por la 1.4.0, §119, por la 1.4.1, §109, por la 1.4.2, §146, y por la 1.4.3, §44
     - El Responsable
     - Thyrox es referencia de conocimiento e implementación y no Provider de ehangor: deja sin efecto la relación Provider–Consumer que la 1.1.0 (§26 y §30) pedía investigar y contratar
     - 1.2.0
     - —
     - «Esta decisión sustituye cualquier interpretación anterior que planteara una relación Provider–Consumer» (1.2.0, §18); «Thyrox no es Provider de ehangor» (1.2.1, §83); autoridades corregidas preservando la historia (I120-18). Los veredictos de la 1.1.0 se conservan
   * - AC-05
     - Sustitución
     - I121-85
     - 1.3.0, §38; también §36, §39 y §45; extendida por la 1.4.0, §116 a §121, a todas las referencias
     - El Responsable
     - Disposición de reutilización: se autoriza copiar, trasladar, adaptar e incorporar material propio o con derechos del Responsable (Thyrox incluido) sin usar ``UNLICENSED`` como impedimento; los componentes de terceros conservan sus condiciones. No convierte a Thyrox en Provider (AC-04 sigue)
     - 1.3.0
     - —
     - «La identificación de un repositorio propio como ``UNLICENSED`` no deberá utilizarse como impedimento automático para aprovechar sus implementaciones autorizadas» (1.3.0, §38); disposición vigente en el estándar de referencias, RF11 (``a1dc9f7``) y fecha de la restricción sustituida (``74fa45a``). La restricción regía la 1.2.1: su veredicto se conserva
   * - AC-06
     - Sustitución
     - I120-05j
     - 1.3.0, §5 y §50
     - El Responsable
     - Reorganización física a ``doc/`` y transición controlada a RST, por lotes verificables y con traslado y conversión separados (§76); no autoriza la reconciliación masiva de FR, que sigue excluida (§6 y §52)
     - 1.3.0
     - —
     - «La reorganización física y la transición controlada a RST quedan expresamente autorizadas» (1.3.0, §50). Las condiciones con «todavía» o «sin migración general» de I111-61, I120-92 e I120-93 regían su propia ejecución y no se registran como cambiadas. El veredicto de la 1.2.0 se conserva
   * - AC-07
     - Sustitución
     - I130-92
     - 1.4.0, §132 y §139
     - El Responsable
     - PlantUML como única herramienta de diagramas de la documentación activa: deja sin efecto la conservación de Mermaid como alternativa (DN-08; I130-92). Los diagramas existentes se reconcilian y sustituyen preservando su significado; no autoriza arquitectura futura (§134)
     - 1.4.0
     - —
     - «Esta disposición sustituye la autorización anterior que permitía conservar Mermaid como alternativa dentro de la documentación activa» (1.4.0, §132); ejecutada en ``426c4f1`` a ``710a983`` y ``261d966`` (estrategia documental, §24). El veredicto de la 1.3.0 se conserva
   * - AC-08
     - Modificación
     - I100-49, I130-80
     - 1.4.0, §125, §128, §129 y §130
     - El Responsable
     - RST como único formato de la documentación canónica activa: ningún Markdown activo en ``doc/``, propio ni de terceros; el material original de referencia se conserva fuera del corpus activo y MyST sale de la construcción. Complementa la transición de la 1.3.0 (§125) y no exige convertir material original (§128)
     - 1.4.0
     - —
     - «Se establece reStructuredText como único formato de la documentación canónica activa» y «No deberán permanecer documentos Markdown propios activos dentro de ``doc/``» (1.4.0, §125); «Elimina MyST de la construcción documental activa» (§130); ejecutada en ``ad28525``, ``d4e61aa`` y ``0eed0f5`` (ADR-0040). Los veredictos de la 1.0.0 y la 1.3.0 se conservan

.. compliance-changes:end

Las restricciones de subagentes de la 1.0.0, la 1.1.0 y la 1.1.1 no tienen excepción: la autorización llegó con la 1.2.0. Siguen ``NOT_VERIFIED`` (conducta sin rastro) con su indicio, y AC-02 las registra como sustituidas solo desde la 1.2.1. AC-05 y AC-06 empiezan en la 1.3.0: las obligaciones que afectan figuran como «cambiada después de su ejecución» y conservan su veredicto. AC-07 y AC-08 empiezan en la 1.4.0, con el mismo efecto. Las autorizaciones de la 1.4.0 para modificar la obtención y la resolución de FFmpeg (§6 y §142) rigen su propia ejecución: las restricciones que preservaban ese mecanismo en la 1.1.1, la 1.2.0 y la 1.3.0 (I111-84, I120-107, I130-116) evaluaban la suya y no se registran como cambiadas.

4.3 Criterios de aceptación
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Criterios explícitos de las obligaciones cuyas condiciones tienen estados distintos (1.2.1, §89 y §90). El identificador es el de la obligación seguido de ``.n``; el estado de la obligación es el consolidado de sus criterios (§2) y el verificador lo comprueba. Los criterios de esta tabla salen de la evaluación vigente de cada fila (la parte satisfecha de su «Evidencia» y lo que falta de su «Pendiente»); su contraste con los artefactos es auditoría semántica.

.. compliance-criteria:start

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Criterio
     - Condición
     - Estado
     - Evidencia
     - Pendiente
   * - I100-12b.1
     - Contenido de ``base-cognitiva/`` clasificado por responsabilidad
     - ``SATISFIED``
     - Diecinueve categorías de responsabilidad propias (evidencia de la fila)
     - —
   * - I100-12b.2
     - Correspondencia de esas categorías con las diecisiete responsabilidades del §12
     - ``PENDING``
     - —
     - Pendiente de instrucciones anteriores: tabla de correspondencia 19 → 17
   * - I100-23.1
     - OBJ-01 a OBJ-05 con enunciado, medida, fuente, estado y relación con los BReq, sin metas inventadas
     - ``SATISFIED``
     - Catálogo de objetivos, §1 (evidencia de la fila)
     - —
   * - I100-23.2
     - Beneficiario, justificación y relaciones con capacidades e iniciativas de cada objetivo
     - ``SATISFIED``
     - Objetivos, §3 (interesados beneficiados, necesidad, dependencias) y §4 (capacidades); ``c410deb``
     - —
   * - I100-28.1
     - Tipo y modalidad de las 55 BR; compuestas y contradicciones detectadas
     - ``SATISFIED``
     - Clasificación de requisitos, §2: 15 compuestas; BR-13 frente a D-16 y BR-22 (H-03)
     - —
   * - I100-28.2
     - Alcance, justificación, condiciones y UC afectados de cada regla
     - ``SATISFIED``
     - Reglas de negocio, §6.2: procedencia, alcance, condiciones y excepciones, necesidad por regla; ``96327f5``
     - —
   * - I100-28.3
     - Revisión de las categorías ambigua, redundante, incompleta, dependiente, no trazada y técnica
     - ``SATISFIED``
     - Reglas de negocio, §6.3 (BRF-01 a BRF-12) y §6.4 (ambigüedades «procedencia» y «perfil»)
     - —
   * - I100-29.1
     - BReq-01 a BReq-07 con enunciado, medida, objetivo, reglas, UC y estado
     - ``SATISFIED``
     - Requisitos de negocio, §1 (evidencia de la fila)
     - —
   * - I100-29.2
     - Necesidad de procedencia, beneficiario y alcance de cada BReq
     - ``SATISFIED``
     - Requisitos de negocio, §4.1: necesidad, justificación, interesados, resultado y restricciones por BReq; ``d0883fb``
     - —
   * - I100-29.3
     - Separación de los BReq derivados de decisiones aprobadas de los que requieren aprobación
     - ``SATISFIED``
     - Requisitos de negocio, §4.1 (decisión de la que deriva cada BReq) y §4.2 (los siete, candidatos)
     - —
   * - I100-30b.1
     - Completitud revisada desde objetivos, procesos, capacidades, actores, sucesos externos y temporales y reglas desencadenadoras
     - ``SATISFIED``
     - Matriz descendente, análisis de requisitos §4 y clasificación (evidencia de la fila)
     - —
   * - I100-30b.2
     - Completitud revisada desde las entidades del dominio y las excepciones
     - ``PENDING``
     - —
     - Pendiente de instrucciones anteriores: revisión registrada desde esas dos perspectivas
   * - I100-32.1
     - Definición, implementación y verificación de los flujos separadas
     - ``SATISFIED``
     - Matriz de completitud del modelo de casos de uso, §5; 437 flujos con estado de implementación
     - —
   * - I100-32.2
     - Aplicabilidad y aceptación como dimensiones propias
     - ``PENDING``
     - —
     - Pendiente de instrucciones anteriores: dos dimensiones nuevas en la matriz de completitud
   * - I100-32.3
     - Aprobación separada de la definición
     - ``PENDING``
     - —
     - Pendiente de instrucciones anteriores: hoy comparten el campo «Estado»
   * - I100-34.1
     - SUP clasificados por categoría FURPS+ con las excepciones individuales, sin renumerar ni inventar umbrales
     - ``SATISFIED``
     - Clasificación de requisitos, §3 (evidencia de la fila)
     - —
   * - I100-34.2
     - Clase y condición verificable registradas por SUP, donde haya información
     - ``PENDING``
     - —
     - Pendiente de instrucciones anteriores: registro por SUP
   * - I100-36.1
     - Inventario completo de los modelos existentes
     - ``SATISFIED``
     - Inventario de modelos del índice de análisis, §1
     - —
   * - I100-36.2
     - Clasificación con los siete estados del §36
     - ``PENDING``
     - —
     - Pendiente de instrucciones anteriores: correspondencia de las etiquetas propias con los siete estados
   * - I100-38.1
     - Actores con clase, objetivos, UC y proceso; actores del proyecto separados
     - ``SATISFIED``
     - Actores, §1 (evidencia de la fila)
     - —
   * - I100-38.2
     - Condiciones particulares, generalizaciones y evidencia por actor
     - ``PENDING``
     - —
     - Pendiente de instrucciones anteriores: tres campos por actor
   * - I100-38.3
     - Diferencia explícita con stakeholder, beneficiario y componente interno
     - ``SATISFIED``
     - Actores, §3 y §4; ``66018fc``
     - —
   * - I100-42.1
     - Catorce conceptos del dominio con su regla y su implementación
     - ``SATISFIED``
     - Modelo conceptual, §2
     - —
   * - I100-42.2
     - Disposición y clase conceptual de los veinte conceptos candidatos del §42
     - ``PENDING``
     - —
     - Pendiente de instrucciones anteriores: la 1.4.0 dispuso los 17 candidatos de su §77 (modelo conceptual, §2.2); faltan los del §42 de la 1.0.0 que esa lista no recoge y la clase conceptual de cada concepto
   * - I100-43.1
     - 144 términos con significado y términos que no se usan; ambigüedades A-01 a A-03 resueltas
     - ``SATISFIED``
     - Vocabulario y ambigüedades del modelo conceptual (evidencia de la fila)
     - —
   * - I100-43.2
     - Ámbito, relaciones, reglas, ciclo de vida, procedencia y estado por concepto
     - ``SATISFIED``
     - Contratos de concepto del modelo conceptual, §4, y conceptos con ciclo de vida en el comportamiento, §1.1 (``7c51a1a``, ``e381ff7``)
     - —
   * - I100-43.3
     - Distinciones Execution/Attempt, Model/Model Installation y Voice/Voice Profile
     - ``PARTIAL``
     - Execution/Attempt: diccionario del dominio, §3 (intento como propiedad del job; ejecución candidata)
     - Pendiente de instrucciones anteriores: Model/Model Installation y Voice/Voice Profile
   * - I100-44.1
     - Modelos de estados de los conceptos con ciclo de vida ya modelados y brechas registradas
     - ``SATISFIED``
     - Dos modelos (comportamiento, §1); brechas G-01 a G-03
     - —
   * - I100-44.2
     - Modelos de la cola, del resultado y del acceso comercial
     - ``SATISFIED``
     - Comportamiento, §1.4 (resultado), §1.5 (pausa de la cola) y §1.6 (acceso comercial); ``e381ff7``
     - —
   * - I100-45.1
     - Secuencias de análisis de caja negra elaboradas y brecha registrada
     - ``SATISFIED``
     - Cinco secuencias y tres interacciones de análisis de la 1.4.0 (comportamiento, §2.2); brecha G-04
     - —
   * - I100-45.2
     - Secuencias de los seis flujos restantes
     - ``PENDING``
     - —
     - Pendiente de instrucciones anteriores: PR-03
   * - I110-11b.1
     - Obligación, procedencia, alcance (ámbito), estado, evidencia con producto encontrado y limitaciones, y brecha, acción y criterio de resolución
     - ``SATISFIED``
     - Columnas del §4; clase obligatoria al inicio de «Pendiente» (§1), comprobada por el verificador
     - —
   * - I110-11b.2
     - Dependencias de cada obligación no satisfecha
     - ``PENDING``
     - —
     - Pendiente de instrucciones anteriores: hoy solo en el plan de continuidad, §8, y en el texto de algunas filas
   * - I110-11b.3
     - Producto esperado y criterio de aceptación de cada obligación
     - ``PARTIAL``
     - Criterios explícitos del §4.3; en las demás obligaciones el enunciado es el criterio implícito
     - Pendiente de instrucciones anteriores: producto esperado explícito por obligación
   * - I110-14.1
     - Base cognitiva (224) y normativa (54) inspeccionadas por elemento; ``requisitos/``, ``gestion/`` y ``arquitectura-tecnica/`` muestreados
     - ``SATISFIED``
     - Análisis de Kaupamex, §7 (evidencia de la fila)
     - —
   * - I110-14.2
     - ``requisitos/metodologia/`` (12) y ``negocio/`` (5) leídos, o registrado por elemento por qué no hace falta
     - ``PENDING``
     - —
     - Pendiente de instrucciones anteriores: lectura o disposición por elemento
   * - I110-18.1
     - Ejemplos reales de objetivos, BR, BReq, UC, FR, RNF, criterios, matrices, solicitudes, hallazgos, decisiones, riesgos y evidencia; modelos buscados y no localizados
     - ``SATISFIED``
     - Análisis de Kaupamex, §9 y §14
     - —
   * - I110-18.2
     - Requisitos de stakeholders y requisitos suplementarios: un ejemplo o la ausencia registrada con su búsqueda
     - ``PENDING``
     - —
     - Pendiente de instrucciones anteriores: dos productos sin ejemplo ni ausencia registrada
   * - I110-27.1
     - Mecanismos de Thyrox y sus pruebas localizados en las áreas inspeccionadas
     - ``SATISFIED``
     - Análisis de Thyrox, §1, §3 y §8
     - —
   * - I110-27.2
     - Mecanismos de ``src/hooks/`` y ``.githooks/`` de Thyrox
     - ``PENDING``
     - —
     - Pendiente de instrucciones anteriores: localización y pruebas de esos mecanismos (como I111-33.2)
   * - I110-70.1
     - Conjunto de metadatos por naturaleza definido, sin valores ficticios
     - ``SATISFIED``
     - Normativa de gestión de configuración, §7
     - —
   * - I110-70.2
     - Metadatos aplicados a los documentos que no los tienen
     - ``PENDING``
     - —
     - Decisión del Responsable: el conjunto está pendiente de aprobación (DN-01); en ``d1e0363``, 62 de 178 documentos propios tienen responsabilidad y estado
   * - I111-20.1
     - Elementos de la base cognitiva analizados con profundidad justificada por elemento
     - ``SATISFIED``
     - 224 elementos: 42 ``QUALIFIED``, 20 ``EXAMINED``, 161 ``EXCLUDED``, 1 ``PARTIALLY_EXAMINED``
     - —
   * - I111-20.2
     - Capítulos 3 a 7 de ``cosmicnfr.txt``
     - ``PENDING``
     - —
     - Pendiente de instrucciones anteriores: el único elemento examinado en parte
   * - I111-26.1
     - Capítulo 5 de BABOK completo en propósito y elementos
     - ``SATISFIED``
     - Integración de marcos, §12
     - —
   * - I111-26.2
     - Elementos de los capítulos 3, 4, 6, 7 y 8 de BABOK
     - ``PENDING``
     - —
     - Pendiente de instrucciones anteriores: tareas del ciclo de vida de esos capítulos
   * - I111-33.1
     - Interfaces, dependencias y pruebas de los mecanismos priorizados
     - ``SATISFIED``
     - Análisis de Thyrox, §9: ocho suites ejecutadas
     - —
   * - I111-33.2
     - Mecanismos de ``src/hooks/`` y ``.githooks/`` de Thyrox
     - ``PENDING``
     - —
     - Pendiente de instrucciones anteriores: interfaz, dependencias y pruebas
   * - I111-33.3
     - Mecanismos ``check_*`` no priorizados de Thyrox
     - ``PENDING``
     - —
     - Pendiente de instrucciones anteriores: interfaz, dependencias y pruebas
   * - I120-14.1
     - Referencias locales de las ramas concluidas cerradas con ``git branch -d``, preservando la evidencia
     - ``SATISFIED``
     - Registro de ramas, §3
     - —
   * - I120-14.2
     - Referencias remotas de las ramas concluidas borradas
     - ``PENDING``
     - —
     - Bloqueo real: borrado remoto rechazado (HTTP 403, H-37); requiere una vía autorizada o la acción del Responsable (1.2.1, §105)
   * - I120-128.1
     - Rama de trabajo y ramas auxiliares cerradas en local tras integrar, sin commits exclusivos
     - ``SATISFIED``
     - Registro de ramas, §3
     - —
   * - I120-128.2
     - Referencia remota de la rama de trabajo borrada
     - ``PENDING``
     - —
     - Bloqueo real: borrado remoto rechazado (H-37); requiere una vía autorizada o la acción del Responsable (1.2.1, §105)
   * - I110-55.1
     - Detección de duplicados, referencias rotas, poblaciones vacías e incompletas, estados inconsistentes, fallo de un gate, pérdida del código de salida y errores de interpretación de los lectores
     - ``SATISFIED``
     - Modelo de verificación, §7 y §12.3
     - —
   * - I110-55.2
     - Detección de relaciones ``VERIFIES`` inválidas
     - ``PENDING``
     - —
     - Pendiente de instrucciones anteriores: depende de la convención de trazabilidad de pruebas (H-07)
   * - I110-55.3
     - Detección de autoridades duplicadas fuera de las vistas generadas
     - ``PARTIAL``
     - Vistas generadas comparadas; informes por versión detectados por ``check_report_identity`` (1.2.1)
     - Pendiente de instrucciones anteriores: otras duplicaciones de autoridad siguen a revisión semántica
   * - I110-55.4
     - Detección de deriva entre estado declarado y real
     - ``PARTIAL``
     - Secciones generadas comparadas; publicación de un commit distinto de HEAD rechazada
     - Pendiente de instrucciones anteriores: la deriva fuera de las vistas generadas es revisión semántica
   * - I120-114.1
     - Entregables 1 a 20, 22, 24 a 29, 31 y 33 en sus autoridades (Git, ramas, Thyrox, aplicabilidad, mecanismos, disposición, herramientas, poblaciones, normativa, configuración, nomenclatura, relaciones, criterios, obligaciones, derivación, verificación, estrategia, rutas, evidencia, decisiones y hallazgos)
     - ``SATISFIED``
     - Autoridades citadas por I120-10 a I120-113; auditoría por frente en el :doc:`registro de ejecuciones </project-management/execution-register>`, §7
     - —
   * - I120-114.2
     - Entregable 21: contratos individuales de productos de trabajo
     - ``SATISFIED``
     - Defecto original: pendiente al cerrar la 1.2.0 (I120-68 ``PARTIAL`` en ``2a7e964``). Completado en la 1.2.1 (I120-68; campos genéricos corregidos en ``65b1030``)
     - —
   * - I120-114.3
     - Entregable 23: plantillas pertinentes
     - ``SATISFIED``
     - Siete plantillas en ``standards/templates/``, seis verificadas y la de FR parcialmente (sin productos reales que la sigan) (:doc:`modelo de productos </knowledge-base/methodology/work-product-model>`, §21 y §23)
     - —
   * - I120-114.4
     - Entregable 30: preparación verificable para RST
     - ``SATISFIED``
     - Defecto original: pendiente al cerrar la 1.2.0 (lector RST inexistente; 1.2.1, §62). Completado en la 1.2.1: lectores Markdown y RST con una representación, equivalencia y negativos (``f9c385b``), matriz en RST (``2a19894``) (:doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §12)
     - —
   * - I120-114.5
     - Entregable 32: plan de continuidad reconciliado
     - ``SATISFIED``
     - :doc:`plan de continuidad </project-management/continuity-plan>`, §10
     - —
   * - I120-114.6
     - Entregable 34: resultado de publicación
     - ``SATISFIED``
     - ``develop`` = ``2a7e964`` publicado (:doc:`registro de ramas </project-management/repository-branches>`, §4); el commit publicado difería del examinado y se verificó a posteriori (H-39; :doc:`registro de ejecuciones </project-management/execution-register>`, §3.4)
     - —
   * - I121-28.1
     - Dependencias respetadas en lo ejecutado: plantillas después de contratos, controles después de condiciones, matriz final después de integrar
     - ``SATISFIED``
     - Orden de commits: contratos ``4b23cdb`` antes de plantillas ``81a7dc8``; condiciones ``50ba5ef`` antes de los controles ``e6243d9`` y ``c34f1f5``; fase 2 de la matriz sobre ``3dcf0c4``
     - —
   * - I121-28.2
     - Auditoría final sobre una configuración identificable
     - ``SATISFIED``
     - Auditoría sobre ``982765d`` y reauditoría sobre ``fd96e7e``, identificadas por su SHA (:doc:`registro de ejecuciones </project-management/execution-register>`, §8)
     - —
   * - I121-29.1
     - Procedimiento con los elementos del contrato de asignación
     - ``SATISFIED``
     - Coordinación de agentes, §4
     - —
   * - I121-29.2
     - Asignaciones de esta ejecución registradas de forma durable
     - ``SATISFIED``
     - :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.2.1, campo «Coordinación»: las siete asignaciones con sus obligaciones y archivos
     - —
   * - I121-30.1
     - Un responsable de integración por autoridad transversal
     - ``SATISFIED``
     - Coordinación de agentes, §5; asignaciones con archivos exclusivos
     - —
   * - I121-30.2
     - Ningún agente edita una autoridad transversal de otro
     - ``NONCOMPLIANT``
     - El contrato de ``ws/records`` autorizó reapuntar enlaces en otros documentos; editó 20 enlaces de la matriz (``9f189e0``) mientras ``ws/obligations`` era su responsable; conflicto en ``85ab99e``
     - Acción correctiva: ver I121-30
   * - I121-83.1
     - Ningún mecanismo propio necesita los clones de las referencias
     - ``SATISFIED``
     - Inventario de mecanismos, §14: pruebas con fixtures; I1 solo lee un clon que se le pasa
     - —
   * - I121-83.2
     - Demostración desde un clon limpio sin las referencias
     - ``SATISFIED``
     - :download:`closure-1-2-1-clean-clone.json <../quality/experiments/closure-1-2-1-clean-clone.json>`: los mecanismos funcionan con las referencias ocultas
     - —
   * - I121-84.1
     - Procedencia completa de las adaptaciones con repositorio, commit, archivo y responsabilidad
     - ``SATISFIED``
     - Cabecera de ``check_toctree.py`` (Thyrox ``5bc5c6b``); convenciones de Sphinx ``035a07c`` en el estándar RST
     - —
   * - I121-84.2
     - Procedencia de la adaptación de ``sphinx.util.docutils.docutils_namespace`` en el lector RST
     - ``SATISFIED``
     - Docstring de ``tools/documentation/rst_reader.py``: Sphinx ``035a07c``, ``sphinx/util/docutils.py`` líneas 101 a 114, símbolo, adaptación, límites y pruebas (restauración tras lectura válida y tras fallo del analizador; control de anulación en el :doc:`modelo de verificación </quality/verification-model>`, §12.4)
     - —
   * - I121-117.1
     - Evidencia de las verificaciones ya ejecutadas en la 1.2.1, con órdenes, códigos, commit, entorno y fecha
     - ``SATISFIED``
     - Registro de ejecuciones, §3.4 (verificación documental de ``2a7e964``); modelo de verificación, §12.5 y §12.6
     - —
   * - I121-117.2
     - Registros de la configuración candidata y del clon limpio
     - ``SATISFIED``
     - :download:`closure-1-2-1-checks.json <../quality/experiments/closure-1-2-1-checks.json>` y :download:`closure-1-2-1-clean-clone.json <../quality/experiments/closure-1-2-1-clean-clone.json>`: órdenes, códigos, commit, rama, árbol limpio, entorno, herramientas, ``uv.lock``, poblaciones, exclusiones y fecha
     - —

.. compliance-criteria:end

5. Reconciliación cuantitativa
------------------------------

5.1 Obligaciones de las instrucciones
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Unidades que no se mezclan: **apartado** (sección numerada de una instrucción, contado en el texto de la instrucción) y **obligación individual** (fila del §4). Un apartado reiterado o sin obligación no es una obligación; una obligación reiterada cuenta una vez, en su primera procedencia. No se publica ningún porcentaje: los estados se cuentan en obligaciones.

Población declarada, que el verificador contrasta con las filas del §4 y del §4.1 (una sección final ausente es una población incompleta):

.. compliance-population:start

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Instrucción
     - Apartados
     - Fuente
   * - 1.0.0
     - 97
     - Encabezados ``## **N.**`` del texto entregado
   * - 1.1.0
     - 81
     - Encabezados ``## N.`` del texto entregado
   * - 1.1.1
     - 102
     - Encabezados ``## N.`` del texto entregado
   * - 1.2.0
     - 138
     - Encabezados ``## N.`` del texto entregado
   * - 1.2.1
     - 152
     - Encabezados ``## N.`` del texto entregado
   * - 1.3.0
     - 157
     - Encabezados ``## N.`` del texto entregado
   * - 1.4.0
     - 233
     - Encabezados ``## N.`` del texto entregado
   * - 1.4.1
     - 166
     - Encabezados ``## N.`` del texto entregado
   * - 1.4.2
     - 192
     - Encabezados ``## N.`` del texto entregado
   * - 1.4.3
     - 232
     - Encabezados ``## N.`` del texto entregado

.. compliance-population:end

Medido el 2026-11-27 (recalculado el 2026-11-28, con la 1.2.1, la 1.3.0 y la 1.4.0, el 2026-11-29, con la 1.4.1 y la 1.4.2, y el 2026-11-30, con la 1.4.3) sobre el texto de las diez instrucciones (encabezados numerados) y sobre las tablas del §4 y del §4.1, con un recuento que comprueba además que cada apartado tiene fila o correspondencia, que ninguna fila cita un apartado inexistente y que ningún apartado subdividido conserva una fila sin sufijo.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Instrucción
     - Apartados
     - Con fila propia
     - Sin obligación propia
     - Reiterados
     - Reiterados en parte (con fila)
     - Obligaciones
   * - 1.0.0
     - 97
     - 90 (9 subdivididos)
     - 7 (2 de contexto, 5 criterios)
     - 0
     - 6
     - 107
   * - 1.1.0
     - 81
     - 71 (5 subdivididos)
     - 6 (2 de contexto, 4 criterios)
     - 4
     - 4
     - 83
   * - 1.1.1
     - 102
     - 89 (4 subdivididos)
     - 7 (3 de contexto, 4 criterios)
     - 6
     - 5
     - 99
   * - 1.2.0
     - 138
     - 108 (3 subdivididos)
     - 13 (5 de contexto, 8 criterios)
     - 17
     - 3
     - 119
   * - 1.2.1
     - 152
     - 132 (5 subdivididos)
     - 17 (8 de contexto, 9 criterios)
     - 3
     - 0
     - 137
   * - 1.3.0
     - 157
     - 139 (5 subdivididos)
     - 9 (2 de contexto, 7 criterios)
     - 9
     - 0
     - 144
   * - 1.4.0
     - 233
     - 149 (7 subdivididos)
     - 36 (18 de contexto, 18 criterios)
     - 48
     - 0
     - 157
   * - 1.4.1
     - 166
     - 126 (8 subdivididos)
     - 12 (2 de contexto, 10 criterios)
     - 28
     - 2
     - 136
   * - 1.4.2
     - 192
     - 95 (7 subdivididos)
     - 10 (2 de contexto, 8 criterios)
     - 87
     - 3
     - 104
   * - 1.4.3
     - 232
     - 129 (4 subdivididos)
     - 15 (4 de contexto, 11 criterios)
     - 88
     - 0
     - 133
   * - Total
     - 1550
     - 1128
     - 132
     - 290
     - 23
     - 1219

Lectura: 1128 + 132 + 290 = 1550 apartados; las 1219 obligaciones salen de los 1128 apartados con fila (57 subdivididos). En la 1.4.3 (232 apartados) se aplica el mismo método, sobre ``37adc62`` de la rama de trabajo ``process/agent-development-reconciliation``: se subdividen §6, §13, §14 y §211 en lo comprobable y lo que no deja rastro o depende del cierre; 88 apartados se reiteran con cambio de alcance en obligaciones de la misma instrucción cuando su evidencia es la misma sección de una autoridad (los tipos de memoria, la carga progresiva, el contexto frente a la memoria, la planificación y la evaluación de agentes en I143-35, I143-37, I143-40 e I143-42; la organización interna §28 en I143-24; la evaluación diferencial, las disposiciones y la proporcionalidad de Thyrox §48, §49 y §51 en I143-46; la organización y la activación de roles §59 y §72 en I143-58 y sus responsabilidades específicas §61 a §71 en I143-60; las Skills §73 y §75 en I143-74; las identidades §77 en I143-76; la arquitectura en Elaboration §95 en I143-94; las 24 horas de UML §100 a §123 en I143-99; la ingeniería directa §127 en I143-126; los ejemplos §128 a §132 en I143-125; el alcance y la navegación §134 y §137 en I143-133; la clasificación §143 en I143-142; los ADR prioritarios y su disposición §145 a §151 en I143-144; las poblaciones y disposiciones de implementación §154 y §155 en I143-153; los requisitos condicionados §167 en I143-165; las capacidades por plataforma §172 en I143-170; los resultados de la 1.4.2 §176 a §185 en I143-175; las decisiones D141 §187 a §190 en I143-186; las métricas §208 y §209 en I143-207; la condición integral §225 en I143-231; la recuperación por otra sesión §228 en I143-203); 4 apartados son de contexto (§1, §2, §3 y §7) y 11 son criterios que reiteran obligaciones (§215 a §224 y §232). Las obligaciones que dependen de actividades en curso en ``37adc62`` (segunda pasada de preservación, continuidad y métricas, auditorías independientes, configuración limpia, integración, verificación final, publicación, respuesta y veredicto) quedan ``PENDING`` o ``PARTIAL`` con la clase «Pendiente de la instrucción actual»; las conductas sin rastro, ``NOT_VERIFIED`` con su indicio; I143-88 es ``NONCOMPLIANT`` (§5.3). Hasta la 1.4.2: 999 + 117 + 202 = 1318 apartados y 1086 obligaciones (53 subdivididos). En la 1.4.2 (192 apartados) se aplica el mismo método: no crecer en obligaciones por sí mismas (1.4.0, §2). Se subdividen §6, §7, §13, §148, §151, §172 y §187 en lo comprobable, lo que no deja rastro o lo que depende del cierre; 87 apartados se reiteran con cambio de alcance en obligaciones de la misma instrucción: los aspectos de cada Parte de investigación que tienen su sección propia en la investigación correspondiente (Off Grid AI §18 a §20 en I142-17; residencia §24 a §31 en I142-22; *routing* y aceleración §33 a §36 en I142-32; voz §38 a §43 en I142-37; recuperación de información §45 y §46 en I142-44; descargas §48, §49 y §51 en I142-47; Personal Mesh §53 y §54 en I142-52; ingeniería §56 y §57 en I142-55; SmolChat §59 a §61, §63 a §67, §69 a §74, §76, §77, §79, §80, §82, §84, §86, §89 y §90 en I142-58, I142-62, I142-68, I142-75, I142-81, I142-83, I142-85 e I142-88), las comparaciones §93 y §95, el criterio de cobertura §98, la interpretación del experimento §101, las métricas y la segmentación ASR §104 y §105, el contenido técnico §109, el alcance y el escenario de reproducción §114 y §115, la multiplexación §117, las interpretaciones del motor único §121, los conceptos §128 a §130 en I142-127, las nueve decisiones §134 a §142 en I142-133, la eficacia de la medida preventiva §154 en I142-151b, la separación de ``scripts/`` §159, la auditoría de SmolChat §164, la auditoría de alcance §168 en I142-05 (como el §143 de la 1.4.1 en I141-05), las métricas §175 a §178 en I142-174, la continuidad autónoma §189 y la prohibición de finalización prematura §192; §21, §78 y §147 se reiteran en parte y conservan fila para su condición nueva (§21: no acceder a componentes privados; §78: no exponer servicios experimentales; §147: la investigación de privacidad y seguridad); 2 apartados son de contexto (§2 y §3) y 8 son criterios que reiteran obligaciones (§179 a §186). Las obligaciones de la 1.4.2 que dependen de actividades no realizadas en ``dd03102`` (inventario de referencias, cobertura de los 75 grupos, auditorías independientes, verificación técnica y documental, independencia de la configuración, integración y publicación, eficacia de la medida preventiva de I141-124b, métricas, frontera, clasificación de pendientes, veredicto y respuesta final) quedan ``PENDING`` con la clase «Pendiente de la instrucción actual»; las conductas sin rastro, ``NOT_VERIFIED`` con su indicio. Hasta la 1.4.1: 904 + 107 + 115 = 1126 apartados y 982 obligaciones (46 subdivididos). En la 1.4.1 (166 apartados) se aplica el mismo método que en la 1.4.0: no crecer en obligaciones por sí mismas (1.4.0, §2) ni dejar que la reconstrucción administrativa desplace la investigación (1.4.1, §11). Se subdividen §1, §8, §15, §16, §120, §124, §144 y §162 en lo comprobable, lo que no deja rastro o lo que depende del cierre; 27 apartados se reiteran con cambio de alcance en obligaciones de la misma instrucción (los aspectos de VoiceBlueprintPro §25 a §31 en I141-24, la disposición de candidatos, la traducción para doblaje, la integración Python, las demás aplicaciones, la evaluación de runtimes, GPL, LGPL y AGPL, los conceptos §113 a §116 en I141-112, la preservación progresiva, las autoridades documentales, la verificación de alcance, las métricas §147 a §152 en I141-146 y la prohibición de finalización prematura) y el §6 reitera, con cambio de alcance, la identidad y las convenciones de idioma de instrucciones anteriores; §125 y §163 se reiteran en parte (la conducta de no solicitar decisiones ni autorizaciones, en I141-15b) y conservan fila para su condición nueva; 2 apartados son de contexto (§2 y §3) y 10 son criterios que reiteran obligaciones (§32 y §153 a §161). Los identificadores provisionales de la instrucción (A-01 a G-08, P-01 a P-18, CAP-AI-01 a CAP-AI-12, R-01 a R-18) no son identidades del repositorio. Las obligaciones de la 1.4.1 que dependen de actividades no realizadas en ``1f3500a`` (inventario de referencias, auditorías independientes, verificación integral, integración y publicación en ``develop``, registro RUN-1.4.1, frontera del plan de continuidad, preguntas al Responsable, métricas, veredicto y respuesta final) quedan ``PENDING`` con la clase «Pendiente de la instrucción actual»; no se exige un clon limpio porque el texto de la 1.4.1 no lo pide. Hasta la 1.4.0: 778 + 95 + 87 = 960 apartados y 846 obligaciones (38 subdivididos). En la 1.4.0 (233 apartados) se subdividen §8, §147, §149, §179, §181, §186 y §232 en lo comprobable, lo que no deja rastro o lo que depende del cierre; 47 apartados se reiteran con cambio de alcance en obligaciones de la misma instrucción (los diagramas de cada modelo en I140-136, los contratos que precisan una obligación, las métricas en I140-218 y las partes de la respuesta final en I140-223), el §7 reitera la identidad, 18 apartados son de contexto (objetivos, principios, autorizaciones, roles y bloques de trabajo) y 18 son criterios que reiteran obligaciones (§33, §140, §148, §189, §206 a §217, §231 y §233). La 1.4.0 pide no crecer en obligaciones por sí mismas (§2): un apartado que solo precisa otro no tiene fila. Las obligaciones de la 1.4.0 que dependen de actividades no realizadas en ``261d966`` (auditorías, verificación integral, clon limpio, publicación, cierre de ramas, registro de ejecuciones, continuidad, métricas, respuesta final y veredicto) quedan ``PENDING`` con la clase «Pendiente de la instrucción actual». Hasta la 1.3.0: 629 + 59 + 39 = 727 apartados y 689 obligaciones (31 subdivididos). Hasta la 1.2.1: 490 + 50 + 30 = 570 apartados y 545 obligaciones (26 subdivididos; en la 1.2.1, tras el QA final, I121-06 e I121-31 se dividieron en ``a``/``b``: lo comprobable y la conducta sin rastro). Hasta la 1.2.0: 358 + 33 + 27 = 418 apartados y 408 obligaciones (21 subdivididos). En la 1.2.1 se separaron dos registros que agrupaban condiciones con vigencia, evidencia o estado distintos: ``I100-05g`` (subagentes; ahora con AC-02) e ``I100-05h`` (deuda deliberada), e ``I111-91a`` (contenido del informe, evidencia perdida) e ``I111-91b`` (información vigente asentada, comprobable en ``2409ffe``); de ahí 106 → 107 y 98 → 99. El apartado con más obligaciones tiene 10 (``I120-05a`` a ``I120-05j``), dentro del límite de una letra. 169 obligaciones tienen más de una procedencia (reiteraciones y criterios que las repiten; eran 160 antes de la 1.3.0). En ``dd9523d`` la 1.2.0 tenía 16 obligaciones ``PENDING`` que dependían del cierre de su ejecución (no 17, como decía este texto hasta la 1.2.1); al cerrarla (``2a7e964``) quedaron 15 ``SATISFIED`` y 1 ``PARTIAL`` (I120-128). En la 1.3.0 (157 apartados) se subdividen §7, §8, §9, §26 y §157 en lo comprobable y lo que no deja rastro o depende del cierre; los §18, §20, §21, §29, §30, §32, §42 y §101 se reiteran con cambio de alcance en obligaciones de la misma instrucción (misma evidencia), el §4 reitera la identidad y los §139 a §145 son criterios que reiteran obligaciones. Las obligaciones de la 1.3.0 que dependen de actividades no realizadas en ``d1e0363`` (auditoría integral, clon limpio, verificación final, publicación, cierre de ramas, registro de ejecuciones, plan de continuidad y respuesta final) y las que evalúan esta misma reconciliación, que aún no está integrada (I130-104 a I130-107), quedan ``PENDING`` o ``PARTIAL`` con la condición exacta.

Las cifras por estado y por vigencia son las de las métricas generadas (§3.1), que el verificador recalcula; esta sección no las repite para que no puedan divergir. Antes de la 1.2.1 (``2a7e964``) eran 406 obligaciones: 357 ``SATISFIED``, 27 ``PARTIAL``, 17 ``NOT_VERIFIED``, 3 ``NONCOMPLIANT``, 1 ``PENDING`` y 1 ``DEFERRED`` (1.2.1, §88: recalculado el 2026-11-28 con el verificador sobre ``267451a``, igual a la referencia).

.. _project-management-compliance-matrix-52-poblaciones-del-producto-111:

5.2 Poblaciones del producto (1.1.1)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Recalculada el 2026-11-27 con las funciones de ``scripts/check_requirements_model.py`` (``use_case_rows``, ``functional_requirements``, ``defined_identifiers``) al iniciar la 1.1.1, sobre ``5e1af48``. Las referencias históricas no se imponen: se comparan.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Unidad
     - Referencia
     - Recalculado
     - Diferencia
   * - Identificadores UC
     - Identificador
     - 43
     - 43
     - —
   * - UC aceptados / candidatos / retirados
     - Especificación o identificador
     - 38 / 3 / 2
     - 38 / 3 / 2
     - —
   * - Flujos básicos / alternativos / de excepción
     - Flujo
     - 41 / 310 / 86
     - 41 / 310 / 86
     - —
   * - Total de flujos
     - Flujo
     - 437
     - 437
     - —
   * - Pasos de flujos básicos
     - Paso
     - 213
     - 213
     - —
   * - BR
     - Regla
     - 55
     - 55
     - —
   * - SUP
     - Requisito
     - 76
     - 76
     - —
   * - Decisiones
     - ``D-n``
     - 28
     - 28
     - (más 38 ADR, otra unidad)
   * - Riesgos
     - Riesgo
     - 42
     - 42
     - —
   * - Criterios de aceptación
     - Criterio
     - 137
     - 137
     - —
   * - FR preliminares
     - Requisito generado
     - 133
     - 133
     - —
   * - Pruebas satisfactorias / deseleccionadas
     - Prueba
     - 665 / 15
     - Ver el :ref:`registro de verificación de cierre <quality-verification-model-9-politica-de-evidencia>`
     - —
   * - Gates
     - Verificación
     - 7
     - 7
     - —

**Unidades que no se mezclan:** flujos no son pasos; pasos no son FR; obligaciones de las instrucciones no son requisitos del producto; criterios de aceptación no son pruebas.

5.3 Incumplimientos (1.2.1, §93; 1.3.0, §106)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Un registro por incumplimiento (1.2.1, §93; 1.3.0, §106), entre las marcas ``compliance-noncompliance``. El **estado de resolución** no es un veredicto: una restricción o una conducta se evalúa en su ejecución (§1), de modo que un incumplimiento corregido y prevenido queda «Resuelto» y su obligación sigue ``NONCOMPLIANT``; «Abierto» es lo que aún exige trabajo. Así el antecedente no se borra ni figura como trabajo operativo abierto, y ningún incumplimiento se resuelve con un simple cambio de estado. El verificador comprueba que cada obligación ``NONCOMPLIANT`` tenga su registro, que la resolución sea del vocabulario («Abierto» solo con ``NONCOMPLIANT``; «Resuelto» con acción preventiva y verificación), que la aplicabilidad actual conste y que el estado resultante sea el de la obligación (``tools/governance/compliance_noncompliance.py``).

.. compliance-noncompliance:start

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Registro
     - Causa
     - Alcance
     - Evidencia
     - Consecuencia
     - Acción correctiva
     - Acción preventiva
     - Dependencias
     - Verificación
     - Resolución
     - Aplicabilidad actual
     - Estado resultante
   * - I100-33
     - El catálogo de FR heredado del predecesor se generó convirtiendo cada paso de los flujos básicos en un FR; la 1.0.0 lo conservó en lugar de derivar obligaciones verificables
     - Los 133 FR preliminares
     - Catálogo generado; procedimiento cualificado de catorce pasos y diez casos (I111-70)
     - El catálogo no es una autoridad cualificada de FR; ningún FR se aprueba desde él (I120-83)
     - Atomización semántica con el procedimiento cualificado, prevista para la 1.5.0
     - Procedimiento cualificado de derivación (I111-70) y plantilla FR utilizable (I130-55) para todo FR nuevo; dirección de identificadores persistentes (I130-52)
     - Aplazada por AC-03 (las instrucciones prohíben la reconciliación masiva; también la 1.3.0, §6 y §52, y la 1.4.0, §6 y §109) y por la asignación de identificadores persistentes
     - Recuento del verificador de requisitos y casos del procedimiento
     - Abierto
     - Vigente: la obligación de derivar FR verificables rige y su corrección es la reconciliación semántica de FR, excluida en la 1.3.0 y en la 1.4.0
     - ``NONCOMPLIANT``: sin corrección no se reclasifica
   * - I111-89b
     - La 1.1.1 recomendó la 1.2.0 con «Normativa cualificada» no cumplida y dos condiciones parciales
     - Una recomendación (plan de continuidad, §9)
     - Tabla de condiciones del §9 del plan en ``2409ffe``
     - Ninguna sobre el producto; el Responsable emitió la 1.2.0, cuyo objeto incluye la normativa propia
     - Ninguna posible sobre la recomendación emitida
     - Contrastar cada determinación de continuidad con sus condiciones antes de recomendar (I120-138a; 1.2.1, §25 y §122)
     - Ninguna
     - Aplicada y contrastada: la determinación de la 1.2.1 sobre la 1.3.0 se contrastó con sus condiciones y se corrigió según la segunda reauditoría independiente antes de publicar (I121-152a)
     - Resuelto
     - La regla preventiva rigió la determinación de la 1.4.0 (I130-157a) y rige la de la 1.5.0 (I140-232a)
     - ``NONCOMPLIANT``: hecho consumado de la 1.1.1, evaluado en su ejecución
   * - I120-05a
     - No era un incumplimiento: se clasificó así por usar agentes, que el Responsable había autorizado después de la restricción
     - La forma de ejecución de la 1.2.0
     - AC-01 (1.2.1, §9) y cinco frentes ``ws/*`` integrados (registro de ramas, §3)
     - Veredicto incorrecto en la matriz y en el informe de la 1.2.0
     - Excepción autorizada representada (AC-01; sustitución posterior AC-02) y veredicto corregido; la restricción original se conserva
     - Las autorizaciones posteriores se registran como cambios autorizados (§4.2) y el verificador rechaza un ``NONCOMPLIANT`` cubierto por una excepción
     - Ninguna
     - Regla R9 (§5.4) y control sobre la matriz real con I120-05a de nuevo en ``NONCOMPLIANT``
     - Resuelto
     - La restricción original queda como antecedente; AC-02 la sustituye desde la 1.2.1, confirmada por la 1.3.0, §9
     - ``SATISFIED``, con vigencia «exceptuada en su ejecución»
   * - I121-30
     - El contrato de ``ws/records`` autorizó editar «solo las líneas que enlacen a archivos que retires» en otros documentos; con ello editó 20 enlaces de la matriz mientras ``ws/obligations`` era su único responsable (``9f189e0``)
     - La matriz de cumplimiento en la 1.2.1
     - Conflicto nombrado en el mensaje de la integración ``85ab99e``; coordinación de agentes, §5
     - Conflicto de integración; ninguna fila perdida
     - Conflicto resuelto en ``85ab99e``: filas del frente conservadas y los 20 enlaces reapuntados
     - Regla de la coordinación de agentes, §5: ningún contrato autoriza editar líneas de una autoridad transversal ajena; se entregan propuestas
     - Ninguna
     - Aplicada en la 1.3.0: las cuatro ramas de agentes integradas (``50bab43``, ``226784b``, ``00a99e8``, ``951c7cf``) modifican conjuntos de archivos disjuntos y ninguna toca la matriz, el plan de continuidad, el registro de ejecuciones ni el registro de ramas, que en ``b257475..d1e0363`` solo cambian en commits de la coordinación (``git log`` de cada archivo frente a los commits de cada rama)
     - Resuelto
     - La obligación rige en cada ejecución con agentes (1.3.0, §25: I130-25; 1.4.0, §158: I140-158)
     - ``NONCOMPLIANT``: conducta de la 1.2.1, evaluada en su ejecución; el antecedente se conserva
   * - I130-07b
     - Un agente hizo un commit con ``--no-verify`` para acelerar una simulación de traslado en un clon desechable
     - Un commit en un clon temporal fuera de las ramas de trabajo; nunca integrado ni publicado
     - Declaración del propio agente en su entrega, asentada en el registro de ejecuciones (RUN-1.3.0, incidencia 1)
     - Ninguna sobre el repositorio: el commit se descartó
     - Commit descartado; simulación repetida sin commit
     - La prohibición figura en el contexto común de todos los agentes; las entregas de agentes se revisan antes de integrar (coordinación de agentes, §7)
     - Ninguna
     - Ninguna rama integrada en la 1.3.0 contiene commits de ese clon; los mensajes de ``b257475`` en adelante pasan el validador
     - Resuelto
     - Rige: la 1.4.0, §168, extiende expresamente la prohibición de ``--no-verify`` a worktrees, clones auxiliares y simulaciones (I140-168)
     - ``NONCOMPLIANT``: hecho consumado en esta ejecución
   * - I140-158
     - Los encargos de ``ws/ffmpeg`` y ``ws/markdown``, en paralelo desde ``7f88cfd``, permitían registrar una decisión nueva sin reservar su número ni asignar un propietario del registro de decisiones; cada uno registró su ADR-0039
     - El registro de decisiones (índice de ADR y los dos ADR) en la 1.4.0
     - ADR-0039 de FFmpeg (``b85271c``) y renumeración del ADR del material de referencia (``4ebff10``: «ADR-0039 is taken by the ffmpeg build location decision, recorded in parallel»); los dos agentes señalaron el riesgo en sus hallazgos
     - Renumeración antes de integrar; la evidencia ``predecessor-inventory-conversion.json`` conserva el texto «ADR-0039» que midió; ninguna pérdida
     - Renumeración a ADR-0040 en ``4ebff10``, antes de la integración ``ebd01d4``, sin reescribir historia
     - Propuesta para la coordinación de agentes, §5: el coordinador reserva en la asignación los identificadores nuevos de los registros compartidos (ADR, decisiones, hallazgos) y el registro de decisiones figura en la tabla de propietarios de cada frente
     - Regla preventiva aplicada en la :doc:`coordinación de agentes </project-management/agent-coordination>`, §5 («Identificadores de registros compartidos»)
     - Números de ADR únicos en ``261d966`` (0039, ubicación de FFmpeg; 0040, material de referencia) con el índice coherente; regla preventiva vigente
     - Resuelto
     - Rige en cada ejecución con agentes que añadan entradas a registros compartidos
     - ``NONCOMPLIANT``: hecho consumado en esta ejecución; corregido y con acción preventiva
   * - I141-124b
     - El contexto de la 1.4.1 pidió a cada frente añadir su fila al CSV de disposición y su entrada al índice de la base de conocimiento; la vista generada debe coincidir con el CSV en cada commit, de modo que cada frente la regeneró y cada fusión la volvió a regenerar al resolver conflictos
     - La vista ``doc/engineering/document-disposition.rst`` y el índice ``doc/knowledge-base/index.rst`` en ``37c76d4..1f3500a``
     - 22 commits cambian la vista generada en ``37c76d4..a9ff759`` (18 hasta ``1f3500a``; después ``a3059b9``, ``0ca5cc6``, ``12d50d1`` y ``1cc10f2``); la vista de ``3d15d17`` contó un archivo que solo se versionó en ``d9f02ac``; la :doc:`coordinación de agentes </project-management/agent-coordination>`, §5, reserva los índices compartidos a un único responsable
     - Conflictos repetidos en cada integración, resueltos sin pérdida; un commit intermedio (``3d15d17``) no pasaría el gate ``docs`` por sí solo; ninguna fila perdida (vista regenerada y verificada en ``1f3500a``)
     - En lo que queda de la 1.4.1, los frentes entregan sus filas de disposición y entradas de índice como propuesta y el coordinador las aplica con una sola regeneración por integración
     - Propuesta para la coordinación de agentes, §5: las filas del CSV de disposición y las entradas de los índices de la base de conocimiento son autoridad transversal del coordinador; el contexto de cada ejecución no autoriza a los frentes a editarlas
     - Regla preventiva aplicada en la :doc:`coordinación de agentes </project-management/agent-coordination>`, §5 («Filas de disposición e índices de la base de conocimiento»)
     - La acción correctiva se registró en ``5c0256e`` y el mismo frente regeneró después la vista (``0ca5cc6``); la regla preventiva rige desde ``a9ff759`` y no hay frentes activos que editen la vista; su eficacia no está demostrada en la 1.4.1 y se comprueba en la siguiente ejecución con agentes; la vista coincide con el CSV (``document_disposition --check-output``). En la 1.4.2 la regla rige desde el reparto (RUN-1.4.2) y su eficacia se mide en I142-151b: hasta ``dd03102``, una regeneración de la vista, por la coordinación (``f797d18``), y ningún frente la commiteó. En la 1.4.2 la regla rigió desde el reparto (RUN-1.4.2): en ``3a96c90..3979a6c`` la vista solo cambia en cuatro commits de integración de la coordinación, una regeneración por punto de integración (``f797d18``, ``541c955``, ``a250e61`` y ``e316eab``), ningún commit de los frentes (30 en ``3a96c90..a250e61`` y los de las correcciones) toca la vista, el CSV ni el índice, y ninguna fusión tuvo conflictos en ellos; la auditoría de coordinación (QA142-S, §184) lo confirma y deja como residuos la mezcla de regeneración y cambios semánticos (S-08), commits intermedios que no pasan ``docs`` (S-09) y delegaciones secuenciales de autoridades compartidas (S-07). Eficacia demostrada para las regeneraciones; no para los commits intermedios, que empeoraron (QA142-S-09, S-17): la acción preventiva de la :doc:`coordinación de agentes </project-management/agent-coordination>`, §5, se amplía con la integración de documentos nuevos en el mismo commit de fusión y su eficacia se comprueba en la siguiente ejecución con agentes. El incumplimiento histórico de la 1.4.1 se conserva Verificación de la 1.4.3: ``integration-consistency`` aporta evidencia discriminante (sonda de tres defectos, ``results/synthetic-probe-three-defects.tsv``; línea de la 1.4.2: 17 de 26 commits fallan), pero en la línea de la 1.4.3 dos fusiones (``2d0082b`` y ``065758e``) fallaron en enlaces antes del endurecimiento del guion de integración en ``7368367`` (I143-88; auditoría de coordinación, hallazgo de coordinación n.º 9): la medida no se demostró eficaz para toda la línea de la 1.4.3; la línea se mide al cierre (I143-91) y la decisión de cierre queda para una ejecución posterior con evidencia
     - Abierto
     - Rige en cada ejecución con agentes que añadan documentos
     - ``NONCOMPLIANT``: hecho consumado en la 1.4.1; acción preventiva eficaz para las regeneraciones en la 1.4.2 y ampliada para los commits intermedios, por comprobar
   * - I143-88
     - Al integrar ``ws/semantic-document-identity`` (``2d0082b``), que renombra los documentos de arquitectura desde ``b76c634``, el árbol integrado conservaba en ``doc/project-management/agent-coordination.rst`` tres enlaces ``:doc:`` a ``/architecture/00-vocabulary`` añadidos por ``ws/agent-roles-and-skills`` (integrada antes, ``387782a``); la verificación del árbol integrado (Skill ``consistent-integration``, paso 5) no se ejecutó o su fallo no impidió el commit (inferencia: los registros no permiten distinguirlo)
     - Commits *first-parent* ``2d0082b`` y ``065758e`` de ``process/agent-development-reconciliation``; tres referencias de ``doc/project-management/agent-coordination.rst``
     - ``check_links`` sobre extracciones de ``2d0082b`` y ``065758e``: «links: 3 broken» (``missing document /architecture/00-vocabulary``); ``check_integration_line.sh`` de ``.agents/workspace/integration-consistency/`` sobre ``5d15513..37adc62`` (Ejecutado el 2026-11-30): esos dos commits fallan en enlaces; ``git diff 065758e 7368367 -- doc/project-management/agent-coordination.rst`` muestra la corrección, que el mensaje de ``7368367`` no menciona
     - Dos configuraciones presentadas como integradas no satisfacen el contrato de enlaces; la corrección dependió de una fusión posterior; ningún contenido perdido
     - Aplicada en ``7368367``: las tres referencias apuntan a ``/architecture/design-vocabulary``; ``check_links`` pasa desde ese commit
     - Aplicada desde ``7368367``: el guion de integración del coordinador rechaza conflictos y marcadores y se detiene ante cualquier fallo de enlaces, navegación, cumplimiento o ``sphinx-build -W``; conservado en ``.agents/workspace/integration-consistency/scripts/`` (``merge-prepared.sh``, ``finish-integration.sh``; ``600505e``). Sonda de tres defectos que detecta, entre otros, el enlace a un documento renombrado (``results/synthetic-probe-three-defects.tsv``, ``f9362da``)
     - I143-91 (eficacia de la medida preventiva de I141-124b; esta evidencia forma parte de ella)
     - ``check-integration-line.sh`` sobre la línea de integración completa de la 1.4.3 al cierre; en ``5d15513..97b50c5`` las auditorías técnica (AT-05) y de coordinación (hallazgo de coordinación n.º 9) confirman los dos fallos y que los otros 14 commits pasan
     - Abierto
     - Rige en cada integración de la 1.4.3 que añada, renombre o retire documentos
     - ``NONCOMPLIANT``: reincidencia de la causa de I141-124b en dos configuraciones intermedias integradas, corregida en ``7368367``; acción preventiva aplicada y su eficacia por comprobar en la línea completa al cierre
   * - I143-82
     - Las asignaciones delegaron en agentes la edición de autoridades transversales (matriz, CSV y vista de disposición, índice de la base de conocimiento, plan de continuidad, inventario de mecanismos) y lanzaron en paralelo ``write_scope`` que se contenían por prefijo; la plantilla de asignación preveía esas delegaciones sin conciliarlas con la coordinación de agentes, §5 (inferencia de la auditoría de coordinación, hallazgo de coordinación n.º 1)
     - Ramas ``ws/semantic-document-identity``, ``ws/domain-and-requirements-independence`` y ``ws/architecture-revalidation`` de la 1.4.3; primera ola concurrente
     - Auditoría de coordinación, hallazgo de coordinación n.º 1 y hallazgo de coordinación n.º 2 (``.agents/workspace/independent-audit/findings/audit-coordination-97b50c5.md``): ``git diff --stat`` de cada rama sobre esas autoridades; conflicto de ``system-context.rst`` en ``7368367`` (``git show --remerge-diff``); RUN-1.4.3, INC5
     - Varias autoridades transversales con más de un responsable en la ejecución; tres regeneraciones de la vista en una rama de agente; el conflicto de INC2; sin pérdida de contenido
     - Declarado en RUN-1.4.3, INC5 (``600505e``)
     - Plantilla de asignación (``.agents/context/assignment-template.md``, ``600505e``): delegación exclusiva de una autoridad transversal para toda la ejecución, con un único responsable; para los prefijos concurrentes (hallazgo de coordinación n.º 2) no se localizó disposición
     - I143-80 e I143-200 (disposición de hallazgo de coordinación n.º 2)
     - Auditoría de coordinación de la ejecución siguiente: ninguna autoridad transversal con más de un responsable y ningún ``write_scope`` concurrente contenido por otro
     - Abierto
     - Rige en cada ejecución con agentes
     - ``NONCOMPLIANT``: delegaciones contrarias a la coordinación de agentes, §5, en la 1.4.3; acción preventiva aplicada en la plantilla y por comprobar
   * - I143-202
     - El guion de fusión del coordinador no se detenía ante un conflicto ni ante un fallo de comprobación hasta ``065758e`` (RUN-1.4.3, «Coordinación» e INC2)
     - ``e3d9b90`` (fusión con marcadores, sustituida por enmienda) y las fusiones ``2d0082b`` y ``065758e``
     - RUN-1.4.3, INC2 (``600505e``); auditoría de coordinación, hallazgo de coordinación n.º 5 y hallazgo de coordinación n.º 9, y comprobación de ``e3d9b90`` con ``git grep -l '^<<<<<<< '`` (``.agents/workspace/independent-audit/findings/audit-coordination-97b50c5.md``)
     - Cambios acumulados sobre configuraciones con errores de verificación; dos fusiones con enlaces rotos (I143-88)
     - Conflicto resuelto y enlaces corregidos en ``7368367``
     - Desde ``7368367`` el guion rechaza conflictos y marcadores y se detiene ante cualquier fallo; conservado en ``.agents/workspace/integration-consistency/scripts/`` (``600505e``)
     - I143-88, I143-91
     - ``check-integration-line.sh`` sobre la línea completa de la 1.4.3 al cierre
     - Abierto
     - Rige en cada integración
     - ``NONCOMPLIANT``: conducta de la ejecución de la 1.4.3 hasta ``065758e``; acción preventiva aplicada y su eficacia por comprobar al cierre
   * - I143-211b
     - El coordinador enmendó dos commits de la rama de trabajo antes de publicarlos: ``614e13c`` (para incluir la vista regenerada) y ``e3d9b90`` (fusión con marcadores de conflicto)
     - Rama ``process/agent-development-reconciliation``: ``614e13c`` → ``b76c634`` y ``e3d9b90`` → ``7368367``
     - Auditoría de coordinación, hallazgo de coordinación n.º 5 (``git reflog``, ``git cat-file -t`` de los objetos originales); ``.agents/context/common.md``, §4 («reescribir historia» prohibido, sin excepción para commits no publicados); RUN-1.4.3, INC2 e INC4 (``600505e``)
     - La historia local de la rama de trabajo no conserva los dos commits originales, que solo existen como objetos inalcanzables expuestos a ``git gc``; la primera enmienda no se declaró hasta la auditoría. Si «historial legítimo» (§211) excluye commits locales no publicados, la conducta no incumpliría el §211 pero sí el contexto común: decisión de la coordinación
     - Declaradas en RUN-1.4.3 (INC2 e INC4)
     - Propuesta de la auditoría (hallazgo de coordinación n.º 5): decidir si la regla admite enmiendas locales no publicadas, escribirlo en ``common.md`` y conservar la evidencia de los objetos originales
     - Decisión de la coordinación sobre la regla
     - Ninguna enmienda en la línea de integración restante de la 1.4.3 (``git reflog`` al cierre)
     - Abierto
     - Rige en cada ejecución
     - ``NONCOMPLIANT``: dos enmiendas de commits no publicados en la 1.4.3, contra el contexto común; acción preventiva por decidir

.. compliance-noncompliance:end

5.4 Controles del verificador de cumplimiento (1.2.1, §96 y §111)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Cada regla nueva se anuló en el árbol de trabajo con un guion fuera del repositorio, se ejecutaron las pruebas de ``tests/tools/governance/`` y se restauró; ninguna expectativa se cambió y los archivos restaurados son idénticos a la copia previa (``cmp``). Fallo previo: con las reglas nuevas, la matriz de ``267451a`` daba 50 problemas (clases ausentes y sin población declarada); el verificador de ``3dcf0c4`` falla 4 pruebas y da 6 errores ante las matrices RST de las pruebas nuevas.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Regla
     - Anulación
     - Falló
     - Restaurado
   * - R1 Clase del §92 en ``NOT_VERIFIED``
     - Desactivada
     - 4 de 141
     - 141
   * - R2 Clase del §95 en ``PARTIAL`` y ``PENDING``
     - Desactivada
     - 6 de 141
     - 141
   * - R3 «Diferida deliberadamente» en ``DEFERRED``
     - Desactivada
     - 2 de 141
     - 141
   * - R4 «Acción correctiva:» en ``NONCOMPLIANT``
     - Desactivada
     - 2 de 141
     - 141
   * - R5 Población declarada
     - Desactivada
     - 6 de 141
     - 141
   * - R6 Tratamiento de la correspondencia
     - Desactivada
     - 2 de 141
     - 141
   * - R7 Remisiones de la correspondencia
     - Desactivada
     - 2 de 141
     - 141
   * - R8 Citas de cambios en los dos sentidos
     - Desactivada
     - 4 de 141
     - 141
   * - R9 Veredicto frente a un cambio que cubre la ejecución
     - Desactivada
     - 8 de 141
     - 141
   * - R10 Cambio que afecta a una obligación inexistente
     - Desactivada
     - 2 de 141
     - 141
   * - R11 Vigencia del cambio
     - Desactivada
     - 4 de 141
     - 141
   * - R12 Cambio duplicado
     - Desactivada
     - 2 de 141
     - 141
   * - R13 Estado consolidado de los criterios
     - Desactivada
     - 2 de 141
     - 141
   * - R14 Numeración de los criterios
     - Desactivada
     - 4 de 141
     - 141
   * - R15 Criterio sin obligación
     - Desactivada
     - 2 de 141
     - 141
   * - R16 Evidencia de un criterio
     - Desactivada
     - 2 de 141
     - 141
   * - R17 Vigencia derivada en las métricas
     - Siempre «sin cambios»
     - 3 de 141
     - 141
   * - R18 Métricas generadas
     - Sin comparar
     - 8 de 141
     - 141
   * - R19 Tabla no uniforme rehúsa
     - Desactivada
     - 2 de 151
     - 151
   * - R20 Documento no resoluble o no interpretable rehúsa
     - Excepción no capturada
     - 4 de 149
     - 149
   * - R21 Correspondencia leída de la estructura común
     - Cualquier tabla
     - 7 de 149
     - 149
   * - R22 Vistas en el formato del documento
     - Siempre Markdown
     - 14 de 149 (8 fallos y 6 errores)
     - 149
   * - R23 Registro de cada ``NONCOMPLIANT`` (1.3.0, §106)
     - Desactivada
     - 2 de 175
     - 175
   * - R24 Vocabulario de la resolución
     - Desactivada
     - 2 de 175
     - 175
   * - R25 «Abierto» solo con ``NONCOMPLIANT``
     - Desactivada
     - 2 de 175
     - 175
   * - R26 «Resuelto» con acción preventiva y verificación
     - Desactivada
     - 4 de 175
     - 175
   * - R27 Aplicabilidad actual declarada
     - Desactivada
     - 2 de 175
     - 175
   * - R28 Estado resultante igual al de la obligación
     - Desactivada
     - 2 de 175
     - 175
   * - R29 Registro de una obligación inexistente
     - Desactivada
     - 2 de 175
     - 175
   * - R30 Registro duplicado
     - Desactivada
     - 2 de 175
     - 175
   * - R31 Incumplimiento sin tabla de registros (auditoría integral de la 1.3.0, QA130-03)
     - Tabla opcional aunque haya obligaciones ``NONCOMPLIANT``
     - 2 de 177
     - 177

Controles sobre una copia de la matriz real: con I120-05a de nuevo en ``NONCOMPLIANT`` falla R9 («AC-01 (Excepción) covers its execution»); sin la tabla de cambios, R8 informa siete citas a cambios no registrados; restaurada, ``OK``. Lectura de la matriz real con los lectores comunes frente al análisis anterior por líneas: mismas filas en las cuatro tablas, y solo se pierden las marcas de formato de las celdas (código, enlaces). R23 a R30 (1.3.0, §106) se anularon igual, con un guion fuera del repositorio sobre ``tools/governance/compliance_noncompliance.py`` restaurado idéntico (``cmp``). Defecto previo: en ``d1e0363`` I121-30 era ``NONCOMPLIANT`` sin registro en este §5.3, que además no era una tabla verificada. Sobre una copia de la matriz: sin el registro de I121-30, R23 informa «I121-30 is NONCOMPLIANT without a noncompliance record»; con su estado resultante cambiado a ``SATISFIED``, R28 lo rechaza; restaurada, ``OK``. Límite inicial, corregido en la 1.3.0 por R31 (``817d0cf``, auditoría integral QA130-03): la tabla era opcional y una matriz sin las marcas ``compliance-noncompliance`` no se comprobaba; desde R31 solo puede faltar si no hay obligaciones ``NONCOMPLIANT``.

5.5 Poblaciones históricas recalculadas (1.2.1, §18)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Recalculadas el 2026-11-28 sobre ``3dcf0c4``; las referencias son las del §18 de la 1.2.1 y no se imponen. Orden del producto: ``uv run python -m tools.requirements.check_requirements_model`` y ``requirements_sources.use_case_rows``.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Unidad
     - Referencia
     - Recalculado
     - Fuente
     - Diferencia
   * - UC (aceptados / candidatos / retirados)
     - Identificador
     - 43 (38 / 3 / 2)
     - 43 (38 / 3 / 2)
     - Verificador de requisitos
     - —
   * - Flujos básicos / alternativos / de excepción (total)
     - Flujo
     - 41 / 310 / 86 (437)
     - 41 / 310 / 86 (437)
     - Ídem
     - —
   * - Pasos de flujos básicos
     - Paso
     - 213
     - 213
     - Ídem
     - —
   * - BR, SUP, FR preliminares
     - Regla, requisito
     - 55, 76, 133
     - 55, 76, 133
     - Ídem
     - —
   * - Decisiones, riesgos, criterios de aceptación
     - ``D-n``, riesgo, criterio
     - 28, 42, 137
     - 28, 42, 137
     - Ídem
     - —
   * - Tipos de productos de trabajo / contratos / con ejemplos
     - Tipo
     - 43 / 40 / 35
     - 48 / 48 / 47 cualificados con ejemplos
     - Modelo de productos, §21
     - Cinco tipos nuevos (requisito de stakeholder y la descomposición de los registros de gestión); la fila Total de la 1.2.0 contradecía sus filas
   * - Estándares propuestos / condiciones normativas / automatizables
     - Estándar, condición
     - 7 / 91 / 23
     - 7 (revisados) / 103 / 25 integradas, 4 bajo demanda y 25 candidatas (clases medidas sobre el código integrado; normativa, §5)
     - Normativa, §8 a §10
     - Regla de población por obligación evaluable
   * - Obligaciones operativas registradas
     - Obligación
     - 406
     - 408 de la 1.0.0 a la 1.2.0, más 137 de la 1.2.1
     - §5.1
     - Dos separaciones históricas (I100-05g/h, I111-91a/b) y dos de la 1.2.1 (I121-06a/b, I121-31a/b)
   * - Responsabilidades mezcladas
     - Hallazgo
     - 11
     - 12
     - Inventario de mecanismos, §13
     - Una nueva (lectura y escritura dentro del verificador de requisitos)
   * - Pruebas recogidas / satisfactorias / deseleccionadas
     - Prueba
     - 802 / 787 / 15
     - Medidas por población en el modelo de verificación, §12.5; las de la configuración publicada, en su registro de cierre (I121-114)
     - Registros de ``run_checks.py``
     - Crecimiento de infraestructura; las 561 del producto sin cambios
   * - Gates
     - Verificación
     - 7
     - 7
     - ``run_checks.py``
     - —

6. Historia de esta autoridad
-----------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Momento
     - Cambio
   * - Instrucción 1.1.0
     - Matriz de la 1.0.0 en 32 ámbitos, con el estado al iniciar y tras la 1.1.0 (``succession/compliance-1-0-0.md``, conservada en el historial de Git)
   * - Instrucción 1.1.1
     - Renombrada a ``compliance-matrix.md`` y trasladada a ``project-management/``; obligaciones individuales de la 1.0.0, la 1.1.0 y la 1.1.1; vista por ámbitos derivada por mecanismo. Los 32 ámbitos ejecutivos se conservan como nombres de ámbito; se añaden los ámbitos de las instrucciones posteriores
   * - Instrucción 1.2.0
     - Unidad corregida (§77 a §81): la obligación individual sustituye al apartado (§1). Los 280 apartados de la 1.0.0, la 1.1.0 y la 1.1.1 se reconcilian, uno por uno y en tres lotes, en 287 obligaciones, 20 apartados sin obligación propia y 10 reiterados, con la correspondencia del §4.1 y el recuento del §5.1; nada se renumera y las subdivisiones usan sufijos. Los estados se revisan abriendo la evidencia de cada fila; respecto de la 1.1.1 cambian así: (1) de ``SATISFIED`` a ``PARTIAL``, porque la evidencia era la existencia de un documento sin el contenido exigido: I100-23, I100-28, I100-29, I100-32, I100-34, I100-36, I100-38, I100-42, I100-43, I110-14, I110-18, I110-39, I110-55, I110-70, y las partes nuevas I100-30b e I110-11b; (2) de ``SATISFIED`` a ``PENDING``: I100-46 (no hay evaluación registrada de tablas de decisión ni de las demás representaciones); (3) de ``SATISFIED`` a ``NOT_VERIFIED``, porque no hay registro comprobable: I100-60 (estado previo del repositorio destino), I110-03b (revisión terminológica), I111-91, I111-99, I111-100 e I111-101 (la respuesta final de la 1.1.1 no se versionó), y las conductas sin rastro en Git separadas de sus apartados (I100-05d, I100-05g, I100-06c, I110-04f, I110-04i, I110-05b, I111-05e, I111-05h, I111-06b); (4) de ``SATISFIED`` a ``NONCOMPLIANT``: I111-89b, porque la recomendación de la 1.2.0 se emitió con una condición del §89 no cumplida; (5) de ``PARTIAL`` a ``SATISFIED`` o a otro estado por separar lo que es de otra obligación: I100-72 (Linux ``SATISFIED`` en I100-72a; Windows ``DEFERRED`` en I100-72b, porque la propia 1.0.0 aplaza la campaña), I100-96 e I110-80 (la obligación es informar estados reales y se cumplió; cada componente del estado objetivo se evalúa en su obligación), I111-12 (los campos de cada registro pertenecen a I110-11b); (6) de ``NOT_APPLICABLE`` a obligaciones: I100-97, I110-81 e I111-102, cuya directiva final exige una propuesta y no iniciar la fase siguiente; (7) apartados que eran filas y ya no lo son: los de contexto, los criterios que repiten obligaciones (I100-84, I100-85, I100-88 a I100-90, I110-71 a I110-74, I111-92 a I111-95; los ``PARTIAL`` de I100-84, I100-85, I100-89, I110-72 e I111-92 siguen visibles en las obligaciones a las que remiten) y los reiterados
   * - Instrucción 1.2.0 (obligaciones propias)
     - Se añaden con el mismo método los 138 apartados de la 1.2.0: 119 obligaciones (``I120-…``), 13 apartados sin obligación propia y 17 reiterados, cuyas procedencias se añaden a las filas canónicas (por ejemplo, la identidad del §4 a I100-03a). Estados con la evidencia del repositorio integrado (``2a8922c``): ``I120-05a`` es ``NONCOMPLIANT`` porque el Responsable ordenó usar subagentes (desviación autorizada); ``I120-14`` es ``PARTIAL`` por el borrado remoto rechazado (H-37); ``I120-08``, ``I120-68`` e ``I120-90`` son ``PARTIAL``; las 17 ``PENDING`` dependen del cierre de la ejecución y las actualiza quien la cierre
   * - Instrucción 1.2.1 (fase 1: modelo y revisión de veredictos)
     - §9 y §10: dimensiones independientes (§1), tabla de cambios autorizados (§4.2: AC-01 excepción de agentes en la 1.2.0, AC-02 sustitución de las restricciones de subagentes desde la 1.2.1, AC-03 aplazamiento de la corrección de los FR) y vigencia derivada (§3.1). ``I120-05a`` pasa de ``NONCOMPLIANT`` a ``SATISFIED``: la restricción original se conserva y la utilización de agentes queda cubierta por AC-01; las restricciones de subagentes de la 1.0.0, la 1.1.0 y la 1.1.1 siguen ``NOT_VERIFIED`` porque la autorización no las cubre. §87 y §88: población y estados recalculados (418 apartados; 406 obligaciones, 357/27/17/3/1/1, iguales a la referencia). §89 y §90: se separan ``I100-05g``/``I100-05h`` (vigencia distinta) e ``I111-91a``/``I111-91b`` (evidencia y estado distintos), y se añaden criterios explícitos con consolidación comprobada (§4.3). §91: tratamiento «Reiterada con cambio de alcance» (I120-63, I120-65). §92 a §95: cada obligación no satisfecha declara su clase en «Pendiente»; análisis de los incumplimientos en el §5.3; ``I111-91b`` pasa a ``SATISFIED`` con evidencia de ``2409ffe``; ninguna ``NOT_VERIFIED`` histórica tiene evidencia recuperable. §96: el verificador comprueba además población declarada, clasificación, correspondencia, cambios autorizados, criterios y métricas, con una prueba y un control de anulación por regla. Corregidas las rutas trasladadas de I100-09 e I100-79 y la cifra de ``PENDING`` del §5.1. Los veredictos de la 1.2.0 que dependen del trabajo en curso de la 1.2.1 y las obligaciones propias de la 1.2.1 se añaden en la fase 2
   * - Instrucción 1.2.1 (fase 2: veredictos con el trabajo integrado y obligaciones propias)
     - Sobre ``3dcf0c4``, con todos los frentes integrados. 1.2.0: I120-68 e I120-59 pasan a ``SATISFIED`` con el trabajo de la 1.2.1 (regla de veredicto del §1); I110-39 a ``SATISFIED``; I110-55 con criterios; I120-123 e I120-126 con la nota de ``dd9523d`` frente a ``2a7e964`` (H-39); I120-129 a I120-137 citan el informe retirado por Git y RUN-1.2.0; AC-01 cita la ruta histórica; AC-04 registra la sustitución de la relación Provider–Consumer (I110-26, I110-30). §91: los 25 tratamientos «Reiterada» revisados uno a uno, tres con cambio de alcance. 1.2.1: 152 apartados, 135 obligaciones y 20 apartados sin fila (§5.1); las que dependen de la verificación final, el clon limpio, la auditoría independiente, la integración, la publicación, el cierre de ramas y la respuesta final quedan ``PENDING`` para el cierre. El verificador lee la matriz en Markdown o RST (``2a19894``); controles en el §5.4; poblaciones recalculadas en el §5.5
   * - Instrucción 1.3.0 (reconciliación de obligaciones)
     - Sobre ``d1e0363`` (rama de trabajo, con los cuatro frentes de preparación, el traslado y los seis lotes integrados). §104 a §109: 157 apartados, 144 obligaciones (``I130-…``), 9 apartados sin fila y 9 reiterados (§5.1), con veredictos sobre los artefactos de ``d1e0363``; las que dependen del cierre (auditoría integral, clon limpio, verificación final, publicación, cierre de ramas, registro de ejecuciones, plan de continuidad y respuesta final) y las que evalúan esta reconciliación, aún no integrada, quedan ``PENDING`` o ``PARTIAL``. Reconciliación focalizada (§104), sin revisar de nuevo los 545 registros: I121-135 pasa a ``SATISFIED`` (publicación de la 1.2.1 asentada en ``6dfd8ae``, §105); AC-05 (reutilización, §38) y AC-06 (traslado y conversión, §50) registran como cambiadas después de su ejecución I121-85 e I120-05j; AC-02 cita la confirmación de la 1.3.0, §9; I120-14 e I120-128 citan el nuevo HTTP 403; I110-70 y su criterio, el recuento de metadatos en RST; I121-99, DN-08 resuelta; I110-03b sigue ``PENDING`` con la propuesta de criterio terminológico (§108); I121-89 e I121-94 reclasifican lo que falta (I111-90 no se divide porque no afecta al trabajo actual, §107; el análisis queda fuera del alcance, §156); las identidades I100-03a, I100-03b, I110-03a, I110-03b e I111-04 añaden las procedencias de la 1.2.1, §5, y la 1.3.0, §4. §106: el §5.3 pasa a ser tabla verificada con acción preventiva, estado de resolución y aplicabilidad actual, e incorpora I121-30, que faltaba; I111-89b, I120-05a e I121-30 quedan «Resuelto» sin cambiar su veredicto, e I100-33 «Abierto»
   * - Instrucción 1.4.0 (reconciliación de obligaciones)
     - Sobre ``261d966`` (rama ``analysis/product-vision-and-domain``, con los seis frentes de agentes integrados y Mermaid retirado). §176 a §178: 233 apartados, 157 obligaciones (``I140-…``), 36 apartados sin fila y 48 reiterados (§5.1); los cierres pendientes quedan ``PENDING`` con la condición exacta; la validación nativa en Windows de la ubicación de FFmpeg es ``PARTIAL`` por bloqueo real del entorno. Reconciliación focalizada: I100-23, I100-28, I100-29 e I100-44 pasan a ``SATISFIED`` con el análisis de la 1.4.0 y sus criterios; I100-46 pasa de ``PENDING`` a ``PARTIAL``; I100-38, I100-42, I100-43 e I100-45 reducen lo pendiente; evidencia actualizada en I100-03a, I100-27, I100-49, I100-50, I100-66, I110-38, I121-43, I121-94, I130-54, I130-80, I130-91, I130-92 e I130-117 (``.md`` de ``doc/``: 59 → 0; Mermaid: 22 → 0; build de FFmpeg fuera del árbol; decisión §27.3 resuelta). Cambios autorizados: AC-07 (sustitución de la conservación de Mermaid) y AC-08 (RST único y retirada de MyST); AC-02 a AC-05 citan su confirmación en la 1.4.0. Incumplimientos: los históricos se conservan con su aplicabilidad actualizada; nuevo I140-158 (colisión de ADR-0039 entre dos frentes), corregido y resuelto con su acción preventiva (coordinación de agentes, §5). La identidad del §7 se añade a las procedencias de I100-03a, I100-03b, I110-03a, I110-03b e I111-04
   * - Instrucción 1.4.1 (reconciliación de obligaciones)
     - Sobre ``1f3500a`` (rama ``research/multimedia-and-local-inference``, con los ocho frentes de investigación y reconciliación integrados; el inventario de referencias, en curso). §11: publicación de la 1.4.0 asentada (``6c8fa8f``; 145 → 148 obligaciones I140 ``SATISFIED`` y tres de la respuesta final ``NOT_VERIFIED``) y corrección focalizada de cifras desactualizadas (BRF-01 a BRF-12; poblaciones del modelo conceptual; ``ab88299``). 166 apartados, 136 obligaciones (``I141-…``), 12 apartados sin fila y 28 reiterados, 2 de ellos reiterados en parte (§5.1); las que dependen del cierre o del inventario quedan ``PENDING`` con la condición exacta; ``PARTIAL``: escenario de referencia, configuración inicial, trabajo existente, poblaciones, Opal, privacidad y productos de trabajo. Incumplimiento nuevo: I141-124b (regeneraciones repetidas de la vista de disposición), abierto con su acción correctiva y una preventiva propuesta (§5.3). AC-02 y AC-04 citan su confirmación en la 1.4.1; la terminología del §6 se añade, con cambio de alcance, a las procedencias de I100-03a, I100-03b, I110-03a e I110-03b. Reconciliación de la coordinación tras integrar el inventario, la continuidad (§14) y RUN-1.4.1: I141-08b, I141-13, I141-14, I141-133, I141-162a e I141-163 pasan a ``SATISFIED``; I141-07 sigue ``PARTIAL`` (estado inicial de *stash*, *worktrees* y hooks no registrado); I141-124b, con la regla preventiva aplicada en la coordinación de agentes, §5, y abierto hasta comprobar su eficacia (QA141-05). Auditoría independiente sobre ``a9ff759`` (QA141-01 a QA141-18, RUN-1.4.1): I141-04 e I141-137 a I141-140 pasan a ``SATISFIED``
   * - Instrucción 1.4.2 (reconciliación de obligaciones)
     - Asentamiento de la coordinación al reanudar (``24ef86f``): publicación de ``3a96c90`` comprobada; I141-144c e I141-145 pasan a ``SATISFIED``; I141-01b, I141-146, I141-164 e I141-165 pasan a ``NOT_VERIFIED`` porque la respuesta de cierre no se versiona (124 / 0 / 9 / 2 / 1 frente a la tabla 122 / 6 / 5 / 2 / 1 del §10 de la instrucción, que era el estado de ``3a96c90``). Obligaciones de la 1.4.2 sobre ``dd03102`` (rama ``research/model-resources-and-native-integration``, con los diez frentes de la primera ola y la cobertura y las decisiones de la segunda integrados; inventario en curso): 192 apartados, 104 obligaciones (``I142-…``), 10 apartados sin fila y 87 reiterados, 3 de ellos reiterados en parte (§5.1); las que dependen del cierre, del inventario o de la cobertura de los 75 grupos quedan ``PENDING`` con la condición exacta; ``PARTIAL``: poblaciones y referencias locales, a la espera del inventario. I141-124b sigue ``NONCOMPLIANT`` y «Abierto»: su registro (§5.3) añade la medición parcial de la 1.4.2 y la eficacia se evalúa en I142-151b. AC-02 y AC-04 citan su confirmación en la 1.4.2
   * - Instrucción 1.4.3 (reconciliación de obligaciones)
     - Sobre ``37adc62`` (rama ``process/agent-development-reconciliation``, con diez actividades integradas; segunda pasada de preservación, continuidad y métricas, auditorías independientes, configuración limpia, cierre y publicación en curso). 232 apartados, 133 obligaciones (``I143-…``), 15 apartados sin fila y 88 reiterados (§5.1). §13: la población de la 1.4.2 que declara la instrucción (91 / 7 / 6) es la anterior al asentamiento de ``c882fdf`` (93 / 11 / 0). I141-124b se conserva sin cambios en el §4 y el §5.3; la eficacia de su medida preventiva es ``PARTIAL`` en I143-91 con la evidencia discriminante de ``integration-consistency`` y falta su ejecución sobre la línea de la 1.4.3 al cierre. Incumplimiento nuevo: I143-88 (dos fusiones intermedias con referencias rotas a un documento renombrado, corregidas en ``7368367``), abierto con su acción preventiva propuesta (§5.3). AC-02 y AC-04 citan su confirmación en la 1.4.3
   * - Instrucción 1.4.3 (obligaciones, segunda fase)
     - Sobre ``3ccdddd`` (con la segunda pasada de preservación, continuidad y métricas, configuración limpia, cuatro auditorías independientes y sus correcciones integradas): las filas I143 ``PENDING``, ``PARTIAL`` y ``NOT_VERIFIED`` se recomprueban con la evidencia de esas actividades y de RUN-1.4.3; las que dependen del cierre (frontera y métricas finales, línea de integración, gates y clon limpio de cierre, publicación, respuesta y veredicto) siguen ``PENDING`` o ``PARTIAL`` y se completan en el commit de evidencia de cierre. Incumplimientos nuevos con registro «Abierto» (§5.3): I143-82 (autoridades transversales delegadas, hallazgo de coordinación n.º 1 y hallazgo de coordinación n.º 2), I143-202 (fusiones que siguieron tras conflicto y fallos, INC2) e I143-211b (dos enmiendas de commits no publicados, hallazgo de coordinación n.º 5); I143-88 añade su acción preventiva. I141-124b conserva su veredicto y su resolución «Abierto»: su registro añade la verificación de la 1.4.3
   * - Instrucción 1.4.3 (obligaciones, cierre)
     - Sobre la candidata de cierre ``6e052e0``: gates de cierre y clon limpio (``closure-1-4-3-checks.json`` y ``closure-1-4-3-clean-clone.json``, versionados en el commit de evidencia de cierre) y línea de integración de la 1.4.3 (30 commits, 27 pasan). Pasan a ``SATISFIED`` I143-06a, I143-90, I143-193, I143-207, I143-212, I143-213 e I143-227; I143-89 e I143-91 quedan ``PARTIAL`` («Diferida deliberadamente»: tres fusiones dependieron de una corrección posterior); la publicación (I143-214) y la respuesta final y su veredicto (I143-230, I143-231) quedan ``PENDING`` y se verifican al reanudar en la ejecución siguiente. Los veredictos de I143-82, I143-202 e I143-211b los acepta la coordinación. I141-124b sigue abierto
