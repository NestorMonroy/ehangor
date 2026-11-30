.. _product-vision:

======
Visión
======

:Proyecto: ehangor
:Fase RUP: Inicio
:Versión: 2.1 (2026-11-29; instrucción ehangor 1.4.1: necesidades declaradas por el Responsable (§33), NEED-13 de consumo multilingüe, contraste de los principios candidatos de la instrucción (análisis estratégico, §8) y referencia a las investigaciones de inferencia local y multiplataforma; ninguna tecnología seleccionada); corregida el 2026-11-30 (instrucción ehangor 1.4.3) sin cambio de dirección: estado de SH-03, SH-04 y SH-07 según :doc:`interesados y necesidades </business/stakeholders-and-needs>`, §2.1, y nota de estado en el §8. 2.0 (2026-11-28; instrucción ehangor 1.4.0: visión actualizada y cualificada como autoridad de dirección del producto; la dirección conceptual autorizada por el Responsable (1.4.0, §26) se reconcilia con las decisiones aprobadas; las afirmaciones se clasifican por autoridad (§14); el problema, los interesados, el posicionamiento y los criterios de éxito dejan de ser los de la visión 1.0 del predecesor; las restricciones técnicas y el catálogo de capacidades pasan a sus autoridades). 1.7 (2026-11-27; ehangor 1.0.0: identidad ehangor (ADR-0037); build multimedia fuera del repositorio (ADR-0038); 38 casos de uso aceptados). 1.6 (2026-11-26; instrucción 2.7.0: UC-33 a UC-40 aceptados; modelo comercial ratificado). 1.5 (instrucción 2.6.0: orientación estratégica de procesamiento y modelo comercial). 1.4 (ampliaciones propuestas, 2.5.0). 1.3 (orientación multiplataforma, 2.3.0). 1.2: 26 casos de uso aceptados. 1.1: reconciliación de exclusiones. 1.0: 2026-11-23, borrador del predecesor
:Responsabilidad: dirección del producto: qué es ehangor, por qué existe, para quién, qué valor persigue, qué responsabilidades asume y cuáles quedan fuera. Orienta objetivos, necesidades, interesados, procesos, capacidades, modelos y requisitos; no los sustituye.
:Estado: las afirmaciones aprobadas conservan su aprobación; las que esta versión introduce son **propuestas** o **hipótesis** hasta que el Responsable las apruebe (§14). La visión puede refinarse con lo que revele el análisis, de forma controlada (§13.3).

----

.. _product-vision-1-identidad-y-proposito:

1. Identidad y propósito
------------------------

**ehangor** es un producto para **obtener, conservar, organizar y aprovechar contenido multimedia y la información que se deriva de él**, en los equipos y plataformas de sus usuarios.

Existe porque obtener contenido multimedia de forma fiable, conservar lo obtenido y convertirlo en información útil exige hoy vigilar cada obtención, repetir a mano lo que falla y repartir el trabajo entre herramientas y procedimientos distintos. ehangor pretende que el Usuario pida lo que necesita, lo obtenga sin vigilarlo, no pierda lo hecho y pueda aprovecharlo conforme a sus objetivos y recursos.

ehangor **no se limita conceptualmente a una herramienta de descarga** (dirección autorizada, 1.4.0, §26). Su punto de partida, y la única parte implementada, es la obtención con una cola persistente (los flujos básicos de UC-01 a UC-10; la reacción a condiciones externas, que haría la obtención plenamente desatendida, está aceptada y sin implementar); el resto de la dirección se incorpora solo cuando lo justifiquen necesidades identificadas, objetivos y requisitos analizados (§10).

.. _product-vision-1-problema:

2. Problema
-----------

