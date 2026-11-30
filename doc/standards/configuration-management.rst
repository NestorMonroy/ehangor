.. _standards-configuration-management:

===================================
Gestión de configuración documental
===================================

:Responsabilidad: estándar de identidad documental, gestión de configuración, nomenclatura y metadatos: fijar cómo se identifican, revisan, aprueban, cambian, sustituyen y retiran los productos de trabajo de ehangor, separar los documentos canónicos de los registros históricos, establecer el estándar de nombres y los metadatos de cada familia documental.
:Estado: estándar **revisado** (vocabulario de la :ref:`normativa, §7 <standards-index-7-estados-de-normativa-121-51>`); no aprobado. Revisión individual de la instrucción 1.2.1 (§50 a §56 y parte normativa del §41), 2026-11-28: censo de nombres recalculado (§3), regla contra los informes operativos versionados (§5, CM13), fundamentos con localizador (§9) y condiciones con sus atributos (§10). Redactado en la instrucción ehangor 1.1.1 (§51 a §59) como propuesta de ingeniería; trasladado a la :doc:`normativa </standards/index>` y completado con el contrato de un estándar en la 1.2.0 (§58 a §65). El estándar entero rige desde su aprobación por el Responsable (:ref:`DN-01 <standards-index-dn-01-aprobacion-de-la-gestion-de-configuracion-documental>`); hasta entonces orienta el trabajo. **Reconciliado con la 1.3.0 (§49 a §51), 2026-11-28:** CM1, CM7, CM9, CM10, CM11, CM13, N9 y el §6 tienen como fuente disposiciones autorizadas y obligan por ellas, y el traslado del árbol documental a ``doc/`` está autorizado (1.3.0, §50) y se ejecuta con las reglas de este estándar (CM9, N7 y N9, más los siete pasos del §9). Antecedente: hasta la 1.2.1 esta cabecera decía que el estándar «no autoriza renombrados ni movimientos»; la autorización de mover el árbol procede de la instrucción, no de la aprobación de este estándar. Los números de sección entre paréntesis de los títulos remiten a la instrucción 1.1.1 y se conservan porque otros documentos enlazan esas anclas (N9).
:Fuentes: PMBOK 8 para línea base, plan de gestión de configuración y control de cambios (:ref:`integración de marcos, §13 <knowledge-base-methodology-framework-integration-13-pmbok-8-configuracion-cambios-conocimiento-y-cierre-111-27>`); BABOK v3, 5.2 a 5.5 (:ref:`§12 <knowledge-base-methodology-framework-integration-12-babok-v3-ciclo-de-vida-de-los-requisitos-111-26>`); la clasificación vigente frente a histórico de la referencia metodológica (:doc:`análisis de kaupamex-docs </knowledge-base/research/kaupamex-analysis>`); el registro de cambios de Sphinx (:ref:`análisis de Sphinx, §6 <knowledge-base-research-sphinx-analysis-6-registro-de-cambios-changesrst-frente-a-docchanges-42>`). **Las reglas de nombres de este documento son convenciones de ehangor**: PMBOK 8 no establece reglas de nombres de archivos.

.. _standards-configuration-management-1-identidad-persistente-51:

1. Identidad persistente (§51)
------------------------------

La identidad de un producto de trabajo la fija su **responsabilidad**, no la instrucción durante la cual se creó o cambió (principio confirmado en la instrucción 1.2.0, §60). Las versiones 1.0.0, 1.1.0, 1.1.1 y 1.2.0 identifican **instrucciones operativas**: solicitudes de cambio del Responsable. No identifican versiones del producto, de los requisitos ni de un documento, fases, *releases* ni líneas base.

Una versión operativa **no se convierte** en:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - No es
     - Qué lo identifica en ehangor
   * - Versión documental
     - La ruta estable del documento y su historial en Git (§6)
   * - Versión comercial
     - La versión del paquete (``0.1.0`` en ``pyproject.toml``) y, cuando haya publicaciones, su etiqueta (:doc:`estándar de Git </standards/git-branches-commits-and-hooks>`)
   * - Identidad de un requisito
     - Su identificador de catálogo (``UC-NN``, ``BR-NN``, ``FR-…``), que no cambia entre instrucciones
   * - Identidad de un modelo
     - El documento del modelo y su responsabilidad (por ejemplo, el modelo de dominio)
   * - Identidad de un estándar
     - Su ruta en ``standards/`` y su responsabilidad
   * - Identidad de un procedimiento
     - Su ruta y su responsabilidad; un procedimiento cambiado sigue siendo el mismo procedimiento

La instrucción que cambió un documento se registra en su estado (procedencia), no en su nombre ni en su identidad.

.. _standards-configuration-management-2-ciclos-de-vida-52:

2. Ciclos de vida (§52)
-----------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Ciclo
     - Qué identifica
     - Estados o transiciones
     - Identidad
     - Relación con los demás
   * - \1. Producto
     - ehangor y lo que se entrega
     - Versión del paquete (``0.1.0``), publicaciones (ninguna)
     - Nombre y versión del producto
     - Lo cambian los proyectos
   * - \2. Proyecto
     - El esfuerzo que cambia el producto
     - Etapa de análisis; iteraciones E1, E2, E3 (:doc:`gobierno </project-management/governance>`)
     - Iteración
     - Ejecuta solicitudes de cambio
   * - \3. Metodológico
     - Cómo se trabaja
     - Propuesta → aprobada → vigente → sustituida
     - Documento metodológico
     - Gobierna a los ciclos 4, 5 y 6
   * - \4. Producto de trabajo
     - Cada documento o artefacto
     - Borrador → en revisión → aprobado → sustituido o retirado
     - Ruta estable más etiqueta
     - Puede contener requisitos (ciclo 5)
   * - \5. Requisitos
     - Cada requisito con identificador
     - Estados de su catálogo (``proposed``, ``accepted``, ``retired``…)
     - ``UC-NN``, ``BR-NN``, ``FR-…``
     - Su catálogo es un producto de trabajo
   * - \6. Ejecución operativa
     - La ejecución de una instrucción
     - Recibida → en ejecución → publicada → cerrada
     - Versión de la instrucción
     - Cambia productos de trabajo; deja evidencia y, si procede, un registro histórico
   * - \7. Evidencia
     - Lo que demuestra un hecho
     - Producida → versionada → citada; o temporal → descartada
     - Ruta del registro y su fecha o ejecución
     - Respalda estados de los ciclos 4 y 5

Ninguna transición de un ciclo implica la de otro: publicar una ejecución (6) no aprueba un documento (4); aprobar un catálogo (4) no acepta cada requisito (5).

.. _standards-configuration-management-3-censo-de-denominaciones-53:

3. Censo de denominaciones (§53)
--------------------------------

