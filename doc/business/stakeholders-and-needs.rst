.. _business-stakeholders-and-needs:

==========================
Interesados y necesidades
==========================

:Responsabilidad: autoridad de los interesados (``SH-NN``), de sus perfiles de utilización, de las necesidades que justifican ehangor (``NEED-NN``) y de las oportunidades (``OPP-NN``). La :doc:`visión </product/vision>` las resume y orienta; los requisitos de stakeholder (:doc:`catálogo </requirements/stakeholder-requirements>`) y los requisitos de negocio las aterrizan.
:Estado: elaborado en la instrucción ehangor 1.4.0 (§39–§42, §53–§57) a partir de evidencia existente. **Ninguna necesidad está validada por usuarios**: no existen entrevistas, encuestas ni datos de uso de personas distintas del Responsable. Cada elemento declara su fuente y su estado de validación.
:Fecha: 2026-11-28; actualizado el 2026-11-29 (instrucción ehangor 1.4.1, §33 y §35: necesidades declaradas por el Responsable, NEED-05 ampliada y NEED-13 nueva) y el 2026-11-30 (instrucción ehangor 1.4.3, §53, §54 y §56: reconciliación de cada interesado por existencia, participación, interés, necesidad, evidencia, autoridad e interacción en §2.1; categorías evaluadas en §2.2; adaptación de las categorías de BABOK v3 en §2.3; perfiles P-C y P-D y necesidades frente a la dirección de la 1.4.3 en §3 y §4.1). No se añade ni retira ningún interesado ni ninguna necesidad.

.. _business-stakeholders-and-needs-1-fuentes-y-limites:

1. Fuentes y límites
--------------------

Las necesidades proceden de tres clases de fuente, que no tienen el mismo valor probatorio:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Qué es
     - Ejemplos
     - Qué permite afirmar
   * - Decisión del Responsable
     - Instrucción o decisión registrada, con fecha o commit
     - Visión 1.0 (``dfa449d``, 2026-11-23); aceptación de casos de uso (2.6.0, 2.7.0); modelo comercial (2.7.0); dirección conceptual (1.4.0, §26)
     - Que el Responsable declara la necesidad o la dirección; no su frecuencia entre usuarios
   * - Observación del producto
     - Comportamiento medido en una campaña o experimento
     - Campaña T42 del predecesor en Windows (2026-11-25, :ref:`análisis, §1 y §2 <requirements-requirements-analysis-1-necesidad-61>`); riesgos R-20, R-21, R-24, R-25
     - Que el problema ocurre; en un único equipo y con el Responsable como Evaluador
   * - Productos de referencia
     - Técnica de descubrimiento (BABOK v3, 10.4 y 10.18) sobre productos de terceros
     - :ref:`Análisis, §15 a §17 <requirements-requirements-analysis-15-descubrimiento-funcional-250>`; estructuras de organización leídas en código (§8)
     - Que otros productos decidieron atender una necesidad; no que los usuarios de ehangor la tengan

**Límite declarado:** la elicitación con interesados (BABOK v3, 4.2) no se ha realizado con usuarios. Toda necesidad atribuida al Usuario es **declarada** (por el Responsable) o **inferida** (de la observación o de referencias), y se identifica así. Validarla requiere la evidencia indicada en cada fila.

.. _business-stakeholders-and-needs-2-interesados:

2. Interesados
--------------

