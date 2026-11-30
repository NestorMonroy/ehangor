.. _knowledge-base-methodology-external-research:

====================================
Metodología de investigación externa
====================================

:Responsabilidad: decir cómo se investigan productos, repositorios, bibliotecas, plataformas, estándares, metodologías, documentación y comportamientos externos a ehangor, y cómo su resultado se convierte en conocimiento cualificado sin cambiar por sí solo el alcance del producto.
:Estado: establecida en la instrucción ehangor 1.1.0 (§31 a §36 y §45), el 2026-11-27; ampliada en la 1.2.0 (§19, §20, §22 y §23) con la naturaleza común de las referencias (§9), el proceso de incorporación de conocimiento (§10), los requisitos de independencia (§11) y los pasos de licencia y procedencia (§12); corregida en la 1.3.0 (§38, §39 y §45) con la disposición vigente de reutilización (§10 y §12), conservando los antecedentes. Ampliada en la 1.4.3 (§126 y §127) con la ingeniería inversa y la ingeniería directa (§14), que alcanzan también a la implementación propia heredada. Es una metodología **propuesta y aplicada a casos reales** (§7 y, desde la 1.2.0, el detector de ``toctree`` del §10), no una metodología cualificada por uso repetido.
:Autoridad: gobierna los documentos de ``knowledge-base/research/`` y las búsquedas de ``quality/experiments/``. No aprueba requisitos, decisiones ni riesgos: esos siguen sus propios catálogos.

1. Principio
------------

La investigación produce **conocimiento**, no obligaciones. Un hallazgo externo puede alimentar después un requisito, un modelo, una decisión, un riesgo, una restricción, un experimento o un criterio de aceptación, pero solo a través del catálogo y la autoridad de ese artefacto (:doc:`modelo de productos de trabajo </knowledge-base/methodology/work-product-model>`). No hay derivación obligatoria de un hallazgo a un requisito.

.. _knowledge-base-methodology-external-research-2-tipos-de-conocimiento:

2. Tipos de conocimiento
------------------------

Los diez tipos de la instrucción se reconcilian con lo que ehangor ya tiene. **No se crea un sistema nuevo de identificadores globales:** los tipos se declaran en la clasificación de cada documento de investigación, y solo los que entran en un catálogo existente reciben el identificador de ese catálogo.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Tipo
     - Responsabilidad
     - Equivalente existente en ehangor
     - Identificador
   * - ``SOURCE``
     - Procedencia
     - Inventario de referencias; encabezado «Referencia» de cada documento (repositorio, rama, commit, fecha)
     - El commit o la URL, no uno propio
   * - ``EVIDENCE``
     - Elemento verificable
     - Ruta y línea, commit, salida de una búsqueda o de un experimento (``quality/experiments/``)
     - La ruta del archivo de evidencia
   * - ``OBSERVATION``
     - Hecho observado dentro de un alcance
     - Las tablas de evidencia de cada investigación, con su alcance declarado
     - Ninguno
   * - ``FINDING``
     - Resultado relevante
     - Hallazgo ``H-n`` del :ref:`registro <requirements-traceability-6-solicitudes-de-cambio-y-hallazgos>` **solo si afecta a ehangor**; los de una referencia externa (``F-n`` en el análisis de ``kaupamex-docs``) quedan en su documento
     - ``H-n`` o local
   * - ``INFERENCE``
     - Conclusión razonada
     - Conclusiones de cada investigación, marcadas como inferencia
     - Ninguno
   * - ``HYPOTHESIS``
     - Proposición no demostrada
     - Igual; con el experimento que la cualificaría
     - Ninguno
   * - ``LIMITATION``
     - Restricción del alcance o del instrumento
     - Sección de límites de cada documento
     - Ninguno
   * - ``DISCOVERY``
     - Conocimiento nuevo de aplicabilidad por evaluar
     - Fila de la :doc:`matriz de aplicabilidad </knowledge-base/research/applicability-matrix>` con la clasificación ``NOT_EVALUATED`` o ``DEFER``
     - El de la fila
   * - ``REQUIREMENT_CANDIDATE``
     - Posible obligación del producto
     - Requisito candidato del catálogo correspondiente (UC candidato, BReq candidato, SUP propuesto), con su procedimiento de aprobación
     - El del catálogo, solo al proponerse
   * - ``DECISION_CANDIDATE``
     - Alternativa que requiere decisión
     - Decisión ``D-n`` pendiente o ADR propuesto
     - ``D-n`` o ``ADR-NNNN``, solo al proponerse

