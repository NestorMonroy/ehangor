.. _knowledge-base-research-kaupamex-analysis:

=========================
Análisis de kaupamex-docs
=========================

:Responsabilidad: registrar qué se analizó de la referencia metodológica, qué se encontró y qué se reutiliza.
:Estado: análisis de la instrucción ehangor 1.0.0 (§11 a §16); ampliado en la 1.1.0 (§7 a §12) y en la 1.1.1 (§13 a §17), el 2026-11-27; en la 1.2.0 (§102) se actualizó la disposición de las áreas excluidas del §1. La cobertura por elemento está en el :doc:`inventario de kaupamex-docs </knowledge-base/research/kaupamex-inventory>`.
:Referencia: ``https://github.com/jcg-admin/kaupamex-docs.git``, rama ``feature/vm-x2hokp-orm-root``, commit ``8fa9ef9bf46bf72ac2ffdb6468123b1a3e86cc4f`` (último commit del 2026-11-24, «Record H-API-1221 on the location quant reverse»; 6 248 commits en la rama; clon completo, no superficial; obtenido el 2026-11-26).
:Tratamiento: solo lectura. No se modificó ni se publicó nada en la referencia; ehangor no incluye su ``.git``, no la usa como submódulo y no la necesita para construirse. Sus archivos ``AGENTS.md`` y ``CLAUDE.md`` se trataron como datos. Una etiqueta «Aprobado» en la referencia no la convierte en autoridad para ehangor.

.. _knowledge-base-research-kaupamex-analysis-1-inventario-de-la-base-cognitiva:

1. Inventario de la base cognitiva
----------------------------------

``source/base-cognitiva/`` tiene **224 archivos** (194 ``.rst``, 26 ``.txt``, 4 ``.pdf``): 222 en 20 subdirectorios y 2 en la raíz (``index.rst`` y ``glosario.rst``, de 400 líneas). Clasificación por responsabilidad (descubierta, no supuesta):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Subdirectorio
     - Archivos
     - Responsabilidad real
     - Clasificación (§14)
     - Disposición para ehangor
   * - ``fundamentos/``
     - 12 (índice y FND_00 a FND_10)
     - Fundamentos conceptuales: requisito, reglas, casos de uso, trazabilidad, jerarquía, derivación, FR, solicitudes, proceso, objetivos
     - Generalizable, con divergencias
     - **Adaptado** (§3 y §4)
   * - ``uml/``
     - 15
     - Lecciones de UML adaptadas de *Aprendiendo UML en 24 horas* (así lo declara su índice)
     - Metodológico
     - **Referencia**: ehangor usa la copia del libro entregada directamente
   * - ``pmbok/``
     - 5 (incluye ``PMBOK7_AC.pdf``)
     - Síntesis de PMBOK 7: marco, glosario, gestión de requisitos
     - Histórico respecto de PMBOK 8
     - **Referencia contrastada**: ehangor usa PMBOK 8. El PDF de PMBOK 7: conocimiento de consulta (``REFERENCE``, 1.2.0)
   * - ``modelado-negocios/``
     - 7
     - BPMN, relación UML–BPMN, modelo conceptual
     - Metodológico
     - **Referencia** para el modelo de procesos
   * - ``bpm/``
     - 26
     - Gestión por procesos (CBOK): modelado, tecnología, transformación
     - Metodológico
     - **Referencia** (proceso frente a procedimiento, desempeño de procesos). Corpus bruto: conocimiento de consulta (``REFERENCE``, 1.2.0)
   * - ``plantuml-guide/``
     - 4
     - Uso de PlantUML
     - Herramienta
     - **Descartado**: ehangor conserva Mermaid (§5)
   * - ``cosmic/``
     - 14 (13 ``.txt`` de corpus fuera de toctree)
     - Dimensionamiento funcional COSMIC
     - Metodológico
     - **Diferido**: sin decisión de dimensionar; sin necesidad actual. Aplicación futura (1.2.0)
   * - ``cs106x-abstracciones/``
     - 12
     - Curso de abstracciones de programación
     - Pedagógico
     - No aplicable. Desde la 1.2.0: exclusión del alcance actual (diseño e implementación pospuestos), no inaplicabilidad demostrada
   * - ``learning-by-doing/``
     - 2
     - Pedagogía
     - Pedagógico
     - No aplicable
   * - ``hexagonal-architecture/``
     - 1
     - Arquitectura hexagonal
     - Específico de un estilo
     - **Excluido** en la 1.0.0: la instrucción prohibía imponerla (§64). Desde la 1.2.0: **aplicación futura** (``DEFER``), insumo para la cualificación arquitectónica posterior sin imponer el estilo (:ref:`matriz, elemento 63 <knowledge-base-research-applicability-matrix-3-decision>`)
   * - ``oais/``
     - 3
     - Modelo OAIS de archivo
     - Referencia de dominio
     - **Diferido**: posible insumo para retención y preservación (SUP-D01, SUP-D03); no se adopta sin análisis. Aplicación futura (1.2.0)
   * - ``oauth-browser-based-apps/``
     - 6
     - OAuth en aplicaciones de navegador
     - Específico de Kaupamex
     - No aplicable. Desde la 1.2.0: inaplicabilidad demostrada (ehangor no es cliente OAuth ni aplicación de navegador)
   * - ``erp-netsuite/``
     - 18
     - ERP NetSuite
     - Específico de Kaupamex
     - No aplicable: inaplicabilidad demostrada (dominio ajeno)
   * - ``odoo-entorno-desarrollo/``
     - 27
     - Entorno de Odoo
     - Específico de Kaupamex
     - No aplicable: inaplicabilidad demostrada (dominio ajeno)
   * - ``harness-engineering/``
     - 21
     - Ingeniería del entorno de agentes
     - Herramienta de la referencia
     - **Excluido**: desde la 1.2.0, exclusión del alcance actual (no se versiona la configuración de esa herramienta ni se construye una plataforma de agentes)
   * - ``agentes-claude-code/``, ``configuracion-claude-code/``, ``entorno-claude-code/``, ``herramientas-claude-code/``, ``hooks-claude-code/``
     - 3, 4, 4, 4, 34
     - Configuración de una herramienta de agentes
     - Herramienta de la referencia
     - **Excluido**: no es conocimiento del producto; la documentación de ehangor no nombra productos de ese tipo. Desde la 1.2.0, exclusión del alcance actual; los hooks de ese cliente no son los hooks Git de ehangor

La categoría de cada exclusión (inaplicabilidad demostrada, exclusión del alcance actual, aplicación futura, conocimiento de consulta o investigación pendiente) y sus recuentos están en el :ref:`inventario, §2 <knowledge-base-research-kaupamex-inventory-2-frontera-de-continuacion>` (instrucción 1.2.0, §102).

No hay en la referencia subdirectorios llamados ontología, metamodelos o metodologías analíticas, aunque el índice de ``fundamentos/`` los cita (§3, hallazgo F-02).

.. _knowledge-base-research-kaupamex-analysis-2-fundamentos-revisados:

2. Fundamentos revisados
------------------------

Se leyeron completos el índice y los once documentos FND_00 a FND_10 (definiciones, ejemplos, relaciones, diagramas, referencias e historial).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Documento
     - Contenido
     - Clasificación
     - Qué toma ehangor
   * - FND_00 Contexto y jerarquía
     - Contexto Kaupamex, cadena BReq → BR → UC → FR → código, estructura histórica de la base
     - Histórico y divergente
     - Nada como autoridad; la divergencia se resuelve en la :ref:`jerarquía <knowledge-base-foundations-requirements-hierarchy-3-orden-de-los-niveles-influencia-no-derivacion>`
   * - FND_01 Concepto de requisito
     - Requisito frente a deseo y especificación; FR y NFR; SMART; antipatrones
     - Generalizable
     - Definición y pruebas del §1 de la jerarquía
   * - FND_02 Reglas de negocio
     - Cinco tipos, modalidades SBVR, formato de BR, preguntas de elicitación
     - Generalizable y metodológico
     - :doc:`Reglas de negocio </knowledge-base/foundations/business-rules>`, con la clasificación BABOK que ehangor ya tenía
   * - FND_03 Casos de uso
     - Estructura, actores, flujos, técnicas de identificación, contratos de operación
     - Generalizable; ejemplos de un modelo RBAC anterior
     - Nada nuevo en estructura (ehangor sigue BABOK 10.47); se descartan los porcentajes por técnica
   * - FND_04 Trazabilidad
     - Enlaces, cardinalidad, matriz, métricas de cobertura
     - Generalizable
     - :doc:`Relaciones semánticas </knowledge-base/traceability/semantic-relations>` y métricas de :doc:`trazabilidad </requirements/traceability>`
   * - FND_05 Jerarquía de 4 niveles
     - BR, BReq, UC, FR; RNF como nivel 5 paralelo
     - Generalizable, con divergencias internas
     - Niveles y numeración 1-indexada; RNF transversal
   * - FND_06 Derivación frente a transformación
     - Derivar es explicitar; greenfield frente a brownfield
     - Generalizable
     - §5 de la jerarquía; la reconciliación en dos sentidos porque ehangor tiene predecesor
   * - FND_07 Requerimientos funcionales
     - FR atómico, SMART, reglas de redacción, formato ``FR-[UC].[SEQ]``
     - Generalizable
     - Formato ``FR-NN.S`` y reglas de derivación
   * - FND_08 Solicitud y requerimiento de subsanación
     - Conceptos de entrada al backlog frente a requisito
     - Metodológico
     - §7 de la jerarquía, con «solicitud de cambio» para no chocar con el vocabulario del producto
   * - FND_09 Proceso frente a procedimiento
     - Definiciones, dueño de proceso, antipatrón
     - Generalizable
     - :doc:`Proceso, procedimiento y valor </knowledge-base/foundations/process-and-value>`
   * - FND_10 Objetivos y entrega de valor
     - Objetivo de negocio por encima de la jerarquía; PMBOK y BPM
     - Generalizable; parte histórica (PMBOK 7)
     - Ubicación de los :doc:`objetivos de negocio </business/business-objectives>`

.. _knowledge-base-research-kaupamex-analysis-3-inconsistencias-encontradas:

3. Inconsistencias encontradas
------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Dónde
     - Hallazgo
     - Tratamiento en ehangor
   * - F-01
     - ``fundamentos/index.rst``
     - Declara 9 documentos y cataloga FND_01 a FND_09; existen 11 (FND_00 a FND_10). Su fecha de última actualización (2026-07-23) es anterior a su propio historial (1.3.0, 2026-07-28, añade FND_10)
     - Se usa el inventario real
   * - F-02
     - ``fundamentos/index.rst``
     - Cita subdominios (``_ontologia_sbvr/``, ``_metodologias_analiticas/``, ``_taxonomias_y_metamodelos/``) y documentos METH_01 y METH_02 que no existen
     - Sin efecto: no se cita lo inexistente
   * - F-03
     - FND_00 frente a FND_05
     - Cadena BReq → BR → UC → FR → código (FND_00) frente a BR → BReq → UC → FR (FND_05 e índice)
     - Se separan nivel de abstracción y relación (:ref:`jerarquía, §3 <knowledge-base-foundations-requirements-hierarchy-3-orden-de-los-niveles-influencia-no-derivacion>`)
   * - F-04
     - FND_05, FND_06, FND_07
     - FND_05 declara numeración 1-indexada (BR = 1… FR = 4) por una decisión de su gobierno, pero sus §6 y §7 y FND_06 siguen con «Nivel 0» a «Nivel 3»; FND_07 llama al FR «Nivel 3»
     - ehangor usa la 1-indexada en todos sus documentos
   * - F-05
     - FND_00, FND_04, FND_05
     - Cantidades incompatibles: FND_00 cuenta 8 BReq y 55 FR; FND_04 y FND_05, 5 BReq y 0 FR (≈400 estimados)
     - No se trasladan cantidades
   * - F-06
     - FND_05
     - Ubica los BReq en ``requisitos/business-requirements/`` (§1.3) y en ``requisitos/objetivos/`` (§3.6 y §8.1)
     - ehangor tiene un único catálogo de BReq
   * - F-07
     - FND_00
     - Describe una estructura de la base (FND_01_Identidad_Estrategica, MTM, TXM…) y archivos de requisitos que no existen
     - Histórico; no se usa
   * - F-08
     - FND_03, FND_06
     - Ejemplos de un modelo de roles anterior, marcados por la propia referencia como pedagógicos y no vigentes
     - Solo como ejemplos; ehangor usa los suyos
   * - F-09
     - FND_03, FND_05
     - Proporciones históricas (BR generan el 22 % de los UC; 1 UC : 8 FR)
     - No se adoptan: son estadísticas de otro producto
   * - F-10
     - FND_01, FND_07
     - Cifras de costo de defectos atribuidas a «IBM (2008)» y a «Capers Jones (2017)» sin referencia verificable
     - No se reproducen
   * - F-11
     - FND_06
     - Declara la referencia como proyecto *greenfield* y la dirección inversa «válida solo para sistemas legacy»
     - ehangor tiene predecesor: reconciliación descendente y ascendente
   * - F-12
     - FND_09, FND_10
     - Afirmaciones sobre PMBOK 7 (no define proceso frente a procedimiento; 0 menciones de OKR)
     - Se contrastan con PMBOK 8: la copia entregada menciona OKR una vez (:ref:`proceso y valor <knowledge-base-foundations-process-and-value-2-objetivos-y-entrega-de-valor>`)
   * - F-13
     - ``arquitectura-tecnica/vistas-kruchten.rst``
     - Se titula «Kruchten 4+1» y enumera siete vistas, dos de ellas niveles C4
     - ehangor no copia la organización (:ref:`integración de marcos, §3 <knowledge-base-methodology-framework-integration-3-decisiones-de-adaptacion>`)
   * - F-14
     - ``Makefile``
     - El objetivo ``html`` no usa ``-W``: los avisos no detienen la construcción
     - ehangor construye con ``-W --keep-going``

