.. _requirements-traceability:

============
Trazabilidad
============

:Responsabilidad: navegar de las necesidades a la evidencia y de la evidencia a las necesidades; registrar la completitud del análisis y las solicitudes y hallazgos de la transición.
:Estado: establecida en la instrucción ehangor 1.0.0 (§35, §54 a §57). La instrucción ehangor 1.4.0 (§111–§115) añade las relaciones prioritarias por tipo (§8), la cobertura (§9) y la información para la reconciliación semántica de la 1.5.0 (§10), y registra como entrada para esa reconciliación las dependencias y contradicciones de los FR y los UC (§11), sin iniciarla. La instrucción ehangor 1.4.1 (§36–§38) añade el contraste individual de sus 56 candidatos funcionales con las autoridades vigentes y la recuperación de los contratos de los casos de uso relacionados (§12), sin crear casos de uso ni modificar especificaciones. La matriz descendente del §3 se **genera** desde las relaciones canónicas (catálogo de BReq, modelo de procesos, modelo de capacidades y especificaciones) con ``uv run python -m tools.requirements.check_requirements_model --write``, y la verificación ``requirements`` falla si un caso de uso no tiene BReq, proceso o capacidad, o si la matriz no coincide. **Ampliada en la 1.4.2** (§124): clases de cobertura de los 56 candidatos, evidencia nueva sin cambio de disposición y propuestas para la 1.5.0 (§13). **Ampliada en la 1.4.3** (§165 a §169 y §175 a §185): resumen del inventario de requisitos condicionados por tecnología, aprovechamiento de los resultados de la 1.4.2 y frontera de la 1.5.0 (§14).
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
     - :doc:`Vocabulario </architecture/design-vocabulary>`, :doc:`modelo conceptual </analysis/domain-model>`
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
   * - H-43
     - Hallazgo
     - Examen de las 55 reglas (1.4.0, §99–§103): 35 con hallazgo en doce clases (``BRF-01`` a ``BRF-12``; BRF-11 y BRF-12 en la segunda asignación de la 1.4.0); 11 candidatas a requisito funcional o de diseño; 3 compuestas no registradas en H-04
     - Pendiente del Responsable (:ref:`reglas, §6.3 <requirements-business-rules-63-hallazgos>`); ninguna regla cambia
   * - H-44
     - Hallazgo
     - BReq-02 mezcla necesidad y solución, BReq-04 es una solución técnica, BReq-05 repite una regla y BReq-06 enumera funcionalidades y contradice la visión 2.0, §9
     - Pendiente del Responsable (:ref:`BReq, §4 <requirements-business-requirements-4-reconciliacion-1-4-0>`)
   * - H-45
     - Hallazgo
     - ``StReq-07``, previsto para NEED-08, no cumple el contrato del requisito de stakeholder y no se crea
     - Propuesta de ajuste de la tabla de relaciones de las necesidades al coordinador (:ref:`StReq, §3 <requirements-stakeholder-requirements-3-necesidades-sin-requisito-de-stakeholder>`)
   * - H-46
     - Hallazgo
     - Huecos y contradicciones de cobertura (reconciliados con la configuración integrada de la 1.4.0): 1 capacidad aprobada sin necesidad (C06) y la candidata C19; relaciones contradictorias entre objetivos, BReq, capacidades e interesados
     - Propuestas a sus propietarios (§9)
   * - H-47
     - Contradicción
     - El diagrama del ciclo de vida del :ref:`análisis, §13.13 <requirements-requirements-analysis-1313-ciclo-de-vida-estados-elegibilidad-y-condiciones>` omite tres transiciones implementadas y especificadas (entrada directa en ``SKIPPED``, ``CANCELLATION_REQUESTED → COMPLETED``, purga de ``SKIPPED`` con su playlist) y dibuja la elegibilidad como transición (DV-07; B-01, B-03)
     - Pendiente: corrección del análisis por su autoridad (§11.5); propuesta de texto entregada al coordinador
   * - H-48
     - Contradicción
     - UC-42 (candidato) dice «un job es una ejecución»; BR-55 (2) distingue las ejecuciones de una misma especificación y el modelo conceptual tiene la ejecución como concepto candidato distinto del job (DV-12)
     - Pendiente: revisar al decidir UC-42 (Q4 del modelo conceptual); el UC no se edita (§11.5)
   * - H-49
     - Contradicción
     - Estados del resultado de BR-29 frente a los del análisis §13.13 (DV-06)
     - Pendiente (:ref:`reglas, §6.3, BRF-12 <requirements-business-rules-63-hallazgos>`)

.. _requirements-traceability-7-limitaciones:

7. Limitaciones
---------------

- La relación VERIFIES no se comprueba automáticamente por prueba (H-07).
- Las relaciones CONSTRAINS de los SUP se declaran en cada UC, pero no se verifica que cada SUP esté citado por al menos un UC.
- Las relaciones de los objetivos y BReq son candidatas: la matriz las verifica como relaciones documentales, no como aprobadas.
- Las relaciones declaradas en la 1.4.0 (necesidad → objetivo, necesidad → BReq, interesado y BReq → requisito de stakeholder) no tienen verificador: el verificador de identificadores no reconoce ``NEED-NN``, ``SH-NN`` ni ``StReq-NN`` (§8).

.. _requirements-traceability-8-relaciones-prioritarias-1-4-0:

8. Relaciones prioritarias (instrucción ehangor 1.4.0)
------------------------------------------------------

Las trece relaciones del §112 de la instrucción 1.4.0, con los siete elementos del §113. Se declaran por **tipo de relación**: las instancias están en la autoridad que las declara (columna «Evidencia») y aquí no se repiten. Se reutiliza el :ref:`catálogo de relaciones <knowledge-base-traceability-semantic-relations-1-catalogo>`; donde no tiene nombre para la relación, se dice y se propone el extremo, sin crear una relación nueva. «Sin verificador» significa que ningún mecanismo comprueba la relación; «documental» que solo la protegen los enlaces. Ninguna relación se ha creado por coincidencia textual (§113): donde dos artefactos solo comparten casos de uso, la relación figura como **no declarada**. *Reconciliación tras la integración de la 1.4.0:* los §8 a §11 se contrastaron de nuevo con las autoridades integradas (objetivos, interesados y necesidades, procesos, capacidades y modelo conceptual); las afirmaciones que ya no eran ciertas se corrigieron en su fila.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Relación (§112)
     - Origen → destino
     - Significado y nombre en el catálogo
     - Dirección declarada
     - Justificación
     - Evidencia (dónde se declara)
     - Estado
   * - Visión y objetivos
     - Visión → ``OBJ-NN``
     - La visión orienta la apuesta; sin nombre en el catálogo (``INFLUENCES`` solo tiene BR y propuesta de valor como origen)
     - Desde el objetivo (columna «Fuente»)
     - Los objetivos citan los criterios de éxito y la propuesta de valor
     - :ref:`Objetivos, §1 <business-business-objectives-1-catalogo>`; :ref:`visión, §12 <product-vision-7-criterios-de-exito>`
     - Declarada; sin verificador. OBJ-05 recoge ya la organización y el procesamiento (objetivos, §1)
   * - Necesidades y objetivos
     - ``NEED-NN`` → ``OBJ-NN``
     - La necesidad explica por qué existe el objetivo; propuesta: extremo nuevo de ``JUSTIFIES``
     - Desde la necesidad
     - Cada necesidad del producto contribuye a un objetivo
     - :ref:`Tabla de relaciones de las necesidades <business-stakeholders-and-needs-6-relaciones>`
     - Declarada (1.4.0); sin verificador; NEED-12 sin objetivo (necesidad del proyecto)
   * - Interesados y necesidades
     - ``SH-NN`` → ``NEED-NN``
     - El interesado tiene la necesidad; sin nombre en el catálogo (atribución)
     - En los dos sentidos (columna «Necesidades» del interesado y «Interesado» de la necesidad)
     - Una necesidad sin interesado no es entrada válida de ningún requisito
     - :ref:`Interesados <business-stakeholders-and-needs-2-interesados>`; :ref:`necesidades <business-stakeholders-and-needs-4-necesidades>`
     - Declarada en los dos sentidos y coherente: SH-07 cita NEED-11 en su parte de respeto de los controles, que es una restricción (§9)
   * - Objetivos y capacidades
     - ``OBJ-NN`` → ``C<nn>``
     - Sin relación directa: la capacidad ``SATISFIES`` un BReq que el objetivo ``JUSTIFIES`` (corrección de la 1.2.0 en el catálogo)
     - A través del BReq
     - Las capacidades no satisfacen objetivos directamente
     - :doc:`Capacidades </analysis/capabilities>`, columna «Requisito de negocio»; catálogo de BReq
     - Declarada de forma indirecta; columna verificada como documental en la matriz
   * - Capacidades y procesos
     - ``C<nn>`` ↔ ``P<n>``
     - El proceso se apoya en la capacidad; sin nombre en el catálogo
     - Desde el proceso (fila «Capacidades» de su contrato)
     - Cada proceso nombra las capacidades que usa
     - :ref:`Procesos, §2 <analysis-processes-2-contratos>`
     - Declarada (1.4.0); sin verificador. *Corrección tras la integración:* la versión anterior de esta fila decía «no declarada»
   * - Procesos y conceptos
     - ``P<n>`` → concepto
     - El concepto interviene en el proceso; sin nombre en el catálogo
     - Desde el concepto (campo «Contexto» de su contrato)
     - Cada concepto declara los procesos en los que interviene
     - :ref:`Modelo conceptual, §4 <analysis-domain-model-4-contratos-de-concepto>`
     - Declarada (1.4.0); sin verificador. *Corrección tras la integración:* la versión anterior de esta fila decía «no declarada»
   * - Conceptos y reglas de negocio
     - Concepto ← ``BR-NN``
     - La regla define el concepto o lo restringe; la navegación del §2 la llama «reglas de tipo hecho»
     - Desde el concepto (modelo conceptual) y desde la regla (examen de la 1.4.0)
     - BABOK 10.9.3: las reglas requieren un glosario de los conceptos
     - :ref:`Modelo conceptual, §2 <analysis-domain-model-2-conceptos>`; :ref:`reglas, §6.4 <requirements-business-rules-64-reglas-y-modelo-conceptual>`
     - Declarada; tras reconciliar los nombres con el modelo conceptual y el diccionario, tres grupos de conceptos que usan las reglas siguen sin entrada (unidad de almacenamiento, credencial como entrada propia, dependencias multimedia)
   * - Necesidades y BReq
     - ``NEED-NN`` → ``BReq-NN``
     - Propuesta: extremo nuevo de ``JUSTIFIES``
     - Desde la necesidad (tabla de relaciones) y desde el BReq (contrato aplicado en la 1.4.0)
     - El BReq expresa la necesidad del negocio
     - Tabla de relaciones de las necesidades; :ref:`BReq, §4.1 <requirements-business-requirements-4-reconciliacion-1-4-0>`
     - Declarada; sin verificador; NEED-07 → BReq-07 solo cubre la privacidad
   * - Interesados y requisitos de stakeholder
     - ``SH-NN`` → ``StReq-NN``
     - El requisito se atribuye al interesado; sin nombre en el catálogo (atribución, como la del interesado y la necesidad)
     - Desde el requisito (columna «Interesado y perfil»)
     - Contrato del tipo, campo 13
     - :ref:`Catálogo de StReq <requirements-stakeholder-requirements-2-catalogo>`
     - Declarada (1.4.0): los 7 son de SH-01
   * - BReq y requisitos de stakeholder
     - ``BReq-NN`` → ``StReq-NN``
     - ``JUSTIFIES`` con un extremo nuevo (contrato del tipo, campo 11)
     - Desde el requisito de stakeholder (columna «BReq»)
     - El requisito de stakeholder contribuye al BReq
     - Catálogo de StReq
     - Declarada (1.4.0); propuesta al catálogo de relaciones; sin verificador
   * - Reglas y requisitos
     - ``BR-NN`` → BReq, UC, flujo, FR
     - ``INFLUENCES`` (BR → BReq); ``CONSTRAINS`` (BR → UC, flujo, FR); ``GENERATES`` (desencadenadoras → flujo)
     - Desde el BReq («Influido por») y desde la regla («Usada en»)
     - Contrato de BR, campo 12
     - :doc:`BReq </requirements/business-requirements>`; :doc:`reglas </requirements/business-rules>`; 17 pasos de flujo básico citan una regla
     - ``CONSTRAINS``: las 55 tienen «Usada en»; existencia de los extremos verificada. ``INFLUENCES``: 20 de 55; las demás sin BReq declarado
   * - Requisitos y criterios
     - UC, BReq, StReq → criterio
     - El criterio mide la satisfacción; ``VERIFIES`` va de la prueba al criterio
     - Desde el requisito
     - Un requisito sin criterio no es verificable
     - Especificaciones (137 criterios); columna «Medida» de los BReq; columna «Criterio de aceptación» de los StReq
     - UC: contados por el verificador; BReq-06 sin medida; BReq-04 y BReq-05 con medidas técnicas o de regla
   * - Hallazgos y decisiones
     - ``H-NN``, ``BRF-NN`` → decisión del Responsable o ``D-n``
     - Sin nombre en el catálogo (``EVIDENCES`` es de experimentos y campañas)
     - Desde el hallazgo (columna «Disposición»)
     - Un hallazgo termina en un mecanismo existente (§6)
     - §6; :ref:`reglas, §6.3 <requirements-business-rules-63-hallazgos>`
     - Declarada; ninguna decisión nueva en la 1.4.0
   * - Decisiones y productos afectados
     - ``D-n`` → regla, flujo, UC
     - ``CONSTRAINS`` (navegación del §2)
     - Desde la regla (columna «Estado» del §2 del catálogo) y desde el UC (campo «Estado»)
     - La regla o el flujo existen por la decisión
     - :ref:`Registro de decisiones <project-management-governance-8-registro-de-decisiones>`; catálogo de reglas, §2
     - Declarada; D-25 a D-28 pendientes condicionan BR-51, BR-54, BR-55, UC-32, UC-33 a UC-39 y UC-41