.. list-table::
   :header-rows: 1
   :widths: auto

   * -
     -
   * - **El problema de**
     - obtener contenido multimedia de forma fiable, conservar lo obtenido y aprovecharlo sin vigilar cada actividad ni repartirla entre herramientas
   * - **afecta a**
     - las personas que obtienen y usan contenido multimedia en sus equipos (Usuario, SH-01), con recursos y conexiones variables
   * - **cuyo impacto es**
     - obtenciones que fallan o se pierden ante cierres, cortes de red o restricciones de los sitios (observado); seguimiento y reintentos manuales (observado); preparación manual de herramientas y dependencias (declarado); y, como hipótesis sin validar, contenido disperso y transformaciones repartidas entre aplicaciones
   * - **una solución exitosa**
     - obtiene lo pedido sin vigilancia, conserva el trabajo y lo retoma cuando la condición que lo impedía desaparece; queda lista sin configurar herramientas; y permite localizar, relacionar y transformar el contenido con su procedencia, en el contexto y con los recursos que el Usuario elija

Las necesidades que sostienen este problema, con su evidencia y su estado de validación, están en :ref:`interesados y necesidades, §4 <business-stakeholders-and-needs-4-necesidades>` (NEED-01 a NEED-12).

.. _product-vision-3-oportunidad:

3. Oportunidad
--------------

- **Integrar** la obtención, la organización y la transformación del contenido, conservando su procedencia (OPP-01). *Hipótesis:* requiere evidencia de que los usuarios encadenan esas actividades.
- **Procesar localmente** cuando los recursos lo permitan, por privacidad, trabajo sin conexión y coste (OPP-02). Hay evidencia de ejecución local en productos de referencia; su viabilidad en los equipos del Usuario está por cualificar.
- **Llegar a otros contextos** (escritorio gráfico, Android, iOS) con el mismo motor (OPP-03).
- **Reaccionar a las condiciones externas** sin intervención (OPP-05): problema observado, capacidad aceptada sin implementar.

La disponibilidad de una tecnología no es por sí misma una oportunidad: cada una se justifica por la necesidad que atiende (:ref:`oportunidades <business-stakeholders-and-needs-5-oportunidades>`).

.. _product-vision-3-interesados:

4. Interesados y valor
----------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Interesado
     - Valor que espera
     - Estado
   * - Usuario (SH-01)
     - Contenido y resultados obtenidos sin vigilancia ni pérdida, localizables y aprovechables, con control sobre sus recursos y sus datos
     - Identificado por el Responsable; perfiles por validar
   * - Responsable del producto (SH-02)
     - Un producto con valor que se sostenga con el modelo comercial aprobado
     - Confirmado
   * - Mantenedor (SH-03)
     - Un motor único y documentado; dependencias actualizables de forma controlada
     - Declarado como rol; lo asume el Responsable (interesados, §2.1)
   * - Evaluador (SH-04)
     - Validaciones sin esperas ni pasos manuales innecesarios
     - Observado (campaña del predecesor); rol de proyecto que desempeñó el Responsable
   * - Canales de distribución, proveedores de componentes, titulares de contenido, red de publicidad (SH-05 a SH-08)
     - Condicionan el producto con sus políticas, licencias, controles o condiciones
     - Identificados; SH-07 es una clase con efectos observados cuya inclusión como interesado está pendiente de confirmación; SH-08 candidato

Ningún usuario distinto del Responsable está registrado. Las necesidades que el Responsable declaró son dirección del producto, no demanda demostrada (:ref:`interesados y necesidades, §4.1 <business-stakeholders-and-needs-41-direcciones-declaradas-y-validacion-externa>`).

Autoridad, contrato completo de cada interesado y perfiles de utilización: :doc:`interesados y necesidades </business/stakeholders-and-needs>`. Un interesado no es un actor (:doc:`modelo de actores </analysis/actors>`).

.. _product-vision-2-posicionamiento:

5. Posicionamiento y diferenciación
-----------------------------------

**Formulación del producto (aprobada, ADR-0032):** un motor reutilizable para administrar de forma persistente, configurable, segura, recuperable y eficiente la obtención de contenidos multimedia y su información complementaria, con contratos funcionales independientes de la interfaz y preparado para evolucionar a escritorio gráfico, Android e iOS respetando las capacidades de cada plataforma.

