.. _project-management-agent-coordination:

=======================
Coordinación de agentes
=======================

:Responsabilidad: fijar cuándo y cómo puede el ejecutor VM-a753 repartir trabajo de ``ehangor`` entre agentes, quién responde de cada resultado y cómo se integra y se verifica. Desde la 1.4.3, también el enfoque de desarrollo dirigido por humanos y ejecutado por agentes, el catálogo de *Agent Roles* y de *Skills* de ``.agents/``, el contrato de asignación, la ingeniería de contexto y la política del *Persistent Agent Workspace* (``.agents/workspace/``).
:Estado: procedimiento vigente desde la instrucción ehangor 1.2.1 (§6 a §8 y §26 a §33), 2026-11-27; reconciliado con la 1.3.0 (§9 a §31) y con la 1.4.0 (§149 a §170), 2026-11-28; ampliado con la 1.4.3 (§5, §19, §22 a §43, §52 y §57 a §86), 2026-11-30, en los §10 a §20. Las asignaciones concretas de cada ejecución no viven aquí: se registran en el :doc:`registro de ejecuciones </project-management/execution-register>`.
:Autoridad: el Responsable. La autorización es una excepción expresa: no es una política general de uso de agentes.

.. _project-management-agent-coordination-1-autorizacion:

1. Autorización
---------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Contenido
   * - Restricción original
     - «No utilizar subagentes» (instrucciones 1.0.0, §5; 1.1.0; 1.1.1; 1.2.0, §5). Se conserva como antecedente; las instrucciones originales no se modifican
   * - Autorización posterior
     - 1.2.0: orden expresa del Responsable en su mensaje de encargo, que eligió usar agentes cuando se le planteó el conflicto con el §5. 1.2.1, §6; 1.3.0, §5 y §9; 1.4.0, §5 y §149; 1.4.3, §79: autorización expresa por instrucción
   * - A quién
     - Exclusivamente al ejecutor VM-a753
   * - Para qué
     - El trabajo autorizado de ``ehangor``: investigación, análisis, modelado, herramientas de ingeniería, pruebas y auditoría, con los mecanismos nativos del entorno (sin desarrollar un sistema de agentes, §149)
   * - Qué no permite
     - Ampliar el alcance, iniciar E3, cambiar la arquitectura técnica futura, extender la autorización a otras VM o proyectos, ni cambiar las restricciones sobre Kaupamex o Thyrox
   * - Vigencia
     - Desde la orden de la 1.2.0 para esa ejecución y desde la 1.2.1 en adelante, mientras una instrucción posterior no la retire

La representación en el cumplimiento está en la :doc:`matriz </project-management/compliance-matrix>`: la restricción original queda exceptuada en la 1.2.0 (cambio autorizado AC-01) y sustituida desde la 1.2.1 (AC-02); ni la excepción ni la sustitución son un incumplimiento.

2. Responsabilidad del coordinador
----------------------------------

VM-a753 responde de interpretar la instrucción, planificar, descomponer, asignar, ordenar las dependencias, controlar las modificaciones, resolver conflictos, verificar, integrar, preservar la evidencia, publicar y concluir el cumplimiento. **Que un agente termine no satisface una obligación, y que una rama se integre no es evidencia de cumplimiento**: el coordinador comprueba el significado y la calidad de cada resultado.

3. Planificación y secuencia
----------------------------

``Plan → Execute → Observe → RePlan → Verify`` (1.3.0, §11). El plan inicial no es inmutable: un hallazgo que revela trabajo indispensable entra en el plan restante y no se traslada por defecto a una instrucción futura. Descomposición: objetivo → obligación → actividad → operación → criterio → evidencia; no se convierte cada orden ni cada apartado en una tarea (§12).

Cada actividad declara entradas, resultados, precedentes, actividades independientes, autoridades afectadas y condiciones de inicio y de terminación; está disponible cuando sus dependencias indispensables están satisfechas (§13). Estados operativos de una actividad, distintos de la vigencia y del veredicto de la matriz y **no** registrados en ella: ``READY``, ``RUNNING``, ``WAITING_DEPENDENCY``, ``UNDER_REVIEW``, ``REWORK_REQUIRED``, ``VERIFIED``, ``BLOCKED``, ``DEFERRED`` (§14); su seguimiento usa la lista de tareas del entorno.

Secuencia general: ``Recuperación → Dependencias → Asignación → Ejecución → Verificación antes de integrar → Integración → Verificación independiente → Reconciliación → Publicación``.

No se ejecutan en paralelo actividades que modifican la misma autoridad o cuyos resultados dependen unos de otros. Lección de la 1.2.0: cinco frentes paralelos tocaron la matriz de cumplimiento, el modelo de productos de trabajo y otras autoridades compartidas, y su integración exigió resolver conflictos que la 1.2.1 audita.

4. Contrato de asignación y contexto
------------------------------------

Cada agente recibe por escrito: objetivo; obligaciones asignadas; rol; alcance y exclusiones; referencia Git inicial y *worktree*; archivos que puede modificar; autoridades que debe consultar sin modificar; mecanismos existentes que debe usar (nombre, ubicación, interfaz, contrato, pruebas, limitaciones); dependencias; resultados esperados; criterios de aceptación con sus órdenes de verificación; evidencia requerida; condición de entrega (resultado verificado, trabajo restante, limitaciones, bloqueos, archivos cambiados, evidencia). Una descripción general del tema no es una asignación (§16, §20). No se exige un archivo por asignación: el contrato va en el encargo.

Contexto en tres niveles (§17, §18): **común obligatorio** (objetivo, identidad, alcance, restricciones, decisiones vigentes, reglas Git, política de reutilización, criterios de calidad, autoridad del coordinador), en un único archivo de reglas comunes por ejecución fuera del repositorio; **específico** (responsabilidad, obligaciones, entradas, archivos, herramientas, criterios), en el encargo; **bajo demanda** (investigaciones, referencias, historiales, resultados de otros agentes), indicado por identidad, ubicación y motivo de consulta, sin copiarlo. Un resumen no sustituye a la fuente cuando hay que comprobar su contenido exacto. El estado del proyecto se recupera de sus autoridades (Git, matriz, registro de ejecuciones, plan de continuidad, inventarios), no del historial conversacional (§19).

Roles (1.3.0, §15; 1.4.0, §154): investigación, análisis, modelado, ejecución, verificación (no corrige en silencio lo que audita) e integración (siempre el coordinador). No se exige una instancia por rol. Un agente puede tener roles distintos en actividades distintas si se preserva la independencia de la verificación.

**Nota (1.4.3).** Desde la 1.4.3 el contexto común está versionado en ``.agents/context/common.md`` (ya no es un archivo por ejecución fuera del repositorio), el contrato de asignación tiene la forma de ``.agents/context/assignment-template.md`` (§18) y los seis roles anteriores se reparten en el catálogo de *Agent Roles* del §16, donde se indica qué rol asume cada uno. El texto anterior se conserva como antecedente.

.. _project-management-agent-coordination-5-propiedad-de-las-autoridades:

5. Propiedad de las autoridades
-------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Autoridad transversal
     - Un único responsable de integración por ejecución
   * - Matriz de cumplimiento, modelo de productos de trabajo, matriz de aplicabilidad, plan de continuidad, índices compartidos, inventario de mecanismos, registro de ejecuciones, registro de ramas, registro de hallazgos
     - El responsable figura en la asignación de la ejecución; los demás agentes entregan **propuestas** (archivo, texto actual, texto nuevo, motivo) y no editan el archivo. **Tampoco** se autoriza en un contrato que otro agente edite líneas de una autoridad transversal, ni siquiera para reapuntar enlaces a un archivo que retira: esos cambios se entregan como propuesta y los aplica quien integra

**Identificadores de registros compartidos (corrección de la 1.4.0, I140-158).** El coordinador reserva en cada asignación los identificadores nuevos que el agente puede crear en registros compartidos (número de ADR, identificadores de catálogos) y el registro de decisiones figura en la tabla de propietarios. Origen: dos agentes asignaron en paralelo ADR-0039 a decisiones distintas; se detectó antes de integrar y uno renumeró a ADR-0040 con un commit nuevo.

