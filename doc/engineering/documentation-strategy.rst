.. _engineering-documentation-strategy:

=====================
Estrategia documental
=====================

:Responsabilidad: inventariar el sistema documental de ehangor, fijar la dirección hacia reStructuredText y las condiciones verificables de la transición, y evaluar una organización documental candidata, sin iniciar la conversión.
:Estado: propuesta normativa de la instrucción ehangor 1.1.0 (§46 a §50), 2026-11-27, completada en la 1.1.1 (§43 a §50 y §60 a §63) con la raíz objetivo ``doc/`` (§8 a §13) y la preparación de la reorganización (§14 a §16), y en la 1.2.0 (§87 a §93) con la evaluación actualizada del §9, las plantillas del §10, las decisiones confirmadas (§17) y la transición en ocho pasos (§18), y en la 1.3.0 (§57 a §62) con el inventario y la línea base recalculados sobre ``9f2b0e9`` (§1 y §21), las dependencias de rutas (§14), las etiquetas RST (§19) y la matriz con destinos reales (§20); los criterios de representación en RST están en su :doc:`estándar </standards/rst-representation>`. **Ni la migración física ni la conversión masiva se han iniciado** (la 1.3.0, §50, las autoriza): los documentos Markdown de ``docs/source/`` son la autoridad hasta que se cumplan las condiciones del §5 y del §16.

.. _engineering-documentation-strategy-1-inventario-documental:

1. Inventario documental
------------------------

**Recalculado en la 1.3.0 (§57)** sobre ``9f2b0e9`` con ``git ls-files docs/source`` y los lectores del repositorio; datos completos (clases con la lista de archivos, árbol por directorio, vistas generadas, diagramas) en :download:`documentation-baseline.json <../quality/experiments/documentation-baseline.json>`. Las clasificaciones de autoridad se reutilizan de la :doc:`matriz de disposición </engineering/document-disposition>`. El inventario de la 1.1.0 (207 Markdown, 7 JSON) queda superado por este.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Formato
     - Archivos
     - Uso
   * - Markdown (``.md``)
     - 237
     - 178 documentos propios y 59 del material de terceros de ``knowledge-base/references/`` (58 de terceros y su índice propio)
   * - JSON
     - 13
     - Evidencia estructurada de ``quality/experiments/`` (excluida de la construcción: ``exclude_patterns = ["**/*.json"]``)
   * - CSV
     - 2
     - Datos de las vistas generadas de la matriz de disposición y del inventario de kaupamex-docs
   * - Texto (``.txt``)
     - 1
     - Salida completa de las búsquedas de ausencia
   * - Python
     - 1
     - ``conf.py``
   * - reStructuredText
     - 0
     - —

Total: 254 archivos versionados en 28 directorios; ninguno sin versionar ni ignorado bajo ``docs/`` (``docs/build/`` no existe en el árbol examinado: lo excluye ``.gitignore``). Ninguna imagen, hoja de estilos, plantilla de presentación, ``_static/`` ni ``_templates/``.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Área
     - Archivos
     - Responsabilidad
     - Autoridad principal
   * - ``knowledge-base/``
     - 77 (76 ``.md``, 1 ``.csv``), de los cuales 59 en ``references/``
     - Por qué trabajamos así; investigación
     - Fundamentos, metodología, investigación
   * - ``requirements/``
     - 51
     - Qué debe hacer el producto
     - Catálogos de BR, BReq, UC, FR, SUP; trazabilidad
   * - ``architecture/``
     - 45
     - Cómo está construido y cómo podría evolucionar
     - Partes 0 a 3 del diseño y 38 ADR
   * - ``quality/``
     - 21 (7 ``.md``, 13 ``.json``, 1 ``.txt``)
     - Experimentos, evidencia y modelo de verificación
     - Modelo de verificación
   * - ``project-management/``
     - 20
     - Gobierno, planes, riesgos, cumplimiento, registro de ejecuciones, sucesión
     - Gobierno, plan de continuidad
   * - ``standards/``
     - 16
     - Normativa propia y plantillas metodológicas
     - Índice de la normativa
   * - ``engineering/``
     - 9 (8 ``.md``, 1 ``.csv``)
     - Caso de desarrollo, dependencias, procedimientos, mecanismos, disposición
     - Caso de desarrollo
   * - ``analysis/``
     - 7
     - Modelos de análisis
     - Contexto, actores, procesos, capacidades, dominio, comportamiento
   * - ``product/``, ``business/``
     - 3 y 3
     - Visión, hoja de ruta; objetivos y modelo de negocio
     - Visión, hoja de ruta, objetivos
   * - Raíz
     - 2
     - ``index.md`` y ``conf.py``
     - —

