.. _knowledge-base-research-reference-inventory:

=========================
Inventario de referencias
=========================

:Responsabilidad: identificar el conocimiento externo del que dependen los artefactos de ehangor, con su procedencia y sus condiciones de uso.
:Estado: inventario de la instrucción ehangor 1.0.0; actualizado en la 1.2.0 (§18 y §19) con la naturaleza de Thyrox y la distinción entre Sphinx como herramienta y como referencia, en la 1.3.0 (§38, §39 y §45) con la disposición vigente de reutilización, y en la 1.4.0 (§116 a §124) con el estado comprobado de cada referencia de producto, su uso en el análisis del negocio y del dominio y la extensión de la disposición a todas las referencias (abajo); y en la 1.4.1 (§13, §14, §17 y §146) con la recuperación exhaustiva de ``/tmp``, una ficha de veinte campos por referencia organizada en siete clases, las referencias inaccesibles, la deriva comprobada y las métricas de referencias; y en la 1.4.2 (§12 a §14, §144, §145 y §174) con las referencias de la investigación diferencial de Off Grid AI, SmolChat-Android, recuperación, voz y cualificación verificadas contra su clon (commit y, cuando es pertinente, árbol), los corpus de evaluación, las licencias verificadas por componente, las modalidades de reutilización por licencia y las métricas de la 1.4.2; y en la 1.4.3 (§44 a §51) con la procedencia comprobada por contenido de las copias de Thyrox y la accesibilidad de su revisión ``5bc5c6b``. Toda referencia es fuente de conocimiento; su naturaleza de referencia no implica una dependencia instalada (:ref:`investigación externa, §9 <knowledge-base-methodology-external-research-9-naturaleza-comun-de-las-referencias-120-19>`).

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
   * - Instrucción 1.4.2 (§144 y §145)
     - Durante la 1.4.2 no se copia código de productos externos. Las licencias se verifican por componente y no se extienden de la referencia a sus dependencias, binarios ni modelos; las modalidades permitidas por clase de licencia y sus alternativas están en «Modalidades de reutilización por licencia», abajo. Una restricción no abandona la necesidad: se busca la modalidad o la alternativa permitida

Recuperación del entorno local (1.4.1, §13)
-------------------------------------------

Inspección del 2026-11-29 de todo ``/tmp``, no de una lista: se buscaron directorios ``.git`` hasta cinco niveles y se revisaron los directorios sin Git uno por uno. Se excluyó el material de trabajo de la propia ehangor (``build*``, ``venv*``, ``ev*``, ``tmp*``, ``w141-*``, clones y copias de ehangor). Para cada repositorio se leyeron ``git remote get-url origin``, la rama, ``git rev-parse HEAD``, la fecha del commit, ``git rev-parse --is-shallow-repository``, ``core.sparseCheckout``, el filtro de clon parcial, el número de commits y ``git status --porcelain``; la disponibilidad de código, documentación y pruebas se estimó por nombre de ruta sobre ``git ls-tree`` (observación, no ejecución). Ninguna referencia se modificó, se volvió a clonar ni se actualizó: el *reflog* de cada clon anterior solo registra su ``clone`` del 2026-11-26 o 2026-11-27.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase de material local
     - Ubicaciones encontradas
     - Tratamiento en este inventario
   * - Repositorios Git con historial completo
     - Las 13 del §13 que tienen Git (salvo las indicadas abajo), ``VoiceStudio``, ``gt-ref/{NewPipe,NewPipeExtractor}``, ``ref-new/{Parabolic,YoutubeDL,youtube-dl-gui,ytdlnis}``, ``ref-history/{Edge0,janas,kimi-k3-in-c}``, ``kaupamex-docs``; en ``ref141``, ``pocketpal-device-rules``, ``xebench`` y ``edge-llm-bench`` (historial sin blobs)
     - Ficha por referencia
   * - Clones superficiales
     - ``thyrox``, ``sphinx``, ``ref-new/VidBee``, los tres clones de ``yt-dlp-gui-clone/upstream/source`` y 42 de los 45 repositorios de ``ref141``
     - Ficha; la profundidad figura en cada una
   * - Clones dispersos (*sparse*)
     - ``ref141/{FFmpeg,vlc,xbmc,llama.cpp,whisper.cpp,sherpa-onnx,LiteRT-LM,executorch,mlc-llm,MNN,mlx,mlx-swift,llama.rn,chaquopy,briefcase,cpython-docs}`` y ``yt-dlp-gui-clone/upstream/source/ffmpeg-master``
     - Ficha con los archivos materializados frente al árbol completo
   * - Worktrees
     - Solo los de ehangor (``w141-*``); ninguna referencia externa tiene worktrees
     - Excluidos
   * - Distribuciones fuente y binarios
     - ``ytdlp-new/yt_dlp-2026.11.23.tar.gz`` y su árbol; rueda de yt-dlp 2026.10.26 en ``yt-dlp-gui-clone/upstream/dist``; build de FFmpeg ``ffdl/build.zip``; APK de GreenTuber; AAR de LibVLCSharp en ``lvs-aar``
     - En la ficha de la referencia, con SHA-256
   * - Copias de código o documentos sin Git
     - ``VidBee-d483045`` (``apps/{cli,docs,extension}`` en ``d483045``); ``ref-history/{GD3,Parabolic-docs,VoiceStudio}`` (documentos borrados, leídos en el commit anterior a su borrado); ``thyrox-dev`` y ``thyrox-pcr`` (``src/`` y ``tests/``)
     - En la ficha de su referencia de origen
   * - Referencias documentales y metodológicas
     - ``babok``, ``pmbok8``, ``uml24-src`` (PDF y texto extraído), ``yt-dlp-gui-clone/reference``, ``kaupamex-docs``
     - Clase de metodología
   * - Entornos y resultados experimentales
     - ``exp141-playback`` (experimento de multiplexación); ``ref141/qual-exp`` (whisper.cpp compilado, pesos ``ggml-tiny.en.bin`` SHA-256 ``921e4cf8686fdd993dcd081a5da5b6c365bfde1162e72b08d75ac75289920b1f`` y ``ggml-base.en.bin`` ``a03779c86df3323075f5e796cb2ce5029f00ec8869eee3fdfb897afe36c6d002``, de ``ggerganov/whisper.cpp`` en ``5359861c739e955e79d9a303bcbc70fb988958b1``, audio LibriSpeech CC BY 4.0); ``ref141/qual-sites`` (cuatro instantáneas HTML); ``ref141/qual-scripts``
     - Artefactos de un experimento, no referencias: su autoridad es el documento que los usa (:doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §6; :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §11)
   * - Material histórico del predecesor
     - ``qmd-research`` (historiales JSON de 12 referencias, diferenciales de APK), ``qmd-dist`` (rueda 0.1.0), ``outputs`` (archivos ``.tar.gz`` del predecesor), ``queued-media-downloader.zip``, ``yt-dlp-gui-clone``
     - Antecedente; la referencia vigente es el clon ``queued-media-downloader``
   * - Duplicados
     - ``VidBee`` y ``ref-new/VidBee`` (mismo commit; el segundo superficial); ``ref141/whisper.cpp`` y ``ref141/qual-exp/whisper-src`` (mismo commit; el primero disperso, sin ``src/`` ni ``ggml/``, no compila); ``lvs-aar/legacy.aar`` y ``modern.aar`` (mismo SHA-256)
     - Una sola referencia; la copia preferente es la completa
   * - Herramientas obtenidas para ehangor (no referencias)
     - ``plantuml-dl-gh``, ``plantuml-dl-mvn`` (PlantUML 1.2026.10 con firma y sumas)
     - Fuera de este inventario: son dependencias de construcción documental
   * - Referencias que ya no están o nunca estuvieron
     - RUP (sin texto fuente); ONNX Runtime (clon fallido); ``sandbox/ffmpeg-release-9.0`` (repositorio sin commits). Hasta la 1.4.3 figuraba aquí también la revisión ``5bc5c6b`` de Thyrox «sin clon»; está en el almacén de objetos de ``/tmp/thyrox`` (ficha de Thyrox)
     - Registradas como inaccesibles o sin copia

Las 13 referencias del §13 existen en la ubicación prevista; tres no son repositorios Git: GreenTuber (APK), ``ytdlp-new`` (distribución fuente) y ``yt-dlp-gui-clone`` (espacio sin Git propio que contiene tres clones). ``ref141`` contiene 45 repositorios (44 referencias distintas y un clon completo duplicado de whisper.cpp) adquiridos en esta ejecución por los agentes de investigación; los 3,5 GB que ocupa se deben sobre todo a ``edge-llm-bench`` (945 MB de registros en bruto).

Recuperación y adquisiciones de la 1.4.2 (§12 y §13)
----------------------------------------------------

Comprobado el 2026-11-29. Las copias de la 1.4.1 (``/tmp/ref141``, ``/tmp/VoiceBlueprintPro``, ``/tmp/Electron-Cash``, ``/tmp/libvlcsharp``, ``/tmp/vlc-android`` y las demás de la tabla anterior) siguen en su ubicación, limpias y en el commit inventariado. **OGAM y SmolChat-Android no se volvieron a clonar** (§13): ``/tmp/ref141/OGAM`` y ``/tmp/ref141/SmolChat-Android`` son clones superficiales completos (sin *sparse*) y bastaron, salvo en lo que exigía otra revisión u otro repositorio, que se adquirió en ``/tmp/ref142`` con la justificación de esta tabla. Ninguna copia anterior se modificó ni se actualizó.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Copia en ``/tmp/ref142``
     - Commit (árbol)
     - Forma y tamaño
     - Justificación de la adquisición
     - Referencia del inventario
   * - ``ogam-desktop``
     - ``fe1b086f7cb9855928287dd056614c59d5c9537d`` (``6f885c17fd8ebac1ce21403f2d3527b7d6df91f9``)
     - Superficial; 1,3 GB (capturas en ``docs/`` y ``e2e/``; supera el presupuesto orientativo y no se borra)
     - Aplicación de escritorio de Off Grid AI (§20): no estaba en ``/tmp``
     - Off Grid AI Desktop (referencia nueva)
   * - ``ogam-history``
     - ``25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90`` (``4a7b299efe5490a8c035403dfba3bc413be1c423``)
     - *Bare* con ``--filter=tree:0``: solo commits (7488); 3,9 MB
     - Fechar la evolución de las descargas (§47): el clon superficial no tiene historial
     - Off Grid AI (segunda copia, misma revisión)
   * - ``llama.cpp-0ec4027``
     - ``0ec4027a2a0183de87c007069adddc06e665f7de`` (``98da7d38716c646aa2a0f7bc97ddd00bd9bd137d``)
     - ``fetch --depth 1`` del commit del submódulo; 223 MB
     - Es la revisión que fija SmolChat-Android; ``/tmp/ref141/llama.cpp`` está en ``918fe46`` y sin blobs (``blob:none``)
     - llama.cpp (segunda revisión)
   * - ``cpu_features-4539c9b``
     - ``4539c9bfc334f65acdf9db346a7411b789bd542a`` (``f2beff59b7b1233dc1f81a2c53a43fa94681d7e2``)
     - Superficial; 1,4 MB
     - Submódulo de SmolChat-Android no inicializado (§65)
     - cpu_features (referencia nueva)
   * - ``moonshine``
     - ``d8d8fa29d05ca67441a7719e70099f9f48917a93`` (``5263a2456cfdf9ffad930a552c5c018c10b9b48f``)
     - Superficial; 275 MB
     - Moonshine ASR (§81, §102): no estaba en ``/tmp``
     - Moonshine (referencia nueva)
   * - ``Android-Document-QA``
     - ``e9d340357fae749134fd9443a5921e1a1add305a`` (``fbe2ecb12434093b3c10b8e75879aa15e8259a39``)
     - Superficial; 193 MB (incluye un ONNX de 90 MB)
     - Referencia adicional de SmolChat (§91): RAG en Android
     - Android-Document-QA (referencia nueva)
   * - ``Sentence-Embeddings-Android``
     - ``3945171c033e9369f340bed1b82aa118ac4f0dda`` (``d6cee867e799bbb62bddbbf951f5387e2c6e94f8``)
     - Superficial; 89 MB
     - Referencia adicional de SmolChat (§91): codificadores de embeddings
     - Sentence-Embeddings-Android (referencia nueva)

Otras adquisiciones sin clon: CLIP-Android, Segment-Anything-Android y Depth-Anything-Android se identificaron con ``git ls-remote`` y su ``README.md`` y ``LICENSE`` leídos en el commit fijado (§91, solo aplicabilidad); los corpus de evaluación, con la API y las fichas de Hugging Face y las páginas oficiales, sin descargar los corpus (las copias de las fichas estaban en ``/tmp/exp142/qualification`` y no se conservan, por ser de terceros; sus huellas SHA-256 abreviadas están en ``.agents/workspace/inference-qualification-research/results/dataset-card-hashes.txt``); los pesos de modelos, solo los autorizados al frente de voz, con su SHA-256 en su autoridad. Los repositorios privados que piden credenciales a ``git ls-remote`` (``off-grid-ai/shared`` y ``off-grid-ai/mobile-pro``, comprobados; ``desktop-pro``, ``operator-ui`` y ``executorch-speech``, citados por el escritorio) son una limitación concreta de Off Grid AI, no referencias aparte (tabla de inaccesibles).

Clases de referencias y lectura de las fichas (1.4.1, §14)
----------------------------------------------------------

Las tablas anteriores se conservan como estaban: son el registro histórico de la 1.0.0 a la 1.4.0. Desde la 1.4.1 cada referencia pertinente tiene, además, una ficha en una de siete clases. Una referencia que aparece en las tablas anteriores conserva allí su fila; su ficha la completa con los veinte campos del §14.

Campos de las fichas:

- **Identidad, revisión y disponibilidad** (campos 1 a 13): nombre e identidad del proyecto; URL de origen leída de ``git remote get-url origin`` (o de la fuente oficial cuando no hay repositorio); ubicación local; rama y commit completo; fecha del commit o versión; estado del árbol y profundidad del clon; disponibilidad de código, documentación y pruebas; licencia por componente cuando difiere.
- **Conocimiento y disposición** (campos 14 a 20): investigaciones existentes (la primera autoridad citada es la que preserva el conocimiento, campo 20); hallazgos con sus identificadores (VBP, PB, H, INF, MP y QF son los registros de hallazgos de las seis autoridades de investigación de la 1.4.1); aplicabilidad; restricciones; disposición de reutilización (según la «Disposición vigente de reutilización») y disposición de los hallazgos (§134); investigación adicional necesaria; profundidad aplicada en la 1.4.1 (§127).

Reglas de lectura:

- La identidad de una referencia es su URL de origen más su commit completo (o su versión y SHA-256 si no hay Git): la copia local puede desaparecer sin perderla (§14 y §17). Para recuperar una revisión basta ``git clone <URL>`` y ``git checkout <commit>``; los clones superficiales se recuperan con ``git fetch --depth 1 origin <commit>``.
- La disponibilidad de pruebas cuenta rutas de prueba por su nombre; no afirma que se hayan ejecutado. Las únicas ejecuciones son las de los experimentos citados en cada autoridad.
- La licencia se lee del archivo del propio repositorio o de la autoridad que la verificó; si un componente (pesos, binarios, datos, módulo) tiene otra, se indica. Una licencia recíproca, la falta de licencia o una licencia comercial no detienen la investigación (1.4.0, §116 a §120): delimitan qué se puede incorporar.
- «Profundidad (1.4.1; 1.4.2)»: *profunda* (prioridad de nivel 1 o ficha profunda en su autoridad), *especializada* (nivel 2), *comparativa* (nivel 3), *registro* (conocimiento anterior sin investigación nueva) o *inaccesible o no verificada*. Un valor sin versión es el de la 1.4.1; lo añadido en la 1.4.2 lleva «(1.4.2)». La 1.4.2 añade *solo aplicabilidad*: identidad y README leídos para decidir si la referencia responde a alguna necesidad, sin investigar su código.

Reglas añadidas en la 1.4.2 (§14):

- **Commit y árbol.** El commit es el objeto que identifica una revisión; el árbol (``git rev-parse <commit>^{tree}``) es el contenido de esa revisión. Cuando una ficha de la 1.4.2 registra ambos, la columna «Rama y commit» los escribe como «(commit; árbol ``…``)». La instrucción 1.4.2 llamó «árbol» a ``25ed01f…`` (OGAM) y a ``af1ad0a…`` (SmolChat-Android): son commits; sus árboles son ``4a7b299e…`` y ``b7d2e3c1…``.
- **Submódulos y dependencias.** La columna «Árbol y profundidad» registra los submódulos (``gitlink``) con su commit fijado y si están accesibles; «Código, documentación y pruebas» registra las dependencias pertinentes con su versión declarada.
- **Varias copias de una referencia.** Una segunda copia o una segunda revisión del mismo proyecto no es otra referencia: se añade a su ficha (como ya ocurría con omnivoice.cpp o Thyrox) y cuenta como repositorio o revisión adicional en las métricas.
- **Verificación.** Toda fila añadida o modificada en la 1.4.2 se comprobó el 2026-11-29 contra la copia local (``git remote get-url origin``, ``git rev-parse HEAD``, ``HEAD^{tree}``, ``git status --porcelain`` vacío) o, sin copia, con ``git ls-remote`` y el archivo leído en el commit fijado; la licencia se leyó del ``LICENSE``, ``NOTICE``, manifiesto o ficha correspondiente (§144), no de la propuesta del frente que la investigó.

Metodología, ingeniería y documentación (1.4.1)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Identidad, revisión y disponibilidad (campos 1 a 13)
   :header-rows: 1
   :widths: auto

   * - Referencia e identidad
     - Origen
     - Copia local
     - Rama y commit
     - Fecha o versión
     - Árbol y profundidad
     - Código, documentación y pruebas
     - Licencia
   * - **queued-media-downloader**. Predecesor de ehangor (Responsable)
     - ``https://github.com/NestorMonroy/queued-media-downloader.git``
     - ``/tmp/queued-media-downloader``
     - ``main`` en ``d40f2d1b621c53b7fa1f45beb4294aeff5154e93``
     - 2026-11-26
     - limpio; completo (114 commits)
     - Copia de trabajo completa; documentación: 173 rutas; pruebas: 71 rutas (por nombre, no ejecutadas)
     - The Unlicense (``LICENSE``)
   * - **kaupamex-docs**. Documentación metodológica del Responsable
     - ``https://github.com/jcg-admin/kaupamex-docs``
     - ``/tmp/kaupamex-docs``
     - ``feature/vm-x2hokp-orm-root`` en ``8fa9ef9bf46bf72ac2ffdb6468123b1a3e86cc4f``
     - 2026-11-24
     - limpio; completo (6248 commits)
     - Copia de trabajo completa; documentación: 6757 rutas; pruebas: 752 rutas (por nombre, no ejecutadas)
     - Sin archivo de licencia; material del Responsable (1.3.0, §38)
   * - **Thyrox**. Referencia de gestión, verificación y continuidad del Responsable; no es Provider
     - ``https://github.com/NestorMonroy/thyrox``
     - ``/tmp/thyrox``. Copias sin Git de ``src/`` y ``tests/``: ``/tmp/thyrox-dev`` y ``/tmp/thyrox-pcr`` (comprobadas por contenido el 2026-11-30: extracciones exactas de ``src/`` y ``tests/`` de ``59dfd02`` y ``5bc5c6b``, respectivamente; solo añaden ``__pycache__``; :ref:`análisis de Thyrox, §17.1 <knowledge-base-research-thyrox-analysis-17-evaluacion-diferencial-de-los-mecanismos-de-desarrollo-y-gestion>`. Hasta la 1.4.3 la procedencia figuraba «por fechas, inferencia»)
     - ``develop`` en ``59dfd027bc8a3103f121054c9e2ee11496850be7``; además ``feature/provider-consolidation-recovery`` ``5bc5c6b295c8b698eb036af748a14dfc45044807`` (1.1.1); ``5bc5c6b`` está en el almacén de objetos de ``/tmp/thyrox`` como rama remota de seguimiento, con historia hasta el injerto (9 892 commits), sin árbol de trabajo; se lee con ``git show`` y ``git archive`` (comprobado el 2026-11-30; registrado «sin clon» hasta la 1.4.3)
     - 2026-10-03
     - limpio; superficial (1 commit)
     - Copia de trabajo completa; documentación: 6533 rutas; pruebas: 3409 rutas (por nombre, no ejecutadas)
     - ``"license": "UNLICENSED"`` en ``package.json``; autorizado por el Responsable (1.3.0, §38)
   * - **Sphinx (documentación)**. Proyecto Sphinx, como referencia de organización documental
     - ``https://github.com/sphinx-doc/sphinx.git``
     - ``/tmp/sphinx``
     - ``master`` en ``035a07c32c3241fd3356f4d827800c1f88525272``
     - 2026-10-29; versión ``9.3.0`` beta declarada
     - limpio; superficial (1 commit)
     - Copia de trabajo completa; documentación: 528 rutas; pruebas: 1120 rutas (por nombre, no ejecutadas)
     - BSD-2-Clause (``LICENSE.rst``)
   * - **BABOK v3**. IIBA, *A Guide to the Business Analysis Body of Knowledge* v3
     - Copia entregada por el Responsable
     - ``/tmp/babok/BABOK_Guide_v3.pdf`` (SHA-256 ``66109762b5cb7ea2ae9a8f15447d4da26dcd88f23bc39dd5fb74254ffc434922``) y texto extraído ``babok.txt`` (SHA-256 ``4e4563209b9f6b0c084472a2f79e0a0ed507459cd9dad642de410a50b3087cf0``, 23 915 líneas)
     - —
     - v3
     - —
     - Documento
     - IIBA (derechos reservados)
   * - **PMBOK 8**. PMI, *The Standard for Project Management* y *PMBOK Guide*, 8.ª ed.
     - Copia entregada por el Responsable
     - ``/tmp/pmbok8/pmp-8th.pdf`` (SHA-256 ``7bdfd1235070523a8d237df90c72ec89c8169de880a6c8888aaed3dd58d08f0d``) y ``pmbok8.txt`` (SHA-256 ``5c53a6982f535a283d4e1096c2a07b1940a88acdf6a4aaab0c5346fef7a8e8bf``, 20 814 líneas)
     - —
     - 8.ª ed.
     - —
     - Documento
     - PMI (derechos reservados)
   * - ***UML en 24 horas***. Libro de UML (autor no legible en la copia OCR)
     - Copia entregada por el Responsable
     - ``/tmp/uml24-src/UMLen24hs--.pdf`` (SHA-256 ``e0bf0633e80332910dd47722c7aa58bcf512cca16c5da5e6715abeda802db5c8``, 383 páginas) y ``uml24.txt`` (SHA-256 ``72fc44c3d1b4abcb10e7d307f1a54a0563f57af4932cf7478b7e96dae4d5d16f``, 15 363 líneas)
     - —
     - —
     - —
     - Documento OCR
     - Derechos del titular
   * - **Guías de *clean code* y principios de nombres**. Material aportado por el Responsable
     - Distribuido con el proyecto (ADR-0025)
     - ``/tmp/yt-dlp-gui-clone/reference/{clean-code-guidelines,naming-principles}``
     - —
     - —
     - —
     - Documentos
     - Del Responsable
   * - **Corpus COSMIC**. Publicaciones de COSMIC
     - En ``kaupamex-docs``, ``source/base-cognitiva/cosmic/`` (13 textos)
     - ``/tmp/kaupamex-docs/source/base-cognitiva/cosmic/``
     - Ver ``kaupamex-docs`` en ``8fa9ef9bf46bf72ac2ffdb6468123b1a3e86cc4f``
     - Según cada publicación
     - limpio; Ver ``kaupamex-docs``
     - Documentos
     - Permiso de copia de COSMIC citando título, versión y fecha
   * - **RUP**. Rational Unified Process
     - —
     - **No disponible** en el entorno
     - —
     - —
     - —
     - Sin texto fuente
     - —
   * - **Documentación oficial de Android 17**. «Behavior changes» de developer.android.com
     - ``https://developer.android.com`` (consultada el 2026-11-26)
     - Sin copia local
     - —
     - 2026-11-26
     - —
     - Páginas web
     - Términos del sitio
   * - **Documentación oficial de plataformas y tiendas**. Google Play, App Store, Microsoft Store; en la 1.4.1 también Android (servicios en primer plano, 16 KB), Apple (``BGContinuedProcessingTask``, guías 2.5.2) y Windows (MSIX); en la 1.4.2 también Android (``ActivityManager.MemoryInfo``, gestión de memoria, límites de servicios en primer plano y sus tipos, ``WakeLock``, *wake locks* excesivos de Android vitals), Apple (``os_proc_available_memory``), páginas de manual de Linux (``proc_pid_smaps(5)``, ``mlock(2)``) y la documentación de CORS de Ktor
     - Sitios oficiales citados en cada tabla de la autoridad
     - Sin copia local
     - —
     - Consultada en su fecha (1.4.0; 2026-11-29 en la 1.4.1 y en la 1.4.2)
     - —
     - Páginas web
     - Términos de cada sitio
   * - **Espacio de análisis ``yt-dlp-gui-clone``**. Antecedente histórico propio, congelado (ADR-0001)
     - Sin Git propio
     - ``/tmp/yt-dlp-gui-clone`` (``doc/``, ``reference/``, ``scripts/``, ``sandbox/``, ``upstream/``; el contenido propio, conservado en ``.agents/workspace/predecessor-analysis-space/snapshot/``); ``sandbox/ffmpeg-release-9.0`` es un repositorio vacío (sin commits)
     - —
     - Contiene yt-dlp 2026.10.26, Kannagi y FFmpeg ``329157f5``
     - —
     - Documentos y clones anidados
     - Propio