Población: las **112** rutas versionadas fuera de ``knowledge-base/references/`` cuyo nombre contiene un número, una versión, una fecha, un identificador de sesión, de iteración o de tarea, un *hash*, un ordinal o un sufijo temporal, el 2026-11-28 sobre ``267451a`` (``git ls-files``, filtro por dígitos y por los sufijos de N3 sobre la ruta, y clasificación por clase; los falsos positivos se descartaron a mano y se listan abajo). **Recálculo de la 1.2.1:** el censo de la 1.2.0 daba 101 rutas; faltaban ``closure-1-1-1-checks.json`` y ``closure-1-1-1-clean-clone.json`` (ya existían en ``da8f949``, antes del censo), ``execution-alternatives-linux-run2.json`` y las 5 rutas con la versión de plataforma Android 17; después se añadieron ``closure-1-2-0-checks.json``, ``closure-1-2-0-clean-clone.json`` y ``succession/report-1-2-0.md`` (``2a7e964``). 101 + 2 + 1 + 5 + 3 = 112.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Rutas
     - Responsabilidad semántica
     - Juicio
   * - Identificador de producto de trabajo
     - 38 ADR (``adr-0001-…`` a ``adr-0038-…``); 41 especificaciones de UC (``uc-01-…`` a ``uc-43-…``; los identificadores retirados no tienen archivo)
     - El número **es** la identidad de la decisión o del caso de uso; el resto del nombre la describe
     - Legítimo
   * - Ordinal de lectura
     - ``architecture/00-vocabulary.md`` a ``03-target-architecture-and-evolution.md`` (4)
     - Orden de las partes del diseño
     - Legítimo mientras las partes no cambien de orden; un ordinal no es identidad. **Retirado en la 1.4.3** (§133 a §138): la serie se renombró por responsabilidad (``design-vocabulary``, ``current-architecture``, ``current-flows-persistence-and-operations``, ``target-architecture-and-evolution``) y el orden lo da el ``toctree`` (N5). El censo conserva el juicio de su fecha
   * - Iteración
     - ``iteration-plan-e1.md``, ``-e2.md``, ``-e3.md``, ``evaluation-guide-e1.md`` (4)
     - Un plan por iteración: la iteración forma parte de la responsabilidad
     - Legítimo
   * - Tarea
     - ``t42-results.md``, ``quality/experiments/t33-linux-results.json`` y ``t33-process-tree-termination.md`` (3)
     - Resultados de una tarea concreta: registro de evidencia
     - Legítimo
   * - Ejecución o *commit*
     - ``t33-windows-results-f3e041a.json``, ``t33-windows-results-candidate-1.json``, ``execution-alternatives-linux-run2.json``; ``tests/job_storage/fixtures/predecessor-queue-d40f2d1.sqlite3`` y sus archivos ``-shm`` y ``-wal`` (6)
     - Evidencia de una ejecución o de una procedencia concreta
     - Legítimo
   * - Evidencia de cierre de una instrucción
     - ``quality/experiments/closure-1-1-1-checks.json``, ``closure-1-1-1-clean-clone.json``, ``closure-1-2-0-checks.json``, ``closure-1-2-0-clean-clone.json`` (4)
     - Registro estructurado JSON de las siete verificaciones y del clon limpio de un cierre (1.2.1, §37)
     - Legítimo: evidencia estructurada, no informe narrativo (CM13)
   * - Versión de plataforma del dominio
     - ``knowledge-base/research/libvlcsharp-android-17.md``, ``vlc-android-android-17.md``, ``quality/experiments/android-17-absence-searches.md`` y ``.txt``, ``tools/research/android_17_absence_searches.sh`` (5)
     - El número identifica la plataforma investigada (Android 17), no una ejecución
     - Legítimo
   * - Migración
     - ``ehangor/job_storage/migrations/0001_…`` a ``0004_…`` (4)
     - El mecanismo de migraciones exige el orden
     - Legítimo y obligatorio
   * - Versión de instrucción
     - ``succession/report-1-1-0.md``, ``succession/report-1-2-0.md`` (2)
     - Informes narrativos de la ejecución de la 1.1.0 y de la 1.2.0
     - **Retirados** de la estructura activa en la 1.2.1 (§34 y §38; commit ``378fb75`` de la responsabilidad de registros); Git conserva su historia y la identidad de cada ejecución está en el registro de ejecuciones (``project-management/execution-register.md``). ``report-1-2-0.md`` se había creado en la 1.2.0 pese a la regla del §5. Tras su retirada el censo es de 110 rutas
   * - Sufijo temporal
     - ``succession/final-report.md``
     - Registro histórico de la ejecución de la 1.0.0; «final» se refiere a la transición, no a una versión
     - Ambiguo: no dice de qué ejecución es. Disposición ``DEFER`` (§5)
   * - Versión de instrucción en un documento vigente
     - Ninguna desde que ``succession/compliance-1-0-0.md`` pasó a ``compliance-matrix.md``
     - —
     - Era una infracción; corregida

**Falsos positivos descartados:** ``uc-31-retrieve-new-content.md`` («new» es contenido del dominio), ``adr-0030-final-file-ownership-claims.md`` («final» es contenido de la decisión; cuenta como ADR), ``playlist_output_template.py`` y su prueba («temp» forma parte de *template*), los módulos con ``run`` como verbo (``run_command.py``, ``run_queue.py``, ``run_checks.py`` y sus pruebas) y ``validation_campaign.ps1`` (el dígito es de la extensión). No hay nombres con fechas ni con identificadores de sesión.

Recuento por clase: 38 ADR + 41 UC + 4 ordinales + 4 iteraciones + 3 tareas + 6 ejecuciones o *commits* + 4 evidencias de cierre + 5 versiones de plataforma + 4 migraciones + 2 informes por versión de instrucción + 1 sufijo temporal = 112.

.. _standards-configuration-management-4-documentos-canonicos-54:

4. Documentos canónicos (§54)
-----------------------------

Un documento canónico es la autoridad vigente de una responsabilidad. Conserva su nombre mientras conserve su responsabilidad, y sus revisiones son commits del mismo archivo. Ejemplos actuales: ``business-requirements.md``, ``functional-requirements.md``, ``domain-model.md``, ``traceability.md``, ``verification-model.md``, ``continuity-plan.md``, ``compliance-matrix.md``, ``applicability-matrix.md``.

**Prohibido:** crear sucesiones por instrucción (``functional-requirements-1-1-1.md``), por fecha o con sufijos temporales. Si una instrucción cambia un documento canónico, lo cambia en su sitio y deja constancia en su estado o en su historial.

.. _standards-configuration-management-5-registros-historicos-55-y-56:

5. Registros históricos (§55 y §56)
-----------------------------------

Un registro histórico documenta un hecho cerrado: un resultado experimental, la ejecución de una instrucción, un cierre, una evidencia de verificación o una publicación. Puede llevar en su nombre la ejecución, la versión, la fecha o el hito que lo identifica. **No es autoridad del estado vigente** y no se borra porque su nombre contenga una versión. Declara su naturaleza en su cabecera y remite a las autoridades vigentes.

