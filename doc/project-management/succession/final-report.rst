.. _project-management-succession-final-report:

==============================
Informe final de la transición
==============================

:Responsabilidad: informe cuantitativo (§94) y respuestas a las preguntas de la instrucción ehangor 1.0.0 (§95), con su evidencia.
:Estado: escrito el 2026-11-27 con la línea base candidata; el §4 registra la publicación de esa línea base y su verificación desde un clon limpio.
:Naturaleza: registro histórico de la ejecución de la instrucción 1.0.0. Sus cifras valen para su fecha; el cumplimiento vigente está en la :doc:`matriz de cumplimiento </project-management/compliance-matrix>` y el trabajo pendiente, en el :doc:`plan de continuidad </project-management/continuity-plan>`.

.. _project-management-succession-final-report-1-informe-cuantitativo:

1. Informe cuantitativo
-----------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Indicador
     - Predecesor (``d40f2d1``)
     - ehangor
     - Diferencia justificada
   * - Archivos versionados
     - 359
     - 397
     - −13 excluidos o sustituidos (binarios y licencia de ffmpeg, ``.gitattributes``, prueba de ``vendor/``); +51 nuevos (documentos de análisis, base de conocimiento, sucesión, configuración de Sphinx, índices, manifiesto, scripts y pruebas)
   * - Documentos (Markdown)
     - 164
     - 204
     - +40 documentos nuevos; ninguno eliminado (:doc:`matriz </project-management/succession/predecessor-inventory>`)
   * - Paquetes funcionales identificados
     - ``NOT_AVAILABLE``: la visión listaba 13 necesidades sin un modelo de capacidades
     - 18 capacidades
     - :doc:`Modelo de capacidades </analysis/capabilities>`
   * - Paquetes de código
     - 10
     - 10
     - Mismos componentes; solo cambia el nombre del paquete raíz
   * - Objetivos de negocio
     - 0 como artefacto
     - 5 (candidatos)
     - Identificados desde documentos existentes; requieren aprobación
   * - BReq
     - 0
     - 7 (candidatos)
     - Idem
   * - BR
     - 55
     - 55
     - Sin cambios; clasificación propuesta añadida
   * - UC aceptados
     - 38
     - 38
     - —
   * - UC candidatos
     - 3
     - 3
     - —
   * - UC retirados
     - 2
     - 2
     - —
   * - Flujos básicos
     - 41
     - 41
     - —
   * - Flujos alternativos
     - 310
     - 310
     - — (UC-01 A1 y A2 revisados con el mismo identificador)
   * - Flujos de excepción
     - 86
     - 86
     - —
   * - FR
     - 0
     - 133
     - Derivados de los pasos del sistema de los flujos básicos (:doc:`catálogo </requirements/functional-requirements>`)
   * - SUP
     - 76
     - 76
     - Sin cambios de número; SUP-F03, SUP-C03, SUP-L02, SUP-L03 y SUP-U01 actualizados
   * - RNF
     - ``NOT_AVAILABLE``: los SUP no estaban clasificados
     - 53
     - :ref:`Clasificación <requirements-requirements-classification-3-requisitos-suplementarios>`
   * - Conceptos del dominio
     - 144 términos del vocabulario
     - 144 términos; 16 conceptos en el modelo conceptual
     - El vocabulario es el diccionario canónico; el modelo conceptual es nuevo
   * - Actores
     - 7
     - 7 del producto y 3 del proyecto
     - :doc:`Modelo de actores </analysis/actors>`
   * - Procesos
     - 0 de negocio (1 mapa de flujo de valor de la validación)
     - 6
     - :doc:`Modelo de procesos </analysis/processes>`
   * - Capacidades
     - ``NOT_AVAILABLE`` (13 necesidades)
     - 18
     - Ver arriba
   * - Modelos de estado
     - 2
     - 2, con 3 brechas registradas
     - :doc:`Modelos de comportamiento </analysis/behavior-models>`
   * - Modelos de interacción
     - 5 secuencias y 1 flujo reconstruido
     - Los mismos, con 1 brecha registrada
     - Idem
   * - Criterios de aceptación
     - 137
     - 137
     - —
   * - Decisiones
     - 28 D-n; 36 ADR
     - 28 D-n; 38 ADR
     - ADR-0037 (identidad) y ADR-0038 (ffmpeg)
   * - Riesgos
     - 42
     - 42
     - R-08 y R-09 cerrados en ehangor
   * - Pruebas (recogidas)
     - 637
     - 672
     - +35 pruebas nuevas; ninguna perdida (:doc:`equivalencia </project-management/succession/test-equivalence>`)
   * - Pruebas satisfactorias
     - 623
     - 657
     - Idem
   * - Pruebas deseleccionadas
     - 14
     - 15
     - +1 ``network`` (URL de la build de ffmpeg)
   * - Gates
     - 6
     - 7
     - \+ ``docs``