.. list-table::
   :header-rows: 1
   :widths: auto

   * -
     -
   * - **Para**
     - personas que obtienen contenido multimedia con frecuencia y quieren conservarlo y aprovecharlo
   * - **que**
     - necesitan obtener mucho contenido sin vigilarlo, no perder el trabajo y, como hipótesis, organizarlo y transformarlo sin cambiar de herramienta
   * - **ehangor es**
     - un producto de obtención y aprovechamiento de contenido multimedia que conserva el trabajo pedido y lo retoma sin vigilancia
   * - **que**
     - obtiene, cancela, reintenta y retoma trabajos sin vigilancia, y evoluciona hacia organizar y transformar el contenido con su procedencia
   * - **a diferencia de**
     - las herramientas de obtención por línea de comandos (sin cola persistente ni cancelación por elemento) y de las interfaces que delegan en ejecutables que el Usuario debe obtener y colocar
   * - **nuestro producto**
     - conserva el trabajo y su procedencia, con reglas y contratos que todas las interfaces reutilizan sin duplicarlos

**Diferenciación en estudio:** reunir obtención, organización y transformación con la procedencia de cada resultado (OPP-01, OPP-04). Ningún producto de referencia examinado lo hace completo; que eso justifique elegir ehangor frente a alternativas es una hipótesis (U-03).

.. _product-vision-6-contexto-de-uso:

6. Contexto de uso
------------------

ehangor se usa en los equipos del Usuario, con recursos de procesamiento, almacenamiento y conexión variables, frente a sitios que pueden restringir el acceso y con dependencias externas que cambian. El contexto inicial es la línea de comandos; los previstos son el escritorio gráfico y las plataformas móviles, que no requieren interfaces idénticas y tienen límites propios (en iOS no hay procesos y la ejecución en segundo plano no está garantizada; en Android está limitada). Detalle de entidades externas, límites y responsabilidades: :doc:`contexto del sistema </analysis/system-context>`.

.. _product-vision-7-estado-actual-y-estado-futuro:

7. Estado actual y estado futuro
--------------------------------

**Estado actual:** una aplicación de línea de comandos con una cola persistente que obtiene, expande, cancela, reintenta, lista y recupera trabajos (flujos básicos de UC-01 a UC-10), probada en Linux y sin validación de ehangor en Windows. Ante condiciones externas, los trabajos fallan en lugar de esperar.

**Estado futuro deseado:** el Usuario pide contenido y lo obtiene sin vigilancia; las condiciones externas detienen el trabajo y lo retoman sin pérdida; el producto queda listo sin configurar herramientas; el Usuario localiza, relaciona y reutiliza lo obtenido y lo producido; obtiene información derivada del contenido eligiendo dónde se procesa; y dispone de las capacidades esenciales en escritorio y móvil, con un acceso comercial que nunca altera sus datos.

Análisis completo (BABOK v3, 6.1 a 6.4), riesgos para el valor y estrategia de cambio: :doc:`análisis estratégico </business/strategy-analysis>`.

.. _product-vision-4-capacidades-del-producto:

8. Alcance aceptado y dirección
-------------------------------

**Alcance aceptado** (decisiones del Responsable; aceptar no autoriza implementar):

- **Formulación del alcance:** administrar de manera persistente, configurable, segura, recuperable y eficiente la obtención de contenidos multimedia y de su información complementaria, mediante una cola de trabajos que admite operaciones individuales, por lotes y desatendidas. El Responsable aceptó los 26 casos de uso de ese alcance el 2026-11-26.
- **Ampliaciones aceptadas** (instrucción 2.6.0): UC-29 a UC-32 y las ampliaciones de UC-02, UC-05, UC-10, UC-14, UC-18 a UC-21 y UC-25 (30 casos de uso).
- **Objetivos de procesamiento y organización aceptados** (instrucción 2.7.0): transcribir (UC-33), traducir (UC-34), resumir (UC-35), generar subtítulos (UC-36), generar voz (UC-37), doblar (UC-38), administrar modelos (UC-39) y colecciones (UC-40): **38 casos de uso aceptados**. Se aceptaron su objetivo y su flujo básico; sus flujos alternativos son propuestas.
- **Candidatos:** UC-41 (acceso a la aplicación), UC-42 (proyectos de procesamiento) y UC-43 (voces).
- **Modelo comercial aprobado:** 15 días iniciales sin publicidad en todas las plataformas; después, en Android e iOS, con publicidad o con una modalidad sin publicidad adquirida; Windows (GUI y CLI) nunca muestra publicidad; el vencimiento no borra ni altera los datos del Usuario (:ref:`modelo de negocio, §3 <business-business-model-and-case-3-modelo-comercial-aprobado>`).

