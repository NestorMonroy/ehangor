.. _requirements-business-requirements:

=====================
Requisitos de negocio
=====================

:Responsabilidad: catálogo canónico de los requisitos de negocio (BReq): por qué existe ehangor y qué debe lograr, de forma medible, en el nivel 2 de la :ref:`jerarquía <knowledge-base-foundations-requirements-hierarchy-2-niveles>`.
:Estado: todos **candidatos**, identificados en la instrucción ehangor 1.0.0 (§29) a partir de la visión, la necesidad del análisis, el caso de negocio y las decisiones de arquitectura aceptadas. **Requieren la aprobación del Responsable.** No cambian el alcance aceptado: cada uno remite a casos de uso que ya existen.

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