Discriminador: **¿el documento sobrevive a la ejecución que lo produjo?** Si sí, es canónico y no lleva la ejecución en su nombre; si no, es un registro histórico.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Documento
     - Responsabilidad
     - Autoridad
     - Naturaleza
     - Contenido duplicado
     - Referencias entrantes
     - Condición de mantenimiento
   * - ``compliance-matrix.md`` (antes ``succession/compliance-1-0-0.md``)
     - Cumplimiento de todas las instrucciones por obligación
     - Única del cumplimiento
     - Canónica
     - Ninguno: la vista por ámbitos se genera
     - Plan de continuidad, informes históricos, trazabilidad
     - Se actualiza en cada instrucción; el verificador la comprueba
   * - Informes por instrucción (``succession/report-1-1-0.md``, ``succession/report-1-2-0.md``)
     - Ejecuciones de la 1.1.0 y de la 1.2.0
     - Ninguna vigente
     - Retirados en la 1.2.1 (§34 y §38)
     - Sus resultados vigentes se preservaron en la matriz, el registro de ejecuciones y la evidencia antes de retirarlos
     - Redirigidas al registro de ejecuciones
     - **Regla:** una ejecución no produce un documento narrativo propio; se registra en el registro de ejecuciones, y solo la evidencia estructurada lleva la ejecución en el nombre (CM13)
   * - ``succession/final-report.md``
     - Ejecución de la 1.0.0
     - Ninguna vigente
     - Histórica
     - Ídem
     - Índice de sucesión, plan de continuidad
     - Ídem. Su nombre no dice de qué ejecución es; renombrarlo a un nombre con la ejecución exige actualizar sus referencias y queda para la reorganización (:doc:`disposición </engineering/document-disposition>`)

Informes operativos versionados frente a registros legítimos (1.2.1, §34, §37 y §41)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La instrucción 1.2.1 prohíbe que siga creciendo la familia ``report-1-1-0.md``, ``report-1-2-0.md``… y cualquier equivalente en RST o con fechas o identificadores de sesión. La prohibición **no es** una prohibición de números, fechas o versiones en los nombres: el censo del §3 muestra 109 rutas cuyo número es identidad legítima (las 112 menos los dos informes por versión de instrucción y ``final-report.md``, que no lleva número). El criterio verificable distingue por **naturaleza del archivo** y por **qué identifica el número**:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Pregunta
     - Informe operativo versionado (prohibido)
     - Registro histórico legítimo
   * - ¿Qué formato tiene?
     - Narrativo: ``.md`` o ``.rst`` de la raíz documental
     - Estructurado: JSON de verificaciones, resultados experimentales, manifiestos, registros de integración o de pruebas (``.json``, ``.txt``, ``.csv``, bases de datos de prueba)
   * - ¿Qué identifica su nombre?
     - La versión de una instrucción operativa (``n-n-n``), una fecha o una sesión
     - Un acontecimiento concreto: una tarea (``t33-``), un *commit* (``-f3e041a``), una ejecución (``-run2``), un cierre (``closure-1-2-0-checks.json``), un identificador de catálogo (``adr-0020-``) o un dato del dominio (``android-17``)
   * - ¿Qué responsabilidad tiene?
     - Contar la ejecución de una instrucción: resultados, cumplimiento, pendientes
     - Respaldar un resultado concreto que otra autoridad cita
   * - ¿Dónde se registra la ejecución en su lugar?
     - —
     - En la matriz de cumplimiento, en el registro de ejecuciones y en la evidencia estructurada; la respuesta al Responsable no se versiona (1.2.1, §35)

**Regla CM13** (condición del §10): ningún documento narrativo (``.md``, ``.rst``, ``.txt``, ``.html``) de la raíz documental combina en su nombre un **término de informe** (``report``, ``informe``, ``compliance``, ``cumplimiento``, ``closure``, ``cierre``, ``summary``, ``resumen``, ``status``, ``execution``, ``instruction`` y equivalentes) con una **versión o fecha** (``1-2-1``, ``1.2.1``, ``1_2_1``, ``2026-11-28``, ``v3``). La combinación es el criterio: un número sin término de informe (``adr-0020-``, ``t42-results.md``, ``android-17``) y un término sin versión (``final-report.md``, ``execution-register.md``) no la cumplen. Tras la retirada de los dos informes no queda ninguna excepción. Un nombre equivalente sin esa combinación (un identificador de sesión arbitrario, ``report-121.md``) se juzga por revisión semántica con la pregunta de responsabilidad de la tabla.

**Instrumento de CM13:** ``tools/documentation/check_report_identity.py``, implementado en la 1.2.1 por la responsabilidad de registros (``b1d7817``) y **ejecutado en el gate** ``docs`` **de las siete verificaciones** desde ``e6243d9`` (integrado en ``f9c385b``); orden manual: ``uv run python -m tools.documentation.check_report_identity --root doc``. Contrato: población, los documentos narrativos (``.md``, ``.rst``, ``.txt``, ``.html``) bajo la raíz documental (hasta la 1.4.0 se excluía ``knowledge-base/references/``; desde ADR-0040 el material de terceros está fuera de la raíz); la evidencia estructurada (``.json``, ``.csv``, ``.sqlite3``…) queda fuera por construcción; códigos 0 sin informes por versión, 1 con cada ruta, término y versión, 2 sin raíz o sin documentos narrativos; una excepción justificada se admite con ``--allow RUTA`` y se informa aparte. Medición en ``982765d``: 179 documentos narrativos, 0 informes por versión, código 0. En ``267451a``, antes de retirar los dos informes (``378fb75``), daba 2 informes y código 1. Sobre toda la historia, además, ``succession/compliance-1-0-0.md``, ya corregido.

**Límites del instrumento** (comprobados con su función ``classify`` en ``982765d``), que cubre la revisión semántica de CM13: (1) un término que no está en su lista no se reconoce: ``resultados-1-2-1.md`` no se detecta (tampoco ``results``, para no afectar a ``t42-results.md``); (2) una versión compacta sin separadores no se reconoce: ``closure-121.md``; (3) un año solo no es una fecha: ``status-2026.md``; (4) un identificador de sesión arbitrario no se reconoce: ``summary-session-01abc.md``. Sí detecta ``report-1-2-1.rst``, ``informe-v1.2.1.md``, ``qualification-closure-1-2-1.md`` y ``report-2026-11-28.md``. Ampliar la lista de términos o de formas es decisión de quien mantiene el mecanismo, con pruebas que no rompan los nombres legítimos del §3.

**En la 1.1.1 no se crean** ``compliance-1-1-1.md`` ni ``report-1-1-1.md``. El cierre de esta instrucción se registra en la matriz de cumplimiento (obligaciones ``I111-…``) y en la evidencia de cierre (:ref:`política de evidencia <quality-verification-model-9-politica-de-evidencia>`); su informe es la respuesta final de la ejecución, que no se versiona como autoridad.

