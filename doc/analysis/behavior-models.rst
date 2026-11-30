.. _analysis-behavior-models:

=========================
Modelos de comportamiento
=========================

:Responsabilidad: los estados, sucesos e interacciones de los conceptos del dominio de ehangor que tienen ciclo de vida, al nivel del análisis, con su autoridad, su evidencia y sus brechas. No describe llamadas entre clases ni secuencias de implementación: esas están en el diseño.
:Estado: inventario de la instrucción ehangor 1.0.0 (§44 y §45); **ampliado en la 1.4.0** (§92 a §98): dimensiones de estado separadas, tabla de transiciones del job con las divergencias registradas, modelos del resultado, de la pausa de la cola y del acceso comercial en lo que la evidencia permite (brechas G-01 a G-03), sucesos del dominio clasificados e interacciones de análisis en PlantUML. Las transiciones aceptadas sin implementar y las inferidas se marcan; ninguna se inventa para completar un diagrama. En la 1.4.3, §1.2 añade tres filas que no son estados del dominio (vigencia de una revisión, grado de evidencia de un modelo, estado de un índice), tomadas del :ref:`modelo conceptual, §12.9 <analysis-domain-model-129-estados-por-perspectiva>`; ningún estado se reconcilia.

----

.. _analysis-behavior-models-1-modelos-de-estados:

1. Modelos de estados
---------------------

1.1 Conceptos que requieren un modelo de comportamiento
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

No se impone un modelo de estados a todos los conceptos (§92). Un concepto tiene modelo cuando las reglas o los casos de uso distinguen condiciones suyas que cambian lo que se puede hacer con él.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Concepto (:ref:`modelo conceptual <analysis-domain-model-4-contratos-de-concepto>`)
     - ¿Modelo de estados?
     - Motivo
   * - Job (DC-08)
     - Sí (§1.3)
     - BR-14 decide qué se puede reintentar, cancelar y purgar según el estado
   * - Resultado (DC-10)
     - Sí, parcial (§1.4)
     - BR-29 enumera estados; BR-30, BR-38 y UC-25 dependen de ellos
   * - Cola (DC-09)
     - Sí, solo la pausa (§1.5)
     - BR-10 y BR-42; lo demás es elegibilidad de cada job, no estado de la cola
   * - Acceso comercial (DC-19)
     - Sí, en lo aprobado (§1.6)
     - Modelo comercial aprobado; mecanismos pendientes
   * - Suscripción de contenido (DC-16)
     - No; dos condiciones (§1.7)
     - UC-30 distingue activa y desactivada; no hay más reglas
   * - Condición externa (DC-12)
     - No
     - Existe mientras dura y desaparece; lo relevante son sus sucesos (§2.1), no sus estados
   * - Petición, Contenido, Colección, Perfiles, Ventana, Modelo de inferencia, Instalación
     - No
     - Se crean, se modifican o se eliminan sin condiciones intermedias que las reglas distingan. El «estado de cada elemento» de una colección (UC-40) es una observación del resultado o del contenido referenciado
   * - Ejecución, Proyecto, Borrador, Voz (candidatos)
     - No (pendiente)
     - Sin evidencia suficiente: candidatos del modelo conceptual

1.2 Dimensiones de estado
~~~~~~~~~~~~~~~~~~~~~~~~~