.. _project-management-succession-final-report-2-respuestas-95:

2. Respuestas (§95)
-------------------

Procedencia y repositorios
~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Commit del predecesor:** ``d40f2d1b621c53b7fa1f45beb4294aeff5154e93`` (HEAD, ``main`` y ``origin/main`` coincidían, sin cambios posteriores).
2. **¿Intacto?** Sí: árbol limpio antes y después; sin commits, ramas, etiquetas ni cambios de configuración; su Git LFS se conserva. Sus pruebas se repitieron sin cachés (623 satisfactorias) y el árbol siguió limpio.
3. **Incorporado:** código, pruebas, scripts, documentación, configuración y licencia, exportados con ``git archive``; 348 de los 359 archivos pasaron (preservados, movidos, renombrados, actualizados, archivados o sustituidos) según la :doc:`matriz </project-management/succession/predecessor-inventory>`.
4. **Excluido:** los 9 binarios de ffmpeg y su ``LICENSE.txt`` (fuera del repositorio por ADR-0038; se obtienen y verifican), ``.gitattributes`` (Git LFS), ``tests/vendor/`` (sustituida), el historial Git y su etiqueta (historia independiente), y los datos operativos y cachés que nunca se versionaron (:ref:`línea base, §3 <project-management-succession-provenance-baseline-3-que-se-incorporo-y-que-se-excluyo-61>`).
5. **Licencias y atribuciones:** sí. The Unlicense se conserva; la LGPL de ffmpeg se declara en ``LICENSE`` y el manifiesto registra el código fuente; el material de referencia se conserva sin cambios.
6. **HEAD publicado:** la línea base candidata se publicó en ``4c7677605efde8f91dd60f6e5fbd4c47d4ac27d4``; este informe se publica en el commit siguiente, que solo añade el §4 (ver el §4).
7. **¿Coinciden HEAD, rama principal y remoto?** Sí, en la publicación de la línea base candidata (§4); se vuelve a comprobar tras publicar este informe.

Kaupamex y metodología
~~~~~~~~~~~~~~~~~~~~~~

