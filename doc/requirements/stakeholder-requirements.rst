.. _requirements-stakeholder-requirements:

==========================
Requisitos de stakeholder
==========================

:Responsabilidad: catálogo canónico de los requisitos de stakeholder (``StReq-NN``): lo que un interesado identificado necesita poder hacer o tener para que se logre un requisito de negocio, expresado sin solución (BABOK v3, 2.3). Es la autoridad del tipo definido en el :ref:`modelo de productos de trabajo, §12.3 <knowledge-base-methodology-work-product-model-123-requisito-de-stakeholder>`.
:Estado: creado en la instrucción ehangor 1.4.0 (§106–§108), que resuelve la decisión pendiente del :ref:`modelo de productos, §27.3 <knowledge-base-methodology-work-product-model-273-catalogo-de-requisitos-de-stakeholder>` con su alternativa (b). Los siete requisitos son **candidatos**: ninguno está confirmado por un interesado ni aprobado por el Responsable. No cambian el alcance aceptado ni ningún caso de uso. La alternativa (b) se aplicó **sin elicitación con interesados**, que era su premisa: la población procede de necesidades declaradas o hipotéticas (§1).
:Fecha: 2026-11-28.

.. _requirements-stakeholder-requirements-1-fuentes-y-limites:

1. Fuentes y límites
--------------------

La población surge de los interesados, las necesidades, los contextos, los resultados deseados y la evidencia de :doc:`interesados y necesidades </business/stakeholders-and-needs>` (§2 a §4), no de los BReq ni de los casos de uso. Su tabla de relaciones (§6) preveía ocho requisitos (``StReq-01`` a ``StReq-08``); cada uno se comprobó contra el contrato del tipo antes de crearlo:

1. atribuido a un interesado identificado (``SH-NN``);
2. trazable a una necesidad (``NEED-NN``) y a un requisito de negocio (``BReq-NN``);
3. verificable mediante un criterio de aceptación;
4. no duplica un BReq (si lo dice el negocio y no un interesado, es BReq) ni un caso de uso (si tiene actor, objetivo e interacción, es UC);
5. sin solución técnica.

Siete cumplen el contrato y se crean; ``StReq-07`` no lo cumple y no se crea (§3).

**Premisa no cumplida de la alternativa (b).** El :ref:`modelo de productos, §27.3 <knowledge-base-methodology-work-product-model-273-catalogo-de-requisitos-de-stakeholder>` recomendaba crear el catálogo «con las necesidades elicitadas por interesado». La instrucción 1.4.0 (§106) decidió crearlo, pero **no se ha realizado elicitación con interesados**: la alternativa (b) se aplicó sin su premisa. En consecuencia, la población procede de necesidades **observadas** en una campaña con el Responsable como Evaluador (NEED-02; NEED-01, además declarada), **declaradas** por el Responsable (NEED-01, NEED-03, NEED-07 en su parte de privacidad, NEED-11) o **hipotéticas** (NEED-04, NEED-05), no de declaraciones de los interesados; ningún requisito se puede validar con el interesado al que se atribuye mientras no haya elicitación, y los de necesidad hipotética no se pueden validar en absoluto sin evidencia de usuarios o sin una decisión del Responsable de asumirlos (§5). Hallazgo de la auditoría independiente de la 1.4.0 (QA140-11).

**Límite declarado.** No hay elicitación con usuarios (:ref:`interesados y necesidades, §1 <business-stakeholders-and-needs-1-fuentes-y-limites>`). Cada requisito hereda el estado de validación de su necesidad: *observada*, *declarada* (por el Responsable) o *hipótesis*. Ningún requisito se presenta como una petición de un usuario: donde la necesidad es una hipótesis, el requisito también lo es, y su criterio de aceptación es lo que permitiría validarla.

.. _requirements-stakeholder-requirements-2-catalogo:

2. Catálogo
-----------