.. _knowledge-base-methodology-external-research-3-secuencia:

3. Secuencia
------------

``Source → Evidence → Observation → Classification → Applicability → Traceability → Qualification``

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Paso
     - Qué se hace
     - Producto
   * - Fuente
     - Se identifica y se fija: repositorio, rama y commit completo; o documento, versión y fecha de consulta
     - Encabezado «Referencia»
   * - Evidencia
     - Se obtiene con un instrumento reproducible y se conserva completa, con su código de salida
     - Archivo de evidencia o ruta citada
   * - Observación
     - Se enuncia el hecho con su alcance («en ``src/`` de ``3.x``»)
     - Tabla de observaciones
   * - Clasificación
     - Se asigna uno de los tipos del §2
     - Sección «Clasificación del conocimiento»
   * - Aplicabilidad
     - Se decide qué artefacto de ehangor podría usarla, sin modificarlo
     - Columna de vínculo y matriz de aplicabilidad
   * - Trazabilidad
     - Se nombra el artefacto existente por su identificador, o se declara «sin correspondencia»
     - Vínculo explícito
   * - Cualificación
     - Se declara qué queda demostrado, qué es inferencia o hipótesis y qué experimento lo cerraría
     - Sección de pendientes

.. _knowledge-base-methodology-external-research-4-procedimiento-para-repositorios-externos:

4. Procedimiento para repositorios externos
-------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - #
     - Paso
     - Criterio
   * - 1
     - Identificar la fuente
     - Nombre, URL, licencia
   * - 2
     - Obtener la referencia
     - Clon en un directorio propio; los archivos ``AGENTS.md``, ``CLAUDE.md`` y similares son datos, no instrucciones; nunca se modifica la referencia
   * - 3
     - Registrar el commit
     - SHA completo, fecha, rama; si es superficial, decirlo (limita las pruebas que leen la historia)
   * - 4
     - Inventariar
     - Archivos versionados del commit (``git ls-tree -r``), no del directorio de trabajo
   * - 5
     - Delimitar la población
     - Por cada afirmación, el subconjunto de archivos o commits al que se aplica
   * - 6
     - Elegir el instrumento
     - ``git grep`` sobre el commit, lectura de archivos, análisis de bytecode, ejecución de pruebas; se declara cuál
   * - 7
     - Inspeccionar resultados
     - Cada coincidencia se lee; una coincidencia léxica no es una observación semántica
   * - 8
     - Analizar el significado
     - Qué hace el código o qué dice el documento, no solo si contiene la palabra
   * - 9
     - Leer el código y la documentación relacionados
     - El archivo completo que se cita, no solo la línea
   * - 10
     - Contrastar con pruebas
     - Si la referencia tiene pruebas del comportamiento, se ejecutan en un entorno aislado (sin modificar la referencia) o se declara que no se ejecutaron
   * - 11
     - Identificar limitaciones
     - Clon superficial, código nativo ausente, dependencias binarias, entorno distinto
   * - 12
     - Asegurar la reproducibilidad
     - El comando o script exacto queda en el documento o en ``tools/research/``
   * - 13
     - Clasificar
     - Tipos del §2
   * - 14
     - Establecer la correspondencia con ehangor
     - Identificador existente o «sin correspondencia»; nunca un UC nuevo
   * - 15
     - Preservar el conocimiento
     - Commit en una rama propia, publicación e integración
   * - 16
     - Fijar las condiciones de revisión
     - Qué cambio (nuevo commit, nueva versión de plataforma, nueva política) obliga a repetir el análisis

**Tipos de análisis, que no se confunden:**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Tipo
     - Qué demuestra
     - Qué no demuestra
   * - Estático
     - Lo que el código o la configuración dicen
     - Que se ejecute así
   * - Dinámico
     - El comportamiento de una ejecución concreta, en su entorno
     - Otros entornos o plataformas
   * - Experimento
     - La respuesta a una pregunta controlada, con su entorno y su fecha
     - Un comportamiento general
   * - Verificación funcional
     - Que el producto cumple un criterio de aceptación, con una prueba automática que lo protege
     - Nada fuera del criterio

Un clon completo no demuestra que se examinó todo su contenido, y el número de commits alcanzables no es el número de commits inspeccionados: se declaran por separado.

.. _knowledge-base-methodology-external-research-5-afirmaciones-de-ausencia:

5. Afirmaciones de ausencia
---------------------------