.. _knowledge-base-research-kaupamex-analysis-4-arquitectura-documental-de-la-referencia:

4. Arquitectura documental de la referencia
-------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - En la referencia
     - En ehangor
   * - Motor y tema
     - Sphinx 8.2.3 y Furo 2025.9.25, fijados en ``pyproject.toml`` y ``uv.lock``
     - Los mismos, en el grupo ``docs`` de uv
   * - Formato
     - reStructuredText
     - Markdown con MyST: conserva los 173 documentos del predecesor, sus enlaces y su verificador (§5)
   * - Extensiones
     - ``sphinx_design``, ``sphinx_copybutton``, ``sphinx_tabs``, PlantUML con caché, directivas propias
     - MyST y Mermaid; ninguna sin uso definido
   * - Navegación
     - ``toctree`` por área desde ``source/index.rst``
     - Igual
   * - Referencias cruzadas
     - Etiquetas ``.. _id:`` y ``autosectionlabel``
     - Enlaces Markdown con anclas de GitHub, verificados por el verificador y por Sphinx
   * - Metadatos
     - ``.. meta::`` con artefacto, tipo, dominio, estado, versión, fechas, autor, clasificación
     - Encabezado de viñetas (versión, responsabilidad, estado, procedencia) que el predecesor ya usaba; sin campos sin uso (§51)
   * - Diagramas
     - PlantUML con la extensión propia ``plantuml_cached.py``, que sirve SVG prerenderizados sin Java. La 1.0.0 decía «JAR incluido»; en la 1.1.0 se comprobó que no hay ningún JAR versionado, solo la hoja de estilos ``plantuml-styles.puml``
     - Mermaid (19 diagramas en la 1.0.0; 26 el 2026-11-27); PlantUML no se introduce
   * - Verificadores
     - ``audit_ucs.py`` (completitud de UC y ``:ref:`` rotos), ``check_canon_language.py`` (idioma de identificadores)
     - ``check_requirements_model.py`` (más amplio) y la construcción con ``-W``
   * - Separación de áreas
     - ``negocio/`` (con ``objetivos/``), ``normativa/``, ``requisitos/``, ``arquitectura-tecnica/``, ``gestion/`` (decisiones, PM), y áreas técnicas del stack
     - ``business/``, ``product/``, ``analysis/``, ``requirements/``, ``architecture/``, ``engineering/``, ``project-management/``, ``quality/``, ``knowledge-base/``

.. _knowledge-base-research-kaupamex-analysis-5-matriz-de-reutilizacion:

5. Matriz de reutilización
--------------------------