Cada dimensión tiene su vocabulario; ninguna se expresa con el de otra (§93).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dimensión
     - Qué describe
     - Vocabulario en ehangor
     - Autoridad
   * - Estado del dominio
     - Condición significativa de un concepto para el Usuario y las reglas
     - Estado del job (``PENDING``… ``SKIPPED``); estado de un resultado (BR-29); cola en pausa; periodo inicial, modalidad
     - Este documento; BR-14, BR-29, BR-42
   * - Estado de una actividad
     - Avance de una actividad de un proceso de negocio (P1 a P6)
     - No se usa: las actividades de los procesos no tienen estado fuera del job que las realiza
     - :ref:`Procesos <analysis-processes>`
   * - Estado de una ejecución
     - Situación de la realización en curso: qué worker la ejecuta, progreso, posprocesamiento
     - ``RUNNING`` con el worker asignado; progreso (``DownloadProgressed``); candidato: ejecución (DC-21)
     - Análisis §13.13; diseño
   * - Condición calculada (no es estado)
     - Si un job puede enviarse ahora
     - Elegibilidad (BR-46): no se guarda como estado
     - Análisis §13.13
   * - Resultado de una comprobación (no es estado)
     - Conclusión de una verificación
     - Verificado, no verificable (BR-38; UC-26)
     - BR-38
   * - Estado de aprobación
     - Situación de un artefacto en el gobierno del proyecto
     - Aceptado, candidato, propuesto, aprobado, retirado
     - :doc:`Modelo de productos de trabajo </knowledge-base/methodology/work-product-model>`
   * - Estado de implementación
     - Si existe en el código
     - Implementado, parcial, ausente
     - Casos de uso; modelo conceptual §2.1
   * - Estado comercial
     - Condición del Usuario frente al modelo comercial
     - Periodo inicial, con publicidad, modalidad sin publicidad
     - §1.6; modelo comercial aprobado
   * - Estado técnico interno
     - Situación de mecanismos de la solución
     - Sesión de ``run`` activa, worker vivo, reclamación presente, solicitud pendiente en el buzón
     - Diseño (no se modela aquí)
   * - Vigencia de una revisión (no es estado)
     - Si una revisión de un resultado es la vigente o está superada
     - Relación de sucesión (RC-37); la validez de sus derivados es relación con la revisión (IN-14)
     - :ref:`Modelo conceptual, §12.9 <analysis-domain-model-129-estados-por-perspectiva>`
   * - Grado de evidencia de un modelo (no es estado)
     - Compatible, instalado, verificado, ejecutable, cualificado o recomendado para una combinación identificada
     - Veredictos de la unidad de cualificación; solo «instalado» es condición del dominio (DC-18)
     - :doc:`Plan de continuidad </project-management/continuity-plan>`, §16.1 (D141-07)
   * - Estado de un índice (técnico)
     - Si un índice de búsqueda refleja la revisión vigente
     - No se modela en el dominio: el índice no es un resultado del Usuario
     - Modelo conceptual, §2.13

``CANCELLATION_REQUESTED`` mezcla dos dimensiones: la intención del Usuario (dominio) y que la ejecución aún no se detuvo (ejecución). Se conserva porque está implementado y aprobado; la mezcla se registra como divergencia B-04.

.. _analysis-behavior-models-13-ciclo-de-vida-del-job:

1.3 Ciclo de vida del job
~~~~~~~~~~~~~~~~~~~~~~~~~

**Pregunta:** ¿qué condiciones significativas atraviesa un job y qué sucesos lo hacen cambiar? La autoridad del diseño es la :ref:`Parte 1, §6 <architecture-01-architecture-6-ciclo-de-vida-de-un-job>`; la de la ampliación aceptada, el :ref:`análisis, §13.13 <requirements-requirements-analysis-1313-ciclo-de-vida-estados-elegibilidad-y-condiciones>`. Esta tabla las reúne con el código (``jobs/job_lifecycle.py``, ``jobs/job.py``, ``job_queue/purge_finished_jobs.py`` en ``0f844b6``) y las reglas.