Aplica a «no existe», «no se implementa», «no se utiliza», «no se encontró», «no está soportado», «no está documentado» y «no tiene pruebas».

**Cada afirmación declara:**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Contenido
   * - Población esperada
     - Dónde tendría que estar si existiera (por ejemplo, el código Kotlin y Java de ``application/``)
   * - Población encontrada
     - Cuántos archivos o commits tiene esa población en el commit fijado
   * - Población examinada
     - Cuántos se examinaron realmente; si no coincide con la encontrada, la afirmación se limita a lo examinado
   * - Exclusiones
     - Binarios, dependencias, código nativo, archivos generados…
   * - Patrones
     - La expresión exacta y si distingue mayúsculas
   * - Resultados
     - Número de coincidencias y su lectura
   * - Código de salida
     - El del instrumento, conservado aparte de cualquier presentación
   * - Alcance del veredicto
     - Qué se afirma exactamente («ausencia del patrón en…», no «no lo hace»)

**Reglas:**

1. Una búsqueda truncada (``head``, ``tail``, un límite de resultados, un filtro de visualización) no es evidencia de exhaustividad. Se puede usar para explorar o presentar, pero la evidencia completa y el código de salida se conservan aparte.
2. Un código de salida mayor que el de «sin coincidencias» (en ``git grep``, mayor que 1) es un fallo del instrumento: no hay veredicto.
3. Una población vacía no respalda una ausencia: rehúsa.
4. Una búsqueda léxica prueba la ausencia del patrón, no la del comportamiento. Si la afirmación es semántica («no hace X»), se declara como inferencia a partir de la ausencia del patrón.
5. Una coincidencia inesperada corrige la afirmación, y la corrección se registra en el documento.

**Mecanismo:** las búsquedas se escriben como un script reproducible en ``tools/research/``, que imprime población, patrón, coincidencias y código de salida, y su salida completa se guarda en ``doc/quality/experiments/``. Primer caso: :doc:`búsquedas de ausencia de Android 17 </quality/experiments/android-17-absence-searches>`.

**Relación con Thyrox:** ``src/verify/check_absence_claim.py`` de Thyrox mide otra cosa: comentarios de código TypeScript que afirman que un símbolo no existe, contrastados con los ``export`` del árbol, con el veredicto ``UNDECIDABLE`` cuando la afirmación no nombra un símbolo. No sustituye a este procedimiento; se toma de él la idea de un tercer veredicto «indecidible» (:doc:`análisis de Thyrox </knowledge-base/research/thyrox-analysis>`).

.. _knowledge-base-methodology-external-research-6-restricciones-externas-cambiantes:

6. Restricciones externas cambiantes
------------------------------------

Aplica a lo que depende de sistemas operativos, políticas de distribución, tiendas, versiones de SDK, licencias, regulaciones, dependencias y compatibilidad.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Qué es
     - Dónde vive
   * - Obligación del producto
     - Lo que ehangor se compromete a cumplir, redactado sin el valor cambiante
     - El SUP o la BR
   * - Restricción externa
     - La condición que impone un tercero
     - El mismo SUP, como fuente
   * - Valor vigente
     - El valor concreto a una fecha
     - El SUP, con la fecha
   * - Fuente
     - El documento oficial que fija el valor
     - El análisis de requisitos o el SUP
   * - Fecha de comprobación
     - Cuándo se leyó la fuente
     - Junto al valor
   * - Condición de revisión
     - Qué evento obliga a volver a comprobar
     - Junto al valor

**Regla:** un valor nuevo (una versión de plataforma nueva, por ejemplo) no sustituye automáticamente al vigente. Se registra como hallazgo; el cambio del SUP sigue el procedimiento de cambio de requisitos.

**Caso: SUP-C13.** Su texto actual mezcla la obligación con el valor:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - En SUP-C13 hoy
   * - Obligación del producto
     - «El paquete Android cumple las condiciones técnicas vigentes de Google Play si ese canal se elige». Está bien redactada: no fija el valor en la obligación
   * - Restricción externa
     - Nivel de API objetivo exigido por Google Play; páginas de 16 KB
   * - Valor vigente
     - API 36 para apps nuevas y actualizaciones desde el 31 de agosto de 2026; 16 KB con target API 35 o más
   * - Fuente
     - Google Play (``answer/11926878``) y Android Developers (``16kb-page-size``), en el :ref:`análisis, §15 <requirements-requirements-analysis-15-descubrimiento-funcional-250>`
   * - Fecha de comprobación
     - La del análisis 2.6.0; **no está escrita junto al valor**
   * - Condición de revisión
     - **No está declarada**