8. **Rama y commit:** ``feature/vm-x2hokp-orm-root``, ``8fa9ef9bf46bf72ac2ffdb6468123b1a3e86cc4f``.
9. **Documentos de su base cognitiva:** 224 archivos (194 ``.rst``, 26 ``.txt``, 4 ``.pdf``), 222 en 20 subdirectorios y 2 en la raíz. Su índice de fundamentos declara 9; existen 11 fundamentos.
10. **Subdominios analizados:** los 20, clasificados por responsabilidad (:ref:`análisis, §1 <knowledge-base-research-kaupamex-analysis-1-inventario-de-la-base-cognitiva>`); FND_00 a FND_10 y su índice, completos.
11. **Fundamentos recuperados:** concepto de requisito, cinco tipos de BR y modalidades, trazabilidad y sus relaciones, jerarquía de niveles, derivación frente a transformación, FR atómico y su formato, solicitud frente a requisito, proceso frente a procedimiento, objetivos fuera de la jerarquía.
12. **Inconsistencias:** 14 (F-01 a F-14): cantidades declaradas frente a reales, cadenas BReq→BR y BR→BReq, numeración 0/1 mezclada, conteos incompatibles, ubicaciones contradictorias de los BReq, estructuras inexistentes, ejemplos de un modelo de roles anterior, proporciones de otro producto, cifras sin fuente, supuesto *greenfield*, afirmaciones de PMBOK 7, «4+1» con siete vistas y construcción sin ``-W``.
13. **Adaptados:** FND_01, FND_02, FND_04 a FND_10, la configuración de Sphinx y Furo, los índices por área y la ubicación de los objetivos (:ref:`matriz de reutilización <knowledge-base-research-kaupamex-analysis-5-matriz-de-reutilizacion>`).
14. **Descartados:** FND_00 e índice de fundamentos (históricos), formato de ficha de BR, PlantUML, verificador de idioma, áreas de herramientas de agentes, áreas de dominio ajeno (ERP, Odoo, OAuth) y arquitectura hexagonal. Diferidos: COSMIC y OAIS.
15. **BABOK, PMBOK 8, RUP, UML y GRAPPLE:** BABOK para reglas, casos de uso y clasificación; PMBOK 8 para gobierno, valor y producto; RUP como marco de fases y disciplinas del caso de desarrollo; UML para los modelos; GRAPPLE para organizar las actividades de análisis y localizar brechas (:doc:`integración de marcos </knowledge-base/methodology/framework-integration>`, :doc:`GRAPPLE </knowledge-base/methodology/grapple>`).
16. **Clean Code:** se conservan las guías y los principios de nombres (ADR-0011, ADR-0025), Ruff, mypy estricto e import-linter; los nombres nuevos (``MANAGED``, ``managed_build``) sustituyen a ``vendored``, que había dejado de describir la responsabilidad.
17. **Limitaciones de acceso:** RUP, Kruchten 4+1 y Rozanski y Woods sin texto fuente; *UML en 24 horas* en copia OCR con autor ilegible; BABOK v3 y PMBOK 8 disponibles (copias entregadas).

Negocio y requisitos
~~~~~~~~~~~~~~~~~~~~

18. **Objetivos identificados:** OBJ-01 a OBJ-05 (:doc:`objetivos </business/business-objectives>`).
19. **Requieren aprobación:** los cinco.
20. **¿Catálogo BReq canónico?** Sí, :doc:`requisitos de negocio </requirements/business-requirements>`: 7 candidatos, que cubren los 41 UC.
21. **Clasificación de las BR:** 30 restricciones, 9 inferencias, 8 desencadenadores, 6 hechos, 2 cálculos; 15 compuestas; modalidad alética para las 12 definicionales y deóntica para las 43 de conducta (:doc:`clasificación </requirements/requirements-classification>`).
22. **Reconciliación de los SUP:** 53 RNF, 15 restricciones de diseño o de plataforma, 4 funcionales transversales, 3 legales y 1 de proceso; SUP-F03, SUP-C03, SUP-L02, SUP-L03 y SUP-U01 actualizados por la identidad y por ADR-0038.
23. **FR:** 133 derivados de los pasos del sistema de los flujos básicos de 41 UC; 43 implementados (UC-01 a UC-10).
24. **Identificadores anteriores:** ninguno se renumeró ni se reutilizó; los flujos revisados de UC-01 conservan A1 y A2; R-08 y R-09 se cierran sin retirarse.
25. **Estados de aprobación:** sin cambios. Lo nuevo (OBJ, BReq, clasificación, FR) es candidato o hereda el estado de su UC. ADR-0015 y ADR-0005 pasan a reemplazadas por decisiones que la instrucción autoriza (§3 y §66).
26. **Contradicciones:** BR-13 frente a D-16 (existente); BR-22 con forma definicional y marcada de conducta (H-03); la visión decía 26 y 38 UC aceptados (H-02, corregida).
27. **Decisiones funcionales pendientes:** D-25 a D-28 (periodo inicial, adquisición, canales, inferencia).