**Clases del §57** (un archivo puede estar en más de una de las cuatro últimas):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Archivos
     - Criterio
   * - Canónicos
     - 148
     - Documentos propios con autoridad ``Canónica`` en la matriz, salvo plantillas
   * - Índices de navegación
     - 14
     - ``index.md`` propios con ``toctree``. El de ``references/`` es también propio, pero la matriz de ``9f2b0e9`` lo clasificaba como de terceros y aquí se cuenta en esa clase; la matriz actualizada lo corrige (§20)
   * - Plantillas metodológicas
     - 7
     - ``standards/templates/*`` salvo su índice. Plantillas de presentación: 0
   * - Material histórico
     - 4
     - Autoridad ``Registro histórico``: ``project-management/succession/`` (informe final, inventario del predecesor, línea base de procedencia, equivalencia de pruebas)
   * - Evidencia narrativa
     - 6
     - Informes de ``quality/experiments/`` (``.md``) y la salida ``.txt``
   * - Datos estructurados
     - 15
     - 13 JSON y 2 CSV
   * - Configuración
     - 1
     - ``conf.py``
   * - Material de terceros
     - 59
     - ``knowledge-base/references/`` (58 de terceros más su índice)
   * - Con vistas generadas
     - 9 documentos, 16 vistas
     - Tablas entre marcas ``<!-- nombre:start -->``: ``uc-realization``, ``platform-applicability``, ``document-disposition``, ``reference-inventory``, seis ``compliance-*``, ``decision-register``, ``e3-dependencies``, ``e3-coverage``, ``functional-requirements``, ``traceability-matrix``, ``completeness-matrix``
   * - Con fuentes de diagramas
     - 10 documentos, 22 bloques Mermaid
     - ``flowchart`` (9), ``sequenceDiagram`` (5), ``graph`` (2), ``classDiagram`` (2), ``stateDiagram-v2`` (2), ``erDiagram`` (1), ``ishikawa-beta`` (1); ninguna fuente PlantUML
   * - Fuera de la navegación
     - 0
     - ``check_toctree``: 237 alcanzables de 237; los 17 archivos no documentales (JSON, CSV, TXT) están todos enlazados desde algún documento y se publican como descargas
   * - Referencias externas
     - 2
     - Enlaces con sintaxis Markdown ``[texto](https://…)`` según el lector del repositorio; las URL escritas como texto no se cuentan

**Elementos del sistema documental:**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Situación
   * - Índices
     - ``index.md`` raíz y uno por área, con ``toctree`` (algunos con ``:glob:``)
   * - Diagramas
     - 22 bloques Mermaid, convertidos en directivas por un gancho ``source-read`` de ``conf.py``; ``mermaid_version = "11.4.1"`` (detalle en el §11)
   * - Plantillas
     - Metodológicas en ``standards/templates/`` desde la 1.2.0; ninguna de presentación
   * - Verificadores
     - ``check_requirements_model``, ``check_compliance``, ``check_links``, ``check_toctree``, ``document_disposition``, ``check_report_identity`` y la construcción con ``-W`` (:doc:`inventario de mecanismos </engineering/mechanism-inventory>`)
   * - Dependencias de construcción
     - Sphinx 8.2.3, Furo 2025.9.25, MyST 4.0.1, sphinxcontrib-mermaid 1.0.0, fijadas en ``uv.lock`` (grupo ``docs``)
   * - Acoplamiento
     - ``conf.py`` usa ``tools.documentation.anchors.github_anchor`` como función de anclas de MyST: el sitio y el verificador calculan las anclas igual
   * - Duplicaciones
     - Ninguna copia manual de las tablas generadas: los verificadores fallan si difieren

2. Lo que se preserva y lo que se adapta
----------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Mecanismo
     - Disposición
     - Motivo
   * - Construcción con ``-W --keep-going``
     - Preservar
     - Hace que cualquier aviso propio falle
   * - Secciones generadas entre marcas
     - Preservar; adaptar las marcas a RST
     - Evitan autoridades duplicadas
   * - ``check_requirements_model.py``
     - Adaptar antes de convertir nada (§3)
     - Su lectura depende de Markdown
   * - Anclas al estilo de GitHub
     - Sustituir por etiquetas explícitas en RST
     - Las anclas derivadas del título cambian al editar un título
   * - Mermaid
     - Preservar donde el diagrama no es un modelo UML formal (§6)
     - —
   * - Material de terceros en ``references/``
     - Preservar en Markdown
     - No es documentación propia

.. _engineering-documentation-strategy-3-dependencia-de-markdown-del-verificador:

3. Dependencia de Markdown del verificador
------------------------------------------

``check_requirements_model.py`` (42 funciones) lee Markdown en estos puntos, todos expresiones regulares sobre texto:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Lectura
     - Forma Markdown
     - Equivalente RST necesario
   * - Población de documentos
     - ``rglob("*.md")``, ``glob("uc-*.md")``
     - Sufijos ``.md`` y ``.rst`` durante la transición
   * - Enlaces y anclas
     - Enlaces Markdown con ruta y ancla; títulos con almohadilla; anclas de GitHub
     - ``:doc:``, ``:ref:`` y etiquetas ``.. _id:``
   * - Secciones
     - Encabezado ``## título``
     - Título con subrayado
   * - Pasos del flujo básico
     - Lista numerada ``1. …``
     - ``#.`` o ``1.`` en RST
   * - Flujos alternativos y de excepción
     - ``- **A1. …**`` con la marca :literal:`\`[estado: …]\``
     - Una forma RST equivalente, con la misma marca
   * - Catálogos
     - Filas de tabla ``| BR-NN |``
     - ``.. list-table::`` o tablas de rejilla
   * - Secciones generadas
     - Comentarios HTML ``<!-- x:start -->``
     - Comentarios RST ``.. x:start``
   * - Bloques de código
     - Cercas de tres comillas invertidas
     - ``.. code-block::``

**Cambio necesario:** separar la lectura (un lector por formato que produzca el mismo modelo: documentos, secciones, tablas, listas, enlaces y etiquetas) de las comprobaciones, que no deben cambiar. Las pruebas actuales (71) se repetirían con documentos RST equivalentes, y la condición de aceptación sería que los dos lectores den las mismas poblaciones sobre el mismo contenido. **No se permite que una población vacía dé un resultado satisfactorio:** desde esta instrucción, el verificador rehúsa con código 2 si no encuentra especificaciones, lo que protege la transición frente a un lector que no reconozca ningún documento RST.

.. _engineering-documentation-strategy-4-direccion-hacia-restructuredtext:

4. Dirección hacia reStructuredText
-----------------------------------

**Propuesta normativa:** la documentación canónica propia de ehangor se escribirá en reStructuredText con Sphinx. Motivos, por aspecto:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Markdown con MyST (hoy)
     - reStructuredText (propuesta)
   * - Navegación
     - ``toctree`` en bloques MyST
     - ``toctree`` nativo
   * - Referencias cruzadas
     - Enlaces con anclas derivadas del título
     - Etiquetas explícitas y estables (``:ref:``), que no cambian al editar un título
   * - Identificadores estables
     - Por convención en el texto
     - Etiqueta por artefacto (por ejemplo, ``.. _uc-03:``)
   * - Metadatos
     - Encabezado de viñetas
     - Campos o ``.. meta::`` con significado fijo
   * - Plantillas
     - —
     - Directivas propias si se necesitan, con verificador
   * - Diagramas
     - Mermaid por gancho
     - Mermaid y PlantUML como directivas
   * - Verificación
     - Verificador propio sobre texto
     - El mismo verificador con lector RST; el detector propio ``tools/documentation/check_toctree.py`` (1.2.0)
   * - Construcción reproducible
     - Versiones fijadas
     - Igual
   * - Mantenibilidad
     - Buena para prosa
     - Mejor para tablas largas y referencias
   * - Consumo automatizado
     - Expresiones regulares
     - Árbol de docutils, sin expresiones regulares frágiles

**No se convierten:** ``README.md`` y ``LICENSE`` (los usa GitHub), el material de terceros de ``references/``, los formatos estructurados de evidencia (JSON, texto) y los recursos bibliográficos.

.. _engineering-documentation-strategy-5-condiciones-para-migrar-y-para-retirar-originales:

5. Condiciones para migrar y para retirar originales
----------------------------------------------------

**Antes de convertir cualquier documento:**

1. El verificador tiene un lector RST con pruebas que demuestran poblaciones idénticas a las del lector Markdown sobre contenido equivalente. **Satisfecha en la 1.2.1 para el verificador de requisitos** (integración ``f9c385b``): lectores Markdown y RST con una sola representación estructurada, 17 casos de equivalencia y 56 negativos (:doc:`inventario de mecanismos </engineering/mechanism-inventory>`); también para el verificador de cumplimiento, que lee la matriz en Markdown o en RST desde ``2a19894``. **No** para las condiciones R1, R2, R3, R6, R14 y R15 del :ref:`estándar RST, §16 <standards-rst-representation-16-condiciones-y-verificacion>`, cuya forma el lector lee pero no impone; esas condiciones se comprueban en la conversión piloto.
2. Existe un detector de entradas de ``toctree`` rotas y de documentos huérfanos que funcione con las dos sintaxis (desde la 1.2.0 lo cubre ``tools/documentation/check_toctree.py``: MyST y RST, raíz por argumento; desde la 1.4.0 solo RST, §23).
3. Hay una tabla de correspondencia de anclas antiguas a etiquetas nuevas, para que ningún enlace quede roto.

**Antes de retirar un documento Markdown convertido:**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Se preserva
     - Cómo se comprueba
   * - Identificadores
     - Mismo conjunto de UC, BR, SUP, D, R, FR antes y después (salida del verificador)
   * - Contenido
     - Diferencia textual revisada sin pérdidas
   * - Estados
     - Misma matriz de completitud
   * - Relaciones
     - Misma matriz de trazabilidad
   * - Referencias
     - 0 enlaces rotos y construcción con ``-W``
   * - Criterios
     - Mismo número de criterios de aceptación (137)
   * - Autoridades
     - Un solo documento canónico por artefacto
   * - Evidencia
     - Enlaces a ``quality/experiments/`` resueltos

Y además: las siete verificaciones pasan y el clon limpio también.

**Secuencia propuesta** (no iniciada): (1) lector RST y pruebas; (2) piloto en un área de bajo acoplamiento, ``knowledge-base/methodology/``, sin catálogos que el verificador lea; (3) áreas sin secciones generadas; (4) ``requirements/``, con las marcas convertidas. Cada paso se publica por separado y se puede revertir.

.. _engineering-documentation-strategy-6-sphinx-plantuml-y-mermaid:

6. Sphinx, PlantUML y Mermaid
-----------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Mecanismo
     - ehangor
     - ``kaupamex-docs``
     - Thyrox
   * - Sphinx y tema
     - 8.2.3 y Furo
     - 8.2.3 y Furo
     - Gates que cargan Sphinx (``check_rst_sintaxis.py``)
   * - Formato
     - MyST
     - RST
     - RST (lo que verifica)
   * - PlantUML
     - No
     - ``sphinxcontrib.plantuml`` más la extensión propia ``plantuml_cached.py``, que sirve SVG prerenderizados sin Java; 897 directivas; una hoja de estilos ``plantuml-styles.puml`` versionada (no hay JAR en el repositorio)
     - —
   * - Mermaid
     - 22 diagramas
     - No observado
     - —
   * - Etiquetas y referencias
     - Anclas de GitHub
     - ``autosectionlabel`` y etiquetas
     - Gates de ``:ref:`` y ``:doc:``
   * - Referencias rotas y huérfanos
     - Construcción con ``-W`` y, desde la 1.2.0, ``tools/documentation/check_toctree.py``
     - Gates de Thyrox
     - ``check_rst_referencias.py``, ``check_rst_toctree.py``

**Criterio por responsabilidad del modelo:**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Modelo
     - Mecanismo preferente
   * - UML formal (clases, estados, secuencias, casos de uso)
     - PlantUML, como candidato preferente (instrucción 1.1.0, §49)
   * - Flujos y procesos informales, contexto, gráficos de planificación
     - Mermaid

**PlantUML queda pendiente de decisión:** el experimento aislado de la 1.2.1 (§99) y sus resultados están en el :ref:`estándar RST, §10 <standards-rst-representation-10-diagramas>`, y la comparación de alternativas con su recomendación (salida versionada con control de frescura), en la ficha :ref:`DN-08 <standards-index-dn-08-mecanismo-de-representacion-y-construccion-de-plantuml-121-99>`. Ningún diagrama Mermaid se sustituye por obligación estética.

.. _engineering-documentation-strategy-7-organizacion-documental-candidata-110:

7. Organización documental candidata (1.1.0)
--------------------------------------------

Matriz de la 1.1.0, conservada como antecedente; la evaluación vigente con la raíz ``doc/`` está en el §9. **No se crea ningún directorio** en esta instrucción.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Área candidata (§50)
     - Hoy
     - Disposición
     - Condición
   * - Base cognitiva
     - ``knowledge-base/``
     - Conservar
     - —
   * - Normativa
     - No existe: gobierno y caso de desarrollo
     - Diferir
     - Que haya principios, estándares y procedimientos suficientes para separarlos del gobierno; evaluar en la fase 1.2.0
   * - Negocio
     - ``business/``
     - Conservar
     - —
   * - Producto
     - ``product/``
     - Conservar
     - —
   * - Análisis
     - ``analysis/``
     - Conservar
     - —
   * - Requisitos
     - ``requirements/``
     - Conservar
     - —
   * - Gestión del proyecto
     - ``project-management/``
     - Conservar
     - —
   * - Calidad
     - ``quality/``
     - Conservar
     - —
   * - Ingeniería
     - ``engineering/``
     - Conservar
     - —
   * - Arquitectura existente
     - ``architecture/`` (implementada y objetivo juntas, clasificadas por estado)
     - Conservar
     - Separar la arquitectura objetivo cuando se cualifique
   * - Distribución
     - No existe: registro de dependencias, SUP-C12, SUP-C13
     - Diferir
     - Decisión de canales (D-27)
   * - Cumplimiento
     - No existe: ``LICENSE``, manifiesto de ffmpeg, registro de dependencias
     - Diferir
     - Cualificación comercial de la build de ffmpeg (H-10)
   * - Operaciones
     - No existe: procedimiento de actualización de yt-dlp en ``engineering/``
     - Diferir
     - Que haya más de un procedimiento operativo
   * - Incorporación
     - No existe: ``README.md`` y caso de desarrollo
     - Diferir
     - —

Ninguna estructura se declara definitiva sin reconciliar antes las autoridades actuales.

.. _engineering-documentation-strategy-8-direccion-documental-aprobada-111-43:

8. Dirección documental aprobada (1.1.1, §43)
---------------------------------------------

El Responsable fija en la 1.1.1 esta dirección. **Su aprobación no autoriza la migración general**: esta instrucción la cualifica. La 1.3.0 (§50) la confirma sin pedir de nuevo aprobación y **autoriza expresamente la reorganización física y la transición controlada a RST**; añade como decisiones la salida ``doc/_build/``, las etiquetas y referencias estables, la separación de plantillas metodológicas y de presentación y no crear informes operativos versionados. Las condiciones de esta tabla siguen siendo las de adopción; su estado vigente está en el §14 (rutas), el §19 (anclas) y el §20 (matriz).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Dirección
     - Estado en ehangor
     - Condición de adopción
   * - Raíz documental
     - ``doc/``
     - ``doc/``
     - Inventario de dependencias (§14) y cambios del §16
   * - Directorio ``source/``
     - No se conserva
     - Existe
     - Ídem
   * - Sistema documental
     - Sphinx
     - Sphinx 8.2.3
     - Ya cumplido
   * - Formato canónico propio
     - reStructuredText
     - Markdown con MyST
     - Condiciones del §5
   * - Tema
     - Furo
     - Furo
     - Ya cumplido
   * - Directorio generado
     - ``doc/_build/``
     - ``docs/build/``
     - Un solo directorio de salida para la orden, ``.gitignore`` y ``exclude_patterns``; el análisis de Sphinx muestra el problema de tener dos (:ref:`§3 <knowledge-base-research-sphinx-analysis-3-construccion-y-raices-40>`)
   * - Modelos UML formales
     - PlantUML preferente
     - Mermaid
     - Decidir renderizado y versión (§11)
   * - Referencias
     - Etiquetas estables y referencias semánticas
     - Anclas derivadas del título
     - Tabla de correspondencia de anclas (§5)
   * - Nombres
     - Estables, por responsabilidad
     - Ver :ref:`gestión de configuración <standards-configuration-management-8-estandar-de-nombres-59>`
     - Censo y disposición
   * - Versiones documentales
     - Gestión de configuración
     - :doc:`Gestión de configuración </standards/configuration-management>`
     - Aprobación de esa propuesta
   * - Plantillas
     - Metodológicas separadas de las de presentación
     - Índice de plantillas metodológicas en ``standards/templates/`` desde la 1.2.0; ninguna de presentación
     - §10

.. _engineering-documentation-strategy-9-estructura-candidata-con-raiz-doc-111-44-a-46:

9. Estructura candidata con raíz ``doc/`` (1.1.1, §44 a §46)
------------------------------------------------------------

Cada área se juzga por contenido real, necesidad, autoridad y relaciones. **No se crea ningún directorio** ahora; ``_build/`` nunca se versiona y ``_themes/`` solo existiría con un tema propio.

**Evaluación actualizada en la 1.2.0 (§89)** contra el contenido real: archivos de cada área de ``docs/source/`` el 2026-11-27, con los de esta instrucción (``git ls-files -co --exclude-standard docs/source``, 241 archivos). La tabla se actualiza en su sitio; los cambios respecto de la 1.1.1 son la normativa, que ya tiene contenido propio, y los recuentos.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Área candidata
     - Responsabilidad (§45)
     - Contenido real hoy
     - Disposición
     - Condición
   * - ``knowledge-base/``
     - Conocimiento y fundamentos
     - ``knowledge-base/`` (77 archivos; 59 de terceros)
     - Crear al migrar
     - —
   * - ``standards/``
     - Normativa y convenciones
     - ``doc/standards/`` (9 archivos: el índice de la :doc:`normativa </standards/index>`, siete estándares y el índice de plantillas metodológicas); la :doc:`gestión de configuración </standards/configuration-management>` se trasladó aquí desde ``engineering/`` en la 1.2.0. Siguen fuera, por ser de otra naturaleza: convenciones de código (ADR-0011, ADR-0019), procedimientos del caso de desarrollo, modelo de verificación
     - Crear al migrar
     - La normativa remite a esas autoridades y no las copia
   * - ``business/``
     - Negocio y valor
     - 3 archivos
     - Crear al migrar
     - —
   * - ``product/``
     - Identidad, visión, alcance, evolución
     - 3 archivos
     - Crear al migrar
     - —
   * - ``analysis/``
     - Problema y modelos
     - 7 archivos
     - Crear al migrar
     - —
   * - ``requirements/``
     - Requisitos y su ciclo de vida
     - 51 archivos
     - Crear al migrar, en el último paso (§16)
     - Lector RST del verificador
   * - ``project-management/``
     - Gobierno, planificación y continuidad
     - 19 archivos
     - Crear al migrar
     - —
   * - ``engineering/``
     - Prácticas y procedimientos de ingeniería
     - 8 archivos
     - Crear al migrar
     - La normativa ya está separada en ``standards/``; quedan procedimientos, caso de desarrollo y disposición documental
   * - ``architecture/``
     - Arquitectura existente y conocimiento preservado
     - 45 archivos
     - Crear al migrar
     - —
   * - ``quality/``
     - Cualificación, pruebas y evidencia
     - 17 archivos
     - Crear al migrar
     - —
   * - ``distribution/``
     - Empaquetado y distribución
     - Ninguno propio
     - ``DEFER``
     - Decisión de canales (D-27)
   * - ``compliance/``
     - Licencias y obligaciones **externas**
     - ``LICENSE``, manifiesto de ffmpeg, registro de dependencias
     - ``DEFER``
     - Cualificación comercial de la build de ffmpeg. **No** reúne el cumplimiento de instrucciones, que sigue en ``project-management/compliance-matrix``
   * - ``operations/``
     - Operación y mantenimiento
     - Un procedimiento (actualizar yt-dlp)
     - ``DEFER``
     - Más de un procedimiento operativo
   * - ``development/``
     - Guías para desarrolladores
     - ``README.md`` y caso de desarrollo
     - ``DEFER``
     - —
   * - ``usage/``, ``tutorial/``, ``man/``
     - Uso, aprendizaje, referencia de órdenes
     - Ninguno: la CLI existe pero no hay guía aprobada
     - ``NOT_APPLICABLE`` en esta etapa
     - No se escriben tutoriales ni manuales de capacidades no aprobadas (§46)
   * - ``changes/``
     - Historial de versiones **del producto**
     - Ninguno: no hay publicaciones
     - ``NOT_APPLICABLE``
     - Primera publicación. Las versiones de instrucciones **no** son versiones del producto
   * - ``glossary.rst``
     - Navegación del vocabulario
     - ``architecture/design-vocabulary.rst``
     - Ver §12: no se crea en la 1.3.0
     - —
   * - ``authors.rst``, ``faq.rst``, ``support.rst``
     - —
     - Ninguno
     - ``NOT_APPLICABLE``
     - Sin contenido real
   * - ``conf.py``, ``Makefile``, ``make.bat``, ``index.rst``
     - Configuración y entrada
     - ``conf.py`` e ``index.md``
     - ``conf.py`` e índice: mover. ``Makefile`` y ``make.bat``: ``NOT_APPLICABLE``
     - La construcción sigue por ``uv`` y ``run_checks.py``; no se añaden órdenes paralelas
   * - ``_static/``, ``_templates/``, ``_themes/``
     - Presentación
     - Ninguno
     - Solo si hacen falta
     - —

**Prioridad de la etapa (§46):** cualificar base cognitiva, normativa, negocio, producto, análisis, requisitos, gestión y calidad. Ingeniería, arquitectura, operaciones y distribución se **preservan** como están.

.. _engineering-documentation-strategy-10-plantillas-111-47:

10. Plantillas (1.1.1, §47)
---------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Tipo
     - Ubicación objetivo
     - Contenido
     - Hoy
   * - Presentación
     - ``doc/_templates/``
     - Plantillas Jinja o HTML de Sphinx
     - Ninguna
   * - Metodológicas
     - ``doc/standards/templates/``
     - Estructura de requisitos, casos de uso, reglas, decisiones, hallazgos, riesgos, evidencias
     - Desde la 1.2.0, su ubicación de preparación es :doc:`doc/standards/templates/ </standards/templates/index>`, derivada de los contratos del modelo de productos de trabajo; la estructura del UC la sigue fijando ADR-0014

No se mezclan las dos (instrucción 1.2.0, §75; :ref:`normativa, §6 <standards-index-6-plantillas>`). Cómo se representa una plantilla en RST está en el :ref:`estándar de representación, §11 <standards-rst-representation-11-plantillas>`. Una plantilla metodológica solo se crea con un verificador que la compruebe o un artefacto real que la use; la referencia muestra el riesgo de plantillas duplicadas (dos de ADR en dos áreas, :doc:`kaupamex </knowledge-base/research/kaupamex-analysis>`).

.. _engineering-documentation-strategy-11-recursos-graficos-111-48:

11. Recursos gráficos (1.1.1, §48)
----------------------------------

**Inventario:** 22 bloques Mermaid en 10 documentos; ninguna imagen ni fuente PlantUML.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Diagramas actuales
     - Tipo Mermaid
     - Ubicación objetivo
   * - Recursos de presentación
     - Ninguno
     - —
     - ``doc/_static/``
   * - Imágenes documentales
     - Ninguna
     - —
     - Junto al documento que las usa
   * - Diagramas de análisis
     - Contexto, procesos, dominio
     - ``flowchart``, ``flowchart``, ``classDiagram``
     - En su documento; el dominio es **modelo UML**
   * - Modelos UML
     - Dominio; clases, estados y secuencias de la arquitectura (``01-…``, ``02-…``); estados de requisitos
     - ``classDiagram`` (2), ``stateDiagram-v2`` (2), ``sequenceDiagram`` (5), ``erDiagram`` (1)
     - Candidatos a PlantUML, con la fuente editable junto al documento
   * - Diagramas de procesos
     - Procesos de negocio, validación, plan de E3, modelo de UC, análisis de causas
     - ``flowchart`` (5), ``ishikawa-beta`` (1)
     - Mermaid
   * - Arquitectura existente
     - ``01-…`` y ``03-…``
     - ``graph`` (2), ``flowchart`` (3)
     - Mermaid, preservados
   * - Artefactos generados
     - Ninguno versionado
     - —
     - Generados en la construcción

Ningún diagrama se mueve a ``_static/`` por ser un diagrama: un modelo conserva su fuente editable en su documento, su autoridad y sus relaciones. **Sustitución por PlantUML:** solo para los 10 modelos UML formales, uno a uno, cuando se decida entre generar en la construcción (exige Java y el JAR en cada entorno) o versionar la salida con una regla que la regenere desde la fuente, como hace Sphinx con su único ``.puml`` (:ref:`análisis de Sphinx, §8 <knowledge-base-research-sphinx-analysis-8-graficos-plantillas-y-presentacion-39>`).

.. _engineering-documentation-strategy-12-glosario-111-49:

12. Glosario (1.1.1, §49)
-------------------------

**Autoridad vigente (reclasificación, instrucción 1.4.3, §140):** el significado de los términos del dominio lo fija el :ref:`diccionario del dominio <analysis-domain-dictionary>` (desde la 1.4.0, §88); el :doc:`vocabulario de diseño </architecture/design-vocabulary>` conserva los identificadores, los términos técnicos y del método y los de la realización heredada, y no sustituye al diccionario del dominio. El texto siguiente es el de la 1.1.1 y se conserva como antecedente.

**Autoridad declarada en la 1.1.1 (antecedente):** ``architecture/00-vocabulary.md``, declarado diccionario canónico (una palabra por concepto). El :doc:`modelo conceptual </analysis/domain-model>` remite a él y no define de nuevo. Las 22 entradas de ``references/clean-code-guidelines/glossary/`` son material de terceros y no forman parte del vocabulario propio.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Vocabulario
     - Dónde está hoy
   * - Metodológico
     - :doc:`Modelo de productos de trabajo </knowledge-base/methodology/work-product-model>`, :doc:`relaciones </knowledge-base/traceability/semantic-relations>`, §4 del vocabulario («Conceptos del proceso»)
   * - Del negocio
     - :doc:`Objetivos y modelo de negocio </business/index>`
   * - Del dominio
     - §1 del vocabulario
   * - De la solución
     - §2 y §3 del vocabulario (ejecución y estructura)
   * - Técnico
     - §5 a §7 del vocabulario (verbos de datos, forma, terceros)

**Propuesta:** al migrar, ``doc/glossary.rst`` **sustituye** al vocabulario con la directiva ``glossary`` (una entrada por término, en secciones por tipo de vocabulario) y los documentos lo citan con ``:term:``. No conviven dos glosarios: el vocabulario se convierte, no se copia. El glosario nombra y define; el modelo conceptual sigue siendo quien relaciona los conceptos.

**Decisión de la 1.3.0 (§71, §84, §88).** La propuesta no se aplicó: el vocabulario se convirtió a RST **en su sitio** (``architecture/00-vocabulary.rst``) y no se creó ``doc/glossary.rst``. Motivos: su responsabilidad es fijar una palabra por concepto para los identificadores y términos del diseño (Parte 0 de la serie de diseño), no un glosario terminológico general; su columna «No usar» y sus secciones por tipo de vocabulario no caben en la directiva ``glossary`` sin reestructurar el contenido, lo que la 1.3.0 prohíbe durante la conversión (§83, §84); y el §71 no obliga a adoptar todos los documentos de la estructura candidata. Un glosario ``glossary`` con ``:term:`` puede crearse cuando el análisis del negocio y del dominio (1.3.0, §156) aporte términos con definición propia; entonces se decidirá su relación con este vocabulario sin duplicar definiciones.

**1.4.0 (§88).** El análisis del dominio creó el :doc:`diccionario del dominio </analysis/domain-dictionary>`, autoridad del significado de los términos del dominio; el vocabulario conserva su responsabilidad de diseño (una palabra por concepto en identificadores y términos técnicos) y remite al diccionario para el significado del dominio. La separación de los 144 términos está en el diccionario, §1. No se usa la directiva ``glossary``.

.. _engineering-documentation-strategy-13-navegacion-111-50:

13. Navegación (1.1.1, §50)
---------------------------

Navegación candidata por necesidad del lector, no por carpeta: cinco ``toctree`` con título en ``doc/index.rst``.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Bloque
     - Documentos de entrada
   * - Fundamentos y normativa
     - Base de conocimiento; :doc:`normativa </standards/index>`
   * - Negocio y producto
     - Negocio; visión y hoja de ruta
   * - Análisis y requisitos
     - Análisis; requisitos; trazabilidad
   * - Gestión del proyecto
     - Gobierno, planes, cumplimiento, continuidad, sucesión
   * - Ingeniería y calidad
     - Ingeniería, arquitectura, calidad
   * - Referencias
     - Glosario, material de terceros, inventario de referencias

**Criterios de documento no navegable:** (1) fuera de todo ``toctree`` (la construcción con ``-W`` ya falla); (2) solo alcanzable con ``:hidden:`` o ``:glob:`` sin estar enlazado desde ningún documento; (3) material de terceros sin entrada en el índice de referencias. El (1) ya es ejecutable con la construcción y con ``tools/documentation/check_toctree.py``, que también detecta los huérfanos; el (2) y el (3) siguen sin control.

.. _engineering-documentation-strategy-14-dependencias-de-rutas-111-60:

14. Dependencias de rutas (1.1.1, §60)
--------------------------------------

**Recalculado en la 1.3.0 (§59)** sobre ``9f2b0e9``, sin limitarse a los literales ``docs/source``: también rutas construidas con ``Path``, la constante ``DOCUMENTATION_ROOT``, ``parents[...]``, búsqueda de ``pyproject.toml`` o ``conf.py`` en los padres, globs, enlaces relativos que salen de la raíz y órdenes documentadas. Inventario completo, con archivo, líneas, forma, efecto y cambio de cada consumidor, en :download:`path-dependencies.json <../quality/experiments/path-dependencies.json>` (órdenes de búsqueda incluidas). No hay ``Makefile``, ``make.bat`` ni ``.github/``; los ganchos (``.githooks/``, ``tools/repository/git_hooks.py``) y el producto (``ehangor/``) no dependen de la ubicación documental.

**Consumidores de código y configuración:** 52, revisados uno a uno.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Nº
     - Forma
     - Nº
   * - Herramientas (``tools/``)
     - 19
     - Literal
     - 22
   * - Pruebas (``tests/``)
     - 14
     - Construida (constante, ``Path``, padres)
     - 21
   * - Configuración (``layout.py``, ``conf.py``, ``pyproject.toml``, ``.gitignore``)
     - 8
     - Enlace relativo
     - 4
   * - Automatización (``run_checks.py``)
     - 4
     - Glob
     - 3
   * - Ganchos
     - 2
     - Ninguna (comprobado sin dependencia)
     - 2
   * - ``README.md``, ``third_party/ffmpeg/SOURCE.md``, script de Windows, enlace que sale de la raíz, producto
     - 1 cada uno
     -
     -

**Cambios obligatorios para el traslado** (11; sin ellos algo falla o se degrada sin aviso, comprobado en el traslado simulado):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Consumidor
     - Forma
     - Cambio
   * - ``tools/documentation/layout.py:15``
     - Literal
     - ``DOCUMENTATION_ROOT = Path("doc")``; todo lo que la usa la sigue
   * - ``tools/verification/run_checks.py:51``
     - Literal
     - Salida ``doc/_build/html``
   * - ``tools/documentation/check_report_identity.py:74``
     - Glob (``rglob``)
     - Añadir ``"_build/**"`` a ``DEFAULT_EXCLUDE``: con la salida dentro de la raíz, la población pasa de 179 a 420 documentos (el HTML construido) y la orden sigue terminando con 0
   * - ``.gitignore:26``
     - Literal
     - ``/doc/_build/``; sin él, ``document_disposition`` (población por ``git ls-files --exclude-standard``) da 520 problemas
   * - ``README.md``
     - Enlace relativo y orden
     - 13 enlaces y la orden de construcción: ``doc/…`` y ``sphinx-build -W --keep-going -b html doc doc/_build/html``
   * - ``third_party/ffmpeg/SOURCE.md:3``
     - Enlace relativo
     - ``../../doc/architecture/decisions/…`` (ADR-0018 y ADR-0038). ``check_links`` no examina este archivo
   * - ``quality/experiments/t33-process-tree-termination.md:3``
     - Enlace que sale de la raíz
     - ``../../../tools/experiments/process_tree_termination.py`` (un nivel menos)
   * - ``tests/documentation/test_documentation_build.py:65, 205, 208, 212``
     - Literal
     - ``doc/_build/html``, con ``run_checks.py``
   * - ``tests/tools/requirements/test_check_requirements_model.py`` (8 llamadas)
     - Literal y valor por omisión
     - Fixtures en ``docs/source`` con el verificador sin ``--documentation-root``: pasarlo explícito (60 errores sin cambio)
   * - ``tests/tools/requirements/test_markdown_rst_equivalence.py:297``
     - Literal (lee la documentación real)
     - ``ROOT / DOCUMENTATION_ROOT / "requirements/use-cases"``
   * - ``tests/tools/documentation/test_document_disposition.py``
     - Literal y valor por omisión
     - Fixtures en ``doc/``; la prueba «otra raíz» usa ``doc`` (7 fallos sin cambio)

**Recomendados** (14; no fallan): ``docs/source/conf.py`` (comentario de la línea 25; ``"_build"`` en ``exclude_patterns``, convención de Sphinx no demostrada necesaria: dos construcciones con la salida dentro de la raíz terminaron con 0), ``pyproject.toml`` (``extend-exclude`` de Ruff: ``doc/_build``, ``doc/**/*.md``; no comprobado necesario, Ruff respeta ``.gitignore``), ejemplos de uso en los docstrings de ``anchors.py``, ``rst_reader.py``, ``check_links.py``, ``check_toctree.py``, ``check_report_identity.py``, ``document_disposition.py``, ``requirements_sources.py``, ``check_requirements_model.py``, ``reference_inventory.py``, el comentario de ``scripts/windows/validation_campaign.ps1`` y la segunda raíz de ``test_documentation_build.py`` (con la constante en ``doc``, sus dos parámetros coinciden).