.. _standards-configuration-management-6-criterios-de-gestion-de-configuracion-57:

6. Criterios de gestión de configuración (§57)
----------------------------------------------

Git es el mecanismo de control de revisiones. **No sustituye** la gestión de la aprobación, la gestión de cambios, la autoridad funcional, el control de vigencia ni la cualificación semántica (instrucción 1.2.0, §63): un commit publicado prueba que un contenido existió en una fecha, no que se aprobó, que está vigente ni que es correcto.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Criterio
   * - Identificación
     - Elemento de configuración: todo documento canónico, código, prueba, manifiesto y dato versionado. Se identifica por su ruta estable; los requisitos y decisiones, además, por su identificador
   * - Revisión
     - Cada cambio es un commit con mensaje que explica el porqué; un cambio por responsabilidad (§62 de la instrucción; :ref:`estrategia documental <engineering-documentation-strategy-16-separacion-de-cambios-111-62>`)
   * - Estado
     - Lo declara el propio artefacto (cabecera del documento o columna del catálogo) con un vocabulario fijo; el estado no se infiere del historial
   * - Autoridad
     - Una sola por responsabilidad; las vistas derivadas se generan y el verificador rechaza la copia manual
   * - Aprobación
     - Decisión del Responsable registrada en el artefacto o en el registro de decisiones (``D-n``); BABOK 5.5
   * - Vigencia
     - Un elemento está vigente si su estado lo declara aprobado o vigente y ningún sucesor lo sustituye; mientras es una propuesta, orienta pero no obliga. La vigencia la declara el artefacto, no la fecha del último commit ni la rama en que está
   * - Cambio
     - Toda modificación de un elemento aprobado se origina en una solicitud de cambio (``S-n``) con análisis de impacto; BABOK 5.4
   * - Sustitución
     - El sucesor se nombra en el sustituido, con fecha, motivo y forma de medir que la sustitución se completó; **el sucesor no se crea «al lado» con otra versión en el nombre**: si la responsabilidad es la misma, se cambia el mismo archivo
   * - Retirada
     - El elemento conserva su identificador y pasa a un estado de retirado con su motivo (como las reglas de «4. Reglas retiradas»); un identificador retirado no se reutiliza
   * - Línea base
     - Un commit **más** la aprobación registrada de los elementos que la componen (PMBOK 8: versión aprobada que solo cambia por control de cambios formal). En Git, la línea base estable es ``main``; la promoción a ``main`` sigue criterios explícitos (:ref:`estándar de Git, §4 <standards-git-branches-commits-and-hooks-4-promocion-de-develop-a-main>`). Las líneas base del proyecto están en el :ref:`gobierno, §6 <project-management-governance-6-lineas-base>`
   * - Historial
     - Git para el detalle; el estado y la cabecera para lo que un lector necesita sin abrir el historial
   * - Auditoría
     - Verificadores ejecutables (modelo de requisitos, construcción documental, clon limpio) y la matriz de cumplimiento
   * - Trazabilidad
     - Relaciones declaradas y verificadas (:doc:`relaciones semánticas </knowledge-base/traceability/semantic-relations>`)

.. _standards-configuration-management-7-metadatos-58:

7. Metadatos (§58)
------------------

ehangor ya escribe sus metadatos como una lista al principio de cada documento (``- **Responsabilidad:**``, ``- **Estado:**``, ``- **Fuentes:**``…). **Se conserva esa forma** mientras el formato sea Markdown; en reStructuredText se escribirá como lista de campos de docutils tras el título, que docutils convierte en metadatos del documento sin dependencias nuevas (:ref:`representación RST, §4 <standards-rst-representation-4-metadatos>`). No se impone YAML: ni la construcción ni el verificador lo leen hoy, y añadirlo crearía un segundo lugar para el mismo dato. Ningún documento propio empieza hoy con un bloque YAML (0 de 163; recuento de la primera línea de los ``.md`` propios de ``docs/source/`` fuera de ``references/``, 2026-11-27).

**Metadatos por familia documental** (instrucción 1.2.0, §65). Cada familia lleva los que su responsabilidad necesita y en la forma que ya usa; ninguno se rellena con un valor ficticio para completar la tabla:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Metadato (§65)
     - Documento canónico
     - Estándar
     - ADR
     - Especificación de UC
     - Índice
     - Registro histórico
     - Evidencia
     - Fila de catálogo
     - Material de terceros
   * - Identidad
     - Ruta; etiqueta en RST
     - Ruta
     - ``ADR-NNNN`` en el nombre y el título
     - ``UC-NN`` en el nombre y el título
     - Ruta del área
     - Ruta con la ejecución
     - Ruta con la tarea o ejecución
     - Identificador
     - Ruta bajo ``references/``
   * - Título
     - ``# Título``
     - ``# Título``
     - ``# ADR-NNNN: título``
     - ``# UC-NN: objetivo``
     - ``# Área``
     - ``# Título``
     - ``# Título``
     - Nombre
     - El original
   * - Responsabilidad
     - Obligatoria
     - Obligatoria
     - Contexto y decisión
     - Objetivo
     - Párrafo inicial
     - Obligatoria: qué ejecución registra
     - Qué demuestra
     - Descripción
     - No
   * - Autoridad
     - Si comparte área con otros
     - Autoridad del §9
     - Estado «Aceptada» y quién la acepta
     - Estado con quién lo aceptó
     - No
     - Las autoridades vigentes a las que remite
     - No
     - El catálogo
     - No (la tiene su autor)
   * - Estado
     - Obligatorio
     - Obligatorio
     - Obligatorio
     - Obligatorio
     - No
     - «Registro histórico» y su fecha
     - Fecha y ejecución
     - Columna de estado
     - No
   * - Procedencia
     - ``Fuentes`` si deriva de fuentes; instrucción que lo cambió en el estado
     - ``Fuentes``
     - Fecha
     - Fecha y decisión en el estado
     - No
     - Instrucción y commit
     - Orden, entorno, versiones y commit
     - Origen
     - Inventario de referencias
   * - Relaciones
     - Si las tiene
     - §9 del estándar
     - Notas que lo ajustan o sustituyen
     - BReq, proceso, capacidad, reglas
     - ``toctree``
     - No
     - Lo que respalda
     - Columnas de relación
     - No
   * - Evidencia
     - Si declara hechos verificados
     - Mecanismos y evidencia del §9
     - Consecuencias
     - Verificación
     - No
     - La propia
     - —
     - Enlace
     - No
   * - Condiciones de cambio
     - Obligatorio si se genera o se verifica
     - Condiciones de revisión
     - Solo por un ADR nuevo que lo ajuste o sustituya
     - Solicitud ``S-n`` con impacto
     - No
     - «No se actualiza» salvo enlaces rotos por movimientos
     - «No se actualiza»
     - Solicitud ``S-n``
     - No se modifica
   * - Condiciones de retirada
     - Sucesor, fecha, motivo y medición (§6)
     - Ídem
     - Estado «Sustituida» con el sucesor
     - Estado retirado; el identificador no se reutiliza
     - Al vaciarse el área
     - No se retira por tener versión en el nombre
     - Cuando deja de respaldar un estado vigente, sigue como histórica
     - Estado retirado
     - Al retirar la referencia del inventario

