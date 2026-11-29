.. _project-management-continuity-plan:

===================
Plan de continuidad
===================

:Responsabilidad: preservar la planificación y el trabajo pendiente tras la transición a ehangor, y proponer la siguiente fase sin iniciarla.
:Estado: establecido en la instrucción ehangor 1.0.0 (§58, §59 y §97); reconciliado en la 1.1.0 (§63 a §68) en los §6 a §8, en la 1.1.1 (§84 a §89) en el §9, y en la 1.2.0 (§106, §110 a §113) en el §10, el 2026-11-27. **E3 no se ha iniciado; la campaña final de Windows y la implementación móvil tampoco.** La propuesta del §5 sigue vigente y el §6 la ordena dentro de la secuencia candidata.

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