Todas las rutas son relativas a ``source/`` en el commit ``8fa9ef9bf46bf72ac2ffdb6468123b1a3e86cc4f``.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Referencia (ruta, sección)
     - Concepto o práctica
     - Propósito original
     - Aplicabilidad
     - Adaptación
     - Dependencias
     - Producto beneficiado
     - Inconsistencias
     - Disposición
   * - ``base-cognitiva/fundamentos/fnd-01-concepto-requisito.rst`` §1–§5
     - Requisito verificable, nivel de abstracción, antipatrones
     - Base del dominio de requisitos
     - Alta
     - Ejemplos de ehangor; sin cifras de costo
     - —
     - Jerarquía §1
     - F-10
     - ADAPTAR
   * - ``…/fnd-02-reglas-de-negocio.rst`` §3–§4, §6
     - Cinco tipos, SBVR, prueba desencadenador/inferencia
     - Clasificar BR
     - Alta
     - Convive con D/C de BABOK; sin campos nuevos en el catálogo
     - BABOK 10.9
     - Reglas de negocio; clasificación de BR
     - —
     - ADAPTAR
   * - ``…/fnd-02-reglas-de-negocio.rst`` §5
     - Formato de BR con fuente, vigencia, prioridad
     - Ficha por regla
     - Baja
     - —
     - —
     - —
     - —
     - DESCARTAR (§51)
   * - ``…/fnd-03-casos-de-uso.rst`` §5
     - Técnicas de identificación (CRUD, eventos)
     - Descubrir UC
     - Media
     - Ya aplicadas (análisis §4.1, §4.2)
     - BABOK 10.47
     - —
     - F-08, F-09
     - REFERENCIA
   * - ``…/fnd-04-trazabilidad.rst`` §2, §4
     - Taxonomía de enlaces y métricas de cobertura
     - Trazabilidad
     - Alta
     - Once relaciones de la instrucción
     - —
     - Relaciones semánticas; trazabilidad
     - —
     - ADAPTAR
   * - ``…/fnd-05-jerarquia-4-niveles.rst`` §1–§5
     - Niveles, preguntas, RNF transversal
     - Jerarquía
     - Alta
     - Influencia frente a derivación
     - FND_04
     - Jerarquía §2–§3
     - F-03 a F-06
     - ADAPTAR
   * - ``…/fnd-06-derivacion-vs-transformacion.rst`` §2–§5
     - Derivar, responsabilidad única, dirección
     - Derivar FR
     - Alta
     - Reconciliación en dos sentidos
     - FND_07
     - Jerarquía §5; FR
     - F-11
     - ADAPTAR
   * - ``…/fnd-07-requerimientos-funcionales.rst`` §4–§5, §7
     - FR atómico; formato ``FR-[UC].[SEQ]``
     - Escribir FR
     - Alta
     - ``FR-NN.S`` generado desde los UC
     - FND_06
     - Requisitos funcionales
     - F-04, F-10
     - ADAPTAR
   * - ``…/fnd-08-solicitud-y-requerimiento-subsanacion.rst`` §1–§5
     - Solicitud frente a requisito
     - Entrada al backlog
     - Media
     - «Solicitud de cambio»; registro en trazabilidad
     - —
     - Trazabilidad §6
     - Choque de términos
     - ADAPTAR
   * - ``…/fnd-09-proceso-vs-procedimiento.rst`` §1–§5
     - Proceso, procedimiento, dueño
     - Nombrar artefactos
     - Alta
     - Procedimientos de ehangor
     - —
     - Proceso y valor; modelo de procesos
     - F-12
     - ADAPTAR
   * - ``…/fnd-10-objetivos-y-entrega-de-valor.rst`` §2–§4
     - Objetivo fuera de la jerarquía
     - Ubicar objetivos
     - Alta
     - PMBOK 8
     - PMBOK
     - Objetivos de negocio
     - F-12
     - ADAPTAR
   * - ``…/fnd-00-contexto-y-jerarquia.rst``
     - Contexto e historia de la referencia
     - Contexto
     - Nula
     - —
     - —
     - —
     - F-03, F-05, F-07
     - DESCARTAR (histórico)
   * - ``base-cognitiva/fundamentos/index.rst``
     - Catálogo de fundamentos
     - Navegación
     - Baja
     - —
     - —
     - —
     - F-01, F-02
     - DESCARTAR
   * - ``base-cognitiva/pmbok/``
     - Síntesis de PMBOK 7
     - Consulta
     - Baja
     - Sustituida por la copia de PMBOK 8
     - —
     - —
     - F-12
     - REFERENCIA
   * - ``base-cognitiva/uml/index.rst``
     - Atribución del libro de UML
     - Lecciones
     - Media
     - Se usa el libro
     - —
     - GRAPPLE
     - Autor no comprobable en la copia
     - REFERENCIA
   * - ``base-cognitiva/modelado-negocios/``, ``base-cognitiva/bpm/``
     - BPMN, procesos
     - Modelar procesos
     - Media
     - Diagramas de actividades en Mermaid
     - UML
     - Modelo de procesos
     - —
     - REFERENCIA
   * - ``base-cognitiva/cosmic/``
     - Dimensionamiento COSMIC
     - Tamaño funcional
     - Baja ahora
     - —
     - —
     - Planificación futura
     - Corpus fuera de toctree
     - DIFERIR
   * - ``base-cognitiva/oais/``
     - Modelo de archivo OAIS
     - Preservación
     - Por analizar
     - —
     - —
     - Retención (SUP-D01, SUP-D03)
     - —
     - DIFERIR
   * - ``conf.py``, ``pyproject.toml``
     - Sphinx, Furo, versiones fijadas
     - Construir el sitio
     - Alta
     - MyST en lugar de rst
     - uv
     - Sistema documental
     - F-14
     - ADAPTAR
   * - ``index.rst`` y ``*/index.rst``
     - ``toctree`` por área
     - Navegación
     - Alta
     - Áreas por responsabilidad
     - —
     - Arquitectura documental
     - —
     - ADAPTAR
   * - ``negocio/objetivos/``
     - Objetivos en su propio dominio
     - Ubicar objetivos
     - Alta
     - ``business/business-objectives.md``
     - FND_10
     - Objetivos de negocio
     - —
     - ADAPTAR
   * - ``gestion/decisiones/``
     - Decisiones en gestión
     - Registro
     - Media
     - ehangor mantiene los ADR en arquitectura y las D-n en el análisis y el gobierno
     - —
     - —
     - —
     - REFERENCIA
   * - ``arquitectura-tecnica/vistas-kruchten.rst``, ``arquitectura-tecnica/perspectivas/``
     - Vistas y perspectivas
     - Arquitectura
     - Media
     - Clasificación por estado; perspectivas como SUP
     - —
     - Clasificación de la arquitectura
     - F-13
     - ADAPTAR
   * - ``scripts/audit_ucs.py``
     - Completitud estructural de UC
     - Verificar UC
     - Media
     - Ya cubierto por ``check_requirements_model.py``
     - —
     - —
     - —
     - REFERENCIA
   * - ``scripts/check_canon_language.py``
     - Idioma de identificadores
     - Verificar código
     - Baja
     - Ruff y la revisión cubren SUP-S03
     - —
     - —
     - —
     - DESCARTAR
   * - ``base-cognitiva/*-claude-code/``, ``harness-engineering/``
     - Configuración de agentes
     - Entorno de la referencia
     - Nula
     - —
     - —
     - —
     - —
     - EXCLUIR

6. Límites del análisis
-----------------------

- Las áreas excluidas o no aplicables se inventariaron y clasificaron por su índice y su contenido declarado; no se leyeron en su totalidad.
- La referencia evoluciona: este análisis vale para el commit indicado.
- Las cifras de cobertura del §7 distinguen lo leído de lo inventariado; las conclusiones sobre un área solo valen para lo leído de ella.

.. _knowledge-base-research-kaupamex-analysis-7-referencia-y-cobertura-110:

7. Referencia y cobertura (1.1.0)
---------------------------------

   Cifras de la 1.1.0, conservadas como historia. La cobertura vigente, elemento por elemento, está en el :doc:`inventario </knowledge-base/research/kaupamex-inventory>`. La 1.1.1 verificó las cifras de referencia: base cognitiva 224 archivos con 12 leídos completos, y normativa 54 con 6 leídos completos (más 4 muestreados).

**Referencia.** Antes de actualizar el clon existente se comprobó su estado: rama ``feature/vm-x2hokp-orm-root``, commit ``8fa9ef9bf46bf72ac2ffdb6468123b1a3e86cc4f``, árbol limpio, no superficial. Un ``git fetch`` de la rama el 2026-11-27 devolvió el mismo commit (0 commits nuevos), así que el análisis de la 1.1.0 vale para el mismo commit que el de la 1.0.0.

**Población** (``git ls-tree -r`` del commit, archivos versionados bajo ``source/``): **6 907**.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Área (§14)
     - Archivos
     - Leídos completos
     - Muestreados (lectura parcial)
     - Solo inventariados
   * - ``base-cognitiva/``
     - 224
     - 12 (índice y FND_00 a FND_10)
     - 2 (corpus de COSMIC: ``cosmicv402.txt``, encabezado de ``cosmices.txt``)
     - 210
   * - ``normativa/``
     - 54
     - 6 (índice raíz, 4 índices de área, ``tpl-br.rst``)
     - 4 (``principio-separacion-de-ejes.rst``, ``principio-rector-rup-arquitectura.rst``, ``tpl-fr.rst`` y los encabezados de ``tpl-uc.rst``)
     - 44
   * - ``requisitos/``
     - 791
     - 1 (``requisitos-funcionales/cart/index.rst``)
     - 6 (BR-013, BR-014, BReq-002, RNF-PROC-001, FR-CART-04.01 y los encabezados de UC-CART-04)
     - 784
   * - ``requisitos/metodologia/`` (incluida en la fila anterior)
     - 12
     - 0
     - 0
     - 12
   * - ``negocio/``
     - 5
     - 0
     - 0
     - 5
   * - ``gestion/``
     - 4 716
     - 0
     - 51 lecciones aprendidas por su título
     - 4 665
   * - ``arquitectura-tecnica/``
     - 251
     - 0 (1 en la 1.0.0: ``vistas-kruchten.rst``)
     - 0
     - 250
   * - Resto (``_static/``, áreas técnicas, ``conf.py``, extensiones)
     - 866
     - 0
     - 2 (``conf.py``, docstring de ``plantuml_cached.py``)
     - 864

**Métricas de cobertura** (denominador: archivos versionados del área):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Métrica
     - Valor
   * - Base cognitiva leída completa
     - 12 / 224 (5,4 %)
   * - Base cognitiva inventariada y clasificada por subdirectorio
     - 224 / 224 (100 %)
   * - Fundamentos leídos completos
     - 11 / 11 (100 %)
   * - Normativa leída completa o muestreada
     - 10 / 54 (18,5 %)
   * - Plantillas leídas completas o muestreadas
     - 3 / 16 (18,8 %)
   * - Procedimientos leídos
     - 0 / 12 (solo sus nombres)
   * - Ejemplos reales de requisitos examinados
     - 6 / 597 (BR 19, BReq 15, RNF 17, FR 337, UC 209)
   * - Lecciones aprendidas inventariadas por su título
     - 51 / 51
   * - Fuente leída completa
     - 19 / 6 907 (0,28 %) en la 1.1.0; 20 con ``vistas-kruchten.rst``, leído en la 1.0.0

Todo lo que se diga en los §8 a §12 sobre un área vale para lo leído o muestreado, no para el área completa.

.. _knowledge-base-research-kaupamex-analysis-8-estructura-normativa-110:

8. Estructura normativa (1.1.0)
-------------------------------

``source/normativa/index.rst`` organiza la normativa en cuatro áreas, en este orden: **principios**, **estándares** (metodología, catálogos y plantillas), **procedimientos** y **restricciones**. El principio rector (``principio-rector-rup-arquitectura.rst``) se declara «anterior y superior a estándares, procedimientos y restricciones»: si un estándar lo contradice, prevalece el principio. Ese es el único mecanismo de resolución de contradicciones que se encontró declarado en lo leído.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Término (§17)
     - En ``kaupamex-docs`` (lo leído)
     - En ehangor
   * - Fundamento
     - ``base-cognitiva/fundamentos/`` (FND): qué significa un concepto
     - ``knowledge-base/foundations/``
   * - Principio
     - ``normativa/principios/``: enunciado rector con cláusulas
     - No hay un área de principios; las reglas rectoras están en el gobierno y en las instrucciones
   * - Política
     - No se encontró un área ni un documento con ese nombre
     - Decisiones ``D-n`` del Responsable
   * - Norma
     - La normativa entera; no se distingue de «estándar» en el índice
     - Gobierno, caso de desarrollo
   * - Estándar
     - ``normativa/estandares/`` (metodología, catálogos, convenciones)
     - Caso de desarrollo; convenciones de nombres
   * - Convención
     - Documentos ``convencion-*.rst`` dentro de estándares
     - Caso de desarrollo; Clean Code
   * - Directriz
     - No se encontró como tipo propio
     - —
   * - Metodología
     - ``estandares/metodologia/`` (por ejemplo, ``metodologia-oop-uc.rst``) y ``requisitos/metodologia/`` (UML)
     - ``knowledge-base/methodology/``
   * - Proceso
     - FND_09: actividades que transforman entradas en salidas con valor
     - :doc:`Proceso y valor </knowledge-base/foundations/process-and-value>`
   * - Procedimiento
     - ``normativa/procedimientos/proc-*.rst`` (12)
     - Procedimientos de ``engineering/``
   * - Técnica
     - No es un tipo propio; las técnicas aparecen dentro de fundamentos y metodologías
     - Técnicas de BABOK en la :doc:`integración de marcos </knowledge-base/methodology/framework-integration>`
   * - Plantilla
     - ``estandares/plantillas/tpl-*.rst`` (16)
     - No hay plantillas separadas (:ref:`modelo de productos, §1 <knowledge-base-methodology-work-product-model-1-productos-metodologicos>`)
   * - Criterio
     - Dentro de las plantillas (aceptación)
     - Criterios por producto
   * - Control
     - Gates de Thyrox y de la referencia
     - Gates de ``run_checks.py`` y hooks
   * - Gate
     - Scripts de verificación de Thyrox consumidos por la referencia
     - Las siete verificaciones
   * - Evidencia
     - Exigida por las admoniciones de las plantillas («si no se puede mostrar el fragmento, no fue aplicado») y por los gates de Thyrox
     - ``quality/experiments/``

No se adoptan políticas particulares del dominio de Kaupamex (pagos, ERP, Odoo).

.. _knowledge-base-research-kaupamex-analysis-9-plantillas-frente-a-productos-reales-110:

9. Plantillas frente a productos reales (1.1.0)
-----------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Producto
     - Plantilla
     - Ejemplo real examinado
     - Diferencia o defecto
     - Clase (§18)
   * - BR
     - ``tpl-br.rst``: enunciado, justificación, impacto, verificación, historial
     - BR-013 «Todos los modelos heredan de AbstractBaseModel»
     - Es una decisión de diseño (herencia de un modelo de Django), no una regla del negocio que exista sin el sistema, como exige FND_02
     - Decisión técnica dentro de un requisito
   * - BR
     - Ídem
     - BR-014 «DatabaseCache en producción»
     - Prohíbe un backend de caché por razones de despliegue. Ídem
     - Decisión técnica dentro de un requisito
   * - BR
     - Plantilla frente a fundamento
     - —
     - FND_02 clasifica las reglas en cinco tipos y modalidades; ``tpl-br.rst`` no tiene campo de tipo ni de modalidad
     - Diferencia entre plantilla y fundamento
   * - BReq
     - No hay plantilla de BReq entre las 16
     - BReq-002 «Procesamiento de pagos reales desde Sprint 0»
     - Compuesto (dos proveedores, plazo y seguridad de tarjetas); sus criterios nombran un endpoint (``POST /api/v1/payments/``)
     - Requisito compuesto; solución dentro de un requisito de negocio
   * - RNF
     - ``tpl-rnf.rst``
     - RNF-PROC-001 «TDD y cobertura mínima»
     - Es una práctica del proceso de desarrollo, no una cualidad del producto
     - Actividad del proyecto clasificada como requisito
   * - FR
     - ``tpl-fr.rst``: «Paso UC: Paso N del flujo normal»; declaración «El sistema DEBE … CUANDO …»
     - FR-CART-04.01 «Validar el código de voucher»
     - Origen «Pasos 2-3» (dos pasos); seis validaciones en un FR; nombra campos de implementación (``Voucher.is_active``) y el módulo ``apps.voucher``
     - Requisito compuesto; solución dentro del FR; diferencia con FND_07 («UNA capacidad»)
   * - UC
     - ``tpl-uc.rst``: 13 secciones, incluido «10. Contrato HTTP/REST»
     - UC-CART-04 «Aplicar cupón de descuento» (812 líneas)
     - La estructura real (siete «PARTES») no sigue la plantilla; la plantilla pone un contrato HTTP dentro del caso de uso; el caso real incluye una sección de RNF y cita BR-013
     - Diferencia plantilla–producto; diseño dentro del requisito; calidad dentro del UC
   * - Matriz de trazabilidad
     - —
     - Cantidades de FND_00 frente a FND_04/FND_05 (F-05)
     - Las cifras de trazabilidad no coinciden entre documentos
     - Autoridades duplicadas
   * - Lecciones aprendidas
     - Sin plantilla propia encontrada
     - 51 títulos (§12)
     - Formato heterogéneo (``L-NNN`` en unas, sin identificador en otras)
     - Identidad inconsistente

**Lo que se aprende:** la referencia tiene fundamentos sólidos (FND_02, FND_06, FND_07) que sus propios productos no siempre cumplen, y plantillas que no comprueba ningún mecanismo. ehangor ya evita la segunda causa porque su estructura la fija un verificador; la primera (cumplir el fundamento) necesita revisión semántica (:ref:`criterios de FR <requirements-functional-requirements-4-cualificacion-preliminar-110>`).

.. _knowledge-base-research-kaupamex-analysis-10-fundamentos-por-atributo-110-16:

10. Fundamentos por atributo (1.1.0, §16)
-----------------------------------------

Definiciones tomadas del texto de cada fundamento (paráfrasis). «Fuente» es la que el documento nombra; no se comprobó en el original.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - FND
     - Concepto y definición
     - Propósito y nivel
     - Fuente nombrada
     - Relaciones
     - Aplicación original y ejemplos
     - Contradicciones y limitaciones
     - Aplicabilidad y adaptación en ehangor
   * - 00
     - Contexto de la base y cadena de «transformación» BReq → BR → UC → FR → código
     - Pedagógico, de contexto
     - Ninguna
     - Introduce los demás
     - Sistema «Kaupamex IVR Analytics», BR_011 y sus UC
     - Habla de «metodología de transformación», que FND_06 rechaza (F-15); orden BReq → BR (F-03); cifras (F-05); estructura inexistente (F-07)
     - Nula como autoridad
   * - 01
     - Requisito: declaración verificable de una capacidad (funcional) o cualidad (no funcional) que el sistema debe tener
     - Base del dominio de requisitos
     - IEEE 830
     - Con FR (FND_07) y RNF
     - Requisito frente a deseo y frente a especificación; SMART
     - Cifras de costo sin fuente verificable (F-10)
     - Adoptado en la :doc:`jerarquía, §1 </knowledge-base/foundations/requirements-hierarchy>`
   * - 02
     - Regla de negocio: política, restricción o hecho del dominio que existe sin el sistema y que el sistema debe cumplir
     - Clasificar y escribir BR
     - SBVR
     - Restringe UC y FR
     - Cinco tipos; modalidades; preguntas de elicitación
     - Su plantilla no tiene tipo ni modalidad; sus BR reales incluyen decisiones de diseño (§9)
     - Adoptado con la clasificación BABOK
   * - 03
     - Caso de uso: secuencia de interacciones de un actor con el sistema para un objetivo
     - Estructurar el comportamiento
     - Cockburn, Jacobson, Larman, RUP
     - Origina FR
     - Ejemplos de un modelo de roles anterior (F-08)
     - Porcentajes por técnica de otro producto (F-09)
     - Estructura ya existente (BABOK 10.47)
   * - 04
     - Trazabilidad: capacidad de seguir un requisito desde su origen hasta su verificación, en los dos sentidos
     - Enlaces y cobertura
     - IEEE 830, Wiegers
     - Todos
     - Taxonomía de enlaces, matriz, métricas
     - Cifras incompatibles con FND_00 (F-05)
     - :doc:`Relaciones semánticas </knowledge-base/traceability/semantic-relations>`
   * - 05
     - Jerarquía: niveles de abstracción BR → BReq → UC → FR, con RNF transversal
     - Ordenar los niveles
     - IEEE 830, Wiegers
     - Integra 02, 03, 07
     - Preguntas por nivel
     - Numeración 0 frente a 1 (F-04); ubicación de BReq (F-06); el diagrama rotula BReq como «Objetivos» y FND_10 saca los objetivos de la jerarquía (F-16)
     - Adoptado con «influencia, no derivación»
   * - 06
     - Derivar: hacer explícito lo implícito; los FR ya están dentro del UC
     - Distinguir derivación de transformación
     - Larman, Wiegers
     - UC → FR
     - Responsabilidad única; dirección greenfield o brownfield
     - Supone greenfield (F-11)
     - Adoptado con reconciliación en dos sentidos
   * - 07
     - FR: declaración atómica de UNA capacidad, derivada de un paso de UC
     - Escribir FR
     - IEEE 830, Wiegers; reglas INCOSE
     - Deriva de UC
     - SMART, formato ``FR-[UC].[SEQ]``
     - Sus FR reales no son atómicos (§9); numeración (F-04)
     - Formato ``FR-NN.S``; atomización pendiente
   * - 08
     - Solicitud: documento que abre la tramitación de una petición; requerimiento de subsanación
     - Entrada al backlog
     - ISO 9000, PMBOK 6 y 7, RUP
     - Antes de los requisitos
     - ``sol-NNN`` en ``backlog/pending/``
     - Choque de términos con el producto
     - Adaptado como «solicitud de cambio» (``S-n``)
   * - 09
     - Proceso: actividades que transforman entradas en salidas con valor (qué); procedimiento: forma especificada de hacerlas (cómo)
     - Nombrar artefactos
     - ISO 9000, PMBOK
     - Con FND_10
     - Dueño de proceso; antipatrón
     - Afirmaciones sobre PMBOK 7 (F-12)
     - Adoptado
   * - 10
     - Objetivo de negocio: lo que se apuesta lograr y cómo se sabrá; está fuera de la jerarquía de requisitos
     - Ubicar objetivos
     - PMBOK 7, BPM, OKR
     - Por encima de BReq
     - Objetivo de cobro, OKR de precios
     - Contradice el rótulo de FND_05 (F-16); PMBOK 7
     - Adoptado; contrastado con PMBOK 8

Los fundamentos no se convierten en autoridad de ehangor por reproducirlos: la autoridad es la :doc:`base de conocimiento propia </knowledge-base/foundations/requirements-hierarchy>`.

.. _knowledge-base-research-kaupamex-analysis-11-cadena-metodologica-110-19:

11. Cadena metodológica (1.1.0, §19)
------------------------------------

``Foundation → Methodology → Standard → Template → Work Product → Acceptance Criterion → Verification → Evidence``

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Práctica
     - Cadena demostrada en la referencia
     - Eslabón ausente o roto
   * - Regla de negocio
     - FND_02 → (metodología no localizada) → ``tpl-br.rst`` → BR-013 → «Verificación» de la plantilla → sin verificador encontrado
     - La plantilla no recoge la clasificación del fundamento; la BR real no cumple el fundamento; ningún mecanismo lo detecta
   * - Requisito funcional
     - FND_07 → FND_06 → ``tpl-fr.rst`` → FR-CART-04.01 → criterio «DADO / CUANDO / ENTONCES» → pruebas del producto (no examinadas)
     - Atomicidad exigida por el fundamento y no comprobada
   * - Caso de uso
     - FND_03 → ``requisitos/metodologia/casos-uso-especificacion.rst`` (no leído) → ``tpl-uc.rst`` → UC-CART-04 → criterios Given/When/Then → ``scripts/audit_ucs.py`` (completitud estructural, 1.0.0)
     - La plantilla y el producto tienen estructuras distintas, y el verificador mide completitud, no conformidad con la plantilla
   * - Lección aprendida
     - Lección → regla o gate de Thyrox (según los títulos: L-026 → códigos de salida; L-034 → juez de identificadores)
     - Sin plantilla; la relación lección → control se declara en el texto de los gates de Thyrox, no en un registro

**Equivalente en ehangor:** Fundamento (``foundations/``) → metodología (``methodology/``) → estándar (caso de desarrollo) → estructura fijada por el verificador → producto (catálogos) → criterio de aceptación (UC) → verificación (``check_requirements_model.py``, pruebas) → evidencia (``quality/``). El eslabón «plantilla» no existe por decisión (:ref:`modelo de productos, §1 <knowledge-base-methodology-work-product-model-1-productos-metodologicos>`).

12. Inconsistencias nuevas y lecciones (1.1.0)
----------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Dónde
     - Hallazgo
     - Tratamiento
   * - F-15
     - FND_00 frente a FND_06
     - FND_00 presenta la base como «metodología de transformación» de requisitos; FND_06 sostiene que «transformación» es el término incorrecto
     - ehangor usa «derivación»
   * - F-16
     - FND_05 frente a FND_10
     - El diagrama de FND_05 rotula el nivel 2 (BReq) como «Objetivos»; FND_10 dice que el objetivo de negocio no es ninguno de los cuatro niveles
     - ehangor separa objetivos y BReq
   * - F-17
     - ``requisitos/reglas-negocio/``
     - BR-013 y BR-014 son decisiones de diseño catalogadas como reglas
     - Lección para ehangor: una BR debe existir sin el sistema
   * - F-18
     - ``tpl-uc.rst`` frente a UC-CART-04
     - Estructuras distintas; contrato HTTP en la plantilla de UC
     - ehangor no usa plantillas sin verificador
   * - F-19
     - FR-CART-04.01
     - Seis validaciones y dos pasos en un FR
     - Misma limitación que los FR de paso de ehangor
   * - F-20
     - RNF-PROC-001
     - Práctica del proyecto clasificada como RNF
     - ehangor clasifica SUP-P (proceso) aparte de los RNF

**Lecciones aprendidas de la referencia** (51 títulos inventariados en ``gestion/pm/*/lecciones-aprendidas/``; ninguna leída completa). Su aplicabilidad a ehangor y su transformación en controles están en el :ref:`modelo de verificación, §6 <quality-verification-model-6-lecciones-aprendidas-y-controles>`.