Un interesado tiene interés en ehangor o es afectado por él; no necesariamente interactúa con el producto (eso es un actor: :doc:`modelo de actores </analysis/actors>`).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Interesado
     - Responsabilidad e interés
     - Necesidades
     - Influencia
     - Restricciones y relación
     - Evidencia
     - Validación
   * - SH-01
     - Usuario
     - Persona que obtiene, organiza y aprovecha contenido multimedia con ehangor en sus equipos; interés: obtener y conservar el contenido y sus resultados sin vigilar cada actividad ni configurar herramientas
     - NEED-01 a NEED-08, NEED-11
     - Indirecta: a través del Responsable (no hay canal de elicitación)
     - Recursos propios (equipo, conexión, almacenamiento); responde de lo que obtiene y de las credenciales que aporta. Desempeña el actor User y, al automatizar, el canal Programa cliente
     - Visión 1.0 (``dfa449d``); casos de uso aceptados
     - Identificado por el Responsable; sus perfiles (§3) son hipótesis
   * - SH-02
     - Responsable del producto
     - Decide el alcance, las aprobaciones, el modelo comercial y la hoja de ruta (Gestión del producto); interés: un producto con valor que pueda sostenerse
     - NEED-09, NEED-10
     - Decisoria
     - Única autoridad de aprobación (:doc:`gobierno </project-management/governance>`)
     - Gobierno, §4.5; instrucciones numeradas
     - Confirmado (es la fuente de las instrucciones)
   * - SH-03
     - Mantenedor
     - Desarrolla, decide técnicamente (ADR) y publica; interés: un motor limpio y documentado, y actualizar las dependencias de forma controlada
     - NEED-10, NEED-03
     - Alta sobre la solución técnica
     - Rol; quién lo desempeña lo asigna el gobierno. El gobierno (§2) no define un rol «Mantenedor»: la aceptación de ADR y la publicación son del Responsable y la redacción, del Agente (§3)
     - Visión 1.7 del predecesor, §3: fila «Autor y mantenedor», un único interesado (``fd20093``, ``doc/requirements/vision.md``, línea 46)
     - Declarado como rol; ninguna persona distinta del Responsable comprobada (§2.1)
   * - SH-04
     - Evaluador
     - Valida el producto en la plataforma de destino; interés: validar sin esperas ni pasos manuales innecesarios
     - NEED-12
     - Media: sus resultados deciden la aceptación de una entrega
     - Interviene en campañas (ADR-0021: validación integral después de implementar)
     - :ref:`Análisis, §1 y §2.2 <requirements-requirements-analysis-1-necesidad-61>` (51 % del tiempo de la sesión T42 en esperas)
     - Observado en una campaña del predecesor; rol de proyecto que desempeñó el Responsable (§1), no interesado del producto
   * - SH-05
     - Canales de distribución
     - Tiendas (Google Play, App Store, Microsoft Store) y distribución directa; interés: que el producto cumpla sus políticas de contenido, compras y privacidad
     - — (imponen condiciones, no necesidades)
     - Alta: pueden impedir la publicación
     - Políticas de cada tienda (SUP-C12, SUP-C13; R-34 a R-36, R-40); el gobierno los trata como interesados con condiciones propias (§4.5)
     - :ref:`Modelo de negocio, §6 <business-business-model-and-case-6-mecanismos-de-cada-canal-documentacion-oficial>`
     - Identificado; canales sin decidir (D-27)
   * - SH-06
     - Proveedores de componentes y capacidades
     - Proyectos de los que depende la obtención y el procesamiento (extracción, conversión multimedia, modelos de procesamiento) y, si se eligen, proveedores de inferencia remota; interés propio fuera de ehangor
     - — (condicionan; ver NEED-10)
     - Alta: sus cambios pueden romper capacidades (T42-D3, R-07) y sus licencias condicionan la distribución (R-37)
     - Licencias y versiones fijadas (:doc:`registro de dependencias </engineering/dependency-register>`)
     - R-07, R-37; D-28
     - Identificado
   * - SH-07
     - Titulares de contenido y operadores de sitios
     - Afectados por la obtención; interés: que se respeten sus controles y condiciones
     - NEED-11, en su parte de respeto de los controles (su interés se expresa como restricción)
     - Alta: pueden restringir el acceso (R-20, R-21)
     - Restricción del Responsable (2026-11-26): no evadir controles, bloqueos ni restricciones geográficas. El actor Media site es el rol técnico del sitio, no este interesado
     - Visión, §6; :ref:`análisis, §1 <requirements-requirements-analysis-1-necesidad-61>`; efectos observados en T42: restricciones del sitio (R-20, R-21) y entradas retiradas por el sitio «por derechos de autor, normas» (:doc:`resultados de T42 </project-management/t42-results>`, T42-D5)
     - Hipótesis de interesado en cuanto a su inclusión (confirmación del Responsable pendiente, §7); la clase tiene efectos observados, ningún titular concreto está identificado
   * - SH-08
     - Red de publicidad
     - Proveedora de anuncios en Android e iOS tras el periodo inicial; interés: mostrar anuncios con sus condiciones de privacidad
     - —
     - Media (privacidad de su SDK, R-41)
     - No elegida (D-26); nunca en Windows
     - Modelo comercial aprobado (:ref:`modelo de negocio, §3 <business-business-model-and-case-3-modelo-comercial-aprobado>`)
     - Candidato: existe solo si se elige una red

.. _business-stakeholders-and-needs-21-reconciliacion-de-cada-interesado:

2.1 Reconciliación de cada interesado
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Distinciones de la instrucción 1.4.3, §54. «—» indica ausencia comprobada en las autoridades del proyecto: ningún documento registra usuarios de ehangor distintos del Responsable, entrevistas, encuestas, datos de uso ni reguladores. Hallazgos y fuentes de cada fila: ``.agents/workspace/stakeholder-reconciliation/findings/stakeholder-catalogue.md``.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Existencia
     - Participación efectiva
     - Interés
     - Necesidad
     - Evidencia
     - Autoridad o restricción
     - Interacción con el producto
   * - SH-01
     - Categoría declarada por el Responsable (visión 1.0; 1.4.1, §4 y §33; 1.4.3, §2); ninguna persona concreta comprobada
     - —
     - Declarado por el Responsable en su nombre; no expresado por usuarios
     - Declaradas (NEED-04 a NEED-08, NEED-11, NEED-13); observadas en el predecesor (NEED-01, NEED-02)
     - Indirecta
     - Derechos sobre sus datos, credenciales y recursos (BR-49, BR-54); sin autoridad en el proyecto
     - Desempeña el actor User y el canal Programa cliente; ninguna interacción registrada con ehangor
   * - SH-02
     - Comprobada
     - Efectiva
     - Declarado
     - Declaradas (NEED-09, NEED-10)
     - Directa
     - Única autoridad de aprobación
     - Ninguna como actor del producto; actúa sobre el proyecto
   * - SH-03
     - Rol: la fuente nombra un único interesado («Autor y mantenedor»)
     - La de quien asume las decisiones técnicas (Responsable: A de los ADR)
     - Declarado
     - Declaradas (NEED-03, NEED-10)
     - Directa sobre la fuente
     - Aceptar ADR y publicar (Responsable); operaciones delegables a *Agent Roles*
     - Actor Mantenedor (UC-16, UC-27), sin implementar
   * - SH-04
     - Rol de proyecto desempeñado por el Responsable en T42
     - Efectiva en una campaña del predecesor
     - Observado
     - Observada (NEED-12, del proyecto)
     - Directa
     - R de la evidencia en Windows; A, el Responsable
     - Actor del sistema de validación, no del producto
   * - SH-05
     - Comprobada (documentación oficial de cada canal)
     - —
     - Expresado por ellos en sus políticas
     - —
     - Directa documental
     - Restricción: pueden impedir la publicación
     - Ninguna aceptada (UC-41 candidato, sin actor)
   * - SH-06
     - Comprobada (versiones fijadas y licencias leídas)
     - —
     - Propio, fuera de ehangor
     - —
     - Directa documental
     - Restricción: licencias (R-37) y cambios (R-07)
     - Componentes y fuentes, no actores
   * - SH-07
     - Clase con efectos observados (R-20, R-21, T42-D5); ningún titular concreto
     - —
     - Inferido de sus controles
     - — (restricción de NEED-11)
     - Indirecta
     - Restricción: no evadir sus controles (Responsable, 2026-11-26)
     - Ninguna: el actor Media site es el papel técnico del sitio
   * - SH-08
     - Candidata (D-26)
     - —
     - Potencial
     - —
     - Ninguna sobre una red concreta
     - Privacidad de su SDK (R-41) si se elige
     - Ninguna

**Conteo por clase de evidencia (8 entradas del catálogo: 6 interesados y 2 roles):** existencia comprobada con evidencia directa, 3 (SH-02, SH-05, SH-06); clase con efectos observados y evidencia indirecta, 1 (SH-07); categoría declarada sin persona comprobada, 1 (SH-01); candidato condicionado a una decisión, 1 (SH-08). Aparte, sin contarse como interesados: rol desempeñado por un interesado ya catalogado, 2 (SH-03 y SH-04, roles de SH-02); conservan su identificador. Participación efectiva: solo SH-02, también en sus roles SH-03 y SH-04.

.. _business-stakeholders-and-needs-22-categorias-evaluadas:

2.2 Categorías evaluadas
~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Categoría (1.4.3, §54)
     - Interesado
     - Estado
   * - Responsable del producto
     - SH-02
     - Comprobado
   * - Usuarios actuales
     - —
     - Ninguno registrado distinto del Responsable
   * - Usuarios potenciales
     - SH-01 (perfiles P-A a P-E)
     - Categoría declarada; ninguna persona comprobada
   * - Clientes potenciales
     - SH-01 en los segmentos con compra (:ref:`modelo de negocio, §3 <business-business-model-and-case-3-modelo-comercial-aprobado>`)
     - La misma persona que el Usuario; no se crea un interesado aparte
   * - Titulares de contenido
     - SH-07
     - Clase con efectos observados; inclusión pendiente de confirmación (§7)
   * - Canales de distribución
     - SH-05
     - Comprobados como organizaciones; canales sin decidir (D-27)
   * - Proveedores
     - SH-06; SH-08 (candidato)
     - SH-06 comprobado
   * - Entidades regulatorias
     - —
     - Ninguna identificada; las normas legales de privacidad y de derechos de autor no están analizadas: es un vacío registrado (§7), no un interesado

No se añaden como interesados, por falta de evidencia de su existencia: las personas que aparecen o hablan en el contenido (la clonación de voz está fuera del dominio y ninguna capacidad aceptada trata su voz), los docentes o instituciones del escenario del curso (1.4.1, §4) ni la comunidad del servicio de segmentos (propuesta abierta en :ref:`actores, §4 <analysis-actors-4-actores-e-interesados>`).

.. _business-stakeholders-and-needs-23-categorias-de-babok-v3:

2.3 Categorías de BABOK v3 adaptadas
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

