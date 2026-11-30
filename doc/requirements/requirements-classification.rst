.. _requirements-requirements-classification:

===========================
Clasificación de requisitos
===========================

:Responsabilidad: clasificar las reglas de negocio con los cinco tipos y su modalidad (§28 de la instrucción) y los requisitos suplementarios en RNF, restricciones y funciones transversales (§34). Los textos de cada requisito siguen en su catálogo: aquí solo se citan los identificadores.
:Estado: **clasificación propuesta** en la instrucción ehangor 1.0.0 (2026-11-27), pendiente de revisión del Responsable. La instrucción ehangor 1.4.0 (§100) la reconcilia en el :ref:`§5 <requirements-requirements-classification-5-reconciliacion-1-4-0>` con las once categorías de la instrucción y sus fundamentos, sin cambiar la clasificación del §2. La instrucción ehangor 1.4.3 (§165 a §168) añade en el :ref:`§6 <requirements-requirements-classification-6-requisitos-condicionados-por-tecnologia>` el inventario de los elementos condicionados por tecnología, con su clase y la transición propuesta, sin aplicarla. No cambia ninguna regla, ningún suplementario ni su estado de aprobación.
:Fundamento: :doc:`reglas de negocio </knowledge-base/foundations/business-rules>` y :doc:`jerarquía de requisitos </knowledge-base/foundations/requirements-hierarchy>` de la base de conocimiento.

1. Método
---------

Cada regla se clasificó por su forma, con la prueba de la base de conocimiento: si define o clasifica algo sin poder violarse (hecho, inferencia, cálculo, modalidad alética) o si obliga, prohíbe o permite (restricción o desencadenador, modalidad deóntica); y, entre desencadenador e inferencia, si el resultado es observable por un actor. La columna «BABOK» es la del catálogo (D definicional, C de conducta), que no se cambia. Una regla con apartados de efectos distintos se marca **compuesta**: BABOK pide reglas atómicas (10.9), pero dividirla cambiaría identificadores aprobados, así que se registra como hallazgo para el Responsable.

.. _requirements-requirements-classification-2-reglas-de-negocio:

2. Reglas de negocio
--------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - BR
     - BABOK
     - Tipo
     - Modalidad
     - Efecto en los demás artefactos
     - Observación
   * - BR-01
     - D
     - Inferencia
     - Alética
     - Clasifica una respuesta del sitio como restricción
     - —
   * - BR-02
     - C
     - Restricción
     - Deóntica: obligación
     - Precondición de la admisión de jobs de un sitio
     - —
   * - BR-03
     - C
     - Restricción
     - Deóntica: prohibición
     - Prohíbe enviar jobs al sitio restringido; el plazo creciente es un cálculo
     - Compuesta: restricción y cálculo
   * - BR-04
     - C
     - Restricción
     - Deóntica: obligación y prohibición
     - Postcondición de un aplazamiento
     - —
   * - BR-05
     - D
     - Inferencia
     - Alética
     - Clasifica un fallo como corte de conectividad
     - —
   * - BR-06
     - D
     - Inferencia
     - Alética
     - Define cuándo hay conexión; prohíbe peticiones HTTP al comprobarlo
     - Compuesta: inferencia y prohibición
   * - BR-07
     - C
     - Restricción
     - Deóntica: prohibición
     - Delegación de reintentos; prohíbe un reintento propio
     - —
   * - BR-08
     - D
     - Inferencia
     - Alética
     - Clasifica un fallo como almacenamiento insuficiente
     - —
   * - BR-09
     - C
     - Restricción
     - Deóntica: prohibición
     - Prohíbe enviar a una unidad sin espacio y borrar o mover archivos
     - —
   * - BR-10
     - C
     - Restricción
     - Deóntica: prohibición
     - Comportamiento de la cola en pausa
     - —
   * - BR-11
     - C
     - Desencadenador
     - Deóntica: obligación
     - Una espera o pausa produce un aviso observable
     - —
   * - BR-12
     - C
     - Restricción
     - Deóntica: prohibición
     - Prohíbe la evasión de controles
     - —
   * - BR-13
     - C
     - Desencadenador
     - Deóntica: obligación
     - Un duplicado queda ``SKIPPED``, visible en la cola
     - Diverge de D-16 (comportamiento vigente)
   * - BR-14
     - D
     - Inferencia
     - Alética
     - Deriva reintentable y cancelable del estado
     - —
   * - BR-15
     - C
     - Restricción
     - Deóntica: prohibición
     - Solo el reintento del User incrementa el contador
     - —
   * - BR-16
     - C
     - Desencadenador
     - Deóntica: obligación
     - Cancelar una playlist cancela sus entradas
     - —
   * - BR-17
     - C
     - Restricción
     - Deóntica: prohibición
     - Prohíbe escribir sin reclamación
     - —
   * - BR-18
     - C
     - Restricción
     - Deóntica: prohibición
     - Prohíbe borrar archivos al purgar
     - —
   * - BR-19
     - C
     - Desencadenador
     - Deóntica: obligación
     - El arranque de ``run`` recupera los jobs interrumpidos (flujo básico de UC-06)
     - —
   * - BR-20
     - C
     - Desencadenador
     - Deóntica: obligación
     - Una entrada no disponible se crea ``SKIPPED``
     - —
   * - BR-21
     - C
     - Desencadenador
     - Deóntica: obligación
     - Un formato ausente al reanudar provoca un reintento
     - —
   * - BR-22
     - C
     - Inferencia
     - Alética
     - Deriva el motivo de un fallo de su causa más interna
     - El catálogo la marca de conducta; por su forma es definicional
   * - BR-23
     - C
     - Restricción
     - Deóntica: prohibición
     - Prohíbe completar sin evidencia local suficiente
     - —
   * - BR-24
     - C
     - Desencadenador
     - Deóntica: obligación
     - Una transmisión programada se aplaza; una activa tiene duración máxima
     - Compuesta: dos desencadenadores
   * - BR-25
     - D
     - Cálculo
     - Alética
     - Procedimiento para identificar la condición de un fallo
     - —
   * - BR-26
     - D
     - Inferencia
     - Alética
     - Clasifica un conflicto de uso compartido; prohíbe aplazarlo en la cola
     - Compuesta: inferencia y prohibición
   * - BR-27
     - D
     - Inferencia
     - Alética
     - Clasifica un destino no disponible o inválido
     - —
   * - BR-28
     - C
     - Restricción
     - Deóntica: obligación
     - Precondición antes de enviar un job; el margen es un cálculo
     - Compuesta: restricción y cálculo
   * - BR-29
     - D
     - Hecho
     - Alética
     - Define resultado, su tipo y su obligatoriedad
     - —
   * - BR-30
     - C
     - Restricción
     - Deóntica: prohibición
     - Postcondición de ``COMPLETED``
     - —
   * - BR-31
     - C
     - Restricción
     - Deóntica: obligación
     - Reclamación por resultado; define la propiedad de un archivo
     - Compuesta: restricción e inferencia
   * - BR-32
     - D
     - Hecho
     - Alética
     - Define la identidad de una petición
     - —
   * - BR-33
     - C
     - Restricción
     - Deóntica: obligación
     - Fija las opciones al encolar
     - —
   * - BR-34
     - C
     - Restricción
     - Deóntica: prohibición
     - Prohíbe guardar credenciales
     - —
   * - BR-35
     - C
     - Restricción
     - Deóntica: obligación
     - Copia temporal de credenciales; limpieza al arrancar
     - Compuesta: restricción y desencadenador
   * - BR-36
     - C
     - Restricción
     - Deóntica: prohibición
     - Prohíbe conceder propiedad al importar o restaurar
     - —
   * - BR-37
     - C
     - Restricción
     - Deóntica: prohibición
     - Prohíbe enviar fuera de la ventana
     - —
   * - BR-38
     - D
     - Inferencia
     - Alética
     - Define cuándo un resultado está verificado, por niveles
     - —
   * - BR-39
     - C
     - Restricción
     - Deóntica: obligación
     - Agrupación de los avisos
     - —
   * - BR-40
     - D
     - Hecho
     - Alética
     - Define los modos de acceso a la red y su precedencia
     - —
   * - BR-41
     - C
     - Restricción
     - Deóntica: prohibición
     - Prohíbe enviar antes del plazo del sitio
     - —
   * - BR-42
     - C
     - Restricción
     - Deóntica: obligación y prohibición
     - Conserva la intención de pausa
     - —
   * - BR-43
     - C
     - Cálculo
     - Deóntica: obligación
     - Reparto del límite de ancho de banda
     - —
   * - BR-44
     - C
     - Restricción
     - Deóntica: prohibición
     - Prohíbe cambiar dependencias con jobs en curso o sin cualificar
     - —
   * - BR-45
     - C
     - Desencadenador
     - Deóntica: obligación
     - Una programación se ejecuta una vez por apertura; un inicio perdido se informa
     - —
   * - BR-46
     - C
     - Hecho
     - Alética
     - Distingue seis conceptos del envío y su orden
     - Compuesta: definiciones y reglas de selección
   * - BR-47
     - C
     - Restricción
     - Deóntica: obligación
     - Modificar conserva la identidad del job y recalcula la de la petición
     - Compuesta: restricción y cálculo
   * - BR-48
     - C
     - Restricción
     - Deóntica: obligación
     - Una solicitud externa usa los contratos de UC-02
     - —
   * - BR-49
     - C
     - Restricción
     - Deóntica: obligación y prohibición
     - Comportamiento del modo privado
     - Compuesta: varias obligaciones
   * - BR-50
     - C
     - Hecho
     - Alética
     - Distingue suscripción de contenido y comercial; define contenido nuevo
     - Compuesta: hecho e inferencia
   * - BR-51
     - C
     - Restricción
     - Deóntica: prohibición
     - Sin instalador universal; perfiles por canal
     - Compuesta: varias restricciones
   * - BR-52
     - C
     - Hecho
     - Alética
     - Define seis operaciones sobre un resultado
     - Compuesta: seis definiciones
   * - BR-53
     - C
     - Restricción
     - Deóntica: prohibición
     - Prohíbe reemplazar sin petición explícita
     - —
   * - BR-54
     - C
     - Restricción
     - Deóntica: prohibición y permiso
     - Preservación ante el vencimiento comercial; elegibilidad condicionada
     - Compuesta: apartados (1) y (2)
   * - BR-55
     - C
     - Restricción
     - Deóntica: obligación
     - Identidad, integridad y reutilización de resultados derivados
     - Compuesta: hechos y restricciones