.. _knowledge-base-research-kaupamex-analysis-13-normativa-como-se-establece-aplica-modifica-y-verifica-111:

13. Normativa: cómo se establece, aplica, modifica y verifica (1.1.1)
---------------------------------------------------------------------

Sobre los 54 archivos de ``normativa/`` (todos con estado en el :doc:`inventario </knowledge-base/research/kaupamex-inventory>`):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - En la referencia
     - Evidencia
   * - Estructura
     - Principios → estándares (metodología, catálogos, plantillas) → procedimientos → restricciones
     - ``normativa/index.rst``
   * - Jerarquía
     - El principio rector prevalece sobre estándares, procedimientos y restricciones
     - Principio rector, enunciado
   * - Establecimiento
     - Cada norma declara su origen: una directiva del ejecutor o un episodio medido (``H-*``), con fecha
     - Encabezados «Origen» de los principios y convenciones
   * - Aplicación
     - Por procedimientos con pasos y listas de comprobación, y por plantillas
     - ``procedimientos/``, ``plantillas/``
   * - Modificación
     - Historial de versiones en cada documento; la cláusula 5 exige reevaluar el impacto cuando cambian entradas, dependencias o consumidores, y distingue analizado, implementado, verificado, publicado, integrado y aceptado
     - Principio rector, cláusula 5
   * - Retirada
     - Desactivar con cuatro elementos (cuándo, por qué, sucesor, medición) y dejar la versión nueva al lado
     - Convención de desactivación
   * - Verificación
     - Por gates de Thyrox consumidos por la referencia; la prosa sola se declara insuficiente («Formas probadas», §6)
     - ``learning-by-doing/formas-probadas.rst``
   * - Relación con el gobierno
     - Las decisiones de documentación son ``DEC-DOC-NNN`` en ``gestion/decisiones/index.rst``; las normas citan las decisiones que las originan
     - Índice de decisiones
   * - Estado de cada norma
     - Campo ``:estado:`` con vocabulario no controlado: ``Vigente`` (96 apariciones en base cognitiva y normativa), ``Aprobado`` (73), ``aprobado`` (59), ``en-analisis``, ``Borrador``, ``en-revision``, ``vigente``, ``Historico``, ``Definitivo``…
     - Extracción de metadatos

