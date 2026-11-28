.. _requirements-traceability:

============
Trazabilidad
============

:Responsabilidad: navegar de las necesidades a la evidencia y de la evidencia a las necesidades; registrar la completitud del análisis y las solicitudes y hallazgos de la transición.
:Estado: establecida en la instrucción ehangor 1.0.0 (§35, §54 a §57). La matriz descendente del §3 se **genera** desde las relaciones canónicas (catálogo de BReq, modelo de procesos, modelo de capacidades y especificaciones) con ``uv run python -m tools.requirements.check_requirements_model --write``, y la verificación ``requirements`` falla si un caso de uso no tiene BReq, proceso o capacidad, o si la matriz no coincide.
:Fundamento: :doc:`relaciones semánticas </knowledge-base/traceability/semantic-relations>`.

1. Relaciones
-------------

Las once relaciones (INFLUENCES, CONSTRAINS, JUSTIFIES, GENERATES, DERIVES_FROM, SATISFIES, REALIZES, VERIFIES, EVIDENCES, DEPENDS_ON, SUPERSEDES) y su verificación están en la base de conocimiento. Este documento no repite el contenido de los artefactos: los enlaza por identificador.

.. _requirements-traceability-2-navegacion-bidireccional:

2. Navegación bidireccional
---------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Autoridad
     - Hacia arriba
     - Hacia abajo
   * - Objetivo (``OBJ-NN``)
     - :doc:`Objetivos de negocio </business/business-objectives>`
     - —
     - JUSTIFIES → BReq
   * - Requisito de negocio (``BReq-NN``)
     - :doc:`Requisitos de negocio </requirements/business-requirements>`
     - ← JUSTIFIES objetivo; ← INFLUENCES BR
     - ← SATISFIES UC
   * - Regla (``BR-NN``)
     - :doc:`Reglas de negocio </requirements/business-rules>`, :doc:`clasificación </requirements/requirements-classification>`
     - INFLUENCES → BReq
     - CONSTRAINS → UC, flujo; GENERATES → flujo (desencadenadores)
   * - Actor
     - :doc:`Actores </analysis/actors>`
     - Proceso
     - Inicia o participa en UC
   * - Proceso (``P<n>``)
     - :doc:`Procesos </analysis/processes>`
     - Objetivo
     - Actividades → UC
   * - Capacidad (``C<nn>``)
     - :doc:`Capacidades </analysis/capabilities>`
     - SATISFIES → BReq
     - Agrupa UC y SUP
   * - Concepto
     - :doc:`Vocabulario </architecture/00-vocabulary>`, :doc:`modelo conceptual </analysis/domain-model>`
     - Reglas de tipo hecho
     - Términos de UC y FR
   * - Caso de uso (``UC-NN``)
     - :doc:`Modelo </requirements/use-case-model>` y especificaciones
     - SATISFIES → BReq
     - Flujos; DERIVES_FROM ← FR
   * - Flujo (``UC-NN A<n>``, ``E<n>``)
     - Especificación del UC
     - UC
     - Estado de implementación; unidad de E3
   * - Requisito funcional (``FR-NN.S``)
     - :doc:`Requisitos funcionales </requirements/functional-requirements>`
     - DERIVES_FROM → paso de UC
     - REALIZES ← código
   * - Suplementario y RNF (``SUP-XNN``)
     - :doc:`Especificación complementaria </requirements/supplementary-specification>`
     - —
     - CONSTRAINS → UC, FR
   * - Criterio de aceptación
     - Especificación del UC
     - UC
     - VERIFIES ← prueba
   * - Decisión (``D-NN``)
     - :ref:`Análisis, §9 <requirements-requirements-analysis-9-decisiones>`, :doc:`gobierno </project-management/governance>`
     - —
     - CONSTRAINS → reglas y flujos
   * - Riesgo (``R-NN``)
     - :doc:`Lista de riesgos </project-management/risk-list>`
     - —
     - Flujos, defectos
   * - ADR
     - :doc:`Decisiones de arquitectura </architecture/decisions/index>`
     - Drivers
     - REALIZES ← diseño; SUPERSEDES
   * - Realización
     - :ref:`Diseño, Parte 3, §12 <architecture-03-target-architecture-and-evolution-12-realizacion-de-los-26-casos-de-uso>`
     - UC
     - Componentes
   * - Prueba
     - ``tests/``
     - VERIFIES → flujo, criterio
     - —
   * - Evidencia
     - :doc:`Experimentos </quality/index>`, :doc:`T42 </project-management/t42-results>`, :doc:`equivalencia </project-management/succession/test-equivalence>`
     - EVIDENCES → decisión, flujo, riesgo
     - —