«Lo atenderían» nombra los casos de uso y requisitos suplementarios que hoy cubren el requisito; es una **propuesta**: las especificaciones no citan todavía ningún ``StReq`` y esta instrucción no las modifica.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Requisito de stakeholder
     - Interesado y perfil
     - Necesidad
     - BReq
     - Por qué no es un BReq ni un UC
     - Criterio de aceptación
     - Lo atenderían (propuesta)
     - Evidencia y validación
     - Estado
   * - StReq-01
     - El Usuario necesita pedir uno o muchos contenidos y, sin vigilar las obtenciones, saber qué terminó y por qué no terminó lo que falló
     - SH-01 (P-A)
     - NEED-01
     - BReq-02
     - BReq-02 dice qué administra el producto; este requisito dice qué necesita saber el Usuario sin vigilar (la causa comprensible). No describe una interacción
     - Tras procesar un lote sin intervención, cada elemento pedido está obtenido o tiene un motivo del :doc:`catálogo de condiciones de fallo </requirements/failure-conditions>` que el Usuario puede consultar
     - UC-02, UC-03, UC-04, UC-08, UC-09, UC-28
     - Visión 1.0; campaña T42. Declarada y observada
     - Candidato
   * - StReq-02
     - El Usuario necesita que el trabajo pedido y lo ya obtenido se conserven ante cierres, cortes de red, restricciones del sitio o falta de espacio, y continuar sin volver a pedirlo ni repetir lo obtenido
     - SH-01 (P-A, P-B)
     - NEED-02
     - BReq-01
     - BReq-01 es el resultado que el negocio necesita (preservar el trabajo); este requisito añade lo que el Usuario debe poder evitar: volver a pedir y repetir lo hecho. No describe una interacción
     - Tras un cierre, un corte de red o una restricción del sitio durante un lote, el trabajo no terminado continúa cuando la condición desaparece, sin que el Usuario lo vuelva a pedir y sin obtener de nuevo lo ya obtenido
     - UC-06, UC-11, UC-17; SUP-R01
     - Campaña T42 (8 jobs ``FAILED`` por red; bloqueo del sitio); R-20, R-21, R-25. Observada
     - Candidato
   * - StReq-03
     - El Usuario necesita dejar el producto listo y comprobado siguiendo solo la guía de instalación, sin obtener ni configurar herramientas por su cuenta
     - SH-01 (P-B)
     - NEED-03
     - BReq-03
     - BReq-03 incluye además el mantenimiento reproducible (también del Mantenedor, NEED-10); este requisito es solo lo que necesita el Usuario al empezar. UC-01 es la interacción que lo atiende
     - Un Usuario sin el entorno de ejecución instalado deja el producto listo y verificado siguiendo solo la guía de instalación (criterio vigente de la :ref:`visión, §12 <product-vision-7-criterios-de-exito>`)
     - UC-01; SUP-U03
     - Visión 1.0; ADR-0038. Declarada; no comprobada en Windows para ehangor
     - Candidato
   * - StReq-04
     - El Usuario necesita localizar, relacionar y reutilizar lo que obtuvo y lo que produjo sin depender de la estructura de carpetas
     - SH-01 (P-C)
     - NEED-04
     - BReq-06
     - BReq-06 enumera funcionalidades y nombra colecciones; este requisito no impone ninguna forma de organización (visión, §9). No describe una interacción
     - Dado un contenido obtenido o un resultado producido, el Usuario lo localiza y ve con qué se relaciona sin recorrer la estructura de carpetas. Criterio provisional: su forma concreta depende del modelo conceptual
     - UC-08, UC-09, UC-25; UC-40 como una de las formas posibles
     - UC-25 y UC-40 aceptados; referencias (interesados y necesidades, §8). **Hipótesis** (necesidad de usuario sin evidencia)
     - Candidato
   * - StReq-05
     - El Usuario necesita obtener información derivada de un contenido (texto, traducción, resumen, subtítulos o voz) conforme a sus objetivos, sabiendo de qué contenido y de qué actividad procede cada producto
     - SH-01 (P-D)
     - NEED-05
     - BReq-06
     - Los UC-33 a UC-38 describen cada transformación; este requisito expresa lo común que necesita el Usuario de todas: el resultado útil y su procedencia. BReq-06 mezcla esta necesidad con NEED-04
     - Cada producto de información derivada identifica el contenido del que procede y la actividad que lo produjo
     - UC-33, UC-34, UC-35, UC-36, UC-37, UC-38
     - Objetivos UC-33 a UC-38 aceptados (2.7.0); referencias VoiceStudio y VidBee. **Hipótesis** (demanda sin evidencia); depende de D-28
     - Candidato
   * - StReq-06
     - El Usuario necesita decidir qué información de su actividad conserva el producto y que nada salga de su equipo sin haberlo elegido
     - SH-01 (P-B, P-D)
     - NEED-07 (parte de privacidad)
     - BReq-07
     - BReq-07 dice que el producto protege la privacidad; este requisito dice qué debe poder decidir el Usuario. No describe una interacción
     - El Usuario puede pedir que una obtención no deje historial ni metadatos identificables al terminar, y ningún dato de su actividad se envía fuera del equipo sin una elección suya
     - UC-20 (modo privado); SUP-D01, SUP-D02, SUP-D03
     - BR-49; D-21; propuesta de visión (1.4.0, §27). Declarada como dirección; preferencias de usuarios: **hipótesis**
     - Candidato
   * - StReq-08
     - El Usuario necesita usar sus credenciales para acceder al contenido que le corresponde sin que el producto las guarde ni las exponga
     - SH-01
     - NEED-11 (parte de credenciales)
     - BReq-07
     - BReq-07 es la obligación del producto; este requisito es lo que el Usuario necesita poder hacer (acceso legítimo con sus credenciales). UC-19 es la interacción
     - El Usuario accede con sus credenciales al contenido que le corresponde, y ninguna credencial queda en lo que el producto persiste, exporta o registra
     - UC-19; SUP-SEC01, SUP-SEC03, SUP-SEC04
     - Restricción del Responsable (2026-11-26); D-1, D-7. Declarada
     - Candidato

