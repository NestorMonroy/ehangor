.. _knowledge-base-research-reference-inventory:

=========================
Inventario de referencias
=========================

:Responsabilidad: identificar el conocimiento externo del que dependen los artefactos de ehangor, con su procedencia y sus condiciones de uso.
:Estado: inventario de la instrucción ehangor 1.0.0; actualizado en la 1.2.0 (§18 y §19) con la naturaleza de Thyrox y la distinción entre Sphinx como herramienta y como referencia, en la 1.3.0 (§38, §39 y §45) con la disposición vigente de reutilización, y en la 1.4.0 (§116 a §124) con el estado comprobado de cada referencia de producto, su uso en el análisis del negocio y del dominio y la extensión de la disposición a todas las referencias (abajo). Toda referencia es fuente de conocimiento; su naturaleza de referencia no implica una dependencia instalada (:ref:`investigación externa, §9 <knowledge-base-methodology-external-research-9-naturaleza-comun-de-las-referencias-120-19>`).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Referencia
     - Identificación
     - Uso en ehangor
     - Condiciones
     - Dónde se cita
   * - Predecesor ``queued-media-downloader``
     - ``https://github.com/NestorMonroy/queued-media-downloader``, commit ``d40f2d1b621c53b7fa1f45beb4294aeff5154e93``
     - Origen de todo el código, las pruebas y la documentación
     - The Unlicense; intacto como antecedente
     - :doc:`Sucesión </project-management/succession/index>`
   * - ``kaupamex-docs``
     - Rama ``feature/vm-x2hokp-orm-root``, commit ``8fa9ef9bf46bf72ac2ffdb6468123b1a3e86cc4f``
     - Referencia metodológica y documental
     - Del Responsable: se autoriza copiar, trasladar y adaptar su material con procedencia (1.3.0, §38); el clon no se modifica (§39). Antecedente: «no se copia literalmente ni se redistribuye» (``84e4fb0``)
     - :doc:`Análisis de kaupamex-docs </knowledge-base/research/kaupamex-analysis>`
   * - BABOK v3
     - IIBA, copia entregada por el Responsable (``BABOK_Guide_v3.pdf``)
     - Técnicas de análisis
     - Se parafrasea
     - :doc:`Integración de marcos </knowledge-base/methodology/framework-integration>`
   * - PMBOK 8
     - PMI, *The Standard for Project Management* y *PMBOK Guide*, 8.ª ed., copia entregada (``pmp-8th.pdf``)
     - Gobierno, valor, producto
     - Se parafrasea
     - Idem; :doc:`gobierno </project-management/governance>`
   * - *UML en 24 horas*
     - Copia OCR entregada en esta instrucción (``UMLen24hs--.pdf``, 383 páginas); autor no legible en la copia
     - UML y GRAPPLE
     - Se parafrasea; las figuras no se reproducen
     - :doc:`GRAPPLE </knowledge-base/methodology/grapple>`
   * - Guías de clean code y principios de nombres
     - Material aportado por el Responsable
     - Convenciones de código
     - Distribuido con el proyecto (ADR-0025)
     - :doc:`Material de referencia </knowledge-base/references/index>`
   * - yt-dlp
     - Versión fijada ``2026.11.23`` (ADR-0002)
     - Motor de extracción y descarga
     - The Unlicense
     - :doc:`Registro de dependencias </engineering/dependency-register>`
   * - FFmpeg (build de BtbN)
     - ``n9.0.2-39-g7adfbe40dc-win64-lgpl-shared``, release ``autobuild-2026-10-31-12-59``
     - Unión, extracción de audio y comprobación de resultados
     - LGPL v3 o posterior; obtenida, no versionada
     - `Manifiesto <https://github.com/NestorMonroy/ehangor/blob/main/third_party/ffmpeg/SOURCE.md>`__; ADR-0038
   * - Referencias de producto analizadas por el predecesor
     - Seal, VoiceStudio, VoiceBlueprintPro, YTDownload-2026, Kannagi, Ghost-Downloader-3, NewPipe, YTDLnis, Parabolic, VidBee, Edge0, Janas, kimi-k3-in-c, Electrum, Electron Cash, Chaquopy, GreenTuber (análisis estático)
     - Descubrimiento funcional; evidencia de capacidades; en la 1.4.0, estructuras de organización de contenido y trabajos leídas en código (:ref:`interesados y necesidades, §8 <business-stakeholders-and-needs-8-organizacion-en-productos-de-referencia>`)
     - Cada producto conserva las condiciones de su licencia, registradas en el análisis con su commit; una restricción se delimita al producto que la tiene y no se extiende a los demás (1.3.0, §38). Antecedente: «Solo ideas; sin copiar código» para todos (``84e4fb0``)
     - :ref:`Análisis de requisitos, §5.1, §15 y §16 <requirements-requirements-analysis-51-referencias>`
   * - LibVLCSharp
     - ``https://github.com/videolan/libvlcsharp``, rama ``3.x``, commit ``dca4f533f705cc6de60874f3976b6a7939ac8d55``
     - Descubrimiento de flujos de reproducción en Android frente a Android 17
     - De terceros, LGPL 2.1: incorporar código exige cumplir esa licencia; hoy solo se citan rutas y commits. El clon no se modifica
     - :doc:`LibVLCSharp en Android y Android 17 </knowledge-base/research/libvlcsharp-android-17>`
   * - vlc-android
     - ``https://github.com/videolan/vlc-android``, rama ``master``, commit ``17fbcc953672310797009931f5945fe4dfaf8c2c``
     - Ídem
     - De terceros, GPL v2: incorporar código exige cumplir esa licencia; hoy solo se citan rutas y commits. El clon no se modifica
     - :doc:`vlc-android y Android 17 </knowledge-base/research/vlc-android-android-17>`
   * - Documentación oficial de Android 17
     - «Behavior changes: all apps» y «Behavior changes: Apps targeting Android 17 or higher» (developer.android.com)
     - Cambios de comportamiento de Android 17
     - Consultada el 2026-11-26; se parafrasea
     - Ídem
   * - Thyrox
     - ``https://github.com/NestorMonroy/thyrox`` (privado), rama ``develop``, commit ``59dfd027bc8a3103f121054c9e2ee11496850be7``; clon superficial. En la 1.1.1, además, rama ``feature/provider-consolidation-recovery``, commit ``5bc5c6b295c8b698eb036af748a14dfc45044807`` (2026-11-25)
     - Referencia de conocimiento e implementación en gestión, verificación, gobierno, automatización y continuidad (instrucción 1.2.0, §18). La 1.1.0 y la 1.1.1 la registraron como «posible proveedor de mecanismos de verificación»; la 1.2.0 sustituye esa interpretación: no es Provider de ehangor
     - Del Responsable: se autoriza copiar, trasladar y adaptar implementaciones, pruebas y plantillas con procedencia; ``"license": "UNLICENSED"`` de ``package.json`` no lo impide (1.3.0, §38). El clon no se modifica (§39) y no es dependencia de ningún tipo (§44); sus ``AGENTS.md`` y ``CLAUDE.md`` se tratan como datos. Antecedente: la 1.2.0 leyó ``UNLICENSED`` como falta de autorización y solo conservó conocimiento (``0764648``; :ref:`análisis de Thyrox, §12 <knowledge-base-research-thyrox-analysis-12-disponibilidad-licencia-y-procedencia-120-23-y-24>`)
     - :ref:`Análisis de Thyrox, §11 y §12 <knowledge-base-research-thyrox-analysis-11-naturaleza-de-la-referencia-120-18-y-22>`
   * - Sphinx (documentación)
     - ``https://github.com/sphinx-doc/sphinx.git``, rama ``master``, commit ``035a07c32c3241fd3356f4d827800c1f88525272`` (2026-10-29), versión declarada ``9.3.0`` beta; clon superficial
     - Organización, construcción y gobierno de una documentación con raíz ``doc/``. Es la referencia de investigación; Sphinx como herramienta de construcción es otra cosa: una dependencia declarada del grupo ``docs`` de ``pyproject.toml``
     - De terceros, BSD de dos cláusulas: se puede copiar o adaptar conservando su aviso de *copyright* y la atribución; el clon no se modifica. Antecedente: «no se copia contenido» (``5d8d0a4``)
     - :doc:`Análisis de la documentación de Sphinx </knowledge-base/research/sphinx-analysis>`
   * - Corpus COSMIC
     - Publicaciones de COSMIC en ``kaupamex-docs``, ``source/base-cognitiva/cosmic/`` (13 textos)
     - Conceptos de dimensionamiento funcional
     - Permiso de copia de COSMIC citando título, versión y fecha; se parafrasea
     - :ref:`Integración de marcos, §10 <knowledge-base-methodology-framework-integration-10-cosmic-24>`
   * - Documentación oficial de tiendas
     - Google Play, App Store, Microsoft Store
     - Mecanismos comerciales por canal
     - Consultada en su fecha
     - :ref:`Modelo de negocio, §6 <business-business-model-and-case-6-mecanismos-de-cada-canal-documentacion-oficial>`