**Situación medida** (2026-11-27, ``grep`` de la línea de cabecera en los 163 ``.md`` propios de ``docs/source/`` fuera de ``references/``, antes de crear esta sección de normativa): 49 tienen ``- **Responsabilidad:**``; los 114 restantes son 41 especificaciones de UC y 38 ADR (con su forma propia, en la tabla), 10 índices y 25 documentos con otra cabecera: 17 declaran ``Versión`` o ``Fecha`` (por ejemplo, el gobierno y el caso de desarrollo) y 8 no tienen lista de cabecera (planes de E1 y E2, guía de evaluación de E1, resultados de T42, campaña de Windows, inventario del predecesor, experimento de T33 y procedimiento de actualización de yt-dlp). Medición de la 1.2.1 (2026-11-28, misma orden sobre ``267451a``): 179 ``.md`` propios, 113 sin ``- **Responsabilidad:**`` y 0 con un bloque YAML inicial. Esos 25 **no se corrigen en bloque**: reciben ``Responsabilidad`` y ``Estado`` cuando se cambian por otra razón (condición CM8 del §10), para no crear metadatos sin revisar su contenido.

No se introduce un sistema nuevo de identificadores globales: las rutas y los identificadores de catálogo ya existentes bastan.

.. _standards-configuration-management-8-estandar-de-nombres-59:

8. Estándar de nombres (§59)
----------------------------

**Convención** (instrucción 1.2.0, §64): los documentos propios llevan nombres descriptivos **en inglés** y en *kebab-case*. Es una convención de ehangor, no una regla de ninguna fuente metodológica. **No hay una prohibición genérica de números**: un número es legítimo cuando forma parte de la identidad (N4 a N6) y es una infracción solo cuando sustituye a la responsabilidad (N3).

**Excepciones justificadas**, que no incumplen el estándar:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Ejemplos reales
     - Justificación
   * - Convenciones de herramientas
     - ``index.md`` (raíz de cada ``toctree``), ``conf.py``, ``README.md``, ``LICENSE``, ``.gitignore``
     - La herramienta o la plataforma fija el nombre
   * - Identificadores
     - ``adr-0020-…``, ``uc-03-…``
     - El número es la identidad del artefacto (N4)
   * - Registros históricos
     - ``succession/final-report.md``, ``t42-results.md``, ``t33-windows-results-f3e041a.json``
     - La ejecución forma parte de su responsabilidad (§5, N6)
   * - Material bibliográfico
     - ``reference-material/`` (incluido su ``README.md``; en ``knowledge-base/references/`` hasta la 1.4.0, ADR-0040)
     - Material de terceros: conserva sus nombres
   * - Configuración
     - ``pyproject.toml``, ``uv.lock``, ``document-disposition.csv``
     - Formato estructurado cuyo nombre fija la herramienta o su consumidor
   * - Código
     - ``tools/requirements/check_requirements_model.py``, módulos de ``ehangor/``, migraciones ``0001_…``
     - Las convenciones del lenguaje (PEP 8: ``snake_case``) y del mecanismo de migraciones (:doc:`ADR-0011 </architecture/decisions/adr-0011-code-conventions>`)

**Situación medida:** de los 163 ``.md`` propios de ``docs/source/`` fuera de ``references/``, 0 incumplen la expresión de N1 (``git ls-files`` y la expresión de N1 sobre el nombre base, 2026-11-27, antes de crear esta sección). Repetida el 2026-11-28 sobre ``267451a``: 0 de 179.

Reglas comprobables, para documentos propios de la raíz documental ``doc/`` (desde la 1.3.0):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Regla
     - Comprobación
     - Excepciones justificadas
   * - N1. *kebab-case* en minúsculas ASCII, extensión del formato
     - Expresión ``^[a-z0-9]+(-[a-z0-9]+)*\.(md|rst)$`` sobre el nombre
     - ``index``; ``conf.py``; material de terceros, que conserva sus nombres
   * - N2. Idioma de los nombres: inglés
     - Revisión (no automatizable con fiabilidad)
     - Nombres propios
   * - N3. El nombre describe la responsabilidad, no la etapa ni la ejecución
     - Los sufijos ``final``, ``new``, ``updated``, ``latest``, ``old``, ``copy``, ``v<n>``, ``draft`` y las versiones ``n-n-n`` solo se admiten en registros históricos
     - Registros históricos (§5)
   * - N4. Identificadores de producto de trabajo como prefijo con ancho fijo
     - ``adr-NNNN-``, ``uc-NN-``; el número coincide con el identificador del contenido
     - —
   * - N5. Sin ordinales de lectura en los nombres: el orden de lectura lo da el ``toctree`` (1.4.3, §133 y §137)
     - Revisión al crear o renombrar: ningún nombre base empieza por un número que solo fije el orden de lectura. Hasta la 1.4.3, «ordinal de lectura solo en series cerradas con orden propio» admitía ``NN-`` en ``architecture/``
     - Números que son identidad (N4) o que distinguen una ejecución (N6)
   * - N6. Registros de evidencia con su ejecución
     - Prefijo de tarea (``tNN-``) y sufijo de ejecución o *commit*
     - —
   * - N7. Un nombre no se reutiliza para otra responsabilidad
     - Al renombrar, comprobar que el nombre antiguo no existe en otra parte
     - —
   * - N8. Sustitución sin nombre paralelo
     - Al sustituir con la misma responsabilidad, se cambia el archivo; con responsabilidad distinta, nombre nuevo y referencia en el antiguo
     - —
   * - N9. Referencias por etiqueta, no por posición
     - En RST, ``:ref:`` a etiquetas explícitas; en Markdown, anclas comprobadas por el verificador
     - —

**Una infracción** es un nombre que incumple N1, N3 o N4 sin pertenecer a una excepción. **Una diferencia semántica legítima** es un número o una fecha que forma parte de la identidad (N4, N5, N6, migraciones, registros históricos). Por eso un comprobador que solo buscara dígitos en los nombres sería incorrecto: marcaría las 38 ADR, las 41 especificaciones de UC y las 4 migraciones. Un comprobador futuro aplicaría N1, N3 y N4 con la lista de clases del §3; queda diferido hasta la reorganización. La clase de verificación de cada regla está en el §10.