.. _requirements-traceability-9-cobertura-1-4-0:

9. Cobertura (instrucción ehangor 1.4.0, §114)
----------------------------------------------

Cada ausencia se investigó en la autoridad correspondiente; ninguna se completa con información inventada.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Comprobación (§114)
     - Resultado
     - Cómo se obtuvo
     - Disposición
   * - Objetivos sin justificación
     - Ninguno: los 5 tienen fuente y al menos una necesidad. OBJ-03, OBJ-04 y OBJ-05 sin medida
     - Objetivos, §1; tabla de relaciones de las necesidades
     - Propuesta al agente ``business``
   * - Necesidades sin interesado
     - Ninguna. NEED-06 se atribuye a SH-01, pero la tabla de relaciones dice que ningún interesado la ha expresado. SH-07 y NEED-11 se citan mutuamente
     - Necesidades, §4 y §6; interesados, §2
     - Propuesta al coordinador
   * - Capacidades sin necesidad
     - 1 de las 18 aprobadas: C06 (configuración). La candidata C19 (reproducción y consulta) tampoco tiene necesidad ni requisito de negocio (visión, §13.3). C02, C12 y C14 tienen necesidad en la tabla de relaciones desde la integración de la 1.4.0
     - Columna «Capacidades» de la tabla de relaciones frente al modelo de capacidades (configuración integrada)
     - Propuesta al agente ``business`` y al coordinador; no se asigna una necesidad por deducción
   * - Conceptos sin responsabilidad
     - Ninguno en el modelo conceptual: cada concepto tiene su campo «Responsabilidad» (DC-01 Contenido, por BR-32; DC-02 Sitio, por BR-01, BR-03, BR-41 y UC-11). A-04 sigue abierta para «Sitio». Tres grupos de conceptos que usan las reglas no tienen entrada en el diccionario (reglas, §6.4)
     - Modelo conceptual, §2; reglas, §6.4
     - Propuesta al agente ``domain``
   * - Reglas sin contexto
     - Ninguna sin caso de uso; BR-48 sin necesidad declarada y la operación «mover» de BR-52 sin flujo (BRF-10); 35 reglas sin BReq al que influyan (no es un defecto: una regla restringe comportamientos sin necesidad de influir en un BReq)
     - Reglas, §6.2 y §6.3; columna «Influido por» de los BReq
     - Propuestas en las reglas, §6.3
   * - Requisitos sin procedencia
     - UC-01 a UC-10 sin campo «Origen» (H-36); BReq-04 relacionado con «todos los UC» sin identificadores; los 133 FR derivan de un paso, pero su necesidad solo se recupera a través de su UC; ningún SUP cita una necesidad
     - Especificaciones; matriz del §3; catálogo de FR
     - Entrada para la 1.5.0 (§10)
   * - Relaciones contradictorias
     - Ciclo de vida del job y estados del resultado del análisis §13.13 frente a las reglas, los UC y el código (H-47, H-49); UC-42 frente a BR-55 (H-48); BReq-07 ← OBJ-01 frente a NEED-07 → OBJ-05 (la relación de NEED-07 con OBJ-01 es una alternativa propuesta al Responsable en los :doc:`objetivos </business/business-objectives>`, §8, no una decisión); C09 → BReq-02 (capacidades) frente a NEED-07 → C09 → BReq-07 (necesidades); BR-46 frente a BR-54 (elegibilidad, BRF-06); BReq-06 frente a la visión, §9 (colecciones)
     - Comparación de las autoridades citadas
     - Propuestas a sus propietarios
   * - Pendientes de análisis
     - Validación de NEED-04 a NEED-07 y de los perfiles P-C a P-E; D-25 a D-28; modelo de organización (NEED-04); clonación de voz frente a UC-37, UC-38 y UC-43; necesidad de automatización (P-E)
     - Necesidades, §7; visión, §13.3
     - Responsable y 1.5.0

.. _requirements-traceability-10-informacion-para-la-1-5-0:

10. Información para la reconciliación semántica de la 1.5.0 (§115)
-------------------------------------------------------------------

La 1.4.0 **no inicia** la reconciliación semántica general de los requisitos. Deja localizable, para cada clase de requisito, la información que el §115 pide recuperar:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Información (§115)
     - BR
     - BReq
     - StReq
     - UC y FR
   * - Origen
     - Columna «Procedencia y autoridad» (reglas, §6.2)
     - Columna «Justificado por» (§1) y «Justificación» (§4.1)
     - Columna «Evidencia y validación»
     - Campo «Origen» del UC (ausente en UC-01 a UC-10); FR: paso de origen (catálogo de FR)
   * - Necesidad relacionada
     - Columna «Necesidad, BReq y proceso» (reglas, §6.2)
     - §4.1
     - Columna «Necesidad»
     - §11 de este documento (por UC; inferida donde se indica)
   * - Contexto
     - Columna «Alcance»
     - —
     - Perfil (columna «Interesado y perfil»)
     - Precondiciones y actor del UC; §11
   * - Objetivo
     - A través del BReq
     - Columna «Justificado por»
     - A través del BReq
     - A través del BReq (matriz del §3)
   * - Interesado
     - A través de la necesidad
     - §4.1
     - Columna «Interesado y perfil»
     - A través de la necesidad (§11)
   * - Restricciones
     - Condiciones y excepciones (§6.2)
     - Columna «Influido por»
     - Criterio de aceptación
     - Reglas, SUP y decisiones de cada UC
   * - Conceptos
     - Columna «Concepto» (§6.2) y §6.4
     - —
     - —
     - Términos del UC; ambigüedades del §11
   * - Decisiones
     - Procedencia (§6.2)
     - Columna «Influido por» y §4.1
     - —
     - Campo «Estado» del UC; §11
   * - Evidencia
     - Columna «Evidencia» (§6.2)
     - §4.1
     - Columna «Evidencia y validación»
     - Campo «Verificación» del UC; matriz del §3
   * - Estado
     - Sección del catálogo y estado semántico (§6.2)
     - Columna «Estado»
     - Columna «Estado»
     - Campo «Estado» del UC; estado de cada flujo

**Condiciones para la 1.5.0** (derivadas de la cobertura; ninguna es una decisión):

1. Decisiones del Responsable sobre los hallazgos de las reglas (BRF-01 a BRF-12), en especial la identidad de una BR que cambia de significado (:ref:`modelo de productos, §27.2 <knowledge-base-methodology-work-product-model-272-identidad-de-una-regla-de-negocio-cuando-cambia-su-significado>`), que condiciona divisiones y consolidaciones.
2. Reformulación o división de BReq-02, BReq-04, BReq-05 y BReq-06 (:ref:`BReq, §4.2 <requirements-business-requirements-4-reconciliacion-1-4-0>`), o su confirmación tal como están.
3. Validación o asunción explícita de NEED-04 a NEED-07 (de ellas dependen StReq-04 a StReq-06, BReq-06 y los 31 FR de UC-33 a UC-40).
4. Resolución de D-25 a D-28 para las reglas, UC y FR que dependen de ellas (§11).
5. Decisiones pendientes del modelo conceptual de la 1.4.0 (Q1 a Q8 del :ref:`modelo conceptual, §9 <analysis-domain-model-9-decisiones-pendientes>`) y de las ambigüedades abiertas (A-04, A-05, A-10, A-13); el modelo y el diccionario del dominio ya existen y la 1.5.0 debe usar sus nombres.
6. Identificadores canónicos de los FR (``FR-0001``, :ref:`modelo de productos, §27.1 <knowledge-base-methodology-work-product-model-271-formato-del-identificador-canonico-de-los-fr>`) y atomización (H-20, H-27, H-34).
7. Reconocimiento de ``StReq-NN``, ``NEED-NN`` y ``SH-NN`` por el verificador de identificadores, si se quiere verificar la trazabilidad nueva.

.. _requirements-traceability-11-fr-y-uc-entrada-para-la-1-5-0:

11. FR y casos de uso: dependencias y contradicciones (entrada para la 1.5.0)
-----------------------------------------------------------------------------

Instrucción ehangor 1.4.0, §109 y §110. Se identifican dependencias y contradicciones de los 133 FR preliminares y de los 43 casos de uso respecto de la visión 2.0, los objetivos, las necesidades, los interesados, los procesos, las capacidades, el modelo conceptual y las reglas. **No se modifica ningún FR ni ningún caso de uso, no se crea ninguno y no se inicia su reconciliación semántica.** El catálogo funcional **no está cualificado**: actualizar la visión no lo cualifica (§109), y las limitaciones ya registradas (H-20, H-27, H-34) siguen abiertas.

11.1 Casos de uso
~~~~~~~~~~~~~~~~~

«Necesidad» es la relación más directa que permiten las autoridades: la tabla de relaciones de las necesidades relaciona necesidades con capacidades y BReq, no con casos de uso, así que la necesidad de cada UC se **infiere** a través de su BReq, su capacidad y su objetivo, y se marca «inferida» cuando la necesidad no lo menciona. «Origen» resume el campo «Origen» de la especificación. Procesos, capacidades y BReq de cada UC están en la matriz del §3.

Lectura (§110):

