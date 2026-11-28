.. _standards-templates-functional-requirement:

==============================
Plantilla: requisito funcional
==============================

:Responsabilidad: estructura de una entrada del catálogo canónico de requisitos funcionales que la atomización creará.
:Estado: elaborada en la instrucción ehangor 1.2.0 (§74) el 2026-11-27; no aprobada. En la 1.2.0 quedó **no verificada** porque ningún producto la sigue: los FR del :ref:`catálogo actual <requirements-functional-requirements-3-catalogo>` son una vista generada con otra estructura, y el catálogo canónico depende de la atomización, no autorizada, y del formato de identificador, reservado al Responsable. En la 1.2.1 (§58 y §61) se verificó lo que no depende de esas dos condiciones: su estructura, con ejemplos sintéticos aislados y con FR existentes como contraejemplos (§5); la verificación encontró y corrigió cuatro defectos. Cualificada metodológica y estructuralmente; **suficiente para usarse** (1.3.0, §55). La validación con FR reales se hará en la reconciliación semántica; la aprobación de instancias es del Responsable por FR. No cambia ningún FR existente.
:Contrato: :ref:`requisito funcional, §14.5 del modelo de productos de trabajo <knowledge-base-methodology-work-product-model-145-requisito-funcional>`; identidad y autoridad en :ref:`FR, §6.1, §6.2 y §7.1 <requirements-functional-requirements-61-criterios-para-el-identificador>`; procedimiento en :ref:`FR, §5 <requirements-functional-requirements-5-procedimiento-de-derivacion-cualificado-111>`.

.. _standards-templates-functional-requirement-1-campos-obligatorios:

1. Campos obligatorios
----------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Obligatorio
     - Regla
     - Campo del contrato o paso del procedimiento
   * - Identificador
     - Sí
     - Asignado, no posicional, único, nunca reutilizado; forma distinta de ``FR-NN.S`` (FR, §6.1). Dirección confirmada: forma ``FR-0001`` (1.3.0, §52; :ref:`RQ12 <standards-requirements-and-modeling-51-identificadores-de-fr-52>`); se asigna al crear el FR cualificado
     - 8; paso 18
   * - Obligación
     - Sí
     - «El sistema <verbo> <objeto>», una sola obligación verificable, con el vocabulario canónico, sin componentes, rutas ni bibliotecas
     - 1, 13, 14; pasos 3, 4 y 11
   * - Condición
     - Si la tiene
     - Estado previo o disparador comprobable; si depende de un valor, el parámetro por su clave, nunca el número
     - Paso 6
   * - Fuentes (``DERIVES_FROM``)
     - Sí, al menos una
     - «UC-<nn> paso <s>», «UC-<nn> A<n>», «UC-<nn> E<n>» o «BR-<nn>» (cálculo); todas las fuentes, sin una preferente
     - 12; pasos 5 y 10
   * - Restricciones (``CONSTRAINS`` recibidas)
     - Si las hay
     - BR de restricción, SUP y ADR por identificador; nunca copiadas en el texto
     - 11; pasos 8 y 9
   * - Transición de estado
     - Si la provoca
     - Estado de origen y de destino del modelo de estados
     - Paso 16
   * - Criterio de verificación
     - Sí
     - Criterio de aceptación del UC que mide la obligación («UC-<nn>, criterio <n>»). Es una referencia, **no** la relación ``VERIFIES``, cuyo origen es una prueba (:ref:`relaciones, §1 <knowledge-base-traceability-semantic-relations-1-catalogo>`)
     - 16; paso 12
   * - Pruebas (``VERIFIES`` recibidas)
     - Si existen
     - Prueba automática que falla sin la obligación, por su ruta y nombre; vacía mientras no exista. Una prueba no es evidencia en otra plataforma
     - 11; paso 12
   * - Estado de requisito
     - Sí
     - ``propuesto``, ``aprobado``, ``sustituido`` o ``retirado``; aprobado solo si todas sus fuentes lo están (la derivación no aprueba)
     - 9, 10 y 15; paso 14
   * - Estado de implementación
     - Sí
     - El vocabulario de los flujos: ``implementado``, ``parcial``, ``defecto``, ``divergente``, ``ausente``, ``sin cualificar``; con ``; condicionado`` si depende de una condición técnica pendiente
     - 9; paso 14
   * - Identificadores históricos
     - Sí, si procede de alguno
     - ``FR-NN.S`` del que procede y su disposición: ``conservado``, ``dividido``, ``fusionado``, ``trasladado`` (con la autoridad que lo fija), ``sin obligación`` o ``retirado`` (con motivo) (FR, §6.1)
     - 18; paso 13
   * - Procedencia
     - Sí
     - Instrucción y fecha de la derivación
     - Paso 13

