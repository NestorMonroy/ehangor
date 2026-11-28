.. _standards-engineering-mechanisms:

==========================================================
Separación de responsabilidades y mecanismos de ingeniería
==========================================================

:Responsabilidad: estándar que fija cómo se separan el código del producto, los mecanismos de ingeniería, la documentación, las pruebas y la evidencia u operación, y qué debe cumplir cada mecanismo de ingeniería propio (hooks, verificadores, generadores, instrumentos de experimentos).
:Estado: estándar **revisado** (vocabulario de la :ref:`normativa, §7 <standards-index-7-estados-de-normativa-121-51>`); no aprobado. Revisión individual de la instrucción 1.2.1 (§50 a §56), 2026-11-28: población de EM1 alineada con el §2, contradicción de EM6 con el inventario de mecanismos registrada (DN-07), fundamentos (§4) y atributos de las condiciones (§5). Establecido en la instrucción ehangor 1.2.0 (§29 a §35, §41 a §47 y §57). Reconciliado con la 1.3.0 (§38, §44 y §47), 2026-11-28: EM8 cubre también los mecanismos trasladados y, con EM4, tiene como fuente disposiciones autorizadas (:ref:`DN-07 <standards-index-dn-07-aprobacion-de-separacion-de-responsabilidades-y-mecanismos-de-ingenieria-y-pruebas-de-los-experimentos-reutilizados>`). El estándar entero rige desde su aprobación por el Responsable. **Define la norma; no inventaría ni organiza herramientas**: el inventario de mecanismos y su organización concreta pertenecen a la sección de :doc:`ingeniería </engineering/index>` (:doc:`inventario de mecanismos </engineering/mechanism-inventory>`).
:Fuentes: instrucción 1.2.0, §29 a §35 (separación de responsabilidades y contrato de los mecanismos) y §138 (no acumular mecanismos); :doc:`análisis de Thyrox </knowledge-base/research/thyrox-analysis>` como referencia, sin que Thyrox sea dependencia.

1. Necesidad
------------

Hasta la 1.2.0, ``scripts/`` reunía hooks, verificadores, generadores, la orquestación de las siete verificaciones, la obtención de ffmpeg e instrumentos de experimentos, y ``check_requirements_model.py`` mezclaba varias responsabilidades (instrucción 1.2.0, §29 y §36). La 1.2.0 los separó en ``tools/<responsabilidad>/`` y ``.githooks/`` (:ref:`inventario, §9 y §10 <engineering-mechanism-inventory-9-organizacion-de-herramientas-41-a-45>`). Sin una norma, separar o trasladar un mecanismo se decidiría por su ubicación o por cómo lo hace otro repositorio, y no por su responsabilidad y su contrato.

.. _standards-engineering-mechanisms-2-naturalezas-que-se-separan:

2. Naturalezas que se separan
-----------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Naturaleza
     - Ubicación vigente
     - Regla
   * - Código del producto
     - ``ehangor/``
     - No importa mecanismos de ingeniería ni pruebas (hoy: 0 archivos de ``ehangor/`` importan ``scripts`` ni ``tools``, ``grep`` del 2026-11-27)
   * - Mecanismos de ingeniería
     - ``tools/<responsabilidad>/`` (documentation, requirements, governance, verification, research, experiments, repository); puntos de entrada de hooks en ``.githooks/``; ``scripts/`` solo para las órdenes de quien instala o valida el producto (``acquire_ffmpeg.py``, campaña de Windows)
     - Cada uno con una responsabilidad y el contrato del §3
   * - Documentación
     - ``doc/``
     - No contiene código ejecutable salvo ``conf.py``
   * - Pruebas
     - ``tests/``
     - Las pruebas del producto y las de los mecanismos se distinguen al medir
   * - Evidencia y estado operativo
     - Evidencia versionada en ``quality/experiments/``; el estado operativo del usuario no se versiona
     - No se introduce ``.ehangor/`` (instrucción 1.2.0, §5); la evidencia no es autoridad del estado vigente

3. Contrato de un mecanismo
---------------------------

