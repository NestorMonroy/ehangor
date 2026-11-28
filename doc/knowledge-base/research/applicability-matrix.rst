.. _knowledge-base-research-applicability-matrix:

================================
Matriz canónica de aplicabilidad
================================

:Responsabilidad: registrar, para cada fundamento, estándar, plantilla, técnica, procedimiento, producto de trabajo, verificador o mecanismo de las referencias, si ehangor adopta la práctica, adapta el conocimiento, traslada la implementación, conserva su mecanismo propio, lo sustituye, conserva el conocimiento como consulta, lo pospone o no lo aplica, con su justificación y sus condiciones.
:Estado: establecida en la instrucción ehangor 1.1.0 (§58 a §60), 2026-11-27; actualizada en la 1.1.1 (§81 a §83) con los elementos 40 a 60, las dimensiones «Estado de investigación» y «Cobertura» (§5) y la reclasificación del 39; reconciliada en la 1.2.0 (§21) con el vocabulario vigente, la reclasificación de cada elemento y los elementos 61 a 63; revisada en la 1.3.0 (§38, §45 y §46) con la disposición vigente de reutilización y las decisiones documentales del §50 (elementos 28, 29, 31, 41, 44, 45 y 52). Es la única matriz de aplicabilidad: no hay una por instrucción. **Todas las clasificaciones son preliminares** salvo las marcadas como cualificadas en la dimensión «Cualificación».
:Fuentes: :doc:`análisis de kaupamex-docs </knowledge-base/research/kaupamex-analysis>` (``8fa9ef9bf46bf72ac2ffdb6468123b1a3e86cc4f``), :doc:`análisis de Thyrox </knowledge-base/research/thyrox-analysis>` (``59dfd027bc8a3103f121054c9e2ee11496850be7`` y, desde la 1.1.1, ``5bc5c6b295c8b698eb036af748a14dfc45044807``), :doc:`análisis de Sphinx </knowledge-base/research/sphinx-analysis>` (``035a07c32c3241fd3356f4d827800c1f88525272``), :doc:`integración de marcos </knowledge-base/methodology/framework-integration>`.

.. _knowledge-base-research-applicability-matrix-1-clasificaciones-y-dimensiones:

1. Clasificaciones y dimensiones
--------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clasificación
     - Significado (vigente desde la 1.2.0, §21)
   * - ``ADOPT``
     - Adoptar una práctica, principio o convención
   * - ``ADAPT``
     - Adaptar conocimiento o mecanismos al contexto propio
   * - ``PORT``
     - Trasladar una implementación pertinente y sus pruebas. Autorizado para el material propio o con derechos del Responsable; un componente de terceros, según su licencia (1.3.0, §38). Antecedente: de la 1.2.0 a la 1.2.1, «solo con licencia que lo autorice» (``b3ca72e``)
   * - ``PRESERVE``
     - Conservar un mecanismo propio existente
   * - ``SUPERSEDE``
     - Sustituir justificadamente un mecanismo propio
   * - ``REFERENCE``
     - Conservar conocimiento de consulta
   * - ``DEFER``
     - Posponer la aplicación, con su condición explícita
   * - ``NOT_APPLICABLE``
     - Inaplicabilidad fundamentada
   * - ``NOT_EVALUATED``
     - Evaluación pendiente

``DEFER`` lleva siempre su condición; ``NOT_EVALUATED`` no la tiene porque no se ha analizado. ``ADOPT``, ``ADAPT`` y ``PORT`` no significan que el elemento ya esté integrado: eso lo dice la dimensión «Implementación». La relación entre estas clasificaciones y las acciones del proceso de incorporación está en la :ref:`investigación externa, §10 <knowledge-base-methodology-external-research-10-proceso-de-incorporacion-de-conocimiento-120-20>`. Ninguna condición de adopción depende de Thyrox como dependencia: Thyrox es una referencia, no un Provider (:ref:`análisis de Thyrox, §11 <knowledge-base-research-thyrox-analysis-11-naturaleza-de-la-referencia-120-18-y-22>`).

**Reconciliación de** ``REUSE`` **e** ``INTEGRATE`` **(1.2.0, §21).** La 1.1.0 y la 1.1.1 usaban ``REUSE`` («reutilización directa fundamentada») e ``INTEGRATE`` («consumo mediante una interfaz existente»). No se sustituyeron mecánicamente; se analizó qué significaban en cada registro:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clasificación histórica
     - Registros
     - Qué representaba
     - Clasificación vigente
   * - ``REUSE``
     - 18 (Sphinx y Furo fijados)
     - ehangor eligió en la 1.0.0 la misma herramienta y la práctica de fijar sus versiones; no reutiliza nada de la referencia
     - ``ADOPT``
   * - ``REUSE``
     - 24 (técnicas de BABOK)
     - Las técnicas se aplican como las define la guía
     - ``ADOPT``
   * - ``REUSE``
     - 25 (prácticas de PMBOK 8)
     - Las prácticas se aplican a través de la adaptación del caso de desarrollo (por ejemplo, el cronograma como iteraciones delimitadas por alcance)
     - ``ADAPT``
   * - ``INTEGRATE``
     - Ningún registro con ese valor
     - Se usaba como **destino condicionado**: las aprobaciones «Pendiente (decisión sobre Thyrox)» de 28, 31, 32, 39 y 41, la condición «Thyrox como dependencia de verificación» de 28 y «candidato más claro a ``INTEGRATE``» de 32, es decir, consumir mecanismos de Thyrox como dependencia permanente
     - Eliminado: cada uno de esos registros se reclasificó por la necesidad de ehangor y con solución propia (§3)

``INTEGRATE`` no se conserva: su único significado era la dependencia de un Provider, que la 1.2.0 prohíbe.