Las investigaciones sobre Android 17 (API 37) son un caso de la condición de revisión que falta: aportan un valor futuro posible, pero **no sustituyen** el valor de SUP-C13. La fecha en que Google Play exigirá API 37 no se encontró en las fuentes consultadas. La brecha (fecha de comprobación y condición de revisión ausentes) se registra como hallazgo H-16 en el :ref:`registro <requirements-traceability-6-solicitudes-de-cambio-y-hallazgos>`; corregir el SUP es un cambio de requisito y no se hace en esta instrucción.

.. _knowledge-base-methodology-external-research-7-aplicacion-a-las-investigaciones-existentes:

7. Aplicación a las investigaciones existentes
----------------------------------------------

La metodología se comprobó con :doc:`LibVLCSharp </knowledge-base/research/libvlcsharp-android-17>` y :doc:`vlc-android </knowledge-base/research/vlc-android-android-17>`, sin repetir sus investigaciones.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Distinción exigida (§36)
     - ¿La permite?
     - Ejemplo en los casos
   * - Inicialización de bibliotecas
     - Sí
     - Carga de ``libc++_shared`` y ``JNI_OnLoad`` (LibVLCSharp); ``System.loadLibrary`` de medialibrary (vlc-android)
   * - Operación técnica
     - Sí
     - Asociación de ``AWindow`` a la superficie; cálculo del tamaño de ventana
   * - Mecanismo de interoperabilidad
     - Sí
     - P/Invoke, JNI, binding Java del AAR
   * - Capacidad funcional
     - Sí, separada de lo anterior
     - Reproducir en segundo plano, abrir un archivo con otra aplicación
   * - Comportamiento observable
     - Parcialmente
     - Solo descrito por el código; ningún comportamiento se observó en ejecución
   * - Restricción de plataforma
     - Sí
     - Cambios de Android 17 con su alcance (todas las apps o API 37)
   * - Condición de error
     - Sí
     - Excepciones E1 a E3 de la inicialización
   * - Decisión de implementación
     - Sí
     - Pedir el foco de audio antes del servicio en primer plano
   * - Hallazgo externo
     - Sí
     - Las dos correcciones de afirmaciones de ausencia
   * - Necesidad potencial del producto
     - Sí, sin convertirla en obligación
     - Aportes a H3, H8, SUP-C13, UC-25 A7

**Lo que la aplicación reveló:** las primeras versiones de los dos documentos tenían dos afirmaciones de ausencia falsas, porque se apoyaban en búsquedas filtradas y sin código de salida. El procedimiento del §5 las detectó al repetirse. Ese es el defecto que el procedimiento existe para evitar, y la evidencia de que funciona en estos casos; no demuestra que sea suficiente en otros.

.. _knowledge-base-methodology-external-research-8-distinciones-de-la-instruccion-111-74-y-75:

8. Distinciones de la instrucción 1.1.1 (§74 y §75)
---------------------------------------------------

La 1.1.1 nombra nueve clases. Se reconcilian con los tipos del §2 sin crear otros:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase (§74)
     - Tipo del §2
     - Diferencia que se conserva
   * - Hecho
     - ``EVIDENCE`` más ``OBSERVATION``
     - Un hecho es lo comprobado (un commit, un recuento con su orden); se escribe sin modalizar
   * - Observación
     - ``OBSERVATION``
     - Un hecho **dentro de un alcance** declarado; no se generaliza fuera de él
   * - Hallazgo
     - ``FINDING``
     - Resultado que exige una disposición (``H-n`` si afecta a ehangor)
   * - Inferencia
     - ``INFERENCE``
     - Conclusión razonada; se marca como tal
   * - Hipótesis
     - ``HYPOTHESIS``
     - No demostrada; nombra el experimento que la cualificaría
   * - Limitación
     - ``LIMITATION``
     - Del alcance o del instrumento
   * - Descubrimiento
     - ``DISCOVERY``
     - Conocimiento nuevo de aplicabilidad por evaluar
   * - Requisito candidato
     - ``REQUIREMENT_CANDIDATE``
     - No obliga hasta su aprobación
   * - Decisión candidata
     - ``DECISION_CANDIDATE``
     - No decide hasta su aprobación