.. _requirements-traceability-3-matriz-descendente:

3. Matriz descendente
---------------------

Objetivo → BReq → proceso y capacidad → caso de uso → flujos → FR → criterios. Columnas BReq, Procesos y Capacidades: las filas de esos catálogos que citan el caso de uso. Generada; no se edita a mano.

.. traceability-matrix:start

.. list-table::
   :header-rows: 1
   :widths: auto

   * - UC
     - Definición
     - BReq
     - Procesos
     - Capacidades
     - Alternativos
     - Excepciones
     - FR
     - Criterios
     - Flujo básico
     - Verificación
   * - UC-01
     - aceptado
     - BReq-03
     - P4
     - C11, C13
     - 11
     - 0
     - 5
     - 3
     - implementado
     - prueba en desarrollo
   * - UC-02
     - aceptado
     - BReq-02
     - P1
     - C01, C02
     - 18
     - 1
     - 4
     - 3
     - implementado
     - prueba en desarrollo
   * - UC-03
     - aceptado
     - BReq-02
     - P1
     - C01, C02
     - 19
     - 2
     - 11
     - 4
     - implementado
     - prueba en desarrollo
   * - UC-04
     - aceptado
     - BReq-02
     - P1
     - C01
     - 8
     - 0
     - 5
     - 3
     - implementado
     - prueba en desarrollo
   * - UC-05
     - aceptado
     - BReq-02
     - P2
     - C03
     - 10
     - 3
     - 3
     - 4
     - implementado
     - prueba en desarrollo
   * - UC-06
     - aceptado
     - BReq-01
     - P3
     - C05
     - 12
     - 0
     - 4
     - 4
     - implementado
     - prueba en desarrollo
   * - UC-07
     - aceptado
     - BReq-02
     - P2
     - C03
     - 8
     - 3
     - 2
     - 3
     - implementado
     - prueba en desarrollo
   * - UC-08
     - aceptado
     - BReq-02
     - P2
     - C03
     - 6
     - 3
     - 2
     - 2
     - implementado
     - prueba en desarrollo
   * - UC-09
     - aceptado
     - BReq-02
     - P2
     - C03
     - 6
     - 2
     - 2
     - 2
     - implementado
     - prueba en desarrollo
   * - UC-10
     - aceptado
     - BReq-02
     - P2
     - C03
     - 7
     - 2
     - 5
     - 3
     - implementado
     - prueba en desarrollo
   * - UC-11
     - aceptado
     - BReq-01
     - P3
     - C07
     - 9
     - 4
     - 4
     - 5
     - pendiente
     - sin evidencia
   * - UC-14
     - aceptado
     - BReq-02
     - P2
     - C07
     - 9
     - 2
     - 2
     - 4
     - pendiente
     - sin evidencia
   * - UC-15
     - aceptado
     - BReq-02
     - P1
     - C01
     - 6
     - 3
     - 4
     - 3
     - pendiente
     - sin evidencia
   * - UC-16
     - aceptado
     - BReq-03
     - P4
     - C11
     - 2
     - 1
     - 4
     - 3
     - pendiente
     - sin evidencia
   * - UC-17
     - aceptado
     - BReq-01
     - P3
     - C07
     - 10
     - 2
     - 1
     - 5
     - pendiente
     - sin evidencia
   * - UC-18
     - aceptado
     - BReq-03
     - P4
     - C06
     - 10
     - 3
     - 2
     - 3
     - pendiente
     - sin evidencia
   * - UC-19
     - aceptado
     - BReq-07
     - P4
     - C08
     - 11
     - 3
     - 4
     - 4
     - pendiente
     - sin evidencia
   * - UC-20
     - aceptado
     - BReq-03, BReq-07
     - P4
     - C06, C12
     - 10
     - 2
     - 2
     - 3
     - pendiente
     - sin evidencia
   * - UC-21
     - aceptado
     - BReq-02
     - P2
     - C07
     - 10
     - 2
     - 1
     - 3
     - pendiente
     - sin evidencia
   * - UC-22
     - aceptado
     - BReq-01
     - P3
     - C12
     - 6
     - 3
     - 5
     - 4
     - pendiente
     - sin evidencia
   * - UC-23
     - aceptado
     - BReq-01
     - P3
     - C05, C12
     - 3
     - 3
     - 2
     - 3
     - pendiente
     - sin evidencia
   * - UC-24
     - aceptado
     - BReq-02
     - P1
     - C02
     - 8
     - 2
     - 3
     - 3
     - pendiente
     - sin evidencia
   * - UC-25
     - aceptado
     - BReq-02
     - P1
     - C04
     - 10
     - 4
     - 2
     - 3
     - pendiente
     - sin evidencia
   * - UC-26
     - aceptado
     - BReq-01
     - P1
     - C05
     - 4
     - 2
     - 2
     - 3
     - pendiente
     - sin evidencia
   * - UC-27
     - aceptado
     - BReq-03
     - P4
     - C13
     - 5
     - 2
     - 1
     - 3
     - pendiente
     - sin evidencia
   * - UC-28
     - aceptado
     - BReq-02
     - P2
     - C07
     - 4
     - 1
     - 2
     - 2
     - pendiente
     - sin evidencia
   * - UC-29
     - aceptado
     - BReq-02
     - P2
     - C14
     - 6
     - 2
     - 4
     - 5
     - pendiente
     - sin evidencia
   * - UC-30
     - aceptado
     - BReq-02
     - P2
     - C14
     - 8
     - 3
     - 3
     - 4
     - pendiente
     - sin evidencia
   * - UC-31
     - aceptado
     - BReq-02
     - P2
     - C14
     - 7
     - 2
     - 5
     - 4
     - pendiente
     - sin evidencia
   * - UC-32
     - aceptado
     - BReq-03
     - P4
     - C15
     - 5
     - 3
     - 2
     - 3
     - pendiente
     - sin evidencia
   * - UC-33
     - aceptado
     - BReq-06
     - P5
     - C16
     - 9
     - 3
     - 5
     - 5
     - pendiente
     - sin evidencia
   * - UC-34
     - aceptado
     - BReq-06
     - P5
     - C16
     - 7
     - 2
     - 4
     - 4
     - pendiente
     - sin evidencia
   * - UC-35
     - aceptado
     - BReq-06
     - P5
     - C16
     - 5
     - 1
     - 4
     - 3
     - pendiente
     - sin evidencia
   * - UC-36
     - aceptado
     - BReq-06
     - P5
     - C16
     - 7
     - 2
     - 4
     - 4
     - pendiente
     - sin evidencia
   * - UC-37
     - aceptado
     - BReq-06
     - P5
     - C16
     - 5
     - 2
     - 4
     - 3
     - pendiente
     - sin evidencia
   * - UC-38
     - aceptado
     - BReq-06
     - P5
     - C16
     - 7
     - 2
     - 5
     - 4
     - pendiente
     - sin evidencia
   * - UC-39
     - aceptado
     - BReq-06
     - P5
     - C16
     - 8
     - 4
     - 4
     - 4
     - pendiente
     - sin evidencia
   * - UC-40
     - aceptado
     - BReq-06
     - P5
     - C17
     - 6
     - 1
     - 1
     - 3
     - pendiente
     - sin evidencia
   * - UC-41
     - candidato
     - BReq-05
     - P6
     - C18
     - 4
     - 2
     - 2
     - 3
     - pendiente
     - sin evidencia
   * - UC-42
     - candidato
     - BReq-06
     - P5
     - C16
     - 2
     - 1
     - 1
     - 2
     - pendiente
     - sin evidencia
   * - UC-43
     - candidato
     - BReq-06
     - P5
     - C16
     - 2
     - 1
     - 1
     - 1
     - pendiente
     - sin evidencia

