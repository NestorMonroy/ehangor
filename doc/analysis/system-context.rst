.. _analysis-system-context:

====================
Contexto del sistema
====================

:Responsabilidad: delimitar ehangor sin necesidad de conocer su implementación: en qué entorno se usa, con qué participantes y entidades externas se relaciona, qué intercambia con ellos, qué alcance tiene y qué responsabilidades asume o deja fuera.
:Estado: consolidado en la instrucción ehangor 1.0.0 a partir del :doc:`modelo de casos de uso </requirements/use-case-model>`, la :doc:`visión </product/vision>`, el :doc:`diseño </architecture/current-architecture>` y el :doc:`registro de dependencias </engineering/dependency-register>`. Reconciliado en la instrucción ehangor 1.4.0 (§58–§62) con la visión 2.0: el contexto se describe por responsabilidades y no por componentes internos; se añaden el alcance por estado (§4), los límites de responsabilidad (§5) y el contexto multiplataforma (§6); el diagrama Mermaid se sustituye por un diagrama de contexto en PlantUML. Reconciliado en la instrucción ehangor 1.4.3 (§52, §106): la frontera excluye expresamente el modelo del desarrollo (§1, §3.1); se añade la aplicación del Usuario que abre un resultado (§3); la importación pasa de «sin necesidad registrada» a dirección declarada sin necesidad (§4, §8). El diagrama no cambia.

.. _analysis-system-context-1-frontera:

1. Frontera
-----------

**Dentro del sistema (responsabilidades de ehangor):** recibir lo que el Usuario pide; obtenerlo sin vigilancia; conservar el trabajo pedido y el realizado y retomarlo; administrar los resultados y su procedencia; informar del estado y de las causas; y, en la dirección aceptada, organizar y transformar el contenido. Hoy existe solo la obtención con una cola persistente y su primera interfaz, la línea de comandos.

**Fuera del sistema:** las personas y los programas que lo usan; los sitios de los que procede el contenido; los servicios externos que aportan información o procesamiento; los componentes externos de extracción y conversión multimedia que ehangor usa sin reimplementar; el equipo del Usuario con su sistema operativo, su almacenamiento, su red y sus recursos de procesamiento; y los canales que distribuyen el producto.

**Fuera del contexto del producto (modelo del desarrollo):** el Responsable en su función de autoridad de aprobación, los roles de proyecto, los *Agent Roles*, las instancias de agente, sus herramientas y sus modelos de inferencia. No son entidades externas de ehangor: construyen ehangor y no interactúan con él como producto (1.4.3, §52 y §106; :ref:`actores, §3.1 <analysis-actors-31-modelo-del-producto-y-modelo-del-desarrollo>`).

.. _analysis-system-context-2-diagrama-de-contexto:

2. Diagrama de contexto
-----------------------

**Pregunta de análisis:** ¿con qué participantes y entidades externas se relaciona ehangor, qué intercambia con cada uno y dónde termina su responsabilidad? ehangor aparece como una sola caja: el diagrama no representa componentes internos ni arquitectura futura (1.4.0, §62).

.. figure:: diagrams/system-context-overview.svg
   :alt: ehangor como una caja con sus participantes, servicios externos, componentes externos, equipo del Usuario y canales

   Contexto del sistema (fuente: ``diagrams/system-context-overview.puml``). Línea continua: relación de la línea base implementada; discontinua: aceptada sin implementar, candidata o futura.

.. _analysis-system-context-3-entorno-y-entidades-externas:

3. Entorno y entidades externas
-------------------------------

**Entorno de utilización:** los equipos del Usuario, con recursos de procesamiento, almacenamiento y conexión variables (incluidos equipos y conexiones modestos, perfil P-B), frente a sitios que pueden restringir el acceso y con dependencias externas que cambian (:ref:`visión, §6 <product-vision-6-contexto-de-uso>`). Hoy, la línea de comandos en Windows 10/11 x64 (plataforma inicial, ADR-0004) y en Linux para el desarrollo.