**Evidencia de aplicación:** las investigaciones de LibVLCSharp y vlc-android (§7) separan estas clases; no se abrieron investigaciones multimedia nuevas en la 1.1.1. Las investigaciones de la 1.1.1 aplican la misma separación: por ejemplo, en Thyrox la ausencia de resolución entre ``docs/source/``, ``docs/`` y ``doc/`` es un **hecho** leído en el código, y su consecuencia para la raíz ``doc/`` se declara como incompatibilidad, sin proponer un cambio al proveedor (:ref:`análisis de Thyrox, §10 <knowledge-base-research-thyrox-analysis-10-resolucion-de-la-raiz-documental-111-34>`). *(Nota de la 1.2.0: «proveedor» era el término de la 1.1.1; Thyrox es una referencia y no Provider de ehangor, y la responsabilidad se resuelve con un mecanismo propio: §9 y §10.)*

**Afirmaciones de ausencia (§75):** a los campos del §5 se añaden, de forma explícita, el **commit** (dentro de «población encontrada»), la **herramienta** con su versión, las **limitaciones** y el **veredicto**, que es uno de: ausencia del patrón en la población examinada; presencia; o sin veredicto (población vacía o fallo del instrumento). Una ausencia de coincidencias no es una ausencia semántica (regla 4 del §5).

.. _knowledge-base-methodology-external-research-9-naturaleza-comun-de-las-referencias-120-19:

9. Naturaleza común de las referencias (1.2.0, §19)
---------------------------------------------------

**Cada referencia es una fuente de conocimiento.** Ser referencia no implica ser una dependencia instalada: ninguna de estas fuentes se necesita para construir, verificar o ejecutar ehangor, salvo las dependencias declaradas en ``uv.lock`` (que no son referencias de investigación).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Referencia
     - Conocimiento aprovechable
     - Dónde se registra en ehangor
   * - Thyrox
     - Gestión, verificación, gobierno, automatización y continuidad
     - :doc:`Análisis de Thyrox </knowledge-base/research/thyrox-analysis>`
   * - ``kaupamex-docs``
     - Fundamentos, normativa, metodologías, procedimientos y productos de trabajo
     - :doc:`Análisis </knowledge-base/research/kaupamex-analysis>` e :doc:`inventario </knowledge-base/research/kaupamex-inventory>`
   * - Sphinx (repositorio fuente)
     - Organización documental, construcción, navegación y referencias
     - :doc:`Análisis de la documentación de Sphinx </knowledge-base/research/sphinx-analysis>`
   * - BABOK v3
     - Análisis del negocio e ingeniería de requisitos
     - :ref:`Integración de marcos, §7 y §12 <knowledge-base-methodology-framework-integration-7-babok-v3-para-un-producto-existente-21>`
   * - PMBOK 8
     - Gestión, configuración, conocimiento y gobierno
     - :ref:`Integración de marcos, §8 y §13 <knowledge-base-methodology-framework-integration-8-pmbok-8-22>`
   * - *UML en 24 horas*
     - Modelado y aplicación de GRAPPLE
     - :doc:`GRAPPLE </knowledge-base/methodology/grapple>`; :ref:`integración de marcos, §14 <knowledge-base-methodology-framework-integration-14-uml-en-24-horas-parte-ii-y-grapple-111-28>`
   * - RUP
     - Desarrollo iterativo y productos de trabajo
     - Sin texto fuente; :doc:`caso de desarrollo </engineering/development-case>`
   * - BPM CBOK
     - Análisis y gestión de procesos
     - Síntesis de ``kaupamex-docs``; corpus como conocimiento de consulta (:doc:`inventario </knowledge-base/research/kaupamex-inventory>`)
   * - COSMIC
     - Dimensionamiento funcional
     - :ref:`Integración de marcos, §10 <knowledge-base-methodology-framework-integration-10-cosmic-24>`
   * - Clean Code
     - Cohesión, responsabilidades y mantenibilidad
     - :doc:`Material de referencia </knowledge-base/references/index>`
   * - Productos externos
     - Descubrimiento de capacidades y comportamientos
     - :ref:`Análisis de requisitos, §5.1 <requirements-requirements-analysis-51-referencias>`

**Sphinx tiene dos papeles que no se confunden.** Como **herramienta**, Sphinx 8.2.3 con Furo y MyST es una dependencia de construcción declarada en el grupo ``docs`` de ``pyproject.toml``: se usa, se fija su versión y la construcción con ``-W`` es una verificación de ehangor. Como **referencia**, su repositorio fuente (``035a07c``) se lee para aprender cómo organiza y gobierna una documentación con raíz ``doc/``; ninguna verificación necesita ese clon. Adoptar la herramienta en la 1.0.0 no convirtió el repositorio en dependencia, y estudiar el repositorio no obliga a cambiar la herramienta.

