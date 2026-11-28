.. _product-product-roadmap:

=========================
Hoja de ruta del producto
=========================

:Versión: 2.1 (instrucción ehangor 1.4.0, 2026-11-28: corregido el estado de UC-41 en §2 (contradicción C-6); H8 relacionado con la capacidad candidata C19; §7 relaciona la dirección de la visión 2.0 y las capacidades con los horizontes y registra las contradicciones. E3 no se replanifica). 2.0 (instrucción 2.7.0, 2026-11-26). 1.0 (instrucción 2.6.0).
:Responsabilidad: Gestión del producto (decide el Responsable del proyecto).
:Estado: orientación aprobada; **sin fechas**. Los horizontes ordenan por valor y dependencia; no son compromisos de calendario. El alcance de la primera entrega de §4 es una **propuesta**.

1. Qué es y qué no es
---------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Concepto
     - Qué es
     - Dónde
   * - Hoja de ruta del producto
     - Capacidades previstas, sus condiciones y sus horizontes
     - Este documento
   * - Entrega (*release*)
     - Conjunto de capacidades que se publica
     - §4
   * - Iteración
     - Trabajo autorizado y delimitado por alcance
     - :doc:`Plan de E3 </project-management/iteration-plan-e3>`
   * - EDT, paquete de trabajo, actividad, entregable
     - Descomposición del trabajo ejecutable
     - :ref:`Plan de E3, §12 <project-management-iteration-plan-e3-12-edt-y-lineas-base>`

La hoja de ruta **no** es una unidad de trabajo: un flujo «Futuro» del plan apunta a un horizonte de aquí y no cuenta como planificado.

.. _product-product-roadmap-2-alcance-del-producto:

2. Alcance del producto
-----------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Conjunto
     - Contenido
   * - Casos de uso aceptados
     - 38: UC-01 a UC-11 y UC-14 a UC-40 (:doc:`modelo de casos de uso </requirements/use-case-model>`)
   * - Ampliaciones aprobadas
     - Las de la 2.5.0 aceptadas en la 2.6.0 (UC-02, UC-05, UC-10, UC-14, UC-18 a UC-21, UC-25)
   * - Decisiones comerciales aprobadas
     - :ref:`Modelo de negocio, §3 <business-business-model-and-case-3-modelo-comercial-aprobado>`
   * - Candidato reconciliado
     - UC-41 (reconciliado en la 2.7.0 como «Adquirir acceso a la aplicación»; sigue candidato)
   * - Candidatos nuevos
     - UC-42, UC-43
   * - Propuestas pendientes de aprobación
     - Flujos alternativos y de excepción de UC-33 a UC-40; UC-18 A10; SUP-P10
   * - Capacidades condicionadas
     - UC-19 (perfiles de acceso, condicionado); plataformas móviles (viabilidad por cualificar)

.. _product-product-roadmap-3-horizontes:

3. Horizontes
-------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Horizonte
     - Contenido
     - Estado
     - Depende de
   * - H1. Motor y CLI de Windows
     - Unidades U1 a U16 de E3
     - E3 planificada; ejecución no autorizada
     - Autorización de E3
   * - H2. GUI de Windows
     - Mismos contratos públicos que la CLI (ADR-0032)
     - Futuro
     - H1
   * - H3. Android
     - Chaquopy como alternativa prioritaria (diseño, §18.9); SUP-C12, SUP-C13
     - Futuro; viabilidad por cualificar
     - H1; D-27
   * - H4. iOS
     - Integración por cualificar (diseño, §18.9)
     - Futuro; viabilidad por cualificar
     - H1; D-27
   * - H5. Procesamiento, primer grupo
     - UC-33 (transcribir), UC-36 (subtítulos), UC-39 (modelos); UC-18 A10; SUP-P10
     - Futuro (objetivos aceptados)
     - H1; contratos de §5
   * - H6. Procesamiento, segundo grupo
     - UC-34 (traducir), UC-35 (resumir), UC-37 (voz), UC-38 (doblar); candidatos UC-42 y UC-43
     - Futuro
     - H5; D-28
   * - H7. Organización
     - UC-40 (colecciones)
     - Futuro
     - H1
   * - H8. Reproducción integrada
     - Objetivo por cualificar: vista previa, reproducción en el producto, segundo plano, imagen en imagen, historial de reproducción. Abrir con otra aplicación ya está aceptado (UC-25 A7). Sin reproductor ni framework elegido. Capacidad candidata C19
     - Por cualificar
     - H2, H3 o H4
   * - H9. Acceso comercial
     - UC-41 (candidato); periodo inicial en todas las plataformas
     - Futuro
     - D-25 a D-27

.. _product-product-roadmap-4-alcance-propuesto-de-la-primera-entrega-de-windows:

4. Alcance propuesto de la primera entrega de Windows
-----------------------------------------------------