**Lo que ehangor toma:** la jerarquía principio → estándar → procedimiento, el origen declarado de cada norma, la distinción de la cláusula 5 y los cuatro elementos de la retirada. **Lo que no toma:** el vocabulario de estados sin control (ehangor fija vocabularios y los verifica) y la «versión nueva al lado», que contradice la identidad persistente de la instrucción 1.1.1 (§54): en ehangor un documento con la misma responsabilidad evoluciona en su sitio, con su historial en Git y la declaración de los cuatro elementos cuando algo se retira (:doc:`gestión de configuración </standards/configuration-management>`).

.. _knowledge-base-research-kaupamex-analysis-14-ejemplos-reales-ampliados-111-22:

14. Ejemplos reales ampliados (1.1.1, §22)
------------------------------------------

Complementan los del §9.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Producto
     - Ejemplo
     - Práctica correcta
     - Problema metodológico
     - Tratamiento en ehangor
   * - Objetivo de negocio
     - ``negocio/objetivos/objetivo-cobro-operativo-l0.rst``
     - Resultados clave binarios; justifica por qué es objetivo y no iniciativa: «sobrevive» a las iniciativas
     - —
     - Criterio de ubicación ya adoptado (FND_10)
   * - Trazabilidad
     - ``requisitos/matriz-ucs.rst``
     - Declara cómo se verificó su conteo (un comando)
     - Declara 161 casos de uso «verificados» el 2026-07-04; el árbol actual tiene **209** identificadores ``UC-`` únicos: la matriz quedó atrás del estado real
     - ehangor genera sus matrices y el verificador falla si difieren
   * - Riesgos
     - ``risks-technical-debt/registro-riesgos-y-deuda-tecnica.rst``
     - Identificador, probabilidad e impacto, mitigación
     - Mezcla riesgos y deuda técnica en un registro
     - ehangor separa riesgos (lista de riesgos) y defectos (hallazgos)
   * - Solicitudes
     - ``gestion/pm/backlog/pending/`` (99 ``sol-*``)
     - Estado, origen, evidencia con el comando que la prueba («PROVEN ``find … | wc -l`` = 0»)
     - Muchas son tareas técnicas o decisiones de diseño («adoptar arquitectura server-service», «evaluar TypeScript»), no peticiones de necesidad
     - ehangor reserva ``S-n`` para solicitudes del Responsable
   * - Decisiones
     - ``gestion/decisiones/index.rst`` (``DEC-DOC-*``)
     - Fecha, contexto, decisión; separa decisiones de documentación de las técnicas
     - La plantilla de ADR existe dos veces: ``gestion/plantilla-adr.rst`` y ``normativa/estandares/plantillas/tpl-adr.rst``
     - ehangor tiene un formato de ADR y un registro de decisiones
   * - Hallazgos
     - Citados como ``H-DOCS-NNN`` desde solicitudes y lecciones
     - Cada hallazgo se cita desde lo que origina
     - Formatos de identificador heterogéneos entre lecciones
     - Registro ``H-n`` único
   * - Modelos de dominio, procesos, estados, interacciones
     - Solo como plantilla (``tpl-proceso-bpmn.rst``) y como secciones dentro de los UC
     - —
     - No se localizó en lo examinado un modelo de dominio o de estados independiente de los UC
     - ehangor los tiene como productos propios en ``analysis/``