**Dimensiones independientes** (no se mezclan en una sola clasificación):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dimensión
     - Valores
   * - Aplicabilidad
     - Las nueve clasificaciones anteriores
   * - Implementación
     - Implementado · Parcial · No implementado · No procede
   * - Cualificación
     - Cualificado (con pruebas o uso verificado) · Preliminar · No cualificado
   * - Aprobación
     - Aprobado · Pendiente · No requiere
   * - Prioridad
     - Ahora · 1.2.0 · 1.3.0 · Posterior · —
   * - Evidencia
     - Disponible · Parcial · Ausente
   * - Estado de investigación (1.1.1)
     - ``NOT_EXAMINED`` · ``PARTIALLY_EXAMINED`` · ``EXAMINED`` · ``RECONCILED`` · ``QUALIFIED`` · ``EXCLUDED`` · ``BLOCKED`` (§5)
   * - Cobertura (1.1.1)
     - Examinado / población, con su denominador (§5)

**Reconciliación con la 1.0.0.** La matriz de reutilización de la 1.0.0 usaba ADAPTAR, DESCARTAR, REFERENCIA, DIFERIR y EXCLUIR. Correspondencia: ADAPTAR → ``ADAPT``; DIFERIR → ``DEFER``; DESCARTAR y EXCLUIR → ``NOT_APPLICABLE`` (con su motivo); REFERENCIA → ``PRESERVE`` cuando ehangor tiene su propio mecanismo para lo mismo, y ``NOT_EVALUATED`` cuando solo se consultó. *(Desde la 1.2.0, REFERENCIA corresponde a* ``REFERENCE`` *cuando el conocimiento se conserva como consulta.)*

.. _knowledge-base-research-applicability-matrix-2-identificacion-y-contrato:

2. Identificación y contrato
----------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - #
     - Elemento
     - Tipo
     - Fuente y ruta
     - Responsabilidad y contrato
     - Dependencias y autoridad
     - Evidencia inspeccionada y limitaciones
   * - 1
     - FND_01 Concepto de requisito
     - Fundamento
     - kaupamex ``base-cognitiva/fundamentos/fnd-01-…``
     - Definir requisito verificable
     - IEEE 830 (declarado)
     - Leído completo; fuente no comprobada
   * - 2
     - FND_02 Reglas de negocio
     - Fundamento
     - ``fnd-02-…``
     - Tipos y modalidades de BR
     - SBVR
     - Leído completo
   * - 3
     - FND_04 Trazabilidad
     - Fundamento
     - ``fnd-04-…``
     - Enlaces y cobertura
     - IEEE 830, Wiegers
     - Leído completo
   * - 4
     - FND_05 Jerarquía
     - Fundamento
     - ``fnd-05-…``
     - Niveles BR → BReq → UC → FR
     - FND_02, FND_07
     - Leído completo; contradicciones F-03 a F-06, F-16
   * - 5
     - FND_06 Derivación
     - Fundamento
     - ``fnd-06-…``
     - Derivar frente a transformar
     - FND_07
     - Leído completo; supone greenfield
   * - 6
     - FND_07 Requisitos funcionales
     - Fundamento
     - ``fnd-07-…``
     - FR atómico
     - FND_06
     - Leído completo; sus FR reales no lo cumplen
   * - 7
     - FND_08 Solicitud
     - Fundamento
     - ``fnd-08-…``
     - Entrada al backlog
     - —
     - Leído completo
   * - 8
     - FND_09 Proceso y procedimiento
     - Fundamento
     - ``fnd-09-…``
     - Distinguir qué y cómo
     - ISO 9000
     - Leído completo
   * - 9
     - FND_10 Objetivos
     - Fundamento
     - ``fnd-10-…``
     - Objetivo fuera de la jerarquía
     - PMBOK 7
     - Leído completo
   * - 10
     - FND_00 Contexto
     - Fundamento histórico
     - ``fnd-00-…``
     - Contexto pedagógico
     - —
     - Leído completo; F-15
   * - 11
     - FND_03 Casos de uso
     - Fundamento
     - ``fnd-03-…``
     - Estructura de UC
     - Cockburn, Jacobson, Larman, RUP
     - Leído completo
   * - 12
     - Estructura normativa
     - Estándar
     - kaupamex ``normativa/index.rst``
     - Principios → estándares → procedimientos → restricciones; el principio prevalece
     - —
     - 10 de 54 archivos leídos o muestreados
   * - 13
     - Principio rector (análisis antes de ejecución)
     - Principio
     - ``normativa/principios/principio-rector-rup-arquitectura.rst``
     - El análisis RUP-arquitectónico gobierna; el estado heredado incorrecto se corrige
     - —
     - Muestreado
   * - 14
     - Plantillas ``tpl-br``, ``tpl-fr``, ``tpl-uc``
     - Plantilla
     - ``normativa/estandares/plantillas/``
     - Moldes de artefactos
     - Sin verificador encontrado
     - 3 de 16; los productos reales se apartan
   * - 15
     - Procedimientos ``proc-*``
     - Procedimiento
     - ``normativa/procedimientos/``
     - 12 procedimientos
     - —
     - Solo nombres
   * - 16
     - Lecciones aprendidas
     - Hallazgo
     - ``gestion/pm/*/lecciones-aprendidas/``
     - Prevención
     - Gates de Thyrox
     - 51 títulos; ninguna leída completa
   * - 17
     - ``audit_ucs.py``
     - Verificador
     - kaupamex ``scripts/``
     - Completitud estructural de UC
     - —
     - Leído en la 1.0.0
   * - 18
     - Sphinx y Furo fijados
     - Mecanismo
     - kaupamex ``conf.py``, ``pyproject.toml``
     - Construir el sitio
     - uv
     - 1.0.0 y 1.1.0
   * - 19
     - ``plantuml_cached.py``
     - Mecanismo
     - kaupamex ``source/``
     - SVG prerenderizados sin Java
     - ``sphinxcontrib.plantuml``
     - Docstring
   * - 20
     - Corpus COSMIC
     - Técnica
     - kaupamex ``base-cognitiva/cosmic/``
     - Dimensionamiento funcional
     - —
     - 2 de 13 archivos
   * - 21
     - OAIS
     - Referencia de dominio
     - ``base-cognitiva/oais/``
     - Preservación
     - —
     - Inventariado
   * - 22
     - BPM y modelado de negocios
     - Metodología
     - ``base-cognitiva/bpm/``, ``modelado-negocios/``
     - Procesos y BPMN
     - —
     - Inventariado
   * - 23
     - Áreas de dominio ajeno y de herramientas de agentes
     - —
     - ERP, Odoo, OAuth, ``*-claude-code/``, ``harness-engineering/``
     - Ajenas al producto
     - —
     - Inventariadas
   * - 24
     - Técnicas de BABOK
     - Técnica
     - BABOK v3 (copia entregada)
     - Análisis de negocio
     - —
     - Encabezados comprobados
   * - 25
     - Prácticas de PMBOK 8
     - Metodología
     - PMBOK 8 (copia entregada)
     - Gobierno y valor
     - —
     - Encabezados comprobados
   * - 26
     - GRAPPLE
     - Metodología
     - *UML en 24 horas*, Hora 15
     - Actividades de análisis
     - UML
     - Copia OCR
   * - 27
     - Kruchten 4+1, Rozanski y Woods
     - Metodología
     - No disponibles
     - Vistas y perspectivas
     - —
     - Sin texto
   * - 28
     - ``check_rst_toctree.py``
     - Verificador
     - Thyrox ``src/verify/``
     - Entradas rotas y huérfanos en RST
     - ``paths``, ``THYROX_ROOT`` (en la referencia)
     - 19 / 19 pruebas; leído completo en la 1.2.0
   * - 29
     - ``check_rst_referencias.py``, ``check_rst_sintaxis.py``
     - Verificador
     - Ídem
     - ``:ref:``, ``:doc:`` y sintaxis con Sphinx real
     - ``paths``; Sphinx
     - Docstrings
   * - 30
     - ``check_rst_convenciones.py``
     - Verificador
     - Ídem
     - Autor canónico y tablas
     - ``paths``
     - Docstring
   * - 31
     - ``commit_identity.py``
     - Verificador
     - Ídem
     - Identidad de commit declarada
     - ``paths``, git
     - 15 / 15 pruebas
   * - 32
     - ``check_identifier_language.py``
     - Verificador
     - Ídem
     - Idioma de identificadores
     - ``paths``; parámetros del consumidor
     - 25 / 25 pruebas
   * - 33
     - ``check_evidence_tracked.py``
     - Verificador
     - Ídem
     - Evidencia citada y versionada
     - git
     - Docstring
   * - 34
     - ``check-ids-duplicados.sh``
     - Verificador
     - Ídem
     - Identificadores únicos
     - Tablero
     - Docstring
   * - 35
     - ``check_absence_claim.py``
     - Verificador
     - Ídem
     - Comentarios de ausencia en TypeScript
     - —
     - 16 / 19 (3 fallos del entorno)
   * - 36
     - ``check_veredicto_de_gate.py``
     - Verificador
     - Ídem
     - Rechazo convertido en 0 en shell
     - —
     - Docstring
   * - 37
     - ``check_githooks_activos.py``, ``commit_message.py``, ``check_test_home_isolation.py``, ``check_generator_determinism.py``
     - Verificador
     - Ídem
     - Hooks activos; ancho del mensaje; aislamiento de pruebas; determinismo
     - Varios
     - 15 / 15 y 8 / 9 pruebas; resto por docstring
   * - 38
     - ``check_premise_drift.py``
     - Verificador
     - Ídem
     - Deriva de premisas contra una línea base
     - Detector de premisas
     - Docstring
   * - 39
     - ``paths/reach.py`` e ``install.sh``
     - Mecanismo
     - Thyrox ``src/paths/``, raíz
     - Raíces declaradas una vez; ``THYROX_ROOT`` en el ``.env`` del consumidor
     - —
     - Docstrings
   * - 40
     - ``check_declared_state_drift.py``
     - Verificador
     - Thyrox, rama de recuperación, ``src/verify/``
     - Candidatos de estado declarado caducado
     - ``source/gestion/pm``
     - 7 / 7 pruebas
   * - 41
     - ``check_baseline_paths.py``
     - Verificador
     - Ídem
     - Rutas de una línea base que ya no resuelven
     - Líneas base
     - 4 / 4 pruebas
   * - 42
     - ``check_same_stem_code.py``
     - Verificador
     - Ídem
     - Dos archivos de código con el mismo *stem*
     - git
     - 10 / 10 aserciones
   * - 43
     - ``check_claimed_paths.py``, ``check_execute_now.py``, ``check_integration_scope.py``
     - Verificador
     - Ídem
     - Coordinación de varios trabajadores
     - Registros de Thyrox
     - Docstrings
   * - 44
     - Raíz ``doc/`` con ``conf.py`` y ``SOURCEDIR = .``
     - Práctica
     - Sphinx, ``doc/Makefile``, ``doc/conf.py``
     - Fuente y configuración en una raíz
     - Sphinx
     - Leído completo
   * - 45
     - Un directorio de salida ``doc/_build/``
     - Práctica
     - Sphinx, ``Makefile``, ``.gitignore``; CI usa otro
     - Salida única ignorada
     - —
     - Leído completo
   * - 46
     - ``nitpicky`` con excepciones individuales
     - Práctica
     - Sphinx, ``doc/conf.py``
     - Referencias estrictas; 82 excepciones con su motivo
     - Sphinx
     - Leído completo
   * - 47
     - Etiquetas explícitas estables
     - Práctica
     - Sphinx, ``doc/`` (155 etiquetas)
     - Identidad para ``:ref:``
     - Sphinx
     - Recuento
   * - 48
     - Redirecciones de páginas movidas
     - Práctica
     - Sphinx, ``build_redirects`` de ``conf.py``
     - Conservar direcciones publicadas
     - Sitio publicado
     - Leído completo
   * - 49
     - Registro vivo sin versión y registros cerrados con versión
     - Práctica
     - Sphinx, ``CHANGES.rst`` y ``doc/changes/``
     - Separar lo vigente de lo histórico
     - —
     - Leído
   * - 50
     - Inclusión de autoridades de la raíz
     - Práctica
     - Sphinx, ``include::`` de ``AUTHORS.rst``, ``CHANGES.rst``…
     - Una autoridad, sin copias
     - —
     - Leído
   * - 51
     - Glosario con ``glossary`` y ``:term:``
     - Práctica
     - Sphinx, ``doc/glossary.rst`` (15 términos)
     - Navegación del vocabulario
     - Sphinx
     - Leído completo
   * - 52
     - PlantUML con salida versionada y su receta
     - Práctica
     - Sphinx, ``doc/_static/translation.puml`` y ``Makefile``
     - Diagrama editable y salida comprobable
     - PlantUML
     - Leído
   * - 53
     - Evaluar cambios con análisis de impacto
     - Técnica
     - BABOK v3, 5.4
     - Impacto antes de aprobar un cambio
     - Trazabilidad
     - Propósito y elementos leídos
   * - 54
     - Aprobación registrada
     - Técnica
     - BABOK v3, 5.5
     - Saber qué está aprobado
     - Roles
     - Propósito y elementos leídos
   * - 55
     - Línea base como versión aprobada
     - Concepto
     - PMBOK 8, glosario
     - Base de comparación que cambia por control formal
     - Control de cambios
     - Definición leída
   * - 56
     - Plan y actividades de gestión de configuración
     - Práctica
     - PMBOK 8 (plan de gestión de configuración; actividades)
     - Identificar, registrar, verificar y auditar elementos
     - —
     - Definiciones leídas
   * - 57
     - Multiplicidades en el modelo de dominio
     - Técnica
     - *UML en 24 horas*, Hora 17 (figura 17.6)
     - Reglas estructurales del dominio
     - UML
     - Inspección visual
   * - 58
     - Identidad por evento desencadenante
     - Criterio
     - COSMIC 5.0, guía de formato de requisitos, §2.2
     - Identidad independiente de la posición
     - Atomización
     - Leído en la referencia
   * - 59
     - «¿Sobrevive a la iniciativa que lo produjo?»
     - Criterio
     - kaupamex, ``clasificacion-documental-por-tipo.rst``
     - Separar canónico de histórico
     - —
     - Leído
   * - 60
     - RUP
     - Metodología
     - No disponible
     - Proceso iterativo
     - —
     - Sin texto
   * - 61
     - ``check_unbounded_pipe.py``
     - Verificador
     - Thyrox, rama de recuperación, ``src/verify/``
     - Escritor sin fin con consumidor que corta bajo ``pipefail``
     - Ninguna
     - 59 / 59 aserciones (1.2.0)
   * - 62
     - ``check_reference_root_resolution.py``
     - Verificador
     - Ídem
     - Rutas a *addons* de Odoo compuestas a mano
     - Raíces de Kaupamex (``KAUPAMEX_ROOT``)
     - Suite no ejecutable fuera del entorno de Thyrox
   * - 63
     - Arquitectura hexagonal (puertos y adaptadores)
     - Estilo de arquitectura
     - kaupamex ``base-cognitiva/hexagonal-architecture/index.rst``
     - Separar el dominio de sus mecanismos mediante puertos
     - —
     - Título y encabezados (1.2.0)

.. _knowledge-base-research-applicability-matrix-3-decision:

3. Decisión
-----------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - #
     - Equivalente en ehangor y brecha
     - Aplicabilidad
     - Implementación
     - Cualificación
     - Aprobación
     - Prioridad
     - Evidencia
     - Justificación, condiciones de adopción, pruebas e impacto
   * - 1
     - Jerarquía, §1
     - ``ADAPT``
     - Implementado
     - Preliminar
     - No requiere
     - —
     - Disponible
     - Sin las cifras de costo sin fuente
   * - 2
     - Reglas de negocio y clasificación
     - ``ADAPT``
     - Implementado
     - Preliminar
     - Clasificación pendiente (PR-07)
     - 1.4.0
     - Disponible
     - Convive con la clasificación de BABOK
   * - 3
     - Relaciones semánticas
     - ``ADAPT``
     - Implementado
     - Preliminar
     - No requiere
     - —
     - Disponible
     - Reconciliado en la 1.1.0
   * - 4
     - Jerarquía, §2 y §3
     - ``ADAPT``
     - Implementado
     - Preliminar
     - No requiere
     - —
     - Disponible
     - Influencia, no derivación
   * - 5
     - Jerarquía, §5
     - ``ADAPT``
     - Implementado
     - Preliminar
     - No requiere
     - —
     - Disponible
     - Reconciliación en dos sentidos
   * - 6
     - Catálogo de FR (de paso)
     - ``ADAPT``
     - Parcial
     - No cualificado (FR de paso)
     - Pendiente (PR-05)
     - 1.5.0
     - Disponible
     - Requiere la atomización con los criterios de la 1.1.0
   * - 7
     - Registro de solicitudes y hallazgos
     - ``ADAPT``
     - Implementado
     - Preliminar
     - No requiere
     - —
     - Disponible
     - «Solicitud de cambio»
   * - 8
     - Proceso y valor
     - ``ADAPT``
     - Implementado
     - Preliminar
     - No requiere
     - —
     - Disponible
     - —
   * - 9
     - Objetivos de negocio
     - ``ADAPT``
     - Implementado
     - Preliminar
     - Objetivos pendientes (PR-06)
     - 1.4.0
     - Disponible
     - Contrastado con PMBOK 8
   * - 10
     - —
     - ``NOT_APPLICABLE``
     - No procede
     - —
     - No requiere
     - —
     - Disponible
     - Histórico y contradictorio
   * - 11
     - Especificaciones de UC
     - ``PRESERVE``
     - Implementado
     - Cualificado (verificador y pruebas)
     - No requiere
     - —
     - Disponible
     - ehangor ya tiene estructura verificada
   * - 12
     - Gobierno y caso de desarrollo; no hay área normativa
     - ``ADAPT``
     - No implementado
     - Preliminar
     - Pendiente
     - 1.2.0
     - Parcial
     - Separar principios, estándares y procedimientos si su volumen lo justifica (:ref:`estrategia documental, §7 <engineering-documentation-strategy-7-organizacion-documental-candidata-110>`)
   * - 13
     - Instrucciones y gobierno
     - ``NOT_EVALUATED``
     - —
     - —
     - —
     - 1.2.0
     - Parcial
     - Requiere leerlo completo; su cláusula «el estado heredado incorrecto se corrige en el caso actual» coincide con la práctica de la 1.1.0
   * - 14
     - Estructura fijada por el verificador
     - ``NOT_APPLICABLE`` como plantillas sueltas
     - No procede
     - —
     - No requiere
     - —
     - Disponible
     - Sin verificador, la plantilla y el producto divergen (F-18)
   * - 15
     - Procedimientos de ``engineering/``
     - ``NOT_EVALUATED``
     - —
     - —
     - —
     - 1.2.0
     - Ausente
     - Solo se leyeron sus nombres
   * - 16
     - :ref:`Modelo de verificación, §6 <quality-verification-model-6-lecciones-aprendidas-y-controles>`
     - ``ADAPT``
     - Parcial (4 controles ejecutables, el resto con procedimiento)
     - Preliminar
     - No requiere
     - Ahora
     - Parcial
     - Solo las lecciones con evidencia de aplicabilidad; ninguna leída completa
   * - 17
     - ``check_requirements_model.py``
     - ``PRESERVE``
     - Implementado
     - Cualificado
     - No requiere
     - —
     - Disponible
     - Más amplio que la referencia
   * - 18
     - Sistema documental de ehangor (Sphinx 8.2.3 y Furo fijados en el grupo ``docs``)
     - ``ADOPT`` (antes ``REUSE``)
     - Implementado
     - Cualificado (construcción con ``-W`` y pruebas)
     - No requiere
     - —
     - Disponible
     - Práctica adoptada en la 1.0.0: la misma herramienta con versiones fijadas. Sphinx es aquí una **herramienta usada**; su repositorio como referencia son los elementos 44 a 52
   * - 19
     - No existe
     - ``DEFER``
     - No implementado
     - No cualificado
     - Pendiente
     - 1.3.0
     - Parcial
     - Solo si se adopta PlantUML; condición: renderizado reproducible sin Java en la construcción o con versión fijada
   * - 20
     - No existe
     - ``DEFER``
     - No implementado
     - No cualificado
     - Pendiente
     - Posterior
     - Parcial
     - Requiere FR atómicos y una decisión de dimensionar
   * - 21
     - Retención (SUP-D01, SUP-D03)
     - ``DEFER``
     - No implementado
     - No cualificado
     - Pendiente
     - Posterior
     - Ausente
     - Posible insumo para la preservación
   * - 22
     - Modelo de procesos (diagramas de actividades)
     - ``NOT_EVALUATED``
     - —
     - —
     - —
     - Posterior
     - Ausente
     - Solo inventariado
   * - 23
     - —
     - ``NOT_APPLICABLE``
     - No procede
     - —
     - No requiere
     - —
     - Disponible
     - ERP, Odoo y OAuth: inaplicabilidad demostrada; herramientas de agentes y *harness engineering*: exclusión del alcance actual. Detalle por elemento y por categoría en el :ref:`inventario de kaupamex-docs, §2 <knowledge-base-research-kaupamex-inventory-2-frontera-de-continuacion>`
   * - 24
     - Integración de marcos, §7
     - ``ADOPT`` (antes ``REUSE``)
     - Implementado
     - Preliminar
     - No requiere
     - —
     - Disponible
     - Técnicas aplicadas como las define la guía, con número comprobado
   * - 25
     - Integración de marcos, §8
     - ``ADAPT`` (antes ``REUSE``)
     - Implementado
     - Preliminar
     - No requiere
     - —
     - Disponible
     - Las prácticas se aplican mediante la adaptación del caso de desarrollo (cronograma → iteraciones delimitadas por alcance, ADR-0023)
   * - 26
     - :doc:`GRAPPLE </knowledge-base/methodology/grapple>`
     - ``ADAPT``
     - Implementado
     - Preliminar
     - No requiere
     - —
     - Parcial (OCR)
     - Iterativo, sin cascada
   * - 27
     - Clasificación de la arquitectura
     - ``DEFER``
     - Parcial (solo vocabulario)
     - No cualificado
     - No requiere
     - Posterior
     - Ausente
     - Para la cualificación arquitectónica posterior
   * - 28
     - ``tools/documentation/check_toctree.py``, propio (1.2.0)
     - ``ADAPT`` (antes ``DEFER`` condicionado a Thyrox)
     - Implementado; no conectado a ``run_checks.py``
     - Preliminar (23 pruebas y tres controles de anulación; falta ejecutarse en el flujo)
     - No requiere
     - Ahora
     - Disponible
     - Necesidad: condición 2 del §5 de la estrategia documental. Diseño propio con raíz por argumento (``docs/source/`` hasta la 1.3.0, ``doc/`` desde entonces), MyST y RST (:ref:`Thyrox, §14 <knowledge-base-research-thyrox-analysis-14-resolucion-propia-de-la-raiz-documental-y-de-la-navegacion-120-27-y-28>`). Se conserva porque es suficiente y está probado (1.3.0, §47; :ref:`Thyrox, §16 <knowledge-base-research-thyrox-analysis-16-disposicion-vigente-de-reutilizacion-130-38-39-y-45-a-47>`); en la 1.2.0 la razón de no trasladar fue la licencia, que ya no rige. Condición pendiente: conectarlo a la orquestación de gates
   * - 29
     - ``check_requirements_model.py`` (enlaces y anclas) y construcción con ``-W``
     - ``DEFER`` (referencias); la sintaxis queda cubierta por ``PRESERVE`` de la construcción con el motor real
     - No implementado
     - No cualificado
     - Pendiente
     - 1.3.0
     - Parcial
     - Condición: primer documento RST (piloto de la estrategia documental) y lector RST del verificador propio; la solución se elige por necesidad y costo entre trasladar, adaptar o ampliar ``check_links.py`` (1.3.0, §40). Ya no depende de la raíz ``source/`` de Thyrox
   * - 30
     - —
     - ``NOT_APPLICABLE``
     - No procede
     - —
     - No requiere
     - —
     - Disponible
     - Convenciones de Kaupamex
   * - 31
     - No existe: la identidad no se verifica
     - ``DEFER``
     - No implementado
     - Preliminar (15 / 15 en la referencia)
     - Pendiente
     - 1.2.0
     - Disponible
     - Brecha sin defecto observado (31 commits con la identidad declarada y 0 remolques). Condición: que la normativa propia fije la identidad como norma; en los hooks de ehangor (``git var GIT_AUTHOR_IDENT`` y ``GIT_COMMITTER_IDENT``), sin ``paths.reach``; trasladar ``commit_identity.py`` y sus pruebas es admisible (1.3.0, §38). Antecedente: «no el script de Thyrox» (1.2.0)
   * - 32
     - Ruff y revisión
     - ``DEFER``
     - No implementado
     - Preliminar (25 / 25 en la referencia)
     - Pendiente
     - 1.3.0
     - Disponible
     - Condición: una norma propia que exija comprobar el idioma de los identificadores automáticamente y un caso medido; costo alto (791 líneas y léxico). Ya no es candidato a ``INTEGRATE``
   * - 33
     - Clon limpio al publicar
     - ``DEFER``
     - No implementado
     - No cualificado
     - Pendiente
     - 1.2.0
     - Parcial
     - Adelantaría lo que hoy detecta el clon limpio
   * - 34
     - ``duplicate_definition_problems``
     - ``ADAPT``
     - Implementado
     - Cualificado (pruebas y control de anulación)
     - No requiere
     - —
     - Disponible
     - Idea adaptada sin copiar el script
   * - 35
     - Procedimiento de ausencia
     - ``ADAPT`` (antes ``NOT_APPLICABLE`` como gate)
     - Implementado
     - Preliminar
     - No requiere
     - —
     - Disponible
     - El concepto de veredicto indecidible se adaptó como «sin veredicto» en la :ref:`investigación externa, §8 <knowledge-base-methodology-external-research-8-distinciones-de-la-instruccion-111-74-y-75>`; el gate no aplica (TypeScript)
   * - 36
     - Regla «un rechazo no es un 0»
     - ``ADOPT`` (antes ``NOT_APPLICABLE`` como gate)
     - Implementado
     - Cualificado (pruebas de los verificadores propios)
     - No requiere
     - —
     - Disponible
     - La regla se adoptó en el :ref:`contrato de veredictos <quality-verification-model-2-contrato-de-veredictos>`; el gate no aplica: ehangor lee ``returncode`` en Python y no tiene guiones con ``${VAR:-0}``
   * - 37
     - ``git_hooks.py check``, ``check_commit_message.py``, ``real_environment_guard.py``, comparación de tablas generadas
     - ``PRESERVE``
     - Implementado
     - Cualificado
     - No requiere
     - —
     - Disponible
     - Mecanismos propios equivalentes
   * - 38
     - No existe
     - ``REFERENCE`` (antes ``DEFER``)
     - No procede
     - —
     - No requiere
     - —
     - Parcial
     - ehangor no tiene fichas de tarea con premisas; se conserva la idea de comparar contra una línea base escrita a propósito
   * - 39
     - Rutas fijas desde la raíz del repositorio; raíz documental por argumento en el detector propio
     - ``ADAPT`` (antes ``DEFER``; antes ``NOT_EVALUATED``)
     - Parcial
     - Preliminar
     - No requiere
     - —
     - Disponible
     - Se adapta la lección de la raíz vacía (una raíz vacía rehúsa con 2: :ref:`modelo de verificación, §6 <quality-verification-model-6-lecciones-aprendidas-y-controles>`) y la idea de declarar la raíz una sola vez, pasada por argumento. El modelo de instalación (``THYROX_ROOT``, ``install.sh``, ``consumer_root()`` con ``source`` fijo) es inaplicable: contradice la independencia (§22 de la 1.2.0) (:ref:`Thyrox, §10 y §14 <knowledge-base-research-thyrox-analysis-10-resolucion-de-la-raiz-documental-111-34>`)
   * - 40
     - Matriz de cumplimiento con estado derivado
     - ``REFERENCE`` (antes ``NOT_APPLICABLE`` como gate)
     - No procede
     - —
     - No requiere
     - —
     - Disponible
     - El gate mide la estructura de iniciativas de la referencia; la idea «candidato, no veredicto» se conserva como consulta en el :ref:`modelo de productos de trabajo, §6 <knowledge-base-methodology-work-product-model-6-contraste-con-las-fuentes-investigadas-111-64>`
   * - 41
     - Dependencias de rutas inventariadas a mano y matriz de disposición
     - ``DEFER``
     - No implementado
     - Preliminar (4 / 4 en la referencia)
     - Pendiente
     - Migración
     - Disponible
     - Condición: la migración a ``doc/`` con una línea base de rutas; trasladar o adaptar ``check_baseline_paths.py`` y sus pruebas es admisible (1.3.0, §38). Ya no depende de una decisión sobre Thyrox
   * - 42
     - —
     - ``NOT_APPLICABLE``
     - No procede
     - —
     - No requiere
     - —
     - Disponible
     - ehangor no mezcla extensiones de código en un directorio
   * - 43
     - —
     - ``NOT_APPLICABLE``
     - No procede
     - —
     - No requiere
     - —
     - Parcial
     - Un solo trabajador
   * - 44
     - ``doc/``
     - ``ADAPT``
     - No implementado
     - Preliminar
     - Aprobado (dirección de la 1.1.1; raíz ``doc/`` sin ``source/`` confirmada en la 1.3.0, §50)
     - Migración
     - Disponible
     - Condiciones de la :ref:`estrategia documental <engineering-documentation-strategy-8-direccion-documental-aprobada-111-43>`
   * - 45
     - ``docs/build/``
     - ``ADAPT``
     - No implementado
     - Preliminar
     - Aprobado (salida ``doc/_build/``, 1.3.0, §50)
     - Migración
     - Disponible
     - Mejor que las dos salidas de la referencia
   * - 46
     - Construcción con ``-W``
     - ``DEFER``
     - No implementado
     - No cualificado
     - No requiere
     - Migración
     - Disponible
     - Se evalúa al adoptar RST
   * - 47
     - Anclas comprobadas por el verificador
     - ``ADAPT``
     - Parcial
     - Preliminar
     - Aprobado
     - Migración
     - Disponible
     - Regla N9 del :ref:`estándar de nombres <standards-configuration-management-8-estandar-de-nombres-59>`
   * - 48
     - —
     - ``NOT_APPLICABLE``
     - No procede
     - —
     - No requiere
     - —
     - Disponible
     - ehangor no publica un sitio
   * - 49
     - Matriz de cumplimiento canónica e informes históricos
     - ``ADAPT``
     - Implementado
     - Preliminar
     - Pendiente (gestión de configuración)
     - Ahora
     - Disponible
     - :ref:`Gestión de configuración, §5 <standards-configuration-management-5-registros-historicos-55-y-56>`
   * - 50
     - ``README.md`` y ``LICENSE`` fuera de la documentación
     - ``ADAPT``
     - No implementado
     - No cualificado
     - No requiere
     - Migración
     - Disponible
     - Evita copias al migrar
   * - 51
     - Vocabulario en Markdown
     - ``ADAPT``
     - No implementado
     - No cualificado
     - Pendiente
     - Migración
     - Disponible
     - :ref:`Estrategia documental, §12 <engineering-documentation-strategy-12-glosario-111-49>`
   * - 52
     - Mermaid; ningún PlantUML
     - ``DEFER``
     - No implementado
     - No cualificado
     - Dirección aprobada (PlantUML preferente para UML formal, 1.3.0, §50); mecanismo pendiente (:ref:`DN-08 <standards-index-dn-08-mecanismo-de-representacion-y-construccion-de-plantuml-121-99>`)
     - Migración
     - Parcial
     - Decidir generación en la construcción o salida versionada con control
   * - 53
     - Solicitudes ``S-n``
     - ``ADAPT``
     - Parcial
     - Preliminar
     - Pendiente
     - Ahora
     - Disponible
     - :ref:`Gestión de configuración, §6 <standards-configuration-management-6-criterios-de-gestion-de-configuracion-57>`
   * - 54
     - Registro de decisiones
     - ``ADAPT``
     - Parcial
     - Preliminar
     - Pendiente
     - Ahora
     - Disponible
     - Ídem
   * - 55
     - Commits publicados
     - ``ADAPT``
     - No implementado (un commit no es una línea base)
     - Preliminar
     - Pendiente
     - Ahora
     - Disponible
     - Ídem
   * - 56
     - :doc:`Gestión de configuración </standards/configuration-management>`
     - ``ADAPT``
     - Parcial (propuesta escrita)
     - Preliminar
     - Pendiente
     - Ahora
     - Disponible
     - Las reglas de nombres son de ehangor, no de PMBOK
   * - 57
     - Modelo conceptual sin multiplicidades
     - ``ADAPT``
     - No implementado
     - No cualificado
     - No requiere
     - 1.3.0
     - Disponible
     - Solo donde el dominio las fija
   * - 58
     - ``FR-NN.S`` posicional
     - ``ADAPT``
     - No implementado
     - No cualificado
     - Pendiente
     - 1.5.0
     - Parcial
     - :ref:`FR, §6 <requirements-functional-requirements-6-identidad-de-los-requisitos-111>`
   * - 59
     - Matriz renombrada; informes marcados como históricos
     - ``ADAPT``
     - Implementado
     - Preliminar
     - Pendiente
     - Ahora
     - Disponible
     - Sin la «versión nueva al lado» de la referencia
   * - 60
     - Caso de desarrollo
     - ``NOT_EVALUATED``
     - —
     - —
     - —
     - —
     - Ausente
     - Fuente no disponible
   * - 61
     - Política de stop-on-error (instrumentos sin tuberías)
     - ``REFERENCE``
     - No procede
     - —
     - No requiere
     - —
     - Disponible
     - ehangor no tiene población: 3 guiones, 0 con ``pipefail``, 0 escritores sin fin. La regla se revisa si se incorporan guiones con ``pipefail`` (:ref:`Thyrox, §13 <knowledge-base-research-thyrox-analysis-13-evaluacion-de-los-mecanismos-prioritarios-120-25-y-26>`)
   * - 62
     - —
     - ``NOT_APPLICABLE``
     - No procede
     - —
     - No requiere
     - —
     - Disponible
     - Mide raíces de *addons* de Odoo de Kaupamex; ehangor no tiene esa estructura. Sin salida 2 ante una raíz inexistente
   * - 63
     - Arquitectura objetivo con adaptadores de plataforma y de canal (:doc:`diseño, Parte 3 </architecture/03-target-architecture-and-evolution>`)
     - ``DEFER``
     - No implementado
     - No cualificado
     - Pendiente
     - Posterior
     - Parcial
     - Aplicación futura: insumo para la cualificación arquitectónica posterior (elemento 27). No se impone un estilo: la arquitectura futura sigue pospuesta. La 1.0.0 lo había excluido

.. _knowledge-base-research-applicability-matrix-4-resumen:

4. Resumen
----------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clasificación
     - Elementos
   * - ``ADOPT``
     - 3 (18, 24, 36)
   * - ``ADAPT``
     - 30 (1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 16, 25, 26, 28, 34, 35, 39, 44, 45, 47, 49, 50, 51, 53, 54, 55, 56, 57, 58, 59)
   * - ``PORT``
     - 0
   * - ``PRESERVE``
     - 3 (11, 17, 37)
   * - ``SUPERSEDE``
     - 0
   * - ``REFERENCE``
     - 3 (38, 40, 61)
   * - ``DEFER``
     - 12 (19, 20, 21, 27, 29, 31, 32, 33, 41, 46, 52, 63)
   * - ``NOT_APPLICABLE``
     - 8 (10, 14, 23, 30, 42, 43, 48, 62)
   * - ``NOT_EVALUATED``
     - 4 (13, 15, 22, 60)
   * - **Total**
     - **63**

El elemento 29 se cuenta como ``DEFER`` (su clasificación principal); su parte de sintaxis queda cubierta por la construcción, ya contada en 18.

**Reclasificaciones de la 1.2.0** (antes → después): 18 ``REUSE`` → ``ADOPT``; 24 ``REUSE`` → ``ADOPT``; 25 ``REUSE`` → ``ADAPT``; 28 ``DEFER`` → ``ADAPT``; 35 ``NOT_APPLICABLE`` → ``ADAPT``; 36 ``NOT_APPLICABLE`` → ``ADOPT``; 38 ``DEFER`` → ``REFERENCE``; 39 ``DEFER`` → ``ADAPT``; 40 ``NOT_APPLICABLE`` → ``REFERENCE``. Sin cambio de clasificación, pero sin la condición de Thyrox como dependencia: 29, 31, 32 y 41. Nuevos: 61, 62 y 63. Los demás elementos se revisaron y conservan su clasificación, que ya pertenecía al vocabulario vigente.

Cualificadas (con pruebas o uso verificado): 11, 17, 18, 34, 36 y 37. Las demás son preliminares.

**Revisión de la 1.3.0 (§46).** Se buscaron las clasificaciones cuya única razón fuera una condición general de licencia: ninguna de las 8 ``NOT_APPLICABLE`` (10, 14, 23, 30, 42, 43, 48, 62) ni de las 3 ``REFERENCE`` (38, 40, 61) la tenía; se fundan en la responsabilidad, la población o el alcance. La licencia aparecía como razón del **modo** de incorporación en 28, 29, 31 y 41 y en la definición de ``PORT``; se sustituyó por la disposición vigente sin cambiar ninguna clasificación, así que el resumen no cambia. Detalle por mecanismo en el :ref:`análisis de Thyrox, §16 <knowledge-base-research-thyrox-analysis-16-disposicion-vigente-de-reutilizacion-130-38-39-y-45-a-47>`.

.. _knowledge-base-research-applicability-matrix-5-estado-de-investigacion-y-cobertura-por-fuente-111-82:

5. Estado de investigación y cobertura por fuente (1.1.1, §82)
--------------------------------------------------------------

Dimensiones independientes de la aplicabilidad: una fuente puede estar examinada y no aplicarse, o aplicarse sin estar cualificada. La cobertura declara su denominador.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Fuente
     - Estado de investigación
     - Cobertura
     - Frontera de continuación
   * - kaupamex-docs
     - ``EXAMINED`` y ``QUALIFIED`` por elemento
     - 278 / 278 elementos inventariados: 69 ``QUALIFIED``, 46 ``EXAMINED``, 162 ``EXCLUDED``, 1 ``PARTIALLY_EXAMINED`` (:doc:`inventario </knowledge-base/research/kaupamex-inventory>`). En la 1.2.0 (§102), las 161 exclusiones de la base cognitiva se reclasificaron por categoría: 51 de inaplicabilidad demostrada, 82 excluidas del alcance actual, 13 de aplicación futura, 15 de conocimiento de consulta y 0 de investigación pendiente
     - ``cosmic/cosmicnfr.txt``
   * - Thyrox ``develop``
     - ``PARTIALLY_EXAMINED``
     - 16 mecanismos de 184 archivos de ``src/verify/``; 6 suites ejecutadas
     - Los ``check_*`` no leídos
   * - Thyrox, rama de recuperación
     - ``PARTIALLY_EXAMINED``
     - 6 mecanismos nuevos de 19 rutas nuevas en ``src/verify/``; 8 suites ejecutadas; el resto de la diferencia (51 872 archivos) no se examinó. En la 1.2.0: los 17 mecanismos prioritarios evaluados con los 16 criterios, de 203 rutas de ``src/verify/``; ``check_rst_toctree.py`` leído completo; 3 suites más (una no ejecutable)
     - ``src/hooks/``, ``.githooks/``; ``check_unsized_writer_pipe.py``
   * - Sphinx
     - ``EXAMINED`` en lo obligatorio
     - 12 / 12 archivos obligatorios leídos completos; 209 archivos de ``doc/`` inventariados por ruta y tipo
     - El resto de ``doc/``
   * - BABOK v3
     - ``PARTIALLY_EXAMINED``
     - Capítulo 5: propósito, descripción y elementos de 5 / 5 tareas; capítulos 3, 4, 6, 7 y 8: encabezados
     - Elementos de los capítulos 3, 4, 6, 7 y 8
   * - PMBOK 8
     - ``PARTIALLY_EXAMINED``
     - Búsqueda en las 20 814 líneas del texto; definiciones y contextos de 13 términos leídos
     - Lectura completa de los dominios de desempeño
   * - *UML en 24 horas* y GRAPPLE
     - ``EXAMINED`` en la Parte II
     - Horas 15 a 21 por texto OCR; 11 páginas inspeccionadas visualmente
     - Figuras no inspeccionadas
   * - COSMIC
     - ``PARTIALLY_EXAMINED``
     - Corpus de 13 textos en la referencia; la guía de requisitos no funcionales (``cosmicnfr.txt``) leída en sus capítulos 1 y 2 en la 1.1.1
     - Capítulos 3 a 7 de ``cosmicnfr.txt``
   * - RUP, UML (especificación), Kruchten, Rozanski y Woods
     - ``BLOCKED``
     - 0: fuentes no disponibles
     - Que el Responsable entregue las fuentes