**Filas de disposición e índices de la base de conocimiento (corrección de la 1.4.1, I141-124b).** Las filas del CSV de disposición (``doc/engineering/document-disposition.csv``), su vista generada y las entradas de los índices de la base de conocimiento son autoridad transversal del coordinador. El contexto de una ejecución no autoriza a los frentes a editarlas: cada frente entrega su fila y su entrada de índice como propuesta en sus hallazgos, y el coordinador las aplica con una sola regeneración de la vista por integración. Origen: en la 1.4.1 el contexto pidió a cada frente añadir su fila y su entrada, y la vista generada cambió en 18 commits de ``37c76d4..1f3500a``, con conflictos en cada integración (§124 de la 1.4.1: la producción distribuida debe evitar regeneraciones repetitivas de vistas canónicas).

**Integración de documentos nuevos en el mismo commit de fusión (corrección de la 1.4.2, QA142-S-09 y QA142-S-17).** Cuando una rama de un frente añade documentos, el coordinador la integra con ``git merge --no-ff --no-commit``, aplica en el mismo árbol las filas de disposición y las entradas de índice propuestas por el frente, regenera la vista una vez y solo entonces crea el commit de fusión. Así ningún commit de la línea de integración deja documentos sin fila ni índice y cada punto de integración regenera la vista una sola vez. Origen: en la 1.4.2 la regeneración por lote dejó 13 de 20 commits intermedios de la línea de integración sin pasar el gate ``docs``.

En el análisis (1.4.0, §158 y §159) la propiedad temporal se extiende a la visión, los objetivos, el modelo de capacidades, el diccionario, el modelo conceptual, los interesados y el registro de decisiones: la tabla de propietarios de la ejecución va en el contexto específico del análisis. **La visión es una autoridad transversal del coordinador**: un agente que encuentra una contradicción con ella entrega hallazgo, fuente, evidencia, impacto, propuesta y productos afectados, y no la modifica para hacerla coincidir con su modelo.

**Incidencia de la 1.2.1 y su corrección.** El contrato de ``ws/records`` autorizó editar «solo las líneas que enlacen a archivos que retires» en otros documentos; con ello editó 20 enlaces de la matriz de cumplimiento (``9f189e0``) mientras ``ws/obligations`` era su único responsable, y la integración ``85ab99e`` tuvo conflicto (resuelto sin pérdida: se conservaron las filas del frente y se reapuntaron los 20 enlaces). Fue un defecto de la asignación del coordinador, no de los agentes; la regla anterior lo impide en adelante (obligación ``I121-30`` de la :doc:`matriz de cumplimiento </project-management/compliance-matrix>`).

.. _project-management-agent-coordination-6-aislamiento:

6. Aislamiento
--------------

Cada agente trabaja en su propio *worktree* y su rama local ``ws/<responsabilidad>``, creada desde la rama de trabajo de la ejecución. Se registran la rama y el SHA iniciales, el entorno virtual propio y los archivos autorizados. Ningún agente modifica *worktrees* ajenos, integra en ramas permanentes, publica, borra trabajo de otros ni modifica los repositorios de referencia.

7. Ejecución, entrega y cierre de un agente
-------------------------------------------

Operaciones del entorno de ejecución, sin desarrollar otras (§21, §31): crear un agente con su encargo; enviarle contexto complementario o reanudarlo por mensaje con su identidad; recibir la notificación de su terminación; reasignar abriendo un nuevo encargo. No se construye un planificador, una base de datos de agentes, un sistema de reclamaciones ni de mensajería.

Ejecución no bloqueante (§22, §23): mientras un agente trabaja, el coordinador avanza actividades independientes; espera solo cuando el resultado es indispensable o hay que sincronizar una integración. La concurrencia la deciden las actividades realmente independientes y la contención de archivos, no un número fijo de agentes; un mecanismo determinista existente se prefiere a un agente.

**Persistencia de hallazgos (1.4.0, §160 y §161).** Cada agente guarda progresivamente, sin esperar a su respuesta final, las fuentes consultadas (rutas, commits, referencias), los hallazgos, conceptos, necesidades, relaciones, contradicciones, hipótesis, decisiones pendientes, evidencia, cambios, limitaciones y trabajo restante, en un archivo de hallazgos propio fuera del repositorio que indica el contexto común; lo que tiene autoridad pasa al repositorio por sus commits o por la integración del coordinador. *Desde la 1.4.3 ese archivo vive en la carpeta de la actividad,* ``.agents/workspace/<task_id>/findings/``, *y se versiona por hito en la rama del agente (§19).* Antes de terminar, reasignarse, compactar contexto, cambiar de estrategia, esperar una dependencia o interrumpirse deja una frontera recuperable (qué investigó, qué encontró, qué evidencia hay, qué modificó, qué criterios satisfizo, qué queda y cómo continuar). No se escriben informes narrativos por agente ni razonamientos extensos cuando bastan resultados, fuentes, decisiones y pendientes.

**Agente que espera una autorización (1.4.0, §163).** El coordinador detecta la espera, identifica la operación, comprueba si es una decisión ya autorizada o una restricción real del entorno, recupera los hallazgos del agente, resuelve dentro de su autoridad y reanuda o reasigna; mientras, continúa con lo independiente. No se eluden los controles de permisos. Antecedente: en la 1.3.0 el agente de auditoría de los lotes D y E quedó a la espera sin respuesta y la auditoría integral cubrió su alcance.

**Prohibición de** ``--no-verify`` **(1.4.0, §168).** Rige para el coordinador, los agentes, los *worktrees*, los clones auxiliares, las simulaciones que hagan commits y las operaciones locales y publicadas: un entorno desechable no es una excepción. Se conservan las medidas correctivas del incidente de la 1.3.0 (I130-07b): la prohibición figura en el contexto común de cada agente y su entrega se revisa antes de integrar.

Antes de entregar, el ejecutor revisa su trabajo (``Generate → Self-Review → Verify → Correct → Re-Verify → Integrate``, §27); no se integra un resultado conocido como incorrecto. Un agente concluye cuando entrega resultado, evidencia, pruebas, limitaciones, pendientes, archivos modificados, referencia Git y estado de sus obligaciones. Una respuesta narrativa no basta. Si agota su presupuesto, se preserva su estado y se reanuda o se reasigna (§24); el agotamiento no es un veredicto. Lo pendiente y corregible se reasigna. Terminación de una orden, de un agente, de una actividad, de una obligación y de la instrucción son cosas distintas (§30).

.. _project-management-agent-coordination-8-verificacion-independiente:

8. Verificación independiente
-----------------------------

Después de integrar, un agente de QA distinto de los que produjeron el trabajo audita la configuración integrada contrastando artefactos, código, pruebas, historial y evidencia, no los informes de los agentes. Ciclo: ``resultado integrado → auditoría → hallazgo → corrección → verificación dirigida → nueva auditoría → resultado cualificado``; cada vuelta debe reducir pendientes o demostrar un bloqueo real. El coordinador reconcilia el resultado de QA y decide el veredicto con evidencia. Clases de hallazgo (§28): error crítico, pérdida de información, incumplimiento, brecha de justificación, defecto estructural, defecto semántico, inconsistencia de referencia, evidencia insuficiente, mejora opcional, decisión pendiente, bloqueo externo; una mejora opcional no se convierte en obligación de cierre. Ante un fallo se determina la causa (defecto localizado, falta de contexto, herramienta desconocida, dependencia, estrategia, recursos, bloqueo) y no se repite indefinidamente la misma estrategia (§29). Desde la 1.3.0 la verificación también se hace **por lotes antes de integrar** (§128), además de la auditoría integral de la configuración común (§129). Lecciones de la 1.3.0: la verificación de un lote se hace **sobre su commit**, no sobre el árbol de trabajo, e incluye las pruebas que leen la documentación real; ninguna orden de verificación se encadena con una tubería que oculte su código de salida; una comprobación sobre la fuente no prueba lo que publica el sitio (un literal en negrita perdió su forma solo en el HTML).