BABOK v3 (2.4) enumera categorías genéricas de interesados; no obliga a cubrirlas con personas distintas y admite que una misma persona desempeñe varias. La adaptación distingue lo que asume el Responsable, lo que es delegable a agentes (solo responsabilidades operativas) y lo que un agente no puede representar: consentimiento, derechos, autoridad o experiencia real (1.4.3, §53).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Categoría (BABOK v3, 2.4)
     - La asume en ehangor
     - Delegable a agentes
     - No representable por agentes
   * - *Business analyst*
     - Rol «Análisis de negocio» (:ref:`gobierno, §2 <project-management-governance-2-roles-y-autoridades>`): el Agente propone, el Responsable aprueba
     - Investigar fuentes, redactar necesidades y propuestas, trazar
     - Aprobar necesidades u objetivos
   * - *Customer*
     - SH-01 en los segmentos con compra; ninguno actual
     - —
     - Derechos, decisión de compra, consentimiento
   * - *Domain subject matter expert*
     - Responsable (dirección y escenarios declarados); fuentes documentales
     - Investigación documental del dominio (evidencia indirecta)
     - Experiencia real de estudiar, traducir o consumir contenido
   * - *End user*
     - SH-01 (actor User)
     - Escenarios, evaluaciones heurísticas y prototipos de baja fidelidad (1.4.3, §55)
     - Experiencia, preferencias, aceptación, consentimiento
   * - *Implementation subject matter expert*
     - Rol de SH-03; *Agent Roles* técnicos
     - Análisis, diseño, implementación y verificación
     - Aceptar ADR
   * - *Operational support*
     - Actor Mantenedor (UC-16); publicación
     - Preparar informes, paquetes y diagnósticos
     - Decidir publicar
   * - *Project manager*
     - Rol «Dirección del proyecto»: Responsable; coordinación operativa por el coordinador de agentes
     - Planificar, descomponer, integrar y verificar
     - Autorizar iteraciones y cambiar líneas base
   * - *Regulator*
     - Ninguno identificado. *Inferencia:* las políticas de SH-05 imponen normas, pero los canales no son reguladores
     - Investigar normas aplicables
     - Interpretar con autoridad una obligación legal
   * - *Sponsor*
     - Responsable
     - —
     - Iniciar, autorizar, controlar alcance y presupuesto
   * - *Supplier*
     - SH-06; SH-08 (candidato)
     - Leer licencias y condiciones
     - Conceder licencias o derechos
   * - *Tester*
     - Evaluador (SH-04) en Windows; comprobaciones locales por agentes
     - Ejecutar comprobaciones y preparar campañas
     - Aceptar una entrega

Un agente que desarrolla ehangor no es un interesado: no tiene intereses ni derechos propios en el producto. Desempeña *Agent Roles* al servicio de roles de proyecto (:ref:`actores, §3 <analysis-actors-3-interesado-actor-rol-y-entidad>`).

.. _business-stakeholders-and-needs-3-segmentos-perfiles-y-contextos:

3. Segmentos, perfiles y contextos
----------------------------------

No se elaboran perfiles demográficos: no hay datos. Se distinguen las dimensiones que ehangor ya usa:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dimensión
     - Valores
     - Estado
     - Fuente
   * - Segmento (por plataforma de uso)
     - Windows (CLI y GUI) primero; Android e iOS después
     - Aprobado como orientación del modelo de negocio
     - :ref:`Modelo de negocio, §2 <business-business-model-and-case-2-modelo-de-negocio>`; ADR-0032
   * - Perfil P-A: obtención desatendida
     - Obtiene muchos contenidos (playlists, canales) sin vigilar cada obtención
     - Declarado (visión 1.0) y observado en T42
     - ``dfa449d``; análisis, §2.1
   * - Perfil P-B: recursos modestos
     - Equipos y conexiones modestos
     - Declarado (visión 1.0); sin medición
     - ``dfa449d``
   * - Perfil P-C: organización y recuperación
     - Conserva, localiza y reutiliza lo obtenido y sus resultados
     - Declarado por el Responsable como dirección (1.4.1, §33, n.º 1; 1.4.3, §2: organización, reutilización); antes se leía como hipótesis por la sola aceptación de UC-25 y UC-40. No hay evidencia de uso ni de usuarios externos que lo tengan
     - Instrucciones 2.6.0 y 2.7.0; 1.4.1, §33; 1.4.3, §2
   * - Perfil P-D: información derivada
     - Necesita texto, traducción, resumen, subtítulos o voz a partir del contenido
     - Declarado por el Responsable como dirección (1.4.1, §33, n.º 2, n.º 5 y n.º 6; 1.4.3, §2); objetivos UC-33 a UC-38 aceptados. Demanda de usuarios externos no demostrada
     - Instrucción 2.7.0; 1.4.1, §4 y §33; 1.4.3, §2; referencias VoiceStudio y VidBee
   * - Perfil P-E: automatización
     - Integra ehangor en otros programas o guiones
     - Hipótesis inferida de referencias (SUP-I01). La interoperabilidad figura en la dirección (1.4.3, §2), pero ninguna fuente declara un perfil de usuarios que automaticen
     - :ref:`Análisis, §15 <requirements-requirements-analysis-15-descubrimiento-funcional-250>`
   * - Contexto de uso
     - Línea de comandos, escritorio gráfico, móvil; con o sin conexión; recursos de procesamiento variables
     - Contextos previstos; solo la línea de comandos existe
     - ADR-0032; :doc:`contexto del sistema </analysis/system-context>`

Un mismo Usuario puede tener varios perfiles; los perfiles no son actores ni segmentos de mercado medidos ni *personas* en el sentido de BABOK v3 (10.43.3), que se construyen con investigación de usuarios y no existen en el proyecto.

.. _business-stakeholders-and-needs-4-necesidades:

4. Necesidades
--------------