*Correcciones de la 1.2.1, encontradas al verificar (§5):* la columna «Verificación» se declaraba como relación ``VERIFIES`` con un criterio de aceptación como origen, contra el catálogo de relaciones; ahora son dos campos (criterio y pruebas). El estado de implementación decía usar «el mismo vocabulario que los flujos» y solo admitía tres de sus seis valores. Las disposiciones del histórico eran tres de las seis de FR, §6.1. El estado de requisito no admitía los estados finales del contrato (campo 10).

2. Estructura
-------------

El catálogo canónico tendrá una fila por FR. Columnas en este orden:

.. code-block:: text

   | Id | Obligación | Condición | Fuentes | Restricciones | Transición | Criterio | Pruebas | Requisito | Implementación | Históricos | Procedencia |
   |---|---|---|---|---|---|---|---|---|---|---|---|
   | <id asignado> | El sistema <verbo> <objeto>. | <condición o —> | UC-<nn> paso <s>; BR-<nn> | SUP-<c><nn>; BR-<nn> | <origen> → <destino> o — | UC-<nn>, criterio <n> | <ruta::prueba> o — | <propuesto | aprobado | sustituido | retirado> | <implementado | parcial | defecto | divergente | ausente | sin cualificar>[; condicionado] | FR-<nn>.<s> (<disposición>) | <instrucción, fecha> |

3. Ejemplo real (ejercicio metodológico, no aprobado)
-----------------------------------------------------

Aplicación de la plantilla al caso 2 del :ref:`procedimiento <requirements-functional-requirements-54-casos-de-cualificacion-71>`, **sin crear ningún FR**: FR-01.8 («El sistema verifica que deno está disponible y que la base de datos se abre y tiene las migraciones aplicadas (las aplica si faltan)») daría tres filas con la misma fuente, «UC-01 paso 8», el histórico FR-01.8 con disposición «dividido», estado de requisito «aprobado» por heredarlo de UC-01 aceptado y estado de implementación «implementado»:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Obligación
     - Fuentes
     - Históricos
   * - El sistema verifica que deno está disponible.
     - UC-01 paso 8
     - FR-01.8 (dividido)
   * - El sistema verifica que la base de datos se abre.
     - UC-01 paso 8
     - FR-01.8 (dividido)
   * - El sistema aplica las migraciones que faltan.
     - UC-01 paso 8
     - FR-01.8 (dividido)

La columna de identificador queda vacía a propósito: el formato no está decidido.

4. Lo que esta plantilla no garantiza
-------------------------------------

Que la obligación sea atómica, necesaria y sin solución: lo deciden los :ref:`criterios de FR, §4.3 <requirements-functional-requirements-43-criterios-de-cualificacion-de-un-fr-44>` y los generales del :ref:`§22 del modelo <knowledge-base-methodology-work-product-model-22-criterios-de-calidad-de-los-requisitos>`.

.. _standards-templates-functional-requirement-5-verificacion:

5. Verificación
---------------

**Por qué no se verificó en la 1.2.0.** La verificación de una plantilla compara productos con ella (métrica de completitud del modelo, §21). No hay productos: la vista del §3 de FR tiene otra estructura (tres columnas generadas) y el catálogo canónico no existe. Lo que sí podía comprobarse sin productos (que cada campo tenga significado en el contrato, que los vocabularios coincidan con sus autoridades y que la plantilla rechace lo que el contrato rechaza) no se hizo.