**Resumen:** 55 reglas: 30 restricciones, 9 inferencias, 8 desencadenadores, 6 hechos y 2 cálculos; 15 compuestas. 12 son definicionales (D) y 43 de conducta (C) en el catálogo.

**Coherencia con la clasificación BABOK:** todas las reglas D son hechos, inferencias o cálculos (aléticas). De las C, BR-22 tiene forma definicional (deriva un motivo, no obliga a nada), y BR-46, BR-50 y BR-52 son principalmente definiciones de conceptos; se registran como hallazgos H-03 y H-04 de la :ref:`trazabilidad <requirements-traceability-6-solicitudes-de-cambio-y-hallazgos>`.

**Desencadenadores y lo que generan:** BR-11 (avisos de UC-11 y UC-14), BR-13 (duplicado en UC-03 A1 y UC-04 A2), BR-16 (UC-05 A4), BR-19 (flujo básico de UC-06), BR-20 (UC-04 A3), BR-21 (UC-06 A1), BR-24 (UC-03, directos y programados) y BR-45 (UC-21). Cada uno se corresponde con un flujo existente: ninguna regla desencadenadora carece de comportamiento especificado.

.. _requirements-requirements-classification-3-requisitos-suplementarios:

3. Requisitos suplementarios
----------------------------

Los 76 SUP siguen las categorías FURPS+ del catálogo. Su clasificación:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Categoría del catálogo
     - SUP
     - Clase
     - Perspectiva (Rozanski y Woods)
     - Excepciones dentro de la categoría
   * - Funcionalidad transversal (F)
     - 3
     - Requisito funcional transversal
     - —
     - —
   * - Usabilidad (U)
     - 6
     - RNF
     - Usabilidad
     - —
   * - Fiabilidad (R)
     - 12
     - RNF
     - Disponibilidad y resiliencia
     - —
   * - Rendimiento y recursos (P)
     - 10
     - RNF
     - Rendimiento y escalabilidad
     - SUP-P04, SUP-P07 y SUP-P08 están pendientes de medición
   * - Mantenibilidad (S)
     - 6
     - RNF (S01 a S04)
     - Evolución
     - SUP-S05 y SUP-S06 son restricciones de diseño (ADR-0032)
   * - Seguridad (SEC)
     - 7
     - RNF
     - Seguridad
     - —
   * - Observabilidad (O)
     - 3
     - RNF
     - Operación
     - —
   * - Validación y reproducibilidad (V)
     - 3
     - RNF (V01, V03)
     - —
     - SUP-V02 es una restricción del proceso de validación, no del producto
   * - Interoperabilidad (I)
     - 6
     - RNF (I02 a I06)
     - Evolución
     - SUP-I01 es funcional transversal: exige que otros programas usen todas las operaciones
   * - Retención y privacidad (D)
     - 3
     - RNF
     - Seguridad y regulación
     - —
   * - Compatibilidad multimedia (M)
     - 1
     - RNF
     - —
     - —
   * - Restricciones de diseño, implementación y portabilidad (C)
     - 13
     - Restricción de diseño o de plataforma
     - Ubicación y evolución
     - SUP-C08, SUP-C10 y SUP-C11 expresan además cualidades (portabilidad, actualización sin pérdida, nombres válidos)
   * - Licencias (L)
     - 3
     - Restricción legal
     - Regulación
     - —

**Resumen:** 53 RNF, 15 restricciones de diseño o de plataforma, 4 requisitos funcionales transversales, 3 restricciones legales y 1 restricción de proceso. SUP-P10 es el único propuesto (pendiente de aprobación).

**Funciones transversales y FR.** Los 4 SUP funcionales transversales (SUP-F01, SUP-F02, SUP-F03, SUP-I01) restringen a todos los casos de uso; no se duplican como FR. El :doc:`catálogo de FR </requirements/functional-requirements>` los cita como restricciones de cada paso cuando corresponde.

4. Lo que esta clasificación no hace
------------------------------------

- No divide reglas compuestas ni renumera.
- No cambia la categoría FURPS+ de ningún SUP ni su estado.
- No convierte una perspectiva en un requisito nuevo.

.. _requirements-requirements-classification-5-reconciliacion-1-4-0:

5. Reconciliación con la instrucción ehangor 1.4.0
--------------------------------------------------

La instrucción 1.4.0 (§100) pide diferenciar once categorías: regla definicional, regla de comportamiento, restricción, condición, hecho, inferencia, cálculo, disparador, política, decisión comercial y requisito funcional. **No son un solo eje**: mezclan la clasificación BABOK, el tipo de regla y la pregunta previa de si el artefacto es realmente una regla. Esta sección las reconcilia con la clasificación del §2 **sin cambiarla**: el §2 sigue siendo la clasificación propuesta en la 1.0.0, y lo que sigue es lectura y propuesta.