Modelos de análisis
~~~~~~~~~~~~~~~~~~~

28. **Existían:** actores, diccionario (vocabulario), ciclo de vida del job y su ampliación, 5 secuencias, entidades y modelo de datos, reglas y condiciones de fallo, relación entre decisiones, espina de pescado y mapa de flujo de valor.
29. **Reutilizados:** todos; ninguno se copió.
30. **Completados:** contexto del sistema, modelo de actores consolidado, procesos, capacidades, modelo conceptual, inventario de comportamiento y clasificación de reglas.
31. **Incompletos:** estados de la cola, del resultado y del acceso comercial (G-01 a G-03) y secuencias de 6 flujos implementados o aceptados (G-04).
32. **Actores:** User, Programa cliente, Media site, Mantenedor, Sistema de archivos, Servicio de SponsorBlock y Temporizador; del proyecto, Responsable, Evaluador y Agente de implementación.
33. **Procesos:** P1 obtener contenidos, P2 operar la cola, P3 conservar y recuperar, P4 preparar y mantener el entorno, P5 procesar y organizar, P6 acceder comercialmente.
34. **Capacidades:** C01 a C18 (:doc:`modelo </analysis/capabilities>`).
35. **Conceptos:** cola, job, playlist y entrada, contenido, identidad de la petición, download options, resultado, reclamación, sitio, condición externa, perfiles, ventana, suscripción y resultado derivado.
36. **Ambigüedades resueltas:** resultado/output, suscripción de contenido/comercial, petición/solicitud (A-01 a A-03).
37. **Ambigüedades abiertas:** agrupación de sitios (A-04) e identidad de la petición implementada frente a la aprobada (A-05).
38. **Estados e interacciones por analizar:** cola, resultado, acceso comercial, canal de observación (:ref:`comportamiento, §3 <analysis-behavior-models-3-estados-e-interacciones-que-necesitan-analisis-adicional>`).
39. **Relación con los requisitos:** generada y verificada en la :ref:`matriz descendente <requirements-traceability-3-matriz-descendente>`: cada UC tiene BReq, proceso y capacidad.

.. _project-management-succession-final-report-documentacion-y-dependencias:

Documentación y dependencias
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

40. **Estructura:** ``docs/source/`` con ``business/``, ``product/``, ``analysis/``, ``requirements/``, ``architecture/`` (con ``decisions/``), ``engineering/``, ``project-management/`` (con ``succession/``), ``quality/`` y ``knowledge-base/``.
41. **Por qué:** una responsabilidad por sección, separando negocio, producto, análisis, requisitos, arquitectura y proyecto (§47); solo se crearon carpetas con contenido propio; la referencia y la estructura candidata se adaptaron, no se copiaron.
42. **Construcción:** ``uv run sphinx-build -E -W --keep-going -b html docs/source docs/build/html`` (verificación ``docs`` de ``run_checks.py``), con Sphinx 8.2.3, Furo 2025.9.25, MyST 4.0.1 y sphinxcontrib-mermaid 1.0.0 fijados en ``uv.lock``; cualquier aviso propio falla; los del material de terceros se cuentan sin fallar.
43. **Verificadores reutilizados:** ``check_requirements_model.py``, ``check_commit_message.py``, ``git_hooks.py`` y ``run_checks.py``.
44. **Verificadores modificados:** ``check_requirements_model.py`` (rutas nuevas, catálogo de FR, identificadores FR y matriz de trazabilidad, con 9 pruebas nuevas), ``run_checks.py`` (verificación ``docs``, con 8 pruebas) y el hook ``pre-push`` (sin Git LFS, con 2 pruebas).
45. **ffmpeg sin** ``vendor/``: ``scripts.acquire_ffmpeg`` obtiene la build fijada de su URL fechada y la deja en ``third_party/ffmpeg/<build>/``, ignorada por Git; el localizador la usa como segundo paso de ADR-0006.
46. **Procedencia e integridad:** el manifiesto versionado registra la URL fechada, el SHA-256 del zip, de cada archivo y de la licencia, y el código fuente; la obtención y el localizador comprueban los hashes. La descarga del 2026-11-27 coincidió con el predecesor; los binarios declaran LGPL v3 o posterior y una configuración sin GPL ni nonfree.
47. **Git LFS:** retirado de ehangor (sin ``.gitattributes``; ``pre-push`` ya no lo exige ni lo encadena); conservado en el predecesor.
48. **Pendientes de cualificación:** adecuación comercial de la build, arranque en Windows, firma de binarios, actualización controlada de yt-dlp, yt-dlp-ejs y deno (UC-27) y plataformas móviles (:ref:`registro, §3 <engineering-dependency-register-3-pendiente-de-cualificacion>`).