.. figure:: diagrams/behavior-models-job-lifecycle.svg
   :alt: Estados del job y sus transiciones T-01 a T-16, con el aplazamiento aceptado sin implementar en línea discontinua

   Ciclo de vida del job (fuente: ``diagrams/behavior-models-job-lifecycle.puml``).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Origen
     - Suceso (clase)
     - Condición
     - Resultado
     - Destino
     - Restricciones y excepciones
     - Evidencia
     - Implementación
   * - T-01
     - —
     - Encolar (acción del Usuario); entrada descubierta (resultado de la expansión); importar (acción del Usuario)
     - URL y opciones válidas; entrada disponible y no duplicada
     - Job con su petición fijada
     - ``PENDING``
     - Las opciones se fijan al encolar (BR-33)
     - UC-02, UC-04, UC-22; ``Job``
     - Implementada (importar: ausente)
   * - T-02
     - —
     - Entrada descubierta (resultado de la expansión)
     - La entrada no está disponible o su contenido ya tiene una descarga activa
     - Job hijo registrado como omitido
     - ``SKIPPED``
     - ``SKIPPED`` agrupa dos situaciones (B-02)
     - UC-04 A2 y A3; ``Job`` al crearse desde una entrada
     - Implementada; ausente del análisis §13.13 (DV-07)
   * - T-03
     - ``PENDING``
     - Admisión (condición)
     - Elegible (sin pausa, dentro de la ventana, sin condición que lo aplace) y con recursos (BR-46)
     - Se envía a ejecución
     - ``RUNNING``
     - La elegibilidad no se guarda como estado
     - UC-03; BR-46; análisis §13.13
     - Implementada sin pausa, ventana ni condiciones
   * - T-04
     - ``PENDING``
     - Cancelar (acción del Usuario)
     - —
     - El job deja de estar pedido
     - ``CANCELLED``
     - —
     - UC-05 A1; BR-14
     - Implementada
   * - T-05
     - ``RUNNING``
     - Fin de la ejecución (resultado)
     - Todos los resultados obligatorios publicados, propios y verificados (BR-30)
     - Resultados registrados
     - ``COMPLETED``
     - Hoy, un solo resultado (restricción heredada)
     - UC-03; BR-30
     - Parcial
   * - T-06
     - ``RUNNING``
     - Fin de la ejecución (resultado)
     - Falla un resultado obligatorio
     - Motivo de fallo; se conservan los resultados publicados
     - ``FAILED``
     - Una condición externa nunca lleva aquí (BR-04); hoy sí lo hace (modelo conceptual §8)
     - BR-30; condiciones de fallo
     - Implementada; divergente de BR-04 hasta UC-11
   * - T-07
     - ``RUNNING``
     - Cancelar (acción del Usuario)
     - —
     - Se pide detener la ejecución
     - ``CANCELLATION_REQUESTED``
     - Mezcla intención y ejecución (B-04)
     - UC-05
     - Implementada
   * - T-08a
     - ``RUNNING``
     - Arranque tras un cierre inesperado (suceso observado)
     - El job quedó en ejecución en una sesión anterior
     - Continúa desde sus parciales, sin gastar intento
     - ``PENDING``
     - —
     - UC-06; BR-19
     - Implementada
   * - T-08b
     - ``RUNNING``
     - La expansión encuentra un solo contenido (resultado)
     - —
     - El job pasa a ser de descarga
     - ``PENDING``
     - —
     - UC-03, paso 5
     - Implementada
   * - T-08c
     - ``RUNNING``
     - Condición externa detectada (suceso observado)
     - Restricción del sitio, corte de conectividad o almacenamiento insuficiente
     - Aplazado: conserva parciales y reclamación, sin gastar intento
     - ``PENDING``
     - Nunca ``FAILED`` (BR-04)
     - UC-11, UC-17; BR-04
     - Aceptada sin implementar
   * - T-09
     - ``RUNNING``
     - La expansión encuentra un contenido ya activo (resultado)
     - Duplicado (BR-13; BR-32 lo sustituirá)
     - Omitido
     - ``SKIPPED``
     - —
     - UC-03 A1
     - Implementada
   * - T-10
     - ``CANCELLATION_REQUESTED``
     - La ejecución se detuvo, o arranque tras un cierre (suceso técnico u observado)
     - —
     - Se conservan los resultados publicados (UC-05 A9)
     - ``CANCELLED``
     - —
     - UC-05; diseño Parte 1, §6
     - Implementada
   * - T-11
     - ``CANCELLATION_REQUESTED``
     - Fin de la ejecución (resultado)
     - Terminó antes de ver la cancelación
     - Resultados registrados
     - ``COMPLETED``
     - —
     - ``job_lifecycle.py``; diseño Parte 1, §6
     - Implementada; ausente del análisis §13.13 (DV-07)
   * - T-12
     - ``FAILED``
     - Reintentar (acción del Usuario)
     - —
     - Un intento más; solo se produce lo que falta (UC-07 A8)
     - ``PENDING``
     - —
     - UC-07; BR-14, BR-15
     - Implementada (lo que falta: ausente)
   * - T-13
     - ``CANCELLED``
     - Reintentar (acción del Usuario)
     - —
     - Un intento más
     - ``PENDING``
     - —
     - UC-07; BR-14, BR-15
     - Implementada
   * - T-14
     - ``COMPLETED``
     - Purgar (acción del Usuario)
     - —
     - Se borra el registro, nunca los archivos (BR-18); los resultados dejan de ser propios (IN-04)
     - —
     - Una playlist se purga solo si todas sus entradas son purgables
     - UC-10; BR-18
     - Implementada
   * - T-15
     - ``CANCELLED``
     - Purgar (acción del Usuario)
     - —
     - Igual que T-14
     - —
     - Igual que T-14
     - UC-10; BR-18
     - Implementada
   * - T-16
     - ``SKIPPED``
     - Purgar su playlist (acción del Usuario)
     - Solo junto con su playlist; un ``SKIPPED`` suelto no se purga
     - Igual que T-14
     - —
     - —
     - Vocabulario §1.1; ``purge_finished_jobs.py``
     - Implementada; ausente del análisis §13.13 (DV-07)

