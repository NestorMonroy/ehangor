.. _business-strategy-analysis:

=====================
Análisis estratégico
=====================

:Responsabilidad: estado actual, estado futuro, riesgos para el valor y estrategia de cambio de ehangor (BABOK v3, capítulo 6), y la aplicación del modelo de conceptos centrales (BACCM, BABOK v3, 2.1) al producto. La :doc:`visión </product/vision>` resume sus conclusiones; las necesidades y los interesados están en :doc:`interesados y necesidades </business/stakeholders-and-needs>`.
:Estado: elaborado en la instrucción ehangor 1.4.0 (§14–§16, §34–§38, §42) con la evidencia del repositorio. Las afirmaciones se clasifican como *hecho* (verificado), *declarado* (decisión del Responsable), *inferido* o *hipótesis*. No es un plan de implementación.
:Fecha: 2026-11-28; actualizado el 2026-11-30 (instrucción ehangor 1.4.3, §56: en el §7, la declaración del Responsable deja de figurar como información que valida U-01 a U-03).

.. _business-strategy-analysis-1-conceptos-centrales-aplicados-a-ehangor:

1. Conceptos centrales aplicados a ehangor
------------------------------------------

BABOK v3 (2.1) relaciona seis conceptos; cada uno se responde para ehangor y remite a su autoridad. Ninguno es una definición aislada.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Concepto
     - Respuesta para ehangor
     - Autoridad
   * - Cambio (*Change*)
     - Pasar de obtener contenido con herramientas separadas, vigilando cada obtención y repitiendo a mano lo que falla, a un producto que obtiene sin vigilancia, conserva el trabajo y, después, organiza y transforma el contenido con su procedencia
     - §3 y §5 de este documento
   * - Necesidad (*Need*)
     - NEED-01 a NEED-12; observadas: fiabilidad y preservación del trabajo (NEED-01, NEED-02); declaradas: preparación sin configuración, plataformas, sostenibilidad; hipótesis: organización, información derivada, integración
     - :ref:`Necesidades <business-stakeholders-and-needs-4-necesidades>`
   * - Solución (*Solution*)
     - Un producto con un motor único, independiente de la interfaz, que obtiene, conserva, organiza y transforma contenido multimedia en los equipos del Usuario; hoy existe la parte de obtención por línea de comandos
     - :doc:`Visión </product/vision>`, §6; :doc:`capacidades </analysis/capabilities>`
   * - Interesado (*Stakeholder*)
     - Usuario, Responsable, Mantenedor, Evaluador, canales de distribución, proveedores de componentes, titulares de contenido (hipótesis) y red de publicidad (candidata)
     - :ref:`Interesados <business-stakeholders-and-needs-2-interesados>`
   * - Valor (*Value*)
     - Para el Usuario: contenido y resultados obtenidos sin vigilancia ni pérdida, y aprovechables; para el Responsable: un producto sostenible en los segmentos previstos
     - :doc:`Objetivos de negocio </business/business-objectives>`; :ref:`modelo de negocio, §2 <business-business-model-and-case-2-modelo-de-negocio>`
   * - Contexto (*Context*)
     - Equipos del Usuario con recursos variables, sitios que pueden restringir el acceso, dependencias externas que cambian, plataformas con capacidades distintas y políticas de canales
     - :doc:`Contexto del sistema </analysis/system-context>`

.. _business-strategy-analysis-2-cadena-de-valor:

2. De la necesidad al valor
---------------------------

La relación se usa como estructura conceptual con retroalimentación, no como secuencia rígida (PMBOK 8, estándar, §2.1: los entregables se usan para producir resultados, y los resultados generan beneficios). En ehangor, «resultado» designa el archivo o información que produce un job (BR-29); para el *outcome* de PMBOK se usa **resultado esperado** (ambigüedad registrada en el :ref:`diccionario del dominio <analysis-domain-dictionary-4-sinonimos-polisemia-y-ambiguedades>`).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Necesidad
     - Dirección de la visión
     - Objetivo
     - Resultado esperado
     - Beneficio
     - Valor
   * - NEED-01, NEED-02
     - Obtener sin vigilancia y conservar el trabajo
     - OBJ-01
     - El trabajo pedido termina o queda conservado con una causa comprensible
     - Menos seguimiento y reintentos manuales
     - Tiempo del Usuario y confianza en el producto
   * - NEED-03
     - Producto listo sin configurar herramientas
     - OBJ-02
     - Entorno verificado siguiendo solo la guía
     - Acceso al producto sin conocimientos técnicos
     - Más usuarios capaces de usarlo
   * - NEED-08, NEED-10
     - Un producto en varios contextos con un mismo motor
     - OBJ-03
     - Las capacidades esenciales disponibles en cada contexto
     - Alcance en nuevos segmentos sin duplicar reglas
     - Mercado y coste de evolución
   * - NEED-09
     - Sostener el producto preservando los datos
     - OBJ-04
     - Ingresos según el modelo comercial aprobado
     - Continuidad del producto
     - Sostenibilidad
   * - NEED-04 a NEED-07
     - Organizar y transformar el contenido conforme a los objetivos del Usuario
     - OBJ-05
     - Productos de información derivados, localizables y con procedencia
     - Menos herramientas y pasos manuales (hipótesis)
     - Aprovechamiento del contenido (hipótesis)

