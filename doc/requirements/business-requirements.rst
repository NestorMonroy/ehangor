.. _requirements-business-requirements:

=====================
Requisitos de negocio
=====================

:Responsabilidad: catálogo canónico de los requisitos de negocio (BReq): por qué existe ehangor y qué debe lograr, de forma medible, en el nivel 2 de la :ref:`jerarquía <knowledge-base-foundations-requirements-hierarchy-2-niveles>`.
:Estado: todos **candidatos**, identificados en la instrucción ehangor 1.0.0 (§29) a partir de la visión, la necesidad del análisis, el caso de negocio y las decisiones de arquitectura aceptadas. **Requieren la aprobación del Responsable.** No cambian el alcance aceptado: cada uno remite a casos de uso que ya existen. La instrucción ehangor 1.4.0 (§104 y §105) los reconcilia con la visión 2.0, las necesidades y los objetivos en el :ref:`§4 <requirements-business-requirements-4-reconciliacion-1-4-0>`: aplica el contrato a cada uno y registra diagnósticos y propuestas **sin cambiar el catálogo del §1** (enunciados, relaciones, identificadores y estados se conservan).

.. _requirements-business-requirements-1-catalogo:

1. Catálogo
-----------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Requisito de negocio
     - Medida
     - Justificado por
     - Influido por
     - Satisfecho por (UC)
     - Estado
   * - BReq-01
     - ehangor preserva el trabajo encolado ante cierres, fallos y condiciones externas, y lo retoma sin intervención
     - Criterios de aceptación de UC-06, UC-11 y UC-17; SUP-R01, SUP-R06, SUP-R07, SUP-R09
     - OBJ-01
     - BR-04, BR-09, BR-19, BR-23, BR-41
     - UC-06, UC-11, UC-17, UC-22, UC-23, UC-26
     - Candidato
   * - BReq-02
     - ehangor administra obtenciones individuales, por lotes y desatendidas mediante una cola persistente
     - Criterios de aceptación de UC-02 a UC-05, UC-07 a UC-10 y UC-14; SUP-R03, SUP-R05
     - OBJ-01
     - BR-13, BR-14, BR-15, BR-16, BR-17, BR-33, BR-46
     - UC-02, UC-03, UC-04, UC-05, UC-07, UC-08, UC-09, UC-10, UC-14, UC-15, UC-21, UC-24, UC-25, UC-28, UC-29, UC-30, UC-31
     - Candidato
   * - BReq-03
     - ehangor se instala, se verifica y se mantiene de forma reproducible, sin configurar herramientas a mano
     - Criterios de aceptación de UC-01; SUP-U03 (cuatro comandos como máximo)
     - OBJ-02
     - BR-44, BR-51
     - UC-01, UC-16, UC-18, UC-20, UC-27, UC-32
     - Candidato
   * - BReq-04
     - Todas las interfaces y plataformas usan un mismo motor, con los mismos contratos y reglas
     - SUP-S05 (vigente), SUP-S06, SUP-C09, SUP-I01; reglas de arquitectura de import-linter
     - OBJ-03
     - —
     - Todos los UC (un único modelo, ADR-0032)
     - Candidato
   * - BReq-05
     - El acceso comercial se separa del núcleo multimedia y nunca altera ni borra el trabajo del User
     - BR-54 (preservación)
     - OBJ-04
     - BR-54
     - UC-41 (candidato)
     - Candidato
   * - BReq-06
     - ehangor procesa y organiza los resultados obtenidos (transcribir, traducir, resumir, subtitular, generar voz, doblar, colecciones)
     - Pendiente: D-28
     - OBJ-05
     - BR-55
     - UC-33 a UC-40; candidatos UC-42, UC-43
     - Candidato
   * - BReq-07
     - ehangor protege las credenciales y la privacidad del User
     - SUP-SEC01 a SUP-SEC07, SUP-D01 a SUP-D03
     - OBJ-01
     - BR-12, BR-34, BR-35, BR-49
     - UC-19, UC-20
     - Candidato

2. Relaciones
-------------

- **JUSTIFIES:** cada BReq tiene un objetivo candidato que lo justifica (:doc:`objetivos de negocio </business/business-objectives>`).
- **INFLUENCES:** las reglas de la columna «Influido por» condicionan lo que el BReq puede pretender; no se derivan de él ni él de ellas.
- **SATISFIES:** cada caso de uso de la columna «Satisfecho por» contribuye al BReq; un caso de uso puede contribuir a varios (por ejemplo, UC-23 a BReq-01 y a la portabilidad).
- **GENERATES:** los BReq no generaron casos de uso nuevos en esta instrucción: todos los comportamientos que satisfacen ya estaban aceptados o eran candidatos.

