.. _standards-rst-representation:

==================================
Representación en reStructuredText
==================================

:Responsabilidad: estándar de representación de la documentación propia de ehangor en reStructuredText: encabezados, identificadores, etiquetas, metadatos, listas, tablas, referencias, inclusiones, diagramas, plantillas, glosario, navegación y contenido generado, con sus excepciones.
:Estado: estándar **revisado** (vocabulario de la :ref:`normativa, §7 <standards-index-7-estados-de-normativa-121-51>`); no aprobado. Revisión individual de la instrucción 1.2.1 (§50 a §56 y §99), 2026-11-28: experimento aislado de PlantUML (§10), condiciones R14 y R15 y atributos de las condiciones (§16). Establecido en la instrucción ehangor 1.2.0 (§93). El estándar entero rige desde su aprobación por el Responsable para los documentos que se escriban o conviertan a RST (:ref:`DN-03 <standards-index-dn-03-aprobacion-de-la-representacion-en-restructuredtext>`). **Reconciliado con la 1.3.0 (§49, §50, §80 y §82), 2026-11-28:** RST es el formato canónico de la documentación propia y la transición controlada está autorizada; cada lote empieza cuando cumple sus condiciones de inicio (población, autoridades, lectores y verificadores, referencias y anclas, criterios y línea base: 1.3.0, §82), que incluyen las de la :ref:`estrategia documental, §5 <engineering-documentation-strategy-5-condiciones-para-migrar-y-para-retirar-originales>`. R4, R11 y R13, y R3, R5, R8 y R9 en su dirección, proceden de disposiciones autorizadas; las formas concretas siguen siendo propuestas que orientan la conversión sin detenerla. Antecedente: hasta la 1.2.1 esta cabecera decía «No autoriza ninguna conversión».
:Fuentes: la decisión confirmada de que RST es el formato canónico propio (instrucción 1.2.0, §87; reiterada en la 1.3.0, §50 y §80, sin Markdown como segundo formato canónico permanente); el :doc:`análisis de Sphinx </knowledge-base/research/sphinx-analysis>` (usos medidos de ``toctree``, ``:ref:``, etiquetas e inclusiones en su ``doc/``), del que solo se recupera lo necesario (§88); comprobaciones con docutils y Sphinx 8.2.3 del entorno fijado en ``uv.lock``, citadas donde se usan. **Las convenciones de este estándar son decisiones de ehangor**, no reglas de RST ni de Sphinx, salvo donde se dice que la herramienta las impone.

1. Necesidad
------------

La conversión a RST exige que el verificador tenga un lector RST que produzca el mismo modelo que el lector Markdown (:ref:`estrategia documental, §3 <engineering-documentation-strategy-3-dependencia-de-markdown-del-verificador>`). Un lector solo puede escribirse si cada construcción tiene **una** forma: si cada documento convertido eligiera sus encabezados, tablas o marcas, el lector tendría que adivinar, y la preservación de identificadores, estados y relaciones no se podría comprobar. RST admite varias formas para casi todo (subrayados de encabezado arbitrarios, cuatro clases de tabla, metadatos como campos o como ``meta``); este estándar fija una.

.. _standards-rst-representation-2-alcance-y-excepciones:

2. Alcance y excepciones
------------------------

Se aplica a los documentos de la raíz documental (``doc/`` desde la instrucción 1.3.0). **Desde la 1.4.0 (§125 a §131) la raíz documental es solo RST**: 0 documentos Markdown, propios o de terceros, y MyST fuera de la construcción (R16; :doc:`ADR-0040 </architecture/decisions/adr-0040-reference-material-outside-the-documentation>`). **No se convierten** y conservan su formato (instrucción 1.2.0, §93), fuera de la raíz documental o con un formato que no es narrativo:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Excepción
     - Ejemplos
     - Motivo
   * - Material de terceros
     - ``reference-material/`` (fuera de ``doc/`` desde la 1.4.0; lo presenta :doc:`material de referencia </knowledge-base/references/index>`)
     - No es documentación propia; no se modifica
   * - Archivos que lee la plataforma
     - ``README.md``, ``LICENSE``
     - GitHub los presenta; la documentación puede incluirlos (§9)
   * - Licencias
     - ``LICENSE``, avisos de licencia de terceros
     - Texto legal que no se reescribe
   * - Fuentes bibliográficas
     - Material de referencia y sus inventarios de procedencia
     - Conservan su forma original
   * - Formatos estructurados
     - Evidencia JSON y texto de ``quality/experiments/``, ``document-disposition.csv``, ``pyproject.toml``
     - Los leen programas; su formato es su contrato
   * - Configuración
     - ``conf.py``
     - Es código