Cada necesidad se expresa sin solución. **Estado de validación:** *observada* (evidencia del producto), *declarada* (decisión del Responsable), *inferida* (de referencias o de otra necesidad) o *hipótesis* (propuesta sin fuente primaria).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Necesidad
     - Interesado
     - Situación actual
     - Resultado deseado
     - Impacto si no se atiende
     - Evidencia
     - Validación
   * - NEED-01
     - Obtener contenido multimedia de forma fiable, también en lotes grandes, sin vigilar cada obtención
     - SH-01 (P-A)
     - El motor obtiene y expande playlists con cola persistente; probado en Linux, validación parcial en Windows
     - El contenido pedido termina obtenido o con una causa comprensible, sin vigilancia
     - Trabajo manual de seguimiento; obtenciones perdidas
     - Visión 1.0; T42; UC-02 a UC-04 implementados (flujos básicos)
     - Declarada y observada
   * - NEED-02
     - No perder el trabajo pedido ni el ya realizado ante cierres, fallos o condiciones externas, y poder retomarlo
     - SH-01 (P-A, P-B)
     - Se recupera tras cierres (UC-06); ante cortes de red o bloqueos del sitio los jobs fallan en segundos (sin estado de espera)
     - El trabajo se conserva y continúa cuando la condición desaparece
     - Reintentos manuales; intentos gastados contra un sitio que restringe
     - T42 (8 jobs ``FAILED`` por red; bloqueo del sitio); R-20, R-21, R-25
     - Observada
   * - NEED-03
     - Disponer del producto listo sin preparar ni configurar herramientas a mano
     - SH-01, SH-03
     - Instalación reproducible con cuatro comandos, uno de ellos para obtener la build multimedia
     - Entorno listo y verificado siguiendo solo la guía de instalación
     - Abandono antes de usar el producto; errores de configuración
     - Visión 1.0; ADR-0038; OBJ-02
     - Declarada; no comprobada en Windows para ehangor
   * - NEED-04
     - Organizar, relacionar, localizar y recuperar el contenido obtenido y los resultados producidos
     - SH-01 (P-C)
     - Los jobs y sus archivos de salida se listan y consultan; no hay organización del contenido
     - Encontrar y reutilizar lo obtenido sin depender de la estructura de carpetas
     - Contenido disperso; duplicados; pérdida de contexto de cómo se obtuvo
     - UC-25 y UC-40 aceptados; referencias (§8)
     - Declarada por el Responsable (1.4.1, §33, n.º 1); validación con interesados externos: pendiente
   * - NEED-05
     - Obtener y conservar información derivada del contenido (texto, traducción, resumen, subtítulos, voz) conforme a sus objetivos; la transcripción completa es un producto en sí, consultable, traducible y aprovechable sin generar traducción ni doblaje (ampliación de la 1.4.1)
     - SH-01 (P-D)
     - No existe ninguna capacidad de procesamiento
     - Productos de información derivados del contenido, con su procedencia
     - Dependencia de otras herramientas para cada transformación
     - UC-33 a UC-38 aceptados (2.7.0); referencias VoiceBlueprintPro (principal desde la 1.4.1), VoiceStudio, VidBee
     - Declarada por el Responsable (1.4.1, §33, n.º 2 y n.º 5); demanda de usuarios externos: pendiente
   * - NEED-06
     - Realizar las actividades de obtención, organización y transformación sin repartirlas entre aplicaciones y procedimientos distintos
     - SH-01
     - Hoy la obtención usa ehangor; las demás actividades requieren otras herramientas
     - Un recorrido continuo desde el contenido hasta su aprovechamiento
     - Fragmentación, pasos manuales entre herramientas, pérdida de procedencia
     - Propuesta de visión (1.4.0, §27); visión 1.0 (CLI de cientos de opciones, herramientas externas)
     - Declarada por el Responsable (1.4.1, §33, n.º 3); evidencia de usuarios externos: pendiente (U-03)
   * - NEED-07
     - Controlar los recursos propios, la privacidad y la permanencia de los datos, y poder trabajar sin depender de servicios innecesarios
     - SH-01 (P-B, P-D)
     - Todo el procesamiento actual es local; no hay procesamiento de contenido
     - Elegir dónde se procesa, cuánto recurso se usa y qué sale del equipo
     - Costes o exposición de datos no elegidos; imposibilidad de trabajar sin conexión
     - Propuesta de visión (1.4.0, §27); BR-49; D-28 (alternativas local, remota, híbrida)
     - Declarada por el Responsable (1.4.1, §33, n.º 4 y n.º 7); preferencias de usuarios externos: pendiente
   * - NEED-08
     - Usar el producto en el contexto y la plataforma que tenga (línea de comandos, escritorio, móvil)
     - SH-01
     - Solo existe la línea de comandos en Windows y Linux
     - Las mismas capacidades esenciales en cada contexto, respetando sus límites
     - Alcance limitado a quien use la línea de comandos
     - ADR-0032; OBJ-03
     - Declarada (orientación multiplataforma)
   * - NEED-09
     - Sostener el producto económicamente sin comprometer los datos ni el trabajo del Usuario
     - SH-02
     - Modelo comercial aprobado; mecanismos y precios pendientes
     - Ingresos en los segmentos previstos, con preservación de los datos
     - Producto no sostenible
     - :ref:`Modelo de negocio, §3 <business-business-model-and-case-3-modelo-comercial-aprobado>`; BR-54
     - Declarada
   * - NEED-10
     - Evolucionar el producto sin duplicar sus reglas por interfaz y absorber los cambios de las dependencias de forma controlada
     - SH-02, SH-03
     - Motor único con contratos independientes de la interfaz; dependencias fijadas
     - Cada interfaz reutiliza el motor; actualizar una dependencia es un cambio controlado
     - Divergencia entre interfaces; roturas por cambios externos
     - ADR-0032; R-07; visión 1.7, §3
     - Declarada
   * - NEED-11
     - Que el producto respete los controles de los sitios y proteja las credenciales y la privacidad del Usuario
     - SH-01, SH-07
     - Restricción vigente; credenciales sin capacidad implementada
     - Obtención dentro de los controles del sitio; credenciales protegidas
     - Bloqueos, exposición de credenciales, conflicto con titulares
     - Restricción del Responsable (2026-11-26); BR-12, BR-34, BR-35, BR-49
     - Declarada
   * - NEED-12
     - Validar cada entrega en la plataforma de destino sin depender de esperas ni pasos manuales innecesarios
     - SH-04
     - La sesión T42 dedicó el 51 % del tiempo a esperas
     - Validaciones que se ejecutan y comprueban por bloques
     - Validación lenta y propensa a errores
     - :ref:`Análisis, §2.2 <requirements-requirements-analysis-22-mapa-de-flujo-de-valor-de-la-sesion-de-validacion-1034>`
     - Observada (necesidad del proyecto, no del producto)
   * - NEED-13
     - Consumir y comprender el contenido multimedia en su idioma original o en otros idiomas disponibles, eligiendo la pista de audio y los subtítulos y pasando del medio a su transcripción, traducción o subtítulos y de vuelta
     - SH-01 (P-C, P-D)
     - No existe consumo en ehangor; las referencias reproducen pistas internas y externas y cambian de idioma, pero ninguna ofrece una vista de transcripción sincronizada (análisis de reproducción multimedia)
     - Consultar el contenido y sus productos de información en el idioma elegido sin perder la posición y sin obligar a generar un doblaje para leer una traducción
     - Fragmentación entre reproductor, editor de subtítulos y documentos; pérdida de contexto al consultar
     - 1.4.1, §4 (escenario de referencia) y §33, n.º 6; reconciliación de C19 (:ref:`capacidades, §12 <analysis-capabilities-12-reproduccion-multilingue>`)
     - Declarada por el Responsable (1.4.1, §33, n.º 6); demanda de usuarios externos: pendiente