.. traceability-matrix:end

.. _requirements-traceability-4-analisis-ascendente:

4. Análisis ascendente
----------------------

Del código existente a las necesidades (§35): qué tenemos realmente.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Paso
     - Resultado
     - Evidencia
   * - Código existente
     - 10 paquetes y 85 módulos en el paquete ``ehangor``; 8 comandos (``enqueue``, ``run``, ``cancel``, ``retry``, ``list``, ``show``, ``purge``, ``diagnose``)
     - :doc:`Inventario del predecesor </project-management/succession/predecessor-inventory>`; ``uv run ehangor --help``
   * - Comportamiento observable
     - Cada comando corresponde a un UC implementado: UC-01 (``diagnose``), UC-02, UC-03 y UC-04 (``run``), UC-05, UC-06 (``run``), UC-07, UC-08, UC-09, UC-10
     - Especificaciones de esos UC
   * - Pruebas y evidencia
     - 665 pruebas satisfactorias en Linux el 2026-11-27 (15 deseleccionadas: 10 ``windows`` y 5 ``network``); evidencia de Windows parcial (T42)
     - :doc:`Equivalencia de pruebas </project-management/succession/test-equivalence>`
   * - Requisitos satisfechos
     - Flujos básicos de UC-01 a UC-10 implementados; 43 FR implementados de 133; 72 flujos alternativos o de excepción implementados de 396
     - §3 y :ref:`matriz de completitud <requirements-use-case-model-5-matriz-de-completitud>`
   * - Implementaciones parciales
     - 2 flujos parciales (UC-04, UC-09)
     - Matriz de completitud
   * - Defectos
     - 2 flujos con defecto: UC-03 A2 (R-28) y UC-06 A4 (R-25)
     - Idem; lista de riesgos
   * - Divergencias
     - 2 flujos divergentes en UC-03: A1 (BR-13 frente a D-16) y A15 (R-24)
     - Idem
   * - Comportamientos no trazados
     - La opción ``--version`` no está en ninguna especificación (hallazgo H-06)
     - ``ehangor --help``
   * - Pruebas sin relación identificada
     - Las pruebas no declaran el flujo que verifican: 18 de los 62 archivos de prueba citan un UC; la relación VERIFIES está en los «Escenarios de prueba» de cada UC, por escenario, no por prueba (hallazgo H-07)
     - ``grep -l "UC-[0-9][0-9]" tests``
   * - Requisitos sin evidencia
     - Los 28 UC aceptados con el flujo básico pendiente; los 318 flujos ausentes
     - Matriz de completitud
   * - Propuestas sin aprobación
     - 72 flujos propuestos; 3 UC candidatos; SUP-P10; todos los OBJ y BReq
     - Idem; catálogos

