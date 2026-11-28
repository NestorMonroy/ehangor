.. _analysis-actors:

=================
Modelo de actores
=================

:Responsabilidad: quién interactúa con ehangor, con qué objetivo y en qué casos de uso, y qué interesado desempeña cada actor.
:Estado: consolidado en la instrucción ehangor 1.0.0. La lista de actores sigue siendo autoridad del :ref:`modelo de casos de uso, §1 <requirements-use-case-model-1-actores>`; este documento añade su clasificación, sus objetivos y su relación con los procesos. Reconciliado en la instrucción ehangor 1.4.0 (§56): distingue interesado, actor, rol, sistema externo, servicio externo y entidad del dominio (§3) y relaciona cada actor con los interesados de :doc:`interesados y necesidades </business/stakeholders-and-needs>` (§4). No se añadió ni retiró ningún actor.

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

2. Actores del proceso de desarrollo y validación
-------------------------------------------------

No son actores del producto: actúan sobre el proyecto.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Actor
     - Responsabilidad
     - Dónde
   * - Responsable
     - Decide alcance, aprobaciones y modelo comercial
     - :ref:`Gobierno, §2 <project-management-governance-2-roles-y-autoridades>`
   * - Evaluador
     - Valida un commit en Windows (VUC-01 a VUC-08)
     - :doc:`Modelo de casos de uso de la validación </engineering/validation-use-case-model>`
   * - Agente de implementación
     - Analiza, diseña, implementa y verifica según las instrucciones
     - :ref:`Gobierno, §2 <project-management-governance-2-roles-y-autoridades>`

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
     - SH-01 a SH-08 (:ref:`interesados <business-stakeholders-and-needs-2-interesados>`)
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