.. _business-strategy-analysis-3-estado-actual:

3. Estado actual (BABOK v3, 6.1)
--------------------------------

.. _business-strategy-analysis-31-producto:

3.1 Producto
~~~~~~~~~~~~

- **Hecho:** ehangor 0.1.0 es una aplicación de línea de comandos con ocho comandos (``enqueue``, ``run``, ``cancel``, ``retry``, ``list``, ``show``, ``purge``, ``diagnose``) sobre una cola persistente de jobs de expansión y descarga. Implementa los flujos básicos de UC-01 a UC-10; 43 de los 133 FR están implementados y todos pertenecen a esos casos de uso.
- **Hecho:** la población de pruebas del producto (561) pasa en Linux; no existe evidencia de ehangor en Windows. La validación del predecesor en Windows (campaña T42) fue parcial.
- **Hecho:** desde la sucesión, el código del producto solo cambió por la identidad (``89319a2``) y la obtención de la build multimedia (``ead4e1f``); la instrucción 1.4.0 traslada esa build fuera del árbol fuente.
- **Hecho:** 38 casos de uso aceptados, 3 candidatos y 2 retirados; los aceptados no están autorizados para implementarse (E3 sin autorizar).
- **Declarado:** el modelo comercial está aprobado; sus mecanismos, precios y condiciones (D-25 a D-28) están pendientes.

Clasificación de cada capacidad (documentada, aprobada, implementada, verificada, parcial, candidata, futura): :doc:`modelo de capacidades </analysis/capabilities>`.

.. _business-strategy-analysis-32-producto-predecesor:

3.2 Producto predecesor
~~~~~~~~~~~~~~~~~~~~~~~

``queued-media-downloader`` nació como una cola de descargas sin interfaz gráfica que usa la librería de extracción como dependencia (ADR-0001, 2026-11-22). Su visión 1.0 (``dfa449d``, 2026-11-23) planteaba descargar de forma fiable playlists y canales en Windows, con equipos modestos, sin perder descargas al cerrar, sin procesos colgados y sin configurar dependencias a mano. Implementó UC-01 a UC-10 y los probó en Linux; su validación en Windows quedó parcial y mostró que la cola no reacciona a condiciones externas (T42). Sus últimos 19 commits fueron de análisis: el alcance creció de 10 casos de uso a 38, con procesamiento, organización, multiplataforma y modelo comercial.

ADR-0037 registra el paso a ehangor como decisión del Responsable; **ningún documento expone su razón de negocio**. Que el nombre anterior describiera solo la obtención es una inferencia de la secuencia de versiones, no un motivo documentado.

.. _business-strategy-analysis-33-problemas:

3.3 Problemas
~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Problema
     - Clase
     - Evidencia
     - Necesidad
   * - Ante un corte de red o un bloqueo del sitio, los jobs fallan en segundos y gastan sus intentos
     - Observado
     - T42 (8 jobs ``FAILED`` por red; respuesta de bloqueo a toda petición); R-20, R-21
     - NEED-02
   * - Retomar exige reintentar a mano
     - Observado
     - R-21; ``retry --all-failed`` es el único remedio
     - NEED-02
   * - La recuperación vuelve a consultar al sitio aunque el archivo final exista
     - Observado (defecto)
     - R-25; UC-06 A4
     - NEED-02
   * - Los reintentos de red de la librería quedan a cero frente a los de la herramienta de línea de comandos
     - Observado (experimento)
     - R-24
     - NEED-01
   * - Las dependencias se rompen por cambios de los sitios
     - Observado
     - T42-D3; R-07 (continuo)
     - NEED-10
   * - Preparar el entorno exige un paso adicional para la build multimedia
     - Observado
     - Guía de instalación; ADR-0038
     - NEED-03
   * - Los ejecutables no firmados pueden bloquearse en Windows
     - Observado (T19)
     - R-13
     - NEED-03
   * - Usar la herramienta de extracción exige conocer cientos de opciones y colocar ejecutables externos
     - Declarado
     - Visión 1.0, §1 y §2
     - NEED-03, NEED-06
   * - Las actividades sobre el contenido (obtener, organizar, transformar) se reparten entre herramientas
     - Hipótesis
     - Propuesta de visión de la 1.4.0; sin evidencia de usuarios
     - NEED-06
   * - Uso de memoria con playlists grandes y de los procesos auxiliares
     - Inferido; sin medir con sitio real
     - R-02, R-06
     - NEED-01
   * - Las plataformas móviles no ofrecen procesos ni ejecución en segundo plano garantizada
     - Inferido de documentación externa
     - R-31, R-33
     - NEED-08

.. _business-strategy-analysis-34-capacidades-restricciones-y-supuestos:

3.4 Restricciones y supuestos vigentes
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Restricciones del Responsable:** no evadir controles, bloqueos ni restricciones geográficas de los sitios (2026-11-26); no ejecutar comandos o scripts arbitrarios del sistema; clonación de voz fuera del dominio (``7dc9842``).
- **Restricciones técnicas vigentes:** las de las decisiones de arquitectura (plataforma inicial ADR-0004 y ADR-0032; dependencias fijadas ADR-0002 y ADR-0018; instalación ADR-0003; licencia ADR-0007; ubicación de la build multimedia ADR-0038 y ADR-0039). No forman parte de la visión del producto.
- **Supuestos:** los del :ref:`gobierno, §7.1 <project-management-governance-71-supuestos>` y los de §7 de este documento.

.. _business-strategy-analysis-4-estado-futuro:

4. Estado futuro (BABOK v3, 6.2)
--------------------------------

El estado futuro se describe por resultados esperados y capacidades necesarias, no por tecnologías. Las soluciones candidatas y las decisiones técnicas quedan fuera.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Resultado esperado
     - Capacidad necesaria
     - Estado de la dirección
     - Horizonte vigente
   * - El Usuario pide contenido y lo obtiene sin vigilarlo; las condiciones externas lo detienen y lo retoman sin perder trabajo
     - Obtención multimedia; operación desatendida; recuperación
     - Aprobado (UC aceptados)
     - H1
   * - El producto queda listo y se mantiene sin configurar herramientas a mano
     - Diagnóstico; dependencias; actualización
     - Aprobado
     - H1
   * - El Usuario localiza, relaciona y reutiliza lo obtenido y lo producido
     - Administración de resultados; organización
     - Objetivos aceptados; el modo de organizar está sin decidir
     - H1 (resultados), H7 (organización)
   * - El Usuario obtiene información derivada del contenido con su procedencia y elige dónde se procesa
     - Procesamiento; administración de recursos de procesamiento
     - Objetivos aceptados; alcance comercial pendiente (D-28)
     - H5, H6
   * - Las mismas capacidades esenciales están disponibles en escritorio y móvil
     - Motor único; interfaces por contexto
     - Orientación aprobada; viabilidad móvil por cualificar
     - H2 a H4
   * - El producto se sostiene con el modelo comercial aprobado sin alterar los datos del Usuario
     - Acceso comercial separado del núcleo
     - Modelo aprobado; condiciones pendientes
     - H9

La propuesta de visión de la 1.4.0 (§27) se reconcilia con este estado futuro en la :ref:`visión, §13.2 <product-vision-132-propuesta-de-la-1-4-0>`.

.. _business-strategy-analysis-5-riesgos-para-el-valor:

5. Riesgos para el valor (BABOK v3, 6.3)
----------------------------------------