La columna «Clase» distingue participante (actor), servicio externo, fuente, componente externo, recurso y canal; un interesado (``SH-NN``) no es un actor (:doc:`modelo de actores </analysis/actors>`).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Entidad
     - Clase
     - Interacción con ehangor
     - Información o recurso que aporta
     - Estado
     - Fuente
   * - Usuario
     - Participante (actor User); desempeñado por SH-01
     - Pide, configura, consulta y administra
     - Peticiones, preferencias, credenciales que aporta; recibe resultados, estado y avisos
     - Implementado (línea de comandos)
     - :doc:`Actores </analysis/actors>`
   * - Programa cliente
     - Participante (canal del Usuario); sistema externo
     - Usa las operaciones con un contrato estructurado
     - Las mismas peticiones que el Usuario, sin interpretar texto
     - Aceptado, sin implementar (SUP-I01, D-17)
     - Idem
   * - Mantenedor
     - Participante secundario; rol de SH-03
     - Recibe el informe de diagnóstico; cualifica dependencias
     - Versiones cualificadas de las dependencias
     - Aceptado, sin implementar (UC-16, UC-27)
     - Idem
   * - Temporizador
     - Participante de tiempo
     - Abre y cierra las ventanas de ejecución
     - Sucesos temporales
     - Aceptado, sin implementar (UC-21)
     - Idem
   * - Sitios de medios
     - Fuente multimedia (actor Media site); sus titulares son SH-07
     - Responden a la extracción y la descarga; pueden restringirlas
     - Contenido, metadatos, información complementaria, restricciones
     - Implementado; reacción a restricciones sin implementar (UC-11)
     - Idem
   * - Servicio de segmentos (SponsorBlock)
     - Servicio externo
     - Proporciona los segmentos de un video
     - Segmentos marcados por su comunidad
     - Aceptado, sin implementar (UC-03 A18)
     - Idem
   * - Fuentes de modelos de procesamiento
     - Fuente externa
     - Proporcionan modelos con su licencia
     - Modelos, versiones, licencias
     - Aceptado con horizonte futuro (UC-39, H5)
     - :doc:`Modelo de casos de uso </requirements/use-case-model>`
   * - Proveedor de procesamiento elegido por el Usuario
     - Servicio externo (lo elige y paga el Usuario)
     - Procesa texto o audio que sale del equipo, solo si el Usuario lo elige
     - Traducciones, resúmenes, voz
     - Propuesto en flujos alternativos (UC-34 A5); alternativa de D-28
     - :doc:`Modelo de negocio, §7 </business/business-model-and-case>`
   * - Componentes de extracción y conversión multimedia
     - Componente externo (dependencia legítima): librería de extracción, programas de conversión y de ejecución de JavaScript
     - ehangor los usa sin reimplementarlos
     - Extracción, selección de formatos, unión y conversión, comprobación de resultados
     - Implementado (versiones fijadas: ADR-0002, ADR-0018, ADR-0038)
     - :doc:`Dependencias </engineering/dependency-register>`
   * - Equipo del Usuario
     - Recurso: sistema operativo, sistema de archivos (actor secundario en UC-17 y UC-25), procesos, red y recursos de procesamiento
     - Aloja el producto, sus datos y sus resultados; ejecuta los procesos; limita los recursos
     - Almacenamiento, procesos, conectividad, capacidad de cómputo
     - Implementado; validación en Windows pendiente
     - ADR-0013, ADR-0029
   * - Aplicaciones del Usuario
     - Sistema externo del equipo (no actor: recibe un archivo a través del sistema operativo)
     - ehangor le entrega un resultado para abrirlo
     - Reproducción o edición fuera de ehangor
     - Aceptado, ausente (UC-25 A7)
     - :doc:`Actores, §5 </analysis/actors>`
   * - Canales de distribución
     - Canal (SH-05)
     - Distribuyen el producto e imponen sus políticas
     - Paquetes, actualizaciones, mecanismos de prueba y compra
     - Distribución directa vigente; tiendas sin decidir (D-27)
     - :ref:`Modelo de negocio, §6 <business-business-model-and-case-6-mecanismos-de-cada-canal-documentacion-oficial>`
   * - Red de publicidad
     - Servicio externo (SH-08, candidata)
     - Muestra anuncios en Android e iOS tras el periodo inicial
     - Anuncios; tratamiento de datos propio (R-41)
     - Candidata: no elegida (D-26); nunca en Windows
     - :ref:`Modelo de negocio, §3 <business-business-model-and-case-3-modelo-comercial-aprobado>`

.. _analysis-system-context-4-alcance:

4. Alcance
----------