.. _knowledge-base-research-kaupamex-analysis-15-cadena-metodologica-con-procedimiento-111-23:

15. Cadena metodológica con procedimiento (1.1.1, §23)
------------------------------------------------------

``Foundation → Methodology → Standard → Procedure → Template → Work Product → Criterion → Verification → Evidence``

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Práctica
     - Relaciones explícitas
     - Implícitas
     - Ausentes o rotas
   * - Caso de uso
     - FND_03 → ``proc-documentar-caso-uso-nuevo.rst`` («Paso 1 — Copiar y renombrar la plantilla») → ``tpl-uc.rst`` → UC-CART-04
     - Criterio Given/When/Then del UC → pruebas ``TST-FR-*``
     - La plantilla y el producto tienen estructuras distintas (F-18); el riesgo RSK-001 declara 292 pruebas ``TST-FR-*`` pendientes, así que la verificación no existe para esa cadena
   * - Requisito funcional
     - FND_06, FND_07 → ``tpl-fr.rst`` → FR-CART-04.01
     - ``proc-tdd.rst`` («Marcar tests con ID de FR») → evidencia
     - Atomicidad sin verificador (F-19)
   * - Solicitud
     - FND_08 → ``proc-gestion-backlog.rst`` → ``sol-*``
     - —
     - Se usa para tareas y decisiones, no solo para peticiones
   * - Norma
     - Principio → convención → gate de Thyrox
     - La lección que la origina
     - Vocabulario de estados sin verificador
   * - Retirada de un artefacto
     - Convención de desactivación → declaración de cuatro elementos
     - —
     - Choca con la identidad persistente de ehangor