5.1 Correspondencia de las categorías
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Fuente primaria: BABOK v3, 10.9 (``/tmp/babok/babok.txt``, líneas 11537–11541: política frente a regla; 11555–11563 y 11569–11572: principios, entre ellos expresar la regla separada de cómo se hace cumplir e independiente de la tecnología; 11573–11574: las excepciones son reglas adicionales; 11585–11608: reglas definicionales, inferencias y cálculos; 11610–11618: reglas de comportamiento). Glosario: *business policy* es una directiva **no practicable** (línea 21266).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Categoría (1.4.0, §100)
     - Eje
     - Correspondencia con la clasificación vigente
     - Población
   * - Regla definicional
     - BABOK
     - Columna «BABOK» = D
     - 12 en el catálogo; por su forma también BR-22 (H-03) y, principalmente, BR-46, BR-50 y BR-52
   * - Regla de comportamiento
     - BABOK
     - Columna «BABOK» = C
     - 43 en el catálogo
   * - Hecho, inferencia, cálculo
     - Tipo
     - Columna «Tipo» (modalidad alética)
     - 6 hechos, 9 inferencias, 2 cálculos; más los cálculos dentro de BR-03, BR-28 y BR-47 (compuestas)
   * - Restricción
     - Tipo
     - Columna «Tipo» (modalidad deóntica)
     - 30
   * - Disparador
     - Tipo
     - «Desencadenador» del §2 (mismo concepto, otro nombre)
     - 8
   * - Condición
     - Naturaleza
     - No es un tipo de la base de conocimiento; en ehangor una condición es una **condición de fallo** (:doc:`catálogo </requirements/failure-conditions>`) o una precondición de un UC. Las inferencias que reconocen una condición se identifican aquí
     - 6 (§5.2)
   * - Política
     - Naturaleza
     - BABOK: directiva no practicable que orienta las reglas. En ehangor las políticas son los **principios de la visión** (§10) y las **restricciones vigentes del Responsable** (visión, §9); ninguna BR es una política: todas son practicables
     - 0 BR (relación de cada principio con sus reglas en el §5.3)
   * - Decisión comercial
     - Naturaleza
     - Condición del :ref:`modelo comercial <business-business-model-and-case-3-modelo-comercial-aprobado>` o decisión ``D-24`` a ``D-28`` aplicada como regla
     - 2 (BR-54; BR-51 en parte)
   * - Requisito funcional
     - Naturaleza
     - Directiva que solo existe como comportamiento del sistema (el contrato de BR exige que la regla exista sin el sistema) o que asigna una responsabilidad a un componente
     - 11 candidatos: 8 funcionales y 3 de diseño (§5.2)

5.2 Naturaleza de cada regla
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

«Vigente» repite la clasificación del §2 (BABOK · tipo). «Naturaleza» es la lectura de la 1.4.0: es una **inferencia** del análisis, no una reclasificación aprobada; los candidatos a requisito funcional o de diseño se entregan a la reconciliación de la 1.5.0 y ninguno cambia de catálogo ni de identificador.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - BR
     - Vigente
     - Naturaleza (1.4.0)
     - Fundamento
     - Propuesta
   * - BR-01
     - D · Inferencia
     - Condición (define una condición externa o de fallo)
     - Reconoce una situación externa a partir de una causa; su salida es una condición del :doc:`catálogo de condiciones de fallo </requirements/failure-conditions>`
     - Mantener la regla como autoridad de la definición y que el catálogo de condiciones la cite
   * - BR-02
     - C · Restricción
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-03
     - C · Restricción
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-04
     - C · Restricción
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-05
     - D · Inferencia
     - Condición (define una condición externa o de fallo)
     - Reconoce una situación externa a partir de una causa; su salida es una condición del :doc:`catálogo de condiciones de fallo </requirements/failure-conditions>`
     - Mantener la regla como autoridad de la definición y que el catálogo de condiciones la cite
   * - BR-06
     - D · Inferencia
     - Condición (define una condición externa o de fallo)
     - Define cuándo hay conexión; la prohibición de peticiones al sitio es una restricción y el mecanismo (TCP) es diseño
     - Separar definición, prohibición y mecanismo (BRF-01)
   * - BR-07
     - C · Restricción
     - Requisito de diseño (candidato)
     - Asigna una responsabilidad a un componente (el extractor) y prohíbe un mecanismo propio; no existiría sin el sistema (contrato de BR, campo 1)
     - Estudiar su traslado a una restricción de diseño (BRF-01)
   * - BR-08
     - D · Inferencia
     - Condición (define una condición externa o de fallo)
     - Reconoce una situación externa a partir de una causa; su salida es una condición del :doc:`catálogo de condiciones de fallo </requirements/failure-conditions>`
     - Mantener la regla como autoridad de la definición y que el catálogo de condiciones la cite (hoy no cita BR-08 ni BR-27)
   * - BR-09
     - C · Restricción
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-10
     - C · Restricción
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-11
     - C · Desencadenador
     - Requisito funcional (candidato)
     - Obliga al sistema a informar; es un comportamiento observable del sistema, no una directiva sobre personas o conceptos
     - Revisar en la reconciliación de la 1.5.0 si es una condición de los FR de su UC en lugar de una regla
   * - BR-12
     - C · Restricción
     - Regla de negocio
     - Aplica la restricción vigente del Responsable (visión, §9; principio 6): la política es la restricción y la regla es su forma practicable
     - Registrar la decisión de PO Tokens como ``D-n`` (BRF-09)
   * - BR-13
     - C · Desencadenador
     - Regla de negocio
     - Comportamiento vigente divergente de D-16
     - Sustitución por BR-32 ya declarada
   * - BR-14
     - D · Inferencia
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-15
     - C · Restricción
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-16
     - C · Desencadenador
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-17
     - C · Restricción
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-18
     - C · Restricción
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-19
     - C · Desencadenador
     - Requisito funcional (candidato)
     - Describe el flujo básico de UC-06 (la propia clasificación lo dice)
     - Revisar en la reconciliación de la 1.5.0 si es una condición de los FR de su UC en lugar de una regla
   * - BR-20
     - C · Desencadenador
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-21
     - C · Desencadenador
     - Requisito funcional (candidato)
     - Describe un flujo alternativo de UC-06 (A1)
     - Revisar en la reconciliación de la 1.5.0 si es una condición de los FR de su UC en lugar de una regla
   * - BR-22
     - C · Inferencia
     - Regla de negocio
     - Inferencia: deriva el motivo de la causa (definicional por su forma, H-03); «clasificador» es un componente
     - Corregir el tipo BABOK a D si el Responsable resuelve H-03
   * - BR-23
     - C · Restricción
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-24
     - C · Desencadenador
     - Requisito funcional (candidato)
     - Describe cómo se ejecutan los directos y programados (UC-03), con campos del extractor
     - Revisar en la reconciliación de la 1.5.0 si es una condición de los FR de su UC en lugar de una regla
   * - BR-25
     - D · Cálculo
     - Requisito de diseño (candidato)
     - Procedimiento de implementación (recorrido de excepciones y códigos); contraejemplo del contrato de BR, campo 22
     - Estudiar su traslado al diseño o al catálogo de condiciones de fallo (BRF-01)
   * - BR-26
     - D · Inferencia
     - Condición (define una condición externa o de fallo)
     - Reconoce una situación externa a partir de una causa; su salida es una condición del :doc:`catálogo de condiciones de fallo </requirements/failure-conditions>`
     - Mantener la regla como autoridad de la definición y que el catálogo de condiciones la cite
   * - BR-27
     - D · Inferencia
     - Condición (define una condición externa o de fallo)
     - Reconoce una situación externa a partir de una causa; su salida es una condición del :doc:`catálogo de condiciones de fallo </requirements/failure-conditions>`
     - Mantener la regla como autoridad de la definición y que el catálogo de condiciones la cite (hoy no cita BR-08 ni BR-27)
   * - BR-28
     - C · Restricción
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-29
     - D · Hecho
     - Regla de negocio
     - Hecho que define un concepto (resultado) y contiene una regla de obligatoriedad y un modelo de estados
     - Las definiciones al diccionario del dominio; los estados al modelo de estados (BRF-04)
   * - BR-30
     - C · Restricción
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-31
     - C · Restricción
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-32
     - D · Hecho
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-33
     - C · Restricción
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-34
     - C · Restricción
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-35
     - C · Restricción
     - Requisito de diseño (candidato)
     - Mecanismo de protección de credenciales (copia temporal y limpieza); la directiva de negocio está en BR-34
     - Estudiar su traslado a un requisito de seguridad (SUP-SEC) (BRF-01)
   * - BR-36
     - C · Restricción
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-37
     - C · Restricción
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-38
     - D · Inferencia
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-39
     - C · Restricción
     - Requisito funcional (candidato)
     - Comportamiento de presentación de avisos (UC-28)
     - Revisar en la reconciliación de la 1.5.0 si es una condición de los FR de su UC en lugar de una regla
   * - BR-40
     - D · Hecho
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-41
     - C · Restricción
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-42
     - C · Restricción
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-43
     - C · Cálculo
     - Requisito funcional (candidato)
     - Cálculo del reparto que hace el sistema; sin equivalente fuera del sistema
     - Revisar en la reconciliación de la 1.5.0 si es una condición de los FR de su UC en lugar de una regla
   * - BR-44
     - C · Restricción
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-45
     - C · Desencadenador
     - Requisito funcional (candidato)
     - Comportamiento del planificador (UC-21)
     - Revisar en la reconciliación de la 1.5.0 si es una condición de los FR de su UC en lugar de una regla
   * - BR-46
     - C · Hecho
     - Regla de negocio
     - Principalmente definiciones de conceptos (H-04); las definiciones son conocimiento del dominio
     - Remitir las definiciones al diccionario del dominio (BRF-04)
   * - BR-47
     - C · Restricción
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-48
     - C · Restricción
     - Requisito funcional (candidato)
     - Asigna a la solicitud externa los contratos de UC-02 y describe un adaptador por plataforma (ADR-0032)
     - Revisar en la 1.5.0; la parte del adaptador es arquitectura (BRF-04)
   * - BR-49
     - C · Restricción
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-50
     - C · Hecho
     - Regla de negocio
     - Principalmente definiciones de conceptos (H-04); las definiciones son conocimiento del dominio
     - Remitir las definiciones al diccionario del dominio (BRF-04)
   * - BR-51
     - C · Restricción
     - Regla de negocio con una decisión comercial
     - La distribución por canal depende de D-27 (decisión comercial pendiente); la actualización sin pérdida es una regla
     - Separar lo comercial de lo técnico (BRF-08)
   * - BR-52
     - C · Hecho
     - Regla de negocio
     - Principalmente definiciones de conceptos (H-04); las definiciones son conocimiento del dominio
     - Remitir las definiciones al diccionario del dominio (BRF-04)
   * - BR-53
     - C · Restricción
     - Regla de negocio
     - Directiva practicable y comprobable, independiente de la interfaz (BABOK 10.9.2)
     - —
   * - BR-54
     - C · Restricción
     - Decisión comercial aplicada como regla
     - Condición 5 del :ref:`modelo comercial <business-business-model-and-case-3-modelo-comercial-aprobado>`; el apartado (4) es arquitectura (ADR-0036)
     - Conservar la preservación como regla; remitir el apartado (4) a ADR-0036 (BRF-08)
   * - BR-55
     - C · Restricción
     - Regla de negocio
     - Hechos (identidad de la especificación) y restricción (reutilización); aprobada solo en su orientación
     - Cualificar las condiciones por operación con D-28

