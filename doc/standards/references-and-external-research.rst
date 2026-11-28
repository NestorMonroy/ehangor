.. _standards-references-and-external-research:

===================================
Referencias e investigación externa
===================================

:Responsabilidad: estándar de cómo ehangor cita fuentes, enlaza documentos y usa referencias externas (repositorios, libros, plataformas), y de las obligaciones que rigen la investigación externa, remitiendo a su metodología.
:Estado: estándar **revisado** (vocabulario de la :ref:`normativa, §7 <standards-index-7-estados-de-normativa-121-51>`); no aprobado. Revisión individual de la instrucción 1.2.1 (§50 a §56), 2026-11-28: fundamentos (§2), RF10 reclasificada y atributos de las condiciones (§3). Reconciliado en la 1.3.0 (§36 a §47), 2026-11-28: RF4 precisa qué significa «solo lectura» y RF11 fija la disposición vigente de reutilización; esas dos condiciones proceden de una disposición autorizada por el Responsable, no de una aprobación del estándar (:ref:`normativa, DN-05 <standards-index-dn-05-aprobacion-de-referencias-e-investigacion-externa>`). Establecido en la instrucción ehangor 1.2.0 (§57 y §58). Rige desde su aprobación por el Responsable. El procedimiento de investigación sigue en la :doc:`metodología de investigación externa </knowledge-base/methodology/external-research>`; este estándar no lo repite.
:Fuentes: instrucción 1.2.0, §18 a §23 (naturaleza de las referencias, independencia, licencias y procedencia); instrucción 1.3.0, §36 a §47 (aprovechamiento de referencias y reutilización autorizada); :doc:`matriz canónica de aplicabilidad </knowledge-base/research/applicability-matrix>`.

1. Necesidad
------------

ehangor investiga repositorios (``kaupamex-docs``, Thyrox, Sphinx), libros (BABOK v3, PMBOK 8, *UML en 24 horas*) y plataformas. La instrucción 1.2.0 corrige que Thyrox se interpretara como proveedor de ehangor (§18): una referencia mal clasificada se convierte en dependencia. Hace falta una norma que fije que toda referencia es conocimiento y no dependencia, cómo se cita para que se pueda comprobar, y qué hace falta para que lo investigado entre en ehangor. La 1.3.0 (§45) corrige además expresiones generales que impedían copiar, trasladar o adaptar material autorizado (por ejemplo, leer ``UNLICENSED`` en un repositorio propio como prohibición): sin una condición explícita, cada documento volvería a extrapolar una restricción particular.

2. Contrato del estándar
------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Contenido
   * - Propósito
     - El del §1
   * - Alcance
     - Citas a fuentes, enlaces internos y externos, uso de repositorios de referencia, incorporación de prácticas o mecanismos externos, material de terceros de ``reference-material/`` (identificado en ``knowledge-base/references/``)
   * - Autoridad
     - Lo aprueba el Responsable; lo aplica quien investiga, cita o incorpora. Incorporar una práctica al alcance del producto es una decisión del Responsable
   * - Fundamentos
     - **Origen:** instrucción 1.2.0, §18 a §23 (decisión del Responsable sobre la naturaleza de las referencias); instrucción 1.3.0, §38, §39 y §46 (reutilización autorizada, significado de solo lectura y aplicabilidad no fundada en la licencia) → RF4 y RF11. **Fuente primaria leída:** PMBOK 8 sitúa los repositorios de conocimiento de gestión de configuración entre los activos de procesos de la organización (``pmbok8.txt``, línea 1501) → las referencias son conocimiento, no componentes. **Convenciones propias:** forma de las citas (RF2), búsquedas reproducibles para afirmaciones de ausencia (RF3), inventario uno a uno (RF10). Ninguna se atribuye a BABOK, PMBOK 8, UML ni GRAPPLE
   * - Elementos sujetos
     - Enlaces, citas, documentos de ``knowledge-base/research/``, búsquedas de ``quality/experiments/``, filas de la matriz de aplicabilidad, material de terceros
   * - Excepciones
     - Los enlaces rotos del material de terceros se informan y no hacen fallar la verificación, porque ese material no se modifica
   * - Relaciones
     - :doc:`Metodología de investigación externa </knowledge-base/methodology/external-research>` (procedimiento, afirmaciones de ausencia, restricciones cambiantes); :doc:`inventario de referencias </knowledge-base/research/reference-inventory>`; :doc:`matriz de aplicabilidad </knowledge-base/research/applicability-matrix>`; :ref:`gestión de configuración, N9 <standards-configuration-management-8-estandar-de-nombres-59>`
   * - Procedimiento de aplicación
     - La secuencia y el procedimiento para repositorios externos de la metodología; para adoptar, la clasificación en la matriz de aplicabilidad y la decisión que corresponda
   * - Mecanismos de verificación
     - §3
   * - Evidencia
     - Documentos de investigación con referencia y commit; búsquedas versionadas; clon limpio sin las referencias
   * - Condiciones de revisión
     - Al incorporar una referencia nueva; al cambiar una restricción externa consultada; al convertir a RST (referencias por etiqueta)