Cada mecanismo de ingeniería declara (instrucción 1.2.0, §34): responsabilidad, entradas, salidas, códigos de salida según el contrato de veredictos (:ref:`verificación y evidencia, VE1 <standards-verification-and-evidence-3-condiciones-y-verificacion>`), población y exclusiones, dependencias, invocadores, pruebas y procedencia si se adaptó de una referencia. El contrato se registra en el inventario de mecanismos de la sección de ingeniería, no en este estándar.

4. Contrato del estándar
------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Contenido
   * - Propósito
     - El del §1
   * - Alcance
     - Todo mecanismo de ingeniería propio y la separación de las cinco naturalezas del §2
   * - Autoridad
     - Lo aprueba el Responsable; lo aplica quien crea, cambia, separa o traslada un mecanismo
   * - Fundamentos
     - **Origen:** instrucción 1.2.0, §29 a §35 y §138. **Fuente leída (Clean Code, material entregado, hoy en** ``reference-material/clean-code-guidelines/``\ **, secundaria):** cohesión como grado en que los elementos de un módulo sirven a un propósito único (``glossary/cohesion.md``, líneas 9 a 11) y responsabilidad única: un módulo con una sola razón para cambiar (``principle/srp.md``, línea 9) → EM2, EM5 y EM9. **Ejemplos de referencia leídos (Thyrox,** ``5bc5c6b``\ **, sin copiar código):** mecanismos de verificación con contrato de salida explícito (``src/verify/commit_identity.py``, línea 28) y su organización en ``src/verify/`` (:doc:`análisis de Thyrox </knowledge-base/research/thyrox-analysis>`) → §3; Thyrox no es dependencia (EM4, EM8). **Convenciones propias:** la ubicación ``tools/<responsabilidad>/`` y las cinco naturalezas del §2. RUP: no disponible
   * - Elementos sujetos
     - Archivos de ``tools/`` y ``scripts/``, hooks, verificadores, generadores, instrumentos de experimentos y sus pruebas
   * - Excepciones
     - ``conf.py`` es código dentro de la documentación porque Sphinx lo exige
   * - Relaciones
     - :doc:`Verificación y evidencia </standards/verification-and-evidence>`; :doc:`estándar de Git </standards/git-branches-commits-and-hooks>` (hooks); :doc:`gestión de configuración </standards/configuration-management>` (nombres, traslados en commits propios); :doc:`caso de desarrollo </engineering/development-case>` (tabla de *scripts*); :doc:`referencias e investigación externa </standards/references-and-external-research>` (adaptación sin dependencia)
   * - Procedimiento de aplicación
     - Antes de separar o trasladar: cualificar responsabilidad, contrato, dependencias, rutas y pruebas (instrucción 1.2.0, §47); el traslado en un commit propio y las siete verificaciones después
   * - Mecanismos de verificación
     - §5
   * - Evidencia
     - Inventario de mecanismos; pruebas; clon limpio
   * - Condiciones de revisión
     - Al completar el inventario de mecanismos; al trasladar el primer mecanismo; al decidir una organización candidata de herramientas

.. _standards-engineering-mechanisms-5-condiciones-y-verificacion:

5. Condiciones y verificación
-----------------------------