**Resumen de la naturaleza:** 36 reglas de negocio (de ellas, BR-12 aplica una restricción del Responsable), 6 que definen una condición, 8 candidatas a requisito funcional, 3 candidatas a requisito de diseño, 1 regla con una decisión comercial (BR-51) y 1 decisión comercial aplicada como regla (BR-54). **Compuestas:** a las 15 del §2 (H-04) el examen de la 1.4.0 añade BR-12, BR-29 y BR-48 (:ref:`reglas de negocio, §6.3, BRF-04 <requirements-business-rules-63-hallazgos>`); el recuento del §2 no se cambia.

5.3 Políticas y reglas que las aplican
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Política (autoridad)
     - Reglas que la hacen practicable
   * - Preservar el trabajo y los datos del Usuario (visión, principio 3)
     - BR-04, BR-09, BR-17, BR-18, BR-30, BR-31, BR-36, BR-47, BR-51, BR-53, BR-54
   * - Respeto de los controles de los sitios y de las credenciales (visión, principio 6; restricción del Responsable 2026-11-26)
     - BR-02, BR-03, BR-06, BR-12, BR-34, BR-35, BR-41
   * - Un motor, varias interfaces (visión, principio 2; ADR-0032)
     - BR-48; la redacción de BR-02, BR-11, BR-19, BR-35, BR-37, BR-42 y BR-45 la contradice (BRF-02)
   * - Procedencia de los resultados (visión, principio 4)
     - BR-55 (identidad de la especificación de un resultado derivado). En un resultado descargado la procedencia se sigue de su registro por el job (BR-31) y de la identidad de la petición (BR-32), pero ninguna regla la enuncia como obligación: hallazgo para la 1.5.0
   * - Procesamiento local y control de recursos (visión, principio 5; propuesta)
     - BR-43 (ancho de banda); ninguna sobre dónde se procesa (depende de D-28)
   * - Evidencia antes que afirmación (visión, principio 7)
     - BR-23, BR-30, BR-38 (evidencia local para completar y verificar)

.. _requirements-requirements-classification-6-requisitos-condicionados-por-tecnologia:

6. Requisitos condicionados por tecnología (instrucción ehangor 1.4.3)
----------------------------------------------------------------------

La instrucción 1.4.3 (§165 a §168) pide identificar, sin reconciliarlos todavía, los elementos cuya redacción convierte una realización histórica en comportamiento obligatorio: yt-dlp como definición de la adquisición, SQLite como definición de la persistencia, Python como definición del procesamiento, una clase concreta como definición de una necesidad o un servidor como condición universal del doblaje. **Esta sección no cambia el texto, el tipo, el estado ni el identificador de ningún elemento**: clasifica y propone; la reconciliación semántica es de la 1.5.0 (§169) y las transiciones son del Responsable.

6.1 Método y alcance
~~~~~~~~~~~~~~~~~~~~

**Poblaciones examinadas** (§166) y su autoridad: NEED y SH (:doc:`interesados y necesidades </business/stakeholders-and-needs>`), OBJ (:doc:`objetivos </business/business-objectives>`), BReq (:doc:`requisitos de negocio </requirements/business-requirements>`), StReq (:doc:`requisitos de interesados </requirements/stakeholder-requirements>`), UC (especificaciones y :doc:`modelo de casos de uso </requirements/use-case-model>`), FR (:doc:`catálogo </requirements/functional-requirements>`), BR (:doc:`reglas </requirements/business-rules>`), SUP (:doc:`especificación complementaria </requirements/supplementary-specification>`), capacidades (:doc:`modelo de capacidades </analysis/capabilities>`), criterios de aceptación (especificaciones), trazabilidad (:doc:`trazabilidad </requirements/traceability>`) y decisiones D-1 a D-28 (:doc:`análisis </requirements/requirements-analysis>`, §9 y §17.9) y D141-01 a D141-09 (:doc:`plan de continuidad </project-management/continuity-plan>`). Las ADR no se auditan aquí: su auditoría es la de la Parte XVII de la instrucción.

**Poblaciones efectivas** (``tools.requirements.requirements_sources`` y recuento de filas de las autoridades): 43 UC, 133 FR, 137 criterios, 55 BR, 76 SUP, 28 D, 13 NEED, 8 SH, 5 OBJ, 7 BReq, 7 StReq; 19 capacidades C01 a C19 más las CAP-AI candidatas.

**Detección.** Búsqueda de los nombres de las tecnologías y mecanismos históricos (yt-dlp, FFmpeg, ffprobe, SQLite, base de datos, Python, uv, deno, ``run``, worker, cookies, proxy, JSON, servidor, carpeta de estado, códigos de sistema) en las filas de cada identificador y lectura de cada fila encontrada. La búsqueda localiza candidatos; la **clase la asigna la lectura y es inferencia del análisis**. Una mención de plataforma (Windows, Android, iOS) no es por sí sola condicionamiento: se registra solo si convierte un mecanismo de una plataforma en comportamiento general.

**Clases** (§165): *Necesidad*; *Comportamiento* (la regla vale con otra realización y la tecnología solo aparece como sujeto o ejemplo); *Restricción* (límite legítimo de plataforma, licencia, distribución o interfaz); *Decisión* (decisión registrada enunciada como requisito); *Implementación* (procedimiento, clase, evento o parámetro de la realización); *Mixto* (un comportamiento o una necesidad y su realización en el mismo enunciado); *Dependiente de tecnología histórica* (el comportamiento obligatorio **es** el de la herramienta, sin necesidad separada); *Sin fundamento*. **Transiciones** (§168, clases de cambio del :ref:`§7.3 de las reglas <requirements-business-rules-7-grupos-de-hallazgos-y-poblacion>`): corrección editorial, clarificación (aclaración), refinamiento, cambio semántico, división, consolidación, sustitución, retiro. **Antecedente:** el grupo de hallazgos que ya lo registraba (BRF-01 a BRF-12 de las reglas; trazabilidad, §11.2) o «nuevo».

