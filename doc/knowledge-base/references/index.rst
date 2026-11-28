.. _knowledge-base-references-index:

======================
Material de referencia
======================

:Responsabilidad: identificar el material de terceros que :doc:`ADR-0011 </architecture/decisions/adr-0011-code-conventions>` hace obligatorio, registrar su procedencia y enlazar sus fuentes originales.
:Estado: vigente desde la instrucción 1.4.0 (§128); disposición en :doc:`ADR-0040 </architecture/decisions/adr-0040-reference-material-outside-the-documentation>`.

Las guías de clean code y los principios de nombres son material de terceros aportado al proyecto y distribuido con él (:doc:`ADR-0025 </architecture/decisions/adr-0025-reference-material-distribution>`). Se conservan **tal como se entregaron**, en Markdown, en la carpeta ``reference-material/`` de la raíz del repositorio, fuera de la documentación activa (``doc/``), que es solo reStructuredText. No se convierten ni se editan.

Cada enlace de esta página y de los documentos propios que citan una guía usa el rol ``:download:``: el sitio publica una copia exacta del archivo original, la construcción con ``-W`` falla si el archivo no existe y ``check_links`` comprueba la misma ruta.

Identidad y procedencia
-----------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Conjunto
     - Ubicación
     - Archivos
     - Procedencia comprobada
   * - Guías de clean code
     - ``reference-material/clean-code-guidelines/``
     - 57
     - Añadidas en ``queued-media-downloader`` por ``3af18d5`` (2026-11-23, ``doc/reference/clean-code-guidelines/``), sin cambios hasta ``d40f2d1``; importadas en ehangor por ``fd20093``
   * - Principios de nombres
     - ``reference-material/naming-principles/``
     - 1
     - Ídem (``doc/reference/naming-principles/``)

Hechos comprobados el 2026-11-28 (``git ls-files -s`` frente a ``git ls-tree`` de ``d40f2d1`` en el predecesor):

- Los 58 archivos de ``reference-material/`` son idénticos byte a byte a los entregados.
- ``b653aa9`` había reescrito los enlaces absolutos de seis guías (``method/extraction.md``, ``method/inversion.md``, ``practise/class.md``, ``practise/comment.md``, ``practise/naming.md`` y ``practise/nesting.md``) y había cambiado los finales de línea de los principios de nombres de CRLF a LF; esos siete archivos recuperaron su contenido entregado en la 1.4.0.
- El origen anterior al predecesor no consta en el repositorio. El bloque de metadatos de las guías (``home``, ``heroText``, ``category``) y sus enlaces absolutos (``/glossary/case.md``) corresponden a un sitio generado con VuePress: es una inferencia sobre su forma, no una procedencia verificada.

Limitaciones conocidas del material
-----------------------------------