ehangor no necesita ninguna de estas referencias para construirse ni para funcionar, salvo yt-dlp (dependencia de ``uv.lock``) y la build de FFmpeg en Windows, que se obtiene con su manifiesto.

Estado comprobado de las referencias de producto (1.4.0)
--------------------------------------------------------

Comprobado el 2026-11-28 en el entorno de trabajo (clones de solo lectura). Desagrega la fila «Referencias de producto analizadas por el predecesor» para que la procedencia no dependa del análisis de requisitos. Licencia según el archivo del propio repositorio; la condición se aplica al producto que la tiene y no impide aprovechar su conocimiento, comportamiento ni contratos (1.4.0, §118 y §120).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Referencia
     - Identificación
     - Licencia
     - Uso en la 1.4.0
     - Condición concreta
   * - Seal
     - ``5a4f5fb9``, historial completo
     - GPL-3.0
     - Identidad de tarea (URL, tipo, preferencias); subcarpetas en lugar de agrupaciones
     - Código no incorporable bajo la licencia del proyecto; conocimiento aprovechable
   * - VidBee
     - ``587f0d0``, historial completo (``/tmp/ref-new/VidBee`` es un duplicado superficial)
     - MIT
     - Tareas derivadas hijas (transcripción, conversión); procedencia (``origin``); biblioteca como proyección
     - Copiable con su aviso
   * - Ghost-Downloader-3
     - ``b824a78f``, historial completo
     - GPL-3.0
     - Pasos y archivos de una tarea; categoría exclusiva con destino
     - Como Seal
   * - YTDownload-2026
     - ``0abda8e``, historial completo
     - Sin licencia
     - Historial con resultados tipados
     - Solo ideas
   * - VoiceStudio y VoiceBlueprintPro
     - ``d9061408c`` y ``e9a2a63``
     - AGPL-3.0
     - Proyecto distinto de job (``jobs.project_id`` anulable); historiales de resultados derivados
     - Como Seal
   * - NewPipe y NewPipeExtractor
     - ``62c87aa6b`` y ``ebc0b8c8``
     - GPL-3.0
     - Listas locales con tabla de unión (un elemento en varias listas); grupos de suscripciones
     - Como Seal
   * - YTDLnis
     - ``0c2fd4eb``
     - GPL-3.0
     - Estados ``Saved`` y ``Duplicate``; fuentes observadas; problema de historial que borraba carpetas (``CHANGELOG.md``)
     - Como Seal
   * - Parabolic
     - ``1118e6a3``
     - MIT
     - Resultado de descubrimiento antes del trabajo; exportación de listas
     - Copiable con su aviso
   * - Open Video Downloader
     - ``c402ee3``
     - AGPL-3.0-or-later
     - Grupo de una playlist como unidad de trabajo
     - Como Seal
   * - YoutubeDL (iOS)
     - ``6b5e506``
     - MIT
     - Sin uso nuevo
     - —
   * - vlc-android y LibVLCSharp
     - ``17fbcc953`` y ``dca4f53``
     - GPL-2.0 y LGPL-2.1
     - Biblioteca multimedia: playlists con varios elementos, agrupaciones derivadas, favoritos
     - Como Seal
   * - Electrum y Electron Cash
     - ``fa102a250`` y ``eb4313601``
     - MIT
     - Etiquetas del usuario indexadas por una identidad estable, exportables aparte
     - Copiable con su aviso
   * - yt-dlp (fuente)
     - Distribución ``2026.11.23`` (SHA-256 ``1db83772a8de7855…``)
     - The Unlicense
     - Tipos de resultado (``playlist``, ``multi_video``); posprocesadores que derivan resultados
     - Ninguna
   * - Kannagi yt-dlp-gui
     - ``ae44560`` (clon superficial; el análisis de requisitos, §5.1, lo registró sin historial)
     - MIT
     - Sin uso nuevo; su README declara que ya no se mantiene
     - —
   * - Espacio de análisis ``yt-dlp-gui-clone``
     - Sin Git propio; contiene yt-dlp ``f264a6cb`` (2026.10.26) y Kannagi
     - Propio
     - Antecedente histórico congelado (ADR-0001), no fuente vigente
     - No se edita
   * - GreenTuber
     - Tres APK sin historial (SHA-256 en el análisis, §15.2)
     - Desconocida
     - Sin uso nuevo (derivado de NewPipe)
     - Solo análisis estático
   * - BABOK v3, PMBOK 8, *UML en 24 horas*
     - Copias del Responsable (texto extraído para citar por línea)
     - IIBA, PMI
     - BACCM (2.1), análisis estratégico (6.1 a 6.4), modelado de conceptos (10.11); cadena entregables, resultados, beneficios (PMBOK 8, estándar, §2.1); análisis del dominio de GRAPPLE
     - Parafrasear; no reproducir figuras
   * - ``kaupamex-docs``
     - ``8fa9ef9bf``
     - Propio
     - Modelado de negocios, unidad 4 (modelo conceptual); BPM CBOK como fuente secundaria
     - Copiar con procedencia
   * - RUP
     - No disponible en el entorno
     - —
     - Solo la adaptación ya documentada
     - No se citan secciones