6.2 Inventario
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Texto afectado
     - Perspectiva del texto
     - Tecnología o realización
     - Clase
     - Transición propuesta (no aplicada)
     - Antecedente
   * - OBJ-01 (criterios vigentes de la visión, §12)
     - «tras cerrar a mitad de una descarga, ``run`` continúa…»; «cancelar nunca deja procesos auxiliares»
     - Criterio de éxito redactado con la interfaz y el modelo de procesos
     - Comando ``run`` de la CLI; procesos auxiliares (ADR-0008, ADR-0013)
     - Mixto
     - Clarificación: «al reanudar la ejecución de la cola continúa desde lo obtenido»; «cancelar no deja trabajo auxiliar en ejecución»
     - —
   * - OBJ-02, BReq-03, StReq-03, SUP-U03; estado actual de NEED-03
     - «no más de cuatro comandos»; «la instalación completa se describe en el README»; «la build multimedia con un comando adicional (ADR-0038)»
     - Criterio de una realización (instalación de la CLI) usado como criterio de la necesidad
     - CLI, uv, README, build de FFmpeg
     - Mixto
     - División: la necesidad «listo y verificado sin configurar herramientas a mano» se conserva; el límite de comandos y el README pasan a criterio de la realización de la interfaz de línea de comandos
     - —
   * - BR-01
     - «Con yt-dlp 2026.11.23 son: ``Sign in to confirm…``, captcha, ``This content isn't available…`` y HTTP 429»
     - Definición del dominio más firmas de una versión de un componente
     - yt-dlp
     - Mixto
     - División: la definición se conserva; las firmas por versión pasan al catálogo de condiciones y a las pruebas de contrato
     - BRF-01
   * - BR-02
     - «se regula con las capacidades de yt-dlp (``sleep_interval_requests``)… en la admisión de ``run``… ningún parámetro de yt-dlp es global entre workers»
     - Comportamiento definido por el mecanismo
     - yt-dlp; ``run``; workers
     - Dependiente de tecnología histórica
     - Refinamiento: ritmo por sitio, configurable, sin intervalo universal; el mecanismo, al diseño
     - BRF-01, BRF-02, BRF-07
   * - BR-06
     - «resuelve el nombre del último host… y abre una conexión TCP a su puerto»
     - Definición mediante un procedimiento técnico
     - Resolución de nombres y TCP
     - Implementación
     - Refinamiento: condición observable (el servicio vuelve a ser alcanzable sin consultar contenido); el procedimiento, al diseño
     - BRF-01
   * - BR-07, SUP-R11
     - «se delegan en yt-dlp, con los mismos valores que yt-dlp usa por defecto en su línea de comandos (``retries``, ``fragment_retries``)»
     - Comportamiento igual al de una herramienta
     - yt-dlp
     - Dependiente de tecnología histórica
     - Sustitución: la directiva tecnológica pasa a SUP o ADR; si se conserva una regla, «la cola no añade un reintento propio por encima del componente que obtiene»
     - BRF-01, BRF-05
   * - BR-08, BR-26, BR-27
     - ``ENOSPC``, ``EDQUOT``, ``winerror`` 112, 39, 1295, 32, 33, 3, 21, 53, 5, 19, 448; «el texto equivalente de ffmpeg o de yt-dlp»; ``file_access_retries``
     - Definición del dominio con códigos de plataforma y textos de herramientas
     - Windows, POSIX, FFmpeg, yt-dlp
     - Mixto
     - Aclaración: definir por la situación (sin espacio, cuota, uso compartido, unidad no disponible); códigos por plataforma al catálogo de condiciones
     - BRF-01, BRF-03
   * - BR-11, BR-19, BR-35, BR-37, BR-42; SUP-U04, SUP-SEC04
     - ``run`` como sujeto («toda espera de ``run``», «al arrancar, ``run`` devuelve…», «``run`` nunca la cambia»)
     - Comportamiento con el sujeto de una interfaz
     - Comando ``run`` de la CLI
     - Comportamiento
     - Corrección editorial: «la sesión de ejecución de la cola»
     - BRF-02
   * - BR-15
     - «No lo incrementan… los reintentos internos de yt-dlp»
     - Comportamiento con un ejemplo tecnológico
     - yt-dlp
     - Comportamiento
     - Corrección editorial: «los reintentos internos del componente que obtiene»
     - — (nuevo)
   * - BR-17, BR-31, BR-23
     - «reclamado con su owner token»; «conserva su reclamación y el archivo sigue en su ruta»
     - Propiedad definida por su mecanismo
     - Reclamación de archivos (ADR-0030)
     - Mixto
     - Aclaración: propiedad como relación verificable; la reclamación, mecanismo del diseño (modelo conceptual, §12.3, T-03)
     - BRF-01 (BR-17, BR-31); BR-23 nuevo
   * - BR-22, BR-25
     - «clasificador a partir de la causa más interna de la excepción»; «``DownloadError.exc_info``, ``__cause__`` y ``__context__``»; «``winerror`` antes que ``errno``»
     - Procedimiento de implementación en Python enunciado como regla
     - Python; yt-dlp; Windows
     - Implementación
     - BR-25: retiro con sucesor (SUP o ADR); BR-22: refinamiento (el motivo de fallo se asigna por la causa identificada)
     - BRF-01
   * - BR-24
     - «(``live_status`` is_upcoming)…; ``release_timestamp``; se descarga con yt-dlp…; ``live_max_duration``; ``live_from_start``»
     - Comportamiento ante directos con campos de un componente
     - yt-dlp
     - Mixto
     - Refinamiento: comportamiento ante transmisiones programadas, activas e interrumpidas; los campos, al diseño
     - BRF-01, BRF-07
   * - BR-29
     - «…los metadatos o el ``info.json``»
     - Comportamiento con un ejemplo tecnológico
     - Archivo de metadatos de yt-dlp
     - Comportamiento
     - Corrección editorial: «los metadatos»
     - — (nuevo)
   * - BR-30
     - «…y la base de datos lo registra de forma coherente»
     - Condición de completitud con la realización de la persistencia
     - Base de datos (ADR-0010)
     - Mixto
     - Clarificación: «el registro persistente del job lo refleja de forma coherente»
     - — (nuevo)
   * - BR-32
     - «selector o preajuste, contenedor y conversión, capítulos, secciones y segmentos de SponsorBlock»
     - Especificación de la obtención con el vocabulario de la realización y un servicio externo
     - yt-dlp (selección de formatos); SponsorBlock
     - Mixto
     - Clarificación: atributos de la especificación de obtención sin sintaxis concreta; el servicio de segmentos como fuente posible
     - — (nuevo); A-05, D-16
   * - BR-34
     - «…en la base de datos, en ``config.toml``…; ruta o nombre en el almacén de credenciales de Windows»
     - Restricción con ejemplos de la realización
     - Base de datos; ``config.toml``; Windows
     - Restricción
     - Aclaración: autoridades de persistencia por naturaleza; almacén seguro de cada plataforma
     - BRF-03
   * - BR-38
     - «ffprobe lo abre, tiene los streams pedidos…; ffmpeg decodifica el contenido entero»
     - Niveles de verificación definidos por la herramienta
     - FFmpeg, ffprobe
     - Dependiente de tecnología histórica
     - Refinamiento: niveles estructural y completo por lo que comprueban; la herramienta, al diseño
     - BRF-01, BRF-07
   * - BR-40
     - «(la configuración de Windows…; yt-dlp sin el parámetro ``proxy``)…, ``proxy=""``…, ``proxy=URL``»
     - Modos del dominio con su correspondencia técnica
     - yt-dlp; Windows
     - Mixto
     - Aclaración: tres modos y precedencia; la correspondencia de parámetros, al diseño
     - BRF-01, BRF-03
   * - BR-44
     - «Las dependencias multimedia (yt-dlp, yt-dlp-ejs, deno, ffmpeg)…»
     - Regla general con la lista de la realización
     - yt-dlp, yt-dlp-ejs, deno, FFmpeg
     - Mixto
     - Aclaración: «las dependencias externas de la realización»; la lista, al inventario de dependencias
     - BRF-01
   * - BR-46
     - «disponibilidad de recursos (workers, espacio, red)»
     - Comportamiento con una unidad del diseño
     - Workers (ADR-0008)
     - Mixto
     - Corrección editorial: «capacidad de ejecución concurrente»
     - BRF-04, BRF-11 (por otros motivos)
   * - BR-12
     - «nunca usa PO Tokens…; las cookies y el proxy solo se aceptan como acceso legítimo»
     - Decisión del Responsable con los mecanismos que limita
     - PO Tokens, cookies, proxy
     - Decisión
     - Sin transición: los mecanismos se nombran como límites, no como realización obligatoria
     - BRF-04, BRF-09
   * - SUP-C04
     - «Persistencia en SQLite; solo el proceso de ``run`` cambia el estado de los jobs»
     - Decisión de diseño enunciada como requisito del producto
     - SQLite (ADR-0010); ``run``
     - Dependiente de tecnología histórica
     - Sustitución: requisito independiente («la cola persiste de forma transaccional y un único escritor cambia el estado de los jobs») y SQLite como decisión de la realización (ADR-0010)
     - — (nuevo); §131 de la instrucción
   * - SUP-C01
     - «Windows 10/11 x64; Python ≥3.11 gestionado por uv»
     - Plataforma soportada (restricción vigente) mezclada con lenguaje y gestor
     - Windows; Python; uv (ADR-0003, ADR-0004)
     - Mixto
     - División: plataforma soportada como restricción; Python y uv como decisión de la realización
     - — (nuevo)
   * - SUP-C02
     - «yt-dlp 2026.11.23 como librería…; solo los módulos ``yt_dlp_*`` lo importan»
     - Decisión de implementación duplicada como requisito
     - yt-dlp (ADR-0002, ADR-0017)
     - Decisión
     - Retiro con sucesor en ADR-0002 y ADR-0017, que ya son su autoridad
     - — (nuevo)
   * - SUP-C03
     - «ffmpeg 9.0 LGPL compartido, build fijada…, instalada… en los datos del usuario»
     - Decisión de distribución duplicada como requisito
     - FFmpeg (ADR-0018, ADR-0038, ADR-0039)
     - Decisión
     - Retiro con sucesor en las ADR; revalidar su alcance por plataforma (§174 de la instrucción)
     - — (nuevo)
   * - SUP-L02
     - «El manifiesto de la build de ffmpeg registra su licencia (LGPL)…»
     - Obligación de licencia de un componente distribuido
     - FFmpeg
     - Restricción
     - Clarificación: cada componente distribuido registra su licencia y la referencia a su fuente; FFmpeg, como caso
     - — (nuevo)
   * - SUP-C05
     - «Sin servidor de integración continua; las pruebas se ejecutan con ``uv run pytest``»
     - Restricción del proceso de desarrollo, no del producto
     - CI; uv; pytest (ADR-0021)
     - Decisión
     - Retiro con sucesor en ADR-0021 y el gobierno del proyecto
     - — (nuevo)
   * - SUP-C06
     - «Los componentes fuera de ``workers``, ``ffmpeg_discovery`` y ``command_line`` no dependen de Windows»
     - Restricción de portabilidad con módulos de la realización
     - Módulos del código
     - Mixto
     - Clarificación: la dependencia de plataforma se limita a los adaptadores; los nombres, al diseño
     - — (nuevo)
   * - SUP-C10
     - «…sin borrar su base de datos, sus reclamaciones ni su historial»
     - Comportamiento con la realización de la persistencia
     - Base de datos; reclamaciones
     - Comportamiento
     - Corrección editorial: «su estado persistente, la evidencia de propiedad y su historial»
     - — (nuevo)
   * - SUP-S01
     - «Actualizar yt-dlp es un procedimiento documentado…»
     - Mantenibilidad de una tecnología concreta
     - yt-dlp (ADR-0002)
     - Dependiente de tecnología histórica
     - Refinamiento: toda dependencia externa que interpreta sitios se actualiza por un procedimiento con pruebas de contrato
     - — (nuevo)
   * - SUP-S02
     - «…reglas de importación (``lint-imports``), el formato y el linter (Ruff) y la verificación de tipos estricta (mypy)»
     - Estándar de desarrollo
     - Ruff, mypy, import-linter (ADR-0017, ADR-0019)
     - Implementación
     - Retiro con sucesor en los estándares de ingeniería
     - — (nuevo)
   * - SUP-S04, SUP-S05, SUP-S06
     - «se prueban sin yt-dlp, sin SQLite y sin procesos»; «solo ``command_line`` importa ``argparse``…, ``sqlite3``, ``subprocess``…»; «``command_line`` no importa ``sqlite3``»
     - Independencia de la interfaz (comportamiento de arquitectura) con criterios de importación de Python
     - Python; yt-dlp; SQLite
     - Mixto
     - División: requisito de independencia de interfaz y de mecanismos variables; criterios de importación como verificación de la realización
     - — (nuevo); ADR-0032
   * - SUP-R01
     - «al volver a ejecutar ``run``…» (ADR-0010)
     - Comportamiento con la interfaz y la persistencia como referencia
     - ``run``; SQLite
     - Comportamiento
     - Corrección editorial
     - BRF-02 (análogo)
   * - SUP-R02
     - «…nunca deja procesos de ffmpeg o deno en ejecución»
     - Comportamiento con el modelo de procesos de la realización
     - FFmpeg, deno, workers
     - Mixto
     - Refinamiento: «ningún proceso auxiliar»
     - — (nuevo)
   * - SUP-R03, SUP-R04, SUP-P01, SUP-P02
     - «worker»; «``FAILED`` con ``WORKER_CRASHED``»; «1 worker»
     - Comportamiento expresado con la unidad de ejecución del diseño
     - Pool de procesos (ADR-0008, ADR-0009)
     - Mixto
     - Refinamiento: «unidad de ejecución concurrente»; ADR-0008 como realización
     - — (nuevo); trazabilidad §11.2
   * - SUP-R08
     - «``run`` impide que Windows suspenda el equipo…; ``powercfg /requests``»
     - Comportamiento general con criterio de una plataforma
     - Windows
     - Restricción
     - División: comportamiento (no suspender con jobs en curso) y criterio por plataforma
     - — (nuevo)
   * - SUP-R12
     - «…pasa la comprobación de integridad de SQLite»
     - Criterio definido por la tecnología de persistencia
     - SQLite
     - Dependiente de tecnología histórica
     - Refinamiento: el respaldo pasa la comprobación de integridad del almacén persistente
     - — (nuevo)
   * - SUP-P03
     - «El progreso de las descargas no se escribe en la base de datos»
     - Decisión de diseño enunciada como requisito
     - Base de datos (diseño, Parte 1, §5)
     - Implementación
     - Retiro con sucesor en el diseño
     - — (nuevo)
   * - SUP-P04
     - «proceso principal + 1 worker, sin contar ffmpeg ni deno»; ``measure_footprint``
     - Presupuesto expresado con el modelo de procesos
     - Procesos; FFmpeg; deno; yt-dlp
     - Mixto
     - Refinamiento: presupuesto de memoria del producto en reposo y por trabajo concurrente
     - — (nuevo)
   * - SUP-P05
     - «para YouTube, los valores del preajuste ``-t sleep`` de yt-dlp»
     - Valor tomado de una herramienta
     - yt-dlp (D-3)
     - Dependiente de tecnología histórica
     - Refinamiento: valores iniciales por sitio con su fuente como evidencia
     - — (nuevo)
   * - SUP-P06, SUP-P09
     - «con el parámetro ``ratelimit`` de yt-dlp»; «Criterio: el parámetro llega a yt-dlp»; «se usa con el valor de yt-dlp, sin un descargador propio»
     - Comportamiento y criterio definidos por el parámetro de una herramienta
     - yt-dlp
     - Dependiente de tecnología histórica
     - Refinamiento: criterio observable (el límite y la concurrencia se respetan); la decisión de no tener descargador propio, al diseño
     - — (nuevo)
   * - SUP-P07
     - «parciales y unión de ffmpeg»
     - Medición pendiente redactada con la realización
     - FFmpeg
     - Mixto
     - Clarificación: espacio adicional que necesita un job además del resultado final
     - — (nuevo)
   * - SUP-O01
     - «El log se escribe en la carpeta de estado y rota (5 MB, 3 copias)»
     - Implementación vigente enunciada como requisito
     - Carpeta de estado; ``log_file.py``
     - Implementación
     - Clarificación: registro operativo acotado en tamaño; los valores, al diseño
     - — (nuevo)
   * - SUP-O02
     - «``diagnose`` comprueba ffmpeg, ffprobe, yt-dlp, deno y la base de datos»
     - Comportamiento con la lista de la realización
     - FFmpeg, ffprobe, yt-dlp, deno, base de datos
     - Mixto
     - Refinamiento: el diagnóstico comprueba las dependencias declaradas de la realización y el estado persistente
     - — (nuevo)
   * - SUP-U01
     - «por ejemplo, ``uv run python -m scripts.acquire_ffmpeg``»
     - Comportamiento con un ejemplo de la realización
     - uv; Python; FFmpeg
     - Comportamiento
     - Corrección editorial (ejemplo genérico)
     - — (nuevo)
   * - SUP-F01, SUP-F02
     - «La salida de la línea de comandos y los logs están en inglés»; códigos de salida, «``run`` interrumpido con ``Ctrl+C``»
     - Restricción de una interfaz
     - CLI (ADR-0011)
     - Restricción
     - Clarificación de alcance: se aplican a la interfaz de línea de comandos (ADR-0032: varias interfaces)
     - — (nuevo)
   * - SUP-I01, SUP-I03
     - «salida JSON (``--json``)»; «La CLI acepta URLs locales y privadas»
     - Contrato programático con la forma de la CLI
     - CLI; JSON
     - Mixto
     - Clarificación: contrato de datos versionado; la opción de la CLI como realización
     - — (nuevo)
   * - SUP-I02
     - «el formato de intercambio de UC-22 es JSON con su versión»
     - Decisión de formato de una interfaz externa
     - JSON
     - Restricción
     - Sin transición: un formato de intercambio es una restricción legítima de interfaz
     - — (nuevo)
   * - SUP-I05
     - «…ningún consumidor recibe el transporte interno de los workers»
     - Restricción de arquitectura con la unidad del diseño
     - Workers
     - Implementación
     - Clarificación (transporte interno de la ejecución)
     - — (nuevo)
   * - SUP-M01
     - «…según ffprobe»; «codificador presente en la build incluida»; «``enqueue`` lo rechaza»
     - Comportamiento con verificación y disponibilidad ligadas a la realización
     - FFmpeg, ffprobe; CLI
     - Mixto
     - Refinamiento: criterio observable del códec del resultado; disponibilidad del codificador como condición
     - R-29, D-18
   * - SUP-SEC01
     - «…la base de datos (``failure_message``), ``diagnose``, la salida JSON…»
     - Restricción con la enumeración de salidas de la realización
     - Base de datos; CLI; JSON
     - Restricción
     - Corrección editorial: enumerar las salidas por naturaleza (registro, persistencia, diagnóstico, salida programática)
     - — (nuevo)
   * - SUP-SEC03, SUP-I06, SUP-C11, SUP-C13
     - ACL de Windows; mecanismos de Android, iOS y Windows; sistemas de archivos; condiciones de Google Play
     - Restricciones de plataforma y de distribución
     - Windows, Android, iOS, sistemas de archivos, Google Play
     - Restricción
     - Sin transición: son restricciones legítimas por plataforma (§170 de la instrucción)
     - —
   * - SUP-V01
     - «…se prueba con pytest, fixtures y el servidor local»
     - Criterio de verificación con herramientas de prueba
     - pytest; servidor local de prueba
     - Implementación
     - Retiro con sucesor en el modelo de validación
     - — (nuevo)
   * - FR-01.6, FR-01.7, FR-01.8
     - Orden de ADR-0006; ``ffmpeg.exe`` y ``ffprobe.exe`` con ``-version`` y SHA-256; deno; migraciones de la base de datos
     - Pasos de la realización como requisitos funcionales
     - FFmpeg, ffprobe, deno, base de datos
     - Implementación
     - División: el FR conserva «el entorno verifica sus dependencias y su estado persistente»; el detalle, al diseño
     - Trazabilidad §11.2
   * - FR-03.2 a FR-03.11 (10)
     - Pool con ``worker_count``; ``SingleMediaFound``, ``FormatSelected``, ``DownloadProgressed``, ``PostprocessingProgressed``, ``JobCompleted``; «construye los parámetros de yt-dlp»; «ffmpeg los une»
     - Realización de UC-03 (diseño, Parte 2, §1.3) como requisitos funcionales
     - Workers; eventos; yt-dlp; FFmpeg
     - Implementación
     - Refinamiento en la 1.5.0: FR de comportamiento observable; la realización, al diseño
     - Trazabilidad §11.2 (14 FR con «el worker»; 11 FR con componentes)
   * - FR-04.1 a FR-04.4, FR-04.6
     - ``process=False``; ``playlist_index``; ``PlaylistEntriesFound``; ``PlaylistContext``; ``JobCompleted``
     - Clases, eventos y parámetros como requisitos (una clase concreta como necesidad)
     - yt-dlp; clases del código
     - Implementación
     - Refinamiento en la 1.5.0
     - Trazabilidad §11.2
   * - FR-05.6, FR-06.3, FR-06.4, FR-06.5
     - ``JobCancelled``; «mientras ``run`` no estaba activo»; worker; ``selected_format_id`` y ``continuedl`` de yt-dlp
     - Realización de UC-05 y UC-06 como requisitos
     - Eventos; workers; yt-dlp; ``run``
     - Implementación
     - Refinamiento en la 1.5.0
     - Trazabilidad §11.2
   * - FR-09.3
     - ``attempt_count + 1``
     - Identificador de código en un requisito
     - Atributo del código
     - Implementación
     - Corrección editorial («intentos más uno»)
     - —
   * - FR-02.2, FR-20.3
     - ``config.toml``
     - Comportamiento con el archivo de configuración de la realización
     - TOML
     - Mixto
     - Clarificación: «la configuración persistente»
     - —
   * - FR-15.3, FR-30.2, FR-31.2
     - «extrae la información… con yt-dlp»; «una fuente que yt-dlp puede listar»; «lista cada fuente con yt-dlp»
     - Capacidad de adquisición definida por una herramienta
     - yt-dlp
     - Dependiente de tecnología histórica
     - Clarificación: «que el componente de obtención admite»
     - Trazabilidad §11.2
   * - FR-19.2 a FR-19.4
     - «formato Netscape»; «se la pasa a yt-dlp»
     - Comportamiento (validar y aislar credenciales) con formato y herramienta
     - Cookies Netscape; yt-dlp
     - Mixto
     - Clarificación: credencial en un formato admitido por la realización; copia temporal por job
     - —
   * - FR-23.2, FR-23.3
     - «copia la base de datos con la API de copia de seguridad de SQLite»; «integridad de SQLite»
     - Comportamiento definido por la tecnología de persistencia
     - SQLite
     - Dependiente de tecnología histórica
     - Refinamiento: copia coherente del estado persistente con ``run`` activo y comprobación de integridad
     - —
   * - FR-24.3, FR-24.4
     - «``run`` envía el job; el worker extrae…»
     - Comportamiento con sujeto de interfaz y unidad del diseño
     - ``run``; workers
     - Comportamiento
     - Corrección editorial
     - Trazabilidad §11.2
   * - UC-01
     - Objetivo «siguiendo solo el README»; flujo con Python, uv, FFmpeg, deno y ``uv run``
     - Caso de uso de la realización de instalación de la CLI
     - README; uv; Python; FFmpeg; deno
     - Mixto
     - División en la 1.5.0: necesidad (StReq-03) y realización de la instalación por canal
     - —
   * - UC-03, UC-04, UC-05, UC-06 (flujos básicos)
     - Workers, eventos, parámetros de yt-dlp, ``continuedl``, ``.part``
     - Casos de uso reales (de la realización), no esenciales
     - Workers; eventos; yt-dlp
     - Mixto
     - Refinamiento en la 1.5.0: redacción esencial; la redacción actual se preserva como realización
     - Trazabilidad §11.2
   * - UC-01, UC-02, UC-03, UC-05 a UC-10, UC-14 a UC-16 (paso con ``uv run ehangor``); UC-04, UC-11, UC-17, UC-19 a UC-21, UC-23, UC-28, UC-32 (disparador, precondición o flujo con ``run``)
     - «El User ejecuta ``uv run ehangor <comando>``»; «durante ``run``»
     - Comportamiento con la primera interfaz
     - CLI; uv
     - Comportamiento
     - Clarificación: la CLI como primera interfaz (ADR-0032); el comando, como realización
     - BRF-02 (análogo)
   * - UC-11, UC-17
     - «después de agotar los reintentos propios de yt-dlp»; «cadena de causas de yt-dlp 2026.11.23»; ``winerror``; ``filesize``
     - Comportamiento con la evidencia de una versión de herramienta
     - yt-dlp; Windows
     - Mixto
     - Aclaración (heredan BR-07, BR-25, BR-26)
     - BRF-01
   * - UC-15, UC-30, UC-31
     - «con yt-dlp»; ``-F``, ``--dump-json``; ``ytsearchN:``
     - Capacidad de adquisición definida por una herramienta
     - yt-dlp
     - Dependiente de tecnología histórica
     - Clarificación: «el componente de obtención»
     - —
   * - UC-18
     - Objetivo «…sin repetir opciones ni conocer la sintaxis de yt-dlp»
     - Necesidad redactada por contraste con una herramienta
     - yt-dlp
     - Necesidad
     - Corrección editorial: «sin conocer la sintaxis de selección de formatos»
     - —
   * - UC-19
     - Objetivo «(un archivo de cookies que él proporciona, un proxy…)»
     - Necesidad (acceso legítimo) con los mecanismos de la realización
     - Cookies; proxy
     - Mixto
     - Clarificación: acceso autorizado del Usuario; cookies y proxy, mecanismos de la obtención actual (BR-12)
     - —
   * - UC-20
     - Descripción con ``config.toml`` y SQLite
     - Descripción con la realización
     - TOML; SQLite
     - Comportamiento
     - Corrección editorial
     - —
   * - UC-23
     - Objetivo «…si la base de datos se daña»; flujo con la API de SQLite
     - Necesidad definida por la tecnología de persistencia
     - SQLite
     - Dependiente de tecnología histórica
     - Refinamiento: «si el estado persistente se daña»
     - —
   * - UC-26
     - ffprobe en la descripción y la precondición
     - Comportamiento con la herramienta de verificación
     - ffprobe
     - Mixto
     - Refinamiento (sigue a BR-38)
     - BRF-01 (BR-38)
   * - UC-27
     - Objetivo «qué versiones de yt-dlp, yt-dlp-ejs, deno y ffmpeg usa…»
     - Necesidad definida por la lista de componentes
     - yt-dlp, yt-dlp-ejs, deno, FFmpeg
     - Dependiente de tecnología histórica
     - Refinamiento: conocer y controlar las versiones de las dependencias externas que condicionan la obtención; la lista, como realización
     - —
   * - Criterios de aceptación de UC-03, UC-05, UC-06, UC-16, UC-23
     - «procesos de ffmpeg o deno»; «servidor» (de prueba); «base de datos»; «SQLite»
     - Criterios con medios de prueba y realización
     - FFmpeg; deno; servidor local de prueba; SQLite
     - Implementación
     - Refinamiento: criterio observable; medios de prueba al modelo de validación
     - —
   * - D-3 (resolución funcional)
     - «Capacidades nativas de yt-dlp; sin un intervalo universal»
     - Resolución funcional que nombra la herramienta
     - yt-dlp
     - Dependiente de tecnología histórica
     - División: resolución funcional (ritmo por sitio, configurable, sin intervalo universal) y alternativa técnica (capacidades de yt-dlp)
     - — (nuevo)
   * - D-17 (resolución funcional)
     - «CLI primero; lógica reutilizable sin ``argparse``»
     - Resolución funcional con una biblioteca de Python
     - Python ``argparse``
     - Mixto
     - División: «la lógica no depende de una interfaz»; ``argparse``, en la alternativa técnica
     - — (nuevo)
   * - D-1 (resolución funcional)
     - «Archivo de cookies del User, perfiles, selección por job y por sitio…»
     - Resolución funcional con el mecanismo
     - Cookies
     - Mixto
     - Clarificación (acceso autorizado; cookies como mecanismo)
     - — (nuevo)
   * - D-9, D-15, D-16, D-18 (alternativa técnica)
     - ffprobe, ``output_path``, migraciones, postprocesadores de yt-dlp y FFmpeg en la columna «alternativa técnica»
     - Ya separan resolución funcional y alternativa técnica
     - yt-dlp; FFmpeg; base de datos
     - Decisión
     - Sin transición: ubicación correcta (control positivo)
     - —
   * - D141-03 (pregunta exacta)
     - «…un postprocesador de yt-dlp que reemplaza en sitio (``--embed-subs``)…»
     - Pregunta de preservación formulada con la opción de una herramienta
     - yt-dlp; FFmpeg
     - Mixto
     - Clarificación: pregunta por «una operación que reemplaza un resultado reclamado en su ubicación»; la opción, como caso (§185 de la instrucción; plan de continuidad, §16.1)
     - — (nuevo)

