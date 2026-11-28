.. _requirements-requirements-classification:

===========================
Clasificación de requisitos
===========================

:Responsabilidad: clasificar las reglas de negocio con los cinco tipos y su modalidad (§28 de la instrucción) y los requisitos suplementarios en RNF, restricciones y funciones transversales (§34). Los textos de cada requisito siguen en su catálogo: aquí solo se citan los identificadores.
:Estado: **clasificación propuesta** en la instrucción ehangor 1.0.0 (2026-11-27), pendiente de revisión del Responsable. No cambia ninguna regla, ningún suplementario ni su estado de aprobación.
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