Alcance por estado (1.4.0, §59). Lo encontrado en referencias no entra automáticamente en el alcance.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Alcance
     - Contenido
     - Autoridad
   * - Actual (existe)
     - Obtención con cola persistente por línea de comandos: encolar, expandir playlists, descargar, cancelar, reintentar, listar, ver, purgar, recuperar tras un cierre y diagnosticar el entorno (flujos básicos de UC-01 a UC-10)
     - :ref:`Análisis estratégico, §3.1 <business-strategy-analysis-31-producto>`
   * - Aprobado (aceptado, sin autorización para implementar)
     - 38 casos de uso aceptados; modelo comercial aprobado
     - :ref:`Visión, §8 <product-vision-4-capacidades-del-producto>`
   * - Candidato
     - UC-41, UC-42, UC-43; capacidades candidatas del :doc:`modelo de capacidades </analysis/capabilities>` (reproducción integrada, entre otras); objetivos de negocio y requisitos de negocio
     - Modelo de casos de uso, §4; capacidades
   * - Futuro
     - Escritorio gráfico, Android e iOS (H2 a H4); procesamiento y organización (H5 a H7); acceso comercial (H9)
     - :doc:`Hoja de ruta </product/product-roadmap>`
   * - Fuera de alcance
     - Clonación de voz; edición multimedia general; administración general de cuentas; recortes de voz para otros productos; mecanismos para evadir controles de los sitios; ejecución de comandos o scripts arbitrarios
     - :ref:`Visión, §9 <product-vision-9-limites>`
   * - Investigación pendiente
     - Modelo de organización del contenido (NEED-04); viabilidad móvil (R-31, R-33); procesamiento local en los equipos del Usuario (U-04); importación de contenido ya obtenido fuera de ehangor (dirección declarada en la 1.4.3, §2, y «obtener o incorporar» en la 1.4.1, §4; sin necesidad registrada: :ref:`interesados y necesidades, §4.1 <business-stakeholders-and-needs-41-direcciones-declaradas-y-validacion-externa>`); otras plataformas de escritorio (SUP-C06)
     - :doc:`Modelo conceptual </analysis/domain-model>`; lista de riesgos; análisis estratégico, §7

.. _analysis-system-context-5-limites-de-responsabilidad:

5. Límites de responsabilidad
-----------------------------

Una responsabilidad externa no se implementa dentro de ehangor por el hecho de que ehangor dependa de ella (1.4.0, §60).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Participante
     - Responde de
     - ehangor responde de
   * - ehangor
     - Pedir, obtener, conservar y retomar el trabajo; resultados y procedencia; estado y causas comprensibles; preservación de los datos ante fallos, versiones y transiciones comerciales (BR-54)
     - —
   * - Usuario
     - Lo que pide y obtiene; las credenciales y claves que aporta; la elección de recursos, proveedores y destino; el uso de lo obtenido
     - Proteger sus credenciales y su privacidad (BR-49, NEED-11); no presuponer decisiones que le corresponden
   * - Sistema operativo
     - Procesos, sistema de archivos, permisos, ejecución en segundo plano, programación de tareas
     - Usar esos servicios y terminar lo que inicia (árbol de procesos)
   * - Servicios externos
     - Su disponibilidad, sus datos y sus condiciones
     - Tratar su indisponibilidad como una condición y conservar el trabajo
   * - Fuentes multimedia
     - El contenido, sus controles y restricciones
     - Respetar los controles (restricción del Responsable, 2026-11-26) y reaccionar a las restricciones sin gastar intentos (UC-11)
   * - Herramientas externas
     - Extracción y conversión multimedia
     - Elegir versiones cualificadas, localizarlas, verificarlas y diagnosticar su estado (C13)
   * - Recursos de procesamiento
     - Capacidad de cómputo, memoria y almacenamiento del equipo
     - Respetar los límites que el Usuario fije y admitir trabajo según los recursos (C09; SUP-P04, SUP-P07 y SUP-P08 pendientes de medición; SUP-P10 propuesto)
   * - Canales de distribución
     - Sus políticas de contenido, compras y privacidad
     - Cumplirlas al publicar (SUP-C12, SUP-C13)
   * - Mantenedor
     - Cualificar dependencias y publicar
     - Darle información de diagnóstico sin datos sensibles (SUP-O03)

.. _analysis-system-context-6-contexto-multiplataforma:

6. Contexto multiplataforma
---------------------------

