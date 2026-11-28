.. _analysis-capabilities:

=====================
Modelo de capacidades
=====================

:Responsabilidad: organizar lo que ehangor debe ser capaz de hacer por objetivo funcional, independientemente de cómo se implemente.
:Estado: consolidado en la instrucción ehangor 1.0.0 (§41). Las capacidades C01 a C13 son las necesidades de la :ref:`visión, §4 <product-vision-4-capacidades-del-producto>`, con sus casos de uso; C14 a C18 agrupan las ampliaciones aceptadas en las instrucciones 2.6.0 y 2.7.0 y el candidato comercial. No se añadió ninguna capacidad sin caso de uso o SUP de origen.

1. Catálogo
-----------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Capacidad
     - Casos de uso
     - SUP principales
     - Requisito de negocio
     - Implementación en la línea base
     - Horizonte
   * - C01
     - Obtención multimedia
     - UC-02, UC-03, UC-04, UC-15
     - SUP-R05, SUP-M01
     - BReq-02
     - UC-02, UC-03 y UC-04 implementados con flujos pendientes; UC-15 sin implementar
     - H1
   * - C02
     - Información complementaria
     - UC-24; UC-02 A7, UC-03 A16
     - —
     - BReq-02
     - Sin implementar
     - H1
   * - C03
     - Administración de trabajos
     - UC-05, UC-07, UC-08, UC-09, UC-10
     - SUP-F02
     - BReq-02
     - Implementados, con flujos pendientes
     - H1
   * - C04
     - Administración de resultados
     - UC-25
     - SUP-SEC06
     - BReq-02
     - Sin implementar
     - H1
   * - C05
     - Recuperación e integridad
     - UC-06, UC-26, UC-23
     - SUP-R01, SUP-R10, SUP-R12
     - BReq-01
     - UC-06 implementado; UC-23 y UC-26 sin implementar
     - H1
   * - C06
     - Configuración
     - UC-20, UC-18
     - SUP-F03
     - BReq-03
     - Configuración por precedencia implementada (SUP-F03); UC-18 y UC-20 sin implementar
     - H1
   * - C07
     - Operación desatendida
     - UC-11, UC-17, UC-14, UC-21, UC-28
     - SUP-R06, SUP-R07, SUP-R09, SUP-U04
     - BReq-01
     - Sin implementar
     - H1
   * - C08
     - Acceso autorizado
     - UC-19
     - SUP-SEC01, SUP-SEC03, SUP-SEC04
     - BReq-07
     - Sin implementar; condicionado a D-1 y D-7
     - H1
   * - C09
     - Administración de recursos
     - —
     - SUP-P01 a SUP-P09
     - BReq-02
     - SUP-P01 a SUP-P03 vigentes; el resto pendiente
     - H1
   * - C10
     - Automatización e interoperabilidad
     - — (canal de los UC del User)
     - SUP-I01 a SUP-I06
     - BReq-04
     - Sin implementar
     - H1
   * - C11
     - Diagnóstico
     - UC-01, UC-16
     - SUP-O02, SUP-O03
     - BReq-03
     - UC-01 implementado; UC-16 sin implementar
     - H1
   * - C12
     - Portabilidad de la información
     - UC-22, UC-23, UC-20 A5
     - SUP-I02, SUP-SEC05
     - BReq-01
     - Sin implementar
     - H1
   * - C13
     - Dependencias
     - UC-01, UC-27
     - SUP-S01, SUP-C03
     - BReq-03
     - Localización y verificación de ffmpeg implementadas; obtención reproducible (ADR-0038); UC-27 sin implementar
     - H1
   * - C14
     - Modificación y suscripciones
     - UC-29, UC-30, UC-31
     - —
     - BReq-02
     - Sin implementar
     - H1 (U13, U14)
   * - C15
     - Actualización de la aplicación
     - UC-32
     - SUP-C10, SUP-C12
     - BReq-03
     - Sin implementar
     - H1 (U16)
   * - C16
     - Procesamiento
     - UC-33 a UC-39; candidatos UC-42, UC-43
     - SUP-P10 (propuesto)
     - BReq-06
     - Sin implementar
     - H5, H6
   * - C17
     - Organización
     - UC-40
     - —
     - BReq-06
     - Sin implementar
     - H7
   * - C18
     - Acceso comercial
     - UC-41 (candidato)
     - —
     - BReq-05
     - Sin implementar
     - H9

2. Capacidades transversales
----------------------------

Privacidad (BR-49, SUP-D01 a SUP-D03) y seguridad (SUP-SEC01 a SUP-SEC07) no son capacidades con un objetivo propio del User: restringen a todas. Se tratan como requisitos suplementarios (:ref:`clasificación <requirements-requirements-classification-3-requisitos-suplementarios>`) y como BReq-07.

3. Relación con la arquitectura
-------------------------------

Las capacidades no son paquetes de código. La correspondencia entre capacidades y componentes del motor está en la :ref:`realización de los casos de uso <architecture-03-target-architecture-and-evolution-12-realizacion-de-los-26-casos-de-uso>`; la arquitectura futura debe surgir de estas capacidades cualificadas, no de una estructura de carpetas elegida antes.