**Evaluación de los agentes (1.4.0, §169).** No se evalúa por número de agentes, respuestas, documentos, diagramas, commits, pruebas u obligaciones, ni por un porcentaje agregado: se evalúan resultados aceptados, cobertura real, calidad semántica, hallazgos útiles, defectos detectados pronto, trabajo duplicado, reutilización, consistencia, recuperabilidad, correcciones y contribución al objetivo. Las métricas de presupuesto (tokens, tiempo, llamadas) se usan solo si el entorno las ofrece; no se inventan (§165).

9. Cierre de ramas de agentes
-----------------------------

Tras integrar y verificar: se comprueba que cada rama de agente es antecesora de la rama de trabajo (``git merge-base --is-ancestor``), se retiran los *worktrees* y se cierran las ramas locales con ``git branch -d``. Se registran en el :doc:`registro de ramas </project-management/repository-branches>`.

.. _project-management-agent-coordination-10-enfoque-de-desarrollo:

10. Enfoque de desarrollo (1.4.3, §5)
-------------------------------------

**Human-directed, agent-executed software development** (desarrollo dirigido por humanos y ejecutado por agentes) describe la adaptación operativa de ``ehangor``: el Responsable conserva la dirección estratégica, las decisiones reservadas (:ref:`gobierno, §2 <project-management-governance-2-roles-y-autoridades>`) y la autoridad sobre el producto; los agentes ejecutan actividades autorizadas de investigación, análisis, diseño, implementación, verificación y gestión dentro del alcance delegado. Es una denominación propia del proyecto, **no** una metodología internacional estandarizada: no sustituye la adaptación de RUP del :doc:`caso de desarrollo </engineering/development-case>` ni el gobierno de PMBOK 8; organiza cómo se ejecuta el trabajo cuando lo hacen agentes.

Los recursos operativos de ese enfoque están en ``.agents/`` (1.4.3, §22): contexto común, roles, Skills y espacio de trabajo persistente. ``.agents/`` no depende de ningún proveedor ni entorno de ejecución, no usa los nombres ``.claude/`` ni ``workbench/`` y su nombre no implica conformidad con un estándar externo. Su contenido es operativo (Markdown, JSON, código); la documentación formal sigue en ``doc/`` en RST (§33) y prevalece.

.. _project-management-agent-coordination-11-fundamentos:

11. Fundamentos de ingeniería de agentes (1.4.3, §35 y §36)
-----------------------------------------------------------

Qué aporta el entorno y qué aporta el repositorio. ``ehangor`` no construye un *Agent Runtime* propio para tener un espacio de trabajo persistente (§35).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Concepto
     - Responsabilidad
     - Realización en ``ehangor``
   * - Agent Runtime
     - Entorno que administra la ejecución
     - El del ejecutor (VM-a753); no se desarrolla otro (§7)
   * - Agent Loop
     - Ciclo de acciones, observaciones y actualización
     - ``Plan → Execute → Observe → RePlan → Verify`` (§3) y ``Generate → Self-Review → Verify → Correct → Re-Verify → Integrate`` (§7)
   * - Workspace
     - Espacio donde se producen artefactos
     - El *worktree* de cada agente (transitorio, §6); lo que debe sobrevivir a la sesión pasa al *Persistent Agent Workspace* (§19)
   * - Memory System
     - Persistencia y recuperación de información
     - Git, las autoridades de ``doc/`` y ``.agents/workspace/`` (tabla siguiente)
   * - Context
     - Información disponible para una ejecución concreta
     - Capas del §12
   * - Tools
     - Operaciones ejecutables
     - Las del entorno (lectura, escritura, órdenes) y los mecanismos del repositorio (``tools/``, ``scripts/``, ``.githooks/``)
   * - Skills
     - Conocimiento operativo reutilizable
     - ``.agents/skills/<skill>/SKILL.md`` (§17)
   * - Harness
     - Instrucciones, restricciones, herramientas y verificación
     - Contexto común, contrato de asignación, aislamiento, *hooks*, gates y revisión independiente (§14)

Tipos de memoria (§36), sobre mecanismos existentes, sin bases de datos dedicadas ni base vectorial:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Memoria
     - Aplicación
     - Dónde vive
   * - Working Memory
     - Contexto y resultados durante la actividad
     - Contexto de la sesión y árbol de trabajo del *worktree*; no es durable (§12)
   * - Episodic Memory
     - Ejecuciones anteriores y su evidencia
     - :doc:`Registro de ejecuciones </project-management/execution-register>`, historia de Git, ``doc/quality/experiments/``, hallazgos de ``.agents/workspace/<task_id>/findings/``
   * - Semantic Memory
     - Conocimiento consolidado
     - Autoridades de ``doc/`` (base de conocimiento, análisis, requisitos, arquitectura)
   * - Procedural Memory
     - Políticas, Skills, metodología y procedimientos
     - ``doc/standards/``, este documento, el caso de desarrollo, ``.agents/context/``, ``.agents/roles/`` y ``.agents/skills/``

.. _project-management-agent-coordination-12-ingenieria-de-contexto:

12. Ingeniería de contexto y carga progresiva (1.4.3, §37 a §39)
----------------------------------------------------------------

El contexto de un agente no se construye copiando instrucciones históricas completas ni sustituyendo números de versión (§37). Se compone de cinco capas, cada una con un lugar persistente:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Capa
     - Contenido
     - Dónde
   * - Común persistente
     - Visión, gobierno, restricciones, principios, autoridades, reglas de desarrollo y de Git
     - ``.agents/context/common.md`` (versionado; sustituye al archivo de reglas comunes por ejecución del §4)
   * - Rol
     - Responsabilidad, conocimiento, operaciones, Skills, límites, productos
     - ``.agents/roles/<rol>.md`` (§16)
   * - Iteración
     - Objetivo vigente, configuración, alcance, prioridades, restricciones específicas
     - Entrada ``RUN-<versión>`` del registro de ejecuciones y frontera del :doc:`plan de continuidad </project-management/continuity-plan>`; la asignación cita las secciones de la instrucción que cubre, sin copiarla
   * - Asignación
     - Actividad, dependencias, evidencia, permisos, autoridades, criterios de aceptación
     - Encargo o ``.agents/workspace/<task_id>/assignment.md`` (§18)
   * - Retroalimentación
     - Verificaciones, hallazgos, correcciones, restricciones descubiertas, estado de continuidad
     - ``.agents/workspace/<task_id>/findings/``, hallazgos de QA, salidas de los verificadores

**Carga progresiva (§38).** Orden de lectura: contexto común (siempre); contrato del rol; asignación; solo las autoridades y Skills que la asignación nombra; hallazgos previos de la actividad. El orden está en ``.agents/README.md``. Reducir contexto no autoriza omitir restricciones obligatorias: las que valen para todos están en el contexto común y las específicas, en la asignación.

**Contexto frente a memoria persistente (§39).** La ventana de contexto no es almacenamiento durable; compactarla no es una copia de seguridad; un resumen conversacional no sustituye una autoridad. Por eso la persistencia progresiva (§7, §19) es obligatoria y el estado se recupera de Git y de las autoridades (§4).

.. _project-management-agent-coordination-13-compact-checkpoint-handoff:

13. Compact, Checkpoint, Handoff y planificación persistente (1.4.3, §40 y §41)
-------------------------------------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Mecanismo
     - Finalidad
     - Realización
   * - Compact
     - Reducir contexto conversacional
     - Del entorno. Antes de compactar, el agente deja una frontera recuperable (§7)
   * - Checkpoint
     - Conservar estado recuperable
     - Commit por hito en ``ws/<task_id>`` con los hallazgos de la actividad; no hay un directorio de *checkpoints* (§19.2)
   * - Handoff
     - Transferir una actividad
     - Sección «Frontera» de los hallazgos: qué se realizó, qué evidencia existe, dónde, qué falta, qué restricciones siguen. Skill ``handoff``. No sustituye los productos por su resumen
   * - Work Product
     - Preservar el resultado del trabajo
     - El archivo en su autoridad de destino (``doc/``, ``.agents/``, código) o, si es un medio de reproducción, en la carpeta de la actividad
   * - Git
     - Conservar configuraciones e historial
     - Ramas, commits y el :doc:`registro de ramas </project-management/repository-branches>`