3. Cobertura
------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Comprobación
     - Resultado
   * - UC aceptados (38) con al menos un BReq
     - 38
   * - UC candidatos (3) con al menos un BReq
     - 3 (UC-41 con BReq-05; UC-42 y UC-43 con BReq-06)
   * - BReq sin caso de uso
     - Ninguno
   * - BReq con medida definida
     - BReq-01 a BReq-05 y BReq-07, por los criterios de aceptación y los SUP citados; BReq-06 pendiente

Cada UC aceptado figura por número en al menos un BReq específico (BReq-01, BReq-02, BReq-03, BReq-06 o BReq-07), además de BReq-04, que se aplica a todos. La matriz completa está en la :ref:`trazabilidad, §3 <requirements-traceability-3-matriz-descendente>`.

.. _requirements-business-requirements-4-reconciliacion-1-4-0:

4. Reconciliación con la visión 2.0 (instrucción ehangor 1.4.0)
---------------------------------------------------------------

Cada BReq se lee con el :ref:`contrato del requisito de negocio <knowledge-base-methodology-work-product-model-10-contratos-individuales-como-leerlos>` (modelo de productos, §14.3) y con los once elementos que pide la 1.4.0 (§105). Las fuentes son la :doc:`visión 2.0 </product/vision>` (§1, §7 estado futuro, §8 alcance, §12 criterios), las :ref:`necesidades <business-stakeholders-and-needs-4-necesidades>` y su :ref:`tabla de relaciones <business-stakeholders-and-needs-6-relaciones>`, los :doc:`objetivos </business/business-objectives>` y la :ref:`propuesta de valor <business-business-model-and-case-2-modelo-de-negocio>`. El diagnóstico (§104) dice si el enunciado es un requisito de negocio o si se confunde con un objetivo, una funcionalidad, una regla, una tarea, una solución técnica o un criterio aislado. **Nada de esta sección cambia el §1**: los enunciados alternativos son propuestas para el Responsable.

4.1 Aplicación del contrato
~~~~~~~~~~~~~~~~~~~~~~~~~~~

**BReq-01** (preservar y retomar el trabajo)

- **Necesidad:** NEED-02 (observada) y, en parte, NEED-01.
- **Justificación:** campaña T42 (8 jobs ``FAILED`` por red; bloqueo del sitio); R-20, R-21, R-25; visión, §2 (impacto observado).
- **Objetivo:** OBJ-01. **Interesados:** SH-01 (perfiles P-A, P-B).
- **Resultado esperado:** visión, §7: «las condiciones externas detienen el trabajo y lo retoman sin pérdida».
- **Restricciones:** BR-04, BR-09, BR-19, BR-23, BR-41 (influyen); visión, principio 3.
- **Autoridad y estado:** este catálogo; candidato.
- **Criterios de aceptación:** los de UC-06, UC-11 y UC-17 y los SUP citados; criterio vigente de la visión («cerrar a mitad de una obtención y volver a ejecutar continúa»); criterio propuesto «trabajo perdido o repetido», sin línea base.
- **Relaciones:** ``JUSTIFIES`` ← OBJ-01, NEED-02; ``SATISFIES`` ← UC-06, UC-11, UC-17, UC-22, UC-23, UC-26 y capacidades C05, C07, C12.
- **Evidencia:** observada en una campaña del predecesor, en un equipo; ninguna en ehangor en Windows.
- **Diagnóstico:** requisito de negocio. La relación con UC-22 (exportar e importar) es débil: la portabilidad no es preservación ante fallos (inferencia).

**BReq-02** (obtenciones individuales, por lotes y desatendidas)