**Divergencias del ciclo de vida** (registradas, no corregidas; la corrección del análisis §13.13 corresponde al agente ``requirements``):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Divergencia
     - Impacto
   * - B-01
     - El diagrama del análisis §13.13 no tiene T-02, T-11, T-16 ni la recuperación de ``CANCELLATION_REQUESTED`` (T-10); el código y el diseño sí (DV-07 del :ref:`diccionario <analysis-domain-dictionary-6-coherencia-y-divergencias>`)
     - Los FR derivados del análisis podrían omitir esas transiciones
   * - B-02
     - ``SKIPPED`` significa a la vez «duplicado» y «entrada no disponible»
     - El Usuario no distingue por el estado si debe hacer algo; BR-32 (D-16) añade «ya descargado»
   * - B-03
     - El análisis §13.13 dibuja ``PENDING → PENDING`` «no elegible»: no es una transición, es la elegibilidad calculada
     - Riesgo de modelar la elegibilidad como estado
   * - B-04
     - ``CANCELLATION_REQUESTED`` mezcla intención (dominio) y ejecución
     - Si la ejecución se distingue del job (DC-21), la intención podría quedar en el job y la detención en la ejecución
   * - B-05
     - El vocabulario §1.2 llama «estado» a la pausa de un job (``job pause``); el análisis §13.13 dice «sin estados nuevos de job» y la trata como intención que afecta a la elegibilidad
     - Dos lecturas de UC-14 A7; este modelo sigue el análisis §13.13 (no hay estado «pausado»)

1.4 Ciclo de vida de un resultado
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Pregunta:** ¿qué condiciones atraviesa un resultado pedido, desde que su job empieza a producirlo hasta que deja de existir? Cierra en parte la brecha G-02. Los estados son los de BR-29; el análisis §13.13 enumera otros (no pedido, pedido obligatorio u opcional, ausente al consultar) que mezclan la obligatoriedad con el estado: la diferencia es DV-06 y su reconciliación corresponde a las reglas. Nada de esto está implementado: hoy un job tiene una sola ruta.