6.3 Recuento
~~~~~~~~~~~~

Ochenta entradas cubren 149 identificadores distintos (una entrada agrupa elementos con el mismo texto afectado y la misma transición).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Entradas
   * - Necesidad
     - 1
   * - Comportamiento
     - 9
   * - Restricción
     - 7
   * - Decisión
     - 5
   * - Implementación
     - 13
   * - Mixto
     - 31
   * - Dependiente de tecnología histórica
     - 14
   * - Sin fundamento
     - 0
   * - **Total**
     - **80**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Población
     - Identificadores inventariados
     - Población efectiva
   * - BR
     - 28
     - 55
   * - SUP
     - 47
     - 76
   * - FR
     - 35
     - 133
   * - UC (incluidos sus criterios)
     - 26
     - 43
   * - D
     - 7
     - 28
   * - D141
     - 1
     - 9
   * - OBJ
     - 2
     - 5
   * - NEED, BReq, StReq
     - 1, 1, 1
     - 13, 7, 7
   * - SH
     - 0
     - 8
   * - Capacidades (C01 a C19, CAP-AI)
     - 0
     - 19 más las candidatas

**Lo que no aparece.** (1) **Ningún texto vigente hace del servidor una condición del doblaje**: ninguna autoridad dice «doblaje solo en servidor» ni «servidor para las tareas pesadas»; D-28 y el :ref:`modelo de negocio, §4 <business-business-model-and-case>` dicen expresamente que no se deduce que todas las funciones de IA necesiten servicios externos (plan de continuidad, §16.1). (2) Ningún UC de procesamiento (UC-33 a UC-43) nombra un motor, un modelo, un runtime o un formato de pesos. (3) Las capacidades separan el resultado del tipo de procesamiento y no eligen mecanismo (:ref:`capacidades, §5 y §6 <analysis-capabilities-6-procesamiento-local>`). (4) Ningún elemento se clasifica *sin fundamento*: todos citan una decisión, una medición o un caso de uso, aunque sean de la realización.

**Concentración.** Lo dependiente de tecnología histórica se concentra en la obtención (yt-dlp: BR-02, BR-07, SUP-P05, SUP-P06, SUP-P09, SUP-S01, FR-15.3, FR-30.2, FR-31.2, UC-15, UC-27, UC-30, UC-31, D-3), en la persistencia (SQLite: SUP-C04, SUP-R12, FR-23.2, FR-23.3, UC-23) y en la verificación de medios (FFmpeg: BR-38). Lo de implementación, en los FR de los UC implementados (UC-01, UC-03 a UC-06), escritos como realización y ya señalados en la :ref:`trazabilidad, §11.2 <requirements-traceability>`.

6.4 Lo que esta sección no hace
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- No aplica ninguna transición, no renumera y no cambia estados de aprobación ni de implementación (§168).
- No elimina información técnica: la propuesta es reubicarla o delimitarla según su responsabilidad (§167).
- No decide la interpretación de ADR-0032 (D141-04) ni la plataforma de cada realización.