.. _requirements-stakeholder-requirements-3-necesidades-sin-requisito-de-stakeholder:

3. Necesidades sin requisito de stakeholder
-------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Necesidad
     - Previsto en la tabla de relaciones
     - Disposición
     - Motivo
   * - NEED-08 (usar el producto en el contexto y la plataforma que se tenga)
     - ``StReq-07``
     - **No se crea**; el identificador ``StReq-07`` queda sin asignar y no se reutiliza para otro requisito
     - No cumple el criterio 4: la disponibilidad por contexto es una orientación de negocio (ADR-0032, OBJ-03, segmentos del modelo de negocio) declarada por el Responsable, no algo expresado por el Usuario; un requisito de stakeholder repetiría el enunciado que la :ref:`reconciliación de los BReq, §4.1 <requirements-business-requirements-4-reconciliacion-1-4-0>` propone para BReq-04. Tampoco cumple el criterio 3: «capacidades esenciales» no está definido (criterio de la visión pendiente de D-27)
   * - NEED-07 (parte de recursos y lugar del procesamiento)
     - ``StReq-06`` (completo)
     - Solo la parte de privacidad se crea (StReq-06)
     - La parte «decidir dónde se procesa y cuántos recursos usa» no tiene BReq al que contribuir (criterio 2): está propuesta como candidato en la :ref:`reconciliación de los BReq, §4.3 <requirements-business-requirements-43-candidatos>` y depende de D-28
   * - NEED-11 (parte de controles de los sitios)
     - ``StReq-08`` (completo)
     - Solo la parte de credenciales se crea (StReq-08)
     - Respetar los controles de los sitios es una restricción del Responsable que protege a SH-07 (interesado hipotético), no algo que el Usuario necesite hacer o tener (criterio 1; contrato de la necesidad, §12.2, campo 22)
   * - NEED-06 (no repartir las actividades entre aplicaciones)
     - —
     - Sin requisito
     - Hipótesis sin interesado que la haya expresado (tabla de relaciones, §6)
   * - NEED-09, NEED-10
     - —
     - Sin requisito
     - Necesidades del negocio (SH-02, SH-03): las expresan BReq-04 y BReq-05
   * - NEED-12
     - —
     - Sin requisito
     - Necesidad del proyecto (SH-04), no del producto

**Propuesta de ajuste de la tabla de relaciones** (:ref:`interesados y necesidades, §6 <business-stakeholders-and-needs-6-relaciones>`, autoridad ajena a este catálogo): NEED-08 → «—» en la columna de requisitos de stakeholder; NEED-07 → «StReq-06 (privacidad)»; NEED-11 → «StReq-08 (credenciales)».

4. Relaciones
-------------

- **Necesidad → requisito de stakeholder:** cada ``StReq`` cita su ``NEED`` (columna «Necesidad»). La relación ya estaba declarada en sentido inverso en la tabla de relaciones de las necesidades.
- **BReq → requisito de stakeholder (``JUSTIFIES``):** cada ``StReq`` cita el BReq al que contribuye (columna «BReq»); es el extremo nuevo de ``JUSTIFIES`` que prevé el contrato del tipo (campo 11). El :doc:`catálogo de relaciones </knowledge-base/traceability/semantic-relations>` no lo incluye todavía: la propuesta de añadirlo está en la :ref:`trazabilidad, §8 <requirements-traceability-8-relaciones-prioritarias-1-4-0>`.
- **UC y SUP → requisito de stakeholder (``SATISFIES``):** propuesta (columna «Lo atenderían»); ninguna especificación la declara todavía, y el verificador no la comprueba.
- **Interesado:** los siete requisitos son de SH-01. Los demás interesados aportan necesidades del negocio (SH-02, SH-03), del proyecto (SH-04) o condiciones (SH-05 a SH-08), que no son requisitos de stakeholder.

5. Validación y aprobación pendientes
-------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Requisitos
     - Qué los validaría
     - Quién los aprueba
   * - StReq-01, StReq-02
     - Confirmación del Responsable como portavoz del Usuario; los criterios son comprobables en una campaña
     - Responsable
   * - StReq-03, StReq-08
     - Confirmación del Responsable; StReq-03 además la campaña de Windows de ehangor
     - Responsable
   * - StReq-04, StReq-05, StReq-06
     - Evidencia de usuarios (entrevistas, encuestas, uso observado) o decisión explícita del Responsable de asumir la hipótesis (:ref:`interesados y necesidades, §7 <business-stakeholders-and-needs-7-validacion-pendiente>`)
     - Responsable

Un requisito elaborado y verificado documentalmente no está aprobado (1.4.0, §108). Al aprobarse o al cambiar de estado, la transición sigue el contrato del tipo (campos 9, 10, 18 y 19).