**Planificación (§41).** Cuatro planes distintos, ninguno solo en el contexto de un modelo:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Plan
     - Dónde
     - Persistencia
   * - Plan de preparación de una ejecución
     - Asignaciones y reparto en olas del coordinador; el reparto queda en el campo «Coordinación» del registro de ejecuciones
     - Persistente al cerrar
   * - Progreso operativo de la sesión
     - Lista de tareas del entorno con los estados del §3
     - Temporal; lo recuperable va a los hallazgos
   * - Plan persistente de continuidad
     - Plan de continuidad (proyecto) y «Frontera» de cada actividad (``findings/``)
     - Persistente
   * - Planificación del proyecto
     - Planes de iteración y gobierno
     - Persistente; no la modifican los agentes sin delegación

No se mantienen planes más detallados de lo que la actividad necesita para recuperarse.

.. _project-management-agent-coordination-14-harness-y-evaluacion:

14. Harness y evaluación de agentes (1.4.3, §42 y §43)
------------------------------------------------------

No se confía en que el modelo recuerde todas las instrucciones: cada control del §42 tiene un mecanismo o se declara su límite.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Control
     - Mecanismo
     - Límite conocido
   * - Restricciones de escritura
     - ``write_scope`` de la asignación; propiedad de las autoridades (§5)
     - Sin verificador automático: se comprueba con ``git diff --name-only <base>...<rama>`` al recibir la entrega (Skill ``independent-review``)
   * - Verificadores
     - Siete gates (``tools.verification.run_checks``) y *hooks* ``commit-msg`` y ``pre-push``
     - La vista de disposición documental depende de las referencias desde ``.agents/``: un frente que cita rutas de ``doc/`` la desactualiza y la regenera solo el coordinador (§5)
   * - Aislamiento
     - *Worktree* y rama ``ws/<task_id>`` (§6)
     - —
   * - Revisión independiente
     - QA sin participación en el trabajo (§8); Skill ``independent-review``
     - —
   * - Evidencia de ejecución
     - ``run_checks --record``; registros de ``doc/quality/experiments/``
     - —
   * - Depuración sistemática
     - Skill ``systematic-debugging``; *stop-on-error* de ``run_checks``
     - —
   * - Prevención de duplicación
     - El coordinador consulta registro, continuidad, manifiestos y hallazgos antes de asignar (Skill ``configuration-recovery``)
     - —
   * - Integración controlada
     - Skill ``consistent-integration`` (§5)
     - —
   * - Recuperación
     - Carpeta de actividad y Skill ``handoff``
     - —
   * - Comprobación de resultados
     - Verificación manager–worker (§20)
     - —

Un verificador nuevo debe comprobar contratos, no solo la existencia de archivos (§42). **Evaluación de agentes (§43):** rige el criterio del §8 (1.4.0, §169): las cantidades de agentes, *tokens*, archivos, líneas, commits, pruebas verdes, referencias u obligaciones reclasificadas sirven para diagnóstico y no sustituyen la evaluación de calidad, valor, evidencia, integridad, recuperación y consecuencias.

.. _project-management-agent-coordination-15-distinciones:

15. Distinciones de la coordinación (1.4.3, §52)
------------------------------------------------

Complementa las nociones de :ref:`actores, §3 <analysis-actors-3-interesado-actor-rol-y-entidad>` y :ref:`§3.1 <analysis-actors-31-modelo-del-producto-y-modelo-del-desarrollo>` (modelo del producto y modelo del desarrollo) en lo que toca a la ejecución mediante agentes; si difieren, prevalece aquella autoridad:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Concepto
     - Responsabilidad
     - En la coordinación de ``ehangor``
   * - Stakeholder
     - Persona u organización con intereses, necesidades, derechos, influencia o autoridad
     - El Responsable (SH-02 en :ref:`interesados <business-stakeholders-and-needs-2-interesados>`); un agente no es un interesado
   * - Actor
     - Rol externo que participa en una interacción con el sistema modelado
     - Responsable, Evaluador y Agente de implementación actúan sobre el proyecto, no sobre el producto; de ellos solo el Evaluador es actor, y lo es del sistema de validación, no de ``ehangor`` (:ref:`actores, §2 <analysis-actors-2-actores-del-proceso-de-desarrollo-y-validacion>`). Un agente no es actor del producto
   * - Project Role
     - Responsabilidad dentro del desarrollo
     - Los nueve roles del :ref:`gobierno, §2 <project-management-governance-2-roles-y-autoridades>`, como en :ref:`actores, §3.1 <analysis-actors-31-modelo-del-producto-y-modelo-del-desarrollo>`. Responsable del proyecto, Agente de implementación y Evaluador en Windows, que ADR-0023 llama «roles», figuran en el gobierno como quienes asumen esos roles; su noción está en :ref:`actores, §2 <analysis-actors-2-actores-del-proceso-de-desarrollo-y-validacion>`. La lectura de ADR-0023 está pendiente del Responsable (actores, §3.1)
   * - Agent Role
     - Responsabilidad operativa delegable a un agente
     - Los archivos de ``.agents/roles/`` (§16); subdividen lo que el gobierno atribuye al Agente de implementación y a la coordinación del ejecutor
   * - Agent Instance
     - Instancia que ejecuta una asignación
     - Un agente creado por el ejecutor con un encargo; su nombre es temporal (§18)
   * - Tool
     - Recurso utilizado para actuar
     - Operaciones del entorno y mecanismos de ``tools/``
   * - Model
     - Recurso de inferencia utilizado por el agente
     - No se nombra como autor en documentos, código ni commits (:doc:`vocabulario </architecture/design-vocabulary>`)
   * - Approval Authority
     - Autoridad facultada para aprobar una decisión
     - El Responsable para las decisiones reservadas; el coordinador solo integra y verifica dentro de la delegación de la instrucción

.. _project-management-agent-coordination-16-catalogo-de-agent-roles:

16. Catálogo de Agent Roles (1.4.3, §57 a §72)
----------------------------------------------

Un *Agent Role* es una responsabilidad persistente; una asignación es una actividad concreta (§57). Una responsabilidad asume actividades en distintas iteraciones; una sesión puede asumir varios roles compatibles; no se inicia una instancia por rol. Cada contrato tiene los quince elementos del §60 (identidad, propósito, responsabilidad, competencias, contexto obligatorio, autoridades consultables, operaciones permitidas y restringidas, Skills, productos, evidencia, relaciones, preservación, condiciones de revisión y límites de autoridad) y ninguno se define como «experto en» un tema.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Agent Role
     - Archivo
     - Rol de proyecto al que sirve (gobierno, §2)
     - Rol anterior del §4
     - Activación (§72)
   * - Coordinator
     - ``.agents/roles/coordinator.md``
     - Coordinación del ejecutor (§2 de este documento)
     - integración
     - Prioritario; lo asume la sesión principal
   * - Business Analysis
     - ``.agents/roles/business-analysis.md``
     - Análisis de negocio
     - análisis
     - Prioritario
   * - Domain Analysis
     - ``.agents/roles/domain-analysis.md``
     - Análisis y diseño (vocabulario y modelo conceptual)
     - análisis, modelado
     - Prioritario
   * - Requirements
     - ``.agents/roles/requirements.md``
     - Requisitos
     - análisis, modelado
     - Prioritario
   * - UI/UX
     - ``.agents/roles/ui-ux.md``
     - Requisitos; Análisis y diseño (interacción)
     - análisis
     - Prioritario
   * - Research
     - ``.agents/roles/research.md``
     - Cualificación técnica; Análisis de negocio (investigación)
     - investigación
     - Prioritario
   * - QA
     - ``.agents/roles/qa.md``
     - Calidad y aceptación (comprobación)
     - verificación
     - Prioritario
   * - Knowledge Management
     - ``.agents/roles/knowledge-management.md``
     - Dirección del proyecto (continuidad)
     - —
     - Prioritario
   * - Architecture
     - ``.agents/roles/architecture.md``
     - Arquitectura
     - modelado
     - Prioritario
   * - Core Engineering
     - ``.agents/roles/core-engineering.md``
     - Agente de implementación (pruebas y código)
     - ejecución
     - Según necesidad: requiere implementación autorizada
   * - DevOps
     - ``.agents/roles/devops.md``
     - Publicación y distribución; herramientas
     - ejecución
     - Según necesidad
   * - Security
     - ``.agents/roles/security.md``
     - Requisitos (suplementarios); Arquitectura
     - investigación
     - Según necesidad
   * - AI/ML
     - ``.agents/roles/ai-ml.md``
     - Cualificación técnica (modelos e inferencia)
     - investigación
     - Según necesidad
   * - Multimedia
     - ``.agents/roles/multimedia.md``
     - Cualificación técnica (multimedia)
     - investigación
     - Según necesidad