Verificación y continuidad
~~~~~~~~~~~~~~~~~~~~~~~~~~

49. **Pruebas ejecutadas:** 657 en Linux con las marcas por defecto (672 recogidas); además, la prueba ``network`` de la build de ffmpeg, aparte.
50. **Satisfactorias:** 657 (y la ``network`` ejecutada aparte).
51. **Deseleccionadas:** 15: 10 ``windows`` (no hay Windows real en esta instrucción) y 5 ``network`` (dependen de sitios externos; una de ellas, la de la build, se ejecutó aparte).
52. **Gates:** format, lint, types, architecture, requirements, docs y tests, con stop-on-error.
53. **Pruebas negativas de stop-on-error:** las de ``tests/test_git_hooks.py`` (mensaje inválido sin commit, gate fallido que conserva su código, commit sin hook rechazado, árbol con cambios, publicación de otro commit, publicación sin ``git-lfs``) y ``test_run_checks_stops_at_the_first_failure_with_its_code``; las del verificador (enlaces, identificadores, matrices desactualizadas, FR, trazabilidad) y las de la documentación.
54. **¿Clon limpio?** Sí: clon nuevo desde GitHub, ``uv sync``, obtención de ffmpeg, ``diagnose``, hooks y las siete verificaciones, todo satisfactorio (§4).
55. **¿Regresiones?** Ninguna detectada: todas las pruebas del predecesor tienen correspondencia y pasan; las tres expectativas cambiadas responden a ADR-0038.
56. **¿Funcionalidad fuera del alcance?** No. Lo implementado se limita a la identidad, la obtención y verificación de ffmpeg, la documentación y los verificadores.
57. **Arquitectura pendiente:** :ref:`clasificación, §4 <architecture-architecture-classification-4-decisiones-arquitectonicas-pendientes-76>`.
58. **¿U1 a U16?** Preservadas, sin renumerar, con su cobertura verificada.
59. **¿E3 sin iniciar?** Sí.
60. **Trabajo posterior:** :doc:`plan de continuidad </project-management/continuity-plan>`, con la propuesta de una fase de cualificación del análisis antes de E3, no iniciada.

.. _project-management-succession-final-report-3-estado-de-cierre-96:

3. Estado de cierre (§96)
-------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Estado real
   * - ``predecessor_inventory``, ``disposition_matrix``
     - ``VERIFIED`` (matriz generada, 0 archivos sin disposición)
   * - ``independent_git_history``
     - ``ESTABLISHED`` (primer commit sin padres)
   * - ``product_identity``
     - ``RECONCILED``
   * - ``functional_equivalence``
     - ``VERIFIED`` en Linux; Windows ``NOT_VERIFIED`` (sin entorno real)
   * - ``reference_repository``
     - ``ANALYZED``
   * - ``cognitive_foundations``
     - ``ESTABLISHED``
   * - ``methodology``
     - ``RECONCILED``
   * - ``analysis_inventory``
     - ``VERIFIED``
   * - ``analysis_gaps``
     - ``DOCUMENTED``
   * - ``requirements_traceability``
     - ``RECONCILED`` (relaciones candidatas pendientes de aprobación)
   * - ``documentation.structure``, ``build``, ``references``
     - ``ESTABLISHED``, ``VERIFIED``, ``VERIFIED``
   * - ``ffmpeg_in_source_repository``
     - ``false``
   * - ``reproducible_resolution``
     - ``VERIFIED``
   * - ``existing_architecture`` / ``future_architecture``
     - ``PRESERVED`` / ``DEFERRED``
   * - ``e3``, ``windows_final_campaign``, ``mobile_implementation``
     - ``NOT_STARTED``
   * - ``clean_clone``, ``main``, ``working_tree``
     - ``VERIFIED``, ``PUBLISHED``, ``CLEAN`` (§4)

.. _project-management-succession-final-report-4-publicacion-y-clon-limpio:

4. Publicación y clon limpio
----------------------------

**Publicación de la línea base candidata (2026-11-27).** ``git push -u origin main`` a ``https://github.com/NestorMonroy/ehangor.git``, sin ``--force`` ni ``--no-verify``. El hook ``pre-push`` ejecutó las siete verificaciones (657 satisfactorias) antes de publicar. Después de ``git fetch``:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Referencia
     - SHA
   * - HEAD local
     - ``4c7677605efde8f91dd60f6e5fbd4c47d4ac27d4``
   * - ``main`` local
     - ``4c7677605efde8f91dd60f6e5fbd4c47d4ac27d4``
   * - ``origin/main`` y ``refs/heads/main`` remoto (``git ls-remote``)
     - ``4c7677605efde8f91dd60f6e5fbd4c47d4ac27d4``
   * - Árbol de trabajo
     - Limpio

Historia publicada: 7 commits, el primero sin padres (``fd200934eac5257ef942a67afa75872c174be153``), con la autoría configurada para el proyecto y sin trailers.

**Clon limpio** (directorio nuevo, entorno virtual nuevo, sin acceso al clon de trabajo):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Comprobación
     - Resultado
   * - Obtención
     - ``git clone`` de GitHub en ``4c76776``; 397 archivos; sin ``.gitattributes`` ni objetos de Git LFS
   * - Dependencias
     - ``uv sync``: correcto, con los grupos ``dev`` y ``docs``
   * - Identidad
     - Distribución ``ehangor`` 0.1.0; paquete ``ehangor``; ``ehangor --version`` → ``ehangor 0.1.0``; el paquete ``queued_media_downloader`` no existe en el entorno
   * - ffmpeg
     - ``scripts.acquire_ffmpeg`` descargó la build de la URL fechada y la verificó; la segunda ejecución la encontró «already present and verified»; el árbol siguió limpio. La prueba ``network`` de la build pasó
   * - ``diagnose`` (estado y descargas en carpetas temporales)
     - Código 0; en Linux usa el ffmpeg del ``PATH`` (6.1.1) con aviso de versión no validada, como corresponde
   * - Hooks
     - ``install`` y ``check``: correctos
   * - Verificaciones
     - Las siete satisfactorias: format, lint, types, architecture, requirements (0 enlaces rotos), docs, tests (657 satisfactorias, 15 deseleccionadas)
   * - Dependencia accidental
     - Ninguna referencia en el código, los scripts, las pruebas ni la configuración a los clones del predecesor ni de ``kaupamex-docs``

El predecesor siguió en ``d40f2d1b621c53b7fa1f45beb4294aeff5154e93`` con el árbol limpio al terminar.
