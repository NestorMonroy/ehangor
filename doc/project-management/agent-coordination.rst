.. _project-management-agent-coordination:

=======================
Coordinación de agentes
=======================

:Responsabilidad: fijar cuándo y cómo puede el ejecutor VM-a753 repartir trabajo de ``ehangor`` entre agentes, quién responde de cada resultado y cómo se integra y se verifica.
:Estado: procedimiento vigente desde la instrucción ehangor 1.2.1 (§6 a §8 y §26 a §33), 2026-11-27; reconciliado con la 1.3.0 (§9 a §31) y con la 1.4.0 (§149 a §170), 2026-11-28. Las asignaciones concretas de cada ejecución no viven aquí: se registran en el :doc:`registro de ejecuciones </project-management/execution-register>`.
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
     - 1.2.0: orden expresa del Responsable en su mensaje de encargo, que eligió usar agentes cuando se le planteó el conflicto con el §5. 1.2.1, §6; 1.3.0, §5 y §9; 1.4.0, §5 y §149: autorización expresa por instrucción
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

**Persistencia de hallazgos (1.4.0, §160 y §161).** Cada agente guarda progresivamente, sin esperar a su respuesta final, las fuentes consultadas (rutas, commits, referencias), los hallazgos, conceptos, necesidades, relaciones, contradicciones, hipótesis, decisiones pendientes, evidencia, cambios, limitaciones y trabajo restante, en un archivo de hallazgos propio fuera del repositorio que indica el contexto común; lo que tiene autoridad pasa al repositorio por sus commits o por la integración del coordinador. Antes de terminar, reasignarse, compactar contexto, cambiar de estrategia, esperar una dependencia o interrumpirse deja una frontera recuperable (qué investigó, qué encontró, qué evidencia hay, qué modificó, qué criterios satisfizo, qué queda y cómo continuar). No se escriben informes narrativos por agente ni razonamientos extensos cuando bastan resultados, fuentes, decisiones y pendientes.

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