La dirección multiplataforma se conserva (ADR-0032). Los contextos no requieren interfaces idénticas; no se seleccionan frameworks ni mecanismos (1.4.0, §61). Las diferencias proceden de documentación externa ya registrada; ninguna se ha comprobado con un experimento propio en móviles.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dimensión
     - Línea de comandos
     - Escritorio gráfico
     - Android
     - iOS
   * - Estado
     - Existe (Windows, Linux)
     - Futuro (H2)
     - Futuro; viabilidad por cualificar (H3)
     - Futuro; viabilidad por cualificar (H4)
   * - Interacción
     - Órdenes y salida de texto; contrato estructurado para programas (sin implementar)
     - Interacción directa con la cola y los resultados
     - Táctil; compartir desde otras aplicaciones (por cualificar)
     - Táctil; por cualificar
   * - Recursos disponibles
     - Los del equipo, con procesos auxiliares
     - Los del equipo
     - Limitados y variables; energía
     - Limitados; sin procesos auxiliares (R-31)
   * - Restricciones de plataforma
     - Ejecutables no firmados bloqueables (R-13)
     - Las de la línea de comandos
     - Segundo plano limitado (R-33); políticas de Google Play (SUP-C13, R-34 a R-36)
     - Sin procesos; segundo plano no garantizado (R-31, R-33); compra integrada obligatoria para desbloquear funciones (§6 del modelo de negocio)
   * - Operación local
     - Toda la operación actual es local
     - Igual
     - Por cualificar
     - Por cualificar
   * - Conectividad
     - Variable; la obtención la necesita; el estado y los resultados no
     - Igual
     - Variable, de uso medido posible (admisión por conexión, aceptada sin implementar)
     - Variable
   * - Publicidad
     - Nunca
     - Nunca
     - Según modalidad tras el periodo inicial
     - Según modalidad tras el periodo inicial

.. _analysis-system-context-7-restricciones-y-dependencias:

7. Restricciones y dependencias legítimas
-----------------------------------------

- **Restricciones del Responsable:** no evadir controles, bloqueos ni restricciones geográficas de los sitios; no ejecutar comandos o scripts arbitrarios; clonación de voz fuera del dominio (:ref:`visión, §9 <product-vision-9-limites>`).
- **Restricciones técnicas vigentes:** las de las decisiones de arquitectura (plataforma inicial, dependencias fijadas, instalación, licencia, ubicación de la build multimedia), en su :doc:`registro </architecture/decisions/index>`.
- **Dependencias legítimas:** componentes de extracción y conversión multimedia con licencias compatibles y versiones fijadas; servicios externos solo cuando una capacidad aceptada los necesita (segmentos) o el Usuario los elige (proveedor de procesamiento). Una dependencia innecesaria contradice el principio 5 de la visión.

8. Hallazgos
------------

- El contexto anterior mostraba componentes internos (cola, coordinación, workers, base de datos) y nombraba mecanismos del sistema operativo; la 1.4.0 (§58) pide un contexto comprensible sin la implementación. Esos detalles siguen en el :doc:`diseño </architecture/current-architecture>`.
- El modelo de casos de uso trata el **sistema de archivos** como actor secundario; en el contexto es un recurso del equipo. Ambas lecturas se conservan: la de actor sirve a los casos de uso que reaccionan a fallos de almacenamiento (UC-17, UC-25).
- **Fuentes de modelos** y **proveedor de procesamiento** no son actores del modelo de casos de uso; aparecen como precondiciones de UC-33 a UC-39. Se registran aquí como entidades externas; si se modelan como actores lo decide el modelo de casos de uso.
- **Importación** de contenido obtenido fuera de ehangor: la 1.4.3 (§2) la incluye en la dirección del producto como población de análisis; ninguna necesidad registrada la traza todavía (propuesta de necesidad a la coordinación). Sigue siendo investigación pendiente, no alcance.
- **Bibliotecas y agentes (1.4.3, §106).** Una biblioteca integrada es un componente externo (dependencia): ehangor no responde de ella (§1) y tampoco es un actor, porque no participa en las interacciones por sí misma; un servicio que el Usuario elige es un servicio externo; un agente que desarrolla ehangor no está en este contexto. Detalle en :ref:`actores, §3.1 y §5 <analysis-actors-31-modelo-del-producto-y-modelo-del-desarrollo>`.