**Reconciliación.** Los roles de proyecto (gobierno, §2; ADR-0023; caso de desarrollo, §5) no cambian: el catálogo los subdivide para delegar, no los sustituye, y nada de lo reservado al Responsable (gestión del producto, dirección del proyecto, aceptación) es un *Agent Role*. Los seis roles operativos del §4 quedan absorbidos según la columna correspondiente. No se crearon roles para el Evaluador en Windows (persona) ni para la integración (es del Coordinator).

**Backend, Core y Server (§66).** El candidato «Backend» se establece como **Core Engineering**: en el :doc:`vocabulario </architecture/design-vocabulary>` «backend» ya designa el backend de un runtime de inferencia, y :doc:`ADR-0032 </architecture/decisions/adr-0032-reusable-engine-and-platform-capabilities>` rechaza por ahora el cliente-servidor y fija un motor independiente de la interfaz. *Core* es el comportamiento interno del producto, con independencia de dónde se ejecute; *Backend*, la parte servidora de una topología cliente-servidor (inexistente) o el backend de inferencia; *Server*, una topología candidata que decide la arquitectura y aprueba el Responsable. El nombre del rol no impone topología; si una topología con servidor se aprobara, se evaluaría un rol distinto.

**Restricciones específicas (§61 a §71)** en cada contrato: Coordinator no aprueba decisiones reservadas; Business Analysis no deriva necesidades solo de la implementación; Domain Analysis no empieza por tablas, clases, esquemas ni APIs; Requirements no adapta requisitos al código; UI/UX no elige *framework* ni presenta una propuesta como interfaz aprobada; Core Engineering no impone topología; Architecture no fija la arquitectura objetivo definitiva; QA no modifica criterios y mantiene independencia; DevOps no elige cadenas de construcción móvil; Research y Knowledge Management no crean una segunda autoridad (pueden combinarse si no comprometen la verificación); Security, AI/ML y Multimedia no introducen mecanismos por su especialización.

**Activación (§72).** Se asigna un rol solo cuando existe trabajo concreto e independiente para él.

.. _project-management-agent-coordination-17-skills:

17. Skills (1.4.3, §73 a §75)
-----------------------------

Una *Skill* es un procedimiento reutilizable; un *Agent Role*, una responsabilidad; una *Tool*, una operación ejecutable; una *Task*, una actividad asignada; un *Work Product*, su resultado (§73). No se crea un agente por procedimiento. Cada ``SKILL.md`` declara propósito, condiciones de uso, procedimiento, restricciones, evidencia y resultado esperado, y cita la autoridad y la práctica de la que procede.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Skill
     - Práctica de la que procede
   * - ``configuration-recovery``
     - «Configuración inicial» del registro de ejecuciones (RUN-1.4.2)
   * - ``findings-preservation``
     - Persistencia de hallazgos (§7; 1.4.0, §160 y §161)
   * - ``differential-evaluation``
     - Matriz diferencial de la 1.4.2 y evaluación de Thyrox; vocabularios de la :doc:`matriz de aplicabilidad </knowledge-base/research/applicability-matrix>` y de cobertura
   * - ``consistent-integration``
     - Correcciones de I141-124b y QA142-S-09/S-17 (§5); cierre de ramas (§9)
   * - ``independent-review``
     - Auditorías de la 1.2.1, 1.4.1 y 1.4.2 (§8); verificación manager–worker (§20)
   * - ``experiment-reproduction``
     - Experimentos de la 1.4.1 y la 1.4.2; :ref:`política de evidencia <quality-verification-model-9-politica-de-evidencia>`
   * - ``handoff``
     - Frontera recuperable y agente en espera (§7)
   * - ``publication``
     - Cierres de RUN-1.4.1 y RUN-1.4.2
   * - ``systematic-debugging``
     - Incidencias de RUN-1.4.2; *stop-on-error*

**No creadas.** Investigación profunda, análisis del dominio, análisis de requisitos y trazabilidad tienen ya su procedimiento en una autoridad (:doc:`metodología de investigación externa </knowledge-base/methodology/external-research>`, :doc:`modelo conceptual, §1 </analysis/domain-model>`, :doc:`requisitos y modelado </standards/requirements-and-modeling>`): una Skill lo duplicaría; los roles citan esas autoridades. La verificación contractual queda dentro de ``independent-review`` y ``systematic-debugging``. La continuidad del proyecto es el plan de continuidad; la de una actividad, ``handoff``. **Diferida:** evaluación arquitectónica, hasta que la revalidación de la arquitectura deje un procedimiento practicado.

**Consulta (§34, §75).** Ningún entorno descubre ``.agents/roles/`` ni ``.agents/skills/`` automáticamente: la asignación nombra el rol y las Skills, y el agente lee sus archivos (orden del §12). El catálogo está en ``.agents/README.md``. No se construyen integraciones específicas de un proveedor sin necesidad demostrada.

.. _project-management-agent-coordination-18-contrato-de-asignacion:

18. Contrato de asignación, identidades y permisos (1.4.3, §76 a §78)
---------------------------------------------------------------------

**Contrato (§76).** Toda actividad delegada permite recuperar trece campos: ``role``, ``task_id``, ``objective``, ``scope``, ``dependencies``, ``authorities``, ``allowed_operations``, ``write_scope``, ``constraints``, ``acceptance_criteria``, ``evidence``, ``reviewer`` y ``continuation``. Su forma está en ``.agents/context/assignment-template.md`` (Markdown; no se impone JSON). Incluye lo que pedía el §4 (objetivo, rol, alcance, referencia Git y *worktree*, archivos modificables, autoridades, mecanismos, dependencias, criterios, evidencia, condición de entrega). Va en el encargo o, si la actividad debe poder retomarla otra sesión, en ``.agents/workspace/<task_id>/assignment.md``.

**Identidades (§77).**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Identidad
     - Qué identifica
     - Registro
   * - Functional Role
     - La responsabilidad
     - ``.agents/roles/<rol>.md``
   * - Operational Assignment
     - La actividad delegada
     - ``task_id`` semántico en *kebab-case* inglés, igual al nombre de la rama ``ws/<task_id>`` y de la carpeta ``.agents/workspace/<task_id>/``
   * - Agent Identity
     - La instancia que ejecuta
     - Nombre temporal que da el entorno; solo procedencia
   * - Session Identity
     - La sesión del entorno de ejecución
     - No se registra como autoridad
   * - Execution Identity
     - La ejecución de una instrucción y sus configuraciones
     - ``RUN-<versión>`` y SHA del registro de ejecuciones
   * - Resource Claim
     - Lo reservado: ``write_scope``, rama, *worktree*, identificadores compartidos, presupuesto de recursos
     - La asignación; se libera al cerrar la rama (§9). No hay un registro de reservas aparte (§7)
   * - Approval Authority
     - Quién aprueba
     - Gobierno, §2

Una sesión puede terminar y otra asumir la misma asignación. ``task_id`` es el nombre de campo del §76: identifica una actividad delegada y no es una tarea ``Tnn`` de un slice (:doc:`vocabulario </architecture/design-vocabulary>`). El ``task_id`` no depende del nombre del agente ni es un ordinal de tablero ni lleva la versión de la instrucción (que es procedencia, en el manifiesto).

