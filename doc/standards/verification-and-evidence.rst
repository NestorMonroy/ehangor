.. _standards-verification-and-evidence:

=================================
Verificación, calidad y evidencia
=================================

:Responsabilidad: estándar de las obligaciones de verificación y de evidencia de ehangor: qué debe cumplir un verificador, cuándo se verifica, qué cuenta como evidencia y qué no puede declararse sin ella, remitiendo al modelo de verificación para el detalle.
:Estado: estándar **revisado** (vocabulario de la :ref:`normativa, §7 <standards-index-7-estados-de-normativa-121-51>`); no aprobado. Revisión individual de la instrucción 1.2.1 (§50 a §56), 2026-11-28: VE3 y VE7 sustituidas por duplicadas, fundamentos (§2) y atributos de las condiciones (§3). Reconciliado con la 1.3.0 (§50), 2026-11-28: VE6 tiene como fuente una disposición autorizada (:ref:`DN-06 <standards-index-dn-06-aprobacion-de-verificacion-calidad-y-evidencia>`). Establecido en la instrucción ehangor 1.2.0 (§57 y §58). El estándar entero rige desde su aprobación por el Responsable. El inventario de verificadores, el contrato de veredictos, los criterios de cualificación y la política de evidencia siguen en el :doc:`modelo de verificación </quality/verification-model>`; este estándar no los duplica.
:Fuentes: instrucciones 1.1.0 y 1.1.1 (verificación y evidencia) y 1.2.0 (§59, §94 a §100), tal como las recoge el modelo de verificación.

1. Necesidad
------------

El modelo de verificación describe qué garantiza cada verificador y qué no; el caso de desarrollo fija las siete verificaciones. Falta el lugar que diga cuáles de esas reglas son obligatorias para todo trabajo y cómo se comprueba cada una. Las lecciones registradas (un validador cuyo código enmascaró una tubería, una población vacía que pudo dar un resultado satisfactorio) muestran que una regla de verificación sin control se incumple sin que nadie lo vea.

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
     - Verificadores propios, las siete verificaciones, pruebas, experimentos y evidencia que respalda estados o decisiones. No decide qué pruebas tiene el producto
   * - Autoridad
     - Lo aprueba el Responsable; lo aplica quien ejecuta verificaciones, escribe un verificador o declara un resultado
   * - Fundamentos
     - **Origen:** instrucciones 1.1.0, 1.1.1 y 1.2.0 (§59, §94 a §100) y las lecciones registradas en el modelo de verificación. **Fuente primaria leída:** PMBOK 8, actividades de configuración que incluyen verificar y auditar los elementos de configuración (``pmbok8.txt``, líneas 12202 a 12204) → VE6 y VE7. **Ejemplos de referencia leídos (Thyrox,** ``5bc5c6b``\ **, sin copiar código):** contrato de salida «0 conforme · 1 violación · 2 sin declaración o sin git» en ``src/verify/commit_identity.py``, línea 28 → VE1; control de anulación como parche aplicado y restauración medida por *blob* en ``src/verify/annulment_control.py``, líneas 1 a 20 → VE8. **Convenciones propias:** el contrato de veredictos 0/1/2 y las siete verificaciones son decisiones de ehangor
   * - Elementos sujetos
     - Códigos de salida, registros de ejecución, evidencia versionada, declaraciones de cumplimiento
   * - Excepciones
     - La validación en Windows se ejecuta en la campaña final, no en cada cambio, por decisión del Responsable (:ref:`plan de E2, §7 <project-management-iteration-plan-e2-7-campana-final-de-validacion-en-windows>`; :doc:`ADR-0029 </architecture/decisions/adr-0029-process-tree-termination-on-windows>`); mientras tanto se declara pendiente
   * - Relaciones
     - :doc:`Modelo de verificación </quality/verification-model>` (contrato de veredictos §2, criterios de cualificación §8, :ref:`política de evidencia §9 <quality-verification-model-9-politica-de-evidencia>`); :ref:`caso de desarrollo <engineering-development-case-comprobaciones-locales-antes-de-integrar-en-main>` (siete verificaciones, estados del producto, definición de terminado); :doc:`estándar de Git </standards/git-branches-commits-and-hooks>` (hooks y gates)
   * - Procedimiento de aplicación
     - Comprobaciones acotadas durante el trabajo; las siete antes de publicar; registro de cierre y clon limpio al cerrar una instrucción
   * - Mecanismos de verificación
     - §3
   * - Evidencia
     - Registros de ``run_checks.py --record``, registros de clon limpio, experimentos de ``quality/experiments/``
   * - Condiciones de revisión
     - Al añadir o trasladar un verificador; al cambiar las siete verificaciones; ante un falso verde detectado

