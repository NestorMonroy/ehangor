.. _requirements-requirements-classification:

===========================
Clasificación de requisitos
===========================

:Responsabilidad: clasificar las reglas de negocio con los cinco tipos y su modalidad (§28 de la instrucción) y los requisitos suplementarios en RNF, restricciones y funciones transversales (§34). Los textos de cada requisito siguen en su catálogo: aquí solo se citan los identificadores.
:Estado: **clasificación propuesta** en la instrucción ehangor 1.0.0 (2026-11-27), pendiente de revisión del Responsable. La instrucción ehangor 1.4.0 (§100) la reconcilia en el :ref:`§5 <requirements-requirements-classification-5-reconciliacion-1-4-0>` con las once categorías de la instrucción y sus fundamentos, sin cambiar la clasificación del §2. No cambia ninguna regla, ningún suplementario ni su estado de aprobación.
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