.. figure:: diagrams/behavior-models-output-lifecycle.svg
   :alt: Estados de un resultado según BR-29 y sus transiciones RT-01 a RT-09

   Ciclo de vida de un resultado (fuente: ``diagrams/behavior-models-output-lifecycle.puml``).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Origen
     - Suceso
     - Condición
     - Destino
     - Restricciones y excepciones
     - Evidencia
     - Clase
   * - RT-01
     - —
     - El job admitido empieza a producir lo pedido
     - El resultado fue pedido (lo no pedido no es resultado)
     - En proceso
     - —
     - BR-29
     - Inferida
   * - RT-02
     - En proceso
     - Publicación en la ruta final
     - Propio (BR-31) y verificado al nivel estructural (BR-38)
     - Publicado
     - La publicación es un movimiento atómico
     - BR-30, BR-38; análisis §13.1
     - Conocida
   * - RT-03
     - En proceso
     - Falla su producción
     - —
     - Fallido
     - Si es obligatorio, el job queda ``FAILED`` (BR-30)
     - BR-29, BR-30
     - Conocida
   * - RT-04
     - En proceso
     - El sitio no lo ofrece
     - Es opcional
     - Ausente
     - Deja un aviso; no impide completar
     - BR-29, BR-30
     - Conocida
   * - RT-05
     - Fallido
     - Reintento o recuperación del job
     - —
     - En proceso
     - Solo se produce lo que falta; lo publicado y válido se reutiliza
     - UC-06 A12, UC-07 A8
     - Conocida
   * - RT-06
     - Publicado
     - Mover (acción del Usuario)
     - Es propio
     - Publicado
     - Cambia la ubicación y la reclamación en una sola operación recuperable
     - BR-52
     - Conocida
   * - RT-07
     - Publicado
     - El archivo no está al consultar (suceso observado)
     - —
     - Desaparecido después
     - Se informa y no cambia el estado del job
     - BR-29; UC-25 A3
     - Conocida
   * - RT-08
     - Publicado
     - La comprobación de su tipo no es posible
     - Pendiente: ninguna regla enuncia cuándo
     - No verificable
     - —
     - BR-29 (solo el estado)
     - Inferida
   * - RT-09
     - Publicado
     - Eliminar (acción del Usuario)
     - Es propio y hay autorización explícita
     - —
     - Nunca un archivo ajeno (BR-17)
     - UC-25 A1; BR-52
     - Conocida

**Excepciones sin transición propia:** cancelar el job durante el posprocesamiento conserva lo publicado y deja lo no publicado como parcial, que no es un resultado (UC-05 A9); purgar el job borra el registro y el resultado deja de ser propio sin cambiar el archivo (BR-18, IN-04); copiar, compartir y exportar no cambian el resultado ni su propiedad (BR-52). No se dibuja una vuelta de «desaparecido» a «publicado»: ninguna regla la contempla.

1.5 Pausa de la cola
~~~~~~~~~~~~~~~~~~~~

**Pregunta:** ¿qué estado propio tiene la cola? La brecha G-01 enumeraba «en ejecución, en pausa, esperando un sitio o la red, fuera de la ventana»; de ellos, solo la pausa es un estado de la cola guardado y decidido por el Usuario. Esperar a un sitio o a la red es la condición de unos jobs (cada condición tiene su alcance, BR-03), y estar fuera de la ventana es una condición del envío (BR-37); ambas entran en la elegibilidad calculada, que no se guarda (análisis §13.13). Que haya o no una sesión de ``run`` es un estado técnico.

.. figure:: diagrams/behavior-models-queue-pause.svg
   :alt: La cola sin pausa y en pausa, con las transiciones QT-01 a QT-03

   Pausa de la cola (fuente: ``diagrams/behavior-models-queue-pause.puml``).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Origen
     - Suceso
     - Destino
     - Restricciones y excepciones
     - Evidencia
   * - QT-01
     - Sin pausa
     - Pausar (acción del Usuario)
     - En pausa
     - No se envían jobs; los que están en curso terminan; con pausa inmediata se interrumpen y siguen ``RUNNING`` con sus parciales. Ningún job cambia de estado por la pausa
     - UC-14; BR-10
   * - QT-02
     - En pausa
     - Continuar (acción del Usuario)
     - Sin pausa
     - Pausar sin cambios o continuar sin pausa no cambian nada (UC-14 A5)
     - UC-14
   * - QT-03
     - En pausa
     - Cierre, reinicio, interrupción o apagado (sucesos observados)
     - En pausa
     - ``run`` nunca cambia la pausa; tras restaurar un respaldo, informa del estado restaurado
     - BR-42

Aceptado sin implementar (UC-14). La detención (``stop``) y la interrupción no son estados de la cola: terminan la sesión de ``run`` sin cambiar la intención.

