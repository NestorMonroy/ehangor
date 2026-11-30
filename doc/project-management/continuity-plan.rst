.. _project-management-continuity-plan:

===================
Plan de continuidad
===================

:Responsabilidad: preservar la planificación y el trabajo pendiente tras la transición a ehangor, y proponer la siguiente fase sin iniciarla.
:Estado: establecido en la instrucción ehangor 1.0.0 (§58, §59 y §97); continuidad de la 1.4.0 en el §13, de la 1.4.1 en el §14 y de la 1.4.2 en el §15; reconciliado en la 1.1.0 (§63 a §68) en los §6 a §8, en la 1.1.1 (§84 a §89) en el §9, y en la 1.2.0 (§106, §110 a §113) en el §10, el 2026-11-27. **E3 no se ha iniciado; la campaña final de Windows y la implementación móvil tampoco.** La propuesta del §5 sigue vigente y el §6 la ordena dentro de la secuencia candidata.

.. _project-management-continuity-plan-1-planificacion-preservada-59:

1. Planificación preservada (§59)
---------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Autoridad
     - Estado tras la transición
   * - Alcance del producto (38 UC aceptados, 3 candidatos)
     - :doc:`Modelo de casos de uso </requirements/use-case-model>`, :doc:`hoja de ruta </product/product-roadmap>`
     - Sin cambios
   * - Alcance de la versión (propuesta de la hoja de ruta)
     - :doc:`Hoja de ruta </product/product-roadmap>`
     - Sin cambios
   * - Horizontes H1 a H9
     - :doc:`Hoja de ruta </product/product-roadmap>`
     - Sin cambios; identificables
   * - Alcance de la iteración E3, EDT y diccionario de la EDT
     - :doc:`Plan de E3 </project-management/iteration-plan-e3>`
     - Sin cambios
   * - Unidades U1 a U16
     - :doc:`Plan de E3 </project-management/iteration-plan-e3>`, tablas ``e3-coverage`` y ``e3-dependencies``
     - Sin cambios; ni renumeradas ni duplicadas; verificadas por ``check_requirements_model.py``
   * - Dependencias entre unidades
     - Idem
     - Sin ciclos (verificado)
   * - Entregables y criterios de aceptación
     - Especificaciones de UC; plan de E3
     - Sin cambios
   * - Decisiones D-1 a D-28
     - :doc:`Gobierno </project-management/governance>` (registro) y :ref:`análisis, §9 <requirements-requirements-analysis-9-decisiones>`
     - 24 aprobadas, 4 pendientes (D-25 a D-28)
   * - Riesgos R-01 a R-42
     - :doc:`Lista de riesgos </project-management/risk-list>`
     - R-08 y R-09 cerrados en ehangor (ADR-0038); el resto sin cambios

2. Propuestas de reconciliación de la planificación
---------------------------------------------------

Revelados por los modelos de análisis; **no aplicados**: se proponen al Responsable.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Propuesta
     - Origen
     - Unidad afectada
   * - PR-01
     - Modelar la cola como máquina de estados antes de implementar la admisión
     - Brecha G-01
     - U7, U10
   * - PR-02
     - Modelar el ciclo de vida del resultado antes de implementar identidades y evidencia
     - Brecha G-02
     - U3, U5
   * - PR-03
     - Elaborar las secuencias que faltan al diseñar cada unidad
     - Brecha G-04
     - Todas las que implementen esos UC
   * - PR-04
     - Fijar una convención para que cada prueba declare el flujo que verifica
     - Hallazgo H-07
     - U1 (primera unidad)
   * - PR-05
     - Decidir la atomización de los FR y la estabilidad de sus identificadores antes de citarlos desde el diseño
     - :ref:`Requisitos funcionales, §2 <requirements-functional-requirements-2-alcance-de-esta-derivacion-y-trabajo-pendiente>`
     - Transversal
   * - PR-06
     - Revisar y aprobar los objetivos de negocio y los BReq candidatos
     - H-05
     - Gestión del producto
   * - PR-07
     - Revisar la clasificación de las reglas y decidir sobre las 15 compuestas y BR-22
     - H-03, H-04
     - Requisitos

.. _project-management-continuity-plan-3-gestion-del-proyecto-con-pmbok-8-58:

3. Gestión del proyecto con PMBOK 8 (§58)
-----------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dominio de desempeño
     - Producto de trabajo que lo atiende
     - Aprueba
     - Ejecuta
     - Verifica
     - Acepta
   * - Gobierno
     - :doc:`Gobierno </project-management/governance>`
     - Responsable
     - Agente
     - Verificaciones automáticas
     - Responsable
   * - Alcance
     - Modelo de casos de uso, hoja de ruta, plan de E3
     - Responsable
     - Agente
     - ``check_requirements_model.py``
     - Responsable
   * - Cronograma
     - Plan de E3 (iteración delimitada por alcance, ADR-0023)
     - Responsable
     - Agente
     - —
     - Responsable
   * - Finanzas
     - :ref:`Modelo de negocio, §5 y §8 <business-business-model-and-case-5-variables-financieras>`
     - Responsable
     - —
     - —
     - Responsable
   * - Interesados
     - :ref:`Visión, §3 <product-vision-3-interesados>`; :doc:`actores </analysis/actors>`
     - Responsable
     - Agente
     - —
     - Responsable
   * - Recursos
     - :doc:`Registro de dependencias </engineering/dependency-register>`; gobierno
     - Responsable
     - Agente
     - Gates
     - Responsable
   * - Riesgo
     - :doc:`Lista de riesgos </project-management/risk-list>`
     - Responsable
     - Agente
     - —
     - Responsable

No se creó ninguna estructura administrativa nueva: cada fila remite a un documento existente o creado en esta transición con un contenido propio.

.. _project-management-continuity-plan-4-trabajo-pendiente:

4. Trabajo pendiente
--------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Categoría
     - Pendiente
     - Dónde
   * - Implementación
     - E3: unidades U1 a U16 (flujo básico de 28 UC aceptados, 318 flujos ausentes)
     - Plan de E3; no autorizado
   * - Validación
     - Campaña integral de Windows (incluye la build gestionada de ffmpeg y los Job Objects)
     - :doc:`Campaña </project-management/windows-validation-campaign>`; no iniciada
   * - Análisis
     - Brechas G-01 a G-04; atomización de FR; ambigüedades A-04 y A-05
     - :doc:`Análisis </analysis/index>`
   * - Aprobaciones
     - OBJ-01 a OBJ-05, BReq-01 a BReq-07, clasificación de BR, UC-41 a UC-43, SUP-P10, D-25 a D-28
     - Catálogos correspondientes
   * - Dependencias
     - Adecuación comercial de la build de ffmpeg; firma de binarios; UC-27
     - :ref:`Registro de dependencias, §3 <engineering-dependency-register-3-pendiente-de-cualificacion>`
   * - Arquitectura
     - Decisiones del §4 de la :ref:`clasificación <architecture-architecture-classification-4-decisiones-arquitectonicas-pendientes-76>`
     - ADR propuestos
   * - Plataformas
     - GUI de Windows, Android, iOS: sin tecnologías seleccionadas
     - H2 a H4

.. _project-management-continuity-plan-5-propuesta-para-la-siguiente-fase-no-iniciada:

5. Propuesta para la siguiente fase (no iniciada)
-------------------------------------------------

**Propuesta:** antes de autorizar E3, una fase corta de **cualificación del análisis** que cierre lo que la implementación necesita y no tiene:

1. Aprobación (o corrección) de los objetivos, los BReq y la clasificación de reglas (PR-06, PR-07).
2. Modelos de estados de la cola y del resultado (PR-01, PR-02), porque las unidades U3, U5, U7 y U10 dependen de ellos.
3. Convención de trazabilidad de pruebas (PR-04) y decisión sobre la atomización de FR (PR-05).

Después, E3 empezaría por U1 (defectos y divergencia sin contratos nuevos: R-24, R-28), como ya establece su plan, y U2.

**Fundamento:** las brechas G-01 y G-02 afectan a unidades centrales del plan; resolverlas durante la implementación repetiría el problema que la instrucción pide evitar (diseño elegido antes de cualificar el conocimiento). La fase no requiere código nuevo del producto.

Esta propuesta no se ha iniciado y no autoriza ningún trabajo.

.. _project-management-continuity-plan-6-secuencia-de-continuidad-110:

6. Secuencia de continuidad (1.1.0)
-----------------------------------

La instrucción 1.1.0 propone una secuencia candidata de versiones. Se reconcilia con la planificación real; **ninguna versión posterior está autorizada** y la secuencia no es una cascada.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Versión candidata
     - Propósito
     - Entrada (dependencias reales)
     - Contenido fundamentado por esta instrucción
   * - 1.1.0
     - Reconciliación y cualificación de fundamentos
     - Instrucción 1.0.0 cerrada
     - Esta instrucción (informe retirado de la 1.1.0 (``git show 2a7e964:docs/source/project-management/succession/report-1-1-0.md``; :ref:`RUN-1.1.0 <project-management-execution-register-run-110>`))
   * - 1.2.0
     - Infraestructura normativa, documental y de verificación
     - Ninguna sobre Thyrox: la 1.2.0, §18, la resolvió (no es dependencia; la 1.1.1 la planteó)
     - Área normativa si se justifica; verificación de identidad de commit; evidencia versionada; lectura completa del principio rector y de los procedimientos de la referencia
   * - 1.3.0
     - Reconciliación documental y transición a RST
     - 1.2.0 (verificadores)
     - Lector RST del verificador, detector de huérfanos, piloto en ``knowledge-base/methodology/`` (:ref:`estrategia documental, §5 <engineering-documentation-strategy-5-condiciones-para-migrar-y-para-retirar-originales>`)
   * - 1.4.0
     - Negocio, interesados y dominio
     - Aprobaciones PR-06 y PR-07
     - Interesados con necesidades; objetivos y BReq aprobados; clasificación de BR
   * - 1.5.0
     - Reconciliación semántica de requisitos y modelos
     - 1.4.0 (para la necesidad de cada FR); PR-01, PR-02
     - Atomización de FR con los :ref:`criterios <requirements-functional-requirements-4-cualificacion-preliminar-110>`; modelos de estados de la cola y del resultado; SUP-C13 con fecha y condición de revisión
   * - 1.6.0
     - Cualificación integral y planificación
     - 1.5.0
     - Reconciliar el plan de E3 con los FR atómicos; decisión de autorizar E3

**Actividades que no dependen de la secuencia** (pueden hacerse en cualquier versión): registrar hallazgos, corregir referencias, preservar investigaciones y ejecutar los verificadores. **Iterativas:** cualificación de verificadores y de la metodología de investigación, que se revisan con cada uso.

**Criterios de secuenciación aplicados:** dependencias semánticas (no se atomizan FR sin BReq aprobados), dependencias documentales (no se convierte a RST sin verificador), autoridad (las aprobaciones del Responsable bloquean 1.4.0), disponibilidad de evidencia y coste de reprocesamiento (convertir antes de atomizar obligaría a convertir dos veces). Ninguna decisión arquitectónica se adelanta.

.. _project-management-continuity-plan-7-alcance-modelo-comercial-y-horizontes-110-63-a-65:

7. Alcance, modelo comercial y horizontes (1.1.0, §63 a §65)
------------------------------------------------------------

**Alcance estratégico.** Se conserva la evolución de ehangor más allá de un descargador, en sus autoridades: obtención, organización, continuidad, recuperación y gestión de resultados (UC aceptados); información complementaria y procesamiento (UC-33 a UC-40 aceptados, UC-42 y UC-43 candidatos; H5 y H6); colecciones (UC-40, H7); acceso multiplataforma (H2 a H4); reproducción integrada (H8, objetivo por cualificar). Que una capacidad esté en un horizonte no la hace parte del alcance aprobado de una versión.

**Modelo comercial**, comprobado en el :doc:`modelo de negocio, §4 </business/business-model-and-case>` sin cambios: 15 días iniciales sin publicidad en todas las plataformas; Android e iOS, después, con publicidad o adquisición sin publicidad; Windows (GUI y CLI) sin publicidad; los datos del usuario no se borran al vencer el periodo (BR-54). Siguen abiertas D-25 a D-28; no se inventan precios, modalidades ni condiciones.

**Horizontes y unidades.** H1 a H9 de la :doc:`hoja de ruta </product/product-roadmap>` y U1 a U16 del :doc:`plan de E3 </project-management/iteration-plan-e3>` sin cambios ni renumeración. H3 (Android) sigue como futuro con viabilidad por cualificar; H8 sigue como objetivo por cualificar. Las investigaciones de Android 17 aportan evidencia a H3 y H8, no los convierten en casos de uso. E3, la campaña final de Windows y la implementación móvil no se han iniciado.

.. _project-management-continuity-plan-8-pendientes-reconciliados-110-66:

8. Pendientes reconciliados (1.1.0, §66)
----------------------------------------

Cada pendiente remite a su registro canónico; esta tabla no crea un segundo sistema. Los nuevos se registraron como ``H-n`` en el :ref:`registro de hallazgos <requirements-traceability-6-solicitudes-de-cambio-y-hallazgos>`.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Origen
     - Pendiente
     - Registro canónico
     - Estado
     - Criterio de resolución
   * - Predecesor
     - Defectos y divergencia R-24, R-25, R-28
     - H-12, lista de riesgos, U1
     - Abierto
     - U1 implementada
   * - Instrucción 1.0.0
     - Aprobaciones (OBJ, BReq, clasificación de BR, UC-41 a UC-43, SUP-P10, D-25 a D-28)
     - §4 de este plan
     - Abierto
     - Decisión del Responsable
   * - Instrucción 1.0.0
     - Brechas de modelos G-01 a G-04
     - H-11
     - Abierto
     - Modelos elaborados (1.5.0)
   * - Instrucción 1.0.0
     - Prácticas sin clasificar (§18)
     - H-17
     - Resuelto en la 1.1.0
     - :ref:`Integración de marcos, §6 <knowledge-base-methodology-framework-integration-6-clasificacion-de-las-practicas-100-18>`
   * - Instrucción 1.0.0
     - Productos metodológicos sin distinguir (§20)
     - H-18
     - Resuelto en la 1.1.0
     - :ref:`Modelo de productos, §1 <knowledge-base-methodology-work-product-model-1-productos-metodologicos>`
   * - Transición
     - Adecuación comercial de la build de ffmpeg
     - H-10, registro de dependencias
     - Abierto
     - Cualificación de licencias
   * - Transición
     - Campaña de Windows
     - Campaña
     - No iniciada
     - Autorización
   * - Investigaciones
     - Comportamiento real en Android 17; libvlc nativa; páginas oficiales específicas
     - Pendientes de cada investigación
     - Abierto
     - Experimento en dispositivo, si se cualifica H3 o H8
   * - Investigaciones
     - SUP-C13 sin fecha de comprobación ni condición de revisión
     - H-16
     - Abierto
     - Cambio de requisito aprobado (1.5.0)
   * - Kaupamex
     - Principio rector y procedimientos sin leer completos
     - :doc:`Matriz de aplicabilidad </knowledge-base/research/applicability-matrix>`, filas 13 y 15
     - ``NOT_EVALUATED``
     - Lectura completa (1.2.0)
   * - Thyrox
     - ¿Dependencia de verificación?
     - §8 de este plan, decisión 1
     - Resuelta (1.2.0, §18: no)
     - —
   * - Fundamentos
     - Relación ``refines``
     - :ref:`Relaciones, §4 <knowledge-base-traceability-semantic-relations-4-reconciliacion-con-las-relaciones-de-la-instruccion-110>`
     - Diferido
     - Atomización de FR
   * - Documentación
     - Transición a RST
     - :doc:`Estrategia documental </engineering/documentation-strategy>`
     - No iniciada
     - Condiciones del §5 de la estrategia
   * - Requisitos
     - Limitaciones de los FR preliminares
     - H-20, PR-05
     - Abierto
     - Atomización (1.5.0)
   * - Pruebas
     - ``VERIFIES`` sin comprobación por prueba
     - H-07, PR-04
     - Abierto
     - Convención de trazabilidad de pruebas
   * - Distribución
     - Canales y Windows tras el periodo inicial
     - D-27
     - Pendiente
     - Decisión del Responsable
   * - Arquitectura futura
     - Decisiones del §4 de la clasificación
     - ADR propuestos
     - Diferido
     - Fuera del alcance de la 1.1.0

**Decisiones que requieren aprobación humana:**

1. Si Thyrox será una dependencia de verificación de ehangor (condiciona ``commit_identity.py``, ``check_identifier_language.py`` y los gates RST). *Resuelta por la 1.2.0, §18: Thyrox no será dependencia; los mecanismos se resuelven con soluciones propias (*\ :ref:`Thyrox, §13 <knowledge-base-research-thyrox-analysis-13-evaluacion-de-los-mecanismos-prioritarios-120-25-y-26>`\ *).*
2. Si se adopta la dirección hacia RST propuesta en la :ref:`estrategia documental <engineering-documentation-strategy-4-direccion-hacia-restructuredtext>` y la secuencia de su §5.
3. Si se crea un área normativa separada del gobierno (1.2.0).
4. Si se adopta PlantUML para los modelos UML formales, y cómo se renderiza.
5. Las aprobaciones ya pendientes: PR-01 a PR-07 y D-25 a D-28.

**Propuesta para la siguiente fase (no iniciada):** la 1.2.0, empezando por la decisión 1, porque varias mejoras de verificación dependen de ella y no requieren tocar el producto. En paralelo, sin esperar a la 1.2.0, el Responsable puede resolver PR-06 y PR-07, que desbloquean la 1.4.0.

.. _project-management-continuity-plan-9-continuidad-tras-la-111-84-a-89:

9. Continuidad tras la 1.1.1 (§84 a §89)
----------------------------------------

**Preservado sin cambios** (§84 a §87): el mecanismo de adquisición y resolución de ffmpeg (sin binarios versionados ni Git LFS; :doc:`ADR-0038 </architecture/decisions/adr-0038-ffmpeg-outside-the-repository>`); los identificadores de UC, BR, SUP, D, R y FR, sus estados y sus criterios; el modelo comercial con D-25 a D-28 pendientes; E3, U1 a U16, los horizontes y la campaña de Windows. Ninguna versión de instrucción se ha convertido en fase del producto.

**Secuencia (§88):** se conserva la del §6. La 1.1.1 corresponde a «cierre de brechas y cualificación»; la 1.3.0 pasa a llamarse «reorganización documental y reconciliación de formatos», porque incluye mover la raíz a ``doc/`` (:ref:`estrategia documental, §16 <engineering-documentation-strategy-16-separacion-de-cambios-111-62>`). Ninguna versión posterior está autorizada.

**Condiciones para recomendar la 1.2.0 (§89):**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Condición
     - Estado
     - Evidencia o brecha
   * - Cobertura suficiente de fundamentos
     - Cumplida
     - Base cognitiva y normativa de la referencia inventariadas por elemento; ninguno sin examinar (un elemento examinado en parte)
   * - Normativa cualificada
     - **No cumplida**
     - La normativa de la referencia está examinada, pero ehangor no tiene normativa propia separada: ``standards/`` está diferida (:ref:`estrategia, §9 <engineering-documentation-strategy-9-estructura-candidata-con-raiz-doc-111-44-a-46>`). Es el objeto de la 1.2.0, no su condición previa, salvo que el Responsable decida lo contrario
   * - Referencia actualizada de Thyrox
     - Cumplida
     - Rama de recuperación analizada (:ref:`Thyrox, §7 a §10 <knowledge-base-research-thyrox-analysis-7-rama-featureprovider-consolidation-recovery-111-31>`)
   * - Contratos de mecanismos identificados
     - Parcial
     - Interfaz, dependencias y pruebas de los mecanismos priorizados; los demás ``check_*`` solo por nombre
   * - Modelo de productos de trabajo cualificado
     - Parcial
     - Contrato completo y conceptos diferenciados; cinco contradicciones registradas, dos corregidas
   * - Gestión de configuración documental definida
     - Cumplida como propuesta
     - :doc:`Gestión de configuración </standards/configuration-management>`, pendiente de aprobación
   * - Estrategia de adopción de ``doc/``
     - Cumplida
     - Estrategia documental, §8 a §16
   * - Dependencias de rutas inventariadas
     - Cumplida
     - Estrategia, §14; :doc:`matriz de disposición </engineering/document-disposition>`
   * - Estrategia de transición hacia RST
     - Cumplida
     - Estrategia, §5 y §15
   * - Criterios de preservación de evidencia
     - Cumplida
     - :ref:`Política de evidencia <quality-verification-model-9-politica-de-evidencia>`
   * - Matrices reconciliadas
     - Cumplida
     - Matriz de aplicabilidad (60 elementos, §5 de investigación y cobertura) y matriz de cumplimiento con 1.0.0, 1.1.0 y 1.1.1
   * - Brechas pendientes clasificadas
     - Cumplida
     - H-23 a H-31 y §8 de este plan

**Recomendación:** la 1.2.0 puede recomendarse **si** el Responsable resuelve antes dos decisiones: (1) si Thyrox será dependencia de verificación (resuelta después por la propia instrucción 1.2.0, §18: no lo será), y (2) si aprueba la gestión de configuración propuesta. Las condiciones parciales (contratos de los mecanismos no priorizados y contradicciones C1, C3 y C4 del modelo) no bloquean la infraestructura normativa; se tratan dentro de la 1.2.0 y la 1.5.0. **No se inicia la 1.2.0**: la recomendación no se basa en los commits publicados sino en esta tabla.

**Decisiones nuevas que requieren aprobación humana:**

6. Aprobar la :doc:`gestión de configuración </standards/configuration-management>` y su estándar de nombres.
7. Aprobar el formato de los identificadores asignados de FR antes de la atomización (:ref:`FR, §6 <requirements-functional-requirements-6-identidad-de-los-requisitos-111>`).
8. Decidir cómo se renderiza PlantUML (en la construcción o con salida versionada) antes de sustituir los 10 modelos UML formales.

.. _project-management-continuity-plan-10-continuidad-tras-la-120-106-110-a-113:

10. Continuidad tras la 1.2.0 (§106, §110 a §113)
-------------------------------------------------

**Frontera de continuación.** Esta sección es la autoridad persistente de la frontera (§106); no se crea otro documento por ejecución. El trabajo de la 1.2.0 está integrado en ``develop`` (:doc:`registro de ramas </project-management/repository-branches>`); ``main`` conserva la línea base de la 1.1.1.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Estado al cerrar la 1.2.0
     - Autoridad
   * - Hecho
     - Normativa propia (7 estándares, 91 condiciones), contratos individuales (43 tipos, 40 con contrato), 7 plantillas, matriz de cumplimiento por obligación individual, herramientas separadas en ``tools/``, hooks en ``.githooks/``, poblaciones de pruebas, Thyrox como referencia, matriz de aplicabilidad reconciliada (63 elementos), detector propio de ``toctree``
     - :doc:`Normativa </standards/index>`; :doc:`modelo de productos </knowledge-base/methodology/work-product-model>`; :doc:`inventario de mecanismos </engineering/mechanism-inventory>`; :doc:`modelo de verificación </quality/verification-model>`
   * - Pendiente
     - Aprobación de los estándares (todos propuestos); lector RST del verificador de requisitos; separación de enlaces, plan de E3 y decisiones del verificador de requisitos; contratos de requisito de stakeholder, registros de gestión y obligación; 4 tipos con campos desconocidos; vocabularios de estado controlados (H-35); generador de FR (H-34); prueba en Windows de las rutas nuevas de la campaña
     - Inventario, §11; modelo de productos, §21; :ref:`registro de hallazgos <requirements-traceability-6-solicitudes-de-cambio-y-hallazgos>`
   * - Bloqueos
     - Borrado de ramas remotas temporales (H-37): depende del Responsable
     - Registro de ramas
   * - Decisiones pendientes
     - Aprobar los estándares; el formato de identificadores asignados de FR; el renderizado de PlantUML; si una BR que cambia de significado conserva su identificador (H-32); PR-01 a PR-07 y D-25 a D-28
     - §8 de este plan
   * - Investigación
     - Profundidad por necesidad (§101): BABOK capítulos 3, 4, 6, 7 y 8 al cualificar requisitos de negocio (1.4.0); COSMIC al dimensionar; los 161 excluidos de Kaupamex reclasificados con su condición de reingreso
     - :doc:`Inventario de kaupamex-docs </knowledge-base/research/kaupamex-inventory>`
   * - Condiciones para reanudar
     - Clonar, ``uv sync``, ``uv run python -m tools.repository.git_hooks install``, partir de ``develop``; las siete verificaciones en verde
     - :doc:`Estándar de Git </standards/git-branches-commits-and-hooks>`

**Preservado (§107 a §110):** el mecanismo de ffmpeg (sin cambiar ``scripts/acquire_ffmpeg.py`` porque su orden aparece en mensajes del producto y en SUP-U01), las capacidades y sus estados de aprobación, el modelo comercial con D-25 a D-28 pendientes, E3, U1 a U16, horizontes (H3, H8), la campaña de Windows, riesgos, criterios e identificadores.

**Secuencia (§113):** se conserva la del §6, con la 1.2.0 como «normativa, productos de trabajo e infraestructura propia». Las versiones son una secuencia candidata, no fases del producto.

**Condiciones para recomendar la 1.3.0** (reorganización documental y reconciliación de formatos):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Condición
     - Estado
     - Evidencia o brecha
   * - Raíz documental configurable en los verificadores
     - Cumplida
     - ``DOCUMENTATION_ROOT`` y ``--documentation-root``, con pruebas bajo ``docs/source`` y ``doc``
   * - Detector de entradas rotas y huérfanos que lea MyST y RST
     - Cumplida
     - ``tools/documentation/check_toctree.py`` (23 pruebas, 3 controles de anulación)
   * - Dependencias de rutas e inventario de disposición actualizados
     - Cumplida
     - :ref:`Estrategia documental, §14 <engineering-documentation-strategy-14-dependencias-de-rutas-111-60>`; :doc:`matriz de disposición </engineering/document-disposition>` (249 elementos al cerrar la 1.2.0; 252 en el commit publicado ``2a7e964``; la cifra vigente la da su verificador)
   * - Estándar de representación RST
     - Cumplida como propuesta
     - :doc:`Estándar RST </standards/rst-representation>`, pendiente de aprobación
   * - Lector RST del verificador de requisitos con poblaciones iguales a las del lector Markdown
     - **No cumplida**
     - Condición 1 del §5 de la estrategia; sin ella, convertir ``requirements/`` dejaría al verificador sin población (rehusaría con 2)
   * - Separación de cambios por clase
     - Cumplida
     - Estrategia, §16
   * - Aprobación de la normativa
     - **Pendiente**
     - Decisión del Responsable