Propuesta de Gestión del producto; **no aprobada**.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Categoría
     - Contenido
     - Recomendación
   * - Comprometido antes
     - U1 a U12 de E3
     - Incluir
   * - Necesario para una entrega utilizable
     - U13 a U16 (modificación, prioridades, suscripciones, integración, privacidad, actualización)
     - Incluir
   * - Contratos arquitectónicos imprescindibles
     - Identidad portable y local, varios outputs, resultados derivados en la identidad (U3), contratos públicos (U4), dimensiones de recursos (U8), representación de URLs
     - Incluir en E3 aunque el procesamiento venga después
   * - IA que podría incorporarse
     - H5: UC-33, UC-36 y UC-39, con inferencia local
     - **Opcional:** en una iteración posterior a E3 dentro de la misma entrega, si el Responsable quiere una primera entrega con IA. Impacto: añade una iteración, la cualificación de un motor local en Windows x64 y la descarga de modelos; no cambia E3 si sus contratos ya están
   * - IA posterior
     - H6
     - Fuera de la primera entrega
   * - Comercial
     - Periodo inicial de 15 días en Windows
     - Requiere D-25 y D-27 antes de publicar; no bloquea E3
   * - Futuro
     - H2 a H4, H7 a H9
     - Fuera de la primera entrega

**Razón:** la transcripción, los subtítulos y los modelos son la base de las demás operaciones de procesamiento y tienen evidencia de ejecución local; incluirlos o no se decide al cerrar E3, sin rehacer E3.

5. Contratos que el procesamiento necesita de E3
------------------------------------------------

Identidad portable y local (BR-32), varios outputs por job (D-15), identidad de resultados derivados (BR-55), contratos públicos (U4) y dimensiones de recursos (U8). El :ref:`plan de E3, §12.3 <project-management-iteration-plan-e3-123-contratos-necesarios-antes-de-implementar>` dice cuáles deben estar definidos antes de cada unidad.

.. _product-product-roadmap-6-lineas-base-del-producto:

6. Líneas base del producto
---------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Línea base
     - Dónde
   * - Alcance del producto
     - §2
   * - Candidatos
     - Modelo de casos de uso, §4.3
   * - Alcance de entrega propuesto
     - §4
   * - Hoja de ruta posterior
     - §3
   * - Decisiones pendientes
     - :ref:`Registro de decisiones <project-management-governance-8-registro-de-decisiones>`

.. _product-product-roadmap-7-vision-capacidades-y-horizontes:

7. Visión, capacidades y horizontes
-----------------------------------

Relación de la dirección de la :ref:`visión 2.0, §8 <product-vision-4-capacidades-del-producto>` con las capacidades del :doc:`modelo de capacidades </analysis/capabilities>` y con los horizontes de §3 (1.4.0, §74). Los horizontes ordenan el trabajo futuro; no son restricciones de la visión ni la determinan.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dirección de la visión
     - Capacidades
     - Horizonte
     - Estado
   * - Obtener
     - C01, C02, C07, C14
     - H1
     - Aprobada; obtención básica implementada
   * - Conservar
     - C05, C12
     - H1
     - Aprobada; recuperación tras un cierre implementada
   * - Organizar
     - C04, C17
     - H1 (resultados), H7 (organización)
     - Objetivos aceptados; modelo de organización sin decidir
   * - Procesar y transformar (transcripción, subtitulado, traducción, resumen, voz, doblaje)
     - C16 y sus subcapacidades
     - H5, H6
     - Objetivos aceptados; condiciones comerciales pendientes (D-28)
   * - Reproducir
     - C19 (candidata)
     - H8
     - Por cualificar
   * - Aprovechar en varios contextos
     - C10 y las capacidades esenciales por contexto
     - H2 a H4
     - Orientación aprobada; viabilidad móvil por cualificar
   * - Otras transformaciones
     - Ninguna
     - Ninguno
     - Sin necesidad registrada: no se planifican

.. _product-product-roadmap-71-contradicciones:

7.1 Contradicciones y necesidades de actualización
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Se registran para decisión del Responsable; ninguna replanifica E3.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Hallazgo
     - Evidencia
     - Disposición
   * - UC-41 figuraba «pendiente de reconciliación» en §2 y «reconciliado en la 2.7.0» en el modelo de casos de uso (C-6)
     - Modelo de casos de uso, §4; modelo de negocio, versión 2.0
     - Corregido en §2 (inconsistencia documental; el estado candidato no cambia)
   * - H8 no tenía capacidad en el modelo de capacidades
     - Modelo de capacidades hasta la 1.0.0
     - Relacionado con C19 (candidata)
   * - El procesamiento local de H5 necesita administrar recursos de procesamiento, pero C09 (recursos) se definió para H1 y SUP-P10 está propuesto
     - Modelo de capacidades, §6 y §7
     - Propuesta: decidir si SUP-P10 entra con H5; no afecta a E3
   * - §4 propone el periodo inicial de Windows en la primera entrega, mientras el acceso comercial (C18, UC-41) está en H9
     - §3 y §4 de este documento
     - Propuesta: al aprobar §4, decidir si la parte de Windows de C18 se adelanta o si la primera entrega se publica sin periodo inicial; depende de D-25 y D-27
   * - H2 a H4 dicen «mismos contratos públicos» pero no qué capacidades son esenciales en cada contexto
     - §3; OBJ-03 sin medida
     - Pendiente de cualificación con la viabilidad móvil
   * - H7 ordena la organización, cuyo modelo depende del análisis del dominio (visión, §9)
     - :doc:`Modelo conceptual </analysis/domain-model>`
     - Sin cambio de horizonte; su contenido se decide con el modelo conceptual