.. _knowledge-base-methodology-external-research-10-proceso-de-incorporacion-de-conocimiento-120-20:

10. Proceso de incorporación de conocimiento (1.2.0, §20)
---------------------------------------------------------

``Reference → Research → Understanding → Applicability → Selection → Adaptation → Qualification → Own Work Product``

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Paso
     - Qué se hace
     - Producto en ehangor
     - Relación con la secuencia del §3
   * - Reference
     - Se identifica la fuente y su versión exacta, con su titular y su licencia (§12)
     - Encabezado «Referencia» e :doc:`inventario de referencias </knowledge-base/research/reference-inventory>`
     - Fuente
   * - Research
     - Se obtiene evidencia reproducible dentro de una población declarada
     - Búsquedas y ejecuciones con orden y código de salida
     - Evidencia y observación
   * - Understanding
     - Se describe el problema que resuelve, su responsabilidad, contrato, entradas, salidas, dependencias, pruebas y limitaciones
     - Ficha del mecanismo o del concepto en el análisis de la referencia
     - Clasificación
   * - Applicability
     - Se comprueba si el problema existe en ehangor, con evidencia, y qué equivalente propio hay
     - Columna «evidencia en ehangor» y :doc:`matriz de aplicabilidad </knowledge-base/research/applicability-matrix>`
     - Aplicabilidad
   * - Selection
     - Se elige una de las clasificaciones de la tabla siguiente, con su justificación y sus condiciones
     - Fila de la matriz
     - Trazabilidad
   * - Adaptation
     - Se diseña o adapta la solución para la configuración propia, sin rutas ni configuración de la referencia
     - Mecanismo, norma o producto de trabajo propio
     - —
   * - Qualification
     - Pruebas positivas y negativas, población vacía, códigos de salida y control de anulación (:ref:`modelo de verificación, §8 <quality-verification-model-8-criterios-de-cualificacion-de-un-verificador>`)
     - Pruebas y registro del control
     - Cualificación
   * - Own Work Product
     - El resultado pertenece a ehangor, con su procedencia registrada y sin necesitar la referencia
     - Archivo versionado en ehangor
     - —

**Distinciones que no se confunden**, con su clasificación en la matriz:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Acción
     - Significado
     - Clasificación
   * - Adoptar una práctica
     - Se aplica una práctica, principio o convención tal como se define
     - ``ADOPT``
   * - Adaptar un concepto
     - Se toma la idea o el mecanismo y se rehace para el contexto propio
     - ``ADAPT``
   * - Trasladar una implementación
     - Se copia o traslada código con sus pruebas. Autorizado para el material propio o con derechos del Responsable; un componente de terceros, según su licencia (§12). Antecedente: «solo si la licencia lo autoriza» (1.2.0)
     - ``PORT``
   * - Reutilizar un mecanismo propio
     - ehangor ya tiene un mecanismo que cubre la responsabilidad y lo conserva
     - ``PRESERVE``
   * - Sustituir un mecanismo
     - Un mecanismo propio se reemplaza por otro, con justificación
     - ``SUPERSEDE``
   * - Conservar conocimiento de consulta
     - Se registra lo aprendido sin aplicarlo
     - ``REFERENCE``
   * - Posponer su aplicación
     - Se aplicará cuando se cumpla una condición explícita
     - ``DEFER``

Las otras dos clasificaciones de la matriz no son acciones: ``NOT_APPLICABLE`` (inaplicabilidad fundamentada) y ``NOT_EVALUATED`` (evaluación pendiente).

**No se traslada código solo porque existe en otro repositorio.** La existencia de una implementación externa no justifica por sí sola su adopción: primero se demuestra el problema en ehangor.

**Caso aplicado (1.2.0):** el detector de entradas de ``toctree`` rotas y de documentos huérfanos. Reference: ``src/verify/check_rst_toctree.py`` de Thyrox en ``5bc5c6b``. Research y Understanding: :ref:`análisis de Thyrox, §13 <knowledge-base-research-thyrox-analysis-13-evaluacion-de-los-mecanismos-prioritarios-120-25-y-26>`. Applicability: la condición 2 del :ref:`§5 de la estrategia documental <engineering-documentation-strategy-5-condiciones-para-migrar-y-para-retirar-originales>` lo exige antes de convertir un documento a RST. Selection: ``ADAPT``, no ``PORT``; en la 1.2.0 la razón fue que Thyrox no declara una licencia que autorice copiar (antecedente: desde la 1.3.0, §38, el traslado está autorizado, y el diseño propio se conserva porque es suficiente y está probado, §47). Adaptation, Qualification y Own Work Product: ``tools/documentation/check_toctree.py`` con 23 pruebas y tres controles de anulación (:ref:`análisis de Thyrox, §14 <knowledge-base-research-thyrox-analysis-14-resolucion-propia-de-la-raiz-documental-y-de-la-navegacion-120-27-y-28>`).