**Recomendación:** la 1.3.0 puede empezar por el paso 1 de su secuencia (preparación de verificadores: el lector RST) y por la reorganización física, que no depende del formato; la conversión de ``requirements/`` no puede empezar hasta que el lector RST exista. **No se inicia la 1.3.0.**

11. Continuidad tras la 1.2.1 (§125, §152)
------------------------------------------

**Frontera de continuación.** Autoridad persistente de la frontera; la identidad de la ejecución (configuraciones, agentes, auditorías, evidencia) está en el :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.2.1, y el cumplimiento por obligación en la :doc:`matriz de cumplimiento </project-management/compliance-matrix>` (``I121-…``). ``main`` conserva la línea base de la 1.1.1; la 1.2.1 se integra en ``develop``.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Estado al cerrar la 1.2.1
     - Autoridad
   * - Hecho
     - Registro de ejecuciones y retirada de los informes por instrucción, con control de nombres en el gate ``docs``; cambios autorizados en la matriz (AC-01 a AC-04) e I120-05a corregida; criterios de aceptación explícitos; 48 contratos de 24 campos (47 cualificados); normativa revisada individualmente (7 estándares en «revisado», 103 condiciones con identidad); lectores Markdown y RST con una representación común para los verificadores de requisitos y de cumplimiento, equivalencia, negativos y construcción RST en raíz ``doc`` temporal; auditoría de la 1.2.0 por frente y por conflicto; auditoría final independiente con reauditoría
     - Registro de ejecuciones, §7 y §8; matriz; :doc:`modelo de productos </knowledge-base/methodology/work-product-model>`; :doc:`normativa </standards/index>`; :doc:`inventario de mecanismos </engineering/mechanism-inventory>`
   * - Pendiente
     - Las parciales de análisis, requisitos e investigación de instrucciones anteriores (I121-94); I111-90 como agregado conocido; las condiciones R1, R2, R3, R6, R14 y R15 del estándar RST que el lector no impone; un generador sin salida RST (I2, registro histórico; la vista de ámbitos de V3 se escribe en el formato del documento desde ``2a19894``); traslado del plan de E3 y del registro de decisiones a ``tools/governance/``; control C2 (archivos en conflicto en los *merges*); criterio terminológico (I110-03b); plantilla de FR sin productos reales
     - Matriz; inventario de mecanismos, §12 y §13; normativa, §10
   * - Bloqueos
     - Borrado de las ramas remotas integradas (H-37; HTTP 403)
     - :doc:`Registro de ramas </project-management/repository-branches>`
   * - Decisiones del Responsable
     - DN-01 a DN-07 (aprobación de cada estándar por separado; reconciliadas por condición con la 1.3.0, :doc:`normativa, §11 </standards/index>`), DN-08 (PlantUML, repitiendo la prueba con fuente oficial), DN-09 (protección de ``main`` y ``develop``); identificador canónico de FR; identidad de una BR que cambia de significado; catálogo de requisitos de stakeholder; las heredadas del §10 (PR-01 a PR-07, D-25 a D-28)
     - Normativa, §11; modelo de productos, §27; FR, §6.2
   * - Condiciones para reanudar
     - Clonar, ``uv sync``, ``uv run python -m tools.repository.git_hooks install``, partir de ``develop``; las siete verificaciones en verde
     - :doc:`Estándar de Git </standards/git-branches-commits-and-hooks>`

**Condiciones para la 1.3.0** (reorganización documental y reconciliación de formatos), reevaluadas sobre la tabla del §10:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Condición
     - Estado
     - Evidencia o brecha
   * - Lector RST de los verificadores con poblaciones iguales a las del lector Markdown
     - Cumplida para requisitos y cumplimiento, con límites
     - Inventario de mecanismos, §12; el lector no impone seis condiciones de forma del estándar RST (R1, R2, R3, R6, R14, R15)
   * - Raíz configurable, detector de ``toctree``, separación por clase
     - Cumplidas (sin cambio desde la 1.2.0)
     - §10
   * - Inventario de dependencias de rutas recalculado
     - **A recalcular** al iniciar el paso 1
     - :ref:`Estrategia documental, §14 <engineering-documentation-strategy-14-dependencias-de-rutas-111-60>`: medido el 2026-11-27; desde entonces ``conf.py`` admite ``.rst`` y hay ejemplos de uso con ``docs/source`` en más módulos de ``tools/``
   * - Tabla de correspondencia de anclas para la conversión
     - **No cumplida**
     - Condición 3 del §5 de la estrategia documental
   * - Estándar de representación RST
     - Revisado, no aprobado
     - DN-03
   * - Aprobación de la normativa
     - **Pendiente**
     - DN-01 a DN-07, decisión del Responsable

**Determinación (§152), contrastada por la auditoría independiente** (:doc:`registro de ejecuciones </project-management/execution-register>`, §8.3): se cumplen las condiciones técnicas del paso 1 de la :doc:`estrategia documental, §18 </engineering/documentation-strategy>`, salvo recalcular el inventario de dependencias de rutas (§14). Con ese recálculo, y con autorización expresa del Responsable para mover el árbol (la gestión de configuración no autoriza movimientos mientras no se apruebe, DN-01), la 1.3.0 podría empezar por la reorganización física (pasos 2 y 3). *(1.3.0, §50: la reorganización física y la transición a RST quedan autorizadas por la instrucción; la cabecera de la gestión de configuración ya no lo impide,* :ref:`DN-01 <standards-index-dn-01-aprobacion-de-la-gestion-de-configuracion-documental>`\ *.)* Ninguna conversión, ni siquiera un piloto, cumple todavía la estrategia, §5: falta la tabla de correspondencia de anclas (condición 3) y la conversión va después de los pasos 2 y 3. La conversión de catálogos exige además que el lector imponga R1, R2, R3, R6, R14 y R15, y que se apruebe DN-03. **No se inicia la 1.3.0.**

.. _project-management-continuity-plan-12-continuidad-tras-la-1-3-0:

12. Continuidad tras la 1.3.0
-----------------------------

.. _project-management-continuity-plan-12-1-ubicacion-de-la-build-de-ffmpeg-117:

