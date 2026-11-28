.. _standards-index:

=========
Normativa
=========

:Responsabilidad: autoridad normativa propia de ehangor: distinguir las piezas normativas, fijar el contrato que cumple cada estándar y cómo se verifica cada una de sus condiciones, y catalogar los estándares vigentes o propuestos con la necesidad que satisface cada uno.
:Estado: propuesta normativa establecida en la instrucción ehangor 1.2.0 (§55 a §59) y revisada individualmente en la 1.2.1 (§50 a §56, §99 y §100): vocabulario de estados (§7), población de condiciones (§8), estado de cada estándar (§9), condiciones automatizables (§10) y decisiones pendientes (§11); reconciliada con la 1.3.0 (§45 a §56 y §113), 2026-11-28: disposiciones autorizadas separadas de las propuestas en cada decisión (§11), RF11, RQ12 y RQ13 (§8) y protección efectiva de ramas (DN-09). **Ningún estándar está aprobado como conjunto.** Un estándar rige entero desde su aprobación por el Responsable; hasta entonces orienta el trabajo. Las condiciones cuya fuente es una disposición autorizada por el Responsable en una instrucción (1.3.0, §49 y §50) obligan por esa disposición, no por la aprobación del estándar, y se identifican en el §11. La aprobación no cambia por publicar un commit (:ref:`gestión de configuración, §6 <standards-configuration-management-6-criterios-de-gestion-de-configuracion-57>`).
:Ubicación: ``doc/standards/``, dentro de la raíz documental ``doc/`` (el directorio de normativa se trasladó desde ``docs/source/standards/`` con el resto del árbol en la instrucción 1.3.0, §76); no es una segunda raíz. Se trasladó con el resto del árbol según la :ref:`estrategia documental <engineering-documentation-strategy-16-separacion-de-cambios-111-62>`.

.. _standards-index-1-que-gobierna-y-que-no:

1. Qué gobierna y qué no
------------------------

La normativa dice **qué es obligatorio en ehangor y cómo se comprueba**. No explica por qué una práctica es buena (eso es la base cognitiva), no decide el alcance ni las prioridades (gestión del proyecto), no contiene requisitos del producto ni decisiones de arquitectura, y no es evidencia.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Autoridad
     - Responsabilidad
     - Relación con la normativa
   * - :doc:`Base de conocimiento </knowledge-base/index>`
     - Fundamentos, metodología, investigación y material de referencia
     - Un estándar cita los fundamentos como fuentes; un fundamento **no obliga** por sí mismo (§58)
   * - :doc:`Gestión del proyecto </project-management/index>`
     - Gobierno, roles, decisiones, líneas base, planes, cumplimiento de instrucciones
     - Las decisiones del Responsable (``D-n``) y las instrucciones son el origen de las políticas; la normativa no decide el alcance
   * - :doc:`Requisitos </requirements/index>`
     - Qué debe hacer el producto
     - Un estándar fija cómo se escriben y relacionan los requisitos remitiendo a sus autoridades; no contiene requisitos
   * - :doc:`Arquitectura </architecture/index>`
     - Diseño implementado, arquitectura objetivo, ADR
     - Las convenciones de código siguen en sus ADR (ADR-0011, ADR-0019); la normativa no decide arquitectura
   * - Documentación de utilización
     - Guías de uso del producto
     - No existe en esta etapa (:ref:`estrategia documental, §9 <engineering-documentation-strategy-9-estructura-candidata-con-raiz-doc-111-44-a-46>`)
   * - :doc:`Calidad </quality/index>`
     - Verificadores, experimentos y evidencia
     - La normativa fija qué condición se comprueba y con qué clase de verificación; la evidencia vive en calidad
   * - :doc:`Ingeniería </engineering/index>`
     - Caso de desarrollo, procedimientos técnicos, inventario y organización de herramientas
     - Los procedimientos de ingeniería aplican normas; la normativa no inventaría herramientas

2. Piezas normativas
--------------------

Cada término nombra una cosa distinta. **No se usan como sinónimos** (§55): un documento de esta sección es un estándar; cada condición numerada dentro de él es una norma.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Pieza
     - Definición en ehangor
     - Obliga
     - Ejemplo en ehangor
   * - Principio
     - Enunciado rector general que orienta las decisiones cuando ninguna norma concreta las resuelve. No se verifica directamente: se verifica la norma que lo concreta. Prevalece sobre las demás piezas en caso de conflicto
     - Sí, como orientación
     - «La identidad de un producto de trabajo se determina por su responsabilidad» (instrucción 1.2.0, §60); los principios del §3 de la instrucción
   * - Política
     - Decisión del Responsable que fija una intención obligatoria para un ámbito sin detallar cómo se cumple
     - Sí
     - Sin GitHub Actions (:doc:`ADR-0021 </architecture/decisions/adr-0021-tdd-and-windows-validation-without-ci>`); no crear etiquetas por instrucción operativa (instrucción 1.2.0, §14); ninguna referencia externa es dependencia (§22)
   * - Norma
     - Regla obligatoria individual, con un criterio de cumplimiento que permite decidir si se cumple
     - Sí
     - N1 del :ref:`estándar de nombres <standards-configuration-management-8-estandar-de-nombres-59>`; cada condición numerada de un estándar
   * - Estándar
     - Conjunto cohesionado de normas sobre un ámbito, con el contrato del §3 de este documento. Es la unidad documental de esta sección
     - Sí, por sus normas
     - :doc:`Gestión de configuración documental </standards/configuration-management>`
   * - Convención
     - Norma que elige una forma entre alternativas equivalentes; su valor es la uniformidad, no la corrección
     - Sí, dentro de su estándar
     - *kebab-case* en los nombres; mensajes al estilo de Tim Pope; caracteres de subrayado de los encabezados RST
   * - Directriz
     - Recomendación que orienta el juicio sin obligar. Apartarse de ella no es un incumplimiento, pero se explica si alguien lo pregunta
     - No
     - Preferir ``list-table`` para tablas largas en RST
   * - Procedimiento
     - Secuencia ordenada de pasos que aplica una o más normas, con entradas, salidas y un punto de comprobación
     - Sí, cuando un estándar lo exige
     - :ref:`Procedimiento de commit y publicación <engineering-development-case-procedimiento-de-commit-y-publicacion-stop-on-error>`; :doc:`actualización de yt-dlp </engineering/yt-dlp-update-procedure>`
   * - Técnica
     - Forma de realizar una tarea, independiente de quién la exige. No obliga por sí misma: la exige un procedimiento o un estándar
     - No
     - ``git merge-base --is-ancestor`` para comprobar la ascendencia; técnicas de BABOK v3 (:doc:`integración de marcos </knowledge-base/methodology/framework-integration>`)
   * - Plantilla
     - Estructura reutilizable para producir un producto de trabajo. Deriva del contrato del producto y no lo sustituye
     - No; obliga el contrato
     - :doc:`Plantillas metodológicas </standards/templates/index>`
   * - Criterio
     - Condición que permite decidir si algo cumple
     - — (lo usa una norma o un control)
     - Criterio de cumplimiento de una norma; criterios de promoción de ``develop`` a ``main``
   * - Control
     - Mecanismo o actividad que comprueba un criterio y actúa sobre el resultado: bloquea, avisa o registra. Un *gate* es un control que bloquea el avance
     - —
     - Hook ``commit-msg``, hook ``pre-push``, las siete verificaciones de ``tools/verification/run_checks.py``, revisión del Responsable
   * - Evidencia
     - Registro que demuestra que un hecho ocurrió o que un criterio se cumplió
     - —
     - Registro de cierre con códigos de salida (:ref:`política de evidencia <quality-verification-model-9-politica-de-evidencia>`)

**Fundamento frente a obligación (§58).** Un fundamento de la base de conocimiento explica qué significa un concepto o qué recomienda una fuente; una norma de ehangor es una decisión propia. Un estándar cita sus fuentes, pero **no atribuye a BABOK, PMBOK 8, UML ni GRAPPLE convenciones decididas para ehangor**: cuando una regla es propia, el estándar lo dice.

**Prevalencia.** Ante un conflicto: la instrucción vigente del Responsable, después los principios, las políticas, los estándares y los procedimientos; las directrices nunca prevalecen sobre una norma. La referencia metodológica ``kaupamex-docs`` declara la misma precedencia del principio sobre estándares y procedimientos (:ref:`análisis de kaupamex-docs, §8 <knowledge-base-research-kaupamex-analysis-8-estructura-normativa-110>`). Un conflicto encontrado se registra como hallazgo; no se resuelve editando la pieza de menor rango para que coincida.

.. _standards-index-3-contrato-de-un-estandar:

3. Contrato de un estándar
--------------------------

Cada estándar de esta sección declara los doce elementos del §58 de la 1.2.0 y, desde la 1.2.1 (§52), sus **fundamentos**, en este orden:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Qué responde
   * - Propósito
     - Qué necesidad satisface (§57: no hay norma sin necesidad identificada)
   * - Alcance
     - Dónde se aplica y dónde no
   * - Autoridad
     - Quién lo aprueba y quién lo aplica
   * - Fundamentos
     - Qué fuente primaria leída respalda cada regla, con su localizador (ruta y línea, sección o capítulo), y qué reglas son **convención propia**. Una fuente no disponible se declara como tal y no se cita
   * - Elementos sujetos
     - Qué artefactos, actos o mecanismos gobierna
   * - Condiciones
     - Las normas, numeradas dentro del estándar
   * - Excepciones
     - Casos que no cumplen una condición sin incumplir el estándar, con su justificación
   * - Relaciones
     - Autoridades a las que remite y que no duplica
   * - Criterios de cumplimiento
     - Cómo se decide que cada condición se cumple
   * - Procedimiento de aplicación
     - Pasos o procedimiento existente que lo aplica
   * - Mecanismos de verificación (instrumentos)
     - Control u orden que comprueba cada condición y su clase (§4)
   * - Evidencia
     - Qué queda registrado y dónde
   * - Condiciones de revisión
     - Cuándo se revisa el estándar