.. _business-stakeholders-and-needs-41-direcciones-declaradas-y-validacion-externa:

4.1 Direcciones declaradas frente a validación externa
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Instrucción 1.4.3, §56. Una dirección expresamente declarada por el Responsable no se degrada a hipótesis por falta de entrevistas, ni se eleva a demanda demostrada. Tres afirmaciones distintas: **declaración** (el Responsable la establece como dirección y autoriza investigarla), **demanda externa** (usuarios distintos del Responsable la expresan o se observa su uso) y **aprobación de alcance** (casos de uso o requisitos aceptados). La 1.4.3, §2, reitera la dirección y la define como población de análisis, no como funcionalidad aprobada.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto (§56)
     - Necesidad
     - Declaración del Responsable
     - Aprobación de alcance
     - Demanda externa
     - Lo que no se afirma
   * - Organización
     - NEED-04
     - 1.4.1, §33, n.º 1; 1.4.3, §2 (organización, reutilización)
     - UC-25, UC-40 aceptados; modelo de organización sin decidir (Q1 a Q5)
     - No demostrada (U-01)
     - Que una colección, un proyecto o una biblioteca sean la forma de atenderla
   * - Productos derivados
     - NEED-05; NEED-13 en su consulta
     - 1.4.1, §33, n.º 2, n.º 5 y n.º 6; 1.4.3, §2 (transcripción, traducción, subtitulado, voz, doblaje, consulta y aprovechamiento de productos de información, preservación de resultados)
     - UC-33 a UC-38 aceptados con horizonte futuro; consumo multilingüe sin caso de uso (C19 candidata)
     - No demostrada (U-02)
     - Que el doblaje sea la vía para leer una traducción, o que el producto deba generar todo lo derivado
   * - Reducción de fragmentación
     - NEED-06
     - 1.4.1, §33, n.º 3; 1.4.3, §2 («reducir la fragmentación de actividades»)
     - Ningún caso de uso propio (ES-02)
     - No demostrada (U-03): falta evidencia de que los usuarios encadenan las actividades
     - Que la integración aporte más valor que herramientas separadas
   * - Control de recursos
     - NEED-07
     - 1.4.1, §33, n.º 4 y n.º 7; 1.4.3, §2 (procesamiento local cuando resulte apropiado; control de recursos y datos por parte del usuario)
     - C09 (obtención) con SUP-P04, SUP-P07 y SUP-P08 pendientes de medición; D-28 pendiente
     - No demostrada; viabilidad local sin cualificar (U-04, R-39)
     - Que el procesamiento local sea siempre viable o preferido
   * - Privacidad
     - NEED-07 (datos que salen del equipo, permanencia); NEED-11 (credenciales)
     - 1.4.1, §33, n.º 4; restricción del Responsable (2026-11-26); BR-49
     - BR-49 (modo privado) aprobada, sin implementar; BReq-07 candidato, como todos los BReq (:doc:`objetivos </business/business-objectives>`, §7)
     - No demostrada como preferencia de usuarios externos
     - Una norma legal aplicable: no está analizada (§7)