- **Alineado:** coherente con la visión 2.0 y con una necesidad observada o declarada.
- **Alineado; necesidad inferida:** coherente con la visión, pero ninguna necesidad lo menciona; su origen es una referencia o una revisión de exclusiones.
- **Alineado con la dirección; necesidad hipotética:** dentro de la dirección autorizada, con una necesidad cuya demanda es hipótesis.
- **Justificación poco clara:** ninguna necesidad, ni directa ni inferida con fundamento, lo justifica.
- **Potencialmente insuficiente:** la necesidad que atiende pide más de lo que el caso de uso cubre.
- **Requiere revisión:** contradice o tensiona la visión 2.0 o depende de una decisión que puede cambiar su objetivo.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - UC
     - Estado
     - Necesidad
     - Origen
     - Lectura (1.4.0)
     - Dependencias pendientes
     - FR
   * - UC-01
     - aceptado
     - NEED-03 (declarada)
     - Predecesor (sin campo «Origen», H-36)
     - Alineado
     - —
     - 5 · implementados
   * - UC-02
     - aceptado
     - NEED-01
     - Predecesor (sin campo «Origen», H-36)
     - Alineado
     - D-16 (identidad en los flujos ampliados)
     - 4 · implementados
   * - UC-03
     - aceptado
     - NEED-01
     - Predecesor (sin campo «Origen», H-36)
     - Alineado
     - D-16 (A1 divergente, BR-13); R-24, R-28
     - 11 · implementados
   * - UC-04
     - aceptado
     - NEED-01
     - Predecesor (sin campo «Origen», H-36)
     - Alineado
     - —
     - 5 · implementados
   * - UC-05
     - aceptado
     - NEED-01
     - Predecesor (sin campo «Origen», H-36)
     - Alineado
     - —
     - 3 · implementados
   * - UC-06
     - aceptado
     - NEED-02 (observada)
     - Predecesor (sin campo «Origen», H-36)
     - Alineado
     - R-25 (A4 defecto)
     - 4 · implementados
   * - UC-07
     - aceptado
     - NEED-01, NEED-02
     - Predecesor (sin campo «Origen», H-36)
     - Alineado
     - —
     - 2 · implementados
   * - UC-08
     - aceptado
     - NEED-01; NEED-04 (hipótesis) en parte
     - Predecesor (sin campo «Origen», H-36)
     - Alineado
     - —
     - 2 · implementados
   * - UC-09
     - aceptado
     - NEED-01; NEED-04 (hipótesis) en parte
     - Predecesor (sin campo «Origen», H-36)
     - Alineado
     - —
     - 2 · implementados
   * - UC-10
     - aceptado
     - Ninguna explícita; NEED-01 por inferencia
     - Predecesor (sin campo «Origen», H-36)
     - Alineado; necesidad inferida
     - D-11
     - 5 · implementados
   * - UC-11
     - aceptado
     - NEED-02 (observada)
     - Campaña T42 y referencias
     - Alineado
     - Valores de D-2 a D-4 pendientes de medición
     - 4 · pendientes
   * - UC-12
     - retirado
     - —
     - Consolidado en UC-11
     - Retirado
     - —
     - —
   * - UC-13
     - retirado
     - —
     - Consolidado en UC-11
     - Retirado
     - —
     - —
   * - UC-14
     - aceptado
     - NEED-01
     - Referencias y revisión de exclusiones
     - Alineado
     - D-6
     - 2 · pendientes
   * - UC-15
     - aceptado
     - NEED-01 (inferida: decidir qué encolar)
     - Seal, Kannagi, yt-dlp
     - Alineado; necesidad inferida
     - —
     - 4 · pendientes
   * - UC-16
     - aceptado
     - Ninguna explícita: C11 se relaciona con NEED-03, que justifica UC-01 y no un informe para el Mantenedor (SH-03)
     - VoiceStudio, Seal, campaña T42
     - Justificación poco clara
     - —
     - 4 · pendientes
   * - UC-17
     - aceptado
     - NEED-02
     - Referencias; D-12
     - Alineado
     - Valores de D-5 pendientes de medición; códigos de Windows
     - 1 · pendientes
   * - UC-18
     - aceptado
     - NEED-01 (inferida)
     - Seal, Kannagi, YTDownload-2026, yt-dlp
     - Alineado; necesidad inferida
     - D-19
     - 2 · pendientes
   * - UC-19
     - aceptado
     - NEED-11 (credenciales)
     - Referencias; D-1, D-7
     - Alineado
     - ACL de Windows
     - 4 · pendientes
   * - UC-20
     - aceptado
     - NEED-03; NEED-07 (modo privado)
     - Referencias y producto
     - Alineado; necesidad inferida
     - D-21
     - 2 · pendientes
   * - UC-21
     - aceptado
     - NEED-01; NEED-07 (recursos)
     - Revisión de exclusiones
     - Alineado; necesidad inferida
     - D-13; política de inicio perdido
     - 1 · pendientes
   * - UC-22
     - aceptado
     - NEED-02, NEED-07 (a través de C12, tabla de relaciones); relación con BReq-01 débil (BReq, §4.1)
     - Seal; revisión de exclusiones
     - Alineado; necesidad inferida
     - D-16, D-21
     - 5 · pendientes
   * - UC-23
     - aceptado
     - NEED-02
     - Revisión de UC-06 A8
     - Alineado
     - —
     - 2 · pendientes
   * - UC-24
     - aceptado
     - NEED-01 (a través de C02, tabla de relaciones)
     - yt-dlp, YTDownload-2026, Seal, Kannagi
     - Alineado; necesidad inferida
     - D-15, D-16
     - 3 · pendientes
   * - UC-25
     - aceptado
     - NEED-04 (hipótesis)
     - YTDownload-2026, Seal, VoiceStudio; D-11
     - Potencialmente insuficiente
     - D-11, D-15; «mover» sin flujo (BR-52)
     - 2 · pendientes
   * - UC-26
     - aceptado
     - NEED-02
     - FFmpeg; campaña T42
     - Alineado
     - D-9; tolerancia pendiente de medición
     - 2 · pendientes
   * - UC-27
     - aceptado
     - NEED-10 (SH-03); NEED-01
     - VoiceStudio, Seal, Kannagi
     - Alineado; necesidad inferida
     - D-8
     - 1 · pendientes
   * - UC-28
     - aceptado
     - NEED-01
     - Seal; revisión de exclusiones
     - Alineado
     - D-14
     - 2 · pendientes
   * - UC-29
     - aceptado
     - NEED-01 (a través de C14, tabla de relaciones)
     - YTDLnis y otras referencias
     - Alineado; necesidad inferida
     - Diseño anti-inanición (BR-46)
     - 4 · pendientes
   * - UC-30
     - aceptado
     - NEED-01 (a través de C14, tabla de relaciones)
     - NewPipe, GreenTuber, YTDLnis, VidBee
     - Alineado; necesidad inferida
     - —
     - 3 · pendientes
   * - UC-31
     - aceptado
     - NEED-01 (a través de C14, tabla de relaciones)
     - NewPipe, GreenTuber, YTDLnis, VidBee
     - Alineado; necesidad inferida
     - —
     - 5 · pendientes
   * - UC-32
     - aceptado
     - NEED-03, NEED-10
     - NewPipe, Open Video Downloader, YTDLnis, VidBee
     - Alineado; necesidad inferida
     - D-27 (canales)
     - 2 · pendientes
   * - UC-33
     - aceptado (objetivo y flujo básico)
     - NEED-05 (hipótesis)
     - VoiceStudio; objetivo 2.7.0
     - Alineado con la dirección; necesidad hipotética
     - D-28
     - 5 · pendientes
   * - UC-34
     - aceptado (objetivo y flujo básico)
     - NEED-05 (hipótesis)
     - VoiceStudio; objetivo 2.7.0
     - Alineado con la dirección; necesidad hipotética
     - D-28
     - 4 · pendientes
   * - UC-35
     - aceptado (objetivo y flujo básico)
     - NEED-05 (hipótesis)
     - Necesidad aceptada en la 2.7.0 sin referencia
     - Alineado con la dirección; necesidad hipotética
     - D-28
     - 4 · pendientes
   * - UC-36
     - aceptado (objetivo y flujo básico)
     - NEED-05 (hipótesis)
     - VoiceStudio; objetivo 2.7.0
     - Alineado con la dirección; necesidad hipotética
     - D-28
     - 4 · pendientes
   * - UC-37
     - aceptado (objetivo y flujo básico)
     - NEED-05 (hipótesis)
     - VoiceStudio; objetivo 2.7.0
     - Requiere revisión
     - D-28; clonación de voz fuera del dominio (visión, §9 y §13.3)
     - 4 · pendientes
   * - UC-38
     - aceptado (objetivo y flujo básico)
     - NEED-05 (hipótesis)
     - VoiceStudio; objetivo 2.7.0
     - Requiere revisión
     - D-28; clonación de voz (visión, §13.3)
     - 5 · pendientes
   * - UC-39
     - aceptado (objetivo y flujo básico)
     - NEED-05, NEED-07 (hipótesis)
     - VoiceStudio, Edge0
     - Alineado con la dirección; necesidad hipotética
     - D-28
     - 4 · pendientes
   * - UC-40
     - aceptado (objetivo y flujo básico)
     - NEED-04 (hipótesis)
     - NewPipe; UC-25 A10
     - Requiere revisión
     - Modelo de organización (visión, §9; modelo conceptual)
     - 1 · pendientes
   * - UC-41
     - candidato
     - NEED-09
     - Modelo comercial (2.6.0, 2.7.0)
     - Requiere revisión
     - D-25, D-26, D-27; estado contradictorio en la hoja de ruta (visión, §13.3)
     - 2 · pendientes
   * - UC-42
     - candidato
     - NEED-05 (hipótesis)
     - VoiceStudio
     - Requiere revisión
     - Visión, §9 (no imponer proyectos); D-28
     - 1 · pendientes
   * - UC-43
     - candidato
     - NEED-05 (hipótesis)
     - VoiceStudio
     - Requiere revisión
     - Clonación de voz (visión, §13.3); D-28
     - 1 · pendientes

**Recuento** (reconciliado con la tabla de relaciones integrada): 16 alineados, 12 alineados con necesidad inferida, 5 alineados con la dirección y necesidad hipotética, 1 de justificación poco clara (UC-16), 1 potencialmente insuficiente (UC-25), 6 que requieren revisión (UC-37, UC-38, UC-40, UC-41, UC-42, UC-43) y 2 retirados. Ninguno se propone retirar: la lectura es una entrada para la 1.5.0.

11.2 Requisitos funcionales
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Los 133 FR derivan de los pasos del flujo básico (``FR-NN.S``) y heredan la justificación de su caso de uso; se agrupan por la dependencia que comparten.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Grupo
     - FR
     - Dependencias
     - Contradicciones o tensiones
   * - UC-01 a UC-10
     - 43 implementados
     - NEED-01 a NEED-03; P1 a P4; BR-13 a BR-22 (vigentes)
     - La identidad de la petición implementada (BR-13) diverge de D-16 y de BR-32; 14 FR de este grupo y de UC-24 tienen «el worker» como sujeto, un concepto del diseño y no del dominio
   * - UC-11, UC-14, UC-17
     - 7 pendientes
     - NEED-02 (observada); BR-01 a BR-11, BR-25 a BR-28, BR-41, BR-42; valores de D-2 a D-5 pendientes de medición
     - Reglas con mecanismos técnicos y de Windows (BRF-01, BRF-03) que los FR heredarían al especificarse
   * - UC-15 a UC-32 (salvo UC-17)
     - 48 pendientes
     - Necesidades inferidas en su mayoría, a través de las capacidades; D-1, D-7, D-13, D-16, D-19, D-21, D-27; BR-29 a BR-40, BR-43 a BR-53
     - UC-16 de justificación poco clara (§11.1); C06 sin necesidad (§9); UC-32 depende de los canales (D-27)
   * - UC-33 a UC-39
     - 30 pendientes
     - NEED-05 (hipótesis); OBJ-05 sin medida; D-28; BR-55 aprobada solo en su orientación; C16; P5
     - FR de UC-37 y UC-38 (9) frente a la exclusión de la clonación de voz; el lugar del procesamiento (NEED-07, principio 5 de la visión) no tiene BReq (BReq, §4.3)
   * - UC-40
     - 1 pendiente
     - NEED-04 (hipótesis); C17; P5
     - La colección como forma de organizar frente a la visión 2.0, §9 (no imponer un modelo de organización); BReq-06 la nombra
   * - UC-41 a UC-43
     - 4 pendientes (candidatos)
     - D-25 a D-28; BR-54; NEED-05, NEED-09
     - UC-42 (proyectos) frente a la visión, §9; UC-43 frente a la clonación de voz

**Dependencias transversales de los FR:**

- **Modelo conceptual:** 11 FR nombran componentes externos (yt-dlp, ffmpeg, ffprobe, deno) y 3 el comando ``run``; su redacción depende de tecnologías y de una interfaz, como las reglas de BRF-01 y BRF-02.
- **Reglas:** 17 pasos de flujo básico citan una regla; las 11 reglas candidatas a requisito funcional o de diseño (:ref:`clasificación, §5.2 <requirements-requirements-classification-5-reconciliacion-1-4-0>`) pueden convertirse en condiciones de FR al reconciliarse.
- **Interesados:** ningún FR ni caso de uso cita un interesado ni un requisito de stakeholder; la relación UC → StReq solo está propuesta (:ref:`StReq, §2 <requirements-stakeholder-requirements-2-catalogo>`).

11.3 Conceptos ambiguos
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Término
     - Usos que difieren
     - Casos de uso y reglas afectados
   * - procedencia
     - Quién pidió el job (User, solicitud externa, suscripción) frente a de qué contenido y actividad procede un resultado
     - UC-02, UC-29, UC-31; BR-46, BR-48; visión, principio 4; NEED-05
   * - perfil
     - Perfil de utilización del Usuario (P-A a P-E) frente a perfil de descarga o de acceso
     - UC-18, UC-19, UC-20; BR-33 a BR-35; interesados, §3
   * - medio y contenido
     - Los títulos de UC-33, UC-35, UC-38 y UC-40 dicen «medio»; UC-02, UC-03 y la visión dicen «contenido»
     - UC-33, UC-35, UC-38, UC-40
   * - resultado, información complementaria, información derivada
     - BR-29 llama «complementario» a subtítulos y metadatos obtenidos; la visión llama «información derivada» a lo producido al procesar; BR-55 la llama «resultado derivado»
     - UC-24, UC-33 a UC-38; BR-29, BR-55
   * - job y ejecución
     - UC-42 dice «un job es una ejecución»; BR-55 (2) y el modelo conceptual (ejecución, candidato) distinguen la realización del trabajo persistido (H-48)
     - UC-42; UC-33 a UC-38; BR-55
   * - job y trabajo
     - La visión 2.0 dice «trabajo»; los UC y las reglas dicen «job»
     - Todos
   * - colección, playlist, proyecto
     - Tres agrupaciones distintas; la visión no impone ninguna
     - UC-04, UC-40, UC-42
   * - sitio
     - Extractor o host; sin regla para agrupar extractores de un servicio (A-04)
     - UC-11, UC-15; BR-01 a BR-03, BR-41

11.4 Necesidades que los casos de uso cubren de forma insuficiente
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Se registran como escenarios para la 1.5.0, **no como casos de uso nuevos** (§110).

- **NEED-04 (localizar y relacionar):** UC-08 y UC-09 listan jobs, UC-25 administra los resultados de un job y UC-40 ofrece una forma de organización; ninguno permite localizar un contenido o un resultado por lo que es, sin pasar por el job.
- **NEED-06 (no repartir las actividades):** ningún caso de uso encadena obtención, organización y transformación; está declarada por el Responsable y la demanda sigue siendo hipótesis (OPP-01).
- **NEED-07 (dónde se procesa):** UC-39 administra modelos; elegir procesamiento local o remoto depende de D-28.
- **Visión, principio 4 (procedencia de los resultados):** ningún caso de uso tiene como objetivo consultar la procedencia de un resultado.
- **Dirección de la visión, reproducción:** sin caso de uso; «por cualificar» (H8 de la hoja de ruta).

.. _requirements-traceability-115-contradicciones-del-ciclo-de-vida-y-de-uc-42:

11.5 Contradicciones del ciclo de vida y de UC-42
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Registradas en la segunda asignación de la 1.4.0 a partir del :ref:`diccionario, §6 <analysis-domain-dictionary-6-coherencia-y-divergencias>` (DV-06, DV-07, DV-12) y del :ref:`ciclo de vida del job <analysis-behavior-models-13-ciclo-de-vida-del-job>` (T-01 a T-16, B-01 a B-05). Ni el análisis de requisitos ni UC-42 se modifican aquí.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Contradicción
     - Lo que dicen las fuentes
     - Impacto
     - Propuesta y autoridad
   * - Entrada directa en ``SKIPPED`` (T-02)
     - El diagrama del §13.13 solo llega a ``SKIPPED`` desde ``RUNNING``; UC-04 A2 y A3 y BR-20 crean la entrada de playlist ya omitida, y el código lo hace
     - Un FR o una prueba derivados del §13.13 omitirían la entrada omitida al crearse; el estado ``SKIPPED`` mezcla duplicado y no disponible (B-02)
     - Añadir la transición al diagrama del análisis (autoridad del análisis de requisitos)
   * - ``CANCELLATION_REQUESTED → COMPLETED`` (T-11)
     - El §13.13 solo dibuja ``CANCELLATION_REQUESTED → CANCELLED``; UC-05 A3 especifica que un job que termina antes de ver la cancelación queda ``COMPLETED``, y el código lo implementa
     - El análisis contradice un flujo implementado y aprobado; una lectura literal del §13.13 haría de la cancelación un resultado garantizado
     - Añadir la transición, con su condición (terminó antes de ver la cancelación)
   * - Purga de ``SKIPPED`` (T-16)
     - El §13.13 solo purga ``COMPLETED`` y ``CANCELLED``; UC-10 A1 purga los ``SKIPPED`` junto con su playlist, y un ``SKIPPED`` suelto no se purga
     - La política de retención del historial (UC-10, D-21) se derivaría incompleta
     - Añadir la salida de ``SKIPPED`` con su condición (solo con su playlist purgada)
   * - Elegibilidad dibujada como transición (B-03)
     - El §13.13 dibuja ``PENDING → PENDING`` «no elegible», y su propia tabla dice que la elegibilidad no se guarda como estado
     - Riesgo de modelar la elegibilidad como estado (DV-08)
     - Sustituir el bucle por una nota sobre la elegibilidad calculada
   * - Estados del resultado (DV-06)
     - Ver :ref:`reglas, §6.3, BRF-12 <requirements-business-rules-63-hallazgos>`
     - El análisis y la regla no coinciden en qué es un estado
     - Remitir el §13.13 a BR-29
   * - «Un job es una ejecución» (DV-12)
     - UC-42, campo «Independencia», frente a BR-55 (2) (dos ejecuciones de la misma especificación son ejecuciones distintas) y a la ejecución como concepto candidato distinto del job (DC-21; A-07)
     - Si UC-42 se aprobara con esa frase, fijaría la identidad entre job y ejecución antes de que se decida si la ejecución es un concepto propio (Q4); BR-55 y la reutilización de resultados derivados dependen de esa distinción
     - Revisar el campo al decidir UC-42 y Q4 (autoridad del modelo de casos de uso y del Responsable); redacción posible: «un job es una unidad de trabajo persistida; cada ejecución del procesamiento se registra como un job enlazado al proyecto», coherente con su paso 5

.. _requirements-traceability-12-candidatos-funcionales-de-investigacion:

12. Candidatos funcionales de investigación A-01 a G-08
-------------------------------------------------------

Contraste individual de las 56 actividades candidatas de la instrucción ehangor 1.4.1 (§36 y §37) con los casos de uso, los flujos, los FR, las reglas, los SUP y las capacidades vigentes. Los identificadores ``A-01`` a ``G-08`` son **solo de control de cobertura** de esa instrucción: no son identificadores de ehangor y no deben confundirse con las ambigüedades ``A-NN`` del modelo conceptual, las divergencias ``B-NN`` y las brechas ``G-NN`` del modelo de comportamiento ni las decisiones ``D-N``. **Ningún candidato se convierte en caso de uso canónico** y ninguna disposición aprueba un flujo: un flujo alternativo «propuesto» sigue pendiente del Responsable aunque cubra un candidato.

12.1 Método
~~~~~~~~~~~

- **Criterio:** una relación solo se establece si coinciden el propósito, el actor (siempre el User), el comportamiento y el resultado; la coincidencia de nombre no basta (§37). Se leyeron íntegras las especificaciones de UC-02, UC-03, UC-06, UC-08, UC-09, UC-15, UC-18, UC-22, UC-24, UC-25 y UC-33 a UC-43, el catálogo de FR, las reglas BR-18, BR-29, BR-31, BR-52 y BR-55 y los SUP citados (configuración ``6c8fa8f``).
- **«Corresponde a»** usa las clases del §37 (caso de uso existente, flujo principal, flujo alternativo, excepción, extensión, requisito funcional, regla, requisito suplementario, operación interna, capacidad transversal, nuevo candidato justificado, no aplicable).
- **Disposición:** el vocabulario de la instrucción, §134 (``ALREADY_COVERED``, ``EXTENDS_EXISTING``, ``NEW_CANDIDATE``, ``CONFLICT``, ``NOT_APPLICABLE``, ``DEFERRED``, ``UNVERIFIED``). ``ALREADY_COVERED`` significa que el comportamiento está **especificado**, no que esté aprobado ni implementado; ``DEFERRED`` significa que depende de una capacidad candidata (C19) o de un caso de uso candidato (UC-42).
- **Evidencia de referencias:** lo que procede de VoiceBlueprintPro (``e9a2a63``) y de los reproductores multimedia se toma de los hallazgos de los agentes ``vbp`` y ``playback`` de la misma ejecución (observación de código con ruta y línea en sus documentos); las líneas de VoiceBlueprintPro sobre marcas de tiempo nulas en la transcripción (``backend/api/routers/capture.py``, función ``_timing``) y el glosario automático de la traducción (``backend/api/routers/dub_translate.py``) se comprobaron además en esta asignación.