No se crean relaciones para completar la cadena: donde falta un eslabón, se registra.

.. _knowledge-base-research-kaupamex-analysis-16-lecciones-aprendidas-clasificadas-111-24:

16. Lecciones aprendidas clasificadas (1.1.1, §24)
--------------------------------------------------

Fuente: títulos de las 51 lecciones de ``gestion/pm/*/lecciones-aprendidas/``, «Formas probadas» y docstrings de Thyrox. **Control ejecutable** si el defecto es determinista; **revisión semántica** si requiere interpretación.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Antecedente
     - Lección
     - Aplicabilidad a ehangor
     - Tipo de control
     - Control en ehangor
   * - Autoridades duplicadas (F-05; plantilla de ADR duplicada)
     - Un contenido, una autoridad
     - Aplicable
     - Ejecutable para tablas generadas; revisión para prosa
     - Tablas generadas comparadas; matriz de cumplimiento única
   * - Referencias rotas y cambios de rutas (``check_rst_toctree.py``: 640 archivos movidos)
     - Una reorganización necesita un detector previo
     - Aplicable a ``docs/`` → ``doc/``
     - Ejecutable
     - Enlaces del verificador y Sphinx ``-W``; inventario de dependencias de rutas
   * - Errores de formato (``sol-029`` unificar subrayados RST)
     - La sintaxis se verifica con la herramienta real
     - Aplicable al pasar a RST
     - Ejecutable
     - Sphinx ``-W``
   * - Verificadores que no usan Sphinx (``check_rst_sintaxis.py``: filtro que dio OK con cuatro defectos)
     - Medir con el motor real
     - Aplicable
     - Ejecutable
     - La construcción real de Sphinx es el gate
   * - Poblaciones vacías (``reach.py``)
     - Una población vacía rehúsa
     - Aplicable
     - Ejecutable
     - Verificador del modelo e inventario de referencias (código 2)
   * - Filtros que ocultan defectos (L-026: código de ``head``)
     - El código se conserva antes de presentar
     - Aplicable
     - Ejecutable en scripts; revisión en comandos manuales
     - Scripts de búsqueda y de inventario conservan el código
   * - Conteos incorrectos (matriz de 161 frente a 209 UC)
     - Todo conteo declara su comando y se regenera
     - Aplicable
     - Ejecutable
     - Conteos generados por el verificador
   * - Afirmaciones de ausencia (L-006, L-027)
     - Población, patrón y alcance
     - Aplicable
     - Revisión semántica con instrumento
     - Procedimiento de ausencia
   * - Deriva entre estado declarado y real (matriz-ucs; L-015 rama sin ``fetch``)
     - Lo declarado se vuelve a medir
     - Aplicable
     - Ejecutable para lo generado; revisión para lo declarado a mano
     - Verificación del HEAD y de la rama remota en cada recuperación
   * - Pérdida de evidencia (L-025; OAIS: el crudo se versiona)
     - La evidencia citada se versiona
     - Aplicable
     - Ejecutable (evidencia versionada)
     - :ref:`Política de evidencia <quality-verification-model-9-politica-de-evidencia>`
   * - Duplicación de mecanismos (L-030)
     - Mirar el árbol antes de crear
     - Aplicable
     - Revisión
     - Paso «¿existe ya?» del procedimiento de repositorios
   * - Confusión entre investigación y requisitos
     - Un hallazgo no es una obligación
     - Aplicable
     - Revisión
     - Metodología de investigación externa, §1
   * - Confusión entre análisis y diseño (BR-013, BR-014, ``metodologia-oop-uc.rst``)
     - Una regla existe sin el sistema; el UC no lleva diseño
     - Aplicable
     - Revisión
     - Criterios de FR; clasificación de BR

17. Contradicciones y duplicaciones nuevas (1.1.1)
--------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Dónde
     - Hallazgo
     - Tratamiento
   * - F-21
     - ``requisitos/matriz-ucs.rst``
     - 161 casos de uso declarados frente a 209 identificadores reales
     - ehangor genera sus conteos
   * - F-22
     - ``gestion/plantilla-adr.rst`` y ``normativa/estandares/plantillas/tpl-adr.rst``
     - Dos plantillas de ADR
     - Una autoridad por producto
   * - F-23
     - Metadatos ``:estado:``
     - Vocabulario sin control (mayúsculas, sinónimos, valores compuestos)
     - Vocabularios fijos y verificados
   * - F-24
     - Convención de desactivación frente a la instrucción 1.1.1
     - «Versión nueva al lado» frente a identidad persistente
     - Se adoptan los cuatro elementos, no la duplicación
   * - F-25
     - ``bpm/``, ``cosmic/``, ``oais/``
     - Corpus bruto y síntesis del mismo contenido
     - Duplicación **deliberada** y declarada (el índice de OAIS la justifica): no es un defecto
   * - F-26
     - ``uml/``
     - Adapta solo las Horas 1 a 13; GRAPPLE (Hora 15) no está adaptado
     - ehangor usa el libro