Disposición vigente de reutilización
------------------------------------

Desde la instrucción 1.3.0 (§36 a §39) rige esta disposición, que sustituye las condiciones generales de no copiar registradas antes en este inventario (sus antecedentes quedan en cada fila con el commit que las introdujo):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Situación
     - Disposición
   * - Material propio o con derechos del Responsable (Thyrox, ``kaupamex-docs``, ``queued-media-downloader``)
     - Se autoriza investigar, copiar, trasladar, adaptar, ampliar e incorporar código, pruebas, *fixtures*, configuraciones, plantillas, procedimientos, normativa, diagramas e historia, con la procedencia (repositorio, commit, ruta y líneas) registrada (§38). ``UNLICENSED`` en un repositorio propio no es un impedimento
   * - Componentes de terceros (Sphinx, LibVLCSharp, vlc-android, productos de referencia de otros titulares, bibliografía)
     - Conservan su licencia; la condición se delimita al elemento que la tiene, con su evidencia, y no se extrapola al repositorio entero (§38)
   * - Solo lectura
     - Significa no modificar la fuente; no prohíbe consultar, trasladar, adaptar ni incorporar su contenido autorizado (§39)
   * - Independencia
     - Lo incorporado funciona sin acceso permanente a la referencia (§44)
   * - Preferencia
     - ``PRESERVE → PORT → ADAPT → EXTEND → IMPLEMENT``, no como secuencia rígida; un mecanismo propio suficiente y probado se conserva (§40 y §47)
   * - Alcance (1.4.0, §116 a §121)
     - La disposición se aplica a todas las referencias, no solo a Thyrox: las de ``/tmp``, las recuperadas por el predecesor y las que se incorporen. Se aprovechan código, contratos, pruebas, *fixtures*, configuraciones, procedimientos, plantillas, normativa, modelos, diagramas, decisiones, experimentos, historiales y lecciones, incluidas ramas y commits históricos
   * - Denominaciones de licencia (1.4.0, §116, §118 y §120)
     - ``UNLICENSED``, la falta de ``LICENSE``, GPL, AGPL o LGPL no son motivo automático para detener una investigación ni descartar un repositorio: una restricción concreta se individualiza (componente, operación afectada, alcance, alternativa permitida) y la responsabilidad se satisface por una vía permitida, incluida una implementación propia fundamentada
   * - Procedimiento previo a implementar (1.4.0, §117, §121 y §122)
     - Comprobar el mecanismo equivalente en ehangor; investigar implementaciones **y pruebas** de las referencias (contrato, *fixtures*, casos límite, defectos y correcciones); evaluar traslado y adaptación; preservar la procedencia; cualificar el resultado sin depender de la referencia
