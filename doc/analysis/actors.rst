.. _analysis-actors:

=================
Modelo de actores
=================

:Responsabilidad: quién interactúa con ehangor, con qué objetivo y en qué casos de uso, y qué interesado desempeña cada actor.
:Estado: consolidado en la instrucción ehangor 1.0.0. La lista de actores sigue siendo autoridad del :ref:`modelo de casos de uso, §1 <requirements-use-case-model-1-actores>`; este documento añade su clasificación, sus objetivos y su relación con los procesos. Reconciliado en la instrucción ehangor 1.4.0 (§56): distingue interesado, actor, rol, sistema externo, servicio externo y entidad del dominio (§3) y relaciona cada actor con los interesados de :doc:`interesados y necesidades </business/stakeholders-and-needs>` (§4). No se añadió ni retiró ningún actor. Reconciliado en la instrucción ehangor 1.4.3 (§52, §106): §2 distingue roles de proyecto, *Agent Roles* y actores del sistema de validación; §3.1 separa el modelo del producto del modelo del desarrollo con las ocho nociones del §52; §5 añade los hallazgos sobre bibliotecas integradas y agentes. Ningún actor se añade ni se retira. En la integración de propuestas de la 1.4.3 (actividad ``cross-authority-reconciliation``) se enlaza §3.1 con la coordinación de agentes, §15, en lugar de añadir al §3 el párrafo propuesto por ``agent-roles-and-skills``, que §3.1 ya cubre.

.. _analysis-actors-1-actores-del-producto:

1. Actores del producto
-----------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Actor
     - Clase
     - Inicia
     - Objetivos principales
     - Casos de uso
     - Proceso
   * - User
     - Persona, principal
     - Sí
     - Instalar y verificar; encolar; obtener sin vigilar; administrar jobs y resultados; configurar; trasladar y conservar la cola; procesar y organizar (horizonte futuro)
     - UC-01 a UC-11, UC-14 a UC-41 (los aceptados y candidatos que lo nombran)
     - P1 a P6
   * - Programa cliente
     - Sistema externo, principal (canal)
     - Sí
     - Usar las operaciones sin interpretar texto
     - Los del User (no tiene propios)
     - P1, P2
   * - Media site
     - Sistema externo, secundario
     - No
     - — (responde o restringe)
     - UC-02, UC-03, UC-04, UC-11, UC-15, UC-24
     - P1
   * - Mantenedor
     - Persona, secundario
     - No (recibe)
     - Recibir informes; cualificar dependencias
     - UC-16, UC-27
     - P4
   * - Sistema de archivos
     - Sistema, secundario (recurso del equipo)
     - No
     - —
     - UC-17, UC-25
     - P1, P3
   * - Servicio de SponsorBlock
     - Servicio externo, secundario
     - No
     - —
     - UC-03 A18
     - P1
   * - Temporizador
     - Tiempo, secundario
     - Sí (sucesos temporales)
     - Abrir y cerrar ventanas
     - UC-21
     - P2

Los procesos P1 a P6 están en el :doc:`modelo de procesos </analysis/processes>`.

.. _analysis-actors-2-actores-del-proceso-de-desarrollo-y-validacion:

2. Participantes del proceso de desarrollo y validación
-------------------------------------------------------