Atributos de la :ref:`normativa, §8 <standards-index-8-condiciones-normativas-121-53>`. Aplicabilidad por omisión: el alcance del §4; obligatoriedad: obligatoria.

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
   * - EM1
     - El código del producto no importa mecanismos de ingeniería ni pruebas (``tools``, ``scripts``, ``tests``)
     - 1.2.0, §29 y §30
     - ``ehangor/``
     - Ninguna
     - Revisada (población alineada con el §2: la 1.2.0 decía «``scripts`` o ``tests``»)
   * - EM2
     - Cada mecanismo tiene una sola responsabilidad y su contrato registrado
     - 1.2.0, §34; Clean Code (SRP)
     - ``tools/``, ``scripts/``, hooks
     - Ninguna
     - Revisada
   * - EM3
     - Una responsabilidad mezclada se separa solo después de cualificarla
     - 1.2.0, §35 y §47
     - Separaciones
     - Ninguna
     - Revisada
   * - EM4
     - Los mecanismos funcionan desde un clon, sin herramientas ni repositorios ajenos al proyecto
     - 1.2.0, §19
     - Mecanismos propios
     - Herramientas declaradas del entorno (``uv``, Git)
     - Revisada (absorbe VE7)
   * - EM5
     - El nombre de un mecanismo describe su responsabilidad, no la tarea que lo creó
     - Convención propia; Clean Code (nombres)
     - Nombres de mecanismos
     - Ninguna
     - Revisada
   * - EM6
     - Cada mecanismo reutilizable tiene pruebas
     - 1.2.0, §34
     - Mecanismos que otro mecanismo invoca o que forman parte de las siete verificaciones
     - Instrumentos de experimento de un solo uso (pendiente de DN-07 para E3)
     - Pendiente: DN-07
   * - EM7
     - Un experimento vive en ``tools/experiments/`` y su resultado en ``quality/experiments/``; su resultado no es autoridad
     - 1.2.0, §41 a §45
     - Experimentos
     - Ninguna
     - Revisada
   * - EM8
     - Un mecanismo adaptado o trasladado de una referencia declara su procedencia (repositorio, commit, ruta y líneas) y no la necesita para ejecutarse
     - 1.2.0, §19 y §22; 1.3.0, §38 y §44 (traslado autorizado; independencia)
     - Mecanismos adaptados
     - Ninguna
     - Revisada
   * - EM9
     - Ni ``scripts/`` ni ``tools/`` acumulan mecanismos sin responsabilidad cualificada
     - 1.2.0, §138; 1.2.1, §13
     - ``scripts/``, ``tools/``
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
   * - EM1
     - Ningún módulo de ``ehangor/`` importa ``tools``, ``scripts`` o ``tests``
     - Automática (candidata)
     - ``grep -rEn "^\s*(from|import)\s+(tools|scripts|tests)\b" ehangor``; un contrato ``forbidden`` de ``import-linter`` sería el control si el problema apareciera
     - 0 importaciones
   * - EM2
     - El inventario de mecanismos registra la responsabilidad y el contrato
     - Revisión semántica
     - :doc:`Inventario de mecanismos </engineering/mechanism-inventory>`
     - La auditoría de la 1.2.1 registró ``check_toctree.py`` fuera del inventario (responsabilidad de ingeniería)
   * - EM3
     - Existe la cualificación previa a la separación
     - Revisión semántica
     - Inventario, §8
     - Separaciones de la 1.2.0 cualificadas en el inventario
   * - EM4
     - Siete verificaciones con 0 en un clon limpio
     - Evidencia experimental
     - Registro de clon limpio
     - ``closure-1-2-0-clean-clone.json``
   * - EM5
     - El nombre describe la responsabilidad
     - Revisión semántica
     - Revisión
     - No medida
   * - EM6
     - Existe al menos un módulo de ``tests/`` que ejerce el mecanismo
     - Automática (candidata) para la presencia; revisión semántica para decidir si es reutilizable
     - Correspondencia entre el inventario («Pruebas») y ``tests/``
     - Sin módulo de pruebas: E1 a E4, I2, I3 y S2. E3 lo invoca S2: contradicción con el inventario («ninguna, por diseño») registrada en DN-07
   * - EM7
     - Ubicación de experimento y resultado
     - Revisión semántica
     - Revisión
     - Cuatro experimentos en ``tools/experiments/``
   * - EM8
     - Procedencia escrita; clon limpio sin la referencia
     - Revisión semántica y evidencia experimental
     - Clon limpio
     - Ídem EM4
   * - EM9
     - Cada archivo de ``scripts/`` y ``tools/`` tiene responsabilidad en el inventario
     - Revisión semántica
     - Inventario
     - Ídem EM2

**Recuento:** 9 condiciones. Por clase (una condición mixta cuenta en cada clase que la verifica): automática integrada 0, automática bajo demanda 0, automática candidata 2 (EM1, EM6), revisión semántica 7 (EM2, EM3, EM5, EM6, EM7, EM8, EM9), evidencia experimental 2 (EM4, EM8), aprobación 0, externa 0.