3. Encabezados
--------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Nivel
     - Forma
     - Ejemplo
   * - Título del documento (uno por documento)
     - ``=`` encima y debajo
     - ``=====`` / ``Normativa`` / ``=====``
   * - Sección
     - ``-`` debajo
     - ``Necesidad`` / ``---------``
   * - Subsección
     - ``~`` debajo
     - —
   * - Cuarto nivel
     - ``^`` debajo; se evita: si hace falta, el documento probablemente tiene dos responsabilidades
     - —

El subrayado tiene al menos la longitud del título. Es la convención de ``doc/internals/organization.rst`` de Sphinx (035a07c): título con ``=`` encima y debajo, secciones con ``-``, subsecciones con ``~``. Docutils deduce los niveles por el orden de aparición, así que la tabla solo es necesaria para que todos los documentos coincidan; un salto de nivel incoherente es un error de docutils. **Los números de sección pueden seguir en el texto del título**, pero no son identidad: se cita por etiqueta (§5).

.. _standards-rst-representation-4-metadatos:

4. Metadatos
------------

Los metadatos de cada familia (:ref:`gestión de configuración, §7 <standards-configuration-management-7-metadatos-58>`) se escriben como **lista de campos inmediatamente después del título**, con los mismos nombres que la cabecera Markdown:

.. code-block:: rst

   =========
   Normativa
   =========

   :Responsabilidad: autoridad normativa propia de ehangor.
   :Estado: estándar propuesto.
   :Fuentes: …

Comprobado con el entorno fijado (2026-11-27): docutils convierte esa lista en el nodo ``docinfo`` del documento, Sphinx la presenta en la página y la construcción con ``-W`` termina con 0. Una lista de campos **antes** del título, en cambio, Sphinx la toma como metadatos de archivo y no la muestra (comprobado: el texto no aparece en el HTML); se reserva para los campos propios de Sphinx (``:orphan:``, ``:tocdepth:``). No se usa ``.. meta::``, que produce etiquetas ``<meta>`` de HTML para buscadores y no se presenta al lector. La referencia ``kaupamex-docs`` usa ``.. meta::`` con campos de artefacto, tipo, estado, versión y fechas (por ejemplo, ``source/normativa/procedimientos/proc-git-workflow.rst``); no se adopta: oculta el estado al lector y su campo de versión contradice la identidad persistente.

.. _standards-rst-representation-5-identificadores-y-etiquetas:

5. Identificadores y etiquetas
------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Etiqueta
     - Ejemplo
   * - Documento
     - Una etiqueta antes del título: la ruta sin extensión relativa a la raíz documental, con ``/`` sustituida por ``-``, **fijada al crear o convertir el documento y no cambiada si se mueve**
     - ``.. _standards-configuration-management:``
   * - Artefacto con identificador de catálogo
     - El identificador en minúsculas
     - ``.. _uc-03:``, ``.. _adr-0020:``
   * - Sección citada desde otro documento
     - Etiqueta del documento, guion y un nombre corto en inglés
     - ``.. _standards-configuration-management-naming:``

Las etiquetas están en minúsculas, en inglés y en *kebab-case*. **Solo se etiqueta lo que se cita**, además del documento. Sphinx exige que sean únicas en todo el proyecto: comprobado con el entorno fijado, una etiqueta repetida en dos documentos produce el aviso ``duplicate label``, que con ``-W`` hace fallar la construcción. La etiqueta del documento es la que conserva su identidad cuando cambia la ruta (lección de Sphinx sobre páginas movidas, :ref:`análisis de Sphinx, §5 <knowledge-base-research-sphinx-analysis-5-identidad-persistente-y-paginas-movidas-39>`).

6. Referencias
--------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Referencia
     - Forma
     - Regla
   * - A un documento o una sección propios
     - :literal:`:ref:\`texto <etiqueta>\``
     - Forma preferente: no depende de la ruta
   * - A un documento por su ruta
     - :literal:`:doc:\`ruta\``
     - Solo en índices y listas de navegación, donde la ruta es el dato
   * - A un término
     - :literal:`:term:\`término\``
     - Destino en el glosario (§12)
   * - Externa
     - ```texto <https://…>`__``
     - Enlace anónimo; la URL junto al texto
   * - A un archivo del repositorio fuera de la raíz documental
     - Ruta literal entre comillas invertidas dobles
     - No se enlaza con una ruta relativa que dependa de la profundidad
   * - A un archivo del material de terceros (``reference-material/``)
     - :literal:`:download:\`texto <../../reference-material/…>\``, ruta relativa al documento
     - Excepción a la fila anterior (1.4.0, ADR-0040): el sitio publica una copia exacta del original, la construcción con ``-W`` falla si falta y ``check_links`` comprueba la misma ruta