No son actores del producto: actúan sobre el proyecto. Hasta la 1.4.2 esta tabla los llamaba a todos «actores»; según el §52 de la 1.4.3, solo el Evaluador es actor, y lo es de otro sistema modelado (la validación), no de ehangor.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Participante
     - Noción (§3.1)
     - Responsabilidad
     - Dónde
   * - Responsable
     - Interesado (SH-02) y autoridad de aprobación; asume los roles de proyecto «Gestión del producto» y «Dirección del proyecto»
     - Decide alcance, aprobaciones y modelo comercial
     - :ref:`Gobierno, §2 <project-management-governance-2-roles-y-autoridades>`
   * - Evaluador
     - Rol de ADR-0023 desempeñado por el Responsable (SH-04), que aporta la evidencia de Windows del rol de proyecto «Cualificación técnica» (gobierno, §2); actor del sistema de validación
     - Valida un commit en Windows (VUC-01 a VUC-08)
     - :doc:`Modelo de casos de uso de la validación </engineering/validation-use-case-model>`
   * - Agente de implementación
     - Denominación del gobierno para quien ejecuta los roles de proyecto delegados; lo desempeñan instancias de agente con *Agent Roles* (catálogo de la 1.4.3, §57 a §72: :ref:`coordinación de agentes, §16 <project-management-agent-coordination-16-catalogo-de-agent-roles>`)
     - Analiza, diseña, implementa y verifica según las instrucciones
     - :ref:`Gobierno, §2 <project-management-governance-2-roles-y-autoridades>`; :doc:`coordinación de agentes </project-management/agent-coordination>`

.. _analysis-actors-3-interesado-actor-rol-y-entidad:

3. Interesado, actor, rol, sistema, servicio y entidad del dominio
------------------------------------------------------------------

Seis nociones que no se confunden (1.4.0, §56). Un interesado puede desempeñar varios roles; un actor no representa necesariamente a una persona determinada; un componente técnico no es un actor de negocio.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Noción
     - Qué es
     - Ejemplos en ehangor
     - No es
   * - Interesado
     - Tiene interés en ehangor o es afectado por él; puede no interactuar nunca con el producto
     - SH-01, SH-02 y SH-05 a SH-08 (:ref:`interesados <business-stakeholders-and-needs-2-interesados>`); SH-03 y SH-04 son roles de SH-02 (:ref:`interesados, §2.1 <business-stakeholders-and-needs-21-reconciliacion-de-cada-interesado>`)
     - Un actor: SH-07 (titulares de contenido) no interactúa; SH-02 (Responsable) decide pero no usa el producto como actor
   * - Actor
     - Papel externo que participa en una interacción con el producto
     - User, Programa cliente, Media site, Mantenedor, Sistema de archivos, Servicio de SponsorBlock, Temporizador
     - Una persona concreta ni un segmento de mercado
   * - Rol
     - Papel que desempeña un interesado al interactuar
     - SH-01 desempeña User y, al automatizar, el canal Programa cliente; SH-03 desempeña Mantenedor; SH-04 desempeña Evaluador en el sistema de validación
     - Un interesado distinto por cada papel
   * - Sistema externo
     - Sistema que interactúa con ehangor y del que ehangor no responde
     - Sitios de medios (actor Media site); programa cliente; sistema de archivos y sistema operativo
     - Un componente que ehangor usa: la librería de extracción y los programas de conversión son **dependencias**, no actores
   * - Servicio externo
     - Servicio remoto que aporta información o procesamiento
     - Servicio de SponsorBlock (actor); proveedor de procesamiento elegido por el Usuario y fuentes de modelos (entidades del :doc:`contexto </analysis/system-context>`, no actores); red de publicidad (candidata)
     - Un interesado: la red de publicidad es a la vez interesado candidato (SH-08) y, si se elige, servicio externo
   * - Entidad del dominio
     - Concepto del negocio sobre el que actúan los actores
     - Contenido, job, cola, resultado, suscripción, colección, modelo de inferencia (:doc:`modelo conceptual </analysis/domain-model>`)
     - Un actor: una suscripción origina jobs, pero no interactúa; «fuente de contenido» es entidad, el sitio que la sirve es el actor

.. _analysis-actors-31-modelo-del-producto-y-modelo-del-desarrollo:

3.1 Modelo del producto y modelo del desarrollo
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Ocho nociones de la instrucción 1.4.3, §52, en los dos modelos que no se confunden: el **modelo del producto** (ehangor y quienes interactúan con él) y el **modelo del desarrollo** (quienes y con qué construyen ehangor). Lo que pertenece solo al desarrollo no aparece en el :doc:`contexto del sistema </analysis/system-context>` ni en los casos de uso del producto. La :ref:`coordinación de agentes, §15 <project-management-agent-coordination-15-distinciones>` aplica estas nociones a la ejecución mediante agentes sin redefinirlas.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Noción (§52)
     - Responsabilidad
     - En el modelo del producto
     - En el modelo del desarrollo
     - No es
   * - Interesado (*stakeholder*)
     - Persona u organización con intereses, necesidades, derechos, influencia o autoridad
     - SH-01, SH-05 a SH-08
     - SH-02; SH-03 y SH-04 como roles del Responsable (:ref:`interesados, §2.1 <business-stakeholders-and-needs-21-reconciliacion-de-cada-interesado>`)
     - Un actor ni un agente: un agente no tiene intereses ni derechos propios en ehangor
   * - Actor
     - Rol externo que participa en una interacción con el sistema modelado
     - User, Programa cliente, Media site, Mantenedor, Sistema de archivos, Servicio de SponsorBlock, Temporizador (§1)
     - Evaluador, actor del sistema de validación (VUC-01 a VUC-08)
     - Un agente que desarrolla ehangor ni una biblioteca integrada (§5)
   * - Rol de proyecto (*project role*)
     - Responsabilidad dentro del desarrollo
     - —
     - Gestión del producto, Dirección del proyecto, Análisis de negocio, Requisitos, Análisis y diseño, Arquitectura, Cualificación técnica, Publicación y distribución, Calidad y aceptación (:ref:`gobierno, §2 <project-management-governance-2-roles-y-autoridades>`). ADR-0023 llama también «roles» a Responsable del proyecto, Agente de implementación y Evaluador en Windows; el gobierno, §2, los registra como quienes asumen los nueve («Lo asume hoy») y el §2 de este documento da la noción de cada uno. Si esos tres son roles de proyecto en el sentido del §52 o denominaciones de quien los asume es una lectura de ADR-0023 pendiente del Responsable; mientras tanto se cuentan aparte de los nueve
     - Una persona ni una herramienta (ADR-0023)
   * - *Agent Role*
     - Responsabilidad operativa delegable a un agente
     - —
     - Responsabilidad persistente al servicio de un rol de proyecto (por ejemplo, análisis de negocio o UI/UX); propone y ejecuta, no aprueba
     - Un rol de proyecto ni una asignación concreta
   * - Instancia de agente (*agent instance*)
     - Instancia que ejecuta una asignación
     - —
     - Cada ejecución con su asignación, su rama ``ws/<actividad>`` y su *worktree* (:doc:`coordinación de agentes </project-management/agent-coordination>`, §4)
     - Un actor del producto: cuando un agente ejecuta la línea de comandos para verificarla, desempeña el papel del User en una prueba del desarrollo, no un actor nuevo
   * - Herramienta (*tool*)
     - Recurso utilizado para actuar
     - — (los componentes de extracción y conversión son **dependencias** del producto, no herramientas de un agente: §3)
     - Git, uv, Sphinx, PlantUML, los verificadores del repositorio y las herramientas del entorno del agente
     - Un actor ni un componente del producto
   * - Modelo (*model*)
     - Recurso de inferencia
     - Modelo de inferencia (DC-18), entidad del dominio que el Usuario administra (UC-39); sus fuentes son entidades externas del contexto
     - Modelo que usa un agente para inferir; recurso del entorno del desarrollo
     - El mismo concepto: elegir el modelo que usa un agente no selecciona un modelo del producto, ni al revés
   * - Autoridad de aprobación (*approval authority*)
     - Autoridad facultada para aprobar una decisión
     - — (las decisiones del Usuario sobre sus recursos y datos son interacciones del producto, no aprobaciones del proyecto)
     - Responsable: decisiones reservadas (:ref:`gobierno, §2 <project-management-governance-2-roles-y-autoridades>`)
     - Un agente ni el coordinador de agentes