Correspondencia con la lista de la 1.2.1, §52: «criterios» son los criterios de cumplimiento e «instrumentos», los mecanismos de verificación. Los elementos sujetos se conservan porque delimitan el alcance.

Las condiciones de cada estándar se presentan en tablas con los atributos del §8; así los elementos «condiciones», «criterios de cumplimiento» y «mecanismos de verificación» se leen juntos. **Los identificadores de condición (**\ ``G1``, ``N1``\ **…) son locales a su estándar**: sirven para citarlas, no son un sistema de identificadores globales (§65).

4. Clases de verificación
-------------------------

Cada condición declara cómo se comprueba (§59). **No se automatiza con expresiones regulares lo que exige juicio**: un mecanismo ejecutable solo comprueba lo que puede determinar válidamente.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Significado
     - Ejemplo
   * - Automática integrada
     - **Control implementado**: un mecanismo ejecutable versionado la decide con un código de salida y se ejecuta sin que nadie tenga que recordarlo, porque lo invoca un hook, una de las siete verificaciones o ``pytest``. Se indica el mecanismo
     - Longitud del asunto del commit (``tools/repository/check_commit_message.py`` en ``commit-msg``)
   * - Automática bajo demanda
     - Un mecanismo ejecutable versionado la decide con un código de salida, pero solo se ejecuta cuando un procedimiento lo pide. Es un instrumento, no un control: un incumplimiento pasa inadvertido si el procedimiento no se sigue
     - ``tools/repository/git_hooks.py check``; ``tools/documentation/document_disposition.py``
   * - Automática (candidata)
     - **Automatizable**: es decidible por una orden, pero no hay mecanismo versionado ni control que la ejecute. Se indica la orden; se cuenta aparte, nunca como verificación existente
     - Identidad de autor y *committer* de los commits nuevos
   * - Revisión semántica
     - Exige juicio sobre el significado; la hace un rol con criterio explícito
     - Asunto en imperativo; que un nombre describa la responsabilidad
   * - Evidencia experimental
     - Se demuestra ejecutando algo y conservando el resultado
     - Verificación desde un clon limpio
   * - Aprobación
     - Depende de una decisión del Responsable registrada
     - Promoción de ``develop`` a ``main``
   * - Externa
     - Depende de condiciones fuera del repositorio
     - Política de red del entorno; configuración de GitHub

.. _standards-index-5-catalogo-de-estandares:

5. Catálogo de estándares
-------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Estándar
     - Ámbitos (§57)
     - Necesidad que satisface
   * - :doc:`Gestión de configuración documental </standards/configuration-management>`
     - Identidad documental, gestión de configuración, nomenclatura, metadatos
     - Que cada producto de trabajo tenga una identidad estable por su responsabilidad, un estado declarado y un nombre comprobable, sin copias por instrucción operativa
   * - :doc:`Ramas, commits y hooks </standards/git-branches-commits-and-hooks>`
     - Git, ramas, hooks
     - Que ramas, integraciones, promociones a ``main`` y cierres sigan reglas comprobables sin perder historia ni identidad, ahora que existen ``develop`` y ramas temporales por responsabilidad
   * - :doc:`Representación en reStructuredText </standards/rst-representation>`
     - Referencias, metadatos y modelado en el formato canónico objetivo (§93)
     - Una sola forma por construcción RST, para que la conversión se pueda comprobar con un lector RST del verificador
   * - :doc:`Requisitos, modelado, trazabilidad y productos de trabajo </standards/requirements-and-modeling>`
     - Modelado, requisitos, trazabilidad, cualificación de productos de trabajo
     - Saber qué reglas de requisitos y modelos son obligatorias y cuáles comprueba un mecanismo, sin duplicar sus autoridades
   * - :doc:`Referencias e investigación externa </standards/references-and-external-research>`
     - Referencias, investigación externa
     - Que toda referencia sea conocimiento y no dependencia, se cite de forma comprobable y solo entre en ehangor por decisión
   * - :doc:`Verificación, calidad y evidencia </standards/verification-and-evidence>`
     - Verificación, calidad, evidencia
     - Que las reglas de verificación y evidencia tengan control, para que un falso verde o una evidencia temporal no pasen inadvertidos
   * - :doc:`Separación de responsabilidades y mecanismos de ingeniería </standards/engineering-mechanisms>`
     - Separación de responsabilidades, herramientas de ingeniería
     - Que separar o trasladar un mecanismo dependa de su responsabilidad y su contrato, no de su ubicación ni de otro repositorio

Los dieciocho ámbitos del §57 quedan cubiertos: identidad documental, gestión de configuración, nomenclatura y metadatos por la gestión de configuración; Git, ramas y hooks por su estándar; referencias e investigación externa por el suyo; modelado, requisitos, trazabilidad y cualificación de productos de trabajo por el de requisitos; calidad, evidencia y verificación por el de verificación; separación de responsabilidades y herramientas de ingeniería por el de mecanismos. La representación RST no es un ámbito del §57: la exige el §93.

**Recuento de condiciones por clase de verificación** tras la revisión de la 1.2.1, reconciliado con el código integrado en ``982765d`` y con la reconciliación de la 1.3.0 (RF11, RQ12, RQ13 y CM14, §8); las clases del estándar RST, medidas sobre ``0e2f2e1`` tras la conversión (R1, R2, R3, R6 y R15 con ``rst_standard.py``; R8 con ``check_diagrams`` para PlantUML; R14 al convertir, contada como automática candidata) (población del §8; una condición mixta cuenta en cada clase que la verifica; detalle en el último apartado de cada estándar). AI = automática integrada, AD = automática bajo demanda, AC = automática candidata, RS = revisión semántica, EE = evidencia experimental, AP = aprobación, EX = externa:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Estándar
     - Condiciones
     - AI
     - AD
     - AC
     - RS
     - EE
     - AP
     - EX
   * - Gestión de configuración documental
     - 23
     - 5
     - 1
     - 7
     - 14
     - 0
     - 2
     - 0
   * - Ramas, commits y hooks
     - 28
     - 6
     - 2
     - 8
     - 13
     - 1
     - 1
     - 2
   * - Representación en reStructuredText
     - 15
     - 11
     - 0
     - 3
     - 10
     - 0
     - 0
     - 0
   * - Requisitos, modelado, trazabilidad y productos de trabajo
     - 13
     - 4
     - 0
     - 0
     - 8
     - 0
     - 1
     - 0
   * - Referencias e investigación externa
     - 11
     - 2
     - 1
     - 0
     - 7
     - 2
     - 1
     - 1
   * - Verificación, calidad y evidencia
     - 8
     - 3
     - 0
     - 0
     - 5
     - 2
     - 0
     - 1
   * - Separación de responsabilidades y mecanismos de ingeniería
     - 9
     - 0
     - 0
     - 2
     - 7
     - 2
     - 0
     - 0
   * - **Total**
     - **107**
     - **31**
     - **4**
     - **20**
     - **64**
     - **7**
     - **5**
     - **4**

Recuento histórico de la 1.2.0, conservado como antecedente: 91 condiciones; automática 23, automática candidata 24, revisión semántica 48, evidencia experimental 8, aprobación 5, externa 4. Cada diferencia está explicada en el §8.

.. _standards-index-6-plantillas:

6. Plantillas
-------------

Las plantillas metodológicas están en :doc:`templates/ </standards/templates/index>`, preparación de ``doc/standards/templates/``. Las plantillas de presentación de Sphinx irían en ``_templates/`` en la raíz documental (objetivo ``doc/_templates/``); hoy no existe ninguna y no se crea el directorio sin una plantilla real. **Las dos responsabilidades no se mezclan** (§75): una plantilla metodológica estructura un producto de trabajo; una de presentación cambia cómo se dibuja el sitio.

.. toctree::
   :maxdepth: 1

   configuration-management
   git-branches-commits-and-hooks
   rst-representation
   requirements-and-modeling
   references-and-external-research
   verification-and-evidence
   engineering-mechanisms
   templates/index

.. _standards-index-7-estados-de-normativa-121-51:

7. Estados de normativa (1.2.1, §51)
------------------------------------

