.. _knowledge-base-research-reference-inventory:

=========================
Inventario de referencias
=========================

:Responsabilidad: identificar el conocimiento externo del que dependen los artefactos de ehangor, con su procedencia y sus condiciones de uso.
:Estado: inventario de la instrucción ehangor 1.0.0; actualizado en la 1.2.0 (§18 y §19) con la naturaleza de Thyrox y la distinción entre Sphinx como herramienta y como referencia, en la 1.3.0 (§38, §39 y §45) con la disposición vigente de reutilización, y en la 1.4.0 (§116 a §124) con el estado comprobado de cada referencia de producto, su uso en el análisis del negocio y del dominio y la extensión de la disposición a todas las referencias (abajo); y en la 1.4.1 (§13, §14, §17 y §146) con la recuperación exhaustiva de ``/tmp``, una ficha de veinte campos por referencia organizada en siete clases, las referencias inaccesibles, la deriva comprobada y las métricas de referencias. Toda referencia es fuente de conocimiento; su naturaleza de referencia no implica una dependencia instalada (:ref:`investigación externa, §9 <knowledge-base-methodology-external-research-9-naturaleza-comun-de-las-referencias-120-19>`).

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
     - RUP (sin texto fuente); ONNX Runtime (clon fallido); ``sandbox/ffmpeg-release-9.0`` (repositorio sin commits); la revisión ``5bc5c6b`` de Thyrox (sin clon)
     - Registradas como inaccesibles o sin copia