12.2 Disposición individual
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Actividad candidata
     - Contraste (propósito, actor, comportamiento y resultado)
     - Corresponde a (§37)
     - Autoridad relacionada
     - Disposición
   * - ``A-01``
     - Incorporar contenido desde un archivo local
     - El User quiere que un archivo que ya tiene forme parte del producto sin obtenerlo de un sitio. Hoy un archivo local solo entra como entrada de una operación (UC-33 paso 1 y paso 4) o como elemento de una colección (UC-40, «medio local»); no hay flujo que lo registre como contenido con identidad y su identidad está pendiente (modelo conceptual, Q5)
     - Flujo alternativo de entrada de UC-33 y UC-40; capacidad C01 o C04 por decidir
     - UC-33 pasos 1 y 4; UC-40 flujo básico; FR-33.4; C01, C04, C17
     - ``EXTENDS_EXISTING``
   * - ``A-02``
     - Obtener contenido desde una fuente externa autorizada
     - Mismo actor, propósito y resultado que el alcance aceptado: el contenido pedido queda obtenido; el acceso legítimo con credenciales del User es UC-19
     - Caso de uso existente (flujo principal)
     - UC-02, UC-03 (flujos básicos implementados), UC-19; FR-02.2 a FR-02.5, FR-03.2 a FR-03.12; BR-12; C01, C08
     - ``ALREADY_COVERED``
   * - ``A-03``
     - Obtener las pistas de audio disponibles
     - Consultar los formatos está en UC-15 (paso 4) y elegir una pista preferida, en UC-18 A9 y SUP-U06; obtener **varias** pistas de audio del mismo contenido como resultados distintos no está en ningún flujo (UC-03 A17 solo cubre capítulos y secciones)
     - Flujo alternativo de UC-03 (varios resultados, D-15) y de UC-15
     - UC-15 paso 4 (FR-15.4), UC-18 A9, UC-03 A17; SUP-U06; BR-29; D-15; C01, C02
     - ``EXTENDS_EXISTING``
   * - ``A-04``
     - Obtener los subtítulos disponibles
     - UC-24 obtiene y conserva los subtítulos del sitio en los idiomas elegidos (A1 automáticos); UC-15 A4 lista los idiomas; UC-02 A7 y UC-03 A16 los obtienen junto con el contenido
     - Caso de uso existente (flujo principal y alternativos)
     - UC-24 (FR-24.2 a FR-24.4), UC-15 A4, UC-02 A7, UC-03 A16; BR-29; C02
     - ``ALREADY_COVERED``
   * - ``A-05``
     - Reproducir contenido multimedia
     - Abrir un resultado con otra aplicación es UC-25 A7 (aceptado). Reproducir dentro del producto no tiene caso de uso: C19 es candidata, sin necesidad propia, en H8 «por cualificar»
     - Capacidad candidata (C19); abrir con otra aplicación: flujo de UC-25
     - UC-25 A7; C19, C04; hoja de ruta H8
     - ``DEFERRED``
   * - ``A-06``
     - Seleccionar idioma de audio
     - Al obtener: preferencia de pista de audio en UC-18 A9 y SUP-U06 (cubierto). Al reproducir: cambiar de pista conservando la posición no tiene caso de uso (C19)
     - Flujo de UC-18 (obtención); comportamiento de C19 (reproducción)
     - UC-18 A9; SUP-U06; C19
     - ``EXTENDS_EXISTING``
   * - ``A-07``
     - Seleccionar idioma de subtítulos
     - Al obtener: idiomas pedidos en UC-24 y preferencia en UC-18 A9 (cubierto). Al reproducir: elegir o cambiar la pista de subtítulos no tiene caso de uso (C19)
     - Flujo de UC-24 y UC-18 (obtención); comportamiento de C19 (reproducción)
     - UC-24, UC-18 A9; SUP-U06; C02, C19
     - ``EXTENDS_EXISTING``
   * - ``A-08``
     - Consultar la transcripción sincronizada
     - Necesita la transcripción con marcas de tiempo (UC-33 paso 6) **y** la reproducción; el resultado esperado (ver el segmento que suena) no lo produce ningún caso de uso
     - Comportamiento de C19 sobre un resultado de C16.1
     - UC-33 paso 6 (FR-33.6); C19, C16.1
     - ``DEFERRED``
   * - ``B-01``
     - Generar la transcripción completa
     - Mismo propósito, actor y resultado: texto completo con segmentos, marcas de tiempo, idioma y procedencia
     - Caso de uso existente (flujo principal)
     - UC-33 (FR-33.2 a FR-33.6); BR-55; C16.1
     - ``ALREADY_COVERED``
   * - ``B-02``
     - Importar una transcripción existente
     - UC-33 A2 ofrece obtener una transcripción **publicada por el sitio** (UC-24); UC-34 A3 acepta texto importado como entrada de la traducción. Registrar como transcripción un texto que el User ya tiene (con o sin tiempos) no es un flujo de UC-33, cuyo objetivo exige segmentos y marcas de tiempo
     - Flujo alternativo de UC-33 (propuesta); condición de entrada de UC-34
     - UC-33 A2, UC-34 A3, UC-24; BR-55; C16.1
     - ``EXTENDS_EXISTING``
   * - ``B-03``
     - Identificar hablantes
     - Mismo comportamiento que UC-33 A4: etiqueta de hablante por segmento si el motor lo admite, aviso previo si no
     - Flujo alternativo existente (propuesto)
     - UC-33 A4; C16.1
     - ``ALREADY_COVERED``
   * - ``B-04``
     - Consultar y buscar dentro de una transcripción
     - El objetivo de UC-33 dice «consultar», pero ningún flujo describe la consulta ni la búsqueda dentro del texto; UC-08 A6 busca jobs, no texto de un resultado
     - Requisito funcional candidato de UC-33 (consulta); búsqueda: C17
     - UC-33 objetivo; UC-08 A6 (contraejemplo); C16.1, C17; NEED-04
     - ``EXTENDS_EXISTING``
   * - ``B-05``
     - Revisar y corregir una transcripción
     - Mismo comportamiento que UC-33 A6: la corrección crea una revisión nueva y conserva la anterior (criterio 4)
     - Flujo alternativo existente (propuesto)
     - UC-33 A6; C16.1
     - ``ALREADY_COVERED``
   * - ``B-06``
     - Exportar una transcripción
     - Mismo comportamiento que UC-33 A8, como copia (BR-52)
     - Flujo alternativo existente (propuesto)
     - UC-33 A8; BR-52; C16.1
     - ``ALREADY_COVERED``
   * - ``B-07``
     - Navegar al segmento correspondiente del video
     - Los segmentos con tiempos existen (UC-33); posicionar la reproducción en un segmento necesita reproducción integrada, sin caso de uso
     - Comportamiento de C19
     - UC-33 paso 6; C19
     - ``DEFERRED``
   * - ``B-08``
     - Preservar la transcripción original y sus revisiones
     - UC-33 A6 conserva la revisión anterior y A7 registra qué segmentos cambiaron; BR-55 (3) comprueba la integridad. La revisión no tiene concepto propio (el borrador DC-23 es otra cosa: no publicado)
     - Flujos alternativos existentes (propuestos) y regla
     - UC-33 A6, A7; BR-55; DC-23 (contraejemplo); C16.1
     - ``ALREADY_COVERED``
   * - ``C-01``
     - Traducir una transcripción completa
     - Mismo propósito y resultado que UC-34 (segmentos y tiempos conservados)
     - Caso de uso existente (flujo principal)
     - UC-34 (FR-34.2 a FR-34.5); BR-55; C16.2
     - ``ALREADY_COVERED``
   * - ``C-02``
     - Traducir a múltiples idiomas
     - UC-34 A1: un job por idioma, independientes
     - Flujo alternativo existente (propuesto)
     - UC-34 A1; C16.2
     - ``ALREADY_COVERED``
   * - ``C-03``
     - Consultar texto original y traducido
     - UC-34 conserva la segmentación, lo que permite alinear original y traducción, pero ningún flujo presenta ambos; el resultado buscado es una consulta, no un resultado nuevo
     - Requisito funcional candidato (consulta) de UC-34
     - UC-34 paso 4 (FR-34.4); C16.2; C19 si se consulta con el medio
     - ``EXTENDS_EXISTING``
   * - ``C-04``
     - Aplicar criterios de traducción técnica
     - Ni UC-34 ni ninguna regla distinguen el propósito de la traducción ni criterios de fidelidad, terminología o integridad; BR-55 (1) admite atributos de la especificación «por operación», sin enumerar el propósito
     - Atributo de la especificación de UC-34 (BR-55, 1) y requisito suplementario de calidad candidato
     - UC-34 paso 1; BR-55; C16.2
     - ``EXTENDS_EXISTING``
   * - ``C-05``
     - Administrar un glosario
     - Ningún caso de uso ni concepto. Evidencia en referencias: glosario por proyecto (VoiceStudio, citado en UC-42; VoiceBlueprintPro, ``glossary_terms`` y glosario manual y automático en la traducción). Propósito propio del User: fijar la terminología entre traducciones
     - Nuevo candidato justificado (flujo de UC-42 o entrada de UC-34); concepto candidato para el modelo conceptual
     - UC-42 (origen), UC-34; C16.2, C16.8
     - ``NEW_CANDIDATE``
   * - ``C-06``
     - Revisar y corregir traducciones
     - UC-34 A7 (nueva revisión) y UC-38 A1 (corrección que invalida solo lo posterior)
     - Flujos alternativos existentes (propuestos)
     - UC-34 A7, UC-38 A1; C16.2
     - ``ALREADY_COVERED``
   * - ``C-07``
     - Importar una traducción externa
     - UC-34 A6: el User aporta la traducción; se alinea y se registra con esa procedencia
     - Flujo alternativo existente (propuesto)
     - UC-34 A6; C16.2
     - ``ALREADY_COVERED``
   * - ``C-08``
     - Exportar traducciones
     - UC-34 no tiene flujo de exportación (UC-33 A8 y UC-35 A5 sí); solo A2 exporta como subtítulos a través de UC-36. BR-52 ya define la operación «exportar» para cualquier resultado: es una omisión del caso de uso, no una regla nueva
     - Flujo alternativo omitido en UC-34
     - UC-34 A2; UC-33 A8, UC-35 A5 (análogos); BR-52; C16.2
     - ``EXTENDS_EXISTING``
   * - ``D-01``
     - Generar subtítulos desde una transcripción
     - Mismo propósito y resultado que UC-36
     - Caso de uso existente (flujo principal)
     - UC-36 (FR-36.2 a FR-36.5); C16.4
     - ``ALREADY_COVERED``
   * - ``D-02``
     - Generar subtítulos traducidos
     - UC-36 admite una traducción como entrada y UC-34 A2 traduce subtítulos sin repetir la transcripción
     - Caso de uso existente y flujo alternativo
     - UC-36 precondición, UC-34 A2; C16.2, C16.4
     - ``ALREADY_COVERED``
   * - ``D-03``
     - Revisar la sincronización de subtítulos
     - UC-36 A4: desplazar o estirar tiempos de una línea, una selección o todo el archivo
     - Flujo alternativo existente (propuesto)
     - UC-36 A4; C16.4
     - ``ALREADY_COVERED``
   * - ``D-04``
     - Exportar subtítulos
     - UC-36 paso 4 escribe el archivo como resultado reclamado y A5 admite otros formatos
     - Caso de uso existente (flujo principal y alternativo)
     - UC-36 paso 4 (FR-36.4), A5; C16.4
     - ``ALREADY_COVERED``
   * - ``D-05``
     - Visualizar subtítulos bilingües
     - Ver dos idiomas a la vez durante la reproducción necesita C19; producir un archivo con dos idiomas sería un formato de UC-36 A5, sin flujo. Referencias: segunda pista de subtítulos simultánea en reproductores (hallazgos del agente ``playback``) y exportación ``dual`` en VoiceBlueprintPro (hallazgos del agente ``vbp``)
     - Comportamiento de C19; formato candidato de UC-36
     - UC-36 A5; C19, C16.4
     - ``DEFERRED``
   * - ``D-06``
     - Importar subtítulos existentes
     - UC-36 A1 (validar y ajustar sin generar) y UC-34 A2
     - Flujo alternativo existente (propuesto)
     - UC-36 A1, UC-34 A2; C16.4
     - ``ALREADY_COVERED``
   * - ``E-01``
     - Generar audio desde texto traducido
     - UC-37 acepta un texto, una traducción o unos subtítulos
     - Caso de uso existente (flujo principal)
     - UC-37 (FR-37.2 a FR-37.5); C16.5
     - ``ALREADY_COVERED``
   * - ``E-02``
     - Seleccionar una voz
     - UC-37 paso 1 y UC-38 paso 1; voces reutilizables en UC-43 (candidato)
     - Paso del flujo principal
     - UC-37 paso 1, UC-38 paso 1, UC-43; C16.5
     - ``ALREADY_COVERED``
   * - ``E-03``
     - Asignar voces a diferentes hablantes
     - UC-38 elige «la voz» (una) y UC-33 A4 etiqueta hablantes, pero ningún flujo asigna una voz por hablante. Una voz por hablante **diseñada o elegida** está dentro del dominio; una voz clonada del hablante original está fuera (visión, §9)
     - Flujo alternativo de UC-38 (propuesta), con exclusión de la clonación
     - UC-38 paso 1, UC-33 A4, UC-43; C16.6
     - ``EXTENDS_EXISTING``
   * - ``E-04``
     - Generar pistas de audio en diferentes idiomas
     - UC-38 dobla «a un idioma»; A7 publica también la pista de voz como resultado. Varias pistas se obtienen repitiendo UC-38 por idioma, con reutilización de la transcripción (BR-55)
     - Caso de uso existente repetido y flujo alternativo
     - UC-38 A7, UC-34 A1; BR-55; C16.6
     - ``ALREADY_COVERED``
   * - ``E-05``
     - Preservar música y sonido ambiental
     - UC-38 paso 5 mezcla la voz con el fondo si se pidió y A4 cambia la pista de fondo; la separación del fondo es una operación interna sin mecanismo elegido
     - Paso del flujo principal; operación interna
     - UC-38 paso 5 (FR-38.5), A4; C16.6
     - ``ALREADY_COVERED``
   * - ``E-06``
     - Revisar la sincronización del audio generado
     - UC-38 A3 (cambiar la sincronización de segmentos) y UC-37 A2 (ajustar a una duración)
     - Flujos alternativos existentes (propuestos)
     - UC-38 A3, UC-37 A2; C16.5, C16.6
     - ``ALREADY_COVERED``
   * - ``E-07``
     - Regenerar segmentos modificados
     - UC-37 A4, UC-38 A1 y A3: solo se rehace lo afectado
     - Flujos alternativos existentes (propuestos)
     - UC-37 A4, UC-38 A1, A3; BR-55; C16.5, C16.6
     - ``ALREADY_COVERED``
   * - ``E-08``
     - Escuchar el video con el audio generado
     - El medio doblado es un resultado del job (UC-38 paso 6) y UC-25 A7 abre un resultado con otra aplicación, pero UC-25 se titula «resultados descargados» y no declara que alcance a los resultados derivados; dentro del producto es C19
     - Flujo de UC-25 (alcance por aclarar); comportamiento de C19
     - UC-25 A7, UC-38 paso 6 (FR-38.6); BR-29; C04, C19
     - ``EXTENDS_EXISTING``
   * - ``E-09``
     - Exportar pistas de audio
     - UC-37 escribe el audio como resultado y UC-38 A7 publica la pista de voz; exportar es la operación de BR-52
     - Flujos existentes y regla
     - UC-37 paso 5, UC-38 A7, A5; BR-52; C16.5, C16.6
     - ``ALREADY_COVERED``
   * - ``E-10``
     - Exportar contenido con múltiples pistas de audio
     - UC-38 compone un medio doblado en un idioma; un contenedor con la pista original y varias traducidas no está descrito. Referencia: MP4 multipista en VoiceBlueprintPro (hallazgos del agente ``vbp``); remultiplexar sin recodificar (hallazgos del agente ``playback``)
     - Flujo alternativo de UC-38 (varios outputs, D-15)
     - UC-38 A5, A7; D-15; SUP-M01; C16.6
     - ``EXTENDS_EXISTING``
   * - ``F-01``
     - Generar un resumen
     - Mismo propósito y resultado que UC-35
     - Caso de uso existente (flujo principal)
     - UC-35 (FR-35.2 a FR-35.5); C16.3
     - ``ALREADY_COVERED``
   * - ``F-02``
     - Identificar temas y capítulos
     - UC-35 A2 usa los capítulos del medio o una segmentación del texto **para resumir**; los capítulos del sitio se obtienen con UC-02 A11 y UC-15 A6. Producir capítulos o temas como resultado propio no tiene flujo
     - Flujo alternativo de UC-35 (propuesta)
     - UC-35 A2, A3; UC-02 A11, UC-15 A6; C16.3, C02
     - ``EXTENDS_EXISTING``
   * - ``F-03``
     - Extraer términos técnicos
     - Sin caso de uso; su resultado alimenta el glosario (C-05) y la traducción técnica (C-04). La extracción automática de glosario existe en VoiceBlueprintPro como etapa de la traducción (hallazgos del agente ``vbp``)
     - Nuevo candidato justificado, ligado a C-05
     - UC-34; C16.2, C16.3
     - ``NEW_CANDIDATE``
   * - ``F-04``
     - Generar notas de estudio
     - Resultado textual derivado con referencias a segmentos, como UC-35 A3 (ideas principales); difiere en el propósito (estudio), no en el comportamiento
     - Tipo de resumen de UC-35 (paso 1)
     - UC-35 paso 1, A3; C16.3
     - ``EXTENDS_EXISTING``
   * - ``F-05``
     - Generar documentos bilingües
     - Representación conjunta de una transcripción y su traducción alineadas por segmento (UC-34 conserva la segmentación); es una exportación (BR-52) que UC-34 no describe (C-08)
     - Formato de exportación candidato de UC-34
     - UC-34 paso 4; BR-52; C16.2
     - ``EXTENDS_EXISTING``
   * - ``F-06``
     - Buscar información entre múltiples transcripciones
     - NEED-04 pide localizar; la trazabilidad (§11.4) registra que ningún caso de uso localiza un contenido o un resultado por lo que es; C17 incluye «localizar» en su propósito sin caso de uso que lo haga
     - Nuevo candidato justificado dentro de C17 (no un caso de uso canónico)
     - C17; NEED-04; UC-40
     - ``NEW_CANDIDATE``
   * - ``F-07``
     - Relacionar contenido multimedia con documentos derivados
     - La procedencia se registra (UC-33 a UC-38, BR-55) y una colección puede reunir contenido y resultados (UC-40), pero ningún caso de uso tiene como objetivo consultar la procedencia (trazabilidad, §11.4)
     - Requisito funcional candidato (consulta de procedencia)
     - UC-33 paso 6, UC-40, UC-09 A6; BR-55; C04, C17
     - ``EXTENDS_EXISTING``
   * - ``F-08``
     - Consultar referencias al contenido original
     - UC-35 paso 5 y criterio 3: el resumen cita segmentos existentes; ir del segmento al medio es C19
     - Paso del flujo principal; navegación en C19
     - UC-35 paso 5 (FR-35.5); C16.3, C19
     - ``EXTENDS_EXISTING``
   * - ``G-01``
     - Crear proyectos
     - Coincide con el objetivo de UC-42, que sigue **candidato**; su aprobación depende del Responsable y de Q4, con la contradicción DV-12 («un job es una ejecución») registrada (§11.5)
     - Caso de uso candidato
     - UC-42; DC-22; C16.8
     - ``DEFERRED``
   * - ``G-02``
     - Organizar contenido en colecciones
     - Mismo propósito y resultado que UC-40
     - Caso de uso existente (flujo principal)
     - UC-40 (FR-40.3); C17
     - ``ALREADY_COVERED``
   * - ``G-03``
     - Conservar los productos derivados
     - Cada operación publica su resultado con procedencia (UC-33 a UC-38) y purgar nunca borra archivos (BR-18)
     - Pasos del flujo principal y reglas
     - UC-33 a UC-38 (último paso); BR-18, BR-31, BR-55; C04, C16
     - ``ALREADY_COVERED``
   * - ``G-04``
     - Consultar el estado de procesamiento
     - UC-08 y UC-09 muestran cualquier job, pero los tipos de job y el avance por etapa o por segmento de un procesamiento (UC-38) no están descritos
     - Flujos de UC-08 y UC-09 (alcance por aclarar)
     - UC-08, UC-09 A6 (FR-08.3, FR-09.3); C03
     - ``EXTENDS_EXISTING``
   * - ``G-05``
     - Reanudar trabajos interrumpidos
     - UC-06 recupera la cola; UC-33 A5, UC-37 A3 y UC-38 A6 no repiten lo que tiene evidencia válida
     - Caso de uso existente y flujos alternativos
     - UC-06, UC-33 A5, UC-37 A3, UC-38 A6; BR-55; C05
     - ``ALREADY_COVERED``
   * - ``G-06``
     - Reutilizar resultados existentes
     - BR-55 (4) y el paso de búsqueda de reutilizables de UC-33 a UC-38 (A1 en UC-33)
     - Regla y pasos del flujo principal
     - BR-55; FR-33.2, FR-34.2, FR-36.2, FR-37.2, FR-38.2; C16
     - ``ALREADY_COVERED``
   * - ``G-07``
     - Consultar el historial de modificaciones
     - Las revisiones se crean (UC-33 A6, UC-34 A7) pero ningún flujo las consulta; «historial» es un concepto pendiente del modelo conceptual
     - Requisito funcional candidato de UC-33 y UC-34
     - UC-33 A6, UC-34 A7; C16.1, C16.2
     - ``EXTENDS_EXISTING``
   * - ``G-08``
     - Administrar modelos locales de procesamiento
     - Mismo propósito y resultado que UC-39
     - Caso de uso existente (flujo principal)
     - UC-39 (FR-39.2 a FR-39.6); C16.7
     - ``ALREADY_COVERED``