El estado de un estándar dice **en qué punto de su ciclo de vida normativo está**; no dice si la práctica lo cumple. El cumplimiento medido de cada condición se registra aparte, en la columna de evidencia de sus tablas (instrucción 1.2.1, §10: un mismo estado no representa vigencia y cumplimiento). El vocabulario es una **convención propia de ehangor**. Se apoya en dos fundamentos leídos: BABOK v3 separa la aprobación como tarea propia que obtiene el acuerdo de quien decide (5.5 *Approve Requirements*, ``babok.txt``, líneas 4700 a 4712) y pide definir quién revisa, quién aprueba y cómo se registra (3.3 *Plan Business Analysis Governance*, líneas 1962 a 1981); PMBOK 8 define la línea base como la versión **aprobada** que solo cambia por control de cambios formal (glosario, ``pmbok8.txt``, línea 18646). La referencia ``kaupamex-docs`` muestra el riesgo de un vocabulario sin criterio de paso: 48 de sus 54 documentos ``.rst`` de ``source/normativa/`` declaran ``:estado:`` con valores como ``Vigente`` (33), ``vigente`` (1), ``Aprobado`` (7), ``aprobado`` (6), ``Borrador`` (3), ``en-revision`` (2) y ``en-definicion`` (3), sin regla que diga cuándo se pasa de uno a otro (``grep -rh "^ *:estado:" source/normativa``, en ``8fa9ef9``, 2026-11-28).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Estado
     - Significado
     - Criterio de paso (cómo se demuestra)
     - Quién lo declara
   * - Propuesto
     - Existe un documento con responsabilidad y necesidad identificadas, catalogado en el §5
     - Fila en el catálogo y cabecera con ``Responsabilidad`` y ``Estado``
     - Quien lo redacta
   * - Elaborado
     - Tiene el contrato completo del §3 y cada condición tiene criterio y clase de verificación
     - Las secciones de contrato y condiciones existen y no tienen elementos vacíos
     - Quien lo redacta
   * - Fundamentado
     - Cada fundamento citado se leyó en la fuente primaria con su localizador, o se declara convención propia; ninguna regla propia se atribuye a una fuente
     - Fila «Fundamentos» del contrato con ruta y línea, sección o capítulo; fuentes no disponibles declaradas
     - Quien lo redacta
   * - Revisado
     - Revisión individual registrada: los elementos del §3 comprobados, contradicciones con otros estándares y autoridades identificadas y resueltas o registradas, defectos demostrados corregidos, condiciones con los atributos del §8
     - Nota de revisión en la cabecera del estándar con la instrucción y la fecha; fila en la tabla del §9
     - El rol que revisa
   * - Cualificado
     - Revisado y verificado por un revisor independiente del autor (:ref:`coordinación de agentes, §8 <project-management-agent-coordination-8-verificacion-independiente>`); ninguna condición queda «pendiente» salvo las que dependen de una decisión con ficha propia (§11); cada instrumento automático declarado existe y se ejecutó
     - Resultado de la verificación independiente, con el commit examinado
     - El revisor independiente; lo registra el coordinador
   * - Aprobado
     - El Responsable decide que el estándar rige
     - Decisión registrada en el :ref:`registro de decisiones <project-management-governance-8-registro-de-decisiones>` con el commit aprobado
     - Exclusivamente el Responsable
   * - Aplicado
     - Aprobado y su procedimiento de aplicación se usa en el trabajo
     - Evidencia de uso posterior a la aprobación (commits, registros)
     - El rol que lo aplica
   * - Verificado
     - Aplicado y sus controles y revisiones demuestran el cumplimiento en una configuración identificada
     - Registro con el commit, las órdenes y los resultados de cada condición
     - Quien verifica, con evidencia versionada
   * - Sustituido
     - Otro estándar asume su responsabilidad
     - Sucesor nombrado en el sustituido con fecha y motivo (:ref:`gestión de configuración, §6 <standards-configuration-management-6-criterios-de-gestion-de-configuracion-57>`)
     - El Responsable
   * - Retirado
     - Deja de regir sin sucesor
     - Motivo y fecha en su estado; su ruta no se reutiliza
     - El Responsable

**Fuente autorizada frente a aprobación del estándar** (1.3.0, §49). Una condición cuya fuente es una decisión expresa del Responsable en una instrucción vigente (por ejemplo, la raíz ``doc/`` o el formato canónico RST de la 1.3.0, §50) obliga desde esa decisión aunque su estándar no esté aprobado; la aprobación del estándar decide las demás condiciones. Aprobar una dirección general no aprueba las condiciones particulares redactadas para aplicarla: cada una se clasifica en el §11.

Los estados de propuesto a cualificado son **técnicos y metodológicos** y no exigen aprobación; la falta de aprobación no impide alcanzarlos (1.2.1, §51). Aprobado, sustituido y retirado son decisiones del Responsable. Una práctica que hoy sigue un estándar no aprobado se registra como **práctica observada conforme** en la evidencia de la condición, nunca como estado «aplicado».

**Estados de una condición.** Una condición no tiene ciclo de aprobación propio: rige con su estándar. Su estado dice si está lista para evaluarse:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Estado de condición
     - Significado
   * - Revisada
     - Tiene todos los atributos del §8; su criterio es explicable y su instrumento existe o su revisión tiene criterio explícito
   * - Pendiente
     - Le falta un atributo que depende de otra responsabilidad o de una decisión, que se nombra
   * - Sustituida
     - Su contenido lo evalúa íntegramente otra condición, que se nombra. Conserva su identificador, que no se reutiliza, y no cuenta en la población
   * - Retirada
     - Deja de regir; conserva su identificador

.. _standards-index-8-condiciones-normativas-121-53:

8. Condiciones normativas (1.2.1, §53)
--------------------------------------

**Atributos.** Cada condición declara: identidad (identificador local estable; los de la 1.2.0 se conservan), significado (el enunciado), fuente (instrucción, decisión, ADR, fundamento o convención propia), aplicabilidad (a qué elementos se aplica; por omisión, el alcance del contrato), obligatoriedad (obligatoria, condicional —solo cuando se da su supuesto— o directriz), estado (§7), criterio de cumplimiento, método de revisión (clase del §4), instrumento (mecanismo, orden o rol), evidencia (medición con su orden y fecha) y excepciones. En cada estándar se presentan en dos tablas: **definición** (identidad, significado, fuente, aplicabilidad, obligatoriedad, excepciones, estado) y **verificación** (criterio, método, instrumento, evidencia).

**Regla de población.** Las condiciones no se cuentan por viñetas ni por filas, sino por **obligación evaluable**:

1. Una condición es una obligación con un criterio propio que permite un veredicto propio.
2. Un conjunto de criterios con identidad propia y veredictos que deciden actores o métodos distintos cuenta por sus criterios; la regla que los agrupa se conserva como **regla de agregación** y no cuenta (G6 agrupa P1 a P8).
3. Una condición cuyo contenido evalúa íntegramente otra pasa a **sustituida** y no cuenta.
4. Una obligación escrita en el texto de un estándar sin fila en su tabla se añade con un identificador nuevo si obliga y su incumplimiento es observable; si solo orienta, es una directriz y no cuenta.
5. Una condición con una parte automática necesaria pero no suficiente y una parte de revisión cuenta una vez, en las dos clases.

**Diferencias con la población histórica de 91** (recuento de la 1.2.0, §5):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Diferencia
     - Condiciones
     - Efecto
     - Motivo
   * - G6 pasa a regla de agregación; P1 a P8 cuentan como condiciones
     - Ramas
     - +7
     - Regla 2: P1 a P8 ya tenían identidad, criterio y clase propios; P3 lo decide un experimento, P7 el Responsable y P1 una orden: un solo veredicto para G6 ocultaba cuál falla
   * - Nuevas G18 a G21
     - Ramas
     - +4
     - Regla 4: el §3 (forma de integrar), el §5 (resolución de conflictos), el §7 (commits por responsabilidad) y el §3 (no renombrar ramas publicadas) obligaban sin condición. G19 se incumplió en las tres integraciones con conflictos de la 1.2.0 (estándar de Git, §14)
   * - Nueva CM13
     - Configuración
     - +1
     - Instrucción 1.2.1, §34 y §41: criterio verificable contra los informes operativos versionados
   * - Nuevas R14 y R15
     - RST
     - +2
     - Regla 4: las listas numeradas citadas y las marcas leídas por el verificador (§7) y la prohibición de tablas de rejilla (§8) obligaban sin condición; R14 es necesaria para la equivalencia estructural
   * - VE3 sustituida por G15
     - Verificación
     - −1
     - Regla 3: mismo enunciado y mismo control (``pre-push`` → ``run_checks.py``)
   * - VE7 sustituida por EM4
     - Verificación
     - −1
     - Regla 3: mismo enunciado y misma evidencia (clon limpio sin referencias). RF4 y P3 usan la misma evidencia con significados distintos y se conservan
   * - **Total**
     -
     - **+12**
     - **103 condiciones** (1.2.1)
   * - Nueva RF11
     - Referencias
     - +1
     - Instrucción 1.3.0, §38, §39 y §46: la disposición vigente de reutilización obliga y su incumplimiento es observable (regla 4); revisión semántica
   * - Nuevas RQ12 y RQ13
     - Requisitos
     - +2
     - Instrucción 1.3.0, §52 y §53: identidad de FR y de BR (regla 4); revisión semántica
   * - Nueva CM14
     - Gestión de configuración
     - +1
     - Instrucción 1.3.0, §108: criterio terminológico de la documentación propia (pendiente desde la 1.1.0, I110-03b); revisión semántica
   * - **Total vigente**
     -
     - **+16**
     - **107 condiciones**

**Cambios de clase sin cambio de población:** CM7 deja la clase automática (su parte automática, la unicidad, la decide RQ1); N3 deja la clase candidata (su lista de sufijos la aplica CM1); G8 y P1 pasan de automática a candidata (las comprueba una orden escrita a mano, no un mecanismo versionado: §4); G14, P2 y RF10 pasan a automática bajo demanda; CM2 añade la clase bajo demanda (D1 e I1 generan vistas fuera de las siete verificaciones). Las condiciones que la 1.2.0 contaba como automáticas eran 23. Tras la revisión y la integración de los controles de ingeniería de la 1.2.1 (medido en ``982765d``) hay 25 integradas y 4 bajo demanda. Cambios de miembros: −CM7, −G6, −G8, −VE3 (revisión); +P2 y +G14 bajo demanda, +P6 integrada, +RF10 bajo demanda (revisión); CM2, CM13 y G11 integradas por C1 y C4 (``e6243d9``, ``c34f1f5``); R4, R9, R10 y R12 integradas al admitir ``conf.py`` el sufijo ``.rst`` y al leer RST ``check_links.py`` y los verificadores (``f9c385b``, ``2a19894``). CM2 conserva la clase bajo demanda por I1 (``reference_inventory.py``).