**Reconciliación:** el análisis descendente (§3) y el ascendente coinciden en el alcance implementado: no hay código sin caso de uso (salvo ``--version``) ni caso de uso implementado sin código. El alcance futuro se deriva de los requisitos aceptados, no del código.

.. _requirements-traceability-5-matriz-de-completitud-del-analisis:

5. Matriz de completitud del análisis
-------------------------------------

Cuatro dimensiones, cada una con su medida; no se resumen en un único porcentaje.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Pregunta
     - Documental
     - Del análisis
     - Funcional
     - De verificación
   * - ¿Qué necesidades están identificadas?
     - Necesidad del análisis (§1), problema de la visión, 13 necesidades de la visión (§4)
     - Agrupadas en 18 capacidades
     - —
     - —
   * - ¿Qué objetivos justifican las capacidades?
     - 5 objetivos
     - Candidatos; cada capacidad SATISFIES un BReq justificado por un objetivo
     - —
     - —
   * - ¿Qué BReq existen?
     - 7
     - Candidatos; cubren los 41 UC
     - —
     - —
   * - ¿Qué reglas afectan cada comportamiento?
     - 55 BR
     - Clasificadas (5 tipos y modalidad); 15 compuestas
     - 10 implementadas (§1 del catálogo)
     - Las vigentes, por las pruebas de sus UC
   * - ¿Qué actores intervienen?
     - 7 actores del producto
     - Con objetivos y procesos
     - —
     - —
   * - ¿Qué procesos están representados?
     - 6
     - P1 con diagrama; P5 y P6 sin actividades
     - P1 a P4 con UC implementados
     - —
   * - ¿Qué conceptos pertenecen al dominio?
     - 144 términos del vocabulario
     - 16 conceptos en el modelo conceptual; 2 ambigüedades abiertas
     - —
     - —
   * - ¿Qué casos de uso existen?
     - 43 identificadores: 38 aceptados, 3 candidatos, 2 retirados
     - Especificados con BABOK 10.47
     - 10 con el flujo básico implementado
     - 10 con pruebas automáticas
   * - ¿Qué flujos están especificados?
     - 41 básicos, 310 alternativos, 86 de excepción
     - Con estado explícito
     - 72 alternativos o de excepción implementados, 2 parciales, 2 con defecto, 2 divergentes
     - Los implementados, por pruebas en Linux
   * - ¿Qué FR han sido derivados?
     - 133
     - A nivel de paso; atomización pendiente
     - 43 implementados
     - Por las pruebas de sus UC
   * - ¿Qué RNF existen?
     - 76 SUP
     - 53 RNF, 15 restricciones de diseño, 4 funcionales transversales, 3 legales, 1 de proceso
     - Los marcados vigentes
     - Parcial
   * - ¿Qué elementos están aprobados?
     - 38 UC, 55 BR, 75 SUP, ADR aceptados
     - —
     - —
     - —
   * - ¿Qué elementos están pendientes?
     - 3 UC candidatos, SUP-P10, 72 flujos propuestos, 5 OBJ, 7 BReq, D-25 a D-28
     - 4 brechas de modelos (G-01 a G-04)
     - 28 UC con flujo básico pendiente
     - Campaña de Windows
   * - ¿Qué evidencia permite verificarlos?
     - —
     - —
     - —
     - 665 pruebas satisfactorias en Linux (2026-11-27; 640 al escribirse esta tabla); evidencia parcial de Windows (T42); no hay evidencia de Android ni iOS