**Elementos de la dirección de la 1.4.3 (§2) sin necesidad registrada.** La *importación de contenido existente* (también «obtener o incorporar» en 1.4.1, §4, paso 1) y la *interoperabilidad* (canal Programa cliente, SUP-I01) no tienen ``NEED`` propio: la primera figuraba como investigación pendiente «sin necesidad registrada»; la 1.4.3, §2, la enumera entre las capacidades que representan la dirección como población de análisis, no como funcionalidad aprobada, e incorporarla a la dirección registrada en la :ref:`visión, §8 <product-vision-4-capacidades-del-producto>` es decisión pendiente del Responsable; la segunda solo tiene el perfil hipotético P-E. Se proponen como candidatas a la coordinación, que reserva los identificadores (hallazgos de la actividad, ``findings/proposals.md``); aquí no se crea ningún ``NEED``. La *continuidad de trabajos* y la *preservación de resultados* las atienden NEED-02 y BR-54; la *reutilización*, NEED-04 y NEED-05.

.. _business-stakeholders-and-needs-5-oportunidades:

5. Oportunidades
----------------

Una oportunidad no es una necesidad: describe una posibilidad cuyo valor debe demostrarse. La disponibilidad de una tecnología no es por sí misma una oportunidad de negocio.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Oportunidad
     - Clase
     - Necesidad que atendería
     - Valor que la justificaría
     - Estado
   * - OPP-01
     - Integrar en un mismo producto la obtención, la organización y la transformación del contenido
     - Mejora del producto
     - NEED-04, NEED-05, NEED-06
     - Menos pasos entre herramientas y conservación de la procedencia
     - Hipótesis: requiere evidencia de que los usuarios encadenan esas actividades
   * - OPP-02
     - Procesar localmente cuando los recursos lo permitan
     - Tecnológica
     - NEED-05, NEED-07
     - Privacidad, trabajo sin conexión y coste de inferencia no trasladado
     - Evidencia de ejecución local en referencias (VoiceStudio, Edge0); viabilidad en los equipos del Usuario sin cualificar (R-39)
   * - OPP-03
     - Llegar a los usuarios de Android e iOS con el mismo motor
     - Comercial
     - NEED-08, NEED-09
     - Alcance y ingresos en los segmentos móviles
     - Viabilidad técnica por cualificar (R-31, R-33); canales pendientes (D-27)
   * - OPP-04
     - Ofrecer información derivada como valor diferencial frente a herramientas que solo obtienen
     - Comercial
     - NEED-05, NEED-09
     - Diferenciación y, si se decide, capacidades incluidas por modalidad
     - Hipótesis; depende de D-28
   * - OPP-05
     - Reaccionar a las condiciones externas sin intervención
     - Mejora del producto
     - NEED-01, NEED-02
     - Menos trabajo manual y menos intentos gastados
     - Problema observado (T42); capacidad aceptada (UC-11, UC-17), sin implementar

.. _business-stakeholders-and-needs-6-relaciones:

6. Relaciones
-------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Necesidad
     - Objetivo de negocio
     - Requisito de negocio
     - Requisitos de stakeholder
     - Capacidades
   * - NEED-01
     - OBJ-01
     - BReq-02
     - StReq-01
     - C01, C02, C03, C07, C14
   * - NEED-02
     - OBJ-01
     - BReq-01
     - StReq-02
     - C05, C07, C12
   * - NEED-03
     - OBJ-02
     - BReq-03
     - StReq-03
     - C11, C13
   * - NEED-04
     - OBJ-05
     - BReq-06
     - StReq-04
     - C04, C17
   * - NEED-05
     - OBJ-05
     - BReq-06
     - StReq-05
     - C16
   * - NEED-06
     - OBJ-05
     - BReq-06
     - —
     - C16, C17 (hipótesis)
   * - NEED-07
     - OBJ-05 (relacionarla también con OBJ-01 o aprobar un objetivo propio es una decisión del Responsable: :doc:`objetivos de negocio </business/business-objectives>`, §8)
     - BReq-07
     - StReq-06
     - C09, C12, C16
   * - NEED-08
     - OBJ-03
     - BReq-04
     - — (no se creó StReq-07: duplicaría BReq-04 y no es verificable como requisito de un interesado)
     - C10 y todas las capacidades por contexto
   * - NEED-09
     - OBJ-04
     - BReq-05
     - —
     - C18
   * - NEED-10
     - OBJ-03
     - BReq-04
     - —
     - C13, C15
   * - NEED-11
     - OBJ-01
     - BReq-07
     - StReq-08
     - C08
   * - NEED-12
     - —
     - —
     - —
     - — (necesidad del proyecto: la atiende la planificación de las campañas)
   * - NEED-13
     - OBJ-05 (propuesta; aprobación del Responsable)
     - BReq-06 o uno propio (decisión del Responsable)
     - —
     - C19 (contribuyen C02, C16.1, C16.2, C16.4 y C16.6)