La agrupación de esos casos de uso en capacidades, con su estado (documentada, aprobada, implementada, verificada, candidata, futura), está en el :doc:`modelo de capacidades </analysis/capabilities>`; el estado de cada caso de uso, en el :ref:`modelo de casos de uso <requirements-use-case-model-4-casos-de-uso>`; los horizontes, en la :doc:`hoja de ruta </product/product-roadmap>`.

**Dirección del producto:** obtener, conservar, organizar, procesar, transformar y aprovechar contenido multimedia y la información derivada. Las capacidades que la dirección contempla —obtención, reproducción, organización, transcripción, subtitulado, traducción, resumen, generación de voz, doblaje y otras transformaciones— son **candidatas** salvo las que ya tienen un caso de uso aceptado; la dirección no las convierte en requisitos aprobados.

**Nota de estado (1.4.3).** La instrucción 1.4.3 (§2) reitera esta dirección como población de análisis e incluye la importación de contenido existente y la interoperabilidad, que no tienen necesidad registrada (:ref:`interesados y necesidades, §4.1 <business-stakeholders-and-needs-41-direcciones-declaradas-y-validacion-externa>`). La importación no figura en la enumeración anterior; la interoperabilidad figura en el principio 5 (§10). Incorporar la importación a la enumeración de esta visión es decisión pendiente del Responsable; la 1.4.3, §2, la enumera como dirección y población de análisis, no como funcionalidad aprobada.

.. _product-vision-9-limites:

9. Límites y fuera de alcance
-----------------------------

**Responsabilidades que ehangor asume:** pedir, obtener, conservar y retomar el trabajo; administrar sus resultados y su procedencia; y, en la dirección aceptada, organizarlos y transformarlos. **Las que quedan fuera** se reparten así (detalle en el :doc:`contexto del sistema </analysis/system-context>`): el contenido y sus controles pertenecen a los sitios; las credenciales y lo que se obtiene, al Usuario; los recursos de cómputo y almacenamiento, al equipo y su sistema operativo; la extracción y la conversión multimedia, a componentes externos que ehangor usa sin reimplementar.

Cada exclusión está cualificada en el :ref:`análisis, §12 <requirements-requirements-analysis-12-reconciliacion-de-exclusiones>`, que separa la necesidad de la solución: excluir una tecnología o una interfaz no excluye la necesidad que resolvería.

- **Fuera del dominio:** clonación de voz (exclusión aprobada en ``7dc9842`` y no revertida; generar voz no la presupone y su revisión es una cuestión abierta del Responsable); edición multimedia general; administración general de cuentas; recortes de voz para otros productos.
- **Restricciones vigentes del Responsable:** ningún mecanismo para evadir controles, bloqueos o restricciones geográficas de un sitio (2026-11-26), incluidos cambiar de cliente de la plataforma de video o rotar proxies o agentes de usuario; ninguna ejecución de comandos o scripts arbitrarios del sistema.
- **Interfaces diferidas:** interfaz gráfica de Windows, aplicaciones de Android e iOS (evolución prevista, viabilidad por cualificar) y servidor de integración remota (D-17).
- **Decisiones de soporte y distribución pendientes:** otras plataformas de escritorio (SUP-C06) y publicación en índices de paquetes (SUP-C07).
- **Modelo de organización:** la visión no impone proyectos, colecciones, bibliotecas, carpetas, espacios de trabajo, etiquetas, flujos de trabajo ni listas como forma obligatoria de organizar el contenido o las actividades. Cuál sirve a la necesidad NEED-04 lo decide el análisis del dominio (:doc:`modelo conceptual </analysis/domain-model>`).