Comprobado con el entorno fijado: una referencia ``:ref:`` a una etiqueta inexistente produce el aviso ``undefined label``, que con ``-W`` hace fallar la construcción. ``nitpicky`` se evalúa con la migración (:ref:`análisis de Sphinx, §4 <knowledge-base-research-sphinx-analysis-4-nitpicky-y-sus-excepciones-39>`).

.. _standards-rst-representation-6-1-literales-tecnicos:

6.1 Literales técnicos (1.4.0, §131)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Un comando, una opción de la línea de órdenes (``--keep-waiting``), una ruta, un identificador, un valor o un carácter significativo (``--``, ``...``, comillas que forman parte del dato) se escriben como literal en línea (:literal:`\`\`texto\`\``). Dentro de un literal Sphinx no aplica la transformación tipográfica (``smartquotes``), que en el texto cambia ``--`` por una raya, ``...`` por puntos suspensivos y las comillas rectas por «» (``language = "es"``).

- RST no anida marcas: un literal no va dentro de una negrita, una cursiva ni el texto de un enlace. La negrita se parte alrededor del literal, con un espacio escapado (``\␣``) donde no hay espacio (R17):

  .. code-block:: rst

     **Ejemplos de referencia leídos (Thyrox,** ``5bc5c6b``\ **, sin copiar código):**
- Excepción: el título de un flujo de caso de uso (``**A1. …**``) es una sola negrita seguida directamente de la marca ``[estado: …]``, como la lee el modelo de requisitos (§7, R14); un literal de su título queda como texto de la negrita, con sus caracteres escapados.
- El texto visible de un rol (``:doc:``, ``:ref:``, ``:download:``) no puede ser literal. Si el texto es un literal, se acepta como texto del enlace siempre que no contenga caracteres que la transformación tipográfica cambie; si los contiene, el literal va fuera del enlace.
- Una cita de un mensaje o un título ajeno entre comillas rectas en el texto se publica con «»: es tipografía de la cita, no del dato. Si las comillas forman parte del dato, el dato va como literal.

7. Listas
---------

- Viñetas con ``-``.
- Listas numeradas con números explícitos (``1.``) cuando otro texto cita el número (por ejemplo, los pasos del flujo básico de un caso de uso, que se citan como «paso 3» y que el verificador lee como lista numerada); ``#.`` en el resto.
- Las marcas que el verificador lee dentro de una lista (por ejemplo, :literal:`\`[estado: …]\`` en los flujos alternativos) se conservan con el mismo texto.
- Las listas de campos se reservan para los metadatos (§4) y las listas de definiciones para definir términos dentro de un documento que no son del glosario.

8. Tablas
---------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Caso
     - Forma
   * - Catálogos y tablas que lee un verificador o un generador
     - ``.. list-table::`` con ``:header-rows: 1`` y ``:widths:``: **una sola forma** para el lector RST
   * - Tablas largas o con celdas de varias líneas
     - ``.. list-table::`` (directriz)
   * - Tablas cortas de celdas breves
     - Tabla simple de docutils
   * - Datos que ya tienen una fuente estructurada versionada
     - ``.. csv-table::`` con ``:file:`` sobre esa fuente; no se copian sus filas

No se usan tablas de rejilla dibujadas a mano: son difíciles de mantener y de comparar en un *diff*.

9. Inclusiones
--------------

- ``.. include::`` solo para **presentar** un archivo cuya autoridad está en otro sitio sin duplicarla; es el patrón con el que el ``doc/`` de Sphinx presenta ``CHANGES.rst``, ``AUTHORS.rst`` y otros archivos de la raíz (:ref:`análisis de Sphinx, §1 <knowledge-base-research-sphinx-analysis-1-arbol-doc-37>`).
- ``.. literalinclude::`` para fragmentos de código o configuración, con ``:lines:`` o ``:pyobject:``, en vez de copiarlos.
- No se incluye un texto normativo dentro de otro documento normativo: se cita por etiqueta.

.. _standards-rst-representation-10-diagramas:

10. Diagramas
-------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Directiva
     - Situación
   * - Todos los diagramas: UML (clases, estados, secuencias, casos de uso, paquetes) y no UML (contexto, procesos, dependencias, planificación, causa y efecto)
     - PlantUML, **única herramienta de diagramas** (instrucción 1.4.0, §132 a §140; antes, herramienta preferente para UML formal: 1.2.0, §87; 1.3.0, §50): ``.. figure::`` del SVG generado, junto a su fuente ``.puml``. No se crea ningún diagrama Mermaid nuevo. Cada diagrama usa la notación de su tipo de conocimiento, no la traducción de las cajas y flechas de otra herramienta (RQ8)
     - **Decidido** (:ref:`DN-08 <standards-index-dn-08-mecanismo-de-representacion-y-construccion-de-plantuml-121-99>`): fuente ``.puml`` y SVG versionado junto a ella, generado con ``python -m tools.documentation.diagrams.render_diagrams`` (PlantUML 1.2026.10 fijado por SHA-256, Graphviz) y citado con ``figure``; la construcción no necesita Java; ``tools.documentation.diagrams.check_diagrams`` verifica existencia, formato, ausencia de imagen de error, fuente incrustada, sello y versión. Los diagramas Mermaid existentes no se transforman automáticamente (1.3.0, §92); en la 1.4.0 se sustituyen uno a uno, con su significado
   * - Mermaid (retirado, 1.4.0)
     - Ninguno: ``.. mermaid::`` no existe en la construcción
     - Los 22 bloques se sustituyeron por PlantUML (19 por conversión semántica y 3 al rehacer el análisis del dominio); ``sphinxcontrib-mermaid``, ``mermaid_version`` y el gancho ``source-read`` se retiraron de ``conf.py``, ``pyproject.toml`` y ``uv.lock``. Una directiva ``mermaid`` hace fallar la construcción con ``-W`` (control comprobado: «Unknown directive type "mermaid"»)

La fuente del diagrama es editable y está en el documento o junto a él; nunca solo una imagen generada.

**Experimento aislado de PlantUML (1.2.1, §99)**, el 2026-11-28, fuera del repositorio (en ``/tmp``, con un entorno virtual propio; no cambia ``pyproject.toml``, ``uv.lock`` ni la construcción vigente):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Condición
     - Resultado
     - Orden
   * - Java
     - OpenJDK 21.0.13 disponible en el entorno
     - ``java -version``
   * - Graphviz
     - 2.43.0 disponible
     - ``dot -V``
   * - JAR de PlantUML
     - No hay paquete del sistema; Maven Central rechazado por la política de red (HTTP 403). Se obtuvo de un paquete npm que lo incluye (``node-plantuml-latest`` 2.4.0, ``vendor/plantuml.jar``, SHA-256 ``9014a0fb…f2f``): PlantUML 1.2022.12, distribución GPL
     - ``java -jar plantuml.jar -version``
   * - ``sphinxcontrib-plantuml``
     - 0.31 (BSD) desde PyPI, con Sphinx 8.2.3 y MyST 4.0.1 en el entorno aislado
     - ``pip install`` en el entorno aislado
   * - Alternativa A: generar en la construcción
     - Directiva ``{uml}`` en MyST con ``plantuml = "java -jar …"`` y salida SVG: construcción con ``-W`` en 0, unos 9 s. Sin el JAR: aviso «error while running plantuml» y código 1. Con un diagrama inválido: código 1. **Sin Graphviz** (``GRAPHVIZ_DOT`` inexistente): **código 0** y un SVG que dice «Cannot find Graphviz»: falso verde
     - ``sphinx-build -E -W --keep-going -q -b html``
   * - Alternativa B: salida versionada, como Sphinx
     - ``.puml`` y SVG generado junto a él, citado con ``{figure}``: construcción con ``-W`` en 0 **sin Java ni extensión**. La generación tarda unos 2 s y es determinista en el mismo entorno (dos generaciones idénticas byte a byte). El SVG **incrusta la fuente** (con ``--`` escrito como ``- -``) y la versión de PlantUML, Java y el sistema: un control de frescura puede comparar la fuente sin Java, pero no la igualdad de bytes entre entornos
     - ``java -jar plantuml.jar -tsvg modelo.puml``; ``cmp``
   * - PlantUML sin Graphviz
     - Un diagrama de clases sin Graphviz termina con 0 y produce la imagen de error; con ``!pragma layout smetana`` se dibuja sin Graphviz
     - ``GRAPHVIZ_DOT=/inexistente java -jar plantuml.jar -tsvg …``

**Límites del experimento** (registrados por decisión de coordinación de la 1.2.1, hallazgo QA-17): (1) **vía de obtención alternativa**: el JAR no procede de una fuente oficial de PlantUML; Maven Central respondió HTTP 403 porque no estaba entre los registros permitidos del entorno, y se usó un paquete de npm, registro permitido, que incluye una copia del JAR. No se eludió una prohibición del Responsable ni se publicó nada, pero la vía fue alternativa a la bloqueada; (2) **resultados declarados**: no hay registro estructurado versionado del experimento (``quality/experiments/``), solo esta tabla y las órdenes para reproducirlo; (3) la versión del JAR (1.2022.12) no es la que se fijaría. **DN-08 debe repetir la prueba con una fuente oficial de PlantUML** y conservar su registro antes de adoptar cualquier alternativa.