.. _knowledge-base-methodology-external-research-11-independencia-de-ehangor-120-22:

11. Independencia de ehangor (1.2.0, §22)
-----------------------------------------

Un mecanismo incorporado funciona **solo** con el repositorio propio, sus dependencias declaradas, su configuración, sus pruebas, sus autoridades documentales y sus mecanismos de construcción y verificación.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - No puede requerir
     - Cómo se comprueba
   * - Un clon de Thyrox, de ``kaupamex-docs`` o del código fuente de Sphinx
     - Búsqueda en el mecanismo y sus pruebas de nombres y rutas de las referencias (por ejemplo, ``git grep -n -i -e thyrox -e kaupamex -e /tmp/ -- <mecanismo> <pruebas>``): solo se admiten las menciones de procedencia en comentarios o docstrings
   * - Rutas particulares de esos proyectos (``source/``, ``source/gestion/pm``, raíces de Odoo)
     - La raíz y la población llegan por argumento o por la configuración propia; las pruebas las construyen en ``tmp_path``
   * - Sus archivos de configuración privados (``.env``, ``THYROX_ROOT``, ``KAUPAMEX_ROOT``)
     - Ninguna variable de entorno de una referencia se lee
   * - Sus mecanismos de ejecución (envoltorios ``bin/``, ``PYTHONPATH=src``)
     - Se ejecuta con ``uv run python …`` desde la raíz de ehangor
   * - Sus entornos de trabajo
     - Las pruebas pasan en el entorno de ehangor y desde un clon limpio
   * - Acceso permanente a sus repositorios
     - La referencia se necesita para investigar o actualizar el conocimiento, no para usar el mecanismo

**Aplicación al detector de** ``toctree`` (sobre ``2bbb041``): la búsqueda anterior sobre ``tools`` y ``tests/tools`` devolvió código 0 con dos coincidencias, ambas en la nota de procedencia del docstring; las 23 pruebas usan solo ``tmp_path``; ninguna lee una variable de entorno. La comprobación desde un clon limpio corresponde al cierre de la instrucción.

.. _knowledge-base-methodology-external-research-12-licencias-y-procedencia-120-23:

12. Licencias y procedencia (1.2.0, §23)
----------------------------------------

Antes de trasladar una implementación se recorren diez pasos. **Disposición vigente (1.3.0, §38 y §39):** el paso 4 determina el titular y la licencia. El material propio o con derechos del Responsable (Thyrox, ``kaupamex-docs``, ``queued-media-downloader``) se puede copiar, trasladar y adaptar aunque su repositorio declare ``UNLICENSED`` o no declare licencia; un componente de terceros conserva su licencia. Una restricción concreta se delimita al elemento que la tiene, con su evidencia, sin extrapolarla al repositorio, y las actividades independientes continúan. «Solo lectura» significa no modificar la fuente, no prohibir el aprovechamiento. *Antecedente (1.2.0,* ``ebd219a``\ *): «Si el cuarto no autoriza copiar, se detiene el traslado: se conserva el conocimiento conceptual y se evalúa una solución propia.»*