**Criterio terminológico de la documentación propia (CM14; instrucciones 1.1.0, §3, y 1.3.0, §4 y §108).** (1) El texto explicativo se escribe en español técnico. (2) Los identificadores técnicos (símbolos, rutas, archivos, órdenes, opciones y valores de vocabularios controlados como ``SATISFIED`` o ``MOVE``) van en inglés y como literal, sin traducirlos. (3) Un término metodológico o técnico de una fuente citada (BABOK, PMBOK, UML, RUP, Sphinx) se usa en su forma establecida en español si existe («línea base» para *baseline*) y, si no, en inglés y en cursiva; nunca con una traducción que cambie el significado (*stakeholder* no es «actor»). (4) Una palabra por concepto: los términos del diseño y del dominio salen del :doc:`vocabulario </architecture/design-vocabulary>`; un concepto nuevo se añade allí antes de usarse y no se introducen sinónimos por estilo. (5) No se usan como sinónimos en el mismo texto un término inglés y su traducción, salvo en la primera mención, que puede dar la equivalencia entre paréntesis. Se exceptúan las citas literales, los registros históricos y el material de terceros.

.. _standards-configuration-management-9-contrato-del-estandar-120-58:

9. Contrato del estándar (1.2.0, §58)
-------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Contenido
   * - Propósito
     - Que cada producto de trabajo tenga una identidad estable fijada por su responsabilidad, un estado declarado, metadatos adecuados a su familia y un nombre comprobable, y que ninguna instrucción operativa produzca copias de una autoridad vigente
   * - Necesidad (§57)
     - Las instrucciones 1.0.0 a 1.1.1 generaron nombres con la versión de la instrucción (``succession/compliance-1-0-0.md``, corregido) y registros con nombres ambiguos (``succession/final-report.md``, §3); sin criterio escrito, cada instrucción decidiría de nuevo qué es una autoridad y qué es un registro
   * - Alcance
     - Documentos propios de ``doc/`` (raíz desde la instrucción 1.3.0), registros de evidencia de ``quality/experiments/`` y elementos de configuración del §6. No gobierna el material de terceros más allá de su excepción, ni los nombres de código (los gobiernan ADR-0011 y PEP 8)
   * - Autoridad
     - Lo aprueba el Responsable. Lo aplica quien crea, cambia, mueve o retira un producto de trabajo
   * - Fundamentos
     - **Fuentes primarias leídas en la 1.2.1:** PMBOK 8, glosario, línea base como versión aprobada que solo cambia por control de cambios formal (``pmbok8.txt``, línea 18646) → §6 y CM11; plan de gestión de configuración: identificar los artefactos bajo control y registrar e informar sus cambios (líneas 10464 a 10469) → §6; actividades de configuración: identificar elementos, registrar e informar su estado, verificarlos y auditarlos (líneas 12202 a 12204) → §6, CM4 y verificadores. BABOK v3, 3.3 (quién decide, revisa, aprueba y cómo se registra; ``babok.txt``, líneas 1962 a 1981) → CM5; 5.2 *Maintain Requirements* (línea 4142) → CM7; 5.4 *Assess Requirements Changes* (línea 4504) → CM6; 5.5 *Approve Requirements* (líneas 4700 a 4712) → CM5. **Ejemplos de referencia:** ``kaupamex-docs`` declara estados sin vocabulario controlado (``Aprobado`` y ``aprobado``, ``Vigente`` y ``vigente`` en ``source/normativa/``, ``8fa9ef9``) → razón de CM4; Sphinx conserva un registro de cambios único en lugar de documentos por versión (:ref:`análisis de Sphinx, §6 <knowledge-base-research-sphinx-analysis-6-registro-de-cambios-changesrst-frente-a-docchanges-42>`) → CM13. **Convenciones propias de ehangor**, sin fuente que las prescriba: N1 a N9, CM1, CM8, CM9, CM12 y CM13 (PMBOK 8 no contiene reglas de nombres de archivos: :ref:`integración de marcos, §13 <knowledge-base-methodology-framework-integration-13-pmbok-8-configuracion-cambios-conocimiento-y-cierre-111-27>`). RUP: no disponible en el entorno; no se cita
   * - Elementos sujetos
     - Nombres de archivo y directorio documentales, cabeceras de metadatos, estados, sustituciones y retiradas, movimientos y renombrados, registros históricos
   * - Excepciones
     - Las del §8 y los registros históricos del §5
   * - Relaciones
     - :doc:`Normativa </standards/index>` (contrato y clases de verificación); :doc:`estándar de Git </standards/git-branches-commits-and-hooks>` (commits, líneas base, etiquetas); :doc:`representación RST </standards/rst-representation>` (metadatos y etiquetas en RST); :doc:`gobierno </project-management/governance>` (control de cambios y líneas base del proyecto); :doc:`modelo de productos de trabajo </knowledge-base/methodology/work-product-model>` (qué productos existen); :ref:`política de evidencia <quality-verification-model-9-politica-de-evidencia>`
   * - Procedimiento de aplicación
     - Antes de crear un documento, los siete pasos de preservación de autoridades (instrucción 1.2.0, §115): responsabilidad, autoridad existente, ampliación posible, duplicaciones, ciclo de vida, relaciones, justificación. Para mover o renombrar, los siete pasos del renombrado de la matriz de cumplimiento (:doc:`disposición documental </engineering/document-disposition>`) con ``git mv`` en un commit propio
   * - Mecanismos de verificación
     - Los del §10
   * - Evidencia
     - Historial de Git (renombrados detectados como tales), salida del verificador del modelo de requisitos, construcción con ``-W``, y los recuentos con su orden citados en este documento
   * - Condiciones de revisión
     - Al migrar a ``doc/`` y a RST; al crear una familia documental nueva; cuando un comprobador de nombres se implemente; cuando aparezca un informe por instrucción que el instrumento de CM13 no detecte (límites del §5); cuando reaparezca un commit que mezcle traslado y contenido (CM9); cuando una condición de revisión semántica se incumpla dos veces

.. _standards-configuration-management-10-condiciones-y-verificacion-120-59:

10. Condiciones y verificación (1.2.0, §59)
-------------------------------------------

Las reglas de nombres N1 a N9 del §8 y las condiciones de identidad y configuración (CM), con los atributos de la :ref:`normativa, §8 <standards-index-8-condiciones-normativas-121-53>`. Aplicabilidad por omisión: el alcance del §9. Estado de condición según la :ref:`normativa, §7 <standards-index-7-estados-de-normativa-121-51>`.