- **Necesidad:** NEED-01 (declarada y observada). **Justificación:** visión 1.0 y T42; flujos básicos de UC-02 a UC-04 implementados.
- **Objetivo:** OBJ-01. **Interesados:** SH-01 (P-A).
- **Resultado esperado:** «el contenido pedido termina obtenido o con una causa comprensible, sin vigilancia» (NEED-01).
- **Restricciones:** BR-13 a BR-17, BR-33, BR-46.
- **Autoridad y estado:** este catálogo; candidato.
- **Criterios de aceptación:** los de 9 UC y SUP-R03, SUP-R05; criterio vigente de la visión sobre playlists grandes (depende de R-06).
- **Relaciones:** ``JUSTIFIES`` ← OBJ-01, NEED-01; ``SATISFIES`` ← 17 UC y capacidades C01, C02, C03, C04, C09, C14.
- **Evidencia:** pruebas de ``main`` en Linux para UC-02 a UC-10.
- **Diagnóstico:** **mezcla necesidad y solución**: «mediante una cola persistente» es el medio (el contrato del objetivo, §11.1, campo 22, ya lo usa como contraejemplo por ligarse a su vehículo). Además agrupa resultados distintos (obtener, administrar resultados, avisos, suscripciones, modificar, programar): el criterio de calidad «un solo resultado de negocio por BReq» no se cumple. La capacidad C09 (recursos) lo satisface según el modelo de capacidades, pero la tabla de necesidades la asocia a NEED-07 y BReq-07.
- **Propuesta:** enunciado sin la solución, por ejemplo «ehangor obtiene el contenido pedido, individual, por lotes o desatendido, y cuando no puede informa de una causa comprensible»; revisar con el agente ``business`` si las suscripciones (UC-30, UC-31) y la administración de resultados (UC-25) deben satisfacer otro BReq. Aclaración de la misma responsabilidad: mismo identificador.

**BReq-03** (instalación, verificación y mantenimiento reproducibles)

- **Necesidad:** NEED-03 (declarada; no comprobada en Windows para ehangor) y, para el mantenimiento de dependencias, NEED-10.
- **Justificación:** visión, criterio vigente de instalación; ADR-0038. **Objetivo:** OBJ-02. **Interesados:** SH-01, SH-03.
- **Resultado esperado:** «entorno listo y verificado siguiendo solo la guía de instalación» (NEED-03).
- **Restricciones:** BR-44, BR-51; SUP-U03.
- **Autoridad y estado:** este catálogo; candidato.
- **Criterios de aceptación:** los de UC-01; SUP-U03 (valor del SUP, no de este BReq).
- **Relaciones:** ``JUSTIFIES`` ← OBJ-02, NEED-03; ``SATISFIES`` ← UC-01, UC-16, UC-18, UC-20, UC-27, UC-32 y capacidades C06, C11, C13, C15.
- **Evidencia:** pruebas de UC-01 en Linux; campaña de Windows de ehangor no iniciada.
- **Diagnóstico:** requisito de negocio. UC-18 (perfiles de descarga) y UC-20 (configuración) configuran el producto, no «herramientas a mano»: su relación con este BReq es débil (inferencia).

**BReq-04** (un mismo motor para todas las interfaces y plataformas)

- **Necesidad:** NEED-08 (usar el producto en el contexto que se tenga) y NEED-10 (evolucionar sin duplicar reglas).
- **Justificación:** ADR-0032. **Objetivo:** OBJ-03. **Interesados:** SH-01, SH-02, SH-03.
- **Resultado esperado:** visión, §7: «capacidades esenciales en escritorio y móvil».
- **Restricciones:** SUP-S05, SUP-S06, SUP-C09, SUP-I01. **Autoridad y estado:** este catálogo; candidato.
- **Criterios de aceptación:** SUP y reglas de ``import-linter``: medidas técnicas, no de negocio.
- **Relaciones:** ``JUSTIFIES`` ← OBJ-03, NEED-08, NEED-10; ``SATISFIES`` ← «todos los UC» (texto) y capacidad C10. La matriz descendente no lo asocia a ningún UC, porque la fila no cita identificadores (hecho: columna BReq del :ref:`§3 de la trazabilidad <requirements-traceability-3-matriz-descendente>`).
- **Evidencia:** arquitectura vigente; ninguna interfaz distinta de la línea de comandos existe.
- **Diagnóstico:** **solución técnica**: «un mismo motor, con los mismos contratos» es la decisión de ADR-0032, no lo que el negocio necesita. La necesidad es disponer de las capacidades esenciales en cada contexto (NEED-08) y no duplicar reglas al evolucionar (NEED-10).
- **Propuesta:** enunciado centrado en la necesidad («el Usuario dispone de las capacidades esenciales de ehangor en cada contexto de uso previsto, con el mismo comportamiento») y el motor único como restricción (SUP-S05, SUP-S06, ADR-0032); medida de negocio pendiente de D-27. Aclaración: mismo identificador.

**BReq-05** (separación del acceso comercial)