9. Estado de cada estándar (1.2.1, §50 y §52)
---------------------------------------------

Revisión individual del 2026-11-28 sobre ``267451a`` (rama ``ws/standards``). Estado anterior: los siete declaraban «estándar propuesto», aunque tenían contrato y condiciones, es decir, eran **elaborados** en el vocabulario del §7 (commits ``822e959`` a ``b1599f8``). Ninguno estaba fundamentado con localizadores de fuente primaria propios, ni revisado individualmente.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Estándar
     - Estado
     - Evidencia del estado
     - Condiciones
     - AI implementadas
     - Automatizables sin control
     - Defectos corregidos en la revisión
     - Para cualificado falta
   * - :doc:`Gestión de configuración documental </standards/configuration-management>`
     - Revisado
     - Nota de revisión y fundamentos en su cabecera y contrato; condiciones con atributos (§10 del estándar)
     - 22
     - 5
     - 7
     - Censo de nombres incompleto (101 frente a 112); ``report-1-2-0.md`` ausente del §5; CM2 declaraba automática una vista (D1) fuera de las verificaciones; CM1 y N3 con el mismo criterio
     - Verificación independiente
   * - :doc:`Ramas, commits y hooks </standards/git-branches-commits-and-hooks>`
     - Revisado
     - Ídem (§14 del estándar)
     - 28
     - 6
     - 8
     - Activación de hooks descrita con copias en ``.git/hooks`` (hoy ``core.hooksPath``); G11 citaba ``scripts/``; integración de ramas auxiliares sin regla; G6 y G8 con órdenes manuales como «automáticas»; conflicto sin condición
     - Verificación independiente
   * - :doc:`Representación en reStructuredText </standards/rst-representation>`
     - Revisado
     - Ídem (§16 del estándar)
     - 15
     - 5
     - 8
     - R14 y R15 sin condición; ``.. meta::`` y ``:hidden:`` fuera de criterio
     - Que el lector RST (integrado en ``f9c385b``) imponga las formas de R1, R2, R3, R6 y R15, o que esas condiciones se verifiquen en la conversión piloto; decisión DN-08 (PlantUML); verificación independiente
   * - :doc:`Requisitos, modelado, trazabilidad y productos de trabajo </standards/requirements-and-modeling>`
     - Revisado
     - Ídem (§4 del estándar)
     - 13
     - 4
     - 0
     - Fundamentos sin localizador; en la 1.3.0, faltaban las condiciones de identidad de FR y BR (RQ12, RQ13)
     - Verificación independiente
   * - :doc:`Referencias e investigación externa </standards/references-and-external-research>`
     - Revisado
     - Ídem (§3 del estándar)
     - 11
     - 2
     - 0
     - RF10 clasificada como candidata con un mecanismo versionado; en la 1.3.0, RF4 ambigua sobre «solo lectura» y RF11 nueva
     - Verificación independiente
   * - :doc:`Verificación, calidad y evidencia </standards/verification-and-evidence>`
     - Revisado
     - Ídem (§3 del estándar)
     - 8
     - 3
     - 0
     - VE3 y VE7 duplicadas
     - Verificación independiente
   * - :doc:`Separación de responsabilidades y mecanismos de ingeniería </standards/engineering-mechanisms>`
     - Revisado
     - Ídem (§5 del estándar)
     - 9
     - 0
     - 2
     - EM1 con una población distinta de la del §2; EM6 contradice el inventario de mecanismos (experimentos sin pruebas «por diseño»)
     - Verificación independiente; respuesta a la pregunta de EM6 en DN-07

**Contradicciones entre estándares y con otras autoridades**, encontradas en la revisión:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Contradicción
     - Evidencia
     - Resolución
   * - El estándar de Git no decía cómo se integran las ramas auxiliares; la práctica de la 1.2.0 integró los cinco frentes con ``--no-ff``, mientras el §3 prescribe ``--ff-only`` hacia ``develop``
     - Las seis integraciones de ``develop`` (``01fd9c9``, ``2dc31b7``, ``7dcd249``, ``d3faf1f``, ``2a8922c``, ``df5ca96``) no admitían avance rápido: en las seis, el primer padre no es antecesor del segundo (``git merge-base --is-ancestor``); ``develop`` avanzó por avance rápido hasta la rama temporal (``2a7e964``)
     - No hay contradicción con la regla: el §3 ya admite ``--no-ff`` cuando el avance rápido no es posible. Se explicita que la regla vale también para auxiliar → temporal (G18)
   * - El §5 del estándar de Git exige nombrar los archivos en conflicto en el commit de integración; las tres integraciones con conflictos de la 1.2.0 no los nombran y una declara elegir un lado entero («Conflicts keep the workstream versions»)
     - ``git merge-tree --write-tree --name-only`` sobre los padres: ``2a8922c`` 4 archivos, ``d3faf1f`` 2, ``7dcd249`` 1; ninguno citado por su ruta en el cuerpo
     - Incumplimiento de la práctica, no del estándar: condición G19 y control propuesto C2 (§10). La auditoría de esas resoluciones es de otra obligación (1.2.1, §23)
   * - EM6 exige pruebas a todo mecanismo reutilizable; el inventario de mecanismos declara que los experimentos no tienen pruebas «por diseño», y E3 lo invoca la campaña de Windows (S2)
     - :ref:`Inventario, §3 y §4 <engineering-mechanism-inventory-4-matriz-de-contratos-34>`; ``grep`` de ``process_tree_termination`` en ``tests/`` sin módulo propio
     - Se registra; la pregunta es parte de DN-07
   * - VE3 y G15 eran la misma condición; VE7 y EM4 también
     - Enunciados y mecanismos idénticos
     - VE3 y VE7 sustituidas (§8)
   * - CM1 y N3 aplicaban el mismo criterio de sufijos
     - Tabla de condiciones de la 1.2.0
     - N3 conserva solo su parte semántica
   * - El registro de ramas omite la integración ``2dc31b7`` (``ws/references``) en la fila de los frentes de la 1.2.0
     - :doc:`Registro de ramas </project-management/repository-branches>`, fila ``ws/standards``…
     - Autoridad ajena: corrección propuesta a su responsable
   * - :doc:`Coordinación de agentes </project-management/agent-coordination>` frente al estándar de Git
     - Ramas ``ws/<responsabilidad>`` locales, cierre por ascendencia y ``git branch -d``
     - Sin contradicción: aplica la excepción de ramas auxiliares del §2 del estándar de Git

.. _standards-index-10-condiciones-automatizables-121-54:

10. Condiciones automatizables (1.2.1, §54)
-------------------------------------------

La 1.2.0 contó 23 condiciones como «automáticas»; la instrucción 1.2.1 las llama «potencialmente comprobables». Aquí se examinan **todas** las condiciones con algún componente automático. **Reconciliado el 2026-11-28 con el código integrado en** ``982765d``: las mediciones de abajo que citan ``267451a`` describen el estado anterior a los controles C1, C3 y C4 y se conservan como evidencia del problema que resolvieron. El análisis original (sobre ``267451a``) examinó las 23 con instrumento, integrado o bajo demanda (¿existe y basta?), y las 28 candidatas (¿el problema existe y hace falta un control?); N4 está en los dos grupos por sus dos partes. Mediciones del 2026-11-28 sobre ``267451a`` salvo indicación. «Control nuevo» solo se propone para un problema medido.

**Integradas y bajo demanda:**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Condición
     - Instrumento
     - ¿Basta?
     - Acción
   * - CM2
     - V2 y V3 (gate ``requirements``); D1, ``document_disposition.py`` en modo verificación (gate ``docs``, desde ``e6243d9``); I1, ``reference_inventory.py`` (bajo demanda)
     - Sí: en ``982765d``, D1 da población 252, filas 252, 0 problemas. En ``267451a`` terminaba con 1 (``missing row: project-management/agent-coordination.md``) sin que lo detectara ninguna verificación
     - Implementado: C1
   * - CM4, N4, G7, RQ1 a RQ4
     - ``check_requirements_model.py`` en el gate ``requirements`` (código 0)
     - Sí para lo que declaran; G7 comprueba el resultado, no que no se resolviera a mano
     - Ninguna; G7 conserva revisión complementaria
   * - N9, RF1, RF7, R4, R9, R10
     - ``tools/documentation/check_links.py`` en el gate ``docs`` (separado del verificador de requisitos en la 1.2.1): enlaces y anclas de Markdown, y en RST ``:doc:``, ``:ref:``, ``:term:`` y etiquetas duplicadas; terceros informados sin fallar; además, la construcción con ``-W``, que admite ``.rst``
     - Sí: 0 enlaces rotos, 11 de terceros informados. R4, R9 y R10 no tienen todavía población (0 documentos ``.rst``)
     - Ninguna
   * - CM13
     - ``tools/documentation/check_report_identity.py`` en el gate ``docs`` (desde ``e6243d9``)
     - Sí para la combinación de término de informe y versión o fecha: 179 documentos narrativos, 0 informes por versión. **Límites** declarados en el estándar de configuración, §5 (sin término reconocido, versión compacta, solo año, sesión arbitraria): los cubre la revisión semántica de CM13
     - Implementado: C1
   * - G4, G11, G12, G15
     - ``pre-push`` y ``commit-msg`` → ``git_hooks.py``, ``check_commit_message.py``, ``run_checks.py``. Desde ``c34f1f5``, el validador rechaza remolques (``trailers are not allowed``, código 1)
     - Sí
     - G11 implementado: C4
   * - P6
     - ``check_compliance.py`` (estructura)
     - Sí para la estructura; la justificación se revisa
     - Revisión complementaria
   * - R11, R12
     - R11: construcción con ``-W`` y ``test_a_document_outside_every_toctree_fails``; ``check_toctree.py`` bajo demanda (0 rotas, 0 huérfanos). R12: los verificadores de requisitos y de cumplimiento leen Markdown o RST y comparan sus secciones generadas (``f9c385b``, ``2a19894``)
     - Sí; R12 solo para los documentos que leen esos verificadores
     - Ninguna
   * - VE1
     - Pruebas de cada verificador en ``pytest``
     - Sí desde ``c34f1f5``: ``check_commit_message.py`` devuelve 2 ante un archivo ilegible (``cannot read …; no verdict``) con su prueba (``test_an_unreadable_message_gives_no_verdict``). En ``267451a`` terminaba con 1 por una traza
     - Implementado: C3
   * - VE2, VE6
     - ``run_checks.py`` (stop-on-error; ``--record`` escribe ``commit``, órdenes, códigos y ``worktree_clean``)
     - Sí
     - Ninguna
   * - P2
     - ``run_checks.py --record`` (bajo demanda, en la promoción)
     - Sí; el procedimiento del §4 del estándar de Git lo exige
     - Ninguna
   * - G14
     - ``git_hooks.py check`` (bajo demanda): «hooks activated», 0
     - Sí; sin hooks activos el ``pre-push`` no corre, así que integrarlo en él no tendría efecto
     - Ninguna
   * - RF10
     - ``reference_inventory.py`` (bajo demanda; necesita la referencia, por eso no puede ser gate sin violar RF4): población 278, filas 278, 0 problemas, 0
     - Sí
     - Ninguna