**Definición:**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Condición
     - Fuente
     - Aplica a
     - Obligatoriedad
     - Excepciones
     - Estado
   * - CM1
     - La identidad la fija la responsabilidad: ningún documento canónico lleva en su nombre una versión de instrucción, una fecha o un sufijo temporal
     - Instrucción 1.2.0, §60 y §64; 1.3.0, §50 y §51 (identidad persistente; sin versiones de instrucción como identidad); convención propia
     - Nombres de documentos canónicos
     - Obligatoria
     - Registros históricos, evidencia e identificadores del §3
     - Revisada
   * - CM2
     - Una sola autoridad por responsabilidad; las vistas derivadas se generan
     - Instrucción 1.1.1, §57; BABOK 5.2 (reutilizar sin copiar)
     - Secciones generadas y vistas derivadas (matrices, catálogo de FR, disposición, inventarios)
     - Obligatoria
     - Ninguna
     - Revisada
   * - CM3
     - Una autoridad sin sección generada no se duplica en otro documento
     - Instrucción 1.2.0, §115; convención propia
     - Documentos propios
     - Obligatoria
     - Citas breves que remiten a la autoridad
     - Revisada
   * - CM4
     - El estado lo declara el artefacto con un vocabulario fijo
     - PMBOK 8 (registrar e informar el estado de los elementos); convención propia del vocabulario
     - Documentos, filas de catálogo y matrices
     - Obligatoria
     - Índices (sin estado, §7)
     - Revisada
   * - CM5
     - Aprobar, aceptar o retirar es una decisión del Responsable
     - BABOK 3.3 y 5.5; :ref:`gobierno, §2 <project-management-governance-2-roles-y-autoridades>`
     - Artefactos con estado de aprobación
     - Obligatoria
     - Ninguna
     - Revisada
   * - CM6
     - Un cambio en un elemento aprobado se origina en una solicitud con impacto
     - BABOK 5.4; PMBOK 8 (control de cambios)
     - Elementos aprobados
     - Condicional: solo elementos aprobados
     - Correcciones de enlaces rotos por movimientos
     - Revisada
   * - CM7
     - Un identificador retirado no se reutiliza
     - BABOK 5.2; 1.3.0, §50 (identidad persistente); convención propia
     - Identificadores de catálogo
     - Obligatoria
     - Ninguna
     - Revisada. Su parte de unicidad la evalúa RQ1
   * - CM8
     - Un documento propio que se cambia en su contenido declara ``Responsabilidad`` y ``Estado`` según su familia (§7)
     - Convención propia (1.2.0, §65)
     - Documentos propios modificados
     - Condicional: al cambiar su contenido
     - Familias con forma propia (§7)
     - Revisada
   * - CM9
     - Un movimiento o renombrado va en un commit propio, sin cambios de contenido
     - Convención propia; 1.3.0, §76 y §114 (traslado separado de la conversión y de la corrección semántica)
     - Commits con renombrados
     - Obligatoria
     - Ninguna
     - Revisada
   * - CM10
     - Un registro histórico declara su naturaleza y remite a las autoridades vigentes
     - Instrucción 1.1.1, §55 y §56; 1.3.0, §50 (registro de ejecuciones como autoridad persistente)
     - Registros históricos
     - Obligatoria
     - Material anterior al estándar, que se corrige al tocarse
     - Revisada
   * - CM11
     - Una línea base es un commit más la aprobación registrada
     - PMBOK 8, glosario (línea 18646); 1.3.0, §50 y §51 (Git y autoridades de configuración; un commit publicado no es una aprobación)
     - Líneas base
     - Obligatoria
     - Ninguna
     - Revisada
   * - CM12
     - No se imponen metadatos YAML ni identificadores globales nuevos
     - Convención propia (1.2.0, §65)
     - Documentos propios
     - Obligatoria
     - Material de terceros (``reference-material/`` usa YAML)
     - Revisada
   * - CM13
     - Una ejecución no produce un documento narrativo propio: ningún documento narrativo combina en su nombre un término de informe con una versión, una fecha o una sesión (§5)
     - Instrucción 1.2.1, §34, §37 y §41; 1.3.0, §50
     - Documentos ``.md``, ``.rst``, ``.txt`` y ``.html`` de la raíz documental
     - Obligatoria
     - Ninguna tras la retirada de los informes de la 1.1.0 y la 1.2.0; la evidencia estructurada no está sujeta
     - Revisada
   * - CM14
     - Texto explicativo en español técnico; identificadores en inglés como literal; términos metodológicos en su forma establecida, sin traducciones que alteren el significado; una palabra por concepto según el vocabulario
     - Instrucción 1.1.0, §3; 1.3.0, §4 y §108; vocabulario de diseño (principio #8)
     - Documentos propios
     - Obligatoria
     - Citas literales, registros históricos y material de terceros
     - Propuesta
   * - N1
     - *kebab-case* en minúsculas ASCII
     - Convención propia (1.2.0, §64)
     - Nombres de documentos propios
     - Obligatoria
     - ``index``; ``conf.py``; material de terceros
     - Revisada
   * - N2
     - Nombres en inglés
     - Convención propia
     - Ídem
     - Obligatoria
     - Nombres propios
     - Revisada
   * - N3
     - El nombre describe la responsabilidad, no la etapa ni la ejecución
     - Convención propia
     - Ídem
     - Obligatoria
     - Registros históricos (§5)
     - Revisada. Su lista de sufijos la aplica CM1
   * - N4
     - Prefijo de identificador con ancho fijo que coincide con el del contenido
     - Convención propia
     - ADR y UC
     - Obligatoria
     - Ninguna
     - Revisada
   * - N5
     - Sin ordinales de lectura (antes: ordinal solo en series cerradas)
     - Instrucción 1.4.3, §133 y §137
     - Nombres de documentos propios, diagramas y directorios
     - Obligatoria
     - Ninguna
     - Revisada
   * - N6
     - Registros de evidencia con su ejecución
     - Convención propia
     - ``quality/experiments/``
     - Obligatoria
     - Ninguna
     - Revisada
   * - N7
     - Un nombre no se reutiliza para otra responsabilidad
     - Convención propia
     - Renombrados
     - Obligatoria
     - ``index.md``, ``__init__.py``, ``conftest.py`` (los fija la herramienta)
     - Revisada
   * - N8
     - Sustitución sin nombre paralelo
     - Convención propia
     - Sustituciones
     - Obligatoria
     - Ninguna
     - Revisada
   * - N9
     - Referencias por etiqueta, no por posición
     - 1.3.0, §50 (etiquetas y referencias estables); convención propia en su forma
     - Enlaces internos
     - Obligatoria
     - En Markdown, anclas de encabezado comprobadas
     - Revisada

**Verificación** (mediciones del 2026-11-28 sobre ``267451a``):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Criterio de cumplimiento
     - Método
     - Instrumento
     - Evidencia
   * - CM1
     - Ningún nombre fuera de los registros históricos, la evidencia y los identificadores del §3 contiene ``n-n-n``, una fecha o los sufijos de N3
     - Automática (candidata)
     - Expresión sobre ``git ls-files`` con las clases del §3
     - 0 documentos canónicos de 112 rutas con números o sufijos (§3)
   * - CM2
     - Las vistas generadas coinciden con su fuente
     - Automática integrada (V2 y V3 en el gate ``requirements``; D1 en el gate ``docs``); automática bajo demanda (I1)
     - ``check_requirements_model.py``, ``check_compliance.py``, ``document_disposition.py``; ``reference_inventory.py``
     - En ``982765d``: V2, V3 y D1 con 0 (D1: población 252, filas 252). En ``267451a`` D1 terminaba con 1 (``missing row: project-management/agent-coordination.md``) sin que lo detectara ninguna verificación; lo resolvió el control C1 (:ref:`normativa, §10 <standards-index-10-condiciones-automatizables-121-54>`)
   * - CM3
     - Ningún documento repite el contenido normativo de otro; remite a él
     - Revisión semántica
     - Procedimiento del §9 al crear o ampliar un documento
     - Revisión de la 1.2.1: duplicaciones VE3–G15 y VE7–EM4 entre estándares, corregidas
   * - CM4
     - El documento o la fila tiene su estado de un vocabulario fijo
     - Automática integrada donde el verificador fija vocabularios; revisión semántica en el resto
     - V2 (diseño, plataformas, planificación, flujos), V3 (cumplimiento)
     - V2 y V3: 0
   * - CM5
     - La decisión consta en el artefacto o en el registro de decisiones
     - Aprobación
     - :ref:`Registro de decisiones <project-management-governance-8-registro-de-decisiones>`
     - Ningún estándar aprobado; ninguna aprobación declarada en esta revisión
   * - CM6
     - Existe la solicitud ``S-n`` con su análisis
     - Revisión semántica
     - :doc:`Trazabilidad </requirements/traceability>` (solicitudes)
     - No medida en esta revisión
   * - CM7
     - Un identificador retirado no aparece definido de nuevo
     - Revisión semántica
     - Revisión al definir un identificador; la unicidad, RQ1
     - No medida
   * - CM8
     - Cabecera presente en los documentos tocados, con la forma de su familia
     - Automática (candidata) para la presencia; revisión semántica para el contenido
     - ``grep`` de la cabecera en los archivos del diff
     - 113 de 179 sin ``Responsabilidad``, casi todos legítimos por su familia; un control exigiría clasificar familias
   * - CM9
     - ``git show -M --name-status`` de un commit con renombrados solo muestra ``R100``
     - Automática (candidata)
     - La orden indicada
     - 0 de 5 commits con renombrados desde que rige la regla; 3 anteriores mixtos (``89319a2``, ``b653aa9``, ``7923bc4``)
   * - CM10
     - Su estado dice «registro histórico» y enlaza la autoridad
     - Revisión semántica
     - Revisión al crearlo
     - No medida
   * - CM11
     - Existe la decisión del Responsable que la aprueba
     - Aprobación
     - Gobierno y :ref:`estándar de Git, §4 <standards-git-branches-commits-and-hooks-4-promocion-de-develop-a-main>`
     - Ninguna línea base nueva
   * - CM12
     - Ningún documento propio empieza con ``---``; no aparece un esquema de identificadores sin decisión
     - Automática (candidata) para YAML; revisión semántica para identificadores
     - ``head -1`` de los documentos propios
     - 0 de 179
   * - CM13
     - ``check_report_identity`` termina con 0; los nombres equivalentes que el instrumento no reconoce (límites del §5) se juzgan por su responsabilidad
     - Automática integrada; revisión semántica para los límites
     - ``tools/documentation/check_report_identity.py`` en el gate ``docs``; revisión
     - 0 en ``982765d``; 1 en ``267451a`` (los 2 informes, retirados en ``378fb75``). Incumplimiento previo: ``report-1-2-0.md`` (1.2.0)
   * - CM14
     - Una muestra por área revisada con las cinco reglas no tiene identificadores traducidos, sinónimos fuera del vocabulario ni traducciones que cambien el significado; cada hallazgo con documento, término y corrección
     - Revisión semántica
     - Revisión documental registrada
     - No medida
   * - N1
     - Expresión del §8
     - Automática (candidata)
     - La expresión sobre ``git ls-files``
     - 0 de 179
   * - N2
     - Las palabras del nombre base son inglesas
     - Revisión semántica
     - Revisión al crear o renombrar
     - No medida
   * - N3
     - El nombre describe la responsabilidad
     - Revisión semántica
     - Revisión al crear o renombrar
     - Falsos positivos del §3 revisados
   * - N4
     - El número del nombre coincide con el del título; un número no se repite
     - Automática integrada para la unicidad de los UC; automática (candidata) para la correspondencia
     - V2 toma el número del UC del nombre y rechaza duplicados; comparación nombre–título
     - V2: 0; correspondencia: 0 de 38 ADR y 0 de 41 UC distintos
   * - N5
     - Ningún nombre lleva un número que solo fije el orden de lectura
     - Revisión semántica
     - Revisión al crear o renombrar; nombres base de ``git ls-files doc tools tests`` que empiezan por dígitos y guion
     - 0 tras la 1.4.3 (antes, 4 ordinales en ``architecture/``, serie ``00`` a ``03``, y 13 diagramas con su prefijo)
   * - N6
     - Un registro de evidencia que puede repetirse lleva en su nombre la tarea o la ejecución que lo distingue
     - Revisión semántica
     - Revisión al versionar evidencia
     - Clases «tarea», «ejecución» y «evidencia de cierre» del §3
   * - N7
     - El nombre antiguo no existe para otra responsabilidad
     - Automática (candidata)
     - ``git log --all --diff-filter=D --name-only`` contra los nombres actuales
     - 0 reutilizaciones
   * - N8
     - No coexisten dos archivos con la misma responsabilidad; el sustituido con otra responsabilidad nombra al sucesor
     - Revisión semántica
     - Revisión al sustituir
     - No medida
   * - N9
     - Enlaces, anclas y etiquetas resuelven
     - Automática integrada
     - ``tools/documentation/check_links.py`` en el gate ``docs`` (RST y ``README.md``; desde la 1.4.0 rechaza Markdown en la raíz); construcción con ``-W``
     - 0 enlaces rotos en ``982765d``

**Recuento:** 23 condiciones (21 de la 1.2.0, CM13 y CM14, esta de la 1.3.0), medido sobre el código integrado en ``982765d``. Por clase (una condición mixta cuenta en cada clase que la verifica): automática integrada 5 (CM2, CM4, CM13, N4, N9), automática bajo demanda 1 (CM2, por I1), automática candidata 7 (CM1, CM8, CM9, CM12, N1, N4, N7), revisión semántica 14 (CM3, CM4, CM6, CM7, CM8, CM10, CM12, CM13, CM14, N2, N3, N5, N6, N8), evidencia experimental 0, aprobación 2 (CM5, CM11), externa 0. Diferencias con la 1.2.0: CM13 nueva; CM14 nueva en la 1.3.0; CM7 deja la clase automática; N3 deja la candidata; CM2 añade bajo demanda.