1.6 Acceso comercial
~~~~~~~~~~~~~~~~~~~~

**Pregunta:** ¿qué estados comerciales fija el modelo aprobado? Cierra en parte la brecha G-03. Se dibuja solo Android e iOS, donde el modelo aprobado distingue tres condiciones. En Windows, qué ocurre al terminar el periodo inicial está pendiente (D-27; UC-41 A4) y no se presupone bloqueo, uso ilimitado ni pago. Cuándo empieza el periodo, si una adquisición puede vencer y cómo afecta a la elegibilidad de los jobs están pendientes (D-25, D-27; BR-54 (2)).

.. figure:: diagrams/behavior-models-commercial-access.svg
   :alt: Periodo inicial, con publicidad y modalidad sin publicidad en Android e iOS, con las transiciones CT-01 a CT-03

   Acceso comercial en Android e iOS (fuente: ``diagrams/behavior-models-commercial-access.puml``).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Origen
     - Suceso
     - Destino
     - Restricciones y excepciones
     - Evidencia
   * - CT-01
     - —
     - Inicio del periodo inicial (momento pendiente)
     - Periodo inicial
     - 15 días sin publicidad en todas las plataformas
     - Modelo comercial aprobado, punto 1
   * - CT-02
     - Periodo inicial
     - Vencen los 15 días (condición temporal)
     - Con publicidad
     - No borra ni altera datos (BR-54 (1)); nunca cambia el estado de un job (BR-54 (3))
     - Modelo comercial aprobado, punto 2
   * - CT-03
     - Periodo inicial o con publicidad
     - Adquisición confirmada por el canal (suceso de negocio)
     - Modalidad sin publicidad
     - Una adquisición pendiente no cambia la modalidad (UC-41 A3); los jobs y datos no cambian
     - UC-41 (candidato), pasos 3 a 5

1.7 Suscripción de contenido
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

UC-30 distingue una suscripción activa de una desactivada (desactivar y volver a activar). No hay regla que diga qué hace una suscripción desactivada con su contenido conocido ni con los jobs que originó; BR-50 garantiza que consultar o sincronizar nunca borra jobs ni resultados. Con dos condiciones y sin reglas de transición no se dibuja un diagrama.

1.8 Inventario de modelos de estados
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Modelo
     - Autoridad
     - Estados
     - Implementación
     - Brechas
   * - Ciclo de vida del job
     - :ref:`Diseño, Parte 1, §6 <architecture-01-architecture-6-ciclo-de-vida-de-un-job>` (diagrama de estados); transiciones de análisis en el §1.3
     - ``PENDING``, ``RUNNING``, ``CANCELLATION_REQUESTED``, ``COMPLETED``, ``FAILED``, ``CANCELLED``, ``SKIPPED`` (``ehangor/jobs/job_status.py``), con las transiciones permitidas en ``job_lifecycle.py``
     - Implementado y probado
     - Divergencias B-01 a B-05
   * - Ciclo de vida ampliado (elegibilidad, aplazamiento, condiciones)
     - :ref:`Análisis, §13.13 <requirements-requirements-analysis-1313-ciclo-de-vida-estados-elegibilidad-y-condiciones>`
     - Añade aplazado, pausado y no elegible como condiciones sobre ``PENDING``
     - Aceptado sin implementar
     - Su relación con el modelo implementado se decidirá en U7; B-01, B-03
   * - Cola
     - §1.5
     - Sin pausa, en pausa
     - Sin implementar
     - **G-01** redefinida: las demás «situaciones» son elegibilidad
   * - Resultado
     - §1.4
     - En proceso, publicado, fallido, ausente, desaparecido después, no verificable (BR-29)
     - Parcial (una ruta por job)
     - **G-02** parcial: RT-08 inferida; DV-06 entre BR-29 y el análisis §13.13
   * - Acceso comercial
     - §1.6
     - Periodo inicial, con publicidad, modalidad sin publicidad (Android e iOS)
     - Sin implementar
     - **G-03** parcial: Windows, inicio del periodo y vencimiento de una adquisición dependen de D-25 a D-27
   * - Suscripción de contenido
     - §1.7
     - Activa, desactivada
     - Sin implementar
     - Sin reglas de transición