.. _standards-verification-and-evidence-3-condiciones-y-verificacion:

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
   * - VE1
     - Todo verificador distingue coherente (0), incoherente (1) y sin veredicto (2); una población vacía nunca es un resultado satisfactorio
     - :doc:`Modelo de verificación, §2 </quality/verification-model>`; convención propia
     - Verificadores propios
     - Ninguna
     - Revisada
   * - VE2
     - El código que decide si se continúa se lee directamente, sin tuberías que lo enmascaren
     - Lección registrada en el modelo de verificación
     - Orquestación, hooks y secuencias manuales
     - Ninguna
     - Revisada
   * - VE3
     - Las siete verificaciones pasan antes de publicar
     - —
     - —
     - —
     - **Sustituida por G15** del :ref:`estándar de Git <standards-git-branches-commits-and-hooks-14-condiciones-y-verificacion>`: mismo enunciado y mismo control
   * - VE4
     - Una prueba no ejecutada nunca cuenta como satisfactoria; la evidencia de Linux nunca cuenta como validación en Windows
     - Decisión del Responsable (plan de E2, §7; ADR-0029)
     - Resultados de pruebas
     - Ninguna
     - Revisada
   * - VE5
     - Lo que respalda un estado vigente se versiona o se regenera con una orden versionada; la evidencia temporal no se cita
     - :ref:`Política de evidencia <quality-verification-model-9-politica-de-evidencia>`
     - Evidencia
     - Ninguna
     - Revisada
   * - VE6
     - El cierre de una instrucción conserva el registro con los campos de la política de evidencia
     - Ídem; 1.3.0, §50 (registro de ejecuciones como autoridad persistente; sin informes versionados)
     - Cierres de instrucciones
     - Ninguna
     - Revisada
   * - VE7
     - Los mecanismos propios funcionan desde un clon limpio, sin las referencias
     - —
     - —
     - —
     - **Sustituida por EM4** del :ref:`estándar de mecanismos <standards-engineering-mechanisms-5-condiciones-y-verificacion>`: mismo enunciado y misma evidencia
   * - VE8
     - Una corrección de un verificador tiene una prueba discriminante que falla al anularla
     - Modelo de verificación (controles de anulación)
     - Correcciones de verificadores
     - Ninguna
     - Revisada
   * - VE9
     - Un resultado satisfactorio de consistencia estructural no se declara corrección semántica ni aprobación
     - 1.2.0, §59
     - Declaraciones de resultado
     - Ninguna
     - Revisada
   * - VE10
     - Un verificador nuevo se cualifica con los criterios del modelo de verificación antes de confiar en él
     - Modelo de verificación, §8
     - Verificadores nuevos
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
   * - VE1
     - Pruebas negativas de cada verificador que demuestran 1 y 2
     - Automática integrada
     - Pruebas de ``tests/tools/`` ejecutadas por ``pytest``
     - Conforme en ``982765d``: ``check_commit_message.py`` devuelve 2 ante un archivo ilegible (``cannot read …; no verdict``), con ``test_an_unreadable_message_gives_no_verdict`` (control C3, ``c34f1f5``). En ``267451a`` terminaba con 1 por una traza de ``FileNotFoundError``
   * - VE2
     - Ninguna secuencia que decide continuar enmascara un código
     - Automática integrada en ``run_checks.py`` y los hooks; revisión semántica en secuencias manuales
     - ``tools/verification/run_checks.py`` (stop-on-error); procedimiento del caso de desarrollo
     - Pruebas de ``test_run_checks.py``
   * - VE4
     - Los resultados distinguen ejecutadas, omitidas y no ejecutadas
     - Revisión semántica y externa (requiere el entorno Windows)
     - Revisión
     - Campaña de Windows pendiente por decisión
   * - VE5
     - La evidencia citada es versionada o regenerable
     - Revisión semántica
     - Revisión
     - El experimento de PlantUML de esta revisión no está versionado y se cita como reproducible con sus órdenes, no como respaldo de un estado vigente
   * - VE6
     - El registro existe con ``commit``, órdenes, entorno, fecha, códigos y ``worktree_clean``
     - Automática integrada para los campos; evidencia experimental para la ejecución
     - ``run_checks.py --record``
     - ``closure-1-2-0-checks.json``
   * - VE8
     - Control de anulación registrado
     - Evidencia experimental
     - Controles de anulación del modelo de verificación
     - No medida en esta revisión
   * - VE9
     - Ninguna declaración convierte un gate satisfactorio en cumplimiento semántico
     - Revisión semántica
     - Revisión
     - Estados de la :ref:`normativa, §7 <standards-index-7-estados-de-normativa-121-51>` separan estado y cumplimiento
   * - VE10
     - El verificador nuevo tiene la cualificación del modelo de verificación
     - Revisión semántica
     - Revisión
     - No medida

**Recuento:** 8 condiciones (10 de la 1.2.0 menos VE3 y VE7, sustituidas). Por clase (una condición mixta cuenta en cada clase que la verifica): automática integrada 3 (VE1, VE2, VE6), automática bajo demanda 0, automática candidata 0, revisión semántica 5 (VE2, VE4, VE5, VE9, VE10), evidencia experimental 2 (VE6, VE8), aprobación 0, externa 1 (VE4).