Referencias: Sphinx versiona ``doc/_static/translation.puml`` con ``translation.svg`` y ``translation.png`` generados por ``doc/_static/Makefile`` (``plantuml -tsvg $<``) y los cita con ``.. figure:: /_static/translation.*`` en ``doc/usage/advanced/intl.rst`` (``035a07c``); no tiene control de frescura. ``kaupamex-docs`` usa ``sphinxcontrib.plantuml`` y una extensión propia de caché (``source/plantuml_cached.py``, ``8fa9ef9``) que sirve SVG prerenderizados y exige mantener idéntica una función de *hash* en dos archivos. La comparación y la recomendación están en la ficha DN-08.

**1.3.0 (DN-08 resuelta).** La prueba se repitió con fuente oficial el 2026-11-28: Maven Central, ``plantuml`` 1.2026.10, SHA-256 igual al ``.sha256`` publicado y firma ``.asc`` válida (clave «PlantUML JAR Signing Key», huella ``C08C18EE1706DB378BD993C8019586D44BD80213``, no certificada por terceros: el ancla es la suma publicada). El límite (1) del experimento de la 1.2.1 queda resuelto para el JAR fijado; el JAR de GitHub Releases, con otro SHA-256 y sin suma publicada accesible, se rechaza. Límites vigentes: igualdad de bytes no garantizada entre entornos (fuentes de Java, Graphviz del sistema, anotado en el sello); una sola sección ``@startuml`` sin ``!include`` por fuente; las marcas de error son textos y se revalidan al cambiar la versión fijada. Evidencia: commits ``3283e54`` y ``9a2e5e7``; pruebas en ``tests/tools/documentation/diagrams/``.

.. _standards-rst-representation-11-plantillas:

11. Plantillas
--------------

Las plantillas metodológicas (:doc:`templates/ </standards/templates/index>`) muestran la estructura de un producto de trabajo **dentro de un bloque** ``.. code-block:: rst``, de modo que sus etiquetas y sus campos de ejemplo no se convierten en etiquetas reales del proyecto (las etiquetas son globales, §5). Las plantillas de presentación de Sphinx (HTML con Jinja) irían en ``_templates/`` de la raíz documental; no se mezclan (§75).

.. _standards-rst-representation-12-glosario:

12. Glosario
------------

Un solo glosario, ``glossary.rst`` en la raíz documental, con la directiva ``.. glossary::`` y secciones por tipo de vocabulario; los documentos lo citan con ``:term:``. Al migrar sustituye a ``architecture/design-vocabulary.rst``, que se convierte y no se copia (:ref:`estrategia documental, §12 <engineering-documentation-strategy-12-glosario-111-49>`).

13. Navegación
--------------

- ``toctree`` con ``:caption:`` en el índice raíz, por bloques de lector (:ref:`estrategia documental, §13 <engineering-documentation-strategy-13-navegacion-111-50>`).
- Índices de área con ``:maxdepth: 1`` y la lista explícita de documentos; no se usa ``:glob:`` en índices nuevos, porque incluye documentos sin decidir su orden ni su lugar.
- ``:hidden:`` solo cuando la página presenta los documentos en su texto.
- Ningún documento fuera de todo ``toctree``: la construcción con ``-W`` lo rechaza.

14. Contenido generado
----------------------

Las secciones generadas se delimitan con comentarios RST:

.. code-block:: rst

   .. functional-requirements:start

   .. list-table::
      …

   .. functional-requirements:end

Comprobado con docutils del entorno fijado: ``.. functional-requirements:start`` se analiza como comentario (nodo ``comment``) y no aparece en el HTML. El contenido entre marcas lo escribe el generador (``--write``) y el verificador lo compara; nunca se edita a mano.

15. Contrato del estándar
-------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Contenido
   * - Propósito
     - El del §1: una forma por construcción, para que la conversión preserve contenido y relaciones y un lector RST pueda comprobarlo
   * - Alcance
     - §2
   * - Autoridad
     - Lo aprueba el Responsable; lo aplica quien escribe o convierte un documento a RST y quien escribe el lector RST del verificador
   * - Fundamentos
     - **Convención propia** en todas sus formas, salvo lo que la herramienta impone (unicidad de etiquetas, niveles coherentes de encabezado, huérfanos con ``-W``), comprobado con docutils y Sphinx 8.2.3 del entorno fijado. **Ejemplos de referencia leídos:** Sphinx, ``doc/internals/organization.rst``, líneas 1 a 3 (título con ``=`` encima y debajo), 8 (sección con ``-``) y 15 (subsección con ``~``) en ``035a07c`` → §3; patrón de inclusión de archivos de la raíz (:ref:`análisis de Sphinx, §1 <knowledge-base-research-sphinx-analysis-1-arbol-doc-37>`) → §9; salida PlantUML versionada (``doc/_static/Makefile``) → §10. ``kaupamex-docs``: metadatos en ``.. meta::`` (``source/normativa/procedimientos/proc-git-workflow.rst``), no adoptado → §4. Ninguna regla se atribuye a UML ni a GRAPPLE
   * - Elementos sujetos
     - Documentos propios en RST, sus etiquetas, sus metadatos y las secciones generadas
   * - Excepciones
     - §2
   * - Relaciones
     - :doc:`Estrategia documental </engineering/documentation-strategy>` (dirección, condiciones y transición); :doc:`gestión de configuración </standards/configuration-management>` (metadatos por familia, nombres, N9); :doc:`plantillas metodológicas </standards/templates/index>`; :doc:`modelo de verificación </quality/verification-model>`
   * - Procedimiento de aplicación
     - La transición de ocho pasos de la :ref:`estrategia documental, §18 <engineering-documentation-strategy-18-transicion-en-ocho-pasos-120-92>`; un documento se convierte entero, en un commit de formato separado de cualquier movimiento
   * - Mecanismos de verificación
     - §16
   * - Evidencia
     - Construcción con ``-W`` y salidas del verificador con los dos lectores sobre el mismo contenido
   * - Condiciones de revisión
     - Al resolver DN-08 (PlantUML); al cualificar el lector RST (instrumento de diez condiciones); al convertir el primer área piloto