.. _analysis-behavior-models-2-modelos-de-interaccion:

2. Modelos de interacción
-------------------------

2.1 Sucesos del dominio
~~~~~~~~~~~~~~~~~~~~~~~

Clasificación de los sucesos significativos (§94). Identificarlos no introduce una arquitectura dirigida por eventos: los ``job events`` del diseño son una de las clases (técnica), no el modelo del dominio.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Qué es
     - Sucesos en ehangor
     - Evidencia
   * - Suceso observado
     - Algo que ocurre fuera del control del producto y que este detecta
     - Restricción del sitio; corte de conectividad; almacenamiento insuficiente o destino no disponible; cierre inesperado (detectado al arrancar); archivo de un resultado que desaparece; contenido nuevo en una fuente seguida
     - BR-01, BR-05, BR-08, BR-27; UC-06; UC-25 A3; UC-31
   * - Suceso de negocio
     - Cambio con significado para el Usuario o el Responsable
     - Contenido obtenido (job completado); resultado publicado; resultado derivado disponible; adquisición confirmada; vencimiento del periodo inicial
     - BR-30; UC-33; UC-41; modelo comercial
   * - Acción del Usuario
     - Decisión del Usuario
     - Encolar, modificar la petición, cancelar, reintentar, pausar y continuar, detener, interrumpir, purgar, mover o eliminar un resultado, organizar en una colección, suscribirse, adquirir
     - UC-02 a UC-41
   * - Condición
     - Situación que habilita o impide algo mientras dura
     - Elegibilidad (sin pausa, dentro de la ventana, sin condición que aplace, con recursos); desaparición de una condición externa; ventana abierta
     - BR-37, BR-46; UC-11, paso 6
   * - Resultado (de una actividad)
     - Cómo terminó una actividad
     - Completado, fallido (con motivo), omitido, cancelado
     - BR-14, BR-30
   * - Suceso técnico
     - Hecho interno de la solución
     - ``job events`` (``SingleMediaFound``, ``FormatSelected``, ``DownloadProgressed``, ``JobCompleted``…); worker terminado; solicitud recibida en el buzón
     - :ref:`Diseño, Parte 1, §5 <architecture-01-architecture-5-job-events>`
   * - Notificación
     - Entrega de un suceso al Usuario por un canal; nunca es autoridad del estado
     - Informe de una condición y de los jobs aplazados; aviso de cola en pausa; aviso de fin
     - BR-11; D-14; vocabulario §3 (``notification``)

2.2 Interacciones de análisis
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Interacciones entre el Usuario, el producto, los conceptos del dominio y los sistemas externos (§97). No son llamadas entre clases: «ehangor» es el producto entero, los conceptos son los del modelo conceptual y el componente de obtención externo aparece solo como medio. Las secuencias de implementación siguen en el :ref:`diseño, Parte 2, §1 <architecture-02-flows-persistence-and-operations-11-encolar>`.

**Obtener un contenido ante una condición externa** (UC-02, UC-03, UC-11). Pregunta: ¿qué intercambian el Usuario, ehangor y el sitio, y qué conceptos cambian, cuando el sitio restringe el acceso a mitad del trabajo? El aplazamiento está aceptado sin implementar.

.. figure:: diagrams/behavior-models-obtain-with-external-condition.svg
   :alt: Secuencia de análisis entre el Usuario, ehangor, la cola y el job, el resultado y el sitio, con el aplazamiento por una condición externa

   Obtener ante una condición externa (fuente: ``diagrams/behavior-models-obtain-with-external-condition.puml``).

**Organizar en una colección** (UC-40, flujo básico y A1 propuesto). Pregunta: ¿qué cambia al organizar y qué no? Solo cambian referencias.

.. figure:: diagrams/behavior-models-organize-collection.svg
   :alt: Secuencia de análisis entre el Usuario, ehangor, la colección, el contenido y el resultado

   Organizar en una colección (fuente: ``diagrams/behavior-models-organize-collection.puml``).