.. _analysis-actors-4-actores-e-interesados:

4. Actores e interesados
------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Actor
     - Interesado que lo desempeña o al que afecta
     - Relación
   * - User
     - SH-01 Usuario
     - Rol principal del interesado; sus perfiles P-A a P-E son hipótesis o declaraciones, no actores
   * - Programa cliente
     - SH-01 Usuario (perfil P-E, hipótesis)
     - Canal: el Usuario actúa a través de otro programa
   * - Media site
     - SH-07 Titulares de contenido y operadores de sitios (interesado hipotético)
     - El actor es el papel técnico del sitio; el interés del titular se expresa como restricción
   * - Mantenedor
     - SH-03 Mantenedor
     - Rol del interesado en los casos de uso de diagnóstico y dependencias
   * - Sistema de archivos
     - Ninguno
     - Recurso del equipo del Usuario
   * - Servicio de SponsorBlock
     - Ninguno registrado
     - Servicio externo sin interesado identificado; *propuesta*: valorar si su comunidad es un proveedor de capacidades (SH-06)
   * - Temporizador
     - Ninguno
     - Actor de tiempo
   * - (sin actor)
     - SH-02 Responsable; SH-05 Canales de distribución; SH-06 Proveedores de componentes; SH-08 Red de publicidad
     - Condicionan o deciden; no interactúan en ningún caso de uso aceptado. Los canales intervienen en UC-41 (candidato) a través del adaptador del canal, sin actor declarado

5. Hallazgos
------------

- El actor **Media site** es secundario en todos los casos de uso, pero sus respuestas desencadenan reglas (BR-01, BR-41) que cambian el comportamiento de la cola; su relación se modela como sucesos externos (:ref:`análisis, §4.2 <requirements-requirements-analysis-42-lista-de-sucesos-externos-y-temporales>`).
- El **Temporizador** es el único actor de tipo tiempo. BR-19 (recuperación al arrancar) no lo usa: la inicia el User al ejecutar ``run``.
- No hay un actor para las **tiendas** ni para el **proveedor de pagos o de publicidad**: el modelo comercial aprobado (UC-41 candidato) no los ha seleccionado; se modelarán cuando D-25 a D-27 se resuelvan.
- La descripción del actor User en el modelo de casos de uso («persona que usa la línea de comandos en Windows 10/11 x64») describe el primer contexto, no el actor: los casos de uso aceptados para el escritorio gráfico y los móviles lo nombran igual (ADR-0032). *Propuesta* para el modelo de casos de uso: describir al User sin la interfaz ni la plataforma.
- Las **fuentes de modelos** y el **proveedor de procesamiento elegido por el Usuario** aparecen en precondiciones de UC-33 a UC-39 sin ser actores. Si se elevan a actores secundarios lo decide el modelo de casos de uso; aquí se registran como servicios externos del contexto.
- **Bibliotecas integradas (1.4.3, §106).** Una biblioteca que ehangor integra es un componente externo (dependencia), no un actor, aunque ehangor no responda de ella (:ref:`contexto, §1 <analysis-system-context-1-frontera>`): la librería de extracción hoy (§3) y, si se eligieran, un reproductor usado como biblioteca o un motor de inferencia local (:doc:`reproducción multimedia </knowledge-base/research/multimedia-playback-analysis>`, alternativa C). La aplicación externa con la que el User abre un resultado (UC-25 A7, ausente) recibe un archivo a través del sistema operativo y no participa en el comportamiento del caso de uso; *propuesta* para el modelo de casos de uso: no modelarla como actor salvo que una alternativa (por ejemplo, un canal de control del reproductor) le dé interacción propia.
- **Agentes de desarrollo (1.4.3, §106).** Ningún caso de uso aceptado o candidato tiene un agente de inteligencia artificial como actor. Los agentes pertenecen al modelo del desarrollo (§2, §3.1); el proveedor de procesamiento que elige el Usuario es un servicio externo del producto, no un agente.