**Revisión documentada de la 1.2.1** (2026-11-28). Casos de dos clases: **sintéticos**, marcados con «[S]», escritos solo para esta verificación, aislados aquí y no incorporados a ningún catálogo (no son requisitos de ehangor ni evidencia de implementación); y **FR existentes** de la vista, usados como contraejemplos sin cambiarlos. «Resultado esperado» es lo que exige el contrato; las dos columnas siguientes, lo que permite decidir cada versión de la plantilla con las reglas de su §1.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase de caso
     - Caso
     - Resultado esperado
     - Plantilla de la 1.2.0
     - Plantilla de la 1.2.1
   * - Conforme
     - [S] Las tres filas del §3 (caso 2), con criterio «UC-01, criterio 1» y sin pruebas
     - Conforme
     - Conforme
     - Conforme
   * - Conforme
     - [S] «El sistema aplaza el job hasta la hora de inicio de la transmisión programada», fuentes «UC-03 E1; BR-24», requisito ``propuesto``, implementación ``ausente; condicionado`` (caso 6 de FR, §5.7; R-26)
     - Conforme
     - **No conforme**: no admitía ``condicionado``
     - Conforme
   * - Contraejemplo
     - FR-15.5 «termina con código 0. La cola no cambia.»
     - No es un FR: el histórico recibe la disposición ``sin obligación``
     - **No decidible**: esa disposición no existía
     - Rechazado como FR; histórico ``sin obligación``
   * - Contraejemplo
     - FR-01.9 «… en inglés … termina con código 0»
     - El idioma y el código son de SUP-F01 y SUP-F02: ``CONSTRAINS``, no texto
     - Rechazado (regla de «Restricciones»); sin disposición para el contenido trasladado
     - Rechazado; contenido ``trasladado`` (SUP-F01, SUP-F02)
   * - Campo ausente
     - [S] Fila sin «Fuentes»
     - Rechazada
     - Rechazada
     - Rechazada
   * - Campo ausente
     - [S] Fila con una prueba y sin criterio de aceptación
     - Rechazada: el criterio es obligatorio aunque haya prueba
     - **Ambigua**: un solo campo para las dos cosas
     - Rechazada
   * - Estado incorrecto
     - [S] Fila ``aprobado`` con fuente «UC-41 paso 2» (UC-41 candidato)
     - Rechazada: una fuente no aprobada no da un FR aprobado (caso 15)
     - Rechazada
     - Rechazada
   * - Estado incorrecto
     - [S] Implementación ``divergente`` por R-24 (UC-03 A15)
     - Admitida: es un valor del vocabulario de los flujos
     - **Rechazada indebidamente**: solo tres valores
     - Admitida
   * - Relación inválida
     - [S] «UC-11, criterio 1» declarado como origen de ``VERIFIES``
     - Rechazada: el origen de ``VERIFIES`` es una prueba
     - **Admitida indebidamente**: la plantilla lo pedía así
     - Rechazada
   * - Relación inválida
     - [S] «Fuentes: SUP-U02»
     - Rechazada: un SUP restringe, no es fuente de derivación (contrato, campo 6)
     - Rechazada
     - Rechazada
   * - Identificador incorrecto
     - [S] Id ``FR-01.8a``
     - Rechazado: posicional (FR, §6.1, criterios 1, 2 y 5)
     - Rechazado
     - Rechazado
   * - Identificador incorrecto
     - [S] Id con la forma del histórico reutilizado para una obligación nueva
     - Rechazado: forma del histórico y reutilización
     - Rechazado
     - Rechazado
   * - Condición incompleta
     - FR-04.3 «Por cada lote (por ejemplo, de 50 entradas)…»
     - La condición no lleva el número; si gobierna, es un parámetro (caso 16)
     - **No decidible**: sin regla sobre valores en la condición
     - Rechazada con el número; admitida con la clave del parámetro o sin él
   * - Condición incompleta
     - FR-28.3 «si hace falta, la acción esperada»
     - Rechazada: condición no comprobable
     - Rechazada
     - Rechazada

**Resultado:** con la plantilla de la 1.2.0, 6 de los 14 casos no daban el resultado esperado (1 admitido indebidamente, 2 rechazados o no conformes indebidamente, 2 no decidibles y 1 ambiguo); con la de la 1.2.1, los 14 lo dan. Es una revisión documental, no un mecanismo: comprueba que las reglas de la plantilla deciden cada caso como el contrato, no que un producto las cumpla. Sigue sin verificar la conformidad de **productos reales**, que no existen; se hará con el verificador de disposición de la fase 3 de :ref:`FR, §7.1 <requirements-functional-requirements-71-evolucion-hacia-una-autoridad-propia>`.

**Control ejecutable propuesto para ingeniería (no implementado):** cuando exista el catálogo, una tabla entre marcas con las columnas del §2 y estas reglas, cada una con su caso negativo de la tabla anterior como prueba: identificador con la forma decidida, distinto de ``FR-NN.S`` y único; al menos una fuente con forma de paso, flujo o BR, todas existentes; criterio «UC-NN, criterio n» existente; pruebas, si las hay, con ruta existente; estados dentro de sus vocabularios; ``aprobado`` solo si todos los UC de origen están aceptados; cada histórico con una disposición del vocabulario; condición sin números fuera de claves de parámetro (heurística con excepciones revisadas).