Las 13 referencias del §13 existen en la ubicación prevista; tres no son repositorios Git: GreenTuber (APK), ``ytdlp-new`` (distribución fuente) y ``yt-dlp-gui-clone`` (espacio sin Git propio que contiene tres clones). ``ref141`` contiene 45 repositorios (44 referencias distintas y un clon completo duplicado de whisper.cpp) adquiridos en esta ejecución por los agentes de investigación; los 3,5 GB que ocupa se deben sobre todo a ``edge-llm-bench`` (945 MB de registros en bruto).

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
- «Profundidad en la 1.4.1»: *profunda* (prioridad de nivel 1 o ficha profunda en su autoridad), *especializada* (nivel 2), *comparativa* (nivel 3), *registro* (conocimiento anterior sin investigación nueva) o *inaccesible o no verificada*.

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
     - ``/tmp/thyrox``. Copias sin Git de ``src/`` y ``tests/``: ``/tmp/thyrox-dev`` y ``/tmp/thyrox-pcr`` (procedencia por fechas, inferencia: ``develop`` y ``feature/provider-consolidation-recovery``)
     - ``develop`` en ``59dfd027bc8a3103f121054c9e2ee11496850be7``; además ``feature/provider-consolidation-recovery`` ``5bc5c6b295c8b698eb036af748a14dfc45044807`` (1.1.1; sin clon en ``/tmp``)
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
     - ``/tmp/babok/BABOK_Guide_v3.pdf`` (SHA-256 ``66109762b5cb7ea2ae9a8f15447d4da26dcd88f23bc39dd5fb74254ffc434922``) y texto extraído ``babok.txt``
     - —
     - v3
     - —
     - Documento
     - IIBA (derechos reservados)
   * - **PMBOK 8**. PMI, *The Standard for Project Management* y *PMBOK Guide*, 8.ª ed.
     - Copia entregada por el Responsable
     - ``/tmp/pmbok8/pmp-8th.pdf`` (SHA-256 ``7bdfd1235070523a8d237df90c72ec89c8169de880a6c8888aaed3dd58d08f0d``) y ``pmbok8.txt``
     - —
     - 8.ª ed.
     - —
     - Documento
     - PMI (derechos reservados)
   * - ***UML en 24 horas***. Libro de UML (autor no legible en la copia OCR)
     - Copia entregada por el Responsable
     - ``/tmp/uml24-src/UMLen24hs--.pdf`` (SHA-256 ``e0bf0633e80332910dd47722c7aa58bcf512cca16c5da5e6715abeda802db5c8``, 383 páginas) y ``uml24.txt``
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
   * - **Documentación oficial de plataformas y tiendas**. Google Play, App Store, Microsoft Store; en la 1.4.1 también Android (servicios en primer plano, 16 KB), Apple (``BGContinuedProcessingTask``, guías 2.5.2) y Windows (MSIX)
     - Sitios oficiales citados en cada tabla de la autoridad
     - Sin copia local
     - —
     - Consultada en su fecha (1.4.0; 2026-11-29 en la 1.4.1)
     - —
     - Páginas web
     - Términos de cada sitio
   * - **Espacio de análisis ``yt-dlp-gui-clone``**. Antecedente histórico propio, congelado (ADR-0001)
     - Sin Git propio
     - ``/tmp/yt-dlp-gui-clone`` (``doc/``, ``reference/``, ``scripts/``, ``sandbox/``, ``upstream/``); ``sandbox/ffmpeg-release-9.0`` es un repositorio vacío (sin commits)
     - —
     - Contiene yt-dlp 2026.10.26, Kannagi y FFmpeg ``329157f5``
     - —
     - Documentos y clones anidados
     - Propio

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
     - Profundidad en la 1.4.1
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
     - MP-06 a MP-11, MP-16
     - Distribución y ejecución por plataforma
     - Parafrasear; vigencia cambiante
     - Documento: se parafrasea y se cita
     - MP-10 (descarga de pesos y guía 2.5.2) sin cualificar
     - Comparativa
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
     - ``main`` en ``e9a2a637d8710dfa7106c988c50be9525ce6d768``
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
     - ``master`` en ``a75e766d82c461f3f5e8be7e91a8a2aaabc200c1``
     - 2026-11-27
     - limpio; superficial (1 commit); filtro ``blob:none``; *sparse*
     - Copia de trabajo parcial (546 de 5775 archivos materializados); documentación: 74 rutas; pruebas: 385 rutas (por nombre, no ejecutadas)
     - Aplicación GPL-2.0+; libVLC LGPL-2.1+ (``COPYING``, ``COPYING.LIB``); «de facto GPLv3» en algunas plataformas por dependencias
   * - **vlc-android**. VideoLAN, VLC para Android
     - ``https://github.com/videolan/vlc-android`` (réplica de ``code.videolan.org``)
     - ``/tmp/vlc-android``
     - ``master`` en ``17fbcc953672310797009931f5945fe4dfaf8c2c``
     - 2026-11-26
     - limpio; completo (18 448 commits)
     - Copia de trabajo completa; documentación: 8 rutas; pruebas: 80 rutas (por nombre, no ejecutadas)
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
     - ``3.x`` en ``dca4f533f705cc6de60874f3976b6a7939ac8d55``; además ``master`` ``52cb7c5b871752c6beeb3f32984a294a72cc52c8`` (rama remota ya presente)
     - 2026-11-03
     - limpio; completo (1299 commits)
     - Copia de trabajo completa; documentación: 38 rutas; pruebas: 15 rutas (por nombre, no ejecutadas)
     - LGPL-2.1 (``LICENSE``)
   * - **mpv**. Reproductor mpv
     - ``https://github.com/mpv-player/mpv.git``
     - ``/tmp/ref141/mpv``
     - ``master`` en ``33b4c0511245924df90071f9302c4eb74b0282f8``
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
   * - **Opal (candidata no verificada)**. Candidato ``opal-mediaplayer`` de la colección Opal para SailfishOS; **identidad no verificada** como la «Opal» de la instrucción
     - ``https://codeberg.org/opal-sfos/opal-mediaplayer`` (``https://github.com/Pretty-SFOS/opal-mediaplayer``, mismo ``HEAD``)
     - ``/tmp/ref141/opal-mediaplayer``
     - ``main`` en ``eaf4ef12966c1153872ecb2dc559035a7907c366``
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
     - Profundidad en la 1.4.1
   * - VoiceBlueprintPro
     - :doc:`análisis de VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>` (autoridad); :ref:`análisis de requisitos, §5.1, §15 y §16 <requirements-requirements-analysis-51-referencias>`; :ref:`interesados y necesidades, §8 <business-stakeholders-and-needs-8-organizacion-en-productos-de-referencia>`
     - VBP-01 a VBP-25 (transcripción independiente, traducción por propósito, pedido inmutable y checkpoint en Android, revisiones por contador); INF-04, INF-08, INF-22; MP-07, MP-13
     - Referencia funcional principal de los cinco dominios
     - AGPL en la aplicación; pesos no comerciales; inferencia móvil no corroborada (VBP-20)
     - Recíproca: conocimiento, comportamiento, contratos y pruebas como evidencia; incorporar código exige cumplir la licencia del componente; hallazgos ``EXTENDS_EXISTING`` y ``NEW_CANDIDATE``
     - Ejecutar pruebas puras aisladas; integración iOS; evaluación de naturalidad del doblaje
     - Profunda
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
     - PB-03, PB-04, PB-05, PB-07, PB-13 (pistas externas, dos subtítulos, estado por contenido)
     - Contrato de reproducción multilingüe
     - GPL/LGPL
     - Recíproca: conocimiento, comportamiento, contratos y pruebas como evidencia; incorporar código exige cumplir la licencia del componente; ``EXTENDS_EXISTING``
     - API de reproducción por plataforma
     - Especializada
   * - vlc-android
     - :doc:`vlc-android y Android 17 </knowledge-base/research/vlc-android-android-17>`; :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`; :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`
     - PB-05, PB-07, PB-08 (pistas externas persistidas por medio, con prueba)
     - Persistencia de pistas y preferencia de idioma
     - GPL-2.0
     - Recíproca: conocimiento, comportamiento, contratos y pruebas como evidencia; incorporar código exige cumplir la licencia del componente
     - Ninguna nueva
     - Especializada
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
     - PB-03
     - Contrato .NET de libVLC
     - LGPL-2.1
     - Recíproca: conocimiento, comportamiento, contratos y pruebas como evidencia; incorporar código exige cumplir la licencia del componente
     - Ninguna nueva
     - Especializada
   * - mpv
     - :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`
     - PB-03, PB-04, PB-05, PB-07, PB-09, PB-13 (subtítulo secundario, salto entre eventos)
     - Contrato documentado más explícito
     - GPL/LGPL según construcción
     - Recíproca: conocimiento, comportamiento, contratos y pruebas como evidencia; incorporar código exige cumplir la licencia del componente
     - ``libmpv``
     - Especializada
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
     - PB-23
     - Mínima
     - Cláusula NO-AI (prohíbe entrenamiento y minería de textos y datos); identidad dudosa
     - No se inspecciona código; ``UNVERIFIED``
     - Decisión del Responsable sobre identidad y licencia
     - Especializada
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
     - ``main`` en ``25b1c1c495c8a280e5579b4ddd670c2587ddbea2``
     - 2026-11-25
     - limpio; superficial (1 commit); filtro ``blob:limit=5242880``
     - Copia de trabajo completa; documentación: 18 rutas; pruebas: 513 rutas (por nombre, no ejecutadas)
     - MIT
   * - **``llama.rn``**. mybigday, enlace React Native de llama.cpp (dependencia examinada de PocketPal AI)
     - ``https://github.com/mybigday/llama.rn``
     - ``/tmp/ref141/llama.rn``
     - ``main`` en ``a8b691b5be592ab540265f0d528d8f0c9ed7ce68``
     - 2026-11-17
     - limpio; superficial (1 commit); filtro ``blob:none``; *sparse*
     - Copia de trabajo parcial (36 de 2179 archivos materializados); documentación: 25 rutas; pruebas: 43 rutas (por nombre, no ejecutadas)
     - MIT (``LICENSE`` en el árbol)
   * - **Google AI Edge Gallery**. Google, galería de IA en el dispositivo (código público solo Android)
     - ``https://github.com/google-ai-edge/gallery``
     - ``/tmp/ref141/google-ai-edge-gallery``
     - ``main`` en ``e4624ebf590d9b20da531f4f60b0a03f03609321``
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
     - ``/tmp/ref141/OGAM``
     - ``main`` en ``25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90``
     - 2026-11-28
     - limpio; superficial (1 commit); filtro ``blob:limit=5242880``
     - Copia de trabajo completa; documentación: 967 rutas; pruebas: 1220 rutas (por nombre, no ejecutadas)
     - MIT; paquetes ``@offgrid/rag``, ``@offgrid/speech`` y extensiones Pro fuera del repositorio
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
     - ``main`` en ``af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3``
     - 2026-11-15
     - limpio; superficial (1 commit); filtro ``blob:limit=5242880``
     - Copia de trabajo completa; documentación: 7 rutas; pruebas: 4 rutas (por nombre, no ejecutadas)
     - Apache-2.0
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
     - Profundidad en la 1.4.1
   * - PocketPal AI
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §5.1; :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`
     - H-01 a H-05, H-07, H-13, H-15, H-16; MP-11, MP-12
     - Estimación de memoria, descarga verificada, liberación
     - Verificación de descarga por tamaño y firma (riesgo propuesto)
     - Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING``
     - Integración con ``llama.rn`` rc.11 parcheado
     - Profunda
   * - ``llama.rn``
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §5.1
     - MP-12; fuentes JSI de §5.1 de aplicaciones
     - Integración nativa
     - Leído en ``a8b691b`` (rc.12); PocketPal usa rc.11 con parche
     - Permisiva: copiable o adaptable con aviso y atribución
     - Contrastar rc.11 con su parche
     - Comparativa
   * - Google AI Edge Gallery
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §5.2; :doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`
     - H-07, H-11, H-13, H-16
     - Búsqueda semántica multimodal (H-11), transcripción local
     - iOS y macOS solo declarados
     - Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING`` y ``NEW_CANDIDATE``
     - Código iOS no público
     - Profunda
   * - Layla
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`
     - QF-17 (sus benchmarks)
     - Solo ficha
     - Sin código; sitio no accesible desde la sesión
     - Sin licencia o comercial: solo conocimiento; no se copia la expresión; ``UNVERIFIED``
     - Ninguna posible sin acceso
     - Inaccesible o no verificada
   * - Off Grid AI
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`
     - H-06, H-12, H-13, H-15
     - Residencia de varios modelos; índice semántico
     - Código parcial; aceleración Hexagon
     - Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING``
     - Paquetes externos no públicos
     - Comparativa
   * - Open Edge AI
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`
     - Sin hallazgo propio (§6)
     - Comparación
     - Último commit 2026-05-22
     - Permisiva: copiable o adaptable con aviso y atribución; ``DEFERRED``
     - Ninguna inmediata
     - Comparativa
   * - SmolChat
     - :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`
     - Sin hallazgo propio (§6)
     - Comparación
     - Ninguna
     - Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING``
     - Ninguna
     - Comparativa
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
   * - **llama.cpp**. ggml-org, inferencia de LLM
     - ``https://github.com/ggml-org/llama.cpp``
     - ``/tmp/ref141/llama.cpp``
     - ``master`` en ``918fe468dbaae80bcdaf975c1b368023f2578ead``
     - 2026-11-28
     - limpio; superficial (1 commit); filtro ``blob:none``; *sparse*
     - Copia de trabajo parcial (425 de 4816 archivos materializados); documentación: 165 rutas; pruebas: 576 rutas (por nombre, no ejecutadas)
     - MIT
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
     - Solo documentación web
     - No verificada en esta ejecución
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
     - Profundidad en la 1.4.1
   * - llama.cpp
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`
     - INF-05, INF-09 a INF-11, INF-13 (matrices, cancelación, JNI)
     - Runtime candidato de LLM
     - Ninguna
     - Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING``
     - Cualificación en dispositivo
     - Especializada
   * - whisper.cpp
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`; :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, §11
     - INF-05, INF-11, INF-24; QF-15, QF-16 (ejecuta en CPU; no reanuda)
     - Runtime candidato de ASR
     - Ninguna
     - Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING``
     - Comparar con sherpa-onnx (Whisper tiny int8)
     - Especializada
   * - sherpa-onnx
     - :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`
     - INF-05, INF-11, INF-13
     - Runtime candidato de ASR y TTS
     - Depende de ONNX Runtime
     - Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING``
     - Cualificación en dispositivo
     - Especializada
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
     - **Clon fallido** («could not read Username»); solo documentación web
     - ``UNVERIFIED`` (código); ``EXTENDS_EXISTING`` como dependencia
     - Clonar y verificar licencia
     - Inaccesible o no verificada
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

Inteligencia artificial local: benchmarks y cualificación (1.4.1)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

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
     - Profundidad en la 1.4.1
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
     - Profundidad en la 1.4.1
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
     - Profundidad en la 1.4.1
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
     - Código y licencia: ``git clone`` falló («could not read Username»)
     - Documentación web; uso como dependencia de sherpa-onnx (INF-28)
     - Clonar desde un entorno con acceso y leer ``LICENSE``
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
     - Identidad: no hay evidencia de que ``opal-mediaplayer`` sea la «Opal» de la instrucción (§46)
     - README y ``REUSE.toml`` del candidato (PB-23)
     - Decisión del Responsable sobre la identidad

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