**Candidatas (automatizables sin control):**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Condición
     - ¿Existe el problema? (medición)
     - Mecanismo propio
     - Acción
     - ¿Alcance actual?
   * - CM1
     - No en documentos canónicos: de 112 rutas con números o sufijos (censo del estándar de configuración, §3), 0 canónicas con versión, fecha o sufijo; los aciertos son identificadores, evidencia o registros históricos
     - Ninguno
     - Ninguna; la parte demostrada la cubre CM13
     - —
   * - CM8
     - No medible sin clasificar familias: 113 de 179 ``.md`` propios sin ``Responsabilidad``, casi todos legítimos por su familia (ADR, UC, índices)
     - Ninguno
     - Revisión; un control exigiría clasificar familias (heurístico)
     - No
   * - CM9
     - Histórico: 3 commits mezclaron traslados y contenido (``89319a2``, ``b653aa9``, ``7923bc4``), todos anteriores a la regla; 0 de 5 desde que rige
     - Ninguno
     - Ninguna mientras no reaparezca (condición de revisión)
     - —
   * - CM12
     - No: 0 de 179 documentos propios empiezan con ``---``
     - Ninguno
     - Ninguna
     - —
   * - N1
     - No: 0 de 179 incumplen la expresión
     - Ninguno
     - Ninguna
     - —
   * - N4 (nombre–título)
     - No: 0 de 38 ADR y 0 de 41 UC con número distinto en nombre y título
     - Unicidad en V2
     - Ninguna
     - —
   * - N7
     - No: ningún nombre base borrado reaparece para otro archivo (salvo ``index.md``, ``__init__.py``, ``conftest.py``)
     - Ninguno
     - Ninguna
     - —
   * - G1
     - Sí, conocido: 3 ramas remotas sin tipo (``analyze-libvlcsharp-android``, ``close-qualification-gaps``, ``instruction-1-1-0``; ``git ls-remote --heads origin``)
     - Ninguno
     - Ninguna: su borrado depende de G17 (HTTP 403); un control no lo resolvería
     - —
   * - G5
     - Sin evidencia de reescritura; ``main`` y ``develop`` sin protección en GitHub (API, ``protected: false``) ni *rulesets* (2026-11-28, DN-09)
     - ``pre-push`` no lo comprueba
     - Decisión DN-09 (externa), no control propio
     - Decisión
   * - P1
     - No: ``git merge-base --is-ancestor origin/main origin/develop`` = 0
     - Orden del procedimiento
     - Ninguna
     - —
   * - G8
     - No: las ramas ``ws/*`` de la 1.2.0 son antecesoras de ``develop`` (registro de ramas)
     - Orden del procedimiento
     - Ninguna
     - —
   * - G10
     - No: 90 de 90 commits de todas las referencias con el par vigente
     - Ninguno
     - Ninguna
     - —
   * - G16
     - No: 0 etiquetas
     - Ninguno
     - Ninguna
     - —
   * - G18
     - No: 6 de 6 integraciones conformes
     - Ninguno
     - Ninguna
     - —
   * - G19
     - **Sí**: 0 de 3 integraciones con conflictos nombran sus 7 archivos
     - Ninguno
     - Control nuevo (C2) más revisión de la resolución
     - Sí
   * - R1, R2, R3, R6, R10 (un solo glosario), R12 (fuera de los verificadores), R14, R15
     - No todavía: 0 documentos ``.rst`` propios. El lector RST (``tools/documentation/rst_reader.py``, integrado en ``f9c385b``) lee estas construcciones, pero no impone su forma: acepta cualquier tabla, cualquier subrayado coherente y metadatos en otra posición
     - El lector RST
     - Sin control separado mientras no haya documentos RST; la conversión piloto es su condición de revisión
     - Sí, como parte del lector
   * - EM1
     - No: 0 importaciones de ``tools``, ``scripts`` o ``tests`` en ``ehangor/``
     - ``import-linter`` (14 contratos, ninguno sobre esos paquetes)
     - Ninguna
     - —
   * - EM6
     - Sí, con contradicción: E3 sin módulo de pruebas y reutilizado por S2
     - Ninguno
     - Pregunta en DN-07; una correspondencia por nombres sería heurística
     - Decisión

**Controles propuestos a ingeniería**, por prioridad (solo problemas medidos; ninguno duplica un mecanismo existente). Estado en ``982765d``: C1, C3 y C4 implementados; **C2 sigue propuesto**:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Prioridad
     - Control
     - Problema demostrado
     - Contrato propuesto
   * - C1
     - **Implementado** (``e6243d9``, integrado en ``f9c385b``): ``document_disposition.py`` (CM2) y ``check_report_identity.py`` (CM13) en el gate ``docs``
     - D1 terminaba con 1 en ``267451a`` sin que lo detectara ninguna verificación; la 1.2.0 creó un informe por versión sin que nada lo impidiera
     - Gate ``docs`` = ``check_links``, ``document_disposition`` (sin ``--output``), ``check_report_identity``, construcción (``tools/verification/run_checks.py``)
   * - C2
     - Nombres de archivos en conflicto en los commits de integración
     - 0 de 3 integraciones con conflicto los nombran (7 archivos)
     - En ``pre-push`` (R2), para cada commit de *merge* nuevo: ``git merge-tree --write-tree --name-only`` de sus padres (Git ≥ 2.38; el entorno tiene 2.43.0); cada ruta en conflicto debe aparecer en el cuerpo; 0 conforme, 1 incumplimiento, 2 si Git no puede recalcular; prueba con un repositorio temporal y conflicto real; la calidad de la resolución sigue siendo revisión
   * - C3
     - **Implementado** (``c34f1f5``): veredicto «sin veredicto» en ``check_commit_message.py``
     - Archivo ilegible → traza y código 1 (VE1)
     - Código 2 con mensaje; prueba ``test_an_unreadable_message_gives_no_verdict``
   * - C4
     - **Implementado** (``c34f1f5``): rechazo de remolques en ``check_commit_message.py``
     - Riesgo: el validador aceptaba remolques y el entorno de agentes los sugiere; 0 incumplimientos históricos
     - Código 1 con ``trailers are not allowed``; pruebas ``test_a_trailer_is_rejected`` y ``test_a_body_line_with_a_colon_is_not_a_trailer``

**Automatización proporcionada (1.3.0, §56).** El objetivo no es automatizar todas las condiciones. Se priorizan los controles que detectan pérdidas, inconsistencias reproducibles, poblaciones vacías incorrectas, duplicaciones o referencias y navegación rotas, protegen identidades o configuraciones, o reducen trabajo repetitivo; una condición que exige juicio sobre el significado no se convierte en una expresión regular, y no se añaden gates sin necesidad demostrada. Aplicado a las condiciones de la 1.3.0: RF11, RQ12 y RQ13 son de revisión semántica y **no añaden gates**. Candidatos por prioridad, solo cuando aparezca su población: (1) RQ12, al asignar el primer identificador persistente de FR, una segunda expresión del verificador de requisitos que proteja identidades y detecte duplicados (:ref:`FR, §6.2 <requirements-functional-requirements-62-decision-pendiente-formato-del-identificador-canonico>`); (2) RQ13, al registrarse la primera sustitución de una BR, comprobar que apunta a una regla retirada (control propuesto en el :ref:`modelo de productos, §27.2 <knowledge-base-methodology-work-product-model-272-identidad-de-una-regla-de-negocio-cuando-cambia-su-significado>`); (3) C2 sigue propuesto por su problema medido. Las conversiones a RST se controlan con los mecanismos existentes (lector RST, construcción con ``-W``, ``check_links.py``, detector de ``toctree``), no con controles nuevos por condición.

11. Decisiones normativas pendientes (1.2.1, §55, §99 y §100)
-------------------------------------------------------------

Una ficha por decisión. **No se pide una aprobación conjunta**: cada estándar tiene la suya, y las preguntas que no son la aprobación de un estándar tienen ficha propia. Ninguna decisión pendiente bloquea la elaboración, la revisión, la experimentación ni la cualificación (1.2.1, §15 y §100).

Reconciliación con la 1.3.0 (§49 y §50)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La 1.3.0 **no aprueba en bloque** los siete estándares (§49): autoriza decisiones concretas (§50) y, expresamente, la reorganización física y la transición controlada a RST. Cada ficha DN-01 a DN-07 añade una tabla «Reconciliación (1.3.0)» que separa cinco clases: **disposiciones autorizadas** (condiciones cuya fuente es una decisión expresa del Responsable; obligan sin esperar la ficha), **condiciones cualificadas** (con control integrado en verde, §4; cualificación técnica, no aprobación), **condiciones corregidas** en esta reconciliación, **propuestas no aprobadas** (orientan el trabajo; su falta de aprobación no detiene lo autorizado, §49) y la **decisión que sigue reservada** al Responsable. Las clases no son excluyentes: una condición puede estar cualificada técnicamente y seguir siendo una propuesta no aprobada.

Correspondencia entre las decisiones autorizadas y las condiciones que respaldan:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Decisión autorizada
     - Condiciones o apartados que respalda
   * - Raíz ``doc/`` y eliminación de ``source/`` (1.3.0, §50; traslado ``docs/source/ → doc/``, §76)
     - Alcance sobre la raíz ``doc/`` de la :ref:`gestión de configuración, §9 <standards-configuration-management-9-contrato-del-estandar-120-58>`, de la :ref:`representación RST, §2 <standards-rst-representation-2-alcance-y-excepciones>` y de esta normativa; el traslado del árbol, que la gestión de configuración declaraba no autorizado (corregido, DN-01)
   * - RST como formato canónico propio (§50 y §80)
     - Premisa del estándar RST; R13, cuyas excepciones coinciden con las de la 1.3.0, §80; la conversión, que el estándar RST declaraba no autorizada (corregido, DN-03)
   * - Sphinx (§50)
     - R4 y R11, que la herramienta impone
   * - Furo y ``doc/_build/`` (§50)
     - Ninguna condición normativa: los fija ``conf.py`` (:ref:`matriz de aplicabilidad, 45 <knowledge-base-research-applicability-matrix-3-decision>`)
   * - Identidad documental persistente (§50 y §51)
     - CM1 y CM7
   * - Etiquetas y referencias estables (§50)
     - N9; R3 y R5 en su dirección (etiquetas estables, referencias por etiqueta), no en su forma concreta
   * - PlantUML preferente para UML formal (§50); única herramienta de diagramas desde la 1.4.0 (§132 a §140)
     - R8; mecanismo resuelto en DN-08
   * - Plantillas metodológicas separadas de las de presentación (§50)
     - §6 de esta normativa; R9
   * - Sin nuevas instancias de informes operativos versionados (§50)
     - CM13
   * - Registro de ejecuciones como autoridad persistente (§50)
     - CM10 y VE6
   * - Git y autoridades de configuración (§50 y §51)
     - :ref:`Gestión de configuración, §6 <standards-configuration-management-6-criterios-de-gestion-de-configuracion-57>` (Git controla revisiones y no sustituye la aprobación) y CM11
   * - Restricciones Git (§7), ramas permanentes (§110) y commits por responsabilidad (§114)
     - G9, G10, G16, G17 y P7; G3; G20
   * - Separación entre traslado y conversión (§76)
     - CM9
   * - Reutilización y referencias (§38, §39, §44 y §46)
     - RF4, RF11, EM4 y EM8
   * - Identificadores de FR e identidad de BR (§52 y §53)
     - RQ12 y RQ13

.. _standards-index-dn-01-aprobacion-de-la-gestion-de-configuracion-documental:

DN-01. Aprobación de la gestión de configuración documental
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Contenido
   * - Pregunta
     - ¿Rige el estándar de gestión de configuración documental en su revisión de la 1.2.1, incluida CM13?
   * - Contexto
     - Estado revisado (§9). La práctica sigue N1 (0 incumplimientos), CM12 (0) y CM9 desde que existe; CM13 responde a un incumplimiento real de la 1.2.0 (``report-1-2-0.md``)
   * - Alternativas
     - \(a) Aprobar entero tras su cualificación; (b) aprobar CM1 a CM13 y diferir las reglas de nombres N1 a N9 a la reorganización a ``doc/``; (c) mantenerlo como orientación
   * - Recomendación
     - (a), después de la verificación independiente
   * - Justificación
     - Las reglas de nombres ya se cumplen y su aprobación no obliga a renombrar nada; diferirlas no reduce riesgo. CM13 solo es exigible si el estándar rige
   * - Impacto
     - CM13 pasa a obligar: el control de registros puede bloquear; los renombrados siguen exigiendo su propia decisión de reorganización
   * - Dependencias
     - Verificación independiente; control de CM13 (registros); disposición de ``report-1-2-0.md`` (1.2.1, §38)
   * - Evidencia
     - Estándar de configuración, §3, §5 y §10; §9 y §10 de este documento
   * - Actividades bloqueadas
     - Solo declarar el estándar aprobado, aplicado o verificado
   * - Actividades que continúan
     - Todas: aplicar sus reglas como orientación, implementar el control de CM13, reconciliar informes y la reorganización física a ``doc/`` (autorizada por la 1.3.0, §50)

**Reconciliación (1.3.0):**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Condiciones
   * - Disposiciones autorizadas
     - CM1 y CM7 (identidad persistente, §50 y §51); CM9 (traslado separado de la conversión, §76); CM10 (registro de ejecuciones, §50); CM11 y el §6 del estándar (Git y autoridades de configuración; un commit no es una aprobación, §51); CM13 (sin informes versionados, §50); N9 (etiquetas y referencias estables, §50); el traslado del árbol a ``doc/`` (§50)
   * - Condiciones cualificadas
     - CM2, CM4 (parte automática), CM13, N4 (unicidad) y N9, con control integrado en verde (gates ``requirements`` y ``docs``)
   * - Condiciones corregidas
     - Cabecera del estándar: «no autoriza renombrados ni movimientos» contradecía la 1.3.0, §50; ahora remite a la disposición autorizada y a CM9, N7 y N9 como reglas del traslado
   * - Propuestas no aprobadas
     - CM2 a CM6, CM8 y CM12 como reglas propias; N1 a N8 (estándar de nombres); metadatos por familia (§7)
   * - Decisión reservada
     - Aprobar el estándar entero o por partes (alternativas de esta ficha); la aprobación de líneas base (CM5, CM11) sigue siendo del Responsable por naturaleza

.. _standards-index-dn-02-aprobacion-de-ramas-commits-y-hooks-y-sustitucion-parcial-de-adr-0020:

DN-02. Aprobación de ramas, commits y hooks, y sustitución parcial de ADR-0020
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Contenido
   * - Pregunta
     - ¿Rige el estándar de Git y sustituye, para las ramas, la estrategia *trunk-based* de ADR-0020?
   * - Contexto
     - Estado revisado. ``develop`` existe y se usa desde la 1.2.0; ADR-0020 sigue «Aceptada» con *trunk-based*. Hasta la aprobación, dos autoridades describen ramas de forma distinta
   * - Alternativas
     - \(a) Aprobar el estándar y registrar la sustitución parcial en ADR-0020 con un ADR o nota que lo ajuste; (b) aprobar sin tocar ADR-0020; (c) no aprobar
   * - Recomendación
     - \(a)
   * - Justificación
     - Una sustitución se nombra en el sustituido (:ref:`gestión de configuración, §6 <standards-configuration-management-6-criterios-de-gestion-de-configuracion-57>`); (b) deja dos autoridades contradictorias
   * - Impacto
     - G18 a G21 y P1 a P8 obligan; la promoción a ``main`` sigue siendo decisión del Responsable (P7)
   * - Dependencias
     - Verificación independiente; DN-09 no es requisito
   * - Evidencia
     - Estándar de Git, §2 a §6 y §14; §9 y §10 de este documento
   * - Actividades bloqueadas
     - Declarar el estándar aprobado; cambiar ADR-0020
   * - Actividades que continúan
     - Integración, cierre de ramas y registro con las reglas actuales como orientación; control C2

**Reconciliación (1.3.0):**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Condiciones
   * - Disposiciones autorizadas
     - G9, G10, G16, G17 y P7 (restricciones Git, §7); G3 (ramas temporales desde ``develop``, §110); G20 (commits por responsabilidad, §114). La protección remota de ``main`` y ``develop`` no es una disposición: es la recomendación de DN-09
   * - Condiciones cualificadas
     - G4, G7, G11, G12, G15 y P6, con control integrado en verde (hooks, validador de mensajes, siete verificaciones); G14 y P2 con instrumento bajo demanda
   * - Condiciones corregidas
     - Ninguna en esta reconciliación; la evidencia de G5 se actualiza con la protección efectiva medida (DN-09)
   * - Propuestas no aprobadas
     - Tipos y nombres de rama (G1, G2), integración (G7, G18, G19, G21), cierre (G8), formato de mensajes y hooks (G11 a G15), criterios de promoción P1 a P6 y P8, forma de las etiquetas de versiones del producto (G16), recuperación
   * - Decisión reservada
     - Aprobación del estándar y sustitución parcial de ADR-0020 (esta ficha); cada promoción a ``main`` (P7)

.. _standards-index-dn-03-aprobacion-de-la-representacion-en-restructuredtext:

DN-03. Aprobación de la representación en reStructuredText
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Contenido
   * - Pregunta
     - ¿Rige el estándar RST para los documentos que se escriban o conviertan a RST?
   * - Contexto
     - Estado revisado; 10 de sus 15 condiciones dependen del lector RST, que ingeniería cualifica en la 1.2.1 (§62 a §76), y R8 de DN-08
   * - Alternativas
     - \(a) Aprobar ahora; (b) aprobar cuando el lector RST esté cualificado y DN-08 resuelta; (c) aprobar solo las convenciones (§3 a §9, §11 a §14) y diferir los diagramas
   * - Recomendación
     - \(b)
   * - Justificación
     - Aprobar un estándar cuyas condiciones no tienen instrumento obliga a algo que no se puede comprobar; la conversión no ha empezado, así que esperar no bloquea nada
   * - Impacto
     - Ninguno inmediato: no hay documentos ``.rst`` propios
   * - Dependencias
     - Lector RST cualificado; DN-08
   * - Evidencia
     - Estándar RST, §16; :ref:`estrategia documental, §5 <engineering-documentation-strategy-5-condiciones-para-migrar-y-para-retirar-originales>`
   * - Actividades bloqueadas
     - Solo declarar el estándar aprobado. La conversión a RST está autorizada (1.3.0, §50) y cada lote empieza cuando cumple sus condiciones de inicio (§82); antecedente: la 1.2.1 la bloqueaba con las condiciones del §5 de la estrategia documental
   * - Actividades que continúan
     - Lector RST, fixtures, pruebas de equivalencia y generadores

**Reconciliación (1.3.0):**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Condiciones
   * - Disposiciones autorizadas
     - RST como formato canónico y la conversión controlada (§50 y §80); R13 (excepciones de la 1.3.0, §80); R4 y R11 (Sphinx); R8 en su dirección (PlantUML preferente); R9 (plantillas metodológicas separadas); R3 y R5 en su dirección (etiquetas y referencias estables)
   * - Condiciones cualificadas
     - R4, R9, R10, R11 y R12, con control integrado en verde (construcción con ``-W``, ``check_links.py``, verificadores con el lector RST)
   * - Condiciones corregidas
     - Cabecera del estándar: «no autoriza ninguna conversión» contradecía la 1.3.0, §50; ahora la conversión está autorizada y se rige por las condiciones de inicio de cada lote
   * - Propuestas no aprobadas
     - Las formas concretas: R1 (encabezados), R2 (metadatos como campos), R3 y R5 en su forma, R6 (``list-table``), R7 (inclusiones), R10 (un glosario con ``:term:``), R12 (marcas de contenido generado), R14 y R15. Orientan la conversión como convenciones técnicas que el lector necesita; su falta de aprobación no detiene la transición (§49)
   * - Decisión reservada
     - El mecanismo de PlantUML (DN-08) y, con él, R8; la aprobación de las formas (esta ficha)

.. _standards-index-dn-04-aprobacion-de-requisitos-modelado-trazabilidad-y-productos-de-trabajo:

DN-04. Aprobación de requisitos, modelado, trazabilidad y productos de trabajo
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Contenido
   * - Pregunta
     - ¿Rige el estándar de requisitos y modelado?
   * - Contexto
     - Estado revisado; remite a autoridades existentes y no define requisitos; RQ1 a RQ4 tienen control integrado (verificador en 0)
   * - Alternativas
     - \(a) Aprobar; (b) mantener como orientación hasta la reconciliación semántica de los FR
   * - Recomendación
     - \(a) tras la verificación independiente
   * - Justificación
     - No cambia el contenido funcional ni las autoridades; hace explícito qué comprueba un mecanismo y qué se revisa
   * - Impacto
     - RQ10 obliga a contratar un producto de trabajo antes de crear su documento
   * - Dependencias
     - Verificación independiente; ninguna decisión funcional
   * - Evidencia
     - Estándar de requisitos, §4; salida de ``check_requirements_model.py``
   * - Actividades bloqueadas
     - Declararlo aprobado
   * - Actividades que continúan
     - Todas, incluidas las de contratos de productos de trabajo

**Reconciliación (1.3.0):**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Condiciones
   * - Disposiciones autorizadas
     - RQ12 (dirección de identificadores persistentes de FR, §52) y RQ13 (criterios de identidad de BR, §53), nuevas en el :ref:`estándar de requisitos <standards-requirements-and-modeling-4-condiciones-y-verificacion>`; el contrato del requisito de stakeholder se conserva sin instancias (§54); la plantilla de FR se usa con cualificación metodológica y estructural, sin esperar requisitos reales (§55)
   * - Condiciones cualificadas
     - RQ1 a RQ4, con control integrado en verde (``check_requirements_model.py``)
   * - Condiciones corregidas
     - Faltaban las condiciones de identidad de FR y de BR que la 1.3.0 establece (añadidas como RQ12 y RQ13, regla 4 del §8)
   * - Propuestas no aprobadas
     - RQ5 a RQ11 como reglas propias del estándar
   * - Decisión reservada
     - Aprobación del estándar (esta ficha). El formato ``FR-0001`` es la dirección confirmada (§52); asignarlo a FR cualificados espera la reconciliación semántica, fuera de la 1.3.0. La alternativa de identidad de BR del :ref:`modelo de productos, §27.2 <knowledge-base-methodology-work-product-model-272-identidad-de-una-regla-de-negocio-cuando-cambia-su-significado>` para cambios sustanciales sigue abierta: la 1.3.0 la orienta («evaluar») sin elegirla

.. _standards-index-dn-05-aprobacion-de-referencias-e-investigacion-externa:

DN-05. Aprobación de referencias e investigación externa
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Contenido
   * - Pregunta
     - ¿Rige el estándar de referencias e investigación externa?
   * - Contexto
     - Estado revisado; RF4 se demuestra con el clon limpio; RF10 con ``reference_inventory.py`` (0 problemas)
   * - Alternativas
     - \(a) Aprobar; (b) orientación
   * - Recomendación
     - \(a) tras la verificación independiente
   * - Justificación
     - Formaliza la corrección de la 1.2.0 (Thyrox es referencia, no proveedor)
   * - Impacto
     - RF6 obliga a pasar por control de cambios todo hallazgo que afecte al alcance
   * - Dependencias
     - Verificación independiente
   * - Evidencia
     - Estándar de referencias, §3
   * - Actividades bloqueadas
     - Declararlo aprobado
   * - Actividades que continúan
     - Toda investigación y cualificación de referencias

**Reconciliación (1.3.0):**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Condiciones
   * - Disposiciones autorizadas
     - RF4 (solo lectura sin prohibir el aprovechamiento; independencia, §39 y §44) y RF11 (reutilización autorizada; restricciones delimitadas; aplicabilidad no fundada solo en la licencia, §38, §39 y §46)
   * - Condiciones cualificadas
     - RF1 y RF7, con control integrado en verde (``check_links.py``); RF10 con instrumento bajo demanda (0 problemas)
   * - Condiciones corregidas
     - RF4 decía «se usan en solo lectura», leído como prohibición de reutilizar; las autoridades de investigación contenían restricciones generales de copia (corregidas con antecedente: inventario, análisis de Thyrox, matriz e investigación externa)
   * - Propuestas no aprobadas
     - RF2, RF3, RF5, RF6, RF8, RF9 y RF10 como reglas propias
   * - Decisión reservada
     - Aprobación del estándar (esta ficha)

.. _standards-index-dn-06-aprobacion-de-verificacion-calidad-y-evidencia:

DN-06. Aprobación de verificación, calidad y evidencia
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Contenido
   * - Pregunta
     - ¿Rige el estándar de verificación y evidencia?
   * - Contexto
     - Estado revisado; el incumplimiento parcial de VE1 en ``check_commit_message.py`` medido en ``267451a`` lo corrigió C3 (``c34f1f5``)
   * - Alternativas
     - \(a) Aprobar; (b) aprobar después de C3
   * - Recomendación
     - \(a) tras la verificación independiente
   * - Justificación
     - Estado normativo y cumplimiento son dimensiones distintas (§7); sus condiciones automáticas tienen hoy control integrado
   * - Impacto
     - VE1 pasa a ser exigible a todo verificador nuevo
   * - Dependencias
     - Verificación independiente
   * - Evidencia
     - Estándar de verificación, §3; §10 de este documento
   * - Actividades bloqueadas
     - Declararlo aprobado
   * - Actividades que continúan
     - Todas

**Reconciliación (1.3.0):**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Condiciones
   * - Disposiciones autorizadas
     - VE6 (el cierre conserva su registro; el registro de ejecuciones es autoridad persistente y no se crean informes versionados, §50)
   * - Condiciones cualificadas
     - VE1, VE2 y VE6 (campos), con control integrado en verde
   * - Condiciones corregidas
     - Ninguna
   * - Propuestas no aprobadas
     - VE4, VE5, VE8, VE9 y VE10 como reglas propias
   * - Decisión reservada
     - Aprobación del estándar (esta ficha)

.. _standards-index-dn-07-aprobacion-de-separacion-de-responsabilidades-y-mecanismos-de-ingenieria-y-pruebas-de-los-experimentos-reutilizados:

DN-07. Aprobación de separación de responsabilidades y mecanismos de ingeniería, y pruebas de los experimentos reutilizados
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Contenido
   * - Pregunta
     - ¿Rige el estándar de mecanismos? Y, como parte de él: ¿un instrumento de experimento que otro mecanismo invoca (E3, invocado por la campaña S2) debe tener pruebas propias (EM6) o queda exceptuado?
   * - Contexto
     - El inventario declara los experimentos sin pruebas «por diseño»; EM6 exige pruebas a todo mecanismo reutilizable
   * - Alternativas
     - \(a) Exigir pruebas a E3 (los experimentos no reutilizados quedan exceptuados); (b) exceptuar todos los experimentos, con su evidencia versionada como verificación; (c) no aprobar
   * - Recomendación
     - \(a)
   * - Justificación
     - E3 decide parte de la campaña de validación en Windows; un error en él invalida una evidencia que respalda estados del producto
   * - Impacto
     - Ingeniería añade pruebas a E3 o lo reclasifica; los demás experimentos no cambian
   * - Dependencias
     - Verificación independiente; inventario de mecanismos (ingeniería)
   * - Evidencia
     - Estándar de mecanismos, §5; :ref:`inventario, §4 <engineering-mechanism-inventory-4-matriz-de-contratos-34>`
   * - Actividades bloqueadas
     - Declarar EM6 cumplida para E3
   * - Actividades que continúan
     - Separación de herramientas y contratos de mecanismos

**Reconciliación (1.3.0):**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Condiciones
   * - Disposiciones autorizadas
     - EM4 y EM8 (independencia de las referencias y procedencia de lo incorporado, §38 y §44)
   * - Condiciones cualificadas
     - Ninguna con control integrado (EM1 y EM6 son candidatas)
   * - Condiciones corregidas
     - EM8 solo nombraba los mecanismos «adaptados»; la 1.3.0 autoriza también trasladarlos (``PORT``), y ahora la condición los cubre
   * - Propuestas no aprobadas
     - EM1 a EM3, EM5, EM7 y EM9 como reglas propias; EM6 en su alcance
   * - Decisión reservada
     - Aprobación del estándar y la pregunta de EM6 sobre E3 (esta ficha)

.. _standards-index-dn-08-mecanismo-de-representacion-y-construccion-de-plantuml-121-99:

DN-08. Mecanismo de representación y construcción de PlantUML (1.2.1, §99)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Contenido
   * - Estado
     - **Resuelta técnicamente en la 1.3.0 (§98)**, que autoriza resolver el mecanismo de renderizado documental. No es una decisión de arquitectura del producto
   * - Pregunta
     - ¿Cómo se construyen los modelos UML formales en PlantUML: en la construcción de Sphinx o como salida versionada junto a su fuente?
   * - Contexto
     - PlantUML es la herramienta preferente para UML formal (confirmada en la 1.2.0, §87). Hoy hay 22 bloques Mermaid en 10 documentos y ninguna fuente PlantUML; ``sphinxcontrib.plantuml`` no está en el entorno fijado. No es una decisión de arquitectura del producto
   * - Alternativas
     - \(A) ``sphinxcontrib-plantuml`` en la construcción: dependencia nueva de documentación, Java, el JAR de PlantUML y Graphviz en cada entorno (incluidos el clon limpio y el ``pre-push``). (B) Salida versionada como Sphinx: fuente ``.puml`` y SVG generados versionados, regenerados por una orden (``doc/_static/Makefile`` de Sphinx ``035a07c``: ``plantuml -tsvg``; la figura se cita con ``/_static/translation.*``); la construcción no necesita Java. (C) SVG prerenderizados con extensión propia de caché y respaldo a la extensión, como ``kaupamex-docs`` (``source/plantuml_cached.py``, con el JAR en ``tools/plantuml.jar``)
   * - Recomendación
     - (B), adoptada: salida versionada con control de frescura propio
   * - Justificación
     - Experimento aislado (abajo): (B) construye con ``-W`` sin Java ni dependencias nuevas, y su riesgo (SVG desactualizado) se controla sin Java porque el SVG incrusta la fuente. (A) añade Java, JAR y Graphviz a las siete verificaciones y da un **falso verde**: sin Graphviz, la construcción termina con 0 e incrusta una imagen de error. (C) añade una extensión propia y una función de *hash* que hay que mantener idénticas en dos sitios
   * - Impacto
     - (B): un generador o una orden documentada para regenerar, un control de frescura, la fijación de la versión de PlantUML en el procedimiento; ningún cambio en ``pyproject.toml``. Los diagramas Mermaid no cambian: solo los 10 modelos UML formales candidatos, uno a uno
   * - Dependencias
     - Java y Graphviz solo para regenerar; JAR ``plantuml`` 1.2026.10 (GPL, no versionado; adquisición idempotente fuera del repositorio con ``tools.documentation.diagrams.acquire_plantuml``, verificada por SHA-256 contra Maven Central); DN-03 para R8
   * - Evidencia
     - Experimento aislado de la 1.2.1 (JAR no cualificado) y mecanismo de la 1.3.0 (``3283e54``, ``9a2e5e7``): una sola invocación de Java por lote, sello de fuente, JAR y Graphviz, rechazo de imágenes de error (incluida la salida con código 0 sin Graphviz) y de SVG sin correspondencia; adaptado de kaupamex-docs ``8fa9ef9`` (``scripts/prerender_plantuml.py`` y ``source/plantuml_cached.py``), cuya heurística dejó versionadas 3 imágenes de error que el control nuevo detecta. Alternativas descartadas: (A) por exigir Java, JAR y Graphviz en las siete verificaciones y por el falso verde demostrado; (C) caché con *hash* duplicado
   * - Actividades bloqueadas
     - Ninguna. Desbloqueadas: sustituir uno a uno los modelos UML formales candidatos; R8
   * - Actividades que continúan
     - Modelos en Mermaid; preparación del control de frescura; lector RST
   * - Seguimiento (1.4.0, §132 a §140)
     - PlantUML pasa a ser la única herramienta de diagramas (:ref:`representación RST, §10 <standards-rst-representation-10-diagramas>`): no se crean diagramas Mermaid. Los 19 bloques Mermaid fuera de ``doc/analysis/`` se sustituyeron por diagramas PlantUML con este mecanismo; los 3 de ``doc/analysis/`` los rehizo el análisis del dominio con diagramas PlantUML propios, y ``sphinxcontrib-mermaid`` se retiró (0 bloques Mermaid activos)

.. _standards-index-dn-09-proteccion-de-main-y-develop-en-github:

DN-09. Protección de ``main`` y ``develop`` en GitHub
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Contenido
   * - Pregunta
     - ¿Se activa en GitHub una protección que impida el *push* forzado, la reescritura de historia y el borrado de ``main`` y ``develop``?
   * - Contexto
     - G5 y G9 dependen solo de la disciplina y del ``pre-push``, que ``--force`` no evita si alguien lo usa. Es una condición externa al repositorio. La 1.3.0 (§113) fija la dirección: impedir *push* forzado, reescritura de historia, eliminación accidental e integraciones que omitan verificaciones necesarias, sin aprobaciones obligatorias que impidan la ejecución autónoma autorizada, y sin modificar la configuración remota si el entorno no tiene permisos
   * - Configuración efectiva (2026-11-28, 05:08 UTC, consultas de solo lectura)
     - ``gh api repos/NestorMonroy/ehangor/branches/main`` y ``…/branches/develop``: ``"protected": false``, ``"protection": {"enabled": false, …}`` (código 0). ``gh api repos/NestorMonroy/ehangor/branches/<rama>/protection``: HTTP 403 «Resource not accessible by integration» (código 1) en las dos ramas: la credencial del entorno no puede leer ni cambiar la protección clásica, aunque ``gh api repos/NestorMonroy/ehangor`` informa ``permissions.admin: true``. ``gh api repos/NestorMonroy/ehangor/rulesets`` (también con ``includes_parents=true``), ``…/rules/branches/main`` y ``…/rules/branches/develop``: ``[]`` (código 0): ningún *ruleset* aplica. Repositorio público, rama por omisión ``main``. **No hay protección efectiva**; no se modificó nada
   * - Alternativas
     - \(a) Un *ruleset* del repositorio sobre ``main`` y ``develop`` con las reglas ``deletion`` (impide borrarlas) y ``non_fast_forward`` (impide el *push* forzado y, con él, la reescritura de historia publicada), sin reglas de *pull request*, aprobaciones ni comprobaciones de estado; (b) la protección clásica con ``allow_force_pushes: false`` y ``allow_deletions: false``, sin revisiones obligatorias; (c) mantener la situación y registrar G9 como externa no verificada
   * - Recomendación
     - \(a)
   * - Justificación
     - Cubre la dirección del §113 en lo que el servidor puede decidir sin CI (ADR-0021): *push* forzado, reescritura y borrado. No exige aprobaciones, así que un *push* de avance rápido de una integración autorizada sigue funcionando. Frente a (b), su estado se puede comprobar desde este entorno (``…/rules/branches/<rama>`` respondió; ``…/protection`` no), lo que permite verificar G9 sin permisos de administración. La parte «integraciones que omitan verificaciones necesarias» la cubre el ``pre-push`` con las siete verificaciones (G15): sin CI, el servidor no puede ejecutarlas
   * - Impacto
     - Un *push* forzado o un borrado de esas ramas se rechaza en el servidor; no afecta a las ramas temporales ni al flujo de integración por avance rápido o ``--no-ff`` (G18)
   * - Dependencias
     - Permisos de administración del repositorio con una credencial que los tenga (el Responsable): la del entorno recibe HTTP 403
   * - Evidencia
     - Respuestas de la API citadas en «Configuración efectiva»
   * - Actividades bloqueadas
     - Declarar G5 y G9 verificadas por un control externo
   * - Actividades que continúan
     - Todas: DN-09 no bloquea la 1.3.0 (§113)