12.3 Sumas y reconciliación
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Disposición
     - A
     - B
     - C
     - D
     - E
     - F
     - G
     - Total
   * - ``ALREADY_COVERED``
     - 2
     - 5
     - 4
     - 5
     - 7
     - 1
     - 5
     - 29
   * - ``EXTENDS_EXISTING``
     - 4
     - 2
     - 3
     - 0
     - 3
     - 5
     - 2
     - 19
   * - ``NEW_CANDIDATE``
     - 0
     - 0
     - 1
     - 0
     - 0
     - 2
     - 0
     - 3
   * - ``CONFLICT``
     - 0
     - 0
     - 0
     - 0
     - 0
     - 0
     - 0
     - 0
   * - ``NOT_APPLICABLE``
     - 0
     - 0
     - 0
     - 0
     - 0
     - 0
     - 0
     - 0
   * - ``DEFERRED``
     - 2
     - 1
     - 0
     - 1
     - 0
     - 0
     - 1
     - 5
   * - ``UNVERIFIED``
     - 0
     - 0
     - 0
     - 0
     - 0
     - 0
     - 0
     - 0
   * - Total
     - 8
     - 8
     - 8
     - 6
     - 10
     - 8
     - 8
     - 56

**Reconciliación:** 29 + 19 + 3 + 5 = 56; ningún candidato queda sin disposición ni tiene dos. De los 29 ``ALREADY_COVERED``, 17 los cubre un flujo básico aceptado o una regla aprobada (``A-02``, ``A-04``, ``B-01``, ``C-01``, ``D-01``, ``D-02``, ``D-04``, ``E-01``, ``E-02``, ``E-05``, ``E-09``, ``F-01``, ``G-02``, ``G-03``, ``G-05``, ``G-06``, ``G-08``) y 12 solo flujos alternativos **propuestos** (``B-03``, ``B-05``, ``B-06``, ``B-08``, ``C-02``, ``C-06``, ``C-07``, ``D-03``, ``D-06``, ``E-04``, ``E-06``, ``E-07``): su cobertura depende de que el Responsable apruebe esos flujos. Los 5 ``DEFERRED`` dependen de C19 (``A-05``, ``A-08``, ``B-07``, ``D-05``) o de UC-42 (``G-01``). No hay ``CONFLICT``: las contradicciones encontradas son de los casos de uso entre sí (§12.5), no de un candidato con una autoridad; tampoco ``NOT_APPLICABLE`` (la clonación de voz queda excluida **dentro** de ``E-03``) ni ``UNVERIFIED`` (todas las relaciones se apoyan en texto de autoridades leído).

**Los 3 ``NEW_CANDIDATE``** no son casos de uso: glosario (``C-05``) y extracción de términos (``F-03``) forman un mismo candidato funcional, ligado a la traducción técnica (``C-04``) y a UC-42; la búsqueda entre transcripciones (``F-06``) amplía C17, cuyo propósito ya incluye «localizar», y atiende NEED-04. Su incorporación necesita la decisión del Responsable y el fundamento de una necesidad (visión, principio 1).

**Por capacidad** (un candidato puede citar varias): C16 o una de sus subcapacidades aparece en 42 de los 56; C19 en 9 (``A-05`` a ``A-08``, ``B-07``, ``C-03``, ``D-05``, ``E-08``, ``F-08``), ninguno con caso de uso; C04 y C17 en 5 cada una; C02 en 4; C01 en 3; C03, C05 y C08 en 1. El reparto confirma que la cobertura funcional del procesamiento es amplia en especificación y que el hueco está en el **consumo** (C19) y en el **aprovechamiento** (búsqueda y procedencia).

.. _requirements-traceability-124-casos-de-uso-relacionados:

12.4 Casos de uso relacionados: contratos recuperados
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Contratos tal como están en sus especificaciones (§38); el nombre en inglés es el del archivo de la especificación. «Flujos» cuenta alternativos y excepciones del verificador; «FR» son los derivados del flujo básico. UC-42 **conserva** su condición de candidato.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - UC
     - Nombre (especificación · archivo)
     - Estado
     - Objetivo (resumen fiel)
     - Flujo básico y FR
     - Candidatos que cubre
   * - UC-33
     - Transcribir un medio · ``transcribe-media``
     - Aceptado (2.7.0): objetivo y flujo básico; A1 a A9 y E1 a E3 propuestos
     - Texto hablado de un audio o video, con segmentos y marcas de tiempo, consultable, corregible, exportable y reutilizable
     - 6 pasos; FR-33.2 a FR-33.6
     - ``B-01``, ``B-03``, ``B-05``, ``B-06``, ``B-08``; parcial ``A-01``, ``B-02``, ``B-04``, ``G-07``
   * - UC-34
     - Traducir una transcripción · ``translate-transcript``
     - Aceptado (2.7.0); A1 a A7 y E1, E2 propuestos
     - Texto en otro idioma desde una transcripción, unos subtítulos o un texto, con segmentación y tiempos cuando existen
     - 5 pasos; FR-34.2 a FR-34.5
     - ``C-01``, ``C-02``, ``C-06``, ``C-07``, ``D-02``; parcial ``C-03``, ``C-04``, ``C-08``, ``F-05``
   * - UC-35
     - Resumir el contenido de un medio · ``summarize-media-content``
     - Aceptado (2.7.0); A1 a A5 y E1 propuestos
     - Resumen general, por secciones o de ideas principales, en el idioma y nivel pedidos, con referencias a segmentos
     - 5 pasos; FR-35.2 a FR-35.5
     - ``F-01``; parcial ``F-02``, ``F-04``, ``F-08``
   * - UC-36
     - Generar subtítulos · ``generate-subtitles``
     - Aceptado (2.7.0); A1 a A7 y E1, E2 propuestos
     - Subtítulos sincronizados desde una transcripción o traducción, ajustados, exportados o incorporados a un medio
     - 5 pasos; FR-36.2 a FR-36.5
     - ``D-01`` a ``D-04``, ``D-06``; parcial ``D-05``
   * - UC-37
     - Generar voz · ``generate-speech``
     - Aceptado (2.7.0); A1 a A5 y E1, E2 propuestos
     - Audio hablado desde un texto, con idioma, voz e indicaciones de pronunciación, velocidad y pausas
     - 5 pasos; FR-37.2 a FR-37.5
     - ``E-01``, ``E-02``, ``E-06``, ``E-07``, ``E-09``
   * - UC-38
     - Doblar un medio · ``dub-media``
     - Aceptado (2.7.0); A1 a A7 y E1, E2 propuestos
     - Versión con la voz en otro idioma, sincronizada con el original, reutilizando las partes existentes
     - 6 pasos; FR-38.2 a FR-38.6
     - ``E-04``, ``E-05``, ``E-06``, ``E-07``; parcial ``E-03``, ``E-10``
   * - UC-39
     - Administrar modelos de inferencia · ``manage-inference-models``
     - Aceptado (2.7.0); A1 a A8 y E1 a E4 propuestos
     - Consultar, obtener, verificar, actualizar, seleccionar y eliminar modelos con compatibilidad, tamaño y licencia
     - 6 pasos; FR-39.2, FR-39.4 a FR-39.6
     - ``G-08``
   * - UC-40
     - Administrar colecciones de medios · ``manage-media-collections``
     - Aceptado (2.7.0); A1 a A6 y E1 propuestos
     - Agrupar contenidos remotos, locales, resultados y pendientes en colecciones con nombre y orden, sin descargarlos
     - 4 pasos; FR-40.3
     - ``G-02``; parcial ``A-01``, ``F-07``
   * - UC-42
     - Administrar proyectos de procesamiento · ``manage-processing-projects``
     - **Candidato** (2.7.0)
     - Guardar el contexto de un procesamiento (entradas, preferencias, borradores, voz, pistas) para continuarlo y volver a ejecutarlo
     - 5 pasos; FR-42.3
     - ``G-01`` (diferido); origen del glosario (``C-05``)
   * - UC-43
     - Administrar voces · ``manage-voices``
     - Candidato (2.7.0)
     - Mantener voces reutilizables, predefinidas o diseñadas por atributos, sin clonación
     - 4 pasos; FR-43.2
     - Apoyo de ``E-02`` y ``E-03``
   * - UC-02, UC-03
     - Encolar contenido · ``enqueue-media``; Descargar un contenido · ``download-single-media``
     - Aceptados; flujos básicos implementados
     - Contenido en la cola con sus opciones; contenido descargado sin vigilancia
     - FR-02.2 a FR-02.5; FR-03.2 a FR-03.12
     - ``A-02``; parcial ``A-03`` (UC-03 A17)
   * - UC-15
     - Consultar un contenido antes de encolarlo · ``inspect-media-before-enqueueing``
     - Aceptado; sin implementar
     - Saber qué contiene una URL (formatos, calidades, entradas) sin descargar
     - FR-15.2 a FR-15.5
     - Parcial ``A-03`` (paso 4), ``A-04`` (A4), ``F-02`` (A6)
   * - UC-18
     - Administrar perfiles de descarga · ``manage-download-profiles``
     - Aceptado; A10 propuesto (2.7.0)
     - Preferencias de descarga con nombre, reutilizables; A9 idiomas de audio y subtítulos; A10 preferencias de procesamiento
     - FR-18.2, FR-18.3
     - Parcial ``A-06``, ``A-07``
   * - UC-24
     - Obtener la información complementaria de un contenido · ``retrieve-supplementary-media-information``
     - Aceptado; sin implementar
     - Subtítulos del sitio (también automáticos), descripción, metadatos, miniatura e ``info.json``, sin el medio
     - FR-24.2 a FR-24.4
     - ``A-04``; parcial ``A-07``, ``B-02`` (UC-33 A2)
   * - UC-25
     - Administrar los resultados descargados · ``manage-downloaded-media``
     - Aceptado; parcial
     - Qué produjo cada job, dónde, qué falta; abrir (A7), compartir (A8), exportar (A9, A10)
     - FR-25.2, FR-25.3
     - Parcial ``A-05``, ``E-08``
   * - UC-06, UC-08, UC-09
     - Recuperar la cola · ``recover-and-resume-queue``; Listar jobs · ``list-jobs``; Ver un job · ``show-job``
     - Aceptados; flujos básicos implementados
     - Continuar tras un cierre; ver el estado de la cola y de un job
     - FR-06.2 a FR-06.5; FR-08.2, FR-08.3; FR-09.2, FR-09.3
     - ``G-05``; parcial ``G-04``
   * - UC-22, UC-23
     - Exportar e importar la cola y el historial · ``export-and-import-queue``; Respaldar y restaurar la cola · ``back-up-and-restore-queue``
     - Aceptados; UC-23 parcial
     - Llevar jobs e historial a otra instalación; copia coherente del estado
     - FR-22.2 a FR-22.7; FR-23.2, FR-23.3
     - Ninguno directamente; la portabilidad de resultados derivados entre equipos (escenario de referencia, paso 19) no está en su alcance

.. _requirements-traceability-125-cobertura-omisiones-y-contradicciones:

12.5 Cobertura, omisiones, contradicciones y dependencias
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Entrada para la reconciliación semántica de la 1.5.0; **ningún caso de uso se modifica aquí** (autoridad de las especificaciones y del Responsable).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Hallazgo
     - Casos de uso
     - Propuesta y autoridad
   * - Omisión
     - UC-34 no tiene flujo de exportación, mientras UC-33 (A8) y UC-35 (A5) sí; BR-52 ya define exportar para cualquier resultado
     - UC-34
     - Flujo «Exportar» en UC-34 como copia (BR-52), con formatos de texto, subtítulos y documento bilingüe (``C-08``, ``F-05``)
   * - Omisión
     - Ningún flujo registra como transcripción un texto que el User ya tiene; UC-33 A2 solo obtiene la del sitio
     - UC-33, UC-34 A3
     - Flujo «Importar una transcripción» en UC-33, con procedencia «aportada por el User» y marcas de tiempo opcionales (``B-02``; §39 de la instrucción 1.4.1 en el :doc:`modelo de capacidades </analysis/capabilities>`, §14.1)
   * - Contradicción
     - El objetivo de UC-33 exige «segmentos y marcas de tiempo»; UC-34 A3 admite texto sin tiempos y la instrucción 1.4.1 (§39) reconoce transcripciones útiles sin ellos
     - UC-33, UC-34
     - Tratar las marcas de tiempo como atributo de la transcripción (temporizada o no) y declarar qué operaciones las exigen (UC-36, UC-38, C19)
   * - Omisión
     - UC-38 elige «la voz» (una) aunque UC-33 A4 distingue hablantes
     - UC-38, UC-33, UC-43
     - Flujo «Una voz por hablante» en UC-38, con voces elegidas o diseñadas (UC-43) y la clonación excluida (visión, §9) (``E-03``)
   * - Omisión
     - UC-38 compone un medio en un idioma; un contenedor con la pista original y varias traducidas no está descrito
     - UC-38
     - Ampliar A7 o añadir un flujo de composición multipista sin recodificar lo que no cambia (``E-10``; SUP-M01; D-15)
   * - Ambigüedad de alcance
     - UC-25 «resultados descargados» frente a los resultados derivados, que también son resultados de un job con reclamación (UC-36 paso 4, UC-37 paso 5, UC-38 paso 6; BR-29)
     - UC-25, UC-33 a UC-38
     - Declarar si UC-25 (abrir, compartir, exportar, eliminar) alcanza a los resultados derivados o si cada operación tiene sus flujos (``E-08``); relacionado con la ambigüedad «resultado, información complementaria, información derivada» (§11.3)
   * - Ambigüedad de alcance
     - UC-08 y UC-09 muestran «tipo» de job; los tipos y el avance por etapa de un procesamiento no están definidos
     - UC-08, UC-09, UC-38
     - Precisar en la 1.5.0 los tipos de job de procesamiento (operación, DC-07) y el avance por etapa (``G-04``)
   * - Omisión
     - Las revisiones se crean (UC-33 A6, UC-34 A7) pero no se consultan ni tienen concepto
     - UC-33, UC-34
     - Flujo de consulta de revisiones; concepto «revisión de un resultado» propuesto al modelo conceptual (``B-08``, ``G-07``)
   * - Omisión
     - La traducción no distingue propósito (técnica, de estudio, para doblaje) ni criterios de calidad; UC-35 sí declara criterios de evaluación
     - UC-34, UC-38
     - Propósito como atributo de la especificación (BR-55, 1) y SUP de calidad candidato (``C-04``; §40 y §41 de la instrucción 1.4.1 en el :doc:`modelo de capacidades </analysis/capabilities>`, §14.2)
   * - Contradicción (ya registrada)
     - «Un job es una ejecución» en UC-42 frente a BR-55 (2) (DV-12)
     - UC-42
     - Sin cambio: §11.5
   * - Dependencia
     - UC-35 depende de UC-33 (A1); UC-36 de UC-33, UC-34 o UC-24; UC-38 compone UC-33, UC-34, UC-36 y UC-37 y usa voces de UC-43; UC-33 a UC-38 dependen de UC-39 para el procesamiento local y de BR-55 para la reutilización; UC-33 A2 depende de UC-24, que es un job de la cola; UC-40 A2 depende de UC-02
     - UC-24, UC-33 a UC-40, UC-43
     - Conservar como relaciones ``DEPENDS_ON`` en la reconciliación de la 1.5.0
   * - Hueco sin caso de uso
     - Reproducir en el producto, cambiar de pista o de subtítulos al reproducir, transcripción sincronizada y navegación (9 candidatos, todos de C19)
     - — (UC-25 A7 solo abre con otra aplicación)
     - Necesidad propuesta en el :doc:`modelo de capacidades </analysis/capabilities>`, §12; ningún caso de uso hasta que el Responsable decida
   * - Hueco sin caso de uso
     - Localizar contenido o resultados por lo que dicen (búsqueda entre transcripciones) y consultar la procedencia
     - — (C17, NEED-04)
     - Candidato dentro de C17 (``F-06``, ``F-07``); ya registrado como necesidad insuficientemente cubierta (§11.4)

.. _requirements-traceability-13-candidatos-funcionales-en-la-1-4-2:

13. Candidatos funcionales A-01 a G-08 en la 1.4.2 (§124)
---------------------------------------------------------

Recuperación de la disposición individual del §12 sin repetir su evaluación (§124 de la instrucción ehangor 1.4.2). Se distinguen siete clases de cobertura dentro de las cuatro disposiciones vigentes, se registra la evidencia nueva que toca a algún candidato con el formato del §162 de esa instrucción y se entregan las propuestas para la 1.5.0. **Ninguna disposición cambia, ningún flujo propuesto se aprueba y ningún caso de uso se modifica.**

.. _requirements-traceability-131-clases-de-cobertura:

13.1 Clases de cobertura
~~~~~~~~~~~~~~~~~~~~~~~~

La clase se lee del texto del §12.2 («Contraste» y «Corresponde a»); no es una evaluación nueva. *Aceptada*: la cubre un flujo básico de un caso de uso aceptado o una regla aprobada (aunque sea en su orientación). *Mediante propuestas*: solo flujos alternativos propuestos. *Mixta*: aceptada en una parte del alcance y propuesta en otra. *Parcial*: una autoridad aceptada cubre una parte y el resto depende de otra capacidad o de una aclaración de alcance. *Ampliación*: hace falta un flujo, un requisito, un atributo o un formato que hoy no existe en un caso de uso existente.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase (§124)
     - Disposición del §12
     - Candidatos
     - Cantidad
   * - Cobertura vigente aceptada
     - ``ALREADY_COVERED``
     - ``A-02``, ``A-04``, ``B-01``, ``C-01``, ``D-01``, ``D-02``, ``D-04``, ``E-01``, ``E-02``, ``E-05``, ``E-09``, ``F-01``, ``G-02``, ``G-03``, ``G-06``, ``G-08``
     - 16
   * - Cobertura mixta
     - ``ALREADY_COVERED``
     - ``G-05``: aceptada para la obtención (UC-06, flujo básico implementado) y mediante propuestas para el procesamiento (UC-33 A5, UC-37 A3, UC-38 A6)
     - 1
   * - Cobertura mediante propuestas
     - ``ALREADY_COVERED``
     - ``B-03``, ``B-05``, ``B-06``, ``B-08``, ``C-02``, ``C-06``, ``C-07``, ``D-03``, ``D-06``, ``E-04``, ``E-06``, ``E-07``
     - 12
   * - Cobertura parcial
     - ``EXTENDS_EXISTING``
     - ``A-06``, ``A-07`` (obtención cubierta; reproducción en C19); ``E-08`` (UC-25 A7 abre con otra aplicación; alcance por aclarar); ``F-04`` (mismo comportamiento que UC-35 A3, otro propósito); ``F-08`` (UC-35 paso 5 cita segmentos; navegación en C19); ``G-04`` (UC-08 y UC-09 muestran cualquier job; tipos y avance por aclarar)
     - 6
   * - Ampliación
     - ``EXTENDS_EXISTING``
     - ``A-01``, ``A-03``, ``B-02``, ``B-04``, ``C-03``, ``C-04``, ``C-08``, ``E-03``, ``E-10``, ``F-02``, ``F-05``, ``F-07``, ``G-07``
     - 13
   * - Contradicción
     - ``CONFLICT``
     - Ninguno: la tensión nueva (§13.4) es entre flujos propuestos y una regla, y cualquiera de sus resoluciones cubre el propósito de ``B-08`` y ``E-07``
     - 0
   * - Diferimiento
     - ``DEFERRED``
     - ``A-05``, ``A-08``, ``B-07``, ``D-05`` (C19, D141-01); ``G-01`` (UC-42, Q4)
     - 5
   * - Candidato nuevo
     - ``NEW_CANDIDATE``
     - ``C-05`` y ``F-03`` (un mismo candidato funcional; :doc:`capacidades </analysis/capabilities>`, §15.2); ``F-06`` (C17; §15.3)
     - 3

**Reconciliación:** 16 + 1 + 12 = 29 ``ALREADY_COVERED``; 6 + 13 = 19 ``EXTENDS_EXISTING``; 29 + 19 + 0 + 5 + 3 = 56. La única diferencia con el §12.3 es que ``G-05``, contado allí entre los 17 de flujo básico aceptado, tiene una parte de su alcance cubierta solo por propuestas. ``D-02`` se apoya en la precondición de UC-36 (admite una traducción como entrada); la aceptación de la 2.7.0 nombra el objetivo y el flujo básico, de modo que considerar aceptada la precondición es inferencia.

.. _requirements-traceability-132-evidencia-nueva:

13.2 Evidencia nueva de la 1.4.2
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Candidato
     - Disposición anterior (1.4.1)
     - Evidencia nueva
     - Fundamento
     - Impacto
     - Disposición (1.4.2)
   * - ``F-06``
     - ``NEW_CANDIDATE``
     - OGAM (``25ed01f``): índice de texto completo que responde sin vectores; los fragmentos solo los consume el modelo de conversación (:doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §3 filas «Búsqueda» y «Generación de respuestas», §5; SR-03 y SR-04)
     - Localizar no exige generar (capacidades, §15.3)
     - Alcance precisado: la generación de respuestas (RAG) queda fuera de ``F-06``
     - ``NEW_CANDIDATE`` (sin cambio)
   * - ``C-05``, ``F-03``
     - ``NEW_CANDIDATE``
     - Clasificación del §125: configuración reutilizable y resultado derivado; ``Task`` de SmolChat no contiene glosario
     - Capacidades, §15.2; modelo conceptual, Q16
     - Dos naturalezas en un mismo candidato
     - ``NEW_CANDIDATE`` (sin cambio)
   * - ``B-08``, ``E-07``
     - ``ALREADY_COVERED`` (propuestas)
     - Tensión entre UC-33 A7, UC-37 A4 y UC-38 A3 y BR-55 (1)
     - Revisión o resultado distinto cubren el mismo propósito del Usuario
     - La forma de la cobertura depende también de Q18
     - ``ALREADY_COVERED`` (sin cambio)
   * - ``G-01``
     - ``DEFERRED``
     - Los escenarios B y D del §86 se atienden con colección, perfil y dos flujos, sin UC-42 (capacidades, §15.1)
     - UC-42 sigue candidato
     - Ninguno sobre el candidato; informa Q4
     - ``DEFERRED`` (sin cambio)
   * - ``E-03``
     - ``EXTENDS_EXISTING``
     - Un motor de voz de OGAM declara clonación de voz en sus pruebas (:doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>`, §4)
     - La clonación sigue fuera del dominio (visión, §9); la voz por hablante se atiende con voces elegidas o diseñadas
     - Ninguno
     - ``EXTENDS_EXISTING`` (sin cambio)
   * - ``G-08``
     - ``ALREADY_COVERED``
     - Residencia de modelos en memoria y descargas de OGAM (agentes ``ogam-resources`` y ``model-acquisition``)
     - Tener un modelo cargado en memoria no es administrar modelos (UC-39); no hay cobertura por similitud de nombres
     - Ninguno sobre el candidato
     - ``ALREADY_COVERED`` (sin cambio)
   * - ``G-05``
     - ``ALREADY_COVERED``
     - Ninguna; relectura del §12.2
     - Alcance mixto (§13.1)
     - Clase de cobertura precisada
     - ``ALREADY_COVERED`` (sin cambio)

Los candidatos de consumo (``A-05`` a ``A-08``, ``B-07``, ``D-05``, ``E-08``, ``F-08``) dependen de D141-01; la investigación de reproducción de la misma ejecución puede informarlos sin cambiar su disposición mientras el Responsable no decida.

.. _requirements-traceability-133-preguntas-del-modelo:

13.3 Preguntas del modelo conceptual relacionadas
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Preparadas en el :ref:`modelo conceptual, §9.1 <analysis-domain-model-91-preparacion-de-q9-a-q18>`: Q9 (``A-01``, ``B-02``, ``C-07``), Q10 (``E-04``, ``E-07``), Q11 (``B-05``, ``B-08``, ``C-06``, ``G-07``), Q12 (``G-01`` y escenarios del §86), Q13 (precondiciones de UC-33 a UC-35, UC-37 y UC-38), Q16 (``C-04``, ``C-05``, ``F-03``), Q17 (candidatos de C19), Q18 (``B-08``, ``E-07``).

.. _requirements-traceability-134-propuestas-para-la-1-5-0:

13.4 Propuestas para la 1.5.0
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Entrada para la reconciliación semántica; **ningún caso de uso ni regla se modifica aquí**.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Hallazgo
     - Casos de uso
     - Propuesta y autoridad
   * - Omisión
     - Ningún flujo pide una operación para todos los elementos de una colección; UC-40 A2 solo obtiene los pendientes
     - UC-40, UC-33 a UC-36
     - Flujo «procesar los elementos de una colección»: una petición por elemento con la misma especificación y reutilización (BR-55 (4)); Q12
   * - Omisión
     - UC-34 exige una entrada textual existente; traducir un contenido sin transcripción no tiene flujo, mientras UC-35 A1 sí crea la transcripción que falta
     - UC-34, UC-35
     - Flujo de UC-34 análogo a UC-35 A1; Q12
   * - Tensión
     - Reprocesar o regenerar una parte con otro modelo o con otra voz crea una «revisión» con segmentos de dos especificaciones, mientras BR-55 (1) identifica una especificación por el modelo y los atributos que afectan al resultado
     - UC-33 A7, UC-37 A4, UC-38 A3
     - Decidir Q18; recomendación del modelo conceptual: resultado distinto que reutiliza lo válido
   * - Omisión
     - Solo UC-34 A5 avisa antes de que la información salga del equipo; UC-33, UC-35, UC-37 y UC-38 admiten un proveedor sin ese aviso
     - UC-33 a UC-35, UC-37, UC-38
     - Regla candidata de aviso previo para toda salida a un tercero (NEED-07, NEED-11); Q13
   * - Ambigüedad de alcance
     - Las precondiciones de los casos de uso aceptados en la 2.7.0 (por ejemplo, «un proveedor configurado por el User») no están nombradas en la aceptación, que cubre objetivo y flujo básico
     - UC-33 a UC-38
     - Declarar si las precondiciones forman parte de lo aceptado; autoridad: Responsable y agente ``requirements``

.. _requirements-traceability-14-independencia-tecnologica-1-4-3:

14. Independencia tecnológica y aprovechamiento de la 1.4.2 (instrucción 1.4.3)
-------------------------------------------------------------------------------

Instrucción ehangor 1.4.3, Partes XX (§165 a §169) y XXII (§175 a §185). **Ningún caso de uso, requisito funcional, regla ni suplementario se modifica aquí**: se resume el inventario, se registra dónde retroalimentan los hallazgos de la 1.4.2 a las autoridades y se fija la frontera de la 1.5.0.

.. _requirements-traceability-141-requisitos-condicionados-por-tecnologia:

14.1 Requisitos condicionados por tecnología (resumen)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

El inventario completo, con texto afectado, perspectiva, tecnología, clase y transición propuesta de cada elemento, está en la :ref:`clasificación de requisitos, §6 <requirements-requirements-classification-6-requisitos-condicionados-por-tecnologia>`. Ochenta entradas cubren 149 identificadores: 1 necesidad, 9 comportamientos con la tecnología como sujeto o ejemplo, 7 restricciones legítimas, 5 decisiones enunciadas como requisito, 13 implementaciones, 31 mixtos, 14 dependientes de tecnología histórica y 0 sin fundamento.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Ejemplo del §167
     - Dónde aparece
     - Clase predominante
     - Transición predominante
   * - yt-dlp como definición de la adquisición
     - BR-02, BR-07, SUP-P05, SUP-P06, SUP-P09, SUP-R11, SUP-S01, FR-15.3, FR-30.2, FR-31.2, UC-15, UC-27, UC-30, UC-31, D-3; además la identidad del contenido por «extractor» en el dominio (modelo conceptual, §12.3, T-01)
     - Dependiente de tecnología histórica
     - Refinamiento o clarificación; sustitución para BR-07 y SUP-R11
   * - SQLite como definición de la persistencia
     - SUP-C04, SUP-R12, FR-23.2, FR-23.3, UC-23; «base de datos» en BR-30, BR-34, SUP-C10, SUP-P03
     - Dependiente de tecnología histórica (SUP-C04, SUP-R12, FR-23.x, UC-23)
     - Sustitución (SUP-C04); refinamiento (el resto)
   * - Python como definición del procesamiento
     - SUP-C01, SUP-S05, SUP-S06, BR-25, D-17
     - Mixto o implementación
     - División o retiro con sucesor
   * - Clase concreta como definición de una necesidad
     - FR-04.4 (``PlaylistContext``), eventos de FR-03 y FR-04, ``WORKER_CRASHED`` (SUP-R04)
     - Implementación
     - Refinamiento en la 1.5.0
   * - Servidor como condición universal de doblaje
     - **Ninguna autoridad lo establece** (comprobado). D-28 no lo establece: dice que no todas las funciones necesitan servicios externos y deja abiertas las modalidades local, remota, del proveedor del Usuario e híbrida; no dice nada del doblaje en particular. :doc:`ADR-0032 </architecture/decisions/adr-0032-reusable-engine-and-platform-capabilities>`, decisión 7 («No se construye un servidor»), se formuló para la ejecución del motor; su alcance frente al procesamiento es la decisión reservada R-A5, sin resolver
     - —
     - —; registro explícito en el :doc:`plan de continuidad </project-management/continuity-plan>`, §16.1

.. _requirements-traceability-142-aprovechamiento-de-la-1-4-2:

14.2 Aprovechamiento de los resultados de la 1.4.2 (§175 a §185)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Para cada hallazgo clave: dónde retroalimenta hoy a necesidades, requisitos, dominio, restricciones, riesgos o criterios (Inspeccionado en esas autoridades) y, donde no llega, dónde debería llegar (propuesta). No se inicia otra campaña de descubrimiento (§175).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Hallazgo clave
     - Dónde retroalimenta hoy
     - Dónde no llega
     - Propuesta (no aplicada)
   * - OGAM (§176): dependencias privadas, reproducibilidad, residencia, serialización, integridad de descargas, sustitución, procedencia, voz, Personal Mesh
     - Riesgos R-33, R-39, R-42, R-43, R-50, R-53, R-54, R-55, R-56 (OGP, RES, MA, LD); preguntas Q13 a Q15 del modelo conceptual (§9.1); D141-04 y D141-07
     - Necesidades y requisitos: ninguno, y es lo correcto mientras no haya implementación ni decisión. Ninguna implementación de OGAM se declara cualificada (código privado, plan de continuidad, §15.2) y ninguna autoridad de requisitos traslada porcentajes de memoria como constantes (búsqueda sin coincidencias)
     - Ninguna; mantener la disposición
   * - Model Residency (§177)
     - R-55, R-56; Q14 (§9.1); SUP-P10 (propuesto)
     - Ningún requisito aprobado; ningún gestor de residencia implementado (plan de continuidad, §15.2: diferido)
     - Ninguna: la cobertura de riesgo basta hasta diseñar la admisión (diseño, §18.4). Problema, necesidad (NEED-07), aplicabilidad y cualificación siguen separados
   * - Model Routing y sustitución (§178)
     - R-38 (registrar el modelo efectivo; LD-09, RES-05, SP-02), R-42 (*backend* efectivo), R-49 (no sustituir el destino en silencio); procedencia del resultado en el modelo conceptual (§2.10); Q13 (recomendación: nunca sustituir en silencio)
     - Requisitos: BR-55 (1) registra el *backend* en la ejecución, pero ningún requisito obliga a registrar el **modelo efectivo** en la procedencia del resultado ni a informar de una sustitución; ninguno distingue selección explícita, recomendación, selección automática, sustitución por incompatibilidad y por recursos insuficientes
     - Para la 1.5.0 (agente ``requirements``): regla candidata «la procedencia de un resultado derivado registra el modelo y la revisión que lo produjeron; una sustitución se informa y no rebaja los criterios de la operación sin aviso»; sin Model Router
   * - SmolChat-Android (§179)
     - R-33 (SC-LIFE-01, SC-GGUF-01), R-39 (SC-VAR-01: enlazado no es ejecución efectiva), R-54 (servidor HTTP expuesto, LD-10); entidad ``Task`` como perfil (modelo conceptual, §2.15; diccionario, perfil de procesamiento)
     - Criterios: la cualificación (D141-07) ya registra *backend* e ISA efectivos como dimensiones; ningún requisito lo exige todavía
     - Ninguna nueva: se integra con D141-07 (plan de continuidad, §16.1)
   * - Procesamiento de voz (§180): finalización no es completitud
     - R-45 (segmentación explícita, cobertura temporal, «un código 0 no prueba una transcripción válida»); R-38; IN-12 en el dominio exige resultados «verificados» para completar un job
     - Requisitos y criterios: BR-38 define la verificación del multimedia y de los complementarios, **no la de un resultado derivado**; ningún criterio de UC-33 comprueba la cobertura temporal ni la continuidad entre segmentos
     - Para la 1.5.0: criterio de UC-33 y condición de verificación de un resultado derivado temporizado (cobertura temporal de la entrada y continuidad entre segmentos); en D141-07, como criterio de aceptación además del WER (plan de continuidad, §15.1, integración posterior)
   * - Experimentos ASR (§181): sin superioridad general
     - D141-07 (todas las unidades ``EXECUTABLE_NOT_QUALIFIED``; McNemar p = 1,0); ningún UC de UC-33 a UC-43 nombra un modelo (clasificación, §6.3)
     - Ninguno: no hay modelo universal seleccionado en ninguna autoridad
     - Ninguna; no repetir experimentos para aumentar resultados
   * - Búsqueda y recuperación (§182): sin LLM obligatorio
     - Capacidades, §5 («no todo procesamiento con IA requiere un modelo de lenguaje») y :ref:`§15.3 <analysis-capabilities-153-busqueda-entre-transcripciones>` (SR-13: un segmento con su instante sin LLM); diccionario, §1.1 (buscar frente a RAG, SR-14); R-42 (SR-03, SR-10, SR-15)
     - Requisitos: ningún caso de uso de búsqueda (``F-06`` sin caso de uso)
     - Ninguna nueva; el caso de uso de búsqueda, si se crea en la 1.5.0, no exige un LLM
   * - Model2Vec (§183): correspondencia entre entrada y resultado
     - R-42 (SR-12, confirmado por ejecución); dominio: IN-05 en el nivel del resultado y RC-36 en el del segmento (modelo conceptual, §12.6)
     - Requisitos: ninguno exige la correspondencia como responsabilidad, cualquiera que sea el componente (SR-12, cobertura «No cubierta»)
     - Para la 1.5.0: criterio de integridad «cada resultado de un procesamiento por lotes se asocia a su entrada por identidad, no por posición en la salida», como condición de BR-55 (3) o de un SUP de integridad; sin mecanismo específico
   * - Reproducción multilingüe (§184): sin reproductor propio obligatorio
     - D141-01 (alcances A, B y C con secuencia, sin elegir reproductor); R-57; C19 candidata; Q17 condicionada
     - Ninguno: ninguna autoridad obliga a un reproductor propio
     - Ninguna
   * - Preservación del original (§185): BR-53, D-22
     - BR-52 (compartir, copiar, exportar, mover, reemplazar, eliminar); BR-53 (reemplazo solo por petición explícita, atómico: reversible hasta verificar); R-51 (conversión con pérdida en MP4); IN-14 e IN-15 en el dominio; D141-02 y D141-03
     - (1) BR-53 regula el reemplazo de **archivos**; su extensión a revisiones de resultados derivados es interpretación por decidir (Q11). (2) Ninguna regla trata la **transformación con pérdida** (convertir subtítulos a ``mov_text``, quemar): solo R-51 y D141-02 piden advertir. (3) La pregunta de D141-03 se formula con una opción de una herramienta (``--embed-subs``)
     - Distinción para la 1.5.0, sin opciones de herramientas: **preservación** (el original no cambia: BR-52), **transformación** (produce un resultado nuevo: UC-36 A6, UC-38 paso 6), **exportación** (copia: BR-52), **sustitución autorizada** (BR-53), **pérdida de información** (se advierte antes y nunca se aplica sobre el original sin petición explícita; regla candidata) y **reversibilidad** (el original sigue intacto hasta verificar lo nuevo: BR-53). D141-03 reformulada en el plan de continuidad, §16.1

.. _requirements-traceability-143-frontera-para-la-1-5-0:

14.3 Frontera para la 1.5.0 (§169)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La reconciliación semántica de la 1.5.0 parte, en este orden, de las autoridades del problema y solo después evalúa las realizaciones existentes. **El código no es autoridad superior a las necesidades** (§169): el inventario del §14.1 marca qué textos de requisitos son realización.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Orden (§169)
     - Autoridad de partida
     - Estado al cerrar la 1.4.3
     - Lo que condiciona su uso
   * - 1. Visión
     - :doc:`Visión </product/vision>`
     - Propuesta 2.1; principios candidatos
     - Ninguna tecnología seleccionada; «procesamiento local cuando resulte adecuado» es principio candidato, no modalidad obligatoria (§173)
   * - 2. Necesidades
     - NEED-01 a NEED-13
     - Declaradas; validación externa pendiente (U-01 a U-03)
     - Criterios de NEED-03 ligados a la instalación de la CLI (clasificación, §6)
   * - 3. Objetivos
     - OBJ-01 a OBJ-05
     - Candidatos
     - Criterios de OBJ-01 y OBJ-02 con la realización CLI (clasificación, §6)
   * - 4. Procesos
     - P1 a P6
     - Sin cambio
     - La entrada de P5 dice «resultados descargados» y excluye lo importado (propuesta a la autoridad de procesos en los hallazgos de la actividad)
   * - 5. Dominio
     - Modelo conceptual y diccionario
     - 28 conceptos, 39 relaciones, 16 invariantes, Q1 a Q21 (§12 del modelo)
     - Q9, Q11 (resto), Q13 (resto), Q18 y Q19 antes de reconciliar UC-33 a UC-40; T-01 a T-05 y DV-18
   * - 6. Comportamientos
     - UC, FR, BR
     - Inventariados (clasificación, §6)
     - Transiciones propuestas por elemento; ninguna aplicada
   * - 7. Restricciones
     - SUP; restricciones por plataforma
     - Inventariadas (clasificación, §6)
     - Decisiones enunciadas como requisito (SUP-C02, SUP-C03, SUP-C05) a sus ADR; SUP-C04 por sustituir
   * - Después: realizaciones existentes
     - Diseño, ADR, código ``ehangor/``
     - Realización histórica: su existencia no prueba que siga siendo adecuada
     - Se evalúan contra lo anterior; no lo definen