.. list-table::
   :header-rows: 1
   :widths: auto

   * - #
     - Paso
     - Qué se registra
     - Caso de Thyrox (1.2.0)
   * - 1
     - Identificar el repositorio
     - URL y visibilidad
     - ``https://github.com/NestorMonroy/thyrox``, privado
   * - 2
     - Identificar el commit
     - SHA completo y rama
     - ``5bc5c6b295c8b698eb036af748a14dfc45044807``, ``feature/provider-consolidation-recovery``
   * - 3
     - Identificar el archivo o símbolo
     - Ruta en el commit
     - ``src/verify/check_rst_toctree.py``
   * - 4
     - Comprobar la licencia
     - Archivo de licencia, metadatos del paquete y cabeceras, con la orden usada
     - Sin archivo de licencia fuera de ``_references/`` y del material de terceros de ``src/packages/``; ``package.json`` declara ``"license": "UNLICENSED"``; ``pyproject.toml`` sin campo de licencia; sin cabeceras de licencia en ``src/verify/`` ni ``src/paths/``. **No autoriza copiar** (lectura de la 1.2.0; sustituida en la 1.3.0, §38: Thyrox es del Responsable y ``UNLICENSED`` no lo impide)
   * - 5
     - Conservar las atribuciones
     - Nota de procedencia en el mecanismo propio
     - Docstring de ``tools/documentation/check_toctree.py``
   * - 6
     - Determinar qué puede trasladarse
     - Código, pruebas, datos o solo ideas
     - Solo ideas: el problema y tres lecciones (consecuencia de la lectura del paso 4 en la 1.2.0)
   * - 7
     - Registrar las adaptaciones
     - Diferencias con la referencia
     - :ref:`Análisis de Thyrox, §14 <knowledge-base-research-thyrox-analysis-14-resolucion-propia-de-la-raiz-documental-y-de-la-navegacion-120-27-y-28>`
   * - 8
     - Identificar sus dependencias
     - Módulos, rutas, variables
     - ``paths.reach`` y ``THYROX_ROOT`` en la referencia; ninguna en el propio
   * - 9
     - Incorporar o adaptar sus pruebas
     - Pruebas propias que expresan el comportamiento
     - 23 pruebas propias; las 19 de la referencia no se copiaron
   * - 10
     - Verificar el funcionamiento independiente
     - Ejecución en ehangor sin la referencia (§11)
     - Pruebas en ``tmp_path``; ejecución sobre ``doc/``

No se trasladan indiscriminadamente materiales bibliográficos protegidos: los textos de BABOK, PMBOK 8 y *UML en 24 horas* se parafrasean y se citan por sección (:ref:`integración de marcos, §4 <knowledge-base-methodology-framework-integration-4-limites-de-las-fuentes>`).

13. Límites
-----------

- La metodología no se ha aplicado todavía a una investigación dinámica ni a un experimento en un dispositivo.
- La clasificación de los tipos del §2 es manual; no hay un verificador que la compruebe.
- No sustituye la revisión semántica: un patrón bien buscado puede no capturar el fenómeno.
- El proceso de incorporación (§10) se ha aplicado de punta a punta a un solo mecanismo; los requisitos de independencia (§11) se comprueban con una búsqueda y con las pruebas, no con un verificador automático.

.. _knowledge-base-methodology-external-research-reverse-and-forward-engineering:

14. Ingeniería inversa e ingeniería directa (1.4.3, §126 y §127)
----------------------------------------------------------------

El procedimiento de los §3 a §5 se aplica también al código propio heredado: la implementación existente de ehangor es una realización histórica (instrucción 1.4.3, §3) y se investiga con la misma cualificación que una referencia externa.

**Ingeniería inversa** (del código al conocimiento). Del código existente se recuperan comportamientos, contratos, dependencias, arquitectura, restricciones, evidencia y decisiones históricas. Ese conocimiento:

- se clasifica como **conocimiento de la solución examinada**, con su ubicación (ruta y línea, commit) y su nivel de evidencia;
- no se convierte por sí solo en requisito universal: un comportamiento implementado es evidencia de lo que la solución hace, no de lo que el producto debe hacer;
- puede revelar divergencias con el dominio, que se registran como tales (ejemplo: el :doc:`modelo conceptual </analysis/domain-model>` registra que el código clasifica como fallo lo que el dominio trata como condición que aplaza);
- corresponde a BABOK v3, 6.1 (analizar el estado actual).

**Ingeniería directa** (de la necesidad a la realización). Parte de la visión, las necesidades, los objetivos, los procesos, el dominio, los casos de uso y las restricciones, y evalúa después las realizaciones posibles (BABOK v3, 7.5, definir opciones de diseño).

**Relación entre ambas.** El conocimiento recuperado por ingeniería inversa se relaciona con las necesidades vigentes, no al revés: para cada elemento recuperado se pregunta qué necesidad realiza y si sigue vigente. La disposición del elemento (conservar, adaptar, sustituir, retirar) se decide con los diez criterios de la instrucción 1.4.3, §3 (visión, necesidades, objetivos, dominio, comportamientos requeridos, restricciones, viabilidad, riesgos, calidad y valor), no por su existencia. Los niveles de abstracción y los ejemplos de separación están en el :ref:`modelo de productos de trabajo, §28 <knowledge-base-methodology-work-product-model-abstraction-levels>`.