3. Condiciones y verificación
-----------------------------

Atributos de la :ref:`normativa, §8 <standards-index-8-condiciones-normativas-121-53>`. Aplicabilidad por omisión: el alcance del §2; obligatoriedad: obligatoria.

**Definición:**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Condición
     - Fuente
     - Aplica a
     - Excepciones
     - Estado
   * - RF1
     - Los enlaces internos resuelven, con su ancla
     - Convención propia
     - Documentos propios
     - Material de terceros: se informa, no falla
     - Revisada
   * - RF2
     - Una cita a un libro lleva su localizador; una cita a un repositorio, la ruta y el commit
     - Convención propia
     - Citas
     - Ninguna
     - Revisada
   * - RF3
     - No se atribuye a una fuente lo que no dice; una afirmación de ausencia se respalda con una búsqueda reproducible
     - 1.2.0, §20 a §23; :doc:`metodología de investigación externa </knowledge-base/methodology/external-research>`
     - Afirmaciones sobre fuentes
     - Ninguna
     - Revisada
   * - RF4
     - Las referencias no se modifican (solo lectura, que no prohíbe aprovechar su contenido autorizado) y ninguna es dependencia de ejecución, construcción, gestión ni verificación
     - 1.2.0, §18 y §19; 1.3.0, §39 y §44
     - Repositorios de referencia
     - Ninguna
     - Revisada (comparte evidencia con EM4 y P3)
   * - RF5
     - Toda práctica externa adoptada tiene su clasificación de aplicabilidad y su procedencia
     - 1.2.0, §21
     - Prácticas adoptadas
     - Ninguna
     - Revisada
   * - RF6
     - La investigación no cambia por sí sola el alcance del producto
     - 1.2.0, §18; :ref:`gobierno, §5 <project-management-governance-5-control-de-cambios>`
     - Hallazgos
     - Ninguna
     - Revisada
   * - RF7
     - El material de terceros no se modifica
     - 1.2.0, §22
     - ``reference-material/`` (fuera de ``doc/`` desde la 1.4.0, ADR-0039)
     - Su incorporación
     - Revisada
   * - RF8
     - El material incorporado declara licencia y procedencia
     - 1.2.0, §22
     - Material de terceros
     - Ninguna
     - Revisada
   * - RF9
     - Una restricción externa cambiante se cita con su fecha de consulta
     - Metodología de investigación externa
     - Restricciones externas
     - Ninguna
     - Revisada
   * - RF10
     - Un inventario de una referencia corresponde uno a uno con los archivos del commit examinado
     - Convención propia
     - Inventarios de referencias
     - Ninguna
     - Revisada
   * - RF11
     - Una restricción de reutilización se delimita al elemento que la tiene, con su evidencia: el material propio o con derechos del Responsable se puede copiar, trasladar, adaptar e incorporar aunque su repositorio declare ``UNLICENSED``; un componente de terceros conserva su licencia; una condición general de licencia no basta para clasificar ``NOT_APPLICABLE``
     - 1.3.0, §38, §39 y §46
     - Inventario de referencias, análisis de referencias, matriz de aplicabilidad, procedencia de mecanismos
     - Ninguna
     - Revisada