.. _product-vision-10-principios-de-evolucion:

10. Principios de evolución
---------------------------

1. **Necesidad antes que solución:** una capacidad entra cuando una necesidad identificada, un objetivo y un requisito analizado la justifican; la selección anticipada de tecnologías no determina el alcance.
2. **Un motor, varias interfaces:** las reglas y contratos se definen una vez y todas las interfaces los reutilizan (ADR-0032).
3. **Preservar el trabajo y los datos del Usuario:** ningún fallo, cambio de versión o transición comercial borra ni altera lo obtenido, lo producido o su configuración (BR-54).
4. **Procedencia de los resultados:** todo resultado conserva de qué contenido y de qué actividad procede (sentido de derivación; el origen de un job, como una suscripción, es otro sentido: :ref:`diccionario del dominio <analysis-domain-dictionary-4-sinonimos-polisemia-y-ambiguedades>`).
5. **Procesamiento local cuando resulte adecuado**, control de los recursos, interoperabilidad y reducción de dependencias innecesarias (dirección 1.4.0, §27; propuesta).
6. **Respeto de los controles de los sitios** y de las credenciales del Usuario.
7. **Evidencia antes que afirmación:** las hipótesis de esta visión (§14) se validan antes de comprometer capacidades que dependan solo de ellas.

.. _product-vision-11-supuestos-y-restricciones:

11. Supuestos y restricciones
-----------------------------

- **Supuestos:** U-01 a U-05 del :ref:`análisis estratégico, §7 <business-strategy-analysis-7-supuestos-e-incertidumbres>` y los del :ref:`gobierno, §7.1 <project-management-governance-71-supuestos>`.
- **Restricciones del producto:** las del §9.
- **Restricciones técnicas vigentes:** plataforma inicial, dependencias fijadas, instalación, licencia, recursos mínimos y ubicación de la build multimedia, cada una en su decisión de arquitectura (ADR-0002, ADR-0003, ADR-0004, ADR-0007, ADR-0008, ADR-0018, ADR-0032, ADR-0038 y ADR-0039; :doc:`registro de decisiones </architecture/decisions/index>`). La visión no las repite para no depender de las tecnologías actuales.

.. _product-vision-7-criterios-de-exito:

12. Criterios de éxito
----------------------

**Criterios vigentes** (visión 1.0, conservados en su contenido y redactados sin nombres de herramientas: «Python» pasa a «entorno de ejecución», «README» a «guía de instalación», «ffmpeg o deno» a «procesos auxiliares»; ninguno está verificado para ehangor en Windows):

- Un usuario sin el entorno de ejecución instalado deja el producto listo y verificado siguiendo solo la guía de instalación.
- Cerrar la aplicación a mitad de una obtención y volver a ejecutarla continúa desde lo obtenido.
- Cancelar un trabajo nunca deja procesos auxiliares en ejecución.
- Una playlist grande se procesa sin que la memoria crezca con el número de entradas (depende de R-06, abierto).

**Criterios propuestos** (sin línea base: su medida queda pendiente de cualificación; no se inventan valores):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Resultado esperado
     - Criterio de evaluación
     - Objetivo
     - Estado de la medida
   * - Menos trabajo manual
     - Intervenciones manuales necesarias para completar un lote ante condiciones externas
     - OBJ-01
     - Sin línea base; la campaña T42 da un caso, no una medida
   * - Continuidad y recuperabilidad
     - Trabajo perdido o repetido tras cierres, cortes y restricciones
     - OBJ-01
     - Sin línea base
   * - Facilidad de organización
     - Capacidad de localizar y reutilizar un contenido y sus resultados
     - OBJ-05
     - Pendiente del modelo de organización
   * - Preservación de la información
     - Resultados que conservan su procedencia
     - OBJ-05
     - Pendiente
   * - Control de recursos
     - El Usuario puede elegir dónde se procesa y cuánto recurso se usa
     - OBJ-05
     - Pendiente (D-28)
   * - Alcance en contextos
     - Capacidades esenciales disponibles por contexto
     - OBJ-03
     - Pendiente (D-27)

.. _product-vision-13-reconciliacion:

13. Reconciliación de la versión 2.0
------------------------------------

.. _product-vision-131-que-cambio-y-por-que:

13.1 Qué cambió y por qué
~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Cambio
     - Motivo
     - Evidencia
   * - Identidad y propósito ampliados a obtener, conservar, organizar y aprovechar contenido e información derivada
     - Dirección conceptual autorizada (1.4.0, §26); objetivos UC-33 a UC-40 ya aceptados (2.7.0); propuesta de valor aprobada (modelo de negocio, §2)
     - Contradicción C-1 entre «descargador con cola» y el alcance aceptado
   * - Problema, interesados, posicionamiento y criterios reescritos
     - Eran textualmente los de la visión 1.0 del predecesor (``dfa449d``) y no reflejaban el alcance aceptado desde la 2.6.0
     - Comparación con ``git show dfa449d:doc/requirements/vision.md``
   * - Necesidades, interesados, estado actual y futuro en autoridades propias
     - La visión resume y orienta; el detalle necesita contratos (identidad, evidencia, validación)
     - Contratos del modelo de productos de trabajo, §11 y §12
   * - Catálogo de capacidades y restricciones técnicas retirados de la visión
     - Ya tenían autoridad (modelo de capacidades, ADR); repetirlos ataba la visión a tecnologías concretas
     - 1.4.0, §30
   * - Criterios de éxito de la versión 1.0 redactados sin nombres de herramientas
     - La visión no depende de las tecnologías actuales (1.4.0, §30); el contenido de cada criterio se conserva
     - §12
   * - Corregidas contradicciones internas
     - UC-33 a UC-40 figuraban a la vez como aceptados y como candidatos (C-3); la build multimedia figuraba como «incluida» (C-4); el alcance de E3 se citaba como 26 casos de uso (C-5, la autoridad es el plan de E3)
     - Visión 1.7, §2, §4 y §5

.. _product-vision-132-propuesta-de-la-1-4-0:

13.2 Contraste con la propuesta de la 1.4.0
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento de la propuesta (§27)
     - Disposición
   * - Entorno integrado, multiplataforma y centrado en el usuario
     - Adoptado como dirección; «integrado» queda como hipótesis U-03 y «multiplataforma» se apoya en ADR-0032
   * - Obtener, organizar, procesar, transformar y aprovechar contenido y su información derivada
     - Adoptado en la identidad (§1) y la dirección (§8)
   * - Reducir la fragmentación entre aplicaciones, herramientas y servicios
     - Adoptado como problema **hipotético** (NEED-06): no hay evidencia de usuarios
   * - Administrar y organizar contenido; generar productos de información; aprovechar procesamiento e IA
     - Adoptado como dirección; la IA se trata como capacidad habilitadora de resultados (transcribir, traducir…), no como finalidad
   * - Procesamiento local cuando resulte adecuado, control de recursos, preservación de datos, continuidad, interoperabilidad, menos dependencias
     - Adoptado como principio (§10); preservación y continuidad ya eran aprobadas (BR-54, UC-06)
   * - Lista de capacidades (reproducción, transcripción, subtitulado, traducción, resumen, voz, doblaje)
     - Candidatas; las que tienen caso de uso aceptado conservan su aceptación; la reproducción integrada sigue «por cualificar» (H8)
   * - Incorporación guiada por necesidades y no por tecnologías
     - Adoptado como principio 1

.. _product-vision-133-contradicciones-y-retroalimentacion:

13.3 Contradicciones y retroalimentación
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Hallazgo
     - Parte afectada
     - Productos dependientes
     - Propuesta
   * - Clonación de voz fuera del dominio frente a UC-37 y UC-38 aceptados y UC-43 candidato
     - §9
     - UC-37, UC-38, UC-43
     - Mantener la exclusión hasta que el Responsable decida; la tensión ya estaba reconocida
   * - El periodo de 15 días en la línea de comandos de Windows frente a su distribución como código abierto (U-05)
     - §8
     - Modelo de negocio, D-27
     - Tratar como cuestión de D-27, no como restricción
   * - UC-41: «pendiente de reconciliación» en la hoja de ruta frente a «reconciliado» en el modelo de casos de uso
     - Hoja de ruta, §2
     - Hoja de ruta
     - Resuelta en la 1.4.0: la hoja de ruta lo registra como candidato reconciliado
   * - La reproducción integrada figura en la dirección (§8) y como capacidad candidata C19, sin una necesidad propia identificada
     - §8
     - Modelo de capacidades (C19), hoja de ruta (H8)
     - Resuelta en parte en la 1.4.1: el Responsable declaró la necesidad de consumir contenido en distintos idiomas, registrada como NEED-13; C19 queda vinculada a NEED-13 (consumo multilingüe) sin cambiar su nombre en el catálogo; elegir el modo de consumo (reproductor externo con resultados interoperables, vista de transcripción enlazada o reproducción integrada) sigue siendo decisión del Responsable (:ref:`capacidades, §12 <analysis-capabilities-12-reproduccion-multilingue>`)
   * - El periodo inicial de Windows se propone para la primera entrega mientras el acceso comercial (C18) está en H9; el procesamiento local (H5) depende de administrar recursos (C09, H1); H2 a H4 no fijan qué capacidades son esenciales por contexto
     - §7, §8
     - Hoja de ruta, §7.1
     - Decisiones del Responsable registradas en la hoja de ruta; no se replanifica E3
   * - Ninguna razón de negocio documentada para la sucesión a ehangor
     - §1
     - ADR-0037
     - Decisión del Responsable: registrarla si existe
   * - El análisis del dominio puede revelar necesidades u organizaciones no previstas
     - §8, §9
     - Modelo conceptual, capacidades
     - Se registran aquí antes de cambiar la visión; los agentes no la modifican

.. _product-vision-14-autoridad-de-las-afirmaciones:

14. Autoridad de las afirmaciones
---------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Afirmación
     - Clase
     - Fuente
   * - Formulación del producto como motor reutilizable multiplataforma
     - Visión aprobada
     - ADR-0032
   * - 38 casos de uso aceptados, 3 candidatos
     - Visión aprobada
     - Instrucciones 2.6.0 y 2.7.0
   * - Modelo comercial
     - Visión aprobada
     - Instrucción 2.7.0
   * - ehangor no se limita a una herramienta de descarga
     - Dirección expresamente autorizada
     - Instrucción 1.4.0, §26
   * - Identidad «obtener, conservar, organizar y aprovechar»
     - Propuesta de refinamiento
     - Esta versión
   * - Fiabilidad y preservación del trabajo como necesidades
     - Afirmación fundamentada
     - Campaña T42; R-20, R-21, R-25
   * - Necesidad de organizar, de información derivada, de integrar las actividades, de controlar datos, modelos y recursos, y de consumir el contenido en distintos idiomas
     - Declarada por el Responsable (dirección del producto); validación con usuarios externos pendiente
     - Instrucción 1.4.1, §33; NEED-04 a NEED-07 y NEED-13; U-01 a U-03 siguen siendo hipótesis sobre la demanda
   * - Procesamiento local viable en los equipos del Usuario
     - Hipótesis
     - U-04
   * - Condiciones comerciales, IA incluida, canales
     - Decisión pendiente
     - D-25 a D-28
   * - No evadir controles de los sitios; clonación de voz fuera del dominio
     - Restricción vigente
     - Decisiones del Responsable (2026-11-26; ``7dc9842``)
   * - Clonación de voz frente a generar voz; periodo inicial en código abierto
     - Contradicción
     - §13.3

.. _product-vision-15-trazabilidad:

15. Trazabilidad
----------------

La visión orienta y no aprueba: cada necesidad (NEED) se relaciona con objetivos (OBJ), requisitos de negocio (BReq), requisitos de stakeholder (StReq) y capacidades en la :ref:`tabla de relaciones <business-stakeholders-and-needs-6-relaciones>`; los objetivos, en los :doc:`objetivos de negocio </business/business-objectives>`; la cadena completa hasta los casos de uso, en la :doc:`trazabilidad </requirements/traceability>`.