**Autoridad y permisos (§78).** Los agentes investigan, proponen, ejecutan y verifican dentro del alcance delegado. No inventan aprobaciones, no aprueban cambios de alcance, no declaran validada una hipótesis sin evidencia, no modifican políticas reservadas, no cambian criterios para obtener un veredicto favorable ni reinterpretan una restricción como autorización. Autonomía operativa, no estratégica.

.. _project-management-agent-coordination-19-persistent-agent-workspace:

19. Persistent Agent Workspace (1.4.3, §19 y §22 a §32)
-------------------------------------------------------

``.agents/workspace/`` conserva actividades, hallazgos y artefactos de ingeniería que deben sobrevivir a las sesiones de los agentes (§23). Su propósito es la continuidad y la recuperación; **no** es una segunda base de conocimiento del producto.

.. _project-management-agent-coordination-19-1-estructura:

19.1 Estructura (§24 y §28)
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Ruta
     - Responsabilidad
   * - ``.agents/README.md``
     - Responsabilidades del directorio, orden de carga y catálogos de roles y Skills
   * - ``.agents/context/``
     - Contexto común (``common.md``) y forma de la asignación (``assignment-template.md``)
   * - ``.agents/roles/``
     - Contratos de *Agent Roles*
   * - ``.agents/skills/<skill>/SKILL.md``
     - Procedimientos reutilizables
   * - ``.agents/workspace/<task_id>/``
     - Una carpeta por actividad o investigación

Dentro de una carpeta de actividad, solo lo que la actividad use: ``README.md`` (qué es y cómo se recupera), ``manifest.json`` (§19.5, desde la creación de la carpeta), ``assignment.md`` (opcional, §18), ``findings/`` (hallazgos progresivos, «Frontera» y ``proposals.md`` con propuestas para otras autoridades), ``scripts/`` y ``configuration/`` (medios de reproducción propios). No se crea ``agents/`` dentro de una carpeta: las identidades de agente son procedencia (§18). No se crean directorios vacíos.

Restricciones comprobadas del repositorio: ``pyproject.toml`` excluye ``.agents/workspace`` de ``ruff`` (``extend-exclude``, desde la integración de ``knowledge-recovery`` en la 1.4.3), de modo que los gates ``format`` y ``lint`` no examinan los ``.py`` del espacio de trabajo; los guiones nuevos de una actividad se comprueban con ``ruff check`` y ``ruff format --check`` invocados sobre su ruta, que sí los examinan (comprobado el 2026-11-30 con ``ruff`` 0.16.9 en ``ws/workspace-integrity``: sobre ``.agents/workspace`` completo, ``ruff check`` informa errores de las copias conservadas; sobre ``recovery-inventory/scripts/`` y ``workspace-integrity/scripts/``, ninguno. En ``97b50c5`` no era así: cinco guiones de la segunda pasada de recuperación, añadidos en ``c093e1a``, no cumplían ``ruff``; se formatearon con AST idéntico al ejecutado y con supresión justificada, en el propio archivo, de las reglas cuya corrección cambiaría el AST, porque sus entradas de ``/tmp`` ya no existen y no pueden reejecutarse. Los guiones trasladados de ``/tmp`` a ``thyrox-evaluation/scripts/`` tampoco cumplen ``ruff`` y se conservan tal como se ejecutaron). ``mypy`` no examina ``.agents/``; ``.gitignore`` ignora sin ancla ``state/`` y ``config.toml``, de modo que esos nombres no se usan en el espacio de trabajo.

.. _project-management-agent-coordination-19-2-responsabilidades-candidatas:

19.2 Responsabilidades candidatas (§25)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Candidata
     - Responsabilidad
     - Mecanismo equivalente existente
     - Decisión
   * - ``.agents/context/``
     - Contexto común y forma de la asignación
     - Ninguno versionado: el contexto común era un archivo por ejecución fuera del repositorio (§4)
     - **Incorporada.** Autoridad: este documento. Ciclo de vida: se corrige cuando contradice una autoridad o cambia una regla común. Versionada
   * - ``.agents/handoffs/``
     - Transferir actividades
     - «Frontera» de los hallazgos de cada actividad; plan de continuidad
     - **No incorporada:** separar la frontera de su actividad duplicaría estado y la desligaría de su evidencia
   * - ``.agents/execution-records/``
     - Registrar ejecuciones
     - :doc:`Registro de ejecuciones </project-management/execution-register>`
     - **No incorporada:** lo duplicaría (§25)
   * - ``.agents/checkpoints/``
     - Estado recuperable
     - Commits por hito en ``ws/<task_id>`` y hallazgos de la actividad (§13)
     - **No incorporada:** Git ya conserva el estado
   * - ``.agents/templates/``
     - Plantillas
     - Una sola plantilla operativa (asignación), que es contexto; las plantillas documentales están en ``doc/standards/templates/``
     - **No incorporada:** un directorio para un archivo sería ceremonial; la plantilla vive en ``.agents/context/``

.. _project-management-agent-coordination-19-3-workspace-y-base-de-conocimiento:

19.3 Workspace frente a las raíces de ``doc/`` (§26)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Ubicación
     - Responsabilidad
   * - ``.agents/workspace/``
     - Trabajo operativo, artefactos, hallazgos pendientes y medios de reproducción
   * - ``doc/knowledge-base/``
     - Conocimiento consolidado y reutilizable
   * - ``doc/quality/``
     - Evidencia y autoridades de calidad (incluidos los registros JSON de ``experiments/``)
   * - ``doc/analysis/``
     - Conocimiento del problema y del dominio
   * - ``doc/requirements/``
     - Comportamientos y restricciones requeridas
   * - ``doc/architecture/``
     - Arquitectura existente, alternativas y decisiones
   * - ``doc/project-management/``
     - Gobierno, planificación, cumplimiento y continuidad

Una investigación cuyo contenido canónico está en ``doc/knowledge-base/`` no se copia al espacio de trabajo; un resultado experimental publicado en ``doc/quality/experiments/`` tampoco: la carpeta de la actividad guarda los medios para reproducirlo y lo referencia. Cada artefacto operativo declara su autoridad de destino en el manifiesto.