.. _requirements-traceability-6-solicitudes-de-cambio-y-hallazgos:

6. Solicitudes de cambio y hallazgos
------------------------------------

Registro único de la transición y de las instrucciones posteriores. No es un segundo backlog: cada entrada termina en un mecanismo existente (catálogos, lista de riesgos, registro de decisiones, plan de E3) o queda como pendiente del Responsable. Una observación de la ejecución no se convierte por sí sola en tarea, regla ni requisito aprobado.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Tipo
     - Descripción
     - Disposición
   * - S-01
     - Solicitud de cambio
     - Instrucción operativa ehangor 1.0.0 del Responsable
     - Ejecutada en esta línea base
   * - H-01
     - Hallazgo
     - El índice de ADR del predecesor no tenía las filas de 0035 y 0036
     - Corregido (filas añadidas)
   * - H-02
     - Hallazgo
     - La visión decía «26 casos de uso aceptados» en su posicionamiento y 38 en su §4
     - Corregido: 38 aceptados, 26 en el alcance de E3
   * - H-03
     - Hallazgo
     - BR-22 está marcada de conducta (C) pero su forma es definicional
     - Pendiente del Responsable (:ref:`clasificación <requirements-requirements-classification-2-reglas-de-negocio>`)
   * - H-04
     - Hallazgo
     - 15 reglas son compuestas (BABOK 10.9 pide reglas atómicas)
     - Pendiente del Responsable; no se dividen sin su decisión
   * - H-05
     - Requisito candidato
     - 5 objetivos de negocio y 7 BReq
     - Pendientes de aprobación
   * - H-06
     - Hallazgo
     - ``--version`` no está trazada a ninguna especificación
     - Pendiente: incorporarla a UC-01 o registrarla como capacidad transversal
   * - H-07
     - Hallazgo
     - Las pruebas no declaran el flujo que verifican
     - Pendiente: decidir una convención (por ejemplo, el identificador del flujo en el docstring) antes de E3
   * - H-08
     - Cambio
     - UC-01 A1 y A2, SUP-C03, SUP-L02 y SUP-U01 revisados por ADR-0038
     - Aplicado con los mismos identificadores; el Responsable puede revisarlo
   * - H-09
     - Riesgo
     - R-08 (cuota de Git LFS) y R-09 dejan de aplicar a ehangor
     - Cerrados en ehangor; siguen en el predecesor
   * - H-10
     - Investigación
     - Adecuación comercial de la build de ffmpeg (licencias de bibliotecas, derechos sobre códecs)
     - Pendiente; registrada en el :doc:`registro de dependencias </engineering/dependency-register>`
   * - H-11
     - Trabajo pendiente
     - Brechas de modelos G-01 a G-04
     - Asociadas a las unidades U3, U5, U7 y U10 de E3
   * - H-12
     - Defecto
     - Los defectos y la divergencia existentes (R-24, R-25, R-28)
     - Sin cambios; siguen en la lista de riesgos y en U1
   * - S-02
     - Solicitud de cambio
     - Instrucción operativa ehangor 1.1.0 del Responsable (reconciliación y cualificación de fundamentos)
     - Ejecutada; informe retirado de la 1.1.0 (``git show 2a7e964:docs/source/project-management/succession/report-1-1-0.md``; :ref:`RUN-1.1.0 <project-management-execution-register-run-110>`)
   * - H-13
     - Defecto (documentación)
     - Dos afirmaciones de ausencia falsas en las investigaciones de Android 17: una muestra de LibVLCSharp declara ``WAKE_LOCK``, y vlc-android tiene una propiedad propia ``messageQueue``
     - Corregido con :doc:`búsquedas reproducibles </quality/experiments/android-17-absence-searches>`
   * - H-14
     - Defecto (verificador)
     - ``check_requirements_model.py`` terminaba con una traza (código 1) si faltaba una entrada canónica: un fallo del instrumento parecía un defecto del modelo
     - Corregido: rehúsa con código 2; 4 pruebas negativas
   * - H-15
     - Defecto (documentación)
     - El caso de desarrollo omitía la verificación ``docs`` en la descripción de ``run_checks.py`` y tres scripts en su tabla
     - Corregido en el :doc:`caso de desarrollo </engineering/development-case>`
   * - H-16
     - Hallazgo
     - SUP-C13 fija un valor externo cambiante sin fecha de comprobación ni condición de revisión junto al valor
     - Pendiente: cambio de requisito (:ref:`investigación externa, §6 <knowledge-base-methodology-external-research-6-restricciones-externas-cambiantes>`)
   * - H-17
     - Incumplimiento de la instrucción 1.0.0
     - No se habían clasificado las prácticas en obligatorias, recomendadas, opcionales, condicionadas, no aplicables y pendientes (§18)
     - Resuelto en la :ref:`integración de marcos, §6 <knowledge-base-methodology-framework-integration-6-clasificacion-de-las-practicas-100-18>`
   * - H-18
     - Incumplimiento de la instrucción 1.0.0
     - No se habían distinguido los diez productos metodológicos (§20)
     - Resuelto en el :ref:`modelo de productos, §1 <knowledge-base-methodology-work-product-model-1-productos-metodologicos>`
   * - H-19
     - Defecto (documentación)
     - La integración de marcos llamaba «mapa de flujo de valor (10.34)» a una técnica que BABOK titula «Process Analysis»; el análisis de ``kaupamex-docs`` decía que la referencia incluye el JAR de PlantUML, y no lo incluye
     - Corregidos
   * - H-20
     - Hallazgo
     - Limitaciones de los FR preliminares: en una muestra de 12, solo 2 cumplen todos los criterios
     - Pendiente: atomización (PR-05); :ref:`FR, §4 <requirements-functional-requirements-4-cualificacion-preliminar-110>`
   * - H-21
     - Defecto (verificador)
     - Un identificador definido dos veces en su catálogo (BR, SUP, UC, D) no se detectaba
     - Corregido: ``duplicate_definition_problems``, con 4 pruebas
   * - H-22
     - Hallazgo
     - ``lint-imports`` devuelve 1 cuando falta su configuración, como si hubiera un incumplimiento
     - Registrado; herramienta de terceros sin modificar (:ref:`modelo de verificación, §2 <quality-verification-model-2-contrato-de-veredictos>`)
   * - S-03
     - Solicitud de cambio
     - Instrucción operativa ehangor 1.1.1 del Responsable (cierre de brechas y cualificación)
     - Ejecutada; su cumplimiento está en la :doc:`matriz de cumplimiento </project-management/compliance-matrix>` (obligaciones ``I111-…``). No tiene informe versionado propio (:ref:`gestión de configuración, §5 <standards-configuration-management-5-registros-historicos-55-y-56>`)
   * - H-23
     - Incumplimiento de las instrucciones 1.0.0 y 1.1.0
     - La matriz de cumplimiento era de una sola instrucción, con nombre versionado, y daba estados por ámbito sin obligaciones individuales
     - Corregido: matriz persistente con obligaciones ``I<instrucción>-<sección>`` y estado de ámbito derivado y verificado; control de anulación (5 pruebas)
   * - H-24
     - Incumplimiento de la instrucción 1.1.0
     - La cobertura de ``kaupamex-docs`` no estaba medida por elemento
     - Corregido: :doc:`inventario </knowledge-base/research/kaupamex-inventory>` de 278 elementos comprobado uno a uno contra el commit; ninguno sin examinar (uno examinado en parte, con su frontera)
   * - H-25
     - Defecto (documentación)
     - La estrategia documental contaba 26 diagramas Mermaid; un recuento por bloque da 22
     - Corregido en la :ref:`estrategia documental <engineering-documentation-strategy-11-recursos-graficos-111-48>`
   * - H-26
     - Hallazgo
     - Los verificadores documentales de Thyrox añaden un ``source`` fijo a la raíz del consumidor: sirven para ``docs/source/`` y no para la raíz objetivo ``doc/``. La 1.1.0 lo había clasificado como configuración del consumidor
     - Registrado como incompatibilidad, sin cambiar el proveedor (:ref:`análisis de Thyrox, §10 <knowledge-base-research-thyrox-analysis-10-resolucion-de-la-raiz-documental-111-34>`). Desde la 1.2.0 se resuelve dentro de ehangor con un detector propio que recibe la raíz por argumento (:ref:`Thyrox, §14 <knowledge-base-research-thyrox-analysis-14-resolucion-propia-de-la-raiz-documental-y-de-la-navegacion-120-27-y-28>`); Thyrox es referencia, no proveedor
   * - H-27
     - Hallazgo
     - El catálogo de FR es una vista generada y sus identificadores dependen de la posición del paso
     - Pendiente: atomización (1.5.0) con identificadores asignados (:ref:`FR, §6 y §7 <requirements-functional-requirements-6-identidad-de-los-requisitos-111>`)
   * - H-28
     - Defecto (documentación)
     - ``DERIVES_FROM`` figuraba con cardinalidad N : 1, que es la del generador y no la de la relación
     - Corregido a N : N (:ref:`relaciones, §5 <knowledge-base-traceability-semantic-relations-5-cualificacion-de-las-relaciones-111>`)
   * - H-29
     - Hallazgo
     - La jerarquía llama «nivel» tanto al eje de abstracción como, implícitamente, a categorías (BR, FR)
     - Resuelto en la 1.2.0: la :doc:`jerarquía </knowledge-base/foundations/requirements-hierarchy>` separa niveles de abstracción y clases (:ref:`modelo de productos, §19.2 <knowledge-base-methodology-work-product-model-192-clasificacion-no-es-jerarquia>`)
   * - H-30
     - Hallazgo
     - ``succession/final-report.md`` no dice en su nombre de qué ejecución es
     - Diferido a la retirada de nombres de la reorganización (:doc:`matriz de disposición </engineering/document-disposition>`); en la 1.2.1 se conserva en ``succession/`` como cierre de la transición (H-38)
   * - H-31
     - Hallazgo
     - No había un mecanismo que registrara commit, entorno, versiones y códigos de salida de las verificaciones de cierre
     - Corregido: ``run_checks.py --record``, con 2 pruebas y control de anulación (:ref:`política de evidencia <quality-verification-model-9-politica-de-evidencia>`)
   * - S-04
     - Solicitud de cambio
     - Instrucción operativa ehangor 1.2.0 del Responsable (normativa, productos de trabajo e infraestructura propia)
     - Ejecutada en la rama ``analysis/engineering-and-documentation-governance`` e integrada en ``develop`` (``dd9523d`` y siguientes; informe retirado de la 1.2.0 (``git show 2a7e964:docs/source/project-management/succession/report-1-2-0.md``; :ref:`RUN-1.2.0 <project-management-execution-register-run-120>`)); cumplimiento en la :doc:`matriz </project-management/compliance-matrix>` (``I120-…``)
   * - H-32
     - Defecto (documentación)
     - Una regla de negocio cambia de significado y conserva su identificador (BR-07, BR-08, BR-09); contradice la regla de retirada
     - Pendiente de decisión del Responsable (:ref:`modelo de productos, §19.3 <knowledge-base-methodology-work-product-model-193-contradicciones-nuevas-y-correcciones-al-resumen-anterior>`, C7)
   * - H-33
     - Defecto (documentación)
     - Autoridad de la propuesta de valor mal atribuida a la visión; relaciones ``SATISFIES`` de procesos y capacidades hacia objetivos y ``INFLUENCES`` hacia objetivos sin instancias
     - Corregido en el modelo y en las :doc:`relaciones, §6 </knowledge-base/traceability/semantic-relations>` (C8, C10, C11); ``GENERATES`` desde BReq sin instancias (C12) se conserva como posible
   * - H-34
     - Defecto (verificador)
     - El generador de FR toma solo la primera línea de un paso con lista (FR-15.4, FR-16.3)
     - Pendiente: corrección del generador sin cambiar identificadores (:ref:`FR, §5.7 <requirements-functional-requirements-57-casos-de-cualificacion-anadidos>`); C13
   * - H-35
     - Hallazgo
     - Vocabularios de estado no controlados: SUP (13 grafías para 11 valores), riesgos (clasificación en la columna de estado), hallazgos (12 tipos), ADR
     - Pendiente: vocabulario por contrato (:doc:`modelo de productos, §9 </knowledge-base/methodology/work-product-model>`) antes de un control ejecutable
   * - H-36
     - Hallazgo
     - Defectos de forma en especificaciones: «Contrato del comando» dentro de UC-05, UC-07 y UC-10; SUP-U06 con una celda de más; UC-01 a UC-10 sin campo «Origen»
     - Pendiente: corrección documental sin cambio semántico
   * - H-37
     - Bloqueo
     - El borrado de ramas remotas (obligaciones ``I120-14``, ``I120-128``) fue rechazado por la política de red del entorno (HTTP 403)
     - Pendiente del Responsable (:doc:`registro de ramas </project-management/repository-branches>`)
   * - S-05
     - Solicitud de cambio
     - Instrucción operativa ehangor 1.2.1 del Responsable (recuperación, auditoría y cierre de la cualificación de la 1.2.0)
     - En ejecución en la rama ``analysis/qualification-closure`` (:doc:`registro de ejecuciones </project-management/execution-register>`)
   * - H-38
     - Hallazgo
     - Informes narrativos por instrucción en ``succession/`` (``report-1-1-0.md``, ``report-1-2-0.md``) que duplicaban autoridades y no pertenecían a la sucesión
     - Resuelto en la 1.2.1: retirados con ``git rm`` tras su reconciliación; identidad de cada ejecución en el :doc:`registro de ejecuciones </project-management/execution-register>`; control ``tools/documentation/check_report_identity.py``
   * - H-39
     - Hallazgo
     - El commit publicado de la 1.2.0 (``2a7e964``) cambió entradas de las verificaciones ``requirements`` y ``docs`` respecto del examinado (``dd9523d``) sin registro de repetirlas
     - Verificado a posteriori en la 1.2.1 (§3.4 del :doc:`registro de ejecuciones </project-management/execution-register>`); política de verificación posterior en su §3
   * - H-40
     - Hallazgo
     - Pérdidas y cifras incoherentes de la 1.2.0 detectadas en la auditoría inicial: ``check_toctree.py`` ausente del inventario de mecanismos, recuentos del modelo de productos (36 frente a 35), cifras desactualizadas en la matriz y el modelo de verificación, filas sin SHA en el registro de ramas, fila de disposición ausente
     - Corrección asignada por responsabilidad en la 1.2.1; registro de ramas y disposición corregidos
   * - H-41
     - Hallazgo
     - El parámetro ``file_access_retries`` no tiene artefacto que lo gobierne (columna «Regla» en «—» de la tabla de parámetros)
     - Pendiente: asignar regla, SUP o decisión que lo gobierne (:doc:`modelo de productos, §24 </knowledge-base/methodology/work-product-model>`)
   * - H-42
     - Hallazgo
     - El registro de cambios no tiene entradas posteriores a la 2.7.0
     - Pendiente: revisar si se omitieron cambios

.. _requirements-traceability-7-limitaciones:

7. Limitaciones
---------------

- La relación VERIFIES no se comprueba automáticamente por prueba (H-07).
- Las relaciones CONSTRAINS de los SUP se declaran en cada UC, pero no se verifica que cada SUP esté citado por al menos un UC.
- Las relaciones de los objetivos y BReq son candidatas: la matriz las verifica como relaciones documentales, no como aprobadas.