La columna de requisitos de stakeholder y la de capacidades las mantienen sus autoridades (:doc:`requisitos de stakeholder </requirements/stakeholder-requirements>`, :doc:`modelo de capacidades </analysis/capabilities>`); esta tabla es su entrada, no su sustituto. NEED-06, NEED-08, NEED-09 y NEED-10 no tienen requisito de stakeholder: la primera la declaró el Responsable como dirección (1.4.1, §33) sin interesado externo que la haya expresado y las otras tres son orientaciones o necesidades del negocio, que expresan los BReq. El identificador StReq-07 quedó sin asignar.

.. _business-stakeholders-and-needs-7-validacion-pendiente:

7. Validación pendiente
-----------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Información que lo validaría
     - Impacto de una interpretación incorrecta
   * - Perfiles P-C, P-D, P-E, NEED-04 a NEED-07 y NEED-13
     - El Responsable las declaró como dirección del producto (1.4.1, §33), lo que autoriza investigarlas y reconciliarlas; no las valida con interesados externos ni aprueba los requisitos derivados. Falta la declaración de usuarios reales (entrevistas, encuestas, uso observado)
     - Capacidades construidas sin demanda; organización del contenido equivocada
   * - NEED-06 (fragmentación)
     - Evidencia de que los usuarios encadenan obtención, organización y transformación
     - La integración no aportaría valor frente a herramientas separadas
   * - SH-07 como interesado
     - Confirmación del Responsable. La 1.4.3 aporta evidencia indirecta (efectos observados en T42-D5) y la dirección «adquisición autorizada» (§2), que no equivalen a la confirmación
     - Restricciones mal atribuidas
   * - SH-03 y SH-04 como interesados distintos del Responsable
     - Que el Responsable asigne esos roles a otra persona
     - Intereses del desarrollo atribuidos a personas inexistentes
   * - Normas legales aplicables (privacidad, derechos de autor)
     - Análisis con fuentes jurídicas adecuadas; hoy no hay ninguno
     - Restricciones omitidas o inventadas; regulador atribuido sin fundamento
   * - Importación e interoperabilidad como necesidades (§4.1)
     - Identificador reservado por la coordinación y su contrato de necesidad
     - Dirección declarada sin necesidad que la trace
   * - SH-08
     - Elección de una red (D-26)
     - Ninguna mientras no se elija

.. _business-stakeholders-and-needs-8-organizacion-en-productos-de-referencia:

8. Organización en productos de referencia
------------------------------------------

Estructuras leídas en el código de las referencias (técnica de descubrimiento, nivel L2; no son evidencia de usuarios de ehangor). Alimentan la evaluación de conceptos del :doc:`modelo conceptual </analysis/domain-model>`.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Escenario
     - Productos donde aparece
     - Productos que no lo representan
   * - Un recurso en varias agrupaciones
     - NewPipe (``PlaylistStreamEntity``, ``FeedGroupSubscriptionEntity``), vlc-android (playlists y agrupaciones derivadas), Electrum (etiquetas por identificador)
     - Seal, YTDLnis, VidBee, YTDownload-2026, Parabolic (playlist como atributo); Ghost-Downloader-3 (categoría exclusiva)
   * - Resultado derivado de otro
     - VidBee (tarea hija de transcripción o conversión), VoiceStudio (historiales de doblaje, generación y exportación), yt-dlp (``--split-chapters``, ``--keep-video``)
     - Seal, NewPipe, Parabolic, YTDownload-2026
   * - Varias representaciones del mismo contenido
     - YTDownload-2026 (resultados tipados), YTDLnis (varias rutas), NewPipe (misiones de audio, video y subtítulo), VoiceStudio (pistas)
     - Seal, Parabolic
   * - Trabajo sin agrupación
     - Todos; explícito en VoiceStudio (``jobs.project_id`` anulable) y VidBee (``parentId`` nulo)
     - —
   * - Agrupación que no es trabajo
     - NewPipe, vlc-android, VoiceStudio (proyectos), YTDLnis (fuentes observadas), Ghost-Downloader-3 (categoría)
     - —
   * - Agrupación que sí es trabajo
     - Open Video Downloader (grupo cancelable), VidBee (tarea de playlist), ehangor (job de expansión)
     - —
   * - Historial frente a propiedad de archivos
     - Problema conocido: YTDLnis (``CHANGELOG.md``: borrar del historial borró la carpeta)
     - —
   * - Anotación del usuario
     - Electrum (etiquetas), VoiceStudio (``starred``), vlc-android (favoritos)
     - Resto

Commits y rutas de cada lectura: Seal ``5a4f5fb9``, YTDLnis ``0c2fd4eb``, NewPipe ``62c87aa6b``, VidBee ``587f0d0``, Ghost-Downloader-3 ``b824a78f``, YTDownload-2026 ``0abda8e`` (sin licencia: solo ideas), Parabolic ``1118e6a3``, Open Video Downloader ``c402ee3``, VoiceStudio ``d9061408c``, vlc-android ``17fbcc953``, Electrum ``fa102a250``.