**Verificación** (2026-11-28, ``267451a``):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Criterio de cumplimiento
     - Método
     - Instrumento
     - Evidencia
   * - RF1
     - ``check_links.py`` no informa de enlaces rotos en documentos propios
     - Automática integrada
     - ``tools/documentation/check_links.py`` en el gate ``docs`` (separado del verificador de requisitos en la 1.2.1) y construcción con ``-W``
     - 0 enlaces rotos; 11 de terceros informados (``982765d``)
   * - RF2
     - Cada cita tiene localizador o ruta y commit
     - Revisión semántica
     - Revisión
     - Los contratos revisados en la 1.2.1 citan ruta y línea
   * - RF3
     - La búsqueda y su salida están versionadas
     - Evidencia experimental y revisión semántica
     - Búsquedas de ``quality/experiments/``
     - ``android-17-absence-searches.md`` y ``.txt``
   * - RF4
     - Las siete verificaciones pasan desde un clon limpio sin las referencias
     - Evidencia experimental
     - Registro de clon limpio
     - ``closure-1-2-0-clean-clone.json``
   * - RF5
     - Fila en la matriz de aplicabilidad o tabla de procedencia en su estándar
     - Revisión semántica
     - Revisión
     - Tabla de procedencia del :ref:`estándar de Git, §15 <standards-git-branches-commits-and-hooks-15-procedencia-que-se-adopta-y-que-no>`
   * - RF6
     - El hallazgo que afecta al alcance pasa por el control de cambios
     - Aprobación
     - Gobierno, §5
     - Sin cambios de alcance en esta revisión
   * - RF7
     - Ningún commit cambia el material de terceros salvo su incorporación; sus enlaces rotos se informan aparte
     - Automática integrada para el informe; revisión semántica para el cambio
     - ``check_links.py`` (terceros)
     - 11 enlaces de terceros informados, no fallan
   * - RF8
     - Licencia y procedencia en el inventario de referencias
     - Revisión semántica
     - :doc:`Inventario de referencias </knowledge-base/research/reference-inventory>`
     - No medida
   * - RF9
     - La cita lleva la fecha de consulta
     - Externa y revisión semántica
     - Revisión
     - HTTP 403 de Maven Central el 2026-11-28 citado con fecha (:ref:`estándar RST, §10 <standards-rst-representation-10-diagramas>`)
   * - RF10
     - ``reference_inventory.py`` termina con 0
     - Automática bajo demanda (necesita la referencia, así que no puede estar en las siete verificaciones sin violar RF4)
     - ``tools/research/reference_inventory.py``
     - ``kaupamex-docs`` en ``8fa9ef9``, alcances ``base-cognitiva`` y ``normativa``: población 278, filas 278, 0 problemas, código 0
   * - RF11
     - Ninguna autoridad contiene una prohibición general de reutilizar sin delimitarla; ninguna ``NOT_APPLICABLE`` se funda solo en la licencia
     - Revisión semántica (exige juicio: una mención de licencia de terceros es legítima; no se convierte en expresión regular, 1.3.0, §56)
     - Búsqueda de apoyo ``grep -rniE "unlicensed|no cop|sin copiar|solo lectura|implementación propia|no se copia" docs/source tools``, leída coincidencia por coincidencia
     - 2026-11-28: corregidas las del inventario, el análisis de Thyrox, la matriz y la investigación externa; las de autoridades de otras responsabilidades (plan de continuidad, análisis de requisitos, docstring de ``check_toctree.py``), entregadas como propuesta a sus responsables; 0 ``NOT_APPLICABLE`` fundadas solo en la licencia (:ref:`matriz, §4 <knowledge-base-research-applicability-matrix-4-resumen>`)

**Recuento:** 11 condiciones (10 de la 1.2.1 más RF11). Por clase (una condición mixta cuenta en cada clase que la verifica): automática integrada 2 (RF1, RF7), automática bajo demanda 1 (RF10), automática candidata 0, revisión semántica 7 (RF2, RF3, RF5, RF7, RF8, RF9, RF11), evidencia experimental 2 (RF3, RF4), aprobación 1 (RF6), externa 1 (RF9).