- **Necesidad:** NEED-09 (declarada). **Justificación:** modelo comercial aprobado (2.7.0). **Objetivo:** OBJ-04.
- **Interesados:** SH-02 (decide), SH-01 (afectado), SH-05 y SH-08 (condicionan).
- **Resultado esperado:** visión, §7: «un acceso comercial que nunca altera sus datos».
- **Restricciones:** BR-54; D-25 a D-27 pendientes. **Autoridad y estado:** este catálogo; candidato.
- **Criterios de aceptación:** «BR-54 (preservación)»: la medida es una regla.
- **Relaciones:** ``JUSTIFIES`` ← OBJ-04, NEED-09; ``SATISFIES`` ← UC-41 (candidato) y C18.
- **Evidencia:** decisión del Responsable; nada implementado.
- **Diagnóstico:** **se confunde con una regla de negocio y con una solución técnica**: «nunca altera ni borra el trabajo» repite BR-54 (preservación), y «se separa del núcleo multimedia» es ADR-0036. El contrato del BReq (§14.3, campo 22) ya trata BR-54 como lo que influye en este BReq, no como el BReq. Lo que el negocio necesita es sostenerse con el modelo aprobado sin comprometer los datos (NEED-09).
- **Propuesta:** «ehangor se sostiene con el modelo comercial aprobado sin comprometer los datos ni el trabajo del Usuario», con BR-54 como regla que influye y medida pendiente de D-25 y D-26. Aclaración: mismo identificador.

**BReq-06** (procesar y organizar los resultados)

- **Necesidad:** NEED-04 (organizar; necesidad de usuario: hipótesis), NEED-05 (información derivada; demanda: hipótesis) y NEED-06 (declarada por el Responsable; demanda: hipótesis).
- **Justificación:** objetivos UC-33 a UC-40 aceptados (2.7.0); propuesta de valor (horizonte futuro); dirección autorizada (1.4.0, §26). **Objetivo:** OBJ-05.
- **Interesados:** SH-01 (P-C, P-D). **Resultado esperado:** visión, §7: localizar, relacionar y reutilizar; información derivada eligiendo dónde se procesa.
- **Restricciones:** BR-55; D-28; visión, §9 (no imponer un modelo de organización). **Autoridad y estado:** este catálogo; candidato.
- **Criterios de aceptación:** pendientes (D-28).
- **Relaciones:** ``JUSTIFIES`` ← OBJ-05, NEED-04, NEED-05, NEED-06; ``SATISFIES`` ← UC-33 a UC-40, UC-42, UC-43 y C16, C17.
- **Evidencia:** decisiones de aceptación; ninguna evidencia de demanda de usuarios.
- **Diagnóstico:** **se confunde con funcionalidades**: enumera casos de uso (transcribir, traducir…) en lugar de la necesidad. Reúne dos necesidades distintas (organizar y obtener información derivada). Y **contradice la visión 2.0, §9**: nombra las «colecciones» como forma de organizar, cuando la visión no impone ningún modelo de organización y deja la elección al análisis del dominio.
- **Propuesta:** dividirlo en dos resultados de negocio, uno para NEED-05 (información derivada con su procedencia) y otro para NEED-04 (localizar, relacionar y reutilizar lo obtenido sin imponer una forma de organización). Una división cambia la identidad del BReq (contrato §14.3, campo 18): decisión del Responsable; esta instrucción no crea ningún BReq.

**BReq-07** (credenciales y privacidad)

- **Necesidad:** NEED-11 (credenciales; declarada) y, en su parte de privacidad, NEED-07.
- **Justificación:** restricción del Responsable (2026-11-26); D-1, D-7, D-21. **Objetivo:** OBJ-01 según este catálogo.
- **Interesados:** SH-01; SH-07 en la parte de controles de los sitios. **Resultado esperado:** «credenciales protegidas» (NEED-11).
- **Restricciones:** BR-12, BR-34, BR-35, BR-49. **Autoridad y estado:** este catálogo; candidato.
- **Criterios de aceptación:** SUP-SEC01 a SUP-SEC07, SUP-D01 a SUP-D03.
- **Relaciones:** ``JUSTIFIES`` ← OBJ-01, NEED-11, NEED-07; ``SATISFIES`` ← UC-19, UC-20 y C08.
- **Evidencia:** decisiones; nada implementado de credenciales.
- **Diagnóstico:** requisito de negocio con dos inconsistencias: (a) **objetivo:** este catálogo lo justifica con OBJ-01 (obtención fiable y desatendida), que no trata de credenciales ni privacidad, y la tabla de necesidades asocia NEED-07 a OBJ-05; (b) **alcance:** NEED-07 pide además controlar los recursos propios y trabajar sin servicios innecesarios, y NEED-11 pide respetar los controles de los sitios: ninguna de las dos partes está en este BReq ni en otro.
- **Propuesta:** revisar el objetivo que lo justifica con el agente ``business``; las partes no cubiertas se registran como candidatos en el §4.3.