**Referencias desde el espacio de trabajo a la vista de disposición.** La vista generada :doc:`disposición documental </engineering/document-disposition>` cuenta como referencias entrantes de cada documento de ``doc/`` también las que hace el Markdown de ``.agents/``: una carpeta de actividad que cita un documento es un uso real de ese documento y se mantiene en el recuento. Consecuencia operativa (comprobada en la 1.4.3: prueba de recuperación desde configuración limpia, propuesta P11, y auditoría de coordinación, AC-08): toda rama ``ws/*`` que añade o cambia citas a ``doc/`` deja la vista desactualizada hasta su integración, y el gate ``docs`` de esa rama falla solo por «view out of date». La rama no la regenera; la regenera el coordinador en el commit de fusión, como el resto de vistas compartidas (§5).

.. _project-management-agent-coordination-19-4-identidad-semantica:

19.4 Identidad semántica (§27)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La carpeta se nombra por la actividad o investigación que representa (``asr-cpu-comparison``, ``multilingual-muxing``), en inglés y *kebab-case*, igual que el ``task_id`` (§18). No se usa la versión de una instrucción, una fecha ni un ordinal como identidad (``workspace-1-4-3``, ``experiment-1-4-2``): la versión es procedencia y va en el manifiesto. Varias ejecuciones de una misma actividad se conservan en la misma carpeta, cada una con su identidad y condiciones en el manifiesto (campo ``executions``), sin duplicar la estructura.

**Nombres de lo conservado** (propuesta de ``knowledge-recovery``, integrada en la 1.4.3). Un medio de reproducción conservado por contenido cuyo nombre registra una evidencia publicada (por ejemplo, ``provenance.scripts`` de un JSON de ``doc/quality/experiments/``, que guarda el nombre y el SHA-256 de cada guion) mantiene ese nombre y su contenido exacto aunque no siga *kebab-case* (``wer_paired.py``, ``Cargo.toml``), y no se reformatea: nombre y SHA-256 son su identidad registrada. El manifiesto anota su ``origin`` y su ``sha256``. Lo que ninguna evidencia nombra puede recibir un nombre semántico al conservarse, con la ruta original en ``origin`` (así se conservaron los hallazgos de agentes de la 1.4.0 a la 1.4.2). La convención de nombres de los archivos propios nuevos sigue siendo la del contexto común, §3.

.. _project-management-agent-coordination-19-5-manifiesto:

19.5 Manifiesto (§29)
~~~~~~~~~~~~~~~~~~~~~

``manifest.json``, un objeto JSON por carpeta. Los campos se incluyen cuando corresponden a la actividad; ``activity``, ``objective``, ``provenance``, ``reproduction``, ``limitations``, ``target_authorities``, ``integration`` y ``disposition`` son obligatorios. No se implementa un formato más complejo: ningún mecanismo existente de ``ehangor`` cubría este contrato y Thyrox resuelve uno parecido con un manifiesto de cinco claves por *run* (hallazgos de ``thyrox-evaluation``).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento (§29)
     - Campo
     - Contenido
   * - Identidad de la actividad
     - ``activity``
     - ``task_id`` (igual al nombre de la carpeta)
   * - Objetivo
     - ``objective``
     - Texto literal del objetivo de la asignación
   * - Configuración Git
     - ``git``
     - ``base_branch``, ``base_commit``, ``branch``, ``worktree``
   * - Alcance
     - ``scope``
     - ``write_scope`` y exclusiones
   * - Responsabilidades
     - ``roles``
     - *Agent Roles* asumidos
   * - Referencias
     - ``references``
     - Por cada una: ubicación (URL o ruta), revisión, SHA-256 si es un archivo, licencia
   * - Artefactos y hashes
     - ``artifacts``
     - Por cada uno: ``path`` (relativa a la carpeta o al repositorio), ``sha256``, ``kind``, ``disposition`` (§19.8), ``authority`` (destino o autoridad que lo cita)
   * - Procedencia
     - ``provenance``
     - Instrucción, secciones, ``RUN-<versión>``, origen de lo recuperado (ruta y commit)
   * - Dependencias
     - ``dependencies``
     - Actividades, herramientas o entornos necesarios
   * - Condiciones experimentales
     - ``executions``
     - Por ejecución: fecha, hardware, sistema, versiones, entradas, órdenes, presupuesto. Si el registro JSON publicado en ``doc/quality/experiments/`` ya contiene esas condiciones (por ejemplo ``environment``, ``provenance``, ``method`` y ``runs``), se cita su ruta y no se copian
   * - Medios de reproducción
     - ``reproduction``
     - Rutas, relativas a la carpeta, de los guiones y configuraciones que reproducen la actividad; cada una existe. Lista vacía si no hay medios, declarándolo en ``limitations``. Las órdenes en prosa van en ``recovery``
   * - Qué se mide
     - ``metric``
     - Solo en actividades que miden algo
   * - Limitaciones
     - ``limitations``
     - Lista no vacía de lo que la actividad no comprobó o no puede ver (``blind_to`` en Thyrox)
   * - Evidencia
     - ``evidence``
     - Rutas de la evidencia publicada (por ejemplo ``doc/quality/experiments/<registro>.json``) y su nivel
   * - Autoridades de destino
     - ``target_authorities``
     - Documentos de ``doc/`` donde se integra el conocimiento
   * - Estado de integración
     - ``integration``
     - Objeto con ``state`` (un valor del §19.8) y ``commit`` de integración (*first-parent* de la rama de integración); claves opcionales ``branch`` (rama integrada) y ``note``. Una actividad de la ejecución integrada: ``INTEGRATED``. Una carpeta conservada de una ejecución anterior: ``PRESERVED_AS_EVIDENCE`` con el commit que introdujo la copia (propuesta de ``workspace-integrity``, 1.4.3, aplicada a todos los manifiestos)
   * - Condiciones de recuperación
     - ``recovery``
     - Qué leer y qué ejecutar para continuar o reproducir
   * - Disposición
     - ``disposition``
     - Disposición global de la carpeta (§19.8)

**Verificador.** ``uv run python -m tools.governance.check_agent_workspace --git`` (actividad ``workspace-integrity``, 1.4.3) examina todas las carpetas, no solo las nuevas (el gate de Thyrox solo mide manifiestos añadidos y el 49,2 % de sus *runs* no tiene manifiesto: hallazgos de ``thyrox-evaluation``): ``README.md`` y ``manifest.json`` presentes, campos obligatorios no vacíos, ``activity`` igual al nombre de la carpeta, disposiciones del vocabulario, ``integration`` como objeto, rutas de ``reproduction`` existentes (vacía solo sin ``scripts/`` ni ``configuration/``), cada artefacto con ``sha256`` coincidente o con ``sha256_at_integration`` comprobado contra ``git show``, ``artifacts`` como única clave de archivos; informa los archivos no declarados. Con ``--baseline <commit>`` detecta carpetas o entradas que existían en ese commit y ya no. Sus pruebas (``tests/tools/governance/test_check_agent_workspace.py``) muestran que la configuración válida pasa y cada defecto falla. No es todavía un gate: la coordinación lo ejecuta al integrar (Skill ``consistent-integration``).

.. _project-management-agent-coordination-19-6-politica-de-versionado:

19.6 Política de versionado (§31)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Aplica las clases de la :ref:`política de evidencia <quality-verification-model-9-politica-de-evidencia>` (durable, reproducible, temporal, histórica, generada, descartable) a lo que produce un agente:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase (§31)
     - Qué comprende
     - Tratamiento
     - Clase de evidencia
   * - Artefactos propios versionables
     - Guiones, configuraciones, manifiestos, asignaciones y hallazgos de la actividad
     - Versionados en ``.agents/workspace/<task_id>/``; los ``.py`` nuevos cumplen ``ruff`` comprobado sobre su ruta (§19.1); las copias conservadas mantienen nombre y contenido (§19.4)
     - Reproducible (la orden) o durable
   * - Información persistente
     - Conocimiento consolidado, evidencia publicada, decisiones
     - En su autoridad de ``doc/``; el espacio de trabajo la referencia, no la copia
     - Durable o histórica
   * - Recuperable mediante referencias
     - Repositorios de terceros, modelos, pesos, libros, conjuntos de datos, páginas consultadas
     - No se versiona: ubicación, revisión, SHA-256 y licencia en ``references``
     - Reproducible si la fuente sigue disponible
   * - Temporal
     - Entornos virtuales, cachés, salidas intermedias, compilaciones reconstruibles, extracciones
     - Fuera del repositorio; no se cita como evidencia
     - Temporal o descartable
   * - Sensible
     - Credenciales, cookies, tokens, URL con credenciales, datos privados, conversaciones, razonamientos internos
     - Nunca se versiona ni se escribe en un manifiesto; si un hallazgo depende de ello, se registra su existencia y la restricción
     - —
   * - Almacenamiento independiente
     - Binarios o archivos voluminosos necesarios para reproducir que no se regeneran desde el repositorio (sin Git LFS: ADR-0038)
     - Fuera de Git, en la ubicación que decida el Responsable; identidad (ruta, tamaño, SHA-256) en ``artifacts`` con disposición ``PRESERVED_AS_EVIDENCE`` o ``NOT_RECOVERED`` si se pierde
     - Durable fuera del repositorio

Un hallazgo significativo no queda en un directorio ignorado ni solo en ``/tmp``: se versiona por hito en la rama del agente (Skill ``findings-preservation``). Tampoco se resuelve versionando todo: las salidas en bruto de Thyrox (``outputs/``) son el 41,1 % de los bytes de su *workbench* (hallazgos de ``thyrox-evaluation``).

.. _project-management-agent-coordination-19-7-ciclo-de-vida:

19.7 Ciclo de vida (§32)
~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Paso
     - Quién
     - Qué y dónde
   * - 1. Identificar la actividad
     - Coordinator
     - ``task_id`` semántico; comprobar en ``.agents/workspace/`` que no existe ya una carpeta para la misma actividad
   * - 2. Preparar la asignación
     - Coordinator
     - Contrato del §18; reserva de recursos e identificadores
   * - 3. Registrar sus condiciones
     - Agente
     - Carpeta con ``README.md`` y ``manifest.json`` (``git``, ``scope``, ``provenance``) en el primer commit
   * - 4. Ejecutar
     - Agente
     - En su *worktree* ``ws/<task_id>``
   * - 5. Persistir progresivamente
     - Agente
     - Commit por hito de ``findings/`` y del manifiesto
   * - 6. Verificar
     - Agente, Coordinator, QA
     - Auto-revisión y verificadores sobre el commit; verificación manager–worker (§20); revisión independiente
   * - 7. Integrar
     - Coordinator
     - Skill ``consistent-integration``; propuestas aplicadas a sus autoridades
   * - 8. Disponer los artefactos
     - Coordinator con Knowledge Management
     - Disposición de cada artefacto y hallazgo en el manifiesto (§19.8); ``integration.state`` y ``commit``
   * - 9. Recuperar cuando sea necesario
     - Cualquier rol
     - Skill ``handoff`` desde ``recovery`` y la «Frontera»

**Retirada.** Para no acumular carpetas sin valor operativo (Thyrox no tiene mecanismo de retiro y acumula 933 *runs*: hallazgos de ``thyrox-evaluation``), el coordinador puede retirar una carpeta cuando todos sus hallazgos están ``INTEGRATED``, ``SUPERSEDED`` o ``DISCARDED`` y no conserva medios de reproducción de evidencia vigente. Para que una carpeta pueda retirarse, las autoridades de ``doc/`` citan el conocimiento consolidado y no la carpeta; si una autoridad cita sus medios de reproducción, la carpeta queda ``PRESERVED_AS_EVIDENCE`` y no se retira mientras la cita siga. La retirada es un commit que nombra la autoridad donde quedó el conocimiento; el contenido se lee con ``git show <commit>^:<ruta>``, como los informes retirados del registro de ejecuciones (§5). No se elimina información significativa para reducir el tamaño del repositorio.

.. _project-management-agent-coordination-19-8-disposicion-de-artefactos:

19.8 Disposición de artefactos y hallazgos preservados (§19)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Ninguna clasificación existente cubría el estado de integración de un artefacto operativo: la :doc:`matriz de disposición documental </engineering/document-disposition>` (``PRESERVE`` … ``REPLACE``) dispone archivos de ``doc/``; la cobertura (``ALREADY_COVERED`` … ``UNVERIFIED``) relaciona un hallazgo con el modelo del producto; la :doc:`matriz de aplicabilidad </knowledge-base/research/applicability-matrix>` (``ADOPT`` … ``NOT_EVALUATED``), una práctica de una referencia con ``ehangor``. Son ejes distintos y se conservan; para el estado del artefacto se usa:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Disposición
     - Significado
     - Exige
   * - ``INTEGRATED``
     - Integrado en una autoridad
     - Autoridad y commit
   * - ``PRESERVED_AS_EVIDENCE``
     - Conservado como evidencia o medio de reproducción
     - Evidencia o autoridad a la que respalda
   * - ``PENDING_INTEGRATION``
     - Pendiente de integración
     - Autoridad de destino
   * - ``DEFERRED``
     - Diferido con fundamento
     - Condición de reanudación
   * - ``SUPERSEDED``
     - Sustituido por conocimiento posterior
     - Qué lo sustituye
   * - ``DISCARDED``
     - Descartado
     - Justificación
   * - ``UNVERIFIABLE``
     - No verificable con la evidencia disponible
     - Qué falta para verificarlo
   * - ``NOT_RECOVERED``
     - No recuperado (solo queda su identidad)
     - Identidad, investigación a la que pertenece, conocimiento que sigue preservado y capacidad de reproducción perdida (§18)

.. _project-management-agent-coordination-19-9-practicas-de-thyrox:

19.9 Prácticas tomadas de la evaluación de Thyrox
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

De los hallazgos de la actividad ``thyrox-evaluation`` (``.agents/workspace/thyrox-evaluation/findings/mechanism-population.md``, rama ``ws/thyrox-evaluation`` en ``42bc582``; la evaluación consolidada corresponde al :doc:`análisis de Thyrox </knowledge-base/research/thyrox-analysis>`) se adoptan como prácticas, sin código ni dependencia: manifiesto desde la creación de la carpeta y comprobado sobre todas las carpetas (§19.5); sin salidas en bruto versionadas (§19.6); retirada explícita (§19.7); identidad semántica sin sufijo de fecha (§19.4); sin copias de código fuente en el espacio de trabajo, porque en Thyrox 5 de 6 copias comparadas de ``.thyrox/scratch/`` difieren de su original; medios de reproducción declarados y existentes (``reproduction``) y limitaciones obligatorias (``limitations``, de ``blind_to``); objetivo literal, comprobación de premisas al empezar y petición, no invención, de un campo de asignación ausente (§18; ``.agents/context/assignment-template.md``); mensajes de otros agentes sin efecto de permiso e identificadores de la lista de tareas del entorno sin citar (contexto común, §2 y §3); sin almacenes reconstruibles versionados; sin registro de reservas aparte, porque el de Thyrox conserva 60 reservas activas, la más reciente de 2026-11-17 (§18); un contrato por rol en lugar de una definición de agente por coordinación (Thyrox tiene 12 definiciones ``*-coordinator.md``).

.. _project-management-agent-coordination-20-coordinacion-multiagente:

20. Coordinación multiagente (1.4.3, §79 a §86)
-----------------------------------------------

La autorización de la 1.4.3 (§79) figura con las anteriores en el §1; los agentes secundarios no inician agentes indiscriminadamente.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Responsabilidad
     - Regla
     - Dónde se realiza
   * - Descomposición (§80)
     - Antes de asignar en paralelo se identifican independencia, dependencias, autoridades compartidas, alcance de escritura, recursos, evidencia, riesgo de duplicación y condiciones de integración. Grupos de trabajo no son instancias; una investigación puede requerir varios roles y un rol hacer varias investigaciones. Ningún ``write_scope`` de asignaciones concurrentes contiene a otro por prefijo de ruta
     - §3; asignación (§18)
   * - Persistencia progresiva (§81)
     - Qué se examinó, comprobó y descartó, qué falta, qué evidencia existe, qué restricciones siguen y qué autoridad se actualiza, durante la ejecución y no en la respuesta final
     - §7; carpeta de actividad (§19); Skill ``findings-preservation``
   * - Aislamiento de escritura (§82)
     - Cada agente escribe solo en su ``write_scope``; índices, matrices, vistas, catálogos, identificadores compartidos, registros y autoridades centrales los consolida el coordinador
     - §5, §6
   * - Ejecución no bloqueante (§83)
     - Ante una dependencia real: registrar qué resultado se espera y por qué, evaluar otras actividades, continuar con lo independiente y reanudar al satisfacerse. Una dependencia no bloqueante se declara en la asignación con hasta cuándo se espera. Sin planificador propio
     - §7; campo ``dependencies`` (§18)
   * - Verificación manager–worker (§84)
     - El coordinador no confía en la declaración de terminación: comprueba existencia de resultados, cobertura del alcance, evidencia, coherencia, restricciones (incluido el ``write_scope`` con ``git diff --name-only``), integridad y criterios de aceptación; si es insuficiente, da retroalimentación específica y sigue la corrección
     - Skill ``independent-review`` (paso 2); §2
   * - Recuperación de agentes interrumpidos (§85)
     - Recuperar la asignación y el estado persistente, preservar resultados parciales (commit de lo no confirmado en su rama), no repetir lo ya investigado, identificar lo restante y reasignar si hace falta. Que termine una sesión no hace perdido su trabajo
     - §7; Skill ``handoff``
   * - Costos de coordinación (§86)
     - Investigaciones duplicadas, regeneraciones, conflictos, relecturas, esperas, contexto redundante, hallazgos no integrados y correcciones repetidas se registran como incidencias de la ejecución cuando ocurren; no se imponen métricas que incentiven trabajo innecesario
     - Campo «Incidencias» del registro de ejecuciones; §8