.. _standards-rst-representation-16-condiciones-y-verificacion:

16. Condiciones y verificación
------------------------------

Desde la 1.2.1, ``source_suffix`` de ``conf.py`` admite ``.md`` y ``.rst``, la construcción con ``-W`` lee los ``.rst`` y ``tools/documentation/check_links.py`` (gate ``docs``) comprueba en RST ``:doc:``, ``:ref:``, ``:term:`` y las etiquetas duplicadas; los verificadores de requisitos y de cumplimiento leen Markdown o RST con el lector ``tools/documentation/rst_reader.py`` (integraciones ``f9c385b`` y ``2a19894``). **Desde la 1.4.0** ``source_suffix`` solo admite ``.rst`` y MyST no está en la construcción (R16). **El lector lee las construcciones de este estándar, pero no impone su forma** (acepta cualquier tabla de docutils, cualquier subrayado coherente y no exige la posición de los metadatos): R1, R2, R3, R6, R14 y R15 siguen candidatas. Atributos de la :ref:`normativa, §8 <standards-index-8-condiciones-normativas-121-53>`; fuente por omisión: convención propia (§93 de la 1.2.0); aplicabilidad por omisión: documentos propios en RST (§2); obligatoriedad: condicional, rige cuando un documento propio esté en RST. Hoy hay **0 documentos** ``.rst`` **propios** en la raíz documental (``git ls-files 'docs/source/*.rst'``, ``982765d``): ninguna condición es todavía observable sobre contenido real, aunque las integradas fallarían ante el primero que las incumpla.

**Definición:**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Condición
     - Fuente
     - Excepciones
     - Estado
   * - R1
     - Encabezados con la forma del §3
     - Convención de Sphinx (``organization.rst``) adoptada
     - Ninguna
     - Revisada
   * - R2
     - Metadatos como lista de campos tras el título, no ``.. meta::``
     - Convención propia; comprobación con docutils
     - Campos propios de Sphinx antes del título (``:orphan:``, ``:tocdepth:``)
     - Revisada
   * - R3
     - Etiqueta de documento antes del título, estable al mover
     - Convención propia; lección de Sphinx sobre páginas movidas
     - Ninguna
     - Revisada
   * - R4
     - Etiquetas únicas y referencias resueltas
     - Impuesta por Sphinx
     - Ninguna
     - Revisada
   * - R5
     - Referencias internas con ``:ref:``; ``:doc:`` solo en navegación; las demás formas del §6
     - Convención propia
     - Índices
     - Revisada
   * - R6
     - Catálogos y tablas leídas por herramientas en ``list-table``
     - Convención propia, necesaria para el lector
     - Ninguna
     - Revisada
   * - R7
     - Inclusiones solo para presentar o citar código
     - Convención propia; patrón de Sphinx
     - Ninguna
     - Revisada
   * - R8
     - Diagramas con fuente editable, todos en PlantUML (fuente ``.puml`` junto a su SVG)
     - 1.2.0, §87; 1.4.0, §132 a §140
     - Ninguna (Mermaid retirado, §10)
     - Revisada (DN-08 resuelta en la 1.3.0)
   * - R9
     - Plantillas en bloques de código, sin etiquetas reales
     - Convención propia
     - Ninguna
     - Revisada
   * - R10
     - Un solo glosario; términos citados con ``:term:``
     - Convención propia
     - Ninguna
     - Revisada
   * - R11
     - Ningún documento fuera de un ``toctree``; sin ``:glob:`` en índices nuevos; ``:hidden:`` solo si la página presenta los documentos
     - Impuesta por Sphinx (huérfanos); convención propia (resto)
     - Ninguna
     - Revisada
   * - R12
     - Contenido generado entre comentarios de marca, igual a su cálculo
     - Convención propia
     - Ninguna
     - Revisada para los documentos que leen los verificadores; pendiente para el resto
   * - R13
     - Las excepciones del §2 conservan su formato
     - 1.2.0, §93
     - Ninguna
     - Revisada
   * - R14
     - Listas numeradas con números explícitos cuando se citan; las marcas que el verificador lee dentro de una lista se conservan con el mismo texto (§7)
     - Convención propia, necesaria para la equivalencia estructural
     - Ninguna
     - Revisada
   * - R15
     - Sin tablas de rejilla dibujadas a mano (§8)
     - Convención propia
     - Ninguna
     - Revisada
   * - R16
     - La raíz documental no contiene documentos Markdown (§2)
     - Instrucción 1.4.0, §125 a §128; ADR-0040
     - ``README.md`` y ``third_party/``, fuera de la raíz
     - Revisada
   * - R17
     - Los literales técnicos se escriben como literal, sin anidar, y conservan sus caracteres en el sitio (§6.1)
     - Instrucción 1.4.0, §131
     - Enlaces cuyo texto entero era un literal sin caracteres tipográficos (se publican como texto del enlace); títulos de flujo de casos de uso (§6.1)
     - Revisada