**Sin cambio** (27): rutas relativas a la raíz (15 constantes de ``requirements_sources.py``, ``COMPLIANCE``, ``THIRD_PARTY_MATERIAL``), raíz del repositorio por ``pyproject.toml`` en ``conf.py``, globs por sufijo (``source_documents.py``, ``check_toctree.py``: 237 documentos con ``_build/`` dentro, comprobado), fixtures con raíz explícita y ``tools/research/predecessor_disposition.py``, que **no se cambia** (correspondencia histórica ``doc/…`` → ``docs/source/…``); como lee el árbol sucesor, volver a ejecutarlo después del traslado exige ``--successor`` en un checkout de un commit anterior.

**Menciones en los documentos:** 344 líneas en 40 documentos citan ``docs/source`` o ``docs/build`` en el texto, clasificadas por reglas y revisadas línea a línea:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Líneas
     - Documentos
     - Cambio
   * - Texto histórico (``git show <sha>:docs/source/…``, registros de ejecución y de cumplimiento, sucesión, evidencia JSON, mediciones fechadas)
     - 271
     - 24
     - **No se reescribe** (§19)
   * - Descripción de la ubicación vigente
     - 58
     - 16
     - ``docs/source/`` → ``doc/`` al trasladar
   * - Órdenes documentadas (``grep``, ``awk``, ``sphinx-build``, ``python -m``)
     - 13
     - 7
     - Ruta al trasladar; forma al convertir (las de las plantillas leen tablas Markdown)
   * - Vista generada (``document-disposition.md``)
     - 2
     - 1
     - Se regenera