**Producir un resultado derivado** (UC-33, flujo básico; BR-55). Pregunta: ¿cómo se relacionan la petición, la reutilización, el job y la procedencia del resultado derivado?

.. figure:: diagrams/behavior-models-derive-result.svg
   :alt: Secuencia de análisis entre el Usuario, ehangor, el resultado de entrada, la cola y el job, el modelo de inferencia y el resultado derivado

   Producir un resultado derivado (fuente: ``diagrams/behavior-models-derive-result.puml``).

2.3 Inventario de interacciones
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Flujo
     - Autoridad
     - Participantes
     - Estado
   * - Encolar
     - :ref:`Diseño, Parte 2, §1.1 <architecture-02-flows-persistence-and-operations-11-encolar>`
     - User, línea de comandos, job store
     - Implementado
   * - Expansión
     - :ref:`§1.2 <architecture-02-flows-persistence-and-operations-12-expansion>`
     - ``run``, pool, worker, yt-dlp, job store
     - Implementado
   * - Descarga
     - :ref:`§1.3 <architecture-02-flows-persistence-and-operations-13-descarga>`
     - ``run``, pool, worker, yt-dlp, ffmpeg
     - Implementado
   * - Cancelación
     - :ref:`§1.4 <architecture-02-flows-persistence-and-operations-14-cancelacion>`
     - User, inbox de solicitudes, ``run``, terminador del árbol
     - Implementado
   * - Recuperación y reanudación
     - :ref:`§1.5 <architecture-02-flows-persistence-and-operations-15-recuperacion-y-reanudacion>`
     - ``run``, job store, worker
     - Implementado
   * - Flujo vigente de la ejecución, reconstruido desde el código
     - :ref:`Diseño, Parte 3, §16.2 <architecture-03-target-architecture-and-evolution-162-flujo-vigente-reconstruido-desde-el-codigo>`
     - Coordinación, pool, workers
     - Implementado (reconstrucción)
   * - Obtener ante una condición externa (análisis)
     - §2.2
     - Usuario, ehangor, cola y job, resultado, sitio
     - Aceptado sin implementar (UC-11)
   * - Organizar en una colección (análisis)
     - §2.2
     - Usuario, ehangor, colección, contenido, resultado
     - Aceptado sin implementar (UC-40)
   * - Producir un resultado derivado (análisis)
     - §2.2
     - Usuario, ehangor, resultado de entrada, cola y job, modelo de inferencia, resultado derivado
     - Aceptado sin implementar (UC-33)

**Brecha G-04:** no hay secuencias de reintentar (UC-07), consultar (UC-08, UC-09), purgar (UC-10), inspeccionar (UC-15), diagnosticar (UC-01, UC-16) ni pausar (UC-14). Sus transiciones están en el §1 (T-12 a T-16, QT-01 a QT-03); las secuencias de diseño se modelarán al diseñar su unidad de E3. No se dibujan ahora para no presentar como modelo algo que no se ha analizado.

.. _analysis-behavior-models-3-estados-e-interacciones-que-necesitan-analisis-adicional:

3. Estados e interacciones que necesitan análisis adicional
-----------------------------------------------------------

1. La relación entre el ciclo de vida implementado y el ampliado del análisis §13.13 (B-01, B-03), antes de implementar la admisión (U7) y la programación (U10).
2. El ciclo de vida del resultado: reconciliar BR-29 y el análisis §13.13 (DV-06) y la condición de «no verificable» (RT-08), antes de U3 y U5.
3. El significado de ``SKIPPED`` (B-02) cuando se implemente BR-32 (D-16).
4. La interacción con el programa cliente y el canal de observación (SUP-I05), antes de U2 y U4.
5. Los estados del acceso comercial en Windows, el inicio del periodo y el vencimiento de una adquisición, cuando se resuelvan D-25 a D-27.
6. La ejecución como concepto (DC-21) y su efecto en ``CANCELLATION_REQUESTED`` (B-04).
7. La suscripción desactivada (§1.7), si UC-30 llega a tener reglas para ella.