Los riesgos ya registrados conservan su identidad en la :doc:`lista de riesgos </project-management/risk-list>`; aquí se relacionan con el valor que amenazan. Las incertidumbres de la dirección nueva se añaden como incertidumbres de la visión, no como riesgos nuevos.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Amenaza al valor
     - Riesgos o incertidumbres
     - Valor afectado
   * - Restricciones de los sitios y cambios de sus interfaces
     - R-07, R-20, R-21
     - Obtención sin vigilancia (OBJ-01)
   * - Viabilidad de las plataformas móviles
     - R-31, R-33
     - Alcance multiplataforma (OBJ-03)
   * - Políticas de los canales y mecanismos comerciales
     - R-34 a R-36, R-40, R-41; D-25 a D-27
     - Sostenibilidad (OBJ-04)
   * - Licencias, calidad y requisitos de recursos del procesamiento
     - R-37 a R-39; D-28
     - Información derivada (OBJ-05)
   * - Demanda no validada de organización, información derivada e integración
     - Incertidumbres U-01 a U-03 (§7)
     - OBJ-05; diferenciación
   * - Validación en la plataforma de destino sin realizar
     - ADR-0021; ninguna evidencia de ehangor en Windows
     - Todos los objetivos de Windows

.. _business-strategy-analysis-6-estrategia-de-cambio:

6. Estrategia de cambio (BABOK v3, 6.4)
---------------------------------------

No es una estrategia de implementación técnica. Describe cómo puede evolucionar el producto del estado actual al futuro, conforme a la hoja de ruta vigente y sin replanificar E3:

1. **Consolidar la obtención desatendida en la primera plataforma** (H1): atender los problemas observados (NEED-01, NEED-02) y validar en Windows. Es la parte con evidencia.
2. **Mantener los contratos que el resto necesita** (identidad del contenido y de los resultados, varios resultados por job, resultados derivados y su procedencia), de modo que la organización y el procesamiento no obliguen a rehacer la obtención (:doc:`hoja de ruta, §5 </product/product-roadmap>`).
3. **Validar la demanda antes de comprometer capacidades con hipótesis** (organización, información derivada, integración): la evidencia de usuarios o una decisión explícita del Responsable de asumir la hipótesis decide su prioridad.
4. **Extender a otros contextos** cuando la viabilidad móvil y los canales se cualifiquen.
5. **Activar el acceso comercial** cuando se resuelvan D-25 a D-27, sin que afecte al núcleo ni a los datos.

La hoja de ruta conserva la autoridad sobre los horizontes; las contradicciones encontradas con ella se registran en la :doc:`visión </product/vision>`, §13.

.. _business-strategy-analysis-7-supuestos-e-incertidumbres:

7. Supuestos e incertidumbres
-----------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Hipótesis
     - Procedencia
     - Información que la validaría
     - Impacto si es incorrecta
   * - U-01
     - Los usuarios necesitan organizar y recuperar el contenido obtenido más allá de las carpetas del sistema
     - Aceptación de UC-25 y UC-40 por el Responsable; referencias
     - Uso observado o declaraciones de usuarios. La declaración del Responsable (1.4.1, §33; :ref:`interesados y necesidades, §4.1 <business-stakeholders-and-needs-41-direcciones-declaradas-y-validacion-externa>`) fija la dirección y no valida el supuesto
     - Modelo de organización innecesario o equivocado
   * - U-02
     - Los usuarios necesitan transformar el contenido (texto, traducción, resumen, subtítulos, voz) dentro del mismo producto
     - Aceptación de UC-33 a UC-38; propuesta de visión 1.4.0
     - Evidencia de demanda; decisión D-28. La declaración del Responsable (1.4.1, §33; :ref:`interesados y necesidades, §4.1 <business-stakeholders-and-needs-41-direcciones-declaradas-y-validacion-externa>`) fija la dirección y no valida el supuesto
     - Capacidades costosas sin uso
   * - U-03
     - Integrar las actividades reduce la fragmentación que percibe el Usuario
     - Propuesta de visión 1.4.0, §27
     - Evidencia de que los usuarios encadenan las actividades. La declaración del Responsable (1.4.1, §33; :ref:`interesados y necesidades, §4.1 <business-stakeholders-and-needs-41-direcciones-declaradas-y-validacion-externa>`) fija la dirección y no valida el supuesto
     - Integración sin beneficio frente a herramientas separadas
   * - U-04
     - Los equipos del Usuario permiten procesar localmente las transformaciones previstas
     - Referencias con ejecución local (VoiceStudio, Edge0)
     - Cualificación en los equipos de destino (R-39)
     - Dependencia de procesamiento remoto no elegida
   * - U-05
     - El periodo inicial de 15 días es aplicable a la línea de comandos distribuida como código abierto
     - Modelo comercial aprobado; licencia del proyecto (ADR-0007)
     - Decisión D-27 sobre la continuidad comercial de Windows
     - Condición comercial inaplicable en un canal