12.1 Ubicación de la build de FFmpeg (1.3.0, §117)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Medición (2026-11-28, clon de trabajo de la coordinación):** la build gestionada ocupa ``third_party/ffmpeg/n9.0.2-39-g7adfbe40dc-win64-lgpl-shared/`` (149 MB) **dentro del árbol del repositorio**; Git solo versiona ``third_party/ffmpeg/SOURCE.md`` (``git ls-files third_party``) y excluye la build por ``.gitignore`` (``git check-ignore -v``: regla ``/third_party/ffmpeg/*/``, línea 23). La exclusión no la saca del árbol: es una **divergencia** respecto de la dirección del §117 (los binarios fuera del árbol fuente).

**Evaluación de una resolución acotada.** El producto resuelve la build en ``project_root()/third_party/ffmpeg/<build>`` (``ehangor/command_line/composition_root.py``, función ``managed_ffmpeg_directory``) y ``scripts/acquire_ffmpeg.py`` la instala ahí (ADR-0038). Moverla fuera del árbol (por ejemplo, a la carpeta de caché del usuario, como ``tools.documentation.diagrams.acquire_plantuml`` hace con el JAR de PlantUML) cambia la ruta que resuelve el producto y la de la adquisición, y obliga a revisar ADR-0038 y las pruebas de resolución: es un cambio de comportamiento del producto, aunque pequeño, que la 1.3.0 no autoriza (§116: no modificar el comportamiento funcional). **No se cambia en esta ejecución.** Alternativa recomendada para una instrucción que lo autorice: resolver la build en una carpeta de datos del usuario fuera del repositorio, conservando el manifiesto versionado, la verificación por SHA-256, la idempotencia y la opción ``ffmpeg_path``; con una regla de transición que use la ubicación antigua si existe. Procedencia, integridad, idempotencia, licencias y pruebas no cambian en la 1.3.0 (``git diff b257475 -- ehangor scripts third_party``: solo la línea de enlace de ``SOURCE.md`` y un comentario de ``scripts/windows/validation_campaign.ps1``, que el traslado documental exigía; ``ehangor/`` sin cambios).

**Resolución en la 1.4.0 (§141 a §148).** La instrucción autorizó el cambio: la build gestionada se instala en la carpeta de datos del usuario (``%LOCALAPPDATA%`` en Windows; ``$XDG_DATA_HOME`` o ``~/.local/share`` en los demás), fuera del árbol fuente; el manifiesto sigue versionado; la resolución conserva su orden (``ffmpeg_path``, build gestionada, ``PATH``) y sus errores; la obtención rechaza un destino que, resueltos los enlaces, caiga dentro del repositorio. La regla de transición recomendada arriba no se adoptó: la sustituye un aviso de la obtención cuando queda una build en la ubicación anterior, que nunca se busca (:doc:`ADR-0039 </architecture/decisions/adr-0039-ffmpeg-build-in-user-data-directory>`). La build de este entorno se trasladó y la carpeta interna se retiró. Limitación: la rama de Windows solo se probó con entradas simuladas.

.. _project-management-continuity-plan-12-2-frontera-de-continuacion:

12.2 Frontera de continuación
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La identidad de la ejecución (configuraciones, agentes, auditorías, incidencias, evidencia) está en el :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.3.0 y §9; el cumplimiento por obligación, en la :doc:`matriz de cumplimiento </project-management/compliance-matrix>` (``I130-…``).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Estado al cerrar la 1.3.0
     - Autoridad
   * - Hecho
     - Raíz documental única ``doc/`` sin ``source/``, con ``Makefile`` y ``make.bat``; 178 documentos propios en RST con preservación verificada (comparación estructural ``EQUIVALENT``, auditorías por lotes y auditoría integral); lectores, generadores y verificadores sobre la población real en RST; condiciones R1, R2, R3, R6 y R15 integradas en el gate ``docs`` y R14 al convertir; prerenderizado de PlantUML con JAR verificado y detección de imágenes de error (DN-08 resuelta); política de reutilización de referencias reconciliada; DN-01 a DN-07 reconciliadas por condición; dirección ``FR-0001`` y criterios de identidad de BR; criterio terminológico CM14; obligaciones de la 1.3.0 en la matriz y reconciliación focalizada de las históricas
     - :doc:`Estrategia documental </engineering/documentation-strategy>`, §19 a §22; :doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §12 y §15; :doc:`normativa </standards/index>`, §5 y §11
   * - Pendiente
     - Revisión documental registrada con CM14 (I110-03b); parciales de análisis, requisitos e investigación de instrucciones anteriores; I111-90 como agregado conocido; textos de enlace que nombran el archivo ``.md`` anterior (mejora opcional); un glosario con ``:term:`` cuando el análisis aporte términos definidos (estrategia documental, §12); sustituir modelos UML formales por PlantUML cuando se trabajen (§92: no obligatorio)
     - Matriz; estrategia documental
   * - Bloqueos
     - Borrado de las cuatro ramas remotas integradas (H-37; HTTP 403, comprobado de nuevo en la 1.3.0); la protección de ramas (DN-09) requiere una credencial con permisos de administración que el entorno no tiene
     - :doc:`Registro de ramas </project-management/repository-branches>`, §6; normativa, DN-09
   * - Decisiones del Responsable
     - Aprobación de cada estándar (DN-01 a DN-07, reconciliadas por condición, sin aprobación conjunta); DN-09 (crear el *ruleset* recomendado); catálogo de requisitos de stakeholder (modelo de productos, §27.3: se recomienda crearlo con el análisis de la 1.4.0); identidad de una BR ante un cambio sustancial (§27.2); ubicación de la build de FFmpeg fuera del árbol (§12.1); las heredadas (PR-01 a PR-07, D-25 a D-28)
     - Normativa, §11; modelo de productos, §27
   * - Expresamente diferido
     - E3, implementación móvil, interfaces gráficas, motor multimedia, campaña general de Windows, arquitectura técnica futura, reconciliación semántica de los FR preliminares (I100-33 sigue abierto por ello)
     - Instrucción 1.3.0, §6
   * - Condiciones para reanudar
     - Clonar, ``uv sync``, ``uv run python -m tools.repository.git_hooks install``, partir de ``develop``; las siete verificaciones en verde; documentación en ``doc/`` (``uv run make -C doc html``)
     - Estándar de Git

.. _project-management-continuity-plan-12-3-preparacion-para-la-1-4-0:

12.3 Preparación para la 1.4.0 (1.3.0, §2, §156)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La 1.4.0 corresponde al análisis del negocio y del dominio (objetivos, propuesta de valor, modelo comercial, stakeholders, necesidades, actores, procesos, contexto, capacidades, modelo conceptual, diccionario, estados, interacciones, requisitos de negocio y de stakeholders).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Condición
     - Estado
     - Evidencia o brecha
   * - Documentación reorganizada en su raíz y formato canónicos, sin autoridades duplicadas
     - Cumplida
     - Estrategia documental, §22; auditoría integral (registro de ejecuciones, §9)
   * - Mecanismos de verificación de requisitos, cumplimiento, enlaces y navegación operativos sobre RST
     - Cumplida
     - Siete verificaciones en verde; ``--write`` sin cambios
   * - Plantillas y contratos para los productos del análisis (requisito de negocio, de stakeholder, caso de uso, regla, decisión, hallazgo)
     - Parcial, sin bloquear: hay plantillas de caso de uso, regla, decisión, hallazgo, requisito suplementario, FR y experimento; el requisito de negocio y el de stakeholder no tienen plantilla (decisión del §23.2 del modelo) y el contrato del requisito de stakeholder no está cualificado (dos campos dependen de crear su catálogo)
     - Modelo de productos, §21 y §27.3; plantillas
   * - Dirección de identificadores y de identidad para requisitos nuevos
     - Cumplida (``FR-0001``; criterios de BR)
     - Estándar de requisitos, RQ12 y RQ13
   * - Decisiones del Responsable pendientes
     - No bloquean el análisis: afectan a la aprobación de normas, a la creación de un catálogo (que puede decidirse al empezar) y a ámbitos excluidos
     - §12.2

**Determinación:** una vez publicada esta ejecución en ``develop`` y verificado su clon limpio (registro de ejecuciones, RUN-1.3.0), existen condiciones suficientes para comenzar la 1.4.0: la infraestructura documental ya no condiciona el análisis, y lo pendiente no lo bloquea. Al empezar conviene decidir si se crea el catálogo de requisitos de stakeholder (§27.3) y, si se usarán, aprobar las normas que gobiernan los nuevos productos. **No se inicia la 1.4.0.** La determinación la contrasta la verificación independiente de esta ejecución (registro de ejecuciones, §9).

.. _project-management-continuity-plan-13-continuidad-tras-la-1-4-0:

13. Continuidad tras la 1.4.0
-----------------------------

.. _project-management-continuity-plan-13-1-frontera-de-continuacion:

13.1 Frontera de continuación
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La identidad de la ejecución está en el :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.0; el cumplimiento, en la :doc:`matriz </project-management/compliance-matrix>` (``I140-…``); los hallazgos de cada producto, en sus autoridades.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Estado al cerrar la 1.4.0
     - Autoridad
   * - Hecho
     - Visión 2.0 como autoridad de dirección, con sus afirmaciones clasificadas; análisis estratégico (BACCM, estado actual y futuro, riesgos para el valor, estrategia de cambio, incertidumbres); interesados, perfiles, necesidades y oportunidades con su evidencia; objetivos, propuesta de valor y modelo de negocio reconciliados; contexto, alcance, límites, actores, procesos y capacidades; modelo conceptual con contratos de concepto, invariantes y vistas, diccionario del dominio, estados, eventos e interacciones; revisión de las 55 BR, diagnóstico de los BReq, catálogo de requisitos de stakeholder y trazabilidad con la entrada para la 1.5.0; documentación solo en RST (material de referencia fuera de ``doc/``, MyST retirado); PlantUML como único mecanismo de diagramas (Mermaid retirado); build de FFmpeg fuera del árbol fuente; inventario de referencias y política de reutilización extendidos
     - :doc:`Visión </product/vision>`; :doc:`negocio </business/index>`; :doc:`análisis </analysis/index>`; :doc:`requisitos </requirements/index>`; estrategia documental, §23 y §24; ADR-0039 y ADR-0040
   * - Pendiente
     - Validación de las necesidades e hipótesis (NEED-04 a NEED-07, U-01 a U-05); verificación nativa en Windows de la ubicación de FFmpeg; las contradicciones registradas de la visión (§13.3), de las reglas (BRF-01 a BRF-12), de los BReq, del ciclo de vida (§13.13 del análisis de requisitos) y de UC-42; atributos de identidad y procedencia del modelo conceptual que dependen de decisiones; ningún verificador examina los enlaces de ``third_party/ffmpeg/SOURCE.md`` (corregidos a mano en la 1.4.0)
     - Visión, §13; reglas, §6; trazabilidad, §9 a §11; modelo conceptual, §9
   * - Bloqueos
     - Borrado de las cuatro ramas remotas integradas (sin permiso efectivo; H-37); protección de ramas (DN-09)
     - :doc:`Registro de ramas </project-management/repository-branches>`, §7
   * - Decisiones del Responsable
     - Aprobar la visión 2.0 y sus propuestas; confirmar los interesados (SH-07 hipótesis, SH-08 candidato); validar o asumir NEED-04 a NEED-07; aprobar objetivos, BReq (o su reformulación) y StReq; decisiones del modelo conceptual (Q1 a Q8: pertenencia múltiple a colecciones, variantes y complementarios, anotación, UC-42, identidad del medio local, ejecución en descargas, «procedencia», lugar del acceso comercial); C19 (reproducción) y la tensión entre clonación de voz y generación de voz; razón de negocio de la sucesión; D-25 a D-28; las heredadas (DN-01 a DN-07, DN-09, PR-01 a PR-07)
     - Visión, §13.3 y §14; modelo conceptual, §9; :ref:`gobierno <project-management-governance-8-registro-de-decisiones>`
   * - Expresamente diferido
     - E3, implementación móvil, interfaces gráficas, motor multimedia, campaña general de Windows, arquitectura técnica futura, reconciliación semántica general de los FR
     - Instrucción 1.4.0, §6
   * - Condiciones para reanudar
     - Clonar, ``uv sync``, ``uv run python -m tools.repository.git_hooks install``, partir de ``develop``; las siete verificaciones en verde; la build de FFmpeg se obtiene con ``uv run python -m scripts.acquire_ffmpeg`` en la carpeta de datos del usuario (ADR-0039)
     - Estándar de Git; guía de instalación

.. _project-management-continuity-plan-13-2-preparacion-para-la-1-5-0:

13.2 Preparación para la 1.5.0 (1.4.0, §232)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La 1.5.0 corresponde a la reconciliación semántica de los requisitos. Condiciones, con la evidencia de la :ref:`trazabilidad, §10 <requirements-traceability-10-informacion-para-la-1-5-0>`:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Condición
     - Estado
     - Evidencia o brecha
   * - Insumos del análisis disponibles y localizables por requisito (origen, necesidad, contexto, objetivo, interesado, restricciones, conceptos, decisiones, evidencia, estado)
     - Cumplida
     - Trazabilidad, §10 (tabla por clase de requisito) y §11 (por UC)
   * - Modelo conceptual y diccionario como base terminológica
     - Cumplida como base de trabajo; con decisiones pendientes (Q1 a Q8) que afectan a identidad y procedencia
     - Modelo conceptual, §9; diccionario, §6
   * - Necesidades validadas o asumidas
     - No cumplida para NEED-04 a NEED-07 (hipótesis)
     - De ellas dependen StReq-04 a StReq-06, BReq-06 y los FR de UC-33 a UC-40
   * - Decisiones sobre reglas y BReq
     - Pendientes (BRF-01 a BRF-12; reformulación de BReq-02, BReq-04 a BReq-06)
     - Reglas, §6; BReq, §4
   * - Decisiones comerciales y de IA
     - Pendientes (D-25 a D-28)
     - Modelo de negocio, §4
   * - Identificador canónico de los FR
     - Dirección fijada (``FR-0001``); atomización pendiente
     - Modelo de productos, §27.1; H-20, H-27, H-34

**Determinación:** existen condiciones suficientes para **comenzar** la 1.5.0 sobre los requisitos de necesidades observadas o declaradas (obtención, conservación del trabajo, preparación y operación: UC-01 a UC-31): sus insumos son localizables y la terminología tiene base. Incluso ahí quedan dependencias que la reconciliación tendrá que tratar como condicionadas: las reglas de UC-01 a UC-10 afectadas por BRF-01 y BRF-03, y UC-32, que depende de D-27 (:ref:`trazabilidad, §11 <requirements-traceability-11-fr-y-uc-entrada-para-la-1-5-0>`). No existen todavía para reconciliar como definitivos los requisitos que dependen de NEED-04 a NEED-07, de D-25 a D-28 o de las decisiones Q1 a Q8: la 1.5.0 puede tratarlos, pero su resultado quedará condicionado. Conviene que el Responsable decida antes la validación o asunción de esas necesidades y la identidad de una regla que cambia de significado. **No se inicia la 1.5.0.** La determinación la contrasta la auditoría independiente de esta ejecución (registro de ejecuciones, RUN-1.4.0).


.. _project-management-continuity-plan-14-continuidad-tras-la-1-4-1:

14. Continuidad tras la 1.4.1
-----------------------------

La 1.4.1 fue una ejecución de investigación, evaluación y documentación: no implementó funcionalidad, no seleccionó lenguaje, runtime ni modelos y no inició la 1.5.0 (instrucción 1.4.1, prohibiciones). Su identidad está en el :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.1; el cumplimiento, en la :doc:`matriz </project-management/compliance-matrix>` (``I141-…``); los hallazgos, en las seis investigaciones de la :doc:`base de conocimiento </knowledge-base/index>` y en las autoridades que se reconciliaron con ellas.

.. _project-management-continuity-plan-14-1-frontera-de-continuacion:

14.1 Frontera de continuación
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Estado al cerrar la 1.4.1
     - Autoridad
   * - Hecho
     - VoiceBlueprintPro como referencia funcional principal, en lectura estática; reproducción multilingüe con un experimento sintético de multiplexación sin recodificar; 22 aplicaciones de IA local (cinco en profundidad); familias de modelos, runtimes, formatos, cuantización, modos de ejecución, gestión de modelos, admisión y procesamiento incremental; organización multiplataforma con Electron Cash; cualificación de inferencia (unidad Q, métricas, corpus, procedimiento, veredictos) con un experimento de transcripción en CPU; cobertura de los cinco dominios funcionales y disposición individual de los 56 candidatos; productos de información; C19 parcialmente resuelta con NEED-13; P-01 a P-18 contrastados sin incorporarlos; riesgos R-43 a R-53; modelo conceptual y diccionario reconciliados (Q9 a Q17); inventario de referencias consolidado
     - :doc:`VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`; :doc:`reproducción </knowledge-base/research/multimedia-playback-analysis>`; :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`; :doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`; :doc:`cualificación </knowledge-base/research/inference-qualification-analysis>`; :doc:`multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`; :doc:`capacidades </analysis/capabilities>`, §11 a §14; :doc:`trazabilidad </requirements/traceability>`, §12; :doc:`modelo conceptual </analysis/domain-model>`; :doc:`lista de riesgos </project-management/risk-list>`
   * - Pendiente
     - Ningún modelo está cualificado: el único experimento (whisper.cpp en CPU) queda ``EXECUTABLE_NOT_QUALIFIED`` por falta de criterios de aceptación aprobados; no hay corpus de conferencias técnicas inglés–español con referencia de uso permitido; no se verificó nada en Android, iOS ni Windows nativo; las aplicaciones sin código público (Local AI Studio, Layla, Private LLM, Locally AI) solo se estudiaron por su documentación; ONNX Runtime no se pudo clonar; el enlace JNI de VoiceBlueprintPro y la identidad de «Opal» siguen ``UNVERIFIED``; incoherencia de marca BRF-05 entre BR-32 y BR-13; omisiones de UC (importar transcripción, exportar en UC-34, una sola voz en UC-38)
     - Investigaciones citadas, apartados de hallazgos y de investigación restante; :doc:`reglas </requirements/business-rules>`, §7
   * - Bloqueos
     - Los heredados: borrado de ramas remotas integradas (sin permiso efectivo) y protección de ramas (DN-09)
     - :doc:`Registro de ramas </project-management/repository-branches>`, §7
   * - Decisiones del Responsable
     - Las del §14.2, además de las heredadas del §13.1
     - §14.2
   * - Expresamente diferido
     - Implementación de cualquier funcionalidad, aplicación, repositorio o servidor de inferencia; selección definitiva de lenguaje, runtime o modelos; diseño de API o clases; dependencias de producto; E3, móvil, interfaces gráficas, campaña de Windows; la 1.5.0
     - Instrucción 1.4.1, prohibiciones
   * - Condiciones para reanudar
     - Las del §13.1. Las referencias adquiridas para la investigación no se versionan: cada investigación registra URL, revisión y licencia para volver a obtenerlas; ningún peso ni binario está en Git
     - Inventario de referencias; investigaciones, apartado de fuentes

.. _project-management-continuity-plan-14-2-decisiones-del-responsable:

14.2 Decisiones del Responsable (1.4.1, §163)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Solo se registran las cuestiones que la investigación no puede cerrar sin una decisión del Responsable. Ninguna detiene las actividades independientes del §14.4. La recomendación es de la coordinación, fundada en la evidencia citada; no es una decisión.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Pregunta y por qué es necesaria
     - Alternativas
     - Evidencia
     - Consecuencias, elementos afectados y actividades condicionadas
     - Recomendación
   * - **D141-01.** ¿Con qué modalidad se atiende NEED-13 (consumo multilingüe, declarada por el Responsable en la 1.4.1, §33) mediante C19? C19 es candidata sin caso de uso; sin esta respuesta no puede tener requisitos.
     - A: resultados interoperables y reproductor externo. B: A más consulta de la transcripción con salto al reproductor externo en una posición. C: reproducción integrada controlable
     - :doc:`Reproducción </knowledge-base/research/multimedia-playback-analysis>`, §10: A cubre 13 de las 16 situaciones sin C19 (14 si el reproductor acepta una posición inicial); el experimento sintético multiplexa audio y subtítulos en MKV sin recodificar; ninguna referencia de reproductor tiene vista de transcripción
     - A no necesita C19 y encaja en UC-36 A6, UC-38 y UC-25 A7; B y C dan contenido a C19 y exigen un caso de uso nuevo; C añade un reproductor como biblioteca (licencia del reproductor, sin riesgo registrado; R-52 si arrastra componentes GPL). Condiciona C19, NEED-13 y cualquier UC de consumo
     - Empezar por A, dejando B como ampliación evaluable cuando exista la vista de transcripción; C solo con necesidad demostrada
   * - **D141-02.** ¿Qué significa UC-36 A6: pista de subtítulos seleccionable, subtítulos quemados o ambos? El flujo es ambiguo y las dos operaciones tienen costes distintos.
     - Pista seleccionable; quemados; ambas como opción
     - Reproducción, PB-14 y §6: MP4 con SRT falla y requiere ``mov_text``; quemar exige recodificar el video
     - Afecta UC-36, R-51 y la elección de contenedor; condiciona los FR de UC-36
     - Pista seleccionable por omisión; quemados como opción explícita
   * - **D141-03.** ¿Se admite que un postprocesador de yt-dlp reemplace un resultado ya reclamado (``--embed-subs`` sustituye el archivo en su lugar)? Choca con BR-52 y BR-53.
     - Admitirlo con aviso; exigir siempre un resultado nuevo; no reutilizar ese postprocesador
     - Reproducción, PB-15
     - Afecta BR-52, BR-53, UC-36 y la reutilización de yt-dlp; condiciona el diseño de la incrustación
     - Exigir un resultado nuevo, coherente con BR-52 y BR-53
   * - **D141-04.** ¿Qué interpretación de ADR-0032 rige: identidad funcional y contratos equivalentes, o también código fuente común o runtime común? La organización multiplataforma depende de ello.
     - Las nueve interpretaciones del :doc:`análisis multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §6.2
     - Multiplataforma, §6.2: ADR-0032 contempla identidad funcional, contratos equivalentes, integraciones específicas y, en parte, datos interoperables; Electron Cash usa Chaquopy 17.0.0 con Python 3.13 en Android y su cadena de iOS es histórica
     - «Código común» o «runtime común» exigirían cualificación propia en iOS y Android; afecta ADR-0032, ADR-0004, SUP-C09 y R-46. No condiciona la investigación ya hecha
     - Mantener las interpretaciones que la decisión declara; no imponer código ni runtime común sin un experimento en ambas plataformas
   * - **D141-05.** ¿Se mantiene la exclusión de la clonación de voz frente a la generación de voz y el doblaje? La referencia principal basa su doblaje en extraer la voz del hablante sin consentimiento exigido.
     - Mantener la exclusión; admitir solo voces diseñadas o propias verificadas; revisarla
     - :doc:`VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §7.2; visión, §13.3; sin riesgo registrado específico
     - Afecta UC-37, UC-38 y UC-43; condiciona los FR de doblaje
     - Mantener la exclusión y admitir voces diseñadas o propias verificadas para el doblaje
   * - **D141-06.** ¿Qué tratamiento reciben los pesos con licencia no comercial o cambiante (OmniVoice, NLLB, Sortformer)? El modelo comercial no está decidido (D-25 a D-28).
     - Excluirlos; admitirlos solo como opción del Usuario; aplazar hasta D-25 a D-28
     - :doc:`Inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §14: OmniVoice apache-2.0 en la revisión fijada y cc-by-nc-4.0 en la vigente (``CONFLICT``); NLLB y Sortformer cc-by-nc-4.0; riesgo R-37
     - Afecta la cualificación (§14.3) y la selección futura; condiciona la lista de candidatos, no la investigación
     - Registrar la licencia por revisión como condición de admisión y aplazar la exclusión hasta D-25 a D-28
   * - **D141-07.** ¿Qué criterios de aceptación y qué corpus convierten un modelo ``EXECUTABLE_NOT_QUALIFIED`` en cualificado? Sin ellos ningún experimento puede pasar de ese veredicto.
     - Umbrales por tarea (WER, RTF, memoria máxima) fijados por el Responsable; adoptar los de una referencia (Device Rules mide velocidad de chat, no calidad); corpus propio con referencia en español
     - :doc:`Cualificación </knowledge-base/research/inference-qualification-analysis>`, §3.3, §8 y el experimento ``whisper-cpp-cpu-transcription.json`` (tiny.en WER 0,117, RTF 0,100; base.en WER 0,112, RTF 0,182)
     - Afecta SUP-P10 y la terminología (DV-17: «cualificado» como estado de concepto y como veredicto); condiciona toda selección de modelos
     - Fijar umbrales por tarea y dispositivo antes de seleccionar; crear un corpus de conferencias técnicas con licencia permitida y referencia profesional en español
   * - **D141-08.** Preguntas del modelo conceptual Q9 a Q17 (importados sin trabajo, guion de doblaje, revisiones, repetición de secuencias, destino de ejecución, falta de recursos, portabilidad, glosario, estado de consumo). Fijan identidad y procedencia de los resultados derivados.
     - Las registradas en el :doc:`modelo conceptual </analysis/domain-model>` para cada pregunta
     - Modelo conceptual, preguntas abiertas; VoiceBlueprintPro, §9 y §10; reproducción, PB-07
     - Afectan DC-26 a DC-28, RC-35 a RC-40, IN-14 a IN-16, BR-55 y UC-33; condicionan la reconciliación de esos requisitos en la 1.5.0
     - Decidir al menos Q9, Q11 y Q13 antes de reconciliar UC-33 a UC-40
   * - **D141-09.** ¿Cómo se identifica el «Opal» citado por la instrucción y su cláusula «NO-AI» permite investigarlo?
     - Señalar el repositorio; retirarlo de la lista
     - Reproducción, PB-23 (``UNVERIFIED``)
     - Solo afecta la cobertura de referencias de reproducción
     - Indicar la URL exacta o retirarlo

.. _project-management-continuity-plan-14-3-preparacion-para-la-1-5-0:

14.3 Preparación para la 1.5.0 (1.4.1, §162)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Estado
     - Autoridad
   * - Necesidades declaradas
     - NEED-04 a NEED-07 y NEED-13, declaradas por el Responsable en la 1.4.1 (§33); NEED-05 ampliada con la transcripción completa como producto
     - :doc:`Interesados y necesidades </business/stakeholders-and-needs>`
   * - Necesidades pendientes de validación
     - Todas las declaradas, ante interesados externos (U-01 a U-03); NEED-06 sigue siendo hipótesis en cuanto a la demanda de integración
     - Interesados y necesidades
   * - Capacidades cubiertas y que requieren ampliación
     - Los cinco dominios funcionales están cubiertos salvo el consumo multimedia (C19); CAP-AI-01 a CAP-AI-12 caben en C16, C09 y C05; C17 se amplía con la búsqueda entre transcripciones
     - Capacidades, §11 a §13
   * - Casos de uso afectados
     - UC-33 (temporizada como atributo, importar transcripción), UC-34 (sin exportación), UC-36 A6 (D141-02), UC-38 (una sola voz), UC-39 paso 4 (descarga reanudable de modelos), UC-37 y UC-43 (D141-05)
     - Trazabilidad, §12; análisis de requisitos, §16.8
   * - Requisitos candidatos
     - 3 ``NEW_CANDIDATE`` (glosario y extracción de términos C-05 y F-03 como un candidato; búsqueda entre transcripciones F-06) y 19 ``EXTENDS_EXISTING`` de los 56 candidatos; además, 12 ``ALREADY_COVERED`` cuya cobertura depende de aprobar flujos alternativos propuestos (trazabilidad, §12.3)
     - Trazabilidad, §12
   * - Reglas afectadas
     - BR-52 y BR-53 (D141-03); BR-55 (propósito de la traducción y revisión de cada entrada); BR-32 y BR-13 (marca BRF-05)
     - Reglas, §7
   * - Contradicciones
     - Licencia de OmniVoice por revisión; DV-16 (UC-33 exige marcas de tiempo frente a transcripción útil sin ellas); DV-17 («cualificado»); UC-33 paso 4 dice «extrae» cuando la operación es decodificar
     - Diccionario; inferencia, §14; reproducción
   * - Conceptos y relaciones pendientes
     - DC-26 a DC-28 candidatos; Q10 (guion de doblaje) y Q16 (glosario); RC-35 a RC-40 candidatas y 10 cardinalidades pendientes
     - Modelo conceptual
   * - Restricciones
     - Servicios en primer plano de Android limitados a 6 h cada 24 h; AAB obligatorio; ejecución en segundo plano de iOS sin garantía de terminación; licencias no comerciales; cancelación no uniforme entre runtimes
     - Multiplataforma; inferencia en dispositivo
   * - Criterios de cualificación
     - Unidad Q, métricas, procedimiento y veredictos definidos; criterios de aceptación pendientes (D141-07)
     - Cualificación
   * - Decisiones reservadas
     - D141-01 a D141-09 y las heredadas del §13.1
     - §14.2
   * - Dependencias
     - Los requisitos de UC-33 a UC-40 dependen de D141-01, D141-05, D141-07 y D141-08; la selección de modelos, de D141-06 y D141-07
     - §14.2

**Determinación:** la investigación de la 1.4.1 deja la frontera que pedía el §162: cada requisito candidato, regla afectada y contradicción tiene evidencia localizable y no hace falta repetir la investigación para comenzar la reconciliación semántica. Se mantiene la determinación del §13.2 para UC-01 a UC-31. Para UC-33 a UC-40, las necesidades ya están declaradas, pero su reconciliación sigue condicionada a D141-01, D141-05, D141-07 y D141-08. **No se inicia la 1.5.0.**

.. _project-management-continuity-plan-14-4-actividades-independientes:

14.4 Actividades independientes
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

No dependen de ninguna decisión pendiente:

1. Leer el contrato de pistas de libmpv y reproducir las salidas sintéticas en VLC y mpv.
2. Comprobar en Windows, con la build gestionada, las operaciones de multiplexación del análisis de reproducción, cuando se haga la campaña de Windows.
3. Verificar la presencia de ``atempo`` y ``amix`` en la build gestionada de FFmpeg.
4. Repetir el experimento de transcripción con más audio y con el procedimiento completo del análisis de cualificación, sin cambiar su veredicto mientras falten criterios.
5. Corregir la marca BRF-05 de BR-32 y BR-13 en la reconciliación de reglas.
6. Volver a obtener ONNX Runtime para completar su lectura.
7. Aplicar o descartar las ampliaciones de R-05, R-25, R-31, R-38, R-39 y R-42 propuestas en la investigación de inferencia en dispositivo (§16) y en la de aplicaciones de IA local.

.. _project-management-continuity-plan-14-5-cobertura-de-los-grupos-tematicos:

14.5 Cobertura de los grupos temáticos (1.4.1, §126)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Control de cobertura de los 56 grupos de la instrucción. No son agentes ni documentos: cada grupo remite a la autoridad que lo trata. «Con restricción» indica una limitación registrada en esa autoridad; «pendiente» remite a una decisión del §14.2.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Grupo
     - Responsabilidad
     - Autoridad
     - Disposición
   * - A
     - Recuperar estado Git
     - RUN-1.4.1, configuración inicial; matriz, I141-07
     - Cubierto con restricción (estado inicial de *stash*, *worktrees* y hooks no registrado)
   * - B
     - Recuperar autoridades y decisiones
     - §13 de este plan; visión 2.1; matriz, I141-11
     - Cubierto
   * - C
     - Reconciliar pendientes pertinentes
     - Matriz, I141-11 (publicación de la 1.4.0 asentada)
     - Cubierto
   * - D
     - Establecer investigación diferencial
     - :doc:`inventario de referencias </knowledge-base/research/reference-inventory>`, §13; cada investigación, apartado de referencias
     - Cubierto
   * - E
     - NEED-04 a NEED-07
     - :doc:`interesados y necesidades </business/stakeholders-and-needs>`
     - Cubierto (declaradas; validación externa pendiente)
   * - F
     - Cinco dominios funcionales
     - :doc:`capacidades </analysis/capabilities>`, §11
     - Cubierto (consumo multimedia sin capacidad aceptada: D141-01)
   * - G
     - Investigación profunda de VoiceBlueprintPro
     - :doc:`VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`
     - Cubierto (lectura estática)
   * - H
     - Reconciliación de 56 candidatos funcionales
     - :doc:`trazabilidad </requirements/traceability>`, §12
     - Cubierto
   * - I
     - Reproducción multilingüe
     - :doc:`reproducción </knowledge-base/research/multimedia-playback-analysis>`; :doc:`capacidades </analysis/capabilities>`, §12
     - Cubierto; modalidad pendiente (D141-01)
   * - J
     - Transcripción independiente
     - :doc:`capacidades </analysis/capabilities>`, §14.1; :doc:`VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §4
     - Cubierto
   * - K
     - Traducción técnica y doblaje
     - :doc:`capacidades </analysis/capabilities>`, §14.2; :doc:`VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §5 y §8; :doc:`cualificación </knowledge-base/research/inference-qualification-analysis>`, §8
     - Cubierto con restricción (sin corpus inglés–español: D141-07)
   * - L
     - Subtítulos, voz y doblaje
     - :doc:`VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §6 a §8; :doc:`reproducción </knowledge-base/research/multimedia-playback-analysis>`, §6
     - Cubierto
   * - M
     - Comprensión multimodal
     - :doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §2.2 y §9.3; :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §5.2; :doc:`capacidades </analysis/capabilities>`, §13
     - Cubierto
   * - N
     - Organización, trabajos y resultados
     - :doc:`VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §9; :doc:`modelo conceptual </analysis/domain-model>`
     - Cubierto
   * - O
     - Electron Cash
     - :doc:`multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §3
     - Cubierto
   * - P
     - Comparación de estrategias multiplataforma
     - :doc:`multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §7
     - Cubierto
   * - Q
     - Motor único multiplataforma
     - :doc:`multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §6
     - Cubierto; interpretación pendiente (D141-04)
   * - R
     - Android
     - :doc:`multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §9
     - Cubierto (sin ejecución en dispositivo)
   * - S
     - iOS e iPadOS
     - :doc:`multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §9
     - Cubierto (sin ejecución en dispositivo)
   * - T
     - Escritorio
     - :doc:`multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §9
     - Cubierto (sin campaña de Windows: diferida)
   * - U
     - Monorepo, multirepo e híbrido
     - :doc:`multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §8
     - Cubierto
   * - V
     - Construcción y distribución
     - :doc:`multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §9 y §10
     - Cubierto
   * - W
     - Inventario de 22 aplicaciones
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §3
     - Cubierto (cuatro sin código público, §7)
   * - X
     - PocketPal AI
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §5.1
     - Cubierto
   * - Y
     - Google AI Edge Gallery
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §5.2
     - Cubierto
   * - Z
     - Alibaba MNN
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §5.3
     - Cubierto
   * - AA
     - MLC LLM, LiteRT-LM y ExecuTorch
     - :doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §4
     - Cubierto
   * - AB
     - MLX, ONNX y runtimes especializados
     - :doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §4
     - Cubierto con restricción (ONNX Runtime no clonable)
   * - AC
     - Bibliotecas, procesos y servicios
     - :doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §10.2
     - Cubierto
   * - AD
     - Familias, formatos y cuantización
     - :doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §3, §6 y §7
     - Cubierto
   * - AE
     - Model Management
     - :doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §11
     - Cubierto
   * - AF
     - Adquisición y distribución de modelos
     - :doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §11.4; riesgo R-53
     - Cubierto
   * - AG
     - Hardware Discovery
     - :doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §12.1
     - Cubierto
   * - AH
     - Resource Admission
     - :doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §12.3
     - Cubierto
   * - AI
     - Model Routing
     - :doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §12.4
     - Cubierto
   * - AJ
     - Execution Target Selection
     - :doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §10.4; :doc:`modelo conceptual </analysis/domain-model>`, DC-28 y Q13
     - Cubierto; decisión pendiente (Q13)
   * - AK
     - Modalidades de ejecución
     - :doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §10.3
     - Cubierto
   * - AL
     - Perfiles funcionales
     - :doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §10.5
     - Cubierto
   * - AM
     - Procesamiento incremental
     - :doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §13.1 a §13.3
     - Cubierto
   * - AN
     - Recuperación y regeneración
     - :doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §13.4 a §13.6; :doc:`VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §10.2 y §11.4
     - Cubierto
   * - AO
     - PocketPal Device Rules
     - :doc:`cualificación </knowledge-base/research/inference-qualification-analysis>`, §3
     - Cubierto
   * - AP
     - XeBench y benchmarks
     - :doc:`cualificación </knowledge-base/research/inference-qualification-analysis>`, §4 y §5
     - Cubierto
   * - AQ
     - Criterios de evaluación
     - :doc:`cualificación </knowledge-base/research/inference-qualification-analysis>`, §6, §7 y §10
     - Cubierto; criterios de aceptación pendientes (D141-07)
   * - AR
     - Corpus y metodología experimental
     - :doc:`cualificación </knowledge-base/research/inference-qualification-analysis>`, §8, §9 y §11
     - Cubierto con restricción (corpus en español pendiente)
   * - AS
     - Calidad de traducción técnica
     - :doc:`cualificación </knowledge-base/research/inference-qualification-analysis>`, §7 y §8; riesgo R-38
     - Cubierto con restricción (sin experimento de traducción)
   * - AT
     - Restricciones de plataformas
     - :doc:`multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §9; riesgos R-43 y R-44
     - Cubierto
   * - AU
     - Licencias
     - :doc:`VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §13; :doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §14; :doc:`multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §11; :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §11; :doc:`reproducción </knowledge-base/research/multimedia-playback-analysis>`, §7.2
     - Cubierto; tratamiento pendiente (D141-06)
   * - AV
     - Privacidad
     - :doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §12.6
     - Cubierto (condiciones propuestas)
   * - AW
     - Riesgos
     - :doc:`lista de riesgos </project-management/risk-list>`, R-43 a R-53
     - Cubierto
   * - AX
     - Reconciliación del dominio
     - :doc:`modelo conceptual </analysis/domain-model>`; :doc:`diccionario </analysis/domain-dictionary>`
     - Cubierto; Q9 a Q17 pendientes (D141-08)
   * - AY
     - Reconciliación funcional
     - :doc:`capacidades </analysis/capabilities>`, §11 a §14; :doc:`reglas </requirements/business-rules>`, §7
     - Cubierto
   * - AZ
     - Disposición y trazabilidad
     - :doc:`trazabilidad </requirements/traceability>`, §12; disposición de hallazgos en cada investigación
     - Cubierto
   * - BA
     - Integración documental
     - Índice de la base de conocimiento; matriz de disposición documental
     - Cubierto
   * - BB
     - Auditoría independiente
     - RUN-1.4.1, campo «Auditoría independiente»
     - Cubierto
   * - BC
     - Verificación, integración y publicación
     - RUN-1.4.1, campo «Examinada, publicada, resultado»
     - Pendiente del cierre (I141-141, I141-142, I141-144c, I141-145)
   * - BD
     - Frontera de continuidad
     - §14.1 a §14.4 de este plan
     - Cubierto

.. _project-management-continuity-plan-14-6-poblaciones-vigentes:

14.6 Poblaciones vigentes frente a los antecedentes (1.4.1, §10)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Los antecedentes de la instrucción se contrastan con sus autoridades al cerrar la 1.4.1. Aceptado no es implementado, verificado ni cualificado.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Población
     - Antecedente
     - Vigente
     - Diferencia o lectura
   * - Casos de uso aceptados
     - 38
     - 38
     - 43 identificadores: 38 aceptados, 3 candidatos y 2 retirados (verificador de requisitos); ningún UC nuevo en la 1.4.1
   * - Requisitos funcionales
     - 133
     - 133
     - Sin cambios
   * - Requisitos asociados al alcance básico
     - 43
     - 43
     - Son los FR **implementados** de los 133 (:doc:`trazabilidad </requirements/traceability>`, estado de implementación), no un alcance aceptado aparte
   * - Capacidades
     - 19
     - 19
     - C19 sigue candidata, vinculada a NEED-13
   * - Necesidades
     - 12
     - 13
     - NEED-13 (consumo multilingüe), declarada por el Responsable en la 1.4.1
   * - Stakeholders
     - 8
     - 8
     - Sin cambios
   * - Reglas de negocio revisadas
     - 55
     - 55
     - 39 agrupadas en BRF-01 a BRF-12 (69 pertenencias) y 16 sin grupo (:doc:`reglas </requirements/business-rules>`, §7)
   * - Conceptos del dominio
     - 25
     - 28
     - Segment, Revision y Execution Target como candidatos (:doc:`modelo conceptual </analysis/domain-model>`)
   * - Relaciones conceptuales
     - 33
     - 39
     - RC-35 a RC-40, candidatas
   * - Invariantes
     - 13
     - 16
     - IN-14 a IN-16, candidatos
   * - Modelos de estados
     - 4
     - 4
     - Contados por concepto con ciclo de vida (Job, Resultado, Cola y Acceso comercial); el inventario de modelos de estados tiene seis filas; sin cambios, y el Modelo de inferencia sigue sin modelo de estados
   * - Clases de sucesos
     - 7
     - 7
     - :doc:`Modelos de comportamiento </analysis/behavior-models>` sin cambios en la 1.4.1
   * - Interacciones de análisis
     - 3
     - 3
     - Las tres marcadas «(análisis)» del inventario de interacciones, junto a seis flujos vigentes; sin cambios en la 1.4.1


.. _project-management-continuity-plan-15-continuidad-tras-la-1-4-2:

15. Continuidad tras la 1.4.2
-----------------------------

La 1.4.2 es una ejecución de investigación diferencial, evaluación, experimentación aislada y documentación: no implementa funcionalidad, no selecciona lenguaje, runtime ni modelos y no inicia la 1.5.0 (instrucción 1.4.2, §5). El §14 se conserva como registro histórico de la 1.4.1: este apartado no lo reescribe y remite a él.

.. _project-management-continuity-plan-15-1-preparacion-de-las-decisiones-del-responsable:

15.1 Preparación de las decisiones del Responsable (1.4.2, §133 a §143)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Cada decisión D141-01 a D141-09 del :ref:`§14.2 <project-management-continuity-plan-14-2-decisiones-del-responsable>` se prepara de nuevo con la evidencia de la 1.4.2 y los dieciséis elementos del §143. **Preparar no es aprobar** (§133, §177): ninguna recomendación de este apartado es una decisión, ninguna cambia el estado de una autoridad y todas siguen pendientes del Responsable. Cuando una parte de la cuestión ya la resuelve una decisión vigente (ADR, D-xx, BR, visión o flujo básico aceptado), se cita esa decisión y esa parte **no se vuelve a pedir**; la pregunta exacta se reduce a lo que queda abierto. Las etiquetas de evidencia son las del §16 de la instrucción (Declarado, Inspeccionado, Ejecutado, Evaluado) más *inferencia del investigador*.

.. list-table:: Relación con las decisiones vigentes y estado
   :header-rows: 1
   :widths: auto

   * - Decisión
     - Lo que ya resuelve una decisión vigente (no se pide de nuevo)
     - Lo que queda para el Responsable
     - Cambio frente a la recomendación de la 1.4.1
     - Estado
   * - D141-01 Consumo multilingüe
     - D-23 (aprobada): consumo e IA son objetivos distintos; no decide la reproducción. R-48: el consumo no se condiciona a instalar modelos
     - Alcance funcional objetivo de NEED-13 y, por separado, la secuencia
     - Precisa: la necesidad de la reproducción integrada ya está declarada en NEED-13; falta la demanda externa, no la necesidad
     - Preparada; pendiente de aprobación
   * - D141-02 Subtítulos
     - Ninguna sobre la preferencia; BR-52 (exportar no modifica el original)
     - Preferencia funcional y significado de UC-36 A6 (flujo propuesto)
     - Coincide; añade la evidencia de pérdida en MP4 y de recodificación al quemar
     - Preparada; pendiente de aprobación
   * - D141-03 Preservación del original
     - BR-53 (D-22, aprobada): ningún reemplazo sin petición explícita, atómico; BR-52. El reemplazo por omisión ya está prohibido
     - Vía explícita al reutilizar ``--embed-subs`` y política sin duplicación innecesaria
     - Amplía: el postprocesador también descarta pistas de subtítulo existentes (Ejecutado)
     - Preparada; pendiente de aprobación
   * - D141-04 Motor único
     - ADR-0032 (aceptada): modelo funcional único, contratos, ensamblaje, capacidades por responsabilidad, sin tecnología elegida
     - Confirmar que «motor único» no impone código fuente, runtime, biblioteca ni binario comunes
     - Coincide; añade Binding, Backend y Build Artifact como dimensiones por plataforma
     - Preparada; pendiente de aprobación
   * - D141-05 Clonación de voz
     - Visión, §9 (exclusión aprobada en ``7dc9842``, no revertida); reglas, §7: una voz por hablante elegida o diseñada no la contradice
     - Si se revisa la exclusión, por separado para voces de terceros y para la voz propia del Usuario
     - **Corrige:** «admitir voces propias verificadas» implicaba clonar la voz del Usuario y modificaba la exclusión
     - Preparada; pendiente de aprobación
   * - D141-06 Licencias de modelos
     - D-24 y el modelo comercial aprobado (explotación comercial ya decidida); UC-39, flujo básico aceptado (aceptar y registrar la licencia); tratamiento vigente de R-37
     - Tratamiento por fase (investigación, experimentación, cualificación, uso por el producto, distribución comercial)
     - Matiza: aplazar hasta D-25 a D-28 no cambia el tratamiento de la distribución, porque el carácter comercial ya está aprobado
     - Preparada; pendiente de aprobación
   * - D141-07 Corpus y cualificación
     - Ninguna (SUP-P10 sigue propuesto)
     - Criterios, corpus y condiciones por actividad
     - Amplía con la metodología del análisis de cualificación (§15 a §24); sin umbrales
     - Preparada; pendiente de aprobación; campaña ASR y Qwen3-ASR integradas después (voz, §11 y §11.8)
   * - D141-08 Modelo conceptual
     - Q11 en parte (BR-55 (4), aprobada solo en su orientación; la extensión de BR-53 y D-22, que regulan el reemplazo de archivos, a revisiones de derivados es interpretación propuesta) y Q13 en parte (BR-55 (1), aprobada solo en su orientación; paso 1 de los flujos básicos aceptados de UC-33 a UC-35; UC-37 y UC-38 solo mencionan el proveedor en sus precondiciones, que la aceptación no nombra). Precisado por QA142-S-02; antes: «Q11 en parte (BR-55 (4); BR-53 y D-22) y Q13 en parte (BR-55 (1); flujos básicos aceptados de UC-33 a UC-35, UC-37 y UC-38)»
     - El resto de Q9 a Q18, una a una
     - Amplía: se añade Q18 a las prioritarias
     - Preparada; pendiente de aprobación
   * - D141-09 Opal
     - Ninguna
     - Indicar otra referencia o retirarla
     - Coincide; identidad del candidato verificada, correspondencia no verificable
     - Preparada; pendiente de respuesta

**D141-01 — Consumo multilingüe (§134)**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento (§143)
     - Contenido
   * - 1. Pregunta exacta
     - ¿Qué alcance funcional objetivo debe tener la atención de NEED-13 —A, exportación de resultados interoperables; B, consulta sincronizada del contenido y de su información derivada; C, reproducción integrada en ehangor, o una combinación— y, por separado, con qué secuencia incremental se aborda? La secuencia no fija el alcance
   * - 2. Contexto
     - NEED-13 declarada por el Responsable en la 1.4.1; C19 candidata sin caso de uso; ningún reproductor ni *framework* elegido (ADR-0032, decisión 8). D-23 separa consumo e IA y no decide la reproducción
   * - 3. Necesidad
     - NEED-13 (SH-01, perfiles P-C y P-D): comprender en el idioma elegido, elegir pista y subtítulos y pasar «del medio a su transcripción, traducción o subtítulos y de vuelta» sin perder la posición. OBJ-05 y BReq-06 siguen pendientes; la demanda de usuarios externos no está validada
   * - 4. Alternativas
     - (i) Alcance A permanente: el reproductor externo como límite. (ii) Alcance A + B, con salto del texto al reproductor externo en una posición o con un canal de control local. (iii) Alcance A + B + C, con secuencia A → B → C. (iv) Alcance C directamente
   * - 5. Evidencia
     - :doc:`Reproducción </knowledge-base/research/multimedia-playback-analysis>`, §14.3 (niveles evaluados por separado) y §14.4: un reproductor externo satisface los pasos 1 a 4 y 6 del escenario, 3 y 5 con condiciones y 9 en una dirección, y **no** los pasos 7, 8, 10 y 11 (PB-25; Inspeccionado e inferencia). §6 y §14.6: A se produce sin recodificar (Ejecutado). §14.5: libmpv y libVLC permiten controlar pistas, posición y eventos (PB-27, Inspeccionado). PB-09: ninguna referencia tiene vista de transcripción
   * - 6. Restricciones
     - Por plataforma: libVLC 4 no es la versión estable en Android (libVLC 3.7.8 por omisión) ni en iOS, y LibVLCSharp 3.x expone el contrato de libVLC 3 (PB-28); el IPC de mpv se declara inseguro y solo sirve en el equipo local (PB-29); servicios en primer plano limitados en Android y ejecución en segundo plano sin garantía en iOS (:doc:`multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`). Licencias LGPL o GPL del reproductor (reproducción, §7.2). El consumo no puede exigir IA (D-23, R-48)
   * - 7. Ventajas
     - (i) Coste mínimo, sin C19. (ii) Consulta y búsqueda sin reproductor propio. (iii) Cubre NEED-13 tal como está redactada con entrega incremental; los archivos de A y la vista de B sirven después a C (PB-26). (iv) Cubre todo de una vez
   * - 8. Desventajas
     - (i) Deja sin atender los pasos 7, 8, 10 y 11, que son los que distinguen NEED-13 de reproducir un video. (ii) Deja fuera el paso del medio al texto y la revisión con el medio. (iii) Exige más adelante integrar un reproductor por plataforma con contratos distintos. (iv) Coste alto antes de validar la demanda y sin reproductor estable en móvil
   * - 9. Riesgos
     - R-48; R-49 si un canal de control saliera del equipo; R-51 y R-52 por formatos y componentes; madurez desigual del reproductor como biblioteca por plataforma (riesgo candidato propuesto por la investigación de reproducción, sin número asignado)
   * - 10. Consecuencias funcionales
     - (ii) a (iv) dan contenido a C19 y exigen casos de uso de consumo (los 9 candidatos de consumo de la :doc:`trazabilidad </requirements/traceability>`, §12); (i) no. Ninguna cambia los UC aceptados
   * - 11. Consecuencias conceptuales
     - El estado de consumo por contenido (Q17, PB-07) solo tiene objeto con C o con un canal de control; B y C se apoyan en el Segmento con marcas de tiempo (DC-26, candidato) y en DV-16
   * - 12. Consecuencias técnicas conocidas
     - A reutiliza la multiplexación sin recodificar con el FFmpeg existente; B necesita una vista de los productos textuales y abrir el medio en una posición; C, una biblioteca de reproducción por plataforma (retrollamadas de libVLC 4 frente a eventos de libVLC 3; API C y de *render* de libmpv)
   * - 13. Reversibilidad
     - Declarar el alcance objetivo es reversible; A y B son acumulativos (PB-26). Elegir una biblioteca de reproducción por plataforma sería difícil de revertir y no se decide aquí
   * - 14. Actividades condicionadas
     - Requisitos y casos de uso de C19; Q17; evaluación de reproductores por plataforma con su versión estable; reconciliación del consumo en UC-33 a UC-40
   * - 15. Recomendación fundamentada
     - (iii): alcance objetivo A + B + C, porque NEED-13 enumera resultados que solo C satisface (§14.4); secuencia A → B → C, sin fecha y sin elegir reproductor; C condicionado a la validación de la demanda externa y a una evaluación por plataforma. No se recomienda limitar permanentemente el producto a reproductores externos (§134)
   * - 16. Autoridad de aprobación
     - Responsable (gestión del producto); OBJ-05 y BReq-06, también del Responsable

**D141-02 — Subtítulos (§135)**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento (§143)
     - Contenido
   * - 1. Pregunta exacta
     - ¿Qué preferencia **funcional** rige la entrega de subtítulos —seleccionables (pista del contenedor o archivo externo), permanentes, bilingües— y, en consecuencia, qué significa UC-36 A6 («incorporar a un medio», flujo propuesto)? La pregunta no elige formato, contenedor ni codificador
   * - 2. Contexto
     - UC-36 aceptado en su objetivo y flujo básico; A6 propuesto y ambiguo (PB-14). La instrucción orienta a preferir seleccionables con los permanentes como alternativa explícita (§118), sin selección tecnológica
   * - 3. Necesidad
     - NEED-13 (elegir subtítulos, dos idiomas a la vez); NEED-05 (los subtítulos como producto)
   * - 4. Alternativas
     - (i) Seleccionables por omisión y permanentes como opción explícita. (ii) Solo seleccionables. (iii) Permanentes por omisión. (iv) Solo externos. Bilingües, transversal: dos pistas seleccionables, un archivo con dos líneas por evento o quemados
   * - 5. Evidencia
     - Reproducción, §14.6 E2 a E4 y §14.7 (Ejecutado): los seleccionables no recodifican; quemar recodifica el video (PB-36); en MP4 la conversión a ``mov_text`` conserva cursiva y negrita y pierde color, posición y nombre del hablante, mientras MKV lo conserva todo (PB-31); el SRT en MP4 exige ``mov_text`` (PB-14, §6)
   * - 6. Restricciones
     - La build gestionada es LGPL y no incluye ``libx264`` (R-52); R-51; soporte desigual del subtítulo secundario (mpv sin estilos); la asociación de un externo se pierde al renombrar (inferencia)
   * - 7. Ventajas
     - (i) Conserva el original, permite cambiar de idioma, no recodifica y cubre los reproductores sin soporte de pistas. (ii) Un solo camino. (iii) Funciona en cualquier reproductor. (iv) No toca el medio
   * - 8. Desventajas
     - (i) Dos caminos que mantener. (ii) Sin salida para reproductores sin pistas. (iii) Irreversible, con pérdida de calidad y codificador de video necesario. (iv) Asociación frágil
   * - 9. Riesgos
     - R-51, R-52; pérdida de calidad por recodificación
   * - 10. Consecuencias funcionales
     - A6 se precisa en dos flujos: pista seleccionable y quemado como petición explícita con advertencia; el bilingüe como opción; los externos se exportan según BR-52
   * - 11. Consecuencias conceptuales
     - El medio con subtítulos incorporados es un resultado derivado nuevo (DC-11), como ya dice A6; un bilingüe en un archivo es una representación, no un producto nuevo (inferencia). Ningún concepto nuevo
   * - 12. Consecuencias técnicas conocidas
     - El contenedor sigue la finalidad (reproducción, §9): MKV conserva; MP4 convierte; quemar exige un codificador de video y recodificar
   * - 13. Reversibilidad
     - La preferencia es reversible; un archivo con subtítulos quemados no
   * - 14. Actividades condicionadas
     - FR de UC-36 A6; exportación con varias pistas (UC-38 A7); evaluación de un codificador de video para quemar
   * - 15. Recomendación fundamentada
     - (i), coincidente con la 1.4.1 y con la orientación del §118: advertir la pérdida en MP4 y la irreversibilidad al quemar; bilingüe preferente como dos pistas seleccionables, con el archivo de dos líneas para reproductores que no muestran dos pistas. No es una selección de formato
   * - 16. Autoridad de aprobación
     - Responsable; los flujos de UC-36 se aprueban con los requisitos

**D141-03 — Preservación del original (§136)**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento (§143)
     - Contenido
   * - 1. Pregunta exacta
     - Con BR-52 y BR-53 vigentes, ¿(a) se admite, **solo** como petición explícita conforme a BR-53, que un postprocesador de yt-dlp que reemplaza en sitio (``--embed-subs``) actúe sobre un resultado ya reclamado, o se excluye su uso sobre resultados reclamados?, y ¿(b) se acepta que el producto prefiera la asociación externa o un derivado compuesto que no copia el original, dejando la copia autocontenida a elección del Usuario?
   * - 2. Contexto
     - BR-53 (D-22) ya prohíbe el reemplazo por omisión, por configuración global o en colisión: la alternativa de la 1.4.1 «admitirlo con aviso» no queda abierta como comportamiento por omisión (§133). ADR-0033 propone identidades separadas de la ubicación; ADR-0030 fija la reclamación
   * - 3. Necesidad
     - NEED-05 (procedencia de los resultados), NEED-04 (retomar el trabajo); visión, principio 3 (preservar el trabajo del Usuario); NEED-07 (recursos del equipo, almacenamiento)
   * - 4. Alternativas
     - (a): (i) no reutilizar ese postprocesador sobre resultados reclamados; toda composición es un resultado nuevo; (ii) (i) por omisión y reemplazo solo como petición explícita conforme a BR-53, advirtiendo que se descartan las pistas existentes; (iii) reutilizarlo sin restricción, incompatible con BR-53 aprobada (solo se registra para trazar). (b): (α) asociación externa o derivado compuesto, copia autocontenida a petición; (β) duplicar siempre el original antes de transformar
   * - 5. Evidencia
     - Reproducción, §14.6 E8 (Ejecutado): ``FFmpegEmbedSubtitlePP`` cambia el inodo y el resumen del archivo, elimina la pista de subtítulo ya incrustada (``-map -0:s``) y devuelve el subtítulo externo como archivo a borrar (PB-34). E7: una revisión se compone sin tocar el derivado anterior (PB-33). §14.8: Source Media, Acquired, Derived y Exported Artifact se corresponden con DC-01, DC-10, DC-11 y la exportación de BR-52 (PB-35)
   * - 6. Restricciones
     - BR-52, BR-53, ADR-0030; ADR-0033 (propuesta); coste de almacenamiento no medido
   * - 7. Ventajas
     - (i) Cumple BR-52 y BR-53 sin excepción. (ii) Ahorra espacio cuando el Usuario lo pide. (α) Evita copias del original. (β) Máxima protección
   * - 8. Desventajas
     - (i) Un archivo más por composición. (ii) Exige confirmar y explicar la pérdida. (iii) Contradice BR-53. (β) Duplica almacenamiento sin necesidad (§136)
   * - 9. Riesgos
     - Pérdida silenciosa de pistas originales (E8); conflicto con la reclamación (ADR-0030); almacenamiento (NEED-07)
   * - 10. Consecuencias funcionales
     - UC-36 A6 y UC-38 paso 6 ya piden un output nuevo; la política se extiende a la reutilización de yt-dlp y a los perfiles que activen ``--embed-subs``
   * - 11. Consecuencias conceptuales
     - Ningún concepto nuevo (§14.8). Lo importado sin job (Q5, relacionada con Q9) y la retención de revisiones (Q11) siguen en D141-08
   * - 12. Consecuencias técnicas conocidas
     - No aplicar ``--embed-subs`` al resultado reclamado, o aplicarlo a una copia con ``already_have_subtitle`` (inferencia sobre el código del postprocesador)
   * - 13. Reversibilidad
     - La política es reversible; una pérdida no
   * - 14. Actividades condicionadas
     - Diseño de la incrustación; perfiles de descarga con ``--embed-subs``; FR de UC-36 A6
   * - 15. Recomendación fundamentada
     - (ii) con (α): composición como resultado nuevo por omisión, reemplazo solo por petición explícita conforme a BR-53 y con la advertencia de pistas descartadas, y sin duplicar el original salvo que el Usuario pida un archivo autocontenido. Amplía la recomendación de la 1.4.1 sin contradecirla
   * - 16. Autoridad de aprobación
     - Responsable; BR-53 no cambia

**D141-04 — Motor único multiplataforma (§137)**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento (§143)
     - Contenido
   * - 1. Pregunta exacta
     - ¿Se confirma que ADR-0032 se interpreta como núcleo funcional, contratos y modelo de información compartidos (decisiones 1, 2 y 6), con runtime, biblioteca nativa, *binding*, *backend*, destino de ejecución y artefacto de construcción como dimensiones de cada plataforma, o se quiere además código fuente común del producto o un runtime común?
   * - 2. Contexto
     - ADR-0032 está aceptada y ya decide lo funcional y los contratos; no trata la inferencia ni el runtime (multiplataforma, §16.1 y §16.2). Solo se pide lo que la ADR no declara. El servicio común (opción 3, rechazada por ahora) no se reabre
   * - 3. Necesidad
     - NEED-08 (usar el producto en cada contexto) y visión, principio 2 («un motor, varias interfaces»)
   * - 4. Alternativas
     - (i) La interpretación declarada, con las dimensiones por plataforma. (ii) Además, código fuente común del producto. (iii) Además, un runtime común (de IA o del producto)
   * - 5. Evidencia
     - :doc:`Multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §16.2 y §16.3: solo el código fuente y los contratos se comparten en todas las referencias; los binarios y la distribución son siempre por plataforma (MP-19, MP-21). §16.5: cada referencia posee su copia del motor (submódulo en SmolChat, copia parcheada en llama.rn, *fork* publicado en OGAM, parches locales en PocketPal; MP-23). :doc:`OGAM </knowledge-base/research/off-grid-ai-analysis>`, §2 y §4: la aplicación móvil integra tres runtimes en proceso por *bindings* y el escritorio ejecuta binarios fijados como procesos, con paquetes compartidos. :doc:`SmolChat </knowledge-base/research/smolchat-android-analysis>`, §9: un mismo código da varias bibliotecas por ISA en una sola plataforma. VoiceBlueprintPro y Electron Cash (multiplataforma, §3 y §6.2): especificación común y Python embebido en Android, con la cadena de iOS histórica
   * - 6. Restricciones
     - Python solo embebido en móvil y sin procesos en iOS (ADR-0032, contexto); viabilidad en iOS de UC-03, UC-04, UC-15, UC-21, UC-24 y UC-26 no demostrada; decisión 7: local en Windows, móvil abierto
   * - 7. Ventajas
     - (i) Compatible con todas las organizaciones observadas. (ii) Menos reimplementación. (iii) Un solo motor que cualificar
   * - 8. Desventajas
     - (i) Más pruebas de conformidad por plataforma. (ii) y (iii) Atan todas las plataformas a la más restrictiva y exigen cualificación propia en Android e iOS
   * - 9. Riesgos
     - R-46 (dependencia de un único runtime); propiedad de la copia del motor como coste de seguimiento de versiones (MP-23, ampliación propuesta de R-46 o R-50)
   * - 10. Consecuencias funcionales
     - Con (i), ninguna sobre los casos de uso
   * - 11. Consecuencias conceptuales
     - El Destino de ejecución (DC-28, candidato) es una dimensión de la ejecución, no un motor
   * - 12. Consecuencias técnicas conocidas
     - Binarios y distribución por plataforma en cualquier alternativa (§16.3)
   * - 13. Reversibilidad
     - (i) es reversible; (ii) y (iii) son difíciles de revertir una vez construidas
   * - 14. Actividades condicionadas
     - Organización de repositorios (diferida); selección de runtimes (con D141-06 y D141-07); SUP-C09
   * - 15. Recomendación fundamentada
     - (i), coincidente con la 1.4.1: registrar *binding*, *backend* y artefacto de construcción como dimensiones por plataforma y no imponer código ni runtime comunes sin un experimento en Android e iOS. Sin nueva ADR ni cambio de ADR-0032; la cifra desactualizada «26 casos de uso» de su decisión 1 (MP-18) se trata aparte como propuesta documental
   * - 16. Autoridad de aprobación
     - Responsable (ADR-0032 se aceptó por su disposición); esta decisión solo la interpreta

**D141-05 — Clonación de voz (§138)**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento (§143)
     - Contenido
   * - 1. Pregunta exacta
     - ¿Se mantiene sin cambios la exclusión de la clonación de voz de la visión (§9), por separado (a) para voces de terceros y (b) para la voz propia del Usuario, atendiendo el doblaje con voces sintéticas genéricas, asignadas por hablante o diseñadas por atributos?
   * - 2. Contexto
     - La exclusión está vigente y la repiten UC-37 y UC-43. Las :doc:`reglas </requirements/business-rules>`, §7, ya establecen que una voz por hablante elegida o diseñada no la contradice: ese doblaje no necesita decisión nueva. La recomendación de la 1.4.1 («mantener la exclusión y admitir voces diseñadas o propias verificadas») era incoherente: una voz propia verificada se obtiene clonando la voz del Usuario (VoiceBlueprintPro, ``verified_own_voice``), lo que modifica la exclusión (hallazgo del modelo conceptual en la 1.4.2)
   * - 3. Necesidad
     - NEED-05 (voz como producto) y NEED-13 (escuchar en el idioma elegido). Ninguna necesidad pide reproducir la identidad vocal de nadie; traducir y escuchar no depende de clonar (§138)
   * - 4. Alternativas
     - (i) Voz sintética genérica del motor. (ii) Voz asignada por hablante, elegida o diseñada (candidato ``E-03``). (iii) *Voice design* por atributos (UC-43, DC-24). (iv) Clonación de la voz propia del Usuario con verificación y consentimiento. (v) Clonación de un tercero con referencia vocal autorizada y consentimiento registrado con base declarada. (vi) Clonación del hablante original sin consentimiento (patrón de VoiceBlueprintPro)
   * - 5. Evidencia
     - :doc:`VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §7.2 (Inspeccionado): consentimiento con texto, grabación y base ``own_voice`` o ``speaker_permission``, exigido solo en telefonía y en el doblaje del teléfono; la clonación en generación y doblaje no comprueba consentimiento. :doc:`Inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §3 y §14: modelos de clonación (OmniVoice, Pocket TTS, ZipVoice) y voces predefinidas (Kokoro, Kitten, Piper). Ficha de ``k2-fsa/OmniVoice`` en ``3fc979d1`` (consultada el 2026-11-29): pesos CC-BY-NC y prohibición declarada de clonación no autorizada (Declarado). OGAM: OuteTTS declara clonación en pruebas de un submódulo privado (Declarado; Restringido)
   * - 6. Restricciones
     - Exclusión vigente; licencias por revisión (D141-06); privacidad; consentimiento revocable y su prueba
   * - 7. Ventajas
     - (i) a (iii): doblaje completo sin identidad de terceros, sin referencia vocal ni consentimiento. (iv) y (v): más parecido al original
   * - 8. Desventajas
     - (i) a (iii): menos parecido al hablante original. (iv) y (v): consentimiento, verificación de identidad, revocación y licencias. (vi): incompatible con la exclusión
   * - 9. Riesgos
     - Suplantación y uso no consentido con (iv) a (vi); licencias no comerciales (R-37); ningún riesgo registrado específico
   * - 10. Consecuencias funcionales
     - (i) a (iii) satisfacen UC-37, UC-38 y ``E-03`` sin cambiar la visión. (iv) y (v) exigen modificar la visión (§9), UC-43 («sin clonación») y añadir flujos de consentimiento
   * - 11. Consecuencias conceptuales
     - Con (i) a (iii), *Voice Reference* sigue descartado y DC-24 tiene origen predefinido o diseñado. Con (iv) o (v) reaparece *Voice Reference* con consentimiento, base y revocación, y RC-40 se amplía
   * - 12. Consecuencias técnicas conocidas
     - Motores con clonación (OmniVoice, OuteTTS) frente a voces predefinidas (Kokoro, Piper, Kitten); el único runtime verificado de OmniVoice no declara Android ni iOS (inferencia en dispositivo, INF-PL-1)
   * - 13. Reversibilidad
     - Mantener la exclusión es reversible; admitir clonación y distribuir voces clonadas es difícil de revertir
   * - 14. Actividades condicionadas
     - FR de UC-37, UC-38 (``E-03``) y UC-43; selección de motores de voz
   * - 15. Recomendación fundamentada
     - Mantener la exclusión completa, (a) y (b), y atender el doblaje con (i) a (iii), que la decisión vigente ya admite. Si en el futuro se admite (iv), que sea una decisión nueva que modifique la visión, con consentimiento de base declarada, verificación, revocación y licencia por revisión como condiciones de generación. Corrige la recomendación de la 1.4.1
   * - 16. Autoridad de aprobación
     - Responsable (visión del producto)

**D141-06 — Licencias de modelos (§139)**

Licencias consultadas el 2026-11-29 en la API de Hugging Face (ficha de cada revisión; Declarado), salvo donde se cita otra fuente. La licencia del código se registra aparte.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Modelo exacto
     - Revisión
     - Pesos
     - Código
     - Restricción comercial y divergencias
   * - ``facebook/nllb-200-distilled-600M``
     - ``f8d333a0``
     - cc-by-nc-4.0
     - No verificada en esta ejecución
     - No comercial; las variantes ``distilled-1.3B`` (``7be3e246``) y ``3.3B`` (``1a07f7d1``) también: las tres revisiones comprobadas declaran cc-by-nc-4.0; el resto de la familia NLLB-200 no se comprobó (corregido por QA142-S-05; antes «toda la familia NLLB-200 publicada lo es»)
   * - ``nvidia/diar_sortformer_4spk-v1``
     - ``2617bffb``
     - cc-by-nc-4.0
     - No verificada en esta ejecución
     - No comercial. **Divergencia de familia:** ``nvidia/diar_streaming_sortformer_4spk-v2`` (``84edd514``) declara cc-by-4.0 en sus metadatos y en su sección de licencia
   * - ``k2-fsa/OmniVoice``
     - ``3fc979d1``
     - CC-BY-NC (README, por los datos de entrenamiento)
     - Apache 2.0 (README)
     - Sin metadato de licencia en la ficha. La conversión ``Serveurperso/OmniVoice-GGUF`` declara apache-2.0 en ``36160938`` y cc-by-nc-4.0 en ``01709416`` (``CONFLICT`` de la 1.4.1, corroborado)
   * - Moonshine (modelos sin *streaming* de idiomas distintos del inglés, incluido el español)
     - ``d8d8fa29`` (repositorio)
     - Licencia comunitaria no comercial; el resto MIT
     - MIT
     - El redistribuidor que usa SmolChat declara MIT para un modelo que el titular publica con la licencia comunitaria (agentes ``inventory`` y ``speech``)
   * - LFM3-VL-2B (empaquetado por OGAM)
     - ``b36554cf`` (fijada por OGAM)
     - LFM Open License v1.0
     - —
     - Umbral de ingresos para el uso comercial (:doc:`inventario </knowledge-base/research/reference-inventory>`, licencias por componente)
   * - Alternativas permisivas de contraste
     - ``55c2e61b``, ``fa184c67``, ``5bc4493d``, ``db04f0e6``
     - M2M100 mit; MADLAD-400 apache-2.0; opus-mt-en-es apache-2.0; Pocket TTS cc-by-4.0 (acceso con aceptación)
     - —
     - La conversión int8 de Pocket TTS añade una restricción no comercial en su README (inferencia en dispositivo, §3)

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento (§143)
     - Contenido
   * - 1. Pregunta exacta
     - ¿Qué tratamiento reciben, en cada fase —investigación, experimentación, cualificación, uso por el producto y distribución comercial—, los pesos cuya licencia en la revisión considerada es no comercial, cambiante o de términos propios, evaluando por modelo exacto y revisión y no por familia?
   * - 2. Contexto
     - El carácter comercial del producto ya está aprobado (D-24; :ref:`modelo de negocio, §3 <business-business-model-and-case-3-modelo-comercial-aprobado>`: publicidad y modalidad adquirible); D-25 a D-28 deciden duración, precio, distribución y capacidades, no ese carácter. UC-39 (flujo básico aceptado, pasos 3 y 6) ya hace aceptar y registrar la licencia; R-37 ya trata la revisión de la evidencia de licencia. Nada de eso se pide de nuevo
   * - 3. Necesidad
     - NEED-05 y NEED-13 (resultados derivados de calidad); NEED-09 (modelo comercial); NEED-07 (modelos propios en el equipo)
   * - 4. Alternativas
     - (i) Excluirlos de todas las fases salvo la investigación. (ii) Admitir investigación, experimentación y cualificación comparativa con la licencia registrada; excluirlos del catálogo predeterminado, del empaquetado y de la distribución; decidir aparte si el Usuario puede obtenerlos por su cuenta (UC-39 no impone catálogo). (iii) Admitirlos como opción del Usuario sin más condiciones. (iv) Aplazar todo hasta D-28
   * - 5. Evidencia
     - Tabla anterior; :doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §3, §11.3 (INF-CAT-1: la licencia se registra con la revisión de la evidencia) y §14; R-37; :doc:`OGAM </knowledge-base/research/off-grid-ai-analysis>`, §13 (modelos incluidos sin licencia declarada: ``UNVERIFIED``)
   * - 6. Restricciones
     - CC-BY-NC prohíbe el uso principalmente comercial; si la cualificación o el uso por el Usuario dentro de un producto comercial lo son es **interpretación jurídica**, que esta preparación no hace. Licencias que cambian entre revisiones del mismo repositorio
   * - 7. Ventajas
     - (i) Sin exposición jurídica. (ii) Conserva la comparación de calidad y separa la distribución. (iii) Máxima elección del Usuario. (iv) Ninguna decisión prematura
   * - 8. Desventajas
     - (i) Pierde referencias de calidad (NLLB, Sortformer v1). (ii) Exige registrar la fase en cada Q y una consulta jurídica para la obtención por el Usuario. (iii) Exposición jurídica. (iv) No cambia la distribución, porque el carácter comercial ya está aprobado
   * - 9. Riesgos
     - R-37; licencias de corpus (riesgo candidato del análisis de cualificación); descartar familias enteras por una revisión
   * - 10. Consecuencias funcionales
     - Qué modelos puede ofrecer UC-39 en un catálogo y cuáles solo puede registrar si el Usuario los aporta
   * - 11. Consecuencias conceptuales
     - La licencia es atributo de un artefacto de modelo en una revisión, no de una familia (UC-39, paso 6)
   * - 12. Consecuencias técnicas conocidas
     - Fijar revisión y huella de la evidencia de licencia (patrón de VoiceBlueprintPro, INF-CAT-1); alternativas permisivas por tarea: M2M100, MADLAD-400 y opus-mt para traducción; Sortformer v2 para diarización
   * - 13. Reversibilidad
     - Las exclusiones de catálogo son reversibles; distribuir pesos con licencia incompatible no lo es
   * - 14. Actividades condicionadas
     - Lista de candidatos de cualificación (D141-07); selección de modelos; catálogo de UC-39
   * - 15. Recomendación fundamentada
     - (ii): licencia registrada por modelo y revisión como condición de admisión en cada fase; investigación, experimentación y cualificación comparativa permitidas con la licencia anotada en la Q; ningún peso no comercial en el catálogo predeterminado, el empaquetado ni la distribución; la obtención por el Usuario, tras revisión jurídica. No descartar familias: Sortformer v2 y las alternativas permisivas muestran que la restricción es de la revisión. Matiza la recomendación de la 1.4.1 («aplazar la exclusión hasta D-25 a D-28»)
   * - 16. Autoridad de aprobación
     - Responsable, con asesoramiento jurídico externo para la interpretación de las licencias

**D141-07 — Corpus y cualificación (§140)**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento (§143)
     - Contenido
   * - 1. Pregunta exacta
     - ¿Qué criterios de aceptación, corpus y condiciones convierten una unidad de cualificación ``EXECUTABLE_NOT_QUALIFIED`` en ``QUALIFIED`` o ``QUALIFIED_WITH_LIMITATIONS``, por actividad (transcripción en inglés y en español, traducción técnica de inglés a español, subtítulos, voz y doblaje, búsqueda)?
   * - 2. Contexto
     - La unidad de cualificación tiene dieciséis dimensiones; el único experimento integrado (whisper.cpp tiny.en y base.en, 82 s) sigue ``EXECUTABLE_NOT_QUALIFIED`` y su diferencia de WER no es significativa (cualificación, §16.3: McNemar exacta p = 1,0; Evaluado). Ningún criterio está aprobado; SUP-P10 sigue propuesto
   * - 3. Necesidad
     - NEED-05 (información derivada con calidad), NEED-07 (recursos propios); UC-33 a UC-39; SUP-P10
   * - 4. Alternativas
     - (A) Criterios por actividad y propósito fijados por el Responsable con una línea base medida en un corpus propio o público de licencia verificada. (B) Adoptar umbrales de referencias (Device Rules mide velocidad de conversación, no calidad). (C) Cualificación solo relativa entre unidades, sin umbral absoluto. (D) Aplazar toda cualificación hasta tener el corpus técnico propio
   * - 5. Evidencia
     - :doc:`Cualificación </knowledge-base/research/inference-qualification-analysis>`, §15 (dimensiones), §16.3 (análisis pareado), :ref:`§18 <knowledge-base-research-inference-qualification-analysis-18-corpus-diferenciados-108>` (corpus con licencia: ninguno reúne conferencia técnica en inglés, referencia profesional en español y tiempos), §19 (ACL 60/60), §20 (límites de COMET; MQM y ESA), :ref:`§22 <knowledge-base-research-inference-qualification-analysis-22-veredictos-y-divergencia-dv-17-112>` (reglas de veredicto) y :ref:`§24 <knowledge-base-research-inference-qualification-analysis-24-elementos-preparados-para-d141-07>` (elementos preparados)
   * - 6. Restricciones
     - Sin hardware móvil (``UNVERIFIED``); licencias NC, ND y SA de corpus y condiciones de acceso de FLORES+; revisión humana costosa; ningún umbral sin fundamento (§140)
   * - 7. Ventajas
     - (A) Criterios trazables al propósito. (B) Inmediata. (C) Barata y sin juicio absoluto. (D) Evita cualificar con un corpus no representativo
   * - 8. Desventajas
     - (A) Exige corpus y revisores. (B) Criterio ajeno a la actividad. (C) Puede aceptar una unidad insuficiente. (D) Bloquea UC-33 a UC-38
   * - 9. Riesgos
     - R-38, R-39, R-42; riesgos candidatos de licencias de corpus y de métricas automáticas sesgadas (análisis de cualificación, propuestas)
   * - 10. Consecuencias funcionales
     - Qué resultados derivados puede presentar ehangor como cualificados y con qué limitaciones
   * - 11. Consecuencias conceptuales
     - DV-17 (cinco usos de «cualificado»); un hallazgo alcanza el nivel de evidencia Cualificado solo con un veredicto favorable de una unidad completa con criterios aprobados (§22)
   * - 12. Consecuencias técnicas conocidas
     - Registrar las dieciséis dimensiones en cada experimento; conservar la evidencia fuera de Git; invalidar al cambiar cualquier dimensión; con *fallback*, el veredicto es de la unidad efectivamente ejecutada
   * - 13. Reversibilidad
     - Criterios y corpus son revisables; un corpus propio construido con licencias incompatibles es difícil de reutilizar
   * - 14. Actividades condicionadas
     - Selección de modelos (con D141-06); reconciliación de UC-33 a UC-40 (con D141-01, D141-05 y D141-08); integración de la campaña ASR
   * - 15. Recomendación fundamentada
     - (A) con los elementos del §24 —corpus por actividad, inglés y español por separado, corpus técnico propio para la traducción técnica, criterios con línea base y especificación MQM por propósito, al menos tres repeticiones en procesos nuevos con orden aleatorio y frío y caliente separados, revisión humana obligatoria en traducción técnica, métricas automáticas solo como cribado, recursos y configuración como dimensiones— y **sin umbrales numéricos** en esta preparación. Mientras falte el corpus técnico, la traducción técnica no pasa de ``EXECUTABLE_NOT_QUALIFIED``
   * - 16. Autoridad de aprobación
     - Responsable; el nombre normativo del veredicto, el responsable de SUP-P10

**Integración posterior (coordinación):** la campaña ASR de la 1.4.2 (24 combinaciones con tres repeticiones) y la ejecución de Qwen3-ASR en CPU están integradas en :doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>`, §11 y §11.8; todas quedan ``EXECUTABLE_NOT_QUALIFIED``. Para esta decisión aportan que los criterios de aceptación de la transcripción de archivos necesitan, además del WER, la continuidad entre segmentos y la cobertura temporal, porque decodificar un archivo largo entero falla en silencio en varias combinaciones; y que el corpus español disponible (83 s y 310 s de lectura) no basta para generalizar. La recomendación no cambia.

**D141-08 — Modelo conceptual (§141)**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento (§143)
     - Contenido
   * - 1. Pregunta exacta
     - Para cada una de Q9 a Q18 por separado (no en bloque): ¿qué alternativa se adopta para la parte que no resuelve una decisión vigente? Prioridad: Q9, el resto de Q11, el resto de Q13 y Q18
   * - 2. Contexto
     - Las preguntas fijan identidad y procedencia de los resultados derivados. :ref:`Modelo conceptual, §9.1 <analysis-domain-model-91-preparacion-de-q9-a-q18>` las prepara con quince campos cada una; la síntesis está en el :ref:`§9.2 <analysis-domain-model-92-sintesis-para-d141-08>`. Q18 es nueva en la 1.4.2
   * - 3. Necesidad
     - NEED-04, NEED-05 y NEED-13 (organizar, procedencia, consumo); visión, principio 4
   * - 4. Alternativas
     - Las registradas en el §9.1 para cada pregunta. Recomendadas (§9.2): Q9 importación como operación con job; Q10 resultado derivado de una traducción; Q11 conservar al menos las revisiones con derivados, marcarlos y regenerar a petición; Q12 peticiones por selección y perfil de procesamiento, sin secuencias nombradas; Q13 aviso previo de toda salida a un tercero y equipos vinculados tras D-28; Q14 transitoria frente a permanente; Q15 aplazar hasta D-28; Q16 dos términos; Q17 tras D141-01; Q18 resultado distinto que reutiliza lo válido
   * - 5. Evidencia
     - Modelo conceptual, §2.11 a §2.15 y §9.1; VoiceBlueprintPro, §9 y §10; reproducción, PB-07; flujos propuestos de UC-33 A7, UC-37 A4 y UC-38 A3 frente a BR-55 (1) para Q18 (Inspeccionado en autoridades)
   * - 6. Restricciones
     - Q11 y Q13 ya acotadas por BR-55 (1) y BR-55 (4), aprobadas en su orientación (BR-53 solo por extensión interpretativa, por decidir); Q15 depende de D-28; Q17 de D141-01; Q9 está ligada a Q5 (medio local sin job). Workflow y Attempt siguen descartados
   * - 7. Ventajas
     - Decidir las cuatro prioritarias fija la identidad de lo aportado, de las revisiones y del destino antes de reconciliar UC-33 a UC-40
   * - 8. Desventajas
     - Decidir antes de D141-01 y D-28 dejaría Q15 y Q17 sin fundamento: por eso se excluyen de la prioridad
   * - 9. Riesgos
     - Aprobar en bloque convertiría candidatos (DC-26 a DC-28, RC-35 a RC-40, IN-14 a IN-16) en cualificados sin decisión individual (§141); R-42 si la revisión ignora BR-55 (2)
   * - 10. Consecuencias funcionales
     - Redacción de UC-34 A6 y UC-38 A2 (Q9), UC-38 A1 (Q10), UC-33 A7, UC-37 A4 y UC-38 A3 (Q18), UC-18 A10 (Q12) y UC-34 A5 (Q13)
   * - 11. Consecuencias conceptuales
     - Conceptos: DC-26, DC-27 y DC-28 (candidatos), DC-10, DC-11, DC-12, DC-14. Cardinalidades: RC-36 pendiente; RC-37, RC-38 y RC-39 candidatas (10 cardinalidades pendientes en total). Invariantes: IN-14 (soporte parcial), IN-15, IN-16
   * - 12. Consecuencias técnicas conocidas
     - Ninguna técnica en esta etapa: son decisiones de análisis
   * - 13. Reversibilidad
     - Reversibles hasta que los requisitos de la 1.5.0 las incorporen; difíciles de revertir después
   * - 14. Actividades condicionadas
     - Reconciliación de UC-33 a UC-40 en la 1.5.0; estado de DC-26 a DC-28; BR-55 (1) si Q18 se resuelve como revisión
   * - 15. Recomendación fundamentada
     - Decidir al menos Q9, el resto de Q11, el resto de Q13 y Q18 antes de reconciliar UC-33 a UC-40, con las recomendaciones del §9.2; Q15 y Q17, después de D-28 y D141-01. Amplía la recomendación de la 1.4.1 (Q9, Q11 y Q13) con Q18
   * - 16. Autoridad de aprobación
     - Responsable; el modelo conceptual registra cada respuesta cuando se decida

**D141-09 — Opal (§142)**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento (§143)
     - Contenido
   * - 1. Pregunta exacta
     - ¿Es ``opal-mediaplayer`` la referencia «Opal» que pretendían las instrucciones y, si lo es, se mantiene en la lista de referencias dada su adición «NO-AI», o se retira?
   * - 2. Contexto
     - Candidato señalado en la 1.4.1 (PB-23, ``UNVERIFIED``); las instrucciones solo dicen «Opal»
   * - 3. Necesidad
     - Ninguna propia; referencia multimedia complementaria de NEED-13
   * - 4. Alternativas
     - (i) Confirmar el candidato. (ii) Indicar otra referencia. (iii) Retirarla
   * - 5. Evidencia
     - :doc:`Reproducción </knowledge-base/research/multimedia-playback-analysis>`, §14.9 (PB-37): ``Opal.MediaPlayer``, módulo QML para Sailfish OS; ``codeberg.org/opal-sfos/opal-mediaplayer`` y su anterior ubicación en GitHub con el mismo ``HEAD`` ``eaf4ef12``; ``LicenseRef-NO-AI-1.0`` sobre todo el repositorio y código GPL-3.0-or-later (Inspeccionado la identidad; Declarado la licencia)
   * - 6. Restricciones
     - La adición NO-AI 1.0 prohíbe el entrenamiento de IA y la minería de textos y datos; solo se leyeron metadatos, README, registro de cambios y la adición. Sailfish OS no es plataforma objetivo
   * - 7. Ventajas
     - (iii) Cierra la cuestión sin pérdida: VLC, mpv y Kodi cubren con más evidencia lo que declara
   * - 8. Desventajas
     - (i) Aporte mínimo y restricción de licencia. (ii) Requiere el dato del Responsable
   * - 9. Riesgos
     - Inspeccionar el código por medios que contravengan la adición NO-AI (inferencia)
   * - 10. Consecuencias funcionales
     - Ninguna
   * - 11. Consecuencias conceptuales
     - Ninguna
   * - 12. Consecuencias técnicas conocidas
     - Ninguna
   * - 13. Reversibilidad
     - Reversible
   * - 14. Actividades condicionadas
     - Ninguna: la investigación multimedia no depende de esta referencia (§142)
   * - 15. Recomendación fundamentada
     - Mantener la disposición ``UNVERIFIED`` en cuanto a la correspondencia y ``NOT_APPLICABLE`` como referencia funcional, y retirarla de la lista salvo que el Responsable indique otra referencia
   * - 16. Autoridad de aprobación
     - Responsable

**Actividades condicionadas por estas decisiones (sin cambio de estado):** requisitos y casos de uso de C19 y Q17 (D141-01); FR de UC-36 A6 y elección de codificador para quemar (D141-02); diseño de la incrustación y perfiles con ``--embed-subs`` (D141-03); organización de repositorios y selección de runtimes (D141-04); FR de UC-37, UC-38 y UC-43 y motores de voz (D141-05); catálogo de UC-39 y lista de candidatos de cualificación (D141-06); selección de modelos y veredictos favorables (D141-07); reconciliación de UC-33 a UC-40 y estado de DC-26 a DC-28 (D141-08). D141-09 no condiciona ninguna. Ninguna detiene las actividades independientes de la investigación.

.. _project-management-continuity-plan-15-2-frontera-de-continuacion:

15.2 Frontera de continuación
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Estado al cerrar la 1.4.2
     - Autoridad
   * - Hecho
     - Investigación diferencial y evaluada de Off Grid AI (plataforma, paquetes privados, escritorio, construcción, enrutamiento, aceleración, Engine Packs, pruebas, CI, licencias), de su residencia de modelos y presupuesto de memoria (cadena real del lock FIFO, presión de memoria, Native Lane), de la adquisición de modelos y artefactos (OGAM, SmolChat, PocketPal frente a ehangor), de SmolChat-Android (construcción nativa, ABI e ISA, variantes, Vulkan, JNI, contratos, GGUF, ciclo de vida, benchmarks), de la ejecución entre dispositivos (Personal Mesh, servidor Ktor y su seguridad, servicios en primer plano, teléfono como proveedor), de la búsqueda y recuperación (base de conocimiento, embeddings, reconstrucción de índices, búsqueda textual con marcas de tiempo) y del procesamiento de voz (ASR y TTS, Moonshine, *fallback*, campaña comparativa en CPU de 24 combinaciones); matriz diferencial de 19 responsabilidades con la disposición del ciclo de vida de modelos reconsiderada; metodología de cualificación con la unidad de 16 dimensiones, corpus diferenciados y reglas de veredicto; reproducción multilingüe por niveles A, B y C y escenario de 12 pasos; interpretaciones del motor único y matriz de construcción; Task de SmolChat como perfil reutilizable; Q9 a Q18 y D141-01 a D141-09 preparadas; inventario de 121 referencias con licencias por componente; riesgos R-54 a R-58
     - Investigaciones de la :doc:`base de conocimiento </knowledge-base/index>`; :doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §19; :doc:`cualificación </knowledge-base/research/inference-qualification-analysis>`, §15 a §24; :doc:`modelo conceptual </analysis/domain-model>`, §9 y §11; §15.1; :doc:`inventario </knowledge-base/research/reference-inventory>`; :doc:`lista de riesgos </project-management/risk-list>`
   * - Pendiente
     - Ningún modelo cualificado: todos los veredictos son ``EXECUTABLE_NOT_QUALIFIED`` mientras D141-07 siga sin decidir; código privado de OGAM no inspeccionable (``shared`` con ``@offgrid/models``, ``@offgrid/rag`` y ``@offgrid/sync``; submódulo ``pro`` con los motores de TTS); nada construido ni ejecutado en Android, iOS o Windows nativo (sin SDK ni NDK, sin dispositivo); pruebas de las referencias inspeccionadas, no ejecutadas; sin corpus técnico inglés–español con licencia verificada; sin experimento de traducción
     - §15.3
   * - Bloqueos
     - Los heredados: borrado de ramas remotas integradas (sin permiso efectivo) y protección de ramas (DN-09)
     - :doc:`Registro de ramas </project-management/repository-branches>`, §7
   * - Decisiones del Responsable
     - D141-01 a D141-09 (preparadas de nuevo en el §15.1), Q9 a Q18 (D141-08) y las heredadas del §13.1
     - §15.1
   * - Expresamente diferido
     - Implementación de residencia, admisión de recursos, enrutamiento, runtimes, servidores de inferencia, aplicaciones móviles, sincronización y motor de flujos; selección de lenguaje, runtime o modelos; diseño de componentes; la 1.5.0
     - Instrucción 1.4.2, §5
   * - Condiciones para reanudar
     - Las del §13.1. Las referencias y los experimentos viven fuera del repositorio: cada investigación registra URL, commit, árbol, licencia, rutas, líneas y SHA-256 para volver a obtenerlos; los experimentos se reproducen con el procedimiento y la evidencia de ``doc/quality/experiments/``
     - :doc:`Inventario </knowledge-base/research/reference-inventory>`; investigaciones, apartados de método y de limitaciones

.. _project-management-continuity-plan-15-3-clasificacion-de-los-pendientes:

15.3 Clasificación de los pendientes (1.4.2, §188)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clasificación
     - Pendientes
     - Tratamiento
   * - Requiere decisión del Responsable
     - D141-01 a D141-09; Q9 a Q18 (Q11 y Q13 resueltas en parte por reglas vigentes); D-25 a D-28
     - Alternativas y recomendación preparadas en el §15.1 y en el :doc:`modelo conceptual </analysis/domain-model>`, §9
   * - Requiere hardware
     - Carreras del ciclo de vida nativo de SmolChat y su límite de ``mlock``; alineación de páginas de 16 KB y dependencia de ``libvulkan.so``; presión de memoria de OGAM en Android e iOS; calidad de Hexagon y QNN; mediciones de memoria y energía en dispositivo
     - Procedimientos y condiciones preservados en :doc:`SmolChat </knowledge-base/research/smolchat-android-analysis>`, §23 y §24, :doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`, §14, y :doc:`OGAM </knowledge-base/research/off-grid-ai-analysis>`, §16
   * - Requiere acceso externo
     - Repositorios privados ``off-grid-ai/shared`` y ``off-grid-ai/mobile-pro``; código fuente de ONNX Runtime; API de GitHub (403); licencias ``UNVERIFIED`` de seis corpus; licencia original de ACL 60/60
     - Restricción preservada en el inventario y en cada investigación; no se intenta acceder a lo privado
   * - Requiere cualificación adicional
     - Criterios de aceptación por actividad (D141-07); Whisper small y large-v3-turbo, Moonshine small-streaming-es y Parakeet 110M sin ejecutar; corpus técnico propio; experimento de traducción técnica; tiempos en máquina sin contención
     - Experimentos identificados en :doc:`voz </knowledge-base/research/speech-processing-analysis>`, §11.6 y §16, y en :doc:`cualificación </knowledge-base/research/inference-qualification-analysis>`, §18, §19 y §24
   * - Requiere reconciliación semántica (1.5.0)
     - UC-18 A10 y los flujos de procesar una colección y de traducir sin transcripción previa; UC-33 (temporizada, importar), UC-34 (exportar), UC-36 A6, UC-38 (voces); BR-53 frente a la incrustación con reemplazo; BR-55 frente a las revisiones de segmentos (Q18); aviso previo antes de que un dato salga hacia un tercero; SUP-P10 y DV-17; señalamientos sobre BR-46 y el diseño §18.4; los 12 candidatos cubiertos solo por flujos propuestos
     - Se transfieren a la 1.5.0 con la evidencia de :doc:`trazabilidad </requirements/traceability>`, §13, y :doc:`capacidades </analysis/capabilities>`, §15
   * - Corresponde a arquitectura posterior
     - Contratos de residencia y expulsión, admisión con presupuesto y co-residencia, ciclo de vida del contexto nativo y serialización de operaciones nativas, selección de backend, sustitución de modelo y dónde vive un runtime de inferencia en escritorio
     - Diferidos con su justificación en :doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §19.5 y §19.6; ninguno justifica una segunda cola ni un segundo sistema de trabajos
   * - No aplicable
     - Clasificador de intención por LLM; identidad de equipos por asiento de licencia; modelos y binarios en Git; SmolVectorDB; Segment-Anything y Depth-Anything; Model Pinning como mecanismo
     - Fundamento en el apartado «No aplicable» de cada investigación
   * - Puede resolverse actualmente
     - Qwen3-ASR en CPU y la confirmación por ejecución del orden de resultados de Model2Vec
     - Ejecutados en esta instrucción por el frente de experimentos (RUN-1.4.2)

.. _project-management-continuity-plan-15-4-preparacion-para-la-1-5-0:

15.4 Preparación para la 1.5.0 (1.4.2, §187)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Estado
     - Autoridad
   * - Necesidades vigentes
     - NEED-01 a NEED-13; NEED-04 a NEED-07 y NEED-13 declaradas por el Responsable y sin validar con usuarios externos
     - :doc:`Interesados y necesidades </business/stakeholders-and-needs>`
   * - Capacidades
     - C01 a C19 (C19 candidata, vinculada a NEED-13); perfil de procesamiento reutilizable como patrón de configuración, sin capacidad nueva
     - :doc:`Capacidades </analysis/capabilities>`, §12 a §15
   * - Casos de uso afectados
     - UC-18 A10, UC-33 a UC-40, UC-22 y UC-23 (resultados portables, Q15)
     - :doc:`Trazabilidad </requirements/traceability>`, §13; :doc:`ejecución vinculada </knowledge-base/research/linked-device-execution-analysis>`, §10
   * - Requisitos y reglas
     - Sin FR, BR ni SUP nuevos; afectados BR-46, BR-52, BR-53, BR-55 y SUP-P10
     - §15.3
   * - Conceptos, relaciones, cardinalidades e invariantes
     - 28 conceptos (20 cualificados, 8 candidatos), 39 relaciones, 10 cardinalidades pendientes, 16 invariantes; Workflow y Attempt siguen descartados
     - :doc:`Modelo conceptual </analysis/domain-model>`, §11
   * - Preguntas pendientes y decisiones reservadas
     - Q9 a Q18; D141-01 a D141-09; D-25 a D-28
     - §15.1
   * - Criterios de aceptación
     - Unidad de cualificación de 16 dimensiones y reglas de veredicto definidas; criterios por actividad pendientes (D141-07)
     - :doc:`Cualificación </knowledge-base/research/inference-qualification-analysis>`, §15 y §22
   * - Restricciones
     - Licencias no comerciales por revisión (NLLB, Sortformer v1, OmniVoice, Moonshine no *streaming* no inglés); servicios en primer plano limitados; código privado de OGAM; libVLC 4 no estable en todas las plataformas
     - :doc:`Inventario </knowledge-base/research/reference-inventory>`, licencias y modalidades; :doc:`lista de riesgos </project-management/risk-list>`
   * - Evidencia
     - Siete investigaciones nuevas y seis ampliadas; experimentos con evidencia estructurada en ``doc/quality/experiments/``
     - :doc:`Base de conocimiento </knowledge-base/index>`
   * - Alternativas tecnológicas
     - Siete alternativas de integración de inferencia evaluadas sin selección; ASR con varias combinaciones ejecutables en CPU
     - :doc:`Multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §16.5; :doc:`voz </knowledge-base/research/speech-processing-analysis>`, §11
   * - Actividades independientes
     - Las de la clasificación «Requiere cualificación adicional» que no dependen de D141-07 (experimentos de ASR pendientes, tiempos sin contención), el corpus técnico propio en cuanto el Responsable fije sus condiciones, y la lectura de ONNX Runtime cuando sea accesible
     - §15.3

**Determinación:** la frontera de la reconciliación semántica de la 1.5.0 queda localizada: cada caso de uso, regla y pregunta afectada tiene evidencia y autoridad, y no hace falta repetir la investigación. Se mantienen las determinaciones de los §13.2 y §14.3. **No se inicia la 1.5.0.**

.. _project-management-continuity-plan-15-5-cobertura-de-los-grupos-tematicos:

15.5 Cobertura de los grupos temáticos (1.4.2, §156)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Control de cobertura de los 75 grupos de la instrucción. No son agentes, documentos ni tareas: cada grupo remite a la autoridad que lo trata. «Con restricción» indica una limitación registrada en esa autoridad; «pendiente» remite a una decisión del §15.1 o al cierre.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Grupo
     - Responsabilidad
     - Autoridad
     - Disposición
   * - A
     - Recuperación Git
     - RUN-1.4.2, configuración inicial
     - Cubierto
   * - B
     - Obligaciones
     - Matriz de cumplimiento, I141 reconciliadas (``24ef86f``) e I142
     - Cubierto
   * - C
     - Autoridades
     - RUN-1.4.2; cada investigación, apartado diferencial respecto de la 1.4.1
     - Cubierto
   * - D
     - Referencias locales
     - :doc:`inventario </knowledge-base/research/reference-inventory>`
     - Cubierto
   * - E
     - OGAM: identidad y organización
     - :doc:`OGAM </knowledge-base/research/off-grid-ai-analysis>`, §1 y §2
     - Cubierto (``25ed01f`` es un commit; su árbol es ``4a7b299``)
   * - F
     - Paquetes compartidos
     - :doc:`OGAM </knowledge-base/research/off-grid-ai-analysis>`, §3
     - Cubierto con restricción (doce paquetes en el repositorio privado ``shared``, AGPL-3.0-only)
   * - G
     - Construcción y dependencias privadas
     - :doc:`OGAM </knowledge-base/research/off-grid-ai-analysis>`, §4 y §5
     - Cubierto con restricción (sin construcción pública independiente)
   * - H
     - Model Residency
     - :doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`, §2 y §3
     - Cubierto con restricción (política en ``@offgrid/models``, privado)
   * - I
     - Memory Budget
     - :doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`, §4 y §5
     - Cubierto
   * - J
     - Model Eviction y Pinning
     - :doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`, §7
     - Cubierto
   * - K
     - Co-residency
     - :doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`, §8
     - Cubierto
   * - L
     - Memory Pressure
     - :doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`, §10
     - Cubierto con restricción (Android sin ``onTrimMemory`` verificable)
   * - M
     - Concurrencia
     - :doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`, §9
     - Cubierto
   * - N
     - Model Routing
     - :doc:`OGAM </knowledge-base/research/off-grid-ai-analysis>`, §6
     - Cubierto
   * - O
     - Hardware Acceleration
     - :doc:`OGAM </knowledge-base/research/off-grid-ai-analysis>`, §7 a §9
     - Cubierto
   * - P
     - Engine Packs
     - :doc:`OGAM </knowledge-base/research/off-grid-ai-analysis>`, §10
     - Cubierto
   * - Q
     - Whisper y Qwen3-ASR
     - :doc:`voz </knowledge-base/research/speech-processing-analysis>`, §3
     - Cubierto; Qwen3-ASR sin ejecutar
   * - R
     - Native Lane
     - :doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`, §11; :doc:`voz </knowledge-base/research/speech-processing-analysis>`, §3.5
     - Cubierto
   * - S
     - TTS
     - :doc:`voz </knowledge-base/research/speech-processing-analysis>`, §4 y §5
     - Cubierto con restricción (motores en ``pro``, privado)
   * - T
     - Descargas
     - :doc:`adquisición de modelos </knowledge-base/research/model-artifact-acquisition-analysis>`, §2 y §3
     - Cubierto
   * - U
     - Model Artifact Group
     - :doc:`adquisición de modelos </knowledge-base/research/model-artifact-acquisition-analysis>`, §4
     - Cubierto
   * - V
     - Embeddings y RAG
     - :doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §3 a §5 y §10
     - Cubierto con restricción (``@offgrid/rag``, privado)
   * - W
     - Personal Mesh
     - :doc:`ejecución vinculada </knowledge-base/research/linked-device-execution-analysis>`, §2 y §3
     - Cubierto con restricción (emparejamiento y claves en código privado)
   * - X
     - Pruebas y CI
     - :doc:`OGAM </knowledge-base/research/off-grid-ai-analysis>`, §11 y §12; :doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`, §2.6
     - Cubierto (pruebas inspeccionadas, no ejecutadas)
   * - Y
     - SmolChat: identidad y módulos
     - :doc:`SmolChat </knowledge-base/research/smolchat-android-analysis>`, §1 y §2
     - Cubierto
   * - Z
     - Construcción AAR
     - :doc:`SmolChat </knowledge-base/research/smolchat-android-analysis>`, §3 y §4
     - Cubierto con restricción (sin SDK ni NDK: AAR no construido)
   * - AA
     - Android NDK y CMake
     - :doc:`SmolChat </knowledge-base/research/smolchat-android-analysis>`, §5 y §6
     - Cubierto
   * - AB
     - ABI e ISA
     - :doc:`SmolChat </knowledge-base/research/smolchat-android-analysis>`, §7 y §8
     - Cubierto
   * - AC
     - Selección de bibliotecas
     - :doc:`SmolChat </knowledge-base/research/smolchat-android-analysis>`, §8 y §9
     - Cubierto
   * - AD
     - JNI
     - :doc:`SmolChat </knowledge-base/research/smolchat-android-analysis>`, §11 y §17
     - Cubierto
   * - AE
     - Contratos de inferencia
     - :doc:`SmolChat </knowledge-base/research/smolchat-android-analysis>`, §12 y §13
     - Cubierto
   * - AF
     - GGUFReader
     - :doc:`SmolChat </knowledge-base/research/smolchat-android-analysis>`, §14
     - Cubierto (ejecutado en el anfitrión)
   * - AG
     - Ciclo de vida
     - :doc:`SmolChat </knowledge-base/research/smolchat-android-analysis>`, §15 y §16
     - Cubierto
   * - AH
     - Vulkan
     - :doc:`SmolChat </knowledge-base/research/smolchat-android-analysis>`, §10
     - Cubierto
   * - AI
     - Servidor Ktor
     - :doc:`ejecución vinculada </knowledge-base/research/linked-device-execution-analysis>`, §4 a §6
     - Cubierto
   * - AJ
     - Foreground Services
     - :doc:`ejecución vinculada </knowledge-base/research/linked-device-execution-analysis>`, §8
     - Cubierto
   * - AK
     - Seguridad
     - :doc:`ejecución vinculada </knowledge-base/research/linked-device-execution-analysis>`, §7 y §11
     - Cubierto
   * - AL
     - Moonshine
     - :doc:`voz </knowledge-base/research/speech-processing-analysis>`, §6 y §7
     - Cubierto
   * - AM
     - Adquisición de modelos
     - :doc:`adquisición de modelos </knowledge-base/research/model-artifact-acquisition-analysis>`, §6
     - Cubierto
   * - AN
     - Task
     - :doc:`capacidades </analysis/capabilities>`, §15.1
     - Cubierto
   * - AO
     - SmolVectorDB
     - :doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §6
     - Cubierto
   * - AP
     - Benchmarks
     - :doc:`SmolChat </knowledge-base/research/smolchat-android-analysis>`, §18 y §19
     - Cubierto
   * - AQ
     - Comparación OGAM–SmolChat
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §14
     - Cubierto
   * - AR
     - Cobertura diferencial
     - :doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §19
     - Cubierto
   * - AS
     - Recursos y memoria
     - :doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`; :doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §19
     - Cubierto
   * - AT
     - Cualificación ASR
     - :doc:`voz </knowledge-base/research/speech-processing-analysis>`, §8 a §11; :doc:`cualificación </knowledge-base/research/inference-qualification-analysis>`, §16 y §23
     - Cubierto; veredictos ``EXECUTABLE_NOT_QUALIFIED``
   * - AU
     - Modelos especializados
     - :doc:`cualificación </knowledge-base/research/inference-qualification-analysis>`, §17; :doc:`voz </knowledge-base/research/speech-processing-analysis>`, §10
     - Cubierto
   * - AV
     - Corpus
     - :doc:`cualificación </knowledge-base/research/inference-qualification-analysis>`, §18 y §19
     - Cubierto con restricción (sin corpus técnico inglés–español con licencia verificada)
   * - AW
     - Traducción técnica
     - :doc:`cualificación </knowledge-base/research/inference-qualification-analysis>`, §20
     - Cubierto (sin experimento de traducción)
   * - AX
     - Métricas
     - :doc:`cualificación </knowledge-base/research/inference-qualification-analysis>`, §21; :doc:`voz </knowledge-base/research/speech-processing-analysis>`, §12
     - Cubierto
   * - AY
     - Integración multiplataforma
     - :doc:`multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §16
     - Cubierto
   * - AZ
     - NEED-13 y C19
     - :doc:`reproducción </knowledge-base/research/multimedia-playback-analysis>`, §14.2 y §14.3
     - Cubierto; modalidad pendiente (D141-01)
   * - BA
     - Reproducción integrada
     - :doc:`reproducción </knowledge-base/research/multimedia-playback-analysis>`, §14.3 a §14.5
     - Cubierto
   * - BB
     - Subtítulos
     - :doc:`reproducción </knowledge-base/research/multimedia-playback-analysis>`, §14.6 y §14.7
     - Cubierto
   * - BC
     - Preservación del original
     - :doc:`reproducción </knowledge-base/research/multimedia-playback-analysis>`, §14.8
     - Cubierto
   * - BD
     - Candidatos funcionales
     - :doc:`trazabilidad </requirements/traceability>`, §13
     - Cubierto
   * - BE
     - Glosarios
     - :doc:`capacidades </analysis/capabilities>`, §15.2
     - Cubierto
   * - BF
     - Búsqueda
     - :doc:`capacidades </analysis/capabilities>`, §15.3; :doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §9
     - Cubierto
   * - BG
     - Motor único
     - :doc:`multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §16.1 a §16.4
     - Cubierto; interpretación pendiente (D141-04)
   * - BH
     - Segment
     - :doc:`modelo conceptual </analysis/domain-model>`, §11
     - Cubierto
   * - BI
     - Revision
     - :doc:`modelo conceptual </analysis/domain-model>`, §11
     - Cubierto; Q18 nueva
   * - BJ
     - Execution Target
     - :doc:`modelo conceptual </analysis/domain-model>`, §11; :doc:`ejecución vinculada </knowledge-base/research/linked-device-execution-analysis>`, §9 y §10
     - Cubierto; Q13 resuelta en parte
   * - BK
     - Workflow y Attempt
     - :doc:`modelo conceptual </analysis/domain-model>`, §11; :doc:`capacidades </analysis/capabilities>`, §15.1
     - Cubierto (siguen descartados)
   * - BL
     - Q9–Q18
     - :doc:`modelo conceptual </analysis/domain-model>`, §9.1 y §9.2
     - Cubierto; preparadas, no resueltas salvo Q11 y Q13 en parte
   * - BM
     - D141-01 a D141-09
     - §15.1 de este plan
     - Cubierto; preparadas, pendientes del Responsable
   * - BN
     - Licencias
     - :doc:`inventario </knowledge-base/research/reference-inventory>`; cada investigación, apartado de licencias
     - Cubierto
   * - BO
     - Seguridad
     - :doc:`ejecución vinculada </knowledge-base/research/linked-device-execution-analysis>`, §7 y §11; :doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §12.6
     - Cubierto
   * - BP
     - Coordinación
     - RUN-1.4.2, coordinación e incidencias
     - Cubierto
   * - BQ
     - Eficacia de medidas preventivas
     - RUN-1.4.2; matriz, I141-124b
     - Pendiente del cierre
   * - BR
     - Documentación
     - Índice de la base de conocimiento; matriz de disposición documental
     - Cubierto
   * - BS
     - Trazabilidad
     - :doc:`trazabilidad </requirements/traceability>`, §13
     - Cubierto
   * - BT
     - Auditoría
     - RUN-1.4.2, campo «Auditoría independiente»
     - Pendiente del cierre
   * - BU
     - Verificación
     - RUN-1.4.2, campo «Examinada, publicada, resultado»
     - Pendiente del cierre
   * - BV
     - Integración y publicación
     - RUN-1.4.2, campo «Examinada, publicada, resultado»
     - Pendiente del cierre
   * - BW
     - Frontera de continuidad
     - §15.2 a §15.4 de este plan
     - Cubierto

.. _project-management-continuity-plan-15-6-poblaciones-vigentes:

15.6 Poblaciones vigentes frente a los antecedentes (1.4.2, §8)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Reconstruidas desde sus autoridades al cerrar la 1.4.2. Una referencia no es un repositorio, un repositorio no es una revisión, una investigación no es un documento, un hallazgo no es un requisito, un candidato no está aprobado y un modelo ejecutado no está cualificado. Los commits, las fusiones y los archivos de la ejecución están en el registro de ejecuciones, RUN-1.4.2.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Población
     - Antecedente (1.4.1)
     - Vigente
     - Lectura
   * - Referencias registradas
     - 87
     - 121
     - 34 nuevas: 26 corpus registrados por su licencia, 5 repositorios adquiridos y 3 identificadas sin copia (:doc:`inventario </knowledge-base/research/reference-inventory>`)
   * - Repositorios registrados
     - 73
     - 80
     - Inventario
   * - Revisiones Git registradas
     - 76
     - 85
     - Commits de código; además, 49 revisiones de Hugging Face y 3 versiones sin Git
   * - Productos de investigación
     - 65
     - 72
     - Inventario
   * - Aplicaciones de IA investigadas
     - 22
     - 22
     - OGAM y SmolChat ya estaban entre las 22; la 1.4.2 las investiga en profundidad sin añadir aplicaciones
   * - Familias de modelos
     - 11
     - 11
     - Tabla del §3 de la :doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>` sin cambios; Moonshine, Zipformer y Parakeet se investigan y ejecutan en :doc:`voz </knowledge-base/research/speech-processing-analysis>`, §10 y §11, sin ampliar esa tabla
   * - Runtimes investigados
     - 11
     - 11
     - Misma tabla; sherpa-onnx y el runtime de Moonshine se usan en la campaña de voz sin registrarse como runtimes nuevos de la tabla
   * - Candidatos funcionales evaluados
     - 56
     - 56
     - Disposiciones sin cambio (29 / 19 / 3 / 5) y siete clases de cobertura (:doc:`trazabilidad </requirements/traceability>`, §13)
   * - Necesidades
     - 13
     - 13
     - Sin cambios
   * - Conceptos con contrato
     - 28
     - 28
     - 20 cualificados y 8 candidatos; ningún cambio de estado
   * - Relaciones conceptuales
     - 39
     - 39
     - Sin cambios
   * - Cardinalidades pendientes
     - 10
     - 10
     - Sin cambios
   * - Invariantes
     - 16
     - 16
     - Sin cambios
   * - Modelos de estados
     - 4
     - 4
     - Sin cambios
   * - Preguntas abiertas del dominio
     - 17
     - 18
     - Q18 nueva (revisiones de segmentos frente a BR-55); Q11 y Q13 resueltas solo en parte
   * - Obligaciones acumuladas
     - 982
     - 1086
     - 104 de la 1.4.2 (:doc:`matriz de cumplimiento </project-management/compliance-matrix>`)
   * - Obligaciones de la 1.4.1
     - 136
     - 136
     - 124 ``SATISFIED``, 9 ``NOT_VERIFIED``, 2 ``PARTIAL`` y 1 ``NONCOMPLIANT`` tras asentar la publicación de la 1.4.1

.. _project-management-continuity-plan-16-continuidad-tras-la-1-4-3:

16. Continuidad tras la 1.4.3
-----------------------------

La 1.4.3 preserva conocimiento, reconcilia la metodología y el dominio con independencia tecnológica y revalida la solución existente; no implementa funcionalidad ni inicia la 1.5.0. Los §13 a §15 se conservan como registro de sus ejecuciones y este apartado no los reescribe.

.. _project-management-continuity-plan-16-1-reconciliacion-de-d141:

16.1 Reconciliación de las decisiones D141 (1.4.3, §186 a §190 y §173)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Cada decisión D141-01 a D141-09 se reconcilia con su orientación del §187 de la instrucción, partiendo de su preparación en el :ref:`§15.1 <project-management-continuity-plan-15-1-preparacion-de-las-decisiones-del-responsable>`, que no se repite. **Reconciliar no es aprobar** (§186): ninguna decisión se aprueba, ni en bloque ni por separado; todas siguen pendientes del Responsable y ninguna autoridad cambia de estado por este apartado.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Decisión
     - Orientación (§187)
     - Reconciliación en la 1.4.3
     - Cambio frente al §15.1
     - Estado
   * - D141-01 Consumo multilingüe
     - Reconciliar el consumo multilingüe con escenarios y visión
     - La visión incluye la reproducción entre las capacidades **candidatas** de su dirección (visión, §8) y NEED-13 está declarada; el escenario «consumir contenido en diferentes idiomas» (§159; modelo conceptual, §12.7) lo atiende el alcance B o C. El §184 separa tres cosas que el alcance C no debe confundir: **construir un reproductor propio**, **integrar una biblioteca de reproducción** existente y **delegar en un reproductor externo**; ninguna autoridad obliga a la primera
     - Precisa que «reproducción integrada» (C) no implica construir un reproductor; la recomendación (iii) del §15.1 se conserva como preparación
     - Pendiente
   * - D141-02 Subtítulos
     - Evaluar los subtítulos como comportamiento requerido
     - Generar subtítulos es comportamiento requerido: el objetivo y el flujo básico de UC-36 están aceptados (2.7.0) y NEED-13 pide elegir subtítulos. Lo que sigue abierto es la **forma de entrega** (seleccionables, permanentes, bilingües) y el significado de UC-36 A6 (propuesto)
     - Separa lo ya requerido (producir subtítulos) de la preferencia pendiente
     - Pendiente
   * - D141-03 Preservación del original
     - Preservar el principio de conservación; diferir mecanismos
     - El principio está vigente (BR-52, BR-53 con D-22; visión, principio 3). La pregunta del §15.1 se formulaba con una opción de una herramienta (``--embed-subs``), contra el §185. **Pregunta reformulada sin mecanismo:** (a) ¿se admite, solo como petición explícita conforme a BR-53, una operación que reemplaza en su ubicación un resultado reclamado y descarta información del original (por ejemplo, pistas existentes), o toda composición es siempre un resultado nuevo?; (b) ¿se prefiere la asociación externa o un derivado compuesto que no copia el original, con la copia autocontenida a elección del Usuario? El postprocesador concreto queda para el diseño
     - Reformula la pregunta exacta; las alternativas y la recomendación del §15.1 se conservan
     - Pendiente
   * - D141-04 Motor único
     - Revalidar núcleo, contratos y modalidades de realización
     - ADR-0032 (aceptada) decide núcleo funcional, contratos y modelo de información; la interpretación (i) del §15.1 deja runtime, biblioteca, *binding*, *backend*, destino de ejecución y artefacto por plataforma. Las modalidades de procesamiento del §173 (mismo dispositivo, otro dispositivo autorizado, servidor, resultados existentes) son valores del destino de ejecución o del origen de la procedencia (modelo conceptual, §2.14), no motores
     - Añade las modalidades del §173 como dimensión de la realización, sin cambiar la interpretación
     - Pendiente
   * - D141-05 Clonación de voz
     - Reconsiderar el alcance y el fundamento de las exclusiones de voz
     - Distinciones del §188 en la tabla siguiente. La exclusión vigente es de la **clonación** (visión: «fuera del dominio»); la generación con voces predefinidas o diseñadas no la contradice (reglas, §7.4). Ni se aprueba una exclusión global por coherencia con la decisión histórica, ni se incorpora la clonación al alcance
     - Sustituye la recomendación «mantener la exclusión completa» del §15.1 por una pregunta separada por categoría; ninguna categoría se decide aquí
     - Pendiente (decisión preservada)
   * - D141-06 Licencias de modelos
     - Reconciliar licencias, revisión y condiciones de utilización
     - La licencia es atributo de un modelo en una revisión (UC-39, paso 6; modelo conceptual, §4.18) y una dimensión de la unidad de cualificación (D141-07); la de los corpus, de R-58. Las condiciones de utilización se deciden por fase (investigación, experimentación, cualificación, uso por el producto, distribución), como en el §15.1
     - Coincide; enlaza la licencia con la unidad de cualificación y con los corpus
     - Pendiente
   * - D141-07 Corpus y cualificación
     - Desarrollar criterios de cualificación sin aprobar modelos
     - Grados del §189 en la tabla siguiente. Aprobar un procedimiento de cualificación no convierte ningún modelo en cualificado; el veredicto es de la combinación de modelo, revisión, configuración, runtime, entorno, actividad y criterios
     - Añade «instalado» y «verificado» a los cuatro conceptos de la investigación de cualificación
     - Pendiente; ningún modelo cualificado
   * - D141-08 Modelo conceptual
     - Continuar la resolución fundamentada de las preguntas del dominio
     - La población pasa de Q9 a Q18 a **Q9 a Q19** (Q19 nueva, :ref:`modelo conceptual, §12.8 <analysis-domain-model-128-revision-de-un-segmento>`). Q9, Q11 y Q13 quedan **restringidas** por la instrucción (§162, §164 y §173) sin responderse (:ref:`§12.10 <analysis-domain-model-1210-preguntas-q1-a-q19>`)
     - Amplía la población; el §14.2 seguía diciendo «Q9 a Q17»
     - Pendiente
   * - D141-09 Opal
     - Mantener sin verificar lo que no pueda demostrarse
     - La correspondencia de ``opal-mediaplayer`` con la referencia «Opal» sigue ``UNVERIFIED``; su identidad está inspeccionada y su licencia, declarada (§15.1)
     - Coincide
     - Pendiente de respuesta

**D141-05 — Distinciones del §188.** Estado de cada categoría en las autoridades vigentes (Inspeccionado) y lo que queda para el Responsable. Ninguna fila es una decisión.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Categoría
     - Qué es
     - Estado vigente
     - ¿Afectada por la exclusión vigente?
     - Lo que queda para el Responsable
   * - Generación de voz
     - Producir habla a partir de un texto con una voz
     - UC-37: objetivo y flujo básico aceptados
     - No
     - Nada sobre el alcance
   * - Voces predefinidas
     - Voces sintéticas que ofrece un motor, sin identidad de una persona concreta
     - Admitidas por UC-37; reglas, §7.4
     - No
     - Nada sobre el alcance; licencias (D141-06)
   * - Diseño de voz
     - Voz definida por atributos, sin grabación de referencia
     - UC-43 (candidato), DC-24 (candidato)
     - No (UC-43 se declara «sin clonación»)
     - Aceptar o no UC-43
   * - Transformación de voz
     - Cambiar el timbre de una grabación existente hacia otra voz
     - Sin caso de uso ni regla
     - Depende del destino: hacia una voz predefinida o diseñada no reproduce la identidad de nadie (inferencia); hacia la voz de una persona real equivale a clonarla
     - Si existe la necesidad y con qué destino
   * - Clonación
     - Reproducir la identidad vocal de una persona a partir de una referencia (*Voice Reference*, descartado por la exclusión)
     - Visión: «fuera del dominio» (``7dc9842``); UC-37 y UC-43 lo repiten
     - Sí
     - Si se revisa, por separado para la voz propia y para la de terceros
   * - Voz propia del Usuario
     - Clonación de la voz de quien usa el producto
     - Excluida (es clonación). La «voz propia verificada» de VoiceBlueprintPro se obtiene clonando (§15.1)
     - Sí
     - Si se admite, con verificación de identidad, consentimiento y revocación
   * - Voz de terceros
     - Clonación de la voz de otra persona, incluido el hablante original
     - Excluida
     - Sí
     - Si se admite, con referencia autorizada y consentimiento de base declarada; la clonación sin consentimiento (patrón de VoiceBlueprintPro) es incompatible con cualquier alternativa preparada
   * - Consentimiento
     - Autorización registrada, con base y revocable, de la persona cuya voz se usa
     - Sin regla en ehangor; evidencia en VoiceBlueprintPro, §7.2
     - Condición, no categoría
     - Exigible a cualquier revisión de la exclusión
   * - Derechos
     - Derechos de la persona sobre su voz y de los titulares sobre el contenido
     - Sin regla; BR-12 trata los controles de los sitios, no la voz
     - Condición
     - Interpretación jurídica (no la hace esta reconciliación)
   * - Restricciones de utilización
     - Licencias de los modelos de clonación (p. ej., pesos CC-BY-NC y prohibición declarada de clonación no autorizada en OmniVoice, §15.1)
     - D141-06; R-37
     - Condición
     - Por modelo y revisión

**Pregunta exacta reconciliada:** para cada una de la transformación de voz, la clonación de la voz propia y la clonación de voces de terceros, ¿se mantiene fuera del dominio o se revisa la exclusión con consentimiento, derechos y licencias como condiciones? La generación, las voces predefinidas y el diseño de voz no necesitan esta decisión.

**D141-07 — Grados del §189.** No son estados del modelo de inferencia (modelo conceptual, §12.9): son afirmaciones sobre una combinación identificada, cada una con su evidencia mínima.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Grado
     - Qué afirma
     - Evidencia mínima
     - Qué no afirma
     - Autoridad
   * - Compatible
     - El runtime declara o comprueba que admite el formato, la arquitectura y el *backend* en esa plataforma
     - Documentación, metadatos, versión del runtime
     - Que cargue ni que su salida sea correcta
     - :doc:`Cualificación </knowledge-base/research/inference-qualification-analysis>`, §6
   * - Instalado
     - Los archivos del modelo están en el equipo y registrados con su licencia
     - Registro de UC-39 (pasos 3 y 6, flujo básico aceptado)
     - Que estén íntegros ni completos
     - UC-39; modelo conceptual, §4.18
   * - Verificado
     - Cada archivo obligatorio coincide por SHA-256 con una revisión fijada y el conjunto está completo
     - Resumen de cada miembro obligatorio
     - Que el modelo se ejecute; homónimo de «resultado verificado» (BR-38), que es otro objeto
     - R-53
   * - Ejecutable
     - La combinación cargó y produjo salida sin error con la configuración fijada en el equipo identificado
     - Resultado experimental con código de salida, tiempos y recursos (``EXECUTABLE_NOT_QUALIFIED`` como veredicto)
     - Que la salida sea suficiente; un código 0 no prueba una transcripción completa (R-45)
     - Cualificación, §6 y §10
   * - Cualificado
     - La combinación satisface criterios de aceptación aprobados para la actividad sobre un corpus, con repeticiones
     - Resultado contra criterios aprobados, recalculable desde la evidencia
     - Que sea la mejor ni que se recomiende
     - Cualificación, §6, §22; SUP-P10 (propuesto)
   * - Recomendado
     - Entre las combinaciones cualificadas para una actividad y un equipo, una se propone por omisión
     - Cualificación más un criterio de preferencia declarado
     - Que las demás no estén cualificadas
     - Cualificación, §6

**Traducción técnica (§190).** Se preserva la **ausencia de evidencia suficiente** para cualificar la traducción técnica inglés–español: no hay experimento de traducción en el proyecto (§15.2) ni corpus con licencia verificada que reúna conferencia técnica en inglés, referencia profesional en español y tiempos (R-58; cualificación, §18). Los criterios del §190 —fidelidad semántica, integridad, significante y significado, terminología técnica, consistencia, omisiones, adiciones, conservación del contexto, *spanglish* innecesario y diferencia entre traducción escrita y adaptación oral— ya tienen definición operativa y forma de detección, sin umbrales, en la :ref:`investigación de cualificación, §20 <knowledge-base-research-inference-qualification-analysis-20-calidad-de-traduccion-110>` (``ALREADY_COVERED`` como criterios; ``UNVERIFIED`` como evidencia). La diferencia entre traducción escrita y adaptación oral es además conceptual: resultados distintos que coexisten (IN-15; Q10; R-47). No se selecciona ningún modelo ni se inventan corpus o licencias.

**Procesamiento local y servidor (§173).** Se registra expresamente:

- Las expresiones **«doblaje solo en servidor»** y **«local donde sea viable, servidor para tareas pesadas»** **no son decisiones aprobadas ni restricciones permanentes del producto**. Ninguna autoridad de ``doc/`` las contiene (comprobado por búsqueda); D-28 y el :ref:`modelo de negocio, §4 <business-business-model-and-case>` dicen que no se deduce que todas las funciones de IA necesiten servicios externos.
- Se mantienen como **alternativas**, sin elegir ni ordenar: (1) procesamiento en el mismo dispositivo; (2) procesamiento en otro dispositivo autorizado; (3) procesamiento mediante servidor; (4) utilización de resultados existentes (importados u obtenidos). En el dominio, (1) a (3) son valores candidatos del destino de ejecución (DC-28) y (4) no es una ejecución sino un origen de la procedencia (modelo conceptual, §2.14).
- Ninguna modalidad se vuelve obligatoria a partir de las limitaciones de los modelos y dispositivos disponibles hoy (todas las unidades medidas son ``EXECUTABLE_NOT_QUALIFIED``; nada se ejecutó en Android, iOS ni Windows nativo, §15.2).
- **D-28** (inferencia y costes de la IA, :ref:`análisis, §17.9 <requirements-requirements-analysis-17-consolidacion-270>`), **Q13** (modelo conceptual, §9.1 y §12.10) y las decisiones relacionadas (D-17, Q15) **siguen bajo evaluación** conforme a sus autoridades.

**Actividades condicionadas (sin cambio):** las del §15.1. La reconciliación semántica de UC-33 a UC-40 en la 1.5.0 sigue condicionada a D141-01, D141-05, D141-07 y D141-08, ahora con Q19 dentro de D141-08. Q20 y Q21, añadidas después al modelo conceptual por ``cross-authority-reconciliation``, no se asignan aquí a D141-08 aunque se relacionan con ella: Q20 trata de la procedencia de los resultados derivados cuando se elimina su contenido de origen y Q21 remite a Q17, que ya forma parte de D141-08. Si se incorporan a D141-08 lo decide el Responsable.

**ADR-0032 y el procesamiento mediante servidor:** ADR-0032 (aceptada), decisión 7, dice «No se construye un servidor»; se formuló para la ejecución del motor y su texto no delimita si alcanza al procesamiento. La tensión con la alternativa del procesamiento mediante servidor (instrucción 1.4.3, §112 y §173; D-28) queda registrada como decisión reservada R-A5 (:ref:`auditoría de revalidación de los ADR <architecture-decisions-index-revalidation-audit>`), sin aprobar ni excluir ninguna modalidad.

.. _project-management-continuity-plan-16-2-cobertura-de-los-grupos:

16.2 Cobertura de los grupos de trabajo (1.4.3, §191)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Control de cobertura de los grupos A a BG del §191. Son responsabilidades, no agentes, documentos ni tareas, y esta tabla no es una segunda autoridad de planificación (§191): cada grupo remite a la autoridad que lo trata, comprobada leyéndola en ``3ccdddd`` (la versión anterior de esta tabla se comprobó en ``37adc62``). **La población es de 59 grupos** (A a Z, AA a AZ y BA a BG; siete bloques de 7, 10, 9, 10, 9, 8 y 6 filas), no de 75: la cifra de 75 es la de los grupos de la 1.4.2 (§15.5). Estados: **Cubierto** (el resultado está en la autoridad citada; «con restricción», «regla» o «decisiones pendientes» precisan su alcance), **Parcial** (una parte está integrada y el resto tiene actividad prevista), **Pendiente** (sin resultado integrado; se indica la actividad prevista) y **Fuera de alcance** (ninguno). Solo queda pendiente lo que depende de la publicación, con la indicación «se completa en el commit de evidencia de cierre».

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Grupo
     - Responsabilidad
     - Estado
     - Actividad de ``.agents/workspace/``
     - Autoridad del resultado (comprobada)
   * - A
     - Recuperación de configuración
     - Cubierto
     - coordinación (``c882fdf``)
     - Registro de ejecuciones, RUN-1.4.3, «Configuración inicial» (``develop`` = ``origin/develop`` = ``5d15513``, árbol, *stash*, *worktrees*, hooks, temporales); cifras de cierre de la 1.4.2 (§11) contrastadas en RUN-1.4.2 (71 commits, 35 archivos)
   * - B
     - Reconciliación focalizada de obligaciones
     - Cubierto
     - coordinación (``c882fdf``); ``obligations-reconciliation`` (``8c911f8``)
     - Matriz de cumplimiento: obligaciones de cierre de la 1.4.2 contrastadas una a una (``c882fdf``); I141-07 e I141-46 siguen ``PARTIAL`` e I141-124b ``NONCOMPLIANT`` tras contrastarlas (``obligations-reconciliation/findings/progress.md``); 133 obligaciones I143 registradas con evidencia de ``37adc62``. La actualización de las filas I143 que dependen del cierre se completa en el commit de evidencia de cierre
   * - C
     - Inventario de artefactos propios
     - Cubierto
     - ``knowledge-recovery``; ``knowledge-recovery-second-pass`` (``4c7d65c``); ``preservation-corrections``
     - ``.agents/workspace/recovery-inventory/inventory.tsv``: 1230 filas, ninguna ``DEFERRED`` (las 84 de ``37adc62`` resueltas archivo por archivo); miembros de las filas de grupo y elementos sueltos de ``/tmp`` inventariados (AP-05, AP-09 corregidos); coordinación de agentes, §19.8
   * - D
     - Recuperación de hallazgos
     - Parcial
     - ``knowledge-recovery``; ``knowledge-recovery-second-pass``
     - Todo archivo de hallazgos conservado tiene disposición; los hallazgos **dentro** de cada archivo no la tienen individualmente (``recovery-inventory/README.md``, §20, «Completitud semántica: parcial»; matriz, I143-19 ``PARTIAL``). No depende de la publicación: queda para una instrucción posterior
   * - E
     - Preservación experimental
     - Cubierto
     - ``knowledge-recovery``
     - Seis carpetas de experimento en ``.agents/workspace/``; los 23 medios propios con SHA-256 registrado se localizaron y coinciden (``verification.json``); las investigaciones citan la copia conservada junto a la ruta de ``/tmp`` (``cross-authority-reconciliation``, KR-4)
   * - F
     - Evaluación de reproducibilidad
     - Cubierto con restricción
     - ``knowledge-recovery``
     - ``recovery-inventory/verification.json``: siete evidencias con reproducción (cinco idénticas, una coherente sin igualdad de bytes, una parcial). Restricción: ninguna repite la inferencia de modelos
   * - G
     - Reconciliación de conocimiento y evidencia
     - Cubierto con restricción
     - ``knowledge-recovery``; ``cross-authority-reconciliation``; ``preservation-corrections``
     - Evaluación de ausencia de pérdida por las diez dimensiones del §20, sin veredicto absoluto (``recovery-inventory/README.md``; matriz, I143-20 ``SATISFIED``); citas de ``/tmp`` en ``doc/`` con su copia conservada al lado (KR-4; AP-06). Restricción: la dimensión «Independencia» depende de la publicación y se completa en el commit de evidencia de cierre
   * - H
     - Establecimiento de ``.agents/``
     - Cubierto
     - coordinación (``b76c634``); ``agent-roles-and-skills``
     - ``.agents/README.md``; :ref:`coordinación de agentes, §10 <project-management-agent-coordination-10-enfoque-de-desarrollo>` y §19.1
   * - I
     - Persistent Agent Workspace
     - Cubierto
     - ``agent-roles-and-skills``; ``knowledge-recovery``
     - Coordinación de agentes, §19 (estructura, responsabilidades, frente a ``doc/``, identidad, ciclo de vida); índice ``.agents/workspace/README.md``
   * - J
     - Política de persistencia
     - Cubierto
     - ``agent-roles-and-skills``
     - Coordinación de agentes, §7 y §19.6; ``.agents/context/common.md`` §6; Skill ``findings-preservation``
   * - K
     - Manifiestos y procedencia
     - Cubierto
     - ``agent-roles-and-skills``; ``workspace-integrity`` (``00f213b``); coordinación (``adff5b0``, ``356cb9b``)
     - Coordinación de agentes, §19.5; ``tools/governance/check_agent_workspace.py`` (38 pruebas) dentro del gate ``requirements``. Medido en ``3ccdddd``: 45 de 45 carpetas lo pasan con ``--git`` (§16.3); en ``37adc62`` no pasaba ninguna de 33
   * - L
     - Context Engineering
     - Cubierto
     - ``agent-roles-and-skills``
     - Coordinación de agentes, §11 y §12 (capas, carga progresiva); ``.agents/context/common.md``
   * - M
     - Handoff y checkpoints
     - Cubierto
     - ``agent-roles-and-skills``
     - Coordinación de agentes, §13; Skill ``handoff``
   * - N
     - Agent Roles
     - Cubierto
     - ``agent-roles-and-skills``
     - Coordinación de agentes, §16; 14 contratos en ``.agents/roles/``
   * - O
     - Skills
     - Cubierto
     - ``agent-roles-and-skills``
     - Coordinación de agentes, §17; 9 Skills en ``.agents/skills/``
   * - P
     - Contratos de asignación
     - Cubierto
     - ``agent-roles-and-skills``
     - Coordinación de agentes, §18; ``.agents/context/assignment-template.md``
   * - Q
     - Identidades y autoridades
     - Cubierto
     - ``agent-roles-and-skills``
     - Coordinación de agentes, §18 (identidades, §77; autoridad y permisos, §78); plantilla de asignación, tabla de identidades
   * - R
     - Evaluación diferencial de Thyrox
     - Cubierto
     - ``thyrox-evaluation``
     - Análisis de Thyrox, §17.1 a §17.4 y §17.8
   * - S
     - Evaluación de Workbench
     - Cubierto
     - ``thyrox-evaluation``
     - Análisis de Thyrox, §17.5 (evaluación del workbench y adaptación a ``.agents/workspace/``)
   * - T
     - Reutilización y adaptación autorizada
     - Cubierto
     - ``thyrox-evaluation``; ``cross-authority-reconciliation``
     - Análisis de Thyrox, §17.3, §17.6 y §17.7 (autorización por elemento, §50); coordinación de agentes, §19.9; ficha de Thyrox del inventario de referencias corregida (TX-P5, TX-P6)
   * - U
     - Ejecución concurrente
     - Cubierto (regla)
     - ``agent-roles-and-skills``
     - Coordinación de agentes, §20 (descomposición, §80) y §3; aplicación auditada en BE
   * - V
     - Aislamiento de escritura
     - Cubierto (regla)
     - ``agent-roles-and-skills``
     - Coordinación de agentes, §5, §6 y §20 (§82). Aplicación auditada: AC-01 (autoridades transversales con más de un responsable) y AC-02 (``write_scope`` que se contienen)
   * - W
     - Recuperación de agentes
     - Cubierto (regla)
     - ``agent-roles-and-skills``
     - Coordinación de agentes, §7 y §20 (§85); Skill ``handoff``
   * - X
     - Ejecución no bloqueante
     - Cubierto (regla)
     - ``agent-roles-and-skills``
     - Coordinación de agentes, §7 y §20 (§83); campo ``dependencies`` de la asignación
   * - Y
     - Integración consistente
     - Cubierto con restricción
     - coordinación; ``integration-consistency``
     - Coordinación de agentes, §5 (fusión con ``--no-commit``, filas, índices y vista en el mismo commit); Skill ``consistent-integration``; guiones de integración conservados en ``integration-consistency/scripts/``. Restricción: dos fusiones (``2d0082b``, ``065758e``) se crearon con enlaces rotos (I143-88)
   * - Z
     - Cualificación de I141-124b
     - Parcial
     - ``integration-consistency`` (``8a9befc``, ``f9362da``)
     - ``.agents/workspace/integration-consistency/``: sonda sintética con tres tipos de defecto que falla solo en su columna; poblaciones del §87 comprobadas; en la 1.4.3 la vista cambia en 25 commits (22 en la línea) y 11 de 13 regeneraciones auditadas no correspondían a un cambio de disposición (AC-08). I141-124b sigue ``NONCOMPLIANT`` y la reincidencia I143-88 está abierta (§16.4). El resultado sobre la línea completa de la 1.4.3 se completa en el commit de evidencia de cierre
   * - AA
     - Revalidación de ADR-0022
     - Cubierto
     - ``methodological-reconciliation``
     - ADR-0041 (orientación aceptada; criterios de aprobación propuestos) y nota en ADR-0022; :doc:`caso de desarrollo </engineering/development-case>`, §0 y §6
   * - AB
     - Revalidación de RUP
     - Cubierto con restricción
     - ``methodological-reconciliation``
     - Caso de desarrollo, §1.1 (fases, disciplinas e iteraciones). Restricción: RUP sin texto fuente en el entorno; adaptación declarada
   * - AC
     - Reconciliación de GRAPPLE
     - Cubierto
     - ``methodological-reconciliation``
     - GRAPPLE, §2.1; integración de marcos, §17.3
   * - AD
     - Aplicación integral de UML
     - Cubierto
     - ``methodological-reconciliation``
     - Integración de marcos, §17.3 a §17.5 (24 horas, comprobación visual de figuras, producto requerido frente a implementación)
   * - AE
     - Adaptación de BABOK
     - Cubierto
     - ``methodological-reconciliation``; ``stakeholder-reconciliation``
     - Integración de marcos, §17.2; interesados y necesidades, §2.3
   * - AF
     - Adaptación de PMBOK 8
     - Cubierto
     - ``methodological-reconciliation``
     - Integración de marcos, §17.2 (PMBOK 8, 1.1, 4.2 y 4.3)
   * - AG
     - Stakeholders, actores y agentes
     - Cubierto
     - ``stakeholder-reconciliation``; ``cross-authority-reconciliation``
     - Interesados y necesidades, §2.1 a §2.3 y §4.1; :doc:`actores </analysis/actors>`, §3.1; coordinación de agentes, §15 (corregida, AR-P-04)
   * - AH
     - Niveles de abstracción
     - Cubierto
     - ``methodological-reconciliation``
     - Modelo de productos de trabajo, §28.1 y §28.2
   * - AI
     - Independencia entre problema y solución
     - Cubierto
     - ``methodological-reconciliation``; ``domain-and-requirements-independence``
     - Modelo de productos de trabajo, §28; modelo conceptual, §12.3; clasificación de requisitos, §6
   * - AJ
     - Madurez diferenciada por capacidad
     - Cubierto
     - ``methodological-reconciliation``
     - Caso de desarrollo, §1.2; modelo de productos de trabajo, §28.3
   * - AK
     - Identidad semántica documental
     - Cubierto
     - ``semantic-document-identity``
     - Gestión de la configuración, regla N5 (sin ordinales de lectura)
   * - AL
     - Renombrado de documentos
     - Cubierto
     - ``semantic-document-identity``; ``architecture-revalidation``
     - Cuatro documentos de ``doc/architecture/`` renombrados (``d3ba212``) con títulos semánticos y tabla de equivalencias en ``doc/architecture/index.rst``
   * - AM
     - Diagramas y referencias
     - Cubierto
     - ``semantic-document-identity``
     - 13 fuentes PlantUML y 13 SVG renombrados; referencias en ``semantic-document-identity/findings/updated-references.tsv``
   * - AN
     - Vocabulario de diseño
     - Cubierto
     - ``semantic-document-identity``
     - Vocabulario de diseño, §1 (delimitación de los términos de la realización, §140)
   * - AO
     - Clasificación AS-IS y futura
     - Cubierto
     - ``architecture-revalidation``; ``semantic-document-identity``
     - Clasificación de la arquitectura, §5; arquitectura objetivo reclasificada (§141)
   * - AP
     - Auditoría individual de ADR
     - Cubierto
     - ``architecture-revalidation``
     - Índice de decisiones, «Auditoría de revalidación»: 41 de 41 ADR con disposición; decisiones reservadas R-A1 a R-A4
   * - AQ
     - Revalidación de implementación
     - Cubierto
     - ``architecture-revalidation``
     - Inventario de mecanismos, §16.1 (13 mecanismos evaluados desde el código)
   * - AR
     - Evaluación de pruebas y contratos
     - Cubierto
     - ``architecture-revalidation``
     - Inventario de mecanismos, §16.2 (seis grupos de pruebas con el contrato que demuestran; ninguna eliminada)
   * - AS
     - Restricciones de distribución
     - Cubierto
     - ``architecture-revalidation``
     - Organización multiplataforma, §17.1 a §17.5 (cláusula 5.2.3 de Apple con fecha de consulta; yt-dlp e iOS; FFmpeg por papel)
   * - AT
     - Procesos del usuario
     - Cubierto
     - ``stakeholder-reconciliation``; ``domain-and-requirements-independence``
     - Procesos, §1.2 y §5.1 a §5.3; modelo conceptual, §12.7
   * - AU
     - Conceptos y relaciones
     - Cubierto
     - ``domain-and-requirements-independence``
     - Modelo conceptual, §12.1 a §12.6 (28 conceptos, 39 relaciones; ninguno nuevo)
   * - AV
     - Cardinalidades e invariantes
     - Cubierto
     - ``domain-and-requirements-independence``
     - Modelo conceptual, §12.1 y §12.11 (16 invariantes; 10 cardinalidades siguen pendientes; T-03 propone redactar IN-04 sin mecanismo)
   * - AW
     - Productos de información
     - Cubierto
     - ``domain-and-requirements-independence``
     - Modelo conceptual, §12.6 (productos de información e importación)
   * - AX
     - Requisitos condicionados por tecnología
     - Cubierto
     - ``domain-and-requirements-independence``
     - Clasificación de requisitos, §6 (80 entradas, 149 identificadores; transiciones propuestas, no aplicadas); trazabilidad, §14.1
   * - AY
     - Decisiones D141 y preguntas del dominio
     - Cubierto (decisiones pendientes)
     - ``domain-and-requirements-independence``; ``cross-authority-reconciliation``
     - §16.1 de este plan; modelo conceptual, §9 y §12.10 (Q1 a Q21). Ninguna decisión aprobada
   * - AZ
     - Aprovechamiento de resultados de 1.4.2
     - Cubierto
     - ``domain-and-requirements-independence``
     - Trazabilidad, §14.2 (§175 a §185); organización multiplataforma, §17.5
   * - BA
     - Preparación de reconciliación semántica
     - Cubierto
     - ``domain-and-requirements-independence``; ``continuity-and-metrics``; ``semantic-corrections``
     - Trazabilidad, §14.3 (Q1 a Q21 tras AS-04); §16.5 de este plan
   * - BB
     - Auditoría técnica independiente
     - Cubierto
     - auditoría técnica (``8dd4824``); ``workspace-integrity``; coordinación (``adff5b0``, ``f9362da``)
     - ``independent-audit/findings/audit-technical-97b50c5.md`` (AT-01 a AT-08); disposiciones en ``workspace-integrity/findings/workspace-integrity.md`` (AT-01 a AT-03, AT-07, AT-08); AT-04 por los manifiestos de ``adff5b0``, AT-05 como I143-88 y AT-06 por el verificador sucesor de ``f9362da``
   * - BC
     - Auditoría semántica independiente
     - Cubierto
     - auditoría semántica (``8dd4824``); ``semantic-corrections`` (``defb14d``, ``1c4c8b3``)
     - ``independent-audit/findings/audit-semantic-97b50c5.md`` (AS-01 a AS-09); ``semantic-corrections/findings/corrections.md``: 8 ``CORRECTED`` y AS-02 ``PARTIALLY_CORRECTED`` (decisión reservada R-A5)
   * - BD
     - Auditoría de preservación y recuperación
     - Cubierto
     - auditoría de preservación (``defb14d``); ``clean-configuration-recovery`` (``7d44959``); ``preservation-corrections`` (``3ccdddd``)
     - ``independent-audit/findings/audit-preservation-97b50c5.md`` (AP-01 a AP-11); ``preservation-corrections/findings/dispositions.md``: AP-10 ``NOT_CORRECTED`` por decisión reservada (§16.4) y AP-06 ``PARTIALLY_CORRECTED`` con PC-1 a PC-3 aplicadas en la fusión; recuperación desde un clon limpio de ``97b50c5``: 10 de 11 elementos documentales, siete gates, una reproducción exacta y una parcial, sin dependencia de Thyrox, referencias ni ``/tmp`` (``clean-configuration-recovery/README.md``)
   * - BE
     - Verificación de coordinación
     - Cubierto con restricción
     - auditoría de coordinación (``8dd4824``); coordinación (``600505e``, ``f9362da``); ``workspace-integrity``
     - ``independent-audit/findings/audit-coordination-97b50c5.md`` (AC-01 a AC-13); RUN-1.4.3, «Coordinación» e «Incidencias» (INC1 a INC5). Restricción: no hay una tabla de disposición de los AC; tienen disposición localizada AC-03, AC-07 y AC-12 (``workspace-integrity``), AC-01, AC-05, AC-06 y AC-09 (RUN-1.4.3), AC-08, AC-10 y AC-11 (``integration-consistency/README.md``); no se localizó la de AC-02, AC-04 y AC-13 (§16.3)
   * - BF
     - Integración y publicación
     - Parcial
     - coordinación
     - Integración en ``process/agent-development-reconciliation`` hasta ``3ccdddd`` (29 commits *first-parent*); ``develop`` = ``5d15513``. La publicación se completa en el commit de evidencia de cierre
   * - BG
     - Continuidad efectiva
     - Parcial
     - ``continuity-and-metrics``; cierre
     - §16.2 a §16.6 de este plan medidos en ``3ccdddd``; la frontera definitiva y la configuración publicada se completa en el commit de evidencia de cierre

**Recuento** (59 grupos, en ``3ccdddd``): Cubierto 55 (cinco con restricción: F, AB, G, Y y BE; cuatro como regla: U, V, W y X; uno con decisiones pendientes: AY), Parcial 4 (D, Z, BF y BG; D no depende de la publicación), Pendiente 0, Fuera de alcance 0. En ``37adc62`` eran 46, 9, 4 y 0. El porcentaje de grupos cubiertos no es una medida de la completitud de ehangor (§208).

.. _project-management-continuity-plan-16-3-metricas:

16.3 Métricas iniciales y de cierre (1.4.3, §207 a §209)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Configuraciones (§209).** *Inicial*: ``5d15513`` (publicación de la 1.4.2 e inicio de la 1.4.3; RUN-1.4.3). *Candidata intermedia*: ``37adc62`` (medición de la primera fase de esta actividad; se conserva, no se reescribe). *Integrada de cierre*: ``3ccdddd``, última fusión de ``process/agent-development-reconciliation`` antes del cierre. El commit publicado añadirá sobre ``3ccdddd`` solo la evidencia de cierre (y la respuesta de cierre, que no se versiona); las cifras de ``3ccdddd`` no son las de la configuración publicada en lo que ese commit cambie (commits, archivos, obligaciones de cierre). Ninguna cifra de una columna vale para otra configuración.

**Medio de reproducción.** ``.agents/workspace/continuity-and-metrics/scripts/measure-execution-metrics.py`` ejecuta, sobre cada commit, los verificadores **de ese commit**; cada métrica del resultado lleva su población y su orden (``results/metrics-5d15513.json``, ``results/metrics-37adc62.json`` y ``results/metrics-3ccdddd.json``; la columna «Clave» nombra el campo). ``5d15513`` y ``37adc62`` se midieron con la versión ``1271fa2`` (árbol de ``git archive`` indexado sin commits); ``3ccdddd``, con la versión ``9afeec4`` (*worktree* desprendido, que se elimina al terminar, y dos métricas nuevas: verificador del workspace y auditorías). Orden: ``python3 -I .agents/workspace/continuity-and-metrics/scripts/measure-execution-metrics.py --repo . --base 5d15513 --rev <sha> --python .venv/bin/python --output <salida.json> --scratch <temporal> --run-gates``. Las filas *Inspeccionado* se leen de la autoridad citada y no las recalcula el guion; las ``NOT_VERIFIED`` usan las clases de la :doc:`matriz de cumplimiento </project-management/compliance-matrix>` (§1).

**Lecturas que la tabla no permite (§208).** Los grupos cubiertos (§16.2) no son un porcentaje de completitud de ehangor; las actividades no son instancias de agentes; un experimento reproducido no es un modelo cualificado (ninguno lo está); los archivos modificados no son conocimiento preservado.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Categoría
     - Métrica y población (denominador)
     - ``5d15513``
     - ``37adc62``
     - ``3ccdddd`` (cierre)
     - Clave o fuente
   * - Configuración
     - Commits alcanzables desde la configuración
     - 445
     - 557
     - 638
     - ``configuration.commits_reachable``
   * - Configuración
     - Commits de la ejecución (``5d15513..<sha>``); fusiones; commits de la línea de integración (*first-parent*)
     - 0; 0; 0
     - 112; 9; 12
     - 193; 17; 29
     - ``configuration.commits_since_base``, ``merges_since_base``, ``first_parent_commits_since_base``
   * - Configuración
     - Archivos versionados en el árbol
     - 623
     - 907
     - 1485
     - ``configuration.tracked_files``
   * - Configuración
     - Rutas distintas desde ``5d15513`` (renombrados con ``-M``)
     - 0
     - 393: 284 añadidas, 78 modificadas, 31 renombradas, 0 eliminadas. Fuera de ``doc/``: 283 en ``.agents/``, 3 en ``tests/``, 2 en ``tools/`` y ``pyproject.toml``; en ``doc/``: 104 (1 añadida, ADR-0041; 73 modificadas; 30 renombradas)
     - 976: 862 añadidas, 83 modificadas, 31 renombradas, 0 eliminadas. Fuera de ``doc/``: 859 en ``.agents/``, 5 en ``tests/``, 4 en ``tools/``, ``pyproject.toml`` y ``README.md``; en ``doc/``: 106 (1 añadida, ADR-0041; 75 modificadas; 30 renombradas)
     - ``configuration.files_changed_since_base``
   * - Configuración
     - Ramas locales, *worktrees* y *stashes* (estado del repositorio, no de un commit)
     - Inspeccionado en RUN-1.4.3, «Configuración inicial»: ramas locales ``develop`` y ``main``, un *worktree*, *stash* vacío
     - Medido el 2026-11-30 a las 08:47 UTC: 20 ramas locales, 12 *worktrees*, 0 *stashes*
     - Medido el 2026-11-30 a las 11:11 UTC: 25 ramas locales, 4 *worktrees*, 0 *stashes*; incluye las ramas ``ws/`` de las actividades de cierre
     - ``repository_state``
   * - Agentes
     - Commits que cambian la vista generada de disposición: en la línea de integración (frente a su primer padre); en ramas, sin fusiones
     - 0; 0
     - 11 (las nueve fusiones, ``b76c634`` y ``8a9befc``); 3, los tres de ``ws/semantic-document-identity``, que tenía delegación exclusiva del CSV y de la vista: ``d3ba212``, ``14f26c9`` y ``9571f86``
     - 24 (las 17 fusiones y siete commits del coordinador); los mismos 3
     - ``configuration.view_regenerations``
   * - Conocimiento
     - Carpetas de ``.agents/workspace/``; con ``manifest.json``; con ``assignment.md``
     - 0 (``.agents/`` no existe)
     - 33; 29; 4
     - 45; 45; 16
     - ``knowledge.workspace_activities``
   * - Conocimiento
     - Manifiestos con los ocho campos obligatorios de la :ref:`coordinación de agentes, §19.5 <project-management-agent-coordination-19-5-manifiesto>`
     - —
     - 27 de 29; sin ``reproduction`` ni ``limitations``: ``recovery-inventory`` y ``stakeholder-reconciliation``; sin manifiesto: ``domain-and-requirements-independence``, ``methodological-reconciliation``, ``semantic-document-identity`` y ``thyrox-evaluation``
     - 45 de 45
     - ``knowledge.manifest_required_fields``
   * - Conocimiento
     - Carpetas que pasan ``check_agent_workspace --git`` (contrato del §19.5, identidad SHA-256 de los artefactos y commit de integración)
     - — (sin ``.agents/``)
     - 0 de 33, con el verificador de ``3ccdddd`` (no existía en ``37adc62``): 69 problemas y 23 archivos no declarados (``results/check-agent-workspace-37adc62.txt``)
     - 45 de 45; «agent workspace: 45 folders; 757 artifacts; 0 problems; 0 undeclared files»
     - ``knowledge.workspace_verifier``
   * - Conocimiento
     - Filas del inventario de recuperación por disposición: artefactos con actividad y filas sin actividad (directorios o grupos de ``/tmp``), unidades distintas que no se suman
     - — (inventario inexistente)
     - 594. Artefactos (239): ``PRESERVED_AS_EVIDENCE`` 142, ``INTEGRATED`` 27, ``SUPERSEDED`` 15, ``DISCARDED`` 43, ``DEFERRED`` 7, ``NOT_RECOVERED`` 5. Sin actividad (355): ``DISCARDED`` 278, ``DEFERRED`` 77
     - 1230. Artefactos (729): ``PRESERVED_AS_EVIDENCE`` 620, ``INTEGRATED`` 30, ``SUPERSEDED`` 23, ``DISCARDED`` 52, ``NOT_RECOVERED`` 4. Sin actividad (501): ``DISCARDED`` 377, ``SUPERSEDED`` 65, ``INTEGRATED`` 59. ``DEFERRED`` 0
     - ``knowledge.recovery_inventory``
   * - Conocimiento
     - Evidencias con reproducción registrada en ``verification.json``; medios propios con SHA-256 registrado que se localizaron y coinciden
     - —
     - 7: 5 idénticas, 1 coherente sin igualdad de bytes (contenedores MKV), 1 parcial; 23 de 23. Ninguna repite la inferencia de modelos
     - Igual (7; 23 de 23)
     - ``knowledge.reproductions``
   * - Agentes
     - Contratos de rol; Skills
     - 0; 0
     - 14; 9
     - 14; 9
     - ``agents.roles_defined``, ``agents.skills_defined``
   * - Agentes
     - Roles declarados por las actividades de la 1.4.3
     - —
     - 9 de 14 (Inspeccionado en README, ``assignment.md`` o manifiesto de las diez actividades integradas)
     - 10 de 14, medido en los campos ``role``/``roles`` de los manifiestos: ``architecture``, ``business-analysis``, ``coordinator``, ``devops``, ``domain-analysis``, ``knowledge-management``, ``qa``, ``requirements``, ``research``, ``ui-ux``. Sin uso: ``core-engineering``, ``security``, ``ai-ml``, ``multimedia``
     - ``agents.roles_declared_in_manifests``
   * - Agentes
     - Actividades de la 1.4.3 integradas (ramas ``ws/`` fusionadas y la actividad propia del coordinador)
     - 0
     - 10
     - 21 (20 ramas ``ws/`` y ``integration-consistency``)
     - ``git branch --merged 3ccdddd``; ``git log --first-parent``
   * - Agentes
     - Instancias de agente ejecutadas, *handoffs* y recuperaciones
     - ``NOT_VERIFIED``
     - ``NOT_VERIFIED``
     - ``NOT_VERIFIED``
     - Evidencia no localizada: el repositorio no registra instancias del entorno; una actividad no es una instancia
   * - Agentes
     - Incumplimientos (``NONCOMPLIANT`` de la matriz); conflictos e incidencias de coordinación
     - 6; ``NOT_VERIFIED``
     - 6; ``NOT_VERIFIED`` (registro posterior)
     - 7 (I143-88 nuevo, reincidencia de I141-124b); RUN-1.4.3, «Incidencias»: INC1 a INC5, entre ellas un conflicto de fusión (INC2), y tres incidencias de agentes (Inspeccionado)
     - ``compliance.obligations``; registro de ejecuciones, RUN-1.4.3
   * - Metodología
     - ADR; disposiciones de la auditoría individual (§144 a §152)
     - 40; sin auditoría
     - 41; ``RETAIN`` 24, ``RESTRICT`` 9, ``REVALIDATE`` 4, ``DEFER`` 2, ``HISTORICAL`` 2 (41 de 41)
     - Igual; decisiones reservadas R-A1 a R-A5 (R-A5 nueva, sin cambiar disposiciones)
     - ``architecture.adr_files``, ``architecture.adr_audit_dispositions``
   * - Metodología
     - Autoridades evaluadas y reconciliadas; contradicciones
     - ``NOT_VERIFIED``
     - ``NOT_VERIFIED``; contradicciones halladas y corregidas por ``cross-authority-reconciliation``: 2 (Inspeccionado)
     - ``NOT_VERIFIED``; más las corregidas por la auditoría semántica (AS-03 a AS-09)
     - Evidencia insuficiente: no hay una población cerrada de autoridades evaluadas; los archivos de ``doc/`` cambiados no equivalen a autoridades reconciliadas
   * - Arquitectura
     - Renombrados por extensión
     - 0
     - 31: 13 ``.puml``, 13 ``.svg``, 5 ``.rst`` (cuatro documentos de arquitectura y un *fixture*)
     - Igual (31)
     - ``architecture.renamed_paths_since_base``
   * - Arquitectura
     - Filas de ``semantic-document-identity/findings/updated-references.tsv``
     - —
     - 46 filas (la actividad declara 102 referencias en 44 archivos)
     - Igual
     - ``architecture.updated_reference_rows``
   * - Dominio
     - Conceptos (DC); relaciones (RC); invariantes (IN); preguntas (Q): identificadores distintos en tablas del modelo conceptual
     - 28; 39; 16; 18
     - 28; 39; 16; 21 (Q19 a Q21 nuevas)
     - 28; 39; 16; 21
     - ``domain_and_requirements.concepts``, ``relations``, ``invariants``, ``questions``
   * - Dominio
     - Cardinalidades pendientes
     - 10
     - 10
     - 10
     - Inspeccionado: :ref:`modelo conceptual, §12.11 <analysis-domain-model-1211-poblaciones>`; no recalculado
   * - Requisitos
     - Población del modelo de requisitos: UC; especificaciones; FR; BR; SUP; D; R
     - 43; 41; 133; 55; 76; 28; 58
     - 43; 41; 133; 55; 76; 28; 62 (R-59 a R-62 nuevos)
     - 43; 41; 133; 55; 76; 28; 62
     - ``domain_and_requirements.requirements_population``
   * - Requisitos
     - Entradas del inventario de requisitos condicionados por tecnología (clasificación de requisitos, §6.2)
     - 0 (sección inexistente)
     - 80 (149 identificadores declarados; transiciones propuestas, no aplicadas)
     - 80
     - ``domain_and_requirements.technology_conditioned_entries``
   * - Calidad
     - Pruebas: recogidas; satisfactorias; fallidas; deseleccionadas (población ``not windows and not network``)
     - 1158; 1142; 0; 16
     - 1158; 1142; 0; 16
     - 1196; 1180; 0; 16 (38 recogidas más que en ``37adc62``; el verificador del workspace declara 38 pruebas)
     - ``quality.gates.value.record.tests.totals``
   * - Calidad
     - Verificaciones de ``run_checks`` con código 0
     - 7 de 7 (format, lint, types, architecture, requirements, docs, tests), árbol extraído
     - 7 de 7, árbol extraído
     - 7 de 7 en un *worktree* desprendido; ``requirements`` incluye ya ``check_agent_workspace --git``
     - ``quality.gates``
   * - Calidad
     - Obligaciones de la matriz de cumplimiento: total; ``SATISFIED``; ``PARTIAL``; ``PENDING``; ``DEFERRED``; ``NOT_VERIFIED``; ``NONCOMPLIANT``. De ellas, I143
     - 1086; 975; 27; 7; 1; 70; 6. I143: 0
     - 1086; 977; 27; 1; 1; 74; 6. I143: 0
     - 1219; 1064; 45; 20; 1; 82; 7. I143: 133 (87 ``SATISFIED``, 18 ``PARTIAL``, 19 ``PENDING``, 8 ``NOT_VERIFIED``, 1 ``NONCOMPLIANT``), con evidencia de ``37adc62``; las filas de cierre se actualizan en el cierre
     - ``compliance.obligations``
   * - Calidad
     - Auditorías independientes de la 1.4.3 (informes ``audit-<tipo>-<sha>.md``); hallazgos; disposiciones en tablas de ``findings/``; reverificaciones
     - 0
     - 0 (en curso)
     - 4 auditorías de ``97b50c5`` (técnica 8, semántica 9, preservación 11, coordinación 13): 41 hallazgos; en tablas: ``CORRECTED`` 24, ``PARTIALLY_CORRECTED`` 3, ``NOT_CORRECTED`` 1; sin fila de tabla 13 (AC-01, AC-02, AC-04, AC-05, AC-06, AC-08, AC-09, AC-10, AC-11, AC-13, AT-04, AT-05, AT-06), de los que diez tienen disposición en otro registro (§16.2, BB y BE). Reverificación independiente de las correcciones: ``NOT_VERIFIED`` (evidencia no localizada)
     - ``quality.independent_audits``

**Diferencia de obligaciones.** De ``5d15513`` a ``37adc62`` la población no cambia (1086): seis obligaciones de cierre de la 1.4.2 pasan de ``PENDING`` a ``SATISFIED`` (2) o ``NOT_VERIFIED`` (4). De ``37adc62`` a ``3ccdddd`` se añaden las 133 obligaciones I143 (1086 + 133 = 1219); las demás instrucciones no cambian de recuento por estado salvo por esas filas.


.. _project-management-continuity-plan-16-4-frontera:

16.4 Frontera de continuación (1.4.3, §227)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Estado en ``3ccdddd``, configuración integrada de cierre (en ``37adc62`` se registró una primera versión); lo que depende de la publicación se completa en el commit de evidencia de cierre. Cada fila remite a la autoridad que conserva el detalle; no sustituye a ninguna (§227).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto (§227)
     - Estado
     - Autoridad
   * - Configuración
     - ``develop`` = ``origin/develop`` = ``5d15513``; ``main`` = ``origin/main`` = ``2409ffe``, sin cambios. Rama de trabajo ``process/agent-development-reconciliation`` en ``3ccdddd`` (193 commits desde ``5d15513``, 29 en la línea *first-parent*, 17 fusiones); siete verificaciones con código 0 en ``3ccdddd`` (§16.3). La publicación en ``develop`` se completa en el commit de evidencia de cierre
     - :doc:`Registro de ejecuciones </project-management/execution-register>`, RUN-1.4.3; :doc:`registro de ramas </project-management/repository-branches>`
   * - Actividades elegibles en la 1.4.3
     - Del cierre: ejecución de ``integration-consistency/scripts/check-integration-line.sh`` sobre la línea completa de la 1.4.3 (I143-91); filas I143 que dependen del cierre en la matriz; RUN-1.4.3, «Examinada, publicada, resultado» y «Frontera»; ramas ``ws/`` de la 1.4.3 en el registro de ramas (la auditoría de coordinación halló que no se nombran); métricas de la configuración publicada con el guion del §16.3. Sin disposición localizada: AC-02, AC-04 y AC-13 de la auditoría de coordinación. Propuestas de los ``proposals.md`` de las actividades integradas: esta actividad no comprobó una a una cuáles siguen sin aplicar (entre ellas, el texto de la fila P5 de la trazabilidad, §14.3)
     - §16.2; §16.3; ``.agents/workspace/<actividad>/findings/proposals.md``; :doc:`matriz de cumplimiento </project-management/compliance-matrix>`
   * - Actividades elegibles después de la 1.4.3
     - Reconciliación semántica de requisitos de la 1.5.0 (§16.5), sin implementación general de arquitectura (§226); experimentos que no dependen de D141-07 (§15.3, «Requiere cualificación adicional»)
     - §16.5; §15.3
   * - Dependencias
     - Z, BF y BG dependen del cierre y la publicación; D (disposición de los hallazgos dentro de cada archivo conservado) no depende de la publicación y queda para una instrucción posterior. La reconciliación semántica de UC-33 a UC-40 depende de D141-01, D141-05, D141-07 y D141-08 (§16.1), y R-A5 condiciona la lectura de la alternativa de procesamiento mediante servidor
     - §16.1; §16.2
   * - Decisiones reservadas (pendientes del Responsable; ninguna aprobada aquí)
     - D141-01 a D141-09 (§16.1, con la pregunta reformulada de D141-03 y la de D141-05 por categoría) y si Q20 y Q21 entran en D141-08 (§16.1); R-A1 a R-A4 (niveles de reutilización de ADR-0032, alcance de ADR-0034, campaña única en ADR-0021, evidencia del predecesor en ADR-0029) y **R-A5** (si la decisión 7 de ADR-0032, «No se construye un servidor», alcanza al procesamiento de UC-33 a UC-40 o solo a la ejecución del motor de la cola); **lectura de ADR-0023, decisión 1** (P-4 de ``semantic-corrections``: si Responsable del proyecto, Agente de implementación y Evaluador en Windows son *Project Roles* o denominaciones de quien asume los nueve roles del gobierno, §2); **AP-10** (sustituir o no por un marcador el nombre de la cuenta local de Windows que aparece en evidencia conservada de la campaña de Windows y en dos JSON de ``doc/quality/experiments/``, sin reescribir historia; si se sustituye, cambian tres SHA-256 y el manifiesto de la campaña); criterios de aprobación de ADR-0041 y versiones 1.1 del caso de desarrollo y del gobierno; DV-18 y DV-19; T-03 (IN-04); SH-07 como interesado; SH-03 y SH-04 como personas distintas; F-1 (actor User); dirección de la visión con importación y consumo multilingüe (R-1) y necesidades de importación e interoperabilidad (R-2); D-25 a D-28 (D-28, con Q13, Q15 y D-17, sigue en evaluación); reglas candidatas y DV-19 de DR-P-04; declaraciones del Responsable que solo constan fuera del repositorio (procesamiento en servidor, usuarios de ejemplo), registradas como preguntas en RUN-1.4.3
     - §16.1; :doc:`índice de decisiones </architecture/decisions/index>`, «Auditoría de revalidación» (R-A1 a R-A5); :doc:`diccionario del dominio </analysis/domain-dictionary>`, §6; ``semantic-corrections/findings/proposals.md`` (P-4); ``preservation-corrections/findings/preservation-corrections.md`` (AP-10); ``cross-authority-reconciliation/findings/proposals.md`` (R-1 a R-5); ``stakeholder-reconciliation/findings/proposals.md`` (H); ``methodological-reconciliation/findings/methodological-reconciliation.md`` («Frontera»); :doc:`registro de ejecuciones </project-management/execution-register>`, RUN-1.4.3, «Incidencias»
   * - Preguntas del dominio
     - Q1 a Q21 abiertas o resueltas en parte; Q9, Q11 y Q13 restringidas por la instrucción sin responderse; Q19 (revisión de un segmento), Q20 (eliminación de un contenido y sus derivados) y Q21 (progreso de estudio) nuevas en la 1.4.3
     - :doc:`Modelo conceptual </analysis/domain-model>`, §9 y §12.10
   * - Requisitos afectados
     - 80 entradas condicionadas por tecnología (149 identificadores; transiciones propuestas, no aplicadas); UC-33 a UC-40 y los de la frontera del §14.3 de la trazabilidad; residuo de MR-P-07 («modelo de lenguaje» en UC-35 y en el modelo de casos de uso, R-4); fecha de las guías de Apple en el análisis de requisitos (PR-02); población de casos de uso citada fuera de arquitectura (PR-06)
     - :doc:`Clasificación de requisitos </requirements/requirements-classification>`, §6; :doc:`trazabilidad </requirements/traceability>`, §14.3
   * - Evidencia disponible
     - Investigaciones de la base de conocimiento; experimentos de ``doc/quality/experiments/`` y sus medios conservados en ``.agents/workspace/`` (45 carpetas que pasan ``check_agent_workspace --git``); auditoría de ADR; evaluación AS-IS; cuatro auditorías independientes de ``97b50c5`` y sus correcciones; recuperación desde un clon limpio; métricas del §16.3 con su guion. Ningún modelo cualificado (``EXECUTABLE_NOT_QUALIFIED``); nada ejecutado en Android, iOS ni Windows nativo
     - :doc:`Base de conocimiento </knowledge-base/index>`; :doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §16; ``.agents/workspace/independent-audit/findings/``; ``.agents/workspace/clean-configuration-recovery/``; §15.2
   * - Restricciones
     - Prohibido en la 1.4.3 seleccionar lenguaje, *framework* o *runtime*, implementar funcionalidad o fijar la arquitectura objetivo; «doblaje solo en servidor» y «local donde sea viable» no son decisiones (§16.1); licencias no comerciales por revisión; código privado de OGAM; guía 5.2.3 de Apple como evaluación, no como aplicación real; evidencia de Windows del predecesor, no de ehangor
     - §16.1; :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §17; :doc:`lista de riesgos </project-management/risk-list>`
   * - Responsabilidades
     - Responsable: decisiones reservadas. Coordinación: integración, filas de disposición, índices, vista generada, matriz de cumplimiento, registro de ejecuciones y este plan. Roles de agente: contratos de ``.agents/roles/`` (14), activados por asignación
     - :doc:`Gobierno </project-management/governance>`, §2; :doc:`coordinación de agentes </project-management/agent-coordination>`, §5 y §16
   * - Artefactos
     - 45 carpetas de actividad en ``.agents/workspace/`` (índice ``README.md``), cada una con su autoridad de destino y verificadas por ``check_agent_workspace --git`` en el gate ``requirements``; inventario de recuperación de 1230 filas sin ``DEFERRED``; medios experimentales y guiones con SHA-256 registrado
     - Coordinación de agentes, §19; ``.agents/workspace/README.md``
   * - Incumplimientos abiertos
     - I141-124b (regeneraciones repetidas de la vista e integraciones inconsistentes) sigue ``NONCOMPLIANT``. **I143-88** (``NONCOMPLIANT``) es su reincidencia en la 1.4.3: las fusiones ``2d0082b`` y ``065758e`` se crearon con tres enlaces ``:doc:`` rotos; acción correctiva aplicada en ``7368367``; desde ese commit el guion de integración se detiene ante cualquier fallo de comprobación; la eficacia de la medida sobre la línea completa de la 1.4.3 (I143-91) se completa en el commit de evidencia de cierre. La resolución de ambos registros la decide la coordinación con esa evidencia
     - Matriz de cumplimiento, §5.3 (I141-124b, I143-88); RUN-1.4.3, «Incidencias» (INC2); ``.agents/workspace/integration-consistency/``
   * - Bloqueos
     - Los heredados: borrado de ramas remotas integradas y protección de ramas (DN-09)
     - Registro de ramas, §7

.. _project-management-continuity-plan-16-5-preparacion-para-la-1-5-0:

16.5 Preparación para la 1.5.0 (1.4.3, §169 y §226)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La reconciliación semántica de la 1.5.0 parte, en el orden del §169, de visión, necesidades, objetivos, procesos, dominio, comportamientos y restricciones, y solo después evalúa las realizaciones existentes; el código no es autoridad superior a las necesidades. El orden, la autoridad de partida y lo que condiciona cada paso están en la :ref:`trazabilidad, §14.3 <requirements-traceability-143-frontera-para-la-1-5-0>`, que este apartado no repite. Aquí se registra lo que cambió en las autoridades **después** de esa tabla, por actividades integradas más tarde (comprobado leyendo cada autoridad en ``3ccdddd``):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Paso (§169)
     - Cambio posterior a la trazabilidad, §14.3
     - Autoridad
   * - 1. Visión
     - Estado de SH-03, SH-04 y SH-05 a SH-08 corregido y nota de estado del §8 sobre importación e interoperabilidad, sin cambiar la dirección; cambiar la enumeración de la dirección es decisión del Responsable (R-1)
     - :doc:`Visión </product/vision>`, §4 y §8
   * - 2. Necesidades
     - Sin necesidades nuevas; importación e interoperabilidad propuestas como necesidades con identificador por reservar (R-2). Las declaradas no se elevan a demanda demostrada
     - :doc:`Interesados y necesidades </business/stakeholders-and-needs>`, §4.1
   * - 3. Objetivos
     - Sin cambio
     - :doc:`Objetivos del negocio </business/business-objectives>`
   * - 4. Procesos
     - La entrada de P5 admite resultados importados solo en flujos propuestos y sin necesidad registrada (DR-P-02 aplicada); procesos del usuario y escenarios, §5.1 a §5.3, remiten a Q20 y Q21
     - :doc:`Procesos </analysis/processes>`
   * - 5. Dominio
     - Preguntas Q1 a **Q21**: Q20 (eliminación) y Q21 (progreso de estudio) añadidas por ``cross-authority-reconciliation``; la tabla del §14.3 ya dice Q1 a Q21 (AS-04, ``semantic-corrections``). Si Q20 y Q21 entran en D141-08 lo decide el Responsable (§16.1). Población de conceptos, relaciones e invariantes sin cambio
     - :doc:`Modelo conceptual </analysis/domain-model>`, §9
   * - 6. Comportamientos
     - Sin transición aplicada; residuo de MR-P-07 («modelo de lenguaje» en UC-35) para el inventario de la clasificación (R-4)
     - :doc:`Clasificación de requisitos </requirements/requirements-classification>`, §6
   * - 7. Restricciones
     - Restricciones por plataforma y capacidades viables (cláusula 5.2.3 de Apple con fecha de consulta; FFmpeg por papel); riesgos R-59 a R-62 del desarrollo mediante agentes, sin cualificar
     - :doc:`Organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §17; :doc:`lista de riesgos </project-management/risk-list>`
   * - Después: realizaciones existentes
     - Auditoría individual de los 41 ADR (cuatro ``REVALIDATE`` con decisiones R-A1 a R-A4) y evaluación AS-IS de 13 mecanismos y seis grupos de pruebas: insumos para evaluar las realizaciones, no autoridad sobre los pasos anteriores
     - :doc:`Índice de decisiones </architecture/decisions/index>`; :doc:`inventario de mecanismos </engineering/mechanism-inventory>`, §16

**Determinación (comprobada en ``3ccdddd``).** La frontera de la 1.5.0 queda localizada en la trazabilidad, §14.3, en el §16.1 y en este apartado; cada paso tiene autoridad y las decisiones que lo condicionan están en el §16.4. **No se inicia la 1.5.0** y no se comienza bajo esa denominación ninguna implementación general de arquitectura (§226); ninguna decisión del §16.4 queda aprobada por este plan.

.. _project-management-continuity-plan-16-6-recuperacion-y-reduccion:

16.6 Recuperación por otra sesión y reducción de instrucciones (1.4.3, §228 y §229)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La responsabilidad pertenece al proyecto, su configuración, sus autoridades y sus asignaciones, no a una conversación (§228). Otra instancia, otro modelo u otro entorno retoma el trabajo autorizado leyendo, en este orden: ``.agents/context/common.md``, el rol, la asignación (``.agents/workspace/<task_id>/assignment.md`` o el encargo), la «Frontera» de los hallazgos de la actividad y este plan (§16.4). Las reglas que el §229 pide no repetir en cada instrucción se recuperan de:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Responsabilidad (§229)
     - Dónde se recupera
   * - Git
     - ``.agents/context/common.md`` §4; :doc:`estándar de ramas, commits y hooks </standards/git-branches-commits-and-hooks>`; ``.githooks/``
   * - Preservación
     - :doc:`Coordinación de agentes </project-management/agent-coordination>`, §7 y §19; Skill ``findings-preservation``; ``tools/governance/check_agent_workspace.py``
   * - Roles
     - Coordinación de agentes, §16; ``.agents/roles/``
   * - Evidencia
     - ``.agents/context/common.md`` §8; :doc:`modelo de verificación </quality/verification-model>`
   * - Coordinación
     - Coordinación de agentes, §1 a §9 y §20
   * - Context Engineering
     - Coordinación de agentes, §11 a §13; ``.agents/README.md`` (carga progresiva)
   * - Integración
     - Coordinación de agentes, §5; Skill ``consistent-integration``; guiones de integración del coordinador en ``.agents/workspace/integration-consistency/scripts/``
   * - Verificación
     - ``.agents/context/common.md`` §7; ``tools/verification/run_checks.py`` (el gate ``requirements`` incluye ``tools.governance.check_agent_workspace --git`` desde ``356cb9b``); Skill ``independent-review``
   * - Metodología
     - :doc:`Caso de desarrollo </engineering/development-case>`; :doc:`gobierno </project-management/governance>`, §10; ADR-0041

Lo que esta tabla no garantiza: que las reglas sean suficientes sin la asignación. Cada instrucción sigue fijando objetivo, alcance, configuración de partida y criterios de aceptación (plantilla de asignación).