Las líneas de este documento cuentan según su texto en ``9f2b0e9``.

**Validación del inventario (traslado simulado):** en un clon desechable de ``9f2b0e9``, ``git mv docs/source doc`` y el cambio de la constante, sin commit. Antes de los cambios: ``check_links`` 1 (14 enlaces rotos: 13 de ``README.md`` y el de T33), ``pytest`` 8 fallos y 60 errores en las tres pruebas de la tabla; los demás verificadores, 0. Tras aplicar los cambios obligatorios y los de ``conf.py`` y ``pyproject.toml`` (13 archivos): ``run_checks --record`` con los siete gates satisfactorios (1016 pruebas), con ``doc/_build/html`` dentro de la raíz. El resultado de la simulación es evidencia de exhaustividad, no el traslado: los cambios corresponden a sus propietarios (§20).

**Enlaces internos:** 2 698 enlaces por ruta en los 237 documentos, ``README.md`` y ``third_party/ffmpeg/SOURCE.md``; siguen válidos si se traslada el árbol entero, salvo el que sale de la raíz (T33). Cambian al convertir (§19).

La disposición de cada documento está en la :doc:`matriz de disposición documental </engineering/document-disposition>`.

.. _engineering-documentation-strategy-15-compatibilidad-de-los-verificadores-111-63:

15. Compatibilidad de los verificadores (1.1.1, §63)
----------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Mecanismo
     - Depende de
     - Debe cambiar antes de adoptar RST en exclusiva
   * - ``check_requirements_model.py``
     - Markdown (enlaces, encabezados ``##``, tablas con barras, listas, marcas en comentarios HTML), rutas fijas (18 constantes), identificadores por expresión regular, anclas de GitHub (``github_anchor``)
     - Un lector por formato que produzca el mismo modelo, y rutas desde una sola raíz configurable (§3)
   * - ``run_checks.py``
     - Las dos rutas de construcción
     - Solo las rutas
   * - ``test_check_requirements_model.py``
     - Documentos Markdown de prueba en ``doc/``
     - Repetir cada prueba con su documento RST equivalente; las mismas poblaciones con los dos lectores
   * - ``test_documentation_build.py``
     - ``conf.py`` en ``doc/``; documentos ``.md``; MyST
     - Ruta, profundidad de ``conf.py`` y casos RST
   * - ``conf.py``
     - MyST y ``myst_heading_slug_func`` del verificador
     - Mantener MyST mientras haya Markdown (terceros, transición); etiquetas en RST

**No se retira ningún Markdown** hasta demostrar, con las salidas del verificador, que se conservan identificadores, estados, relaciones, criterios y enlaces (§5).

.. _engineering-documentation-strategy-16-separacion-de-cambios-111-62:

16. Separación de cambios (1.1.1, §62)
--------------------------------------

Seis clases de cambio, cada una en commits propios y verificables por separado, en este orden:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Orden
     - Clase
     - Contenido
     - Verificación independiente
   * - 1
     - Corrección de mecanismos
     - Raíz configurable en el verificador, ``conf.py`` sin profundidad fija, lector RST con pruebas
     - Las 7 verificaciones sin mover nada
   * - 2
     - Reorganización física
     - ``git mv doc doc`` y las rutas del §14
     - Mismas poblaciones del verificador antes y después; construcción con ``-W``; diferencia solo de renombrados
   * - 3
     - Cambios de formato
     - Conversión a RST por áreas (§5)
     - Poblaciones idénticas por área
   * - 4
     - Reconciliación semántica
     - Mover contenido entre áreas (``standards/``), fusionar o dividir
     - Matriz de disposición y trazabilidad
   * - 5
     - Navegación
     - Índices y ``toctree`` del §13
     - Construcción con ``-W``; 0 huérfanos
   * - 6
     - Retirada de autoridades anteriores
     - Borrar el Markdown convertido; renombrar registros (``final-report.md``)
     - Condiciones del §5

Mezclar 2 y 3 en un commit impediría comprobar que el movimiento no perdió contenido: ``git`` deja de reconocer el renombrado cuando el contenido cambia a la vez.

.. _engineering-documentation-strategy-17-decisiones-confirmadas-120-87:

17. Decisiones confirmadas (1.2.0, §87)
---------------------------------------

La instrucción 1.2.0 confirma la dirección del §8 y **no se vuelve a pedir su aprobación**. Las condiciones de adopción de cada decisión siguen en el §8; aquí solo se dice qué la concreta.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Decisión
     - Qué añade la 1.2.0
     - Dónde se concreta
   * - Raíz ``doc/``, sin ``source/``
     - Confirmada
     - Transición del §18; el inventario de dependencias de rutas se recalcula antes de migrar (§14)
   * - Sphinx
     - Confirmada; ya cumplida
     - —
   * - RST como formato canónico propio
     - Confirmada; ya hay criterios de representación
     - :doc:`Estándar de representación RST </standards/rst-representation>`
   * - Furo
     - Confirmada; ya cumplida
     - —
   * - ``doc/_build/``
     - Confirmada
     - §8; un solo directorio de salida
   * - PlantUML para UML formal
     - Confirmada como herramienta preferente
     - Mecanismo de construcción pendiente de decisión (:ref:`DN-08 <standards-index-dn-08-mecanismo-de-representacion-y-construccion-de-plantuml-121-99>`), con experimento aislado en el :ref:`estándar RST, §10 <standards-rst-representation-10-diagramas>`
   * - Etiquetas estables
     - Confirmada
     - :ref:`Estándar RST, §5 <standards-rst-representation-5-identificadores-y-etiquetas>`; regla N9 de la :ref:`gestión de configuración <standards-configuration-management-8-estandar-de-nombres-59>`
   * - Nombres como identidades persistentes
     - Confirmada
     - :ref:`Gestión de configuración, §1 y §8 <standards-configuration-management-1-identidad-persistente-51>`
   * - Glosario como autoridad canónica reconciliada
     - Confirmada
     - §12; :ref:`estándar RST, §12 <standards-rst-representation-12-glosario>`

**Decisiones particulares de implementación** tomadas en la 1.2.0, con su fundamento:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Decisión
     - Fundamento
   * - Metadatos como lista de campos tras el título, no ``.. meta::`` ni campos antes del título
     - Comprobado con el entorno fijado: tras el título, docutils los convierte en ``docinfo`` y Sphinx los muestra; antes del título, Sphinx los oculta; ``meta`` solo produce etiquetas HTML (:ref:`estándar RST, §4 <standards-rst-representation-4-metadatos>`)
   * - Marcas de secciones generadas como comentarios ``.. nombre:start``
     - Comprobado: docutils las analiza como comentario y no aparecen en el HTML; conservan el nombre de las marcas Markdown actuales
   * - ``list-table`` como forma única de las tablas que leen herramientas
     - Una forma por construcción permite un lector RST que produzca el mismo modelo que el lector Markdown (§3)
   * - Etiqueta de documento derivada de su ruta al convertirlo y congelada
     - La etiqueta es global y única en Sphinx (un duplicado hace fallar la construcción con ``-W``); congelarla conserva la identidad si el documento se mueve
   * - La normativa se prepara en ``doc/standards/``
     - La instrucción permite establecerla en la raíz vigente (§56); se traslada con el árbol en el paso 2 del §18

.. _engineering-documentation-strategy-18-transicion-en-ocho-pasos-120-92:

18. Transición en ocho pasos (1.2.0, §92)
-----------------------------------------

La instrucción 1.2.0 diferencia ocho pasos. **No se ejecuta ninguno de los pasos 2 a 8 en esta instrucción.** Las seis clases de cambio del §16 siguen siendo la regla para separar commits; los ocho pasos son el orden de la transición y cada uno se realiza con commits de una sola clase:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Paso
     - Contenido
     - Clase del §16
     - Verificación independiente
     - Condición para empezarlo
   * - \1. Preparación de verificadores
     - Raíz configurable en el verificador, ``conf.py`` sin profundidad fija, lector RST con pruebas, inventario de dependencias de rutas recalculado
     - \1. Corrección de mecanismos
     - Las siete verificaciones sin mover nada; los dos lectores dan las mismas poblaciones sobre contenido equivalente
     - Ninguna
   * - \2. Reorganización física
     - ``git mv doc doc`` en un commit solo de renombrados
     - \2. Reorganización física
     - ``git show -M --name-status`` solo con renombrados; mismas poblaciones del verificador
     - Paso 1
   * - \3. Actualización de rutas
     - Las rutas del §14 (``run_checks.py``, ``conf.py``, verificador, pruebas, ``pyproject.toml``, ``.gitignore``, ``README.md``, ``third_party/``)
     - \2. Reorganización física, en un commit inmediatamente posterior al del paso 2
     - Las siete verificaciones y el clon limpio. Los pasos 2 y 3 se publican juntos: el commit del paso 2 aislado no construye
     - Paso 2
   * - \4. Conversión de formato
     - Markdown a RST por áreas, con el :doc:`estándar de representación </standards/rst-representation>` y el orden del §5
     - \3. Cambios de formato
     - Mismas poblaciones por área con los dos lectores
     - Pasos 1 a 3 y condiciones del §5
   * - \5. Reconciliación de referencias
     - Anclas antiguas a etiquetas (tabla de correspondencia del §5); índices y ``toctree`` del §13
     - \3. Cambios de formato (referencias) y 5. Navegación
     - 0 referencias sin resolver con ``-W``; 0 huérfanos
     - Paso 4 del área
   * - \6. Cualificación semántica
     - Mover contenido entre áreas, fusionar o dividir según la matriz de disposición
     - \4. Reconciliación semántica
     - Matriz de disposición y trazabilidad
     - Pasos 4 y 5 del área
   * - \7. Verificación integral
     - Las siete verificaciones, el clon limpio y la comparación de identificadores, estados, relaciones, criterios y enlaces antes y después (§5)
     - — (verificación, no cambio)
     - Registro de cierre
     - Pasos 1 a 6
   * - \8. Retirada de representaciones anteriores
     - Borrar el Markdown convertido; renombrar registros (``final-report.md``)
     - \6. Retirada de autoridades anteriores
     - Condiciones del §5
     - Paso 7 con resultado satisfactorio

**Diferencias con el §16:** el §16 agrupaba la actualización de rutas con el movimiento y la reconciliación de referencias con la conversión o la navegación; los ocho pasos las nombran por separado, y añaden la verificación integral (paso 7) como condición explícita antes de retirar nada. No hay contradicción: el §16 dice cómo separar los commits y el §18, en qué orden se avanza.

19. Anclas y etiquetas RST (1.3.0, §61)
---------------------------------------

Condición 3 del §5: correspondencia de las anclas Markdown con etiquetas RST explícitas, para que la conversión no rompa ningún enlace. **El identificador HTML que genera un encabezado RST no es el ancla de GitHub** (docutils lo reduce a ASCII y lo numera de otra forma), así que cada destino citado recibe una etiqueta explícita. Población medida sobre el árbol de esta preparación (los documentos de ``9f2b0e9`` más esta estrategia y la matriz actualizadas; el commit exacto está en el JSON) con el lector Markdown del repositorio y ``tools/documentation/anchors.py``; datos en :download:`internal-links.json <../quality/experiments/internal-links.json>` (resumen y enlaces que no son a documentos) y la tabla completa, una fila por etiqueta, en :download:`rst-label-map.csv <../quality/experiments/rst-label-map.csv>` (columnas ``document``, ``heading``, ``level``, ``markdown_anchor``, ``rst_label``, ``label_kind``, ``incoming``, ``converted``; rutas relativas a la raíz documental, válidas igual bajo ``doc/``).

**Población:**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Medida
     - Valor
   * - Documentos (propios que se convierten / de terceros)
     - 237 (178 / 59)
   * - Encabezados
     - 1 978
   * - Enlaces por ruta (documentos, ``README.md``, ``third_party/ffmpeg/SOURCE.md``)
     - 2 706
   * - A un documento sin ancla (origen propio)
     - 1 520
   * - A un documento con ancla (origen propio)
     - 1 102
   * - Al mismo documento (``#ancla``)
     - 9
   * - A un archivo no documental de la raíz (JSON, CSV, TXT)
     - 43
   * - Que salen de la raíz
     - 1 (T33)
   * - Desde ``README.md`` y ``third_party/``
     - 17 (15 a documentos, ninguno con ancla; 2 a ``LICENSE`` y ``SOURCE.md``)
   * - Rotos
     - 11, todos en material de terceros (los mismos que informa ``check_links``)
   * - Anclas citadas (destinos distintos)
     - 429 en 69 documentos (305 de nivel 2, 124 de nivel 3), ninguna en material de terceros; 187 con caracteres no ASCII
   * - Etiquetas propuestas
     - 178 de documento (convertidos) + 429 de sección
   * - **Colisiones de etiqueta**
     - **0** (comprobado en todo el árbol, incluidas las 59 etiquetas de documento de terceros, que no se aplican)

**Esquema de etiquetas** (determinista, para que el convertidor lo aplique sin criterio humano; concreta el :ref:`estándar RST, §5 <standards-rst-representation-5-identificadores-y-etiquetas>`):

1. ``slug(t)``: descomposición NFKD, sin marcas diacríticas, minúsculas, cada carácter fuera de ``[a-z0-9]`` → ``-``, guiones repetidos colapsados y sin guiones en los extremos.
2. **Documento:** ``slug(ruta relativa a la raíz sin extensión, con "/" → "-")``, como en el estándar. Ejemplo: ``knowledge-base/methodology/work-product-model.md`` → ``knowledge-base-methodology-work-product-model``.
3. **Sección citada:** ``<etiqueta del documento>-<slug(ancla Markdown actual)>``, con el ancla de ``github_anchor`` y el sufijo ``-N`` de los encabezados repetidos (``anchors_of``). Ejemplo: ``1. Productos metodológicos`` (``1-productos-metodológicos``) → ``knowledge-base-methodology-work-product-model-1-productos-metodologicos``. Solo se etiqueta lo que se cita.
4. La etiqueta se calcula una vez, al convertir, y **queda fijada**: no cambia si después cambia el título o la ruta.
5. Todas las etiquetas cumplen ``[a-z0-9]+(-[a-z0-9]+)*``, por lo que el ``id`` HTML que genera docutils coincide con la etiqueta. Ninguna tiene la forma de una etiqueta de catálogo (``uc-03``, ``adr-0020``), que el estándar reserva.

**Diferencia con el estándar:** el estándar pide, para una sección citada, «un nombre corto en inglés», que exige traducir y no es determinista. Este esquema usa el ancla actual, reducida a ASCII; la propuesta de ajuste del estándar es de su propietario (entrega de la 1.3.0).

**Reescritura de enlaces al convertir:** documento sin ancla → ``:doc:`` (o ``:ref:`` a la etiqueta del documento); con ancla o al mismo documento → ``:ref:`` a la etiqueta de sección (búsqueda por ``document`` + ``markdown_anchor`` en la tabla); archivo no documental → ``:download:`` (MyST ya los publica como descargas: 17 archivos distintos en ``_downloads/`` de la construcción de ``9f2b0e9``); el enlace de T33 que sale de la raíz → ``:download:`` con la ruta recalculada (§14). ``README.md`` y ``third_party/ffmpeg/SOURCE.md`` siguen en Markdown; ninguno cita un ancla, solo cambia el sufijo del destino.

**Referencias históricas que no se reescriben:** 28 menciones ``git show <sha>:docs/source/…`` en 5 documentos (``2a7e964`` para los informes retirados de la 1.1.0 y la 1.2.0; ``611bb27`` para el registro de ejecuciones), y el resto del texto histórico del §14 (271 líneas en 24 documentos). Apuntan deliberadamente a configuraciones anteriores: el traslado y la conversión las dejan literales.

.. _engineering-documentation-strategy-20-matriz-de-disposicion-y-estructura-objetivo-130-58-60-71-y-72:

20. Matriz de disposición y estructura objetivo (1.3.0, §58, §60, §71 y §72)
----------------------------------------------------------------------------

La :doc:`matriz </engineering/document-disposition>` se actualizó al árbol real de ``9f2b0e9`` (más los cuatro archivos de evidencia de esta preparación): 258 filas, una por archivo, todas con destino en ``doc/`` sin ``source/``. El traslado físico es el mismo para todas (``git mv docs/source doc``, misma ruta relativa); el destino de la fila es el definitivo, después de la conversión.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Disposición
     - Conversión
     - Filas
     - Qué
   * - ``MOVE``
     - ``CONVERT``
     - 162
     - Documentos propios canónicos, informes de evidencia y registros históricos: destino ``.rst``
   * - ``UPDATE``
     - ``CONVERT``
     - 15
     - Índices (navegación del §13 y de la 1.3.0, §75), incluido el índice propio de ``references/``
   * - ``RENAME``
     - ``CONVERT``
     - 1
     - ``architecture/00-vocabulary.md`` → ``doc/architecture/00-vocabulary.rst`` (§12: propuesta de glosario no aplicada)
   * - ``MOVE``
     - ``NONE``
     - 79
     - Material de terceros (58), JSON (16), CSV (3), TXT (1) e ``succession/predecessor-inventory.md`` (generado en Markdown por una herramienta histórica)
   * - ``UPDATE``
     - ``NONE``
     - 1
     - ``conf.py``

Los Markdown que siguen siéndolo son los 58 de terceros y el inventario del predecesor (excepciones de la 1.3.0, §80): MyST sigue haciendo falta (superado en la 1.4.0: §23). ``EXCLUDE``: ``doc/_build/``, que no es un archivo versionado y por eso no tiene fila; se excluye con ``.gitignore`` (§14). ``DEFER``: ninguna fila; las tres de la matriz anterior pasan a ``MOVE`` con destino (el caso de desarrollo y esta estrategia por ser métodos de ingeniería, §72; el renombrado de ``final-report.md`` se difiere al paso 6 del §16, no su traslado).

**Ubicación de cada directorio actual** frente a la estructura candidata (1.3.0, §71) y las responsabilidades (§72), por contenido y no por nombre:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Directorio actual
     - Destino
     - Fundamento
   * - ``knowledge-base/`` (con ``foundations/``, ``methodology/``, ``research/``, ``references/``, ``traceability/``)
     - ``doc/knowledge-base/``, mismos subdirectorios
     - Fundamentos y conocimiento recuperado. ``traceability/semantic-relations.md`` no encaja en ``modeling/`` (es vocabulario de relaciones, no modelos); no se crea ``modeling/`` vacío
   * - ``standards/`` (con ``templates/``)
     - ``doc/standards/``, ``templates/``
     - Normativa propia y plantillas metodológicas; no hay procedimientos normativos separados que justifiquen ``procedures/``
   * - ``business/``
     - ``doc/business/``
     - Negocio y valor
   * - ``product/``
     - ``doc/product/``
     - Visión, alcance y hoja de ruta
   * - ``analysis/``
     - ``doc/analysis/``
     - Contexto, actores, procesos, dominio, comportamiento
   * - ``requirements/`` (con ``use-cases/``)
     - ``doc/requirements/``
     - Requisitos, reglas, casos de uso y trazabilidad
   * - ``project-management/`` (con ``succession/``)
     - ``doc/project-management/``
     - Gobierno, configuración, continuidad y registros; ``compliance-matrix.md`` es cumplimiento de instrucciones, no ``compliance/``
   * - ``engineering/``
     - ``doc/engineering/``
     - Métodos y mecanismos de ingeniería. ``yt-dlp-update-procedure.md`` sigue aquí: ``operations/`` exige operaciones reales del producto y hay un solo procedimiento; ``dependency-register.md`` sigue aquí hasta decidir ``distribution/`` (D-27)
   * - ``architecture/`` (con ``decisions/``)
     - ``doc/architecture/``
     - Arquitectura existente y decisiones; el vocabulario se queda en ``architecture/`` (§12)
   * - ``quality/`` (con ``experiments/``)
     - ``doc/quality/``
     - Verificación, experimentación y evidencia
   * - ``index.md``, ``conf.py``
     - ``doc/index.rst``, ``doc/conf.py``
     - Entrada y configuración

No se crean: ``distribution/``, ``compliance/``, ``operations/``, ``development/``, ``usage/``, ``tutorial/``, ``man/``, ``changes/`` (sin contenido real, §9), ``_static/`` y ``_templates/`` (ningún recurso ni plantilla de presentación), ni ``Makefile``/``make.bat`` (la construcción es ``uv run sphinx-build`` y ``run_checks.py``; su adopción es decisión del coordinador). Ningún documento cambia de directorio en el traslado: todo cambio de área es reconciliación semántica (paso 6 del §18).

**Propuesta para** ``tools/documentation/document_disposition.py`` (propietario: ingeniería): la herramienta no conoce ``CONVERT`` ni ``REPLACE`` (la 1.3.0, §58, los enumera) ni una columna de formato destino. Hasta que se adopte, el CSV lleva la columna ``conversion`` (``CONVERT``/``NONE``), que la herramienta ignora y la tabla no muestra; el formato destino se ve en el sufijo de ``target``. Cambio propuesto: (1) añadir ``"CONVERT"`` y ``"REPLACE"`` a ``DISPOSITIONS`` y a ``NEEDS_TARGET``; (2) leer ``conversion`` como campo obligatorio con valores ``CONVERT`` o ``NONE``; (3) comprobar que ``CONVERT`` va con destino ``.rst`` y origen ``.md``, y ``NONE`` con el mismo sufijo; (4) mostrar «Conversión» y el formato destino en la tabla; (5) pruebas de cada regla en ``tests/tools/documentation/test_document_disposition.py``.

21. Línea base previa al traslado (1.3.0, §62)
----------------------------------------------

Configuración examinada: ``9f2b0e9`` (rama ``ws/inventory``), raíz ``docs/source``, árbol documental limpio, 2026-11-28. Órdenes, códigos y última salida de cada una en :download:`documentation-baseline.json <../quality/experiments/documentation-baseline.json>`.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Orden
     - Código
     - Resultado
   * - ``python -m tools.requirements.check_requirements_model``
     - 0
     - 43 UC, 41 especificaciones, 41 flujos básicos, 396 flujos alternativos y de excepción, 213 pasos básicos, 133 FR, 137 criterios, 55 BR, 76 SUP, 28 D, 42 R
   * - ``python -m tools.governance.check_compliance``
     - 0
     - 545 obligaciones, 545 aplicables
   * - ``python -m tools.documentation.check_links``
     - 0
     - 0 rotos; 11 de terceros (no fallan)
   * - ``python -m tools.documentation.check_toctree --root docs/source``
     - 0
     - 0 entradas rotas, 0 huérfanos; 237 de 237 alcanzables
   * - ``python -m tools.documentation.document_disposition --data …/document-disposition.csv``
     - 0
     - 254 archivos, 254 filas, 0 problemas
   * - ``python -m tools.documentation.check_report_identity``
     - 0
     - 179 documentos narrativos, 0 informes por versión
   * - ``sphinx-build -E -W --keep-going -q -b html docs/source <salida temporal>``
     - 0
     - Sin avisos

**Problemas preexistentes:** los 11 enlaces rotos del material de terceros (no se modifica, se informan); ``third_party/ffmpeg/SOURCE.md`` fuera de ``check_links`` (su enlace roto no lo detectaría ningún gate); la matriz de disposición no distinguía la conversión ni daba destino a 3 filas (``DEFER``) y clasificaba como de terceros el índice propio de ``references/``; la justificación de ``conf.py`` citaba ``parents[2]``, que ya no usa. Ninguno se atribuye al traslado.

.. _engineering-documentation-strategy-22-ejecucion-de-la-reorganizacion-1-3-0:

22. Ejecución de la reorganización (1.3.0, §76 a §91)
-----------------------------------------------------

**Traslado (pasos 2 y 3).** ``docs/source/`` pasó a ``doc/`` en un commit de solo renombrado (``0d15699``: 258 archivos, sin cambios de contenido), separado de la actualización de consumidores (``9d56743``: los 11 cambios obligatorios del §14 y los recomendados en herramientas), de ``Makefile`` y ``make.bat`` (generados con la plantilla de ``sphinx-quickstart`` de Sphinx 8.2.3) y de la actualización de las menciones de ubicación vigente (las históricas y las referencias ``git show <sha>:docs/source/…`` se conservan). La configuración intermedia pasó las siete verificaciones (:download:`registro </quality/experiments/documentation-move-checks.json>`). ``doc/_build/`` está excluido de Git (``.gitignore``) y de la construcción (``exclude_patterns``).

**Conversión (paso 4).** Antes de convertir se corrigieron diez defectos de representación en nueve documentos (``2133fe4``: el verificador y el sitio leían cosas distintas). Los 178 documentos propios se convirtieron en seis lotes (A normativa, B base de conocimiento, C gestión, D ingeniería y calidad, E negocio, producto, análisis y arquitectura, F requisitos e índice raíz), cada uno con comparación estructural, ``check_links``, modelo de requisitos, cumplimiento, navegación y construcción con ``-W`` antes de su commit, y auditados después por agentes de verificación independientes (registro de ejecuciones, RUN-1.3.0). La comparación completa, con el modelo de requisitos, da ``EQUIVALENT`` con 53 diferencias aceptadas y justificadas (:download:`comparación </quality/experiments/rst-conversion-comparison.json>`, :download:`aceptadas </quality/experiments/rst-conversion-accepted-differences.json>`). Las auditorías encontraron que un literal dentro de una negrita perdía su forma tipográfica en el sitio (``--`` pasaba a raya): corregido en el convertidor (``0b96773``) y en los documentos (``d4ab588``). Se acepta como límite que 113 literales anidados en negrita, cursiva o el texto de un enlace pierdan su **formato** de código (el texto se conserva), porque RST no anida marcas en línea.

**Excepciones (§80; superadas en la 1.4.0, §23).** Seguían en Markdown, con su disposición ``NONE``: los 58 documentos de terceros de ``knowledge-base/references/`` (fuentes originales que no se modifican) y ``project-management/succession/predecessor-inventory.md`` (registro histórico generado por I2, retirado). JSON, CSV, ``conf.py``, ``Makefile`` y ``make.bat`` conservan su formato. ``README.md`` sigue en Markdown por convención de la plataforma.

**MyST (§91).** Seguía siendo necesario mientras los documentos anteriores formaran parte de la construcción: Sphinx los leía con ``myst_parser`` (inventario de mecanismos, §15.6). Retirado en la 1.4.0 (§23).

**Vocabulario y glosario.** El vocabulario de diseño se convirtió en su sitio y no se creó ``doc/glossary.rst`` (§12).

.. _engineering-documentation-strategy-23-formato-unico-rst-y-retirada-de-myst-1-4-0:

23. Formato único RST y retirada de MyST (1.4.0, §125 a §131)
-------------------------------------------------------------

**Población.** Antes: 59 ``.md`` en ``doc/`` (58 de terceros y ``succession/predecessor-inventory.md``). Después: **0**. ``README.md`` sigue en Markdown por convención de la plataforma, fuera de la raíz documental; ``third_party/ffmpeg/SOURCE.md`` es un manifiesto, no documentación.

**Material de terceros (§128).** Se conserva tal como se entregó en ``reference-material/``, fuera de ``doc/``; los 58 archivos son idénticos byte a byte a los entregados (siete habían sido modificados en ``b653aa9`` y recuperan su contenido). La página propia :doc:`material de referencia </knowledge-base/references/index>` registra identidad, procedencia e inventario y enlaza cada archivo con ``:download:``; los 11 enlaces propios a una guía concreta pasan a ``:download:`` (decisión: :doc:`ADR-0040 </architecture/decisions/adr-0040-reference-material-outside-the-documentation>`). La matriz de disposición deja de listar esos 58 archivos, porque cubre la raíz documental.

**Inventario del predecesor (§127).** Convertido a RST sin regenerar, con ``convert_markdown`` y comparado con ``compare_conversion`` antes de retirarlos: 3677 bloques, 0 diferencias; la nota de disposición añadida después da 2 diferencias aceptadas (:download:`evidencia </quality/experiments/predecessor-inventory-conversion.json>`).

**MyST retirado.** ``conf.py`` lee solo ``.rst`` (sin ``myst_parser``, ``myst_heading_anchors``, ``myst_heading_slug_func``, ``colon_fence`` ni el filtro de avisos de terceros); ``myst-parser`` y ``mdit-py-plugins`` salen de ``pyproject.toml`` y ``uv.lock`` (``markdown-it-py`` sigue como dependencia de ``rich``, que usa import-linter). El gancho ``source-read`` de Mermaid se conserva sin cambios: ya no recibe Markdown y su retirada corresponde a la responsabilidad de Mermaid.

**Mecanismos.** ``check_links`` rechaza cualquier ``.md`` en la raíz documental (R16 del estándar RST) y ya no clasifica material de terceros; ``check_toctree`` lee solo RST; ``check_report_identity`` y el modelo de requisitos ya no excluyen ``knowledge-base/references/``; ``document_disposition`` deja de admitir la conversión ``CONVERT``; el lector Markdown deja de leer etiquetas ``(x)=``. D8 (``convert_markdown.py``) y D9 (``compare_conversion.py``) se retiran con sus pruebas: dependían del analizador de MyST y no queda Markdown que convertir (inventario de mecanismos, §15.8). Las pruebas de construcción y de diagramas se escriben en RST.

**Literales técnicos (§131).** El límite de la 1.3.0 (literales anidados que perdían su formato de código) se recupera en 148 negritas o cursivas, que parten la marca alrededor del literal (estándar RST, §6.1 y R17). Quedan como límite 39 títulos de flujo de casos de uso, cuya negrita lee el modelo de requisitos seguida de la marca de estado, 1 en el registro de ejecuciones (propuesta) y 43 textos de enlace. El experimento E5 (``tools/experiments/technical_literals.py``) compara la fuente con el sitio construido: 21 440 literales en línea, todos publicados igual como código; 0 alteraciones significativas; 73 palabras con comillas de cita o puntos suspensivos tipográficos en el texto, que no son datos (:download:`evidencia </quality/experiments/technical-literals.json>`).

**Lectura de Markdown (§130; QA140-07).** No queda un lector Markdown de documentos: ``markdown_reader.py`` se retiró y ``source_documents`` resuelve y lee solo ``.rst`` (un artefacto que solo existe en Markdown se rehúsa, código 2); los verificadores del modelo de requisitos y de cumplimiento leen solo RST, y las vistas generadas se escriben solo en RST. Se conservan, con responsabilidad vigente, los enlaces y anclas de ``README.md`` (``readme_reader.py``, para ``check_links``), el conteo de enlaces de ``README.md`` y ``third_party/`` en ``document_disposition`` y la notación en línea de los valores calculados (``markdown_inline``). Los 18 archivos del fixture Markdown y las pruebas que comparaban formatos se retiraron; las que probaban comportamiento vigente se reescribieron en RST (detalle por módulo en el :ref:`inventario de mecanismos, §15.9 <engineering-mechanism-inventory-15-9-lectura-de-markdown-retirada-1-4-0-130>`).

.. _engineering-documentation-strategy-24-retirada-de-mermaid-1-4-0:

24. Retirada de Mermaid (1.4.0, §132 a §140)
--------------------------------------------

Los recuentos de Mermaid de los §2, §6 y §11 son mediciones de su fecha y se conservan. Al cerrar el análisis de la 1.4.0 no queda ningún bloque Mermaid: 19 se sustituyeron por PlantUML con su significado (fuentes ``doc/<área>/diagrams/*.puml`` y su SVG) y los 3 de ``doc/analysis/`` se rehicieron con los modelos de análisis. Se retiraron ``sphinxcontrib-mermaid`` 1.0.0 (y su dependencia transitiva PyYAML) de ``pyproject.toml`` y ``uv.lock``, ``mermaid_version`` y el gancho ``source-read`` de ``conf.py``, la directiva ``mermaid`` del lector RST y de las condiciones del estándar, y el bloque de prueba de la construcción. Control discriminante: un ``.. mermaid::`` añadido a una copia de la documentación hace fallar ``sphinx-build -W`` («Unknown directive type "mermaid"»); sin él, la construcción termina con código 0. PlantUML (DN-08) es el único mecanismo de diagramas.

**Inventario de los 22 bloques sustituidos** (ubicación en ``7f88cfd``; las secuencias de la Parte 2 cuentan como cinco filas en una):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Ubicación
     - Representación real
     - Disposición (fuente en ``doc/<área>/diagrams/``)
   * - ``analysis/domain-model.rst, §1``
     - Conceptual
     - Rehecho por el análisis del dominio (tres vistas conceptuales)
   * - ``analysis/processes.rst``
     - Actividad
     - Rehecho por el análisis (actividades de P1 y P3)
   * - ``analysis/system-context.rst``
     - Contexto (no UML)
     - Rehecho por el análisis (diagrama de contexto)
   * - ``architecture/01-architecture.rst, §3``
     - Paquetes (dependencias permitidas)
     - ``01-architecture-component-dependencies``
   * - ``architecture/01-architecture.rst, §4``
     - Clases de diseño
     - ``01-architecture-entities-and-contracts``
   * - ``architecture/01-architecture.rst, §6``
     - Estados del job
     - ``01-architecture-job-lifecycle`` (añadida la recuperación al arrancar de CANCELLATION_REQUESTED a CANCELLED)
   * - ``architecture/02-flows…, §1.1 a §1.5``
     - Secuencia (cinco)
     - ``02-flows-enqueue``, ``-expansion``, ``-download``, ``-cancellation``, ``-recovery-and-resume`` (las publicaciones de eventos pasan a mensajes asíncronos)
   * - ``architecture/02-flows…, §2.1``
     - Entidad-relación
     - ``02-flows-sqlite-model`` (padre «cero o uno», como admite ``parent_id``)
   * - ``architecture/03-target…, §2.2``
     - Dependencias medidas
     - ``03-target-verified-dependency-graph``
   * - ``architecture/03-target…, §10.1``
     - Componentes (arquitectura objetivo ya documentada)
     - ``03-target-logical-view``
   * - ``architecture/03-target…, §16.2``
     - Flujo informativo entre procesos
     - ``03-target-current-execution-flow``
   * - ``architecture/03-target…, §18.1``
     - Componentes por capacidad
     - ``03-target-capabilities``
   * - ``engineering/validation-use-case-model.rst, §3``
     - Casos de uso
     - ``validation-use-case-model-overview``
   * - ``project-management/iteration-plan-e3.rst, §3``
     - Grafo de precedencia (no UML)
     - ``iteration-plan-e3-unit-dependencies`` (añadidas U13 a U16 y sus 9 dependencias de la tabla)
   * - ``requirements/requirements-analysis.rst, §3.1``
     - Ishikawa (no UML)
     - ``requirements-analysis-fishbone``
   * - ``requirements/requirements-analysis.rst, §13.10``
     - Grafo de dependencias (no UML)
     - ``requirements-analysis-decision-relations``
   * - ``requirements/requirements-analysis.rst, §13.13``
     - Estados con elegibilidad
     - ``requirements-analysis-job-lifecycle`` (divergencias con el código registradas en la trazabilidad, §11.5)
   * - ``requirements/use-case-model.rst, §3``
     - Casos de uso
     - ``use-case-model-overview`` (resaltados los UC con «Arquitectura: Sí»)

Divergencias registradas y no corregidas al convertir (corregirlas sería reconciliar contenido): las dependencias y clases de la Parte 1 difieren del código actual; el ciclo de vida del §13.13 del análisis de requisitos omite tres transiciones del código. Ninguna conversión introdujo arquitectura futura.
