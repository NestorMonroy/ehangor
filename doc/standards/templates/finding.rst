.. _standards-templates-finding:

===================
Plantilla: hallazgo
===================

:Responsabilidad: estructura de una entrada de hallazgo (``H-NN``) en el registro de solicitudes y hallazgos.
:Estado: elaborada en la instrucción ehangor 1.2.0 (§74) el 2026-11-27; no aprobada. Verificada por medición documentada (§5); el resultado es **no conforme** en el vocabulario de tipos. Revisada en la 1.2.1 (§61): el vocabulario cerrado rechazaba «Bloqueo», un tipo legítimo (H-37), y se amplía; medición repetida.
:Contrato: :ref:`hallazgo, §15.5 del modelo de productos de trabajo <knowledge-base-methodology-work-product-model-155-hallazgo>`.
:Registro compartido: las solicitudes de cambio (``S-NN``) comparten la tabla, pero son otro producto (:ref:`contrato, §15.3 <knowledge-base-methodology-work-product-model-153-solicitud-de-cambio>`): las emite el Responsable y no tienen plantilla propia. Una solicitud no se registra con esta plantilla, y un hallazgo no se registra como solicitud.

1. Campos obligatorios
----------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - Obligatorio
     - Regla
     - Campo del contrato
   * - Id
     - Sí
     - ``H-<nn>``, siguiente libre; no se reutiliza
     - 8
   * - Tipo
     - Sí
     - Uno de este vocabulario: **Defecto** (producto, documentación o verificador, entre paréntesis), **Incumplimiento** (de qué instrucción), **Brecha**, **Ambigüedad**, **Divergencia**, **Bloqueo** (desde la 1.2.1: impedimento real para continuar una obligación, con la obligación afectada, la causa y la autoridad necesaria, instrucción 1.2.1, §101), **Hallazgo** (resultado sin defecto, por ejemplo una incompatibilidad registrada)
     - 1 y 14
   * - Descripción
     - Sí
     - El hecho comprobado, con la orden o el archivo que lo demuestra; separado de la hipótesis
     - 16
   * - Disposición
     - Sí
     - Destino y estado: «Corregido: <qué>», «Pendiente del Responsable: <decisión>», «Trasladado a <mecanismo>», «Registrado como limitación»
     - 7 y 10

**No son hallazgos** y no se registran con esta plantilla: el estado de un requisito candidato (va en su catálogo), el trabajo pendiente (va al plan), un riesgo (va a la lista de riesgos) y una solicitud del Responsable (``S-NN``).

2. Estructura
-------------

.. code-block:: text

   | H-<nn> | <tipo del vocabulario> | <hecho comprobado, con su evidencia> | <disposición: destino y estado> |

3. Ejemplo real
---------------

H-21 en el :ref:`registro <requirements-traceability-6-solicitudes-de-cambio-y-hallazgos>`: «Defecto (verificador)», un identificador definido dos veces no se detectaba, «Corregido: ``duplicate_definition_problems``, con 4 pruebas».

4. Lo que esta plantilla no garantiza
-------------------------------------

Que el hecho esté comprobado: la plantilla pide la evidencia, pero no la comprueba.

5. Verificación
---------------

**Automática:** ninguna.

**Medición documentada** (2026-11-27), desde la raíz del repositorio, sobre ``docs/source`` en Markdown (antes del traslado y la conversión de la 1.3.0):

.. code-block:: text

   awk -F'|' '/^\| H-[0-9][0-9] /{gsub(/^ +| +$/,"",$3); print $3}' docs/source/requirements/traceability.md | sort | uniq -c

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Resultado
     - Conformidad
   * - Filas ``H``
     - 31
     - —
   * - Valores de «Tipo»
     - 12 distintos; dentro del vocabulario: «Hallazgo» 14, «Defecto (documentación)» 5, «Defecto (verificador)» 2, «Defecto» 1 y los cuatro «Incumplimiento…»
     - Conforme en 26
   * - Fuera del vocabulario
     - «Requisito candidato» (H-05), «Trabajo pendiente» (H-11), «Riesgo» (H-09), «Cambio» (H-08), «Investigación» (H-10)
     - **No conforme** en 5: estados, planificación, riesgos, cambios aplicados e investigaciones registrados como hallazgos

**Verificación de la 1.2.1** (2026-11-28). Medición repetida con la misma orden: **37 filas** ``H``\ **, 13 valores de «Tipo»**: «Hallazgo» 16, «Defecto (documentación)» 7, «Defecto (verificador)» 3, «Defecto» 1, «Incumplimiento…» 4 (en 3 grafías), «Bloqueo» 1, y fuera del vocabulario los mismos cinco de la 1.2.0 (H-05, H-08, H-09, H-10, H-11). Conformes: 32 de 37 con el vocabulario ampliado.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase de caso
     - Caso
     - Resultado con la plantilla
   * - Conforme
     - H-21 («Defecto (verificador)», hecho con su orden, «Corregido: …»)
     - Conforme
   * - Contraejemplo
     - H-05 («Requisito candidato»): estado de unos requisitos
     - Rechazado: tipo fuera del vocabulario y producto de otro tipo
   * - Campo ausente
     - Fila sin «Disposición»
     - Rechazada (obligatoria). Ninguna fila real la omite
   * - Estado incorrecto
     - «Disposición: Pendiente» sin destino
     - Rechazada: la disposición exige destino. Real: H-36 «Pendiente: corrección documental sin cambio semántico» nombra la acción pero no la autoridad que la hará; conforme en el límite
   * - Relación inválida
     - Hallazgo que se declara como relación ``conflicts_with`` entre dos artefactos
     - Rechazado: una contradicción se registra como hallazgo, no como relación (:ref:`relaciones, §4 <knowledge-base-traceability-semantic-relations-4-reconciliacion-con-las-relaciones-de-la-instruccion-110>`)
   * - Identificador incorrecto
     - Un ``H-<nn>`` ya usado, o una solicitud registrada como ``H``
     - Rechazado: siguiente libre y no reutilizado; las solicitudes son ``S-NN``. Real: los ``H`` y los ``S`` se intercalan en la misma tabla sin choque (S-04 entre H-31 y H-32)
   * - Condición incompleta
     - «Bloqueo» sin la obligación afectada ni la autoridad necesaria
     - Rechazado por la regla del tipo «Bloqueo». Real: H-37 nombra la causa (HTTP 403) y la autoridad (Responsable) en la disposición, sin la obligación afectada (I120-14, según la matriz): **parcial**

**Control ejecutable propuesto para ingeniería (no implementado):** «Tipo» dentro del vocabulario (prefijo antes del paréntesis) e identificadores ``H-NN`` únicos; caso negativo: H-05.

**Recuento al cerrar la integración de la 1.2.1** (``982765d``, misma orden): 42 filas ``H`` y 13 valores de «Tipo»; las cinco nuevas (H-38 a H-42) son «Hallazgo», así que «Hallazgo» pasa a 21 y las demás cifras de la tabla anterior no cambian. Conformes: 37 de 42; fuera del vocabulario, los mismos cinco.