**Textos extraídos de BABOK v3, PMBOK 8 y *UML en 24 horas*.** Las citas por línea de ``babok.txt``, ``pmbok8.txt`` y ``uml24.txt`` (en el análisis, los estándares y la base de conocimiento) se refieren a la extracción ``pdftotext -layout <pdf> <txt>`` de poppler 24.02.0 sobre el PDF identificado por su SHA-256 en la tabla. Comprobado el 2026-11-30 (instrucción 1.4.3, prueba de recuperación desde configuración limpia, propuesta P5): las tres extracciones se regeneran idénticas byte a byte. Los textos no se versionan porque las obras tienen derechos reservados; con el PDF entregado por el Responsable, la orden y la versión de poppler, cualquier cita por línea se puede verificar.

.. list-table:: Conocimiento y disposición (campos 14 a 20)
   :header-rows: 1
   :widths: auto

   * - Referencia
     - Investigación existente y autoridad
     - Hallazgos
     - Aplicabilidad
     - Restricciones
     - Reutilización y disposición
     - Investigación pendiente
     - Profundidad (1.4.1; 1.4.2)
   * - queued-media-downloader
     - :doc:`sucesión </project-management/succession/index>`; :ref:`análisis de requisitos, §5.1, §15 y §16 <requirements-requirements-analysis-51-referencias>`
     - Origen de todo el código, las pruebas y la documentación; requisitos del §5.1 (``14bd247``)
     - Antecedente directo
     - Ninguna; el clon no se modifica
     - Propio: copiar, trasladar y adaptar con procedencia
     - Ninguna
     - Registro (sin investigación nueva)
   * - kaupamex-docs
     - :doc:`análisis de kaupamex-docs </knowledge-base/research/kaupamex-analysis>`; :doc:`inventario de kaupamex-docs </knowledge-base/research/kaupamex-inventory>`
     - Modelado de negocios (unidad 4), corpus COSMIC, BPM CBOK secundario
     - Metodología
     - Ninguna
     - Propio: copiar, trasladar y adaptar con procedencia
     - Ninguna
     - Registro (sin investigación nueva)
   * - Thyrox
     - :doc:`análisis de Thyrox </knowledge-base/research/thyrox-analysis>`
     - Mecanismos de verificación, gobierno y automatización reutilizables (análisis §11 y §12)
     - Ingeniería del repositorio
     - Ninguna operativa; ``AGENTS.md``/``CLAUDE.md`` como datos
     - Propio: copiar, trasladar y adaptar con procedencia
     - Ninguna nueva en la 1.4.1
     - Registro (sin investigación nueva)
   * - Sphinx (documentación)
     - :doc:`análisis de Sphinx </knowledge-base/research/sphinx-analysis>`
     - Organización y gobierno de ``doc/``
     - Documentación
     - Conservar aviso
     - Permisiva: copiable o adaptable con aviso y atribución
     - Ninguna
     - Registro (sin investigación nueva)
   * - BABOK v3
     - :doc:`integración de marcos </knowledge-base/methodology/framework-integration>`
     - Técnicas 10.x; BACCM; análisis estratégico
     - Metodología
     - Parafrasear
     - Documento: se parafrasea y se cita
     - Ninguna
     - Registro (sin investigación nueva)
   * - PMBOK 8
     - :doc:`integración de marcos </knowledge-base/methodology/framework-integration>`; :doc:`gobierno </project-management/governance>`
     - Cadena entregables, resultados, beneficios
     - Gobierno
     - Parafrasear
     - Documento: se parafrasea y se cita
     - Ninguna
     - Registro (sin investigación nueva)
   * - *UML en 24 horas*
     - :doc:`GRAPPLE </knowledge-base/methodology/grapple>`
     - GRAPPLE y análisis del dominio
     - Modelado
     - Parafrasear; no reproducir figuras
     - Documento: se parafrasea y se cita
     - Identificar autor y edición
     - Registro (sin investigación nueva)
   * - Guías de *clean code* y principios de nombres
     - :doc:`material de referencia </knowledge-base/references/index>`
     - Convenciones de código
     - Ingeniería
     - Ninguna
     - Propio: copiar, trasladar y adaptar con procedencia
     - Ninguna
     - Registro (sin investigación nueva)
   * - Corpus COSMIC
     - :ref:`integración de marcos, §10 <knowledge-base-methodology-framework-integration-10-cosmic-24>`
     - Dimensionamiento funcional (``DEFER``)
     - Metodología
     - Citar título, versión y fecha
     - Documento: se parafrasea y se cita
     - Dimensionamiento diferido
     - Registro (sin investigación nueva)
   * - RUP
     - Adaptación ya documentada
     - —
     - Metodología
     - No se citan secciones
     - Documento: se parafrasea y se cita
     - Obtener texto fuente si se necesita
     - Inaccesible o no verificada
   * - Documentación oficial de Android 17
     - :doc:`LibVLCSharp y Android 17 </knowledge-base/research/libvlcsharp-android-17>`; :doc:`vlc-android y Android 17 </knowledge-base/research/vlc-android-android-17>`
     - Cambios de comportamiento de Android 17
     - Plataforma Android
     - Parafrasear
     - Documento: se parafrasea y se cita
     - Ninguna
     - Registro (sin investigación nueva)
   * - Documentación oficial de plataformas y tiendas
     - :ref:`modelo de negocio, §6 <business-business-model-and-case-6-mecanismos-de-cada-canal-documentacion-oficial>`; :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §9
     - MP-06 a MP-11, MP-16; 1.4.2: memoria disponible y presión por plataforma en :doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`; LD-06, LD-10 a LD-12 (servicios en primer plano, *wake locks*, CORS) en :doc:`ejecución entre dispositivos </knowledge-base/research/linked-device-execution-analysis>`
     - Distribución y ejecución por plataforma; memoria y continuidad en segundo plano
     - Parafrasear; vigencia cambiante
     - Documento: se parafrasea y se cita
     - MP-10 (descarga de pesos y guía 2.5.2) sin cualificar
     - Comparativa; comparativa (1.4.2)
   * - Espacio de análisis ``yt-dlp-gui-clone``
     - :ref:`análisis de requisitos, §5.1, §15 y §16 <requirements-requirements-analysis-51-referencias>`
     - Antecedente, no fuente vigente
     - Histórico
     - No se edita
     - Propio: copiar, trasladar y adaptar con procedencia
     - Ninguna
     - Registro (sin investigación nueva)

Multimedia y aplicaciones de obtención y producción (1.4.1)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Identidad, revisión y disponibilidad (campos 1 a 13)
   :header-rows: 1
   :widths: auto

   * - Referencia e identidad
     - Origen
     - Copia local
     - Rama y commit
     - Fecha o versión
     - Árbol y profundidad
     - Código, documentación y pruebas
     - Licencia
   * - **VoiceBlueprintPro**. DevTunaSoft, «local-first AI voice production suite»; referencia funcional principal (§23)
     - ``https://github.com/DevTunaSoft/VoiceBlueprintPro``
     - ``/tmp/VoiceBlueprintPro``
     - ``main`` en ``e9a2a637d8710dfa7106c988c50be9525ce6d768`` (commit; árbol ``f003788257e834423ddc3c95f0c9077d50997d66``)
     - 2026-11-22
     - limpio; completo (89 commits)
     - Copia de trabajo completa; documentación: 507 rutas; pruebas: 1953 rutas (por nombre, no ejecutadas)
     - Aplicación AGPL-3.0-only; ``omnivoice/`` Apache-2.0; pesos con licencia por modelo (NLLB y OmniVoice no comerciales en su inventario de modelos); 17 avisos nativos, incluido GPL-3.0 de eSpeak NG
   * - **VoiceStudio**. debpalash, origen de VoiceBlueprintPro (separado el 2026-11-09)
     - ``https://github.com/debpalash/VoiceStudio.git``
     - ``/tmp/VoiceStudio``. Documentos borrados copiados en ``/tmp/ref-history/VoiceStudio`` (borrados en ``8ca40db62``)
     - ``main`` en ``d9061408c20406dfb1b1cbb80450549533c70b0a``
     - 2026-11-26
     - limpio; completo (8419 commits)
     - Copia de trabajo completa; documentación: 324 rutas; pruebas: 2035 rutas (por nombre, no ejecutadas)
     - AGPL-3.0 (``LICENSE``; ``LICENSE-NOTICE.md``)
   * - **yt-dlp**. Motor de extracción y descarga (dependencia fijada, ADR-0002)
     - ``https://github.com/yt-dlp/yt-dlp``
     - ``/tmp/ytdlp-new/yt_dlp-2026.11.23`` (distribución de fuentes sin Git; ``.tar.gz`` SHA-256 ``1db83772a8de7855a2dab551a94d7f617c88629dfdf506531c06b369b47f88a4``); ``/tmp/yt-dlp-gui-clone/upstream/source/yt-dlp-2026.10.26`` (clon superficial) y su rueda en ``upstream/dist``
     - sdist 2026.11.23: etiqueta ``2026.11.23`` → ``6f73a8d1664a58cdef8c25f01ffb5ab9cf730408`` (``ls-remote``), ``RELEASE_GIT_HEAD`` ``696c0673e9e06bf50514a11e6796644771ce330e``; clon 2026.10.26: ``f264a6cbd1f630894da0f368df00f8aae50140e0``
     - 2026.11.23 (fijada); 2026.10.26 (espacio de análisis)
     - distribución íntegra (SHA-256); clon limpio; clon superficial
     - Código y pruebas en el sdist (``test/``)
     - The Unlicense
   * - **FFmpeg**. Proyecto FFmpeg; en ehangor, build gestionada de BtbN y fuentes como referencia
     - ``https://github.com/FFmpeg/FFmpeg`` (réplica; contribuciones en ``code.ffmpeg.org``)
     - ``/tmp/ref141/FFmpeg`` (1.4.1); ``/tmp/yt-dlp-gui-clone/upstream/source/ffmpeg-master`` (``329157f5853150baf378a224b9dc828602e9045a``, *sparse* de 17 archivos); build ``/tmp/ffdl/build.zip`` (SHA-256 ``e907b01fa4783913151237e37df2a10fa97d99a1598a021bf59d4ae62ffed4c0``, ``n9.0.2-39-g7adfbe40dc-win64-lgpl-shared``)
     - ``master`` en ``fd87ea0c4c26f2fa6d178c2c9654440a135019ac``; además ``329157f5853150baf378a224b9dc828602e9045a``; build ``n9.0.2-39-g7adfbe40dc`` (``autobuild-2026-10-31-12-59``)
     - 2026-11-28
     - limpio; superficial (1 commit); filtro ``blob:none``; *sparse*
     - Copia de trabajo parcial (938 de 11 407 archivos materializados); documentación: 121 rutas; pruebas: 6136 rutas (por nombre, no ejecutadas)
     - LGPL-2.1+; GPL-2.0+ con ``--enable-gpl``; v3 con ``--enable-version3``; no redistribuible con ``--enable-nonfree`` (``LICENSE.md``). Build gestionada: ``--enable-version3``, sin GPL ni *nonfree*
   * - **VLC**. VideoLAN, reproductor y libVLC
     - ``https://github.com/videolan/vlc`` (réplica de ``code.videolan.org``)
     - ``/tmp/ref141/vlc``
     - ``master`` en ``a75e766d82c461f3f5e8be7e91a8a2aaabc200c1`` (commit; árbol ``7f3e826d504a8edb20bbc035060f443278d6ad66``)
     - 2026-11-27; libVLC 4 en desarrollo (``LIBVLC_VERSION_MAJOR`` 4, ``include/vlc/libvlc_version.h``; 1.4.2)
     - limpio; superficial (1 commit); filtro ``blob:none``; *sparse*
     - Copia de trabajo parcial (546 de 5775 archivos materializados); documentación: 74 rutas; pruebas: 385 rutas (por nombre, no ejecutadas)
     - Aplicación GPL-2.0+; libVLC LGPL-2.1+ (``COPYING``, ``COPYING.LIB``); «de facto GPLv3» en algunas plataformas por dependencias
   * - **vlc-android**. VideoLAN, VLC para Android
     - ``https://github.com/videolan/vlc-android`` (réplica de ``code.videolan.org``)
     - ``/tmp/vlc-android``
     - ``master`` en ``17fbcc953672310797009931f5945fe4dfaf8c2c`` (commit; árbol ``715f9aba6788af270cfc643234820d6e1909ecfd``)
     - 2026-11-26
     - limpio; completo (18 448 commits)
     - Copia de trabajo completa; documentación: 8 rutas; pruebas: 80 rutas (por nombre, no ejecutadas); dependencias (1.4.2): libVLC 3.7.8 por omisión y 4.0.0-eap29 solo con ``forceVlc4`` (``build.gradle.kts``, líneas 13 y 24 a 26)
     - GPL-2.0 (``COPYING``); libVLC LGPL por Maven
   * - **vlc-ios**. VideoLAN, VLC para iOS
     - ``https://github.com/videolan/vlc-ios`` («official mirror»)
     - ``/tmp/ref141/vlc-ios``
     - ``master`` en ``f5be42843fee6a8c8e31b78be40c3261b3d75c9f``
     - 2026-11-27
     - limpio; superficial (1 commit); filtro ``blob:none``
     - Copia de trabajo completa; documentación: 7 rutas; pruebas: 15 rutas (por nombre, no ejecutadas)
     - GPL-2.0+ y MPL-2.0 (``COPYING``)
   * - **LibVLCSharp**. VideoLAN, enlace .NET de libVLC
     - ``https://github.com/videolan/libvlcsharp``
     - ``/tmp/libvlcsharp``. AAR extraído en ``/tmp/lvs-aar/{legacy,modern}.aar`` (idénticos, SHA-256 ``fb48473d…c367c9``)
     - ``3.x`` en ``dca4f533f705cc6de60874f3976b6a7939ac8d55`` (commit; árbol ``768f215449236c85a0bef61089f25366b1281b64``; contrato de libVLC 3 por eventos, 1.4.2); además ``master`` ``52cb7c5b871752c6beeb3f32984a294a72cc52c8`` (rama remota ya presente)
     - 2026-11-03
     - limpio; completo (1299 commits)
     - Copia de trabajo completa; documentación: 38 rutas; pruebas: 15 rutas (por nombre, no ejecutadas)
     - LGPL-2.1 (``LICENSE``)
   * - **mpv**. Reproductor mpv
     - ``https://github.com/mpv-player/mpv.git``
     - ``/tmp/ref141/mpv``
     - ``master`` en ``33b4c0511245924df90071f9302c4eb74b0282f8`` (commit; árbol ``3e50584ec9e195c6ebf396b141f0f5c424a03ed9``)
     - 2026-11-28
     - limpio; superficial (1 commit); filtro ``blob:none``
     - Copia de trabajo completa; documentación: 39 rutas; pruebas: 59 rutas (por nombre, no ejecutadas)
     - GPL-2.0+ por omisión; LGPL-2.1+ si se construye con ``-Dgpl=false`` (``Copyright``)
   * - **Kodi**. XBMC Foundation, Kodi
     - ``https://github.com/xbmc/xbmc.git``
     - ``/tmp/ref141/xbmc``
     - ``master`` en ``9fe38e1ee0e96e2c5ea0e4a553a7a9f1721c982e``
     - 2026-11-29
     - limpio; superficial (1 commit); filtro ``blob:none``; *sparse*
     - Copia de trabajo parcial (662 de 9965 archivos materializados); documentación: 83 rutas; pruebas: 656 rutas (por nombre, no ejecutadas)
     - GPL-2.0-or-later (``LICENSE.md``; otras en ``LICENSES/``)
   * - **Jellyfin**. Servidor multimedia Jellyfin
     - ``https://github.com/jellyfin/jellyfin.git``
     - ``/tmp/ref141/jellyfin``
     - ``master`` en ``51a3e2d462f9417ab9302b07e220b3eceb503143``
     - 2026-11-26
     - limpio; superficial (1 commit); filtro ``blob:none``
     - Copia de trabajo completa; documentación: 9 rutas; pruebas: 487 rutas (por nombre, no ejecutadas)
     - GPL-2.0 (``LICENSE``)
   * - **Opal (candidata no verificada)**. Candidato ``opal-mediaplayer`` de la colección Opal para SailfishOS; **identidad no verificada** como la «Opal» de la instrucción. 1.4.2: identidad del candidato verificada como ``Opal.MediaPlayer`` (``SPDX-PackageName`` de ``REUSE.toml``), módulo QML de reproducción con subtítulos para Sailfish OS, versión 1.0.11 (``CHANGELOG``, 2026-01-10)
     - ``https://codeberg.org/opal-sfos/opal-mediaplayer`` (``https://github.com/Pretty-SFOS/opal-mediaplayer``, mismo ``HEAD``)
     - ``/tmp/ref141/opal-mediaplayer``
     - ``main`` en ``eaf4ef12966c1153872ecb2dc559035a7907c366`` (commit; árbol ``af8c3dc46ac3660c2d07129256c747919d85bd35``; mismo ``HEAD`` en Codeberg y GitHub el 2026-11-29)
     - 2026-07-21
     - limpio; superficial (1 commit)
     - Copia de trabajo completa; documentación: 8 rutas; pruebas: 0 rutas (por nombre, no ejecutadas)
     - ``LicenseRef-NO-AI-1.0`` en todo el repositorio (``REUSE.toml``), más GPL-3.0-or-later, GFDL-1.3-or-later y CC-BY-SA-4.0
   * - **Seal**. JunkFood02, descargador Android sobre yt-dlp
     - ``https://github.com/JunkFood02/Seal``
     - ``/tmp/Seal``
     - ``main`` en ``5a4f5fb920e668424b4ffffa321d36f269c2e019``
     - 2026-11-25
     - limpio; completo (1443 commits)
     - Copia de trabajo completa; documentación: 19 rutas; pruebas: 2 rutas (por nombre, no ejecutadas)
     - GPL-3.0 (``LICENSE``)
   * - **VidBee**. nexmoe, descargador de escritorio
     - ``https://github.com/nexmoe/VidBee``
     - ``/tmp/VidBee``. ``/tmp/ref-new/VidBee`` duplicado superficial del mismo commit; ``/tmp/VidBee-d483045`` copia de ``apps/{cli,docs,extension}`` en ``d483045``
     - ``main`` en ``587f0d0f8f1865dbf08a23afa3e8a013f4ed99e8``; además ``d483045c2eb76acdacfb352481ab6d2516cfd24f`` (v1.3.11, histórico)
     - 2026-11-21
     - limpio; completo (343 commits)
     - Copia de trabajo completa; documentación: 33 rutas; pruebas: 1 rutas (por nombre, no ejecutadas)
     - MIT (``LICENSE``)
   * - **Ghost-Downloader-3**. XiaoYouChR, gestor de descargas
     - ``https://github.com/XiaoYouChR/Ghost-Downloader-3``
     - ``/tmp/Ghost-Downloader-3``. Documentos borrados copiados en ``/tmp/ref-history/GD3`` (``ce36b5de^``, ``9c176477^``)
     - ``main`` en ``b824a78faaa7cad4f33af8e6d165d7667beb712a``
     - 2026-11-25
     - limpio; completo (1805 commits)
     - Copia de trabajo completa; documentación: 50 rutas; pruebas: 77 rutas (por nombre, no ejecutadas)
     - GPL-3.0
   * - **YTDownload-2026**. VladimirMonin, descargador Python
     - ``https://github.com/VladimirMonin/YTDownload-2026.git``
     - ``/tmp/YTDownload-2026``
     - ``main`` en ``0abda8e2959b53561e8327f40c53118c944c94f8``
     - 2026-07-02
     - limpio; completo (33 commits)
     - Copia de trabajo completa; documentación: 61 rutas; pruebas: 13 rutas (por nombre, no ejecutadas)
     - **Sin licencia** (sin ``LICENSE``)
   * - **NewPipe**. TeamNewPipe, cliente Android
     - ``https://github.com/TeamNewPipe/NewPipe``
     - ``/tmp/gt-ref/NewPipe``
     - ``dev`` en ``62c87aa6b7556e260d5639da1d23240cfba17e6e``
     - 2026-11-24
     - limpio; completo (12 441 commits)
     - Copia de trabajo completa; documentación: 28 rutas; pruebas: 68 rutas (por nombre, no ejecutadas)
     - GPL-3.0
   * - **NewPipeExtractor**. TeamNewPipe, extractor
     - ``https://github.com/TeamNewPipe/NewPipeExtractor``
     - ``/tmp/gt-ref/NewPipeExtractor``
     - ``dev`` en ``ebc0b8c8b1e08300d54ce6413720b33695cd6075``
     - 2026-11-23
     - limpio; completo (3385 commits)
     - Copia de trabajo completa; documentación: 3 rutas; pruebas: 920 rutas (por nombre, no ejecutadas)
     - GPL-3.0
   * - **YTDLnis**. deniscerri, descargador Android
     - ``https://github.com/deniscerri/ytdlnis``
     - ``/tmp/ref-new/ytdlnis``
     - ``main`` en ``0c2fd4ebeb52dd21e9b679993bc944d07a519b3e``
     - 2026-11-24
     - limpio; completo (4783 commits)
     - Copia de trabajo completa; documentación: 15 rutas; pruebas: 3 rutas (por nombre, no ejecutadas)
     - GPL-3.0
   * - **Parabolic**. NickvisionApps, descargador de escritorio
     - ``https://github.com/NickvisionApps/Parabolic``
     - ``/tmp/ref-new/Parabolic``. Páginas de ayuda borradas copiadas en ``/tmp/ref-history/Parabolic-docs`` (``7cbeb47b^``)
     - ``main`` en ``1118e6a3abbf5ffc1f764c4c9781f98d4c0482d4``
     - 2026-06-28
     - limpio; completo (3832 commits)
     - Copia de trabajo completa; documentación: 4 rutas; pruebas: 0 rutas (por nombre, no ejecutadas)
     - MIT (``LICENSE``)
   * - **Open Video Downloader**. jely2002, ``youtube-dl-gui``
     - ``https://github.com/jely2002/youtube-dl-gui``
     - ``/tmp/ref-new/youtube-dl-gui``
     - ``main`` en ``c402ee39c0eabab68934c48f8b787ff37a1577b0``
     - 2026-08-01
     - limpio; completo (1064 commits)
     - Copia de trabajo completa; documentación: 18 rutas; pruebas: 54 rutas (por nombre, no ejecutadas)
     - AGPL-3.0-or-later
   * - **YoutubeDL (iOS)**. kewlbear, envoltorio iOS
     - ``https://github.com/kewlbear/YoutubeDL``
     - ``/tmp/ref-new/YoutubeDL``
     - ``main`` en ``6b5e506f78bda7c6cdfb9c24bf0f33b0d8edd58b``
     - 2023-07-30
     - limpio; completo (79 commits)
     - Copia de trabajo completa; documentación: 1 rutas; pruebas: 1 rutas (por nombre, no ejecutadas)
     - MIT
   * - **Kannagi yt-dlp-gui**. kannagi0303, interfaz de yt-dlp (README: ya no se mantiene)
     - ``https://github.com/kannagi0303/yt-dlp-gui.git``
     - ``/tmp/yt-dlp-gui-clone/upstream/source/yt-dlp-gui-kannagi``
     - ``master`` en ``ae44560c94fd85ee2b466b564f2a866ecaec1df5``
     - 2026-11-02
     - limpio; superficial (1 commit)
     - Copia de trabajo completa; documentación: 1 rutas; pruebas: 0 rutas (por nombre, no ejecutadas)
     - MIT (``LICENSE.txt``)
   * - **GreenTuber**. Derivado de NewPipe distribuido como APK modificado
     - Sin repositorio (APK entregados por el Responsable)
     - ``/tmp/GreenTuber-example/archive``: ``GreenTuber v0.2.0.3 Mod.apk`` (``07c43a78cae2eea44d460ef82fb049afe969dee89fc0e1dc4912df22dd0fbe07``), ``GreenTuber v0.2.0.4 (Premium).apk`` (``f5670fc2cbd670f8694ddaefa79578efb001a94839a9b35ea54fb25f960ebd92``), ``greentuber.apk`` (``f72b9f1bae2d58e4b91651bd4ca410fa60f11d6915510515ffe88ef6861bb32c``); desempaquetado y ``ANALISIS.md``
     - —
     - 0.2.0.3 y 0.2.0.4
     - Binarios
     - Sin código fuente; análisis estático de APK
     - Desconocida

.. list-table:: Conocimiento y disposición (campos 14 a 20)
   :header-rows: 1
   :widths: auto

   * - Referencia
     - Investigación existente y autoridad
     - Hallazgos
     - Aplicabilidad
     - Restricciones
     - Reutilización y disposición
     - Investigación pendiente
     - Profundidad (1.4.1; 1.4.2)
   * - VoiceBlueprintPro
     - :doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>` (autoridad); :ref:`análisis de requisitos, §5.1, §15 y §16 <requirements-requirements-analysis-51-referencias>`; :ref:`interesados y necesidades, §8 <business-stakeholders-and-needs-8-organizacion-en-productos-de-referencia>`
     - VBP-01 a VBP-25 (transcripción independiente, traducción por propósito, pedido inmutable y checkpoint en Android, revisiones por contador); INF-04, INF-08, INF-22; MP-07, MP-13; 1.4.2: SP-06 (sigue siendo la referencia de audio persistente frente a la voz conversacional de OGAM); SC-JNI-01, contraste de nombres JNI (``NativeBridge`` y ``NativeMp3Bridge`` sin ``RegisterNatives`` ni alias) en :doc:`SmolChat-Android </knowledge-base/research/smolchat-android-analysis>`, §17; licencia reverificada (``LICENSE`` AGPL-3.0, ``NOTICE``: ``omnivoice/`` Apache-2.0)
     - Referencia funcional principal de los cinco dominios
     - AGPL en la aplicación; pesos no comerciales; inferencia móvil no corroborada (VBP-20)
     - Recíproca: conocimiento, comportamiento, contratos y pruebas como evidencia; incorporar código exige cumplir la licencia del componente; hallazgos ``EXTENDS_EXISTING`` y ``NEW_CANDIDATE``
     - Ejecutar pruebas puras aisladas; integración iOS; evaluación de naturalidad del doblaje
     - Profunda; registro (1.4.2)
   * - VoiceStudio
     - :ref:`análisis de requisitos, §5.1, §15 y §16 <requirements-requirements-analysis-51-referencias>`; :ref:`interesados y necesidades, §8 <business-stakeholders-and-needs-8-organizacion-en-productos-de-referencia>`; atribución histórica en :doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §1.1
     - Importación desde URL, cola por lotes, fallos; VBP-23 (cola GPU serial)
     - Dominio compartido
     - AGPL
     - Recíproca: conocimiento, comportamiento, contratos y pruebas como evidencia; incorporar código exige cumplir la licencia del componente
     - Comparar ``dub_resume.py`` con el checkpoint de VoiceBlueprintPro Android
     - Comparativa
   * - yt-dlp
     - :doc:`registro de dependencias </engineering/dependency-register>`; :ref:`análisis de requisitos, §5.1, §15 y §16 <requirements-requirements-analysis-51-referencias>`; :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`
     - PB-02, PB-13, PB-15 (incrusta subtítulos reemplazando el original); INF-20 (solo los medios se reanudan); MP-17
     - Dependencia en uso
     - Ninguna
     - Permisiva: copiable o adaptable con aviso y atribución; ``ALREADY_COVERED``
     - Ninguna nueva
     - Comparativa
   * - FFmpeg
     - :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §7 y §8; :ref:`análisis de requisitos, §5.1, §15 y §16 <requirements-requirements-analysis-51-referencias>`; ADR-0038, ADR-0039
     - PB-01, PB-02, PB-11 a PB-13, PB-16 a PB-18 (*streamcopy*, ``mov_text``, aceleradores, ``librubberband`` GPL); INF-20; MP-15
     - Operaciones multimedia del producto
     - La licencia depende de las opciones de construcción
     - Recíproca: conocimiento, comportamiento, contratos y pruebas como evidencia; incorporar código exige cumplir la licencia del componente (LGPL/GPL según construcción); ``EXTENDS_EXISTING``
     - Windows con build gestionada; ``atempo``/``amix``; ciclo de distribución de otros artefactos (MP-15)
     - Especializada
   * - VLC
     - :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §2; :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`
     - PB-03, PB-04, PB-05, PB-07, PB-13 (pistas externas, dos subtítulos, estado por contenido); 1.4.2: PB-26 a PB-28 (retrollamadas de libVLC 4, ``watch_time``, posicionamiento rápido o preciso)
     - Contrato de reproducción multilingüe
     - GPL/LGPL; libVLC 4 no estable en Android ni en iOS (PB-28)
     - Recíproca: conocimiento, comportamiento, contratos y pruebas como evidencia; incorporar código exige cumplir la licencia del componente; ``EXTENDS_EXISTING``
     - API de reproducción por plataforma; evaluar contra la versión estable de cada plataforma
     - Especializada; especializada (1.4.2)
   * - vlc-android
     - :doc:`vlc-android y Android 17 </knowledge-base/research/vlc-android-android-17>`; :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`; :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`
     - PB-05, PB-07, PB-08 (pistas externas persistidas por medio, con prueba); 1.4.2: PB-28 (libVLC 3.7.8 por omisión)
     - Persistencia de pistas y preferencia de idioma
     - GPL-2.0
     - Recíproca: conocimiento, comportamiento, contratos y pruebas como evidencia; incorporar código exige cumplir la licencia del componente
     - Ninguna nueva
     - Especializada; especializada (1.4.2)
   * - vlc-ios
     - :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`; :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`
     - PB-03, PB-07
     - Confirmación en iOS
     - GPL/MPL
     - Recíproca: conocimiento, comportamiento, contratos y pruebas como evidencia; incorporar código exige cumplir la licencia del componente
     - Ninguna
     - Especializada
   * - LibVLCSharp
     - :doc:`LibVLCSharp y Android 17 </knowledge-base/research/libvlcsharp-android-17>`; :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`; :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`
     - PB-03; 1.4.2: PB-27 y PB-28 (eventos de .NET sobre libVLC 3)
     - Contrato .NET de libVLC
     - LGPL-2.1
     - Recíproca: conocimiento, comportamiento, contratos y pruebas como evidencia; incorporar código exige cumplir la licencia del componente
     - Ninguna nueva
     - Especializada; especializada (1.4.2)
   * - mpv
     - :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`
     - PB-03, PB-04, PB-05, PB-07, PB-09, PB-13 (subtítulo secundario, salto entre eventos); 1.4.2: PB-26, PB-27 y PB-29 (``libmpv``: ``client.h``, ``render.h``, ``libmpv.rst``, ``ipc.rst``)
     - Contrato documentado más explícito
     - GPL/LGPL según construcción; IPC JSON declarado inseguro (PB-29): solo control local
     - Recíproca: conocimiento, comportamiento, contratos y pruebas como evidencia; incorporar código exige cumplir la licencia del componente
     - Ninguna (``libmpv`` leído en la 1.4.2)
     - Especializada; especializada (1.4.2)
   * - Kodi
     - :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`
     - PB-03, PB-05, PB-06, PB-24
     - Cambio de pista conservando la posición
     - GPL-2.0+
     - Recíproca: conocimiento, comportamiento, contratos y pruebas como evidencia; incorporar código exige cumplir la licencia del componente
     - Ninguna
     - Comparativa
   * - Jellyfin
     - :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`
     - PB-14, PB-22 (reproducción directa, remultiplexación, transcodificación)
     - Vocabulario, no mecanismo
     - GPL-2.0
     - Recíproca: conocimiento, comportamiento, contratos y pruebas como evidencia; incorporar código exige cumplir la licencia del componente; ``NOT_APPLICABLE`` como mecanismo
     - Ninguna
     - Comparativa
   * - Opal (candidata no verificada)
     - :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`
     - PB-23; 1.4.2: PB-37 (identidad del candidato verificada; correspondencia con la instrucción no verificable)
     - Mínima: Sailfish OS no es plataforma objetivo
     - Cláusula NO-AI (prohíbe entrenamiento y minería de textos y datos) sobre todo el repositorio; código QML GPL-3.0-or-later (dos archivos GPL-3.0-or-later OR AGPL-3.0-or-later, solo metadatos SPDX); identidad dudosa
     - No se inspecciona código; ``UNVERIFIED`` (correspondencia con la «Opal» de la instrucción); ``NOT_APPLICABLE`` como referencia funcional (1.4.2)
     - Decisión del Responsable sobre la identidad (D141-09)
     - Especializada; especializada (1.4.2)
   * - Seal
     - :ref:`análisis de requisitos, §5.1, §15 y §16 <requirements-requirements-analysis-51-referencias>`; :ref:`interesados y necesidades, §8 <business-stakeholders-and-needs-8-organizacion-en-productos-de-referencia>`; :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`
     - Identidad de tarea, subcarpetas; opciones de pistas y subtítulos (1.4.1)
     - Obtención
     - GPL-3.0
     - Recíproca: conocimiento, comportamiento, contratos y pruebas como evidencia; incorporar código exige cumplir la licencia del componente
     - Ninguna
     - Comparativa
   * - VidBee
     - :ref:`análisis de requisitos, §5.1, §15 y §16 <requirements-requirements-analysis-51-referencias>`; :ref:`interesados y necesidades, §8 <business-stakeholders-and-needs-8-organizacion-en-productos-de-referencia>`
     - Tareas derivadas hijas; procedencia; protocolo ``vidbee://`` y CLI (histórico)
     - Obtención y organización
     - Ninguna
     - Permisiva: copiable o adaptable con aviso y atribución
     - Ninguna
     - Comparativa
   * - Ghost-Downloader-3
     - :ref:`análisis de requisitos, §5.1, §15 y §16 <requirements-requirements-analysis-51-referencias>`; :ref:`interesados y necesidades, §8 <business-stakeholders-and-needs-8-organizacion-en-productos-de-referencia>`
     - Pasos y archivos de una tarea; Android con Chaquopy en HEAD
     - Obtención
     - GPL-3.0
     - Recíproca: conocimiento, comportamiento, contratos y pruebas como evidencia; incorporar código exige cumplir la licencia del componente
     - Ninguna
     - Comparativa
   * - YTDownload-2026
     - :ref:`análisis de requisitos, §5.1, §15 y §16 <requirements-requirements-analysis-51-referencias>`
     - Historial con resultados tipados; guía de YouTube 2026
     - Obtención
     - Sin licencia
     - Sin licencia o comercial: solo conocimiento; no se copia la expresión
     - Ninguna
     - Comparativa
   * - NewPipe
     - :ref:`análisis de requisitos, §5.1, §15 y §16 <requirements-requirements-analysis-51-referencias>`; :ref:`interesados y necesidades, §8 <business-stakeholders-and-needs-8-organizacion-en-productos-de-referencia>`
     - Listas locales con tabla de unión; grupos de suscripciones
     - Organización
     - GPL-3.0
     - Recíproca: conocimiento, comportamiento, contratos y pruebas como evidencia; incorporar código exige cumplir la licencia del componente
     - Ninguna
     - Comparativa
   * - NewPipeExtractor
     - :ref:`análisis de requisitos, §5.1, §15 y §16 <requirements-requirements-analysis-51-referencias>`
     - Extracción (contraste con yt-dlp)
     - Obtención
     - GPL-3.0
     - Recíproca: conocimiento, comportamiento, contratos y pruebas como evidencia; incorporar código exige cumplir la licencia del componente
     - Ninguna
     - Comparativa
   * - YTDLnis
     - :ref:`análisis de requisitos, §5.1, §15 y §16 <requirements-requirements-analysis-51-referencias>`; :ref:`interesados y necesidades, §8 <business-stakeholders-and-needs-8-organizacion-en-productos-de-referencia>`
     - Estados ``Saved`` y ``Duplicate``; historial que borraba carpetas
     - Obtención
     - GPL-3.0
     - Recíproca: conocimiento, comportamiento, contratos y pruebas como evidencia; incorporar código exige cumplir la licencia del componente
     - Ninguna
     - Comparativa
   * - Parabolic
     - :ref:`análisis de requisitos, §5.1, §15 y §16 <requirements-requirements-analysis-51-referencias>`; :ref:`interesados y necesidades, §8 <business-stakeholders-and-needs-8-organizacion-en-productos-de-referencia>`
     - Descubrimiento antes del trabajo; exportación de listas
     - Obtención
     - Ninguna
     - Permisiva: copiable o adaptable con aviso y atribución
     - Ninguna
     - Comparativa
   * - Open Video Downloader
     - :ref:`análisis de requisitos, §5.1, §15 y §16 <requirements-requirements-analysis-51-referencias>`; :ref:`interesados y necesidades, §8 <business-stakeholders-and-needs-8-organizacion-en-productos-de-referencia>`
     - Grupo de una playlist como unidad de trabajo
     - Obtención
     - AGPL
     - Recíproca: conocimiento, comportamiento, contratos y pruebas como evidencia; incorporar código exige cumplir la licencia del componente
     - Ninguna
     - Comparativa
   * - YoutubeDL (iOS)
     - :ref:`análisis de requisitos, §5.1, §15 y §16 <requirements-requirements-analysis-51-referencias>`
     - Sin uso nuevo
     - Obtención en iOS
     - Ninguna
     - Permisiva: copiable o adaptable con aviso y atribución
     - La librería ``YoutubeDL-iOS`` 0.0.7 no se obtuvo
     - Comparativa
   * - Kannagi yt-dlp-gui
     - :ref:`análisis de requisitos, §5.1, §15 y §16 <requirements-requirements-analysis-51-referencias>`
     - Envoltorios de DLP y FFmpeg; cookies
     - Histórico
     - Ninguna
     - Permisiva: copiable o adaptable con aviso y atribución
     - Ninguna
     - Comparativa
   * - GreenTuber
     - :ref:`análisis de requisitos, §5.1, §15 y §16 <requirements-requirements-analysis-51-referencias>`
     - Diferencial 0.2.0.3/0.2.0.4 (§15.2)
     - Solo análisis estático
     - Licencia desconocida; no se instala ni ejecuta
     - Sin licencia o comercial: solo conocimiento; no se copia la expresión
     - Ninguna
     - Comparativa

Inteligencia artificial local: aplicaciones (1.4.1)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Identidad, revisión y disponibilidad (campos 1 a 13)
   :header-rows: 1
   :widths: auto

   * - Referencia e identidad
     - Origen
     - Copia local
     - Rama y commit
     - Fecha o versión
     - Árbol y profundidad
     - Código, documentación y pruebas
     - Licencia
   * - **PocketPal AI**. a-ghorbani, app React Native (Android, iOS), versión 1.24.0
     - ``https://github.com/a-ghorbani/pocketpal-ai``
     - ``/tmp/ref141/pocketpal-ai``
     - ``main`` en ``25b1c1c495c8a280e5579b4ddd670c2587ddbea2`` (commit; árbol ``7664e6306a9df25b0a09dd1324d4173f9a61d99e``)
     - 2026-11-25
     - limpio; superficial (1 commit); filtro ``blob:limit=5242880``
     - Copia de trabajo completa; documentación: 18 rutas; pruebas: 513 rutas (por nombre, no ejecutadas); dependencias parcheadas con ``patch-package`` (1.4.2, ``patches/``): ``llama.rn`` 0.13.0-rc.11, ``whisper.rn`` 0.7.4, ``onnxruntime-react-native`` 1.24.3
     - MIT
   * - **``llama.rn``**. mybigday, enlace React Native de llama.cpp (dependencia examinada de PocketPal AI)
     - ``https://github.com/mybigday/llama.rn``
     - ``/tmp/ref141/llama.rn``
     - ``main`` en ``a8b691b5be592ab540265f0d528d8f0c9ed7ce68`` (commit; árbol ``60e853e8a5cd3339be27d68f33ff3e576df7f471``)
     - 2026-11-17; ``package.json`` 0.13.0-rc.12
     - limpio; superficial (1 commit); filtro ``blob:none``; *sparse*
     - Copia de trabajo parcial (36 de 2179 archivos materializados); documentación: 25 rutas; pruebas: 43 rutas (por nombre, no ejecutadas); dependencias (1.4.2): copia parcheada de llama.cpp en ``vendor/llama.cpp`` (``scripts/bootstrap.sh``, ``scripts/sync-vendor.sh``), con OpenCL y ``codec.cpp`` vendorizados. OGAM usa la publicación ``@ogai/llama.rn`` 0.13.0-b12722 (MIT en su *lockfile*)
     - MIT (``LICENSE`` en el árbol, «Copyright (c) 2023 Jhen-Jie Hong»; reverificada en la 1.4.2); ``vendor/`` con sus propias licencias
   * - **Google AI Edge Gallery**. Google, galería de IA en el dispositivo (código público solo Android)
     - ``https://github.com/google-ai-edge/gallery``
     - ``/tmp/ref141/google-ai-edge-gallery``
     - ``main`` en ``e4624ebf590d9b20da531f4f60b0a03f03609321`` (commit; árbol ``67f945b6c9d72efc1e702a0847dc8ea8655930f3``)
     - 2026-11-27
     - limpio; superficial (1 commit); filtro ``blob:limit=5242880``
     - Copia de trabajo completa; documentación: 38 rutas; pruebas: 0 rutas (por nombre, no ejecutadas)
     - Apache-2.0
   * - **Layla**. Layla Network Pty Ltd, app comercial
     - ``https://www.layla-network.ai/`` (no accesible); App Store ``id6456886656``, versión 7.7.1
     - Sin copia
     - —
     - 7.7.1 (ficha)
     - —
     - Sin código ni documentación técnica
     - Comercial
   * - **Off Grid AI**. off-grid-ai, OGAM (Android, iOS), versión 0.0.128
     - ``https://github.com/off-grid-ai/OGAM``
     - ``/tmp/ref141/OGAM``; historial de commits sin árboles ni contenidos en ``/tmp/ref142/ogam-history`` (*bare*, ``--filter=tree:0``, 7488 commits; 1.4.2)
     - ``main`` en ``25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90`` (commit; árbol ``4a7b299efe5490a8c035403dfba3bc413be1c423``; la instrucción 1.4.2 lo llamó «árbol»)
     - 2026-11-28
     - limpio; superficial (1 commit); filtro ``blob:limit=5242880`` configurado, aunque la copia contiene blobs mayores (``all-MiniLM-L6-v2-Q8_0.gguf`` de 25 MB, bibliotecas QNN de 12 MB): se obtuvieron al materializar la copia (inferencia sobre el mecanismo del clon parcial). 1.4.2: 4038 entradas = 3561 blobs + 476 árboles + submódulo ``pro`` → ``off-grid-ai/mobile-pro`` en ``1674d818014776596a83e3427c20fea2d423a277`` (privado: ``git ls-remote`` pide credenciales)
     - Copia de trabajo completa; documentación: 967 rutas; pruebas: 1220 rutas (por nombre, no ejecutadas). Dependencias (1.4.2, ``package.json`` y ``package-lock.json``): doce paquetes ``@offgrid/*`` (``design``, ``failures``, ``features``, ``i18n``, ``models``, ``notes``, ``notes-editor``, ``rag``, ``speech``, ``sync``, ``ui``, ``writing``) como ``file:../shared/packages/*`` del repositorio privado ``off-grid-ai/shared``, más ``@offgrid/automation`` como dependencia de ``sync``; ``@ogai/llama.rn`` 0.13.0-b12722, ``whisper.rn`` 0.7.4, ``react-native-executorch`` 0.11.1, ``litertlm-android`` 0.20.0
     - MIT (código del repositorio; ``LICENSE``, «Copyright (c) 2026 Mohammed Ali Chherawalla»). 1.4.2, por componente: los doce ``@offgrid/*`` AGPL-3.0-only (declarado en ``package-lock.json``; ``automation`` sin licencia declarada allí); ``llama.rn``, ``whisper.rn`` y ``react-native-executorch`` MIT (*lockfile*); ``qnnlibs/`` (22 bibliotecas QNN y HTP) y ``ggml-hexagon/`` (cinco ``libggml-htp``) **sin licencia ni procedencia** en el árbol; ``native/video/RUNTIME-LICENSE`` MIT (stable-diffusion.cpp); modelo LFM3-VL-2B con LFM Open License v1.0; ``all-MiniLM-L6-v2-Q8_0.gguf`` y ``nsfw_384_xnnpack_fp32.pte`` derivados de modelos Apache-2.0, sin procedencia registrada en el árbol para el primero (tabla de licencias)
   * - **Off Grid AI Desktop**. off-grid-ai, aplicación de escritorio (macOS, Windows, Linux; Electron), versión 0.0.61 (1.4.2)
     - ``https://github.com/off-grid-ai/desktop``; ``https://github.com/off-grid-ai/OGAD`` (enlazado desde el README para las publicaciones) devuelve el mismo ``HEAD`` con ``git ls-remote`` el 2026-11-29
     - ``/tmp/ref142/ogam-desktop``
     - ``main`` en ``fe1b086f7cb9855928287dd056614c59d5c9537d`` (commit; árbol ``6f885c17fd8ebac1ce21403f2d3527b7d6df91f9``)
     - 2026-11-27
     - limpio; superficial (1 commit); sin filtro; 3530 entradas = 3250 blobs + 279 árboles + submódulo ``pro`` → ``off-grid-ai/desktop-pro`` en ``3abd368077b13064f60942b8794386bec5e337c1`` (privado)
     - Copia de trabajo completa (1,3 GB por capturas). Dependencias: catorce ``@offgrid/*`` de ``shared`` (los doce de la móvil más ``automation`` y ``use``), ``@offgrid/clipboard`` propio, ``@offgrid/executorch-speech`` (``file:../executorch-speech``) y ``@offgrid/operator-ui`` (repositorio Git privado en ``41d375bf066769e685f9e09a0b4022094b5b6861``); ``onnxruntime-node`` 1.30.0, ``kokoro-js`` 1.2.1, ``@huggingface/transformers`` 4.3.2; motores fijados con SHA-256 en ``resources/engine-pins.json`` (llama.cpp ``b12810``, bifurcación Prism ``prism-b12232-f702476``, stable-diffusion.cpp ``master-1127-79dc7ca``, whisper.cpp v1.9.5, sherpa-onnx v2.0.3, FFmpeg n9.0.2, MLX 0.32.4)
     - AGPL-3.0 (``LICENSE``; ``package.json``: ``AGPL-3.0-only``); motores fijados con sus licencias upstream
   * - **Open Edge AI**. open-edge-ai-app, core-app
     - ``https://github.com/open-edge-ai-app/core-app``
     - ``/tmp/ref141/open-edge-ai-core-app``
     - ``main`` en ``345a9218f306a1aa9fdcb446fd4c98e258182a98``
     - 2026-05-22
     - limpio; superficial (1 commit); filtro ``blob:limit=5242880``
     - Copia de trabajo completa; documentación: 22 rutas; pruebas: 8 rutas (por nombre, no ejecutadas)
     - MIT
   * - **SmolChat**. shubham0204, SmolChat-Android
     - ``https://github.com/shubham0204/SmolChat-Android``
     - ``/tmp/ref141/SmolChat-Android``
     - ``main`` en ``af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3`` (commit; árbol ``b7d2e3c1db51c22fdcdbe0675530d83228cc2494``; la instrucción 1.4.2 lo llamó «árbol»)
     - 2026-11-15
     - limpio; superficial (1 commit); filtro ``blob:limit=5242880``. 1.4.2: 333 entradas = 234 blobs + 97 árboles + 2 submódulos no inicializados: ``external/llama.cpp`` → ``0ec4027a2a0183de87c007069adddc06e665f7de`` y ``external/cpu_features`` → ``4539c9bfc334f65acdf9db346a7411b789bd542a`` (adquiridos en ``/tmp/ref142``)
     - Copia de trabajo completa; documentación: 7 rutas; pruebas: 4 rutas (por nombre, no ejecutadas). Dependencias (1.4.2): llama.cpp y GGML por submódulo, cpu_features, ``moonshine-voice`` 0.0.56, Ktor 3.0.2 (servidor), Ketch 2.0.5 (descargas)
     - Apache-2.0 (reverificada en la 1.4.2); submódulos MIT (llama.cpp) y Apache-2.0 (cpu_features); los modelos Moonshine que descarga, con licencia propia (abajo)
   * - **Android-Document-QA**. shubham0204, app Android de preguntas sobre documentos con RAG (1.4.2)
     - ``https://github.com/shubham0204/Android-Document-QA.git``
     - ``/tmp/ref142/Android-Document-QA``
     - ``main`` en ``e9d340357fae749134fd9443a5921e1a1add305a`` (commit; árbol ``fbe2ecb12434093b3c10b8e75879aa15e8259a39``)
     - 2026-01-03
     - limpio; superficial (1 commit); sin filtro; sin submódulos
     - Copia de trabajo completa (193 MB; incluye ``all-MiniLM-L6-V2.onnx`` de 90 MB y ``sentence_embeddings.aar``); pruebas: 0 rutas. Dependencias: ``onnxruntime-android`` 1.17.0, ObjectBox 4.2.0, MediaPipe ``tasks-genai`` 0.10.29
     - Apache-2.0 (``LICENSE``)
   * - **CLIP-Android**. shubham0204 (1.4.2)
     - ``https://github.com/shubham0204/CLIP-Android``
     - Sin copia (``git ls-remote``; ``README.md`` y ``LICENSE`` leídos en el commit)
     - ``HEAD`` en ``34f81394847d1fd2fcb9ed5367d48005f5bdddfd``
     - 2026-11-29 (consulta)
     - —
     - Solo README
     - Apache-2.0 (``LICENSE`` en el commit)
   * - **Segment-Anything-Android**. shubham0204 (1.4.2)
     - ``https://github.com/shubham0204/Segment-Anything-Android``
     - Sin copia (``git ls-remote``; ``README.md`` y ``LICENSE`` leídos en el commit)
     - ``HEAD`` en ``5efe3b59b5478c5f3bcd62cda062e95554c53936``
     - 2026-11-29 (consulta)
     - —
     - Solo README
     - Apache-2.0 (``LICENSE`` en el commit)
   * - **Depth-Anything-Android**. shubham0204 (1.4.2)
     - ``https://github.com/shubham0204/Depth-Anything-Android``
     - Sin copia (``git ls-remote``; ``README.md`` y ``LICENSE`` leídos en el commit)
     - ``HEAD`` en ``f4adf9918b13db754fcf83fd7d8553f8f6d55b58``
     - 2026-11-29 (consulta)
     - —
     - Solo README
     - Apache-2.0 (``LICENSE`` en el commit)
   * - **ChatterUI**. Vali-98, versión 0.8.8 (Android)
     - ``https://github.com/Vali-98/ChatterUI``
     - ``/tmp/ref141/ChatterUI``
     - ``master`` en ``1753a4ab86d8e78aa0b7985ab7ffd5bae1571dcb``
     - 2026-10-01
     - limpio; superficial (1 commit); filtro ``blob:limit=5242880``
     - Copia de trabajo completa; documentación: 6 rutas; pruebas: 1 rutas (por nombre, no ejecutadas)
     - AGPL-3.0
   * - **OfflineLLM**. jegly, Android
     - ``https://github.com/jegly/OfflineLLM``
     - ``/tmp/ref141/OfflineLLM``
     - ``main`` en ``e4ecda77f49fd014de4231b15c3413bc3b3ae4fb``
     - 2026-11-26
     - limpio; superficial (1 commit); filtro ``blob:limit=5242880``
     - Copia de trabajo completa; documentación: 2 rutas; pruebas: 0 rutas (por nombre, no ejecutadas)
     - Apache-2.0 (precedida de un rótulo ASCII)
   * - **Local-LLM**. Leo00703, bifurcación declarada de ``andriydruk/LMPlayground``
     - ``https://github.com/Leo00703/Local-LLM``
     - ``/tmp/ref141/Local-LLM``
     - ``main`` en ``1fcd95b26fa5d02016d90f5876f2da841d44c5f6``
     - 2026-11-10
     - limpio; superficial (1 commit); filtro ``blob:limit=5242880``
     - Copia de trabajo completa; documentación: 23 rutas; pruebas: 43 rutas (por nombre, no ejecutadas)
     - MIT (titular del original)
   * - **PrismLocal**. gthgomez, Android
     - ``https://github.com/gthgomez/PrismLocal``
     - ``/tmp/ref141/PrismLocal``
     - ``main`` en ``c827d2e0cab1743ed23efe5e0eabe98195b86a54``
     - 2026-11-26
     - limpio; superficial (1 commit); filtro ``blob:limit=5242880``
     - Copia de trabajo completa; documentación: 46 rutas; pruebas: 129 rutas (por nombre, no ejecutadas)
     - Apache-2.0; llama.cpp vendorizado MIT
   * - **AiPaca**. dojekon, Android ``arm64-v8a``
     - ``https://github.com/dojekon/AIPaca``
     - ``/tmp/ref141/AIPaca``
     - ``main`` en ``b0bb7d39ab7af5e7df0a3397e4218f2ac1906e41``
     - 2026-11-02
     - limpio; superficial (1 commit); filtro ``blob:limit=5242880``
     - Copia de trabajo completa; documentación: 7 rutas; pruebas: 68 rutas (por nombre, no ejecutadas)
     - GPL-3.0-or-later
   * - **Pocket LLM**. dineshsoudagar, local-llms-on-android
     - ``https://github.com/dineshsoudagar/local-llms-on-android``
     - ``/tmp/ref141/local-llms-on-android``
     - ``main`` en ``d3088b86cace6cf6c6a8fbec2d5301447aa4c026``
     - 2026-11-25
     - limpio; superficial (1 commit); filtro ``blob:limit=5242880``
     - Copia de trabajo completa; documentación: 12 rutas; pruebas: 23 rutas (por nombre, no ejecutadas)
     - MIT; herramientas Pro de Google Play no públicas
   * - **HushAI**. hushai-app, Android
     - ``https://github.com/hushai-app/hushai-android``
     - ``/tmp/ref141/hushai-android``
     - ``main`` en ``2f6f9593d23c09814ece01705b2f4c9194b725fd``
     - 2026-02-26
     - limpio; superficial (1 commit); filtro ``blob:limit=5242880``
     - Copia de trabajo completa; documentación: 2 rutas; pruebas: 0 rutas (por nombre, no ejecutadas)
     - Apache-2.0
   * - **llmobi**. 12ziyad, Android
     - ``https://github.com/12ziyad/llmobi``
     - ``/tmp/ref141/llmobi``
     - ``main`` en ``f2bbeb7ba08b3eddc5f52b643d1e7fa98cd8769e``
     - 2026-10-31
     - limpio; superficial (1 commit); filtro ``blob:limit=5242880``
     - Copia de trabajo completa; documentación: 2 rutas; pruebas: 14 rutas (por nombre, no ejecutadas)
     - Apache-2.0
   * - **Locally AI**. Element Labs Inc (LM Studio), app iOS/macOS comercial gratuita
     - App Store ``id6741426692`` (versión 1.67.0); ``https://lmstudio.ai/blog/locally-lm-link`` (2026-06-04)
     - Sin copia
     - —
     - 1.67.0 (ficha)
     - —
     - Sin código
     - Comercial
   * - **Private LLM**. Numen Technologies Limited, app comercial
     - ``https://privatellm.app/`` (no accesible); App Store ``id6448106860`` (versión 1.9.18)
     - Sin copia
     - —
     - 1.9.18 (ficha)
     - —
     - Sin código
     - Comercial (pago único)
   * - **mobileLLM**. nanguoyu, iOS y macOS
     - ``https://github.com/nanguoyu/mobileLLM``
     - ``/tmp/ref141/mobileLLM``
     - ``main`` en ``de7b465aada75cd5c0b4975b02bf56b36d067861``
     - 2026-10-27
     - limpio; superficial (1 commit); filtro ``blob:limit=5242880``
     - Copia de trabajo completa; documentación: 60 rutas; pruebas: 233 rutas (por nombre, no ejecutadas)
     - MIT
   * - **OnDevice Local AI Studio**. ndajiya, «OnDevice LLM» (iOS, Mac Catalyst)
     - ``https://github.com/ndajiya/local-llm-ios``
     - ``/tmp/ref141/local-llm-ios``
     - ``main`` en ``cc4e2d3f25dfe77e9ef9e629ee6ddc7e3134ac88``
     - 2026-11-05
     - limpio; superficial (1 commit); filtro ``blob:limit=5242880``
     - Copia de trabajo completa; documentación: 57 rutas; pruebas: 123 rutas (por nombre, no ejecutadas)
     - MIT; Apple Sample Code License para material de Apple
   * - **Local AI Studio**. marcosdelgado0408 (iOS declarado)
     - ``https://github.com/marcosdelgado0408/Local-AI-Studio``
     - ``/tmp/ref141/Local-AI-Studio``
     - ``main`` en ``09d43bcd3f8f3c73ce50f4fa6c44043c63038981``
     - 2026-03-12
     - limpio; superficial (1 commit); filtro ``blob:limit=5242880``
     - Copia de trabajo completa; documentación: 1 rutas; pruebas: 0 rutas (por nombre, no ejecutadas)
     - MIT sin código al que aplicarla
   * - **Lantern**. RabiatS, iOS y macOS
     - ``https://github.com/RabiatS/lantern``
     - ``/tmp/ref141/lantern``
     - ``main`` en ``042c6d70e47142b11e9a1bacde0d6a11f67b1eaf``
     - 2026-09-18
     - limpio; superficial (1 commit); filtro ``blob:limit=5242880``
     - Copia de trabajo completa; documentación: 6 rutas; pruebas: 9 rutas (por nombre, no ejecutadas)
     - **Sin licencia**

.. list-table:: Conocimiento y disposición (campos 14 a 20)
   :header-rows: 1
   :widths: auto

   * - Referencia
     - Investigación existente y autoridad
     - Hallazgos
     - Aplicabilidad
     - Restricciones
     - Reutilización y disposición
     - Investigación pendiente
     - Profundidad (1.4.1; 1.4.2)
   * - PocketPal AI
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §5.1; :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`
     - H-01 a H-05, H-07, H-13, H-15, H-16; MP-11, MP-12; 1.4.2: MP-23 (copia parcheada del motor); R-53 corroborado como patrón compartido con OGAM (:doc:`adquisición de modelos </knowledge-base/research/model-artifact-acquisition-analysis>`, §7, MA-04)
     - Estimación de memoria, descarga verificada, liberación
     - Verificación de descarga por tamaño y firma (R-53)
     - Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING``
     - Integración con ``llama.rn`` rc.11 parcheado
     - Profunda; comparativa (1.4.2)
   * - ``llama.rn``
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §5.1
     - MP-12; fuentes JSI de §5.1 de aplicaciones; 1.4.2: MP-23 (copia del motor parcheada en el *binding*), :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §16.4 y §16.5
     - Integración nativa
     - Leído en ``a8b691b`` (rc.12); PocketPal usa rc.11 con parche; OGAM, una publicación propia (``@ogai/llama.rn``)
     - Permisiva: copiable o adaptable con aviso y atribución
     - Contrastar rc.11 con su parche; inspeccionar ``@ogai/llama.rn`` y ``llama.rn-evergreen`` (origen de ``libggml-htp``)
     - Comparativa; comparativa (1.4.2)
   * - Google AI Edge Gallery
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §5.2; :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`
     - H-07, H-11, H-13, H-16; 1.4.2: MP-24
     - Búsqueda semántica multimodal (H-11), transcripción local
     - iOS y macOS solo declarados; 1.4.2: aplicaciones de iOS (17 o posterior) y macOS distribuidas sin su código en el repositorio (``README.md``, MP-24)
     - Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING`` y ``NEW_CANDIDATE``
     - Código iOS no público
     - Profunda; comparativa (1.4.2)
   * - Layla
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`
     - QF-17 (sus benchmarks)
     - Solo ficha
     - Sin código; sitio no accesible desde la sesión
     - Sin licencia o comercial: solo conocimiento; no se copia la expresión; ``UNVERIFIED``
     - Ninguna posible sin acceso
     - Inaccesible o no verificada
   * - Off Grid AI
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`; 1.4.2: :doc:`plataforma, aceleración e ingeniería </knowledge-base/research/off-grid-ai-analysis>` (autoridad de la ficha profunda), :doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`, :doc:`adquisición de modelos </knowledge-base/research/model-artifact-acquisition-analysis>`, :doc:`ejecución entre dispositivos </knowledge-base/research/linked-device-execution-analysis>`, :doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §16; investigación de voz de la 1.4.2 (:doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>`, integrada en la rama de investigación de la 1.4.2 después de abrir este inventario), §3 y §4
     - H-06, H-12, H-13, H-15; 1.4.2: OGP-01 a OGP-22, RES-01 a RES-10, MA-01 a MA-09, LD-01 a LD-07, SR-01 a SR-07, MP-20 y MP-22, SP-01 a SP-05 (Qwen3-ASR sin troceo, *fallback* a Whisper sin registrar el modelo usado, catálogo Whisper sin revisión, carril nativo, TTS en ``pro``)
     - Residencia de varios modelos; índice semántico; 1.4.2: Engine Packs, capas de compatibilidad, colocación verificada por modalidad, evolución de descargas y grupos de artefactos, Personal Mesh (sincronización y delegación, no inferencia distribuida)
     - Código parcial; aceleración Hexagon. 1.4.2: sin construcción pública independiente (``shared`` y ``pro`` privados; política de residencia de ``@offgrid/models`` solo verificable por pruebas); binarios de proveedor sin procedencia ni licencia; salida incorrecta sin error declarada en HTP; 203 MB de binarios y modelos versionados en Git; pruebas del Personal Mesh que se omiten sin repositorios privados
     - Repositorio: permisiva, copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING``. **Cambio de disposición (1.4.2, §162, OGP-21):** *anterior*, «Permisiva; ``EXTENDS_EXISTING``» para toda la referencia; *evidencia nueva*, paquetes ``@offgrid/*`` AGPL-3.0-only y escritorio AGPL-3.0; *fundamento*, la MIT solo cubre el código del repositorio; *impacto*, ninguno en la 1.4.2 (no se copia código); *nueva*, paquetes ``@offgrid/*`` en copyleft fuerte: solo conocimiento conceptual. Cifras de memoria ``NOT_APPLICABLE``; estructura ``EXTENDS_EXISTING``
     - ``@ogai/llama.rn`` publicado y ``llama.rn-evergreen``; licencias de QNN y ``libggml-htp``; correspondencia del ``.pte`` con su modelo de origen; proveedores TTS y vídeo en ``pro``; reanudación de descargas sin validador
     - Comparativa; profunda (1.4.2)
   * - Off Grid AI Desktop
     - :doc:`plataforma, aceleración e ingeniería </knowledge-base/research/off-grid-ai-analysis>`, §4 (1.4.2)
     - OGP-06, OGP-07, OGP-21
     - Motores como procesos con *pins* SHA-256 por plataforma; escalera de *backends*; límite de reinicios
     - Dependencias privadas (``shared``, ``desktop-pro``, ``operator-ui``, ``executorch-speech``); nada construido ni ejecutado
     - Copyleft fuerte (AGPL-3.0): solo conocimiento conceptual; no se copia la expresión; ``EXTENDS_EXISTING``
     - Relación ``desktop``/``OGAD`` (mismo ``HEAD``; renombrado o redirección es inferencia); integración de MLX
     - Especializada (1.4.2)
   * - Open Edge AI
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`
     - Sin hallazgo propio (§6)
     - Comparación
     - Último commit 2026-05-22
     - Permisiva: copiable o adaptable con aviso y atribución; ``DEFERRED``
     - Ninguna inmediata
     - Comparativa
   * - SmolChat
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`; 1.4.2: :doc:`SmolChat-Android </knowledge-base/research/smolchat-android-analysis>` (autoridad de la ficha profunda), :doc:`ejecución entre dispositivos </knowledge-base/research/linked-device-execution-analysis>`, :doc:`adquisición de modelos </knowledge-base/research/model-artifact-acquisition-analysis>`, :doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, :doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`
     - Sin hallazgo propio en la 1.4.1 (§6). 1.4.2: SC-VAR-01, SC-SEL-01, SC-VUL-01, SC-API-01, SC-API-02, SC-PAR-01, SC-GGUF-01, SC-MEM-01, SC-LIFE-01, SC-JNI-01, SC-BEN-01, SC-ARM-01, SC-TST-01, SC-DOC-01 (variantes que solo recompilan el JNI, Vulkan enlazado sin *backend*, carreras al cambiar de modelo, GGUF que aborta); LD-08 a LD-11 y LD-15 (servidor Ktor sin autenticación, CORS abierto, ``0.0.0.0``; *wake lock* de 4 h); MA-06 y MA-10 (adquisición sin hash, revisión ni transacción); SR-08 (SmolVectorDB no integrado); SP-07 (solo dictado con Moonshine; micrófono abierto tras parar y *listeners* duplicados, inferencia)
     - Referencia de integración nativa Kotlin–JNI–C++–llama.cpp en Android; contraejemplo de adquisición y de servicio local expuesto
     - Sin construcción Android en el entorno: nada construido ni ejecutado en Android (experimentos solo en el anfitrión); modelos Moonshine descargados de ``main`` sin revisión ni SHA-256, uno con licencia divergente (abajo)
     - Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING`` (R-39, con corrección: variantes de CPU ≠ aceleración de los *kernels*). La 1.4.1 lo clasificó como «biblioteca en proceso»; la 1.4.2 añade el servidor HTTP opcional (LD-08, §162). SmolVectorDB ``NOT_APPLICABLE``
     - Estrés de cierre y cambio de modelo con HWASan en dispositivo; ``objdump`` de ``libggml-cpu.so``; Ketch 2.0.5 (reanudación declarada)
     - Comparativa; profunda (1.4.2)
   * - Android-Document-QA
     - :doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §7.1 (1.4.2)
     - SR-09
     - Contraejemplo de índice sin identidad, atomicidad ni posición
     - Consulta siempre con un LLM (Gemini en la nube o local); sin pruebas
     - Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING`` (contraejemplo); ``NOT_APPLICABLE`` como mecanismo
     - Ninguna
     - Profunda (1.4.2)
   * - CLIP-Android
     - :doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §8 (1.4.2)
     - SR-16
     - Solo si NEED-04 se amplía a lo visual (CAP-AI-11)
     - Sin copia
     - Permisiva; ``DEFERRED``
     - Ninguna sin necesidad
     - Solo aplicabilidad (1.4.2)
   * - Segment-Anything-Android
     - :doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §8 (1.4.2)
     - SR-17
     - Ninguna
     - Sin copia
     - Permisiva; ``NOT_APPLICABLE``
     - Ninguna
     - Solo aplicabilidad (1.4.2)
   * - Depth-Anything-Android
     - :doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §8 (1.4.2)
     - SR-17
     - Ninguna
     - Sin copia
     - Permisiva; ``NOT_APPLICABLE``
     - Ninguna
     - Solo aplicabilidad (1.4.2)
   * - ChatterUI
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`
     - H-10 (recuperación tras cierre no limpio)
     - Comparación
     - AGPL
     - Recíproca: conocimiento, comportamiento, contratos y pruebas como evidencia; incorporar código exige cumplir la licencia del componente; ``DEFERRED``
     - Ninguna
     - Comparativa
   * - OfflineLLM
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`
     - H-14 (sin red verificable)
     - Privacidad
     - Ninguna
     - Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING``
     - Ninguna
     - Comparativa
   * - Local-LLM
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`
     - H-15
     - Comparación
     - Bifurcación
     - Permisiva: copiable o adaptable con aviso y atribución; ``DEFERRED``
     - Ninguna
     - Comparativa
   * - PrismLocal
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §5.5
     - H-07, H-12 (identidad del codificador por vector)
     - Índice semántico
     - Ninguna
     - Permisiva: copiable o adaptable con aviso y atribución; ``NEW_CANDIDATE`` y ``EXTENDS_EXISTING``
     - Riesgo R-42 ampliado (propuesta)
     - Profunda
   * - AiPaca
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §5.4
     - H-01, H-02, H-03, H-07, H-08 (proceso de inferencia separado)
     - Aislamiento de fallos
     - GPL-3.0
     - Recíproca: conocimiento, comportamiento, contratos y pruebas como evidencia; incorporar código exige cumplir la licencia del componente; ``EXTENDS_EXISTING``
     - R-31 ampliado (propuesta)
     - Profunda
   * - Pocket LLM
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`
     - Sin hallazgo propio (§6)
     - Comparación
     - Código parcial
     - Permisiva: copiable o adaptable con aviso y atribución; ``DEFERRED``
     - Ninguna
     - Comparativa
   * - HushAI
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`
     - H-17 (chat, personajes: no aplicable)
     - No aplicable
     - Ninguna
     - Permisiva: copiable o adaptable con aviso y atribución; ``NOT_APPLICABLE``
     - Ninguna
     - Comparativa
   * - llmobi
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`
     - H-17
     - No aplicable
     - Ninguna
     - Permisiva: copiable o adaptable con aviso y atribución; ``NOT_APPLICABLE``
     - Ninguna
     - Comparativa
   * - Locally AI
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`
     - Equipos vinculados (blog ``locally-lm-link``)
     - Solo ficha
     - Sin código
     - Sin licencia o comercial: solo conocimiento; no se copia la expresión; ``UNVERIFIED``
     - Ninguna posible sin acceso
     - Inaccesible o no verificada
   * - Private LLM
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`
     - —
     - Solo ficha
     - Sin código; sitio no accesible
     - Sin licencia o comercial: solo conocimiento; no se copia la expresión; ``UNVERIFIED``
     - Ninguna posible sin acceso
     - Inaccesible o no verificada
   * - mobileLLM
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`
     - H-09 (``BGContinuedProcessingTask``)
     - Continuación en segundo plano
     - Ninguna
     - Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING``
     - Ninguna
     - Comparativa
   * - OnDevice Local AI Studio
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`
     - H-06, H-10, H-13
     - Comparación ampliada
     - Componente con licencia de Apple
     - Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING``
     - Ninguna
     - Comparativa
   * - Local AI Studio
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`
     - —
     - Ninguna
     - **Sin código**: solo ``README.md``, ``LICENSE``, ``.gitignore``, ``.gitattributes``
     - ``UNVERIFIED``
     - Ninguna posible
     - Inaccesible o no verificada
   * - Lantern
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`
     - H-01, H-05, H-16
     - Comparación
     - Sin licencia
     - Sin licencia o comercial: solo conocimiento; no se copia la expresión; ``EXTENDS_EXISTING``
     - Ninguna
     - Comparativa

Inteligencia artificial local: runtimes y motores (1.4.1)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Identidad, revisión y disponibilidad (campos 1 a 13)
   :header-rows: 1
   :widths: auto

   * - Referencia e identidad
     - Origen
     - Copia local
     - Rama y commit
     - Fecha o versión
     - Árbol y profundidad
     - Código, documentación y pruebas
     - Licencia
   * - **llama.cpp**. ggml-org, inferencia de LLM (incluye GGML)
     - ``https://github.com/ggml-org/llama.cpp`` (``.gitmodules`` de SmolChat-Android: ``github.com/ggerganov/llama.cpp``, que redirige)
     - ``/tmp/ref141/llama.cpp``; 1.4.2: ``/tmp/ref142/llama.cpp-0ec4027``
     - ``master`` en ``918fe468dbaae80bcdaf975c1b368023f2578ead`` (commit; árbol ``bdbdb2597716650d5f3742a4316d54ec8473abf7``). 1.4.2: además ``0ec4027a2a0183de87c007069adddc06e665f7de`` (commit; árbol ``98da7d38716c646aa2a0f7bc97ddd00bd9bd137d``), la revisión que fija SmolChat-Android por submódulo
     - 2026-11-28; ``0ec4027``: 2026-10-30, GGML 0.28.0 y libllama 0.8.0 (``ggml/CMakeLists.txt`` y ``CMakeLists.txt``)
     - limpio; superficial (1 commit); filtro ``blob:none``; *sparse*. ``0ec4027``: limpio; superficial; sin filtro (223 MB)
     - Copia de trabajo parcial (425 de 4816 archivos materializados); documentación: 165 rutas; pruebas: 576 rutas (por nombre, no ejecutadas). ``0ec4027``: copia completa; *backends* en ``ggml/src`` (Vulkan, OpenCL, Hexagon, entre otros)
     - MIT («The ggml authors»; reverificada en las dos revisiones en la 1.4.2); ``vendor/`` con licencias propias (``cpp-httplib``, ``nlohmann/json``: MIT)
   * - **whisper.cpp**. ggml-org, ASR
     - ``https://github.com/ggml-org/whisper.cpp``
     - ``/tmp/ref141/whisper.cpp``. Clon completo del mismo commit en ``/tmp/ref141/qual-exp/whisper-src`` (el disperso no compila: falta ``src/`` y ``ggml/``)
     - ``master`` en ``79b11911d9d38c4be2fc7dc8b4efeff3324c090f``
     - 2026-11-26
     - limpio; superficial (1 commit); filtro ``blob:none``; *sparse*
     - Copia de trabajo parcial (479 de 2281 archivos materializados); documentación: 48 rutas; pruebas: 90 rutas (por nombre, no ejecutadas)
     - MIT
   * - **sherpa-onnx**. k2-fsa, ASR/TTS sobre ONNX Runtime
     - ``https://github.com/k2-fsa/sherpa-onnx``
     - ``/tmp/ref141/sherpa-onnx``
     - ``master`` en ``4ef1e51d7f177e426bf5e72243604b1249ec315c``
     - 2026-11-28
     - limpio; superficial (1 commit); filtro ``blob:none``; *sparse*
     - Copia de trabajo parcial (1259 de 7279 archivos materializados); documentación: 239 rutas; pruebas: 177 rutas (por nombre, no ejecutadas)
     - Apache-2.0
   * - **LiteRT-LM**. Google AI Edge, inferencia de LLM (README v0.20.0)
     - ``https://github.com/google-ai-edge/LiteRT-LM``
     - ``/tmp/ref141/LiteRT-LM``
     - ``main`` en ``8ae00588de12a6b1ad30d06b6701da5ae67e0935``
     - 2026-11-28
     - limpio; superficial (1 commit); filtro ``blob:none``; *sparse*
     - Copia de trabajo parcial (174 de 2014 archivos materializados); documentación: 52 rutas; pruebas: 380 rutas (por nombre, no ejecutadas)
     - Apache-2.0
   * - **ExecuTorch**. PyTorch, ejecución en el dispositivo
     - ``https://github.com/pytorch/executorch``
     - ``/tmp/ref141/executorch``
     - ``main`` en ``48afcd7b824eb6e1a8e82c5916699c9a0812fa28``
     - 2026-11-27
     - limpio; superficial (1 commit); filtro ``blob:none``; *sparse*
     - Copia de trabajo parcial (328 de 11 570 archivos materializados); documentación: 639 rutas; pruebas: 3209 rutas (por nombre, no ejecutadas)
     - BSD (``LICENSE``)
   * - **ONNX Runtime**. Microsoft, runtime ONNX
     - ``https://github.com/microsoft/onnxruntime``
     - Sin copia
     - —
     - —
     - —
     - Solo documentación web. 1.4.2: copia vendorizada de cabeceras y bibliotecas en ``moonshine/core/third-party/onnxruntime`` (``d8d8fa2``); ``onnxruntime-android`` 1.17.0 en Android-Document-QA; ``onnxruntime-node`` 1.30.0 en Off Grid AI Desktop
     - No verificada en la 1.4.1. 1.4.2: MIT («Copyright (c) Microsoft Corporation») leída en ``LICENSE.txt`` de la copia vendorizada por Moonshine (corroboración parcial: el repositorio fuente sigue sin clonar)
   * - **MLC LLM**. mlc-ai, MLC Chat y compilación de modelos
     - ``https://github.com/mlc-ai/mlc-llm``
     - ``/tmp/ref141/mlc-llm``
     - ``main`` en ``ca6274826acda36fc87c9f40218a8819318ff6bb``
     - 2026-11-21
     - limpio; superficial (1 commit); filtro ``blob:none``; *sparse*
     - Copia de trabajo parcial (338 de 765 archivos materializados); documentación: 59 rutas; pruebas: 92 rutas (por nombre, no ejecutadas)
     - Apache-2.0
   * - **MNN**. Alibaba, motor de inferencia y app MNN Chat
     - ``https://github.com/alibaba/MNN``
     - ``/tmp/ref141/MNN``
     - ``master`` en ``73d5297bc3cfa9ad274488aec25e6cb1acc7d474``
     - 2026-11-27
     - limpio; superficial (1 commit); filtro ``blob:none``; *sparse*
     - Copia de trabajo parcial (3216 de 8637 archivos materializados); documentación: 530 rutas; pruebas: 751 rutas (por nombre, no ejecutadas)
     - Apache-2.0 (``LICENSE.txt``)
   * - **MLX**. ml-explore, Apple silicon (y CUDA en Linux)
     - ``https://github.com/ml-explore/mlx``
     - ``/tmp/ref141/mlx``
     - ``main`` en ``6f36d7e7e099bc7927a0ac62f77e32d2bfa9359b``
     - 2026-11-29
     - limpio; superficial (1 commit); filtro ``blob:none``; *sparse*
     - Copia de trabajo parcial (128 de 1001 archivos materializados); documentación: 95 rutas; pruebas: 76 rutas (por nombre, no ejecutadas)
     - MIT
   * - **MLX Swift**. ml-explore, enlace Swift
     - ``https://github.com/ml-explore/mlx-swift``
     - ``/tmp/ref141/mlx-swift``
     - ``main`` en ``00afc1ddefbd31b5440d6423ae7ad34941e13108``
     - 2026-11-17
     - limpio; superficial (1 commit); filtro ``blob:none``; *sparse*
     - Copia de trabajo parcial (121 de 856 archivos materializados); documentación: 74 rutas; pruebas: 148 rutas (por nombre, no ejecutadas)
     - MIT
   * - **Cactus**. cactus-compute
     - ``https://github.com/cactus-compute/cactus``
     - ``/tmp/ref141/cactus``
     - ``main`` en ``bb6ee020e6139b1fbd782fb6d7a9ecca4c80025b``
     - 2026-11-22
     - limpio; superficial (1 commit); filtro ``blob:none``
     - Copia de trabajo completa; documentación: 1 rutas; pruebas: 32 rutas (por nombre, no ejecutadas)
     - Apache-2.0; incluye binarios precompilados
   * - **omnivoice.cpp**. ServeurpersoCom, port C++17/GGML de ``k2-fsa/OmniVoice``; identificado desde VoiceBlueprintPro
     - ``https://github.com/ServeurpersoCom/omnivoice.cpp``
     - ``/tmp/ref141/omnivoice.cpp``
     - ``master`` en ``a650381a67905fd6ad08b323ed026b042a07b623``; además ``886fc079838ca7400cb2b42b36e2a65aa1daabe8`` (fijado por VoiceBlueprintPro, sin copia)
     - 2026-11-17
     - limpio; superficial (1 commit); filtro ``blob:none``
     - Copia de trabajo completa; documentación: 2 rutas; pruebas: 30 rutas (por nombre, no ejecutadas)
     - MIT (código); pesos de OmniVoice con licencia distinta (INF-04)
   * - **Edge0**. Edge0-AI, motor de inferencia
     - ``https://github.com/Edge0-AI/Edge0.git``
     - ``/tmp/ref-history/Edge0``
     - ``main`` en ``b6eedb9af938d10d9ebae3116aa0a3469b8ac27e``
     - 2026-11-26
     - limpio; completo (333 commits)
     - Copia de trabajo completa; documentación: 183 rutas; pruebas: 660 rutas (por nombre, no ejecutadas)
     - Apache-2.0 (código); «Edge0 Community Model License» 1.0 (modelos)
   * - **Janas**. prabanta-dev, motor de inferencia con ``janas-bench``
     - ``https://github.com/prabanta-dev/janas.git``
     - ``/tmp/ref-history/janas``
     - ``main`` en ``615be069c3659f3dc78a5423d80a2c55cd82ed03``
     - 2026-11-26
     - limpio; completo (160 commits)
     - Copia de trabajo completa; documentación: 107 rutas; pruebas: 105 rutas (por nombre, no ejecutadas)
     - GPL-3.0
   * - **kimi-k3-in-c**. FareedKhan-dev, motor en C
     - ``https://github.com/FareedKhan-dev/kimi-k3-in-c.git``
     - ``/tmp/ref-history/kimi-k3-in-c``
     - ``main`` en ``b26ee8231bfa4390545ef2aec3576fd834b92ba7``
     - 2026-11-16
     - limpio; completo (143 commits)
     - Copia de trabajo completa; documentación: 188 rutas; pruebas: 92 rutas (por nombre, no ejecutadas)
     - Apache-2.0
   * - **cpu_features**. Google, detección de características de CPU, versión 0.11.0 (``CMakeLists.txt``); submódulo de SmolChat-Android (1.4.2)
     - ``https://github.com/google/cpu_features``
     - ``/tmp/ref142/cpu_features-4539c9b``
     - ``4539c9bfc334f65acdf9db346a7411b789bd542a`` (commit; árbol ``f2beff59b7b1233dc1f81a2c53a43fa94681d7e2``), revisión fijada por SmolChat; ``HEAD`` remoto ``4814778e45acc394b37ca0837441ad32a2305bb1`` (no usado)
     - 2026-09-30
     - limpio; superficial (1 commit); sin filtro
     - Copia de trabajo completa (1,4 MB)
     - Apache-2.0 (``LICENSE``)
   * - **Sentence-Embeddings-Android**. shubham0204, bibliotecas Android de embeddings (ONNX y Model2Vec) (1.4.2)
     - ``https://github.com/shubham0204/Sentence-Embeddings-Android.git``
     - ``/tmp/ref142/Sentence-Embeddings-Android``
     - ``main`` en ``3945171c033e9369f340bed1b82aa118ac4f0dda`` (commit; árbol ``d6cee867e799bbb62bddbbf951f5387e2c6e94f8``)
     - 2025-09-28
     - limpio; superficial (1 commit); sin filtro; sin submódulos
     - Copia de trabajo completa (89 MB); pruebas: 1 ruta (``Model2VecTest.kt``, no ejecutada). Dependencias: ONNX Runtime, tokenizador de Hugging Face en Rust por JNI
     - Apache-2.0 (``LICENSE``); modelos de la demostración con su licencia (``all-MiniLM-L6-v2`` Apache-2.0; ``potion-base-8M`` MIT, según sus fichas)
   * - **Moonshine**. Moonshine AI (Useful Sensors), ASR en el dispositivo (1.4.2)
     - ``https://github.com/moonshine-ai/moonshine``
     - ``/tmp/ref142/moonshine``
     - ``main`` en ``d8d8fa29d05ca67441a7719e70099f9f48917a93`` (commit; árbol ``5263a2456cfdf9ffad930a552c5c018c10b9b48f``)
     - 2026-11-05; ``moonshine-voice`` 0.1.6 (``language-bindings/python/pyproject.toml``)
     - limpio; superficial (1 commit); sin filtro (275 MB)
     - Copia de trabajo completa; ``core/third-party`` con Eigen (subconjunto MPL-2.0), ONNX Runtime, kissfft, kaldi-native-fbank, utf8proc y otros; enlace de Python (``language-bindings/python``); SmolChat usa ``moonshine-voice`` 0.0.56
     - Código MIT salvo ``core/third-party`` (licencias propias). **Modelos:** MIT por omisión, **excepto** los modelos no *streaming* que no son de inglés (árabe, japonés, coreano, mandarín, ucraniano y vietnamita, Base y Tiny; español, Base), bajo la Moonshine AI Community License (``LICENSE``, sección 2; ``docs/license.md``); modelos de TTS y G2P con licencias propias

.. list-table:: Conocimiento y disposición (campos 14 a 20)
   :header-rows: 1
   :widths: auto

   * - Referencia
     - Investigación existente y autoridad
     - Hallazgos
     - Aplicabilidad
     - Restricciones
     - Reutilización y disposición
     - Investigación pendiente
     - Profundidad (1.4.1; 1.4.2)
   * - llama.cpp
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`
     - INF-05, INF-09 a INF-11, INF-13 (matrices, cancelación, JNI); 1.4.2: :doc:`SmolChat-Android </knowledge-base/research/smolchat-android-analysis>`, §9, §10, §14 y §15 (``GGML_NATIVE`` desactivado en compilación cruzada; variantes de CPU solo con ``GGML_CPU_ALL_VARIANTS`` y ``GGML_BACKEND_DL``); Qwen3-ASR declarado en ``docs/multimodal.md`` de ``918fe46``
     - Runtime candidato de LLM
     - Ninguna; remoto en ``f6d944f6d5d3fd08e21414811d592a68d1f2c558`` el 2026-11-29 (deriva; no se actualiza: los hallazgos se fijan a sus revisiones)
     - Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING``
     - Cualificación en dispositivo
     - Especializada; especializada (1.4.2)
   * - whisper.cpp
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`; :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §11
     - INF-05, INF-11, INF-24; QF-15, QF-16 (ejecuta en CPU; no reanuda); 1.4.2: SP-10 y SP-11 (experimento de la 1.4.1 reproducido con el mismo binario, SHA-256 ``e0b71515…``, y modelos multilingües ``ggml-tiny`` y ``ggml-base`` en la campaña ASR, investigación de voz de la 1.4.2 (:doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>`, integrada en la rama de investigación de la 1.4.2 después de abrir este inventario))
     - Runtime candidato de ASR
     - Ninguna
     - Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING``
     - Comparar con sherpa-onnx (Whisper tiny int8)
     - Especializada; especializada (1.4.2)
   * - sherpa-onnx
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`
     - INF-05, INF-11, INF-13; 1.4.2: SP-11 y SP-12 (Zipformer, Parakeet v3 y Moonshine v1 ejecutados con las ruedas ``sherpa-onnx`` 2.0.3 de PyPI, no con el código de ``4ef1e51``; decodificar el archivo entero sin troceo da salida vacía, en otro idioma o en bucle con código 0, investigación de voz de la 1.4.2 (:doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>`, integrada en la rama de investigación de la 1.4.2 después de abrir este inventario), §11 y §13)
     - Runtime candidato de ASR y TTS
     - Depende de ONNX Runtime; la campaña usó ruedas publicadas, no una construcción desde la fuente
     - Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING``
     - Cualificación en dispositivo
     - Especializada; especializada (1.4.2)
   * - LiteRT-LM
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`
     - INF-11, INF-14; MP-12
     - Alternativa por cualificar
     - Ninguna
     - Permisiva: copiable o adaptable con aviso y atribución; ``NEW_CANDIDATE``
     - Cualificación
     - Especializada
   * - ExecuTorch
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`
     - INF-11, INF-14
     - Alternativa por cualificar
     - Ninguna
     - Permisiva: copiable o adaptable con aviso y atribución; ``NEW_CANDIDATE``
     - Cualificación
     - Especializada
   * - ONNX Runtime
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`
     - INF-28
     - Dependencia de sherpa-onnx
     - **Clon fallido** («could not read Username»); solo documentación web. 1.4.2: licencia leída en una copia vendorizada de tercero
     - ``UNVERIFIED`` (código); ``EXTENDS_EXISTING`` como dependencia
     - Clonar el repositorio fuente
     - Inaccesible o no verificada; registro (1.4.2)
   * - MLC LLM
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`; :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §6
     - INF-11, INF-14
     - Alternativa por cualificar; también aplicación (MLC Chat)
     - Ninguna
     - Permisiva: copiable o adaptable con aviso y atribución; ``NEW_CANDIDATE``; como app ``DEFERRED``
     - Cualificación
     - Especializada
   * - MNN
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §5.3; :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`; :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`
     - H-16; INF-11
     - Terna modelo-runtime-hardware (SUP-P10)
     - ``source/`` no leído (*sparse*)
     - Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING``, ``NEW_CANDIDATE`` y ``DEFERRED``
     - Leer ``source/``
     - Profunda
   * - MLX
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`
     - INF-11; MP-17
     - Plataformas Apple
     - Solo Apple silicon y CUDA
     - Permisiva: copiable o adaptable con aviso y atribución; ``DEFERRED``
     - Ninguna inmediata
     - Especializada
   * - MLX Swift
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`
     - INF-11
     - iOS
     - iOS sin cualificar (R-31)
     - Permisiva: copiable o adaptable con aviso y atribución; ``DEFERRED``
     - Cualificación iOS
     - Especializada
   * - Cactus
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`
     - INF-27 (ya no es un runtime móvil integrable en HEAD)
     - No aplicable en su forma actual
     - Binarios precompilados
     - Permisiva: copiable o adaptable con aviso y atribución; ``NOT_APPLICABLE``
     - Ninguna
     - Especializada
   * - omnivoice.cpp
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`
     - INF-04, INF-08, INF-12, INF-24
     - TTS y doblaje
     - Licencia de pesos en conflicto en la referencia
     - Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING``
     - Runtime móvil no documentado (INF-12)
     - Especializada
   * - Edge0
     - :ref:`análisis de requisitos, §5.1, §15 y §16 <requirements-requirements-analysis-51-referencias>`
     - §16.3 del análisis de requisitos
     - Motor de inferencia
     - Licencia distinta para pesos
     - Permisiva: copiable o adaptable con aviso y atribución (código)
     - Ninguna nueva
     - Registro (sin investigación nueva)
   * - Janas
     - :ref:`análisis de requisitos, §5.1, §15 y §16 <requirements-requirements-analysis-51-referencias>`
     - §16.3 (pruebas de configuración de hardware)
     - Descubrimiento de hardware
     - GPL-3.0
     - Recíproca: conocimiento, comportamiento, contratos y pruebas como evidencia; incorporar código exige cumplir la licencia del componente
     - Ninguna nueva
     - Registro (sin investigación nueva)
   * - kimi-k3-in-c
     - :ref:`análisis de requisitos, §5.1, §15 y §16 <requirements-requirements-analysis-51-referencias>`
     - §16.3 (valores declarados, L1)
     - Comparación
     - Ninguna
     - Permisiva: copiable o adaptable con aviso y atribución
     - Ninguna nueva
     - Registro (sin investigación nueva)
   * - cpu_features
     - :doc:`SmolChat-Android </knowledge-base/research/smolchat-android-analysis>`, §8 (1.4.2)
     - SC-SEL-01 (detección y selección de variante sin *fallback*; lectura de ``/proc/cpuinfo`` o ``getauxval`` comprobada solo en un anfitrión x86_64)
     - Detección de extensiones de CPU para elegir variante (R-39)
     - No ejecutado en ARM
     - Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING``
     - Ejecución en dispositivo ARM
     - Especializada (1.4.2)
   * - Sentence-Embeddings-Android
     - :doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §7.2 (1.4.2)
     - SR-10, SR-11, SR-12
     - Configuración del codificador como parte de la identidad del espacio de vectores; embeddings estáticos
     - ``download_models.sh`` desactiva la verificación TLS (no ejecutado); orden de lotes de Model2Vec sin verificar
     - Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING``; ``DEFERRED`` (modelos)
     - Ejecutar Model2Vec con lotes (SR-12); cualificar codificadores multilingües si entra la búsqueda semántica
     - Profunda (1.4.2)
   * - Moonshine
     - investigación de voz de la 1.4.2 (:doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>`, integrada en la rama de investigación de la 1.4.2 después de abrir este inventario), §6.2, §10, §11 y §13; :doc:`SmolChat-Android </knowledge-base/research/smolchat-android-analysis>` (uso en SmolChat)
     - SP-08 (VAD integrada, tiempos por línea y por palabra, modelos *streaming* MIT también en español) y SP-12 (segmentación); ejecutado en la campaña ASR en CPU (``doc/quality/experiments/asr-cpu-comparison.json`` del frente de voz)
     - Alternativa ASR investigada, no seleccionada; dictado frente a transcripción de contenido extenso (§82)
     - Licencia de pesos por idioma y arquitectura: el modelo español Base no *streaming* no es de uso comercial libre (el *streaming* español sí es MIT); catálogo en su CDN con CRC32C, sin SHA-256
     - Código permisivo; modelos MIT ``NEW_CANDIDATE``; modelos con Community License: investigación y experimentación, sin distribución comercial sin registro y por debajo del umbral
     - Ninguna inmediata; cualificación en dispositivo si se elige
     - Especializada (1.4.2)

Inteligencia artificial local: benchmarks y cualificación (1.4.1)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Desde la 1.4.2 la clase incluye los **corpus de evaluación** del inventario de corpus de la cualificación (veintitrés en su §18.2 y tres citados en su §18.1 y §18.3). Su revisión es el commit de la ficha en Hugging Face (``main`` en el commit leído con la API el 2026-11-29), no un árbol ni una copia del corpus, que no se descargó; la licencia es la de la página oficial cuando se pudo leer y, si no, la declarada por la ficha o el espejo, con su estado. Un corpus cualificado para investigar no queda cualificado para el producto: la tabla de modalidades por licencia, abajo, separa ambas cosas.

.. list-table:: Identidad, revisión y disponibilidad (campos 1 a 13)
   :header-rows: 1
   :widths: auto

   * - Referencia e identidad
     - Origen
     - Copia local
     - Rama y commit
     - Fecha o versión
     - Árbol y profundidad
     - Código, documentación y pruebas
     - Licencia
   * - **PocketPal Device Rules**. a-ghorbani, reglas de clasificación de dispositivos
     - ``https://github.com/a-ghorbani/pocketpal-device-rules``
     - ``/tmp/ref141/pocketpal-device-rules``
     - ``main`` en ``87da0ef2266a19b0e792f931c009ee60483ab29e``
     - 2026-11-24
     - limpio; historial completo sin blobs (59 commits); filtro ``blob:none``
     - Copia de trabajo completa; documentación: 1 rutas; pruebas: 0 rutas (por nombre, no ejecutadas)
     - **Sin licencia declarada**
   * - **XeBench**. a-ghorbani, benchmark reproducible
     - ``https://github.com/a-ghorbani/xebench``
     - ``/tmp/ref141/xebench``
     - ``main`` en ``1d7a74dbf35dd1c0c3e207964e13c7e710a5078e``
     - 2026-11-01
     - limpio; historial completo sin blobs (301 commits); filtro ``blob:none``
     - Copia de trabajo completa; documentación: 18 rutas; pruebas: 98 rutas (por nombre, no ejecutadas)
     - Apache-2.0; pesos con licencia propia (``MODELS.md``)
   * - **Edge LLM Bench**. john-rocky, arnés Mac/iPhone/Android/Windows
     - ``https://github.com/john-rocky/edge-llm-bench``
     - ``/tmp/ref141/edge-llm-bench``
     - ``main`` en ``76711d45aee03541835a02cb1624cbbb3d112c31``
     - 2026-11-29
     - limpio; historial completo sin blobs (1008 commits); filtro ``blob:none``
     - Copia de trabajo completa; documentación: 489 rutas; pruebas: 34 rutas (por nombre, no ejecutadas)
     - MIT; audio de ``evaldata/asr`` LibriSpeech CC BY 4.0
   * - **PocketPal Leaderboard**. Envíos de la comunidad desde PocketPal
     - ``https://pocketpal.dev/leaderboard/results`` (HTTP 200)
     - ``/tmp/ref141/qual-sites/pocketpal.html`` (SHA-256 del HTML ``f53e9283…21ed``)
     - —
     - 2026-11-29 (~02:33 UTC)
     - Instantánea HTML
     - Datos publicados; sin código
     - Términos del sitio
   * - **Layla Benchmarks**. Benchmarks de Layla
     - ``https://benchmarks.layla-cloud.com/`` (HTTP 200)
     - ``/tmp/ref141/qual-sites/layla.html`` (SHA-256 del HTML ``62feeb58…8868``)
     - —
     - 2026-11-29 (~02:33 UTC)
     - Instantánea HTML
     - Datos publicados; sin código
     - Términos del sitio
   * - **TokForge Leaderboard**. Envíos desde la app TokForge
     - ``https://tokforge.ai/leaderboard/`` (HTTP 200)
     - ``/tmp/ref141/qual-sites/tokforge.html`` (SHA-256 del HTML ``1dabf8a7…bc34``)
     - —
     - 2026-11-29 (~02:33 UTC)
     - Instantánea HTML
     - Datos publicados; sin código
     - Términos del sitio
   * - **Pocket AI Lab**. ananasdda, benchmarks en un iPhone Air
     - ``https://ananasdda.github.io/pocket-ai-lab/benchmarks/`` (HTTP 200)
     - ``/tmp/ref141/qual-sites/pocketailab.html`` (SHA-256 del HTML ``87c95740…37db``)
     - —
     - 2026-11-29 (~02:33 UTC)
     - Instantánea HTML
     - Datos publicados; sin código
     - Términos del sitio
   * - **LibriSpeech**. OpenSLR 12, lectura en inglés (LibriVox), ~1000 h (1.4.2)
     - ``https://www.openslr.org/12/``; Hugging Face ``openslr/librispeech_asr``
     - Ficha guardada en ``/tmp/exp142/qualification`` (no persistente; copia de terceros no conservada; huella SHA-256 abreviada en ``.agents/workspace/inference-qualification-research/results/dataset-card-hashes.txt``); diez enunciados del experimento de la 1.4.1 en ``/tmp/ref141/qual-exp``
     - ``openslr/librispeech_asr``: ``main`` en ``71cacbfb7e2354c4226d01e70d77d5fca3d04ba1``
     - Consulta 2026-11-29; ficha modificada 2025-07-25
     - Sin copia del corpus completo
     - Ficha y metadatos; sin código
     - CC BY 4.0 (página oficial y ficha)
   * - **MLS**. Multilingual LibriSpeech, OpenSLR 94, audiolibros leídos (inglés y español) (1.4.2)
     - ``https://www.openslr.org/94/``; Hugging Face ``facebook/multilingual_librispeech`` y ``parler-tts/mls_eng``
     - Ficha guardada en ``/tmp/exp142/qualification`` (no persistente; copia de terceros no conservada; huella SHA-256 abreviada en ``.agents/workspace/inference-qualification-research/results/dataset-card-hashes.txt``); seis enunciados de ``spanish/test`` usados por el frente de voz (borrados tras registrar su SHA-256)
     - ``facebook/multilingual_librispeech``: ``main`` en ``2e83e61823b4c47dcbcb1980bb88601274127609``; ``parler-tts/mls_eng``: ``main`` en ``faf6604dcf0bb9ec0d9c280a140ad74da9c931b0``
     - Consulta 2026-11-29; ficha modificada 2024-08-12, 2024-04-09
     - Sin copia del corpus completo
     - Ficha y metadatos; sin código
     - CC BY 4.0 (página oficial y fichas)
   * - **VoxPopuli**. Discursos del Parlamento Europeo; inglés con acentos L2 (solo prueba) (1.4.2)
     - Hugging Face ``facebook/voxpopuli``
     - Ficha guardada en ``/tmp/exp142/qualification`` (no persistente; copia de terceros no conservada; huella SHA-256 abreviada en ``.agents/workspace/inference-qualification-research/results/dataset-card-hashes.txt``)
     - ``facebook/voxpopuli``: ``main`` en ``42f01879c780b4a2e90ec0b4f616c2ece526e4f1``
     - Consulta 2026-11-29; ficha modificada 2026-01-30
     - Sin copia del corpus completo
     - Ficha y metadatos; sin código
     - CC0 (ficha: ``cc0-1.0`` y ``other``) con aviso legal del Parlamento Europeo para el audio
   * - **FLEURS**. 2009 frases paralelas de FLoRes en 102 idiomas (``en_us``, ``es_419``) (1.4.2)
     - Hugging Face ``google/fleurs``
     - Ficha guardada en ``/tmp/exp142/qualification`` (no persistente; copia de terceros no conservada; huella SHA-256 abreviada en ``.agents/workspace/inference-qualification-research/results/dataset-card-hashes.txt``)
     - ``google/fleurs``: ``main`` en ``70bb2e84b976b7e960aa89f1c648e09c59f894dd``
     - Consulta 2026-11-29; ficha modificada 2026-05-15
     - Sin copia del corpus completo
     - Ficha y metadatos; sin código
     - CC BY 4.0 en los metadatos; la prosa de la ficha dice CC-BY sin versión
   * - **AMI Meeting Corpus**. Reuniones de varios hablantes con micrófonos cercanos y de sala, diapositivas (1.4.2)
     - Hugging Face ``edinburghcstr/ami``; ``https://groups.inf.ed.ac.uk/ami/`` (sin respuesta el 2026-11-29; leída en la 1.4.1)
     - Ficha guardada en ``/tmp/exp142/qualification`` (no persistente; copia de terceros no conservada; huella SHA-256 abreviada en ``.agents/workspace/inference-qualification-research/results/dataset-card-hashes.txt``)
     - ``edinburghcstr/ami``: ``main`` en ``46f28f2503e2ec48f8867a84eef356c70476beab``
     - Consulta 2026-11-29; ficha modificada 2026-01-13
     - Sin copia del corpus completo
     - Ficha y metadatos; sin código
     - CC BY 4.0 (ficha; página oficial leída en la 1.4.1)
   * - **Earnings-21**. 39 h de llamadas de resultados financieros, densas en entidades (1.4.2)
     - Hugging Face ``Revai/earnings21``; ``https://github.com/revdotcom/speech-datasets``
     - Ficha guardada en ``/tmp/exp142/qualification`` (no persistente; copia de terceros no conservada; huella SHA-256 abreviada en ``.agents/workspace/inference-qualification-research/results/dataset-card-hashes.txt``)
     - ``Revai/earnings21``: ``main`` en ``33b26fbc8bb1e1ab1815d89867c65f13ffdb7422``
     - Consulta 2026-11-29; ficha modificada 2025-05-27
     - Sin copia del corpus completo
     - Ficha y metadatos; sin código
     - CC BY-SA 4.0 (ficha)
   * - **Earnings-22**. Llamadas de resultados con acentos; solo espejo de tercero (1.4.2)
     - Hugging Face ``anton-l/earnings22`` (espejo)
     - Ficha guardada en ``/tmp/exp142/qualification`` (no persistente; copia de terceros no conservada; sin huella conservada de ``anton-l/earnings22``)
     - ``anton-l/earnings22``: ``main`` en ``366fae9390a1eb6c77e4aa619c709b73d0d78d5c``
     - Consulta 2026-11-29; ficha modificada 2022-06-08
     - Sin copia del corpus completo
     - Ficha y metadatos; sin código
     - CC BY-SA 4.0 declarada por el espejo; fuente original no leída
   * - **People's Speech**. MLCommons, más de 30 000 h en inglés diverso (1.4.2)
     - Hugging Face ``MLCommons/peoples_speech``
     - Ficha guardada en ``/tmp/exp142/qualification`` (no persistente; copia de terceros no conservada; huella SHA-256 abreviada en ``.agents/workspace/inference-qualification-research/results/dataset-card-hashes.txt``)
     - ``MLCommons/peoples_speech``: ``main`` en ``f10597c5d3d3a63f8b6827701297c3afdf178272``
     - Consulta 2026-11-29; ficha modificada 2024-11-20
     - Sin copia del corpus completo
     - Ficha y metadatos; sin código
     - Mezcla por elemento: CC BY 2.0, 2.5, 3.0 y 4.0 y CC BY-SA 3.0 y 4.0 (ficha)
   * - **ACL 60/60**. Diez charlas técnicas de ACL 2022 con terminología etiquetada; sin español entre los destinos (1.4.2)
     - ``https://aclanthology.org/2023.iwslt-1.2/``; espejo Hugging Face ``ymoslem/acl-6060``
     - Ficha guardada en ``/tmp/exp142/qualification`` (no persistente; copia de terceros no conservada; huella SHA-256 abreviada en ``.agents/workspace/inference-qualification-research/results/dataset-card-hashes.txt``) (artículo en PDF)
     - ``ymoslem/acl-6060``: ``main`` en ``1a18f068a97e7d656fee8e57c02c65b885281c9d``
     - Consulta 2026-11-29; ficha modificada 2025-03-14
     - Sin copia del corpus completo
     - Ficha y metadatos; sin código
     - Sin licencia explícita del original; el espejo declara CC BY 4.0
   * - **TED-LIUM**. Charlas TED transcritas (1.4.2)
     - OpenSLR 51 («Resource not found» el 2026-11-29); espejo Hugging Face ``distil-whisper/tedlium``
     - Ficha guardada en ``/tmp/exp142/qualification`` (no persistente; copia de terceros no conservada; la lista conserva la huella de ``LIUM_tedlium.md``, no la del espejo ``distil-whisper/tedlium``)
     - ``distil-whisper/tedlium``: ``main`` en ``31aa998c1cbc36063c5bd5c0ca87b082d443da02``
     - Consulta 2026-11-29; ficha modificada 2023-09-25
     - Sin copia del corpus completo
     - Ficha y metadatos; sin código
     - CC BY-NC-ND 3.0 declarada por el espejo; fuente oficial no encontrada
   * - **Common Voice**. Mozilla, frases leídas con muchos acentos (1.4.2)
     - Ficha Hugging Face ``mozilla-foundation/common_voice_17_0`` (desde 2025 solo por Mozilla Data Collective)
     - Ficha guardada en ``/tmp/exp142/qualification`` (no persistente; copia de terceros no conservada; huella SHA-256 abreviada en ``.agents/workspace/inference-qualification-research/results/dataset-card-hashes.txt``)
     - ``mozilla-foundation/common_voice_17_0``: ``main`` en ``11dc88355e899d1bf2df74f01b904a8544a17b33``
     - Consulta 2026-11-29; ficha modificada 2025-10-24
     - Sin copia del corpus completo
     - Ficha y metadatos; sin código
     - CC0 según Mozilla (1.4.1); términos actuales de Mozilla Data Collective no legibles sin registro
   * - **FLORES+**. Frases paralelas multilingües (``eng_Latn``, ``spa_Latn``) (1.4.2)
     - Hugging Face ``openlanguagedata/flores_plus``
     - Ficha guardada en ``/tmp/exp142/qualification`` (no persistente; copia de terceros no conservada; huella SHA-256 abreviada en ``.agents/workspace/inference-qualification-research/results/dataset-card-hashes.txt``)
     - ``openlanguagedata/flores_plus``: ``main`` en ``286d1e920e5ad8cf3a5bbbb5baac111d13d082de``
     - Consulta 2026-11-29; ficha modificada 2026-11-22
     - Sin copia del corpus completo
     - Ficha y metadatos; sin código
     - CC BY-SA 4.0 con acceso condicionado (``gated: auto``): no realojar donde lo indexen rastreadores; mantenerlo fuera de datos de entrenamiento
   * - **WMT24++**. Google, inglés–español (México) por dominios, referencia posteditada (1.4.2)
     - Hugging Face ``google/wmt24pp``
     - Ficha guardada en ``/tmp/exp142/qualification`` (no persistente; copia de terceros no conservada; huella SHA-256 abreviada en ``.agents/workspace/inference-qualification-research/results/dataset-card-hashes.txt``)
     - ``google/wmt24pp``: ``main`` en ``fd7405c06494bc66a57b25f55d217a72f96e60dc``
     - Consulta 2026-11-29; ficha modificada 2026-07-30
     - Sin copia del corpus completo
     - Ficha y metadatos; sin código
     - Apache-2.0 (ficha)
   * - **TED (WIT3)**. Charlas TED traducidas por voluntarios, 2014 a 2016 (1.4.2)
     - Hugging Face ``IWSLT/ted_talks_iwslt``
     - Ficha guardada en ``/tmp/exp142/qualification`` (no persistente; copia de terceros no conservada; huella SHA-256 abreviada en ``.agents/workspace/inference-qualification-research/results/dataset-card-hashes.txt``)
     - ``IWSLT/ted_talks_iwslt``: ``main`` en ``39479634113d3d716305d294dfa5581fa29df496``
     - Consulta 2026-11-29; ficha modificada 2024-01-18
     - Sin copia del corpus completo
     - Ficha y metadatos; sin código
     - CC BY-NC-ND 4.0 (ficha)
   * - **MuST-C (inglés–español)**. Traducción de voz de charlas TED (1.4.2)
     - ``https://ict.fbk.eu/must-c/`` (no legible el 2026-11-29); espejo de solo texto ``kudo-research/mustc-en-es-text-only``
     - Ficha guardada en ``/tmp/exp142/qualification`` (no persistente; copia de terceros no conservada; sin huella conservada)
     - ``kudo-research/mustc-en-es-text-only``: ``main`` en ``c03311f799a8599b310cf2a5f43ee8a1f86cfd1f``
     - Consulta 2026-11-29; ficha modificada 2022-10-22
     - Sin copia del corpus completo
     - Ficha y metadatos; sin código
     - CC BY-NC-ND 4.0 declarada por el espejo; página oficial no legible
   * - **Europarl-ST v1.1**. Traducción de voz del Parlamento Europeo con segmentos (``segments.lst``) (1.4.2)
     - ``https://www.mllp.upv.es/europarl-st/`` (``README.md``)
     - Ficha guardada en ``/tmp/exp142/qualification`` (no persistente; copia de terceros no conservada; huella SHA-256 abreviada en ``.agents/workspace/inference-qualification-research/results/dataset-card-hashes.txt``)
     - — (versión v1.1, sin Git)
     - v1.1 (2020-09-03); consulta 2026-11-29
     - Sin copia del corpus completo
     - Ficha y metadatos; sin código
     - Construcción CC BY-NC 4.0; «All rights of the data belong to the European Union and respective copyright holders» (``README.md``, releído el 2026-11-29)
   * - **CoVoST 2**. Traducción de voz de Common Voice (1.4.2)
     - Hugging Face ``facebook/covost2``
     - Ficha guardada en ``/tmp/exp142/qualification`` (no persistente; copia de terceros no conservada; huella SHA-256 abreviada en ``.agents/workspace/inference-qualification-research/results/dataset-card-hashes.txt``)
     - ``facebook/covost2``: ``main`` en ``369b47c4c20aff1193b8edeeedc37d14ae28226b``
     - Consulta 2026-11-29; ficha modificada 2024-01-18
     - Sin copia del corpus completo
     - Ficha y metadatos; sin código
     - CC BY-NC 4.0 (ficha)
   * - **CML-TTS**. Voz multilingüe para TTS; español a 24 kHz (1.4.2)
     - Hugging Face ``ylacombe/cml-tts``
     - Ficha guardada en ``/tmp/exp142/qualification`` (no persistente; copia de terceros no conservada; huella SHA-256 abreviada en ``.agents/workspace/inference-qualification-research/results/dataset-card-hashes.txt``)
     - ``ylacombe/cml-tts``: ``main`` en ``48aedd7a8ea08efc75cae3e81fbefa9720df0812``
     - Consulta 2026-11-29; ficha modificada 2023-11-24
     - Sin copia del corpus completo
     - Ficha y metadatos; sin código
     - CC BY 4.0 (ficha)
   * - **LJSpeech**. Voz en inglés de una hablante para TTS (1.4.2)
     - Hugging Face ``keithito/lj_speech``
     - Ficha guardada en ``/tmp/exp142/qualification`` (no persistente; copia de terceros no conservada; huella SHA-256 abreviada en ``.agents/workspace/inference-qualification-research/results/dataset-card-hashes.txt``)
     - ``keithito/lj_speech``: ``main`` en ``1532a199abd253d1d9511ea04d6d7f45a12a39f9``
     - Consulta 2026-11-29; ficha modificada 2024-08-14
     - Sin copia del corpus completo
     - Ficha y metadatos; sin código
     - ``unlicense`` en los metadatos de la ficha
   * - **MIRACL**. Recuperación multilingüe con juicios de relevancia (español e inglés) (1.4.2)
     - Hugging Face ``miracl/miracl``
     - Ficha guardada en ``/tmp/exp142/qualification`` (no persistente; copia de terceros no conservada; huella SHA-256 abreviada en ``.agents/workspace/inference-qualification-research/results/dataset-card-hashes.txt``)
     - ``miracl/miracl``: ``main`` en ``5be20db9509754dadad47689368639fcec739c00``
     - Consulta 2026-11-29; ficha modificada 2024-12-29
     - Sin copia del corpus completo
     - Ficha y metadatos; sin código
     - Apache-2.0 (ficha)
   * - **SciFact (BEIR)**. Recuperación de afirmaciones científicas (1.4.2)
     - Hugging Face ``BeIR/scifact``
     - Ficha guardada en ``/tmp/exp142/qualification`` (no persistente; copia de terceros no conservada; huella SHA-256 abreviada en ``.agents/workspace/inference-qualification-research/results/dataset-card-hashes.txt``)
     - ``BeIR/scifact``: ``main`` en ``b3b5335604bf5ee3c4447671af975ea25143d4f5``
     - Consulta 2026-11-29; ficha modificada 2026-04-09
     - Sin copia del corpus completo
     - Ficha y metadatos; sin código
     - CC BY-SA 4.0 (ficha)
   * - **MS MARCO**. Microsoft, recuperación de pasajes (1.4.2)
     - Hugging Face ``microsoft/ms_marco``
     - Ficha guardada en ``/tmp/exp142/qualification`` (no persistente; copia de terceros no conservada; huella SHA-256 abreviada en ``.agents/workspace/inference-qualification-research/results/dataset-card-hashes.txt``)
     - ``microsoft/ms_marco``: ``main`` en ``a47ee7aae8d7d466ba15f9f0bfac3b3681087b3a``
     - Consulta 2026-11-29; ficha modificada 2024-01-04
     - Sin copia del corpus completo
     - Ficha y metadatos; sin código
     - No declarada en la ficha («More Information Needed»)
   * - **MMMU**. Comprensión multimodal de nivel universitario (1.4.2)
     - Hugging Face ``MMMU/MMMU``
     - Ficha guardada en ``/tmp/exp142/qualification`` (no persistente; copia de terceros no conservada; huella SHA-256 abreviada en ``.agents/workspace/inference-qualification-research/results/dataset-card-hashes.txt``)
     - ``MMMU/MMMU``: ``main`` en ``876ce5cb130f7f7e290ce4d9984357737d4db5cf``
     - Consulta 2026-11-29; ficha modificada 2026-10-05
     - Sin copia del corpus completo
     - Ficha y metadatos; sin código
     - Apache-2.0 (ficha), con descargo sobre los derechos de las fuentes
   * - **IWSLT 2017**. Traducción de charlas TED, IWSLT 2017 (1.4.2)
     - Hugging Face ``IWSLT/iwslt2017``
     - Ficha guardada en ``/tmp/exp142/qualification`` (no persistente; copia de terceros no conservada; huella SHA-256 abreviada en ``.agents/workspace/inference-qualification-research/results/dataset-card-hashes.txt``)
     - ``IWSLT/iwslt2017``: ``main`` en ``c18a4f81a47ae6fa079fe9d32db288ddde38451d``
     - Consulta 2026-11-29; ficha modificada 2023-04-05
     - Sin copia del corpus completo
     - Ficha y metadatos; sin código
     - CC BY-NC-ND 4.0 (ficha; la autoridad registra CC BY-NC-ND sin versión)
   * - **SlideVQA**. Preguntas sobre diapositivas (1.4.2)
     - Hugging Face ``NTT-hil-insight/SlideVQA``
     - Sin copia
     - ``NTT-hil-insight/SlideVQA``: ``main`` en ``e780ea258d734958befbfaed19fa059584642ca8``
     - Consulta 2026-11-29; ficha modificada 2025-03-27
     - Sin copia del corpus completo
     - Ficha y metadatos; sin código
     - Sin campo de licencia; acceso con aceptación (``gated: auto``)
   * - **ChartQA**. Preguntas sobre gráficos (1.4.2)
     - Hugging Face ``HuggingFaceM4/ChartQA``
     - Sin copia
     - ``HuggingFaceM4/ChartQA``: ``main`` en ``b605b6e08b57faf4359aeb2fe6a3ca595f99b6c5``
     - Consulta 2026-11-29; ficha modificada 2024-03-05
     - Sin copia del corpus completo
     - Ficha y metadatos; sin código
     - GPL-3.0 (ficha)

.. list-table:: Conocimiento y disposición (campos 14 a 20)
   :header-rows: 1
   :widths: auto

   * - Referencia
     - Investigación existente y autoridad
     - Hallazgos
     - Aplicabilidad
     - Restricciones
     - Reutilización y disposición
     - Investigación pendiente
     - Profundidad (1.4.1; 1.4.2)
   * - PocketPal Device Rules
     - :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §3
     - QF-01 a QF-05 (identidad de SoC, banda de RAM; exclusión de Qwen3.5-9B no prueba incompatibilidad)
     - SUP-P10, R-39
     - Sin licencia
     - Sin licencia o comercial: solo conocimiento; no se copia la expresión; ``EXTENDS_EXISTING``
     - Ninguna inmediata
     - Profunda
   * - XeBench
     - :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §4; :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`
     - QF-06, QF-08 (medir en el contexto real; sin calidad no hay cualificación); H-16
     - SUP-P10, R-42
     - Pesos con licencia propia
     - Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING``
     - Ejecutar sus 28 pruebas
     - Profunda
   * - Edge LLM Bench
     - :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §5
     - QF-17; protocolo RTF de ASR reutilizado en el experimento (§11)
     - Métodos
     - Resultados no son de ehangor
     - Permisiva: copiable o adaptable con aviso y atribución; métodos ``EXTENDS_EXISTING``; resultados ``NOT_APPLICABLE``
     - Ninguna
     - Comparativa
   * - PocketPal Leaderboard
     - :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §2 y §5
     - QF-05, QF-17 (12 902 envíos; valores implausibles sin filtrar)
     - Contraste, nunca resultado de ehangor
     - Datos de la comunidad
     - Documento: se parafrasea y se cita; ``NOT_APPLICABLE`` como resultado
     - Ninguna
     - Comparativa
   * - Layla Benchmarks
     - :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §2 y §5
     - QF-17
     - Contraste, nunca resultado de ehangor
     - Aplicación de una sola página: metodología ``UNVERIFIED``
     - Documento: se parafrasea y se cita; ``NOT_APPLICABLE`` como resultado
     - Metodología no legible sin JavaScript
     - Inaccesible o no verificada
   * - TokForge Leaderboard
     - :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §2 y §5
     - QF-17 (mezcla métodos de combinación)
     - Contraste, nunca resultado de ehangor
     - Datos de la comunidad
     - Documento: se parafrasea y se cita; ``NOT_APPLICABLE`` como resultado
     - Ninguna
     - Comparativa
   * - Pocket AI Lab
     - :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §2 y §5
     - QF-17 (protocolo con espera térmica y suite de calidad)
     - Contraste, nunca resultado de ehangor
     - Un solo dispositivo
     - Documento: se parafrasea y se cita; ``NOT_APPLICABLE`` como resultado
     - Ninguna
     - Comparativa
   * - LibriSpeech
     - :ref:`cualificación de inferencia, §18.2 <knowledge-base-research-inference-qualification-analysis-182-inventario-de-corpus-candidatos>`; §8 (1.4.1)
     - QF-24
     - ASR en inglés, lectura limpia
     - Atribución; no es conferencia ni contenido técnico
     - Corpus de evaluación: ``EXTENDS_EXISTING``
     - Ninguna
     - Comparativa (1.4.2)
   * - MLS
     - :ref:`cualificación de inferencia, §18.2 <knowledge-base-research-inference-qualification-analysis-182-inventario-de-corpus-candidatos>`
     - QF-24
     - ASR en inglés y español; TTS
     - Atribución
     - Corpus de evaluación: ``NEW_CANDIDATE``
     - Ninguna
     - Comparativa (1.4.2)
   * - VoxPopuli
     - :ref:`cualificación de inferencia, §18.2 <knowledge-base-research-inference-qualification-analysis-182-inventario-de-corpus-candidatos>`
     - QF-24
     - ASR en inglés y español, acentos L2
     - Aviso del Parlamento Europeo: reproducir el elemento completo y citar la fuente
     - Corpus de evaluación: ``NEW_CANDIDATE``
     - Ninguna
     - Comparativa (1.4.2)
   * - FLEURS
     - :ref:`cualificación de inferencia, §18.2 <knowledge-base-research-inference-qualification-analysis-182-inventario-de-corpus-candidatos>`; §8 (1.4.1)
     - QF-24
     - ASR y traducción con la misma frase en inglés y español
     - Atribución; habla leída de frases cortas
     - Corpus de evaluación: ``EXTENDS_EXISTING``
     - Ninguna
     - Comparativa (1.4.2)
   * - AMI Meeting Corpus
     - :ref:`cualificación de inferencia, §18.2 <knowledge-base-research-inference-qualification-analysis-182-inventario-de-corpus-candidatos>`; §8 (1.4.1)
     - QF-24
     - ASR de reuniones con tiempos por segmento
     - Atribución; inglés
     - Corpus de evaluación: ``EXTENDS_EXISTING``
     - Ninguna
     - Comparativa (1.4.2)
   * - Earnings-21
     - :ref:`cualificación de inferencia, §18.2 <knowledge-base-research-inference-qualification-analysis-182-inventario-de-corpus-candidatos>`; §8 (1.4.1)
     - QF-24, QF-26
     - ASR de entidades y números con tiempos por token
     - Compartir igual en derivados distribuidos
     - Corpus de evaluación: ``EXTENDS_EXISTING``
     - Ninguna
     - Comparativa (1.4.2)
   * - Earnings-22
     - :ref:`cualificación de inferencia, §18.2 <knowledge-base-research-inference-qualification-analysis-182-inventario-de-corpus-candidatos>`
     - QF-24
     - ASR con acentos y entidades
     - Licencia del original sin verificar
     - Corpus de evaluación: ``UNVERIFIED``
     - Leer la fuente original
     - Comparativa (1.4.2)
   * - People's Speech
     - :ref:`cualificación de inferencia, §18.2 <knowledge-base-research-inference-qualification-analysis-182-inventario-de-corpus-candidatos>`
     - QF-24, QF-26
     - ASR en inglés diverso
     - Licencia por elemento; partes con compartir igual
     - Corpus de evaluación: ``NEW_CANDIDATE``
     - Filtrar por licencia antes de usar
     - Comparativa (1.4.2)
   * - ACL 60/60
     - :ref:`cualificación de inferencia, §18.2 <knowledge-base-research-inference-qualification-analysis-182-inventario-de-corpus-candidatos>`; §8 (1.4.1)
     - QF-24, QF-25, QF-27
     - ASR y traducción de contenido técnico
     - Licencia del original sin verificar; crear referencias en español solo si la licencia lo permite
     - Corpus de evaluación: ``UNVERIFIED``
     - Licencia del conjunto original
     - Comparativa (1.4.2)
   * - TED-LIUM
     - :ref:`cualificación de inferencia, §18.2 <knowledge-base-research-inference-qualification-analysis-182-inventario-de-corpus-candidatos>`
     - QF-24, QF-26
     - ASR de charlas
     - No comercial y sin derivados; fuente oficial inaccesible
     - Corpus de evaluación: ``UNVERIFIED``
     - Localizar la fuente oficial
     - Comparativa (1.4.2)
   * - Common Voice
     - :ref:`cualificación de inferencia, §18.2 <knowledge-base-research-inference-qualification-analysis-182-inventario-de-corpus-candidatos>`; §8 (1.4.1)
     - QF-24
     - ASR con acentos en inglés y español
     - Términos de distribución no leídos
     - Corpus de evaluación: ``UNVERIFIED``
     - Leer los términos de Mozilla Data Collective
     - Comparativa (1.4.2)
   * - FLORES+
     - :ref:`cualificación de inferencia, §18.2 <knowledge-base-research-inference-qualification-analysis-182-inventario-de-corpus-candidatos>`
     - QF-24, QF-26
     - Traducción inglés–español
     - Compartir igual y condiciones de acceso
     - Corpus de evaluación: ``NEW_CANDIDATE``
     - Ninguna
     - Comparativa (1.4.2)
   * - WMT24++
     - :ref:`cualificación de inferencia, §18.2 <knowledge-base-research-inference-qualification-analysis-182-inventario-de-corpus-candidatos>`
     - QF-24
     - Traducción inglés–español
     - Excluir ``is_bad_source``
     - Corpus de evaluación: ``NEW_CANDIDATE``
     - Ninguna
     - Comparativa (1.4.2)
   * - TED (WIT3)
     - :ref:`cualificación de inferencia, §18.2 <knowledge-base-research-inference-qualification-analysis-182-inventario-de-corpus-candidatos>`
     - QF-24, QF-26
     - Traducción inglés–español de charlas
     - No comercial y sin derivados
     - Corpus de evaluación: ``NEW_CANDIDATE`` (solo investigación)
     - Ninguna
     - Comparativa (1.4.2)
   * - MuST-C (inglés–español)
     - :ref:`cualificación de inferencia, §18.2 <knowledge-base-research-inference-qualification-analysis-182-inventario-de-corpus-candidatos>`
     - QF-24, QF-26
     - Traducción de voz inglés–español
     - No comercial y sin derivados; fuente oficial inaccesible
     - Corpus de evaluación: ``UNVERIFIED``
     - Leer la fuente oficial
     - Comparativa (1.4.2)
   * - Europarl-ST v1.1
     - :ref:`cualificación de inferencia, §18.2 <knowledge-base-research-inference-qualification-analysis-182-inventario-de-corpus-candidatos>`
     - QF-24, QF-26
     - Traducción de voz inglés–español con tiempos
     - No comercial; derechos de la Unión Europea sobre los datos
     - Corpus de evaluación: ``NEW_CANDIDATE`` (solo investigación)
     - Ninguna
     - Comparativa (1.4.2)
   * - CoVoST 2
     - :ref:`cualificación de inferencia, §18.2 <knowledge-base-research-inference-qualification-analysis-182-inventario-de-corpus-candidatos>`
     - QF-24
     - Solo español→inglés (no inglés→español)
     - No comercial
     - Corpus de evaluación: ``NOT_APPLICABLE`` para inglés→español
     - Ninguna
     - Comparativa (1.4.2)
   * - CML-TTS
     - :ref:`cualificación de inferencia, §18.2 <knowledge-base-research-inference-qualification-analysis-182-inventario-de-corpus-candidatos>`
     - QF-24
     - TTS en español
     - Atribución
     - Corpus de evaluación: ``NEW_CANDIDATE``
     - Ninguna
     - Comparativa (1.4.2)
   * - LJSpeech
     - :ref:`cualificación de inferencia, §18.2 <knowledge-base-research-inference-qualification-analysis-182-inventario-de-corpus-candidatos>`
     - QF-24
     - TTS en inglés
     - Ninguna declarada
     - Corpus de evaluación: ``NEW_CANDIDATE``
     - Ninguna
     - Comparativa (1.4.2)
   * - MIRACL
     - :ref:`cualificación de inferencia, §18.2 <knowledge-base-research-inference-qualification-analysis-182-inventario-de-corpus-candidatos>`
     - QF-24
     - Búsqueda semántica en español e inglés
     - Ninguna declarada
     - Corpus de evaluación: ``NEW_CANDIDATE``
     - Ninguna
     - Comparativa (1.4.2)
   * - SciFact (BEIR)
     - :ref:`cualificación de inferencia, §18.2 <knowledge-base-research-inference-qualification-analysis-182-inventario-de-corpus-candidatos>`
     - QF-24
     - Búsqueda técnica en inglés
     - Compartir igual
     - Corpus de evaluación: ``NEW_CANDIDATE``
     - Ninguna
     - Comparativa (1.4.2)
   * - MS MARCO
     - :ref:`cualificación de inferencia, §18.2 <knowledge-base-research-inference-qualification-analysis-182-inventario-de-corpus-candidatos>`
     - QF-24
     - Búsqueda
     - Licencia sin declarar
     - Corpus de evaluación: ``UNVERIFIED``
     - Leer las condiciones de Microsoft
     - Comparativa (1.4.2)
   * - MMMU
     - :ref:`cualificación de inferencia, §18.2 <knowledge-base-research-inference-qualification-analysis-182-inventario-de-corpus-candidatos>`
     - QF-24
     - Comprensión visual
     - Derechos de las fuentes de las imágenes
     - Corpus de evaluación: ``NEW_CANDIDATE``
     - Ninguna
     - Comparativa (1.4.2)
   * - IWSLT 2017
     - :ref:`cualificación de inferencia, §18.3 <knowledge-base-research-inference-qualification-analysis-183-condiciones-de-uso-y-conservacion>`
     - QF-24
     - Sin par inglés–español
     - No comercial y sin derivados
     - Corpus de evaluación: ``NOT_APPLICABLE``
     - Ninguna
     - Comparativa (1.4.2)
   * - SlideVQA
     - :ref:`cualificación de inferencia, §18.1 <knowledge-base-research-inference-qualification-analysis-181-referencia-necesaria-por-actividad>`
     - QF-24
     - Comprensión de diapositivas
     - Licencia sin declarar
     - Corpus de evaluación: ``UNVERIFIED``
     - Leer las condiciones de acceso
     - Comparativa (1.4.2)
   * - ChartQA
     - :ref:`cualificación de inferencia, §18.1 <knowledge-base-research-inference-qualification-analysis-181-referencia-necesaria-por-actividad>`
     - QF-24
     - Comprensión de gráficos
     - Copyleft sobre derivados distribuidos
     - Corpus de evaluación: ``NEW_CANDIDATE`` (condicionado)
     - Ninguna
     - Comparativa (1.4.2)

Organización multiplataforma (1.4.1)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Identidad, revisión y disponibilidad (campos 1 a 13)
   :header-rows: 1
   :widths: auto

   * - Referencia e identidad
     - Origen
     - Copia local
     - Rama y commit
     - Fecha o versión
     - Árbol y profundidad
     - Código, documentación y pruebas
     - Licencia
   * - **Electron Cash**. Electron-Cash, monedero Bitcoin Cash; referencia de organización (§49)
     - ``https://github.com/Electron-Cash/Electron-Cash``
     - ``/tmp/Electron-Cash``
     - ``master`` en ``eb43136013ee6eec5613563c682b40795ede608e``
     - 2026-11-18; versión ``4.4.6``
     - limpio; completo (12 840 commits)
     - Copia de trabajo completa; documentación: 13 rutas; pruebas: 54 rutas (por nombre, no ejecutadas)
     - MIT (``LICENCE``); ``ios/`` con ``LICENCE`` y ``LICENSE`` propios
   * - **Electrum**. spesmilo, monedero Bitcoin
     - ``https://github.com/spesmilo/electrum``
     - ``/tmp/electrum``
     - ``master`` en ``fa102a2501a9db6442330348d75c88586a94fb21``
     - 2026-11-26
     - limpio; completo (21 123 commits)
     - Copia de trabajo completa; documentación: 22 rutas; pruebas: 146 rutas (por nombre, no ejecutadas)
     - MIT (``LICENCE``)
   * - **Chaquopy**. chaquo, Python en Android (documentación)
     - ``https://github.com/chaquo/chaquopy``
     - ``/tmp/ref141/chaquopy``
     - ``master`` en ``be3fa4825a864df3fd09c289f3a10974efa2aa1c``
     - 2026-11-27
     - limpio; superficial (1 commit); filtro ``blob:none``; *sparse*
     - Copia de trabajo parcial (33 de 2096 archivos materializados); documentación: 58 rutas; pruebas: 805 rutas (por nombre, no ejecutadas)
     - MIT (``LICENSE.txt``)
   * - **Briefcase**. BeeWare, empaquetado (documentación)
     - ``https://github.com/beeware/briefcase``
     - ``/tmp/ref141/briefcase``
     - ``main`` en ``bcaa5fd6c22ca02b4cb50762784fe571a7a93367``
     - 2026-11-25
     - limpio; superficial (1 commit); filtro ``blob:none``; *sparse*
     - Copia de trabajo parcial (56 de 859 archivos materializados); documentación: 175 rutas; pruebas: 569 rutas (por nombre, no ejecutadas)
     - BSD-3-Clause
   * - **CPython (documentación)**. Python Software Foundation, ``Doc/using/ios.rst`` y ``android.rst``
     - ``https://github.com/python/cpython``
     - ``/tmp/ref141/cpython-docs``
     - ``main`` en ``6e8fc180ab27d2d5eec54e2e84a019771e1dcff5``
     - 2026-11-29
     - limpio; superficial (1 commit); filtro ``blob:none``; *sparse*
     - Copia de trabajo parcial (3 de 5757 archivos materializados); documentación: 1002 rutas; pruebas: 1881 rutas (por nombre, no ejecutadas)
     - PSF License

.. list-table:: Conocimiento y disposición (campos 14 a 20)
   :header-rows: 1
   :widths: auto

   * - Referencia
     - Investigación existente y autoridad
     - Hallazgos
     - Aplicabilidad
     - Restricciones
     - Reutilización y disposición
     - Investigación pendiente
     - Profundidad (1.4.1; 1.4.2)
   * - Electron Cash
     - :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §3 (autoridad); :ref:`análisis de requisitos, §5.1, §15 y §16 <requirements-requirements-analysis-51-referencias>`, §16.8; :ref:`interesados y necesidades, §8 <business-stakeholders-and-needs-8-organizacion-en-productos-de-referencia>`
     - MP-01 a MP-04, MP-06, MP-16, MP-17 (Chaquopy 17.0.0 y Python 3.13; iOS histórico; sin runtime común)
     - Organización multiplataforma
     - Ninguna
     - Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING``
     - Ruedas de 16 KB sin comprobar (MP-16)
     - Profunda
   * - Electrum
     - :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, §4; :ref:`análisis de requisitos, §5.1, §15 y §16 <requirements-requirements-analysis-51-referencias>`, §16.8; :ref:`interesados y necesidades, §8 <business-stakeholders-and-needs-8-organizacion-en-productos-de-referencia>`
     - Contraste de la cadena Android; etiquetas por identidad estable
     - Contraste
     - Ninguna
     - Permisiva: copiable o adaptable con aviso y atribución
     - Ninguna
     - Comparativa
   * - Chaquopy
     - :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`; :ref:`análisis de requisitos, §5.1, §15 y §16 <requirements-requirements-analysis-51-referencias>`, §16.8
     - MP-01, MP-17 (el plugin fijado es 17.0.0; la documentación citada antes, 17.2)
     - Integración Python en Android
     - Ninguna
     - Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING``
     - Ninguna
     - Comparativa
   * - Briefcase
     - :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`
     - MP-02, MP-17
     - Cadena vigente iOS/Android
     - Ninguna
     - Permisiva: copiable o adaptable con aviso y atribución
     - Ninguna
     - Comparativa
   * - CPython (documentación)
     - :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`
     - MP-02, MP-17
     - Restricciones oficiales de Python móvil
     - Ninguna
     - Permisiva: copiable o adaptable con aviso y atribución
     - Ninguna
     - Comparativa

Catálogos de descubrimiento (1.4.1)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Identidad, revisión y disponibilidad (campos 1 a 13)
   :header-rows: 1
   :widths: auto

   * - Referencia e identidad
     - Origen
     - Copia local
     - Rama y commit
     - Fecha o versión
     - Árbol y profundidad
     - Código, documentación y pruebas
     - Licencia
   * - **awesome-mobile-llm**. stevelaskaridis, catálogo
     - ``https://github.com/stevelaskaridis/awesome-mobile-llm``
     - ``/tmp/ref141/awesome-mobile-llm``
     - ``master`` en ``5ca886eaa9c70d92caac712976ccb431dcdd758b``
     - 2026-10-27
     - limpio; superficial (1 commit); filtro ``blob:limit=5242880``
     - Copia de trabajo completa; documentación: 3 rutas; pruebas: 0 rutas (por nombre, no ejecutadas)
     - Apache-2.0 (``LICENSE``)
   * - **awesome-build-local-ai-apps**. nobodywho-ooo, catálogo
     - ``https://github.com/nobodywho-ooo/awesome-build-local-ai-apps``
     - ``/tmp/ref141/awesome-build-local-ai-apps``
     - ``main`` en ``8c6c2176a27c0c82e56c363f76430a135cb19dfd``
     - 2026-08-20
     - limpio; superficial (1 commit); filtro ``blob:limit=5242880``
     - Copia de trabajo completa; documentación: 1 rutas; pruebas: 0 rutas (por nombre, no ejecutadas)
     - **Sin licencia** (solo ``README.md``)

.. list-table:: Conocimiento y disposición (campos 14 a 20)
   :header-rows: 1
   :widths: auto

   * - Referencia
     - Investigación existente y autoridad
     - Hallazgos
     - Aplicabilidad
     - Restricciones
     - Reutilización y disposición
     - Investigación pendiente
     - Profundidad (1.4.1; 1.4.2)
   * - awesome-mobile-llm
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §3
     - Lista Off Grid con la URL anterior ``alichherawalla/off-grid-mobile``
     - Descubrimiento; no es evidencia de funcionamiento
     - Verificar fuentes primarias
     - Permisiva: copiable o adaptable con aviso y atribución
     - Ninguna
     - Comparativa
   * - awesome-build-local-ai-apps
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`
     - Descubrimiento
     - Descubrimiento; no es evidencia de funcionamiento
     - Sin licencia
     - Sin licencia o comercial: solo conocimiento; no se copia la expresión
     - Ninguna
     - Comparativa

Referencias inaccesibles o no verificadas (1.4.1)
-------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Referencia
     - Qué falta
     - Evidencia disponible
     - Cómo continuar
   * - ONNX Runtime
     - Código y licencia: ``git clone`` falló («could not read Username»). 1.4.2: falta solo el código fuente
     - Documentación web; uso como dependencia de sherpa-onnx (INF-28). 1.4.2: ``LICENSE.txt`` MIT de la copia vendorizada en Moonshine ``d8d8fa2``
     - Clonar desde un entorno con acceso
   * - Layla
     - Código; sitio no accesible desde la sesión
     - Ficha de App Store
     - Ninguna sin acceso
   * - Private LLM
     - Código; sitio no accesible desde la sesión
     - Ficha de App Store
     - Ninguna sin acceso
   * - Locally AI
     - Código (aplicación cerrada)
     - Ficha de App Store y blog oficial de LM Studio
     - Ninguna sin acceso
   * - Local AI Studio
     - Código: el repositorio solo tiene ``README.md``, ``LICENSE``, ``.gitignore`` y ``.gitattributes``
     - README
     - Ninguna
   * - Layla Benchmarks
     - Metodología: la página requiere JavaScript
     - Título y descripción del HTML
     - Leer con un navegador
   * - RUP
     - Texto fuente
     - Adaptación ya documentada
     - Obtener el texto si se necesita citarlo
   * - Opal
     - Identidad: no hay evidencia de que ``opal-mediaplayer`` sea la «Opal» de la instrucción (§46). 1.4.2: el candidato está identificado (``Opal.MediaPlayer``, ``eaf4ef1``); sigue sin evidencia la correspondencia, y una búsqueda web no encontró otro «Opal» multimedia
     - README y ``REUSE.toml`` del candidato (PB-23, PB-37)
     - Decisión del Responsable sobre la identidad (D141-09)
   * - Repositorios privados de Off Grid AI (1.4.2)
     - ``off-grid-ai/shared`` (doce paquetes ``@offgrid/*`` y ``automation``), ``off-grid-ai/mobile-pro`` (submódulo ``pro`` de OGAM): ``git ls-remote`` pide credenciales el 2026-11-29. ``desktop-pro``, ``operator-ui`` y ``executorch-speech``, citados por el escritorio, no se intentaron
     - Nombres, rutas, licencia declarada en el *lockfile*, pruebas públicas que los usan (no ejecutables sin ellos)
     - No es una referencia aparte: limita la ficha de Off Grid AI; no se intenta acceso con credenciales
   * - Origen de ``libggml-htp`` y QNN en Off Grid AI (1.4.2)
     - Existencia pública de ``llama.rn-evergreen`` y licencia y versión de las bibliotecas QNN y HTP
     - Rutas y nombres en el árbol de OGAM; sin avisos (OGP-13)
     - Investigación pendiente de la ficha de Off Grid AI
   * - Common Voice (1.4.2)
     - Términos de distribución de Mozilla Data Collective (no legibles sin registro)
     - Ficha de Hugging Face; CC0 declarada por Mozilla en la 1.4.1
     - Leer los términos con registro, si el Responsable lo autoriza
   * - TED-LIUM (1.4.2)
     - Fuente oficial: OpenSLR 51 responde «Resource not found»
     - Espejo ``distil-whisper/tedlium`` (CC BY-NC-ND 3.0 declarada)
     - Localizar la fuente oficial
   * - MuST-C (1.4.2)
     - Fuente oficial: ``ict.fbk.eu`` redirige a una página genérica y ``mt.fbk.eu`` devuelve 404
     - Espejo de solo texto (CC BY-NC-ND 4.0 declarada)
     - Localizar la fuente oficial

Revisiones con deriva comprobada (1.4.1)
----------------------------------------

``git ls-remote`` del 2026-11-29 sobre la rama de cada clon anterior. Las demás referencias anteriores (VoiceBlueprintPro, Electron Cash, Seal, VidBee, YTDownload-2026, YoutubeDL, Parabolic, Open Video Downloader, LibVLCSharp ``3.x``, vlc-android, NewPipeExtractor, Sphinx, Thyrox, ``kaupamex-docs``, ``queued-media-downloader`` y kimi-k3-in-c) coinciden con su remoto. Ninguna se actualizó: ninguna pregunta de la 1.4.1 depende de una revisión posterior y los hallazgos registrados se refieren a la revisión fijada.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Referencia
     - Revisión inventariada
     - Rama remota el 2026-11-29

   * - VoiceStudio
     - ``d9061408c20406dfb1b1cbb80450549533c70b0a``
     - ``4aa2cd27b680be9e3a9192be8240975a90fcb003``
   * - Ghost-Downloader-3
     - ``b824a78faaa7cad4f33af8e6d165d7667beb712a``
     - ``8f8de490684a0e4b5e695c82c3f899a4509efd69``
   * - NewPipe
     - ``62c87aa6b7556e260d5639da1d23240cfba17e6e``
     - ``437228f9c9710c73fba411c2c7e193a31e8bcaa3``
   * - YTDLnis
     - ``0c2fd4ebeb52dd21e9b679993bc944d07a519b3e``
     - ``16f5c91ad8850b30289c1e06b1ffd90868544f99``
   * - Edge0
     - ``b6eedb9af938d10d9ebae3116aa0a3469b8ac27e``
     - ``64d30fd497b8d28602b4ec1870fcaee7d42c9375``
   * - Janas
     - ``615be069c3659f3dc78a5423d80a2c55cd82ed03``
     - ``7675e51e7cae772851204edcd57f8b068204fa72``
   * - Electrum
     - ``fa102a2501a9db6442330348d75c88586a94fb21``
     - ``5cda0bf3b3331ff7122d5fd01e394ece9422ada2``

**1.4.2** (``git ls-remote`` del 2026-11-29, 22:07 UTC). Coinciden con su remoto: OGAM ``25ed01f``, SmolChat-Android ``af1ad0a``, Off Grid AI Desktop ``fe1b086`` (también ``off-grid-ai/OGAD``), Moonshine ``d8d8fa2``, Android-Document-QA ``e9d3403``, Sentence-Embeddings-Android ``3945171``, CLIP-Android ``34f8139``, Segment-Anything-Android ``5efe3b5`` y Depth-Anything-Android ``f4adf99``. Con deriva, sin actualizar (los hallazgos se fijan a la revisión inventariada):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Referencia
     - Revisión inventariada
     - Rama remota el 2026-11-29
   * - llama.cpp
     - ``918fe468dbaae80bcdaf975c1b368023f2578ead`` y ``0ec4027a2a0183de87c007069adddc06e665f7de``
     - ``f6d944f6d5d3fd08e21414811d592a68d1f2c558``
   * - cpu_features
     - ``4539c9bfc334f65acdf9db346a7411b789bd542a`` (fijada por SmolChat-Android)
     - ``4814778e45acc394b37ca0837441ad32a2305bb1``

Licencias verificadas por componente (1.4.2, §144)
--------------------------------------------------

Verificación independiente del 2026-11-29: cada licencia se leyó en el archivo del propio componente (``LICENSE``, ``NOTICE``, ``package.json``, ``package-lock.json``, ficha del modelo en su commit) y no en la propuesta del frente que lo investigó. La licencia principal de una referencia **no se extiende** a sus dependencias, binarios, modelos ni artefactos distribuidos. Niveles: *Inspeccionado* (archivo de licencia leído en la copia o en el commit), *Declarado* (manifiesto, *lockfile* o metadatos de ficha, sin texto de licencia propio), *Sin declarar* y ``UNVERIFIED``. Las licencias de modelos son insumo de D141-06; no deciden la utilización por el producto.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Componente
     - Revisión
     - Licencia
     - Fuente y nivel
     - Observación (divergencias; qué no se extiende)
   * - Off Grid AI (repositorio OGAM)
     - ``25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90``
     - MIT
     - ``LICENSE`` (Inspeccionado)
     - Solo el código del repositorio
   * - Paquetes ``@offgrid/*`` (doce, de ``off-grid-ai/shared``)
     - ``0.0.1`` en el *lockfile*; el commit de ``shared`` no está fijado en la publicación
     - AGPL-3.0-only
     - ``package-lock.json`` (Declarado; repositorio privado)
     - ``@offgrid/automation`` solo aparece como dependencia de ``sync``, sin licencia declarada en el *lockfile*
   * - Off Grid AI Desktop
     - ``fe1b086f7cb9855928287dd056614c59d5c9537d``
     - AGPL-3.0-only
     - ``LICENSE`` y ``package.json`` (Inspeccionado)
     - No es MIT como el móvil
   * - Submódulos ``pro`` (``mobile-pro`` ``1674d818…``, ``desktop-pro`` ``3abd3680…``)
     - Commits fijados por cada aplicación
     - Desconocida
     - Inaccesibles; ``docs/pro-licensing-plan.md`` de OGAM declara una versión Pro por clave
     - ``UNVERIFIED``
   * - SmolChat-Android
     - ``af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3``
     - Apache-2.0
     - ``LICENSE`` (Inspeccionado)
     - No cubre los modelos que descarga
   * - VoiceBlueprintPro
     - ``e9a2a637d8710dfa7106c988c50be9525ce6d768``
     - AGPL-3.0 (aplicación)
     - ``LICENSE`` y ``NOTICE`` (Inspeccionado)
     - ``NOTICE``: ``omnivoice/`` Apache-2.0; pesos por modelo en ``backend/config/model_licenses.json``
   * - llama.cpp y GGML
     - ``918fe468…`` y ``0ec4027a…``
     - MIT («The ggml authors»)
     - ``LICENSE`` raíz de las dos revisiones (Inspeccionado)
     - GGML está en ``ggml/`` bajo la misma licencia; el *backend* ``ggml-hexagon`` es fuente MIT, pero eso no dice nada de los binarios ``libggml-htp`` que distribuye OGAM; ``vendor/`` con licencias propias (MIT)
   * - whisper.cpp
     - ``79b11911d9d38c4be2fc7dc8b4efeff3324c090f``
     - MIT
     - ``LICENSE`` (Inspeccionado)
     - Los normalizadores de ``tests/`` tienen su propio ``LICENSE``
   * - Moonshine (código)
     - ``d8d8fa29d05ca67441a7719e70099f9f48917a93``
     - MIT, salvo ``core/third-party``
     - ``LICENSE`` y ``docs/license.md`` (Inspeccionado)
     - Eigen limitado al subconjunto MPL-2.0; ONNX Runtime MIT
   * - Moonshine (modelos de ASR)
     - ``d8d8fa2`` (``LICENSE``, sección 2)
     - MIT por omisión; **Moonshine AI Community License** para los modelos no *streaming* que no son de inglés (árabe, japonés, coreano, mandarín, ucraniano y vietnamita, Base y Tiny; español, Base)
     - ``LICENSE`` (Inspeccionado)
     - Community License: investigación y uso no comercial; uso comercial con registro y solo por debajo de 1 M USD de ingresos anuales; prohíbe usar salidas para crear o mejorar modelos generativos fundacionales; aviso y «Powered by Moonshine AI» al distribuir. TTS y G2P con licencias propias
   * - Modelos Moonshine que descarga SmolChat-Android
     - Hugging Face ``shubhxm0204/moonshine-asr-models`` en ``ab91fbd10f9fc2e93dd1a60086de3da3a4d3303f`` (SmolChat descarga de ``main``)
     - Ficha: MIT
     - Ficha y lista de archivos (Declarado)
     - **Divergencia:** incluye ``base-zh.zip`` (mandarín Base), que el titular lista bajo la Community License; que el ZIP sea el modelo no *streaming* es inferencia por ``ASRModelArch.BASE``. La ficha de un redistribuidor no sustituye la licencia del titular
   * - cpu_features
     - ``4539c9bfc334f65acdf9db346a7411b789bd542a``
     - Apache-2.0
     - ``LICENSE`` (Inspeccionado)
     - —
   * - ONNX Runtime
     - Copia vendorizada en Moonshine ``d8d8fa2``; ``onnxruntime-node`` 1.30.0 y ``onnxruntime-android`` 1.17.0 como dependencias
     - MIT
     - ``core/third-party/onnxruntime/LICENSE.txt`` (Inspeccionado en copia de tercero)
     - Repositorio fuente sin clonar; las versiones de los paquetes no se leyeron
   * - *Bindings*: ``llama.rn`` y ``@ogai/llama.rn``
     - ``a8b691b`` (0.13.0-rc.12); ``@ogai/llama.rn`` 0.13.0-b12722
     - MIT
     - ``LICENSE`` de ``llama.rn`` (Inspeccionado); *lockfile* de OGAM para ``@ogai/llama.rn`` (Declarado)
     - ``vendor/`` de ``llama.rn`` con licencias propias (OpenCL, ``codec.cpp``)
   * - *Bindings*: ``whisper.rn``, ``react-native-executorch``
     - 0.7.4; 0.11.1
     - MIT
     - *Lockfile* de OGAM (Declarado)
     - PocketPal AI aplica un parche local a ``whisper.rn`` 0.7.4
   * - *Binding*: ``litertlm-android``
     - 0.20.0 (Maven, OGAM)
     - No leída en el artefacto
     - —
     - LiteRT-LM es Apache-2.0 en su repositorio (1.4.1); no se extiende sin leer el artefacto: ``UNVERIFIED``
   * - Bibliotecas nativas QNN y HTP de OGAM
     - ``android/app/src/main/assets/qnnlibs`` (22 bibliotecas ``libQnn*``) y ``ggml-hexagon`` (``libggml-htp-v73`` a ``v85``)
     - **Sin declarar**
     - Ningún archivo de licencia ni aviso en el árbol (Inspeccionado: ausencia)
     - Binarios de proveedor redistribuidos sin procedencia ni versión (OGP-13): no auditables ni redistribuibles con la evidencia disponible
   * - ``native/video`` de OGAM
     - ``25ed01f``
     - MIT (stable-diffusion.cpp, leejet)
     - ``native/video/RUNTIME-LICENSE`` (Inspeccionado)
     - —
   * - ``all-MiniLM-L6-v2-Q8_0.gguf`` (OGAM)
     - En el árbol de ``25ed01f`` (25 008 064 bytes; SHA-256 ``263215c3cadd6e16740741a7624ab4cbb6c8e777688bd5331ecfbf5681c2f8ed``)
     - Apache-2.0
     - El SHA-256 coincide con el del archivo de ``second-state/All-MiniLM-L6-v2-Embedding-GGUF`` en ``544f204f2eaa2d71361ffc74d6df7170285b286a`` (ficha Apache-2.0; procedencia hallada por el frente de adquisición y recomprobada aquí); modelo base ``sentence-transformers/all-MiniLM-L6-v2`` en ``1110a243fdf4706b3f48f1d95db1a4f5529b4d41``, Apache-2.0 (Declarado)
     - OGAM no registra en su árbol ni la procedencia ni el hash del archivo
   * - ``nsfw_384_xnnpack_fp32.pte`` (OGAM, ExecuTorch)
     - En el árbol de ``25ed01f`` (22 615 432 bytes; SHA-256 ``53d0be62ecb5e1d5221d2e7998b71e266d799739aeedd57af7710774f07adf1e``)
     - Modelo de origen Apache-2.0
     - ``scripts/content-safety/README.md`` declara que se exporta de ``Marqo/nsfw-image-detection-384`` con ``export_nsfw_classifier.py``; ficha en ``0c26ec22111b83f106d72a55f611ec35962bcb65``, Apache-2.0 (Declarado)
     - Exportación no reproducida: que el ``.pte`` corresponda a esa revisión no está verificado (``UNVERIFIED``)
   * - LFM3-VL-2B (Liquid AI), empaquetado por OGAM como Play AI pack
     - Fijado en ``b36554cf`` según ``third_party/README.md``; ``HEAD`` de la ficha: ``23387beda43c60310348e83e25f78f33c3140d3a``
     - LFM Open License v1.0
     - ``third_party/LFM-Open-License-v1.0.txt`` (Inspeccionado)
     - Uso comercial solo para entidades por debajo de 10 M USD de ingresos anuales (sección 5)
   * - Kokoro-82M
     - ``hexgrad/Kokoro-82M`` en ``f3ff3571791e39611d31c381e3a41a3af07b4987``; ``onnx-community/Kokoro-82M-v1.0-ONNX`` en ``1939ad2a8e416c0acfeecc08a694d14ef25f2231``
     - Apache-2.0
     - Fichas (Declarado)
     - Qué revisión usa OGAM no es verificable (proveedor en ``pro``); el escritorio usa ``kokoro-js`` 1.2.1 (licencia no leída)
   * - Whisper en formato GGML
     - ``ggerganov/whisper.cpp`` en ``5359861c739e955e79d9a303bcbc70fb988958b1``
     - MIT
     - Ficha (Declarado)
     - El catálogo de OGAM descarga de ``resolve/main`` sin revisión: la misma URL puede servir otro archivo
   * - Qwen3-ASR 0.6B
     - ``ggml-org/Qwen3-ASR-0.6B-GGUF`` en ``b98bf4381df3b400b929dcaff0dc83b6dafe221b``; base ``Qwen/Qwen3-ASR-0.6B`` en ``5eb144179a02acc5e5ba31e748d22b0cf3e303b0``
     - Apache-2.0
     - Fichas (Declarado)
     - Pesos no descargados (frente de voz)
   * - NLLB-200 distilled 600M
     - ``facebook/nllb-200-distilled-600M`` en ``f8d333a098d19b4fd9a8b18f94170487ad3f821d``; además ``nllb-200-distilled-1.3B`` en ``7be3e24664b38ce1cac29b8aeed6911aa0cf0576`` y ``nllb-200-3.3B`` en ``1a07f7d195896b2114afcb79b7b57ab512e7b43e``
     - CC BY-NC 4.0 (las tres)
     - Fichas (Declarado; tamaños mayores aportados por el frente de decisiones y recomprobados)
     - Corrobora la restricción de la 1.4.1 (INF-03) en la revisión actual y en las tres revisiones comprobadas (``distilled-600M``, ``distilled-1.3B`` y ``3.3B``, que declaran CC BY-NC 4.0); el resto de la familia NLLB-200 no se comprobó (corregido por QA142-S-05; antes «y en la familia NLLB-200»); licencia del código (fairseq) no verificada
   * - Sortformer 4spk v1
     - ``nvidia/diar_sortformer_4spk-v1`` en ``2617bffbd820aa29d8f1fb6ab6f9ed7f0adbc996``; ``nvidia/diar_streaming_sortformer_4spk-v2`` en ``84edd514b8ef68004c10086918cd62f2148cbd59``
     - v1: CC BY-NC 4.0; **v2 *streaming*: CC BY 4.0**
     - Fichas (Declarado; v2 hallada por el frente de decisiones y recomprobada)
     - Corrobora la 1.4.1 para v1; la familia Sortformer no es entera no comercial (§139). Licencia del código (NeMo) no verificada
   * - OmniVoice
     - ``k2-fsa/OmniVoice`` en ``3fc979d1cd72492cd679c5ac2611e0d7ac047ba1``; ``Serveurperso/OmniVoice-GGUF`` en ``017094167b5c9ed565a5076ac9b3b93c5ecf5c73`` (actual) y ``361609388ae572a820d085185bbbe2a2aac4b30e`` (anterior)
     - Código Apache-2.0; modelo preentrenado CC BY-NC; GGUF: CC BY-NC 4.0 en la actual, Apache-2.0 en la anterior
     - ``README.md`` de ``k2-fsa/OmniVoice`` (sección *License*, sin campo de licencia en los metadatos); ficha del GGUF (Declarado)
     - Corrobora la revisión actual de INF-04; la divergencia histórica (Apache-2.0 en la revisión que fija VoiceBlueprintPro) sigue registrada en R-37
   * - Qwen2.5-VL-3B-Instruct
     - ``Qwen/Qwen2.5-VL-3B-Instruct`` en ``66285546d2b821cf421d4f5eb2576359d3770cd3``
     - ``qwen-research`` (``license_name`` de la ficha)
     - Ficha (Declarado)
     - Corrobora la 1.4.1: no es de uso comercial libre
   * - Modelos Moonshine de la campaña ASR (CDN de Moonshine)
     - Directorios fechados como revisión (``tiny-streaming-en`` en ``quantized_26_11_02``, ``tiny-streaming-es`` en ``quantized_26_08_24``; ``tiny-en`` y ``base-en``), con tamaños iguales a los del catálogo de ``d8d8fa2``
     - MIT (inglés y *streaming*)
     - ``LICENSE`` de Moonshine ``d8d8fa2`` (Inspeccionado); sin Git
     - El modelo español *streaming* es MIT; el español Base no *streaming* no lo es
   * - Moonshine tiny inglés para sherpa-onnx (int8)
     - ``csukuangfj/sherpa-onnx-moonshine-tiny-en-int8`` en ``bf2b762c076d8ea61e2af0b3851c9564fb77552e``
     - MIT
     - ``LICENSE`` del repositorio de la ficha (Inspeccionado: «Copyright (c) 2024 Useful Sensors»); sin campo de licencia en los metadatos
     - —
   * - Zipformer small (inglés) para sherpa-onnx (int8)
     - ``csukuangfj/sherpa-onnx-zipformer-small-en-2023-06-26`` en ``e8add5377a6cb7b629b5a0e08d6afe7a73442814``
     - Apache-2.0
     - Ficha (Declarado)
     - Entrenado en LibriSpeech: sesgo favorable con el corpus de la 1.4.1
   * - Parakeet TDT 0.6B v3 para sherpa-onnx (int8)
     - ``csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8`` en ``ed5d745623472f97cfc2e6c2916ee248798fc5a8``; modelo de origen ``nvidia/parakeet-tdt-0.6b-v3`` en ``541d1f99c6b0c3cd0b11a95167540bb8edefd82b``
     - CC BY 4.0
     - Fichas (Declarado)
     - Atribución; no es una licencia de software
   * - Motores fijados por Off Grid AI Desktop (``resources/engine-pins.json``)
     - llama.cpp ``b12810``; bifurcación Prism ``prism-b12232-f702476``; stable-diffusion.cpp ``79dc7ca9074d79419a46380cdb95a4524db9b74c``; whisper.cpp v1.9.5; sherpa-onnx v2.0.3; FFmpeg n9.0.2; MLX 0.32.4
     - Las de cada proyecto upstream
     - Manifiesto con SHA-256 por plataforma (Inspeccionado el manifiesto, no los binarios)
     - Binarios no descargados: su licencia efectiva (en particular la de la build de FFmpeg, que depende de sus opciones) no se verificó

Modalidades de reutilización por licencia (1.4.2, §145)
-------------------------------------------------------

Complementa la «Disposición vigente de reutilización» sin sustituirla. Durante la 1.4.2 **no se copia código de productos externos a ehangor**: las modalidades se registran para preparar decisiones (D141-06 y la elección futura de componentes), no para ejercerlas. Las ocho modalidades del §145 se agrupan por pares cuando la licencia las trata igual: *investigación* y *comprensión contractual* (leer, ejecutar aislado, describir contratos y comportamiento); *reutilización conceptual* e *implementación propia* (ideas, contratos y casos de prueba reescritos sin copiar la expresión); *incorporación de código*; *integración como biblioteca* y *utilización como proceso independiente*; *distribución*. Para pesos y corpus, «incorporar» y «usar como biblioteca» equivalen a cargar el modelo o usar el corpus en una cualificación. Lo que aquí figura como condición es la lectura del texto de la licencia; los límites jurídicos (por ejemplo, cuándo un proceso separado deja de ser obra derivada) los decide el Responsable.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase de licencia
     - Ejemplos verificados (1.4.1 y 1.4.2)
     - Investigación y comprensión contractual
     - Reutilización conceptual e implementación propia
     - Incorporación de código
     - Biblioteca o proceso independiente
     - Distribución
     - Alternativa permitida si una modalidad queda impedida
   * - Permisiva (MIT, BSD, Apache-2.0, The Unlicense, PSF)
     - OGAM (repositorio), SmolChat-Android, llama.cpp y GGML, whisper.cpp, cpu_features, código de Moonshine, ``llama.rn``, ONNX Runtime, Android-Document-QA, Sentence-Embeddings-Android, sherpa-onnx, LiteRT-LM, yt-dlp
     - Permitidas
     - Permitidas
     - Permitida conservando el aviso de *copyright* y la licencia; Apache-2.0 exige además conservar ``NOTICE`` e indicar cambios
     - Permitidas
     - Permitida con los avisos
     - —
   * - Copyleft débil (LGPL-2.1+, MPL-2.0)
     - libVLC, LibVLCSharp, build gestionada de FFmpeg (LGPL, ADR-0039), Eigen (subconjunto MPL-2.0 en Moonshine), mpv con ``-Dgpl=false``
     - Permitidas
     - Permitidas
     - Los archivos modificados del componente siguen bajo su licencia (MPL por archivo; LGPL por biblioteca)
     - Biblioteca: permitida conservando la posibilidad de sustituirla (LGPL) y publicando las modificaciones del componente; proceso: permitido
     - Con el código fuente del componente y sus avisos
     - Enlace dinámico o proceso separado; implementación propia del contrato
   * - Copyleft fuerte (GPL-2.0, GPL-3.0)
     - Aplicación VLC, vlc-android, mpv por omisión, Seal, NewPipe, AiPaca, Janas, ChartQA (corpus)
     - Permitidas
     - Permitidas: ideas, comportamiento, contratos y casos de prueba descritos
     - Solo si ehangor se distribuye bajo una licencia compatible (decisión del Responsable; R-52)
     - Biblioteca: misma condición que la incorporación; proceso independiente: posible según la frontera jurídica entre programas separados (Responsable)
     - Del componente, con su código fuente
     - Implementación propia del contrato; componente equivalente con licencia permisiva o débil; proceso externo del Usuario
   * - Copyleft fuerte de red (AGPL-3.0)
     - Paquetes ``@offgrid/*``, Off Grid AI Desktop, VoiceBlueprintPro, VoiceStudio, ChatterUI, Open Video Downloader
     - Permitidas
     - Permitidas
     - Como la GPL, y además ofrecer una versión modificada por red obliga a publicar su código
     - Como la GPL
     - Del componente, con su código fuente
     - Como la GPL. Para OGAM: distinguir el repositorio MIT de los paquetes y del escritorio AGPL (OGP-21)
   * - Sin licencia o comercial cerrada
     - Lantern, PocketPal Device Rules, YTDownload-2026, ``awesome-build-local-ai-apps``, Layla, Locally AI, Private LLM
     - Permitidas (lectura y ejecución aislada)
     - Permitidas sin copiar la expresión
     - No, sin licencia del titular
     - Solo con licencia del titular (aplicaciones comerciales: como producto del Usuario, fuera de ehangor)
     - No
     - Implementación propia; referencia equivalente con licencia
   * - Binarios de proveedor sin licencia declarada
     - Bibliotecas QNN y ``libggml-htp`` incluidas en OGAM
     - Permitidas: existencia, nombres, contrato de carga
     - Permitidas
     - No
     - Solo obteniéndolos del proveedor bajo sus términos (no verificados)
     - No con la evidencia disponible
     - Ruta de aceleración con *runtime* de licencia conocida o sin aceleración; obtener el SDK del proveedor si el Responsable lo decide
   * - Pesos con licencia no comercial o con umbral
     - NLLB-200, Sortformer, OmniVoice (modelo), Qwen2.5-VL-3B (``qwen-research``), modelos Moonshine con Community License (incluido español Base), LFM3-VL-2B (umbral 10 M USD), modelos de Edge0
     - Investigación y experimentación permitidas en las condiciones de cada licencia
     - Permitidas (arquitectura, formato y método se describen sin copiar pesos)
     - Cargar el modelo en el producto: solo si el uso previsto entra en la licencia (no comercial; o registro y umbral de ingresos en Moonshine y LFM)
     - Cualificación: válida para investigar; para el producto, solo en las mismas condiciones
     - No comercial o condicionada; nunca sin la licencia y los avisos exigidos
     - Otra revisión o familia con licencia permisiva para la misma necesidad (Whisper MIT, Qwen3-ASR Apache-2.0, Moonshine *streaming* o inglés MIT, Kokoro Apache-2.0); no se descartan familias completas por una revisión (§139)
   * - Corpus con NC, ND, SA o acceso condicionado
     - TED-LIUM, TED (WIT3), MuST-C, Europarl-ST, CoVoST 2, IWSLT 2017 (NC o ND); Earnings-21, Earnings-22, People's Speech, FLORES+, SciFact (SA); FLORES+ (no realojar, fuera de entrenamiento)
     - Permitidas
     - Permitidas (protocolos, métricas y estructura del corpus)
     - No aplica (datos, no código)
     - Evaluación interna: según la licencia; si una evaluación para un producto comercial es «uso comercial» lo decide el Responsable (QF-26)
     - ND: no distribuir referencias derivadas; SA: derivados bajo la misma licencia; NC: no comercial
     - Corpus CC BY, CC0 o Apache-2.0 para la cualificación (LibriSpeech, MLS, FLEURS, AMI, VoxPopuli, WMT24++, MIRACL, CML-TTS); corpus propio con condiciones (cualificación, §19)
   * - Adición NO-AI
     - Opal (candidato ``opal-mediaplayer``)
     - Solo metadatos (identidad, licencia, README): la adición prohíbe el entrenamiento de IA y la minería de textos y datos
     - Comportamiento descrito en su README, sin analizar el código
     - No
     - No
     - No
     - Cualquier otra referencia multimedia (VLC, mpv)

Métricas de referencias (1.4.1, §146)
-------------------------------------

Poblaciones contadas sobre las fichas de este inventario. «Inicial» es el inventario en ``37c76d4`` (``develop`` al empezar la 1.4.1); «final», este documento. Una *referencia* es una fuente de conocimiento identificada (proyecto, componente, documento, página o catálogo); un *repositorio*, un clon Git en ``/tmp``; una *revisión*, un commit o una versión fijada; un *producto*, una aplicación o herramienta con titular y nombre propios (un producto puede tener varios repositorios o referencias: VLC agrupa VLC, vlc-android, vlc-ios y LibVLCSharp). Las poblaciones de flujo (recuperadas, reutilizadas, adquiridas, actualizadas) no tienen valor inicial: describen lo ocurrido en esta ejecución.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Población
     - Inicial
     - Final
     - Composición
   * - Referencias registradas
     - 37
     - 87
     - 50 nuevas: 42 adquiridas como repositorio y 8 sin repositorio (Layla, Locally AI, Private LLM, ONNX Runtime y cuatro páginas de benchmarks)
   * - Referencias con material en ``/tmp``
     - 33
     - 80
     - Sin material local: RUP, documentación de Android 17 y de plataformas, Layla, Locally AI, Private LLM, ONNX Runtime
   * - Referencias recuperadas
     - —
     - 33
     - Todas las registradas que tenían material local, comprobadas en su ubicación; incluye las 13 del §13
   * - Referencias reutilizadas
     - —
     - 9
     - Copias anteriores usadas por las investigaciones de la 1.4.1 sin volver a clonar: VoiceBlueprintPro, VoiceStudio, yt-dlp, FFmpeg (build), vlc-android, LibVLCSharp, Seal, Electron Cash, Electrum. Además, ocho clones de ``ref141`` los usó más de un agente (MNN, MLC LLM, VLC, vlc-ios, PocketPal AI, Google AI Edge Gallery, Open Edge AI, whisper.cpp)
   * - Referencias adquiridas
     - —
     - 48
     - 44 por repositorio (45 repositorios, uno duplicado) y 4 páginas guardadas; dos de ellas eran referencias ya registradas (FFmpeg, Chaquopy)
   * - Referencias actualizadas justificadamente
     - —
     - 3
     - Por adquisición de otra revisión, no por actualizar un clon: FFmpeg (``fd87ea0c``, el *sparse* anterior no tenía ``doc/`` ni ``libavformat/``), Chaquopy (repositorio de documentación en lugar de la web) y documentación de plataformas (consultas del 2026-11-29). Siete referencias con deriva no se actualizaron
   * - Referencias inaccesibles
     - 1
     - 7
     - RUP, ONNX Runtime, Layla, Locally AI, Private LLM, Local AI Studio (repositorio accesible, sin código: inaccesible en cuanto a código), Layla Benchmarks (metodología); Opal figura aparte como no verificada
   * - Referencias investigadas profundamente
     - 6
     - 15 (9 en la 1.4.1)
     - 1.4.1: VoiceBlueprintPro, Electron Cash, PocketPal AI, Google AI Edge Gallery, MNN, AiPaca, PrismLocal, PocketPal Device Rules, XeBench. Anteriores: ``queued-media-downloader``, ``kaupamex-docs``, Thyrox, Sphinx, vlc-android, LibVLCSharp
   * - Referencias investigadas de forma especializada
     - —
     - 15 (17 investigadas así en la 1.4.1; vlc-android y LibVLCSharp se cuentan entre las profundas)
     - VLC, vlc-android, vlc-ios, LibVLCSharp, mpv, Opal, FFmpeg, llama.cpp, whisper.cpp, sherpa-onnx, LiteRT-LM, ExecuTorch, MLC LLM, MLX, MLX Swift, Cactus, omnivoice.cpp (vlc-android y LibVLCSharp cuentan como profundas por su análisis anterior)
   * - Referencias investigadas comparativamente
     - 24
     - 44 (40 en la 1.4.1)
     - Las restantes aplicaciones, catálogos, benchmarks y productos de obtención
   * - Referencias sin investigación por profundidad
     - —
     - 13
     - Diferencia entre las 87 registradas y las 74 contadas por profundidad (15 + 15 + 44): referencias de registro, sin investigación nueva (14 en las fichas), o inaccesibles (7), menos 8 de ellas que se cuentan como profundas (4) o comparativas (4) por su investigación anterior; vlc-android y LibVLCSharp, solo como profundas
   * - Referencias con restricciones
     - 18
     - 38
     - Licencia recíproca (GPL, AGPL, LGPL, MPL), sin licencia, comercial, cláusula NO-AI, pesos con otra licencia o derechos de bibliografía; el inicial se cuenta con la clasificación actual
   * - Referencias pendientes
     - No registrado
     - 36
     - Con investigación adicional necesaria en su ficha; el inventario inicial no tenía ese campo
   * - Repositorios Git de referencia
     - 28
     - 73
     - Inicial: 28 (uno sin commits, ``sandbox/ffmpeg-release-9.0``); se añaden 45 de ``ref141``. Excluidos los clones y worktrees de ehangor
   * - Revisiones registradas
     - 25 (7 commits completos)
     - 76 commits completos, más versiones sin Git
     - Inicial: 23 commits, 16 abreviados, y dos versiones (yt-dlp 2026.11.23, build de FFmpeg). Final: todos los commits completos; versiones sin Git: yt-dlp 2026.11.23, build de FFmpeg, tres APK de GreenTuber, tres fichas de App Store, cuatro instantáneas HTML, tres documentos con SHA-256
   * - Productos
     - 23
     - 65
     - Aplicaciones y herramientas distintas, agrupando sus repositorios

.. list-table:: Referencias por clase
   :header-rows: 1
   :widths: auto

   * - Clase
     - Inicial
     - Final
   * - Metodología, ingeniería y documentación
     - 13
     - 13
   * - Multimedia y aplicaciones de obtención y producción
     - 18
     - 24
   * - Inteligencia artificial local: aplicaciones
     - 0
     - 21
   * - Inteligencia artificial local: runtimes y motores
     - 3
     - 15
   * - Inteligencia artificial local: benchmarks y cualificación
     - 0
     - 7
   * - Organización multiplataforma
     - 3
     - 5
   * - Catálogos de descubrimiento
     - 0
     - 2
   * - **Total**
     - 37
     - 87

Clasificación inicial por clase: las referencias del inventario en ``37c76d4`` se asignan a la clase que tienen en sus fichas (Edge0, Janas y kimi-k3-in-c en runtimes; Electrum, Electron Cash y Chaquopy en multiplataforma).

Métricas de referencias (1.4.2, §174)
-------------------------------------

«Inicial» es este inventario al empezar la 1.4.2 (``develop`` en ``3a96c906cacf83e2beb212a55f85bb96d0044b13``, idéntico en este documento al punto de integración de la primera ola), es decir, el «final» de la 1.4.1; «final», este documento. Se usan las definiciones de las métricas de la 1.4.1. Los recuentos de fichas y de investigación pendiente se obtuvieron contando las filas de las tablas de este documento, no a mano; las poblaciones de flujo describen lo ocurrido en la 1.4.2. El crecimiento del inventario no mide la calidad de la investigación (§174): la mayor parte de las referencias nuevas son corpus de evaluación registrados por su licencia, no investigaciones de código.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Población
     - Inicial
     - Final
     - Composición
   * - Referencias registradas
     - 87
     - 121
     - 34 nuevas: 26 corpus de evaluación; 5 con repositorio adquirido (Off Grid AI Desktop, Android-Document-QA, Sentence-Embeddings-Android, cpu_features, Moonshine); 3 identificadas sin copia (CLIP-Android, Segment-Anything-Android, Depth-Anything-Android)
   * - Referencias con repositorio o copia en ``/tmp``
     - 80
     - 85
     - Las cinco con repositorio adquirido. Los corpus solo tienen su ficha copiada en el espacio de experimentos (no persistente) y no se cuentan, salvo LibriSpeech, cuyos diez enunciados de la 1.4.1 ya estaban en ``qual-exp`` y no cambian el recuento
   * - Referencias recuperadas y comprobadas
     - —
     - 80
     - Barrido del 2026-11-29 de los repositorios Git de ``/tmp`` hasta cinco niveles, excluido el material de trabajo de ehangor: 79 repositorios con ``HEAD`` registrado en este inventario y árbol de trabajo limpio, más el repositorio vacío ``sandbox/ffmpeg-release-9.0`` (sin commits)
   * - Referencias reutilizadas sin volver a clonar
     - —
     - 19
     - OGAM y SmolChat-Android (§13), VLC, vlc-android, LibVLCSharp, mpv, Opal, ``llama.rn``, PocketPal AI, Google AI Edge Gallery, VoiceBlueprintPro, llama.cpp (``918fe46``), whisper.cpp (también su binario compilado de la 1.4.1), sherpa-onnx (código; la campaña usó ruedas de PyPI), ExecuTorch, LiteRT-LM, PrismLocal, MNN y la documentación de plataformas
   * - Referencias adquiridas
     - —
     - 8 (más 26 corpus por ficha)
     - Cinco referencias nuevas por repositorio; una segunda copia (historial de OGAM) y una segunda revisión (llama.cpp ``0ec4027``) de referencias existentes; tres por ``git ls-remote`` y archivos en el commit
   * - Referencias actualizadas justificadamente
     - —
     - 2
     - Por adquisición de otra revisión o copia, no por actualizar un clon: llama.cpp (revisión del submódulo de SmolChat-Android) y Off Grid AI (historial para el §47). Dos referencias con deriva no se actualizaron (llama.cpp ``master``, cpu_features)
   * - Referencias inaccesibles
     - 7
     - 10
     - Se añaden Common Voice (términos), TED-LIUM y MuST-C (fuente oficial); ONNX Runtime sigue inaccesible en cuanto a código, aunque su licencia se leyó en una copia de tercero. Opal sigue aparte como no verificada. Los repositorios privados de Off Grid AI limitan su ficha y no se cuentan como referencias
   * - Referencias investigadas profundamente
     - 15
     - 19
     - Off Grid AI y SmolChat-Android (de comparativas a profundas), Android-Document-QA y Sentence-Embeddings-Android
   * - Referencias investigadas de forma especializada
     - 15
     - 18
     - Off Grid AI Desktop, cpu_features, Moonshine
   * - Referencias investigadas comparativamente
     - 44
     - 68
     - 44 − 2 (Off Grid AI y SmolChat pasan a profundas) + 26 corpus
   * - Referencias sin investigación por profundidad
     - 13
     - 16
     - Las 13 de la 1.4.1 más las 3 de solo aplicabilidad. Reconciliación: 19 + 18 + 68 + 16 = 121
   * - Referencias con restricciones
     - 38
     - 58
     - Se añaden Off Grid AI (paquetes AGPL, binarios sin licencia, modelo LFM), Off Grid AI Desktop (AGPL), SmolChat-Android (modelo Moonshine con licencia divergente), Moonshine (Community License) y 16 corpus (NC, ND, SA, GPL, condiciones de acceso o licencia sin declarar o sin verificar). Que Off Grid AI y SmolChat no figuraran entre las 38 es inferencia: la 1.4.1 registró para ambos una disposición permisiva
   * - Referencias con investigación pendiente
     - 30 (36 según el criterio de la 1.4.1)
     - 41
     - Fichas cuyo campo «Investigación pendiente» no empieza por «Ninguna», contadas igual al inicio y al final. Se añaden Off Grid AI Desktop, SmolChat-Android, cpu_features, Sentence-Embeddings-Android y ocho corpus; deja de estar pendiente mpv (``libmpv`` leído). Moonshine entra sin pendiente inmediato
   * - Repositorios Git de referencia
     - 73
     - 80
     - Los siete de ``/tmp/ref142`` (incluidos el historial de OGAM y la segunda revisión de llama.cpp)
   * - Revisiones Git de código registradas
     - 76 commits completos
     - 85 commits completos
     - Nueve: Off Grid AI Desktop, llama.cpp ``0ec4027``, cpu_features, Moonshine, Android-Document-QA, Sentence-Embeddings-Android, CLIP-Android, Segment-Anything-Android y Depth-Anything-Android. El historial de OGAM repite ``25ed01f``. Desde la 1.4.2 las fichas tocadas registran además el árbol de cada commit
   * - Revisiones de fichas de Hugging Face y versiones sin Git
     - 1 (``ggerganov/whisper.cpp`` ``5359861``, en la fila de experimentos)
     - 49, más tres versiones sin Git
     - 48 nuevas: 26 de corpus y 22 de modelos (la tabla de licencias registra 23; ``5359861`` ya figuraba). Sin Git: Europarl-ST v1.1 y los directorios ``quantized_26_11_02`` y ``quantized_26_08_24`` del CDN de Moonshine
   * - Productos
     - 65
     - 72
     - Android-Document-QA, Sentence-Embeddings-Android, CLIP-Android, Segment-Anything-Android, Depth-Anything-Android, cpu_features y Moonshine. Off Grid AI Desktop se agrupa con Off Grid AI; los corpus no son productos
   * - Referencias tocadas en la 1.4.2
     - —
     - 50
     - Por la profundidad de su investigación en la 1.4.2: profunda 4, especializada 11, comparativa 30, solo aplicabilidad 3, registro 2 (VoiceBlueprintPro y ONNX Runtime: evidencia de licencia o cita sin investigación nueva)
   * - Investigaciones ampliadas
     - —
     - 16
     - Referencias existentes con evidencia nueva: Off Grid AI, SmolChat-Android, llama.cpp, whisper.cpp y sherpa-onnx (campaña ASR), VLC, vlc-android, LibVLCSharp, mpv, Opal, ``llama.rn``, PocketPal AI, Google AI Edge Gallery, VoiceBlueprintPro, ONNX Runtime y la documentación de plataformas
   * - Componentes con licencia registrada (§144)
     - —
     - 33
     - **Verificadas (Inspeccionado): 15; Declaradas o comprobadas por SHA-256 contra la ficha: 13; sin declarar: 1; UNVERIFIED: 4.** *Corregido por QA142-S-04:* la métrica se llamaba «Componentes con licencia verificada» y contaba las 33 filas; solo las 15 inspeccionadas están verificadas en sentido propio. Filas de la tabla de licencias por componente: 15 Inspeccionadas (una en copia de tercero, ONNX Runtime; una mixta, los *bindings* de llama.cpp), 13 Declaradas o comprobadas por SHA-256 contra la ficha (entre ellas el MiniLM de OGAM), 1 sin declarar (QNN y HTP) y 4 ``UNVERIFIED`` (``pro``, ``litertlm-android``, la exportación ``.pte`` de OGAM y los binarios fijados por el escritorio). Una divergencia: los modelos Moonshine que descarga SmolChat-Android

.. list-table:: Referencias por clase (1.4.2)
   :header-rows: 1
   :widths: auto

   * - Clase
     - Inicial
     - Final
   * - Metodología, ingeniería y documentación
     - 13
     - 13
   * - Multimedia y aplicaciones de obtención y producción
     - 24
     - 24
   * - Inteligencia artificial local: aplicaciones
     - 21
     - 26
   * - Inteligencia artificial local: runtimes y motores
     - 15
     - 18
   * - Inteligencia artificial local: benchmarks y cualificación
     - 7
     - 33
   * - Organización multiplataforma
     - 5
     - 5
   * - Catálogos de descubrimiento
     - 2
     - 2
   * - **Total**
     - 87
     - 121