.. _business-strategy-analysis-8-principios-candidatos-de-la-1-4-1:

8. Principios candidatos de la 1.4.1 (§117)
-------------------------------------------

Contraste de los principios provisionales de la instrucción 1.4.1 con las decisiones y requisitos vigentes. Los identificadores P-NN son referencias de esa instrucción y **no se incorporan** al repositorio como identidades; ninguno queda aprobado por figurar aquí.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Ref.
     - Principio
     - Relación con lo vigente
     - Contraste
     - Disposición
   * - P-01
     - Independencia respecto de un modelo específico
     - BR-55 (especificación frente a ejecución); UC-39 administra varios modelos
     - Compatible; ya implícito
     - Ninguna decisión nueva; criterio para la 1.5.0
   * - P-02
     - Independencia respecto de un runtime específico cuando sea viable
     - ADR-0032 (motor único: contratos independientes de la interfaz, no de un runtime); R-46
     - Compatible; amplía la dirección
     - Candidato: sin decisión; cualificar al menos dos combinaciones cuando existan
   * - P-03
     - Procesamiento prioritariamente local
     - Visión, §10, principio 5 (propuesta 2.0); NEED-07 declarada
     - Ya en la visión como propuesta
     - Aprobación del Responsable
   * - P-04
     - Control del entorno de ejecución por el Usuario
     - NEED-07; BR-49 (privacidad)
     - Compatible
     - Requisito de stakeholder candidato StReq-06
   * - P-05
     - Inteligencia artificial opcional cuando no sea necesaria
     - R-48; análisis de inferencia, tabla actividad→alternativa
     - Nuevo como principio; coherente con «necesidad antes que solución» (visión, §10.1)
     - Candidato
   * - P-06
     - Selección según actividad y recursos
     - C09 (recursos); análisis de inferencia (selección de modelo, runtime, backend, admisión, destino)
     - Amplía C09 y C16
     - Candidato; sin componentes
   * - P-07
     - Cualificación basada en evidencia
     - Visión, §10.7; análisis de cualificación (unidad Q)
     - Compatible
     - Criterios de aceptación: decisión del Responsable
   * - P-08
     - Descarga bajo demanda
     - UC-39 (administrar modelos); obtención verificada existente (ADR-0039)
     - Amplía la obtención verificada sin un segundo sistema de descargas
     - Candidato
   * - P-09
     - Conservación del contenido original
     - BR-52, BR-53 (resultados reclamados); visión, §10.3
     - Ya cubierto
     - —
   * - P-10
     - Persistencia de productos derivados
     - BR-29; UC-25; NEED-05 ampliada
     - Ya cubierto en lo esencial
     - Revisiones de resultado: pregunta del modelo conceptual
   * - P-11
     - Procesamiento incremental
     - Análisis de inferencia, §13 (segmentación, checkpoints)
     - Nuevo como principio; responsabilidad interna en gran parte
     - Candidato
   * - P-12
     - Continuidad ante interrupciones
     - NEED-02; UC-06; visión, §10.3
     - Ya cubierto
     - —
   * - P-13
     - Reutilización de resultados válidos
     - BR-55 (reutilización); R-42
     - Ya cubierto como regla
     - —
   * - P-14
     - Transparencia de restricciones por plataforma
     - Visión, §6; R-31, R-33
     - Compatible
     - Candidato
   * - P-15
     - Trazabilidad de modelos, configuraciones y resultados
     - Visión, §10.4 (procedencia de resultados); BR-55; DC-18
     - Amplía la procedencia a modelo y configuración
     - Candidato
   * - P-16
     - Interoperabilidad
     - Visión, §10.5 (propuesta); análisis de reproducción (formatos)
     - Ya en la visión como propuesta
     - Aprobación del Responsable
   * - P-17
     - Respeto de licencias y consentimiento
     - R-37; clonación de voz fuera del dominio (visión, §9); consentimiento en VoiceBlueprintPro
     - Compatible; el consentimiento solo aplica si se revisa la exclusión de clonación
     - Candidato
   * - P-18
     - Prevención de dependencias innecesarias
     - Visión, §10.5 (propuesta); ADR-0002
     - Ya en la visión como propuesta
     - Aprobación del Responsable