- Sus enlaces internos son absolutos respecto del sitio de origen (``/practise/boolean``, ``/glossary/case.md#pascal-case``): no resuelven en el repositorio ni en la copia publicada. No se corrigen, porque el material no se modifica.
- ``glossary/robustness.md`` declara el título ``Fragility``, como en el original.

Inventario
----------

Población: **58** archivos (``git ls-files reference-material``). Título y categoría, los del bloque de metadatos de cada archivo (o su primer encabezado si no lo tiene).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Archivo
     - Título
     - Categoría
   * - :download:`clean-code-guidelines/README.md <../../../reference-material/clean-code-guidelines/README.md>`
     - Clean Code Guidelines
     - —
   * - :download:`clean-code-guidelines/design-pattern/composition.md <../../../reference-material/clean-code-guidelines/design-pattern/composition.md>`
     - Composition
     - Design Pattern
   * - :download:`clean-code-guidelines/glossary/availability.md <../../../reference-material/clean-code-guidelines/glossary/availability.md>`
     - Availability
     - Glossary
   * - :download:`clean-code-guidelines/glossary/case.md <../../../reference-material/clean-code-guidelines/glossary/case.md>`
     - Letter Case
     - Glossary
   * - :download:`clean-code-guidelines/glossary/cognitive.md <../../../reference-material/clean-code-guidelines/glossary/cognitive.md>`
     - Cognitive Complexity
     - Glossary
   * - :download:`clean-code-guidelines/glossary/cohesion.md <../../../reference-material/clean-code-guidelines/glossary/cohesion.md>`
     - Cohesion
     - Glossary
   * - :download:`clean-code-guidelines/glossary/coupling.md <../../../reference-material/clean-code-guidelines/glossary/coupling.md>`
     - Coupling
     - Glossary
   * - :download:`clean-code-guidelines/glossary/dependability.md <../../../reference-material/clean-code-guidelines/glossary/dependability.md>`
     - Dependability
     - Glossary
   * - :download:`clean-code-guidelines/glossary/efficiency.md <../../../reference-material/clean-code-guidelines/glossary/efficiency.md>`
     - Efficiency
     - Glossary
   * - :download:`clean-code-guidelines/glossary/extendability.md <../../../reference-material/clean-code-guidelines/glossary/extendability.md>`
     - Extendability
     - Glossary
   * - :download:`clean-code-guidelines/glossary/extensibility-extendability.md <../../../reference-material/clean-code-guidelines/glossary/extensibility-extendability.md>`
     - Extensibility and Extendability
     - Glossary
   * - :download:`clean-code-guidelines/glossary/extensibility.md <../../../reference-material/clean-code-guidelines/glossary/extensibility.md>`
     - Extensibility
     - Glossary
   * - :download:`clean-code-guidelines/glossary/fragility.md <../../../reference-material/clean-code-guidelines/glossary/fragility.md>`
     - Fragility
     - Glossary
   * - :download:`clean-code-guidelines/glossary/immobility.md <../../../reference-material/clean-code-guidelines/glossary/immobility.md>`
     - Immobility
     - Glossary
   * - :download:`clean-code-guidelines/glossary/maintainability.md <../../../reference-material/clean-code-guidelines/glossary/maintainability.md>`
     - Maintainability
     - Glossary
   * - :download:`clean-code-guidelines/glossary/portability.md <../../../reference-material/clean-code-guidelines/glossary/portability.md>`
     - Portability
     - Glossary
   * - :download:`clean-code-guidelines/glossary/readability.md <../../../reference-material/clean-code-guidelines/glossary/readability.md>`
     - Readability
     - Glossary
   * - :download:`clean-code-guidelines/glossary/refactor.md <../../../reference-material/clean-code-guidelines/glossary/refactor.md>`
     - Refactor
     - Glossary
   * - :download:`clean-code-guidelines/glossary/reliability.md <../../../reference-material/clean-code-guidelines/glossary/reliability.md>`
     - Reliability
     - Glossary
   * - :download:`clean-code-guidelines/glossary/reusability.md <../../../reference-material/clean-code-guidelines/glossary/reusability.md>`
     - Reusability
     - Glossary
   * - :download:`clean-code-guidelines/glossary/rigidity.md <../../../reference-material/clean-code-guidelines/glossary/rigidity.md>`
     - Rigidity
     - Glossary
   * - :download:`clean-code-guidelines/glossary/robustness.md <../../../reference-material/clean-code-guidelines/glossary/robustness.md>`
     - Fragility
     - Glossary
   * - :download:`clean-code-guidelines/glossary/scalability.md <../../../reference-material/clean-code-guidelines/glossary/scalability.md>`
     - Scalability
     - Glossary
   * - :download:`clean-code-guidelines/glossary/usability.md <../../../reference-material/clean-code-guidelines/glossary/usability.md>`
     - Usability
     - Glossary
   * - :download:`clean-code-guidelines/method/extraction.md <../../../reference-material/clean-code-guidelines/method/extraction.md>`
     - Extraction Method
     - Method
   * - :download:`clean-code-guidelines/method/inversion.md <../../../reference-material/clean-code-guidelines/method/inversion.md>`
     - Inversion Method
     - Method
   * - :download:`clean-code-guidelines/practise/assert.md <../../../reference-material/clean-code-guidelines/practise/assert.md>`
     - One Assert Per Test
     - Practise
   * - :download:`clean-code-guidelines/practise/boolean.md <../../../reference-material/clean-code-guidelines/practise/boolean.md>`
     - Booleans
     - Practise
   * - :download:`clean-code-guidelines/practise/class.md <../../../reference-material/clean-code-guidelines/practise/class.md>`
     - Classes
     - Practise
   * - :download:`clean-code-guidelines/practise/clean.md <../../../reference-material/clean-code-guidelines/practise/clean.md>`
     - Clean Code
     - Practise
   * - :download:`clean-code-guidelines/practise/comment.md <../../../reference-material/clean-code-guidelines/practise/comment.md>`
     - Comments
     - Practise
   * - :download:`clean-code-guidelines/practise/documentation.md <../../../reference-material/clean-code-guidelines/practise/documentation.md>`
     - Documentation
     - Practise
   * - :download:`clean-code-guidelines/practise/exception.md <../../../reference-material/clean-code-guidelines/practise/exception.md>`
     - Exception
     - Practise
   * - :download:`clean-code-guidelines/practise/function.md <../../../reference-material/clean-code-guidelines/practise/function.md>`
     - Functions
     - Practise
   * - :download:`clean-code-guidelines/practise/magic.md <../../../reference-material/clean-code-guidelines/practise/magic.md>`
     - Magic Numbers
     - Practise
   * - :download:`clean-code-guidelines/practise/naming.md <../../../reference-material/clean-code-guidelines/practise/naming.md>`
     - Naming Convention
     - Practise
   * - :download:`clean-code-guidelines/practise/nesting.md <../../../reference-material/clean-code-guidelines/practise/nesting.md>`
     - Code Nesting
     - Practise
   * - :download:`clean-code-guidelines/practise/optimization.md <../../../reference-material/clean-code-guidelines/practise/optimization.md>`
     - Premature Optimization
     - Practise
   * - :download:`clean-code-guidelines/practise/order.md <../../../reference-material/clean-code-guidelines/practise/order.md>`
     - Order Functions Logically
     - Practise
   * - :download:`clean-code-guidelines/practise/readability.md <../../../reference-material/clean-code-guidelines/practise/readability.md>`
     - Readability
     - Practise
   * - :download:`clean-code-guidelines/practise/security.md <../../../reference-material/clean-code-guidelines/practise/security.md>`
     - Security
     - Practise
   * - :download:`clean-code-guidelines/principle/aaa.md <../../../reference-material/clean-code-guidelines/principle/aaa.md>`
     - Arrange Act Assert
     - Principle
   * - :download:`clean-code-guidelines/principle/bduf.md <../../../reference-material/clean-code-guidelines/principle/bduf.md>`
     - Big Design Upfront
     - Principle
   * - :download:`clean-code-guidelines/principle/bsr.md <../../../reference-material/clean-code-guidelines/principle/bsr.md>`
     - Boy Scout Rule
     - Principle
   * - :download:`clean-code-guidelines/principle/dip.md <../../../reference-material/clean-code-guidelines/principle/dip.md>`
     - Dependency Inversion
     - Principle
   * - :download:`clean-code-guidelines/principle/dry.md <../../../reference-material/clean-code-guidelines/principle/dry.md>`
     - Don\'t Repeat Yourself
     - Principle
   * - :download:`clean-code-guidelines/principle/dtsttcpw.md <../../../reference-material/clean-code-guidelines/principle/dtsttcpw.md>`
     - Simplest Thing Possibly Work
     - Principle
   * - :download:`clean-code-guidelines/principle/first.md <../../../reference-material/clean-code-guidelines/principle/first.md>`
     - FIRST Principles Of Testing
     - Principle
   * - :download:`clean-code-guidelines/principle/isp.md <../../../reference-material/clean-code-guidelines/principle/isp.md>`
     - Interface Segregation
     - Principle
   * - :download:`clean-code-guidelines/principle/kiss.md <../../../reference-material/clean-code-guidelines/principle/kiss.md>`
     - Keep It Simple, Stupid
     - Principle
   * - :download:`clean-code-guidelines/principle/lod.md <../../../reference-material/clean-code-guidelines/principle/lod.md>`
     - Law of Demeter
     - Principle
   * - :download:`clean-code-guidelines/principle/ocp.md <../../../reference-material/clean-code-guidelines/principle/ocp.md>`
     - Open/Closed Principle
     - Principle
   * - :download:`clean-code-guidelines/principle/pola.md <../../../reference-material/clean-code-guidelines/principle/pola.md>`
     - Least Astonishment
     - Principle
   * - :download:`clean-code-guidelines/principle/sod.md <../../../reference-material/clean-code-guidelines/principle/sod.md>`
     - Separation of Concerns
     - Principle
   * - :download:`clean-code-guidelines/principle/srp.md <../../../reference-material/clean-code-guidelines/principle/srp.md>`
     - Single Responsibility
     - Principle
   * - :download:`clean-code-guidelines/principle/xp.md <../../../reference-material/clean-code-guidelines/principle/xp.md>`
     - Extreme Programming
     - Principle
   * - :download:`clean-code-guidelines/principle/yagni.md <../../../reference-material/clean-code-guidelines/principle/yagni.md>`
     - You Aren\'t Gonna Need It
     - Principle
   * - :download:`naming-principles/clean-code-naming-principles.md <../../../reference-material/naming-principles/clean-code-naming-principles.md>`
     - CLEAN CODE NAMING PRINCIPLES
     - —