4.2 Resumen del diagnóstico
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Requisito
     - Diagnóstico (§104)
     - Contrato (§105) incompleto en
     - Tratamiento de identidad
   * - BReq-01 (§4.1)
     - Requisito de negocio
     - Criterio de negocio sin línea base
     - Sin cambio
   * - BReq-02 (§4.1)
     - Mezcla necesidad y solución; varios resultados
     - Un solo resultado por BReq
     - Aclaración: mismo identificador
   * - BReq-03 (§4.1)
     - Requisito de negocio
     - Evidencia en Windows
     - Sin cambio
   * - BReq-04 (§4.1)
     - Solución técnica
     - Criterio de negocio; relación con UC no declarada por identificador
     - Aclaración: mismo identificador
   * - BReq-05 (§4.1)
     - Regla de negocio y solución técnica
     - Criterio (la medida es una regla); depende de D-25 a D-27
     - Aclaración: mismo identificador
   * - BReq-06 (§4.1)
     - Funcionalidades; dos necesidades; contradice la visión, §9
     - Criterio pendiente (D-28); evidencia de demanda
     - División: decisión del Responsable
   * - BReq-07 (§4.1)
     - Requisito de negocio; objetivo incoherente; alcance parcial
     - Objetivo
     - Sin cambio de identidad

Ningún BReq es una tarea de implementación ni un criterio de aceptación aislado. Los siete siguen **candidatos**: ser elaborados y verificados no los aprueba.

.. _requirements-business-requirements-43-candidatos:

4.3 Necesidades sin requisito de negocio
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

No se crea ningún BReq: se registran como **propuestas de candidato** para que el Responsable decida.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Necesidad no cubierta
     - Por qué no la cubre un BReq existente
     - Propuesta
     - Dependencia
   * - NEED-07: controlar los recursos propios y dónde se procesa, y trabajar sin servicios innecesarios
     - BReq-07 solo cubre la privacidad
     - Candidato «el Usuario decide dónde se procesa su contenido y cuántos recursos usa»
     - D-28; hipótesis U-04
   * - NEED-11: respetar los controles de los sitios
     - BReq-07 solo cubre las credenciales; la parte de los sitios es una restricción del Responsable (contrato de la necesidad, §12.2, campo 22) y la aplican BR-02, BR-03, BR-12 y BR-41
     - No crear BReq: tratarla como restricción; proponer al coordinador separar en NEED-11 la necesidad (credenciales) de la restricción (controles)
     - Ninguna
   * - NEED-04 (separada de NEED-05)
     - BReq-06 la mezcla con NEED-05 y nombra colecciones
     - Candidato resultante de dividir BReq-06 (§4.1)
     - Validación de NEED-04; modelo conceptual
   * - Automatización (perfil P-E, SUP-I01, BR-48)
     - No existe una necesidad ``NEED`` de automatización; BReq-04 la absorbe como «todas las interfaces»
     - Proponer al coordinador evaluar una necesidad de automatización antes de cualquier BReq
     - Evidencia de usuarios (hipótesis)

4.4 Relación con la propuesta de valor y el estado futuro
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento (visión 2.0, §7; propuesta de valor)
     - BReq
     - Observación
   * - Obtener sin vigilancia
     - BReq-02
     - Enunciado ligado a la cola (§4.1)
   * - Las condiciones externas detienen y retoman el trabajo sin pérdida
     - BReq-01
     - —
   * - Listo sin configurar herramientas
     - BReq-03
     - —
   * - Localizar, relacionar y reutilizar lo obtenido
     - BReq-06
     - Mezclado con el procesamiento; nombra colecciones
   * - Información derivada eligiendo dónde se procesa
     - BReq-06 (información derivada)
     - «Dónde se procesa» sin BReq (§4.3)
   * - Capacidades esenciales en escritorio y móvil
     - BReq-04
     - Enunciado como solución (§4.1)
   * - Acceso comercial que nunca altera los datos
     - BReq-05
     - Enunciado como regla (§4.1)
   * - Propuesta de valor: «persistente y recuperable»
     - BReq-01, BReq-02
     - —