**Verificación:**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Criterio de cumplimiento
     - Método
     - Instrumento
     - Evidencia
   * - R1
     - Un solo título con ``=`` encima y debajo; secciones ``-``; subsecciones ``~``
     - Automática integrada
     - ``check_links.py`` (``rst_standard.py``) en el gate ``docs``
     - 178 documentos propios en RST en ``0e2f2e1``: 0 problemas
   * - R2
     - El árbol de docutils tiene ``docinfo`` con ``Responsabilidad`` y ``Estado`` según la familia; ningún nodo ``meta``
     - Automática integrada (parcial: posición de la lista de campos y ausencia de ``meta``) + revisión semántica (campos de cada familia)
     - ``check_links.py`` (``rst_standard.py``); revisión
     - 178 documentos propios en RST en ``0e2f2e1``: 0 problemas
   * - R3
     - La etiqueta existe; no cambia al mover el documento
     - Automática integrada para la existencia; revisión semántica para la estabilidad
     - ``check_links.py`` (``rst_standard.py``); comparación de etiquetas antes y después de un movimiento
     - 178 documentos propios en RST en ``0e2f2e1``: 0 problemas; etiquetas fijadas al convertir (esquema de la estrategia documental, §19)
   * - R4
     - Sin etiquetas duplicadas ni ``:ref:``/``:doc:`` sin destino
     - Automática integrada
     - ``check_links.py`` en el gate ``docs``; construcción con ``-W``
     - 178 documentos propios en RST en ``0e2f2e1``: ``check_links`` 0 rotos; construcción con ``-W`` sin avisos; casos negativos en las pruebas de ``check_links.py``
   * - R5
     - Las referencias internas usan la forma del §6
     - Revisión semántica
     - Revisión; el convertidor escribe la forma del §6
     - 178 documentos propios en RST en ``0e2f2e1``: referencias escritas por el convertidor (``:ref:`` con etiqueta explícita, ``:doc:``); revisión por muestreo de las auditorías por lotes
   * - R6
     - El lector encuentra las tablas leídas en ``list-table``
     - Automática integrada (parcial: tablas de secciones generadas) + equivalencia al convertir para los catálogos + revisión semántica (tablas de catálogo fuera de marcas)
     - ``check_links.py`` (``rst_standard.py``); ``compare_conversion.py`` hasta la 1.4.0 (retirado con MyST, recuperable con Git)
     - 178 documentos propios en RST en ``0e2f2e1``: 0 problemas; comparación de la conversión ``EQUIVALENT``
   * - R7
     - Cada ``include`` presenta una autoridad ajena o código
     - Revisión semántica
     - Revisión
     - 178 documentos propios en RST en ``0e2f2e1``: ningún ``include`` de documentos propios fuera de lo permitido (revisión de las auditorías por lotes)
   * - R8
     - El diagrama tiene su fuente junto a él
     - Revisión semántica (fuente junto al diagrama); automática integrada para las fuentes PlantUML (``check_diagrams`` en el gate ``docs``)
     - Revisión; ``tools.documentation.diagrams.check_diagrams`` (gate ``docs``) para PlantUML
     - 1.3.0: 22 bloques Mermaid en 10 documentos con su fuente; 0 fuentes PlantUML. 1.4.0, tras ``710a983``: 19 fuentes PlantUML con su SVG (``check_diagrams``: 0 problemas) ; al cerrar el análisis, 0 bloques Mermaid y las fuentes PlantUML de ``doc/analysis/`` añadidas por el análisis del dominio
   * - R9
     - Ninguna etiqueta de plantilla aparece como etiqueta real
     - Automática integrada por R4; revisión semántica
     - ``check_links.py`` y construcción con ``-W``
     - 178 documentos propios en RST en ``0e2f2e1``: ``check_links`` 0 rotos
   * - R10
     - Ningún ``:term:`` sin destino; un único ``glossary``
     - Automática integrada para los destinos; automática (candidata) para la unicidad del glosario
     - ``check_links.py`` (términos) y construcción con ``-W``; la unicidad no la comprueba ningún mecanismo
     - 178 documentos propios en RST en ``0e2f2e1``: 0 ``:term:`` sin destino; no hay ``glossary`` (el vocabulario de diseño no es un glosario: estrategia documental, §12)
   * - R11
     - La construcción con ``-W`` no informa de huérfanos; los índices nuevos no usan ``:glob:``
     - Automática integrada para los huérfanos; revisión semántica para ``:glob:`` y ``:hidden:``
     - Construcción con ``-W`` (``test_a_document_outside_every_toctree_fails``); ``check_toctree.py`` bajo demanda
     - ``check_toctree``: 0 rotas, 0 huérfanos, 237 de 237 alcanzables
   * - R12
     - El verificador no informa de diferencias
     - Automática integrada para los documentos que leen los verificadores de requisitos y de cumplimiento; automática (candidata) para el resto
     - ``check_requirements_model.py`` y ``check_compliance.py`` con el lector RST
     - 178 documentos propios en RST en ``0e2f2e1``: ``check_requirements_model`` y ``check_compliance`` OK; ``--write`` sin cambios
   * - R13
     - Ninguna ruta del §2 cambia de formato en una conversión
     - Revisión semántica
     - Revisión del diff de conversión
     - Conversión de la 1.3.0: las rutas del §2 conservan su formato (58 de terceros, ``predecessor-inventory.md``, JSON, CSV, configuración; matriz de disposición, ``NONE``). 1.4.0: los 58 de terceros, idénticos byte a byte a los entregados, salen a ``reference-material/``; ``predecessor-inventory`` se convierte a RST (deja de ser excepción; ``quality/experiments/predecessor-inventory-conversion.json``)
   * - R14
     - El lector RST produce los mismos pasos numerados y las mismas marcas que el lector Markdown
     - Automática al convertir + revisión semántica
     - ``compare_conversion.py`` (pasos numerados y marcas ``[estado: …]``) hasta la 1.4.0; sin Markdown que convertir, rige la revisión de las listas nuevas
     - Comparación completa de la conversión: ``EQUIVALENT``, modelo de requisitos con los mismos 213 pasos y 396 flujos (``quality/experiments/rst-conversion-comparison.json``)
   * - R15
     - Ninguna línea de tabla empieza con ``+-``
     - Automática integrada
     - ``check_links.py`` (``rst_standard.py``)
     - 178 documentos propios en RST en ``0e2f2e1``: 0 tablas de rejilla
   * - R16
     - Ningún ``.md`` bajo ``doc/``; ``source_suffix`` solo ``.rst``
     - Automática integrada
     - ``check_links.py`` (gate ``docs``: un ``.md`` en la raíz es un problema); ``test_the_configuration_reads_only_rst``
     - 1.4.0: 0 ``.md`` en ``doc/`` (antes 59); ``check_links`` 0 rotos
   * - R17
     - Ningún literal técnico anidado; ningún carácter significativo alterado en el HTML
     - Automática bajo demanda + revisión semántica
     - ``tools/experiments/technical_literals.py`` sobre la fuente y el sitio construido
     - ``quality/experiments/technical-literals.json``

**Recuento 1.4.0:** 17 condiciones; R16 es automática integrada y R17 automática bajo demanda y revisión semántica; R6 y R14 pierden la comparación al convertir (D9 retirado). El recuento anterior se conserva:

**Recuento:** 15 condiciones (13 de la 1.2.0 más R14 y R15), medido sobre el código integrado en ``0e2f2e1`` (1.3.0). Por clase (una condición mixta cuenta en cada clase que la verifica): automática integrada 11 (R1, R2, R3, R4, R6, R8, R9, R10, R11, R12, R15), automática bajo demanda 0, automática candidata 3 (incluye la comprobación al convertir) (R10 para la unicidad del glosario, R12 para documentos no leídos por un verificador, R14 al convertir), revisión semántica 10 (R2, R3, R5, R6, R7, R8, R9, R11, R13, R14), evidencia experimental 0, aprobación 0, externa 0. Diferencias con la 1.2.1: R1, R2, R3, R6 y R15 pasan a automática integrada con ``rst_standard.py``; R14 pasa a automática al convertir; R2, R6 y R14 añaden revisión semántica; R8 deja de estar pendiente de DN-08 y su parte PlantUML es automática integrada.
